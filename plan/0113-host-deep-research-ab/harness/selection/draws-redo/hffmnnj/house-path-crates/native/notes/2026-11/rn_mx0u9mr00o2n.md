---
{
  "id": "rn_mx0u9mr00o2n",
  "title": "OsStrBytes trait converts std OsStr and Path to/from raw bytes, losslessly for invalid UTF-8",
  "kind": "finding",
  "summary": "The OsStrBytes trait (impl'd for std OsStr and std Path; OsStringBytes for OsString) provides to_raw_bytes/assert_from_raw_bytes/from_raw_bytes (feature-gated) plus always-on IO-safe to_io_bytes, to_io_bytes_lossy, from_io_bytes. The crate states it works \"without resorting to panics or corruption for invalid UTF-8\".",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytes.html",
      "title": "docs.rs os_str_bytes 7.2.1 trait OsStrBytes",
      "accessedAt": "2026-11-28",
      "quote": "pub trait OsStrBytes: Sealed + ToOwned { fn assert_from_raw_bytes ... fn from_io_bytes(string: &[u8]) -> Option<&Self>; ... fn to_raw_bytes(&self) -> Cow<'_, [u8]> } … impl OsStrBytes for Path"
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.068Z",
  "updatedAt": "2026-11-28T20:18:59.185Z",
  "runId": "rr_mx0t6gvj"
}
---

docs.rs 7.2.1 trait page: `pub trait OsStrBytes: Sealed + ToOwned` with methods assert_from_raw_bytes (feature conversions; "Panics if the string is not valid for the unspecified encoding"), from_io_bytes -> Option<&Self>, from_raw_bytes -> Result<Cow<Self>, EncodingError> (feature checked_conversions, gated behind OS_STR_BYTES_CHECKED_CONVERSIONS env var for libraries), to_io_bytes -> Option<&[u8]>, to_io_bytes_lossy -> Cow<[u8]>, to_raw_bytes -> Cow<[u8]> ("The returned string will use an unspecified encoding"). Foreign impls: impl OsStrBytes for OsStr; impl OsStrBytes for Path. Crate doc: "This crate provides additional functionality for OsStr and OsString, without resorting to panics or corruption for invalid UTF-8." Note to_raw_bytes/to_io_bytes exist beyond the default features: default = memchr + raw_os_str; "conversions" is an optional feature.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytes.html (7.2.1). Observed: 'Implementations on Foreign Types: OsStr, Path' with verbatim 'impl OsStrBytes for OsStr' and 'impl OsStrBytes for Path'; required methods assert_from_raw_bytes, from_io_bytes, from_raw_bytes, to_io_bytes, to_io_bytes_lossy, to_raw_bytes. assert_from_raw_bytes and to_raw_bytes marked 'Available on crate feature conversions only'; root page shows from_raw_bytes+EncodingError under optional checked_conversions with the OS_STR_BYTES_CHECKED_CONVERSIONS env-var caveat; to_io_bytes/from_io_bytes/to_io_bytes_lossy ungated. Root verbatim: '…functionality for OsStr and OsString, without resorting to panics or corruption for invalid UTF-8.' Full statement entailed.
