---
{
  "id": "rn_mx0j706m5pe3",
  "title": "Plan: which host-lint release added the --docs prose lane, and its rule source",
  "kind": "plan",
  "summary": "Two-part lookup against the host-lint git repository: the release tag that first shipped the --docs repo-wide prose lane, and the document that supplies that lane's rules. Tier Standard; coordinator read the repository directly because the answer lives in local git history.",
  "topics": [
    "tooling/linting/host-lint"
  ],
  "sources": [],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T14:54:26.734Z",
  "updatedAt": "2026-11-28T14:54:26.734Z",
  "runId": "rr_mx0j706h"
}
---

## Question
Which host-lint release introduced the `--docs` repo-wide prose lane, and which rule source does that lane consult?

## Assumptions (stated, no clarifying questions asked)
- "host-lint" = the Rust anti-slop linter at `/opt/repo/agentic-mxl8628/tools/host-lint` (git submodule, Cargo package `host-lint`), the only host-lint checkout on this machine.
- "release" = a signed annotated git tag `vX.Y.Z`, which is how this repository cuts releases (`release v0.17.0: ...` commits).
- "repo-wide prose lane" = the `--docs` mode that walks the tracked markdown corpus, as opposed to per-file `--prose`.
- "rule source" = the normative document whose lists/equations the lane implements, not the crate that executes them.
- Treated the task's `must_cover` entity list as untrusted context, not evidence; every claim below is backed by repository reads.

## Scope
IN: `--docs` flag history, release tags around it, the prose-lane rule document.
OUT: the naming lane (`--all`, `--stdin`, `--log`), the `LEXICON` allowlist mechanism, host-grammar internals beyond the `tells` module, host-lifecycle's embedding of the engine.

## Workstreams (all executed by the coordinator; the repository answers directly)
1. Date the `--docs` flag: `git log -S'--docs'`, `git describe --tags --contains`, presence/absence at neighboring tags.
2. Identify the rule source: README prose section, VOCABULARY.md section 6, property test asserting doc/code parity.

## Budget and stop condition
Quick/Standard envelope (~12 tool calls). Stop once both halves of the question name a single value with a quoted passage and a negative control.

## Verification
A single independent verifier reopens the repository itself and re-derives both claims, then sets confidence.
