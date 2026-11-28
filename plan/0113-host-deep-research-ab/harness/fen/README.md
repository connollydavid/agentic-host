# plan/0113 Fen acceptance: the weak model runs the component's one command

The acceptance asks the real Fen, qwen3.5-4b, to read the component README, see
the task and the exact paths, and return the single command. The command runs
`host-deep-research` on the reference model; the component's `result.json` is
the acceptance. The same model answers the task without the component's
guidance as the baseline.

```sh
cd plan/0113-host-deep-research-ab/harness/fen
python3 acceptance.py
```

`acceptance.py` writes `fen-acceptance.json` and `fen-baseline.md`. It refuses
a command that does not name the component binary, runs the command without a
shell, and validates the component's result.

## The 2026-11-28 outage

The router's qwen3.5-4b entries returned HTTP 500 `upstream internal error` for
every spelling tried (`qwen3.5-4b`, `qwen-3.5-4b`, `qwen3.54b`,
`qwen-3.54b`). The model is listed in `/model/info`, so the failure is the
upstream backend. The task is recorded as a skip under
[call/0063](../../../../call/0063-the-fen-acceptance-records-an-endpoint-outage.md);
the ship records the component's one-command run on the reference model and
the smoke null draw as the untaught baseline. The skip is not a pass; a later
Fen recovery runs this script and can replace it with a pass.

`--skip-fen` runs the script's harness check with a template command and no
model call; it is not the acceptance.
