---
{
  "id": "rn_mx0u9mqwsp84",
  "title": "os_str_bytes current release is 7.2.1, published 2026-07-16",
  "kind": "finding",
  "summary": "crates.io metadata shows os_str_bytes newest/max stable version 7.2.1, published 2026-07-16T02:47:19Z by dylni, with 45 total versions. MSRV 1.81.0, edition 2021, lib only; only old 6.4.0 is yanked.",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/os_str_bytes",
      "title": "crates.io API: os_str_bytes metadata",
      "accessedAt": "2026-11-28",
      "quote": "\"default_version\":\"7.2.1\",\"num_versions\":45 ... \"num\":\"7.2.1\" ... \"created_at\":\"2026-07-16T02:47:19.792003Z\",\"yanked\":false"
    },
    {
      "url": "https://docs.rs/os_str_bytes",
      "title": "docs.rs crate os_str_bytes 7.2.1",
      "accessedAt": "2026-11-28",
      "quote": "os_str_bytes 7.2.1 … 22 November 2026 … Repository … crates.io … MIT OR Apache-2.0"
    }
  ],
  "confidence": "checked",
  "volatility": "live",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.064Z",
  "updatedAt": "2026-11-28T20:25:06.653Z",
  "runId": "rr_mx0t6gvj"
}
---

crates.io JSON (retrieved 2026-11-28): default_version/newest_version/max_stable_version all "7.2.1"; version 7.2.1 created_at 2026-07-16T02:47:19.792003Z, published_by login "dylni", rust_version "1.81.0", yanked false. num_versions 45; crate created_at 2019-11-28. Only yanked version in the returned list: 6.4.0 (yanked 2022-11-21). docs.rs builds 7.2.1 and shows docs-build date 22 November 2026 (that is the docs.rs build date, not the publish date).

Coordinator source check 2026-11-28: crates.io JSON re-read: newest_version 7.2.1; created_at 2026-07-16T02:47:19Z; yanked=false; license 'MIT OR Apache-2.0'. MSRV 1.81.0 element not separately re-read.
