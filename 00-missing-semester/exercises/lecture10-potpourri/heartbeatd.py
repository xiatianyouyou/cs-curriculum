#!/usr/bin/env python3
"""Tiny daemon for Lecture 10: appends a heartbeat line every second.

Run by systemd via heartbeatd.service, or directly for the exercise.
Stops cleanly on SIGTERM (systemd's default stop signal).
"""
import signal, sys, time
from pathlib import Path

log = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/heartbeatd.log")
running = True

def stop(signum, frame):
    global running
    running = False

signal.signal(signal.SIGTERM, stop)
signal.signal(signal.SIGINT, stop)
n = 0
while running:
    n += 1
    with log.open("a") as f:
        f.write(f"heartbeat {n} {time.strftime('%H:%M:%S')}\n")
    time.sleep(1)
with log.open("a") as f:
    f.write("stopped cleanly on signal\n")
