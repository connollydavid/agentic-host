---
{
  "id": "rn_mx0u2y0qd09q",
  "title": "bstr keeps memchr as its only required dependency and commits to very conservative major-version bumps",
  "kind": "finding",
  "summary": "Cargo.toml for bstr 1.14.0 shows required dep memchr 2.7.1 (default-features = false) with regex-automata 0.4.1, serde_core and dev-deps optional, and the README promises that a 2.0 release is not expected before a period of years because BStr and BString may appear in public APIs.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/Cargo.toml",
      "title": "bstr Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "memchr = { version = \"2.7.1\", default-features = false }"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/README.md",
      "title": "bstr README",
      "accessedAt": "2026-11-28",
      "quote": "every dependency of `bstr`, except for `memchr`, is optional."
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/",
      "title": "crate bstr 1.14.0 docs.rs sidebar",
      "accessedAt": "2026-11-28",
      "quote": "100% of the crate is documented"
    },
    {
      "url": "https://crates.io/api/v1/crates/bstr",
      "title": "bstr - crates.io API JSON (1.0.0 published 2022-09-07)",
      "accessedAt": "2026-11-28"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:59:13.082Z",
  "updatedAt": "2026-11-28T19:59:13.082Z",
  "runId": "rr_mx0t6gvj"
}
---

Read 2026-11-28. Cargo.toml on master: name = "bstr", version = "1.14.0", edition = "2021", rust-version = "1.65", documentation = "https://docs.rs/bstr", repository = "https://github.com/BurntSushi/bstr"; dependencies memchr = { version = "2.7.1", default-features = false }, regex-automata version 0.4.1 optional (via the unicode feature), serde_core = { version = "1.0.85", default-features = false, optional = true }, dev-dependencies quickcheck 1 and unicode-segmentation 1.2.1 and ucd-parse 0.1.3. docs.rs sidebar for 1.14.0 lists the same dependencies and states 100% of the crate is documented. README: In general, as stated below, this crate brings lots of related APIs together into a single crate while simultaneously attempting to keep the total number of dependencies low. Indeed, every dependency of bstr, except for memchr, is optional. And on stability: since it is plausible that some of the types in this crate might end up in your public API (e.g., BStr and BString), we will commit to being very conservative with respect to new major version releases ... unless there is a major issue with the 1.0 release, I wouldn't expect a 2.0 release to come out any sooner than some period of years. MSRV policy: MSRV may be bumped in minor version releases (1.12.2 briefly required 1.73, then 1.12.3/1.13.x/1.14.0 went back to 1.65). crates.io 1.0.0 was published 2022-09-07 with rust-version 1.60.
