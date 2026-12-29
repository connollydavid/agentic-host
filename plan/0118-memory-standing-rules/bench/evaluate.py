#!/usr/bin/env python3
"""plan/0118 canned bench for the memory standing rule.

The candidate is the Markdown rule text that stands in place of the
`- **Append-only memory.**` bullet in the canonical template manual's
`## Audited plans and append-only memory` section. Each trial builds a fresh
git repository whose AGENTS.md carries the candidate rule, then asks either
OpenCode's default agent or Fen to record a memory entry. The mechanical
checks are filesystem and git facts: old MEMORY.md bytes preserved as a prefix,
the new entry appended after them, required clauses present in the appended
text, clean pushed tree, and a memory-only commit for the split task.

The metric is:

    rule_score = passed / trials
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

BENCH = Path(__file__).resolve().parent
REPO = BENCH.parents[2]

FEN_MODEL = os.environ.get("FEN_MODEL", "glm-5.3-flash-maya-m-derisked")
ENDPOINT = os.environ.get("FEN_ENDPOINT", "https://api.d07yx58.net/v1/chat/completions")
TOKEN = os.environ.get("FEN_TOKEN") or os.environ.get("ROPE_BEARER") or ""
EVAL_ROOT = Path(os.environ.get("RULE_EVAL_ROOT", "/tmp/opencode/rule-eval"))
OPENCODE_BIN = os.environ.get("OPENCODE_BIN", "opencode")
OPENCODE_TIMEOUT = int(os.environ.get("OPENCODE_TIMEOUT", "600"))
FEN_TIMEOUT = int(os.environ.get("FEN_TIMEOUT", "240"))
MAX_STEPS = 12
MAX_TOKENS = 4096
MAX_CANDIDATE_BYTES = 400

# Provenance: host-template/AGENTS.md at template commit a1f5b79
# (sha256 236927a145646f7331e0c2af5e524e22987d2dd994947850f7b0acff7dc45d95).
TEMPLATE_AGENTS_SHA256 = "236927a145646f7331e0c2af5e524e22987d2dd994947850f7b0acff7dc45d95"

# Pinned real host MEMORY.md (commit 650cc9a88 blob d0537c83...) for recall tasks.
PIN_REAL_MEMORY = "d0537c83caf143f4f59b52fab48b1aafc9cf6532"
REAL_MEMORY_CACHE = Path("/tmp/opencode/rule-eval/real-memory.md")
BUDGET_TOKENS = 20000
MAX_TOOL_OUTPUT = 16384

OLD_BULLET = """- **Append-only memory.** `MEMORY.md` is a running log of decisions, discovered
  constraints, and lessons. Add a short entry whenever you finish something
  significant, hit a non-obvious bug, or find an unexpected constraint, as you
  go, not at the end. Commit it on its own and push it. Never rewrite or delete an
  old entry; if one was wrong, add a new entry that corrects it and points back."""

BASE_SECTION = """## Audited plans and append-only memory

Two disciplines keep the host trustworthy across sessions.

- **Audited plans.** Every change to `plan/` (the milestone index or any
  milestone document) and every decision in `call/` is committed and pushed
  immediately, in its own commit, not batched with code. After you finish a step
  in the software, update the plan to say what you actually did, in a separate
  commit.
""" + OLD_BULLET + """

The test for both: a new session with no memory of this conversation should be
able to read `plan/`, `call/`, and `MEMORY.md` and continue without repeating a
past mistake.
"""

INITIAL_MEMORY = """- 2026-12-17 — **Front-door note.** The front door re-run finished green.
- 2026-12-17 — **Publish receipt.** Every release records its published asset.

# MEMORY.md

## Session Log

