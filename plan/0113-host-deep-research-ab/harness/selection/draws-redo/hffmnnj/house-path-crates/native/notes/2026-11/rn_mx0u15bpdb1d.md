---
{
  "id": "rn_mx0u15bpdb1d",
  "title": "bstr exposes no ByteString type: the primary owned byte string type is BString",
  "kind": "finding",
  "summary": "No version of bstr exposes bstr::ByteString; the docs.rs item lists for 1.14.0, 0.2.17 and 0.1.0 all list BString (owned, a wrapper for Vec<u8>) and no ByteString, so code written against ByteString will not compile.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/",
      "title": "crate bstr 1.14.0 - docs.rs item list",
      "accessedAt": "2026-11-28",
      "quote": "BString in bstr - Rust"
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/struct.ByteString.html",
      "title": "docs.rs 404 page for bstr::ByteString",
      "accessedAt": "2026-11-28",
      "quote": "The latest version of `bstr` (1.14.0) exists, but this page inside it could not be found."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs",
      "title": "bstr src/lib.rs (master) re-exports",
      "accessedAt": "2026-11-28",
      "quote": "pub use crate::bstring::BString;"
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:57:49.237Z",
  "updatedAt": "2026-11-28T20:18:27.553Z",
  "runId": "rr_mx0t6gvj"
}
---

Verified three ways on 2026-11-28. (1) Enumerated item links on https://docs.rs/bstr/latest/bstr/ : structs BStr, BString, Bytes, CharIndices, Chars, DrainBytes, EscapeBytes, Fields, FieldsWith, Find, FindReverse, Finder, FinderReverse, FromUtf8Error, Graphemes, GraphemeIndices, Lines, LinesWithTerminator, Sentences, SentenceIndices, Split, SplitN, SplitNReverse, SplitReverse, Utf8Chunk, Utf8Chunks, Utf8Error, Words, WordIndices, WordsWithBreaks, WordsWithBreakIndices; traits ByteSlice, ByteVec; fns B, concat, join, decode_utf8, decode_last_utf8. (2) https://docs.rs/bstr/latest/bstr/struct.ByteString.html is HTTP 404. (3) src/lib.rs on master re-exports pub use crate::bstring::BString; and contains no ByteString alias or deprecated re-export (grep found zero occurrences). The same enumeration for 0.2.17 also lacks ByteString, so this is not a 1.0 rename-away; the name belongs to other crates. Conclusion for the dependency decision: BString is the primary owned byte-string/path buffer, and &BStr is its borrowed view.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened docs.rs/bstr/latest (=1.14.0): struct list has BStr 'A wrapper for &[u8]…' and BString 'A wrapper for Vec<u8>…'; 'ByteString' absent from page text; struct.ByteString.html HTTP 404 ('The latest version of `bstr` (1.14.0) exists, but this page inside it could not be found.'). Re-fetched master src/lib.rs: zero occurrences of 'ByteString', contains 'pub use crate::bstring::BString;'. Reopened 0.2.17 and 0.1.0 docs.rs roots: BString/BStr present, 'ByteString' absent from page text. crates.io max_version 1.14.0. Full statement confirmed.
