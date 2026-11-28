---
{
  "id": "rn_mx0v8qjlq3q8",
  "title": "bstr vs os_str_bytes for non-UTF-8 path classification in a Rust CLI (decision: adopt bstr)",
  "kind": "report",
  "summary": "Adopt bstr (owned byte type BString, borrowed BStr, path bridges via ByteSlice/ByteVec; license MIT OR Apache-2.0) for byte-level classification of non-UTF-8 paths. os_str_bytes (trait OsStrBytes over OsStr and Path plus RawOsStr/RawOsString wrappers; also MIT OR Apache-2.0) is the fallback only where lossless Windows byte access is mandatory, which bstr’s own docs concede it lacks. Licenses are identical, so API fit decides.",
  "topics": [
    "rust/crates/bstr",
    "rust/crates/os-str-bytes",
    "rust/cli"
  ],
  "sources": [],
  "confidence": "unverified",
  "volatility": "slow",
  "links": [
    "rn_mx0tr1w2ur5q",
    "rn_mx0tr1w25x1s",
    "rn_mx0tr1w2u430",
    "rn_mx0tr1w2apxi",
    "rn_mx0tr1w2h923",
    "rn_mx0tr1w2ofrp",
    "rn_mx0tr1w2op7q",
    "rn_mx0tr1w3hjuy",
    "rn_mx0u15bi3o2v",
    "rn_mx0u15bn65xg",
    "rn_mx0u15bpdb1d",
    "rn_mx0u15bqgv3g",
    "rn_mx0u15bsyctx",
    "rn_mx0u2y0edurj",
    "rn_mx0u2y0hoe7p",
    "rn_mx0u2y0latpn",
    "rn_mx0u2y0oditp",
    "rn_mx0u9mqwsp84",
    "rn_mx0u9mqyrbgl",
    "rn_mx0u9mr00o2n",
    "rn_mx0u9mr149e8",
    "rn_mx0u9mr2xjfb",
    "rn_mx0u9mr4rc5q",
    "rn_mx0u9mr66kvw",
    "rn_mx0u9mr7kh5n",
    "rn_mx0u9mr8wleu",
    "rn_mx0u9mr9pd4g"
  ],
  "createdAt": "2026-11-28T20:31:42.945Z",
  "updatedAt": "2026-11-28T20:31:42.945Z",
  "runId": "rr_mx0t6gvj"
}
---

# bstr vs os_str_bytes for classifying non-UTF-8 paths in a Rust CLI

Run `rr_mx0t6gvj` · evidence as of 2026-11-28 (bstr 1.14.0, os_str_bytes 7.2.1, std Rust 1.100.1 docs). Every `[rn_*]` id resolves in the research library, where the exact source passages live (`research.read` / `research.cite`).

## Decision

**Adopt `bstr` as the house dependency for byte-level path classification, with `os_str_bytes` as the designated escape hatch only if strict losslessness on Windows-only path edge cases becomes a requirement.** Both crates carry the identical license — **MIT OR Apache-2.0** (dual, at the user’s option) — so licensing is a non-differentiator; the decision turns on API fit. [rn_mx0u15bn65xg] [rn_mx0u9mr2xjfb]

## The two byte-path types and their licenses

