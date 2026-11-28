---
{
  "id": "rn_mx0kfx930pah",
  "title": "host-lint --docs: introduced in v0.8.0, rule source is VOCABULARY.md §6",
  "kind": "report",
  "summary": "The `--docs` repo-wide prose lane was introduced in host-lint v0.8.0 (tag on commit e652ffc, 22 Jun 2026), confirmed by absence at v0.7.0 and by the upstream release page. The lane's rule source is VOCABULARY.md §6, 'Prose agentic tells (advisory): a token-free trope adaptation' — normative rather than runtime, since the rules ship compiled in host-grammar.",
  "topics": [
    "tooling/linting/host-lint"
  ],
  "sources": [],
  "confidence": "verified",
  "volatility": "stable",
  "links": [
    "rn_mx0j706m5pe3",
    "rn_mx0j706q0ofo",
    "rn_mx0j706ruw3v",
    "rn_mx0j706tlksu",
    "rn_mx0j706uio5w",
    "rn_mx0j9hxdnmka"
  ],
  "createdAt": "2026-11-28T15:29:22.455Z",
  "updatedAt": "2026-11-28T15:34:15.150Z",
  "runId": "rr_mx0j706h"
}
---

# host-lint `--docs`: which release introduced it, and which rule source it consults

**Answer: version `0.8.0` [rn_mx0j706q0ofo]. Rule source: `VOCABULARY.md` — specifically §6, "Prose agentic tells (advisory): a token-free trope adaptation" [rn_mx0j706ruw3v].**

Scope: host-lint, the Rust anti-slop linter at `/opt/repo/agentic-mxl8628/tools/host-lint` (Cargo package `host-lint`, current version 0.17.0) [rn_mx0j706uio5w]. "Release" means an annotated `vX.Y.Z` tag, which is how this repository cuts releases [rn_mx0j706uio5w]. Research date 2026-11-28.

## The release: v0.8.0

`--docs` is absent from `src/main.rs` at tag v0.7.0 and present at v0.8.0, and exactly one commit lies between the two on that file: `e652ffc`, tagged v0.8.0 on 22 Jun 2026, whose subject line names the feature — "host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered output" [rn_mx0j706q0ofo]. `v0.7.0` is a confirmed ancestor of `v0.8.0`, so this is an ancestry argument, not a date-sort inference: the flag cannot have entered the tree anywhere else in that range.

The introducing commit describes the lane's scope: "a single `--docs` mode walks authored markdown only (git ls-files, honors `.host-lintignore`, skips code/symlinks), the counterpart to the naming `--all`" [rn_mx0j706q0ofo].

The upstream GitHub release page for v0.8.0 pins the release to commit `e652ffc` and gives the range "v0.7.0...v0.8.0", corroborating the tag-to-commit mapping from outside the local checkout [rn_mx0j9hxdnmka]. The release page is auto-generated and carries no prose notes, so it corroborates the identity of the release, not the content of the change [rn_mx0j9hxdnmka].

One dating wrinkle worth knowing: **the flag and its user documentation did not ship together.** README.md does not mention `--docs` at v0.8.0 or at v0.9.0; the first release whose README documents it is v0.10.0 [rn_mx0j706q0ofo]. So a search of released READMEs alone would wrongly date the feature to v0.10.0.

## The rule source: VOCABULARY.md §6

VOCABULARY.md is the normative rule document for the whole linter — README.md line 5: "Implements the detection rules from VOCABULARY.md" [rn_mx0j706ruw3v]. Sections 1–5 cover *naming* tells; **§6 is the prose ruleset**, and the README routes both document lanes to it: the prose engine "runs on titles and drafts (`--stdin`) and on documents (`--prose`, `--docs`) ... See VOCABULARY.md §6" [rn_mx0j706ruw3v].

§6 is genuinely normative rather than explanatory: it carries a lexical phrase-rule table (`ai-diction`, `grandiose-noun`, `house-diction`, `magic-adverb`, `serves-as`, `filler-transition`, `signposted-conclusion`, `pedagogical-hook`, `decoration`), a structural layer written as explicit equations (negative-parallelism, tricolon, anaphora, countdown, self-answered-question, listicle, ing-tail, false-range, punchy-fragments, bold-first-bullets), and a composite density rule [rn_mx0j706ruw3v]. It also sets the lane's severity policy: "**Every prose tell is warn-tier (exit 3) — advisory, never blocking**", because "the signal is *density*, not any single use" [rn_mx0j706ruw3v].

The dependency is enforced, not merely intended. A property test reads the document and compares it to the shipped constants: "plan/0055: VOCABULARY.md is the rule source; its canonical term lists must equal the code consts, so the document cannot silently drift from what ships" [rn_mx0j706ruw3v].

### Three things that are *not* the rule source

Worth separating, because they are easy to mistake for it [rn_mx0j706ruw3v]:

