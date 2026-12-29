# plan/0119: the root-site pair from the spine

**Status: cut 2026-12-29, in build** (operator direction: write a full idiomatic
manual for the `agentic-host.fyi` entrypoint as the superset of the front-door
process, the template manual and a single-file LLM dump, validated by Weco and
synced bi-directionally by protocol in this repo; serve the llmstxt.org pair at
the apex with the stub index kept and linking it; make the renderer a
`host-lifecycle` subcommand, generic for any `example.com` root as `book` is for
`docs.example.com`). The pair (`llms.txt` and `llms-full.txt`) is rendered from
declared sources and never hand-edited. A pre-registered Weco bench scores the
manual against the entrance README as the baseline, on Maya
(`glm-5.3-flash-maya-m-derisked`) as the primary subject and Fen
(`qwen4-35b-a3b-compact`) as the robustness arm. The authority map and the two
sync directions are recorded as a `call/`.; active goal since 2026-12-29

## Why

An agentic client that lands on `agentic-host.fyi` today receives a one-sentence
stub whose redirect only a browser follows; `llms.txt` and `robots.txt` are 404.
The methodology's manual already exists, in two hand-held pieces: the entrance
(`connollydavid/host`, 322 lines, the process a cold adopter follows) and the
template manual (`host-template/AGENTS.md`, 1120 lines, the techniques).
Nothing serves them to an agent as one file, nothing derives a root-site copy
from them, and a third hand-written manual would be a third copy to drift. The
review before this cut established the facts the design rests on; they are
recorded under Findings.

## Rulings (operator, 2026-12-29)

- The manual is the superset of the single-file dump, the front-door README and
  the template manual, bi-directionally synced by protocol in this repo.
- The site serves the llmstxt.org pair (`llms.txt`, `llms-full.txt`); the stub
  `index.html` stays and links both.
- The renderer is a `host-lifecycle` subcommand, generic for a project's root
  domain as `book` is for its docs subdomain, with a `--check` drift gate.
- The validation is pre-registered and scientific: Maya
  (`glm-5.3-flash-maya-m-derisked`) is the primary subject, Fen
  (`qwen4-35b-a3b-compact`) the robustness arm, and there is no runtime ceiling:
  N comes from the power simulation, and draws may grow for a narrower interval,
  never through re-reads of the held-out set after a look.
- Fen is booted before the build starts: the robustness arm is served, and a
  trial that cannot reach Fen fails that trial rather than skipping the arm.

## Open calls (owed by the operator; each blocks the task it names)

- The bench's treatment envelope: the superset measures 93 KB (14,106 words,
  roughly 23k to 31k tokens) against plan/0117's 20,000-token peak prompt budget
  for Fen. Whole file in-prompt on Maya with fetch-and-read tools on Fen, or
  another split, is decided before `METHOD.md` freezes (blocks the Bench).
- The durable home of the site checkout: a `.host-software` member or a named
  path, so `llms --check` gates the published bytes rather than an ephemeral
  clone (blocks the Renderer's `--check` contract).

## Scope

1. **Protocol.** A `call/` record: the spine (`host-template/AGENTS.md`) owns
   the techniques, the entrance README owns the process, and the rendered pair
   is derived and never a source. An inbound edit at the site or the entrance
   is mapped to the owning source, landed there, and re-derived outward. Render
   is deterministic and offline; publish is an explicit push.
2. **Renderer.** `host-lifecycle llms <dir>` renders the pair from a singleton
   stanza's declared sources (an ordered source list, the index's title and
   summary lines): `llms.txt` is the llmstxt.org index, an H1, a blockquote
   summary and the link list (the full file, the entrance, the docs site);
   `llms-full.txt` is the ordered concatenation of the sources under one H1.
   `llms --check` fails on any drift between the declared sources and a rendered
   pair; the component's release, re-pin and receipt follow.
3. **Render as-is.** Render the current superset exactly as the sources stand
   and record its token count; the treatment envelope follows from the number.
4. **Bench.** Fixtures, probes with canonical output formats and mechanical
   checkers (classify the case, the next step or the human stop, a fact, a
   procedure), a dev pilot for the baseline rate, the power simulation, and
   `METHOD.md` committed before any baseline measurement.
5. **Baseline and ablations.** The entrance README arm, the manual an agent gets
   today by following the stub, is the baseline; template-only and superset are
   the ablation arms, so the superset is distinguishable from mere length.
6. **Optimize.** `weco local run` over the candidate on the dev probes, with
   Maya the measured subject; the held-out probes stay outside the optimizer's
   workspace, hash-sealed.
7. **Acceptance.** The winner on the held-out probes, on Maya and Fen, against
   the pre-registered bar; the operator rules on applying it.
8. **Land and publish.** The winner's edits land in the sources (a template
   revision and ledger entry where the spine changes), the pair is re-derived,
   pushed to `gw-pages` with the linked stub, and the live URLs are probed as a
   client would.

## Build sequence

### Protocol {#protocol}
- depends: none
- verify: the protocol `call/` records the authority map, the two sync directions and the render/publish split, and `host-lifecycle validate call` is clean
- inputs: the protocol `call/` record (`host-lifecycle next call` at the cut)

### Renderer {#renderer}
- depends: #protocol
- verify: `host-lifecycle llms <dir>` renders the pair from the declared sources, `llms --check` fails on a hand edit of the rendered pair, and `cargo test` passes in the host-lifecycle worktree
- inputs: software/host-lifecycle/main/src/main.rs, the singleton root-site stanza in .host-software

### Render {#render}
- depends: #renderer
- verify: the current superset renders byte-identically from the pinned sources and its token count is recorded in this plan; the treatment envelope is ruled from that number
- inputs: plan/0119-root-site-pair-from-the-spine/render/

