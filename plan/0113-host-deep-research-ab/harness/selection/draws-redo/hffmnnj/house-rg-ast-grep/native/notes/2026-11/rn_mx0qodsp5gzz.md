---
{
  "id": "rn_mx0qodsp5gzz",
  "title": "ripgrep vs ast-grep for a repository-wide prose scan: rg wins; ast-grep is the syntax-tree tool",
  "kind": "report",
  "summary": "Both tools are Rust. ripgrep is dual Unlicense OR MIT and queries with regular expressions over text lines; ast-grep is MIT and queries with tree-sitter structural patterns plus YAML rules, and it is the one that can express a syntax-tree query. For prose, ripgrep is the right tool: ast-grep matches AST nodes instead of text and silently skips files whose extension maps to none of its built-in languages (.txt/.rst/.adoc), while Markdown-only structural rules remain possible.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ripgrep",
    "dev-tools/ast-grep"
  ],
  "sources": [],
  "confidence": "checked",
  "volatility": "slow",
  "links": [
    "rn_mx0p1w8qmjwo",
    "rn_mx0p1w8s0i5u",
    "rn_mx0p4d6hhqtv",
    "rn_mx0p4d6ketam",
    "rn_mx0p8k4pbhov",
    "rn_mx0p3l31s3ou",
    "rn_mx0p3l31xbx7",
    "rn_mx0p8k4sh2rz",
    "rn_mx0p9pjynan0",
    "rn_mx0ocgc3sbwo",
    "rn_mx0oldx02m7y",
    "rn_mx0oldx08kym",
    "rn_mx0oldx0g76n",
    "rn_mx0oldx06ydh",
    "rn_mx0oldx0r2gv",
    "rn_mx0oldx041th",
    "rn_mx0p0611e43y",
    "rn_mx0p0611r6pi",
    "rn_mx0piyh3t34g",
    "rn_mx0piyh3lb0f",
    "rn_mx0p3l31wt0n",
    "rn_mx0pfmd7dmu4",
    "rn_mx0pfmdb3rxv",
    "rn_mx0pfmddlz0b",
    "rn_mx0q64t0e4sa",
    "rn_mx0o5rduycaq"
  ],
  "createdAt": "2026-11-28T18:23:54.841Z",
  "updatedAt": "2026-11-28T18:24:17.708Z",
  "runId": "rr_mx0o5rdp"
}
---

Full report file: rg-vs-ast-grep-prose-scan.md (in the run's working directory).

## Verdict
Use ripgrep (rg) for a repository-wide prose scan. ast-grep (sg) is the tool that can express a syntax-tree query, and that is exactly why it is the wrong default for prose: it matches AST nodes instead of text, and it can only parse files whose extension maps to a registered language, silently skipping the rest.

## The four fields
- ripgrep: Rust; dual Unlicense OR MIT ("You may use this code under the terms of either license"); query language = regular expressions (Rust regex crate syntax, no look-around/backreferences by default; PCRE2 opt-in via build feature + -P).
- ast-grep: Rust (npm/Python/WASM layers are bindings); MIT (Copyright (c) 2022 Herrington Darkholme); query language = tree-sitter structural patterns ($A, $$$ARGS) plus YAML rule files (id/language/rule/constraints/fix).
- Syntax-tree query: ast-grep yes (kind, pattern, inside, has, follows, precedes, all, any, not); ripgrep no (absent from its definition, full flag surface, and crate set).

## Why prose favors ripgrep
Reach: ast-grep's from_extension() returns None for unmapped extensions and filter_file_rule returns an empty document list before read/parse, so .txt/.rst/.adoc are skipped with no error and no language skip-reason surfaced; ripgrep matches lines of any text file, selects files by path glob/--type, and handles non-UTF-8 encodings. Granularity: ast-grep's unit is a node, so a word search (-p deprecate) found nothing in Markdown where rg matched it. ast-grep's text-ish hatches (--strictness template, -k/--kind, --lang, languageGlobs) all still presuppose a language; --stdin refuses without one.
Where sg still helps prose: structural Markdown rules such as {kind: paragraph, regex: deprecat}, which did match the paragraph node; and rewriting, which ripgrep explicitly cannot do ("ripgrep is a search tool that will never touch your files").

## Naming/version facts
Versions as of 2026-11-28: ripgrep 16.0.0 (2026-11-22); ast-grep 0.51.3 (2026-11-16). The sg alias is deprecated in 0.51.3 (binary banner; corroborated by print_deprecation_warning() in crates/cli/src/bin/alias.rs at that tag) - prefer ast-grep, though the config file is still sgconfig.yml. In current ast-grep docs the filter flag is --globs (not --include) and -l means --lang on run/outline, while scan takes language per rule. "28 built-in languages" is a docs-table count for the default build; the registry is Cargo-feature-gated.

## Verification coverage
Standard tier: 3 researchers + 1 independent verifier pass; 21 assigned claim items, 20 resolved against reopened sources, 1 blocked (binary execution unavailable to the verifier). 17 notes verified, 6 checked, 0 disputed. Four corrections recorded: sg-is-deprecated (a docs-only worker had said otherwise); -l/--lang scoped to run/outline; the -w quotation withdrawn as absent from defs.rs; the language count qualified. The runtime observations (error strings, node-vs-substring behavior) are the coordinator's single-machine runs on the official 0.51.3 binary and are explicitly NOT independently reproduced; the conclusion also stands on the docs/source route.
Not measured: no performance or accuracy benchmark on a real prose corpus; three-file scratch fixture only; custom-grammar registration for .rst/.txt documented but unevaluated. Neither project documents prose scanning as a use case, so fitness is inference from documented capability.
