---
{
  "id": "rn_mx0oldx02m7y",
  "title": "ast-grep CLI is implemented in Rust; JS/Py/WASM are bindings around it",
  "kind": "finding",
  "summary": "ast-grep's CLI and core are written in Rust: the workspace root Cargo.toml sets edition = \"2024\" and rust-version = \"1.90.0\", and crates/cli (package name \"ast-grep\") defines the binaries. The npm package @ast-grep/cli and the JS (NAPI), Python, and WebAssembly APIs are distribution channels/bindings around the Rust core (ast-grep-core), not the implementation language of the CLI.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/Cargo.toml",
      "title": "ast-grep workspace Cargo.toml",
      "accessedAt": "2026-11-28",
      "quote": "edition = \"2024\" ... rust-version = \"1.90.0\" ... tree-sitter = { version = \"0.27.0\" }"
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/Cargo.toml",
      "title": "ast-grep CLI crate manifest",
      "accessedAt": "2026-11-28",
      "quote": "[[bin]] name = \"ast-grep\" path = \"src/main.rs\""
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/README.md",
      "title": "ast-grep README",
      "accessedAt": "2026-11-28",
      "quote": "Written in compiled language, with tree-sitter based parsing and utilizing multiple cores."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T17:25:35.796Z",
  "updatedAt": "2026-11-28T18:07:37.084Z",
  "runId": "rr_mx0o5rdp"
}
---

Evidence (all accessed 2026-11-28):
- crates/core/Cargo.toml: `name = "ast-grep-core"`, depends on `tree-sitter = { workspace = true, optional = true }` (Rust crate).
- Root Cargo.toml [workspace.package]: `edition = "2024"`, `rust-version = "1.90.0"`, workspace dep `tree-sitter = { version = "0.27.0" }`.
- crates/cli/Cargo.toml: `name = "ast-grep"`, `[[bin]] name = "ast-grep" path = "src/main.rs"` — a Rust binary crate; build-from-source instructions are `cargo install --path ./crates/cli --locked`.
- README: "Written in compiled language, with tree-sitter based parsing and utilizing multiple cores." and install via `npm install --global @ast-grep/cli` ("Installing from npm requires Node.js 20 or later") — npm ships the Rust binary.
- Docs sidebar lists separate JavaScript API, Python API, and WebAssembly API guide pages; release notes mention `@ast-grep/napi` and pyo3 wheels as bindings.

Verifier(2026-11-28) reopened main manifests: root Cargo.toml [workspace.package] version = "0.51.3", edition = "2024", rust-version = "1.90.0", tree-sitter = { version = "0.27.0" }; crates/cli/Cargo.toml name = "ast-grep", default-run = "ast-grep", [[bin]] name = "ast-grep" path = "src/main.rs", keywords ["ast","pattern","codemod","search","rewrite"], deps are Rust crates (ast-grep-core etc.) + tree-sitter.workspace. The JS/Py/WASM-bindings part of the summary I did not re-open; it is ancillary to the language question.
