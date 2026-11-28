---
{
  "id": "rn_mx0p3l31xbx7",
  "title": "ripgrep's docs aim its features at arbitrary text files: file-type filtering, multiline matching, non-UTF-8 encodings, compressed input, preprocessing",
  "kind": "finding",
  "summary": "ripgrep's README/FAQ document type filtering (`rg -tpy foo`, extensible), `-U/--multiline`, `-E/--encoding` for UTF-16/latin-1/GBK/EUC-JP/Shift_JIS, `-z/--search-zip`, preprocessing filters, and `-l`-style path output — all file-oriented rather than language-oriented features.",
  "topics": [
    "dev-tools/code-search",
    "dev-tools/ripgrep",
    "dev-tools/ast-grep"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/README.md",
      "title": "ripgrep README (master)",
      "accessedAt": "2026-11-28",
      "quote": "ripgrep can search specific types of files. For example, `rg -tpy foo` limits your search to Python files"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/FAQ.md",
      "title": "ripgrep FAQ.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "The `-U/--multiline` flag enables ripgrep to report results that span over multiple lines."
    }
  ],
  "confidence": "verified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:39:44.893Z",
  "updatedAt": "2026-11-28T18:14:29.927Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary sources: ripgrep README and FAQ.md (master, accessed 2026-11-28). Verbatim passages:
- "ripgrep can search specific types of files. For example, `rg -tpy foo` limits your search to Python files and `rg -Tjs foo` excludes JavaScript files from your search. ripgrep can be taught about new file types with custom matching rules." (README)
- "ripgrep supports searching files in text encodings other than UTF-8, such as UTF-16, latin-1, GBK, EUC-JP, Shift_JIS and more. (Some support for automatically detecting UTF-16 is provided. Other text encodings must be specifically specified with the `-E/--encoding` flag.)" (README)
- "ripgrep supports arbitrary input preprocessing filters which could be PDF text extraction, less supported decompression, decrypting, automatic encoding detection and so on." (README)
- FAQ "How do I search over multiple lines?": "The `-U/--multiline` flag enables ripgrep to report results that span over multiple lines." README's "Why shouldn't I use ripgrep?" section likewise notes the tool "has grown support for most features found in other file searching tools. This includes searching for results spanning across multiple lines".
- FAQ "Can ripgrep replace grep?": "Are you frequently searching a repository of code? If so, ripgrep might be a good choice since there's likely a good chunk of your repository that you don't want to search... if you instead enjoy having a search tool respect your `.gitignore`, then ripgrep might be perfect for you!"
- FAQ "How can I search and replace with ripgrep?": "ripgrep is a search tool that will never touch your files", and "`rg foo --files-with-matches` ... The output of this command is a list of filenames that contain a match for the `foo` pattern." (documents path output for pipelines; ripgrep has no in-place edit.)

Limits of this note: I did NOT read a primary passage for `-F/--fixed-strings`, `-w`, `-i`, `--stats`, or `-c` (GUIDE.md sections not fetched within budget). Separate note rn_mx0ocgc3sbwo records a local observation of `--type md`, `-U`, `-F`, `-l` working on prose files with rg 15.2.0; that is one binary's behavior, not upstream doc text.

[Worker dedupe note 2026-11-28: this note was saved twice by the same workstream during run rr_mx0o5rdp; prefer rn_mx0p0611wiy8, which carries the same evidence. Content is identical, so either may be used.]

[Coordinator 2026-11-28: CANONICAL for this claim in run rr_mx0o5rdp. Near-identical twin: rn_mx0p0611wiy8 (superseded by this one; the earlier worker annotations between the pair were circular — this line resolves them).]

Verifier(2026-11-28) re-opened README/FAQ@master. README bullet: "ripgrep can [search specific types of files](GUIDE.md#manual-filtering-file-types). For example, `rg -tpy foo` limits your search to Python files and `rg -Tjs foo` excludes JavaScript files from your search. ripgrep can be taught about new file types with custom matching rules."; encodings: "...other than UTF-8, such as UTF-16, latin-1, GBK, EUC-JP, Shift_JIS and more. (Some support for automatically detecting UTF-16 is provided. Other text encodings must be specifically specified with the `-E/--encoding` flag.)"; "bzip2, gzip, lz4, lzma, xz, or zstandard) with the `-z/--search-zip` flag"; "[arbitrary input preprocessing filters](GUIDE.md#preprocessor) which could be PDF text extraction...". FAQ: "The `-U/--multiline` flag enables ripgrep to report results that span over multiple lines."; "ripgrep is a search tool that will never touch your files" (present verbatim); and the pipeline recipe really is `rg foo --files-with-matches` (FAQ, also `| xargs sed -i 's/foo/bar/g'`), which is what backs the note's `-l`-style path-output point. UPGRADING PAST THE NOTE'S OWN GAP LIST: I did read the passages it said were unfetched — GUIDE.md type filtering ("$ rg 'fn run' --type rust", "To see the globs that make up a type, run `rg --type-list`", --type-add) and defs.rs for -F ("Treat all patterns as literals instead of as regular expressions."), -i ("The case insensitivity rules used by ripgrep's default regex engine conform to Unicode's 'simple' case folding rules"), -w, -c, --stats. All quotes are file-accurate; markdown link/backtick markup was stripped in places, so re-quote from the raw file if the report needs verbatim formatting.
