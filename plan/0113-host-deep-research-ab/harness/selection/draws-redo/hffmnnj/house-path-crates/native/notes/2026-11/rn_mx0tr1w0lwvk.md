---
{
  "id": "rn_mx0tr1w0lwvk",
  "title": "std::ffi::OsStr docs (Rust 1.100.1)",
  "kind": "source",
  "summary": "OsStr doc page read 2026-11-28: lossy conversions replace non-UTF-8 with U+FFFD; as_encoded_bytes exposes an unspecified platform byte encoding; Windows example shows a lone UTF-16 surrogate in an OsString.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/ffi/struct.OsStr.html",
      "title": "Struct OsStr - std::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "Any non-UTF-8 sequences are replaced with U+FFFD REPLACEMENT CHARACTER."
    }
  ],
  "confidence": "unverified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.224Z",
  "updatedAt": "2026-11-28T19:49:58.224Z",
  "runId": "rr_mx0t6gvj"
}
---

URL: https://doc.rust-lang.org/std/ffi/struct.OsStr.html (std 1.100.1, commit 20ddd0171 2026-11-25). Key passages: to_string_lossy: 'Converts an OsStr to a Cow<str>. Any non-UTF-8 sequences are replaced with U+FFFD REPLACEMENT CHARACTER.' Its example builds a Windows OsString::from_wide([0x66,0x6f,0xD800,0x6f]) where 0xD800 is 'a lone surrogate half, invalid in a UTF-16 sequence' and a Unix OsStr::from_bytes([0x66,0x6f,0x80,0x6f]). as_encoded_bytes (1.74.0): 'The byte encoding is an unspecified, platform-specific, self-synchronizing superset of UTF-8... any sub-slice of bytes that is not valid UTF-8 should be treated as opaque and only comparable within the same Rust version built for the same target platform.' display: 'This may perform lossy conversion, depending on the platform.' Also present: eq_ignore_ascii_case, to_ascii_lowercase, make_ascii_lowercase (ASCII-only), to_str -> Option<&str>. Sidebar shows MIT OR Apache-2.0 not applicable here (std); docs.rs license rows noted separately for crates.
