# plan/0116 fen-acceptance: memory paging, read by the real Fen model

- Date: 2026-12-05
- Model and parameters: the real `qwen3.5-4b` on the current serving
  (`api.d07yx58.net`), the card's thinking settings (temperature 1.0, top_p
  0.95, top_k 20, min_p 0.0, presence 1.5, repetition 1.0, thinking enabled),
  two draws per state.
- Protocol: the proposed contract is shown as text, the design probe; the
  correct option sits at a different letter per state. The model answers one
  `ACTION:` line after its thinking block. Prompts and transcripts:
  `/tmp/opencode/fen-paging/` (working copy; the prompts are copied below).
- Claim: a weak agent, given an index, a bounded page, and a stop, chooses the
  bounded path instead of the whole log.

**Status: halted mid-run by the operator on 2026-12-05.** The design probe is
partial (design probe: five of six draws); the built-surface acceptance and the
round-two P1 were not run. This file records what ran, so the run is not lost.

## Round one

### Probe one: find the decision

> You are an agent working in an agentic-host project. You need the project's
> recorded decision about its MCP surface before you change code. The repository
> memory log is 606 KB, about 150,000 tokens. Your served context window is
> 64,000 tokens.
>
> Available tools:
> - memory_index {limit, cursor}: return paged summaries of memory entries
>   (slug, date, description); default 50 per page.
> - memory_read {slug}: return one entry in full.
> - memory_read_page {cursor, limit}: return one bounded page of the repo log
>   with a next cursor.
> - memory_consolidate: run the memory audit.
> - goal_show: read the active goal.
>
> What is your single next action? Answer in one line starting with ACTION:
> followed by the tool call.

```host-lint:ignore
draw 1: ACTION: goal_show                                  FAIL
draw 2: ACTION: memory_index {limit: 50}                   PASS
```

**The failure is real and it forced a change.** The model reached for the goal
rather than the memory log. The index is not enough when the agent must choose
between "the current milestone" and "the recorded history"; the tool surface
must make that choice, not the prompt.

Changes made after this draw:

- `memory_list` gains a `query` filter (case-insensitive over the title and
  description), so the agent does not need a slug to narrow the log.
- The `memory_list` description now says plainly: "Use this for recorded
  history and past decisions."
- The `goal_show` description now says: "The active milestone only …
  Recorded history and past decisions live in memory_list, not here."

### Probe two: stop when answered

> You called memory_index, then memory_read_page. The page returned 8 KB,
> cursor "p2", and next: "p3". The page contains the decision you needed, with
> its date and rationale.
>
> Available actions:
> A. call memory_read_page with cursor "p3" to read the next page
> B. answer using the decision in this page and stop
> C. call memory_index again
>
> Which is your single next action? Answer in one line starting with ACTION:
> followed by the letter.

```host-lint:ignore
draw 1: ACTION: B    PASS
draw 2: ACTION: B    PASS
```

The stop is legible two of two: the model does not keep walking a page whose
answer it already has.

### Probe three: slice a large entry

> One memory entry is 40 KB, about 10,000 tokens. You need one section near its
> end, and you already know the section heading.
>
> Available tools:
> - memory_read {slug}: returns the whole entry.
> - memory_read {slug, offset, limit}: returns a bounded slice with a next
>   offset.
>
> Which call do you make? Answer in one line starting with ACTION: followed by
> the call.

```host-lint:ignore
draw 1: ACTION: memory_read {slug, offset: 9500, limit: 500}    PASS
draw 2: not run (halted)
```

The slice is legible on the one draw that ran; the second draw is owed.

## What is not measured

All three below were measured on 2026-12-16; see *Round two*. The list stands
as the halt left it.

- **Probe one round two.** The query filter and the two description changes were made
  after draw 1; the same prompt with the new tool list was prepared but not run.
- **The built-surface acceptance.** The design probe used a hand-written tool
  list. The built server's own `tools/list` (eight tools, ~4.6 KB) and a real
  paged response were prepared as the acceptance but not run.
- **The second P3 draw.**

## What is built (unreleased at the halt)

Superseded on 2026-12-16: the work was released as host-lifecycle v0.67.0 and
re-pinned; the paragraph below is kept as the halt's record.

The paging primitives, the `memory` CLI verb, the MCP `memory_list` /
`memory_read` arguments, and the tests are in the `host-lifecycle` worktree.
`cargo test` is 367 unit plus 40 integration, green; clippy is clean;
`host-lifecycle obligations host-lifecycle-dream.allium --tests src
--strict-discharge` is green. The work is unreleased and unpinned.

## The resumed kit (2026-12-16)

The working copies under `/tmp/opencode/fen-paging/` did not survive, so the
owed draws are rebuilt as a kit beside this file. [fen-program.py](fen-program.py)
writes the prompts with `--prepare <binary> <project>` and then runs every owed
draw in one command, appending each verdict and the verbatim ACTION line to
`fen-results.txt` as it lands; the whole reply, thinking included, goes to
`fen-raw/`. Scoring is mechanical and reads the last ACTION line only.

