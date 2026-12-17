#!/usr/bin/env python3
"""Lecture 5 demo: capture SIGINT and ignore it; SIGQUIT/SIGTERM still work.
Based on the lecture's minimal example, plus a SIGTERM handler that exits
gracefully so both paths can be tested."""
import signal, sys, time

def on_int(signum, frame):
    print("\nI got a SIGINT, but I am not stopping", flush=True)

def on_term(signum, frame):
    print("\nI got a SIGTERM, exiting gracefully", flush=True)
    sys.exit(0)

signal.signal(signal.SIGINT, on_int)
signal.signal(signal.SIGTERM, on_term)

i = 0
while True:
    time.sleep(0.1)
    print("\r{}".format(i), end="", flush=True)
    i += 1
