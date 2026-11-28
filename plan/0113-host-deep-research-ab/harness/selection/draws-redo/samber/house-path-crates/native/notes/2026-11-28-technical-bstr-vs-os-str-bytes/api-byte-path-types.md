# API Surface and Byte-Path Types — bstr vs os_str_bytes

Research axis: byte-path types and API surface. All claims verified against docs.rs
(primary), corroborated by crates.io metadata and GitHub READMEs/source. Access date:
2026-11-28. Current versions: `bstr 1.14.0` (published 2026-11-18) and `os_str_bytes
7.2.1` (published 2026-07-16 per crates.io).

## API Surface and Byte-Path Types

### bstr

The crate `bstr` (v1.14.0, "A string type that is not required to be valid UTF-8"
[crates.io](https://crates.io/crates/bstr), accessed 2026-11-28, tier: Primary) exposes
two concrete byte-string types and two extension traits. The crate root documentation
states: "This crate provides two important traits that provide string oriented methods on
`&[u8]` and `Vec<u8>` types: `ByteSlice` extends the `[u8]` type with additional string
oriented methods. `ByteVec` extends the `Vec<u8>` type with additional string oriented
methods. Additionally, this crate provides two concrete byte string types that deref to
`[u8]` and `Vec<u8>`… `BStr` is a byte string slice, analogous to `str`. `BString` is an
owned growable byte string buffer, analogous to `String`"
([docs.rs/bstr](https://docs.rs/bstr/latest/bstr/), accessed 2026-11-28, confidence:
High, tier: Primary).

**`BStr`** — yes, it is a real unsized slice type. Its struct page reads: "A wrapper for
`&[u8]` that provides convenient string oriented trait impls… Using a `&BStr` is just
like using a `&[u8]`, since `BStr` implements `Deref` to `[u8]`. So all methods available
on `[u8]` are also available on `BStr`" and "A `&BStr` has the same representation as a
`&str`. That is, a `&BStr` is a fat pointer which consists of a pointer to some bytes and
a length" ([docs.rs/bstr/struct.BStr.html](https://docs.rs/bstr/latest/bstr/struct.BStr.html),
accessed 2026-11-28, confidence: High, tier: Primary). The rustdoc auto-trait list on the
same page confirms it is unsized (`impl !Sized for BStr`). It is "just like `&str` except
not required to be valid UTF-8": its `Debug` shows bytes as a string "For invalid UTF-8,
hex escape sequences are used" and `Display` behaves "as if `BStr` were first lossily
converted to a `str`". Rustdoc shows free `From<&'a [u8]>` for `&BStr` and `From<&'a
BStr> for &[u8]`/`BString`, plus `TryFrom<&BStr> for &str`, and `PartialEq`/`PartialOrd`
between `&BStr`, `&str` and `&[u8]` ("defines equality and ordinal comparisons between
`&BStr`, `&str` and `&[u8]` for convenience"). Construction is via `BStr::new(...)`
("cost-free conversion") or the `ByteSlice::as_bstr` method.

**`BString`** — the owned counterpart: "A wrapper for `Vec<u8>` that provides convenient
string oriented trait impls. A `BString` has ownership over its contents and corresponds
to a growable or shrinkable buffer. Its borrowed counterpart is a `BStr`, called a byte
string slice… A `BString` has the same representation as a `Vec<u8>` and a `String`"
([docs.rs/bstr/struct.BString.html](https://docs.rs/bstr/latest/bstr/struct.BString.html),
accessed 2026-11-28, confidence: High, tier: Primary). It is gated on the `alloc` feature
and converts losslessly to/from `Vec<u8>` via `From`/`Deref`. The README corroborates both
names: "This crate provides extension traits for `&[u8]` and `Vec<u8>` that enable their
use as byte strings, where byte strings are _conventionally_ UTF-8"
([GitHub/BurntSushi/bstr README](https://github.com/BurntSushi/bstr/blob/master/README.md),
accessed 2026-11-28, confidence: High, tier: Primary).

**Path/OS-string handling.** bstr deliberately does *not* define its own path or OS-string
type; the "File paths and OS strings" section explains why. Byte strings "line up really
well with file paths on Unix like systems, which are themselves just arbitrary sequences
of bytes", but on Windows paths are "an arbitrary sequence of 16-bit integers" encoded
internally as WTF-8, "a way to access those bytes via a public API" does not exist, so bstr
offers only two sanctioned strategies: (2) "declare that they will not handle paths on
Windows that are not valid UTF-16, and return an error" or (3) "lossily decode the file
path on Windows… replacing invalid bytes with the Unicode replacement codepoint", noting
that re-implementing WTF-8 "is roughly the approach taken by the `os_str_bytes` crate"
([docs.rs/bstr](https://docs.rs/bstr/latest/bstr/#file-paths-and-os-strings), accessed
2026-11-28, confidence: High, tier: Primary). The bridge between `&[u8]`/`Vec<u8>` and
std's `OsStr`/`OsString`/`Path`/`PathBuf` is a suite of conversion methods. On slices:
`ByteSlice::from_os_str`, `from_path`, `to_os_str`, `to_os_str_lossy`, `to_path`,
`to_path_lossy`; on owned: `ByteVec::from_os_string`, `from_os_str_lossy`,
`from_path_buf`, `from_path_lossy`, `into_os_string`, `into_os_string_lossy`,
`into_path_buf`, `into_path_buf_lossy`. E.g. `from_os_str` is documented as "Create an
immutable byte string from an OS string slice. When the underlying bytes of OS strings are
accessible, then this always succeeds and is zero cost. Otherwise, this returns None if
the given OS string is not valid UTF-8", and `to_path_lossy` "will perform a UTF-8 check
and lossily convert this byte string into valid UTF-8 using the Unicode replacement
codepoint" ([docs.rs/bstr/trait.ByteSlice.html](https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html),
accessed 2026-11-28, confidence: High, tier: Primary). The crate summary is explicit about
the trade-off: "On Unix, all of these conversions are rigorously zero cost… On Windows,
these conversion routines perform a UTF-8 check and either return an error or lossily
decode the file path into valid UTF-8… if all you're doing is filtering based on file
paths" that may be acceptable. This is directly on-point for a CLI classifying
non-UTF-8 paths: on Unix, `ByteSlice::from_path(p)?` gives the exact raw bytes at zero
cost.

**Classification-relevant methods.** On `ByteSlice` (the methods available on any `&[u8]`
once the trait is imported, and therefore also on `&BStr` via deref coercion targets):
`starts_with_str`/`ends_with_str` ("Returns true if and only if this byte string has the
given prefix/suffix", accepting any `AsRef<[u8]>`), `contains_str`, `find`/`rfind`/
`find_iter`/`find_byteset`, `split_str`/`split_once_str`, `replace`/`replacen`,
trimming, and case operations `to_lowercase`/`to_uppercase` (Unicode-aware, working "even
in the presence of invalid UTF-8" per the crate example) plus ASCII-only
`to_ascii_lowercase`/`make_ascii_lowercase`. ASCII case-insensitive equality is
`eq_ignore_ascii_case` ("Checks that two slices are an ASCII case-insensitive match"),
inherited via `Deref<Target=[u8]>` and visible on the `BStr` page
([docs.rs/bstr/struct.BStr.html](https://docs.rs/bstr/latest/bstr/struct.BStr.html),
accessed 2026-11-28, confidence: High, tier: Primary). **No sources found for full
Unicode case-insensitive *comparison* in 1.14.0** — the extracted method list contains no
`equal_ignore_case`/`eq_ignore_case`; comparison would be done as
`a.to_lowercase()? == b.to_lowercase()?` (allocating) or ASCII-only
`eq_ignore_ascii_case`. Likewise **no sources found for filename/extension helpers**:
the 1.14.0 item list (modules: only `io`; structs; traits: only `ByteSlice`/`ByteVec`)
contains no `file_name`/`extension`-style path-component helpers; callers would split on
the separator byte (`splitn_str`/`rsplit_once_str`, `split('.')`) themselves. This
corrects a premise of the research brief.

**Regex/glob support.** bstr itself exposes **no regex and no glob API** in 1.14.0: the
crate's module list has no `regex` or `glob` module, and `src/lib.rs` declares only `pub
mod io` plus private modules ([GitHub/BurntSushi/bstr src/lib.rs](https://github.com/BurntSushi/bstr/blob/master/src/lib.rs),
accessed 2026-11-28, confidence: High, tier: Primary). The optional `regex-automata`
dependency is pulled in by the `unicode` feature (`unicode = ["dep:regex-automata"]` with
`features = ["dfa-search"]`) purely to embed Unicode tables for segmenters/case mapping,
not as a public API ([GitHub/BurntSushi/bstr Cargo.toml](https://github.com/BurntSushi/bstr/blob/master/Cargo.toml),
accessed 2026-11-28, confidence: High, tier: Primary). What bstr does provide is *byte
haystacks*: the crate docs explain that this "makes it possible to not only run regexes on
`&str` values, but also on `&[u8]` values", and name "glob or regex matching on file
paths" as the motivating use case. Outside-axis but decision-relevant: the companion
crates actually do the matching — the `regex` crate's `regex::bytes::Regex` module
"Search for regex matches in `&[u8]` haystacks… Matching is done on `&[u8]` instead of
`&str`" ([docs.rs/regex](https://docs.rs/regex/latest/regex/bytes/index.html), accessed
2026-11-28, confidence: High, tier: Primary), and BurntSushi's `globset` 0.4.22 provides
"Cross platform single glob and glob set matching" ([crates.io](https://crates.io/crates/globset),
accessed 2026-11-28, confidence: High, tier: Primary). So "classifying" in bstr =
`&BStr`/`&[u8]` + `regex::bytes`/`globset`, not bstr built-ins.

**Feature flags.** Per the crate docs: `std` (default; APIs requiring `Vec<u8>`,
`PathBuf`), `alloc` (default), `unicode` (default; "sizable Unicode data" such as
case conversion and segmenters), and `serde` ("Enables implementations of serde traits
for `BStr`, and also `BString` when `alloc` is enabled")
([docs.rs/bstr](https://docs.rs/bstr/latest/bstr/#cargo-features), accessed 2026-11-28,
confidence: High, tier: Primary), matching `Cargo.toml` (`default = ["std", "unicode"]`,
`serde = ["dep:serde_core"]`) — corroborated, confidence: High.

**`bstr::OsStrB`**: does not exist. The 1.14.0 crate-root struct list contains no such
type, `src/lib.rs` re-exports only `BStr`/`BString`/etc., and a GitHub issue-search of
BurntSushi/bstr for "OsStrB" returns zero results
([docs.rs/bstr](https://docs.rs/bstr/latest/bstr/); [GitHub](https://github.com/BurntSushi/bstr),
accessed 2026-11-28, confidence: High, tier: Primary). The hypothetical was not confirmed.

### os_str_bytes

The crate `os_str_bytes` (v7.2.1, crates.io description "Lossless functionality for
platform-native strings" [crates.io](https://crates.io/crates/os_str_bytes), accessed
2026-11-28, tier: Primary) is framed differently from bstr: it does not create a parallel
byte-string universe but adds functionality to std's own types. "This crate provides
additional functionality for `OsStr` and `OsString`, without resorting to panics or
corruption for invalid UTF-8. Thus, familiar methods from `str` and `String` can be used"
([docs.rs/os_str_bytes](https://docs.rs/os_str_bytes/latest/os_str_bytes/), accessed
2026-11-28, confidence: High, tier: Primary). The README repeats this verbatim
([GitHub/dylni/os_str_bytes README](https://github.com/dylni/os_str_bytes/blob/master/README.md),
accessed 2026-11-28, confidence: High, tier: Primary).

**Core trait.** The brief hypothesized the core trait is named `OsStrBytes`; in 7.x the
most important trait is actually **`OsStrBytesExt`** — "An extension trait providing
additional methods to `OsStr`. In most cases, this trait will prevent needing to call
`OsStr::as_encoded_bytes` and potentially violating invariants of the internal encoding of
`OsStr`" ([docs.rs/os_str_bytes/trait.OsStrBytesExt.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytesExt.html),
accessed 2026-11-28, confidence: High, tier: Primary). Its method set (extracted from the
docs page): `contains`, `ends_with`, `ends_with_os`, `find`, `rfind`, `split`, `split_at`,
`split_once`, `rsplit`, `rsplit_once`, `starts_with`, `starts_with_os`, `strip_prefix`,
`strip_suffix`, `trim_matches`, `trim_start_matches`, `trim_end_matches`, `repeat`,
`utf8_chunks`, `get_unchecked`, `index`. Indices "require that the index lie on a UTF-8
boundary", and enabling the `memchr` feature upgrades search worst cases "to instead run
in linear time".

**Conversion traits and the exact implementors.** **`OsStrBytes`** — "A platform agnostic
variant of `OsStrExt`" — and rustdoc's implementor list shows it implemented for exactly
two types: `OsStr` and **`Path`**. Its sibling **`OsStringBytes`** — "A platform agnostic
variant of `OsStringExt`" — is implemented for `OsString` and **`PathBuf`**
([docs.rs/os_str_bytes/trait.OsStrBytes.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytes.html),
accessed 2026-11-28, confidence: High, tier: Primary). So `std::path::Path` itself gains
raw-byte viewing: `Path::to_raw_bytes` is documented as "Converts a platform-native string
into an equivalent byte string. The returned string will use an unspecified encoding"
(gated on the `conversions` feature), while the always-available, IO-safe pair is
`to_io_bytes(&self) -> Option<&[u8]>` ("Converts a platform-native string into an
equivalent byte string, if it is IO-safe") and `to_io_bytes_lossy` ("invalid characters
will be replaced with REPLACEMENT_CHARACTER"), plus `from_io_bytes`/`from_io_vec` for the
reverse direction ([docs.rs/os_str_bytes/trait.OsStrBytes.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytes.html);
[docs.rs/os_str_bytes](https://docs.rs/os_str_bytes/latest/os_str_bytes/#user-input),
accessed 2026-11-28, confidence: High, tier: Primary). All traits are sealed: "All traits
are sealed, meaning that they can only be implemented by this crate."

**Byte-path wrapper types.** Yes, `RawOsStr` and `RawOsString` exist, but the docs now
present them as secondary: "Additionally, the following wrappers are provided. They are
primarily legacy types from when this crate needed to perform more frequent encoding
conversions. However, they may be useful for their trait implementations. `RawOsStr` is a
wrapper for `OsStr`. `RawOsString` is a wrapper for `OsString`"
([docs.rs/os_str_bytes](https://docs.rs/os_str_bytes/latest/os_str_bytes/#usage), accessed
2026-11-28, confidence: High, tier: Primary). Structurally `RawOsStr` mirrors `BStr`:
rustdoc lists `impl !Sized for RawOsStr` (unsized DST), constructed cost-free via
`RawOsStr::new(...)` ("Wraps a platform-native string, without copying or encoding
conversion"; `from_os_str` is deprecated since 7.0.0 in favor of `new`), with
`as_os_str` ("Converts this representation back to a platform-native string, without
copying or encoding conversion") and a `str`-like method set identical to
`OsStrBytesExt`'s (`starts_with`, `ends_with`, `contains`, `find`/`rfind`, `split*`,
`strip_prefix`/`strip_suffix`, `trim_*`, `repeat`, `utf8_chunks`, `to_str`,
`to_str_lossy`) plus cross-type `PartialEq`/`PartialOrd`/`Hash`/`Ord` with `OsStr`,
`OsString`, `str`, `String`, and `RawOsString`
([docs.rs/os_str_bytes/struct.RawOsStr.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html),
accessed 2026-11-28, confidence: High, tier: Primary). `RawOsString` is "A container for
owned byte strings converted by this crate" and round-trips via `new`/`into_os_string`
([docs.rs/os_str_bytes/struct.RawOsString.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsString.html),
accessed 2026-11-28, confidence: High, tier: Primary). Both sit behind the default
`raw_os_str` feature, together with `OsUnit` ("The smallest unit of an unspecified
platform-specific encoding permissible for interchange"), `NonUnicodeOsStr` ("A container
for platform strings containing no unicode characters"), `Pattern`, and `RawOsStrCow`
("Extensions to `Cow<RawOsStr>` for additional conversions"). The `Pattern` trait —
"Allows a type to be used for searching by `RawOsStr` and `RawOsString`… very similar to
`str::pattern::Pattern`, but its methods are private and it is implemented for different
types" — is implemented only for `&str`, `char`, and `&String`
([docs.rs/os_str_bytes/trait.Pattern.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.Pattern.html),
accessed 2026-11-28, confidence: High, tier: Primary), i.e. patterns must be Unicode text,
not arbitrary bytes.

**Unix vs Windows behavior.** The `Encoding Conversions` section is the primary statement:
the `conversions`-feature methods "use an intentionally unspecified encoding. It may vary
for different platforms… the encoding will be compatible with UTF-8… All characters valid
in platform strings are representable. `OsStr` and `OsString` can always be losslessly
reconstructed from extracted bytes." It also warns the encoding "may not match how `OsStr`
stores these strings internally" (`OsStr::len` need not equal the crate's byte count),
that "this encoding can change between versions and platforms, it should not be used for
storage", and that concatenation of raw bytes is unsafe — "the only safe way… is using
`OsString::push`"
([docs.rs/os_str_bytes](https://docs.rs/os_str_bytes/latest/os_str_bytes/#encoding-conversions),
accessed 2026-11-28, confidence: High, tier: Primary). Concretely there are *two* byte
views: `RawOsStr::as_encoded_bytes`, "Equivalent to `OsStr::as_encoded_bytes`. The
returned string will not use the unspecified encoding. It can only be passed to methods
accepting the internal encoding of `OsStr`" (this is std's WTF-8-flavored
`as_encoded_bytes`, zero-copy on all platforms but explicitly an opaque interchange
format), versus `to_raw_bytes`/`into_raw_vec`, the crate's own unspecified-but-UTF-8-
compatible encoding gated behind `conversions`
([docs.rs/os_str_bytes/struct.RawOsStr.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html),
accessed 2026-11-28, confidence: High, tier: Primary). Platform asymmetry is stated
directly on `EncodingError`: "On Unix, this error is never returned, but `OsStrExt` or
`OsStringExt` should be used instead if that needs to be guaranteed"
([docs.rs/os_str_bytes/struct.EncodingError.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.EncodingError.html),
accessed 2026-11-28, confidence: High, tier: Primary) — i.e. on Unix the raw bytes *are*
the OS bytes, and the checked-conversion machinery only exists because of Windows. bstr's
docs independently corroborate the design difference, describing re-implementing WTF-8 as
"roughly the approach taken by the `os_str_bytes` crate" — a useful cross-confirmation
that os_str_bytes is lossless on Windows where bstr's conversions are error-or-lossy
([docs.rs/bstr](https://docs.rs/bstr/latest/bstr/#file-paths-and-os-strings), accessed
2026-11-28, confidence: High, tier: Primary).

**Classification-relevant gaps.** `OsStrBytesExt`/`RawOsStr` support case-*sensitive*
`starts_with`/`ends_with`/`contains`/`find` and pattern-based `split`/`trim_matches`, but
the full method lists on docs.rs contain **no case-insensitive comparison or case-mapping
methods at all** (no `eq_ignore_case`, no `to_lowercase`), and **no regex or glob support**
is offered ([docs.rs/os_str_bytes/trait.OsStrBytesExt.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytesExt.html),
accessed 2026-11-28, confidence: High, tier: Primary). Also **no sources found for
filename/extension helpers** — consistent with the crate's design, since callers already
have std `Path` methods and byte access is the crate's job. Feature flags are
`raw_os_str` (default), `memchr` (default, perf), `conversions` (opt-in; raw-byte ↔
platform-string), and `checked_conversions` (opt-in, deliberately awkward — "Because this
feature should not be used in libraries, the `OS_STR_BYTES_CHECKED_CONVERSIONS`
environment variable must be defined during compilation"). MSRV is 1.81.0 on mainstream
Unix/Windows targets per the README (confidence: High, tier: Primary). Synthesis: for a
path-classifier, os_str_bytes' surface is "keep `Path`/`OsStr` everywhere, peek at bytes
when needed"; bstr's is "convert once to `&BStr`/`BString` and use a full byte-string API
layer". Notably, bstr's `starts_with_str`-style ergonomics, case mapping, and search
machinery have no os_str_bytes equivalent for case-insensitive rules, while os_str_bytes'
Windows-losslessness has no bstr equivalent.

### Direct answers: byte-path type names

**bstr 1.14.0** — the byte-path types are `BStr` (unsized borrowed byte-string slice,
`bstr::BStr`, [https://docs.rs/bstr/latest/bstr/struct.BStr.html](https://docs.rs/bstr/latest/bstr/struct.BStr.html))
and `BString` (owned growable byte string, `bstr::BString`,
[https://docs.rs/bstr/latest/bstr/struct.BString.html](https://docs.rs/bstr/latest/bstr/struct.BString.html)),
plus the extension traits `ByteSlice` and `ByteVec`
([https://docs.rs/bstr/latest/bstr/](https://docs.rs/bstr/latest/bstr/)). Paths that are
not valid UTF-8 are represented as `&BStr`/`BString` obtained from `Path`/`OsStr` via
zero-cost `ByteSlice::from_path`/`from_os_str` on Unix; bstr has no dedicated
path/OS-string type and no `OsStrB`. Corroborated by crates.io description ("A string
type that is not required to be valid UTF-8") and the GitHub README. Confidence: High.

**os_str_bytes 7.2.1** — the named wrapper types are `RawOsStr` (unsized wrapper for
`OsStr`, `os_str_bytes::RawOsStr`,
[https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsStr.html))
and `RawOsString` (owned wrapper for `OsString`, `os_str_bytes::RawOsString`,
[https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsString.html](https://docs.rs/os_str_bytes/latest/os_str_bytes/struct.RawOsString.html)),
but the crate's core is trait-based on std's types: `OsStrBytesExt` (extension trait on
`OsStr`), `OsStrBytes` (implemented for `OsStr` **and `Path`**), and `OsStringBytes`
(implemented for `OsString` **and `PathBuf`**)
([https://docs.rs/os_str_bytes/latest/os_str_bytes/](https://docs.rs/os_str_bytes/latest/os_str_bytes/)).
Non-UTF-8 paths therefore stay as `Path`/`OsStr` and are "viewed as bytes" through these
traits (`to_raw_bytes`/`to_io_bytes`/`as_encoded_bytes`) or the `RawOsStr` wrapper.
Corroborated by crates.io description ("Lossless functionality for platform-native
strings") and the GitHub README. Confidence: High.

> Conflicts noted: (1) The research brief's hypothesis that os_str_bytes' core is a trait
> named `OsStrBytes` implemented for OsStr/**OsString**/Path is imprecise: docs.rs shows
> `OsStrBytes` for `OsStr`+`Path`, a separate `OsStringBytes` for `OsString`+`PathBuf`,
> and the string-method trait is `OsStrBytesExt` on `OsStr`. Using docs.rs (Primary).
> (2) The brief's hypothesis that bstr exposes filename/extension helpers and glob/case-
> insensitive matching built in is false for 1.14.0 — no such items exist in the API list;
> glob/regex matching is delegated to the companion `globset`/`regex` crates. Using
> docs.rs (Primary). (3) Minor: the docs.rs sidebar dates os_str_bytes 7.2.1 "22 November
> 2026" while crates.io records its release as 2026-07-16; the crates.io versions API is
> authoritative for the release date (the docs.rs date appears to be the doc-build date).
> Does not affect API facts.
> Gaps: No sources found for bstr `OsStrB` (confirmed absent from 1.14.0 docs, source,
> and issue tracker); no sources found for Unicode case-insensitive comparison or
> filename/extension helpers in bstr 1.14.0, nor for any case-insensitive or glob/regex
> API in os_str_bytes 7.2.1 — absence verified from the exhaustive rustdoc item/method
> listings rather than from any statement that these were removed. Whether
> `to_raw_bytes`' "unspecified encoding" is literally WTF-8 on Windows is not documented
> (the docs deliberately refuse to specify it), so that mapping remains synthesis.
