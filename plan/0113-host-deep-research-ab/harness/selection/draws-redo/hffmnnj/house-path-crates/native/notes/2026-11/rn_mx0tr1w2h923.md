---
{
  "id": "rn_mx0tr1w2h923",
  "title": "Std alone covers component checks, extension extraction, and ASCII case-insensitive equality on non-UTF-8 paths",
  "kind": "finding",
  "summary": "Path::extension/file_stem/file_name return Option<&OsStr> and work on non-UTF-8 paths; starts_with/ends_with match whole components; OsStr has eq_ignore_ascii_case — but no substring search, glob, or case-folded matching on OsStr.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/path/struct.Path.html",
      "title": "Struct Path - std::path (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "Only considers whole path components to match."
    },
    {
      "url": "https://doc.rust-lang.org/std/ffi/struct.OsStr.html",
      "title": "Struct OsStr - std::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "Checks that two strings are an ASCII case-insensitive match."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T20:25:06.648Z",
  "runId": "rr_mx0t6gvj"
}
---

For the house's classification workload: std gives extension/stem as OsStr ('the portion of the file name after the final .'), component-wise prefix/suffix checks ('Only considers whole path components to match'), and OsStr::eq_ignore_ascii_case ('Checks that two strings are an ASCII case-insensitive match', non-ASCII unaffected, e.g. 'Ferrös' vs 'FERRÖS' mismatch). What std lacks for this CLI: substring/needle search on OsStr, glob matching, and case-insensitive matching beyond ASCII-equality — these are exactly what bstr ByteSlice (on &[u8]) and os_str_bytes OsStrBytesExt (on &OsStr) supply.

Coordinator source check 2026-11-28: re-fetched https://doc.rust-lang.org/std/path/struct.Path.html: observed verbatim 'pub fn extension(&self) -> Option<&OsStr>', file_stem and file_name likewise 'Option<&OsStr>'; starts_with/ends_with 'Only considers whole path components to match.'; page states 'non-UTF-8 strings are perfectly valid for some OS.'; OsStr page shows eq_ignore_ascii_case 'Checks that two strings are an ASCII case-insensitive match.' and no contains/find substring method. Full entailment.
