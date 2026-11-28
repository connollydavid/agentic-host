---
{
  "id": "rn_mx0tr1w16ueq",
  "title": "std::path::Path docs (Rust 1.100.1)",
  "kind": "source",
  "summary": "Path doc page read 2026-11-28: extension/file_stem/file_name return Option<&OsStr>; to_str notes non-UTF-8 paths are valid on some OSes; starts_with/ends_with match whole components only.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/path/struct.Path.html",
      "title": "Struct Path - std::path (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "non-UTF-8 strings are perfectly valid for some OS"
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

URL: https://doc.rust-lang.org/std/path/struct.Path.html (std 1.100.1). extension() -> Option<&OsStr> ('the portion of the file name after the final .'); file_stem, file_name similar (Option<&OsStr>). to_str: 'Note that validation is performed because non-UTF-8 strings are perfectly valid for some OS.' to_string_lossy replaces invalid with U+FFFD ('fo�.txt'). starts_with/ends_with: 'Only considers whole path components to match.' Path is unsized, like str; as_os_str yields the underlying &OsStr.
