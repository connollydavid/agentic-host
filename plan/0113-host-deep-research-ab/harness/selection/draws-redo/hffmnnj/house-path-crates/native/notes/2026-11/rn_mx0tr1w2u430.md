---
{
  "id": "rn_mx0tr1w2u430",
  "title": "Lossy OsStr conversions (to_string_lossy, display) are information-losing and unusable for path classification round-trips",
  "kind": "finding",
  "summary": "std's lossy APIs replace every non-UTF-8 sequence with U+FFFD; OsStr::display 'may perform lossy conversion, depending on the platform'. Classifying via lossy strings can collide distinct paths and cannot round-trip.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/ffi/struct.OsStr.html",
      "title": "Struct OsStr - std::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "Any non-UTF-8 sequences are replaced with U+FFFD REPLACEMENT CHARACTER."
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html",
      "title": "Trait ByteSlice - bstr 1.14.0 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "Note that this can prevent the correct roundtripping of file paths when the representation of Path is opaque."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T20:25:06.645Z",
  "runId": "rr_mx0t6gvj"
}
---

std 1.100.1: to_string_lossy 'Any non-UTF-8 sequences are replaced with U+FFFD REPLACEMENT CHARACTER'; display 'This may perform lossy conversion, depending on the platform.' bstr 1.14.0 ByteSlice::to_path_lossy warns the same ('this can prevent the correct roundtripping of file paths when the representation of Path is opaque'). Decision-relevant: the CLI can render non-UTF-8 names lossily for humans, but matching/extension/glob logic must stay in the lossless domain (OsStr or bytes / BStr / RawOsStr).

Coordinator source check 2026-11-28: re-fetched OsStr page: to_string_lossy 'Any non-UTF-8 sequences are replaced with U+FFFD REPLACEMENT CHARACTER.'; display 'This may perform lossy conversion, depending on the platform.' Full entailment.
