---
{
  "id": "rn_mx0j706ruw3v",
  "title": "host-lint's --docs prose lane consults VOCABULARY.md section 6 as its rule source",
  "kind": "finding",
  "summary": "The `--docs` lane's prose rules come from VOCABULARY.md §6, 'Prose agentic tells (advisory): a token-free trope adaptation', which the README points to for both `--prose` and `--docs`; a property test states outright that VOCABULARY.md is the rule source and must not drift from the shipped constants.",
  "topics": [
    "tooling/linting/host-lint"
  ],
  "sources": [
    {
      "url": "https://github.com/connollydavid/host-lint",
      "title": "connollydavid/host-lint (upstream of the local clone read at /opt/repo/agentic-mxl8628/tools/host-lint)",
      "publishedAt": "2026-06-22",
      "accessedAt": "2026-11-28",
      "quote": "VOCABULARY.md §6 \"Prose agentic tells (advisory): a token-free trope adaptation\"; README.md:5 \"Implements the detection rules from VOCABULARY.md\"; README.md:32 \"... (`--prose`, `--docs`) ... See VOCABULARY.md §6\". Read against the local clone."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T14:54:26.739Z",
  "updatedAt": "2026-11-28T15:16:24.547Z",
  "runId": "rr_mx0j706h"
}
---

## Claim
The rule source consulted by the `--docs` repo-wide prose lane is **VOCABULARY.md**, specifically §6 "Prose agentic tells (advisory): a token-free trope adaptation".

## Evidence (same repository)
README.md line 5: "An anti-slop linter that flags LLM-generated plan language bleeding into source code. Implements the detection rules from [VOCABULARY.md](VOCABULARY.md)."

README.md line 32 covers both prose modes and points at §6: "The engine lives in `host-grammar` and runs on titles and drafts (`--stdin`) and on documents (`--prose`, `--docs`); `--all` runs both the naming and the prose lane over the tracked-doc set ... See [VOCABULARY.md](VOCABULARY.md) §6."

VOCABULARY.md §6 opening: "Sections 1-5 catch *naming* tells. A second family is *prose* tells ... This is a token-free English adaptation of the trope catalog at tropes.fyi (Ossama): no model, no licensed lexicon, just public-domain phrases and explicit equations. It lives in `host-grammar`'s `tells` module and host-lint calls it. **Every prose tell is warn-tier (exit 3) - advisory, never blocking**."

§6 is normative and structured: a "Lexical layer (phrase rules)" table (`ai-diction`, `grandiose-noun`, `house-diction`, `magic-adverb`, `serves-as`, `filler-transition`, `signposted-conclusion`, `pedagogical-hook`, `decoration`), a "Structural layer (equations)" list (negative-parallelism, tricolon, anaphora, countdown, self-answered-question, listicle, ing-tail, false-range, punchy-fragments, bold-first-bullets), and a "Composite density" rule for `tell_score(text)`.

tests/property_tests.rs:546-547 makes the dependency explicit: "plan/0055: VOCABULARY.md is the rule source; its canonical term lists must equal the code consts, so the document cannot silently drift from what ships." The test reads `VOCABULARY.md` from the manifest dir and asserts its `flag:` and `warn:` canonical lines equal `FLAG_TERMS` and `WARN_ORDINAL_TERMS`.

## Layering, to avoid a common misread
- **VOCABULARY.md** = the rule source (what the tells are).
- **host-grammar `tells` module** = the engine host-lint calls to execute them; `run_docs` in src/lib.rs calls the prose scorer per document.
- **`LEXICON`** = a per-repo allowlist that masks sanctioned phrases before detection; it suppresses findings, it does not supply rules.
- **tropes.fyi** = the upstream catalog the §6 adaptation cites, not the file the lane reads.

## Limits
The parity test pins the *naming* lists (`flag:`/`warn:`); the §6 prose lists are not machine-asserted against constants by that test, so doc/code drift on the prose side is caught by fixtures rather than by that assertion. The provenance of `--docs` at v0.8.0 cites §6 as the prose ruleset; at tag v0.8.0 the §6 text still named only `--stdin` and `--prose` as modes, and `--docs` was added to that sentence in a later revision.

## Verifier audit (2026-11-28, run rr_mx0j706h)
Reopened and it entails the statement. `VOCABULARY.md:335` reads verbatim `## 6. Prose agentic tells (advisory): a token-free trope adaptation`. `VOCABULARY.md:337-343`: 'Sections 1–5 catch *naming* tells. A second family is *prose* tells … This is a token-free English adaptation of the trope catalog at tropes.fyi (Ossama) … It lives in `host-grammar`'s `tells` module and host-lint calls it. **Every prose tell is warn-tier (exit 3) — advisory, never blocking**'. §6 is the normative ruleset: `### Lexical layer (phrase rules)` (356), `### Structural layer (equations)` (391), `### Composite density` (407). README.md:32 is the pointer that binds the doc lanes to it: 'runs on titles and drafts (`--stdin`) and on documents (`--prose`, `--docs`); `--all` runs both the naming and the prose lane over the tracked-doc set … See [VOCABULARY.md](VOCABULARY.md) §6', and README.md:5 'Implements the detection rules from [VOCABULARY.md](VOCABULARY.md)'. Code path confirmed: `src/lib.rs:1530` `run_docs` → `scan_prose_text` (1351) → `host_grammar::scan_prose_markdown` (1365), `scan_prose_parallel` (1367), `tell_score*` (1429/1431); `Cargo.toml:17` pins host-grammar by rev. The competing candidates are excluded as the note says — README.md:122 shows LEXICON masks phrases 'before detection … before the host-grammar density engine as well' (supplies no rules), and §6 cites tropes.fyi only as the upstream catalog being adapted. `tests/property_tests.rs:546-547` 'plan/0055: VOCABULARY.md is the rule source; its canonical term lists must equal the code consts, so the document cannot silently drift from what ships' with assertions at 566-567 (flags: `flag:`/`warn:` vs FLAG_TERMS/WARN_ORDINAL_TERMS — naming only, as the note's Limits already state).

Two qualifications to carry, neither fatal: (1) 'consults' is normative, not runtime — nothing reads VOCABULARY.md at scan time; the rules ship compiled in host-grammar, and the file is their source of record. (2) §6's own mode sentence at HEAD (344-346) still lists only '(`--stdin` …)' and '(`--prose`)' and does not name `--docs`; the `--docs`→§6 binding rests on README:32 plus the shared `scan_prose_text` path, not on §6's wording. The note's own Limits section states the same.

## Verification appendix
Verifier re-read §6's heading verbatim ("## 6. Prose agentic tells (advisory): a token-free trope adaptation", VOCABULARY.md:335) with its normative structure — Lexical layer (356), Structural layer (391), Composite density (407) — and re-read README.md:5, :32, :122. Upgraded to `verified`: full entailment, and the three rival readings are excluded by the sources themselves (host-grammar is the engine, per §6:340-341 and Cargo.toml:17; LEXICON only masks, per README:122 "masked out of every line before detection"; tropes.fyi is the cited upstream catalog, §6:338-339).

Two qualifications that must travel with the claim:
1. **"Consults" is normative, not runtime.** Nothing reads `VOCABULARY.md` during a scan. `run_docs` (src/lib.rs:1530) → `scan_prose_text` (:1351) → `host_grammar::scan_prose_markdown` / `scan_prose_parallel` (:1365, :1367); the rules ship compiled into host-grammar. VOCABULARY.md is the document the rules are specified in and held parity against, not a file the lane opens.
2. **§6's own mode sentence does not name `--docs`** even at HEAD (:344-346 still lists only `--stdin` and `--prose`). The binding of `--docs` to §6 runs through README:32 ("on documents (`--prose`, `--docs`) ... See [VOCABULARY.md](VOCABULARY.md) §6") and the shared `scan_prose_text` code path, not through §6's wording.
