# plan/0113 ship: the null arm through one command

The selection returned **NO-SHIP**, so the incumbent null ships. The component's
default arm is null, and this run is the one-command acceptance on the reference
model.

```sh
/opt/repo/agentic-host/software/host-deep-research/main/target/x86_64-unknown-linux-musl/release/host-deep-research \
  run --task plan/0113-host-deep-research-ab/harness/smoke/task.json \
      --out /tmp/opencode/plan0113/ship-run \
      --opencode plan/0113-host-deep-research-ab/harness/.prefix/opencode \
      --arm null
```

The run is valid: a 10,016-character report, 5 ledger sources, a live receipt,
40 replies, 46 tool calls and 658.8 seconds, inside the 300000/100000/60/10800
caps. The contract result is in `ship-run/result.json`; the report, ledger,
fetch log, snapshots, receipt, replies and task are beside it. The shipped arm
is null, matching `selection/round-redo.json`'s NO-SHIP.

The component binary is the released v0.2.0 artifact at pin `734ca90`
(`d0bb24f345459f69356ab629a704f1abbb2d40124252a6a0b290bcba2e924cd3`), reproduced
by `host-lifecycle software --verify-build`. The component's third-party notice
and pins are in its own repository; this record holds the plan's ship evidence.

Fen was unavailable (qwen3.5-4b HTTP 500 upstream), so the weak-model
acceptance is a skip under
[call/0063](../../../../call/0063-the-fen-acceptance-records-an-endpoint-outage.md);
the untaught baseline is the selection's smoke null draw (5.714/16). The skip is
not a pass, and the ship does not claim one.
