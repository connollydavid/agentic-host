# ripgrep (rg) vs ast-grep (sg) for a Repository-Wide Prose Scan
### Deep-research report — web-search-deep protocol, 5 cycles, 16 workers, ~60 sources
**Date:** 2026-11-28 · **Method:** iterative parallel search (Phase 2), intermediate synthesis (Phase 3), four feedback-loop cycles (Phase 4), final synthesis with local empirical validation (Phase 5). Working artifacts: `01-plan.md`, `02-corpus-cycle1..4.md`, `03–05` synthesis/loop analyses, `experiment/RESULTS.md`.

---

## 1. Executive Summary (TL;DR)

**ripgrep** is a **Rust** program, dual-licensed **"Unlicense OR MIT"**, whose query language is **regular expressions** (the Rust `regex` crate engine, optional PCRE2) applied line-oriented to file bytes. **ast-grep** is a **Rust** program (built on the tree-sitter parsing framework), licensed **MIT**, whose query language is **structural patterns**: code-isomorphic patterns with `$META` variables plus YAML rule objects (`kind`, `inside`, `has`, …) evaluated over tree-sitter **syntax trees**. The tool that can express a syntax-tree query is **ast-grep** — that is its defining capability; ripgrep cannot and its maintainer has repeatedly kept structure-aware features out of scope. For a repository-wide **prose** scan specifically, ripgrep is the right default: prose is unstructured text, regex is the natural query language, and ripgrep benchmarks near the state of the art on multi-gigabyte prose corpora. ast-grep adds value on prose only when the prose lives in a grammar-covered format (Markdown is built-in; `.txt` is not) and the question is structural — "headings containing X", "TODO in prose but not in code fences".

---

## 2. Background / Context

The question asks to compare two CLI search tools for scanning the natural-language text of a repository (docs, notes, Markdown, txt), on four axes: implementation language, license, query language, and syntax-tree query capability.

Assumptions recorded up front (no clarifying questions permitted): "prose scan" = searching natural-language text files repo-wide; "ast-grep (sg)" = the Herrington Darkholme / `ast-grep` org project whose binary is historically `sg` (deprecated since 2026 in favor of `ast-grep`); facts verified from primary sources wherever possible.

Environment notes for the run: the `websearch` API was rate-limited (HTTP 429) essentially for the whole session; workers therefore relied on direct fetches of primary sources plus DuckDuckGo HTML / GitHub API / HN Algolia fallbacks — this biased the corpus toward official sources (a limitation, logged in §6). A local machine check (`rg 15.2.0`, downloaded `ast-grep 0.51.3`) let us add first-hand experiments.

**Currency snapshot (APIs, 2026-11-28):** ripgrep 16.0.0 (2026-11-22, 70,433 ★); ast-grep 0.51.3 (2026-11-16, 16,759 ★). Both `"language": "Rust"` per the GitHub API.

---

## 3. Key Findings (with evidence mapping)

**KF-1 — ripgrep is written in Rust.**
README: "ripgrep is written in Rust, so you'll need to grab a Rust installation"; `Cargo.toml`: `edition = "2024"`, `rust-version = "1.96"`; crates.io line counts: 11,316 of 11,745 code lines are Rust (the rest shell/zsh/fish completions); GitHub `language: Rust`. *(sources S1–S3)*

**KF-2 — ripgrep is dual-licensed "Unlicense OR MIT" — the user chooses either.**
`COPYING` (verbatim): "This project is dual-licensed under the Unlicense and MIT licenses. You may use this code under the terms of either license."; README: "Dual-licensed under MIT or the UNLICENSE"; `Cargo.toml`: `license = "Unlicense OR MIT"`; full `LICENSE-MIT` (© 2015 Andrew Gallant) and `UNLICENSE` (public-domain dedication) files present; FAQ explains the rationale and the policy that ripgrep only takes permissively-licensed dependencies. Caveat: GitHub's license *detector* shows only `Unlicense` for the repo; crates.io and distro packagers record the dual correctly (Repology: "MIT OR Unlicense" ×50, "Unlicense OR MIT" ×19, variants). *(S1–S4, S30)*

