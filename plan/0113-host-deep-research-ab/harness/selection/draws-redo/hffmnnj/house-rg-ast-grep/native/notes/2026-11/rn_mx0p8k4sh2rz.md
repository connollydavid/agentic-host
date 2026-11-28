---
{
  "id": "rn_mx0p8k4sh2rz",
  "title": "ripgrep documents prose-scan controls: --type/--glob filtering, -i/-w/-F, -U with --multiline-dotall, and default gitignore/hidden/binary skipping",
  "kind": "finding",
  "summary": "ripgrep's docs spell out the controls relevant to a repository-wide prose scan: -g/--glob and -t/--type path filtering, -i/--ignore-case (Unicode simple case folding) plus -S/--smart-case, -w/--word-regexp, -F/--fixed-strings for literal text, -U/--multiline with --multiline-dotall, and default filtering that skips .gitignore'd, hidden and binary files and does not follow symlinks (reversible with -uuu / --no-ignore / --hidden / --text).",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/GUIDE.md",
      "title": "ripgrep GUIDE.md, 'Automatic filtering'",
      "accessedAt": "2026-11-28",
      "quote": "By default, when you search a directory, ripgrep will ignore all of the following: 1. Files and directories that match glob patterns [.gitignore, .ignore, .rgignore] 2. Hidden files and directories. 3. Binary files. (ripgrep considers any file with a NUL byte to be binary.) 4. Symbolic links aren't followed."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/GUIDE.md",
      "title": "ripgrep GUIDE.md, 'Manual filtering: file types'",
      "accessedAt": "2026-11-28",
      "quote": "Instead of writing out the glob every time, you can use ripgrep's support for file types: rg 'fn run' --type rust"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/core/flags/defs.rs",
      "title": "ripgrep flag definitions (master)",
      "accessedAt": "2026-11-28",
      "quote": "This flag enables \"dot all\" mode in all regex patterns. This causes . to match line terminators when multiline searching is enabled. This flag has no effect if multiline searching isn't enabled with the --multiline flag."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/core/flags/defs.rs",
      "title": "ripgrep flag definitions: --ignore-case",
      "accessedAt": "2026-11-28",
      "quote": "The case insensitivity rules used by ripgrep's default regex engine conform to Unicode's \"simple\" case folding rules."
    }
  ],
  "confidence": "checked",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:43:36.940Z",
  "updatedAt": "2026-11-28T18:18:32.458Z",
  "runId": "rr_mx0o5rdp"
}
---

## Default ignore behavior (GUIDE.md, "Automatic filtering")
"After recursive search, ripgrep's most important feature is what it *doesn't* search. By default, when you search a directory, ripgrep will ignore all of the following: 1. Files and directories that match glob patterns in these three categories: [.gitignore globs incl. global and repo-specific; .ignore globs, which take precedence over all gitignore globs when there's a conflict; .rgignore globs, which take precedence over all .ignore globs] 2. Hidden files and directories. 3. Binary files. (ripgrep considers any file with a NUL byte to be binary.) 4. Symbolic links aren't followed."
Documented toggles: --no-ignore, --hidden (-.), --text (-a, "Be careful with this flag!"), --follow (-L), and --unrestricted (-u): "-u will disable .gitignore handling, -uu will search hidden files and directories and -uuu will search binary files". Ignore handling also covers "$GIT_DIR/info/exclude" and core.excludesFile ("usually $XDG_CONFIG_HOME/git/ignore").

## File-type and glob filtering (GUIDE.md, "Manual filtering: globs" and "Manual filtering: file types")
Glob: rg 'fn run' -g '*.rs'. Types: "Instead of writing out the glob every time, you can use ripgrep's support for file types: rg 'fn run' --type rust" (or -trust); exclusion via --type-not / -T ("rg lexopt -Trust"); "To see the globs that make up a type, run rg --type-list"; user-defined types via --type-add ("rg --type-add 'web:*.{html,css,js}' -tweb title"). Types map to path globs, so they work for prose files (markdown/rst/txt) the same way they do for code. 16.0.0 added "-G/--glob-not ... recommended in lieu of using ! to negate a glob" (CHANGELOG).

