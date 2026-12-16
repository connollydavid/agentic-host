# plan/0116: memory paging

**Status: cut 2026-12-05, in build; halted 2026-12-05** (operator direction: run
the Fen acceptance now, and build memory paging appropriately). The 64k serving
envelope makes the repo `MEMORY.md` unreadable whole: 606 KB is roughly 150k
tokens. This milestone gives the memory tools a window-bounded recall path:
an index, a bounded page, a stable cursor, and a stop when the answer is in
hand.; active goal since 2026-12-16

**Halted mid-run.** The paging code is built in the `host-lifecycle` worktree
and the tests are green, but the release is not cut. The design probe is
partial: probe two passed two of two, probe three passed its only draw, probe one failed one of two
and forced the `query` filter and the description changes; probe one round two and
the built-surface acceptance are owed. [fen-acceptance.md](fen-acceptance.md)
records every prompt and answer.

## Why

The MCP memory tools return whole entries and have no index. The repo log is
append-only and grows, so a recall read that works at one size eventually
exceeds the model's window. A weak agent needs the contract to make the
bounded choice for it: list summaries, read one entry or one page, stop when
answered. The same functions serve the CLI and the MCP surface, so tools and
MCP cannot drift apart.

## Scope

1. **Probe.** The real qwen3.5-4b is shown the proposed contract and must
   choose the index, the bounded page, and the stop, two draws per state.
2. **Store.** The repo log gains an entry index and byte-bounded pages with a
   stable cursor; the per-user store gains paged summaries and slice reads.
   Pages are UTF-8 boundary safe and carry `next` and `truncated`.
3. **CLI.** `host-lifecycle memory index|read` exposes the same paging.
4. **MCP.** `memory_list` gains `source`, `limit` and `cursor`;
   `memory_read` gains `source`, `id`, `offset` and `limit`. The tool
   descriptions name the paging means, not only the outcome.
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
- verify: the built binary's tool descriptions and a real paged response carry the same three decisions; the real qwen3.5-4b passes two of two per state, recorded in the acceptance file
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
error with the re-index remedy. No page splits a UTF-8 code point.

The MCP protocol revision is out of scope here. This milestone builds the
paging the tool surface needs in either revision; the standing-rules call owns
the protocol decision.
