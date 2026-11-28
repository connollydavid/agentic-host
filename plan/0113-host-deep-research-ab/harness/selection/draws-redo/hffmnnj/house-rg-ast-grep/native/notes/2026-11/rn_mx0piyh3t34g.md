---
{
  "id": "rn_mx0piyh3t34g",
  "title": "ast-grep's documented text-ish escape hatches all still require a language: --strictness template, kind+regex rules, --lang forcing, languageGlobs/custom languages; stdin refuses without a language",
  "kind": "finding",
  "summary": "ast-grep's own CLI docs offer `--strictness template` (\"Similar to smart but match text only, node kinds are ignored\"), `-k/--kind` with regex rules, `-l/--lang` forcing, and `languageGlobs`/custom-language registration — but every one operates inside a parsed tree, and `--stdin` fails outright with \"Language must be specified for code from StdIn.\"",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ripgrep",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://ast-grep.github.io/reference/cli/run.html",
      "title": "ast-grep docs — ast-grep run",
      "accessedAt": "2026-11-28",
      "quote": "template: Similar to smart but match text only, node kinds are ignored"
    },
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/src/utils/error_context.rs",
      "title": "crates/cli/src/utils/error_context.rs (main)",
      "accessedAt": "2026-11-28",
      "quote": "Language must be specified for code from StdIn."
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:51:42.087Z",
  "updatedAt": "2026-11-28T18:14:29.917Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary sources (live docs + source, accessed 2026-11-28):
- reference/cli/run.md, `--strictness <STRICTNESS>` values: "**template**: Similar to smart but match text only, node kinds are ignored" (default: smart). This is the closest documented thing to text matching, but it is a pattern-matching algorithm setting applied to a parsed file, not a byte/line search mode. Also `-k, --kind <KIND>`: "AST kind to match. `kind` accepts a single tree-sitter node kind or an ESQuery-style selector."
- advanced/faq.md documents regex on matched nodes as the standard workaround for textual constraints: "The workaround is using `constraints` in YAML rule and `regex` rule" with example `pattern: $HOOK($$$ARGS)` / `constraints: HOOK: { regex: '^use' }`; the FAQ also documents the pattern object `context`/`selector` trick when a fragment is not valid standalone code — i.e. you must supply code context for the parser.
- reference/cli/run.md, `-l, --lang <LANG>`: "The language of the pattern. For full language list, visit https://ast-grep.github.io/reference/languages" — forcing a language is documented, and the language list page adds: "You can use languageGlobs to customize languages' extension mapping." The advanced/custom-language page allows registering your own grammar (`--custom-languages allow|trust`).
- crates/cli/src/utils/error_context.rs: `LanguageNotSpecified => Self::new("Language must be specified for code from StdIn.", "Please use `--lang` to specify the code language.")` and `UnrecognizableLanguage(lang) => format!("Language `{lang}` is not supported")` with hint "Please choose a built-in language or register a custom language in sgconfig.yml."
So: to scan a .txt or .rst file you must map its extension onto some existing grammar (e.g. markdown) or load a custom one; the docs describe no plain-text mode. Inference (mine): for prose, these hatches convert text files into pseudo-code with a mismatched grammar rather than enabling text search.

Verifier(2026-11-28) every quoted string re-found. website/reference/cli/run.md L61-71 `--strictness <STRICTNESS>` value list includes verbatim: "- **template**:  Similar to smart but match text only, node kinds are ignored" (and cst/smart/ast/signature siblings) — it is a pattern-matching strictness knob over a parsed tree, not a text mode; run.md L55-59 `-k, --kind <KIND>`: "`kind` accepts a single tree-sitter node kind or an ESQuery-style selector"; run.md L35 `-l, --lang <LANG>`: "The language of the pattern. For full language list, visit .../reference/languages". Error string confirmed verbatim in crates/cli/src/utils/error_context.rs L223-226: LanguageNotSpecified => Self::new("Language must be specified for code from StdIn.", "Please use `--lang` to specify the code language.", TOOL_OVERVIEW). regex/constraints-as-node-scoped confirmed independently (reference/rule.md: a `regex` rule "is not positive because it can match a node of any kind when the regex finds a match anywhere in the node's full text"; advanced/faq.md workaround "using `constraints` in YAML rule and `regex` rule" with `pattern: $HOOK($$$ARGS)`). languageGlobs override (languages.md L44) and scan.md's `--custom-languages <CUSTOM_LANGUAGES>` option confirm the only documented escape hatches remap extensions onto existing grammars or load a custom one. The 'no plain-text mode' part remains an absence finding, but it is absence across the complete CLI option surface I enumerated, plus a hard error for the one input path (stdin) that has no extension.
