# Cast convening: plan/0116 acceptance and the Fen realization (2026-12-16)

The operator directed: consult the cast; accept consensus, and any tie goes to
the operator. This sitting puts two questions to the four voting seats: Mara,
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

## Question 1: the semantic acceptance of plan/0116

Vote ACCEPT or REJECT on the record as it stands: does the milestone deliver
what its purpose says (a window-bounded recall path for the memory log, one
implementation for the CLI and MCP, the real Fen model's acceptance), on the
evidence in [README.md](README.md) and
[fen-acceptance.md](fen-acceptance.md)? A seat may name follow-ups it considers
owed; a follow-up a seat would make a condition of acceptance makes its vote
REJECT with the condition named.

## Question 2: cast/fen.md for the real endpoint

The operator directed an update of `cast/fen.md` for the endpoint as it stands.
What is true now (operator-supplied, 2026-12-16, and the gateway's own replies):

- The rope box serves `qwen4-35b-a3b-compact` in place of `qwen3.5-4b`: a Qwen4
  35B A3B model, text only, with a 1M-token context. The gateway reports max
  input 1,048,576 and max output 1,048,568, upstream
  `http://192.168.21.57:8080/v1`. Thinking is supported, and
  `reasoning_effort: "none"` turns it off.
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
- **Option B, role first, realizations by date.** Make the persona the role (the weakest
  model the serving offers, the bar the methodology must clear) and list
  realizations as dated facts (current: `qwen4-35b-a3b-compact` with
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

Each seat sat in its own session with its persona and this brief, and returned
a ballot carrying the ranking, the reason, and the strongest argument against
its own top choice.

**Mara, the human operator.** Q1: ACCEPT. The purpose is a window-bounded recall
path, one implementation across CLI and MCP, and the real serving model's
acceptance; the shipped v0.67.0, the green receipts, the three fixed defects
(index splitting, MCP/CLI drift, the `memory index` directory), and nine of nine
round-two draws on the built surface meet it. The record does not hide the
weaker claim: the swap to `qwen4-35b-a3b-compact` means this no longer shows a
four-billion agent choosing the bounded path. Owed, and not blocking my vote:
annotate the round-two prompts' stale "64,000-token window" premise (the served
model reports one million input tokens) so a cold reader is not misled, and
re-run the probe on a weaker model when one returns. I will not hold a correct,
shipped paging path hostage to an endpoint we do not have. Q2: B > C > A. B
keeps the role (the weakest model the serving offers, the bar the methodology
must clear) stable and dates the realizations, so a future swap edits one line
and a cold reader sees which model an older record ran on. That is the context I
need to keep between sessions. C preserves the 4B archetype honestly but splits
present tense; A deletes the archetype and with it the reason the persona was
cut. Strongest argument against B: naming the role "the weakest model offered"
while only a strong model is served turns the measuring instrument into an
aspiration, and an empty role invites substituting a thought experiment,
precisely what Fen forbids. C keeps the concrete 4B bar on the page.

**Wren, the agentic executor.** Q1: ACCEPT. The three things the purpose names
are on the record: a bounded recall path, one implementation behind CLI and MCP,
and acceptance on the real Fen model as it is served today. Nine of nine draws
passed, every state two of two, and the failure in round one forced a real fix
(`query` filter, honest descriptions) rather than a prompt edit. What I check
hardest is whether the record lets a cold reader know what was actually shown,
and it does: the model moved, no sampling card is recorded, and the pass on a
stronger model is stated as a smaller claim. My follow-up is owed, not blocking:
re-run the same kit on the weakest model the serving offers when one returns (or
the 4B is restored) and record the card set then, because a 35B model with a
1M-token window does not exercise the truncation pressure this milestone exists
to relieve. Q2: B > A > C. B, role first with dated realizations. I am the seat
that loses yesterday; a file that pins the role to whichever box serves now
makes older records unreadable. B tells a cold reader what Fen is for and which
model a dated run used, and makes the next swap a date-line edit. A is second:
honest and surgical, but it erases the 4B from the persona. C is last: it leaves
4B-only sentences (Q8_0, 4B lossiness) standing while the current model
contradicts them. Strongest argument against B: role-first can slide into
"whatever is served is Fen"; the current 35B with 1M context no longer matches
the fumbling 4B role text, so an abstract role risks the flattery fen.md warns
against. B must keep the 4B as the concrete prior realization and mark the
current model as above the bar, not as the archetype.

**Bly, the adopter and cold reader.** Q1: ACCEPT. The record a memoryless reader
inherits is honest about what it proves and what it does not: gates green,
v0.67.0 released with one hash across pin, build, and asset, paging defects
fixed on the real log, and the model swap stated plainly, with the raised bar
named as a smaller claim rather than buried. My test is whether an omission
over-reports; here the file says explicitly that a pass on this model is not
evidence a 4B picks the bounded path. Follow-ups owed, none blocking: (1) the
stale "What is built (unreleased)" section in fen-acceptance.md contradicts the
released status later in the same file and should be marked superseded; (2) the
weak-model demonstration stays owed until a weaker serving returns; (3)
cast/fen.md's endpoint (Q2), so a cold read of the persona does not name a
retired model. Q2: B > C > A. B first: a memoryless reader of an older record
needs to know which model it ran on and which behavior was never observed; dated
realizations let the role stay "the weakest model the serving offers" while
making every past claim traceable, and a future swap edits one date line rather
than the persona. C second: it keeps the 4B archetype intact and only appends
the current model. A loses the prior realization by deletion; a cold reader can
no longer tell which sentences came from observed 4B behavior. Strongest
argument against B: separating role from realization risks writing behavioral
text ("fumbles tool calls, lossy at action") that no currently served model
exhibits, so the persona describes a hypothetical weak agent while the 35B
acceptance quietly clears a different bar; A or C stays anchored to a model
someone actually drove.

**Orin, the methodology maintainer.** Q1: ACCEPT. The milestone delivers what
its purpose names: a window-bounded recall path with index, bounded page, stable
cursor and stop; one implementation behind CLI and MCP (the drift and `--dir`
traps fixed are exactly the failures a cold adopter would hit); and the real
served model's pass on the built surface, with every prompt and answer recorded.
The record is honest about the weaker claim: round two ran on a stronger model,
with no recorded sampling card, so it proves legibility for Fen as served today,
not that a 4B chooses the bounded path. Follow-ups owed: record the
role/realization distinction in cast/fen.md, and re-run acceptance against a
weak model when one returns, with its sampling settings recorded. Neither blocks
acceptance; no weaker model is served, and the record states the limit rather
than papering over it. Q2: B > C > A. A methodology file is read out of context
months later; the role must not be pinned to one retired box, and a cold reader
must be able to tell which model an older record ran on. B does both: the
persona is the role (weakest model the serving offers, the bar the methodology
must clear), and realizations are dated facts, so a future swap edits one line.
C preserves history better than A, but still defines the archetype by a model
that is gone; A deletes the history outright. Strongest argument against B:
detaching role from the concrete 4B lets the behavioral traits ("drops or
garbles tool calls") float free of the only model measured to show them; a 35B
endpoint may not fumble at all, so the top lines overclaim unless B attributes
those traits to the 4B realization and states the current bar is higher. B also
reads as if "weakest offered" is stable when the operator can swap upward.

Fen's seat is not a vote (operator ruling 2026-10-20): the subject's ballot is
the measured acceptance in [fen-acceptance.md](fen-acceptance.md), round one and
round two, nine of nine on the built surface.

## Verdicts

**Question 1, the semantic acceptance: ACCEPT, 4-0** (Mara, Wren, Bly, Orin).
Under the rule fixed in this brief, the consensus is the operator's
authorization for `goal accept`, and L ran it.

Follow-ups named by the seats, none blocking the acceptance:

1. `fen-acceptance.md` marks the halt's "What is built (unreleased)" section
   superseded by the release (Bly), and notes that the round-two prompts carry
   round one's 64,000-token window premise while the round-two model reports a
   1M-token input window (Mara). Both are done in the same commit as this
   record.
2. The weak-model demonstration stays owed until a weaker serving returns:
   re-run the same kit on the weakest model the serving offers, with its card
   set recorded (all four seats).

**Question 2, `cast/fen.md`: Option B, 4-0 first choice** (Mara, Wren, Bly,
Orin). `cast/fen.md` now defines Fen as the role and dates the realizations:
`qwen4-35b-a3b-compact` from 2026-12-16, naming the real endpoint, with the
model marked as above the cut-against bar; and `qwen3.5-4b` (Q8_0) as the prior
realization, with the low-fidelity modality attributed to the 4B as what was
measured on it. The seats' conditions on B are carried in the text: the failure
traits stay attributed to the 4B (Bly, Orin, Wren); the current model is named
as above the bar rather than the archetype (Wren); and the role keeps the
concrete 4B bar on the page and reads from measured behavior rather than an
empty aspiration (Mara).
