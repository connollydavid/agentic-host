---
{
  "id": "rn_mx0p9pjynan0",
  "title": "ripgrep's current release is 16.0.0, dated 2026-11-22 (per its CHANGELOG and GitHub releases API)",
  "kind": "finding",
  "summary": "As of 2026-11-28 the latest ripgrep release is 16.0.0, whose CHANGELOG entry is dated 2026-11-22 and whose master Cargo.toml carries version = \"16.0.0\". All identity claims in this run are stated for 16.0.0 / master.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/CHANGELOG.md",
      "title": "ripgrep CHANGELOG.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "16.0.0 (2026-11-22) ===================  ripgrep 16 is a new major version release of ripgrep that mostly has bug fixes, some minor performance improvements and a small number of new features."
    },
    {
      "url": "https://api.github.com/repos/BurntSushi/ripgrep/releases/latest",
      "title": "GitHub releases API, BurntSushi/ripgrep latest",
      "accessedAt": "2026-11-28",
      "quote": "\"tag_name\":\"16.0.0\",\"target_commitish\":\"master\",\"name\":\"16.0.0\",\"draft\":false"
    }
  ],
  "confidence": "verified",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T17:44:30.622Z",
  "updatedAt": "2026-11-28T18:07:37.096Z",
  "runId": "rr_mx0o5rdp"
}
---

## Evidence (2026-11-28)
CHANGELOG.md (raw.githubusercontent.com/BurntSushi/ripgrep/master/CHANGELOG.md), first heading: "16.0.0 (2026-11-22) ===================  ripgrep 16 is a new major version release of ripgrep that mostly has bug fixes, some minor performance improvements and a small number of new features."

16.0.0 highlights relevant to file filtering in a prose scan:
- "There is now an --in flag for telling which files ripgrep should search by pointing to another containing line delimited file paths. (There is also a corresponding --in0 flag for NUL delimited file paths.)"
- "ripgrep now has a -G/--glob-not flag, which is recommended in lieu of using ! to negate a glob. That is, -g '!*.toml' can now be spelled as -G '*.toml'."
- "ripgrep now respects a new RIPGREP_THREADS environment variable for setting the default number of threads"; "Add --max-bytes flag to limit bytes per file"; "Add POSIX character class support in bracket expressions"; riscv64 back in the release pipeline.

GitHub releases API (https://api.github.com/repos/BurntSushi/ripgrep/releases/latest): tag_name "16.0.0", name "16.0.0", draft false, target_commitish "master", html_url https://github.com/BurntSushi/ripgrep/releases/tag/16.0.0, published by github-actions[bot]. (I read the identity fields; I did not separately note the exact published_at timestamp string.)

Cargo.toml on master: version = "16.0.0"  #:version — consistent with 16.0.0 being released. rust-version = "1.96".

## Conflicts / nuances to carry into the report
- The local machine observation saved earlier in this run (rn_mx0ocgc3sbwo) used rg 15.2.0 (+pcre2). Behavioral claims verified locally therefore apply to 15.2.0; the documentation quotes here are from master/16.0.0. The features relevant to this comparison (line-oriented regex matching, dual license, -P PCRE2, -U/--multiline-dotall, -F, -w, -i, --type/--glob, default ignore rules) are unchanged between them per the docs read here.
- The README's Debian install snippet still shows a ripgrep_14.1.1 .deb URL. That is a stale example path in the instructions, not the project's current version; the CHANGELOG and releases API both say 16.0.0.

## Locator
CHANGELOG.md and Cargo.toml at master; api.github.com/repos/BurntSushi/ripgrep/releases/latest. Read 2026-11-28.

Verifier(2026-11-28) reopened CHANGELOG.md@master first heading: "16.0.0 (2026-11-22) ===================" and api.github.com/repos/BurntSushi/ripgrep/releases/latest: tag_name "16.0.0", name "16.0.0", draft false, published_at 2026-11-22T22:59:48Z, created_at 2026-11-22T22:54:54Z, target_commitish master. Changelog date and GitHub publish date AGREE (both 2026-11-22), so the date basis is unambiguous. Cargo.toml@master version = "16.0.0".
