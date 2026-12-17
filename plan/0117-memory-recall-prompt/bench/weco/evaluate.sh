#!/usr/bin/env bash
# The Weco eval entry point, run with the workspace as the working directory.
exec python3 ../evaluate.py --candidate "$PWD/optimize.md" --split dev --draws 2 --workers 4
