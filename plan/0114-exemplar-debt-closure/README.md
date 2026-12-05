# plan/0114: the exemplar debt closure

**Status: cut 2026-12-05, in build** (operator direction: address the five
follow-ups the front-door cleanup surfaced, as the project exemplar). This
milestone executes the subset of [plan/0112](../0112-suite-debt-queue/README.md)
that the cleanup made urgent, and closes the local drift it found.; complete 2026-12-05, acceptance owed

## Why

The 2026-12-05 front-door pass cleared the live naming flags, then listed five
follow-ups: the anchor rule's missing migration path, the goal-loop defects
that block a resumed goal, the status and task-receipt drift, the release-lane
debts, and the advisory findings. A goal should start on a clean record, so
the exemplar closes them before the next milestone.

## Scope

1. **Anchor migration.** `host-lifecycle` gains a task-rename path that
   re-keys a receipt instead of orphaning it, and the template's task example
   stops failing the rule its own recipe pins.
2. **Goal loop.** The closure-pair marker, the parked-goal slot, the plan-row
   path for template adopters, and the door that names a foreign plan are
   repaired together.
3. **Status and receipts.** The completed milestones whose Status lines still
   say "in build" are reconciled, and completed work stops reading as open.
4. **Release lane.** The components that owe a publish receipt get one, and
   each component touched here leaves its CI pin at the anchor.
5. **Advisory findings.** The naming warnings, the reference findings and the
   prose notes are recorded as read, not cleared.

## Build sequence

### Anchor migration {#anchor-migration}
- verify: host-lifecycle `tasks --rename` re-keys a fixture receipt and its depends edge with no orphan HAZARD; host-lint is clean on the template's task example; the releases are pinned and `host-lifecycle software --check .` is green
- inputs: software/host-lifecycle/main, software/host-lint/main, host-template

### Goal loop defects {#goal-loop-defects}
- depends: none
- verify: the goal tests pin both closure markers, the parked-goal slot, the `plan/PLAN.md` row fallback and the neutral door description; the release is pinned and `software --check` is green
- inputs: software/host-lifecycle/main, software/host/main

### Status and task receipts {#status-and-task-receipts}
- depends: none
- verify: `plan/0107` and `plan/0108` carry the completion their PLAN rows record; no orphan task receipt; `host-lifecycle validate plan/` and `book --check` are green
- inputs: plan/0107-cold-adopter-validation/README.md, plan/0108-cold-adopter-improvements/README.md

### Release lane debts {#release-lane-debts}
- depends: #anchor-migration, #goal-loop-defects
- verify: `host-lifecycle software --check .` prints no "no publish receipt" note for host-prove, host-reference, host-reference-ocr, host-reference-openscad or host-deep-research; each publish receipt cites a tag and an asset digest
- inputs: .host-receipts, .host-software

### Advisory dispositions {#advisory-dispositions}
- depends: none
- verify: the disposition is recorded; `host-lint --all` reports no flag; `host-lifecycle prose .` is clean; the `refs --check` count is named as read
- inputs: MEMORY.md, call/

## Dispositions

The advisory findings are read, not cleared. They are the naming warnings the
rule fires on genuine versions and identifiers, the issue-reference items the
references sweep reports per file, and the prose notes at the density and
structure tier. None is a flag; the gating tier stays clean.

```host-lint:ignore
naming warnings 502; issue-reference findings 424; prose notes 231 (2026-12-05)
```

The warnings are read one by one as the front door asks. A warning on a real
version string, a semver, or an issue reference is not a defect to clear. The
reference findings are the deliberate sweep's reading, remediated as documents
are touched. The prose notes are advisory under plan/0031 E4 and never blocked
a gate.
