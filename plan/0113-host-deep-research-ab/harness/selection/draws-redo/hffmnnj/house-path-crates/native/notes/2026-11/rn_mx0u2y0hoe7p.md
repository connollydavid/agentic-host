---
{
  "id": "rn_mx0u2y0hoe7p",
  "title": "bstr author states bstr cannot losslessly round-trip non-UTF-16 Windows paths; os_str_bytes re-implements WTF-8",
  "kind": "finding",
  "summary": "bstr's own docs say that for non-UTF-8 Windows paths it only supports returning an error or lossy decoding, and name os_str_bytes as the crate that takes the alternative approach of re-implementing std's internal WTF-8 encoding — the decisive trade-off for the bstr vs os_str_bytes choice.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs",
      "title": "bstr src/lib.rs (master), section File paths and OS strings",
      "accessedAt": "2026-11-28",
      "quote": "While this library may provide facilities for (1) in the future, currently,\nthis library only provides facilities for (2) and (3)."
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/",
      "title": "crate bstr 1.14.0 on docs.rs, section File paths and OS strings",
      "accessedAt": "2026-11-28",
      "quote": "This means that you cannot roundtrip all file paths on Windows correctly using these conversion routines."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:59:13.073Z",
  "updatedAt": "2026-11-28T20:18:59.191Z",
  "runId": "rr_mx0t6gvj"
}
---

From the crate docs section File paths and OS strings (src/lib.rs on master, mirrored on docs.rs 1.14.0), read 2026-11-28. Key quotes: On most Unix-like systems, file paths are an arbitrary sequence of bytes. On Windows, file paths are an arbitrary sequence of 16-bit integers. And: byte strings _don't_ really work that well on Windows because it's not possible to correctly roundtrip file paths between 16-bit integers and something that looks like UTF-8 _without_ explicitly defining an encoding to do this for you. The docs list three options and say: While this library may provide facilities for (1) in the future, currently, this library only provides facilities for (2) and (3), where (1) is re-implementing WTF-8 and is described as: This is roughly the approach taken by the [`os_str_bytes`](https://crates.io/crates/os_str_bytes) crate. For the Windows path case the docs add: these conversion routines perform a UTF-8 check and either return an error or lossily decode the file path into valid UTF-8 ... This means that you cannot roundtrip all file paths on Windows correctly using these conversion routines. And the Unix argument: a lot of Rust code is already lossily converting file paths to Rust's Unicode strings ... and thus contain latent bugs on Unix where paths with invalid UTF-8 are not terribly uncommon. If you instead use byte strings, then you're guaranteed to write correct code for Unix, at the cost of getting a corner case wrong on Windows. Decision implication: if the CLI must handle Windows paths that are not valid UTF-16 losslessly, bstr is explicitly documented as insufficient; if the target is Unix non-UTF-8 paths, bstr is exactly on point.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened raw master src/lib.rs section 'File paths and OS strings'. Verbatim: 'On most Unix-like systems, file paths are an arbitrary sequence of bytes. On Windows, file paths are an arbitrary sequence of 16-bit integers.'; '…byte strings _don't_ really work that well on Windows because it's not possible to correctly roundtrip file paths between 16-bit integers and something that looks like UTF-8…'; std 'specifying an internal encoding for file paths that's only used on Windows called WTF-8'; option (1) 'One could re-implement WTF-8 and re-encode file paths on Windows to WTF-8 by accessing their underlying 16-bit integer representation… This is roughly the approach taken by the [os_str_bytes] crate.'; 'While this library may provide facilities for (1) in the future, currently, this library only provides facilities for (2) and (3).' where (2) returns an error and (3) lossily decodes; and 'On Windows, these conversion routines perform a UTF-8 check and either return an error or lossily decode the file path into valid UTF-8… This means that you cannot roundtrip all file paths on Windows correctly using these conversion routines.' Note also says os_str_bytes re-implements 'std's internal encoding' — lib.rs indeed describes std's internal WTF-8 and os_str_bytes' approach as (roughly) re-implementing it; 'roughly' preserved. Full statement entailed.
