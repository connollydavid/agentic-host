---
{
  "id": "rn_mx0p1w8qmjwo",
  "title": "ripgrep is implemented in Rust (verified from its own repo manifest and README)",
  "kind": "finding",
  "summary": "ripgrep is written in Rust. Its README says so in the Building section, and its Cargo.toml declares a Rust package (edition 2024, rust-version 1.96) whose rg binary is built from crates/core/main.rs.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/README.md",
      "title": "ripgrep README.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "ripgrep is written in Rust, so you'll need to grab a Rust installation in order to compile it. ripgrep compiles with Rust 1.96.0 (stable) or newer."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml",
      "title": "ripgrep Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "[package] name = \"ripgrep\", version = \"16.0.0\", license = \"Unlicense OR MIT\", [workspace.package] edition = \"2024\", rust-version = \"1.96\", [[bin]] path = \"crates/core/main.rs\", name = \"rg\""
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:38:26.042Z",
  "updatedAt": "2026-11-28T18:07:37.074Z",
  "runId": "rr_mx0o5rdp"
}
---

## Evidence (read 2026-11-28 from the master branch)

README.md, section "Building": "ripgrep is written in Rust, so you'll need to grab a Rust installation in order to compile it. ripgrep compiles with Rust 1.96.0 (stable) or newer. In general, ripgrep tracks the latest stable release of the Rust compiler."

README.md, Installation section: "Note that the minimum supported version of Rust for ripgrep is 1.96.0, although ripgrep may work with older versions."

Cargo.toml: name = "ripgrep", version = "16.0.0", authors = ["Andrew Gallant <jamslam@gmail.com>"], edition.workspace = true and rust-version.workspace = true, with [workspace.package] edition = "2024" and rust-version = "1.96". The binary target is declared as [[bin]] path = "crates/core/main.rs", name = "rg". Workspace members are Rust crates: crates/globset, crates/grep, crates/cli, crates/matcher, crates/pcre2, crates/printer, crates/regex, crates/searcher, crates/ignore.

## Locators
- https://raw.githubusercontent.com/BurntSushi/ripgrep/master/README.md (section "Building")
- https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml

## Limits / gaps
- Both quotes come from the project's own files; no third-party summary used.
- The C dependency caveat: PCRE2 itself is a C library, and the README notes that with the pcre2 cargo feature ripgrep "will build PCRE2 from source using your system's C compiler and then statically link it". ripgrep's own implementation is Rust.

Verifier(2026-11-28) reopened master README.md — "ripgrep is written in Rust, so you'll need to grab a Rust installation... ripgrep compiles with Rust 1.96.0 (stable) or newer" (Building) and "minimum supported version of Rust for ripgrep is **1.96.0**"; master Cargo.toml has [[bin]] path = "crates/core/main.rs" / name = "rg", [workspace.package] edition = "2024", rust-version = "1.96", and 9 Rust crate members. Full entailment.