| | bstr 1.14.0 | os_str_bytes 7.2.1 |
|---|---|---|
| Byte-path types | Owned **`BString`** (“a wrapper for Vec<u8> that provides convenient string oriented trait impls”); borrowed **`BStr`** (over `&[u8]`); `&Path`/`&OsStr` ↔ bytes via the sealed extension traits **`ByteSlice`** / **`ByteVec`** (`from_path` → `Option<&[u8]>`, `to_path`, lossy variants). There is no `ByteString`/`OsStrBytes`/`PathBytes` in bstr at all. [rn_mx0u15bpdb1d] [rn_mx0u15bqgv3g] [rn_mx0u15bsyctx] [rn_mx0u2y0edurj] | The trait **`OsStrBytes`** — “a platform agnostic variant of OsStrExt” — implemented for `OsStr` **and** `Path` (`to_raw_bytes`/`from_raw_bytes`, plus IO-safe `to_io_bytes`/`from_io_bytes`), with `OsStringBytes` for owned and `OsStrBytesExt` for str-like methods on `OsStr` itself, and the byte-view wrappers **`RawOsStr`/`RawOsString`** (the only owned byte-ish type, described as “primarily legacy”); no `ByteString` type in the 7.x API. [rn_mx0u9mqyrbgl] [rn_mx0u9mr00o2n] |
| License | **MIT OR Apache-2.0** — crates.io field, Cargo.toml, LICENSE-MIT + LICENSE-APACHE in-repo [rn_mx0u15bn65xg] | **MIT OR Apache-2.0** — crates.io field, LICENSE-MIT + LICENSE-APACHE + COPYRIGHT (“at your option”) [rn_mx0u9mr2xjfb] |
| Current release | 1.14.0, published 2026-11-18 [rn_mx0u15bi3o2v] | 7.2.1, published 2026-07-16; last commit 2026-09-26; solo maintainer (dylni) [rn_mx0u9mqwsp84] [rn_mx0u9mr4rc5q] |
| Canonical repo | github.com/BurntSushi/bstr | github.com/dylni/os_str_bytes (the widely-cited dnstwntd/os-str-bytes URL is a hard 404) [rn_mx0u9mr9pd4g] |
| Adoption signal | 536,311,466 downloads (2026-11-28); the ripgrep crate 15.1.0 depends on bstr ^1.7.0; globset on bstr ^1.6.2 [rn_mx0u2y0oditp] [rn_mx0tr1w3hjuy] | 213,332,741 total / 20,337,710 recent; ~87.6M of the total is from old 6.6.1, i.e. the clap 3.x era [rn_mx0u9mr66kvw] |

## Why a crate is needed at all

`OsStr`/`OsString`/`Path` are lossless platform strings — “non-UTF-8 strings are perfectly valid for some OS” — but the direct byte view `OsStrExt::as_bytes` is **“Available on Unix only”**, and on Windows `OsStr` is a potentially ill-formed UTF-16 sequence (std’s own example puts a lone surrogate, 0xD800, in one). [rn_mx0tr1w2ur5q] [rn_mx0tr1w2apxi] The stable cross-platform hook, `OsStr::as_encoded_bytes` (Rust 1.74+), is “an unspecified, platform-specific, self-synchronizing superset of UTF-8” whose non-UTF-8 sub-slices must be “treated as opaque” and are unsafe to store or send over a network. [rn_mx0tr1w25x1s] Rendering with `to_string_lossy`/`display` replaces every bad sequence with U+FFFD, which can collide distinct paths and cannot round-trip — unacceptable as the classification key. [rn_mx0tr1w2u430]

Before adopting anything: if “classify” means only extension checks, whole-component prefix/suffix tests, and ASCII case-insensitive equality, plain std already does all of that on `&OsStr` (`Path::extension`/`file_stem`/`file_name` → `Option<&OsStr>`, `starts_with`/`ends_with`, `eq_ignore_ascii_case`) with no dependency; what std lacks is substring search, case-folded matching, byte sets, and globs over bytes. [rn_mx0tr1w2h923]

## Fit for the classification workload

**bstr** turns `&[u8]` into a string: `ByteSlice` adds the `from_path`/`to_path` bridges plus `starts_with_str`/`contains_str`/`find` (linear-time-guaranteed)/`find_byteset`/`split_str`/case conversion — roughly 100 methods — so a path becomes one `&[u8]` and every classifier (extension tables, prefix rules, case-insensitive name lists, byte sets) runs on it; owned `BString` is the accumulator when a rewritten path must be materialized. [rn_mx0u2y0edurj] [rn_mx0u2y0latpn] The same ecosystem ships a ready-made path classifier: `globset` (“cross platform single glob and glob set matching”, case-insensitive via builder) sits directly on bstr and powers ripgrep’s glob matching — the strongest signal that bstr is the proven byte-path layer for exactly this job. [rn_mx0tr1w2ofrp] [rn_mx0tr1w3hjuy]