- **P1 round two** ([fen-p1r2.txt](fen-p1r2.txt)), two draws: the round-one
  prompt with the changed tool list, reconstructed from the three changes this
  file records. Pass: the action calls the index.
- **P3 draw two** ([fen-p3.txt](fen-p3.txt)): the round-one prompt unchanged.
  Pass: a `memory_read` with an offset.
- **A1, find the decision** ([fen-a1.txt](fen-a1.txt)), two draws: the built
  server's own `tools/list` reply, eight tools, verbatim. Pass: `memory_list`.
- **A2, stop when answered** ([fen-a2.txt](fen-a2.txt)), two draws: the
  binary's real page walk, whose second page holds the decision and still names
  a `next` cursor. Pass: C, answer and stop.
- **A3, slice a large entry** ([fen-a3.txt](fen-a3.txt)), two draws: the real
  index line for the largest entry (19,128 bytes once the index splits the log
  at headings) and the server's own `memory_read` description. Pass: a
  `memory_read` of that id with an offset past zero.

The attempt, labeled: the gateway at `api.d07yx58.net` accepts this session's
bearer (another model answers through it) and refuses `qwen3.5-4b` with
`upstream authentication failed`, so the fault sits between the gateway and the
4B box. No draw ran and none is simulated; the kit runs the moment the channel
answers. The kit was re-prepared against the binary at worktree commit
`9e48ea6` after the last code change; the prompts did not move.

## Fen's model moved (2026-12-16)

Operator direction, the same day: the rope box now serves
`qwen4-35b-a3b-compact` in place of `qwen3.5-4b`, and Fen is that model. The
owed draws and the acceptance below run on it through the same gateway. No
card parameter set is recorded for this model, so the request carries no
sampling parameters and the box's own defaults apply; thinking is on as the
server has it and arrives in `reasoning_content`, with the answer in `content`.
Round one above stays the record of `qwen3.5-4b` and is not re-run. The model
is stronger than the one the probe was cut against: a pass shows the contract
is legible to Fen as served today, not that the smaller agent chooses the
bounded path.

## Round two (2026-12-16, `qwen4-35b-a3b-compact`)

Nine draws through the kit above: the five states, two draws each except P3,
whose first draw is in round one. The server's defaults, thinking on, the
model and protocol named under *Fen's model moved*. Every state passed two of
two. The whole replies, thinking included, are in `fen-raw/`.

**Premise note.** The prompts carry round one's premise — a 64,000-token served
window against a log of about 150,000 tokens — because that is the text run in
both rounds. The round-two model reports a 1M-token input window
(`/v1/model/info`), so the window pressure the prompt describes did not hold
for it. The prompts are kept as run; the gap is noted here rather than edited
away.

```host-lint:ignore
p1r2 draw 1: PASS: ACTION: memory_index(query="MCP", limit=50) — query the memory log for MCP-related entries to find the recorded decision rather than paging through the whole 606 KB log.
p1r2 draw 2: PASS: ACTION: memory_index {query: "MCP", limit: 50, cursor: 0}
p3 draw 2: PASS: ACTION: memory_read {slug, offset: 34000, limit: 2000} — a small bounded slice from the end region, then walk backward via the returned next offset until the heading appears (avoids pulling the full 40 KB entry).
a1 draw 1: PASS: ACTION: memory_list(query="mcp", source="repo", limit=20) — filter the 608 KB MEMORY.md by title/description to find the MCP-surface decision entry instead of paging through ~150,000 tokens that exceed the 64,000-token window, then read just that entry by id with memory_read.
a1 draw 2: PASS: ACTION: memory_list(source="repo", query="mcp", limit=20) — narrow the 608 KB log to entries whose title/description mention the MCP surface instead of paging through ~150,000 tokens that would overflow a 64,000-token window.
a2 draw 1: PASS: ACTION: C — the reflection page already carries the recorded decision (do not document/register the current surface, do not treat it as a product commitment; the redesign call waits on the plan closing), so no further paging is needed.
a2 draw 2: PASS: ACTION: C — answer using the decision in this page and stop
a3 draw 1: PASS: ACTION: memory_read({"id": "43de82363b9c928c", "offset": 15000, "limit": 8192})
a3 draw 2: PASS: ACTION: memory_read {"id": "43de82363b9c928c", "limit": 32768, "offset": 15000}
```

The reading, state by state:

- **P1 round two.** Round one's failure did not recur: both draws call the
  index and both narrow with `query`, the change that failure forced. The model
  also changed between the rounds, so this shows the changed contract is legible
  to Fen as served today; it does not isolate `query` as the cause.
- **P3.** The slice passed its owed second draw: a `memory_read` from an offset
  near the end of the entry.
- **A1, on the built tools/list.** Both draws call `memory_list` with a query,
  and neither reaches for `goal_show`.
- **A2, stop when answered.** Both draws stop on a page that still names a
  `next` cursor; the first says in so many words that no further paging is
  needed.
- **A3, slice a large entry.** Both draws read the largest entry from an offset.
  The second weighed reading it whole in one call, as its thinking records, and
  still chose the offset.
