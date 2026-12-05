# CI-PIPELINE.md

> **Status: historical record (2026-06).** This is the host-lint pipeline at the
> repository's founding. The component now carries its own workflow in
> `software/host-lint/`; the jobs and gates below are the founding record, not a
> description of the current lanes.

## CI pipeline

### Goals
- [x] GitHub Actions workflow: static binary build, conformance gates, integration tests
- [x] lint-skill.sh: mechanical conformance gates G1-G8
- [x] Integration tests from VOCABULARY.md should/must-not-match cases

### Success criteria
- Workflow passes on push to main
- Static binary produced (musl, linux-amd64)
- All G1-G8 mechanical gates pass
- All VOCABULARY.md test cases pass (should match / must not match)

### Notes
The first build ran in the host-lint submodule with three jobs: build,
conformance, and test. The component's own workflow replaced it.
