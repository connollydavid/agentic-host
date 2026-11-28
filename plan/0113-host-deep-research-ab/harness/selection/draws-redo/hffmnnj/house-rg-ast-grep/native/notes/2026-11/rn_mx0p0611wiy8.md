---
{
  "id": "rn_mx0p0611wiy8",
  "title": "ripgrep's docs target mixed-repo text search: file-type filtering, multiline, non-UTF-8 encodings, and Unicode patterns are all documented for arbitrary files",
  "kind": "finding",
  "summary": "ripgrep's README/FAQ document searching by file type (`rg -tpy foo`, extensible with custom rules), multiline matching (`-U/--multiline`), many text encodings (UTF-16, latin-1, GBK, EUC-JP, Shift_JIS via `-E/--encoding`), compressed files (`-z/--search-zip`), and arbitrary input preprocessing filters — features that apply to any text file rather than to code constructs.",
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
      "quote": "ripgrep can search specific types of files. For example, `rg -tpy foo` limits your search to Python files and `rg -Tjs foo` excludes JavaScript files from your search."
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/ripgrep/master/FAQ.md",
      "title": "ripgrep FAQ.md (master)",
      "accessedAt": "2026-11-28",
      "quote": "The `-U/--multiline` flag enables ripgrep to report results that span over multiple lines."
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T17:37:05.413Z",
  "updatedAt": "2026-11-28T17:59:53.630Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary sources: ripgrep README and FAQ.md (master, raw.githubusercontent.com, accessed 2026-11-28). Quoted passages:
- "ripgrep can search specific types of files. For example, `rg -tpy foo` limits your search to Python files and `rg -Tjs foo` excludes JavaScript files from your search. ripgrep can be taught about new file types with custom matching rules." (README, "Why should I use ripgrep?")
- "ripgrep supports searching files in text encodings other than UTF-8, such as UTF-16, latin-1, GBK, EUC-JP, Shift_JIS and more. (Some support for automatically detecting UTF-16 is provided. Other text encodings must be specifically specified with the `-E/--encoding` flag.)" (README)
- "ripgrep supports arbitrary input preprocessing filters which could be PDF text extraction, less supported decompression, decrypting, automatic encoding detection and so on." (README)
- FAQ "How do I search over multiple lines?": "The `-U/--multiline` flag enables ripgrep to report results that span over multiple lines." (README also lists "searching for results spanning across multiple lines" among grown features.)
- FAQ "Can ripgrep replace grep?": "Are you frequently searching a repository of code? If so, ripgrep might be a good choice since there's likely a good chunk of your repository that you don't want to search... if you instead enjoy having a search tool respect your `.gitignore`, then ripgrep might be perfect for you!"
- FAQ "How can I search and replace with ripgrep?": "ripgrep is a search tool that will never touch your files" and "`rg foo --files-with-matches` ... The output of this command is a list of filenames that contain a match for the `foo` pattern." (documents -l/--files-with-matches; ripgrep has no in-place edit.)

Scope note: I did NOT read a primary passage for `-F/--fixed-strings`, `-w/--line-regexp`, `-i`, `--stats`, or `-c` (README/FAQ/GUIDE.md sections on them were not fetched within budget). Independent local-observation note rn_mx0ocgc3sbwo records `--type md`, `-U`, `-F` and `-l` working on prose files with rg 15.2.0, but that is a binary observation, not upstream doc text.

[Worker dedupe note 2026-11-28: this note was saved twice by the same workstream during run rr_mx0o5rdp; prefer rn_mx0p3l31xbx7, which carries the same evidence. Content is identical, so either may be used.]

[Coordinator 2026-11-28: redundant twin of rn_mx0p3l31xbx7, which is the canonical note for this claim in run rr_mx0o5rdp. Kept, not deleted, because its reading of the same source is independent evidence of the reading, not of the fact.]
