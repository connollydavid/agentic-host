---
{
  "id": "rn_mx0u9mqyrbgl",
  "title": "os_str_bytes 7.x API: OsStrBytes/OsStrBytesExt/OsStringBytes traits + RawOsStr/RawOsString wrappers; no ByteString",
  "kind": "finding",
  "summary": "os_str_bytes 7.2.1 exposes traits OsStrBytes (\"A platform agnostic variant of OsStrExt\"), OsStrBytesExt, OsStringBytes, Pattern, RawOsStrCow and structs RawOsStr, RawOsString, NonUnicodeOsStr, OsUnit, EncodingError. There is no ByteString/ByteStr type; RawOsString (an OsString wrapper) is the only owned byte-string-ish type — no standalone owned byte string like bstr's ByteString.",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://docs.rs/os_str_bytes",
      "title": "docs.rs crate os_str_bytes 7.2.1 (root)",
      "accessedAt": "2026-11-28",
      "quote": "OsStrBytes: A platform agnostic variant of OsStrExt. … RawOsString: A container for owned byte strings converted by this crate."
    },
    {
      "url": "https://docs.rs/os_str_bytes/6.6.1/os_str_bytes/struct.ByteString.html",
      "title": "docs.rs 6.6.1 ByteString item page (404)",
      "accessedAt": "2026-11-28",
      "quote": "StatusCode: non 2xx status code (404 GET https://docs.rs/os_str_bytes/6.6.1/os_str_bytes/struct.ByteString.html)"
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.066Z",
  "updatedAt": "2026-11-28T20:18:27.561Z",
  "runId": "rr_mx0t6gvj"
}
---

docs.rs 7.2.1 crate root lists Traits: OsStrBytes — "A platform agnostic variant of OsStrExt"; OsStrBytesExt — "An extension trait providing additional methods to OsStr" ("The most important trait included"); OsStringBytes — "A platform agnostic variant of OsStringExt"; Pattern; RawOsStrCow. Structs: RawOsStr — "A container providing additional functionality for OsStr"; RawOsString — "A container for owned byte strings converted by this crate"; NonUnicodeOsStr; OsUnit; EncodingError. Root page: the wrappers are "primarily legacy types from when this crate needed to perform more frequent encoding conversions. However, they may be useful for their trait implementations." Byte conversions return Cow<[u8]> (to_raw_bytes/to_io_bytes/to_io_bytes_lossy) rather than owned Vec/ByteString. docs.rs/os_str_bytes/6.6.1/os_str_bytes/struct.ByteString.html returns 404 (no ByteString at 6.6.1 either); 2.4.0 docs list only OsStrBytes, OsStringBytes, EncodingError, raw module. All traits are sealed.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened docs.rs/os_str_bytes/latest (=7.2.1, crates.io max_version 7.2.1). Root page confirms OsStrBytes, OsStrBytesExt ('The most important trait included'), OsStringBytes; raw_os_str feature provides iter/NonUnicodeOsStr/OsStrBytesExt/OsUnit/Pattern/RawOsStr/RawOsStrCow/RawOsString; checked_conversions provides EncodingError/from_raw_bytes. 'RawOsStr is a wrapper for OsStr. RawOsString is a wrapper for OsString'; wrappers 'primarily legacy types'. 'ByteString' absent from 7.2.1 root page text (no such type in 7.x). Correction to run-assignment parenthetical: reopened 6.6.1 docs root — 'ByteString' is likewise absent there, so 'older 6.6.1 had one' is NOT supported; the note's own assertion (6.6.1 also lacks ByteString) matches the docs read.
