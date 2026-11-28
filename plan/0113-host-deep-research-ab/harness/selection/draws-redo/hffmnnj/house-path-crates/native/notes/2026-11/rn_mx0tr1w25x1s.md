---
{
  "id": "rn_mx0tr1w25x1s",
  "title": "std's cross-platform byte hook (OsStr::as_encoded_bytes, 1.74+) is opaque, not plain OS bytes",
  "kind": "finding",
  "summary": "The only stable all-platform byte view is as_encoded_bytes/from_encoded_bytes_unchecked, whose encoding is 'unspecified, platform-specific, self-synchronizing superset of UTF-8' and whose non-UTF-8 sub-slices must be treated as opaque and version/platform-bound.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/ffi/struct.OsStr.html",
      "title": "Struct OsStr - std::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "The byte encoding is an unspecified, platform-specific, self-synchronizing superset of UTF-8."
    },
    {
      "url": "https://docs.rs/os_str_bytes/latest/os_str_bytes/",
      "title": "os_str_bytes 7.2.1 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "Since this encoding can change between versions and platforms, it should not be used for storage."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T20:25:06.644Z",
  "runId": "rr_mx0t6gvj"
}
---

From std 1.100.1 OsStr docs: as_encoded_bytes (1.74.0) returns bytes in 'an unspecified, platform-specific, self-synchronizing superset of UTF-8'; sub-slices that are not valid UTF-8 'should be treated as opaque and only comparable within the same Rust version built for the same target platform'; from_encoded_bytes_unchecked is unsafe and only valid for bytes that originated from as_encoded_bytes in the same build. Implication for the house: a byte classifier built on this is not allowed to persist or ship those bytes cross-platform, and matching raw byte patterns (globs/extensions) against it is only safe for valid-UTF-8 spans or boundaries. os_str_bytes 7.2.1 documents the same philosophy: its encoding 'can change between versions and platforms, it should not be used for storage'.

Coordinator source check 2026-11-28: re-fetched https://doc.rust-lang.org/std/ffi/struct.OsStr.html: as_encoded_bytes (1.74.0) 'The byte encoding is an unspecified, platform-specific, self-synchronizing superset of UTF-8'; from_encoded_bytes_unchecked safety text forbids bytes stored in a file/sent over the network. Full entailment.
