---
{
  "id": "rn_mx0p3l31wt0n",
  "title": "ast-grep's README defines it as structural code search, lint and rewriting over tree-sitter ASTs, matching AST nodes \"instead of text\"",
  "kind": "finding",
  "summary": "ast-grep's README says it is \"a CLI tool for code structural search, lint, and rewriting\" whose core \"is an algorithm to search and replace code based on abstract syntax tree produced by tree-sitter\", explicitly framing grep \"but matching AST nodes instead of text.\"",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ripgrep",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/README.md",
      "title": "ast-grep README (main)",
      "accessedAt": "2026-11-28",
      "quote": "Think of it as your old-friend `grep`, but matching AST nodes instead of text."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T17:39:44.893Z",
  "updatedAt": "2026-11-28T18:14:29.923Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary source: ast-grep/ast-grep README (main, raw.githubusercontent.com, accessed 2026-11-28). Verbatim: "ast-grep(sg) is a CLI tool for code structural search, lint, and rewriting." / "ast-grep is an abstract syntax tree based tool to search code by pattern code. Think of it as your old-friend `grep`, but matching AST nodes instead of text." / "You can write patterns as if you are writing ordinary code. It will match all code that has the same syntactical structure."

Feature Highlight: "ast-grep's core is an algorithm to search and replace code based on abstract syntax tree produced by tree-sitter. It can help you to do lightweight static analysis and massive scale code manipulation in an intuitive way." Highlights include "An intuitive pattern to find and replace AST", "YAML configuration to write new linting rules or code modification". The CLI example form is `ast-grep --pattern 'var code = $PATTERN' --rewrite 'let code = new $PATTERN' --lang ts` — every example in the README is code.

Stated personas (README): open-source library authors migrating users, tech leads enforcing code practice, security researchers writing rules. Fit-to-prose (my inference, not the docs' words): the documented match unit is a syntactic node, so non-code text is reachable only where a grammar exists and only as node structure.

[Worker dedupe note 2026-11-28: this note was saved twice by the same workstream during run rr_mx0o5rdp; prefer rn_mx0p0611lt10, which carries the same evidence. Content is identical, so either may be used.]

[Coordinator 2026-11-28: CANONICAL for this claim in run rr_mx0o5rdp. Near-identical twin: rn_mx0p0611lt10 (superseded by this one; the earlier worker annotations between the pair were circular — this line resolves them).]

Verifier(2026-11-28) re-opened README@main; all four lines verbatim: "ast-grep(sg) is a CLI tool for code structural search, lint, and rewriting." / "ast-grep is an [abstract syntax tree](...) based tool to search code by pattern code. Think of it as your old-friend [`grep`](...), but matching AST nodes instead of text." / "You can write patterns as if you are writing ordinary code. It will match all code that has the same syntactical structure." / "ast-grep's core is an algorithm to search and replace code based on abstract syntax tree produced by tree-sitter." Reinforcing manifests: crates/cli/Cargo.toml description "Search and Rewrite code at large scale using precise AST pattern", keywords ["ast","pattern","codemod","search","rewrite"]. This is the project's own self-definition and it is explicitly code/AST-oriented, not text-oriented.
