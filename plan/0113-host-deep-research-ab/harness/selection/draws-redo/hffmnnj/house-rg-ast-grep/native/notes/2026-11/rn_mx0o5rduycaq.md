---
{
  "id": "rn_mx0o5rduycaq",
  "title": "Plan: ripgrep vs ast-grep for a repository-wide prose scan",
  "kind": "plan",
  "summary": "Standard-tier comparison of rg and sg across implementation language, license, query language, and syntax-tree query capability, scoped to scanning prose repository-wide. Three researcher workstreams plus one verifier pass.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ripgrep",
    "dev-tools/ast-grep"
  ],
  "sources": [],
  "confidence": "checked",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:13:26.754Z",
  "updatedAt": "2026-11-28T17:13:26.754Z",
  "runId": "rr_mx0o5rdp"
}
---

## Question
Compare ripgrep (`rg`) and ast-grep (`sg`) for a repository-wide prose scan. For each tool name: (1) implementation language, (2) license, (3) query language, and (4) say which one can express a syntax-tree query.

## Assumptions (stated, no clarifying questions)
- 'Prose scan' = searching natural-language text at scale across a repo: Markdown, reStructuredText, txt, comments, docs/ directories, and prose embedded in source comments. Not searching code structure.
- 'Query language' = the language or syntax a user writes to express what to match (regex vs structural pattern/YAML rules).
- License = the project's declared license at time of access, from the repository's own LICENSE/Cargo.toml/README, not a third-party summary.
- Current stable releases as of 2026-11-28; note version numbers where the source gives them.

## Tier and envelope
Standard (bounded comparison, breadth-first: independent sub-questions per tool).
3 researchers x ~25 tool calls. At most 1 follow-up round. One verifier pass on the decisive claims (implementation language, license, query-language identity, syntax-tree capability).

## Workstreams
1. ripgrep identity and mechanics: implementation language, dual license (MIT / Unlicense) with exact wording, regex engine(s) and documented regex syntax, PCRE2 opt-in flag, line-oriented matching, multiline mode, file-type/glob filtering, no syntax-tree awareness. Primary: github.com/BurntSushi/ripgrep README, LICENSE-MIT, LICENSE-UNLICENSE, Cargo.toml, docs/FAQ.md, docs/USAGE.md, man page.
2. ast-grep identity and mechanics: implementation language, license, pattern/structural query syntax built on tree-sitter, YAML rule files, `sg` binary name, syntax-tree (`kind`/`pattern`/`inside`/`has`/`follows`) rule operators, and whether prose/markdown/plain text is supported at all. Primary: github.com/ast-grep/ast-grep README, LICENSE, Cargo.toml, ast-grep.rs docs (guide/pattern, reference/rule, reference/core/kit).
3. Prose-scan fitness for both: documented design goals, performance guidance, what each tool's own docs say about searching text/docs, ast-grep's language detection and tree-sitter parser requirements for markdown/text, ripgrep's prose-oriented flags (-i, -w, -U/--multiline, --type/--glob, -F fixed string), and any documented limits (e.g. ast-grep needing a parser; ripgrep's line-based model).

## Source rules
Prefer primary sources: the project's own repository files and official docs. Avoid SEO blog posts, package-registry mirror pages, and AI summary sites as the origin of a claim. GitHub raw file URLs are acceptable primary reads. Record exact license strings and short quotes.

## Evidence and stop conditions
One claim per finding note, `unverified` confidence, with URL + accessedAt 2026-11-28 + a real short quote. Stop when all four sub-questions per tool are answered from read sources, or after the budget.

## Output
Markdown report in the working directory `rg-vs-ast-grep-prose-scan.md`, saved as a `report` note, with a comparison table and explicit syntax-tree verdict.
