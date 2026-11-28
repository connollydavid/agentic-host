---
{
  "id": "rn_mx0p0610um4f",
  "title": "ripgrep's own docs define it as a line-oriented regex tool that recursively searches text files, respecting gitignore and skipping hidden/binary files by default",
  "kind": "finding",
  "summary": "ripgrep's README states it is \"a line-oriented search tool that recursively searches the current directory for a regex pattern\" and that by default it respects gitignore rules and skips hidden files/directories and binary files — i.e. it operates on arbitrary file bytes/lines with no notion of language or grammar.",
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
      "quote": "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern. By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary files."
    }
  ],
  "confidence": "unverified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T17:37:05.412Z",
  "updatedAt": "2026-11-28T17:59:53.618Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary source: BurntSushi/ripgrep README (master branch, raw.githubusercontent.com, accessed 2026-11-28). Opening paragraph, verbatim: "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern. By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary files. (To disable all automatic filtering by default, use `rg -uuu`.)"

The README's "Why should I use ripgrep?" section restates the defaults: "ripgrep won't search files ignored by your `.gitignore`/`.ignore`/`.rgignore` files, it won't search hidden files and it won't search binary files. Automatic filtering can be disabled with `rg -uuu`."

Fit-to-prose reading (my inference, not the docs' words): the match target is a line of text in any file; no parser, file-type registry, or language inference stands between the pattern and Markdown/RST/AsciiDoc/.txt/comment prose. The only default exclusions are gitignored paths, hidden files, and files detected as binary — all three overridable (`-u`, `--hidden`, `-a/--text` per the same docs family).

[Worker dedupe note 2026-11-28: this note was saved twice by the same workstream during run rr_mx0o5rdp; prefer rn_mx0p3l31s3ou, which carries the same evidence. Content is identical, so either may be used.]

[Coordinator 2026-11-28: redundant twin of rn_mx0p3l31s3ou, which is the canonical note for this claim in run rr_mx0o5rdp. Kept, not deleted, because its reading of the same source is independent evidence of the reading, not of the fact.]
