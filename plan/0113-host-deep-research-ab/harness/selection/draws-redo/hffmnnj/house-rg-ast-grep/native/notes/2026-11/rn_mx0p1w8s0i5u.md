---
{
  "id": "rn_mx0p1w8s0i5u",
  "title": "ripgrep's license is dual Unlicense OR MIT: you may use it under the terms of either license",
  "kind": "finding",
  "summary": "ripgrep declares itself dual-licensed under the Unlicense and MIT. Cargo.toml spells it license = \"Unlicense OR MIT\"; COPYING and the FAQ state you may use the code under the terms of either license.",
  "topics": [
    "dev-tools/ripgrep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml",
      "title": "ripgrep Cargo.toml (master)",
      "accessedAt": "2026-11-28",
      "quote": "license = \"Unlicense OR MIT\""
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/COPYING",
      "title": "ripgrep COPYING (master)",
      "accessedAt": "2026-11-28",
      "quote": "This project is dual-licensed under the Unlicense and MIT licenses. You may use this code under the terms of either license."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/FAQ.md",
      "title": "ripgrep FAQ.md, section 'How is ripgrep licensed?'",
      "accessedAt": "2026-11-28",
      "quote": "ripgrep is dual licensed under the Unlicense and MIT licenses. Specifically, you may use ripgrep under the terms of either license."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/UNLICENSE",
      "title": "ripgrep UNLICENSE (master)",
      "accessedAt": "2026-11-28",
      "quote": "This is free and unencumbered software released into the public domain."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/LICENSE-MIT",
      "title": "ripgrep LICENSE-MIT (master)",
      "accessedAt": "2026-11-28",
      "quote": "The MIT License (MIT)  Copyright (c) 2015 Andrew Gallant"
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T17:38:26.044Z",
  "updatedAt": "2026-11-28T18:07:37.076Z",
  "runId": "rr_mx0o5rdp"
}
---

## Exact strings (read 2026-11-28, master branch)

Cargo.toml: license = "Unlicense OR MIT" — the machine-readable SPDX expression naming both licenses and the either/or option.

COPYING (https://raw.githubusercontent.com/BurntSushi/ripgrep/master/COPYING), entire file:
"This project is dual-licensed under the Unlicense and MIT licenses.

You may use this code under the terms of either license."

README.md, just below the badges: "Dual-licensed under MIT or the [UNLICENSE](https://unlicense.org)."

FAQ.md, section "How is ripgrep licensed?": "ripgrep is dual licensed under the Unlicense and MIT licenses. Specifically, you may use ripgrep under the terms of either license." The same section gives the author's rationale (promoting the Unlicense's goal of disclaiming copyright; MIT offered as well because the Unlicense "is not a proven or well known license") and adds: "ripgrep and all its dependencies are compatible with this licensing choice. In particular, ripgrep's dependencies (direct and transitive) will always be limited to permissive licenses. That is, ripgrep will never depend on code that is not permissively licensed. This means rejecting any dependency that uses a copyleft license such as the GPL, LGPL, MPL or any of the Creative Commons ShareAlike licenses."

UNLICENSE (repo root): "This is free and unencumbered software released into the public domain." ... "For more information, please refer to <http://unlicense.org/>"

LICENSE-MIT: "The MIT License (MIT)" / "Copyright (c) 2015 Andrew Gallant" followed by the standard MIT permission grant and AS-IS warranty disclaimer.

## On the "at your option" wording
ripgrep does not use the phrase "at your option" (that phrasing belongs to GPL-style dual-license notices). Its equivalent declarations are the SPDX "OR" in Cargo.toml and the plain-English "You may use this code under the terms of either license" (COPYING) / "you may use ripgrep under the terms of either license" (FAQ).

## Locator / notes
All quotes verbatim from raw.githubusercontent.com/BurntSushi/ripgrep/master. Filename caveat: there is no LICENSE-UNLICENSE at the repo root (that URL 404s); the public-domain dedication file is named UNLICENSE, and Cargo.toml's deb packaging ships COPYING, LICENSE-MIT and UNLICENSE together.

Verifier(2026-11-28) reopened all six files. COPYING (126 bytes, entire file) = "This project is dual-licensed under the Unlicense and MIT licenses.\n\nYou may use this code under the terms of either license."; Cargo.toml license = "Unlicense OR MIT" (exact SPDX, read directly); README badge line "Dual-licensed under MIT or the [UNLICENSE](https://unlicense.org)."; FAQ #license "dual licensed under the Unlicense and MIT licenses. Specifically, you may use ripgrep under the terms of either license"; UNLICENSE and LICENSE-MIT (Copyright (c) 2015 Andrew Gallant) as quoted. Negative claim CONFIRMED: the string "at your option" occurs 0 times in COPYING, UNLICENSE, LICENSE-MIT, README.md, FAQ.md and Cargo.toml.
