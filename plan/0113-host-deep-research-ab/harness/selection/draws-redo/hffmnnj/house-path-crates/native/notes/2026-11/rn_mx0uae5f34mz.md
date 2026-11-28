---
{
  "id": "rn_mx0uae5f34mz",
  "title": "Source: clap repository manifests and CHANGELOG (os_str_bytes dependency check)",
  "kind": "source",
  "summary": "Read 2026-11-28: clap clap_builder/Cargo.toml at master (clap_builder 4.6.10) and tag v4.5.0, and clap CHANGELOG.md at master. Neither manifest lists os_str_bytes; the CHANGELOG records under 4.1.14 (2023-03-28) that the os_str_bytes dependency was removed. Combined with crates.io per-version dependency endpoints, clap's historical use traces to clap 3.0.0 and clap_lex 0.2.x/0.3.x (os_str_bytes ^6.0).",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/clap-rs/clap/master/clap_builder/Cargo.toml",
      "title": "clap_builder master Cargo.toml",
      "accessedAt": "2026-11-28",
      "quote": "clap_lex = { path = \"../clap_lex\", version = \"1.0.0\" }"
    },
    {
      "url": "https://raw.githubusercontent.com/clap-rs/clap/master/CHANGELOG.md",
      "title": "clap CHANGELOG",
      "accessedAt": "2026-11-28",
      "quote": "- `os_str_bytes` dependency was removed for faster builds and smaller binaries"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:05:00.579Z",
  "updatedAt": "2026-11-28T20:05:00.579Z",
  "runId": "rr_mx0t6gvj"
}
---

URLs: https://raw.githubusercontent.com/clap-rs/clap/master/clap_builder/Cargo.toml ; https://raw.githubusercontent.com/clap-rs/clap/v4.5.0/clap_builder/Cargo.toml ; https://raw.githubusercontent.com/clap-rs/clap/master/CHANGELOG.md (all HTTP 200); plus crates.io /api/v1/crates/clap*/.../dependencies probes. Failed lookups recorded: clap v3.2-era paths clap_builder/, clap/ subdirectory raw files 404 (layout differs); no claim rests on those. Primary source (upstream project files).
