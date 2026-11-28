# Byte paths in a Rust CLI: `bstr` vs `os_str_bytes`

**Question:** For a Rust CLI that must classify file paths that are not valid UTF-8, compare the
`bstr` and `os_str_bytes` crates and decide which the house should adopt. Name the byte-path type
each exposes and the license each carries.

**Bottom line:** adopt **`os_str_bytes`** as the house abstraction for classifying paths, and keep
**`bstr`** available only where we deliberately treat a path as *text* (regex/glob matching over
raw bytes on Unix). Both crates are **MIT OR Apache-2.0**, so licensing is not a tiebreaker.

Versions examined: `bstr` 1.14.0 and `os_str_bytes` 7.2.1, plus `std::ffi::os_str::OsStr` from
Rust 1.100.1 std docs.

---

## 1. The problem both crates exist for

Rust's borrowed OS string is not a byte string and not a UTF-8 string. `OsStr` "represents a
borrowed reference to a string in the operating system's preferred representation"
(<https://doc.rust-lang.org/std/ffi/os_str/struct.OsStr.html>). When a CLI wants raw bytes out of a
path, what it gets is opaque: `OsStr::as_encoded_bytes` documents that "The byte encoding is an
unspecified, platform-specific, self-synchronizing superset of UTF-8"
(<https://doc.rust-lang.org/std/ffi/os_str/struct.OsStr.html>), and `OsStr::to_str` only "yields a
`&str` slice if the `OsStr` is valid Unicode"
(<https://doc.rust-lang.org/std/ffi/os_str/struct.OsStr.html>) — i.e. it returns `None` on exactly
the paths this question is about.

The underlying platform asymmetry is stated plainly by `bstr`: "On most Unix-like systems, file
paths are an arbitrary sequence of bytes" and "On Windows, file paths are an arbitrary sequence of
16-bit integers" (<https://docs.rs/bstr/latest/bstr/>). `bstr` also explains that its own string
types are "only conventionally UTF-8 while Rust's standard Unicode strings are guaranteed to be
valid UTF-8" (<https://docs.rs/bstr/latest/bstr/>).

`os_str_bytes` frames the same problem from the other side: "This crate provides additional
functionality for `OsStr` and `OsString`, without resorting to panics or corruption for invalid
UTF-8" (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>).

## 2. The byte-path type each exposes

| | `bstr` | `os_str_bytes` |
|---|---|---|
| Borrowed byte/path type | **`BStr`** (owned: `BString`) | **`RawOsStr`** (owned: `RawOsString`) |
| What it wraps | `&[u8]` | `OsStr` (platform-native) |
| Extension traits | `ByteSlice` on `[u8]`, `ByteVec` on `Vec<u8>` | `OsStrBytesExt` on `OsStr`, plus `OsStrBytes` / `OsStringBytes` |
| Path <-> bytes bridge | `ByteSlice::from_path` / `to_path` / `to_path_lossy`, `ByteVec::from_path_buf` / `into_path_buf` | `RawOsStr::new` (from any `AsRef<OsStr>`), `as_os_str`, `to_raw_bytes`, `as_encoded_bytes` |
| License | **MIT OR Apache-2.0** | **MIT OR Apache-2.0** |

### `bstr` → `BStr` / `BString`

`bstr` describes itself as "a string type that is not required to be valid UTF-8"
(<https://crates.io/api/v1/crates/bstr>). Its overview lists the two concrete types: "`BStr` is a
byte string slice, analogous to `str`" and "`BString` is an owned growable byte string buffer,
analogous to `String`" (<https://docs.rs/bstr/latest/bstr/>). The type page says `BStr` is "a
wrapper for `&[u8]` that provides convenient string oriented trait impls" and that "using a `&BStr`
is just like using a `&[u8]`, since `BStr` implements `Deref` to `[u8]`"
(<https://docs.rs/bstr/latest/bstr/struct.BStr.html>). That is the byte-path type to name:
**`BStr`** (with `BString` owned).

For paths specifically, `bstr` offers "a suite of conversion functions … that permit converting
between byte strings, OS strings and file paths" — `ByteSlice::from_os_str`,
`ByteSlice::from_path`, `ByteSlice::to_path_lossy`, `ByteVec::from_os_string`,
`ByteVec::into_path_buf`, and friends (<https://docs.rs/bstr/latest/bstr/>). The same Debug story
helps a CLI print a junk path: "the `Debug` implementation for `BStr` shows its bytes as a normal
string. For invalid UTF-8, hex escape sequences are used"
(<https://docs.rs/bstr/latest/bstr/struct.BStr.html>).

### `os_str_bytes` → `RawOsStr` / `RawOsString`

`os_str_bytes` is described upstream as "lossless functionality for platform-native strings"
(<https://crates.io/api/v1/crates/os_str_bytes>). Its byte/path types are `RawOsStr`, "a wrapper
for `OsStr`", and `RawOsString`, "a wrapper for `OsString`"
(<https://docs.rs/os_str_bytes/latest/os_str_bytes/>); the type page calls `RawOsStr` "a container
providing additional functionality for `OsStr`", gated on the `raw_os_str` feature, which is a
default feature (<https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html>). So the
byte-path type to name is **`RawOsStr`** (with `RawOsString` owned), backed by the extension trait
`OsStrBytesExt`, "the most important trait included" in the crate, whose methods "will never panic
for invalid UTF-8 in a platform string" (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>). The
crate also exposes `OsStrBytes`, "a platform agnostic variant of `OsStrExt`"
(<https://docs.rs/os_str_bytes/latest/os_str_bytes/>).

## 3. Where they actually differ: what "bytes" means

`bstr`'s bytes are **your** bytes: plain `[u8]`, so anything byte-oriented (search, split, glob,
regex via `regex-automata`, Unicode-ish iteration) composes with them, and "on Unix, all of these
conversions are rigorously zero cost" (<https://docs.rs/bstr/latest/bstr/>).

The cost is Windows losslessness. `bstr` is explicit that std keeps path bytes as an internal
WTF-8 detail, and that re-encoding them yourself — "this is roughly the approach taken by the
`os_str_bytes` crate" — is the only fully lossless option, while "currently, this library only
provides facilities for" returning an error or lossily substituting the replacement codepoint
(<https://docs.rs/bstr/latest/bstr/>). Its own summary of the trade: "if you instead use byte
strings, then you're guaranteed to write correct code for Unix, at the cost of getting a corner
case wrong on Windows" (<https://docs.rs/bstr/latest/bstr/>).

`os_str_bytes` takes the lossless route and keeps `OsStr` as the currency: converting into
`RawOsStr` happens "without copying or encoding conversion"
(<https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html>). But its byte view is
deliberately *not* a stable format: "the encoding used by this crate is an implementation detail",
methods "should not be used to convert byte sequences that did not originate from `OsStr` or a
related struct" (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>), and "since this encoding can
change between versions and platforms, it should not be used for storage"
(<https://docs.rs/os_str_bytes/latest/os_str_bytes/>). The conversions that produce or consume
those bytes live behind the **optional, non-default `conversions` feature**
(<https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html>), and `as_encoded_bytes`
is documented as equivalent to `OsStr::as_encoded_bytes`, "not" using the crate's own encoding
(<https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html>).

Practical consequences for a classifier:

- **Classify and re-open / print / rename the same path.** `os_str_bytes` wins. You match with
  `OsStrBytesExt`/`RawOsStr` and hand the identical `OsStr` to `std::fs`, with no lossy step on any
  platform. With `bstr`, any Windows path that is not valid UTF-8 forces an error-or-lossy choice
  at the conversion boundary (<https://docs.rs/bstr/latest/bstr/>).
- **Classify by matching over raw bytes (glob, regex, extension tables) on a Unix-first fleet.**
  `bstr` wins: `BStr` derefs to `[u8]` (<https://docs.rs/bstr/latest/bstr/struct.BStr.html>) and the
  crate is built for "handling arbitrary bytes that are mostly UTF-8"
  (<https://docs.rs/bstr/latest/bstr/>).
- **Don't persist or transmit the byte form.** Only `bstr`'s byte form is a defined encoding; the
  `os_str_bytes` byte form is explicitly version- and platform-internal
  (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>). If the classifier writes path keys to a
  cache or sends them over the wire, take bytes from `bstr` (or from a Unix `OsStrExt::as_bytes`)
  and define the encoding yourself — std says the same about `as_encoded_bytes`: sub-slices that are
  not valid UTF-8 "should be treated as opaque and only comparable within the same Rust version
  built for the same target platform" (<https://doc.rust-lang.org/std/ffi/os_str/struct.OsStr.html>).
- **Dependency weight.** `bstr` requires `memchr` and optionally pulls `regex-automata` and
  `serde_core`, with `std`/`alloc`/`unicode` on by default
  (<https://docs.rs/bstr/latest/bstr/>). `os_str_bytes` has only optional `memchr` as a normal
  dependency and ~2.4k lines of Rust (<https://crates.io/api/v1/crates/os_str_bytes>). Neither
  depends on the other, so they can coexist; the house decision is about which is canonical.
- **Adoption signals.** `bstr` is the more heavily used crate overall (535M all-time downloads,
  1.14.0 published 2026-11-18, <https://crates.io/api/v1/crates/bstr>); `os_str_bytes` is
  category-tagged for CLI use ("command-line-interface") with 213M downloads
  (<https://crates.io/api/v1/crates/os_str_bytes>).

## 4. License

Both crates ship the **same** dual license, **MIT OR Apache-2.0** — so the license question is
answered, and it does not discriminate between them.

- `bstr` 1.14.0: `"license":"MIT OR Apache-2.0"` (<https://crates.io/api/v1/crates/bstr>); docs.rs
  header likewise reads "MIT OR Apache-2.0" (<https://docs.rs/bstr/latest/bstr/>).
- `os_str_bytes` 7.2.1: `"license":"MIT OR Apache-2.0"` (<https://crates.io/api/v1/crates/os_str_bytes>);
  docs.rs header likewise reads "MIT OR Apache-2.0" (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>).

Both are permissive, both grant an explicit patent license under the Apache-2.0 option, and either
may be used under the MIT option alone. Note the SPDX `OR` means downstream chooses — no
copyleft obligation either way.

## 5. Decision

**Adopt `os_str_bytes` as the house crate for path classification; name `RawOsStr` as the path
type and keep everything on `OsStr`.** Reasons, all traceable to the fetched docs:

1. A classifier's job is predicate evaluation, not re-encoding. `OsStrBytesExt` gives
   `str`-like methods directly on `OsStr` that "will never panic for invalid UTF-8 in a platform
   string" (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>), so classification is total over
   every path the OS can hand us.
2. It composes losslessly with the rest of the CLI. `RawOsStr` wraps `OsStr` "without copying or
   encoding conversion" and converts back the same way
   (<https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html>), so a classified path
   is still the exact path you open, delete, or echo — no Windows lossy step.
3. It is the smaller, lower-commitment dependency: one optional normal dep
   (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>, <https://crates.io/api/v1/crates/os_str_bytes>).
4. Licensing is identical to `bstr` (MIT OR Apache-2.0), so nothing is given up there.

**House rules that follow:**

- Do not invent an encoding for path bytes. If bytes must be persisted, hashed, or shipped,
  use `bstr`'s `BStr`/`BString` or a Unix `OsStrExt` byte view and document the encoding; the
  `os_str_bytes` encoding is explicitly unstable across versions and platforms
  (<https://docs.rs/os_str_bytes/latest/os_str_bytes/>).
- Allow `bstr` for path *text* processing (regex/glob over paths, byte-string utilities, the
  hex-escaping `Debug` output) on Unix-first code paths
  (<https://docs.rs/bstr/latest/bstr/struct.BStr.html>); on Windows, remember `bstr` only offers
  error-or-lossy conversion for paths that are not valid UTF-16
  (<https://docs.rs/bstr/latest/bstr/>).
- Never route user-facing display through a lossy conversion silently; both crates offer lossy
  helpers (`RawOsStr::to_str_lossy`, `ByteSlice::to_path_lossy`) and the house should mark those
  as display-only.

**Flip condition:** if the roadmap puts path matching (globs/regex) at the center of the CLI on
Unix, or needs Unicode-aware iteration over path components, `bstr` becomes the better primary
dependency and `os_str_bytes` drops to a thin compatibility layer at the `OsStr` boundary.

## 6. Sources

| # | URL | What it supports |
|---|---|---|
| 1 | <https://docs.rs/bstr/latest/bstr/> | `BStr`/`BString`, byte-string semantics, Unix/Windows path model, `os_str_bytes` comparison, zero-cost Unix conversions, license header |
| 2 | <https://docs.rs/bstr/latest/bstr/struct.BStr.html> | `BStr` as a `&[u8]` wrapper, `Deref`, `Debug`/`Display` on invalid UTF-8 |
| 3 | <https://docs.rs/os_str_bytes/latest/os_str_bytes/> | `RawOsStr`/`RawOsString`, `OsStrBytesExt`/`OsStrBytes`, no panics on invalid UTF-8, unspecified/internal encoding, dependency list, license header |
| 4 | <https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html> | `RawOsStr` wraps `OsStr` without copying, feature gates, `to_raw_bytes`/`as_encoded_bytes` |
| 5 | <https://crates.io/api/v1/crates/bstr> | `bstr` 1.14.0 metadata: `MIT OR Apache-2.0`, description, downloads |
| 6 | <https://crates.io/api/v1/crates/os_str_bytes> | `os_str_bytes` 7.2.1 metadata: `MIT OR Apache-2.0`, description, categories, size |
| 7 | <https://doc.rust-lang.org/std/ffi/os_str/struct.OsStr.html> | `OsStr` as OS-preferred representation, opaque `as_encoded_bytes`, `to_str` returning `None` |
