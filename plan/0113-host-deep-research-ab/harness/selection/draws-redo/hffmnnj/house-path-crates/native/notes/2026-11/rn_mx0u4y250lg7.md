---
{
  "id": "rn_mx0u4y250lg7",
  "title": "docs.rs Bytes page for bstr 1.14.0 (iterator, not a string type)",
  "kind": "source",
  "summary": "Type page read 2026-11-28. Declaration: pub struct Bytes<'a> { /* private fields } } with the doc comment An iterator over the bytes in a byte string. 'a is the lifetime of the byte string being traversed. Only method is as_bytes. Impl list is iterator plumbing (Iterator, DoubleEndedIterator, ExactSizeIterator, FusedIterator, Clone, Debug). Important for correcting the premise: Bytes is NOT the borrowed byte-slice type; the borrowed type is BStr and there is no borrowed counterpart named Bytes for byte containers.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/struct.Bytes.html",
      "title": "docs.rs Bytes page for bstr 1.14.0 (iterator, not a string type)",
      "accessedAt": "2026-11-28",
      "quote": "An iterator over the bytes in a byte string."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.445Z",
  "updatedAt": "2026-11-28T20:00:46.445Z",
  "runId": "rr_mx0t6gvj"
}
---

Type page read 2026-11-28. Declaration: pub struct Bytes<'a> { /* private fields } } with the doc comment An iterator over the bytes in a byte string. 'a is the lifetime of the byte string being traversed. Only method is as_bytes. Impl list is iterator plumbing (Iterator, DoubleEndedIterator, ExactSizeIterator, FusedIterator, Clone, Debug). Important for correcting the premise: Bytes is NOT the borrowed byte-slice type; the borrowed type is BStr and there is no borrowed counterpart named Bytes for byte containers.
