---
{
  "id": "rn_mx0u4y23ctub",
  "title": "docs.rs BStr page for bstr 1.14.0",
  "kind": "source",
  "summary": "Type page read 2026-11-28. Opening summary: A wrapper for &[u8] that provides convenient string oriented trait impls. If you need ownership or a growable byte string buffer, then use BString. Using a &BStr is just like using a &[u8], since BStr implements Deref to [u8]. Section Representation: A &BStr has the same representation as a &str. That is, a &BStr is a fat pointer which consists of a pointer to some bytes and a length. Sections: Representation, Trait implementations, Associated Functions (new), plus the full ByteSlice method surface (find_iter,",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/struct.BStr.html",
      "title": "docs.rs BStr page for bstr 1.14.0",
      "accessedAt": "2026-11-28",
      "quote": "A wrapper for &[u8] that provides convenient string oriented trait impls."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.443Z",
  "updatedAt": "2026-11-28T20:00:46.443Z",
  "runId": "rr_mx0t6gvj"
}
---

Type page read 2026-11-28. Opening summary: A wrapper for &[u8] that provides convenient string oriented trait impls. If you need ownership or a growable byte string buffer, then use BString. Using a &BStr is just like using a &[u8], since BStr implements Deref to [u8]. Section Representation: A &BStr has the same representation as a &str. That is, a &BStr is a fat pointer which consists of a pointer to some bytes and a length. Sections: Representation, Trait implementations, Associated Functions (new), plus the full ByteSlice method surface (find_iter, split_str, chars, graphemes, trim, eq_ignore_ascii_case from slices, etc.). serde support is documented as feature-gated.
