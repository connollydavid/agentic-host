---
name: memory-recall
description: Recall recorded project history and past decisions from the memory log; use when a task depends on what the project recorded before.
---

# Memory recall

The repository `MEMORY.md` is a large append-only log of recorded decisions.
It does not fit in a small context window, so do not read, print or grep the
whole file. Recall through the paged memory commands instead:

1. Find candidate entries with the index:
   `host-lifecycle memory index --query "<distinctive words>" --limit 20`
   The query is case-insensitive over each entry's title, date and id. Pass the
   distinctive word from the question (a tool name, a date, a feature).
2. Read the entry by its id:
   `host-lifecycle memory read <id>`
   That returns at most 8 KiB. If it ends with
   `[next offset N of M bytes]` and the answer was not in the slice, ask for
   the next slice: `host-lifecycle memory read <id> --offset <N>`.
3. Stop when the answer is in hand: answer from the entry you read, naming its
   date, and do not pull further entries.

If the index finds nothing, try a different word before giving up. Never read
`MEMORY.md` whole with `read`, `cat`, `head`, `tail` or a broad `grep`.
