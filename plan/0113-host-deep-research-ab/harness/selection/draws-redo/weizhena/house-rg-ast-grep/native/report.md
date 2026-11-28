# ripgrep (rg) vs ast-grep (sg) for a Repository-Wide Prose Scan

Research run: `research-deep` over `rg_vs_ast_grep_prose_scan/outline.yaml` (2 items, 16 fields, 2/2 JSON results validated at 100% coverage, no uncertain fields).

## Direct answer

**For a repository-wide prose scan, use ripgrep (rg).** ast-grep (sg) is a structural code-search tool and is effectively unusable on plain prose.

| Attribute | ripgrep (rg) | ast-grep (sg) |
|---|---|---|
| Implementation language | **Rust** (libripgrep crate family) | **Rust** (tree-sitter-based; C parser core rewritten in Rust in 2026) |
| License | **MIT OR Unlicense** (dual, user picks either) | **MIT** |
| Query language | **Regular expressions** (Rust `regex` crate dialect; `-F` literals, `-P` PCRE2, `-U` multiline) | **tree-sitter AST patterns** (code-like patterns with metavariables `$A`/`$$$A`) + YAML rules (`pattern`/`kind`/`regex`, `all/any/not`, `has/inside/follows/precedes`) |
| Syntax-tree (AST) queries | **No** — no parser at all; pure byte/line matching | **Yes** — this is its defining and only query mode |
| First release | 2016 (Andrew Gallant / BurntSushi) | 2022 (Herrington Darkholme / ast-grep org) |

**Which one can express a syntax-tree query? ast-grep.** It parses each file into a syntax tree with tree-sitter grammars and matches patterns structurally against node kinds — so `ast-grep -p '$A.unwrap()'` finds every call of that shape regardless of whitespace or identifier names. ripgrep has no notion of syntactic structure; at best `-U` multiline regexes approximate block shapes.

## Why ripgrep wins the prose-scan workload

Measured by the research agents (16-core Linux, Nov 2026, warm cache):

- **Speed/memory**: rg scanned a 24–43 MB English-prose corpus in ~6–9 ms (~15 MB RSS); ast-grep forced to parse the same text through the Markdown grammar took ~1.1–1.3 s at ~139 MB RSS — roughly **150–180× slower with ~9× the memory**, for zero structural benefit (prose has no AST worth exploiting).
- **Coverage semantics**: ast-grep maps extensions to grammars; files with no grammar (e.g. `*.txt`) are **silently skipped with no warning** (`--lang text` is a hard error), which is dangerous for audits that assume full-tree coverage. ripgrep searches all plain text by default.
- **Matching semantics**: rg matches substrings/lines/bytes directly (`-iF 'phrase here'`). ast-grep patterns match whole AST nodes, so even prose forced into Markdown needs `kind: paragraph` + `regex` rules.
- **Defaults**: both respect `.gitignore` (ast-grep reuses ripgrep's `ignore` crate) and parallelize; rg adds Unicode/encoding handling, binary detection, `-z` compressed search, `--json`, `--stats`.

Typical command: `rg -n --stats 'phrase here'` from the repo root (variants: `-g '*.md' -g '*.txt'` to scope, `-tprose` type, `--json` for pipelines).

## When to prefer ast-grep instead

Source-code tasks where correctness depends on syntax: structural queries (calls, imports, decorators), comment/string-insensitive search, codemods with `--rewrite`, YAML lint rules with severities/SARIF output. Pragmatic repos combine both: **rg for text/prose sweeps, sg for AST-precise code queries and rewrites.**

## Artifacts

- `outline.yaml` — items (ripgrep, ast-grep) + execution config
- `fields.yaml` — 16 field definitions (all required, all covered)
- `results/ripgrep.json`, `results/ast_grep.json` — validated deep-research records with per-field sources (official repos/docs, crates.io/GitHub APIs, hands-on benchmarks)
