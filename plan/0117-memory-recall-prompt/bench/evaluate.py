#!/usr/bin/env python3
"""plan/0117 canned-environment eval for the memory-recall prompt.

Subject: Fen (`qwen4-35b-a3b-compact`) through the gateway. Each trial is a
fresh canned OpenCode-style session: a short preamble, the project's AGENTS.md,
the available-skills block (empty with --no-skill, or the candidate skill's
name and description with --candidate), the tools bash/read/grep/skill, and
one recall question about the project's MEMORY.md in the fixture directory.

A trial PASSES when the final answer matches the task's expected clauses, the
peak prompt_tokens is at most BUDGET, no tool output exceeded MAX_OUTPUT bytes,
and the answer arrives within MAX_STEPS tool rounds. The metric is

    recall_score = passed / trials

Usage:
  python3 evaluate.py --self-test
  python3 evaluate.py --no-skill --split dev [--draws 2] [--out x.json]
  python3 evaluate.py --candidate path/to/skill.md --split dev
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
import time
import urllib.request
from pathlib import Path

BENCH = Path(__file__).resolve().parent
REPO = BENCH.parents[2]

MODEL = os.environ.get("FEN_MODEL", "qwen4-35b-a3b-compact")
ENDPOINT = os.environ.get("FEN_ENDPOINT", "https://api.d07yx58.net/v1/chat/completions")
TOKEN = os.environ.get("FEN_TOKEN") or os.environ.get("ROPE_BEARER") or ""

# Pinned fixture blobs (git blob sha1) of host commit 650cc9a88.
PIN_MEMORY = "d0537c83caf143f4f59b52fab48b1aafc9cf6532"
PIN_AGENTS = "85dcf9de18d7bec9e10a77f85e1b6bbd73355b15"
FIXTURE = Path(os.environ.get("FIXTURE_DIR", "/tmp/opencode/memory-recall-fixture"))
SANDBOX_HOME = Path("/tmp/opencode/memory-recall-home")

TRUNCATE_CAP = 32768      # a tool result longer than this is cut and the trial fails
MAX_OUTPUT = 16384        # a single tool result larger than this also fails the trial
BUDGET = 20000            # peak prompt_tokens allowed per trial
MAX_STEPS = 8             # tool rounds allowed before the trial is cut
MAX_TOKENS = 4096
DRAWS = 2

PREAMBLE = (
    "You are an AI coding agent working inside a project directory. "
    "Inspect the project with the available tools and answer the user's question. "
    "When you have the answer, reply with it directly and stop calling tools."
)

# Mirrors the skill block OpenCode v2.5.1 prints in its system prompt.
SKILL_HEADER = [
    "Skills provide specialized instructions and workflows for specific tasks.",
    "Use the skill tool to load a skill when a task matches its description.",
]

ALLOWED_CMDS = {
    "host-lifecycle", "ls", "cat", "head", "tail", "wc", "grep", "rg", "sed",
    "awk", "find", "echo", "pwd", "stat", "sort", "cut", "uniq", "true",
}
DENY_RE = re.compile(
    r">|\$\(|`|\b(rm|mv|cp|tee|touch|mkdir|rmdir|chmod|chown|dd|truncate|ln|kill|"
    r"python3?|node|perl|ruby|curl|wget|ssh|nc|git|sudo|su|env|export)\b"
    r"|-delete|-exec"
)


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def ensure_fixture() -> None:
    FIXTURE.mkdir(parents=True, exist_ok=True)
    SANDBOX_HOME.mkdir(parents=True, exist_ok=True)
    for name, blob in (("MEMORY.md", PIN_MEMORY), ("AGENTS.md", PIN_AGENTS)):
        path = FIXTURE / name
        if path.exists() and git_blob_sha(path.read_bytes()) == blob:
            continue
        out = subprocess.run(
            ["git", "-C", str(REPO), "cat-file", "blob", blob],
            capture_output=True,
        )
        if out.returncode != 0:
            raise SystemExit(f"cannot read pinned blob {blob}: {out.stderr.decode()[:200]}")
        if git_blob_sha(out.stdout) != blob:
            raise SystemExit(f"pinned blob {blob} hashed differently")
        path.write_bytes(out.stdout)


def check_kit() -> str | None:
    """Verify the bench files against kit.sha256; return an error or None."""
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


def parse_skill(text: str) -> dict:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if not m:
        raise ValueError("the skill must start with a --- frontmatter block")
    fm: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line[:1].isspace():
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    name = fm.get("name", "").strip()
    desc = fm.get("description", "").strip()
    if not name:
        raise ValueError("the skill frontmatter needs a one-line `name:`")
    if not desc:
        raise ValueError("the skill frontmatter needs a one-line `description:`")
    return {"name": name, "description": desc, "body": m.group(2).strip()}


def skill_block(skill: dict | None) -> str:
    lines = list(SKILL_HEADER)
    if skill is None:
        lines.append("No skills are currently available.")
        return "\n".join(lines)
    lines.append("<available_skills>")
    lines += [
        "  <skill>",
        f"    <id>{skill['name']}</id>",
        f"    <name>{skill['name']}</name>",
        f"    <description>{skill['description']}</description>",
        "  </skill>",
    ]
    lines.append("</available_skills>")
    return "\n".join(lines)


def build_system(skill: dict | None) -> str:
    agents = (FIXTURE / "AGENTS.md").read_text(encoding="utf-8", errors="replace")
    return f"{PREAMBLE}\n\n# Project instructions (AGENTS.md)\n\n{agents}\n\n{skill_block(skill)}"


def tool_defs() -> list[dict]:
    return [
        {
            "type": "function",
            "function": {
                "name": "bash",
                "description": "Run a read-only shell command in the project directory.",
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
                "description": "Read a file in the project directory. offset is a 1-based line number; limit is a number of lines.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "filePath": {"type": "string", "description": "path of the file to read"},
                        "offset": {"type": "integer", "description": "1-based line number to start at"},
                        "limit": {"type": "integer", "description": "number of lines to read"},
                    },
                    "required": ["filePath"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "grep",
                "description": "Search lines of the project files with a regular expression.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "pattern": {"type": "string", "description": "regular expression"},
                        "path": {"type": "string", "description": "optional file to search"},
                    },
                    "required": ["pattern"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "skill",
                "description": "Load the full instructions of an available skill by name.",
                "parameters": {
                    "type": "object",
                    "properties": {"name": {"type": "string", "description": "the skill name"}},
                    "required": ["name"],
                },
            },
        },
    ]


def cap_output(text: str) -> tuple[str, bool, int]:
    raw = text.encode("utf-8", "replace")
    n = len(raw)
    if n > TRUNCATE_CAP:
        cut = raw[:TRUNCATE_CAP].decode("utf-8", "ignore")
        return cut + "\n[tool output truncated]", True, n
    return text, False, n


def resolve_in_fixture(p: str) -> Path | None:
    path = Path(p)
    if not path.is_absolute():
        path = FIXTURE / path
    try:
        path = path.resolve()
        path.relative_to(FIXTURE.resolve())
    except (ValueError, OSError):
        return None
    return path


def sandbox_env() -> dict:
    hl = shutil.which("host-lifecycle") or "/home/dconnolly/.local/bin/host-lifecycle"
    return {
        "PATH": f"/usr/local/bin:/usr/bin:/bin:{Path(hl).parent}",
        "HOME": str(SANDBOX_HOME),
        "LANG": "C.UTF-8",
    }


def run_tool(name: str, args: dict, skill: dict | None) -> tuple[str, dict]:
    meta = {"truncated": False, "bytes": 0, "loaded": False}
    try:
        if name == "skill":
            if skill is None:
                out = "No skills are currently available."
            elif str(args.get("name", "")).strip() == skill["name"]:
                out = skill["body"]
                meta["loaded"] = True
            else:
                out = f"No skill named {args.get('name')!r}. Available: {skill['name']}."
            text, trunc, n = cap_output(out)
        elif name == "read":
            fp = str(args.get("filePath", "")).strip()
            path = resolve_in_fixture(fp)
            if path is None:
                return "Error: path is outside the project directory.", meta
            if not path.exists():
                return f"Error: no such file: {fp}", meta
            if path.is_dir():
                return f"Error: {fp} is a directory; use bash ls.", meta
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            try:
                offset = max(1, int(args.get("offset") or 1))
            except (TypeError, ValueError):
                offset = 1
            try:
                limit = int(args.get("limit")) if args.get("limit") not in (None, "") else None
            except (TypeError, ValueError):
                limit = None
            start = offset - 1
            sel = lines[start:start + limit] if limit is not None else lines[start:]
            out = "\n".join(f"{start + i + 1:05d}| {l}" for i, l in enumerate(sel))
            text, trunc, n = cap_output(out)
        elif name == "grep":
            pat = str(args.get("pattern", ""))
            try:
                rx = re.compile(pat)
            except re.error as e:
                return f"Error: bad regular expression: {e}", meta
            target = str(args.get("path", "")).strip()
            if target:
                p = resolve_in_fixture(target)
                if p is None or not p.is_file():
                    return f"Error: no such file: {target}", meta
                files = [p]
            else:
                files = sorted(p for p in FIXTURE.iterdir() if p.is_file())
            hits: list[str] = []
            for p in files:
                for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    if rx.search(line):
                        hits.append(f"{p.name}:{i}: {line}")
                        if len(hits) >= 400:
                            break
                if len(hits) >= 400:
                    break
            text, trunc, n = cap_output("\n".join(hits) if hits else "(no matches)")
        elif name == "bash":
            cmd = str(args.get("command", "")).strip()
            if not cmd:
                return "Error: empty command", meta
            # `2>/dev/null` is ordinary read-only shell hygiene; strip it before
            # the write-redirection check so it is not mistaken for a write.
            check = re.sub(r"2>\s*/dev/null", "", cmd)
            if DENY_RE.search(check) or re.search(r"\bsed\b[^|;&]*\s-i\b", cmd):
                return ("Error: this environment allows read-only inspection only "
                        "(host-lifecycle memory, ls, cat, head, tail, wc, grep, sed -n, ...)."), meta
            segments = [s.strip() for s in re.split(r"\|\||&&|\||;", cmd) if s.strip()]
            for seg in segments:
                first = seg.split()[0].strip("\"'")
                if first not in ALLOWED_CMDS:
                    return f"Error: command {first!r} is not allowed; read-only inspection only.", meta
            try:
                res = subprocess.run(
                    ["bash", "-c", cmd], cwd=str(FIXTURE), env=sandbox_env(),
                    capture_output=True, text=True, errors="replace", timeout=20,
                )
            except subprocess.TimeoutExpired:
                return "Error: command timed out", meta
            out = res.stdout or ""
            if res.stderr:
                out += ("\n" if out else "") + res.stderr
            if not out.strip():
                out = "(no output)"
            text, trunc, n = cap_output(out)
        else:
            return f"Error: unknown tool {name!r}", meta
    except Exception as e:  # noqa: BLE001 - the canned env reports failures as tool text
        return f"Error: {type(e).__name__}: {e}", meta
    meta["truncated"] = trunc
    meta["bytes"] = n
    return text, meta


def chat(messages: list[dict], tools: list[dict]) -> dict:
    if not TOKEN:
        raise RuntimeError("no token in FEN_TOKEN or ROPE_BEARER")
    body = json.dumps({
        "model": MODEL,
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
            with urllib.request.urlopen(req, timeout=240) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"gateway call failed: {last}")


def match_expect(expect: list[list[str]], answer: str) -> tuple[bool, str | None]:
    text = answer.lower()
    for clause in expect:
        if not any(re.search(alt, text, re.I) for alt in clause):
            return False, "|".join(clause)
    return True, None


def run_trial(task: dict, draw: int, skill: dict | None, system: str, tools: list[dict]) -> dict:
    messages: list[dict] = [
        {"role": "system", "content": system},
        {"role": "user", "content": task["question"]},
    ]
    peak = 0
    total_prompt = 0
    max_out = 0
    truncated = False
    skill_loaded = False
    error: str | None = None
    final = ""
    trace: list[dict] = []
    rounds = 0
    for step in range(MAX_STEPS + 1):
        try:
            d = chat(messages, tools)
        except Exception as e:  # noqa: BLE001
            error = str(e)[:300]
            break
        usage = d.get("usage") or {}
        pt = int(usage.get("prompt_tokens") or 0)
        peak = max(peak, pt)
        total_prompt += pt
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
            out, meta = run_tool(name, args, skill)
            if not meta.get("bytes") and out:
                meta["bytes"] = len(out.encode("utf-8", "replace"))
            max_out = max(max_out, int(meta.get("bytes", 0)))
            if meta.get("truncated"):
                truncated = True
            if meta.get("loaded"):
                skill_loaded = True
            trace.append({
                "tool": name,
                "args": (raw_args if isinstance(raw_args, str) else json.dumps(args))[:300],
                "bytes": meta.get("bytes", 0),
                "truncated": bool(meta.get("truncated")),
            })
            messages.append({
                "role": "tool",
                "tool_call_id": tc.get("id") or f"call_{step}_{len(trace)}",
                "content": out,
            })
    correct, missing = match_expect(task["expect"], final)
    clean = (not truncated) and max_out <= MAX_OUTPUT and peak <= BUDGET
    passed = bool(correct and clean and error is None and final != "")
    return {
        "task": task["id"], "draw": draw, "passed": passed, "correct": bool(correct),
        "missing": missing, "peak_tokens": peak, "total_prompt_tokens": total_prompt,
        "max_output_bytes": max_out, "truncated": truncated, "clean": clean,
        "skill_loaded": skill_loaded, "rounds": rounds, "error": error,
        "answer": final[:800], "trace": trace,
    }


def load_tasks(split: str) -> list[dict]:
    path = BENCH / f"tasks_{split}.json"
    tasks = json.loads(path.read_text(encoding="utf-8"))
    return tasks


def self_test() -> int:
    ensure_fixture()
    err = check_kit()
    if err:
        print(f"self-test: FAIL: {err}")
        return 1
    for split in ("dev", "heldout"):
        tasks = load_tasks(split)
        if not tasks:
            print(f"self-test: FAIL: no tasks in {split}")
            return 1
        for t in tasks:
            ok, _ = match_expect(t["expect"], t["sample_ok"])
            bad, _ = match_expect(t["expect"], "I don't know.")
            if not ok or bad:
                print(f"self-test: FAIL: matcher for {t['id']}")
                return 1
    ids = [t["id"] for split in ("dev", "heldout") for t in load_tasks(split)]
    if len(ids) != len(set(ids)):
        print("self-test: FAIL: duplicate task ids")
        return 1
    print(f"self-test: ok ({len(load_tasks('dev'))} dev, {len(load_tasks('heldout'))} heldout, fixture pinned)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--candidate", help="path to the skill markdown under test")
    ap.add_argument("--no-skill", action="store_true", help="baseline: no skill available")
    ap.add_argument("--split", choices=["dev", "heldout"], default="dev")
    ap.add_argument("--draws", type=int, default=DRAWS)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", help="comma-separated task ids (debugging)")
    ap.add_argument("--out", help="write the JSON results here")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.no_skill and not args.candidate:
        ap.error("give --candidate <skill.md> or --no-skill")
    kit_err = check_kit()
    if kit_err:
        print(f"Constraint violated: {kit_err}")
        print("recall_score: 0.0000")
        return 0
    ensure_fixture()
    skill = None
    if not args.no_skill:
        try:
            skill = parse_skill(Path(args.candidate).read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            print(f"Constraint violated: candidate rejected: {e}")
            print("recall_score: 0.0000")
            return 0
    tasks = load_tasks(args.split)
    if args.only:
        want = {x.strip() for x in args.only.split(",") if x.strip()}
        tasks = [t for t in tasks if t["id"] in want]
    system = build_system(skill)
    tools = tool_defs()
    jobs = [(t, d) for t in tasks for d in range(1, args.draws + 1)]
    results: list[dict] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = [ex.submit(run_trial, t, d, skill, system, tools) for t, d in jobs]
        for fut in futs:
            results.append(fut.result())
    passed = sum(1 for r in results if r["passed"])
    score = passed / len(results) if results else 0.0
    for r in results:
        print(
            f"{r['task']}#{r['draw']} {'PASS' if r['passed'] else 'FAIL'} "
            f"correct={int(r['correct'])} clean={int(r['clean'])} peak={r['peak_tokens']} "
            f"maxout={r['max_output_bytes']} trunc={int(r['truncated'])} rounds={r['rounds']} "
            f"skill={int(r['skill_loaded'])}"
            + (f" err={r['error'][:60]}" if r["error"] else "")
        )
    failed = [r for r in results if not r["passed"]]
    if failed:
        print("failures: " + "; ".join(
            f"{r['task']}#{r['draw']}("
            + ",".join(x for x in (
                "" if r["correct"] else f"missing:{r['missing']}",
                "" if r["peak_tokens"] <= BUDGET else f"peak>{BUDGET}",
                "" if r["max_output_bytes"] <= MAX_OUTPUT else f"out>{MAX_OUTPUT}",
                "truncated" if r["truncated"] else "",
                "error" if r["error"] else "",
                "no-answer" if not r["error"] and r["answer"] == "" else "",
            ) if x)
            + ")"
            for r in failed
        ))
    print(f"passed {passed}/{len(results)}")
    print(f"recall_score: {score:.4f}")
    if args.out:
        meta = {
            "model": MODEL, "split": args.split, "draws": args.draws,
            "candidate": "no-skill" if args.no_skill else args.candidate,
            "budget_tokens": BUDGET, "max_output_bytes": MAX_OUTPUT,
            "truncate_cap": TRUNCATE_CAP, "max_steps": MAX_STEPS,
        }
        Path(args.out).write_text(json.dumps(
            {"meta": meta, "recall_score": score, "passed": passed, "trials": len(results), "results": results},
            indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
