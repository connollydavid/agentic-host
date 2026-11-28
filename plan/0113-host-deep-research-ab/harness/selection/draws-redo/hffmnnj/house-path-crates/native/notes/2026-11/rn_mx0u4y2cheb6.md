---
{
  "id": "rn_mx0u4y2cheb6",
  "title": "bstr src/ext_slice.rs on GitHub master (ByteSlice trait: 107 methods incl. from_os_str/from_path)",
  "kind": "source",
  "summary": "Source read 2026-11-28. Defines the sealed ByteSlice trait extending [u8] with 107 declared fns, documented as: A trait that extends &[u8] with string oriented methods. This trait is sealed and cannot be implemented outside of bstr. OS/path fns: from_os_str(&OsStr) -> Option<&[u8]>, from_path(&Path) -> Option<&[u8]>, to_os_str -> Result<&OsStr, Utf8Error>, to_os_str_lossy -> Cow<OsStr>, to_path -> Result<&Path, Utf8Error>, to_path_lossy -> Cow<Path>. Unix impls use std::os::unix::ffi::OsStrExt (zero cost); non-Unix impls go through str/Utf8Error checks.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs",
      "title": "bstr src/ext_slice.rs on GitHub master (ByteSlice trait: 107 methods incl. from_os_str/from_path)",
      "accessedAt": "2026-11-28",
      "quote": "fn from_path(path: &Path) -> Option<&[u8]>"
    }
  ],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [],
  "createdAt": "2026-11-28T20:00:46.452Z",
  "updatedAt": "2026-11-28T20:00:46.452Z",
  "runId": "rr_mx0t6gvj"
}
---

Source read 2026-11-28. Defines the sealed ByteSlice trait extending [u8] with 107 declared fns, documented as: A trait that extends &[u8] with string oriented methods. This trait is sealed and cannot be implemented outside of bstr. OS/path fns: from_os_str(&OsStr) -> Option<&[u8]>, from_path(&Path) -> Option<&[u8]>, to_os_str -> Result<&OsStr, Utf8Error>, to_os_str_lossy -> Cow<OsStr>, to_path -> Result<&Path, Utf8Error>, to_path_lossy -> Cow<Path>. Unix impls use std::os::unix::ffi::OsStrExt (zero cost); non-Unix impls go through str/Utf8Error checks. Search fns: find, rfind, find_iter, find_byte, find_char, find_byteset, find_not_byteset and reverse variants. Unicode fns: chars, char_indices, utf8_chunks, graphemes, words, sentences, lines, fields, trim variants, to_lowercase/to_uppercase (+_into). Also as_bstr/as_bstr_mut and the B constructor. Note there is no case-insensitive substring search beyond ASCII eq_ignore_ascii_case and full Unicode case conversion helpers.
