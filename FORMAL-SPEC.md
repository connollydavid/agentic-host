# FORMAL-SPEC.md

> **Status: historical record (2026-06).** This is the formal-spec work at the
> repository's founding. The spec now lives with the component under
> `software/host-lint/`; the checklist below records the founding plan.

## Formal specification and property testing

### Goals
- [x] Remove checked-in binary; add `.gitignore`
- [x] Convert to Cargo project (required for proptest)
- [x] Write Allium spec (`.allium`) for host-lint detection behavior
- [x] Add proptest property-based tests
- [x] Update CI: cargo build, proptest test, GitHub release with binary artifact
- [x] Write README.md for host-lint

### Success criteria
- Binary is no longer committed; produced only by CI
- Allium spec validates with `allium` CLI
- Proptest suite covers the VOCABULARY.md rules
- CI produces a GitHub release with a static binary artifact on tag
- README.md documents the project, usage, building, and testing

### Notes
The Cargo conversion was required for proptest. The Allium spec defined the
detection behavior, and CI built, tested, and published the component.
