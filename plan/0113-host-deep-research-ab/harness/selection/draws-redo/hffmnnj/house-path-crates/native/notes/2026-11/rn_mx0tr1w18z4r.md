---
{
  "id": "rn_mx0tr1w18z4r",
  "title": "std::ffi module docs — platform string representations",
  "kind": "source",
  "summary": "std::ffi module page read 2026-11-28: Unix OsStr <-> bytes via OsStrExt; Windows OsStr <-> u16 code units via encode_wide/from_wide; on all platforms OsStr is 'a sequence of bytes that is encoded as a superset of UTF-8'.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/ffi/index.html",
      "title": "Module std::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "On all platforms, OsStr consists of a sequence of bytes that is encoded as a superset of UTF-8"
    }
  ],
  "confidence": "unverified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.225Z",
  "updatedAt": "2026-11-28T19:49:58.225Z",
  "runId": "rr_mx0t6gvj"
}
---

URL: https://doc.rust-lang.org/std/ffi/index.html (std 1.100.1), sections 'Representations of non-Rust strings' and 'Conversions'. On Unix: OsStrExt::from_bytes/as_bytes 'do inexpensive conversions from and to byte slices.' On Windows: 'OsStr... implements std::os::windows::ffi::OsStrExt... which provides an encode_wide method... an iterator that can be collected into a vector of u16' and OsStringExt::from_wide for 'a native Windows string'. 'An OsStr can be losslessly converted to a native Windows string.' On all platforms: 'OsStr consists of a sequence of bytes that is encoded as a superset of UTF-8'.
