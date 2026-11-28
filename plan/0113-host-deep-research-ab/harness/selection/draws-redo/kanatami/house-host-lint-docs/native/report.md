# Deep Research Report — host-lint's `--docs` repo-wide prose lane

**Question:** Which host-lint release introduced the `--docs` repo-wide prose lane, and which rule
source does that lane consult? Name the version and the rule source.

**Short answer:** The **docs lane** was introduced in **host-lint v0.8.0 (0.8.0)**, released
2026-06-21T23:45:23Z (tag commit `e652ffc`). The lane's rule source is **`VOCABULARY.md`**, the
rule specification file at the root of `connollydavid/host-lint` — specifically its §6,
"Prose agentic tells (advisory): a token-free trope adaptation", whose rules are implemented by
the engine in the sibling `host-grammar` crate that host-lint calls.

- **Version:** `v0.8.0` ("host-lint 0.8.0")
- **Rule source:** `VOCABULARY.md` (§6 for the prose lane)

Research conducted 2026-11-28 under the web-search-deep protocol: Phase 1 planning; Phase 2 five
parallel search workers; Phase 3 intermediate synthesis; Phase 4 feedback loops (loops 2–5 were
direct primary-source verification cycles: GitHub REST APIs, tag-to-tag source diffs, registry
probes, decision-record fetches); Phase 5 final synthesis. Raw excerpts preserved in
`research/01-plan.md` and `research/02-corpus-key-evidence.md`.

---

## 1. Executive Summary (TL;DR)

The tool in question is `host-lint` by David Connolly (GitHub `connollydavid/host-lint`), a Rust
CLI "anti-slop linter" that detects LLM-plan phrasing tells in commits, headers, comments, and
prose. Its `--docs` flag — a repo-wide prose lane that walks authored markdown across the whole
repository — shipped in release **v0.8.0** on 21 June 2026; the release commit is literally headed
"host-lint 0.8.0: --docs repo-wide prose lane". The lane consults the repository's own rule
document **VOCABULARY.md**, whose §6 defines the prose agentic tells (a token-free adaptation of
the tropes.fyi catalog, executed via the `host-grammar` engine). First-appearance is verified both
by diff (v0.7.0 sources contain no `--docs`/`run_docs`; v0.8.0 adds `run_docs()`) and by the
project's decision record plan/0030 ("D1: `--docs` … *(host-lint, shipped v0.8.0)*").

## 2. Background / Context

`host-lint` is a small, single-maintainer project (1 star; Unlicense; created 2026-06-06) inside
the `host-*` "agentic-host" family maintained by the same author (`agentic-host`, `host-grammar`,
`host-lifecycle`, `host-template`). It is **not published on any package registry** — no npm, PyPI,
crates.io, Homebrew, or Go-module package named `host-lint`/`hostlint` exists (all registry APIs
returned 404/zero results on 2026-11-28). Distribution is GitHub Releases (source + prebuilt
binaries for linux/darwin/windows × amd64/arm64) plus an agent skill (`SKILL.md`). The repository
has no CHANGELOG.md: the changelog of record is each release's tag commit message, mirrored in
auto-generated GitHub Release notes ("Full Changelog: compare/vX...vY").

The linter runs two lanes: a **naming lane** (phase-synonym tells like `## Phase 1: Setup`, kept in
`src/lib.rs`) and a **prose lane** (stylistic agentic tells — negative parallelism, tricolon,
anaphora, em-dash overuse, etc. — aggregated into a per-document density score; always advisory,
warn/Note tier, exit 3). Prose checking of a single file or stdin predates `--docs` (`--prose`,
plan/0007/0008/0010); what v0.8.0 added was the repo-wide walking mode, `--docs`, plus output
localization (`line:col`), fix hints, and a non-gating `Note` tier (decision records plan/0030 and
plan/0031).

## 3. Key Findings (with evidence mapping)