**KF-3 — ripgrep's query language is regular expressions; matching is line-oriented.**
rg(1): "rg - recursively search the current directory for lines matching a pattern"; "ripgrep uses Rust's regex engine by default… To a first approximation, Perl-like regexes without look-around or backreferences" (finite automata, linear-time); `-P/--pcre2` opt-in switches to PCRE2 for look-around/backreferences; GUIDE: "ripgrep behaves as if reading each file line by line"; `-U/--multiline` extends across lines; `-F` treats patterns as literal strings. Quantitatively: the man page (2,296 lines) mentions *regex* 68 times and *syntax tree / parse tree / AST* **0** times (local grep, `experiment/RESULTS.md` T11). *(S1–S3, S32)*

**KF-4 — ripgrep cannot express syntax-tree queries, by design.**
No AST/parse-tree/tree-sitter feature appears in README, GUIDE, FAQ, man page, or the issue tracker (GitHub search: `tree-sitter` → 0 results; discussions `structural` → "no matching discussions"). The closest on-record maintainer stance: issue **#3395** ("Add hierarchy-aware mode… useful for… Markdown") closed **not_planned** by BurntSushi: "**I don't think this is a good fit for ripgrep.** … It just expands the scope too much." Author's 2016 design/benchmark post never mentions structure. Note for precision: `ast` symbols inside ripgrep (`regex_syntax::ast`) are the **regex pattern's** internal syntax tree, not the searched file's — a common conflation to avoid. *(S2, S4–S7, S33)*

**KF-5 — ast-grep is written in Rust on top of tree-sitter.**
GitHub description: "⚡A CLI tool for code structural search, lint and rewriting. **Written in Rust**"; crates.io line counts: Rust 11,356 lines / 42 files — the only language; `Cargo.toml` pins `tree-sitter = "0.27.0"` (MIT C runtime + MIT Rust bindings); docs: "Written in Rust, ast-grep ensures efficient performance by utilizing full CPU cores"; PyPI classifiers: `Programming Language :: Rust`. In 2026 the project even rewrote tree-sitter's C core in Rust (+30% parse throughput, +22% end-to-end). *(S10–S14, S34)*

**KF-6 — ast-grep is MIT-licensed (© 2022 Herrington Darkholme).**
`LICENSE` verbatim MIT text; `Cargo.toml`: `license = "MIT"`; crates.io, GitHub API (`spdx_id: MIT`), npm `@ast-grep/cli` (MIT at 0.44.0/0.45.0/0.51.3), PyPI classifier `License :: OSI Approved :: MIT License`, and every Repology distro record that lists a license shows exactly `["MIT"]`. *(S10–S13, S30, S35)*