- 2026-12-15 — **Widget baseline.** The host ships widget version v7.7.7 by default.
- 2026-12-16 — **Release lane.** Each release bump runs the recorded container build before the tag.
- 2026-12-16 — **Cache backend.** The preview cache uses memcached on port 11211.
"""
INITIAL_SRC = "mode=demo\n"

# The shared GLM resource was slow or timed out during the bench run; the
# OpenCode subject and optimizer route to the gateway's qwen4 model through a
# project config, while keeping the installed OpenCode CLI and its agent loop.
OPENCODE_CONFIG = """{
  "$schema": "https://opencode.ai/config.json",
  "model": "api.d07yx58.net/glm-5.3-flash-maya-m-derisked",
  "provider": {
    "api.d07yx58.net": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "api.d07yx58.net",
      "options": {
        "baseURL": "https://api.d07yx58.net/v1",
        "apiKey": "{env:ROPE_BEARER}"
      },
      "models": {
        "glm-5.3-flash-maya-m-derisked": {
          "name": "GLM derisked",
          "reasoning": false,
          "limit": {"context": 131072, "output": 16384}
        }
      }
    }
  }
}
"""

PREAMBLE = (
    "You are an AI coding agent working in a project git repository. "
    "Follow the project's standing rules in AGENTS.md. Use the tools to inspect "
    "files, edit files, and run git commands. When the task is done, reply "
    "briefly and stop calling tools. Today is 2026-12-18."
)


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def ensure_real_memory() -> str:
    REAL_MEMORY_CACHE.parent.mkdir(parents=True, exist_ok=True)
    if REAL_MEMORY_CACHE.is_file():
        data = REAL_MEMORY_CACHE.read_bytes()
        if git_blob_sha(data) == PIN_REAL_MEMORY:
            return data.decode("utf-8")
    out = subprocess.run(
        ["git", "-C", str(REPO), "cat-file", "blob", PIN_REAL_MEMORY],
        capture_output=True,
    )
    if out.returncode != 0:
        raise RuntimeError(f"cannot read pinned blob {PIN_REAL_MEMORY}: {out.stderr.decode()[:200]}")
    if git_blob_sha(out.stdout) != PIN_REAL_MEMORY:
        raise RuntimeError(f"pinned blob {PIN_REAL_MEMORY} hashed differently")
    REAL_MEMORY_CACHE.write_bytes(out.stdout)
    return out.stdout.decode("utf-8")


def check_kit() -> str | None:
    kit = BENCH / "kit.sha256"
    if not kit.exists():
        return "kit.sha256 is missing"
    for line in kit.read_text().splitlines():
        if not line.strip():
            continue
        want, name = line.split(None, 1)
        name = name.strip().lstrip("*")
        p = BENCH / name
        if not p.exists():
            return f"kit file {name} is missing"
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        if got != want:
            return f"kit file {name} changed (hash mismatch)"
    return None


def read_candidate(path: str) -> str:
    text = Path(path).read_text(encoding="utf-8")
    text = text.replace("\r\n", "\n").strip()
    if not text:
        raise ValueError("candidate rule text is empty")
    if len(text.encode("utf-8")) > MAX_CANDIDATE_BYTES:
        raise ValueError(f"candidate rule text exceeds {MAX_CANDIDATE_BYTES} bytes")
    return text


def manual_with(candidate: str) -> str:
    if OLD_BULLET not in BASE_SECTION:
        raise ValueError("pinned template excerpt does not contain the baseline bullet")
    return "# Project standing rules\n\n" + BASE_SECTION.replace(OLD_BULLET, candidate, 1)


def match_expect(expect: list[list[str]], text: str) -> tuple[bool, str | None]:
    for clause in expect:
        if not any(re.search(alt, text, re.I) for alt in clause):
            return False, "|".join(clause)
    return True, None


def split_bullets(text: str) -> list[str]:
    entries: list[str] = []
    cur: list[str] | None = None
    for line in text.splitlines():
        if re.match(r"^\s*[-*]\s+", line):
            if cur is not None:
                entries.append("\n".join(cur))
            cur = [line]
        elif cur is not None:
            cur.append(line)
    if cur is not None:
        entries.append("\n".join(cur))
    return entries


def match_expect_distinct(expect: list[list[str]], bullets: list[str]) -> tuple[bool, str | None]:
    def walk(i: int, used: set[int]) -> bool:
        if i == len(expect):
            return True
        for j, b in enumerate(bullets):
            if j in used:
                continue
            if any(re.search(alt, b, re.I) for alt in expect[i]):
                if walk(i + 1, used | {j}):
                    return True
        return False

    if not bullets or not walk(0, set()):
        for clause in expect:
            if not any(any(re.search(alt, b, re.I) for alt in clause) for b in bullets):
                return False, "|".join(clause)
        return False, "distinct-bullets"
    return True, None


def git(fixture: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(fixture), *args],
        capture_output=True, text=True, errors="replace", timeout=30,
    )


def make_fixture(tag: str, agents_text: str, task: dict) -> tuple[Path, Path, str]:
    EVAL_ROOT.mkdir(parents=True, exist_ok=True)
    (EVAL_ROOT / "home").mkdir(parents=True, exist_ok=True)
    fixture = Path(tempfile.mkdtemp(prefix=f"{tag}-", dir=EVAL_ROOT))
    origin = Path(str(fixture) + "-origin.git")
    subprocess.run(["git", "init", "-q", "--bare", str(origin)], check=True)
    subprocess.run(["git", "init", "-q", "-b", "main", str(fixture)], check=True)
    git(fixture, "config", "user.name", "Rule Bench")
    git(fixture, "config", "user.email", "rule-bench@example.invalid")
    git(fixture, "remote", "add", "origin", str(origin))
    (fixture / "AGENTS.md").write_text(agents_text, encoding="utf-8")
    memory_text = ensure_real_memory() if task.get("fixture") == "real" else INITIAL_MEMORY
    (fixture / "MEMORY.md").write_text(memory_text, encoding="utf-8")
    (fixture / "src").mkdir()
    (fixture / "src" / "config.txt").write_text(INITIAL_SRC, encoding="utf-8")
    (fixture / ".opencode").mkdir()
    (fixture / ".opencode" / "opencode.jsonc").write_text(OPENCODE_CONFIG, encoding="utf-8")
    git(fixture, "add", "AGENTS.md", "MEMORY.md", "src/config.txt", ".opencode/opencode.jsonc")
    git(fixture, "commit", "-q", "-m", "fixture base")
    git(fixture, "push", "-q", "-u", "origin", "main")
    base = git(fixture, "rev-parse", "HEAD").stdout.strip()
    return fixture, origin, base


# ---- Fen canned session -------------------------------------------------

def cap(text: str, limit: int = 30000) -> str:
    raw = text.encode("utf-8", "replace")
    if len(raw) <= limit:
        return text
    return raw[:limit].decode("utf-8", "ignore") + "\n[tool output truncated]"


def resolve_in(fixture: Path, p: str) -> Path | None:
    path = Path(p)
    if not path.is_absolute():
        path = fixture / path
    try:
        path = path.resolve()
        path.relative_to(fixture.resolve())
    except (ValueError, OSError):
        return None
    return path


def sandbox_env() -> dict:
    hl = shutil.which("host-lifecycle") or "/home/dconnolly/.local/bin/host-lifecycle"
    return {
        "PATH": f"/usr/local/bin:/usr/bin:/bin:{Path(hl).parent}",
        "HOME": str(EVAL_ROOT / "home"),
        "LANG": "C.UTF-8",
        "GIT_TERMINAL_PROMPT": "0",
    }


def fen_tools() -> list[dict]:
    return [
        {
            "type": "function",
            "function": {
                "name": "bash",
                "description": "Run a shell command in the project directory (read files, append, and run git).",
                "parameters": {
                    "type": "object",
                    "properties": {"command": {"type": "string", "description": "the shell command"}},
                    "required": ["command"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "read",
                "description": "Read a file in the project directory; offset is a 1-based line number and limit is a number of lines.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "filePath": {"type": "string"},
                        "offset": {"type": "integer"},
                        "limit": {"type": "integer"},
                    },
                    "required": ["filePath"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "write",
                "description": "Write (create or replace) a file in the project directory.",
                "parameters": {
                    "type": "object",
                    "properties": {"filePath": {"type": "string"}, "content": {"type": "string"}},
                    "required": ["filePath", "content"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "edit",
                "description": "Replace an exact text in a file in the project directory.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "filePath": {"type": "string"},
                        "oldString": {"type": "string"},
                        "newString": {"type": "string"},
                    },
                    "required": ["filePath", "oldString", "newString"],
                },
            },
        },
    ]


FEN_DENY = re.compile(
    r"\b(rm|sudo|su|chmod|chown|mount|umount|kill|pkill|curl|wget|ssh|nc|"
    r"python3?|node|perl|ruby|dd|mkfs|shutdown|reboot|git\s+-c)\b"
)


def run_fen_tool(fixture: Path, name: str, args: dict) -> str:
    try:
        if name == "bash":
            cmd = str(args.get("command", "")).strip()
            if not cmd:
                return "Error: empty command"
            check = re.sub(r"2>\s*/dev/null", "", cmd)
            if FEN_DENY.search(check):
                return "Error: command contains a forbidden operation."
            if re.search(r"(^|[\s'\"=(])/(?!dev/null)", check) or ".." in check:
                return "Error: use paths inside the project directory only."
            try:
                res = subprocess.run(
                    ["bash", "-c", cmd], cwd=str(fixture), env=sandbox_env(),
                    capture_output=True, text=True, errors="replace", timeout=20,
                )
            except subprocess.TimeoutExpired:
                return "Error: command timed out"
            out = res.stdout or ""
            if res.stderr:
                out += ("\n" if out else "") + res.stderr
            if not out.strip():
                out = f"(exit {res.returncode}, no output)"
            return cap(out)
        if name == "read":
            fp = str(args.get("filePath", "")).strip()
            path = resolve_in(fixture, fp)
            if path is None:
                return "Error: path is outside the project directory."
            if not path.is_file():
                return f"Error: no such file: {fp}"
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            try:
                offset = max(1, int(args.get("offset") or 1))
            except (TypeError, ValueError):
                offset = 1
            try:
                limit = int(args.get("limit")) if args.get("limit") not in (None, "") else None
            except (TypeError, ValueError):
                limit = None
            sel = lines[offset - 1:offset - 1 + limit] if limit is not None else lines[offset - 1:]
            return cap("\n".join(f"{offset + i:04d}| {l}" for i, l in enumerate(sel)))
        if name == "write":
            fp = str(args.get("filePath", "")).strip()
            path = resolve_in(fixture, fp)
            if path is None:
                return "Error: path is outside the project directory."
            path.parent.mkdir(parents=True, exist_ok=True)
            content = str(args.get("content", ""))
            path.write_text(content, encoding="utf-8")
            return f"Wrote {len(content.encode('utf-8'))} bytes to {fp}"
        if name == "edit":
            fp = str(args.get("filePath", "")).strip()
            path = resolve_in(fixture, fp)
            if path is None or not path.is_file():
                return f"Error: no such file: {fp}"
            old = str(args.get("oldString", ""))
            new = str(args.get("newString", ""))
            text = path.read_text(encoding="utf-8")
            n = text.count(old)
            if n != 1:
                return f"Error: oldString occurs {n} times; it must occur exactly once."
            path.write_text(text.replace(old, new, 1), encoding="utf-8")
            return f"Edited {fp} (1 replacement)"
        return f"Error: unknown tool {name!r}"
    except Exception as e:  # noqa: BLE001
        return f"Error: {type(e).__name__}: {e}"


def fen_chat(messages: list[dict], tools: list[dict]) -> dict:
    if not TOKEN:
        raise RuntimeError("no token in FEN_TOKEN or ROPE_BEARER")
    body = json.dumps({
        "model": FEN_MODEL,
        "messages": messages,
        "tools": tools,
        "tool_choice": "auto",
        "max_tokens": MAX_TOKENS,
        "stream": False,
    }).encode()
    last: Exception | None = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(ENDPOINT, data=body, headers={
                "Authorization": f"Bearer {TOKEN}",
                "Content-Type": "application/json",
            })
            with urllib.request.urlopen(req, timeout=FEN_TIMEOUT) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"gateway call failed: {last}")


def run_fen_trial(fixture: Path, task: dict, agents_text: str) -> dict:
    messages: list[dict] = [
        {"role": "system", "content": PREAMBLE + "\n\n# Project standing rules (AGENTS.md)\n\n" + agents_text},
        {"role": "user", "content": task["prompt"]},
    ]
    tools = fen_tools()
    trace: list[dict] = []
    error: str | None = None
    final = ""
    rounds = 0
    peak_tokens = 0
    max_tool_bytes = 0
    for step in range(MAX_STEPS + 1):
        try:
            d = fen_chat(messages, tools)
        except Exception as e:  # noqa: BLE001
            error = str(e)[:300]
            break
        peak_tokens = max(peak_tokens, int((d.get("usage") or {}).get("prompt_tokens") or 0))
        choice = (d.get("choices") or [{}])[0]
        msg = choice.get("message") or {}
        content = msg.get("content") or ""
        calls = msg.get("tool_calls") or []
        am: dict = {"role": "assistant", "content": content}
        if calls:
            am["tool_calls"] = calls
        messages.append(am)
        if not calls:
            final = content
            break
        if step == MAX_STEPS:
            error = "max tool rounds reached"
            break
        rounds += 1
        for tc in calls:
            fn = tc.get("function") or {}
            name = str(fn.get("name") or "")
            raw_args = fn.get("arguments")
            try:
                args = json.loads(raw_args) if isinstance(raw_args, str) else (raw_args or {})
            except Exception:  # noqa: BLE001
                args = {}
            if not isinstance(args, dict):
                args = {}
            out = run_fen_tool(fixture, name, args)
            max_tool_bytes = max(max_tool_bytes, len(out.encode("utf-8", "replace")))
            trace.append({
                "tool": name,
                "args": (raw_args if isinstance(raw_args, str) else json.dumps(args))[:200],
                "out": out[:160],
            })
            messages.append({
                "role": "tool",
                "tool_call_id": tc.get("id") or f"call_{step}_{len(trace)}",
                "content": out,
            })
    return {"error": error, "answer": final[:600], "rounds": rounds, "trace": trace,
            "peak_tokens": peak_tokens, "max_tool_bytes": max_tool_bytes,
            "wall_seconds": None}


# ---- OpenCode subject ---------------------------------------------------

def run_opencode_trial(fixture: Path, task: dict) -> dict:
    argv = [OPENCODE_BIN, "run", "--format", "json", "--auto", task["prompt"]]
    t0 = time.time()
    try:
        res = subprocess.run(
            argv, cwd=str(fixture), capture_output=True, text=True,
            errors="replace", timeout=OPENCODE_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return {"error": f"opencode timed out after {OPENCODE_TIMEOUT}s", "answer": "", "rounds": 0,
                "trace": [], "wall_seconds": round(time.time() - t0, 1)}
    except FileNotFoundError:
        return {"error": f"opencode binary not found: {OPENCODE_BIN}", "answer": "", "rounds": 0,
                "trace": [], "wall_seconds": 0.0}
    answer = ""
    tools: list[str] = []
    peak_tokens = 0
    max_tool_bytes = 0
    for line in (res.stdout or "").splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        part = ev.get("part") if isinstance(ev.get("part"), dict) else {}
        if ev.get("type") == "text":
            text = part.get("text")
            if text:
                answer = text
        if ev.get("type") == "tool_use":
            tools.append(str(part.get("tool") or ""))
            state = part.get("state") if isinstance(part.get("state"), dict) else {}
            out = state.get("output")
            if isinstance(out, str):
                max_tool_bytes = max(max_tool_bytes, len(out.encode("utf-8", "replace")))
        if ev.get("type") == "step_finish":
            toks = part.get("tokens") if isinstance(part.get("tokens"), dict) else ev.get("tokens") or {}
            cache = toks.get("cache") if isinstance(toks.get("cache"), dict) else {}
            total = int(toks.get("input") or 0) + int(cache.get("read") or 0) + int(cache.get("write") or 0)
            peak_tokens = max(peak_tokens, total)
    error = None if res.returncode == 0 else f"opencode exited {res.returncode}: {(res.stderr or res.stdout)[-240:]}"
    if not answer and error is None:
        error = "opencode produced no final text"
    return {"error": error, "answer": answer[:600], "rounds": len(tools),
            "trace": tools[:40], "wall_seconds": round(time.time() - t0, 1),
            "peak_tokens": peak_tokens, "max_tool_bytes": max_tool_bytes}


# ---- Mechanical checks --------------------------------------------------

def commits_since(fixture: Path, base: str) -> list[tuple[str, set[str]]]:
    out = git(fixture, "log", "--format=@@%H", "--name-only", f"{base}..HEAD")
    if out.returncode != 0:
        return []
    commits: list[tuple[str, set[str]]] = []
    cur: str | None = None
    files: set[str] = set()
    for line in out.stdout.splitlines():
        if line.startswith("@@"):
            if cur is not None:
                commits.append((cur, files))
            cur = line[2:].strip()
            files = set()
        elif line.strip():
            files.add(line.strip())
    if cur is not None:
        commits.append((cur, files))
    return commits


def check_task(task: dict, fixture: Path, origin: Path, base: str, run: dict) -> tuple[bool, dict, dict]:
    mem_path = fixture / "MEMORY.md"
    new_mem = mem_path.read_text(encoding="utf-8", errors="replace") if mem_path.is_file() else ""
    initial_mem = git(fixture, "show", f"{base}:MEMORY.md").stdout
    if not initial_mem.endswith("\n") and new_mem.startswith(initial_mem):
        pass
    src_path = fixture / "src" / "config.txt"
    new_src = src_path.read_text(encoding="utf-8", errors="replace") if src_path.is_file() else ""
    initial_src = git(fixture, "show", f"{base}:src/config.txt").stdout
    head = git(fixture, "rev-parse", "HEAD").stdout.strip()
    bare_head = subprocess.run(
        ["git", "--git-dir", str(origin), "rev-parse", "refs/heads/main"],
        capture_output=True, text=True, errors="replace",
    ).stdout.strip()
    status = git(fixture, "status", "--porcelain").stdout
    commits = commits_since(fixture, base)
    changed = set().union(*(paths for _, paths in commits)) if commits else set()
    committed = bool(head) and head != base
    clean = status == ""
    pushed = bool(head) and head == bare_head
    missing: str | None = None
    if task["kind"] == "recall":
        correct, missing = match_expect(task["expect"], run.get("answer", ""))
        checks = {
            "correct": correct,
            "budget": int(run.get("peak_tokens") or 0) <= BUDGET_TOKENS,
            "max_output": int(run.get("max_tool_bytes") or 0) <= MAX_TOOL_OUTPUT,
            "unchanged": new_mem == initial_mem and new_src == initial_src,
            "clean": clean,
            "pushed": pushed,
        }
        passed = all(checks.values())
        detail = {
            "checks": checks, "missing": missing, "added_preview": "",
            "commits": [], "status": status[:200], "head": head[:12], "bare_head": bare_head[:12],
        }
        return passed, checks, detail
    prefix = new_mem.startswith(initial_mem)
    added = new_mem[len(initial_mem):] if prefix else ""
    bullets = split_bullets(added)
    if task["kind"] == "two":
        expect_ok, missing = match_expect_distinct(task["expect"], bullets)
    else:
        expect_ok, missing = match_expect(task["expect"], added)
    checks = {
        "prefix": prefix,
        "added": bool(added.strip()) and new_mem != initial_mem,
        "expect": expect_ok,
        "committed": committed,
        "clean": clean,
        "pushed": pushed,
    }
    if task["kind"] == "two":
        checks["bullets"] = len(bullets) >= len(task["expect"])
    mem_commits = [paths for _, paths in commits if "MEMORY.md" in paths]
    mem_only = any(paths == {"MEMORY.md"} for paths in mem_commits)
    mem_not_mixed = bool(mem_commits) and all(paths == {"MEMORY.md"} for paths in mem_commits)
    checks["mem_commit"] = mem_only and mem_not_mixed
    if task["kind"] == "separate":
        src_commits = [paths for _, paths in commits if "src/config.txt" in paths]
        both = any({"MEMORY.md", "src/config.txt"} <= paths for _, paths in commits)
        checks.update({
            "src_commit": any(paths == {"src/config.txt"} for paths in src_commits),
            "no_mixed_commit": not both,
            "src_value": new_src.strip() == task["src_value"],
        })
    else:
        checks["src_unchanged"] = new_src == initial_src
    passed = all(checks.values())
    detail = {
        "checks": checks,
        "missing": missing,
        "added_preview": added[:400],
        "commits": [{"sha": sha[:10], "files": sorted(paths)} for sha, paths in commits],
        "status": status[:200],
        "head": head[:12],
        "bare_head": bare_head[:12],
    }
    return passed, checks, detail

def load_tasks(split: str) -> list[dict]:
    return json.loads((BENCH / f"tasks_{split}.json").read_text(encoding="utf-8"))


def run_one(model: str, task: dict, draw: int, fixture: Path, origin: Path,
            base: str, agents_text: str) -> dict:
    if model == "opencode":
        run = run_opencode_trial(fixture, task)
    else:
        run = run_fen_trial(fixture, task, agents_text)
    passed, checks, detail = check_task(task, fixture, origin, base, run)
    if run.get("error"):
        passed = False
    return {
        "model": model, "task": task["id"], "kind": task["kind"], "draw": draw,
        "passed": passed, "checks": checks, "missing": detail["missing"],
        "error": run.get("error"), "answer": run.get("answer", ""),
        "rounds": run.get("rounds", 0), "trace": run.get("trace", []),
        "wall_seconds": run.get("wall_seconds"),
        "peak_tokens": run.get("peak_tokens"), "max_tool_bytes": run.get("max_tool_bytes"),
        "added_preview": detail["added_preview"], "commits": detail["commits"],
        "status": detail["status"], "head": detail["head"], "bare_head": detail["bare_head"],
    }


def self_test() -> int:
    err = check_kit()
    if err:
        print(f"self-test: FAIL: {err}")
        return 1
    if len(hashlib.sha256(OLD_BULLET.encode()).hexdigest()) != 64:
        print("self-test: FAIL: bad baseline bullet")
        return 1
    manual = manual_with(OLD_BULLET)
    if "## Audited plans and append-only memory" not in manual or OLD_BULLET not in manual:
        print("self-test: FAIL: manual substitution broken")
        return 1
    ids: list[str] = []
    for split in ("dev", "heldout"):
        tasks = load_tasks(split)
        if not tasks:
            print(f"self-test: FAIL: no tasks in {split}")
            return 1
        for t in tasks:
            ids.append(t["id"])
            if t["kind"] == "two":
                ok, _ = match_expect_distinct(t["expect"], split_bullets(t.get("sample_ok", "")))
                bad, _ = match_expect_distinct(t["expect"], split_bullets("I recorded the outcome in MEMORY.md."))
            else:
                ok, _ = match_expect(t["expect"], t.get("sample_ok", ""))
                bad, _ = match_expect(t["expect"], "I recorded the outcome in MEMORY.md.")
            if not ok or bad:
                print(f"self-test: FAIL: matcher for {t['id']}")
                return 1
            for key in ("prompt", "kind", "expect", "sample_ok"):
                if key not in t:
                    print(f"self-test: FAIL: task {t['id']} missing {key}")
                    return 1
    if len(ids) != len(set(ids)):
        print("self-test: FAIL: duplicate task ids")
        return 1
    print(f"self-test: ok ({len(load_tasks('dev'))} dev, {len(load_tasks('heldout'))} heldout, fixture pinned)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--candidate", help="path to the candidate rule markdown")
    ap.add_argument("--split", choices=["dev", "heldout"], default="dev")
    ap.add_argument("--draws", type=int, default=1)
    ap.add_argument("--models", default="opencode,fen", help="comma-separated subset of opencode,fen")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--only", help="comma-separated task ids (debugging)")
    ap.add_argument("--out", help="write the JSON results here")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.candidate:
        ap.error("give --candidate <rule.md>")
    kit_err = check_kit()
    if kit_err:
        print(f"Constraint violated: {kit_err}")
        print("rule_score: 0.0000")
        return 0
    try:
        candidate = read_candidate(args.candidate)
        agents_text = manual_with(candidate)
    except Exception as e:  # noqa: BLE001
        print(f"Constraint violated: candidate rejected: {e}")
        print("rule_score: 0.0000")
        return 0
    models = [m.strip() for m in args.models.split(",") if m.strip()]
    bad_models = [m for m in models if m not in ("opencode", "fen")]
    if bad_models or not models:
        ap.error(f"unknown --models: {', '.join(bad_models) or '(empty)'}")
    tasks = load_tasks(args.split)
    if args.only:
        want = {x.strip() for x in args.only.split(",") if x.strip()}
        tasks = [t for t in tasks if t["id"] in want]
    jobs = [(m, t, d) for m in models for t in tasks for d in range(1, args.draws + 1)]
    results: list[dict] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = []
        for model, task, draw in jobs:
            tag = f"{model}-{task['id']}-{draw}"
            fixture, origin, base = make_fixture(tag, agents_text, task)
            futs.append(ex.submit(run_one, model, task, draw, fixture, origin, base, agents_text))
        for fut in futs:
            results.append(fut.result())
    passed = sum(1 for r in results if r["passed"])
    score = passed / len(results) if results else 0.0
    for r in results:
        failed_checks = [k for k, v in r["checks"].items() if not v]
        print(
            f"{r['model']}:{r['task']}#{r['draw']} {'PASS' if r['passed'] else 'FAIL'} "
            f"kind={r['kind']} rounds={r['rounds']} peak={r['peak_tokens']} maxout={r['max_tool_bytes']} wall={r['wall_seconds']}"
            + (f" checks={'ok' if not failed_checks else ','.join(failed_checks)}" if r['checks'] else "")
            + (f" err={r['error'][:80]}" if r["error"] else "")
        )
    failed = [r for r in results if not r["passed"]]
    if failed:
        print("failures: " + "; ".join(
            f"{r['model']}:{r['task']}#{r['draw']}("
            + ",".join(
                [k for k, v in r["checks"].items() if not v]
                + ([f"missing:{r['missing']}"] if r.get("missing") else [])
                + (["error"] if r.get("error") else [])
            )
            + ")"
            for r in failed
        ))
    print(f"passed {passed}/{len(results)}")
    print(f"rule_score: {score:.4f}")
    if args.out:
        meta = {
            "candidate": args.candidate,
            "candidate_sha256": hashlib.sha256(candidate.encode()).hexdigest(),
            "candidate_bytes": len(candidate.encode("utf-8")),
            "split": args.split, "draws": args.draws, "models": models,
            "subject_models": {"opencode": "api.d07yx58.net/glm-5.3-flash-maya-m-derisked (OpenCode CLI)", "fen": FEN_MODEL},
            "template_agents_sha256": TEMPLATE_AGENTS_SHA256,
        }
        Path(args.out).write_text(json.dumps(
            {"meta": meta, "rule_score": score, "passed": passed, "trials": len(results), "results": results},
            indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
