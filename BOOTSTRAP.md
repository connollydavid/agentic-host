# BOOTSTRAP.md

> **Status: historical record (2026-06).** This is the host-lint bootstrap at the
> repository's founding. The statements below describe that first setup; the tool
> is now the `software/host-lint/` component, a bare store with worktrees, and
> `bootstrap.sh` performs a fresh clone's setup. The checklist stays as written.

## Bootstrap: initial setup

### Goals
- [x] Establish agentic project directory structure
- [x] Add host-lint as git submodule
- [x] Define initial project scope and objectives

### Scope
- Rust CLI binary (`host-lint`) that detects phase-synonym agentic tells in commit messages, markdown headers, and code comments
- Agent skill (`SKILL.md`) for callable linting
- Pre-commit hook wrapper for integration into git workflows
- Vocabulary reference (`VOCABULARY.md`) as source of truth for flag/allowlist/gray-zone terms

### Success criteria
- Host structure is committed and pushed
- Submodule is configured and accessible
- PLAN.md and this document are tracked and auditable

### Notes
Bootstrap established the scaffolding for agentic development. The software under
development then lived in the `host-lint` submodule. The Where room replaced the
submodule with bare stores and worktrees, so the current setup is the one
`bootstrap.sh` and the root `AGENTS.md` describe.