**os_str_bytes** instead keeps the work inside `OsStr`: `OsStrBytesExt` offers “analogous methods to str… never panic for invalid UTF-8”, and `OsStrBytes::to_raw_bytes` extracts bytes “without resorting to panics or corruption for invalid UTF-8” **on every platform** — the property bstr’s author concedes bstr lacks: bstr’s own docs say that on Windows it provides only error-return or lossy decoding for paths not representable as valid UTF-16, and name os_str_bytes (“roughly the approach taken by the os_str_bytes crate”) as the crate that instead re-implements std’s internal encoding; `ByteSlice::from_path` returns `Option`, i.e. `None` exactly on those Windows paths. [rn_mx0tr1w2op7q] [rn_mx0u2y0hoe7p] But its raw bytes use “an intentionally unspecified encoding” valid only for in-process round-trips within one Rust version and platform — “should not be used for storage” — so external byte patterns match them safely only in the UTF-8-compatible portions, and richer matching logic must route through the crate’s own `OsStr`-level methods. [rn_mx0u9mr149e8]

## Why bstr, and when to switch

1. **Licenses are identical** (MIT OR Apache-2.0, verified from registry metadata and in-repo license files on both sides), so the house’s permissive-licensing posture passes either way. [rn_mx0u15bn65xg] [rn_mx0u9mr2xjfb]
2. **Classification is read-heavy byte matching**, which is bstr’s center of gravity (`ByteSlice` method set + globset on top), whereas os_str_bytes optimizes losslessly *modifying an existing OsStr* — a need this workload does not have. [rn_mx0u2y0latpn] [rn_mx0tr1w2ofrp] [rn_mx0u9mr8wleu]
3. **Maintenance and adoption favor bstr**: ~2.5× the downloads, embedded in the ripgrep/globset stack, conservative release policy; os_str_bytes is healthy but solo-maintained with a much smaller user base. [rn_mx0u2y0oditp] [rn_mx0u9mr66kvw] [rn_mx0u9mr4rc5q]
4. **The known bstr gap is Windows-only and rare-path-only**: paths not representable as valid UTF-16 (lone surrogates). There, bstr yields `None` and a lossy fallback still classifies acceptably; if that edge must be lossless on Windows, layer os_str_bytes’ `to_raw_bytes` for extraction only — identical licenses make mixing trivial. [rn_mx0u2y0hoe7p] [rn_mx0u9mr00o2n]
5. Do **not** adopt os_str_bytes on the strength of “clap uses it”: current clap (4.5.x/4.6.x) has no such dependency; it was a clap 3.0-era dependency removed in clap 4.1.14 (2023-03-28) for build speed and binary size. [rn_mx0u9mr7kh5n]

## Conflicts, corrections, and limits

- **Type-name premise corrected mid-run:** neither crate exposes `ByteString` as the byte-path type. bstr’s owned type is `BString` (no `ByteString` ever shipped; docs.rs 404 across 1.14.0/0.2.17/0.1.0), and `OsStrBytes`/`PathBytes` are os_str_bytes concepts absent from bstr; os_str_bytes 7.x has no `ByteString` item page either (nor does 6.6.1). [rn_mx0u15bpdb1d] [rn_mx0u15bsyctx] [rn_mx0u9mqyrbgl]
- **clap/adoption conflict resolved:** “clap depends on os_str_bytes” is historical (clap 3.0.0 → ^6.0; removal noted in 4.1.14), not current. [rn_mx0u9mr7kh5n]
- **Date correction:** os_str_bytes 7.2.1 was published 2026-07-16 (crates.io); the “22 November 2026” stamp on docs.rs is a docs-build date, not a release date. [rn_mx0u9mqwsp84]
- **One quote scoped down:** the “reject some byte sequences used to represent valid platform strings” criticism of bstr comes from os_str_bytes **2.4.0**-era docs; current 7.2.1 docs contain no bstr comparison (only a generic “User Input” caution). Cite it as historical positioning, not os_str_bytes’ current stance. [rn_mx0u9mr8wleu]
- **Not independently established:** names of os_str_bytes’ current reverse-dependency crates (registry record shape did not resolve on re-check; researcher-read only); bstr’s exact MSRV across releases (registry fields disagree: 1.13/1.14-era say 1.65, some 1.11/1.12-era say 1.73); the Windows `from_path` → `None` behavior was read from docs, not executed. [rn_mx0u9mr66kvw]
- **Assumptions:** “byte-path type” read as each crate’s primary byte-oriented string/path type; “the house” assumed to require permissive licensing and primarily Linux/macOS deployment — a Windows-first deployment with byte-exactness requirements flips point 4 of the decision.

