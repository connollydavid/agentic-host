---
{
  "id": "rn_mx0u4y20xcgq",
  "title": "docs.rs crate root page for bstr 1.14.0 (overview, path and invalid-UTF-8 sections)",
  "kind": "source",
  "summary": "Rendered crate docs for 1.14.0, read 2026-11-28 (sidebar: bstr 1.14.0, MIT OR Apache-2.0, 18 November 2026, owners BurntSushi, deps memchr ^2.7.1 / regex-automata ^0.4.1 optional / serde_core ^1.0.85 optional, 100% of the crate is documented, 1.65 MSRV implied by crates.io). Sections: Overview, Quick examples, When should I use byte strings?, bstr in public APIs, Differences with standard strings, Handling of invalid UTF-8, File paths and OS strings, Cargo features. Overview quotes: This crate provides two important traits that provide string oriented me",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/",
      "title": "docs.rs crate root page for bstr 1.14.0 (overview, path and invalid-UTF-8 sections)",
      "accessedAt": "2026-11-28",
      "quote": "Byte strings are just like standard Unicode strings with one very important difference: byte strings are only conventionally UTF-8 while Rust's standard Unicode strings are guaranteed to be valid UTF-8."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.440Z",
  "updatedAt": "2026-11-28T20:00:46.440Z",
  "runId": "rr_mx0t6gvj"
}
---

Rendered crate docs for 1.14.0, read 2026-11-28 (sidebar: bstr 1.14.0, MIT OR Apache-2.0, 18 November 2026, owners BurntSushi, deps memchr ^2.7.1 / regex-automata ^0.4.1 optional / serde_core ^1.0.85 optional, 100% of the crate is documented, 1.65 MSRV implied by crates.io). Sections: Overview, Quick examples, When should I use byte strings?, bstr in public APIs, Differences with standard strings, Handling of invalid UTF-8, File paths and OS strings, Cargo features. Overview quotes: This crate provides two important traits that provide string oriented methods on &[u8] and Vec<u8> types: ByteSlice extends the [u8] type ... ByteVec extends the Vec<u8> type ... Additionally, this crate provides two concrete byte string types that deref to [u8] and Vec<u8>. Enumerating the item links gives BStr, BString, Bytes and 28 iterator/error structs, traits ByteSlice and ByteVec, fns B, concat, join, decode_utf8, decode_last_utf8 - and no ByteString, OsStrBytes or PathBytes. The File paths and OS strings section is the most decision-relevant passage (see the linked findings).
