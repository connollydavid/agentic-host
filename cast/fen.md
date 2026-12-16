# Fen, the Weak Executor (the weakest model the serving offers)

*The weak executor that cannot be trusted to call tools precisely, yet a real
model we can drive, not a thought experiment.*

**Fen is a role, not a model name.** Fen is the weakest model the project's
serving offers: the bar the methodology must clear. Which served model fills
the role is the operator's designation, recorded by date under *Realizations*. A claim that the methodology "serves Fen" is **falsifiable**
because a realization is a real model we can drive and watch, rather than a
thought experiment or a weak agent role-played by a stronger one (which flatters
the design). What is claimed of Fen's behavior is what was measured on the
realization a record names; it is never assumed from the role. When a stronger
model fills the role, the bar rises and the claim a pass supports shrinks, and
the record says so.

- **Goals:** make real progress despite unreliable tool use; have the tool do
  the mechanical work and name the single next action; recover from a fumbled or
  skipped step without hidden, silent damage to state. Never be required to
  hand-edit a stamp file correctly.
- **Frustrations:** workflows that assume exact multi-step orchestration or a
  correct hand-edit; operations that corrupt state silently when one step is
  garbled; being asked to *be* the engine when the tool could be.
- **Works by:** one command at a time, leaning on the tool's output to name the
  next move. So state-changing steps must be **single commands, tool-driven, and
  fail-safe**: a recorded-applied entry written by `host-lifecycle`, not by Fen's
  shaky hand on `.host`; a fumble that re-lists work, never one that buries it.

## Realizations

### `qwen4-35b-a3b-compact`, from 2026-12-16

A Qwen4 35B A3B model, text only, served on the rope box behind the
`https://api.d07yx58.net` gateway. Its hardware and quantization are not
recorded here; read them from the gateway's model info.

- Context: 1M tokens (the gateway reports max input 1,048,576 and max output
  1,048,568; upstream `http://192.168.21.57:8080/v1`).
- Transport: OpenAI-style `POST /v1/chat/completions`; Anthropic-style
  `POST /v1/messages` with `anthropic-version: 2023-06-01`. Auth is
  `Authorization: Bearer <token>` with the shared 64-hex token in rope's nginx
  bearer map (this host's shells read it from `ROPE_BEARER`; the 42-char Strata
  key never leaves the edge, and no token is written to a tracked file).
  `/v1/models` is an empty stub by design; ask `/v1/model/info?model=<name>` for
  limits.
- Thinking is on by default (`reasoning_effort: "none"` turns it off); the
  reasoning arrives in `reasoning_content` and the answer in `content`. Unless a
  run records its own card set, the request sends no sampling parameters and the
  box's defaults apply.
- The other name on the gateway is `qwen3.8-flash-next-ud-iq4xs` (yarn, vision,
  512K context); it is not Fen.

**Above the bar the persona was cut against.** It replaced the 4B on the box by
operator direction on 2026-12-16, and a pass on it is a smaller claim than a pass
on the 4B. Recorded behavior (plan/0116 round two, nine of nine draws): it chose
the index, the bounded slice, and the stop, and its thinking weighed reading a
large entry whole before choosing the slice.

### `qwen3.5-4b` (Q8_0), until 2026-12-16

The realization the persona was cut against; every record dated before
2026-12-16 ran on it. A four-billion-parameter model quantized to **Q8_0**,
served on the rope box (on a 3060 Ti, ~128K context) and reached through the
`pal` MCP via `mcp__pal__chat` with `model: qwen3.5-4b` (aliases `local` /
`coder` / `rope-text`). Upstream Fen is described as a "code-gen/unit-test
worker": competent at narrow generation, shaky at long, exact, multi-step
orchestration.

**What was measured on it: textual, low-fidelity at action.** Reasons
adequately within a single step but fumbles execution: Fen drops or garbles
tool calls, mis-sequences a procedure, or hand-edits a config file and gets a
field subtly wrong. A 4B at Q8_0 is lossy in precisely the way that bites long
exact instruction-following. Fen is not a bad agent; most agents fumble some of
the time, and a small local worker all of the time. A process that only works
when many precise tool calls land in order is, for Fen, a process that does not
work. **The tools must carry the process.** Whether a later realization shows
the same failure shape is asked of the runs, not assumed from this paragraph.

**How we use Fen.** Because Fen is callable, Fen is the milestone's **acceptance
test**, not a lens: a design claiming tool-carried, fumble-proof upgrades is
validated by handing the real Fen realization the upgrade loop and confirming
Fen can complete it, and, as a baseline, that Fen fumbles the prose / hand-edit
version. This is the standing correction to designing from the author's seat:
simulating the weak agent with a strong one proves nothing; driving the real
model does.

**Fen never judges** (operator ruling, 2026-10-20). Fen is the most basic model
the serving offers, just enough to run the methodology by itself. That is the
whole of the role: the bar the methodology must clear. Evaluation belongs to the
stronger tier, and only after that tier passes the measuring instrument's own
validity gate; a weak judge that cannot rank good above broken is not made
acceptable by having once been the subject.
