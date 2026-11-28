---
{
  "id": "rn_mx0u2y0j7sxm",
  "title": "bstr 1.14 feature flags are default, std, alloc, unicode, serde; there is no use_std flag",
  "kind": "finding",
  "summary": "Cargo.toml for bstr 1.14.0 defines default = [std, unicode] with std = [alloc, memchr/std, serde_core?/std], alloc = [memchr/alloc, serde_core?/alloc], unicode = [dep:regex-automata] and serde = [dep:serde_core]; the historical use_std flag the task asks about does not exist in 1.x (0.2.x used serde1/serde1-nostd/std/unicode).",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/Cargo.toml",
      "title": "bstr Cargo.toml (master) features",
      "accessedAt": "2026-11-28",
      "quote": "default = [\"std\", \"unicode\"]\nstd = [\"alloc\", \"memchr/std\", \"serde_core?/std\"]\nalloc = [\"memchr/alloc\", \"serde_core?/alloc\"]\nunicode = [\"dep:regex-automata\"]\nserde = [\"dep:serde_core\"]"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/README.md",
      "title": "bstr README, Cargo features section",
      "accessedAt": "2026-11-28",
      "quote": "* `unicode` - **Enabled** by default. This provides APIs that require sizable\n  Unicode data compiled into the binary."
    },
    {
      "url": "https://crates.io/api/v1/crates/bstr",
      "title": "bstr - crates.io API JSON (feature lists per version)",
      "accessedAt": "2026-11-28"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:59:13.075Z",
  "updatedAt": "2026-11-28T19:59:13.075Z",
  "runId": "rr_mx0t6gvj"
}
---

Cargo.toml on master read 2026-11-28, verbatim features block: default = ["std", "unicode"]; std = ["alloc", "memchr/std", "serde_core?/std"]; alloc = ["memchr/alloc", "serde_core?/alloc"]; unicode = ["dep:regex-automata"]; serde = ["dep:serde_core"]. crates.io version metadata for 1.14.0 lists the same five feature keys. The README explains: std provides APIs that require the standard library, such as Vec<u8> and PathBuf; alloc provides allocation-dependent APIs; unicode provides APIs requiring sizable Unicode data compiled into the binary, e.g. grapheme/word/sentence segmenters, and notes that enabling unicode currently requires enabling std; serde enables serde trait impls for BStr and BString. Historical check via crates.io: 0.2.17 features were default, serde1, serde1-nostd, std, unicode; 1.0.0 already used alloc/default/serde/std/unicode. Consequence: a minimal path-handling build can disable unicode to shrink binary size but cannot drop std if PathBuf APIs are wanted; there is no flag named use_std.
