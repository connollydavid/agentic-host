---
{
  "id": "rn_mx0p6t1ky2ka",
  "title": "ripgrep matches text with line-oriented regular expressions and has no syntax-tree model: its docs define it as a \"line-oriented search tool\" with no parsing or AST feature anywhere",
  "kind": "finding",
  "summary": "ripgrep's own definition is a 'line-oriented search tool that recursively searches the current directory for a regex pattern', its matching loop is 'search a file for occurrences of some pattern and then print the lines containing those occurrences', and neither the README, FAQ nor GUIDE documents any syntax/tree-aware mode — file selection is by path glob or file-type alias only.",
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
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:42:15.176Z",
  "updatedAt": "2026-11-28T17:59:53.634Z",
  "runId": "rr_mx0o5rdp"
}
---

## Positive statements from the project (read 2026-11-28, master)

1. Cargo.toml package description (and the same first line of README.md): "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern while respecting gitignore rules." README.md: "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern. By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary files. (To disable all automatic filtering by default, use rg -uuu.)"

2. FAQ.md, section "Why does ripgrep get slower when I enable PCRE2 regexes?" states the whole job: "The task ripgrep has before it is somewhat simple; all it needs to do is search a file for occurrences of some pattern and then print the lines containing those occurrences." And: "remember that ripgrep will only report matches spanning a single line by default." The trace output quoted there shows the two strategies it implements: "searcher core: will use fast line searcher" vs "searcher core: will use slow line searcher" — i.e. line-based text scanning, not structural analysis.

3. crates/core/flags/defs.rs, --multiline-dotall doc_long: "Normally, a . will match any character except line terminators. While this behavior typically isn't relevant for line-oriented matching (since matches can span at most one line), this can be useful when searching with the --multiline flag."

4. The only two query modes documented are regex and literal text. -F/--fixed-strings: "Treat all patterns as literals instead of as regular expressions. When this flag is used, special regular expression meta characters such as .(){}*+ should not need be escaped." No third, syntax-aware mode is offered anywhere in the flags.

5. "File type" selection is path-based, not content-based. GUIDE.md, "Manual filtering: file types": "The way the --type flag functions is simple. It acts as a name that is assigned to one or more globs that match the relevant files." Types are listed by extension globs (example in the GUIDE: "make: *.mak, *.mk, GNUmakefile, Gnumakefile, Makefile, gnumakefile, makefile" from rg --type-list). So -trust selects files by name; nothing about the file's grammar is involved.

6. Structured/non-text formats are handled by delegating to external programs, which confirms ripgrep does not parse them itself: README lists "arbitrary input preprocessing filters ... which could be PDF text extraction, less supported decompression, decrypting, automatic encoding detection and so on", and -z/--search-zip decompresses "by shelling out to another process" (FAQ, "How do I search compressed files?").

7. ripgrep also does not understand code semantics in the write sense: FAQ "How can I search and replace with ripgrep?" — "Using ripgrep alone, you can't. ripgrep is a search tool that will never touch your files."

## Negative evidence (absence, stated as such)
I read the full README.md, the full FAQ.md table of contents and sections, and the GUIDE.md heading list (Basics, Recursive search, Automatic filtering, Manual filtering: globs, Manual filtering: file types, Replacements, Configuration file, File encoding, Binary data, Preprocessor, Common options). None of them mention parsing, abstract syntax trees, syntax-aware or structural matching as a capability. ripgrep's "Related tools" entry for syntax highlighting explicitly points at an external pager (delta) for rg --json output rather than implementing any language awareness itself.

## Deviation from the brief worth recording
The FAQ no longer contains a section headed "What is ripgrep?" on master (2026-11-28). The equivalent self-definition now lives in the Cargo.toml description and the first paragraph of README.md, quoted above.

## Limits
- The strongest statement is definitional rather than an explicit denial: ripgrep nowhere says "ripgrep does not parse syntax trees." It is documented as line-oriented regex text matching, with the docs' own vocabulary being lines, patterns, globs and encodings; combined with items 4-7 the syntax-tree capability is absent by design.
- Multiline mode (-U) extends matching across newlines but still operates on the raw byte/line stream, per the --multiline doc: it "enables ripgrep to report results that span over multiple lines" and requires whole-file memory layout; it introduces no grammar.

[Coordinator 2026-11-28: redundant twin of rn_mx0p8k4pbhov, which is the canonical note for this claim in run rr_mx0o5rdp. Kept, not deleted, because its reading of the same source is independent evidence of the reading, not of the fact.]