## Case handling, word boundaries, literal text (crates/core/flags/defs.rs; GUIDE.md "Common options")
- -i/--ignore-case: "When this flag is provided, all patterns will be searched case insensitively. The case insensitivity rules used by ripgrep's default regex engine conform to Unicode's 'simple' case folding rules. ... Individual patterns can still be matched case sensitively by using inline regex flags. ... This flag overrides --case-sensitive and --smart-case."
- -S/--smart-case exists too (GUIDE: case-insensitive unless the pattern itself "contains any uppercase letters"; "Usually this flag is put into alias or a config file"), and the GUIDE documents a config file for persistent defaults.
- -w/--word-regexp (defs.rs doc_short/doc_long; quotation corrected 2026-11-28 after verification): "Show matches surrounded by word boundaries." and "When enabled, ripgrep will only show matches surrounded by word boundaries. This is equivalent to surrounding every pattern with \b{start-half} and \b{end-half}. These are a custom syntax from ripgrep's default regex engine that, unlike \b, doesn't require matching a word character on one side." (Withdrawn: an earlier version of this note quoted "Require that all matches of the pattern be surrounded by word boundaries.", which does not occur anywhere in defs.rs@master, and attributed the half-boundary explanation to GUIDE.md; it is flag/man-page text. The -w semantics the note claims are unaffected.)
- -F/--fixed-strings: "Treat all patterns as literals instead of as regular expressions." -c/--count, -l/--files-with-matches (used in the FAQ's rg | xargs recipe), --sort path for deterministic order ("Currently, this will disable all parallelism"), -C/--context.

## Multiline (GUIDE.md "Common options", FAQ.md, defs.rs)
GUIDE: "-U/--multiline: Permit matches to span multiple lines." FAQ "How do I search over multiple lines?": "The -U/--multiline flag enables ripgrep to report results that span over multiple lines."
defs.rs --multiline: "Alternatively, the --multiline-dotall flag may be passed to make the 'dot all' behavior the default. This flag only applies when multiline search is enabled. ... There is no limit on the number of the lines that a single match can span. WARNING: Because of how the underlying regex engine works, multiline searches may be slower than normal line-oriented searches, and they may also use more memory. In particular, when multiline mode is enabled, ripgrep requires that each file it searches is laid out contiguously in memory (either by reading it onto the heap or by memory-mapping it). Things that cannot be memory-mapped (such as stdin) will be consumed until EOF before searching can begin. In general, ripgrep will only do these things when necessary. Specifically, if the --multiline flag is provided but the regex does not contain patterns that would match [newline] characters, then ripgrep will automatically avoid reading each file into memory before searching it. ... This overrides the --stop-on-nonmatch flag."
defs.rs --multiline-dotall: "This flag enables 'dot all' mode in all regex patterns. This causes . to match line terminators when multiline searching is enabled. This flag has no effect if multiline searching isn't enabled with the --multiline flag. ... By default, multiline mode runs without 'dot all' mode enabled."

## Other prose-adjacent capabilities (README)
Multiple patterns (-e, -f/--file), colored output, full Unicode always on and locale-independent, non-UTF-8 encodings via -E/--encoding with automatic UTF-16 detection, -z/--search-zip for gzip/bzip2/xz/lzma/lz4/Brotli/Zstd, preprocessing filters, RIPGREP_CONFIG_PATH config file, --json output, and rudimentary replacements (GUIDE "Replacements").

## Locators
raw.githubusercontent.com/BurntSushi/ripgrep/master: GUIDE.md, FAQ.md, README.md, CHANGELOG.md, crates/core/flags/defs.rs (all read 2026-11-28). defs.rs is what generates the man page; FAQ "Does ripgrep have a man page?" gives rg --generate man and says "the man page's documentation for options is equivalent to the output shown in rg --help". No doc/ directory is committed on master (GitHub contents API returned 404 for /contents/doc), so flag text came from defs.rs rather than a checked-in rg.1.

Verifier(2026-11-28) re-opened GUIDE.md and the full defs.rs@master. CONFIRMED verbatim: GUIDE automatic-filtering list (hidden files; "3. Binary files. (ripgrep considers any file with a `NUL` byte to be binary.)" — the note dropped the markdown backticks around NUL; symlink item), the -u/-uu/-uuu escalation sentence, "Instead of writing out the glob every time, you can use ripgrep's support for file types: rg 'fn run' --type rust", "To see the globs that make up a type, run `rg --type-list`", --ignore-case's Unicode simple case-folding sentence, and --multiline-dotall's "This flag enables \"dot all\" mode in all regex patterns... This flag has no" effect-without-multiline sentence. -F doc_long verbatim confirmed. ONE BAD QUOTE: the -w/--word-regexp quotation "Require that all matches of the pattern be surrounded by word boundaries." does NOT occur anywhere in defs.rs@master (I searched the whole 246,963-byte file case-insensitively). Actual master text: doc_short "Show matches surrounded by word boundaries."; doc_long "When enabled, ripgrep will only show matches surrounded by word boundaries. This is equivalent to surrounding every pattern with \fB\\b{start-half}\fP and \fB\\b{end-half}\fP. These are a custom syntax from ripgrep's default regex engine that, unlike \fB\\b\fP, doesn't require matching a word character on one side." (defs.rs ~L7891-7925). That half-boundary explanation is from the flag docs / man page, not from GUIDE.md as the note attributes it. Two more pins for exactness: -c doc_short = "Show count of matching lines for each file." (defs.rs L1261 area) and --stats doc_short = "Print statistics about the search." (L6892 area). Flag semantics are all right, so the note's substance survives; replace the -w quote and the GUIDE attribution before the report cites it.
