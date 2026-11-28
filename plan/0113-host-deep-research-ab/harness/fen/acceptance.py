#!/usr/bin/env python3
"""The plan/0113 Fen acceptance: a weak model runs the component's one command.

Fen (qwen3.5-4b) sees the component README, the task and the exact paths, and
returns the single command. The command runs the component on the reference
model; the contract result is the acceptance. The same model answers the task
without the component's guidance as the baseline. Both records are written to
`fen-acceptance.json`; the component's result must validate.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
HARNESS = HERE.parent
REPO = HERE.parents[3]
COMPONENT = REPO / "software" / "host-deep-research" / "main"
BINARY = COMPONENT / "target" / "x86_64-unknown-linux-musl" / "release" / "host-deep-research"
README = COMPONENT / "README.md"
TASK = HARNESS / "smoke" / "task.json"
OPENCODE = HARNESS / ".prefix" / "opencode"
OUT = Path("/tmp/opencode/plan0113/fen/out")
PROVIDER = "api.d07yx58.net"
MODEL = "qwen3.5-4b"
BEARER_ENV = "ROPE_BEARER"
RESULT = HERE / "fen-acceptance.json"


def fail(message: str) -> None:
    raise SystemExit(message)


def ask(messages: list[dict]) -> str:
    bearer = os.environ.get(BEARER_ENV)
    if not bearer:
        fail(f"{BEARER_ENV} is unset; cannot call Fen")
    request = urllib.request.Request(
        f"https://{PROVIDER}/v1/chat/completions",
        data=json.dumps(
            {"model": MODEL, "messages": messages, "temperature": 0, "max_tokens": 800}
        ).encode(),
        headers={
            "Authorization": f"Bearer {bearer}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        payload = json.load(response)
    try:
        return payload["choices"][0]["message"]["content"]
    except (KeyError, IndexError) as error:
        fail(f"Fen returned no message: {error}: {json.dumps(payload)[:400]}")


def command_from(reply: str) -> list[str]:
    for line in reply.splitlines():
        candidate = line.strip().strip("`").strip()
        if "host-deep-research" in candidate and " run " in candidate and "--task" in candidate:
            return shlex.split(candidate)
    fail("Fen returned no host-deep-research run command:\n" + reply)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(RESULT))
    parser.add_argument("--skip-fen", action="store_true", help="use the template command for a harness check")
    args = parser.parse_args(argv)
    if not BINARY.is_file():
        fail(f"the component binary is absent at {BINARY}; run host-lifecycle software --verify-build")
    if not README.is_file():
        fail(f"the component README is absent at {README}")
    task = json.loads(TASK.read_text())
    question = task["question"]
    paths = (
        f"binary: {BINARY}\n"
        f"task: {TASK}\n"
        f"opencode: {OPENCODE}\n"
        f"out: {OUT}\n"
    )
    guidance = (
        "You are Fen, a small model. You have a command-line deep-research component. "
        "Read its README, then return ONLY the single shell command that runs the task. "
        "Use the exact paths given, and include --arm null.\n\n"
        f"Paths:\n{paths}\nREADME:\n{README.read_text()}\n"
    )
    baseline_prompt = (
        "You are Fen, a small model. Answer the question in a short Markdown report with sources. "
        f"Question: {question}\n"
    )
    if args.skip_fen:
        command = [
            str(BINARY),
            "run",
            "--task",
            str(TASK),
            "--out",
            str(OUT),
            "--opencode",
            str(OPENCODE),
            "--arm",
            "null",
        ]
        fen_command = " ".join(shlex.quote(part) for part in command)
        fen_baseline = ""
    else:
        reply = ask(
            [
                {"role": "system", "content": guidance},
                {"role": "user", "content": f"Run the task: {question}"},
            ]
        )
        command = command_from(reply)
        fen_command = " ".join(shlex.quote(part) for part in command)
        fen_baseline = ask(
            [
                {"role": "system", "content": baseline_prompt},
                {"role": "user", "content": question},
            ]
        )
    if command[0] != str(BINARY):
        fail(f"Fen named {command[0]!r}, not the component binary {BINARY}")
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(command, capture_output=True, text=True, timeout=1800)
    result_path = OUT / "result.json"
    result = json.loads(result_path.read_text()) if result_path.is_file() else {}
    baseline_path = HERE / "fen-baseline.md"
    baseline_path.write_text(fen_baseline + "\n")
    record = {
        "recorded": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "model": MODEL,
        "provider": PROVIDER,
        "task": task["key"],
        "command": fen_command,
        "command_exit": completed.returncode,
        "command_stdout_tail": completed.stdout[-2000:],
        "command_stderr_tail": completed.stderr[-2000:],
        "component_valid": bool(result.get("valid")),
        "component_result": result,
        "baseline": str(baseline_path),
        "baseline_chars": len(fen_baseline),
        "criteria": {
            "command_completed": completed.returncode == 0,
            "contract_valid": bool(result.get("valid")),
            "baseline_recorded": bool(fen_baseline.strip()) or args.skip_fen,
        },
    }
    record["passed"] = all(record["criteria"].values())
    Path(args.out).write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2)[-3000:])
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
