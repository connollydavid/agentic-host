---
{
  "id": "rn_mx0tr1w30r22",
  "title": "os_str_bytes targets lossless str-style operations directly on OsStr, but its byte encoding is non-portable",
  "kind": "finding",
  "summary": "os_str_bytes 7.2.1 provides OsStrBytesExt ('analogous methods to str... never panic for invalid UTF-8'), RawOsStr/RawOsString, and OsStrBytes/OsStringBytes byte conversion; its own docs forbid using its encoding for storage or user I/O (io-safe conversion methods provided for that).",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://docs.rs/os_str_bytes/latest/os_str_bytes/",
      "title": "os_str_bytes 7.2.1 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "These methods will never panic for invalid UTF-8 in a platform string, so they can be used to manipulate OsStr values"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.227Z",
  "updatedAt": "2026-11-28T19:49:58.227Z",
  "runId": "rr_mx0t6gvj"
}
---

docs.rs/os_str_bytes 7.2.1 (2026-11-22): positioning quote: 'This crate provides additional functionality for OsStr and OsString, without resorting to panics or corruption for invalid UTF-8.' Most methods 'should not be used to convert byte sequences that did not originate from OsStr'; user-facing I/O must go through from_io_bytes/to_io_bytes. Encoding invariants: 'compatible with UTF-8' and 'OsStr and OsString can always be losslessly reconstructed from extracted bytes', but 'should not be used for storage. The standard library... should be preferred for that use case.' Default features: memchr (perf) + raw_os_str. Sealed traits. Related-crate section lists print_bytes and uniquote for display. Workload fit: good when the CLI must stay in OsStr (platform-agnostic incl. Windows) while doing str-like matching (its example does file.starts_with('-') over env::args_os()); weaker than bstr for byte-pattern tooling because extracted bytes are explicitly opaque inter-change material.
