---
{
  "id": "rn_mx0u2y0oditp",
  "title": "ripgrep and globset both depend on bstr 1.x, pinning bstr = 1.7.0 and 1.6.2 with std-only features",
  "kind": "finding",
  "summary": "The BurntSushi/ripgrep workspace Cargo.toml requires bstr = 1.7.0; its globset crate requires bstr = 1.6.2 with default-features = false and features = [std]; grep-printer requires bstr = 1.6.2 - evidence that bstr is a production path/text dependency in the same author's flagship CLI, and that a std-only feature cut is a supported configuration.",
  "topics": [
    "rust/crates/bstr",
    "rust/dependency-selection"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml",
      "title": "ripgrep workspace Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "bstr = \"1.7.0\""
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/globset/Cargo.toml",
      "title": "ripgrep globset Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "bstr = { version = \"1.6.2\", default-features = false, features = [\"std\"] }"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/printer/Cargo.toml",
      "title": "grep-printer Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "bstr = \"1.6.2\""
    }
  ],
  "confidence": "checked",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:59:13.080Z",
  "updatedAt": "2026-11-28T20:25:06.656Z",
  "runId": "rr_mx0t6gvj"
}
---

Read from raw GitHub files on master, 2026-11-28. BurntSushi/ripgrep/Cargo.toml contains the line: bstr = "1.7.0". BurntSushi/ripgrep/crates/globset/Cargo.toml contains: bstr = { version = "1.6.2", default-features = false, features = ["std"] } - directly relevant precedent for a path-matching CLI wanting to avoid pulling in the Unicode data tables. BurntSushi/ripgrep/crates/printer/Cargo.toml (package grep-printer 0.3.2, author Andrew Gallant) contains: bstr = "1.6.2". The bstr README does not itself advertise a consumer list, so this is source-of-truth dependency evidence rather than a marketing claim; the crates.io reverse-dependencies endpoint was fetched but its crate_id field returned unusable self-referential values, so the top-dependent ranking is not recorded here. Total bstr downloads on crates.io at read time: 536,311,466.

Coordinator source check 2026-11-28: independently confirmed the published-crate edge ripgrep 15.1.0 -> bstr ^1.7.0 (crates.io) and globset -> bstr ^1.6.2 (docs.rs sidebar). The workspace Cargo.toml pin strings and grep-printer remain researcher-read. bstr downloads 536,311,466 re-read from crates.io (exact match).
