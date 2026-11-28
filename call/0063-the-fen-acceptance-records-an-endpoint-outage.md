# call/0063: the Fen acceptance records an endpoint outage

- Status: accepted
- Scope: plan/0113, `host-deep-research`
- Date: 2026-11-28
- Relates: plan/0113, call/0062

## Context and problem

plan/0113's Fen acceptance requires the real Fen model, qwen3.5-4b, to run the
component's one command. On 2026-11-28 the router's qwen3.5-4b entries returned
HTTP 500 `upstream internal error` for every spelling tried (`qwen3.5-4b`,
`qwen-3.5-4b`, `qwen3.54b`, `qwen-3.54b`). The model is listed in
`/model/info`, so the failure is the upstream backend, not a missing route.

The component's command must still be exercised before the ship. The
reference model is available, and the selection round's null draw on the smoke
task is the untaught baseline.

## Decision

Record the Fen acceptance as a skip until the endpoint recovers. The ship
records the component's one-command run on the reference model and the
NO-SHIP verdict; the skip is not a pass, and a later Fen recovery can replace
it with a pass.

`harness/fen/acceptance.py` is the re-run path. It asks Fen for the single
command, executes it, validates the component's `result.json`, and records the
Fen baseline beside it. A later pass can replace the skip receipt with a done receipt.

## Consequences

The weak-model usability claim is unproven, and the operator's final accept
sees that gap by name. The component's command, contract, pins and
reproducible artifact are still exercised on the reference model, and the
NO-SHIP incumbent null stands. A later Fen recovery re-runs the acceptance
without changing the shipped arm.
