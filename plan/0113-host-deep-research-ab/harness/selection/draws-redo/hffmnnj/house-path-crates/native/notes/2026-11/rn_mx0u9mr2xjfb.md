---
{
  "id": "rn_mx0u9mr2xjfb",
  "title": "os_str_bytes is dual-licensed MIT OR Apache-2.0 (crates.io field + LICENSE-MIT, LICENSE-APACHE, COPYRIGHT)",
  "kind": "finding",
  "summary": "Every version queried in crates.io metadata carries license \"MIT OR Apache-2.0\". The repository ships LICENSE-MIT (MIT License, Copyright (c) 2019 dylni), LICENSE-APACHE (Apache License 2.0), and a COPYRIGHT file stating \"at your option\" dual licensing; the GitHub repo page confirms \"Apache-2.0, MIT licenses found\".",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/os_str_bytes",
      "title": "crates.io API: os_str_bytes metadata",
      "accessedAt": "2026-11-28",
      "quote": "\"license\":\"MIT OR Apache-2.0\""
    },
    {
      "url": "https://raw.githubusercontent.com/dylni/os_str_bytes/master/COPYRIGHT",
      "title": "os_str_bytes COPYRIGHT file",
      "accessedAt": "2026-11-28",
      "quote": "Licensed under the Apache License, Version 2.0 <LICENSE-APACHE> or the MIT license <LICENSE-MIT>, at your option."
    },
    {
      "url": "https://raw.githubusercontent.com/dylni/os_str_bytes/master/LICENSE-MIT",
      "title": "os_str_bytes LICENSE-MIT",
      "accessedAt": "2026-11-28",
      "quote": "MIT License\n\nCopyright (c) 2019 dylni (https://github.com/dylni)"
    },
    {
      "url": "https://github.com/dylni/os_str_bytes",
      "title": "GitHub: dylni/os_str_bytes",
      "accessedAt": "2026-11-28",
      "quote": "Apache-2.0, MIT licenses found"
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.070Z",
  "updatedAt": "2026-11-28T20:18:59.190Z",
  "runId": "rr_mx0t6gvj"
}
---

crates.io JSON license field, exact string: "MIT OR Apache-2.0" (identical on 7.2.1, 7.2.0, 7.1.1, 7.1.0, 7.0.0, 6.6.1 and older). Repo files on branch master (raw.githubusercontent, fetched 2026-11-28): LICENSE-MIT begins "MIT License / Copyright (c) 2019 dylni (https://github.com/dylni)"; LICENSE-APACHE is the standard Apache-2.0 text; COPYRIGHT: "Licensed under the Apache License, Version 2.0 <LICENSE-APACHE> or the MIT license <LICENSE-MIT>, at your option. All files in this project may not be copied, modified, or distributed except according to those terms." No other license files in the repo root listing.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened crates.io/api/v1/crates/os_str_bytes → "license":"MIT OR Apache-2.0" (max_version/newest/max_stable 7.2.1), and raw.githubusercontent.com/dylni/os_str_bytes/master/COPYRIGHT verbatim: 'Copyright (c) 2019 dylni (https://github.com/dylni) / Licensed under the Apache License, Version 2.0 <LICENSE-APACHE> or the MIT license <LICENSE-MIT>, at your option.' docs.rs 7.2.1 sidebar also renders 'MIT OR Apache-2.0'. Exact-string claim confirmed. LICENSE-MIT/LICENSE-APACHE file bodies and the GitHub licenses banner quoted in the note were not re-fetched (corroborating detail).
