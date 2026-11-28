---
{
  "id": "rn_mx0ocgc3sbwo",
  "title": "Local direct observation: ripgrep 15.2.0 (+pcre2) behaves as documented for prose scans",
  "kind": "source",
  "summary": "A direct run of the locally installed rg 15.2.0 on 2026-11-28 confirmed regex-only matching, that the default engine rejects look-around while -P (PCRE2) accepts it, and that --type md, -U/--multiline-dotall, -F and -l all work on prose files.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [],
  "confidence": "checked",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T17:18:39.027Z",
  "updatedAt": "2026-11-28T17:18:39.027Z",
  "runId": "rr_mx0o5rdp"
}
---

## What was observed (not from the web: a direct run on this machine)
Environment: `/usr/bin/rg` on Linux, working dir `/tmp/opencode/plan0113/selection/hffmnnj-house-rg-ast-grep/work`.

`rg --version` output, first lines:
```
ripgrep 15.2.0
features:+pcre2
simd(compile):+SSE2,-SSSE3,-AVX2
simd(runtime):+SSE2,+SSSE3,+AVX2
```

Fixture: a temp tree with `docs/CHANGELOG.md` (wrapped prose), `notes.txt`, and `main.go` (prose in a `//` comment).

- `rg -in "deprecat" .` matched all three files, including prose inside the Go comment: rg matches text bytes per line and is not restricted by file kind.
- `rg --type-list | grep markdown` → `markdown: *.markdown, *.md, *.mdown, *.mdwn, *.mdx, *.mkd, *.mkdn`; `rg --type md` then narrowed the same search to prose files only.
- `rg -U --multiline-dotall "continues\nand wraps"` matched across a wrapped-line boundary (line-oriented default, opt-in multiline).
- `rg "(?<=old )flag"` → `rg: regex parse error` on the default engine; `rg -P "(?<=old )flag"` matched. Direct evidence that the default query language is a regular-expression dialect without look-around, and that PCRE2 is an opt-in engine flag.
- `rg -il "deprecat"` returned a clean file list usable in a pipeline.
- There is no `--license` flag in this build (`rg: unrecognized flag --license`), so license text has to come from the repository's LICENSE files.

## Limits
Local build only: feature set (`+pcre2`) is build-specific and may differ in other distributions of ripgrep. Version 15.2.0 is what is installed here, not necessarily the newest upstream release. This is one observation of one binary, so it corroborates upstream docs but is not an independent second origin for any claim.
