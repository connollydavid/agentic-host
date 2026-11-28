---
{
  "id": "rn_mx0oldx041th",
  "title": "ast-grep latest release 0.51.3 (2026-11-16); CLI ships binaries `ast-grep` (default) and `sg` (alias), no deprecation statement found",
  "kind": "finding",
  "summary": "The current release is 0.51.3, published 2026-11-16T04:06:59Z (GitHub releases API; matches the main-branch workspace version 0.51.3). The CLI crate builds two binaries: `ast-grep` (default-run, src/main.rs) and `sg` (src/bin/alias.rs) — `sg` is a documented alias, and the README is titled \"ast-grep(sg)\". Among the primary pages read (README, CLI reference, scan reference, FAQ, releases page) no deprecation or removal notice for the `sg` alias was found; docs use `ast-grep` as the command name while the config file remains sgconfig.yml.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://api.github.com/repos/ast-grep/ast-grep/releases/latest",
      "title": "GitHub releases API: ast-grep latest release",
      "accessedAt": "2026-11-28",
      "quote": "\"tag_name\": \"0.51.3\", ... \"published_at\": \"2026-11-16T04:06:59Z\""
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/Cargo.toml",
      "title": "ast-grep CLI crate manifest",
      "accessedAt": "2026-11-28",
      "quote": "[[bin]] name = \"sg\" path = \"src/bin/alias.rs\""
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/README.md",
      "title": "ast-grep README",
      "accessedAt": "2026-11-28",
      "quote": "ast-grep(sg) is a CLI tool for code structural search, lint, and rewriting."
    }
  ],
  "confidence": "verified",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T17:25:35.796Z",
  "updatedAt": "2026-11-28T18:07:37.089Z",
  "runId": "rr_mx0o5rdp"
}
---

Evidence (accessed 2026-11-28):
- https://api.github.com/repos/ast-grep/ast-grep/releases/latest → "tag_name": "0.51.3", "name": "0.51.3", "published_at": "2026-11-16T04:06:59Z", html_url .../releases/tag/0.51.3. Release notes mention npm @ast-grep/cli, @ast-grep/napi, and pyo3 Python wheels of the same version line.
- Root Cargo.toml [workspace.package] version = "0.51.3" (main branch HEAD).
- crates/cli/Cargo.toml: `default-run = "ast-grep"`; `[[bin]] name = "ast-grep" path = "src/main.rs"`; `[[bin]] name = "sg" path = "src/bin/alias.rs"` — the alias is a separate thin binary.
- README heading: "## ast-grep(sg)" and "ast-grep(sg) is a CLI tool for code structural search, lint, and rewriting."
- Gap: no explicit 'sg is deprecated' text was found on the pages read; do not claim deprecation. (The live docs site intermittently blocked fetches mid-session, so a deprecation note on some other docs page cannot be fully ruled out.) Scan docs' --inspect output format even uses the `sg:` prefix, e.g. "sg: <GRANULARITY>|<ENTITY_TYPE>|...".

## Coordinator correction 2026-11-28 (direct primary observation)
The gap item "no documented deprecation of the `sg` alias was found — do not report sg as deprecated" is WRONG in substance. The `sg` binary shipped in the official 0.51.3 release prints, on every invocation: "WARNING: `sg` is deprecated. Use `ast-grep` instead." See rn_mx0pfmddlz0b. The deprecation is implemented in the binary (src/bin/alias.rs) rather than stated on the docs pages this workstream read, so absence from those pages did not establish absence from the project. Version number, release date and dual-binary facts stand and were independently corroborated: the coordinator's own fetch of https://api.github.com/repos/ast-grep/ast-grep/releases/latest also returned tag_name 0.51.3 published 2026-11-16, and the release archive contains both `ast-grep` and `sg`.

Verifier(2026-11-28) reopened releases API: tag_name 0.51.3, published_at 2026-11-16T04:06:59Z, draft false, 8 zip assets incl. app-x86_64-unknown-linux-gnu.zip; crates/cli/Cargo.toml declares BOTH [[bin]] name = "ast-grep" (src/main.rs) and [[bin]] name = "sg" (src/bin/alias.rs) with default-run = "ast-grep"; 0.51.3 TAG Cargo.toml version = "0.51.3". The coordinator correction is CORRECT and now has source-level support: crates/cli/src/bin/alias.rs at TAG 0.51.3 (not just main) defines print_deprecation_warning() with eprintln!("...WARNING: `sg` is deprecated. Use `ast-grep` instead....") and calls it first in main() on both cfg(windows) and cfg(not(windows)) paths. The original gap line ("do not report sg as deprecated") is superseded by the appended correction and must not be relied on.
