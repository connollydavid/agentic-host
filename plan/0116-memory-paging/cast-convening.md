# Cast convening: plan/0116 acceptance and the Fen realization (2026-12-16)

The operator directed: consult the cast; accept consensus, and any tie goes to
the operator. This sitting puts two questions to the four voting seats — Mara,
Wren, Bly, Orin. Fen is the subject, never a judge (operator ruling 2026-10-20);
Fen's seat is the measured acceptance recorded in
[fen-acceptance.md](fen-acceptance.md).

Tally rule, fixed before the ballots: each seat returns a ranked ballot per
question; ranked ballots resolve by instant runoff. A final 2-2, or a spread
that leaves no option with a majority, is a tie and the operator decides.
Consensus on question 1 is the operator's authorization for `goal accept`.

## What stands before the cast

- plan/0116-memory-paging is closed through the composed gate at host commit
  `b7ad4d195`: 5 of 5 task receipts, the plan row complete, every gate green
  (`validate plan/`, `book --check`, `software --check`, `prose`, `ci`), and CI
  green on the final commit.
- host-lifecycle v0.67.0 is released (release commit `3282033`, tag `v0.67.0`),
  its artifact reproduced by `software --verify-build` and matched by the
  published Linux asset, re-pinned in `.host-software` with the template's two
  pins moved in `ccfaf86`.
- The Fen record: round one on 2026-12-05 ran five of six draws; one P1 draw
  failed and forced the `query` filter and two description changes; the second
  P3 draw and the built-surface acceptance were owed at the halt. Round two, on
  2026-12-16: nine of nine owed draws passed, every state standing at two of two.
  The model was `qwen3.5-4b` in round one and is `qwen4-35b-a3b-compact` in round
  two, by operator direction; the record states the model moved and that the
  second is stronger than the first.
- Five decisions the operator was shown as worth a look:

  1. `memory_list` and `memory_read` default to the repo log; the per-user store
     takes `source: "per-user"` explicitly.
  2. The Fen run sent no sampling parameters (the box's defaults applied,
     thinking on), since no card set is recorded for the new model.
  3. The release ran under `--authorized plan/0116#record`.
  4. `~/.local/bin/host-lifecycle` was replaced with the released v0.67.0 asset.
  5. `cast/fen.md` still named `qwen3.5-4b`; the operator directed it updated.

## Question 1 — the semantic acceptance of plan/0116

Vote ACCEPT or REJECT on the record as it stands: does the milestone deliver
what its purpose says (a window-bounded recall path for the memory log, one
implementation for the CLI and MCP, the real Fen model's acceptance), on the
evidence in [README.md](README.md) and
[fen-acceptance.md](fen-acceptance.md)? A seat may name follow-ups it considers
owed; a follow-up a seat would make a condition of acceptance makes its vote
REJECT with the condition named.

## Question 2 — cast/fen.md for the real endpoint

The operator directed an update of `cast/fen.md` for the endpoint as it stands.
What is true now (operator-supplied, 2026-12-16, and the gateway's own replies):

- The rope box serves `qwen4-35b-a3b-compact` in place of `qwen3.5-4b`: a Qwen4
  35B A3B model, text only, 1M-token context (the gateway reports max input
  1,048,576 and max output 1,048,568, upstream `http://192.168.21.57:8080/v1`),
  thinking supported (`reasoning_effort: "none"` turns it off).
- The gateway is `https://api.d07yx58.net`: OpenAI-style
  `POST /v1/chat/completions`; Anthropic-style `POST /v1/messages` with
  `anthropic-version: 2023-06-01`. Auth: `Authorization: Bearer <token>`, the
  shared 64-hex token in rope's nginx bearer map (this host's shells carry it in
  `ROPE_BEARER`; the 42-char Strata key never leaves the edge). `/v1/models` is
  an empty stub by design; ask `/v1/model/info?model=<name>` for limits.
- Thinking arrives in `reasoning_content`, the answer in `content`; the request
  carries no sampling parameters unless set.
- The other name on the gateway is `qwen3.8-flash-next-ud-iq4xs` (yarn, vision,
  512K context), not Fen.
- Until 2026-12-16 the rope box served `qwen3.5-4b` (Q8_0, ~128K context),
  reached through the pal MCP (`mcp__pal__chat`, aliases `local` / `coder` /
  `rope-text`); every record before that date ran on it. Hardware and
  quantization of the new model are not recorded, so the file should not state
  them.

Read [cast/fen.md](../../cast/fen.md) as it stands. Three ways to update it:

- **Option A, update in place.** Keep the file's structure and voice; replace
  the title and realization with the new model and endpoint facts; delete the
  sentences true only of the 4B (Q8_0, 4B lossiness, 3060 Ti, pal MCP aliases)
  and keep the role text; add a dated sentence that the swap raised the bar, so
  a pass on this model is a smaller claim until a weaker model returns.
- **Option B, role first, realizations by date.** Make the persona the role —
  the weakest model the serving offers, the bar the methodology must clear —
  and list realizations as dated facts (current: `qwen4-35b-a3b-compact` with
  the endpoint facts; prior: `qwen3.5-4b` through 2026-12-16, the one the
  persona was cut against). A future swap edits a date line; a cold reader sees
  which model an older record ran on.
- **Option C, keep the 4B archetype; add the current realization.** Leave the
  persona text as cut, and add a dated section naming `qwen4-35b-a3b-compact`
  on the new endpoint as what Fen runs as today, stating the bar is higher than
  the archetype's.

A seat may propose D in its ballot. Each ballot carries the ranking, the
reason, and the strongest argument against the seat's own top choice (the
adversarial constraint the prior convenings used).

## Ballots

Filled from the four seats' replies.

## Verdicts

Filled after the tally.
