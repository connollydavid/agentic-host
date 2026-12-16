# plan/0116: memory paging

**Status: cut 2026-12-05, in build; halted 2026-12-05** (operator direction: run
the Fen acceptance now, and build memory paging appropriately). The 64k serving
envelope makes the repo `MEMORY.md` unreadable whole: 606 KB is roughly 150k
tokens. This milestone gives the memory tools a window-bounded recall path:
an index, a bounded page, a stable cursor, and a stop when the answer is in
hand.; complete 2026-12-16, acceptance owed

**Halted mid-run, resumed 2026-12-16.** The paging code is built in the
`host-lifecycle` worktree and the tests are green. The design probe was cut
short at the halt: probe two passed two of two, probe three passed its first
draw, and probe one failed one of its two and forced the `query` filter and the
description changes. The owed draws and the acceptance on the built surface ran
on 2026-12-16, and every state passed two of two.
[fen-acceptance.md](fen-acceptance.md) records every prompt and answer.

The resumed build found two defects on this host's own log and fixed them.
The index cut entries only at bullets, so every headed section and dated
paragraph padded the bullet above it: one summary ran to 66 KB, and 494 of
703 entries were undated. A heading or a dated line now starts an entry, and
an undated bullet takes the date of its heading: 896 entries, 58 undated, the
largest 19 KB. The MCP tools also rendered through their own copies of the
CLI's code and had already drifted (an `<id>@<offset>` cursor paged on the CLI
and failed over MCP); both faces now print through the same two functions. A
third trap closed with them: `memory index <dir>` dropped the directory and
read the working directory, so inside a component worktree it answered with
that component's own log; the directory is `--dir` alone and a positional one
is refused.
The acceptance kit is [fen-program.py](fen-program.py), built from the binary's
own output. The two code steps carry their receipts (373 unit and 41
integration tests at worktree commit `9e48ea6`). The first attempt at the owed
draws met a closed channel: the gateway accepted the bearer and its upstream to
the 4B failed authentication.

**Fen's model moved (operator direction, 2026-12-16).** The rope box now
serves `qwen4-35b-a3b-compact` in place of `qwen3.5-4b`, and the owed draws and
the acceptance run there. No card parameter set is recorded for this model, so
the request carries none and the box's own defaults apply, with thinking on as
the server has it. This is a stronger model than the one the probe was cut
against: a pass shows the contract is legible to Fen as served today, not that
a four-billion-parameter agent chooses the bounded path.

**Complete 2026-12-16.** The paging ships as host-lifecycle v0.67.0, released
through the tool-carried sequence with this plan's Record step as its
authorization, re-pinned in `.host-software` with the template's two pins moved
in the same cascade. The published Linux asset, the worktree build and the
recorded pin carry one hash.

The cast convened on the semantic acceptance and on the Fen realization on
2026-12-16: [cast-convening.md](cast-convening.md) records the four voting
seats' ballots and the tally. Both questions came back 4-0 — accept, and Option
B for `cast/fen.md` — with the weak-model demonstration named owed until a
weaker serving returns.

## Why

The MCP memory tools return whole entries and have no index. The repo log is
append-only and grows, so a recall read that works at one size eventually
exceeds the model's window. A weak agent needs the contract to make the
bounded choice for it: list summaries, read one entry or one page, stop when
answered. The same functions serve the CLI and the MCP surface, so tools and
MCP cannot drift apart.

## Scope

1. **Probe.** The real Fen model is shown the proposed contract and must
   choose the index, the bounded page, and the stop, two draws per state.
2. **Store.** The repo log gains an entry index and byte-bounded pages with a
   stable cursor; the per-user store gains paged summaries and slice reads.
   Pages are UTF-8 boundary safe and carry `next` and `truncated`. As built,
   truncation is carried by the continuation itself: a cut entry names its next
   offset, and a page walk names its next cursor. A repo entry starts at a
   bullet, a dated line, or a heading.
3. **CLI.** `host-lifecycle memory index|read` exposes the same paging.
4. **MCP.** `memory_list` gains `source`, `limit` and `cursor`;
   `memory_read` gains `source`, `id`, `offset` and `limit`. The tool
   descriptions name the paging means, not only the outcome. As built,
   `memory_list` also takes `query` (forced by probe one), and the repo log is
   the default source on both faces, because this host carries no per-user
   store and an index that defaults to an absent tier answers with nothing.
5. **Acceptance.** The real model reads the built surface and picks the same
   path; the tests and the component README carry the contract.

## Build sequence

### Probe {#probe}
- depends: none
- verify: [fen-acceptance.md](fen-acceptance.md) records two draws per state, the prompt and the verbatim answer; every state passes two of two on the proposed contract, or the failing state names the change it forced
- inputs: plan/0116-memory-paging/fen-acceptance.md

### Paging primitives {#paging-primitives}
- depends: #probe
- verify: unit tests cover an exact-cap page, a UTF-8 boundary, the `next` cursor at the end, an empty store, a stale cursor, and a summary list that reads no entry body; `cargo test` in `software/host-lifecycle/main` is green
- inputs: software/host-lifecycle/main/src/memory.rs

### Tool and MCP surface {#tool-and-mcp-surface}
- depends: #paging-primitives
- verify: `host-lifecycle memory index --limit 2` on this tree returns two summaries and a `next` cursor; the MCP `memory_list` and `memory_read` call the same functions; `cargo test` is green and the tool count is unchanged
- inputs: software/host-lifecycle/main/src/memory.rs, software/host-lifecycle/main/src/mcp.rs, software/host-lifecycle/main/src/main.rs

### Acceptance {#acceptance}
- depends: #tool-and-mcp-surface
- verify: the built binary's tool descriptions and a real paged response carry the same three decisions; the real Fen model passes two of two per state, recorded in the acceptance file
- inputs: software/host-lifecycle/main, plan/0116-memory-paging/fen-acceptance.md

### Record {#record}
- depends: #acceptance
- verify: the component README documents the paging contract; `PLAN.md` carries the row; `MEMORY.md` records the result; `host-lifecycle validate plan/`, `host-lifecycle book --check .` and `host-lifecycle software --check .` are green
- inputs: PLAN.md, MEMORY.md, software/host-lifecycle/main/README.md

## Constraints

The page cap is bytes, not tokens, so no tokenizer enters the binary; the
default page is 8 KiB and the maximum 32 KiB. A cursor is stable across the
append-only prepend at the head: the repo index is addressed from the tail,
where old entries never move, and a missing cursor returns a named stale-cursor
error with the re-index remedy. No page splits a UTF-8 code point. As built, an
entry's id is a hash of its first line rather than a position from the tail,
because this log also grows at the tail (the 2026-12-16 entry landed there);
the id holds through either growth.

The MCP protocol revision is out of scope here. This milestone builds the
paging the tool surface needs in either revision; the standing-rules call owns
the protocol decision.
