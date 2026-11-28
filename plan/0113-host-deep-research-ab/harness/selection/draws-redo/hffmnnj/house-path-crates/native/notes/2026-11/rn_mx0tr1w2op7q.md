---
{
  "id": "rn_mx0tr1w2op7q",
  "title": "bstr ByteSlice supplies the full primitive set for byte-level path classification, including OsStr/Path bridges",
  "kind": "finding",
  "summary": "On &[u8], bstr 1.14.0 offers from_path/to_path, starts_with_str/ends_with_str/contains_str, O(n)-guaranteed find/rfind/find_iter, byte-set search, split_str, ASCII and full case folding (to_lowercase etc.), and BStr's Debug that hex-escapes invalid UTF-8.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html",
      "title": "Trait ByteSlice - bstr 1.14.0 - Docs.rs",
      "accessedAt": "2026-11-28",
      "quote": "This routine is guaranteed to have worst case linear time complexity with respect to both the needle and the haystack."
    }
  ],
  "confidence": "checked",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.226Z",
  "updatedAt": "2026-11-28T20:25:06.649Z",
  "runId": "rr_mx0t6gvj"
}
---

From the ByteSlice trait page (docs.rs, bstr 1.14.0, feature std for the Path/OsStr conversions): from_os_str/from_path are zero-cost Some(...) on platforms where bytes are accessible (Unix) and None on Windows for non-UTF-8; to_path/to_os_str validate; to_path_lossy/to_os_str_lossy warn about round-tripping. Search methods are explicitly linear-time, constant-space (find: 'O(needle.len() + haystack.len())'). Extension/prefix/name classification maps directly onto rfind_byte(b'.') + ends_with_str/starts_with_str + eq-style comparisons on &[u8] or &BStr; case-insensitive names via to_ascii_lowercase/to_lowercase or BStr comparisons. escape_bytes/as_bstr Debug give safe display of invalid UTF-8. This is the workload-fit argument for bstr on the byte side; os_str_bytes' answer is to keep everything as OsStr instead of bytes.

Coordinator source check 2026-11-28: grep of https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs: from_os_str, from_path, to_path, starts_with_str, contains_str, find_iter, find_byteset, split_str, to_lowercase present; 'worst case linear time' appears 10 times. BStr Debug hex-escaping element not re-read here. Qualified support.
