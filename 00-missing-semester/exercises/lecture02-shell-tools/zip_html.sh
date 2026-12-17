#!/usr/bin/env bash
# Lecture 2 exercise 4: recursively find all HTML files and zip them.
# -print0 / xargs -0 so filenames with spaces survive.
# Usage: zip_html.sh <dir> <archive.zip>
set -euo pipefail

dir="${1:?usage: zip_html.sh <dir> <archive.zip>}"
archive="${2:?usage: zip_html.sh <dir> <archive.zip>}"

find "$dir" -type f -iname '*.html' -print0 | xargs -0 zip "$archive"
echo "zipped HTML files from $dir into $archive"
