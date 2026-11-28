---
{
  "id": "rn_mx0u9mr66kvw",
  "title": "os_str_bytes adoption: 213M+ all-time downloads; v6.6.1 alone ~87.6M, driven by the clap 3.x-era ecosystem",
  "kind": "finding",
  "summary": "crates.io reports 213,332,741 all-time / 20,337,710 recent downloads (2026-11-28). Version 6.6.1 alone has 87,637,357 downloads — an order of magnitude more than any other version — matching its use by clap 3.0 and clap_lex 0.2.x/0.3.x. Current direct reverse-deps include shellexpand (>=5,<7 optional), argfile (^7.0), pathos, print_bytes, and uniquote.",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/os_str_bytes",
      "title": "crates.io API: os_str_bytes metadata",
      "accessedAt": "2026-11-28",
      "quote": "\"downloads\":213332741,\"recent_downloads\":20337710 ... \"num\":\"6.6.1\" ... \"downloads\":87637357"
    },
    {
      "url": "https://crates.io/api/v1/crates/os_str_bytes/reverse_dependencies",
      "title": "crates.io API: os_str_bytes reverse dependencies",
      "accessedAt": "2026-11-28",
      "quote": "{\"crate_id\":\"os_str_bytes\",\"req\":\">=5, <7\",\"optional\":true ... \"downloads\":77019861} ... {\"crate\":\"argfile\",\"num\":\"1.0.0\" ... \"req\":\"^7.0\""
    }
  ],
  "confidence": "checked",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.074Z",
  "updatedAt": "2026-11-28T20:25:06.654Z",
  "runId": "rr_mx0t6gvj"
}
---

Numbers from crates.io JSON retrieved 2026-11-28 (point-in-time). reverse_dependencies API lists 48 total direct reverse-dep versions; top by downloads: shellexpand 3.1.2 (req ">=5, <7", optional, feature "path"; 77M), argfile 1.0.0 ("^7.0", published by epage, the clap maintainer; 1.68M), simplify-polyline (dev-dep "=6.5.1"), pathos 0.3.0 ("^2.3.2"), gungraun-runner ("^7" optional), print_bytes 2.1.0 ("^7.0", cfg(not(windows))), cargo-hyperlight ("^7.2.0"), uniquote 5.0.0 ("^7.2" optional), osstrtools. Per-version downloads: 6.6.1 (87.6M) ≫ 6.5.1 (19.9M) ≫ 7.0.0 (2.86M), consistent with older clap pulling 6.x.

Coordinator source check 2026-11-28: crates.io re-read 2026-11-28: total downloads 213,332,741 / recent 20,337,710 — exact match. Reverse-dependency NAMES (shellexpand, argfile, pathos, print_bytes, uniquote) not reproducible from the reverse_dependencies record shape I observed; that element is researcher-read only.
