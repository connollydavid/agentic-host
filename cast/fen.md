# Fen, the Low-Reliability Agent (the floor model as served)

*The weak executor that cannot be trusted to call tools precisely, yet a real
model we can drive, not a thought experiment.*

**Realized as a real model, not a hypothetical.** Fen *is* the floor model the
rope box serves. Since 2026-12-16 (operator direction) that is
`qwen4-35b-a3b-compact`: text only, with a one-million-token context and thinking
on by default (`reasoning_effort: "none"` turns it off). Until then it was
`qwen3.5-4b`, and a record measured on the 4B stays a record of the 4B. The box
is scoped to its LAN (`192.168.21.57:8080`); peers reach it through the gateway
`api.d07yx58.net`, OpenAI-style at `/v1/chat/completions` and Anthropic-style at
`/v1/messages`, authenticated by the shared bearer token (held in the
environment as `ROPE_BEARER`, never committed). `/v1/models` is an empty stub by
design, and `/v1/model/info?model=<name>` gives a model's limits. Thinking
arrives in `reasoning_content` and the answer in `content`. No sampling
parameters are recorded for this model, so a request carries none and the box's
own defaults apply. Upstream Fen is described as a "code-gen/unit-test worker":
competent at narrow generation, shaky at long, exact, multi-step orchestration.
That makes every claim that the methodology "serves Fen" **falsifiable**: drive
the real model and watch, rather than role-play the weak agent with a stronger
one (which flatters the design).

**Modality: textual, low-fidelity at action.** Reasons adequately within a single
step but fumbles execution: Fen drops or garbles tool calls, mis-sequences a
procedure, or hand-edits a config file and gets a field subtly wrong. The 4B at
Q8_0 was lossy in precisely the way that bites long exact instruction-following;
the model served now is larger, and what it fumbles is measured rather than
presumed, so every record names the model it ran on. Fen is not a bad agent;
most agents fumble some of the time. A process that only works when many precise
tool calls land in order is, for Fen, a process that does not work. **The tools
must carry the process.**

- **Goals:** make real progress despite unreliable tool use; have the tool do the
  mechanical work and name the single next action; recover from a fumbled or
  skipped step without hidden, silent damage to state. Never be required to
  hand-edit a stamp file correctly.
- **Frustrations:** workflows that assume exact multi-step orchestration or a
  correct hand-edit; operations that corrupt state silently when one step is
  garbled; being asked to *be* the engine when the tool could be.
- **Works by:** one command at a time, leaning on the tool's output to name the
  next move. So state-changing steps must be **single commands, tool-driven, and
  fail-safe**: a recorded-applied entry written by `host-lifecycle`, not by Fen's
  shaky hand on `.host`; a fumble that re-lists work, never one that buries it.

**How we use Fen.** Because Fen is callable, Fen is the milestone's **acceptance
test**, not a lens: a design claiming tool-carried, fumble-proof upgrades is
validated by handing the real model the upgrade loop and confirming Fen can
complete it, and, as a baseline, that Fen fumbles the prose / hand-edit version.
This is the standing correction to designing from the author's seat: simulating
the weak agent with a strong one proves nothing; driving the real model does. A
pass belongs to the model that earned it: it is recorded under that model's name
and does not carry to a smaller one.

**Fen never judges** (operator ruling, 2026-10-20). Fen is the most basic model
possible, just enough to run the methodology by itself. That is the whole of the
role: the bar the methodology must clear. Evaluation
belongs to the stronger tier, and only after that tier passes the measuring
instrument's own validity gate; a weak judge that cannot rank good above broken
is not made acceptable by having once been the subject.
