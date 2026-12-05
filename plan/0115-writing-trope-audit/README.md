# plan/0115: the writing trope audit

**Status: cut 2026-12-05, in build** (operator direction: audit the writing
against the tropes.fyi catalog, and take heed of the 502 naming warnings and the
231 prose notes). The audit covers the live authored surfaces; the record layer
stays as written.; complete 2026-12-05, acceptance owed

## Why

The host carries a prose lane that has kept the declared corpus clean, but the
advisory counts were recorded as read, not classified. The same pass never asked
what the linter cannot see: the catalog's semantic tropes, the shipped front
door, or the early documents that still describe a submodule the project no
longer uses. The audit answers that with a measurement and a set of edits.

## Scope

1. **Triage.** Classify every one of the 502 naming warnings and 231 prose notes
   by surface and by cause, so a count becomes a finding.
2. **Live prose.** Remove the genuine catalog hits from the host manual, the four
   early documents, the template front door, and the entrance README. Leave the
   functional labelled lists and the record layer alone, with the reason
   recorded.
3. **Debt.** Queue what needs a component release rather than smuggling it into
   this milestone.

## Build sequence

### Findings {#findings}
- verify: `plan/0115-writing-trope-audit/findings.md` classifies all 502 warnings and all 231 notes with counts that sum to the reported totals; it names every live-surface trope, its disposition, and the debt that needs a release
- inputs: plan/0115-writing-trope-audit/findings.md

### Live prose {#live-prose}
- depends: #findings
- verify: the counting preamble and the second negative parallelism leave `AGENTS.md`; the four early documents carry a historical banner and sentence-case headings; the template README and the entrance README describe bare stores with worktrees and the current skill set; `host-lifecycle entrance --check .` is green; `host-lifecycle prose .` is clean; the template pointer and the entrance pin are pushed
- inputs: AGENTS.md, BOOTSTRAP.md, CI-PIPELINE.md, FORMAL-SPEC.md, SKILL-HARDENING.md, host-template/README.md, software/host/main/README.md

### Record {#record}
- depends: #live-prose
- verify: `PLAN.md` carries the row; `MEMORY.md` records the audit; `plan/0112` carries the release-bound rows this audit found; `host-lifecycle validate plan/` and `host-lifecycle book --check .` are green; `host-lifecycle software --check .` is exit 0
- inputs: PLAN.md, MEMORY.md, plan/0112-suite-debt-queue/README.md
