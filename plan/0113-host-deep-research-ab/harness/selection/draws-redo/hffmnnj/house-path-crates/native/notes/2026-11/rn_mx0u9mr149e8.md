---
{
  "id": "rn_mx0u9mr149e8",
  "title": "os_str_bytes deliberately leaves its byte encoding unspecified; docs never name WTF-8 or claim Windows byte validity",
  "kind": "finding",
  "summary": "The docs state the byte encoding used by conversions is \"an intentionally unspecified encoding\" that may vary by platform, with two invariants: UTF-8 compatibility (splitting on UTF-8 characters yields valid sequences that re-encode without error) and losslessness (OsStr/OsString always reconstructible from extracted bytes). Nothing in the docs read says the bytes are valid UTF-8 on Windows, names WTF-8, or claims Windows bytes match OS-internal storage — the docs instead warn the encoding \"may not match how OsStr stores these strings internally, which is undocumented\".",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://docs.rs/os_str_bytes",
      "title": "docs.rs crate os_str_bytes 7.2.1 (root, Encoding Conversions & User Input sections)",
      "accessedAt": "2026-11-28",
      "quote": "Methods provided by the “conversions” feature use an intentionally unspecified encoding. It may vary for different platforms, so defining it would run contrary to the goal of generic string handling."
    },
    {
      "url": "https://docs.rs/os_str_bytes",
      "title": "docs.rs crate os_str_bytes 7.2.1 (Encoding Conversions)",
      "accessedAt": "2026-11-28",
      "quote": "Since this encoding can change between versions and platforms, it should not be used for storage. The standard library provides implementations of OsStrExt and OsStringExt for various platforms, which should be preferred for that use case."
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.069Z",
  "updatedAt": "2026-11-28T20:18:59.188Z",
  "runId": "rr_mx0t6gvj"
}
---

docs.rs 7.2.1 "Encoding Conversions": "Methods provided by the 'conversions' feature use an intentionally unspecified encoding. It may vary for different platforms, so defining it would run contrary to the goal of generic string handling." Invariants: "The encoding will be compatible with UTF-8..." and "All characters valid in platform strings are representable. OsStr and OsString can always be losslessly reconstructed from extracted bytes." Caveats: "Note that the chosen encoding may not match how OsStr stores these strings internally, which is undocumented"; "Concatenation may yield unexpected results without a UTF-8 separator... This limitation also makes it undesirable to use the bytes in interchange"; "Since this encoding can change between versions and platforms, it should not be used for storage. The standard library provides implementations of OsStrExt and OsStringExt for various platforms, which should be preferred for that use case." The "User Input" section steers external input to from_io_bytes/to_io_bytes (the IO-safe subset).

Verifier 2026-11-28 (rr_mx0t6gvj): reopened docs.rs/os_str_bytes/latest root (7.2.1). Verbatim: 'Methods provided by the “conversions” feature use an intentionally unspecified encoding. It may vary for different platforms, so defining it would run contrary to the goal of generic string handling.' Invariants verbatim: 'The encoding will be compatible with UTF-8. In particular, splitting an encoded byte sequence by a UTF-8–encoded character always produces other valid byte sequences. They can be re-encoded without error…' and 'All characters valid in platform strings are representable. OsStr and OsString can always be losslessly reconstructed from extracted bytes.' Caveats verbatim: 'may not match how OsStr stores these strings internally, which is undocumented'; 'Since this encoding can change between versions and platforms, it should not be used for storage.' Negative check: 'WTF-8' does not occur on the 7.2.1 root page. User Input section steers external bytes to from_io_bytes/to_io_bytes. Full statement entailed.
