---
{
  "id": "rn_mx0u4y2db9st",
  "title": "bstr src/ext_vec.rs on GitHub master (ByteVec trait: from_path_buf, into_path_buf, in-place char ops)",
  "kind": "source",
  "summary": "Source read 2026-11-28. Defines the sealed ByteVec trait extending Vec<u8> with 37 fns, documented as: A trait that extends Vec<u8> with string oriented methods, with the note that constructor methods must be called on the concrete type, e.g. Vec::from_slice(b\"abc\"). Path/OS fns: from_os_string(OsString) -> Result<Vec<u8>, OsString>, from_os_str_lossy(&OsStr) -> Cow<[u8]>, from_path_buf(PathBuf) -> Result<Vec<u8>, PathBuf>, from_path_lossy(&Path) -> Cow<[u8]>, into_string/into_string_lossy, into_os_string/into_os_string_lossy, into_path_buf/into_path_buf",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_vec.rs",
      "title": "bstr src/ext_vec.rs on GitHub master (ByteVec trait: from_path_buf, into_path_buf, in-place char ops)",
      "accessedAt": "2026-11-28",
      "quote": "fn from_path_lossy(path: &Path) -> Cow<'_, [u8]>"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.453Z",
  "updatedAt": "2026-11-28T20:00:46.453Z",
  "runId": "rr_mx0t6gvj"
}
---

Source read 2026-11-28. Defines the sealed ByteVec trait extending Vec<u8> with 37 fns, documented as: A trait that extends Vec<u8> with string oriented methods, with the note that constructor methods must be called on the concrete type, e.g. Vec::from_slice(b"abc"). Path/OS fns: from_os_string(OsString) -> Result<Vec<u8>, OsString>, from_os_str_lossy(&OsStr) -> Cow<[u8]>, from_path_buf(PathBuf) -> Result<Vec<u8>, PathBuf>, from_path_lossy(&Path) -> Cow<[u8]>, into_string/into_string_lossy, into_os_string/into_os_string_lossy, into_path_buf/into_path_buf_lossy, plus to_bstring/as_bstring/as_bstring_mut. from_path_buf is implemented as Vec::from_os_string(path.into_os_string()).map_err(PathBuf::from), i.e. it consumes the PathBuf and gives it back on failure. Mutation fns: push_byte, push_char, push_str, insert_char, remove_char, pop_byte, pop_char, replace_range, drain_bytes, unescape_bytes.
