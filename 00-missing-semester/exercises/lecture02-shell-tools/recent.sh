#!/usr/bin/env bash
# Lecture 2 exercise 5 (advanced): list files by recency, newest first.
# Usage: recent.sh <dir> [count]   (default count: 10)
# -printf '%T@' = mtime as epoch float; sort -rn = newest first.
set -euo pipefail

dir="${1:?usage: recent.sh <dir> [count]}"
count="${2:-10}"

find "$dir" -type f -printf '%T@ %p\n' | sort -rn | head -n "$count" |
  while read -r _ path; do
    echo "$path"
  done
