# plan/0120: the turn-end duty names the live read

**Status: complete 2027-01-02** (operator direction: take up
[host#32](https://github.com/connollydavid/host/issues/32)). The receipts
clause's turn-end duty was passive and unnamed, and an adopter
(agentic-openwrt-packages, reported 2027-01-02 at template baseline 08c3ad9,
host-lifecycle v0.68.0) reported a turn done while the pushed default-branch
runs were red: the agent ran `host-lifecycle ci .`, read the `ok ci
host/check` line discharged at 73258f4, ninety-two commits behind HEAD, as the
verdict, and never called the
forge. Two gaps in the clause contributed, and a third sentence claimed more
than the tool enforces.

## What is measured

- **The duty names no read.** "the default branch's most recent CI runs are
  read" is passive: no command, no branch, no head, no definition of the
  turn-end check, and no statement that a stored receipt is not that read.
- **The judge sentence overclaims.** The clause says a lane needs "receipted
  success at the revision under judgment", and names "the host root's HEAD" as
  what is judged. The tool (host-lifecycle main.rs, `ci_lane_problems`)
  deliberately discharges the host root's lanes at **any revision on the
  current line of HEAD**, printing the discharged revision and its distance
  behind HEAD; only components are held to one revision, their recorded pin.
  This is not drift: plan/0096's addendum rules the receipts-commit lag
  **structural** (the commit that writes a receipt always postdates the run it
  records, so a receipt required *at* HEAD could never discharge HEAD), and the
  `on_current_line` ancestor tolerance with the disclosed lag is the design
  that survived CI. The issue's alternative reading ("require the tool to
  reject ancestor receipts") would fight that design and is refused here; the
  prose is what is wrong.
- **The failure is the prose gap, not the judge.** The `ok` lines the adopter
  read were true statements about receipts. Nothing in the clause told the
  reader that they are not a read of the forge.

## The design

The clause keeps its shape and tightens in place:

1. The duty becomes imperative and names the read: before a turn's work is
   reported done, read the latest run of every configured workflow at the
   pushed default-branch head (`gh run list --branch main` and `gh run view`,
   or the forge's equivalent). Local gates, a clean `host-lifecycle ci`, and a
   `ci` receipt at an older commit are **not that read**.
2. The non-green rule gains its definition: a non-green **or unread** latest
   run means the turn is not done: fix it in that turn, or record the `ci`
   receipt carrying the run URL at that head with the non-green conclusion.
   Never report done while the current default-branch run is red or unread.
3. The judge sentence states the actual contract: `host-lifecycle ci` judges
   offline against receipts, never the forge: each component's receipt must
   sit at its recorded pin, and the host root's receipt may sit at any revision
   on the current line, the lag disclosed by naming the discharged revision and
   its distance behind HEAD.

No tool change, no receipt migration; the landing is doc-only in the template
manual, carried to adopters by a ledger entry, and rendered into the host
manual by the apply.

## Build sequence

### Spine {#spine}

- verify: the template manual's receipts paragraph carries the imperative
  duty, the not-that-read sentence, and the judge contract as the tool ships
  it; the ledger entry keyed at the spine revision records with the verify
  green
- inputs: host-template/AGENTS.md, host-template/UPGRADING.md
- note: the wording follows the issue's suggested tightening, reconciled to
  the measured judge behavior
- Landed 2027-01-02: the paragraph rewritten at [00e26b8](https://github.com/connollydavid/host-template/commit/00e26b8) (prose clean), the ledger entry keyed `00e26b8` recorded with `grep -qsF "are not that read"` green, zero pending. The ledger append itself measured a defect of the environment: the CRLF working checkout plus a tool-layer LF append staged a whole-file mixed-EOL blob ([fa03370](https://github.com/connollydavid/host-template/commit/fa03370)), repaired to the LF form in [de31c5f](https://github.com/connollydavid/host-template/commit/de31c5f) and pinned by a template `.gitattributes` (`*.md text eol=lf`) in [af15783](https://github.com/connollydavid/host-template/commit/af15783), the same guard the host has carried since plan/0030

### Apply {#apply}

- verify: the host manual's receipts paragraph carries the same tightening;
  `host-lifecycle upgrade .` prints zero pending; the receipts line records
- depends: #spine
- Landed 2027-01-02: the pointer bumped at [45cfd6ee1](https://github.com/connollydavid/agentic-host/commit/45cfd6ee1), the manual's clause re-rendered and `upgrade . --record 00e26b8` green at [49bc72e57](https://github.com/connollydavid/agentic-host/commit/49bc72e57). The record's write flipped `.host-receipts` the same way (extensionless, so the `*.md` attribute missed it): repaired to LF and the receipt family pinned in the host `.gitattributes` at [ed0f87401](https://github.com/connollydavid/agentic-host/commit/ed0f87401)

### Duty {#duty}

- verify: this turn's own close reads the pushed default-branch runs of the
  repos it pushes (agentic-host, host-template) and records the host lanes'
  receipts at the pushed head citing run URLs, before the turn reports done
- depends: #apply
- Landed 2027-01-02: the close read caught this host's own head red (the verify
  recheck re-opened on an em-dash in this plan's PLAN.md row, the fix having
  been made locally and never committed, [1b5197267](https://github.com/connollydavid/agentic-host/commit/1b5197267)),
  which is the exact shape the landed clause refuses: a clean local scan and a
  clean offline judge said nothing about the pushed bytes. The template's three
  lanes at [af15783](https://github.com/connollydavid/host-template/commit/af15783) and this
  host's three lanes at the fixed head
  ([check](https://github.com/connollydavid/agentic-host/actions/runs/53326382844),
  [site](https://github.com/connollydavid/agentic-host/actions/runs/53326382875),
  [reproducible build](https://github.com/connollydavid/agentic-host/actions/runs/53326382933))
  read green and the host receipts bank at [7f5e0dd04](https://github.com/connollydavid/agentic-host/commit/7f5e0dd04)

### Records {#records}

- verify: the PLAN.md row, MEMORY, the gate
- depends: #duty
- Landed 2027-01-02: the row complete, MEMORY corrected with the uncommitted-fix
  lesson, the gate green
