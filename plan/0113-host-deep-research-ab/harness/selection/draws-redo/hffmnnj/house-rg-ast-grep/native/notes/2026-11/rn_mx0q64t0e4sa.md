---
{
  "id": "rn_mx0q64t0e4sa",
  "title": "Direct test: ast-grep's `--strictness template` still does not match a word in Markdown prose; `-l` is `--lang` and `--globs` (not `--include`) is the filter flag",
  "kind": "finding",
  "summary": "On the official ast-grep 0.51.3 binary, `--strictness template -p deprecate` on a Markdown file whose text contains that word still produced no match, so the documented \"match text only\" strictness is not a prose text-search mode. `-l markdown` behaves as `--lang`, `--globs` is accepted while `--include` errors, and `--stdin` without a language fails with \"Language must be specified for code from StdIn.\"",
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
  "links": [
    "rn_mx0piyh3t34g",
    "rn_mx0piyh3lb0f",
    "rn_mx0pfmdb3rxv"
  ],
  "createdAt": "2026-11-28T18:09:43.380Z",
  "updatedAt": "2026-11-28T18:09:43.380Z",
  "runId": "rr_mx0o5rdp"
}
---

## Kind / status
fact — direct observation of the shipped 0.51.3 binary; corroborates rn_mx0piyh3t34g and rn_mx0piyh3lb0f, which were established from docs/source reading.

## Observed output (`/tmp/opencode/rg-sg-demo`, 2026-11-28)
```
$ ast-grep run --lang markdown --strictness template -p 'deprecate' docs/CHANGELOG.md
(no output — no match, although the file's text contains "deprecate")

$ ast-grep run -l markdown -p 'We **deprecate** the old flag in 2026.' docs/CHANGELOG.md
docs/CHANGELOG.md:3:We **deprecate** the old flag in 2026.      # -l is --lang, not files-with-matches

$ ast-grep scan --rule rules/prose.yml --globs '**/*.md' .      # accepted, matched the paragraph
$ ast-grep scan --rule rules/prose.yml --include '*.txt' .
error: unexpected argument '--include' found
  tip: a similar argument exists: '--include-metadata'

$ echo 'deprecation notice' | ast-grep run -p 'deprecation' --stdin
Error: Language must be specified for code from StdIn.
Help: Please use `--lang` to specify the code language.

$ ast-grep scan --rule rules/prose.yml --inspect summary .
sg: summary|project: isProject=false
```

## Inference (labelled)
The docs describe `template` strictness as "match text only, node kinds are ignored", which could be read as an escape hatch for prose. In practice it changes how a *pattern* is compared against nodes of an already-parsed file; it does not make a bare word match, because there is still no text node for a word in that grammar and still no parser at all for .txt. So no documented ast-grep mode performs word-level prose search.

## Limits
0.51.3, x86_64-linux, one Markdown fixture with `kind: paragraph`/`kind: section` node kinds confirmed valid and `heading`/`heading_content` rejected. I did not enumerate the full Markdown grammar node set, and did not test custom-language registration (documented, unevaluated) which could in principle load an .rst or text grammar.
