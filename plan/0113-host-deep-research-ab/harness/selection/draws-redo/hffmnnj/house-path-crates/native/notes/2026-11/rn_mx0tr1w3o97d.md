---
{
  "id": "rn_mx0tr1w3o97d",
  "title": "Current clap v4 no longer lists os_str_bytes in its dependency tree (crates.io, 2026-11-28)",
  "kind": "finding",
  "summary": "On 2026-11-28, crates.io shows clap 4.6.10 -> clap_builder 4.6.10 -> clap_lex ^1.0, and clap_lex 1.1.2 and 0.7.7 declare no runtime dependencies; neither clap nor clap_builder lists os_str_bytes for 4.5.61 or 4.6.10.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/clap_builder/4.5.61/dependencies",
      "title": "crates.io API - clap_builder 4.5.61 dependencies",
      "accessedAt": "2026-11-28",
      "quote": "clap_lex req=^1.0.0"
    },
    {
      "url": "https://docs.rs/os_str_bytes/latest/os_str_bytes/",
      "title": "os_str_bytes 7.2.1 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "Lossless functionality for platform-native strings"
    }
  ],
  "confidence": "unverified",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.227Z",
  "updatedAt": "2026-11-28T20:08:12.767Z",
  "runId": "rr_mx0t6gvj"
}
---

The assignment's premise ('clap v4 depends on os_str_bytes') is not true of the current published clap as of 2026-11-28: /api/v1/crates/clap/4.5.61/dependencies = clap_builder ==4.5.61 (+optional clap_derive); clap_builder 4.5.61 deps = anstyle, clap_lex ^1.0.0 (+optionals anstream, backtrace, strsim, terminal_size, unicase, unicode-width); clap 4.6.10 identical shape; clap_lex 0.7.7 and 1.1.2 dependency lists contain only dev-dependency automod (0.6.0 result in save output below). Historical dependency (older clap_lex 0.5/0.6 line, widely used by clap 4.0-4.5 through 2024) could not be re-confirmed in these calls beyond 0.6.0's record. os_str_bytes remains maintained (7.2.1 released 2026-11-22) with 10 top reverse-dependency records on crates.io sorted by downloads — largest is an optional dep with req '>=5, <7' at 77,019,861 downloads — but the reverse_dependencies endpoint returned records without resolvable dependent-crate names, so notable-user claims beyond that are unverified. Net implication for the house: 'clap drags os_str_bytes into every CLI' is outdated rationale on current versions; the choice should weigh bstr's byte-glob/grep ecosystem (globset, ripgrep) vs os_str_bytes' OsStr-losslessness niche.

Correction (same run, same API call): /api/v1/crates/clap_lex/0.6.0/dependencies and /0.5.0/dependencies also returned empty dependency lists, so the historical clap_lex->os_str_bytes link was NOT confirmable via crates.io API in this run. The endpoint demonstrably works (it returned full lists for clap and clap_builder, and a dev-dependency for clap_lex 1.1.2). Treat 'older clap_lex depended on os_str_bytes' as unverified recollection, not evidence from this run.

Coordinator reconciliation (2026-11-28): the researcher handoff's 'os_str_bytes 7.2.1, 2026-11-22' misread the docs.rs build date; crates.io records 7.2.1 published 2026-07-16 [rn_mx0u9mqwsp84]. Also, the clap-history gap is resolved by [rn_mx0u9mr7kh5n]: os_str_bytes was a clap 3-era / clap_lex 0.2-0.3 dependency, removed in clap 4.1.14 (2023-03-28) per clap's CHANGELOG.
