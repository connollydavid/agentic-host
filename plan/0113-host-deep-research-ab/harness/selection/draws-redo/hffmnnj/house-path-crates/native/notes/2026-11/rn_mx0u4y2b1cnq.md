---
{
  "id": "rn_mx0u4y2b1cnq",
  "title": "bstr src/lib.rs on GitHub master (crate docs: paths, OS strings, invalid UTF-8; root re-exports)",
  "kind": "source",
  "summary": "Crate root source read 2026-11-28 (21,503 bytes). Crate docs use a block comment starting /*! A byte string library. Sections Overview, When should I use byte strings?, bstr in public APIs, Differences with standard strings, Handling of invalid UTF-8, File paths and OS strings, Cargo features. The File paths and OS strings section is the single most decision-relevant text found: it explains Unix byte paths vs Windows 16-bit integer paths, std's internal WTF-8, why byte strings fail to round-trip rare Windows paths, and explicitly names os_str_bytes as ta",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs",
      "title": "bstr src/lib.rs on GitHub master (crate docs: paths, OS strings, invalid UTF-8; root re-exports)",
      "accessedAt": "2026-11-28",
      "quote": "The primary motivation for byte strings is for handling arbitrary bytes that are mostly UTF-8."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.451Z",
  "updatedAt": "2026-11-28T20:00:46.451Z",
  "runId": "rr_mx0t6gvj"
}
---

Crate root source read 2026-11-28 (21,503 bytes). Crate docs use a block comment starting /*! A byte string library. Sections Overview, When should I use byte strings?, bstr in public APIs, Differences with standard strings, Handling of invalid UTF-8, File paths and OS strings, Cargo features. The File paths and OS strings section is the single most decision-relevant text found: it explains Unix byte paths vs Windows 16-bit integer paths, std's internal WTF-8, why byte strings fail to round-trip rare Windows paths, and explicitly names os_str_bytes as taking the re-implement-WTF-8 approach while bstr currently implements only the error-returning and lossy options. It then lists the exact conversion fns on ByteVec and ByteSlice. Re-export block on master: pub use crate::bstr::BStr; pub use crate::bstring::BString; pub use crate::escape_bytes::EscapeBytes; pub use crate::ext_slice::Fields; pub use crate::ext_slice::{ByteSlice, Bytes, FieldsWith, Find, FindReverse, Finder, FinderReverse, Lines, LinesWithTerminator, Split, SplitN, SplitNReverse, SplitReverse, B}; pub use crate::ext_vec::{concat, join, ByteVec, DrainBytes, FromUtf8Error}; plus pub mod io; and unicode/utf8 re-exports. Grep for ByteString in this file returns nothing.