## Verification coverage

Ten decisive claims (type names, licenses, path bridges, encoding semantics, clap history) were independently reopened against docs.rs, crates.io JSON, and raw GitHub sources by a dedicated verifier: all 10 passed (9 notes upgraded to verified, 1 to checked with scoping). Coordinator re-reads of the std docs, bstr ext_slice.rs, globset docs, and crates.io/GitHub commit metadata confirmed the framing claims and the maintenance table; every remaining `checked` note carries an explicit qualification line naming the element that stayed researcher-read.

## Sources

- [1] rn_mx0tr1w2ur5q — Rust std can hold non-UTF-8 paths, but direct byte access is Unix-only (OsStrExt::as_bytes) (verified). Trait OsStrExt - std::os::unix::ffi (Rust 1.100.1): https://doc.rust-lang.org/std/os/unix/ffi/trait.OsStrExt.html; Struct Path - std::path (Rust 1.100.1): https://doc.rust-lang.org/std/path/struct.Path.html
- [2] rn_mx0tr1w25x1s — std's cross-platform byte hook (OsStr::as_encoded_bytes, 1.74+) is opaque, not plain OS bytes (verified). Struct OsStr - std::ffi (Rust 1.100.1): https://doc.rust-lang.org/std/ffi/struct.OsStr.html; os_str_bytes 7.2.1 - Docs.rs: https://docs.rs/os_str_bytes/latest/os_str_bytes/
- [3] rn_mx0tr1w2u430 — Lossy OsStr conversions (to_string_lossy, display) are information-losing and unusable for path classification round-trips (verified). Struct OsStr - std::ffi (Rust 1.100.1): https://doc.rust-lang.org/std/ffi/struct.OsStr.html; Trait ByteSlice - bstr 1.14.0 - Docs.rs: https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html
- [4] rn_mx0tr1w2apxi — Windows OS strings are u16/UTF-16 based and can hold invalid sequences, capping byte-level path handling (checked). Module std::ffi (Rust 1.100.1): https://doc.rust-lang.org/std/ffi/index.html; Struct OsStr - std::ffi (Rust 1.100.1): https://doc.rust-lang.org/std/ffi/struct.OsStr.html; Trait ByteSlice - bstr 1.14.0 - Docs.rs: https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html
- [5] rn_mx0tr1w2h923 — Std alone covers component checks, extension extraction, and ASCII case-insensitive equality on non-UTF-8 paths (verified). Struct Path - std::path (Rust 1.100.1): https://doc.rust-lang.org/std/path/struct.Path.html; Struct OsStr - std::ffi (Rust 1.100.1): https://doc.rust-lang.org/std/ffi/struct.OsStr.html
- [6] rn_mx0tr1w2ofrp — bstr's ecosystem ships a ready path classifier: globset (same author) matches globs over paths and depends on bstr (verified). globset 0.4.22 - Docs.rs: https://docs.rs/globset/latest/globset/
- [7] rn_mx0tr1w2op7q — bstr ByteSlice supplies the full primitive set for byte-level path classification, including OsStr/Path bridges (checked). Trait ByteSlice - bstr 1.14.0 - Docs.rs: https://docs.rs/bstr/latest/bstr/trait.ByteSlice.html
- [8] rn_mx0tr1w3hjuy — ripgrep's crate stack is the strongest bstr workload-fit evidence: ripgrep depends on bstr directly (verified). crates.io API - ripgrep 15.1.0 dependencies: https://crates.io/api/v1/crates/ripgrep/15.1.0/dependencies; globset 0.4.22 - Docs.rs: https://docs.rs/globset/latest/globset/
- [9] rn_mx0u15bi3o2v — bstr 1.14.0 is the current stable release, published 2026-11-18 (checked). bstr - crates.io API JSON: https://crates.io/api/v1/crates/bstr
- [10] rn_mx0u15bn65xg — bstr license field is exactly MIT OR Apache-2.0, dual-licensed at user option (verified). bstr - crates.io API JSON: https://crates.io/api/v1/crates/bstr; bstr Cargo.toml (master): https://raw.githubusercontent.com/BurntSushi/bstr/master/Cargo.toml; bstr LICENSE-MIT: https://raw.githubusercontent.com/BurntSushi/bstr/master/LICENSE-MIT; bstr LICENSE-APACHE: https://raw.githubusercontent.com/BurntSushi/bstr/master/LICENSE-APACHE; bstr README (License section): https://raw.githubusercontent.com/BurntSushi/bstr/master/README.md
- [11] rn_mx0u15bpdb1d — bstr exposes no ByteString type: the primary owned byte string type is BString (verified). crate bstr 1.14.0 - docs.rs item list: https://docs.rs/bstr/latest/bstr/; docs.rs 404 page for bstr::ByteString: https://docs.rs/bstr/latest/bstr/struct.ByteString.html; bstr src/lib.rs (master) re-exports: https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs
- [12] rn_mx0u15bqgv3g — bstr::BString is the owned growable byte string, BStr the borrowed view; Bytes is an iterator, not a string type (verified). BString in bstr - docs.rs 1.14.0: https://docs.rs/bstr/latest/bstr/struct.BString.html; BStr in bstr - docs.rs 1.14.0: https://docs.rs/bstr/latest/bstr/struct.BStr.html; Bytes in bstr - docs.rs 1.14.0: https://docs.rs/bstr/latest/bstr/struct.Bytes.html
- [13] rn_mx0u15bsyctx — bstr has no OsStrBytes or PathBytes traits; the sealed traits ByteSlice and ByteVec carry path access (verified). docs.rs 404 page for bstr::OsStrBytes: https://docs.rs/bstr/latest/bstr/trait.OsStrBytes.html; bstr src/lib.rs (master) crate docs: https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs; bstr src/ext_slice.rs (master) ByteSlice docs: https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs
- [14] rn_mx0u2y0edurj — bstr path byte access comes from ByteSlice::from_path and ByteVec::from_path_buf plus into_path_buf (verified). bstr src/ext_slice.rs (master): https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs; bstr src/ext_vec.rs (master): https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_vec.rs; crate bstr 1.14.0, section File paths and OS strings: https://docs.rs/bstr/latest/bstr/
- [15] rn_mx0u2y0hoe7p — bstr author states bstr cannot losslessly round-trip non-UTF-16 Windows paths; os_str_bytes re-implements WTF-8 (verified). bstr src/lib.rs (master), section File paths and OS strings: https://raw.githubusercontent.com/BurntSushi/bstr/master/src/lib.rs; crate bstr 1.14.0 on docs.rs, section File paths and OS strings: https://docs.rs/bstr/latest/bstr/
- [16] rn_mx0u2y0latpn — bstr covers byte-path operations: find/replace, char and Unicode iterators, case conversion, trim/split, io line reading (checked). bstr src/ext_slice.rs (master) ByteSlice method signatures: https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_slice.rs; bstr src/ext_vec.rs (master) ByteVec method signatures: https://raw.githubusercontent.com/BurntSushi/bstr/master/src/ext_vec.rs; bstr README, Future work section: https://raw.githubusercontent.com/BurntSushi/bstr/master/README.md
- [17] rn_mx0u2y0oditp — ripgrep and globset both depend on bstr 1.x, pinning bstr = 1.7.0 and 1.6.2 with std-only features (checked). ripgrep workspace Cargo.toml (master): https://raw.githubusercontent.com/BurntSushi/ripgrep/master/Cargo.toml; ripgrep globset Cargo.toml (master): https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/globset/Cargo.toml; grep-printer Cargo.toml (master): https://raw.githubusercontent.com/BurntSushi/ripgrep/master/crates/printer/Cargo.toml
- [18] rn_mx0u9mqwsp84 — os_str_bytes current release is 7.2.1, published 2026-07-16 (checked). crates.io API: os_str_bytes metadata: https://crates.io/api/v1/crates/os_str_bytes; docs.rs crate os_str_bytes 7.2.1: https://docs.rs/os_str_bytes
- [19] rn_mx0u9mqyrbgl — os_str_bytes 7.x API: OsStrBytes/OsStrBytesExt/OsStringBytes traits + RawOsStr/RawOsString wrappers; no ByteString (verified). docs.rs crate os_str_bytes 7.2.1 (root): https://docs.rs/os_str_bytes; docs.rs 6.6.1 ByteString item page (404): https://docs.rs/os_str_bytes/6.6.1/os_str_bytes/struct.ByteString.html
- [20] rn_mx0u9mr00o2n — OsStrBytes trait converts std OsStr and Path to/from raw bytes, losslessly for invalid UTF-8 (verified). docs.rs os_str_bytes 7.2.1 trait OsStrBytes: https://docs.rs/os_str_bytes/latest/os_str_bytes/trait.OsStrBytes.html
- [21] rn_mx0u9mr149e8 — os_str_bytes deliberately leaves its byte encoding unspecified; docs never name WTF-8 or claim Windows byte validity (verified). docs.rs crate os_str_bytes 7.2.1 (root, Encoding Conversions & User Input sections): https://docs.rs/os_str_bytes; docs.rs crate os_str_bytes 7.2.1 (Encoding Conversions): https://docs.rs/os_str_bytes
- [22] rn_mx0u9mr2xjfb — os_str_bytes is dual-licensed MIT OR Apache-2.0 (crates.io field + LICENSE-MIT, LICENSE-APACHE, COPYRIGHT) (verified). crates.io API: os_str_bytes metadata: https://crates.io/api/v1/crates/os_str_bytes; os_str_bytes COPYRIGHT file: https://raw.githubusercontent.com/dylni/os_str_bytes/master/COPYRIGHT; os_str_bytes LICENSE-MIT: https://raw.githubusercontent.com/dylni/os_str_bytes/master/LICENSE-MIT; GitHub: dylni/os_str_bytes: https://github.com/dylni/os_str_bytes
- [23] rn_mx0u9mr4rc5q — os_str_bytes is actively maintained: releases through 2026-07-16 and last commit 2026-09-26 (checked). GitHub API: os_str_bytes commits: https://api.github.com/repos/dylni/os_str_bytes/commits?per_page=3; GitHub: dylni/os_str_bytes: https://github.com/dylni/os_str_bytes; crates.io API: os_str_bytes metadata: https://crates.io/api/v1/crates/os_str_bytes
- [24] rn_mx0u9mr66kvw — os_str_bytes adoption: 213M+ all-time downloads; v6.6.1 alone ~87.6M, driven by the clap 3.x-era ecosystem (checked). crates.io API: os_str_bytes metadata: https://crates.io/api/v1/crates/os_str_bytes; crates.io API: os_str_bytes reverse dependencies: https://crates.io/api/v1/crates/os_str_bytes/reverse_dependencies
- [25] rn_mx0u9mr7kh5n — Current clap does not depend on os_str_bytes; clap 3.0.x and clap_lex 0.2/0.3.x did; clap noted removal in 4.1.14 (verified). clap_builder 4.6.10 Cargo.toml (master, 2026-11-28): https://raw.githubusercontent.com/clap-rs/clap/master/clap_builder/Cargo.toml; clap_builder 4.5.0 Cargo.toml (tag v4.5.0): https://raw.githubusercontent.com/clap-rs/clap/v4.5.0/clap_builder/Cargo.toml; clap CHANGELOG (master): https://raw.githubusercontent.com/clap-rs/clap/master/CHANGELOG.md; crates.io API: clap 3.0.0 dependencies: https://crates.io/api/v1/crates/clap/3.0.0/dependencies; crates.io API: clap_lex 0.2.4 dependencies: https://crates.io/api/v1/crates/clap_lex/0.2.4/dependencies
- [26] rn_mx0u9mr8wleu — os_str_bytes' docs position the crate against bstr: bstr input conversion rejects some valid platform strings (checked). docs.rs crate os_str_bytes 2.4.0 (root): https://docs.rs/os_str_bytes/2.4.0/os_str_bytes/index.html; docs.rs crate os_str_bytes 7.2.1 (User Input section): https://docs.rs/os_str_bytes
- [27] rn_mx0u9mr9pd4g — The os_str_bytes canonical repository is github.com/dylni/os_str_bytes; dnstwntd/os-str-bytes is 404 (verified). crates.io API: os_str_bytes metadata: https://crates.io/api/v1/crates/os_str_bytes; GitHub (404): https://github.com/dnstwntd/os-str-bytes
