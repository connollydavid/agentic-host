# SKILL-HARDENING.md

> **Status: historical record (2026-06).** This is the host-lint skill hardening
> at the repository's founding. The tool now ships from `software/host-lint/`;
> the checklist below records the founding work.

## Skill hardening

### Goals
- [x] Fix pre-commit hook: dispatch on `$(basename "$0")` because git passes no hook name in `$1`; commit-msg receives the message file path (verified in throwaway repo)
- [x] Implement the bare-numeral heading rule (a heading that is only a numeral) in src, proptest, Allium spec, and integration tests (CI run 27243442903 green)
- [x] Verify CI-YAML/Dockerfile scoping exclusions are implemented (`is_ci_file` in src/lib.rs, applied in scan_file)
- [x] SKILL.md: install via GitHub release download; note skill-discovery location (`.claude/skills/`)
- [x] Bump CI actions off Node 20 via `FORCE_JAVASCRIPT_ACTIONS_TO_NODE24` (forced default on 2026-06-16)
- [x] Release architecture matrix: prebuilt binaries for linux/macos/windows, amd64 + arm64 (run 27243561995)
- [x] Cut v0.1.0 tag; release publishes all six matrix binaries (needed `permissions: contents: write` on the release job)
- Deferred: crates.io publish, postponed until the skill is complete (note: crates.io hosts source only; prebuilds stay on GitHub Releases)

### Success criteria
- Hook installed as `pre-commit` or `commit-msg` blocks flagged commits and passes clean ones
- All VOCABULARY.md rules (including the bare-numeral heading rule) covered by proptest and integration tests; CI green
- v0.1.0 release exists with a static linux-amd64 binary attached
- SKILL.md install instructions work without a local Rust toolchain

### Notes
Local cargo could not build the project (2015 pre-nightly); all verification went
through CI. The work depended on the CI pipeline being green, which it was from
run 27242782567.
