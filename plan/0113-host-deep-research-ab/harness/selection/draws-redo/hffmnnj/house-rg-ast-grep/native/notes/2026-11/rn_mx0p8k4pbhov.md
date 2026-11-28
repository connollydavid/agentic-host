---
{
  "id": "rn_mx0p8k4pbhov",
  "title": "ripgrep matches text with line-oriented regexes and has no syntax-tree model (per its own definition and docs)",
  "kind": "finding",
  "summary": "ripgrep's own definition is a 'line-oriented search tool that recursively searches the current directory for a regex pattern', its job is stated as 'search a file for occurrences of some pattern and then print the lines containing those occurrences', and no README/FAQ/GUIDE section documents any parsing or AST-aware query mode — file selection is by path glob or file-type alias only.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml",
      "title": "ripgrep Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern while respecting gitignore rules."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/FAQ.md",
      "title": "ripgrep FAQ.md, 'Why does ripgrep get slower when I enable PCRE2 regexes?'",
      "accessedAt": "2026-11-28",
      "quote": "The task ripgrep has before it is somewhat simple; all it needs to do is search a file for occurrences of some pattern and then print the lines containing those occurrences."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/GUIDE.md",
      "title": "ripgrep GUIDE.md, 'Manual filtering: file types'",
      "accessedAt": "2026-11-28",
      "quote": "The way the --type flag functions is simple. It acts as a name that is assigned to one or more globs that match the relevant files."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/core/flags/defs.rs",
      "title": "ripgrep flag definitions (master)",
      "accessedAt": "2026-11-28",
      "quote": "Treat all patterns as literals instead of as regular expressions. When this flag is used, special regular expression meta characters such as .(){}*+ should not need be escaped."
    }
  ],
  "confidence": "checked",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:43:36.937Z",
  "updatedAt": "2026-11-28T18:07:37.082Z",
  "runId": "rr_mx0o5rdp"
}
---

## Positive statements from the project (read 2026-11-28, master)

1. Cargo.toml package description (and the same first line of README.md): "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern while respecting gitignore rules." README.md: "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern. By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary files. (To disable all automatic filtering by default, use rg -uuu.)"

2. FAQ.md, section "Why does ripgrep get slower when I enable PCRE2 regexes?" states the whole job: "The task ripgrep has before it is somewhat simple; all it needs to do is search a file for occurrences of some pattern and then print the lines containing those occurrences." And: "remember that ripgrep will only report matches spanning a single line by default." The --trace output quoted there shows the only two strategies it implements: "searcher core: will use fast line searcher" vs "searcher core: will use slow line searcher" - line-based text scanning, not structural analysis.

3. crates/core/flags/defs.rs, --multiline-dotall doc_long: "Normally, a . will match any character except line terminators. While this behavior typically isn't relevant for line-oriented matching (since matches can span at most one line), this can be useful when searching with the --multiline flag."

4. The only two query modes documented are regex and literal text. -F/--fixed-strings: "Treat all patterns as literals instead of as regular expressions. When this flag is used, special regular expression meta characters such as .(){}*+ should not need be escaped." No third, syntax-aware mode is offered in the flag definitions.

5. "File type" selection is path-based, not content-based. GUIDE.md, "Manual filtering: file types": "The way the --type flag functions is simple. It acts as a name that is assigned to one or more globs that match the relevant files." Types are extension-glob aliases (GUIDE example of rg --type-list output: "make: *.mak, *.mk, GNUmakefile, Gnumakefile, Makefile, gnumakefile, makefile"). So -trust selects files by name; nothing about a file's grammar is involved.

6. Structured/non-text formats are handled by delegating to external programs, which confirms ripgrep does not parse them itself: README lists "arbitrary input preprocessing filters ... which could be PDF text extraction, less supported decompression, decrypting, automatic encoding detection and so on", and FAQ "How do I search compressed files?" says ripgrep "does decompression by shelling out to another process."

7. FAQ "How can I search and replace with ripgrep?": "Using ripgrep alone, you can't. ripgrep is a search tool that will never touch your files."

## Negative evidence (absence, stated as such)
I read the full README.md, the FAQ.md table of contents and its sections, and the GUIDE.md heading list (Basics, Recursive search, Automatic filtering, Manual filtering: globs, Manual filtering: file types, Replacements, Configuration file, File encoding, Binary data, Preprocessor, Common options). None mentions parsing, abstract syntax trees, syntax-aware or structural matching as a capability. The README's "Related tools" entry for syntax highlighting points at an external pager (delta) consuming rg --json output rather than implementing language awareness itself.

## Deviation from the brief worth recording
The FAQ on master (2026-11-28) has no section headed "What is ripgrep?"; that self-definition now lives in the Cargo.toml description and the first paragraph of README.md quoted above.

## Limits
- The strongest statement is definitional, not an explicit denial: ripgrep nowhere says "ripgrep does not parse syntax trees." Its documentation vocabulary is lines, patterns, globs, encodings; combined with items 4-7 there is no syntax-tree capability.
- Multiline mode (-U) extends matching across newlines but still operates on the raw byte/line stream; per defs.rs it requires the file laid out contiguously in memory and introduces no grammar.

[Coordinator 2026-11-28: CANONICAL for this claim in run rr_mx0o5rdp. Near-identical twin: rn_mx0p6t1ky2ka (superseded by this one; the earlier worker annotations between the pair were circular — this line resolves them).]

Verifier(2026-11-28) definitional support re-confirmed (Cargo.toml/README "line-oriented search tool... for a regex pattern"; FAQ: "all it needs to do is search a file for occurrences of some pattern and then print the lines containing those occurrences"). I extended the absence check beyond "docs I happened to read": swept the COMPLETE flag-definition file crates/core/flags/defs.rs (246,963 bytes) for tree-sitter|abstract syntax|AST|syntax tree|syntax-aware|structural|grammar|parser -> only 3 matches, all about ripgrep's own command-line argument parser / ignore-file parsing; README.md and FAQ.md -> 0 matches; GUIDE.md -> 3, all about the arg parser; workspace members are globset/grep/cli/matcher/pcre2/printer/regex/searcher/ignore (no parser or grammar crate). So the absence covers the entire documented query surface, not a sample — but ripgrep never states the negative outright, so this stays absence+definition entailment, NOT an explicit denial. Verdict checked per the run's own rule; the report's conclusion (rg cannot express a syntax-tree query) stands.
