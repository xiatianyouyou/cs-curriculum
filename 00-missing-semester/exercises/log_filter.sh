#!/usr/bin/env bash
# Filter a log file: show ERROR lines, then count lines per level.
# Usage: log_filter.sh <logfile>
set -euo pipefail
log="${1:?usage: log_filter.sh <logfile>}"
echo "== ERROR lines =="
grep -E '\bERROR\b' "$log" || echo "(none)"
echo "== counts by level =="
grep -oE '\b(INFO|WARN|ERROR|DEBUG)\b' "$log" | sort | uniq -c | sort -rn || true
