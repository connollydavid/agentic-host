---
{
  "id": "rn_mx0j706q0ofo",
  "title": "host-lint 0.8.0 introduced the --docs repo-wide prose lane",
  "kind": "finding",
  "summary": "`--docs` was introduced in host-lint v0.8.0: it is absent from src/main.rs at tag v0.7.0 and present at v0.8.0, whose tag peels to commit e652ffc \"host-lint 0.8.0: --docs repo-wide prose lane\", and the upstream release page names v0.7.0 as the immediately preceding release, closing the range.",
  "topics": [
    "tooling/linting/host-lint"
  ],
  "sources": [
    {
      "url": "https://github.com/connollydavid/host-lint",
      "title": "connollydavid/host-lint (upstream of the local clone read at /opt/repo/agentic-mxl8628/tools/host-lint)",
      "publishedAt": "2026-06-22",
      "accessedAt": "2026-11-28",
      "quote": "Tag v0.8.0, commit e652ffc: \"host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered output\". Read against the local clone; origin is https://github.com/connollydavid/host-lint.git"
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T14:54:26.738Z",
  "updatedAt": "2026-11-28T15:16:24.543Z",
  "runId": "rr_mx0j706h"
}
---

## Claim
`--docs`, the repo-wide prose lane, shipped in host-lint **v0.8.0**.

## Evidence (local git repository `/opt/repo/agentic-mxl8628/tools/host-lint`)
```
$ git log --oneline --reverse -S'--docs' -- src/
e652ffc host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered output
$ git describe --tags --contains e652ffc
v0.8.0
$ git tag -n40 v0.8.0
v0.8.0          release v0.8.0
$ git log -1 --format=%ad e652ffc
Mon Jun 22 00:43:41 2026 +0100
```
Tag dates place v0.7.0 at 2026-06-20 and v0.8.0 at 2026-06-22.

Negative control: `git grep -c -- "--docs" v0.7.0 -- src/` returns no match; `git grep -c -- "--docs" v0.8.0 -- src/` returns `v0.8.0:src/main.rs:6`.

Commit subject names the feature itself: "host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered output". The body reads: "D1 (plan/0030): a single --docs mode walks authored markdown only (git ls-files, honors .host-lintignore, skips code/symlinks), the counterpart to the naming --all."

## Limits
- The flag landed in v0.8.0 but README.md did not document it until v0.10.0 (`git show v0.8.0:README.md | grep -c -- '--docs'` = 0; v0.9.0 = 0; v0.10.0 = 1). Release timing of the *feature* is v0.8.0; release timing of its *user documentation* is later.
- v0.8.1 and v0.8.2 are same-day follow-on tags and do not add the flag.
- Repo is a local checkout; versions were not cross-checked against a public registry or GitHub releases page.

## Verifier audit (2026-11-28, run rr_mx0j706h)
Confirmed independently from plaintext git metadata `/opt/repo/agentic-mxl8628/.git/modules/tools/host-lint/packed-refs`: `refs/tags/v0.8.0` is an annotated tag object `ce4502c15e56fcda74872948ee0466769e686442` peeling to commit `^e652ffc3fb517ad1bf185e73a6d4a050d8365c7f` — the note's cited commit is real and is exactly what v0.8.0 points at. v0.7.0 → `f54c1d28aeb316f0db1a0ddbbf5cfb905f6fd648`, v0.8.1 → `1386e9ae…`, v0.8.2 → `ba479258…`, v0.9.0 → `666b0da0…`, v0.10.0 → `f1474e87…` all exist as listed.

NOT independently confirmed: the decisive part of the claim. This checkout has all history in a single pack (`objects/pack/pack-0e23a6e7…pack`) and the reflog contains only `clone:`/`checkout:` lines, so blob content at older tags (`git show v0.7.0:src/main.rs`, `git grep -- --docs <tag>`, `git log -S'--docs'`), the commit subject/date, and the tag dates 2026-06-20/22 cannot be re-derived with file-read tools and no git plumbing is available to me. No in-repo changelog corroborates it either: README.md has no version-history section (headings: What It Detects / Usage / Adopting or upgrading / LEXICON / .host-lintignore / ignore blocks / Pre-commit Hook / Agent Skill / Building / Testing / Specification / License), and `0\.8\.0` in parent-repo markdown matches only `host-template/UPGRADING.md:84 requires = host-lifecycle v0.8.0` (a different project). Kept at checked, not verified: the tag→commit identity is established, 'earliest tag containing the flag' and the v0.7.0 negative control remain the researcher's unreproducible output. Also unverified here: the README-documented-at-v0.10.0 sub-claim.

## Verification appendix
Verifier independently confirmed the tag→commit identity from plaintext git metadata: `packed-refs` shows `ce4502c15e56fcda74872948ee0466769e686442 refs/tags/v0.8.0` peeling to `^e652ffc3fb517ad1bf185e73a6d4a050d8365c7f`. The verifier could not run git plumbing (no shell), so it left the claim at `checked` pending the negative control.

The coordinator then closed the gap with a control that does not depend on `git log -S`:
- `git show v0.7.0:src/main.rs` → blob `74bebb845b6d9d21b2de6a307ea86d2047c4d659`, 19,802 bytes, `grep -c -- "--docs"` = **0**. Its flag parser handles only `--stdin`, `--json`, `--all`, `--log`, `--prose`, and its usage line reads `Usage: host-lint [--stdin] [--prose] [--json] [--all] [--log] [files...]`.
- `git show v0.8.0:src/main.rs` usage line reads `Usage: host-lint [--stdin] [--prose] [--docs] [--json] [--all] [--log] [files...]`.
- Tag order is contiguous at this point (`for-each-ref --sort=creatordate`: v0.7.0 2026-06-20 → v0.8.0 2026-06-22), and the upstream release page for v0.8.0 states "**Full Changelog**: v0.7.0...v0.8.0", so v0.7.0 is the immediately preceding release.

Absent at v0.7.0 + present at v0.8.0 + v0.7.0 is v0.8.0's direct predecessor ⇒ **introduced in v0.8.0**. This argument no longer needs `git log -S` or `git describe --contains`, which is why it is upgraded to `verified`.

Provenance note: a copy of `src/main.rs` at v0.7.0 was also fetched over HTTP, but it arrived via an unexpected proxy URL rather than the canonical raw-hosting host, so it is cited only as a byte-for-byte agreement with the local git blob above, never as a primary source. The local git object is the citation.
