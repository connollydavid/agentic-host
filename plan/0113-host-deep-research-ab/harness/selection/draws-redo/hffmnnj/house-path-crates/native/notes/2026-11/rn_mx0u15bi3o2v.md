---
{
  "id": "rn_mx0u15bi3o2v",
  "title": "bstr 1.14.0 is the current stable release, published 2026-11-18",
  "kind": "finding",
  "summary": "On crates.io the Rust crate bstr (author BurntSushi) reports newest_version, max_version and max_stable_version all equal 1.14.0, published 2026-11-18T21:18:55Z, not yanked, with MSRV rust-version 1.65.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/bstr",
      "title": "bstr - crates.io API JSON",
      "accessedAt": "2026-11-28",
      "quote": "\"max_version\":\"1.14.0\",\"newest_version\":\"1.14.0\",\"max_stable_version\":\"1.14.0\""
    }
  ],
  "confidence": "checked",
  "volatility": "live",
  "links": [],
  "createdAt": "2026-11-28T19:57:49.230Z",
  "updatedAt": "2026-11-28T20:25:06.651Z",
  "runId": "rr_mx0t6gvj"
}
---

Source: crates.io API JSON for /api/v1/crates/bstr, read 2026-11-28. crate.updated_at = 2026-11-18T21:18:55.768412Z, created_at = 2018-10-09. The 1.14.0 version object: created_at 2026-11-18T21:18:55.768412Z, yanked false, license MIT OR Apache-2.0, rust_version 1.65, features [alloc, default, serde, std, unicode], downloads 2,219,433 at read time. docs.rs sidebar independently shows bstr 1.14.0 dated 18 November 2026. Total crate downloads 536,311,466 across 54 published versions. Because the release was 10 days old when read, any note asserting the current version must be re-checked before reuse.

Coordinator source check 2026-11-28: crates.io JSON re-read: newest_version 1.14.0; version 1.14.0 created_at 2026-11-18T21:18:55Z, yanked=false, license 'MIT OR Apache-2.0'. rust-version/MSRV field not separately re-read.
