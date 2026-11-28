---
{
  "id": "rn_mx0oldx06ydh",
  "title": "Yes — ast-grep expresses syntax-tree queries: patterns match the full syntax tree and rule operators (kind, pattern, inside, has, follows, precedes, all, any, not) navigate AST nodes",
  "kind": "finding",
  "summary": "ast-grep can express syntax-tree queries. The docs state patterns \"can search through the full syntax tree, so pattern can also match nested expression\", and the rule-object reference defines tree-navigation operators: atomic (pattern, kind, regex, nthChild, range), relational (inside, has, precedes, follows with stopBy/field), and composite (all, any, not, matches). Example from the docs: pattern `a + 1` matches `funcCall(a + 1)` and nested occurrences; kind: call_expression; inside/has with stopBy: end.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://ast-grep.github.io/guide/pattern-syntax.html",
      "title": "Pattern Syntax — ast-grep guide",
      "accessedAt": "2026-11-28",
      "quote": "The pattern code can search through the full syntax tree, so pattern can also match nested expression."
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep.github.io/main/website/reference/rule.md",
      "title": "Rule Object Reference (markdown source)",
      "accessedAt": "2026-11-28",
      "quote": "Relational rules filter matched target according to their position relative to other nodes. Composite rules use logic operation all/any/not to compose the above rules to larger rules."
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:25:35.796Z",
  "updatedAt": "2026-11-28T18:07:37.087Z",
  "runId": "rr_mx0o5rdp"
}
---

Real quoted example rule (docs FAQ, 'Why is rule matching order sensitive?', accessed 2026-11-28):
```yml
id: recursive-call
language: JavaScript
rule:
  all:
  - pattern: function $F() { $$$ }
  - has:
      pattern: $F()
      stopBy: end
```
Other quoted evidence:
- pattern-syntax page: "ast-grep uses pattern code to construct AST tree and match that against target code. The pattern code can search through the full syntax tree, so pattern can also match nested expression." (example: pattern `a + 1` matches `deeplyNested({ target: a + 1 })`)
- Rule Object Reference (reference/rule.md): "Atomic rules are the most basic rules to match AST nodes. Relational rules filter matched target according to their position relative to other nodes. Composite rules use logic operation all/any/not to compose the above rules to larger rules." `kind: call_expression`; `inside: { pattern: 'class $TEST { $$$ }', stopBy: end, field: body }`; `has`, `precedes` ("must appear before another node matching the precedes sub-rule"), `follows` ("must appear after...").

Verifier(2026-11-28) reopened website/reference/rule.md on main: "Atomic rules are the most basic rules to match AST nodes. Relational rules filter matched target according to their position relative to other nodes. Composite rules use logic operation all/any/not..." and its section headings are exactly Atomic: `pattern`, `kind`, `regex`, `nthChild`, `range`; Relational: `inside`, `has`, `precedes`, `follows`; Composite: `all`, `any`, `not`, `matches` — every operator named in the claim is documented. Node/tree matching (not just speed) is stated in pattern-syntax.md: "The pattern code can search through the full syntax tree, so pattern can also match nested expression".
