---
{
  "id": "rn_mx0tr1w2l28d",
  "title": "crates.io API dependency and reverse-dependency data (2026-11-28)",
  "kind": "source",
  "summary": "crates.io registry API queried 2026-11-28: clap 4.5.61/4.6.10 -> clap_builder -> clap_lex ^1.0 (clap_lex 0.6.0/0.7.7/1.1.2 dep lists); ripgrep 15.1.0 deps include bstr ^1.7.0; reverse_dependencies for os_str_bytes and bstr.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/clap/4.5.61/dependencies",
      "title": "crates.io API - clap 4.5.61 dependencies",
      "accessedAt": "2026-11-28",
      "quote": "clap_builder req==4.5.61"
    },
    {
      "url": "https://crates.io/api/v1/crates/ripgrep/15.1.0/dependencies",
      "title": "crates.io API - ripgrep 15.1.0 dependencies",
      "accessedAt": "2026-11-28",
      "quote": "bstr req=^1.7.0"
    }
  ],
  "confidence": "unverified",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T19:49:58.226Z",
  "runId": "rr_mx0t6gvj"
}
---

Endpoints: /api/v1/crates/clap (max_stable 4.6.10), /crates/clap/4.5.61/dependencies -> ['clap_builder req==4.5.61','clap_derive opt']; /crates/clap_builder/4.5.61/dependencies -> ['clap_lex req=^1.0.0', anstyle, optional anstream/backtrace/strsim/terminal_size/unicase/unicode-width] and 4.6.10 likewise; NO os_str_bytes on clap 4.5.61 or 4.6.10. /crates/clap_lex/1.1.2 and 0.7.7 dependencies: no normal runtime deps (only dev automod). os_str_bytes reverse_dependencies (sort=downloads) top records: req '>=5, <7' optional dl=77,019,861; '^7.0' dl=11.8M; '=6.5.1' dev dl=4.4M; '^2.3.2' dl=2.9M; '^7' opt dl=2.2M; plus ^6.5.1, ^7.0 opt, ^7.2.0, ^1.0 opt, ^7.2 opt records (dependent crate names not returned by that endpoint shape; could not be resolved). bstr reverse_dependencies top records include dl=1.585B (^1.3.0 dev), 310M (^1.6.2), 305M (^1.7.0), 266M (^1.5.0 opt), 259M (^1.9.0), 225M (^1.6.2), 205M (^1.0.1 opt), 102M (^1.0.1), 77M (^1.0.0-pre.2 opt), 75M (^1.12.0). /crates/ripgrep/15.1.0/dependencies -> includes 'bstr req=^1.7.0', grep, ignore, lexopt... /crates/clap_lex/0.6.0/dependencies -> see save result.
