---
{
  "id": "rn_mx0oldx0g76n",
  "title": "ast-grep query language: tree-sitter-based structural patterns ($A, $$$ARGS) plus YAML rule files (id/language/rule/constraints)",
  "kind": "finding",
  "summary": "ast-grep has two query layers. (a) Structural pattern syntax parsed into a tree-sitter syntax tree: `$NAME` matches one AST node, `$$$`/`$$$ARGS` match zero or more, repeated names capture, `$$VAR` matches unnamed nodes. (b) YAML rule files (id, language, rule, constraints, fix) for project-wide scans via `ast-grep scan`. The technology making patterns structural is tree-sitter AST/CST parsing.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://ast-grep.github.io/guide/pattern-syntax.html",
      "title": "Pattern Syntax — ast-grep guide",
      "accessedAt": "2026-11-28",
      "quote": "ast-grep uses pattern code to construct AST tree and match that against target code."
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep.github.io/main/website/advanced/faq.md",
      "title": "ast-grep FAQ (markdown source)",
      "accessedAt": "2026-11-28",
      "quote": "rule:\n  pattern: $HOOK($$$ARGS)\nconstraints:\n  HOOK: { regex: '^use' }"
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:25:35.796Z",
  "updatedAt": "2026-11-28T18:07:37.086Z",
  "runId": "rr_mx0o5rdp"
}
---

Evidence (docs/advanced/faq.md and docs/guide/pattern-syntax.md, accessed 2026-11-28):
- Pattern layer: "ast-grep uses pattern code to construct AST tree and match that against target code." "Meta variables start with the `$` sign, followed by a name composed of upper case letters `A-Z`, underscore `_` or digits `1-9`. `$META_VARIABLE` is a wildcard expression that can match any single AST node." "We can use `$$$` to match zero or more AST nodes, including function arguments, parameters or statements." "the pattern `$A == $A`" reuses captures. WARNING: "Pattern code must be valid code that tree-sitter can parse."
- YAML rule layer: the FAQ shows a real rule file `id: recursive-call / language: JavaScript / rule: all: [pattern: 'function $F() { $$$ }', has: {pattern: '$F()', stopBy: end}]`, and a constraints example `rule:\n  pattern: $HOOK($$$ARGS)\nconstraints:\n  HOOK: { regex: '^use' }`. The rule object reference catalogs rule keys; docs sidebar lists `fix`, `transformation`, `rewriter` under Rule Config (YAML). scan CLI: `-r, --rule <RULE_FILE>`, `--inline-rules <RULE_TEXT>`, config default `sgconfig.yml`.
- Underlying tech: tree-sitter (README: "core is an algorithm to search and replace code based on abstract syntax tree produced by tree-sitter"; workspace Cargo.toml depends on tree-sitter 0.27.0).

Verifier(2026-11-28) reopened website/guide/pattern-syntax.md: "ast-grep uses pattern code to construct AST tree and match that against target code", "$META_VARIABLE is a wildcard expression that can match any **single** AST node", "We can use `$$$` to match zero or more AST nodes, including function arguments, parameters or statements... for example: `console.log($$$ARGS)`", "You can reuse same name meta variables... the pattern `$A == $A`", "Use double dollar signs like `$$UNNAMED` to match unnamed nodes", and "Pattern code must be valid code that tree-sitter can parse." YAML rule layer confirmed in website/advanced/faq.md (id/language/rule all: [pattern, has+stopBy: end] and the verbatim `rule: pattern: $HOOK($$$ARGS) constraints: ...` example). Note paths are website/<...>.md on ast-grep.github.io@main (website/docs/... 404s).
