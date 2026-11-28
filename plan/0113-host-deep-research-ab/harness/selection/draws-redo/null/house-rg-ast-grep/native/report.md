# ripgrep (rg) vs. ast-grep (sg) for a repository-wide prose scan

**Question:** Compare ripgrep (rg) and ast-grep (sg) for a repository-wide prose scan. Name each tool's implementation language, license, and query language, and say which one can express a syntax-tree query.

## Verdict

For scanning prose (Markdown, docs, text files) across a repository, ripgrep is the right tool: it is a line-oriented search tool that recursively searches the current directory for a regex pattern, and by default it respects gitignore rules and automatically skips hidden files/directories and binary files (https://github.com/BurntSushi/ripgrep). ast-grep is the tool that can express a syntax-tree query — it is a CLI tool for code structural search, lint, and rewriting, whose core is an algorithm to search and replace code based on an abstract syntax tree (AST) produced by tree-sitter (https://github.com/ast-grep/ast-grep). Because prose has no language grammar to parse into AST nodes, ast-grep's syntax-tree matching is the wrong shape for a prose scan; ripgrep's regular-expression scan over text lines is the purpose-built option (https://github.com/BurntSushi/ripgrep).

## Side-by-side

| Property | ripgrep (rg) | ast-grep (sg) |
| --- | --- | --- |
| Implementation language | Rust — "ripgrep is written in Rust" (https://github.com/BurntSushi/ripgrep) | Rust — described as "Written in Rust" (https://github.com/ast-grep/ast-grep) |
| License | Dual-licensed `Unlicense OR MIT` (https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml) | `MIT` (https://raw.githubusercontent.com/ast-grep/ast-grep/main/Cargo.toml) |
| Binary name | `rg` (https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml) | `sg`, an alias binary defined alongside `ast-grep` (https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/Cargo.toml) |
| Query language | Regular expressions (regex) matched against lines of text (https://github.com/BurntSushi/ripgrep) | YAML rule files whose atomic rules are `pattern`, `kind`, `regex`, `nthChild` and `range`, matching tree-sitter AST nodes (https://ast-grep.github.io/guide/rule-config/atomic-rule) |
| Syntax-tree (AST) query | No — matches text lines, not syntax trees (https://github.com/BurntSushi/ripgrep) | Yes — "It uses tree-sitter, a real parser, to parse the code into ASTs" (https://ast-grep.github.io/advanced/tool-comparison) |

## ripgrep (rg)

ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern; by default it will respect gitignore rules and automatically skip hidden files/directories and binary files (https://github.com/BurntSushi/ripgrep). That combination — recursive directory traversal plus gitignore-aware, binary-skipping text matching — is exactly what a repository-wide prose scan needs, since prose lives in ordinary text files that a line-oriented regular-expression matcher can handle directly (https://github.com/BurntSushi/ripgrep).

Its query language is regular expressions: the README's documentation links point to "Regex syntax" in the `regex` crate docs, and on the engine underneath, "It is built on top of Rust's regex engine" (https://github.com/BurntSushi/ripgrep). ripgrep also grows an opt-in escape hatch — "ripgrep has optional support for switching its regex engine to use PCRE2," which adds look-around and backreferences not supported by the default engine (https://github.com/BurntSushi/ripgrep).

ripgrep is written in Rust (https://github.com/BurntSushi/ripgrep). Its Cargo.toml declares `license = "Unlicense OR MIT"` (https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml), and the same manifest names the binary `rg` (https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml). The Unlicense half of that pair is notable: The Unlicense is a template for dedicating your software to the public domain (https://unlicense.org/), so ripgrep can be used either as public-domain software or under the MIT License at the user's option (https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml).

## ast-grep (sg)

ast-grep (sg) is a CLI tool for code structural search, lint, and rewriting, and ast-grep's core is an algorithm to search and replace code based on abstract syntax tree produced by tree-sitter (https://github.com/ast-grep/ast-grep). Per its own documentation, it is language aware and "It uses tree-sitter, a real parser, to parse the code into ASTs, which enables more precise and accurate matching and fixing" (https://ast-grep.github.io/advanced/tool-comparison). It is written in Rust, as the repository description states — "A CLI tool for code structural search, lint and rewriting. Written in Rust" — and it ships under the MIT License, declared as `license = "MIT"` in the project's root Cargo.toml (https://github.com/ast-grep/ast-grep) (https://raw.githubusercontent.com/ast-grep/ast-grep/main/Cargo.toml). The `sg` name is an installed alias binary next to the main `ast-grep` binary (https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/Cargo.toml).

Its query language is not a bare pattern string but a structured rule system written in YAML: there are five kinds of atomic rule — `pattern`, `kind`, `regex`, `nthChild` and `range` — that determine whether one syntax node matches (https://ast-grep.github.io/guide/rule-config/atomic-rule). A `pattern` is written as if it were the code itself and matches by syntactic structure, `kind` selects nodes by their tree-sitter AST node type (e.g. `field_definition`), and these atomic rules compose into relational and composite YAML rules (https://ast-grep.github.io/guide/rule-config/atomic-rule). Even its regular-expression support is subordinate to the syntax tree: "The `regex` atomic rule searches the node's full text, including its children, using a Rust regular expression," so regex in ast-grep filters AST nodes rather than scanning raw files (https://ast-grep.github.io/guide/rule-config/atomic-rule).

## Which tool for a prose scan?

- **Use ripgrep for prose.** Prose in a repository (READMEs, docs, comments, text files) has no tree-sitter grammar to parse, so line-oriented regular-expression matching is the natural query language, and ripgrep is built precisely to "recursively search the current directory for a regex pattern" while skipping binary files by default (https://github.com/BurntSushi/ripgrep). ripgrep cannot express a syntax-tree query — it matches text, not AST nodes (https://github.com/BurntSushi/ripgrep).
- **Use ast-grep for syntax-tree queries over code.** It is the one of the two that can express a syntax-tree query: patterns match nodes in the abstract syntax tree, `kind` rules select nodes by AST type, and its rule system lets you "write patterns, AST types and regular expressions to match code" (https://ast-grep.github.io/guide/rule-config/atomic-rule) (https://ast-grep.github.io/advanced/tool-comparison). Aimed at prose, ast-grep is misapplied: it searches "code by pattern code" and matches AST nodes, which free-form prose does not produce (https://github.com/ast-grep/ast-grep).

**Bottom line:** both are Rust implementations (https://github.com/BurntSushi/ripgrep) (https://github.com/ast-grep/ast-grep); ripgrep is dual-licensed `Unlicense OR MIT` (Unlicense being a public-domain dedication template) (https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml) (https://unlicense.org/) and queries with regular expressions (https://github.com/BurntSushi/ripgrep); ast-grep is MIT-licensed (https://raw.githubusercontent.com/ast-grep/ast-grep/main/Cargo.toml) and queries with code-like patterns and YAML rules over tree-sitter ASTs (https://ast-grep.github.io/guide/rule-config/atomic-rule). For a repository-wide prose scan, pick ripgrep; ast-grep is the one that can express a syntax-tree query.

## Sources consulted (all fetched)

1. https://github.com/BurntSushi/ripgrep — ripgrep README (description, Rust, regex engine, dual license, PCRE2)
2. https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml — ripgrep manifest (`license = "Unlicense OR MIT"`, binary `rg`)
3. https://github.com/ast-grep/ast-grep — ast-grep README (Rust, MIT, sg, AST/tree-sitter core)
4. https://raw.githubusercontent.com/ast-grep/ast-grep/main/Cargo.toml — ast-grep workspace manifest (`license = "MIT"`)
5. https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/Cargo.toml — CLI manifest (`sg` alias binary)
6. https://ast-grep.github.io/guide/rule-config/atomic-rule — atomic rules `pattern`/`kind`/`regex`/`nthChild`/`range`
7. https://ast-grep.github.io/advanced/tool-comparison — tree-sitter/AST claims and rule-system summary
8. https://unlicense.org/ — definition of The Unlicense as a public-domain dedication template
