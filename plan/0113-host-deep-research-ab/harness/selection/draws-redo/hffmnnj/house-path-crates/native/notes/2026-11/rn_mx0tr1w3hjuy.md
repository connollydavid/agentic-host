---
{
  "id": "rn_mx0tr1w3hjuy",
  "title": "ripgrep's crate stack is the strongest bstr workload-fit evidence: ripgrep depends on bstr directly",
  "kind": "finding",
  "summary": "crates.io metadata for the ripgrep crate 15.1.0 lists a normal dependency on bstr ^1.7.0, alongside grep/ignore; globset (a ripgrep-repo crate) depends on bstr ^1.6.2 — the leading Rust path/glob CLI stack is built on bstr's byte strings.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/ripgrep/15.1.0/dependencies",
      "title": "crates.io API - ripgrep 15.1.0 dependencies",
      "accessedAt": "2026-11-28",
      "quote": "bstr req=^1.7.0"
    },
    {
      "url": "https://docs.rs/globset/latest/globset/",
      "title": "globset 0.4.22 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "bstr ^1.6.2"
    }
  ],
  "confidence": "verified",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.227Z",
  "updatedAt": "2026-11-28T20:25:06.655Z",
  "runId": "rr_mx0t6gvj"
}
---

GET /api/v1/crates/ripgrep/15.1.0/dependencies returned: anyhow, bstr ^1.7.0, grep ^0.4.1, ignore ^0.4.24, lexopt, log, serde_json, termcolor, textwrap, tikv-jemallocator. docs.rs globset 0.4.22 sidebar: bstr ^1.6.2; globset's repository is BurntSushi/ripgrep/crates/globset. bstr's reverse-dependency list (crates.io, sort=downloads) shows dependents with 310M/305M/266M download records. (Dependent names from that endpoint could not be resolved; the ripgrep/globset facts stand on their own pages/records.) This supports 'bstr is the ecosystem default for byte-oriented path/text classification in Rust CLIs' while os_str_bytes' visible consumers are fewer and smaller.

Coordinator source check 2026-11-28: re-fetched https://crates.io/api/v1/crates/ripgrep/15.1.0/dependencies: dependency {crate_id:'bstr', req:'^1.7.0', kind:'normal', optional:false} observed verbatim. globset half also re-confirmed via docs.rs sidebar 'bstr ^1.6.2'.
