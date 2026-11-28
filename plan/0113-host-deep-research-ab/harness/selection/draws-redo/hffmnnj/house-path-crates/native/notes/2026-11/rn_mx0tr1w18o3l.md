---
{
  "id": "rn_mx0tr1w18o3l",
  "title": "docs.rs os_str_bytes 7.2.1 crate page",
  "kind": "source",
  "summary": "os_str_bytes docs read 2026-11-28: lossless str-like methods on OsStr/OsString (OsStrBytesExt), RawOsStr wrappers; its byte encoding is unspecified and 'should not be used for storage'; MIT OR Apache-2.0; 7.2.1 released 22 Nov 2026.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://docs.rs/os_str_bytes/latest/os_str_bytes/",
      "title": "os_str_bytes 7.2.1 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "without resorting to panics or corruption for invalid UTF-8"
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

URL: https://docs.rs/os_str_bytes/latest/os_str_bytes/ (os_str_bytes 7.2.1, docs.rs-dated 22 November 2026, author dylni, dep memchr ^2.3.5 optional). 'This crate provides additional functionality for OsStr and OsString, without resorting to panics or corruption for invalid UTF-8. Thus, familiar methods from str and String can be used.' Main trait OsStrBytesExt: methods 'analogous to those of str but for OsStr... will never panic for invalid UTF-8'. Wrappers RawOsStr/RawOsString (legacy). Encoding: 'intentionally unspecified... compatible with UTF-8... Since this encoding can change between versions and platforms, it should not be used for storage. The standard library provides implementations of OsStrExt and OsStringExt... which should be preferred for that use case.' io-safe user-input conversions: OsStrBytes::from_io_bytes / to_io_bytes. Related crates listed: print_bytes, uniquote. Example uses env::args_os with file.starts_with('-') on OsStr via OsStrBytesExt. License sidebar: MIT OR Apache-2.0.
