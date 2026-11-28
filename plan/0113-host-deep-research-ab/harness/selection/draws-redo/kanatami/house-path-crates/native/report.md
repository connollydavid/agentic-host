# Phase 4 — Loop analysis after cycle 2 (decision: continue to cycle 3)

## State of evidence (dedup across A,B,C,D,E,F,G,H,I + adjudication)
All core claims now have ≥2 independent official sources:
- Licenses: bstr `MIT OR Apache-2.0` (COPYING + Cargo.toml + crates.io API + docs.rs) ; os_str_bytes `MIT OR Apache-2.0` (COPYRIGHT + Cargo.toml + crates.io API + deps.dev). IDENTICAL.
- Types: bstr = `BStr`/`BString` (+ ByteSlice/ByteVec conversions; **no path type, no path module** — verified to lib.rs source). os_str_bytes = `RawOsStr`/`RawOsString` + sealed `OsStrBytesExt`/`OsStrBytes`/`OsStringBytes` on `OsStr`/`Path`(/`OsString`/`PathBuf`); **no path type ever existed there either** (all-items sweep ×8 majors).
- Semantics: bstr = byte-first, zero-cost Unix, error/lossy Windows (options 2/3); os_str_bytes = lossless both platforms (option 1, WTF-8), own interchange encoding forbidden for storage; v7 str-methods now zero-alloc on Windows via std `as_encoded_bytes`.
- Classification fit: bstr composes with regex::bytes + globset (byte candidates) + Unicode-aware case ops; os_str_bytes = literal-patterns-only, no regex, no case-insensitive.
- Cross-quotes: each crate's docs characterize the other (bstr→os_str_bytes "re-encodes WTF-8, not zero cost, not clearly a good thing"; os_str_bytes→bstr "rejects some byte sequences… undesirable for reliable path handling").
- Ecosystem: clap dropped os_str_bytes (0.4.0 build-size; 0.7.0 soundness→std API); globset/ignore (the de-facto path classification stack) = bstr-based; RUSTSEC: os_str_bytes one historical HIGH (patched 2020, ≥2.0.0), bstr zero.

## Remaining gaps worth a cycle (→ cycle 3)
1. **std roadmap 2025–2026** (decision-relevant for "adopt vs DIY"): `OsStr::split_at` "future stabilization" (os_str_bytes 7.2.1 supports it early); `slice_encoded_bytes` #118485 status; libs-team#306 (OsStr substring); rust#109350 (OsStr patterns). Any 2025–2026 threads showing the recommended stack?
2. **bstr's stance on `as_encoded_bytes`**: does bstr 1.14 use it internally anywhere (it claims WTF-8 is inaccessible — if its code doesn't use as_encoded_bytes, docs are stale AND its Windows behavior still strictly option-2/3)? GitHub code search + issue search.
3. **RustSec packages pages** for bstr (verify "no advisories" verbatim) + quick check of globset/regex-automata (adjacent trust).
4. typed-path maintenance stats (only if report cites it) — cheap include.

## Cycle 3 design (3 workers, parallel)
- J: std OsStr API roadmap + latest community recommendation threads (2025–2026).
- K: bstr internals/issue tracker re as_encoded_bytes + RustSec pages.
- L: os_str_bytes v7 perf claims verification (windows/convert current role) + typed-path stats + gix-path adoption scale.

## Stop condition forecast
If cycle 3 closes these, cycles 4–5 (protocol minimum) should be confirmation-oriented: adversarial/counter-evidence sweep ("reasons NOT to adopt bstr", Windows-only-house scenarios, alternative crates: camino-utf8? wtf8 crate status), reproducibility spot-checks of the exact type/license strings, and a decision-cost model pass. That satisfies min-5 without fishing.
