---
{
  "id": "rn_mx0p4d6ketam",
  "title": "ripgrep's alternative engine (PCRE2) is opt-in twice over: a Cargo build feature and a runtime flag; a build without it errors out",
  "kind": "finding",
  "summary": "PCRE2 in ripgrep requires the optional `pcre2` Cargo feature at build time and is selected at run time with -P/--pcre2, --engine=pcre2 (or auto / --auto-hybrid-regex); if PCRE2 was not compiled in, the flag makes ripgrep print an error and exit, and the project documents PCRE2 as slower for default line searches.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/README.md",
      "title": "ripgrep README.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "Finally, optional PCRE2 support can be built with ripgrep by enabling the pcre2 feature: cargo build --release --features 'pcre2'"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/core/flags/defs.rs",
      "title": "ripgrep flag definitions, crates/core/flags/defs.rs (master)",
      "accessedAt": "2026-11-28",
      "quote": "Note that PCRE2 is an optional ripgrep feature. If PCRE2 wasn't included in your build of ripgrep, then using this flag will result in ripgrep printing an error message and exiting."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/FAQ.md",
      "title": "ripgrep FAQ.md, 'How do I use lookaround and/or backreferences?'",
      "accessedAt": "2026-11-28",
      "quote": "$ rg -P  ... PCRE2 is not available in this build of ripgrep"
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:40:21.308Z",
  "updatedAt": "2026-11-28T18:07:37.080Z",
  "runId": "rr_mx0o5rdp"
}
---

## Runtime opt-in
README "Why should I use ripgrep?": "ripgrep has optional support for switching its regex engine to use PCRE2. Among other things, this makes it possible to use look-around and backreferences in your patterns, which are not supported in ripgrep's default regex engine. PCRE2 support can be enabled with -P/--pcre2 (use PCRE2 always) or --auto-hybrid-regex (use PCRE2 only if needed). An alternative syntax is provided via the --engine (default|pcre2|auto) option."

crates/core/flags/defs.rs, --pcre2 doc_long (this source generates the man page / --help text): "When this flag is present, ripgrep will use the PCRE2 regex engine instead of its default regex engine. ... This is generally useful when you want to use features such as look-around or backreferences. ... Using this flag is the same as passing --engine=pcre2. Users may instead elect to use --engine=auto to ask ripgrep to automatically select the right regex engine based on the patterns given. ... Note that PCRE2 is an optional ripgrep feature. If PCRE2 wasn't included in your build of ripgrep, then using this flag will result in ripgrep printing an error message and exiting. PCRE2 may also have worse user experience in some cases, since it has fewer introspection APIs than ripgrep's default regex engine. For example, if you use a newline escape in a PCRE2 regex without the --multiline flag, then ripgrep will silently fail to match anything instead of reporting an error immediately (like it does with the default regex engine)."

--engine doc_long: "Accepted values are default, pcre2, or auto. ... The default value is default, which is usually the fastest and should be good for most use cases. The pcre2 engine is generally useful when you want to use features such as look-around or backreferences. auto will dynamically choose between supported regex engines depending on the features used in a pattern on a best effort basis. ... Note that the pcre2 engine is an optional ripgrep feature." doc_choices = ["default", "pcre2", "auto"].

## Build-time requirement
README "Building": "Finally, optional PCRE2 support can be built with ripgrep by enabling the pcre2 feature: cargo build --release --features 'pcre2'". Enabling it "works with a stable Rust compiler and will attempt to automatically find and link with your system's PCRE2 library via pkg-config. If one doesn't exist, then ripgrep will build PCRE2 from source using your system's C compiler and then statically link it into the final executable" (force with PCRE2_SYS_STATIC=1 or the MUSL target). Cargo.toml: [features] pcre2 = ["grep/pcre2"]; the deb build uses features = ["pcre2"]. Cargo.lock pins the pcre2 crate at 0.2.11.

## What it costs the user at run time (FAQ "Why does ripgrep get slower when I enable PCRE2 regexes?")
- The default engine is finite-automaton based ("worst case linear time complexity"); PCRE2 "uses a backtracking implementation ... The former provides the ability to add lots of bells and whistles over the latter, but the latter executes with worst case linear time complexity."
- With -P, ripgrep cannot strip newlines from the pattern, which "forces ripgrep to use the 'slow' search strategy of searching each line individually" (--trace shows "will use slow line searcher" vs "will use fast line searcher").
- With PCRE2 Unicode enabled (the default), data "must be valid UTF-8", so ripgrep transcodes each file, replacing invalid UTF-8 with the replacement codepoint; --no-pcre2-unicode avoids that.
- Documented timings on the subtitles2016-sample corpus: rg '^...{42}$' 1.783s vs rg -P same pattern 2.458s; rg -P -U with --no-pcre2-unicode 1.121s (attributed to "PCRE2's JIT"). These are the project's own illustrative numbers, not a benchmark for prose scanning.
- FAQ "Caveat emptor: This author is not a PCRE2 expert ...".

A build lacking PCRE2 prints (FAQ): "PCRE2 is not available in this build of ripgrep". FAQ: "Most of the releases distributed by the ripgrep project here on GitHub will come bundled with PCRE2 enabled. If you installed ripgrep through a different means (like your system's package manager), then please reach out to the maintainer of that package to see whether it's possible to enable the PCRE2 feature."

## Locators
README.md (Why should I use ripgrep? / Building), FAQ.md (#fancy, #pcre2-slow), crates/core/flags/defs.rs, Cargo.toml, Cargo.lock — master, 2026-11-28.

Verifier(2026-11-28) reopened README (cargo build --release --features 'pcre2'; -P/--pcre2, --auto-hybrid-regex, --engine (default|pcre2|auto)), Cargo.toml [features] pcre2 = ["grep/pcre2"], and crates/core/flags/defs.rs, where both --pcre2 and --engine doc_long say "Note that PCRE2 is an optional ripgrep feature. If PCRE2 wasn't included in your build of ripgrep, then using this flag will result in ripgrep printing an error message and exiting" and doc_choices = ["default","pcre2","auto"]. Optimization loss confirmed in FAQ #pcre2-slow: "ripgrep does not do any stripping when PCRE2 is enabled. This forces ripgrep to use the \"slow\" search strategy of searching each line individually" with --trace showing "will use fast line searcher" vs "will use slow line searcher".
