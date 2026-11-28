---
{
  "id": "rn_mx0t6gvmm2ep",
  "title": "Plan: bstr vs os_str_bytes for non-UTF-8 path classification in a Rust CLI (rr_mx0t6gvj)",
  "kind": "plan",
  "summary": "Standard-tier comparison of the bstr and os_str_bytes crates for a Rust CLI that must classify file paths that are not valid UTF-8. Decisive facts: the byte-path type each crate exposes and the license each carries. Three researchers, then a verifier pass on the decisive claims.",
  "topics": [
    "rust/crates/bstr",
    "rust/crates/os-str-bytes",
    "rust/cli"
  ],
  "sources": [],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:33:57.874Z",
  "updatedAt": "2026-11-28T19:33:57.874Z",
  "runId": "rr_mx0t6gvj"
}
---

Question: For a Rust CLI that must classify file paths that are not valid UTF-8, compare the bstr and os_str_bytes crates and decide which the house should adopt. Name the byte-path type each exposes and the license each carries.

Assumptions: 'byte-path type' means the primary type(s) each crate exposes for byte-oriented path/string data; license = the license stated on crates.io/repo LICENSE files for the current version; 'the house' = a typical software org adopting a permissively-licensed dependency; audience = Rust engineers; date basis Nov 2026.

Tier: Standard (depth-first). Run id: rr_mx0t6gvj.

Workstream A (researcher, ~20 calls): bstr — byte string/path types (ByteString, BStr/Bytes, OsStrBytes/PathBytes traits), license, current version, maintenance status, API for treating paths as bytes.

Workstream B (researcher, ~20 calls): os_str_bytes — types (OsStrBytes, ByteString), license, current version, maintenance status, design goal (lossless byte access to OsStr/Path on all platforms), adoption (e.g. clap).

Workstream C (researcher, ~12 calls): decision context — how Rust CLIs handle non-UTF-8 paths (std OsStr/PathBytes situation), which crates consume bstr vs os_str_bytes, what 'classify paths' workloads need (globs, extension matching, path component splitting on bytes).

Source rules: prefer primary sources — docs.rs API docs, crates.io metadata, LICENSE files in the source repos (GitHub BurntSushi/bstr, GitHub dnstwntd/os-str-bytes). Record exact quotes, versions, access dates. No blog-farm sources for licenses.

Verification: one verifier pass reopening sources for the decisive claims: byte-path type names for each crate and the license of each crate.

Stop conditions: coverage of types, licenses, versions, maintenance, and a defensible recommendation; or budget binds.
