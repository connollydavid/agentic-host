---
{
  "id": "rn_mx0piyh3lb0f",
  "title": "ast-grep's documented repo-wide workflow is rule-file driven (scan --rule/--inline-rules, --globs, -i interactive rewrite, --json stream) and its -l means --lang, not files-with-matches",
  "kind": "finding",
  "summary": "`ast-grep scan` documents \"Scan the codebase with the single rule located at the path RULE_FILE\" plus `--inline-rules`, `--globs` (\"always overrides any other ignore logic\"), `--no-ignore`, `-i/--interactive` (\"code rewrite only happens inside a session\"), `-U/--update-all`, `--json=stream` for pipelines and `--inspect` for skip counts; on `run`/`scan` `-l` is `--lang`, so there is no documented files-with-matches flag.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ripgrep",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://ast-grep.github.io/reference/cli/scan.html",
      "title": "ast-grep docs — ast-grep scan",
      "accessedAt": "2026-11-28",
      "quote": "Scan and rewrite code by configuration."
    },
    {
      "url": "https://ast-grep.github.io/advanced/tool-comparison.html",
      "title": "ast-grep docs — Comparison With Other Frameworks",
      "accessedAt": "2026-11-28",
      "quote": "It is language aware. It uses tree-sitter, a real parser, to parse the code into ASTs, which enables more precise and accurate matching and fixing."
    }
  ],
  "confidence": "checked",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:51:42.087Z",
  "updatedAt": "2026-11-28T18:14:29.920Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary sources: https://ast-grep.github.io/reference/cli/scan.html and /reference/cli/run.html (accessed 2026-11-28). Verbatim key lines:
- scan: "Scan and rewrite code by configuration."; `-r, --rule <RULE_FILE>` "Scan the codebase with the single rule located at the path RULE_FILE. This flags conflicts with --config. It is useful to run single rule without project setup."; `--inline-rules <RULE_TEXT>` "Scan the codebase with a rule defined by the provided RULE_TEXT... You can run multiple rules by separating them with `---`"; `--filter <REGEX>` selects rules by id.
- Both commands: `--no-ignore <FILE_TYPE>` "Do not respect hidden file system or ignore files (.gitignore, .ignore, etc.)" and `--globs <GLOBS>` "Include or exclude files and directories for searching that match the given glob. This always overrides any other ignore logic... Precede a glob with a `!` to exclude it." NOTE: the brief asked about `--include`; the current docs name the flag `--globs`. `-l` is documented as `--lang <LANG>` ("The language of the pattern"), NOT files-with-matches, and `run`'s exit codes are "0: at least one line matches / 1: no matches found" (scan: "1: if at least one rule matches (if severity setted to error)").
- Rewriting: `-i, --interactive` "Start interactive edit session. You can confirm the code change and apply it to files selectively, or you can open text editor to tweak the matched code. Note that code rewrite only happens inside a session."; `-U, --update-all` "Apply all rewrite without confirmation if true". Unlike ripgrep (FAQ: "ripgrep is a search tool that will never touch your files"), ast-grep edits files in place.
- Machine output: `--json[=<STYLE>]` with "stream: Prints each match as a separate JSON object, followed by a newline character. This is useful for streaming the output to other programs"; conflicts with interactive. scan adds `--format github|sarif`, `-A/-B/-C` context, `--inspect summary|entity`.
- advanced/tool-comparison.md (maintainer's own page, "based on the author's personal experience and opinion"): ast-grep "is language aware. It uses tree-sitter, a real parser, to parse the code into ASTs, which enables more precise and accurate matching and fixing" and "It uses [ignore] to do multi-thread processing" — the same `ignore` crate family that powers ripgrep's traversal, so gitignore-respecting recursion is shared; the difference is what happens after a file is selected.

Verifier(2026-11-28) most quotes verified verbatim at website/reference/cli/scan.md: `-r, --rule <RULE_FILE>`, `--inline-rules <RULE_TEXT>` ("...separating them with `---`", incompatible with --rule), `--filter <REGEX>`, `--no-ignore <FILE_TYPE>`, `--globs <GLOBS>` L88 "...This always overrides any other ignore logic...Precede a glob with a `!` to exclude it", `-i, --interactive` L95 "Note that code rewrite only happens inside a session.", `-U, --update-all`, `--json[=<STYLE>]` L116 "stream:  Prints each match as a separate JSON object, followed by a newline character...", `--inspect` L137, `--format` L142-144 "Supported formats: GitHub Action, SARIF... [possible values: github, sarif]". `--include` is absent from the scan options list (there IS `--include-metadata`), matching the coordinator's binary observation. Tool-comparison quotes are genuine maintainer text: website/advanced/tool-comparison.md opens ":::danger Disclaimer This comparison is based on the author's personal experience and opinion, which may not be accurate or comprehensive" (undated page) and under "## ast-grep" says "It uses [ignore](https://docs.rs/ignore/latest/ignore/) to do multi-thread processing, which makes it utilize all your CPU cores" and "It is language aware. It uses tree-sitter, a real parser, to parse the code into ASTs..."; the Comby section really says "It can handle any language and file format, including non-code files like JSON or Markdown" — i.e. the non-code contrast is the author's own framing, keep it labelled as opinion. ONE MATERIAL ERROR: the summary's "on `run`/`scan` `-l` is `--lang`" is wrong for scan. The scan page's full option headings contain NO --lang/-l (scan is language-agnostic because each rule carries its own `language:`), and in the aggregated reference/cli.md the three `-l --lang` rows belong to `ast-grep run` (L59), `ast-grep outline` (L102) and the scaffolding `new` command (L216). Correct scope: -l/--lang exists on run (and outline); scan has no language flag. The operative point is unaffected — ast-grep documents no files-with-matches flag, so there is no `-l` analogue of `rg -l`.
