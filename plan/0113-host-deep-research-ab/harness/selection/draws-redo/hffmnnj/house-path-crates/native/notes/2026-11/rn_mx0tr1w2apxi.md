---
{
  "id": "rn_mx0tr1w2apxi",
  "title": "Windows OS strings are u16/UTF-16 based and can hold invalid sequences, capping byte-level path handling",
  "kind": "finding",
  "summary": "std converts OsStr on Windows only to/from u16 code units (encode_wide/from_wide), and an OsStr can contain a lone surrogate (std example uses 0xD800) that is neither valid UTF-8 nor valid UTF-16; bstr from_path therefore returns None on Windows for such paths.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/ffi/index.html",
      "title": "Module std::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "This provides an iterator that can be collected into a vector of u16"
    },
    {
      "url": "https://doc.rust-lang.org/std/ffi/struct.OsStr.html",
      "title": "Struct OsStr - std::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "The value 0xD800 is a lone surrogate half, invalid in a UTF-16 sequence."
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html",
      "title": "Trait ByteSlice - bstr 1.14.0 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "when the underlying bytes are inaccessible on Windows, file paths are allowed to be a sequence of arbitrary 16-bit integers. Not all such sequences can be transcoded to valid UTF-8."
    }
  ],
  "confidence": "checked",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T20:25:06.646Z",
  "runId": "rr_mx0t6gvj"
}
---

std::ffi module (1.100.1): on Windows OsStrExt::encode_wide yields 'an iterator that can be collected into a vector of u16', OsStringExt::from_wide builds from 'a native Windows string'; conversions are lossless between OsStr and Windows strings. OsStr::to_string_lossy example shows Windows input [0x0066,0x006f,0xD800,0x006f] with 0xD800 'a lone surrogate half, invalid in a UTF-16 sequence'. Consequence for classification: byte-oriented crates inherit the platform gap. bstr ByteSlice::from_os_str/from_path: 'returns None if the given OS string is not valid UTF-8... on Windows, file paths are allowed to be a sequence of arbitrary 16-bit integers. Not all such sequences can be transcoded to valid UTF-8.' os_str_bytes instead claims losslessness over OsStr itself ('without resorting to panics or corruption for invalid UTF-8'), at the cost of an opaque non-interchangeable encoding. So 'match arbitrary bytes' is exact on Unix but approximation-or-opaque-encoding on Windows either way.

Coordinator source check 2026-11-28: OsStr page re-read: Windows impl OsStrExt::encode_wide 'Re-encodes an OsStr as a wide character sequence, i.e., potentially ill-formed UTF-16'; std example builds an OsString via from_wide with 0xD800 'a lone surrogate half, invalid in a UTF-16 sequence'. The 'bstr from_path returns None there' element rests on the verifier-confirmed bstr notes [rn_mx0u2y0edurj][rn_mx0u2y0hoe7p], not on this page. Qualified support.
