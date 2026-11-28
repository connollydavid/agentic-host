---
{
  "id": "rn_mx0u9mr9pd4g",
  "title": "The os_str_bytes canonical repository is github.com/dylni/os_str_bytes; dnstwntd/os-str-bytes is 404",
  "kind": "finding",
  "summary": "crates.io metadata, docs.rs, and the README all point to https://github.com/dylni/os_str_bytes (default branch master). github.com/dnstwntd/os-str-bytes returns HTTP 404 with no redirect (verified 2026-11-28), so sources citing that path should be corrected.",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/os_str_bytes",
      "title": "crates.io API: os_str_bytes metadata",
      "accessedAt": "2026-11-28",
      "quote": "\"repository\":\"https://github.com/dylni/os_str_bytes\""
    },
    {
      "url": "https://github.com/dnstwntd/os-str-bytes",
      "title": "GitHub (404)",
      "accessedAt": "2026-11-28",
      "quote": "StatusCode: non 2xx status code (404 GET https://github.com/dnstwntd/os-str-bytes)"
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.077Z",
  "updatedAt": "2026-11-28T20:25:06.657Z",
  "runId": "rr_mx0t6gvj"
}
---

crates.io JSON: "repository":"https://github.com/dylni/os_str_bytes" on all probed versions; owner GitHub user dylni (id 46035563; LICENSE-MIT copyright "(c) 2019 dylni"). Fetch of https://github.com/dnstwntd/os-str-bytes returned a 404 page.

Coordinator source check 2026-11-28: HEAD https://github.com/dnstwntd/os-str-bytes -> 404 observed 2026-11-28; crates.io repository field = https://github.com/dylni/os_str_bytes observed for os_str_bytes.