### Bench {#bench}
- depends: #render
- verify: `python3 plan/0119-root-site-pair-from-the-spine/bench/evaluate.py --self-test` passes, the power simulation prints N, and `METHOD.md` is committed before any baseline measurement
- inputs: plan/0119-root-site-pair-from-the-spine/bench/evaluate.py, plan/0119-root-site-pair-from-the-spine/bench/tasks_dev.json, plan/0119-root-site-pair-from-the-spine/bench/tasks_heldout.json, plan/0119-root-site-pair-from-the-spine/bench/METHOD.md

### Baseline {#baseline}
- depends: #bench
- verify: plan/0119-root-site-pair-from-the-spine/bench/baseline.json records the entrance README arm and the two ablation arms on the dev and held-out probes, on Maya and on Fen
- inputs: plan/0119-root-site-pair-from-the-spine/bench/baseline.json

### Optimize {#optimize}
- depends: #baseline
- verify: plan/0119-root-site-pair-from-the-spine/bench/weco/.weco/local-loop/report.json records the steps and the best `manual_score` on the dev probes, above the baseline
- inputs: plan/0119-root-site-pair-from-the-spine/bench/weco/optimize.md

### Acceptance {#acceptance}
- depends: #optimize
- verify: the winner scored on the held-out probes clears the baseline plus the pre-registered margin with the paired interval's lower bound above zero, on Maya and on Fen, and the result is recorded in plan/0119-root-site-pair-from-the-spine/bench/acceptance.json for the operator's ruling
- inputs: plan/0119-root-site-pair-from-the-spine/bench/acceptance.json

### Land {#land}
- depends: #acceptance
- verify: the winner's edits are in the sources (the entrance README and, where the spine changed, host-template/AGENTS.md with its UPGRADING.md ledger entry and template revision), `llms --check` and `entrance --check` are clean, and the verify sweep is green
- inputs: software/host/main/README.md, host-template/AGENTS.md, host-template/UPGRADING.md

### Publish {#publish}
- depends: #land
- verify: the pair and the linked stub are pushed to `gw-pages`; live `curl` returns 200 for `/llms.txt` and `/llms-full.txt` with bytes equal to the rendered files; `MEMORY.md` records the result
- inputs: the site repository's `gw-pages` branch, MEMORY.md

## Constraints

The bench is mechanical and deterministic: no LLM judge. A probe passes when its
canonical output (an exact case letter, an exact command, a JSON token, an exact
clause set) matches the checker, and every checker carries a self-test with
known-good and known-bad answers. The baseline arm is the entrance README
verbatim from the pinned `host` member, never the bare stub: against a sentence
the comparison is trivially won and measures nothing. The subjects are Maya
through the gateway with reasoning off, as plan/0118 runs it, and Fen through the
gateway; the optimizer is Weco's local loop driving OpenCode and edits only the
candidate in its workspace. The decision rule, the margin, N and the stopping
rule are fixed in `METHOD.md` before the first baseline trial; the held-out
probes are worded independently of the dev probes and never enter the optimizer's
workspace. One primary metric, `manual_score`; tokens consumed and latency are
reported, never optimized.

The renderer is deterministic and offline: it renders and checks, and never
pushes. The published bytes are gated only where the site checkout is durable,
which is why its home is an open call. Publishing stays an explicit push to the
grain's `gw-pages` branch, whose remote prints the public URL.

Applying a winner mutates the spine when the template manual changes: that is a
template revision with its `UPGRADING.md` ledger entry, this host's own case-(c)
upgrade walk, and the `host` member's re-pin when the entrance changes. Two
components' release cycles therefore sit inside this milestone, host-lifecycle
for the subcommand and the `host` member for the entrance, and each is released,
re-pinned and receipted on its own.

## Findings (the review this cut rests on)

- `host-lifecycle entrance` checks three concepts (`phases`, `tools`, `stamp`)
  and generates the stamp block; it does not render the entrance README, since
  plan/0040 was re-scoped to a coverage check. The front-door README is
  hand-authored, so the protocol names what is mechanically gated and what stays
  review discipline.
- Sizes measured at the cut: the entrance README 18.8 KB (2,762 words), the
  template manual 74.2 KB (11,344 words), the superset 93 KB (14,106 words).
- The declared source for this host's root site is the template manual and the
  pinned `host` member's README, never this repo's own manual: the root README
  says this repo's top-level contents bind no adopter. A renderer that hardcodes
  "the repo's manual" renders the wrong thing here.
- Serving: on 2026-12-29 the qwen4 lane (Fen's `qwen4-35b-a3b-compact`)
  returned instant 500s and only the GLM lane answered (`MEMORY.md`, the
  plan/0118 switch). The operator's ruling closes it: Fen is booted before this
  milestone's build starts.
- The site's path: DNS at ClouDNS (apex A and AAAA to the proxy, since an apex
  cannot carry a CNAME there, and `sandstorm-www.agentic-host.fyi` TXT to the
  grain id `97buth3pjl7cm1rpwvlz`), nginx on `nginx.david.connol.ly` terminating
  Let's Encrypt via certbot and proxying to the grain with `Host:
  agentic-host.fyi`, and the grain publishing `gw-pages` at
  `https://97buth3pjl7cm1rpwvlz.foxtailagave.sandcats.io`. That nginx resolves
  upstreams at runtime (`resolver` plus a variable `proxy_pass`) since a
  boot-time DNS miss had kept it down for five days.
- Maya's route and deployment id are pinned at bench build, plan/0113
  model-pin style; the gateway's `/v1/model/info` needs the token.
