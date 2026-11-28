# Adoption Decision: `bstr` vs `os_str_bytes` for non-UTF-8 path classification in a Rust CLI

**Task:** `selection/house-path-crates` · **Research date:** 2026-11-28
**Method:** research-deep workflow — 2 items, 2 parallel web-search agents, 21/21 required fields per item, validator PASS (2/2). Licenses re-confirmed independently against the crates.io API.

## TL;DR (the two required answers)

| Crate | Byte-path type it exposes | License (SPDX) |
|---|---|---|
| **bstr** (v1.14.0) | **`BStr`** (borrowed, `&[u8]` ≈ `str`) and **`BString`** (owned, `Vec<u8>` ≈ `String`) | **`MIT OR Apache-2.0`** |
| **os_str_bytes** (v7.2.1) | **`RawOsStr`** (borrowed wrapper of `OsStr`) and **`RawOsString`** (owned wrapper of `OsString`) — v7 docs call these "primarily legacy"; the live surface is the `OsStrBytesExt` trait on `OsStr` itself | **`MIT OR Apache-2.0`** |

Both carry the identical dual license `MIT OR Apache-2.0` — **licensing is not a differentiator**; the house can adopt either with no obligation conflicts.

## Decision

**Adopt `bstr` as the house byte-path standard (`BStr`/`BString`).**
Adopt `os_str_bytes` **only as a targeted fallback** where the hot path is a `&OsStr`/`&Path` that must be classified in place without ever forming a `&[u8]` (or where byte-exact Windows round-tripping of paths is required).

### Why bstr wins for the house

1. **A first-class byte-string type.** `BStr`/`BString` are real values (they wrap `&[u8]`/`Vec<u8>`), usable across path classification *and* file-content matching, byte literals, logs, and persistence. `os_str_bytes`'s raw bytes are an explicitly *unspecified implementation detail* that must not be stored, exchanged, or concatenated, and `RawOsStr` is secondary/legacy — it is an in-place trait on `OsStr`, not a byte-string type to build on.
2. **Purpose-built validity APIs** for exactly "is this path valid UTF-8, and where does it break": `is_utf8()`, `to_str() -> Result<&str, Utf8Error>` (reports `valid_up_to`/`error_len`), `utf8_chunks()`.
3. **Zero-cost, always-succeeding OsStr/Path interop on Unix** via `ByteSlice::from_path/from_os_str` → borrow the exact OS bytes; `into_os_string/into_path_buf` reconstruct losslessly. Byte paths "guarantee you write correct code on Unix" — the failure mode of lossily converting paths to `String` is a latent Unix bug.
4. **Battle-tested on this exact problem** by ripgrep, `ignore`, and `globset` (719 direct / ~22.5k total dependents; ~27.6M downloads/30d vs os_str_bytes' ~6.58M/30d).
5. **Rich classification toolkit + tiny tree**: memchr-backed linear-time `starts_with_str`/`ends_with_str`/`rsplit_once_str`/`find_byteset`, plus a `no_std`/`alloc`/`std`/`unicode` feature ladder (os_str_bytes is std-only).

### The one caveat (and why it doesn't change the call)

`bstr` deliberately does **not** re-implement Windows WTF-8: paths containing lone surrogates either error (strict APIs) or become U+FFFD (lossy APIs). This is acceptable for *read-only classification/filtering* (the house use case), per bstr's own docs. **If a future requirement emerges to rewrite Windows non-UTF-8 paths byte-exactly, that is the documented niche of `os_str_bytes` (WTF-8 lossless round-trip) — keep it in reserve, don't adopt it now.**

### House rule of thumb (from `fit_for_non_utf8_cli`)

- **Byte-native pipeline end to end** (classify + grep content + persist byte strings) → **bstr** `BStr`/`BString`.
- **Pure `OsStr`-in-place classification of arg/env paths, Windows-lossless, absolute-minimal deps** → **os_str_bytes** `OsStrBytesExt` on `&OsStr` (+ `utf8_chunks()`), and keep structure with `std::path::Path`.

Both crates provide no path-aware `extension()/file_name()` helpers on raw bytes — use `std::path::Path` for structure and the byte type for classification, which is the pattern ripgrep/ignore/globset use.

## Field-by-field comparison

| Field | bstr 1.14.0 | os_str_bytes 7.2.1 |
|---|---|---|
| byte_path_type | `BStr` / `BString` | `RawOsStr` / `RawOsString` (+ `OsStrBytesExt`) |
| license_expression | `MIT OR Apache-2.0` | `MIT OR Apache-2.0` |
| maintainer / bus factor | BurntSushi (sole owner; ~43 contributors) | dylni (sole owner; ~243/264 commits) — bus factor 1 both |
| osstr_integration | Explicit `ByteSlice/ByteVec` conversions; **zero-cost, infallible on Unix**; no `AsRef<OsStr>` by design | `OsStrBytesExt` implemented on `OsStr` (in-place); `to_raw_bytes`/`from_raw_bytes` behind `conversions`/env-gated `checked_conversions` |
| utf8_handling | Byte-first; `is_utf8`/`to_str`(Utf8Error)/`utf8_chunks`; lossy U+FFFD on codepoint ops | Byte-first, lossless; `utf8_chunks()`; never panics on invalid UTF-8 |
| Windows path bytes | Does **not** re-implement WTF-8 (strict error / lossy U+FFFD) | **WTF-8 re-encoding → lossless round-trip** (incl. lone surrogates); bytes are impl-detail |
| dependencies | memchr (req); optional regex-automata (unicode), serde_core | memchr (optional); std-only |
| no_std | Yes (`no_std`/`alloc`/`std`) | No |
| ecosystem pull | ripgrep, ignore, globset; 719 direct deps; ~27.6M/30d | historically clap 3.x/4.0 (now dropped); shellexpand, argfile; ~6.58M/30d |
| MSRV | 1.65 | 1.81 |

*Correction surfaced during research:* `fd` is often cited with ripgrep as a bstr user, but its current master uses **os_str_bytes**, not bstr.

## Artifacts (in current working directory)

```
house_path_crates/
├── outline.yaml              # items + execution config (bootstrapped; no interactive /research run)
├── fields.yaml               # 21 required fields
└── results/
    ├── bstr.json             # validated 21/21
    └── os_str_bytes.json     # validated 21/21
```
No fields were marked `[uncertain]` in either item.
