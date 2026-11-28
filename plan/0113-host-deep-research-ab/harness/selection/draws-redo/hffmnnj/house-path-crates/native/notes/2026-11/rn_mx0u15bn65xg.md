---
{
  "id": "rn_mx0u15bn65xg",
  "title": "bstr license field is exactly MIT OR Apache-2.0, dual-licensed at user option",
  "kind": "finding",
  "summary": "crates.io metadata and Cargo.toml both give license = MIT OR Apache-2.0, and the repo ships LICENSE-MIT (standard MIT, Copyright (c) 2018-2019 Andrew Gallant) and LICENSE-APACHE (Apache 2.0), with the README stating the project is licensed under either at your option.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/bstr",
      "title": "bstr - crates.io API JSON",
      "accessedAt": "2026-11-28",
      "quote": "\"license\":\"MIT OR Apache-2.0\""
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/Cargo.toml",
      "title": "bstr Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "license = \"MIT OR Apache-2.0\""
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/LICENSE-MIT",
      "title": "bstr LICENSE-MIT",
      "accessedAt": "2026-11-28",
      "quote": "The MIT License (MIT)\n\nCopyright (c) 2018-2019 Andrew Gallant"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/LICENSE-APACHE",
      "title": "bstr LICENSE-APACHE",
      "accessedAt": "2026-11-28",
      "quote": "Apache License\n                        Version 2.0, January 2004"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/README.md",
      "title": "bstr README (License section)",
      "accessedAt": "2026-11-28",
      "quote": "This project is licensed under either of\n\n * Apache License, Version 2.0, ([LICENSE-APACHE](LICENSE-APACHE) or\n   https://www.apache.org/licenses/LICENSE-2.0)\n * MIT license ([LICENSE-MIT](LICENSE-MIT) or\n   https://opensource.org/licenses/MIT)\n\nat your option."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:57:49.235Z",
  "updatedAt": "2026-11-28T20:18:27.560Z",
  "runId": "rr_mx0t6gvj"
}
---

Exact strings read 2026-11-28. crates.io version metadata for every 1.x version inspected carries the license string MIT OR Apache-2.0. GitHub master Cargo.toml line: license = "MIT OR Apache-2.0". GitHub contents API for the repo root lists COPYING, LICENSE-APACHE, LICENSE-MIT and no other license file. LICENSE-MIT opens with: The MIT License (MIT) / Copyright (c) 2018-2019 Andrew Gallant. LICENSE-APACHE is the full Apache License, Version 2.0, January 2004 text (10,847 bytes). Notable caveat the README states: the data in src/unicode/data/ is licensed under the Unicode License Agreement, but only used in tests, so it does not add a runtime license obligation. For an MIT/Apache-2.0 Rust CLI this is a compatible, permissive choice.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened crates.io/api/v1/crates/bstr → "license":"MIT OR Apache-2.0" (in 1.14.0 and 1.13.1 version records; max_version/newest 1.14.0) and master Cargo.toml → license = "MIT OR Apache-2.0"; docs.rs 1.14.0 sidebar also renders 'MIT OR Apache-2.0'. Exact-string claim confirmed. Verifier did not re-fetch LICENSE-MIT/LICENSE-APACHE/README file contents quoted in the note (corroborating detail only, not the claim's decisive content).
