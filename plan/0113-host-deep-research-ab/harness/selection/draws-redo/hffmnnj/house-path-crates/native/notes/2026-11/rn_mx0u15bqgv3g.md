---
{
  "id": "rn_mx0u15bqgv3g",
  "title": "bstr::BString is the owned growable byte string, BStr the borrowed view; Bytes is an iterator, not a string type",
  "kind": "finding",
  "summary": "Docs.rs 1.14.0 one-liners: BString is a wrapper for Vec<u8> that provides convenient string oriented trait impls, and its borrowed counterpart is BStr, a wrapper for &[u8]; Bytes is NOT a borrowed byte-string type - it is an iterator over the bytes in a byte string.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/struct.BString.html",
      "title": "BString in bstr - docs.rs 1.14.0",
      "accessedAt": "2026-11-28",
      "quote": "A wrapper for Vec<u8> that provides convenient string oriented trait impls. A BString has ownership over its contents and corresponds to a growable or shrinkable buffer. Its borrowed counterpart is a BStr, called a byte string slice."
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/struct.BStr.html",
      "title": "BStr in bstr - docs.rs 1.14.0",
      "accessedAt": "2026-11-28",
      "quote": "A wrapper for &[u8] that provides convenient string oriented trait impls. If you need ownership or a growable byte string buffer, then use BString."
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/struct.Bytes.html",
      "title": "Bytes in bstr - docs.rs 1.14.0",
      "accessedAt": "2026-11-28",
      "quote": "An iterator over the bytes in a byte string."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:57:49.238Z",
  "updatedAt": "2026-11-28T20:18:27.556Z",
  "runId": "rr_mx0t6gvj"
}
---

Quotations from docs.rs bstr 1.14.0 read 2026-11-28. struct BString: A wrapper for Vec<u8> that provides convenient string oriented trait impls. A BString has ownership over its contents and corresponds to a growable or shrinkable buffer. Its borrowed counterpart is a BStr, called a byte string slice. Using a BString is just like using a Vec<u8>, since BString implements Deref to Vec<u8>. struct BStr: A wrapper for &[u8] that provides convenient string oriented trait impls. If you need ownership or a growable byte string buffer, then use BString. ... A &BStr has the same representation as a &str. That is, a &BStr is a fat pointer which consists of a pointer to some bytes and a length. struct Bytes: declared as pub struct Bytes of lifetime a with private fields, documented as An iterator over the bytes in a byte string, produced by ByteSlice::bytes. Practical shape for a path classifier: store owned raw paths as BString, pass &BStr views, and rely on Deref to [u8]/Vec<u8> so std slice and Vec methods plus the ByteSlice/ByteVec extension methods are all available. The crate-root fn B constructs a BStr from a literal.

Correction 2026-11-28: the earlier summary rendered the BStr quote with a stray bracket; the exact docs.rs text is: A wrapper for &[u8] that provides convenient string oriented trait impls.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened struct.BString.html (bstr 1.14.0), verbatim: 'A wrapper for Vec<u8> that provides convenient string oriented trait impls. A BString has ownership over its contents and corresponds to a growable or shrinkable buffer. Its borrowed counterpart is a BStr, called a byte string slice.' Root 1.14.0 list verbatim: BStr 'A wrapper for &[u8] that provides convenient string oriented trait impls.'; Bytes 'An iterator over the bytes in a byte string.' All quotes confirmed; 'latest' = 1.14.0.
