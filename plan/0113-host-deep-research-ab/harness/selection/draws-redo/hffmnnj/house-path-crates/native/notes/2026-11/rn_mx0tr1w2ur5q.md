---
{
  "id": "rn_mx0tr1w2ur5q",
  "title": "Rust std can hold non-UTF-8 paths, but direct byte access is Unix-only (OsStrExt::as_bytes)",
  "kind": "finding",
  "summary": "OsStr/OsString/Path are lossless platform strings; arbitrary bytes are representable on Unix, but the &OsStr -> &[u8] view via std::os::unix::ffi::OsStrExt is 'Available on Unix only', so a cross-platform CLI cannot rely on it.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/os/unix/ffi/trait.OsStrExt.html",
      "title": "Trait OsStrExt - std::os::unix::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "Available on Unix only."
    },
    {
      "url": "https://doc.rust-lang.org/std/path/struct.Path.html",
      "title": "Struct Path - std::path (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "non-UTF-8 strings are perfectly valid for some OS"
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T20:25:06.642Z",
  "runId": "rr_mx0t6gvj"
}
---

Decision-context fact for choosing between bstr and os_str_bytes. std::os::unix::ffi::OsStrExt (trait with as_bytes/from_bytes, 'Available on Unix only', cannot be implemented outside std) is the only defined byte view; the std::ffi module page confirms it is a Unix extension trait ('These do inexpensive conversions from and to byte slices'). Path::to_str returns None for non-UTF-8: 'Note that validation is performed because non-UTF-8 strings are perfectly valid for some OS.' So classification logic that wants byte semantics needs a crate or the platform-gated traits.

Coordinator source check 2026-11-28: re-fetched https://doc.rust-lang.org/std/os/unix/ffi/trait.OsStrExt.html (Rust 1.100.1): trait page marked 'Available on Unix only.' with required methods from_bytes/as_bytes; impl OsStrExt for OsStr. Full entailment.
