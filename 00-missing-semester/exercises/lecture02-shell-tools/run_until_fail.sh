#!/usr/bin/env bash
# Lecture 2 exercise 3: run flaky.sh until it fails, capture stdout/stderr
# of the failing run to files, print everything, report the run count.
# Usage: run_until_fail.sh [script]   (default: flaky.sh beside this file)
set -uo pipefail

script="${1:-$(dirname "$0")/flaky.sh}"
out_file="$(mktemp)"
err_file="$(mktemp)"
trap 'rm -f "$out_file" "$err_file"' EXIT

count=0
while true; do
  count=$((count + 1))
  if "$script" >"$out_file" 2>"$err_file"; then
    continue
  fi
  echo "Failed on run #$count"
  echo "== stdout =="
  cat "$out_file"
  echo "== stderr =="
  cat "$err_file"
  break
done