| # | Claim | Confidence | Evidence (all fetched 2026-11-28) |
|---|-------|------------|-----------------------------------|
| F1 | `--docs` (repo-wide prose/docs lane) was introduced in **host-lint v0.8.0** | Very high | (a) v0.8.0 tag-commit message: "host-lint 0.8.0: --docs repo-wide prose lane…" — GitHub compare API `v0.7.0...v0.8.0`, commit `e652ffc`; (b) decision record plan/0030 §D1 heading: "`--docs`, a repo-wide prose mode over authored docs *(host-lint, shipped v0.8.0)*"; (c) diff in the release range adds `run_docs()` for `--docs` (+87 lines to src/main.rs) and `[--docs]` to usage |
| F2 | v0.8.0 published 2026-06-21T23:45:23Z; GitHub release id 342622974, tag commit `e652ffc`, 6 platform assets | High | GitHub REST `releases/tags/v0.8.0` |
| F3 | `--docs` absent before 0.8.0, present at 0.8.0 (first-appearance test) | Very high | raw.githubusercontent tag fetches: `v0.7.0/src/main.rs` → 0 hits for `--docs`, no `run_docs`; `v0.8.0/src/main.rs` → 6 `--docs` hits, `run_docs` present |
| F4 | The prose lane consults the rule source **VOCABULARY.md** | Very high | README: prose-lane paragraph ends "See [VOCABULARY.md] §6"; README lead: "Implements the detection rules from VOCABULARY.md"; SKILL.md: "Implements the rules in VOCABULARY.md"; agentic-host plan/0080 briefing: "**VOCABULARY.md is host-lint's rule source.**"; VOCABULARY.md §6 itself documents the prose tell catalog |
| F5 | §6 rules are *executed* by the `host-grammar` crate's `tells` module, which host-lint calls; the catalog is a token-free English adaptation of tropes.fyi | High | VOCABULARY.md §6 verbatim: "It lives in `host-grammar`'s `tells` module and host-lint calls it." + README |
| F6 | Only one project is "host-lint" in this sense; lookalikes are unrelated | High | GitHub `in:name` search; registry negatives (F-c8 in corpus); Wayback has no `github.com/host-lint` |
| F7 | Later releases extended what the docs lane consults: from v0.10.1 the `--prose`/`--docs` lanes also mask phrases in the per-repo **LEXICON** allow file (plan/0044); v0.10.4 widened the walk to untracked authored files (plan/0047) | High | agentic-host plan/0044 ("released as host-lint v0.10.1 … The `--prose` and `--docs` lanes consult the per-repo LEXICON"), plan/0047 |

## 4. Detailed Analysis

### 4.1 Identifying the project
The name "host-lint" is heavily polysemous in search indexes (141 fuzzy GitHub repo hits: /etc/hosts
linters, self-hosted ansible-lint wrappers, PyTorch host↔device linters). A GitHub name-exact
search isolates exactly one repository named `host-lint`: `connollydavid/host-lint` — "Anti-slop
linter: detects phase-synonym agentic tells in commit messages, headers, and comments. Rust CLI +
agent skill." Two `hostlint` lookalikes (a 2011 Ruby /etc/hosts linter; an empty 2025 Go repo)
have zero releases and no docs lane, so they are excluded. Cross-checks (README, SKILL.md,
Cargo.toml, VOCABULARY.md, release tags v0.1.0→v0.24.1) all resolve to this one project; no third
linter claims a `--docs` prose lane.

### 4.2 When `--docs` shipped
Three independent lines of primary evidence fix the introduction at **v0.8.0**:

1. **Release commit message (the changelog of record).** The tag commit `e652ffc` of `v0.8.0` reads,
   verbatim: *"host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered
   output — D1 (plan/0030): a single --docs mode walks authored markdown only (git ls-files, honors
   .host-lintignore, skips code/symlinks), the counterpart to the naming --all. E1–E4 (plan/0031):
   the prose output becomes weak-agent-fixable…"*
