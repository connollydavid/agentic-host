#!/usr/bin/env bash
# The Weco eval entry point, run with the workspace as the working directory.
# The runner stays at its committed bench location so its BENCH (tasks, kit)
# and REPO (the pinned MEMORY.md blob) paths resolve; it only reads there.
exec python3 /opt/repo/agentic-host/plan/0118-memory-standing-rules/bench/evaluate.py \
  --candidate "$PWD/optimize.md" --split dev --draws 1 --workers 2
