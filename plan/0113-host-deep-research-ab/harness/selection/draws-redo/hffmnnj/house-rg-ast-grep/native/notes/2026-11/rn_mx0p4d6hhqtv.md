---
{
  "id": "rn_mx0p4d6hhqtv",
  "title": "ripgrep's query language is a regular expression in Rust regex-syntax form, provided by the `regex` crate (finite automata; no look-around or backreferences)",
  "kind": "finding",
  "summary": "ripgrep takes a regex as its query: the README links \"Regex syntax\" to docs.rs/regex/#syntax and says ripgrep is built on Rust's regex engine (finite automata, SIMD, literal optimizations), whose documented limitation is no look-around or backreferences. Cargo.lock pins regex 1.13.2.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/README.md",
      "title": "ripgrep README.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "It is built on top of Rust's regex engine. Rust's regex engine uses finite automata, SIMD and aggressive literal optimizations to make searching very fast. (PCRE2 support can be opted into with the -P/--pcre2 flag.)"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/FAQ.md",
      "title": "ripgrep FAQ.md, 'How do I use lookaround and/or backreferences?'",
      "accessedAt": "2026-11-28",
      "quote": "ripgrep's default regex engine does not support lookaround or backreferences. This is primarily because the default regex engine is implemented using finite state machines in order to guarantee a linear worst case time complexity on all inputs."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.lock",
      "title": "ripgrep Cargo.lock (master)",
      "accessedAt": "2026-11-28",
      "quote": "name = \"regex\" version = \"1.13.2\""
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:40:21.305Z",
  "updatedAt": "2026-11-28T18:07:37.079Z",
  "runId": "rr_mx0o5rdp"
}
---

## What the project documents (read 2026-11-28, master)

- Cargo.toml package description: "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern while respecting gitignore rules." keywords = ["regex", "grep", "egrep", "search", "pattern"].
- README "Documentation quick links": "* Regex syntax -> https://docs.rs/regex/1/regex/#syntax" — the query language is the regex crate's syntax (the Rust / RE2-flavoured regex-syntax family), not POSIX BRE/ERE and not PCRE.
- README "Is it really faster than everything else?": "It is built on top of Rust's regex engine (https://github.com/rust-lang/regex). Rust's regex engine uses finite automata, SIMD and aggressive literal optimizations to make searching very fast. (PCRE2 support can be opted into with the -P/--pcre2 flag.)"
- README: "Unlike GNU grep, ripgrep stays fast while supporting Unicode (which is always on)."
- Cargo.lock (master): name = "regex" version = "1.13.2"; related crates grep 0.4.2, ignore 0.4.35, globset 0.4.22, pcre2 0.2.11.
- ripgrep's own library layer for matching is crates/matcher (trait-based) with crates/regex adapting the regex crate; the engine it ships by default is the upstream regex crate.

## Documented limits of the default flavor
FAQ.md "How do I use lookaround and/or backreferences?": "ripgrep's default regex engine does not support lookaround or backreferences. This is primarily because the default regex engine is implemented using finite state machines in order to guarantee a linear worst case time complexity on all inputs. Backreferences are not possible to implement in this paradigm, and lookaround appears difficult to do efficiently."

Line semantics are enforced on the pattern: the FAQ's PCRE2 analysis quotes "$ rg [backslash-n literal]" failing with: the literal '"' + newline + '"' is not allowed in a regex, and explains ripgrep removes the newline character from classes like the whitespace class so patterns cannot match across lines unless -U is used.

Resource limits the project documents: --regex-size-limit (FAQ shows "Compiled regex exceeds size limit of 10485760 bytes." for a large Unicode-class repetition) and --dfa-size-limit for many patterns via -f/--file.

## Locators
raw.githubusercontent.com/BurntSushi/ripgrep/master: Cargo.toml, README.md, FAQ.md, Cargo.lock.

## Gap
The full regex-syntax feature list (Unicode classes, set operations like [A&&B]/[A--B], inline flags) is documented on docs.rs/regex; I confirmed the link and the inline-flag usage (?-u) quoted in the FAQ, but did not re-read the docs.rs syntax table itself.

Verifier(2026-11-28) also read docs.rs/regex/latest/regex/ myself (the note had not): "...lacks several features that are not known how to implement efficiently. This includes, but is not limited to, look-around and backreferences. In exchange, all regex searches in this crate have worst case O(m * n) time complexity..." README links "Regex syntax" -> https://docs.rs/regex/1/regex/#syntax; FAQ #fancy says the default engine has no lookaround/backreferences (finite state machines); Cargo.lock pins regex 1.13.2. Qualifier to keep: regex is the query language of the DEFAULT engine — -P/--pcre2 swaps in PCRE2 syntax.
