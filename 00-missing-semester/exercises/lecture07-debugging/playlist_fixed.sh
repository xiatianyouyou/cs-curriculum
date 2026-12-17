#!/bin/sh
for f in *.m3u; do
  [ -e "$f" ] || continue
  if grep -qi 'hq.*mp3' -- "$f"; then
    printf 'Playlist %s contains a HQ file in mp3 format\n' "$f"
  fi
done
