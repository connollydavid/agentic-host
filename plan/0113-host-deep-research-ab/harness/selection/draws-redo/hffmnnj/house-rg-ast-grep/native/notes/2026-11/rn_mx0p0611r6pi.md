---
{
  "id": "rn_mx0p0611r6pi",
  "title": "ast-grep silently skips files whose language cannot be inferred — the CLI returns zero syntax trees, with no text fallback",
  "kind": "finding",
  "summary": "In the ast-grep CLI source, `filter_file_rule` begins `let Some(lang) = SgLang::from_path(path) else { return Ok(smallvec![]) };`, so a file with no matching language (e.g. .txt/.rst/.adoc, or an extensionless file) yields zero parsed documents and no match — there is no byte/line fallback mode. The docs' `--inspect` flag exposes skipped-file counts/reasons.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ripgrep",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/src/utils/mod.rs",
      "title": "crates/cli/src/utils/mod.rs (main)",
      "accessedAt": "2026-11-28",
      "quote": "let Some(lang) = SgLang::from_path(path) else {\n    return Ok(smallvec![]);\n  };"
    },
    {
      "url": "https://ast-grep.github.io/reference/cli/scan.html",
      "title": "ast-grep docs — ast-grep scan",
      "accessedAt": "2026-11-28",
      "quote": "Show per-file/per-rule tracing information, including skipped file paths and `skipped=<reason>` (such as `emptyFile`, `fileTooLarge`, or `invalidUtf8`)."
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:37:05.413Z",
  "updatedAt": "2026-11-28T18:14:29.911Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary source: crates/cli/src/utils/mod.rs lines 146-166 (main, accessed 2026-11-28):
```
pub fn filter_file_rule(path: &Path, configs: &RuleCollection<SgLang>, trace: &ScanTrace) -> Result<SmallVec<[AstGrep; 1]>> {
  let Some(lang) = SgLang::from_path(path) else {
    return Ok(smallvec![]);
  };
  let file_content = read_file(path)?;
  let grep = lang.ast_grep(file_content);
```
`SgLang::from_path` (crates/cli/src/lang/mod.rs) tries user `languageGlobs`, then custom (dynamically loaded) languages, then built-ins — all extension-based; `SgLangErr::LanguageNotSupported` / crates/cli/src/utils/error_context.rs `UnrecognizableLanguage(lang)` renders as "Language `{lang}` is not supported" with hint "Please choose a built-in language or register a custom language in sgconfig.yml."

Also documented: skip reasons other than language, via `--inspect entity` (reference/cli/scan.md): "skipped file paths and `skipped=<reason>` (such as `emptyFile`, `fileTooLarge`, or `invalidUtf8`)" — the source `skip_reason()` in crates/cli/src/utils/inspect.rs returns exactly `emptyFile`, `fileTooLarge`, `invalidUtf8`, `notFound`, `permissionDenied`, `ioError`, `error`; read_file() errors on empty/oversize files. Note that unknown-language skip happens *before* read_file (returns an empty document list, not an error), so it is not one of those reason strings — it is invisible in `--inspect` output as a skip reason. ast-grep additionally requires valid UTF-8 (read_to_string), unlike ripgrep, which supports other encodings natively.

Interpretation for prose (mine, not the docs'): a repo-wide `ast-grep scan` over a docs tree silently ignores everything whose extension is not in the language registry, and reports no error.

Verifier(2026-11-28) QUOTE IS REAL AND AT THE CITED PATH. https://raw.githubusercontent.com/ast-grep/ast-grep/main/crates/cli/src/utils/mod.rs L146-153 reads verbatim: "pub fn filter_file_rule(\n  path: &Path,\n  configs: &RuleCollection<SgLang>,\n  trace: &ScanTrace,\n) -> Result<SmallVec<[AstGrep; 1]>> {\n  let Some(lang) = SgLang::from_path(path) else {\n    return Ok(smallvec![]);\n  };\n  let file_content = read_file(path)?;" — so an unrecognised language returns an empty document list BEFORE any read/parse, with no error and no byte/line fallback. UTF-8 requirement confirmed in the same file: read_file (L122) calls read_to_string(path) and maps oversized/empty to FileTooLarge/EmptyFile. Skip reasons: crates/cli/src/utils/inspect.rs fn skip_reason() yields exactly emptyFile, fileTooLarge, invalidUtf8, notFound, permissionDenied, ioError, error — there is NO language/unsupported-language reason, and inspect.rs prints `language={lang}` only for files that reached processing, so unknown-language files are invisible in --inspect. Language resolution order confirmed at crates/cli/src/lang/mod.rs L192-198: lang_globs::from_path(path).or_else(|| DynamicLang::from_path(path).map(Custom)).or_else(|| SupportLang::from_path(path).map(Builtin)) with the comment "respect user overriding like languageGlobs and custom lang". error_context.rs L193: UnrecognizableLanguage(lang) -> "Language `{lang}` is not supported" / hint "Please choose a built-in language or register a custom language in sgconfig.yml." (that path fires for an explicit --lang, not for the from_path skip). Docs string confirmed at website/reference/cli/scan.md L137. Decisive claim holds: ast-grep cannot scan a file it cannot assign a grammar to.
