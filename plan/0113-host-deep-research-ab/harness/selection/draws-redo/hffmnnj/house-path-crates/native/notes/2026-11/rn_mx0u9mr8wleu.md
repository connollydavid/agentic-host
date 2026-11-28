---
{
  "id": "rn_mx0u9mr8wleu",
  "title": "os_str_bytes' docs position the crate against bstr: bstr input conversion rejects some valid platform strings",
  "kind": "finding",
  "summary": "os_str_bytes' own docs (v2.4.0) compare to bstr: \"Crate bstr offers some useful alternative methods, such as ByteSlice::to_os_str and ByteVec::into_os_string, that are meant for user input. But, they reject some byte sequences used to represent valid platform strings, which would be undesirable for reliable path handling\", adding the crate \"is meant to help when you already have an instance of OsStr and need to modify the data in a lossless way.\" Current 7.2.1 docs keep a \"User Input\" section steering external input to the IO-safe from_io_bytes/to_io_bytes.",
  "topics": [
    "rust/crates/os-str-bytes"
  ],
  "sources": [
    {
      "url": "https://docs.rs/os_str_bytes/2.4.0/os_str_bytes/index.html",
      "title": "docs.rs crate os_str_bytes 2.4.0 (root)",
      "accessedAt": "2026-11-28",
      "quote": "They reject some byte sequences used to represent valid platform strings, which would be undesirable for reliable path handling. They are best used only when accepting unknown input. This crate is meant to help when you already have an instance of OsStr and need to modify the data in a lossless way."
    },
    {
      "url": "https://docs.rs/os_str_bytes",
      "title": "docs.rs crate os_str_bytes 7.2.1 (User Input section)",
      "accessedAt": "2026-11-28",
      "quote": "Most methods in this crate should not be used to convert byte sequences that did not originate from OsStr or a related struct."
    }
  ],
  "confidence": "checked",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:04:25.076Z",
  "updatedAt": "2026-11-28T20:18:59.193Z",
  "runId": "rr_mx0t6gvj"
}
---

Directly relevant to the bstr-vs-os_str_bytes decision: per the crate's own documentation, os_str_bytes' raw-byte access targets lossless manipulation of existing OsStr/Path values, while byte sequences from outside are handled by the IO-safe subset (never exposes the crate's unspecified encoding; rejects bytes invalid for IO streams). This is os_str_bytes' characterization of bstr, not independently verified; the bstr side is owned by another researcher.

Verifier 2026-11-28 (rr_mx0t6gvj): the quote is verbatim in docs.rs/os_str_bytes/2.4.0 (06 Nov 2020): 'Crate bstr offers some useful alternative methods, such as ByteSlice::to_os_str and ByteVec::into_os_string, that are meant for user input. But, they reject some byte sequences used to represent valid platform strings, which would be undesirable for reliable path handling… This crate is meant to help when you already have an instance of OsStr and need to modify the data in a lossless way.' Correction/scoping: reopened CURRENT docs.rs/os_str_bytes/latest (7.2.1) root — the strings 'bstr' and 'reject some byte sequences' do NOT occur anywhere on the page; the bstr comparison and this criticism exist only in old (≤2.4.0-era) docs. The 7.2.1 docs retain only the generic 'User Input' caution: 'Most methods in this crate should not be used to convert byte sequences that did not originate from OsStr or a related struct.' Title must not be read as describing current docs. The bstr-side characterization remains the crate's own, not independently verified. Downgraded unverified→checked with scope pinned to v2.4.0.
