---
{
  "id": "rn_mx0tr1w2ofrp",
  "title": "bstr's ecosystem ships a ready path classifier: globset (same author) matches globs over paths and depends on bstr",
  "kind": "finding",
  "summary": "globset 0.4.22 (owner BurntSushi, repo inside ripgrep) does cross-platform glob and glob-set matching of candidate file paths, supports case-insensitive matching and literal_separator via GlobBuilder, and has a normal dependency on bstr ^1.6.2.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://docs.rs/globset/latest/globset/",
      "title": "globset 0.4.22 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "The globset crate provides cross platform single glob and glob set matching."
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T20:25:06.649Z",
  "runId": "rr_mx0t6gvj"
}
---

docs.rs/globset 0.4.22 (2026-11-22): 'Glob set matching is the process of matching one or more glob patterns against a single candidate path simultaneously' with Glob/GlobSet/GlobMatcher/Candidate types; matching examples pass path-like values ('src/bar/baz/foo.rs'). Dependency sidebar: bstr ^1.6.2, aho-corasick ^1.1.1, regex-automata ^0.4.18 (ByteSlice-style byte handling available through the same author's stack). Syntax: ?, *, **, {a,b}, classes; POSIX classes are ASCII-only; backslash escapes 'only enabled on Unix platforms by default'. Case-insensitive matching is a builder option. This matters for the bstr-vs-os_str_bytes choice: the byte-string ecosystem around bstr already contains a maintained, ripgrep-shipped path-glob classifier; globset's documented license (docs.rs sidebar) is Unlicense OR MIT. Caveat: I did not read globset's internals/Candidate page for byte-vs-OsStr representation details.

Coordinator source check 2026-11-28: re-fetched https://docs.rs/globset/latest/globset/: 'The globset crate provides cross platform single glob and glob set matching.'; dependency sidebar lists 'bstr ^1.6.2'. Full entailment for the quoted elements (owner/version metadata from crates.io as researcher read).
