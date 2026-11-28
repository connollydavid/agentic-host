---
{
  "id": "rn_mx0j706uio5w",
  "title": "host-lint git repository (local checkout) - README.md, VOCABULARY.md, src/, tests/",
  "kind": "source",
  "summary": "Local git submodule at /opt/repo/agentic-mxl8628/tools/host-lint, Cargo package host-lint v0.17.0, tags v0.1.0 through v0.17.0; read via git log/git show and direct file reads on 2026-11-28.",
  "topics": [
    "tooling/linting/host-lint"
  ],
  "sources": [
    {
      "url": "https://github.com/connollydavid/host-lint",
      "title": "connollydavid/host-lint (upstream of the local clone read at /opt/repo/agentic-mxl8628/tools/host-lint)",
      "publishedAt": "2026-06-22",
      "accessedAt": "2026-11-28",
      "quote": "Local submodule checkout of https://github.com/connollydavid/host-lint.git (origin remote verified via `git remote -v`); tags v0.1.0..v0.17.0 present."
    }
  ],
  "confidence": "checked",
  "volatility": "slow",
  "links": [
    "rn_mx0j706q0ofo",
    "rn_mx0j706ruw3v",
    "rn_mx0j706tlksu"
  ],
  "createdAt": "2026-11-28T14:54:26.742Z",
  "updatedAt": "2026-11-28T15:16:24.555Z",
  "runId": "rr_mx0j706h"
}
---

## What was read
Path: `/opt/repo/agentic-mxl8628/tools/host-lint` (git submodule of `/opt/repo/agentic-mxl8628`; `.git` gitfile points at `/opt/repo/agentic-mxl8628/.git/modules/tools/host-lint`).

- `Cargo.toml` - `version = "0.17.0"`
- `git tag` - v0.1.0 .. v0.17.0 plus vendor-v1..v8; `for-each-ref --sort=creatordate` gave tag dates (v0.7.0 2026-06-20, v0.8.0 2026-06-22, v0.17.0 latest)
- `README.md` - lines 5, 32, 44, 106-132 (LEXICON), 153, 212
- `VOCABULARY.md` (33,958 bytes) - headings; §1-§5 naming, §6 prose tells, §Sources
- `src/lib.rs` - `run_docs`, `Corpus`, `DocScan` (lines 1449-1550)
- `src/main.rs` - flag parsing (`"--docs" => docs_flag = true`), usage line
- `tests/property_tests.rs:546-568` - "VOCABULARY.md is the rule source" parity test
- `git show v0.7.0:src/main.rs`, `v0.8.0:src/main.rs`, `v0.8.0:README.md`, `v0.8.0:VOCABULARY.md`
- `/opt/repo/agentic-mxl8628/host-template/.github/workflows/prose.yml`

## Access
Local filesystem and local git objects only. No network fetch was needed or used. Upstream URLs appear in the repository (e.g. github.com/connollydavid/host-lifecycle in prose.yml, tropes.fyi/tropes-md in VOCABULARY.md §Sources) and were not independently fetched.

## Verifier cross-check (2026-11-28)
Reopened independently with file reads only: repo layout and files as described; `packed-refs` confirms the full tag set the note lists (v0.1.0 … v0.17.0, with v0.1.0/v0.2.0/v0.5.0/v0.6.0/v0.7.0 lightweight and v0.8.0+ annotated/peeled, plus vendor-v1..v8 — vendor-v1 `1386e9ae…` = v0.8.1, vendor-v2 `5a9d2c56…` = v0.10.2, vendor-v3/v4 = ce683be9 (v0.10.4), vendor-v5 = cefc9376 (v0.11.0), vendor-v6 = 78bd526f (v0.12.0), vendor-v7 = 6105008a (v0.14.0)). Working tree confirmed at the prose-lane code the note cites: README.md:5,32,122; VOCABULARY.md §6 heading at 335 with Lexical 356 / Structural 391 / Composite density 407; src/lib.rs run_docs 1485-1536, Corpus 1459-1465, DocScan 1467-1474; src/main.rs:569 `"--docs" => docs_flag = true`, :684 usage line `Usage: host-lint [--stdin] [--prose] [--docs] [--json] [--all] [--log] [files...]`; tests/property_tests.rs:546-567. Limitation of my access: all history is in `objects/pack/pack-0e23a6e7…pack` (zlib) and the reflog holds only `clone: from https://github.com/connollydavid/host-lint.git` + one checkout, so tag dates, commit messages/dates and per-tag file contents in this source note could not be re-derived by me; everything version-historical in the sibling notes stays at the researcher's word. Cargo.toml:17 pins host-grammar by git rev `7f73dfa9c332d6d4f623dfe59caa7437491287a2`.

## Verifier cross-check
Confirmed accurate: the submodule layout and `.git` gitfile; the full tag set via `packed-refs` (v0.1.0..v0.17.0, plus `vendor-vN` aliases of v0.8.1/v0.10.2/v0.10.4/v0.11.0/v0.12.0/v0.14.0 — a detail this note missed); `src/main.rs:569` `"--docs" => docs_flag = true` and the usage line at :684. Flagged as coordinator-only, not reproducible with a read/grep-only toolset: tag dates and per-tag file contents, which live in a single zlib pack (`objects/pack/pack-0e23a6e72ce6c3c8bf70103075c9d426ff22fe9c.pack`) with a reflog containing only `clone:`/`checkout:` lines.
