#!/bin/bash
# Lecture 5 Job control ex1: start sleep 10000, background it (Ctrl-Z/bg
# equivalent: SIGSTOP then bg), find it with pgrep -af, kill it with pkill
# without ever typing the pid.
# NOTE: this must be a script file, not bash -c '...': with bash -c the
# parent shell's own command line contains the pattern string, so
# pkill -f matches and kills the parent shell too (learned the hard way).
set -m   # enable job control in non-interactive shell
sleep 10000 &
pid=$!
kill -STOP %1        # like Ctrl-Z (SIGTSTP); STOP cannot be caught
sleep 0.2; jobs
bg %1                # continue in background
sleep 0.2; jobs
echo "pgrep finds:"
pgrep -af 'sleep 1000[0]'
pkill -f 'sleep 1000[0]'
sleep 0.3
if kill -0 "$pid" 2>/dev/null; then echo STILL-ALIVE; else echo KILLED-BY-PKILL; fi
