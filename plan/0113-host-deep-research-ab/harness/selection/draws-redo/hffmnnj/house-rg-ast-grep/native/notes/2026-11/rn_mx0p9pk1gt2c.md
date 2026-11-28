---
{
  "id": "rn_mx0p9pk1gt2c",
  "title": "ripgrep primary sources read 2026-11-28 (README, Cargo.toml, COPYING/UNLICENSE/LICENSE-MIT, FAQ, GUIDE, flags/defs.rs, CHANGELOG)",
  "kind": "source",
  "summary": "Record of the primary ripgrep sources opened on 2026-11-28 and the key passages each supplied: self-definition as a line-oriented regex search tool, the Unlicense OR MIT dual license, the regex/PCRE2 engine story, the flag documentation used for prose-scan features, and the 16.0.0 release.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://github.com/BurntSushi/ripgrep",
      "title": "BurntSushi/ripgrep repository (links followed to its files)",
      "accessedAt": "2026-11-28"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/README.md",
      "title": "ripgrep README.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern. By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary files."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/FAQ.md",
      "title": "ripgrep FAQ.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "How do I search over multiple lines? ... The -U/--multiline flag enables ripgrep to report results that span over multiple lines."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/core/flags/defs.rs",
      "title": "ripgrep crates/core/flags/defs.rs (master)",
      "accessedAt": "2026-11-28",
      "quote": "When this flag is present, ripgrep will use the PCRE2 regex engine instead of its default regex engine. ... This is generally useful when you want to use features such as look-around or backreferences."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:44:30.625Z",
  "updatedAt": "2026-11-28T17:44:30.625Z",
  "runId": "rr_mx0o5rdp"
}
---

## Access route
All content came from raw.githubusercontent.com/BurntSushi/ripgrep/master (fetched as text), plus api.github.com for the latest release. No third-party summaries or mirrors were used. No web search was needed; direct URL fetches sufficed.

## Files opened and what each supplied
1. Cargo.toml — version 16.0.0; description "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern while respecting gitignore rules."; license = "Unlicense OR MIT"; [features] pcre2 = ["grep/pcre2"]; workspace members (globset, grep, cli, matcher, pcre2, printer, regex, searcher, ignore); [workspace.package] edition 2024 / rust-version 1.96; [[bin]] path crates/core/main.rs name rg; deb extended-description: "By default, ripgrep will respect your .gitignore and automatically skip hidden files/directories and binary files."
2. README.md — "Dual-licensed under MIT or the UNLICENSE"; "Regex syntax" quick link to docs.rs/regex/1/regex/#syntax; "built on top of Rust's regex engine ... finite automata, SIMD and aggressive literal optimizations"; PCRE2 paragraph with -P/--pcre2, --auto-hybrid-regex, --engine (default|pcre2|auto); automatic filtering and rg -uuu; -tpy/-Tjs type filtering; "ripgrep is written in Rust ... compiles with Rust 1.96.0 (stable) or newer"; "optional PCRE2 support can be built ... --features 'pcre2'"; feature list mentions multiline search and "opt-in fancy regex support via PCRE2"; preprocessing filters; -z/--search-zip formats.
3. COPYING (whole file) — "This project is dual-licensed under the Unlicense and MIT licenses. You may use this code under the terms of either license."
4. UNLICENSE — public-domain dedication, "This is free and unencumbered software released into the public domain."
5. LICENSE-MIT — "The MIT License (MIT)", "Copyright (c) 2015 Andrew Gallant".
6. FAQ.md — sections read: man page (rg --generate man; man page equals rg --help), consistent order (--sort path disables parallelism), compressed files (shells out), multiline ("The -U/--multiline flag enables ripgrep to report results that span over multiple lines"), #fancy (default engine has no lookaround/backreferences, finite state machines, linear worst case; "PCRE2 is not available in this build of ripgrep"), #size-limit and #dfa-size, #pcre2-slow (fast vs slow line searcher, UTF-8 transcoding, timings 1.783s vs 2.458s, 1.121s with -P -U --no-pcre2-unicode), #license (dual Unlicense/MIT, no copyleft dependencies ever), #posix4ever ("it never was, isn't and never will be POSIX compatible"), #search-and-replace ("ripgrep is a search tool that will never touch your files").
7. GUIDE.md — headings: Basics, Recursive search, Automatic filtering, Manual filtering: globs, Manual filtering: file types (plus "The special all file type"), Replacements, Configuration file, File encoding, Binary data, Preprocessor, Common options. Automatic filtering list (gitignore/.ignore/.rgignore, hidden, binary-by-NUL-byte, no symlink follow) and the -u/-uu/-uuu escalation; --type rust / -T / --type-list / --type-add; -i, -F, -w, -c, --files, -a, -U/--multiline, -z, -C, --sort path, -L.
8. crates/core/flags/defs.rs — generated man/--help text for --pcre2, --engine (choices default|pcre2|auto), --fixed-strings, --ignore-case (Unicode simple case folding; overrides --case-sensitive and --smart-case), --multiline (WARNING about memory and contiguous file layout; overrides --stop-on-nonmatch), --multiline-dotall, --glob-case-insensitive.
9. CHANGELOG.md + releases API — 16.0.0 (2026-11-22).

## Limitations / failed routes
- https://github.com/BurntSushi/ripgrep/blob/master/doc/... : there is no committed doc/ directory (GitHub contents API 404 for /contents/doc); the man page is generated at build time, so flag documentation was taken from crates/core/flags/defs.rs instead.
- https://raw.githubusercontent.com/.../LICENSE-UNLICENSE 404s; the file is UNLICENSE at the repo root (fetched successfully).
- A mirror attempt at bazaar.burntsushi.net/github/BurntSushi/ripgrep/master/doc/CHANGELOG.md failed with a transport error; unnecessary since the raw CHANGELOG.md fetch succeeded.
- The rendered GitHub repo page (stars/language bar) was not opened; language and license were taken from the manifest and README, which are stronger evidence anyway.
- docs.rs/regex/1/regex/#syntax (the referenced regex syntax reference) was not re-read in this run; only the link and the FAQ's statements about the flavor's limits are recorded.
