# plan/0115 findings: the writing audit

**Status: findings, 2026-12-05.** The survey behind the milestone's edits. Counts
come from `host-lint --all --json` over the host tree at `71f3b6ca`; the per-file
classification is [bench/warnings-by-file.tsv](bench/warnings-by-file.tsv) and
[bench/notes-by-file.tsv](bench/notes-by-file.tsv).

## Method

The naming lane and the prose lane were run over every tracked file. Each finding
was then read in its context and assigned a surface. The catalog's semantic
tropes, which the token-free engine documents as out of scope, were read directly
in the live documents: `AGENTS.md`, `STRUCTURE.md`, `README.md`, `BOOTSTRAP.md`,
`CI-PIPELINE.md`, `FORMAL-SPEC.md`, `SKILL_AUTHORING.md`, `SKILL-HARDENING.md`,
`DESIGN-LEM-MEMORY.md`, `TEMPLATE-REWRITE.md`, `cast/`, the template front door,
and the entrance README.

## Naming warnings: 502

| Surface | Count | What the warning is |
|---|---|---|
| Harness data (JSON) | 276 | measured values in smoke and selection outputs |
| Harness code (Python) | 44 | temperatures, scores, and counts in the benches |
| Bench transcripts (text) | 15 | recorded model runs |
| Record layer (`plan/`, `call/`) | 76 | versions, measurements, and step references in records |
| Frozen fixtures | 66 | the numbered headings and scores the A/B harnesses preserve as input |
| Live documents | 23 | 14 gate IDs in `SKILL_AUTHORING.md`, 6 versions or measurements in `PLAN.md`, 3 decision IDs in `TEMPLATE-REWRITE.md` |
| Stylesheet | 1 | a numeric CSS value |
| Tell-shaped example | 1 | the inline bare-numeral heading example in `SKILL-HARDENING.md` |

The only warning that names a writing defect is the last row. The rest are a
version string (a model, a shell, or a tool release), a measurement (a
temperature, a probability, or a score), an identifier (a gate ID, a decision
ID, or a commit hash), or a frozen record. The front door's rule applies: a
warning on a real version or identifier is read and left alone, and it needs no
`LEXICON` entry.

## Prose notes: 231

| Surface | Count | Disposition |
|---|---|---|
| Record layer (`plan/`, `call/`) | 202 | Excluded by construction; the record is not rewritten |
| `PLAN.md` index entries | 10 | Record; left as written |
| Functional labelled lists | 10 | Kept: persona fields in `cast/` and the constraint labels in `DESIGN-LEM-MEMORY.md` |
| Stale early documents | 6 | Fixed by the `#live-prose` rewrite |
| Conditional anaphora in `AGENTS.md` | 2 | Kept: the repeated `if` and `when` open conditional rules |
| A real range in `TEMPLATE-REWRITE.md` | 1 | Kept: the license change (MIT to Unlicense) is a genuine range |

The notes on the functional lists are structural. A persona card's `**Goals:**`
and `**Frustrations:**` labels are the document's schema, not a rhetorical tic,
and the same holds for the design document's constraint names.

## Live-surface tropes the token engine cannot see

| Document | Finding | Disposition |
|---|---|---|
| `AGENTS.md` | "The four Where-room commands answer four different questions" states the count before the list | Rewritten to lead with the content |
| `AGENTS.md` | "a lone digit or a decimal is still a position, not a name" is a second negative parallelism | Rewritten in the positive |
| `BOOTSTRAP.md` | Title-case headings and present-tense claims about a submodule the project no longer uses | Historical banner, sentence-case headings |
| `CI-PIPELINE.md` | The same title case, plus "Build runs in the host-lint submodule" | Historical banner, past-tense note |
| `FORMAL-SPEC.md` | Title-case heading and a founding checklist that reads as current | Historical banner, sentence case |
| `SKILL-HARDENING.md` | Title case, an inline tell-shaped example, and founding claims in the present tense | Historical banner, the example reworded |
| `host-template/README.md` | The software "lives in a submodule"; specs at `plan/<milestone>/spec/`; instantiate by `git submodule add` | Rewritten to the bare store with worktrees, specs with the software, and the `.host-software` recipe |
| `software/host/main/README.md` | "Two things vary" is a counting heading; the skill list names `release` and omits `ci` | Heading becomes "Case and mode"; the list names the shipped skills |

Kept with a reason: "A declaration is a report, not a settlement" is one
negative parallelism carrying a doctrine, and "The lanes' outcomes are receipts"
is an informative claim rather than a quotable line with no content. The template
README keeps its short section leads, which the prose lane counts as
single-sentence paragraphs; they open sections rather than manufacture emphasis.

## Debt that needs a release

| Where | Debt | Why it is not in this milestone |
|---|---|---|
| host-lifecycle | 106 decoration warnings: `README.md` 38, eight skills 68 | A doc change ships in the component's next release |
| host-prove | 78 decoration warnings: three guides, two references, two skills, `README.md` | The same release rule |
| host-grammar | 2 decoration warnings in `README.md` | The same release rule |

The host-deep-research flags are in a bundled third-party arm
(`resources/arms/hffmnnj/src/bundle.ts`, a `steps:` data field), so they are not
this project's prose.

The same sweep found record drift outside the writing scope: the `PLAN.md` rows
for `0101`, `0102`, `0106`, `0110`, `0111`, and `0113` disagree with their
READMEs, and `mdBook/src/SUMMARY.md` stops its plan list at `0083`. Both are
queued in `plan/0112` rather than folded into this milestone.

## Result

After the edits, `host-lint --all` reports 501 naming warnings and 225 prose
notes. The removed warning is the tell-shaped example in `SKILL-HARDENING.md`.
The six notes on the stale early documents are gone, and the findings document
adds none of its own.
