# plan/0117: the memory-recall prompt

**Status: shipped 2026-12-17** (operator direction: update the prompts so the
memory log stays out of the context window idiomatically within OpenCode; use
Fen and a canned environment with Weco). plan/0116 gave the memory tools a
paged path; this milestone finds and ships the prompt text that makes an agent
reach for it instead of pulling the whole `MEMORY.md`. The winning
`memory-recall` skill ships with host-lifecycle v0.68.0 and is linked under
`.claude/skills/`; the manual's memory section points to it. The benchmark
records are under `bench/`.

## Why

`MEMORY.md` is about 600 KiB, roughly 154k tokens at the four-bytes-per-token
rule. The paged path exists in host-lifecycle v0.67.0 (an index, a bounded
read, a stop) and the MCP tool descriptions name it, but the OpenCode surface
in this host does not carry the contract where an agent reads its
instructions: the always-loaded manual's memory section does not name the paged
path, no skill teaches it, and the host-lifecycle MCP server is not registered
in OpenCode's config. An agent can still pull the whole log in through `read`
or `bash`.

## Scope

1. **Bench.** A canned environment and a mechanical eval for Fen
   (`qwen4-35b-a3b-compact`): a fixture project with a pinned copy of the real
   `MEMORY.md` and manual, an OpenCode-like tool surface (`bash`, `read`,
   `grep`, `skill`), recall tasks with mechanically checkable answers, and a
   metric that fails a trial for a wrong answer, a peak prompt over budget, or
   a truncated tool output.
2. **Baseline.** Measure the current state (manual only, no memory skill) on
   the dev and held-out tasks.
3. **Optimize.** Run `weco local run` (harness opencode) over the skill
   candidate (`optimize.md`) against the dev tasks, with the held-out tasks
   outside the optimizer's workspace.
4. **Acceptance.** Score the winning candidate on the held-out tasks, two
   draws each, against the held-out baseline; pre-registered bar:
   `recall_score` at least 0.875 (7 of 8 trials) and above the baseline.
5. **Ship.** Place the winning prompt where OpenCode reads it (the `memory`
   skill shipped with host-lifecycle, the manual pointer, and the OpenCode
   registration decision), record the result, and leave the operator the
   acceptance.

## Build sequence

### Bench {#bench}
- depends: none
- verify: `python3 plan/0117-memory-recall-prompt/bench/evaluate.py --self-test` passes and one live trial prints `recall_score:`
- inputs: plan/0117-memory-recall-prompt/bench/evaluate.py, plan/0117-memory-recall-prompt/bench/tasks_dev.json, plan/0117-memory-recall-prompt/bench/tasks_heldout.json

### Baseline {#baseline}
- depends: #bench
- verify: plan/0117-memory-recall-prompt/bench/baseline.json records the no-skill baseline on the dev and held-out tasks, two draws per task
- inputs: plan/0117-memory-recall-prompt/bench/baseline.json

### Optimize {#optimize}
- depends: #baseline
- verify: plan/0117-memory-recall-prompt/bench/weco/.weco/local-loop/report.json records the steps and the best `recall_score`, above the baseline
- inputs: plan/0117-memory-recall-prompt/bench/weco/optimize.md

### Acceptance {#acceptance}
- depends: #optimize
- verify: the winning `optimize.md` scored on the held-out tasks, two draws each, reaches `recall_score` at least 0.875 and above the held-out baseline; recorded in plan/0117-memory-recall-prompt/bench/acceptance.json
- inputs: plan/0117-memory-recall-prompt/bench/acceptance.json

### Ship {#ship}
- depends: #acceptance
- verify: the winning prompt is placed in its OpenCode surface, the gates are green, and `MEMORY.md` records the result
- inputs: software/host-lifecycle/main/skills, AGENTS.md, MEMORY.md

## Constraints

The canned environment is mechanical and deterministic: no LLM judge, two draws
per task in baseline and acceptance, the subject is Fen
(`qwen4-35b-a3b-compact`) through the gateway with the server's defaults and
thinking on. The optimizer is Weco's local loop driving OpenCode
(`glm-5.3-flash`, the configured default after the 2026-12-17 gateway cutover;
the earlier `qwen3.8-flash-next` name is no longer served), editing only the
candidate prompt in its workspace;
the eval harness, fixture and held-out tasks live outside that workspace and
are hash-checked in `bench/kit.sha256`. The fixture pins the real host
`MEMORY.md` and `AGENTS.md` at commit `650cc9a88` (blobs `d0537c83…` and
`85dcf9de…`) and lives at `/tmp/opencode/memory-recall-fixture`, rebuilt from
those blobs by `evaluate.py` and blob-hash checked. One variable changes at a
time: the candidate skill against the same fixture, tools, tasks and budget.
The metric is outcome-based (the log stays out of context and the answer is
right); it does not forbid a bounded grep.

Pre-registered numbers: a trial passes when the answer matches the task's
expected clauses, the peak prompt is at most 20000 tokens, no single tool
result is larger than 16384 bytes (the tool cap is 32768 bytes and a truncated
output fails), and the answer arrives within 8 tool rounds. Two draws per task;
seven dev tasks and four held-out tasks, so an eval is 14 dev trials and the
held-out acceptance is 8 trials. Acceptance bar: `recall_score` at least 0.875
(7 of 8) and strictly above the no-skill baseline on the same tasks. One live
trial measured about 2.5 to 4 minutes on the box, which appears to serialize
parallel calls; the eval's `--workers` parallelism is set but does not buy
wall time while that holds.
