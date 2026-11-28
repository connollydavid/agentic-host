---
{
  "id": "rn_mx0oldx1qocs",
  "title": "ast-grep primary sources (repo manifests, LICENSE, README, official docs) — passages read 2026-11-28",
  "kind": "source",
  "summary": "Record of primary sources read for the ast-grep workstream: the GitHub repo's workspace/crate manifests, LICENSE, and README; live docs pages on ast-grep.github.io (pattern-syntax, cli/scan); the docs' GitHub-hosted markdown (reference/languages, reference/cli, reference/rule, advanced/faq, cheatsheet/rule); and the GitHub releases API — with key quoted passages and the access-route caveat (live docs site intermittently 403'd, so the raw-markdown route was used for the rest).",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/README.md",
      "accessedAt": "2026-11-28",
      "quote": "Think of it as your old-friend grep, but matching AST nodes instead of text."
    },
    {
      "url": "https://ast-grep.github.io/guide/pattern-syntax.html",
      "accessedAt": "2026-11-28"
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep.github.io/main/website/reference/languages.md",
      "accessedAt": "2026-11-28"
    },
    {
      "url": "https://api.github.com/repos/ast-grep/ast-grep/releases/latest",
      "accessedAt": "2026-11-28"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:25:35.797Z",
  "updatedAt": "2026-11-28T17:25:35.797Z",
  "runId": "rr_mx0o5rdp"
}
---

Routes & key passages:
1. https://raw.githubusercontent.com/ast-grep/ast-grep/main/README.md — "ast-grep is an abstract syntax tree based tool to search code by pattern code. Think of it as your old-friend grep, but matching AST nodes instead of text." "ast-grep's core is an algorithm to search and replace code based on abstract syntax tree produced by tree-sitter." Install: npm @ast-grep/cli (Node 20+), pip ast-grep-cli, brew, `cargo install ast-grep --locked`.
2. .../main/Cargo.toml — version 0.51.3, license = "MIT", edition 2024, rust-version 1.90.0, tree-sitter 0.27.0, and `ignore = { version = "0.4.22" }` (note: ast-grep depends on ripgrep's `ignore` crate for file traversal — a cross-link relevant to the comparison).
3. .../main/LICENSE — MIT, Copyright (c) 2022 Herrington Darkholme.
4. .../main/crates/cli/Cargo.toml — bins ast-grep + sg(alias.rs).
5. https://ast-grep.github.io/guide/pattern-syntax.html (live page, read OK) — metavariable docs; footer "Made with ❤️ with Rust"; "Edit this page" link reveals docs source repo github.com/ast-grep/ast-grep.github.io, `website/` dir (fallback route).
6. https://ast-grep.github.io/reference/cli/scan.html (live page, read OK) — scan options, sgconfig.yml, --inspect skip reasons, built-in rules.
7. raw.githubusercontent.com/ast-grep/ast-grep.github.io/main/website/reference/languages.md — 28-row language table incl. Markdown row; languageGlobs tip.
8. .../website/reference/cli.md — global options; run/scan/outline/test/new/lsp subcommands; --lang inference wording.
9. .../website/reference/rule.md — full rule object catalog with examples.
10. .../website/advanced/faq.md — constraints example, recursive-call rule, tree-sitter parse requirement, no multi-language rules, "ast-grep at the moment does not support ... scope analysis / type information / control flow analysis".
11. .../website/cheatsheet/rule.md — atomic/relational/composite/utility cheat sheets; `rules:`/`utils:` config example.
12. https://api.github.com/repos/ast-grep/ast-grep/releases/latest — 0.51.3, published 2026-11-16.
Access issue: ast-grep.github.io returned intermittent 403s via the fetch proxy (4 failed fetches across two retry rounds); two live pages read successfully first, then the GitHub-markdown fallback was used; content from both routes is consistent. ast-grep.rs legacy domain not tested (docs site pages indicate ast-grep.github.io is live and canonical).
