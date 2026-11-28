---
{
  "id": "rn_mx0u7sgh4wnk",
  "title": "OsStrBytes trait converts std OsStr and Path to/from raw bytes, losslessly for invalid UTF-8",
  "kind": "finding",
  "summary": "The OsStrBytes trait (impl'd for std OsStr and std Path, also OsString via OsStringBytes) provides to_raw_bytes/assert_from_raw_bytes/from_raw_bytes (feature-gated) plus always-on IO-safe to_io_bytes, to_io_bytes_lossy, from_io_bytes. The crate states it works \"without resorting to panics or corruption for invalid UTF-8\".",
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
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:02:59.153Z",
  "updatedAt": "2026-11-28T20:06:48.734Z",
  "runId": "rr_mx0t6gvj"
}
---

docs.rs 7.2.1 trait page: `pub trait OsStrBytes: Sealed + ToOwned` with methods assert_from_raw_bytes (feature conversions; "Panics if the string is not valid for the unspecified encoding"), from_io_bytes -> Option<&Self>, from_raw_bytes -> Result<Cow<Self>, EncodingError> (feature checked_conversions, gated behind OS_STR_BYTES_CHECKED_CONVERSIONS env var for libraries), to_io_bytes -> Option<&[u8]>, to_io_bytes_lossy -> Cow<[u8]>, to_raw_bytes -> Cow<[u8]> ("The returned string will use an unspecified encoding"). Foreign impls listed: impl OsStrBytes for OsStr; impl OsStrBytes for Path. Crate doc: "This crate provides additional functionality for OsStr and OsString, without resorting to panics or corruption for invalid UTF-8." to_raw_bytes is behind the default-on "conversions"-family features: note conversions is optional (not default); default features are memchr + raw_os_str.

Superseded by rn_mx0u9mr00o2n: an earlier save call partially committed this duplicate before an argument-validation error; the newer note is the canonical version.
