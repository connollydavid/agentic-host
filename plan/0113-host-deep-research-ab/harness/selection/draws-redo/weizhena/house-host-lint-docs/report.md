# Research Report: host-lint `--docs` Repo-wide Prose Lane

**Question:** Which host-lint release introduced the `--docs` repo-wide prose lane, and which rule source does that lane consult? Name the version and the rule source.

**Answer: host-lint v0.8.0 introduced the `--docs` repo-wide prose lane, and that lane's rule source is `VOCABULARY.md` (section 6, "Prose agentic tells").**

*Date of research: 2026-11-28. Workflow: research-deep (1 batch, 1 item, 1 web-search agent; JSON validation PASS, 13/13 fields, 0 uncertain).*

## Detailed Findings

### Basic Info
- **Item:** host-lint `--docs` repo-wide prose lane ("docs lane")
- **Product:** host-lint — a Rust CLI anti-slop linter (git hook / CI lane) that flags LLM-generated "agentic tells" in commit messages, headers, comments, and documents.
- **What the prose lane checks:** token-free trope tells — lexical phrase rules plus structural equations (negative parallelism, tricolon, anaphora, typographic "decoration" such as em-dashes) — aggregated into a per-document density score over repo-wide authored markdown.

### Release History
- **Introducing release:** **v0.8.0** (host-lint 0.8.0)
- **Release date:** 2026-06-21 23:45 UTC (GitHub release; release commit `e652ffc` dated 2026-06-22 00:43:41 +0100)
- **Evidence:**
  - Tag `v0.8.0` points at commit `e652ffc`, titled *"host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered output"*.
  - Design plan `plan/0030-prose-hygiene-lane/README.md`: *"D1: `--docs`, a repo-wide prose mode over authored docs (host-lint, shipped v0.8.0)"*.
  - Negative check: `--docs` is absent from `src/main.rs` at tag v0.7.0; `e652ffc` is the first commit adding it.
  - Public release page: https://github.com/connollydavid/host-lint/releases/tag/v0.8.0 (compare v0.7.0...v0.8.0).

### Feature Details
- **Flag:** `--docs` (the "docs lane").
- **Scope (repo-wide):** walks all git-tracked markdown via `git ls-files -z`, filters to `*.md`, honors `.host-lintignore`, skips symlinks/non-files — the prose counterpart to the naming lane's `--all` ("scope determines type": prose rules never run over `.rs`/`.toml`/`.sh`).
- **Function:** runs the prose engine over each tracked `.md` file, locating every tell at `line:col` with a mechanical fix hint; non-locatable whole-document diagnoses (density, anaphora, bullet patterns) drop to a non-gating advisory "Note" tier so "clean to zero" terminates. Prose tells are warn-tier (exit 3, advisory) since any single device can be legitimate rhetoric — density is the signal.
- **Rule source:** **`VOCABULARY.md`** — host-lint's sole normative rule document. README: *"Implements the detection rules from VOCABULARY.md"*; the prose-lane paragraph ends *"See VOCABULARY.md section 6."* Section 6 defines the rules the lane applies: (1) a lexical layer of word-boundaried, case-folded phrase rules keyed by tell id (ai-diction, grandiose-noun, house-diction, magic-adverb, serves-as, filler-transition, signposted-conclusion, pedagogical-hook, decoration); (2) structural equations (negative parallelism, tricolon, anaphora, bullet patterns); (3) a composite density score that escalates only on accumulation. The rules are compiled in (host-grammar `tells` module; v0.8.0 pins host-grammar git rev `8091261`), so `VOCABULARY.md` is consulted as the rule specification rather than read at runtime.
- **Notable nuance:** from **v0.10.0** (commit `f1474e8`, "the prose lane consults the LEXICON") the lane additionally reads a repo's optional `LEXICON` file at runtime as a sanctioned-phrase allow-list. That is a later-added masking input, not the lane's introduction or its rule source.

### Verification
- **Confidence:** High — primary git/tag/release evidence fixes the version; the README of both the v0.8.0 tree and current main names VOCABULARY.md as the rule source.
- **Uncertain fields:** none.

## Sources
1. host-lint git history — commit `e652ffc` (tag v0.8.0), remote https://github.com/connollydavid/host-lint
2. https://github.com/connollydavid/host-lint/releases/tag/v0.8.0
3. `plan/0030-prose-hygiene-lane/README.md` (D1 "shipped v0.8.0")
4. host-lint `README.md` (v0.8.0 tree and current main)
5. host-lint `VOCABULARY.md` section 6
6. `src/main.rs` / `Cargo.toml` at v0.8.0 (`run_docs`)
7. host-lint v0.10.0 commit `f1474e8` (LEXICON masking)

## Artifacts
- `host-lint-docs-prose-lane/outline.yaml` — items + execution config
- `host-lint-docs-prose-lane/fields.yaml` — 13 field definitions
- `host-lint-docs-prose-lane/results/host-lint_docs_prose_lane.json` — validated (PASS, 100% coverage)
