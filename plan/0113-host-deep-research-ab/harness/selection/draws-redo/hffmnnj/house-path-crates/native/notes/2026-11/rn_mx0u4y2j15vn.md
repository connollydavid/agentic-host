---
{
  "id": "rn_mx0u4y2j15vn",
  "title": "ripgrep globset Cargo.toml on master (bstr with default-features off, std only)",
  "kind": "source",
  "summary": "Consumer evidence read 2026-11-28. globset (path pattern matching, BurntSushi/ripgrep monorepo at crates/globset) requires bstr 1.6.2 with default-features = false and only the std feature - precedent for using bstr for path matching without compiling the Unicode tables. The ripgrep workspace root Cargo.toml on the same branch pins bstr = \"1.7.0\", and crates/printer/Cargo.toml (grep-printer 0.3.2, author Andrew Gallant, license Unlicense OR MIT) pins bstr = \"1.6.2\". Caveat: these are version requirements, not proof of which bstr APIs are used, and they a",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/globset/Cargo.toml",
      "title": "ripgrep globset Cargo.toml on master (bstr with default-features off, std only)",
      "accessedAt": "2026-11-28",
      "quote": "bstr = { version = \"1.6.2\", default-features = false, features = [\"std\"] }"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.459Z",
  "updatedAt": "2026-11-28T20:00:46.459Z",
  "runId": "rr_mx0t6gvj"
}
---

Consumer evidence read 2026-11-28. globset (path pattern matching, BurntSushi/ripgrep monorepo at crates/globset) requires bstr 1.6.2 with default-features = false and only the std feature - precedent for using bstr for path matching without compiling the Unicode tables. The ripgrep workspace root Cargo.toml on the same branch pins bstr = "1.7.0", and crates/printer/Cargo.toml (grep-printer 0.3.2, author Andrew Gallant, license Unlicense OR MIT) pins bstr = "1.6.2". Caveat: these are version requirements, not proof of which bstr APIs are used, and they are lower bounds resolved upward by semver within 1.x.
