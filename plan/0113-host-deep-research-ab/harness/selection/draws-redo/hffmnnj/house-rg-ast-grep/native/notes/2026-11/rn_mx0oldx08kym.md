---
{
  "id": "rn_mx0oldx08kym",
  "title": "ast-grep is licensed MIT (Cargo.toml license = \"MIT\"; LICENSE: MIT License, Copyright (c) 2022 Herrington Darkholme)",
  "kind": "finding",
  "summary": "ast-grep's license is MIT. The workspace Cargo.toml declares `license = \"MIT\"` (the exact SPDX string), inherited by all crates via `license.workspace = true`. The LICENSE file begins \"MIT License\" followed by the copyright line \"Copyright (c) 2022 Herrington Darkholme\".",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/LICENSE",
      "title": "ast-grep LICENSE file",
      "accessedAt": "2026-11-28",
      "quote": "MIT License\n\nCopyright (c) 2022 Herrington Darkholme"
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/Cargo.toml",
      "title": "ast-grep workspace Cargo.toml",
      "accessedAt": "2026-11-28",
      "quote": "license = \"MIT\""
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T17:25:35.796Z",
  "updatedAt": "2026-11-28T18:07:37.085Z",
  "runId": "rr_mx0o5rdp"
}
---

Quoted exactly, accessed 2026-11-28:
- https://raw.githubusercontent.com/ast-grep/ast-grep/main/LICENSE: "MIT License\n\nCopyright (c) 2022 Herrington Darkholme\n\nPermission is hereby granted, free of charge, ..."
- Root Cargo.toml [workspace.package]: `license = "MIT"`. crates/core/Cargo.toml and crates/cli/Cargo.toml both use `license.workspace = true`.
Author/copyright holder: Herrington Darkholme (workspace authors field: "Herrington Darkholme <2883231+HerringtonDarkholme@users.noreply.github.com>").

Verifier(2026-11-28) reopened LICENSE: "MIT License\n\nCopyright (c) 2022 Herrington Darkholme\n\nPermission is hereby granted..."; main Cargo.toml [workspace.package] license = "MIT"; and the 0.51.3 TAG Cargo.toml also says license = "MIT" (so it is not a main-only declaration). crates/cli/Cargo.toml inherits license.workspace = true.
