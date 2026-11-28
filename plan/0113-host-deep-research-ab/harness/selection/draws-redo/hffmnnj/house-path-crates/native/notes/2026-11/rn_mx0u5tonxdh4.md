---
{
  "id": "rn_mx0u5tonxdh4",
  "title": "bstr::io is only BufReadExt with ByteLines/ByteRecords; it adds no new error type",
  "kind": "finding",
  "summary": "The bstr 1.14 io module exports exactly one trait, BufReadExt (an extension of std::io::BufRead giving for_byte_line, ByteLines, ByteRecords and write/lock helpers); its module docs state it currently only exports that single trait, and its errors are plain std::io::Error, so bstr offers no separate path-error type.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/io/index.html",
      "title": "bstr::io module docs, 1.14.0",
      "accessedAt": "2026-11-28",
      "quote": "trait.BufReadExt"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/io.rs",
      "title": "bstr src/io.rs (master) module docs",
      "accessedAt": "2026-11-28",
      "quote": "This module currently only exports a single trait, `BufReadExt`, which provides\nfacilities for conveniently and efficiently working with lines as byte strings."
    }
  ],
  "confidence": "unverified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T20:01:27.431Z",
  "updatedAt": "2026-11-28T20:01:27.431Z",
  "runId": "rr_mx0t6gvj"
}
---

Verified 2026-11-28. docs.rs https://docs.rs/bstr/latest/bstr/io/index.html item list: trait BufReadExt, structs ByteLines and ByteRecords - nothing else. Module docs in src/io.rs on master: Utilities for working with I/O using byte strings. This module currently only exports a single trait, BufReadExt, which provides facilities for conveniently and efficiently working with lines as byte strings. More APIs may be added in the future. The trait is declared as pub trait BufReadExt: io::BufRead and its closures/examples return Result<(), io::Error>, so I/O failures surface as std io::Error rather than a bstr-specific error type. bstr's own error types live at the crate root: Utf8Error and FromUtf8Error (the latter returned by ByteVec::into_path_buf and into_os_string). Scope note: the README examples in this module (for_byte_line_with_terminator) are about stream content, not path handling, so this module is peripheral to a path-classification use case.
