---
{
  "id": "rn_mx0u15blugio",
  "title": "bstr is actively maintained: releases every few months through 2026, no yanked versions",
  "kind": "finding",
  "summary": "crates.io shows bstr releases from 1.10.0 (2024-07-25) through 1.14.0 (2026-11-18), including 1.12.2/1.12.3 in June 2026, 1.13.0 in July 2026, 1.13.1 in August 2026 and 1.14.0 in November 2026; none are yanked.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://crates.io/api/v1/crates/bstr",
      "title": "bstr - crates.io API JSON",
      "accessedAt": "2026-11-28"
    },
    {
      "url": "https://api.github.com/repos/BurntSushi/bstr/commits?per_page=5",
      "title": "BurntSushi/bstr commit list (GitHub API)",
      "accessedAt": "2026-11-28",
      "quote": "chore(release): 1.14.0"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/CHANGELOG.md",
      "title": "bstr CHANGELOG.md (404)",
      "accessedAt": "2026-11-28",
      "quote": "404: Not Found"
    }
  ],
  "confidence": "checked",
  "volatility": "fast",
  "links": [],
  "createdAt": "2026-11-28T19:57:49.233Z",
  "updatedAt": "2026-11-28T20:25:06.652Z",
  "runId": "rr_mx0t6gvj"
}
---

Release dates from the versions array of the crates.io API (read 2026-11-28): 1.11.0 2024-11-13, 1.11.1 2024-12-11, 1.11.2 and 1.11.3 2025-01-02, 1.12.0 2025-04-08, 1.12.1 2025-10-26, 1.12.2 2026-06-24, 1.12.3 2026-06-25, 1.13.0 2026-07-14, 1.13.1 2026-08-10, 1.14.0 2026-11-18. 1.14.0 updates Unicode data (GitHub commit feat: update to Unicode 18, 2026-11-18). Caveats for a maintenance assessment: the repo has no CHANGELOG.md on master (raw fetch of CHANGELOG.md returns 404) and the GitHub releases API returns an empty list, so there are no published per-release notes; activity must be read from git history. 1.12.1 (2025-10-26) is by far the most downloaded at 147.5M, vs 53.2M for 1.13.1 and 2.2M for 1.14.0, so most of the ecosystem has not adopted the two newest releases yet.

Coordinator source check 2026-11-28: independently confirmed 1.14.0 current and not yanked (crates.io, 2026-11-28); the per-release date table was not re-read.
