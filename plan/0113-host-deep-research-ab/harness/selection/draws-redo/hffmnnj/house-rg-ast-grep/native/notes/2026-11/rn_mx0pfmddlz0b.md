---
{
  "id": "rn_mx0pfmddlz0b",
  "title": "Correction: the `sg` alias IS deprecated as of ast-grep 0.51.3 — the binary prints \"WARNING: `sg` is deprecated. Use `ast-grep` instead.\"",
  "kind": "finding",
  "summary": "Every invocation of the `sg` binary shipped in the official ast-grep 0.51.3 release prints a deprecation banner naming `ast-grep` as the replacement. This contradicts the docs-only workstream note (rn_mx0oldx041th), which found no deprecation statement on the pages it read.",
  "topics": [
    "dev-tools/ast-grep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://github.com/ast-grep/ast-grep/releases/download/0.51.3/app-x86_64-unknown-linux-gnu.zip",
      "title": "ast-grep 0.51.3 release binary (sg alias shim)",
      "publishedAt": "2026-11-16",
      "accessedAt": "2026-11-28"
    }
  ],
  "confidence": "checked",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T17:49:06.433Z",
  "updatedAt": "2026-11-28T18:07:37.092Z",
  "runId": "rr_mx0o5rdp"
}
---

## Kind / status
fact — direct observation of the shipped binary's stderr.

## Observed output
```
$ sg --version
========================================================================
WARNING: `sg` is deprecated. Use `ast-grep` instead.
========================================================================
ast-grep 0.51.3
```
The banner precedes every command, including `sg run` and `sg scan`. The release archive contains both binaries (`ast-grep`, 56 MB, and `sg`, 0.4 MB — a thin alias shim), consistent with the CLI crate manifest that declares `[[bin]] name = "sg" path = "src/bin/alias.rs"` (cited in rn_mx0oldx041th).

## Why this matters
The comparison question names the tool as "ast-grep (sg)". Using `sg` still works in 0.51.3 but is deprecated in favor of `ast-grep`; the config file is still named `sgconfig.yml`. Docs pages read by the identity workstream did not carry a deprecation notice, so a docs-only review would have missed it — a good example of absence-of-statement not establishing absence-of-behavior.

## Independence
This is a primary observation by the coordinator, so it is a different origin from the docs reading, but it is the same release artifact; it confirms behavior, not an upstream announcement.

Verifier(2026-11-28) could not run the binary (no shell available to the verifier), so the stderr capture stands as the coordinator's primary observation, un-independently-confirmed. But the shipped CODE corroborates it end-to-end: https://raw.githubusercontent.com/ast-grep/ast-grep/0.51.3/crates/cli/src/bin/alias.rs prints the identical banner (===... WARNING: `sg` is deprecated. Use `ast-grep` instead. ===) from print_deprecation_warning() before dispatching on every invocation, and on Unix execs the `ast-grep` binary as a child — matching the ~0.4 MB thin-shim size reported here. Confidence left at checked, not verified: I confirmed the string and its placement in source, not the process output.
