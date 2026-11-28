---
{
  "id": "rn_mx0u7sgm0rhb",
  "title": "os_str_bytes adoption: 213M+ all-time downloads; v6.6.1 alone has ~87.6M, driven by the clap 3.x/4.0-4.1.x ecosystem",
  "kind": "finding",
  "summary": "crates.io reports 213,332,741 all-time / 20,337,710 recent downloads for os_str_bytes (2026-11-28). The single version 6.6.1 has 87,637,357 downloads — an order of magnitude more than any other version — which corresponds to its use as a dependency of clap 3.0 and clap_lex 0.2.x/0.3.x during the clap 3-to-4.1 era. Current top direct reverse-deps include shellexpand (>=5,<7 optional), argfile (^7.0), pathos, print_bytes, and uniquote.",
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
  "confidence": "unverified",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T20:02:59.158Z",
  "updatedAt": "2026-11-28T20:06:48.743Z",
  "runId": "rr_mx0t6gvj"
}
---

Numbers from crates.io JSON retrieved 2026-11-28 (point-in-time). reverse_dependencies API lists 48 total direct reverse-dep versions; top by downloads: shellexpand 3.1.2 (req ">=5, <7", optional, feature "path"), argfile 1.0.0 ("^7.0", published by epage, the clap maintainer; 1.68M downloads), simplify-polyline (dev-dep "=6.5.1"), pathos 0.3.0 ("^2.3.2"), gungraun-runner ("^7" optional), print_bytes 2.1.0 ("^7.0", not-windows target), cargo-hyperlight, uniquote 5.0.0, osstrtools. Per-version download counts show 6.6.1 (87.6M) ≫ 6.5.1 (19.9M) ≫ 7.0.0 (2.86M), consistent with older clap pulling 6.x.

Superseded by rn_mx0u9mr66kvw: an earlier save call partially committed this duplicate before an argument-validation error; the newer note is the canonical version.
