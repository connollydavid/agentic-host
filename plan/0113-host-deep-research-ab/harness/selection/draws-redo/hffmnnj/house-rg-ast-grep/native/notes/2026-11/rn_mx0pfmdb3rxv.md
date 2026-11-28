---
{
  "id": "rn_mx0pfmdb3rxv",
  "title": "Direct test: ast-grep patterns match whole syntax-tree nodes, not substrings — but `kind: paragraph` + `regex` does query Markdown prose structurally",
  "kind": "finding",
  "summary": "On ast-grep 0.51.3, `-p 'deprecate'` finds nothing in a Markdown file that contains the word, while rg finds it; a pattern must match a node (the whole line did match). Prose IS reachable as a syntax-tree query via a YAML rule such as `kind: paragraph` with a `regex: deprecat` constraint, which matched the paragraph node spanning lines 3-6.",
  "topics": [
    "dev-tools/ast-grep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://github.com/ast-grep/ast-grep/releases/download/0.51.3/app-x86_64-unknown-linux-gnu.zip",
      "title": "ast-grep 0.51.3 release binary",
      "publishedAt": "2026-11-16",
      "accessedAt": "2026-11-28"
    }
  ],
  "confidence": "checked",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T17:49:06.431Z",
  "updatedAt": "2026-11-28T18:07:37.094Z",
  "runId": "rr_mx0o5rdp"
}
---

## Kind / status
fact (observations) + clearly separated inference.

## Observed output (ast-grep 0.51.3, `/tmp/opencode/rg-sg-demo`)
```
$ ast-grep run --lang markdown -p 'deprecate' docs/CHANGELOG.md      -> no match, exit=1
$ ast-grep run --lang markdown -p 'We **deprecate** the old flag in 2026.' docs/CHANGELOG.md
docs/CHANGELOG.md:3:We **deprecate** the old flag in 2026.
docs/CHANGELOG.md:4:This sentence continues
docs/CHANGELOG.md:5:and wraps onto the next line.

# rules/prose.yml: language: markdown; rule: {kind: paragraph, regex: deprecat}
$ ast-grep scan --rule rules/prose.yml .
note[prose-mentions-deprecate]: markdown paragraph mentioning deprecation
  ┌─ docs/CHANGELOG.md:3:1
3 │ ╭ We **deprecate** the old flag in 2026.
6 │ │ 
  │ ╰^

# for the same task, rg needs no rule file and no language:
$ rg -n --type md 'deprecat' .
./docs/CHANGELOG.md:3:We **deprecate** the old flag in 2026.
```
A bare word is not a node in the Markdown tree, so `-p deprecate` matches nothing; the paragraph node that contains it does match when addressed by `kind` plus a `regex` constraint, and the match region is the whole node (lines 3-6), not the word.

## Inference (not stated by any source)
This is the structural difference that matters for a prose scan: ast-grep's unit of matching is a syntax-tree node, so a word-level or line-level prose search has to be re-expressed as "which node kind contains this text", per file format, with a rule file per language. rg's unit of matching is a line (or a span under -U), which is what prose scanning needs. ast-grep's `regex` is a node-scoped constraint, not a search mode. Note that a `regex` rule inside a YAML file means ast-grep does accept regular-expression *constraints*; that does not make regex its primary query language.

## Limits
Only `kind: paragraph` and `kind: section` were confirmed as valid Markdown kinds in this build; `kind: heading` and `kind: heading_content` were rejected as invalid, so the exact Markdown node-kind vocabulary is wider than tested and was not enumerated. Single scratch fixture; no claim about rule behavior on large real-world Markdown corpora.

Verifier(2026-11-28) RUN OUTPUTS NOT INDEPENDENTLY VERIFIED — blocked for the same reason (no shell; binary not rerun). One element IS independently supported by the docs I reopened: website/reference/rule.md states a `regex` rule "is not positive because it can match a node of any kind when the regex finds a match anywhere in the node's full text", i.e. regex really is a node-scoped constraint rather than a text search mode, and rule.md's atomic rules are "the most basic rules to match AST nodes". The specific -p 'deprecate' no-match vs kind: paragraph + regex: deprecat match, and the line 3-6 match region, remain the coordinator's observation.
