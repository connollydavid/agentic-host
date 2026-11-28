---
{
  "id": "rn_mx0u2y0latpn",
  "title": "bstr covers byte-path operations: find/replace, char and Unicode iterators, case conversion, trim/split, io line reading",
  "kind": "finding",
  "summary": "ByteSlice adds roughly 100 string methods to [u8] including find/find_iter/find_byte/find_char/find_byteset, split/replace, chars/char_indices/utf8_chunks, graphemes/words/sentences, to_lowercase/to_uppercase and trim variants; ByteVec adds in-place variants plus into_string/into_path_buf; a bstr::io module adds BufReadExt/WriteExt for byte-line I/O.",
  "topics": [
    "rust/crates/bstr"
  ],
  "sources": [
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs",
      "title": "bstr src/ext_slice.rs (master) ByteSlice method signatures",
      "accessedAt": "2026-11-28",
      "quote": "fn find_byteset<B: AsRef<[u8]>>(&self, byteset: B) -> Option<usize>"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_vec.rs",
      "title": "bstr src/ext_vec.rs (master) ByteVec method signatures",
      "accessedAt": "2026-11-28",
      "quote": "fn drain_bytes<R>(&mut self, range: R) -> DrainBytes<'_>"
    },
    {
      "url": "https://raw.githubusercontent.com/BurntSushi/bstr/master/README.md",
      "title": "bstr README, Future work section",
      "accessedAt": "2026-11-28",
      "quote": "Here are some examples that are _probably_ out of scope for this crate:\n\n* Regular expressions.\n* Unicode collation."
    }
  ],
  "confidence": "checked",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:59:13.077Z",
  "updatedAt": "2026-11-28T20:25:06.650Z",
  "runId": "rr_mx0t6gvj"
}
---

Method lists extracted from src/ext_slice.rs, src/ext_vec.rs and src/lib.rs on master, 2026-11-28. ByteSlice (107 fns declared) includes: as_bytes, as_bstr, contains_str, starts_with_str, ends_with_str, find, rfind, find_iter, rfind_iter, find_byte, rfind_byte, find_char, rfind_char, find_byteset, find_not_byteset, rfind_byteset, rfind_not_byteset, fields, fields_with, split_str, rsplit_str, split_once_str, splitn_str, replace, replacen, replace_into, bytes, chars, char_indices, utf8_chunks, graphemes, grapheme_indices, words, word_indices, words_with_breaks, sentences, lines, lines_with_terminator, trim, trim_start, trim_end, trim_with, to_lowercase, to_lowercase_into, to_uppercase. ByteVec (37 fns) adds slice/Vec mutation with string semantics: push_byte, push_char, push_str, insert_char, remove_char, pop_byte, pop_char, replace_range, drain_bytes, unescape_bytes, into_string, into_string_lossy, into_os_string, into_path_buf, to_bstring. Crate root also exports EscapeBytes, concat, join, decode_utf8, decode_last_utf8, B, and a pub mod io; README examples use bstr::io::BufReadExt with for_byte_line_with_terminator. Relevant limits for the stated use case: case-insensitive matching is limited to ASCII (eq_ignore_ascii_case comes from std slices) plus Unicode-aware to_lowercase/to_uppercase via the unicode feature, and regex matching is NOT provided by bstr - the README lists Regular expressions under examples that are _probably_ out of scope for this crate (regex-automata is only an optional dependency used for the Unicode segmenters).

Coordinator source check 2026-11-28: method names confirmed by grep of src/ext_slice.rs as above. bstr::io detail: page re-fetched — BufReadExt present, WriteExt NOT found; supersedes any WriteExt mention in this note's summary if absent.