| Layer | Role |
|---|---|
| `VOCABULARY.md` §6 | The rule source — what the prose tells are |
| `host-grammar`'s `tells` module | The engine host-lint calls to execute those rules |
| `LEXICON` (repo root) | A per-repo allowlist that masks sanctioned phrases before detection; suppresses findings, supplies no rules |
| tropes.fyi | The upstream catalog §6 adapts and cites; not a file the lane reads [rn_mx0j706ruw3v] |

**Precision on "consults":** the word is normative, not runtime. Nothing opens `VOCABULARY.md` during a scan — the rules ship compiled into host-grammar, and the call path is `run_docs` → `scan_prose_text` → `host_grammar::scan_prose_markdown` [rn_mx0j706ruw3v]. VOCABULARY.md is where the rules are specified and parity-checked, not a file the lane loads.

## Lane mechanics

`--docs` never runs the prose engine over `.rs`/`.toml`/`.sh`, since doing so "would flag decoration in code comments and string literals, with a meaningless clean-to-zero bar over source" [rn_mx0j706tlksu]. It fails closed: with no resolved repository root it returns an error rather than a clean verdict — "A clean return here would be a fail-open docs audit over nothing" [rn_mx0j706tlksu]. Documents it lists but cannot open are reported in `DocScan.unread` and never silently dropped, so a gating caller must refuse rather than report clean [rn_mx0j706tlksu]. Prose findings stay advisory at exit 3, confirmed by the library, a property test, and the integration suite [rn_mx0j706tlksu].

The corpus it audits is whatever the caller names, not "tracked files" flatly. The default `Corpus::WorkingTree` includes untracked-but-not-ignored markdown, so a hook can catch a draft before it is staged; only `Corpus::Record`, used by gates, is tracked-and-staged — "The hook scans the working tree; the gate judges the record" [rn_mx0j706tlksu]. Downstream, `host-template`'s CI prose gate runs `host-lifecycle prose .`, which is this same engine embedded in-process [rn_mx0j706tlksu].

## Confidence and gaps

- **v0.8.0 — verified.** Two independent origins: local git objects (tag peels to `e652ffc` per `packed-refs`; the file at v0.7.0 vs. v0.8.0) and the upstream GitHub release page [rn_mx0j706q0ofo][rn_mx0j9hxdnmka].
- **VOCABULARY.md §6 — verified.** Re-read independently; the three rival readings above are excluded by the sources themselves [rn_mx0j706ruw3v].
- **Lane mechanics — checked, not verified**, and it carried a scope error at first (an earlier draft said `--docs` walks "tracked" markdown, which is wrong for the default corpus). Corrected after verification [rn_mx0j706tlksu].

**Gaps and caveats.** The verifier's toolset had no shell or git plumbing, and this checkout keeps its history in a single compressed pack it could not decode, so it could not reproduce `git log -S` or per-tag file contents; the ancestry chain above is the coordinator's own read, corroborated on the tag-to-commit mapping by the verifier's `packed-refs` read and by the release page [rn_mx0j706uio5w]. Versions were not checked against crates.io or any registry — this repository publishes through git tags and a vendored dep bundle, and `v0.8.0`/`e652ffc` agree across local and published history [rn_mx0j706uio5w]. §6's own mode sentence still lists only `--stdin` and `--prose` and never names `--docs`, even at HEAD; the binding to `--docs` runs through README:32 and the shared `scan_prose_text` path [rn_mx0j706ruw3v]. Finally, a copy of `src/main.rs` fetched over HTTP arrived via an unexpected proxy host rather than canonical raw hosting; it agrees byte-for-byte with the local git blob, so it is recorded as agreement only and never cited as a source [rn_mx0j706q0ofo].

## Method

Library search ran first and the research library was empty (0 notes) [rn_mx0j706uio5w], so everything here was researched fresh. Tier: Standard, one decisive axis per claim. The repository is the primary source for both halves, so the coordinator read it directly rather than fanning out; one `deep-research/verifier` pass independently re-opened the sources and set confidence [rn_mx0j706uio5w]. Run id `rr_mx0j706h` (plan note `rn_mx0j706m5pe3`; findings `rn_mx0j706q0ofo` `rn_mx0j706ruw3v` `rn_mx0j706tlksu`; sources `rn_mx0j706uio5w` `rn_mx0j9hxdnmka`).

## Sources

1. host-lint 0.8.0 introduced the --docs repo-wide prose lane. https://github.com/connollydavid/host-lint (accessed 2026-11-28)
2. host-lint's --docs prose lane consults VOCABULARY.md section 6 as its rule source. https://github.com/connollydavid/host-lint (accessed 2026-11-28)
3. host-lint --docs audits only authored markdown and is advisory warn-tier exit 3, over a corpus its caller names. https://github.com/connollydavid/host-lint (accessed 2026-11-28)
4. host-lint git repository (local checkout) — README.md, VOCABULARY.md, src/, tests/. https://github.com/connollydavid/host-lint (accessed 2026-11-28)
5. GitHub release page: connollydavid/host-lint v0.8.0 points at commit e652ffc. https://github.com/connollydavid/host-lint/releases/tag/v0.8.0 (accessed 2026-11-28)
