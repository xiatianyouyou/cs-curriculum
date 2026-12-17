#!/usr/bin/env bash
# Backup study notes with a timestamp.
# Fixed 2026-12-14 morning: prune existing backup-*/ folders so a backup
# never copies an older backup into itself (the first version nested them).
set -euo pipefail
src="${1:-.}"
dest="backup-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$dest"
find "$src" -maxdepth 2 -type d -name 'backup-*' -prune -o \
  -type f -name '*.md' -print0 |
  while IFS= read -r -d '' f; do
    mkdir -p "$dest/$(dirname "$f")"
    cp -- "$f" "$dest/$f"
  done
echo "Backed up markdown notes to $dest"
