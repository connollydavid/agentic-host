---
{
  "id": "rn_mx0tr1w11ne0",
  "title": "docs.rs bstr 1.14.0 ByteSlice trait page",
  "kind": "source",
  "summary": "bstr ByteSlice docs read 2026-11-28: byte-oriented string methods incl. Path/OsStr conversions (from_path/to_path), contains/starts_with/ends_with/find with complexity guarantees, and case folding; MIT OR Apache-2.0.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html",
      "title": "Trait ByteSlice - bstr 1.14.0 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "When the underlying bytes of paths are accessible, then this always succeeds and is zero cost. Otherwise, this returns None if the given path is not valid UTF-8."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.225Z",
  "updatedAt": "2026-11-28T19:49:58.225Z",
  "runId": "rr_mx0t6gvj"
}
---

URL: https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html (bstr 1.14.0, docs.rs-dated 18 November 2026, author BurntSushi, deps memchr ^2.7.1, optional regex-automata). from_path(path: &Path) -> Option<&[u8]>: 'When the underlying bytes of paths are accessible, then this always succeeds and is zero cost. Otherwise, this returns None if the given path is not valid UTF-8. (For example, when the underlying bytes are inaccessible on Windows, file paths are allowed to be a sequence of arbitrary 16-bit integers...)'. to_path/to_os_str mirror; to_path_lossy: 'Note that this can prevent the correct roundtripping of file paths when the representation of Path is opaque.' Search: contains_str/starts_with_str/ends_with_str, find/rfind 'guaranteed to have worst case linear time complexity' O(needle+haystack), find_iter, bytesets, split_str. Case: to_lowercase/to_ascii_lowercase/make_ascii_lowercase (and uppercase). as_bstr returns &BStr with Debug that hex-escapes invalid UTF-8. License on docs.rs sidebar: MIT OR Apache-2.0.
