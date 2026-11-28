---
{
  "id": "rn_mx0u2y0nlank",
  "title": "bstr substitutes U+FFFD for invalid UTF-8 only in codepoint-level operations, leaving raw bytes intact",
  "kind": "finding",
  "summary": "The crate docs state that whenever operations defined only on codepoints are used, bstr converts invalid UTF-8 to the Unicode replacement codepoint U+FFFD, so byte-level operations on paths are unaffected and only char/word-style iteration substitutes.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs",
      "title": "bstr src/lib.rs (master), section Handling of invalid UTF-8",
      "accessedAt": "2026-11-28",
      "quote": "whenever operations defined only on codepoints are used,\nthis library will automatically convert invalid UTF-8 to the Unicode\nreplacement codepoint, `U+FFFD`"
    }
  ],
  "confidence": "unverified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:59:13.079Z",
  "updatedAt": "2026-11-28T19:59:13.079Z",
  "runId": "rr_mx0t6gvj"
}
---

From the crate docs section Handling of invalid UTF-8 (src/lib.rs, mirrored on docs.rs 1.14.0), read 2026-11-28: Since byte strings are only *conventionally* UTF-8, there is no guarantee that byte strings contain valid UTF-8. Indeed, it is perfectly legal for a byte string to contain arbitrary bytes. However, since this library defines a *string* type, it provides many operations specified by Unicode. These operations are typically only defined over codepoints, and thus have no real meaning on bytes that are invalid UTF-8 ... For this reason, whenever operations defined only on codepoints are used, this library will automatically convert invalid UTF-8 to the Unicode replacement codepoint, U+FFFD. The documented example is let bs = b"a\xFF\xFFz"; whose chars() iterator yields ['a', U+FFFD, U+FFFD, 'z']. Relevance to classifying non-UTF-8 paths: byte-oriented predicates (find_byte, split on b'/', starts_with_str, byteset matching) never lose or rewrite bytes, so a classification built on byte methods is lossless; lossy substitution only appears if the code opts into char/word/grapheme iteration or the _lossy conversion helpers.
