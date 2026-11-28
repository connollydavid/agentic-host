---
{
  "id": "rn_mx0p3l31s3ou",
  "title": "ripgrep's own docs define it as a line-oriented regex tool that recursively searches text files, respecting gitignore and skipping hidden/binary files by default",
  "kind": "finding",
  "summary": "ripgrep's README states it is \"a line-oriented search tool that recursively searches the current directory for a regex pattern\" and that by default it respects gitignore rules and skips hidden files/directories and binary files — it operates on lines of arbitrary files with no notion of language or grammar.",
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
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T17:39:44.893Z",
  "updatedAt": "2026-11-28T18:14:29.925Z",
  "runId": "rr_mx0o5rdp"
}
---

Primary source: BurntSushi/ripgrep README (master, raw.githubusercontent.com, accessed 2026-11-28). Opening paragraph verbatim: "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern. By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary files. (To disable all automatic filtering by default, use `rg -uuu`.)"

README "Why should I use ripgrep?" restates the defaults: "Like other tools specialized to code search, ripgrep defaults to recursive search and does automatic filtering. Namely, ripgrep won't search files ignored by your `.gitignore`/`.ignore`/`.rgignore` files, it won't search hidden files and it won't search binary files. Automatic filtering can be disabled with `rg -uuu`."

Fit-to-prose reading (my inference, not the docs' words): the match target is a line of text in any file; no parser, file-type registry, or language inference stands between the pattern and Markdown/RST/AsciiDoc/.txt/comment prose. The default exclusions are gitignored paths, hidden files, and binary-detected files, and the README documents `rg -uuu` to turn all automatic filtering off.

[Worker dedupe note 2026-11-28: this note was saved twice by the same workstream during run rr_mx0o5rdp; prefer rn_mx0p0610um4f, which carries the same evidence. Content is identical, so either may be used.]

[Coordinator 2026-11-28: CANONICAL for this claim in run rr_mx0o5rdp. Near-identical twin: rn_mx0p0610um4f (superseded by this one; the earlier worker annotations between the pair were circular — this line resolves them).]

Verifier(2026-11-28) re-opened README@master; opening paragraph matches word-for-word including "(To disable all automatic filtering by default, use `rg -uuu`.)", and the "Why should I use ripgrep?" passage is verbatim: "...it won't search hidden files and it won't search binary files. Automatic filtering can be disabled with `rg -uuu`." GUIDE.md's "Automatic filtering" numbered list confirms the same four defaults (gitignore/.ignore/.rgignore globs, "2. Hidden files and directories.", "3. Binary files. (ripgrep considers any file with a `NUL` byte to be binary.)", "4. Symbolic links aren't followed.") plus the toggles --no-ignore, --hidden, --text (-a, "Be careful with this flag!"), --follow and -u/-uu/-uuu. Note also Cargo.toml's own description carries the identical 'line-oriented search tool' definition, so the definitional claim is corroborated by two independent project files.
