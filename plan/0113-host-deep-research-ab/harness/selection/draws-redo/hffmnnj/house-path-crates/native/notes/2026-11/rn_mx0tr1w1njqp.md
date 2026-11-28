---
{
  "id": "rn_mx0tr1w1njqp",
  "title": "std::os::unix::ffi::OsStrExt docs (Rust 1.100.1)",
  "kind": "source",
  "summary": "Unix-only trait page read 2026-11-28: from_bytes/as_bytes give direct byte views of OsStr, explicitly 'Available on Unix only'.",
  "topics": [
    "rust/cli",
    "rust/paths"
  ],
  "sources": [
    {
      "url": "https://doc.rust-lang.org/std/os/unix/ffi/trait.OsStrExt.html",
      "title": "Trait OsStrExt - std::os::unix::ffi (Rust 1.100.1)",
      "accessedAt": "2026-11-28",
      "quote": "Available on Unix only."
    }
  ],
  "confidence": "unverified",
  "volatility": "stable",
  "links": [],
  "createdAt": "2026-11-28T19:49:58.225Z",
  "updatedAt": "2026-11-28T19:49:58.225Z",
  "runId": "rr_mx0t6gvj"
}
---

URL: https://doc.rust-lang.org/std/os/unix/ffi/trait.OsStrExt.html (std 1.100.1). Trait: fn from_bytes(slice: &[u8]) -> &Self; fn as_bytes(&self) -> &[u8]. 'Available on Unix only.' 'This trait cannot be implemented outside std.' Confirms the exact byte view of OsStr exists only on Unix; other platforms need std::ffi::index conversions or unsafe as_encoded_bytes.
