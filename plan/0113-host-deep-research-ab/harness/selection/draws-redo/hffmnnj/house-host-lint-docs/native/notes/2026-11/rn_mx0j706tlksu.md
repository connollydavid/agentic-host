---
{
  "id": "rn_mx0j706tlksu",
  "title": "host-lint --docs audits only authored markdown and is advisory warn-tier exit 3, over a corpus its caller names",
  "kind": "finding",
  "summary": "`--docs` never scans non-`.md` files, and prose tells stay advisory (warn, exit 3). Its corpus is whatever the caller names: the default Corpus::WorkingTree includes untracked-but-not-ignored markdown, while only Corpus::Record (a gate) is tracked-and-staged. It fails closed with no repo root or no git.",
  "topics": [
    "tooling/linting/host-lint"
  ],
  "sources": [
    {
      "url": "https://github.com/connollydavid/host-lint",
      "title": "connollydavid/host-lint (upstream of the local clone read at /opt/repo/agentic-mxl8628/tools/host-lint)",
      "publishedAt": "2026-06-22",
      "accessedAt": "2026-11-28",
      "quote": "src/lib.rs run_docs/Corpus/DocScan; v0.8.0 src/main.rs docs-lane comment; tests/property_tests.rs:529; test-integration.sh:291. Read against the local clone."
    }
  ],
  "confidence": "checked",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T14:54:26.741Z",
  "updatedAt": "2026-11-28T15:16:24.552Z",
  "runId": "rr_mx0j706h"
}
---

## Claim
Mechanics of the `--docs` lane as shipped.

## Evidence
v0.8.0 src/main.rs comment: "// `--docs` is the repo-wide prose lane - the counterpart to the naming `--all`. ... so `--docs` walks `.md` only and never runs the prose engine over `.rs`/`.toml`/`.sh` ... It reuses the `--all` `git ls-files` walk, so gitignored output, vendored deps, untracked worktrees, and submodules never appear; `.host-lintignore` filters the rest (e.g. the append-only `MEMORY.md`). Prose tells are advisory (warn, exit 3), as elsewhere; the `verify` gate's recheck treats that non-zero as a regression."

Later revision, src/lib.rs `run_docs`: fails closed with "--docs needs a repository root (none resolved)"; requires git on PATH ("--docs needs git on PATH"); returns a `DocScan` with `matches` and `unread`, where the doc comment states "Documents the walk listed and could not open. Never silently dropped: a caller that gates must refuse rather than report clean over them." A `Corpus` enum separates `WorkingTree` from `Record` ("The hook scans the working tree; the gate judges the record", agentic-host call/0048).

Downstream consumer: `host-template/.github/workflows/prose.yml` gates on `host-lifecycle prose .`, whose comment says that is "host-lint's `--docs` engine run in-process".

## Note
Usage line at v0.8.0: `Usage: host-lint [--stdin] [--prose] [--docs] [--json] [--all] [--log] [files...]`.

## Verifier audit (2026-11-28, run rr_mx0j706h)
Reopened HEAD (v0.17.0) source; most of the note is directly entailed by `src/lib.rs`: `.md`-only filter at 1507 (`if !rel.to_ascii_lowercase().ends_with(".md") { continue; }`), `.host-lintignore` at 1510, symlink skip at 1514, `git ls-files -z` walk at 1497, fail-closed `"--docs needs a repository root (none resolved)"` at 1494 ('A clean return here would be a fail-open docs audit over nothing'), `"--docs needs git on PATH: {e}"` at 1547 and `"--docs needs a git repository (git … failed …)"` at 1550, `DocScan { matches, unread }` at 1467-1474 ('Never silently dropped: a caller that gates must refuse rather than report clean over them'), `Corpus::WorkingTree | Record` at 1459-1465 ('The hook scans the working tree; the gate judges the record' 1453-1454). Advisory warn-tier exit 3 is corroborated three ways: lib.rs:1480 'Prose tells are advisory (warn, exit 3), as elsewhere', `tests/property_tests.rs:529` `assert_eq!(verdict_code(&[m(Severity::Warn)]), 3, "warn-only is advisory")`, and `test-integration.sh:291` `[ "$rc" -eq 3 ] && ok "--docs warns (exit 3) on tropes"` (plus 290-293: flags authored markdown, must not prose-scan `.rs`, honors `.host-lintignore`). Downstream: `host-template/CLAUDE.md:304` and `CLAUDE.md:304` — 'host-lifecycle prose, host-lint's `--docs` engine run in-process'; `host-template/UPGRADING.md:216` same framing.

Correction/qualification (title and summary overstate scope at HEAD): `--docs` does not walk *tracked* markdown only. At HEAD the default corpus is `WorkingTree` = tracked + staged **plus untracked-but-not-ignored** (`src/lib.rs:1498-1505`, `git ls-files --others --exclude-standard -z`), and `tests/property_tests.rs:1387` reads 'host-lint#17: `--docs` walks the authored working tree (tracked + staged + untracked …)'. Only `Corpus::Record` (the gate) is tracked+staged. So 'walks tracked `.md` only' describes the earlier shipped behaviour the v0.8.0 comment asserts; the current engine's contract is 'the authored markdown corpus the caller names' (1477-1479). Keep '`.md` only, never code' — that part is exact (1451-1452, 1507). The v0.8.0-era main.rs quote and the v0.8.0 usage line are unverifiable to me (history is in one compressed pack; no git plumbing available), which is why this note is checked rather than verified.

## Verification correction (scope error in the original note)
The original summary said "walks only **tracked** markdown". That holds for the `--all` walk and for `Corpus::Record`, but **not** for the default at HEAD. Verifier read src/lib.rs:1498-1505: the working-tree corpus adds `git ls-files --others --exclude-standard -z`, and tests/property_tests.rs:1387 states "`--docs` walks the authored working tree (tracked + staged + untracked ...)". Correct statement: **`--docs` audits only authored `.md` documents, over the corpus its caller names — working-tree by default (untracked-but-not-ignored included, host-lint#17), tracked-and-staged `Record` for a gate — and never non-`.md` files.**

The rest was entailed at HEAD: `.md` filter lib.rs:1507; `.host-lintignore` :1510; symlink skip :1514; `git ls-files -z` :1497; fail-closed :1492-1494 ("A clean return here would be a fail-open docs audit over nothing"); "--docs needs git on PATH" :1547; `DocScan.unread` :1471-1473 ("Never silently dropped"); exit 3 confirmed three ways (lib.rs:1480, property_tests.rs:529 `verdict_code([Warn]) == 3`, test-integration.sh:291 `[ "$rc" -eq 3 ]`).

Held at `checked`, not `verified`: the v0.8.0-era `src/main.rs` quotes in this note describe the introducing release and were not independently re-derived by the verifier (pack opaque to its toolset). The `Corpus`/`DocScan` shape is a later refactor anyway.
