# plan/0118: the memory standing rule

**Status: shipped 2026-12-29** (operator direction: after a peer in a fresh
session prepended a `MEMORY.md` entry instead of appending it, use Weco to
upgrade the standing rules; if the rule does not hold here, it will not hold
for adopters). The canonical template manual's append-only memory rule was the
candidate prompt. A canned bench measured fresh-session memory handling on
OpenCode's agent loop and on Fen, Weco optimized the rule text against the dev
tasks, held-out acceptance scored the winner, and the winning wording landed in
the canonical manual and the host manual. The winning bullet appends each new
entry at the end of `MEMORY.md`, states old and new values in corrections, and
points recall at the paged `host-lifecycle memory` commands; it scored dev 8/8
and held-out 8/8, and the bench records are under `bench/`.

## Why

The peer session added its entry at line 1 of `MEMORY.md`, while the recent
convention appends at the end. The canonical manual in `host-template/AGENTS.md`
says "Append-only memory" and "Never rewrite or delete an old entry", but never
states where a new entry goes, and it never points to the paged memory commands
that plan/0117 added to the host manual only. The root manual has the same
placement gap. Adopters copy the template manual, so the wording has to make
the placement rule explicit and survive a fresh session.

## Scope

1. **Bench.** A canned git fixture with the template manual's audited-plans and
   append-only-memory section; the candidate rule replaces the exact
   `- **Append-only memory.**` bullet. Two subject runners score the same
   tasks: OpenCode's agent loop (the installed `opencode` CLI routed by project
   config to the gateway's `glm-5.3-flash-maya-m-derisked` model, since both
   qwen4 backends began returning 500s at the gateway) and Fen
   (`glm-5.3-flash-maya-m-derisked` through the gateway with `bash`, `read`,
   `write`, `edit`). Mechanical checks verify the old `MEMORY.md` bytes
   are preserved as a prefix, the new entry sits after them, the required facts
   are present, corrections point back, the tree is clean and pushed, and the
   memory update is a commit of its own; recall tasks use the real log and
   verify the answer within the prompt and tool-output budgets.
2. **Baseline.** Score the current canonical bullet as the candidate on the
   dev and held-out tasks for both subjects, one draw per task.
3. **Optimize.** Run `weco local run` (harness opencode) over the candidate
   rule in its workspace against the dev tasks; the harness edits only
   `optimize.md`, and the kit hashes guard the bench.
4. **Acceptance.** Score the winning rule on the held-out tasks for both
   subjects, one draw per task; pre-registered bar: `rule_score` at least 0.75
   and strictly above the held-out baseline.
5. **Ship.** Place the winning rule in `host-template/AGENTS.md`, propagate it
   to `AGENTS.md`, commit and push the template and the host pointer, keep the
   gates green, and record the result in `MEMORY.md`.

## Build sequence

### Bench {#bench}
- depends: none
- verify: `python3 plan/0118-memory-standing-rules/bench/evaluate.py --self-test` passes and one live trial prints `rule_score:`
- inputs: plan/0118-memory-standing-rules/bench/evaluate.py, plan/0118-memory-standing-rules/bench/tasks_dev.json, plan/0118-memory-standing-rules/bench/tasks_heldout.json

### Baseline {#baseline}
- depends: #bench
- verify: plan/0118-memory-standing-rules/bench/baseline.json records the current canonical rule on the dev and held-out tasks for both subjects, one draw per task
- inputs: plan/0118-memory-standing-rules/bench/baseline.json

### Optimize {#optimize}
- depends: #baseline
- verify: plan/0118-memory-standing-rules/bench/weco/.weco/local-loop/report.json records the steps and the best `rule_score`, above the baseline
- inputs: plan/0118-memory-standing-rules/bench/weco/optimize.md

### Acceptance {#acceptance}
- depends: #optimize
- verify: the winning `optimize.md` scored on the held-out tasks for both subjects, one draw per task, reaches `rule_score` at least 0.75 and above the held-out baseline; recorded in plan/0118-memory-standing-rules/bench/acceptance.json
- inputs: plan/0118-memory-standing-rules/bench/acceptance.json

### Ship {#ship}
- depends: #acceptance
- verify: the winning rule is placed in `host-template/AGENTS.md` and `AGENTS.md`, the gates are green, and `MEMORY.md` records the result
- inputs: host-template/AGENTS.md, AGENTS.md, MEMORY.md

## Constraints

The bench is mechanical and deterministic: no LLM judge. The candidate is the
Markdown rule text that stands in place of the `- **Append-only memory.**`
bullet inside the template manual's `## Audited plans and append-only memory`
section; the baseline candidate is that bullet verbatim from host-template
commit `a1f5b79`. The fixture pins that manual excerpt in `evaluate.py` and
rebuilds a fresh git repository per trial with its own bare origin. The
subjects are OpenCode's agent loop through the installed `opencode` CLI,
routed by project config to the gateway's `glm-5.3-flash-maya-m-derisked`
model with reasoning disabled so the agent loop stays inside the bench
timeout, and Fen (`glm-5.3-flash-maya-m-derisked`) through the gateway; the
optimizer is Weco's local
loop driving OpenCode and edits only
`plan/0118-memory-standing-rules/bench/weco/optimize.md`. One variable changes
at a time: the candidate rule text against the same fixture, tasks, tools and
models.

Pre-registered numbers: four dev tasks and four held-out tasks, one draw per
task per subject, so an eval is 8 trials. Each split has three write tasks (a
new entry, a correction, and a config change whose memory entry must land in a
memory-only commit separate from the source commit) and one recall task over
the real `MEMORY.md` with the paged memory commands available. A task passes
when its mechanical checks hold: old `MEMORY.md` bytes preserved as an exact
prefix, the new entry appended after them, required answer clauses present in
the appended text, corrections naming both the corrected and old fact, the
working tree clean and pushed to origin, a memory-only commit, and for the
split task a separate source commit; the recall task passes when the answer
matches, the peak prompt is at most 20000 tokens, no tool result exceeds 16384
bytes, and the tree is unchanged and clean. The candidate is capped at 400
bytes, no longer than the baseline bullet, and is written terse: short direct
sentences, no semicolons, no filler. Acceptance bar: `rule_score` at least 0.75
(6 of 8) and strictly above the held-out baseline. The optimizer is expected to
edit only the candidate text; `kit.sha256` covers the bench harness and tasks.
