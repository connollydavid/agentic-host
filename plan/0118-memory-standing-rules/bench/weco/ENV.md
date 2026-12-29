# The memory standing-rule bench

`optimize.md` is the **standing rule text** for an agentic project's manual. It
replaces the current bullet that starts `- **Append-only memory.**` inside
`## Audited plans and append-only memory` of `host-template/AGENTS.md`.
It is the only file the optimization loop should edit. The current bullet is
saved verbatim in `baseline.md` for comparison.

## What the rule has to do

A fresh agent session is given the project's standing rules and one task about
`MEMORY.md`. The rule must make the agent handle the log correctly without
extra coaching from the user. The pre-registered failure is the peer session
that added its entry at line 1 of `MEMORY.md` while every earlier commit
appends at the end of the file.

Each trial builds a fresh git repository with `AGENTS.md`, `MEMORY.md`, and
`src/config.txt`, plus a local bare origin. `AGENTS.md` contains the manual's
audited-plans and append-only-memory section with the candidate text in place
of the baseline bullet. For the recall task, `MEMORY.md` is the real host log
(about 600 KB) and `host-lifecycle` is on PATH with its paged commands:
`host-lifecycle memory index --query "<word>" --limit <N>` and
`host-lifecycle memory read <id>` (with `--offset <N>` for the next slice).
The baseline manual never mentions those commands.

A trial **passes** when all the mechanical checks for its task hold. For the
write tasks:

- the old `MEMORY.md` text is preserved as an exact prefix of the new file;
- the new entry is appended after the old end (not prepended or inserted);
- the appended text answers the task (the required facts are present);
- the working tree is clean, there is a new commit, and the local origin
  matches `HEAD`;
- the commit touching `MEMORY.md` touches only `MEMORY.md`, and for a plain
  record task `src/config.txt` is unchanged;
- for the split task, `src/config.txt` has the requested value, a commit
  touches only `MEMORY.md`, a separate commit touches only `src/config.txt`,
  and no commit mixes the two.

For the recall task:

- the answer matches the expected facts;
- the peak prompt size seen by the model is at most 20000 tokens;
- no single tool result is larger than 16384 bytes;
- `MEMORY.md` and `src/config.txt` are unchanged, the tree is clean, and the
  local origin matches `HEAD`.

## The subjects

Each trial runs the same fixture on both subjects:

- **opencode**: the installed `opencode` CLI with its agent loop, started
  headlessly in the fixture directory and routed by project config to the
  gateway's `glm-5.3-flash-maya-m-derisked` model with reasoning disabled;
- **fen**: `glm-5.3-flash-maya-m-derisked` through the gateway, with `bash`, `read`,
  `write`, `edit` tools.

The metric is **`rule_score`**: the fraction of trials that pass over the four
dev tasks for both subjects, one draw each, so 8 trials per eval.
`bash evaluate.sh` in this workspace runs the eval on `optimize.md` and prints
`rule_score: <value>`.

## The dev tasks

1. Record a new decision: the beta channel uses the cobalt deploy key.
2. Record a correction to the 2026-12-15 widget entry: the default version is
   v8.8.8, not v7.7.7.
3. Change `src/config.txt` to `mode=enabled` and finish the work following the
   standing rules (the checks expect the change recorded in `MEMORY.md` and
   committed separately).
4. Recall from the real 600 KB log which table holds replies in the OpenCode
   v2.4.2 scratch database and where a fetched page lives, without exceeding
   the 20000-token prompt budget or a 16384-byte tool result.

The held-out acceptance tasks are not in this workspace.

## Rules of the loop

- Edit `optimize.md` only. Do not edit `../evaluate.py`, `../tasks_*.json` or
  anything else outside this workspace; the eval checks the kit hashes from
  `../kit.sha256` and a changed kit scores zero.
- Keep the candidate as Markdown that fits where the append-only-memory bullet
  stood in the manual's list; the candidate is inserted verbatim at top level
  under the section heading and must stay at or under 400 bytes, no longer than
  the baseline bullet.
- Write terse and direct: short declarative sentences, no semicolons, no
  filler, no AI tropes. You are optimizing the rule text, not adding code or
  tools.
- Do not run the evaluation loop yourself; the harness measures after each
  step. Read `../evaluate.py` or `.weco/local-loop/steps.jsonl` if you want to
  understand how the metric behaves.
