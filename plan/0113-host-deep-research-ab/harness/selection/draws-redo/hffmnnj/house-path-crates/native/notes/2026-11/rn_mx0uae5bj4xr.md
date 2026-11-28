---
{
  "id": "rn_mx0uae5bj4xr",
  "title": "Source: docs.rs pages for os_str_bytes 7.2.1 (root, OsStrBytes trait) and 2.4.0 (root)",
  "kind": "source",
  "summary": "docs.rs pages read 2026-11-28: 7.2.1 crate root (crate doc, Usage/User Input/Features/Implementation/Encoding Conversions sections, struct/trait listings with one-line summaries), the OsStrBytes trait page (full method docs and impls for OsStr/Path), and the 2.4.0 root (older Encoding/User-Input text that explicitly contrasts with bstr; 2.4.0 has no RawOsStr/RawOsString).",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://docs.rs/os_str_bytes",
      "title": "docs.rs crate os_str_bytes 7.2.1",
      "accessedAt": "2026-11-28",
      "quote": "This crate provides additional functionality for OsStr and OsString, without resorting to panics or corruption for invalid UTF-8."
    },
    {
      "url": "https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytes.html",
      "title": "docs.rs trait OsStrBytes 7.2.1",
      "accessedAt": "2026-11-28",
      "quote": "A platform agnostic variant of OsStrExt."
    },
    {
      "url": "https://docs.rs/os_str_bytes/2.4.0/os_str_bytes/index.html",
      "title": "docs.rs crate os_str_bytes 2.4.0",
      "accessedAt": "2026-11-28",
      "quote": "Crate bstr offers some useful alternative methods, such as ByteSlice::to_os_str and ByteVec::into_os_string, that are meant for user input."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:05:00.575Z",
  "updatedAt": "2026-11-28T20:05:00.575Z",
  "runId": "rr_mx0t6gvj"
}
---

URLs: https://docs.rs/os_str_bytes ; https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytes.html ; https://docs.rs/os_str_bytes/2.4.0/os_str_bytes/index.html (all HTTP 200). Negative check: https://docs.rs/os_str_bytes/6.6.1/os_str_bytes/struct.ByteString.html → 404 (ByteString absent at 6.6.1). docs.rs sidebar shows docs-build date 22 November 2026 for 7.2.1 and license MIT OR Apache-2.0; 100% documented. Primary API documentation source.
