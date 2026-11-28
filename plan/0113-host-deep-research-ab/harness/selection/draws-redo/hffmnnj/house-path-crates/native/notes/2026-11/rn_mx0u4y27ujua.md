---
{
  "id": "rn_mx0u4y27ujua",
  "title": "docs.rs crate root item lists for bstr 0.2.17 and 0.1.0 (historical API check)",
  "kind": "source",
  "summary": "Historical API comparison read 2026-11-28. 0.2.17 root items are identical to 1.14.0 except that EscapeBytes is absent: traits are only ByteSlice and ByteVec, structs include BStr, BString, Bytes. 0.1.0 differs more: it lists trait SliceIndex and neither ByteSlice nor ByteVec, so the current trait pair dates from 0.2.0. No version tested exposes ByteString, OsStrBytes or PathBytes. crates.io dates for context: 0.2.17 published 2021-09-20 with features default/serde1/serde1-nostd/std/unicode; 1.0.0 published 2022-09-07 with alloc/default/serde/std/unicode",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/0.2.17/bstr/",
      "title": "docs.rs crate root item lists for bstr 0.2.17 and 0.1.0 (historical API check)",
      "accessedAt": "2026-11-28",
      "quote": "Version 0.2.17 of `bstr` exists, but this page inside it could not be found."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.447Z",
  "updatedAt": "2026-11-28T20:00:46.447Z",
  "runId": "rr_mx0t6gvj"
}
---

Historical API comparison read 2026-11-28. 0.2.17 root items are identical to 1.14.0 except that EscapeBytes is absent: traits are only ByteSlice and ByteVec, structs include BStr, BString, Bytes. 0.1.0 differs more: it lists trait SliceIndex and neither ByteSlice nor ByteVec, so the current trait pair dates from 0.2.0. No version tested exposes ByteString, OsStrBytes or PathBytes. crates.io dates for context: 0.2.17 published 2021-09-20 with features default/serde1/serde1-nostd/std/unicode; 1.0.0 published 2022-09-07 with alloc/default/serde/std/unicode and rust-version 1.60.
