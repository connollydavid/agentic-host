---
{
  "id": "rn_mx0pfmd7dmu4",
  "title": "Direct test: ast-grep 0.51.3 has no plain-text parser — `--lang text` errors and .txt files never match",
  "kind": "finding",
  "summary": "Running the official ast-grep 0.51.3 Linux binary on 2026-11-28, `--lang text` and `--lang plaintext` are rejected with \"text is not supported!\"/\"plaintext is not supported!\", and a .txt prose file produced no matches either with an inline pattern or with a scan rule. Plain-text prose therefore cannot be searched by ast-grep at all; Markdown (`markdown`/`md`) is accepted.",
  "topics": [
    "dev-tools/ast-grep",
    "dev-tools/code-search"
  ],
  "sources": [
    {
      "url": "https://github.com/ast-grep/ast-grep/releases/download/0.51.3/app-x86_64-unknown-linux-gnu.zip",
      "title": "ast-grep 0.51.3 release binary (app-x86_64-unknown-linux-gnu.zip)",
      "publishedAt": "2026-11-16",
      "accessedAt": "2026-11-28"
    }
  ],
  "confidence": "checked",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T17:49:06.427Z",
  "updatedAt": "2026-11-28T18:07:37.093Z",
  "runId": "rr_mx0o5rdp"
}
---

## Kind / status
fact — supported by direct execution of the official binary (primary observation, not a doc snippet).

## Method
Downloaded `app-x86_64-unknown-linux-gnu.zip` from the ast-grep 0.51.3 release (`https://github.com/ast-grep/ast-grep/releases/download/0.51.3/app-x86_64-unknown-linux-gnu.zip`), unpacked `ast-grep` and `sg`, ran them on a scratch tree `/tmp/opencode/rg-sg-demo` containing `docs/CHANGELOG.md` (Markdown prose), `notes.txt` (plain prose: "deprecation notice for legacy paths"), and `main.go` (prose in a `//` comment).

## Observed output
```
$ ast-grep --version   ->  ast-grep 0.51.3
$ ast-grep run --lang text -p 'a' notes.txt
error: invalid value 'text' for '--lang <LANG>': text is not supported!
$ ast-grep run --lang plaintext -p 'a' notes.txt
error: invalid value 'plaintext' for '--lang <LANG>': plaintext is not supported!
$ ast-grep run -p 'deprecation' notes.txt          -> (no output, no match)
$ ast-grep scan --rule rules/prose.yml notes.txt   -> (no output, no match; rule language: markdown)
``
`--lang markdown` and `--lang md` are both accepted (no error). `--lang rst` and `--lang asciidoc` are not in the accepted set either.

## Reasoning beyond the observation (labelled inference)
Because matching requires parsing the file into a tree-sitter tree, and no parser exists for plain text, reStructuredText, or AsciiDoc, prose in those formats is unreachable. Files of unrecognized language are not matched (no output rather than an error), so the failure is silent: a repo-wide `ast-grep scan` appears to succeed while every .txt file is effectively invisible.

## Limits
One x86_64-linux build of 0.51.3 on one machine. Extension-based language inference means a `.txt` file could be matched only by forcing `--lang markdown`, which would parse it as Markdown — not as prose. A separate researcher note (rn_mx0oldx0r2gv) reaches the same conclusion from the docs' Language List; this note is the independent primary-observation route.

Verifier(2026-11-28) NOT INDEPENDENTLY VERIFIED — blocked: the verifier has no shell/binary execution in this environment and cannot rerun the 0.51.3 build, so the exact error strings ("text is not supported!", "plaintext is not supported!") and the silent no-match on .txt remain the coordinator's primary observation. Doc-level consistency only: website/reference/languages.md's 28-row table contains no text/txt/plaintext/rst/asciidoc entry, which is consistent with (but does not establish) the runtime rejection. Do not upgrade this note to verified.
