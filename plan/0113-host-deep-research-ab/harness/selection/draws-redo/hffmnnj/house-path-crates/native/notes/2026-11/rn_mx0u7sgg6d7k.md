---
{
  "id": "rn_mx0u7sgg6d7k",
  "title": "os_str_bytes 7.x API: OsStrBytes/OsStrBytesExt/OsStringBytes traits + RawOsStr/RawOsString wrappers; no ByteString",
  "kind": "finding",
  "summary": "os_str_bytes 7.2.1 exposes traits OsStrBytes (\"A platform agnostic variant of OsStrExt\"), OsStrBytesExt, OsStringBytes, Pattern, RawOsStrCow and structs RawOsStr, RawOsString, NonUnicodeOsStr, OsUnit, EncodingError. There is no ByteString/ByteStr type; the docs call RawOsStr/RawOsString \"primarily legacy\" wrappers, and RawOsString (an OsString wrapper) is the only owned byte-string-ish type — the crate has no standalone owned byte string like bstr's ByteString.",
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
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:02:59.152Z",
  "updatedAt": "2026-11-28T20:06:48.732Z",
  "runId": "rr_mx0t6gvj"
}
---

docs.rs 7.2.1 crate root lists Traits: OsStrBytes — "A platform agnostic variant of OsStrExt"; OsStrBytesExt — "An extension trait providing additional methods to OsStr" (described as "The most important trait included"); OsStringBytes — "A platform agnostic variant of OsStringExt"; Pattern; RawOsStrCow. Structs: RawOsStr — "A container providing additional functionality for OsStr"; RawOsString — "A container for owned byte strings converted by this crate"; NonUnicodeOsStr; OsUnit; EncodingError. Root page: "the following wrappers are provided. They are primarily legacy types from when this crate needed to perform more frequent encoding conversions. However, they may be useful for their trait implementations." Byte conversions return Cow<[u8]> (to_raw_bytes/to_io_bytes/to_io_bytes_lossy) rather than owned Vec/ByteString. docs.rs/os_str_bytes/6.6.1/os_str_bytes/struct.ByteString.html returns 404 (no ByteString at 6.6.1 either); 2.4.0 docs list only OsStrBytes, OsStringBytes, EncodingError, raw module. All traits are sealed.

Superseded by rn_mx0u9mqyrbgl: an earlier save call partially committed this duplicate before an argument-validation error; the newer note is the canonical version.