2. **Design decision record.** agentic-host `plan/0030-prose-hygiene-lane/README.md`, deliverable
   D1, is titled: *"`--docs`, a repo-wide prose mode over authored docs **(host-lint, shipped
   v0.8.0)**"*. Its context section explains the gap the lane closes: `--prose` worked "on a file
   or stdin, but … is unused by the lifecycle and does not walk: the `--prose` branch (`main.rs:453`)
   short-circuits before `--all` and never loads `.host-lintignore`, so there is no repo-wide prose
   audit today." The chosen design: one flag `--docs`, scope determines type — the naming `--all`
   scans every scannable file; the prose `--docs` walks markdown only (skipping generated files like
   `SUMMARY.md`, honoring `.host-lintignore`).
3. **First-appearance diff.** `v0.7.0/src/main.rs` has zero occurrences of `--docs` and no
   `run_docs`; `v0.8.0/src/main.rs` contains both (6 mentions; `run_docs()`), matching the release's
   code diff which also adds `Severity::Note`, `Match.col`, and `fix_hint()`. (Note: the README at
   the v0.8.0 tag did not yet advertise `--docs`; user-facing usage text for it landed later — a
   known lag, and one reason the tag-commit message, not the release-page body, is the changelog.)

The GitHub Release object for v0.8.0 itself carries only the auto-generated
"**Full Changelog**: …/compare/v0.7.0...v0.8.0" line; anyone checking "release notes" must read the
tag commit. (Adjacent release `v0.8.1`, 2026-06-22, is later referenced by plan/0045 as the crate
revision host-lifecycle pinned when embedding the docs engine — consistent with v0.8.0 introducing
the feature.)

