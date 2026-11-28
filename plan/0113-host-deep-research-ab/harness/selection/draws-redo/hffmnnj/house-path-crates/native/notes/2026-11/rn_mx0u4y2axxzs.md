---
{
  "id": "rn_mx0u4y2axxzs",
  "title": "bstr Cargo.toml on GitHub master (version 1.14.0, license, features, deps)",
  "kind": "source",
  "summary": "Manifest read 2026-11-28. Package: name bstr, version 1.14.0 (tagged with the #:version marker used by the release script), edition 2021, rust-version 1.65, license MIT OR Apache-2.0, documentation https://docs.rs/bstr, repository https://github.com/BurntSushi/bstr. Features block verbatim: default = [std, unicode]; std = [alloc, memchr/std, serde_core?/std]; alloc = [memchr/alloc, serde_core?/alloc]; unicode = [dep:regex-automata]; serde = [dep:serde_core]. Dependencies: memchr 2.7.1 default-features = false; regex-automata 0.4.1 optional; serde_core 1.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/Cargo.toml",
      "title": "bstr Cargo.toml on GitHub master (version 1.14.0, license, features, deps)",
      "accessedAt": "2026-11-28",
      "quote": "version = \"1.14.0\"  #:version\nlicense = \"MIT OR Apache-2.0\""
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.450Z",
  "updatedAt": "2026-11-28T20:00:46.450Z",
  "runId": "rr_mx0t6gvj"
}
---

Manifest read 2026-11-28. Package: name bstr, version 1.14.0 (tagged with the #:version marker used by the release script), edition 2021, rust-version 1.65, license MIT OR Apache-2.0, documentation https://docs.rs/bstr, repository https://github.com/BurntSushi/bstr. Features block verbatim: default = [std, unicode]; std = [alloc, memchr/std, serde_core?/std]; alloc = [memchr/alloc, serde_core?/alloc]; unicode = [dep:regex-automata]; serde = [dep:serde_core]. Dependencies: memchr 2.7.1 default-features = false; regex-automata 0.4.1 optional; serde_core 1.0.85 default-features = false optional; dev-dependencies quickcheck 1, ucd-parse 0.1.3, unicode-segmentation 1.2.1. Four example binaries are declared: graphemes, lines, uppercase, words. No use_std feature exists.
