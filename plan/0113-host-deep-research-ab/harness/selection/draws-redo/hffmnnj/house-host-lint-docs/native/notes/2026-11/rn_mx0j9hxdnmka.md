---
{
  "id": "rn_mx0j9hxdnmka",
  "title": "GitHub release page: connollydavid/host-lint v0.8.0 points at commit e652ffc",
  "kind": "source",
  "summary": "The public GitHub release for host-lint v0.8.0 (github-actions, 21 Jun 2026 23:45 UTC) is pinned to commit e652ffc3fb517ad1bf185e73a6d4a050d8365c7f — the same commit that introduced the --docs prose lane in the local checkout — corroborating the tag-to-feature mapping from an origin independent of the local repository.",
  "topics": [
    "tooling/linting/host-lint"
  ],
  "sources": [
    {
      "url": "https://github.com/connollydavid/host-lint/releases/tag/v0.8.0",
      "title": "host-lint release v0.8.0 (GitHub)",
      "publishedAt": "2026-06-21",
      "accessedAt": "2026-11-28",
      "quote": "github-actions released this 21 Jun 23:45 ... e652ffc ... Full Changelog: v0.7.0...v0.8.0"
    }
  ],
  "confidence": "checked",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T14:56:23.041Z",
  "updatedAt": "2026-11-28T15:16:24.557Z",
  "runId": "rr_mx0j706h"
}
---

## What was read
URL: https://github.com/connollydavid/host-lint/releases/tag/v0.8.0 (fetched 2026-11-28)

Passages:
- "![github-actions](...) [github-actions](/apps/github-actions) released this 21 Jun 23:45"
- "[ e652ffc](/connollydavid/host-lint/commit/e652ffc3fb517ad1bf185e73a6d4a050d8365c7f)"
- "[ v0.8.0](/connollydavid/host-lint/tree/v0.8.0)"
- "**Full Changelog**: [v0.7.0...v0.8.0](https://github.com/connollydavid/host-lint/compare/v0.7.0...v0.8.0)"
- "130 commits to main since this release"

## Why it matters
The release page carries no prose notes (auto-generated, compare-link only), so it does not itself state that `--docs` landed here. Its value is the mapping: the public `v0.8.0` release is pinned to commit `e652ffc...`, whose subject line is "host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered output". This rules out a local-only tag or a divergent history in the checkout: the local tag and the published release name the same commit object.

## Limits
- Corroborates the release identity and the tag-to-commit mapping, not the content of the commit (that evidence is the local `git show v0.8.0:src/main.rs`).
- Release timestamp is 21 Jun 2026 23:45 UTC; the local commit date is 22 Jun 2026 00:43 +0100 — the same instant, so no conflict.
- A websearch cross-check for the same terms hit a rate limit (HTTP 429) and returned nothing; no second search engine was substituted.
