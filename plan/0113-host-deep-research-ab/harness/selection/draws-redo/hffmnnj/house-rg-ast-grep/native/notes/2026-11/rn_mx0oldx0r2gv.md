---
{
  "id": "rn_mx0oldx0r2gv",
  "title": "ast-grep parses with tree-sitter; 28 built-in languages incl. Markdown but NOT plaintext/rst; language picked by --lang, file extension, or inline language:",
  "kind": "finding",
  "summary": "ast-grep parses files with tree-sitter (Rust crate tree-sitter 0.27.0). Its Language List documents 28 built-in languages (Bash…Zig, incl. Markdown, HTML, JSON, YAML). Language comes from `--lang`, else file-extension inference, else inline `language:` in YAML rules (customizable via languageGlobs). For prose: Markdown IS supported, but there is no `text`/`plaintext` or `rst` language, so plain-text prose has no parser to match against.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep.github.io/main/website/reference/languages.md",
      "title": "List of Languages with Built-in Support (Language List)",
      "accessedAt": "2026-11-28",
      "quote": "|Markdown | `markdown`, `md` | `markdown`, `md`| ... By default, ast-grep uses the file extensions to determine the language."
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep.github.io/main/website/reference/cli.md",
      "title": "Command Line Reference (markdown source)",
      "accessedAt": "2026-11-28",
      "quote": "-l --lang <LANG> The language of the pattern query. ast-grep will infer the language based on file extension if this option is omitted."
    },
    {
      "url": "https://ast-grep.github.io/reference/cli/scan.html",
      "title": "ast-grep scan — CLI reference (live page)",
      "accessedAt": "2026-11-28",
      "quote": "Show per-file/per-rule tracing information, including skipped file paths and `skipped=<reason>` (such as `emptyFile`, `fileTooLarge`, or `invalidUtf8`)."
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:25:35.796Z",
  "updatedAt": "2026-11-28T18:07:37.088Z",
  "runId": "rr_mx0o5rdp"
}
---

Evidence (accessed 2026-11-28):
(a) Parser library: workspace Cargo.toml `tree-sitter = { version = "0.27.0" }`; core crate depends on tree-sitter; README: "tree-sitter based parsing"; FAQ: "tree-sitter, the underlying parser library"; docs FAQ 'My pattern does not work' — "Make sure your pattern is valid code that tree-sitter can parse."
(b) Count & selection: reference/languages.md: "The table below lists all languages that are supported by ast-grep" — table has 28 rows (counted 2026-11-28; the repo also supports Custom Language loading via native parsers, and languageGlobs to remap extensions). CLI reference: `-l --lang <LANG>` "The language of the pattern query. ast-grep will infer the language based on file extension if this option is omitted." languages.md: "Alias is the name you can use as an argument in `ast-grep run --lang [alias]` or as a value in YAML rule with `language: [alias]`." "By default, ast-grep uses the file extensions to determine the language."
(c) Prose: Markdown row exists: `|Markdown | markdown, md | markdown, md|` — so .md files get a tree-sitter CST (prose appears as AST nodes like section/paragraph; matching is structural, not free-text grep). No `text`, `plaintext`, `txt`, or `rst`/`reStructuredText` rows appear in the table. Files whose extension maps to no language cannot be parsed; the pages read contain no explicit 'files with unknown language are skipped' sentence — `--inspect entity` documents skipped-reasons `emptyFile`, `fileTooLarge`, `invalidUtf8` but no unsupported-language reason; treat exact skip behavior for unknown extensions as a gap for the verifier (reasonable inference from extension-based dispatch: such files receive no matches).
Also: one language per rule — "ast-grep does not support multiple languages in one rule" (FAQ).

Verifier(2026-11-28) reopened website/reference/languages.md and counted the table rows programmatically: 28 data rows, in order Bash, C, Cpp, CSharp, Css, Elixir, Go, Haskell, Hcl, Html, Java, JavaScript, Json, Kotlin, Lua, Markdown, Nix, Php, Python, Ruby, Rust, Scala, Solidity, Swift, TypeScript, Tsx, Yaml, Zig. Markdown row verbatim: "|Markdown | `markdown`, `md` | `markdown`, `md`|". No row matches text|txt|plaintext|rst|reStructured|asciidoc|adoc. Page states language selection: "**Alias** is the name you can use as an argument in `ast-grep run --lang [alias]` or as a value in YAML rule with `language: [alias]`" and "By default, ast-grep uses the file extensions to determine the language" (+ languageGlobs override). Count and absences confirmed; the "unknown-extension files are silently skipped" sentence is indeed absent from this page (see code note).
