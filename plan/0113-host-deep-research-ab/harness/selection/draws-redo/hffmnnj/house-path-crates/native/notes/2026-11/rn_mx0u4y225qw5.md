---
{
  "id": "rn_mx0u4y225qw5",
  "title": "docs.rs BString page for bstr 1.14.0",
  "kind": "source",
  "summary": "Type page read 2026-11-28. Opening summary: A wrapper for Vec<u8> that provides convenient string oriented trait impls. A BString has ownership over its contents and corresponds to a growable or shrinkable buffer. Its borrowed counterpart is a BStr, called a byte string slice. Using a BString is just like using a Vec<u8>, since BString implements Deref to Vec<u8>. Section headings: Examples, Representation, Associated Functions (new), Methods from Deref<Target = Vec<u8>>, Methods from Deref<Target = [T]>, plus ByteSlice/ByteVec methods and trait impls (C",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/struct.BString.html",
      "title": "docs.rs BString page for bstr 1.14.0",
      "accessedAt": "2026-11-28",
      "quote": "A wrapper for Vec<u8> that provides convenient string oriented trait impls."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.442Z",
  "updatedAt": "2026-11-28T20:00:46.442Z",
  "runId": "rr_mx0t6gvj"
}
---

Type page read 2026-11-28. Opening summary: A wrapper for Vec<u8> that provides convenient string oriented trait impls. A BString has ownership over its contents and corresponds to a growable or shrinkable buffer. Its borrowed counterpart is a BStr, called a byte string slice. Using a BString is just like using a Vec<u8>, since BString implements Deref to Vec<u8>. Section headings: Examples, Representation, Associated Functions (new), Methods from Deref<Target = Vec<u8>>, Methods from Deref<Target = [T]>, plus ByteSlice/ByteVec methods and trait impls (Clone, Debug, Display, Default, Ord, Eq, Hash, From impls, PartialEq<str>/&str/Path and others). This is the page that establishes BString, not ByteString, as the owned type.