**KF-7 — ast-grep's query language is structural: patterns + YAML rules over syntax trees.**
Three layers, all official docs: (i) **pattern syntax** — "pattern code to construct AST tree and match that against target code"; meta-variables `$META` ("a wildcard… any single AST node… think of it as the regex dot `.`, except it is not textual"), `$$$` for zero-or-more nodes, repeated names acting as capture groups (`$A == $A` matches `a == a` but not `a == b`); (ii) **YAML rule objects** — "Rules are like CSS selectors… to filter AST nodes": atomic (`pattern`, `kind` = tree-sitter node type, `regex` = Rust-regex matched against a node's text, `nthChild`, `range`), relational (`inside`, `has`, `follows`, `precedes` with `stopBy`/`field`), composite (`all`, `any`, `not`, `matches`), plus `constraints`, `fix`, `severity`, `language` — run repo-wide via `ast-grep scan` with `sgconfig.yml`; (iii) underneath, **tree-sitter's own S-expression query language** ("patterns… match a certain set of nodes in a syntax tree") is what node-structure matching is built on. ast-grep is regex-*inclusive*, not regex-based: regex exists only as one atomic rule predicate. Docs nuance (honesty): "contrary to its name… searches and rewrites code based on **CST** patterns, instead of AST" — tree-sitter builds concrete syntax trees with error recovery; "syntax-tree query" remains the accurate plain-language description. *(S14–S21, S36)*

**KF-8 — ast-grep is the tool that can express a syntax-tree query; demonstrated both by docs and locally.**
`ast-grep run -p '# $TITLE' --lang markdown --debug-query ast` prints the compiled query as a node tree: `atx_heading → atx_h1_marker, MetaVar $TITLE` (T10). `--inspect`/`kind` rules can address `section` (which *nests* — `document → section → section …` per the grammar), `paragraph`, `inline`, `list_item`, `fenced_code_block`, `code_fence_content`, `atx_heading`, `block_quote`, `pipe_table` in Markdown. ripgrep offers nothing analogous (KF-4). *(S21–S24, S37, experiment log)*

**KF-9 — For prose: ripgrep is the natural default; ast-grep is structurally limited to grammar-covered formats.**
ripgrep: prose files are just bytes — searched by default regardless of extension, with built-in `-t markdown/md`, `-t rst`, `-t asciidoc`, `-t tex`, `-t textile`, `-t txt` file types (verified in `default_types.rs` and live `rg --type-list` on 15.2.0), `-z` decompression, and `--pre` preprocessing that "makes it possible to search virtually any kind of content that can be automatically converted to text" (PDF walkthrough, GUIDE). Its author benchmarked it on OpenSubtitles dialogue corpora — literal prose — with results like `rg 'Sherlock Holmes'` on 9.3 GB in 1.786 s (README's 13 GB table: 1.042 s; 83.5 M matches of `rg the` in 6.948 s). ast-grep: "ast-grep does not match patterns against the text directly… patterns you write must also be of valid syntax that can be compared with the code tree"; language is inferred from file extension; **Markdown is built-in** (`Markdown|markdown, md`) with active maintenance (outline markdown rules added 2026-08; markdown code-fence injection `expandoChar` fixed 2026-11, issue #3115), but **`.txt`/rst/asciidoc/org have no grammar wired**; empirically, `.txt` files simply never enter scanning (`--inspect summary → scannedFileCount=0`, T4). Workarounds exist (map `*.txt → markdown` via `languageGlobs` — verified working, T7; or load a plaintext tree-sitter grammar like `jbr/tree-sitter-plain`, MIT, v0.1.0, as a custom language), but they are hacks relative to rg's first-class behavior. Community guidance is unanimous on the boundary: "if the question is about a name or a string… rg, because **structural tools need a parser for each language and skip what they cannot parse**" (kindatechnical); "ast-grep is NOT regex… text-shaped → rg" (Nous Hermes skill); "Regex… works on files no grammar covers" (menuagentic). *(S2, S4, S5, S17, S24–S29, S31, S38–S43, experiment log)*

**KF-10 — Cost asymmetry, measured on this machine.**
On a synthetic 2,000-file / 18 MB Markdown corpus: `rg -c 'TODO'` finished in **0.015 s** wall; an ast-grep scan restricted to `kind: paragraph` (structurally excluding code fences, which rg cannot do) took **0.520 s** wall (~5.9 s CPU across cores) — ~35× wall-time slower, and matching different semantics (prose-node matches vs byte lines). ast-grep's own blog and design-space post concede "parsing" is the cost of precision; a third-party lesson echoes "parsing costs more than scanning bytes". *(S23, S26, S34, experiment T8)*

**KF-11 — Naming hygiene.**
`sg` was the original binary (2022); `ast-grep` was added in v0.5.0 (2023-05); `sg` became a compiled alias/proxy (v0.34.0, 2025-01); **`sg` is deprecated since v0.45.0** (PR #2843, 2026-07-23) — invoking it now prints "WARNING: `sg` is deprecated. Use `ast-grep` instead." (observed live on 0.51.3, T12) — with announced staged removal over 6–12 months. Config file remains `sgconfig.yml`. Docs quick-start still lists `sg`, a mild official inconsistency. *(S12, S44, S45)*

**KF-12 — The two tools share lineage and complement each other.**
ast-grep's official language-injection doc: "File Discovery: The CLI first discovers files on the disk via the venerable **ignore crate, the same library under ripgrep's hood**." Both are Rust, single static binaries, no index, parallel, gitignore-aware. ast-grep's own comparison page doesn't even list ripgrep (it benchmarks against Semgrep/GritQL/Comby/IntelliJ SSR) — the ecosystem treats them as different categories: "ripgrep answers 'where does this text appear?'; ast-grep answers 'where does this code shape appear?'" Third-party 2026 tables concur on both categorization and licensing (rg: "MIT or Unlicense"; sg: "MIT"). Corroborating research: arXiv:2605.15184 (May 2026) found grep-style lexical retrieval generally beating vector retrieval for agent memory/prose tasks across four harnesses — another signal that plain regex search remains the prose workhorse. *(S15, S27–S29, S31, S40–S43)*

---

## 4. Detailed Analysis

### 4.1 ripgrep deep-dive

**Identity.** "ripgrep (rg) is a line-oriented search tool that recursively searches the current directory for a regex pattern" — its own README's first sentence. Author: Andrew Gallant (BurntSushi); first crate publish 2016-09; 70.4k stars; 16.0.0 shipped six days before this report.

**Implementation.** Entirely Rust (KF-1), with the regex engine in the `rust-lang/regex` family (`regex`, `regex-syntax`, `regex-automata` — author-maintained), the `ignore` crate for filesystem walk (gitignore/hidden/binary filtering), `bstr` for byte-string handling, SIMD + finite-automata matching, memory-map heuristics, and default multi-threading. The FAQ's licensing section states a hard dependency policy: only permissive licenses, ever.

**Query language.** Pure regex. Default engine: Thompson-FT-ish finite automata — guaranteed O(m·n), no look-around, no backreferences, full Unicode (UTS#18 L1) always on; `-P` delegates to PCRE2 (backtracking, slower, opt-in per build feature; `--auto-hybrid-regex`/`--engine auto` fall back automatically); `-F` literal strings; `-U` multiline; capture-group templates in `--replace` output. Regex has *its own* internal AST inside the engine (parsed pattern structure) — this is never a view of the searched file, which is precisely why rg cannot answer structural questions about code or markup.

**Prose fit.** Prose = UTF-8 text files with no grammar requirement. rg's semantics ("match bytes/lines, print lines"), its benchmarks (whole OpenSubtitles corpus: KF-9), its doc-format file types (`markdown`/`rst`/`asciidoc`/`tex`/`txt`…), `-z` for compressed text, and `--pre` for PDFs/DOCX-via-pandoc make it a complete prose-scanning solution by itself. Automatic binary detection (NUL heuristic) protects against junk files; `-uuu` disables all filtering when needed.

**What it will not do.** Touch files (search-only; pipe to sed/fastmod), be POSIX-compatible, or understand structure — the last by explicit maintainer position (KF-4).

### 4.2 ast-grep deep-dive

**Identity.** "A CLI tool for code structural search, lint and rewriting. Written in Rust" — GitHub. Author: Herrington Darkholme; crate since 2022-07; 0.51.3 current. Positions itself as "an hybrid of grep, eslint and codemod" and "syntax-aware grep/sed".

**Implementation.** Rust workspace; core algorithm searches/replaces against trees produced by **tree-sitter** (pinned 0.27; C11 runtime with MIT Rust bindings; 2026: ast-grep maintains a Rust rewrite of the parser core with ABI compatibility and +22% end-to-end speed). Parallel scanning through the same `ignore` crate ripgrep uses; LSP, test runner, JSON output, interactive codemod, SARIF/GitHub formats.

**Query language.** Documented in three registers (KF-7): quick one-liners via `--pattern/-p` (code-isomorphic with meta-variables); durable checks via **YAML rule files** (`id`, `language`, `rule` object with atomic/relational/composite kinds, `constraints`, `fix`, `severity`, `files`/`ignores`) orchestrated by `sgconfig.yml` (`ruleDirs`, `utilDirs`, `languageGlobs`, `customLanguages`, experimental `languageInjections`); and programmatic APIs (Rust/JS/Python). Meta-variables bind **nodes**, not characters; matching is formatting-independent (whitespace/newlines/comments don't matter), and `kind`/`inside`/`has` traverse tree structure. Rules are "positive"/optimizable via node-kind ids; regex is demoted to a text predicate on node contents (Rust regex syntax).

**Prose fit.** Because matching is grammar-mediated: (a) Markdown is a supported language (aliases `md`/`markdown`), wired to `tree-sitter-md` (block grammar only — so headings/sections/paragraphs/lists/tables/code-blocks are queryable, but `emphasis`/`inline_link`/`code_span` are **not**, since the inline grammar isn't loaded — verified by rule-validation errors, §4.4); (b) `.txt` and most other prose formats (rst, adoc, org) have **no** wired grammar, so default scans silently ignore them (`scannedFileCount=0`), with documented escape hatches — `languageGlobs` remap or `customLanguages` dylib (e.g. jbr/tree-sitter-plain) — neither official-prose-grade; (c) patterns must be parseable snippets: prose sentences parse only as Markdown *content*, and FAQ's JSON-pair example shows how quickly "arbitrary text" fails without `context`+`selector`; (d) official AI-prompting doc even instructs agents to use text-only search "unless a plain-text search is explicitly requested".

**Syntax-tree queries — the decisive axis.** Fully supported, in every sense of the phrase: patterns compile to node-structure matchers (`--debug-query` shows the tree; internally aligned with tree-sitter's S-expression query language), and rules can demand ancestor/descendant/sibling relationships — expressible in ast-grep, literally inexpressible in ripgrep.

### 4.3 "Prose scan" decision analysis

| Query you want to ask repo-wide | Right tool | Why |
|---|---|---|
| "find every occurrence of 'kanatami' in all docs/notes (any text format)" | **rg** | Grammar-free; every file is text; `-t md -t rst` or none |
| "TODOs in prose but not inside code blocks of my Markdown" | **ast-grep** | Requires knowing which bytes are in a `fenced_code_block` (KF-10 demo) |
| "headings that mention a term; sections nested under H2 containing a list with X" | **ast-grep** | `kind: atx_heading`, `inside: {kind: section}` — structure queries (KF-8) |
| "regex: British vs American spellings, repeated words, emoji" | **rg** (`-P` if lookahead) | Pure text patterns; Unicode DFA engine; fastest |
| "case-insensitive phrase across line breaks in paragraphs" | rg `-U` / sg Markdown `paragraph` | rg cheaper; sg precise |
| "count docs mentioning X per directory; fuzzy names" | rg (+ugrep/rga for archives) | Neither tool indexes; rg is the lexical baseline |
| "mass rename inside headings/emphasis of Markdown; lint docs rules" | **ast-grep** | `--rewrite`/`fix`, severity, SARIF — it is also a codemod+linter |
| "search PDFs/DOCX prose" | rg `--pre pdftotext` (or rga/ugrep) | ast-grep has no document grammars here |

The 2026 community consensus is identical across independent sources (KF-12): start lexical (rg), escalate structural (ast-grep) — "they answer different questions".

### 4.4 Empirical validation (this machine, artifacts in `experiment/`)

Setup: `rg 15.2.0` (system) + downloaded `ast-grep 0.51.3` (Linux x64 release zip); fixture repo (`notes/house.txt`, `docs/spec.md`, `code/app.py`) + 2,000-file synthetic Markdown corpus.

* **T1** `rg -n TODO repo/` → matches in `.txt` **and** `.md`, including a TODO inside a code fence (text-level, structure-blind; exit 0).
* **T2** `sg scan` rule `kind: paragraph + has: {regex: TODO}` → matched the prose list-item only; the code-fence line was invisible to the rule — a syntax-tree-scoped prose query ripgrep cannot write.
* **T4** `sg run -p TODO repo/notes` → zero output, exit 0; `--inspect summary` → `scannedFileCount=0` — `.txt` never considered (extension→language mapping has no text entry).
* **T7** `sgconfig.yml` + `languageGlobs: markdown: ["*.txt"]` → same rule then flags the TODO in `house.txt` — documented workaround, empirically verified.
* **T9** Markdown kind probe (rules validated against the bundled grammar): valid & matched — `section(2)`, `atx_heading(2)`, `paragraph(3)`, `inline(5)`, `list_item(2)`, `fenced_code_block(1)`, `code_fence_content(1)`; invalid for ast-grep's wired grammar: `emphasis`, `strong_emphasis`, `code_span`, `link`, `inline_link`, `atx_h1_heading`, `heading` — corroborating the block-only-grammar finding from source code (`registry.rs` wires `tree_sitter_md::LANGUAGE` alone).
* **T10** `--debug-query ast` → pattern compiled to `atx_heading(atx_h1_marker #, MetaVar $TITLE)`.
* **T8** Timing: rg 0.015 s vs sg scan 0.520 s wall on 18 MB Markdown.
* **T12** `./sg --version` → "WARNING: `sg` is deprecated. Use `ast-grep` instead." (KF-11 live).

Caveats: single machine, one small corpus, toy patterns; rg 15.2.0 vs sg 0.51.3; times are orders-of-magnitude indications, not benchmarks.

---

## 5. Comparison / Evaluation Matrices

### 5.1 The four asked-for axes

| Axis | ripgrep (rg) | ast-grep (sg) |
|---|---|---|
| **Implementation language** | Rust (≈11.3k LoC; regex engine + `ignore` crate also Rust; links no C regex engine unless `-P` PCRE2 build) | Rust (≈11.4k LoC) driving tree-sitter (C runtime, MIT Rust bindings `tree-sitter = "0.27"`; project also maintains a Rust rewrite of the parser core) |
| **License** | **Dual: Unlicense OR MIT** (user's choice; COPYING + LICENSE-MIT © 2015 Gallant + UNLICENSE; permissive-deps-only policy) | **MIT** (© 2022 Herrington Darkholme; uniform across LICENSE/Cargo/crates.io/npm/PyPI/Repology) |
| **Query language** | Regular expressions — Rust `regex` crate syntax (DFA, Unicode, no look-around/backrefs) or PCRE2 via `-P`; `-F` literals; `-U` multiline | Structural: pattern syntax (`$META`, `$$$`, capture/reuse, `$$UNNAMED`, pattern objects `context`/`selector`/`strictness`) + YAML rule objects (atomic `pattern`/`kind`/`regex`/`nthChild`/`range`; relational `inside`/`has`/`follows`/`precedes`; composite `all`/`any`/`not`/`matches`; `constraints`) + `sgconfig.yml`; tree-sitter S-expression queries underneath; regex only as a node-text predicate |
| **Syntax-tree query?** | **No** — line/byte-oriented regex only; structural features explicitly out of scope (issue #3395 not_planned; 0 AST mentions in man page vs 68 regex) | **Yes** — the defining feature; "matching AST nodes instead of text"; empirically compiled node-tree queries (T9/T10); technically over tree-sitter **CSTs** with smart trivial-node skipping |

### 5.2 Prose-scan working properties

| Property | ripgrep | ast-grep |
|---|---|---|
| Plain `.txt` prose repo-wide | ✅ default (searched even unfiltered; `-t txt` type) | ❌ no grammar; scannedFileCount=0; workarounds: languageGlobs remap / custom plaintext dylib (jbr/tree-sitter-plain, MIT, v0.1.0) |
| Markdown | ✅ text-level (`-t markdown/md`) | ✅ structural (section/atx_heading/paragraph/list/tables/code blocks); inline spans (emphasis/links) NOT queryable (block grammar only wired); active 2026 fixes (#2912 outline, #3115 injection) |
| rst / asciidoc / tex / docx / PDF | ✅ types / `-z` / `--pre pdftotext` | ❌ no grammars wired (rst/adoc/org absent) |
| Binary detection & gitignore | ✅ built-in (`ignore` crate) | ✅ (same `ignore` crate) |
| Speed on prose bytes | ~GB/s class; OpenSubtitles 9.3–13 GB benchmarks (1.0–1.8 s literals) | pays full parse cost (T8: ~35× wall here) — precision, not throughput |
| Rewrite/replace | ❌ output-only `--replace`; never touches files | ✅ `--rewrite`/`fix`, interactive codemod, lint severities, SARIF |
| Multi-file rules-as-code | patterns via `-f` files | `scan` + rule repo + tests + utils |
| Command naming | `rg` stable forever | `sg` deprecated 2026 (v0.45.0+ warns); use `ast-grep`; config still `sgconfig.yml` |
| Ecosystem positioning | lexical layer default (agents, docs scans) | structural layer ("syntax-aware grep/sed") |

---

## 6. Gaps and Limitations of This Research

* **Organic web search unavailable**: `websearch` returned HTTP 429 in every one of ~15 attempts across all workers and the orchestrator. Community material was obtained via DuckDuckGo HTML, GitHub/HN/registry APIs, and known-URL fetches — solid but likely incomplete SERP coverage; ranking-based corroboration absent.
* **Negative claims are absence-based**: "ripgrep cannot do AST queries" is proven by exhaustive absence (docs/man/tracker/issue #3395) + category definition, not a doc sentence "ripgrep has no AST mode" (none exists to quote). Same for "ast-grep skips .txt": inferred from extension-only language mapping + `--inspect` output; no doc says it in words.
* **Benchmarks**: no published head-to-head rg-vs-sg *prose* benchmark exists (xerj explicitly disclaims running one); T8 numbers are single-run, local, toy-corpus.
* **Fetch misses**: arXiv 2605.15184 full-text tables (abstract only); `blog.burntsushi.net/regex/` doesn't exist (actual post: `/regex-internals/`); plainlang/jbr tree-sitter-plain repos have no LICENSE *file* (MIT per README/lib.rs); some 403s on Reddit (blocked) and proxy-glitch URLs.
* **Version drift risk**: star counts, versions, `txt` file-type novelty are point-in-time (2026-11-28); ast-grep's staged `sg` removal will change §KF-11 within a year; GitHub's single-license display for dual-licensed rg repos persists.
* **Vendor-bias watch**: three third-party comparison pages (xerj, agentmako, ceaksan) sell adjacent products; their claims were used only where corroborated by primary sources.

---

## 7. Recommendations

1. **For the stated task — repository-wide prose scan — use ripgrep.** `rg -n 'pattern' -t md -t rst -t txt` (or no `-t` for everything); `-U` for cross-line phrases; `-P` when lookahead is worth the slowdown; `--pre pdftotext`/`-z` when the prose hides in PDFs/gz; `--type-add` for bespoke extensions. Nothing about prose needs a parser rg doesn't have — because it needs no parser.
2. **Reach for ast-grep on prose only for structural/markup questions** in Markdown: prose-vs-code-block scoping, heading/section queries, link/table/lint rules, deterministic repo-wide rewrites (`--rewrite`). Write rules as YAML with `language: markdown` + `kind:`/`inside:`/`has:`; validate kinds in the playground since the wired grammar is block-only (no `emphasis`/`link` kinds).
3. **Don't force `.txt` into ast-grep**; if structuring plain-text prose is genuinely required, `languageGlobs: markdown: ["*.txt"]` works (verified) or load a plaintext grammar via `customLanguages` (trust-prompt required since 0.50.0) — but treat both as exotic.
4. **Adopt naming hygiene now**: scripts should call `ast-grep` (not `sg`) — `sg` prints deprecation warnings since 0.45.0 and is scheduled for staged removal; `sgconfig.yml` remains the config filename.
5. **Keep both tools installed.** They are complementary layers sharing the same filesystem-walk library; the consensus agent workflow is rg-first, ast-grep-escalate.

---

## 8. Source List (primary → corroborating; all fetched 2026-11-28 unless noted)

**ripgrep project (official).** S1 README: github.com/BurntSushi/ripgrep (+ raw README.md) · S2 GUIDE.md, FAQ.md (raw master) · S3 Cargo.toml, COPYING, LICENSE-MIT, UNLICENSE (raw master); crates.io/api/v1/crates/ripgrep · S4 issue #3395 + owner comment; GitHub issue/discussion searches (`tree-sitter`→0, `semgrep`→0) · S5 blog.burntsushi.net/ripgrep/ (2016 benchmarks incl. OpenSubtitles prose) · S6 burntsushi.net/regex-internals/ (2023) · S7 default_types.rs (master + tag 14.1.1: markdown/rst/asciidoc/tex/txt) · S32 rg(1) man page (man.archlinux.org/man/rg.1; local count T11) · S33 docs.rs/regex · runtime `rg --type-list` on rg 15.2.0 (local).

**ast-grep project (official).** S10 github.com/ast-grep/ast-grep + api.github.com (language/license/topics) · S11 LICENSE, root Cargo.toml, crates/cli/Cargo.toml, CHANGELOG.md, crates/cli/src/bin/alias.rs, crates/language/Cargo.toml, crates/language/src/registry.rs, crates/language/src/markdown.rs (raw main) · S12 crates.io/api/v1/crates/ast-grep · S13 npm registry @ast-grep/cli (0.44/0.45/0.51.3 all MIT); PyPI ast-grep-cli JSON · S14 ast-grep.github.io homepage + /guide/introduction.md · S15 /advanced/language-injection.md ("ignore crate, the same library under ripgrep's hood") · S16 /guide/pattern-syntax · /guide/quick-start · /guide/rule-config (+atomic/relational/composite/utility) · /reference/rule · /reference/yaml · /reference/sgconfig · /guide/scan-project · /reference/cli/run · /reference/cli/scan · /cheatsheet/rule · S17 /reference/languages (Markdown row; no txt) · S18 /advanced/core-concepts (CST note; structural-vs-textual) · S19 /advanced/pattern-parse · S20 /advanced/faq · /advanced/how-ast-grep-works · S21 /advanced/tool-comparison (no rg section) · S22 /blog/tree-sitter-rust-rewrite (+ /blog/code-search-design-space) · S23 /advanced/custom-language · /guide/project/project-config · S24 sitemap.xml (catalog: no markdown pages) · S36 tree-sitter.github.io (intro + queries/1-syntax.html) · S37 tree-sitter-grammars/tree-sitter-markdown v0.5.3 node-types.json (block+inline), grammar.js, README; crates.io tree-sitter · S38 issue #3115 (+maintainer fix), #2911/PR #2912, #2909, #2990 · S44 issue #56 (naming thread, dated quotes) · S45 PR #2843 + releases page (0.45.0, 0.51.x) · S31 ast-grep prompting.md.

**Community / third-party.** S25 xerj.org/compare/ast-grep-vs-ripgrep-vs-ugrep (2026-11-22) · S26 kindatechnical.com structural-search lesson ("skip what they cannot parse") · S27 ceaksan.com code-search layers (2026-05-19) · S28 menuagentic.com rg-vs-sg-vs-zoekt-vs-semgrep (2026-11-12) · S29 agentmako.drhalto.com grep/rg/sg essay (2026-04-26) · S30 repology.org projects ripgrep/ast-grep + API licenses · S34 HN threads 38590984, 2026-07 rewrite story (Algolia API) · S35 lib.rs/crates/tree-sitter-plain (jbr) + plainlang/tree-sitter-plain README/node-types · S39 iepathos.github.io ripgrep manual-filtering mirror · S40 Hermes agent ast-grep skill doc (Nous) · S41 netresearch/file-search-skill README+references · S42 DDG HTML SERPs (raw snippets, logged) · S43 arXiv:2605.15184 abs + export API ("grep generally yields higher accuracy", LongMemEval caveat).

**Local.** experiment/RESULTS.md T1–T12 (rg 15.2.0 + ast-grep 0.51.3 binaries).

---

## 9. Appendix — Queries executed per cycle

*Cycle 1 (Phase 2, 5 workers):* ripgrep Rust implementation license MIT Unlicense GitHub · ripgrep regex syntax features regex crate PCRE2 docs · ast-grep Rust tree-sitter license MIT GitHub · ast-grep pattern syntax query language tree-sitter YAML rule docs · ripgrep vs ast-grep comparison text vs AST structural search repository.
*Cycle 2 (4):* ast-grep prose/.txt/Markdown scan behavior (CLI/custom-language/language-injection/catalog/languages) · BurntSushi positioning (blog, COPYING, issue trackers, FAQ) · tree-sitter-rust-rewrite blog + npm/PyPI/Repology/crates.io license fields · community prose guidance (DDG: rg markdown prose; sg txt unsupported; +agentmako/kindatechnical/hermes/netresearch fetches; GitHub API issue scans).
*Cycle 3 (3):* ast-grep→tree-sitter-md dependency chain + markdown grammar node-types (block/inline, version diff) · ripgrep default_types.rs/GUIDE file-types+preprocessor/FAQ -z · sgconfig languageGlobs semantics + comparison-page URL resolution + "tree-sitter plain text grammar" survey. *(+ orchestrator empirical T1–T10)*
*Cycle 4 (3):* arXiv 2605.15184 verification + language-injection re-confirm · tree-sitter-plain disambiguation + prompting.md · sg naming history (CHANGELOG, PR #2843, issue #56, alias.rs, quick-start). *(+ T11 man-page count, T12 live sg warning)*
*Cycle 5 (1):* GitHub releases/repo APIs, repology API licenses, crates.io, npm version-license sweep.
*websearch tool:* 15+ attempts, ~all HTTP 429 (limitation §6).

---

### Direct answer, one paragraph

For a repository-wide prose scan: **ripgrep** — implemented in **Rust**, dual-licensed **Unlicense OR MIT**, querying with **regular expressions** (Rust `regex` engine, optional PCRE2) line-by-line, **cannot** express syntax-tree queries. **ast-grep** — implemented in **Rust** on tree-sitter, **MIT**-licensed, querying with **structural patterns/YAML rules over syntax trees** (regex only as a node-text predicate) — **is the one that can express a syntax-tree query**. Use ripgrep for prose itself; use ast-grep when the prose lives in Markdown and the question is about document structure.
