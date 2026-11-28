# host-lint `--docs`: which release, and which rule source

**Answer: host-lint v0.8.0 introduced the `--docs` repo-wide prose lane, and that lane
consults the rules defined in the repository's `VOCABULARY.md` — specifically its
§6, "Prose agentic tells (advisory)", the token-free adaptation of the tropes.fyi
catalog that is implemented in the `host-grammar` crate.**

## The release

The project is [`connollydavid/host-lint`](https://github.com/connollydavid/host-lint),
an "Anti-slop linter: detects phase-synonym agentic tells in commit messages, headers, and comments. Rust CLI + agent skill."
(source: https://api.github.com/search/repositories?q=host-lint&per_page=20, repo result `connollydavid/host-lint`, `description` field).

The GitHub release `v0.8.0` exists, tagged on `main` and published 2026-06-21
(source: https://api.github.com/repos/connollydavid/host-lint/releases/tags/v0.8.0, release metadata `tag_name`/`name` fields).
The release body itself is only the auto-generated "**Full Changelog**: https://github.com/connollydavid/host-lint/compare/v0.7.0...v0.8.0" line,
so the authoritative statement of what the release introduced is the release commit it points at
(source: https://api.github.com/repos/connollydavid/host-lint/releases/tags/v0.8.0, `body` field).

In the GitHub compare of `v0.7.0...v0.8.0`, the release commit
[`e652ffc`](https://github.com/connollydavid/host-lint/commit/e652ffc3fb517ad1bf185e73a6d4a050d8365c7f) is titled, verbatim:
"host-lint 0.8.0: --docs repo-wide prose lane, plus located, fix-hinted, tiered output"
(source: https://api.github.com/repos/connollydavid/host-lint/compare/v0.7.0...v0.8.0, JSON `commits[1].commit.message`, first line).
The same commit message explains the lane: "D1 (plan/0030): a single --docs mode walks authored markdown only (git ls-files, honors .host-lintignore, skips code/symlinks), the counterpart to the naming --all."
(source: https://api.github.com/repos/connollydavid/host-lint/compare/v0.7.0...v0.8.0, `commits[1].commit.message`).
The commit's `src/main.rs` diff confirms this is where the flag first lands: the added hunk contains the comment "// `--docs` is the repo-wide prose lane — the counterpart to the naming `--all`." plus the new `run_docs()` function and the `"--docs" => docs_flag = true` argument parse, and bumps `Cargo.toml` from `version = "0.7.0"` to `version = "0.8.0"`.
(source: https://api.github.com/repos/connollydavid/host-lint/compare/v0.7.0...v0.8.0, `files[]` entries for `src/main.rs` and `Cargo.toml`).
The v0.8.0 tree's `test-integration.sh` adds a test section whose header reads "--- --docs: repo-wide prose lane (markdown only, honors .host-lintignore) ---".
(source: https://api.github.com/repos/connollydavid/host-lint/compare/v0.7.0...v0.8.0, `files[]` patch for `test-integration.sh`).

## The rule source

The current README states the linter "Implements the detection rules from [VOCABULARY.md](VOCABULARY.md)."
(source: https://raw.githubusercontent.com/connollydavid/host-lint/main/README.md, opening section).
For the prose family specifically, it says the engine "runs on titles and drafts (`--stdin`) and on documents (`--prose`, `--docs`)" and directs the reader: "See [VOCABULARY.md](VOCABULARY.md) §6."
(source: https://raw.githubusercontent.com/connollydavid/host-lint/main/README.md, "What It Detects" section, prose agentic tells paragraph).
`VOCABULARY.md` is a file at the repository root, alongside `README.md` and `SKILL.md`.
(source: https://api.github.com/repos/connollydavid/host-lint/contents/, root listing entry `"name":"VOCABULARY.md"`).

The section the prose lane consults is `VOCABULARY.md` §6, headed "## 6. Prose agentic tells (advisory): a token-free trope adaptation".
(source: https://raw.githubusercontent.com/connollydavid/host-lint/main/VOCABULARY.md, section 6 heading).
That section describes itself as "a token-free English adaptation of the trope catalog at tropes.fyi (Ossama): no model, no licensed lexicon, just public-domain phrases and explicit equations. It lives in `host-grammar`'s `tells` module and host-lint calls it."
(source: https://raw.githubusercontent.com/connollydavid/host-lint/main/VOCABULARY.md, section 6 opening paragraph).
The v0.8.0 code backs this up: `run_docs()` feeds each tracked `.md` file into `scan_prose_text`, which calls the `host_grammar` prose engine and carries per-tell `cite` strings like "tropes.fyi: many devices together".
(source: https://api.github.com/repos/connollydavid/host-lint/compare/v0.7.0...v0.8.0, `files[]` patches for `src/main.rs` and `src/lib.rs`).

## Summary

| Question | Answer |
|---|---|
| Release that introduced the `--docs` repo-wide prose lane | **v0.8.0** (2026-06-21, release commit `e652ffc`, "host-lint 0.8.0: --docs repo-wide prose lane…") |
| Rule source the lane consults | **`VOCABULARY.md`** — §6 "Prose agentic tells (advisory)", a token-free adaptation of the tropes.fyi catalog implemented in the `host-grammar` crate |
