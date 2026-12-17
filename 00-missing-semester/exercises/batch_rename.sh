#!/usr/bin/env bash
# Batch-rename *.txt to *.md in a directory. Dry-run unless --apply is given.
# Usage: batch_rename.sh <dir> [--apply]
set -euo pipefail
dir="${1:?usage: batch_rename.sh <dir> [--apply]}"
apply="${2:-}"
shopt -s nullglob
count=0
for f in "$dir"/*.txt; do
  target="${f%.txt}.md"
  if [[ -e "$target" ]]; then
    echo "SKIP (target exists): $f -> $target"
    continue
  fi
  if [[ "$apply" == "--apply" ]]; then
    mv -- "$f" "$target"
    echo "RENAMED: $f -> $target"
  else
    echo "WOULD RENAME: $f -> $target"
  fi
  count=$((count + 1))
done
echo "total: $count"
