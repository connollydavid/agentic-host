---
{
  "id": "rn_mx0u9mr7kh5n",
  "title": "Current clap does not depend on os_str_bytes; clap 3.0.x and clap_lex 0.2/0.3.x did; clap noted removal in 4.1.14",
  "kind": "finding",
  "summary": "clap's clap_builder/Cargo.toml at master (4.6.10) and tag v4.5.0 contains no os_str_bytes, and crates.io manifests for clap 3.1.18/3.2.x/4.1.8/4.2.0/4.3.0 show none. But clap 3.0.0 depends on os_str_bytes ^6.0, as do clap_lex 0.2.4/0.3.0, and clap's CHANGELOG under 4.1.14 (2023-03-28) notes the dependency's removal. \"clap depends on os_str_bytes\" is a historical fact, not a current one.",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/clap-rs/clap/master/clap_builder/Cargo.toml",
      "title": "clap_builder 4.6.10 Cargo.toml (master, 2026-11-28)",
      "accessedAt": "2026-11-28",
      "quote": "[dependencies]\nclap_lex = { path = \"../clap_lex\", version = \"1.0.0\" }\nunicase = { version = \"2.10.0\", optional = true }"
    },
    {
      "url": "https://raw.githubusercontent.com/clap-rs/clap/v4.5.0/clap_builder/Cargo.toml",
      "title": "clap_builder 4.5.0 Cargo.toml (tag v4.5.0)",
      "accessedAt": "2026-11-28",
      "quote": "clap_lex = { path = \"../clap_lex\", version = \"0.7.0\" } … unicode-width = { version = \"0.1.9\", optional = true }"
    },
    {
      "url": "https://raw.githubusercontent.com/clap-rs/clap/master/CHANGELOG.md",
      "title": "clap CHANGELOG (master)",
      "accessedAt": "2026-11-28",
      "quote": "## [4.1.14] - 2023-03-28 … - `os_str_bytes` dependency was removed for faster builds and smaller binaries"
    },
    {
      "url": "https://crates.io/api/v1/crates/clap/3.0.0/dependencies",
      "title": "crates.io API: clap 3.0.0 dependencies",
      "accessedAt": "2026-11-28",
      "quote": "{\"crate\":\"os_str_bytes\",\"req\":\"^6.0\",\"optional\":false,\"kind\":\"normal\"}"
    },
    {
      "url": "https://crates.io/api/v1/crates/clap_lex/0.2.4/dependencies",
      "title": "crates.io API: clap_lex 0.2.4 dependencies",
      "accessedAt": "2026-11-28",
      "quote": "{\"crate\":\"os_str_bytes\",\"req\":\"^6.0\",\"optional\":false,\"kind\":\"normal\"}"
    }
  ],
  "confidence": "verified",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.075Z",
  "updatedAt": "2026-11-28T20:18:59.194Z",
  "runId": "rr_mx0t6gvj"
}
---

clap master clap_builder/Cargo.toml dependencies: clap_lex, unicase, strsim, anstream, anstyle, terminal_size, backtrace, unicode-width — no os_str_bytes. Same at v4.5.0 (clap_lex 0.7). crates.io /dependencies probes 2026-11-28: clap/3.0.0 → os_str_bytes ^6.0 (normal, not optional); clap_lex/0.2.4 and 0.3.0 → os_str_bytes ^6.0; clap/3.1.18, 3.2.0, 3.2.25, 4.1.8, 4.2.0, 4.3.0 and clap_builder/4.1.14, 4.5.0 → none. clap CHANGELOG (master), under "## [4.1.14] - 2023-03-28": "- `os_str_bytes` dependency was removed for faster builds and smaller binaries". Exact span of versions carrying it not fully pinned (clap_builder 4.0.x probes 404; clap_builder did not exist pre-4.1); bracketed by presence in clap 3.0.0/clap_lex 0.2–0.3, absence by 3.1.18, and the 4.1.14 removal note. os_str_bytes 6.x download counts corroborate the historical transitive footprint. clap is absent from the current top reverse-deps list.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened raw master CHANGELOG.md — under '## [4.1.14] - 2023-03-28' → '### Performance' → verbatim '- `os_str_bytes` dependency was removed for faster builds and smaller binaries'. Reopened crates.io/api/v1/crates/clap/3.0.0/dependencies → {"crate_id":"os_str_bytes","req":"^6.0","optional":false,"kind":"normal"}. Reopened master clap_builder/Cargo.toml (version = "4.6.10"): 'os_str_bytes' absent from the manifest. Both assigned facts confirmed verbatim; the note's other version probes (clap_lex 0.2.4/0.3.0, clap 3.1.18/3.2.x/4.x, v4.5.0 tag) were not re-run this pass but do not conflict with what was read.
