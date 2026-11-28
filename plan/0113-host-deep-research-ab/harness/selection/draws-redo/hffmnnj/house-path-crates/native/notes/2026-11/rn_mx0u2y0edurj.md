---
{
  "id": "rn_mx0u2y0edurj",
  "title": "bstr path byte access comes from ByteSlice::from_path and ByteVec::from_path_buf plus into_path_buf",
  "kind": "finding",
  "summary": "For getting raw bytes out of std OsStr/Path and back, bstr 1.14 provides ByteSlice::from_os_str/from_path (Option of &[u8]) and to_os_str/to_path (+_lossy), and ByteVec::from_os_string/from_path_buf (Result, error returns the original value), from_os_str_lossy/from_path_lossy (Cow), into_os_string/into_path_buf (+_lossy).",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs",
      "title": "bstr src/ext_slice.rs (master)",
      "accessedAt": "2026-11-28",
      "quote": "fn from_path(path: &Path) -> Option<&[u8]>"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_vec.rs",
      "title": "bstr src/ext_vec.rs (master)",
      "accessedAt": "2026-11-28",
      "quote": "fn from_path_buf(path: PathBuf) -> Result<Vec<u8>, PathBuf>"
    },
    {
      "url": "https://docs.rs/bstr/latest/bstr/",
      "title": "crate bstr 1.14.0, section File paths and OS strings",
      "accessedAt": "2026-11-28",
      "quote": "On Unix, all of these conversions are rigorously zero cost, which gives one\na way to ergonomically deal with raw file paths exactly as they are using\nnormal string-related functions."
    }
  ],
  "confidence": "verified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:59:13.070Z",
  "updatedAt": "2026-11-28T20:18:27.559Z",
  "runId": "rr_mx0t6gvj"
}
---

Signatures copied from master sources on 2026-11-28. On ByteSlice (extends [u8]): fn from_os_str(os_str: &OsStr) -> Option<&[u8]>; fn from_path(path: &Path) -> Option<&[u8]>; fn to_os_str(&self) -> Result<&OsStr, Utf8Error>; fn to_os_str_lossy(&self) -> Cow of OsStr; fn to_path(&self) -> Result<&Path, Utf8Error>; fn to_path_lossy(&self) -> Cow of Path. On ByteVec (extends Vec<u8>): fn from_os_string(os_str: OsString) -> Result<Vec<u8>, OsString>; fn from_os_str_lossy(os_str: &OsStr) -> Cow of [u8]; fn from_path_buf(path: PathBuf) -> Result<Vec<u8>, PathBuf>; fn from_path_lossy(path: &Path) -> Cow of [u8]; and the inverses into_os_string(self) -> Result<OsString, FromUtf8Error>, into_os_string_lossy(self) -> OsString, into_path_buf(self) -> Result<PathBuf, FromUtf8Error>, into_path_buf_lossy(self) -> PathBuf. ByteVec also has to_bstring(self) -> BString, as_bstring, as_bstring_mut; ByteSlice has as_bstr and as_bstr_mut, so a Vec obtained from a PathBuf can become a BString. The crate docs state that on Unix all of these conversions are rigorously zero cost. The fallible variants return the original OsString/PathBuf on failure, so no data is lost.

Verifier 2026-11-28 (rr_mx0t6gvj): reopened docs.rs bstr 1.14.0 trait pages, signatures observed verbatim. ByteSlice: fn from_os_str(os_str: &OsStr) -> Option<&[u8]>; fn from_path(path: &Path) -> Option<&[u8]>; fn to_os_str(&self) -> Result<&OsStr, Utf8Error>; fn to_os_str_lossy(&self) -> Cow<'_, OsStr>; fn to_path(&self) -> Result<&Path, Utf8Error>; fn to_path_lossy(&self) -> Cow<'_, Path>. ByteVec: fn from_os_string(OsString) -> Result<Vec<u8>, OsString>; fn from_path_buf(PathBuf) -> Result<Vec<u8>, PathBuf>; from_os_str_lossy/from_path_lossy -> Cow<'_, [u8]>; into_os_string/into_path_buf listed. Docs: failure returns the given OsString/PathBuf ('returns the given PathBuf if it is not valid UTF-8'). Full statement entailed.
