#!/usr/bin/env bash
# Lecture 2 exercise 3: the rarely-failing command from the lecture.

n=$(( RANDOM % 100 ))

if [[ $n -eq 42 ]]; then
  echo "Something went wrong"
  >&2 echo "The error was using magic numbers"
  exit 1
fi

echo "Everything went according to plan"