### 4.3 What the docs lane consults
The rule source is **VOCABULARY.md**, the 37 KB rule specification at the repository root, which
the README introduces host-wide ("Implements the detection rules from VOCABULARY.md"). §6,
*"Prose agentic tells (advisory): a token-free trope adaptation"*, is the section governing the
prose/docs lane: it catalogs the lexical phrases and "structural equations" (negative parallelism,
tricolon, anaphora, em-dash and other typographic polish) aggregated into a density score, states
the doctrine that "any one device is legitimate rhetoric; the signal is *density*", and marks every
prose tell warn-tier (exit 3, never blocking). Its provenance is explicit: "This is a token-free
English adaptation of the trope catalog at tropes.fyi (Ossama): no model, no licensed lexicon, just
public-domain phrases and explicit equations. It lives in `host-grammar`'s `tells` module and
host-lint calls it." So: **rules are specified in VOCABULARY.md §6; the executable engine lives in
the sibling `host-grammar` crate**, and the governance doctrine ("VOCABULARY.md is host-lint's rule
source" — plan/0080 briefing) requires every enforced rule to be documented there, kept in sync
with code by tests.

**Do not confuse the rule source with the allow files.** `LEXICON` (and historically the superseded
`.host-lint-allow`, per call/0006) is a *sanctioned-vocabulary mask* — an escape hatch that blanks
legitimate domain terms before classification — not a rule source. At introduction (v0.8.0) the
docs lane consulted only VOCABULARY.md §6 rules; LEXICON masking was added to the `--prose`/`--docs`
lanes in v0.10.1 (plan/0044). Path exclusions come from `.host-lintignore`, and `host-lint:ignore`
fences box quoted tells — again configuration, not rules.

### 4.4 Evolution of the docs lane after v0.8.0 (context, not the answer)
- **v0.8.0** (2026-06-21): `--docs` walk (plan/0030 D1) + located, fix-hinted, tiered prose output (plan/0031 E1–E4).
- **v0.10.1** (2026-06-25): prose lanes honor per-repo LEXICON (plan/0044; closes host-lint#16).
- **v0.10.3/v0.10.4** (2026-06-26): `run_docs`/`load_lexicon` shared into the `host_lint` library for in-process embedding by host-lifecycle (plan/0045); walk extended to untracked authored markdown (plan/0047; closes host-lint#17).
- Later history (v0.11 → v0.24.1) added the commit/duplication detectors, MCP mode, the "lem" pronoun contract, and external packs (`host-lint-ffmpeg`, `host-lint-openwrt`) — separate lanes, unrelated to the docs-lane question.

## 5. Comparison / Evaluation Matrices

**Candidate disambiguation ("host-lint"/"hostlint" name space):**

| Candidate | Language | Releases | Docs lane? | Verdict |
|---|---|---|---|---|
| `connollydavid/host-lint` | Rust | 53 GitHub releases, v0.1.0→v0.24.1 | Yes — `--docs` since v0.8.0 | **The target project** |
| `floatingatoll/hostlint` | Ruby | none | No (lints /etc/hosts) | Unrelated |
| `hostmycode-in/hostlint` | Go | 0 tags, 0 releases, empty | No | Unrelated |
| `mologie/known-hosts-linter`, `ZiluTian/torch-hostdev-lint`, `host-anshu/*`, `PatWie/pylint`, … | various | various | No | Unrelated fuzzy hits |
| registries (npm/PyPI/crates.io/Homebrew/Go) | — | — | — | **No `host-lint` package exists** |

**Files the `--docs` lane touches at runtime — rule source vs. config:**

| File | Role | Since | Rule source? |
|---|---|---|---|
| `VOCABULARY.md` (§6) | Prose tell catalog + doctrine the lane enforces | v0.8.0 (lane) | **Yes — the answer** |
| `host-grammar` `tells` module | Executable engine implementing §6 (vendored dep) | v0.8.0 (lane) | Implementation of the rule source |
| `LEXICON` | Per-repo sanctioned-phrase mask (advisory escape hatch) | v0.10.1 | No — allow list |
| `.host-lintignore` | Path exclusion for the walk | v0.8.0 (lane) | No — exclusion config |
| `.host-lint-allow` | Historical repo-root allow file | call/0006 era | No — superseded |

## 6. Gaps and Limitations of This Research
- The `websearch` integration was rate-limited (HTTP 429) for much of the session; general-web,
  blog, and community coverage is therefore thin, and discovery leaned on DuckDuckGo HTML fallbacks
  plus direct GitHub/registry APIs. This did not weaken the answer — every load-bearing claim is
  from the project's own primary sources — but third-party commentary (if any exists) was not sampled.
- The project has effectively no external footprint (1 star, no registry listing, no Wayback
  snapshots), so "release introduced X" can only be evidenced from the repository itself; there is
  no independent mirror of its changelog to cross against.
- No CHANGELOG.md exists; the tag-commit message is the changelog of record. If the author ever
  edits release metadata, only the immutable tag commit (SHA `e652ffc…`) corroborates F1.
- Report length: the protocol suggests a 7,000-word floor for English deliverables; the corpus
  saturated at loop 5 (loop-analysis verdict: no gaps worth pursuing — F1/F4 each triangulate via
  three+ independent primary sources). Padding to 7,000 words would add unverifiable filler, so
  this report is kept evidence-dense (~14k chars) with raw excerpts parked in `research/`.

## 7. Recommendations / Future Directions
- If asked "which version added the docs lane" in CI or docs, cite **v0.8.0** and link the release
  (`https://github.com/connollydavid/host-lint/releases/tag/v0.8.0`) plus plan/0030; note the
  release body is auto-generated, so point readers at tag commit `e652ffc` for the human changelog.
- For anyone auditing what the lane "consults" on a current binary: VOCABULARY.md §6 rules + the
  per-repo LEXICON mask + `.host-lintignore` — the v0.8.0-era lane had no LEXICON step.
- Useful follow-ups if resumed: fetch `host-lint.allium` (the formal Allium specification mirrors
  detection behavior incl. the docs walk) and the host-grammar repo for the trope engine's own
  release cadence; retry general-web search when the 429 backoff clears to catch community mentions.

## 8. Source List (all accessed 2026-11-28)
1. Repo: https://github.com/connollydavid/host-lint (+ API: /releases, /releases/tags/v0.8.0, /tags, /compare/v0.7.0...v0.8.0)
2. README (main): https://raw.githubusercontent.com/connollydavid/host-lint/main/README.md
3. VOCABULARY.md (main): https://raw.githubusercontent.com/connollydavid/host-lint/main/VOCABULARY.md (§6)
4. SKILL.md: https://raw.githubusercontent.com/connollydavid/host-lint/main/SKILL.md
5. v0.7.0 main.rs: https://raw.githubusercontent.com/connollydavid/host-lint/v0.7.0/src/main.rs
6. v0.8.0 main.rs: https://raw.githubusercontent.com/connollydavid/host-lint/v0.8.0/src/main.rs
7. plan/0030 (prose-hygiene-lane): https://raw.githubusercontent.com/connollydavid/agentic-host/main/plan/0030-prose-hygiene-lane/README.md (+ rendered: https://connollydavid.github.io/agentic-host/plan/0030-prose-hygiene-lane/index.html)
8. plan/0031 (fixable-prose-output): https://github.com/connollydavid/agentic-host/blob/main/plan/0031-fixable-prose-output/README.md
9. plan/0044 (prose-lexicon), plan/0045 (shared-docs-engine), plan/0047 (working-tree walk): raw.githubusercontent.com/connollydavid/agentic-host/main/plan/…
10. plan/0080 briefing ("VOCABULARY.md is host-lint's rule source"): https://raw.githubusercontent.com/connollydavid/agentic-host/main/plan/0080-commit-message-faults/briefing.md
11. call/0006 (superseded allow file): https://connollydavid.github.io/agentic-host/call/0006-host-lint-sanctioned-vocabulary-allow-list.html
12. Registry negatives: registry.npmjs.org/host-lint (404), pypi.org/pypi/host-lint/json (404), crates.io/api/v1/crates/host-lint (404), formulae.brew.sh/api/formula/host-lint.json (404), proxy.golang.org (404), pkg.go.dev (0 modules)
13. GitHub search APIs: `host-lint in:name` → 1 exact; `hostlint` → 2 unrelated

## 9. Appendix — Search/Verification Queries per Cycle
- **Cycle 1 (5 parallel workers):** `"host-lint" github linting tool repository` · `host-lint releases changelog "0.8.0"` · `"host-lint" "--docs" prose lane documentation` · `"host-lint" VOCABULARY.md prose rules` · `host-lint package npm PyPI crates.io Homebrew CLI` (+ variants `hostlint`, `linter "VOCABULARY.md"`, `host-lint "v0.8.0" release notes`, `host-lint "repo-wide" prose`)
- **Cycle 2 (direct probes):** GitHub `in:name` exact searches; org `host-lint` (404); Wayback availability (no snapshots); `connollydavid/host-lint` releases/tags/README/CHANGELOG(404) via REST.
- **Cycle 3 (first-appearance diff):** tag fetches `v0.7.0` vs `v0.8.0` of `src/main.rs` and `README.md`; grep for `--docs`, `run_docs`.
- **Cycle 4 (decision records):** enumeration of `agentic-host/plan/` → `0030-prose-hygiene-lane`, `0031-fixable-prose-output`; fetch attempts on decision-record.md (404 — these plans use README.md).
- **Cycle 5 (re-verification of load-bearing quotes):** direct fetch of plan/0030 README (D1 "shipped v0.8.0") and VOCABULARY.md §6 verbatim; loop-analysis → terminate.

*Report produced by the web-search-deep protocol. Corpus: `research/01-plan.md`, `research/02-corpus-key-evidence.md`.*
