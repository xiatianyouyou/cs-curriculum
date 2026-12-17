#!/bin/bash
# Lecture 5 Job control ex2: pidwait — wait for a pid that is NOT our child.
# `wait` only works for child processes; kill -0 sends no signal but its
# exit status tells whether the process exists.
# Gotcha found by running it (2026-12-16): a finished-but-unreaped process
# is a zombie, and kill -0 still succeeds on zombies, so naive pidwait
# loops forever. Check /proc/<pid>/stat state 'Z' and treat it as done.
pidwait() {
    local pid=$1 state
    while kill -0 "$pid" 2>/dev/null; do
        state=$(awk '{print $3}' "/proc/$pid/stat" 2>/dev/null) || break
        [ "$state" = "Z" ] && break
        sleep 0.2   # avoid busy-waiting / wasting CPU
    done
}
# Allow use as a script too: ./pidwait.sh <pid>
if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
    pidwait "$1"
fi
