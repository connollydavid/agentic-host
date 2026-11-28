---
{
  "id": "rn_mx0u15bsyctx",
  "title": "bstr has no OsStrBytes or PathBytes traits; the sealed traits ByteSlice and ByteVec carry path access",
  "kind": "finding",
  "summary": "OsStrBytes and PathBytes are absent from bstr (both 404 on docs.rs 1.14.0 and missing from the 0.2.17 and 0.1.0 trait lists); bstr instead exposes two crate-root traits, ByteSlice on [u8] and ByteVec on Vec<u8>, which are sealed and hold the OsStr/Path conversions.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/trait.OsStrBytes.html",
      "title": "docs.rs 404 page for bstr::OsStrBytes",
      "accessedAt": "2026-11-28",
      "quote": "The latest version of `bstr` (1.14.0) exists, but this page inside it could not be found."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs",
      "title": "bstr src/lib.rs (master) crate docs",
      "accessedAt": "2026-11-28",
      "quote": "[`ByteSlice`](trait.ByteSlice.html) extends the `[u8]` type with additional\n  string oriented methods.\n* [`ByteVec`](trait.ByteVec.html) extends the `Vec<u8>` type with additional\n  string oriented methods."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs",
      "title": "bstr src/ext_slice.rs (master) ByteSlice docs",
      "accessedAt": "2026-11-28",
      "quote": "A trait that extends &\\[u8\\] with string oriented methods."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:57:49.240Z",
  "updatedAt": "2026-11-28T20:18:27.557Z",
  "runId": "rr_mx0t6gvj"
}
---

Evidence read 2026-11-28: https://docs.rs/bstr/latest/bstr/trait.OsStrBytes.html and https://docs.rs/bstr/latest/bstr/trait.PathBytes.html both return HTTP 404. Enumerating docs.rs root trait links gives only ByteSlice and ByteVec for 1.14.0 and for 0.2.17 (0.1.0 instead lists SliceIndex and has neither ByteSlice nor ByteVec, so those two traits are the long-standing 0.2/1.x API). The crate docs state: This crate provides two important traits that provide string oriented methods on &[u8] and Vec<u8> types: ByteSlice extends the [u8] type with additional string oriented methods. ByteVec extends the Vec<u8> type with additional string oriented methods. Source doc comments on master add: This trait is sealed and cannot be implemented outside of bstr. Method counts on master: ByteSlice declares 107 fns, ByteVec declares 37. Those trait names (OsStrBytes, PathBytes) are the API of os_str_bytes, the competing crate in this decision, which is the probable origin of the premise.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened trait.OsStrBytes.html and trait.PathBytes.html (bstr latest/1.14.0): both HTTP 404 with the same 'could not be found' message. Root 1.14.0 lists only traits ByteSlice and ByteVec and states 'ByteSlice extends the [u8] type… ByteVec extends the Vec<u8> type…'; 'OsStrBytes'/'PathBytes' absent from root page text. trait.ByteSlice.html shows 'pub trait ByteSlice: Sealed' and 'This trait is sealed and cannot be implemented outside of bstr'. OsStr/Path conversion methods observed on both trait pages (see rn_mx0u2y0edurj verification).
