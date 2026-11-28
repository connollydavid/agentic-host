---
{
  "id": "rn_mx0u4y28e1de",
  "title": "bstr README on GitHub master (usage, features, MSRV policy, future work, license)",
  "kind": "source",
  "summary": "Full README read 2026-11-28 (8,669 bytes). Opening: This crate provides extension traits for &[u8] and Vec<u8> that enable their use as byte strings, where byte strings are _conventionally_ UTF-8. This differs from the standard library's String and str types in that they are not required to be valid UTF-8, but may be fully or partially valid UTF-8. Usage is cargo add bstr. Examples use bstr::{ByteSlice, io::BufReadExt} with for_byte_line_with_terminator, words(), to_uppercase_into and grapheme_indices. Cargo features section documents std, alloc, unicode",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/README.md",
      "title": "bstr README on GitHub master (usage, features, MSRV policy, future work, license)",
      "accessedAt": "2026-11-28",
      "quote": "This crate provides extension traits for &\\[u8\\] and Vec<u8> that enable their use as byte strings, where byte strings are _conventionally_ UTF-8."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.448Z",
  "updatedAt": "2026-11-28T20:00:46.448Z",
  "runId": "rr_mx0t6gvj"
}
---

Full README read 2026-11-28 (8,669 bytes). Opening: This crate provides extension traits for &[u8] and Vec<u8> that enable their use as byte strings, where byte strings are _conventionally_ UTF-8. This differs from the standard library's String and str types in that they are not required to be valid UTF-8, but may be fully or partially valid UTF-8. Usage is cargo add bstr. Examples use bstr::{ByteSlice, io::BufReadExt} with for_byte_line_with_terminator, words(), to_uppercase_into and grapheme_indices. Cargo features section documents std, alloc, unicode, serde (as recorded in the feature-flag finding). Minimum Rust version policy: MSRV is 1.65 and may be bumped in minor releases. Future work declares Unicode normalization and richer case handling as probable additions and Regular expressions plus Unicode collation as probably out of scope. Motivation section documents that only memchr is a required dependency. License section: dual Apache-2.0/MIT at your option, with src/unicode/data/ under the Unicode License Agreement but used only in tests. The README contains no list of downstream users.
