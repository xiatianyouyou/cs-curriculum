#!/usr/bin/env bash
# Lecture 2 exercise 2: marco saves cwd, polo returns to it.
# Usage: source marco.sh; marco; cd /somewhere; polo
# Functions (not a script) because they must change the current shell's cwd.

marco() {
  MARCO_DIR="$PWD"
  echo "marco: saved $MARCO_DIR"
}

polo() {
  if [[ -z "${MARCO_DIR:-}" ]]; then
    echo "polo: no marco saved yet" >&2
    return 1
  fi
  cd "$MARCO_DIR" || return 1
  echo "polo: back in $PWD"
}
