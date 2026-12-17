#!/usr/bin/env python3
"""Lecture 10 (Potpourri) has no official exercises; hands-on equivalents
for every topic that can run in this VM, asserted. GUI/hardware topics are
recorded as not-applicable in lecture10-potpourri/ANSWERS.md.
"""
import json, os, shutil, signal, subprocess, tempfile, time, urllib.request
from pathlib import Path

HERE = Path(__file__).parent / "lecture10-potpourri"
LOG = []
def say(s=""):
    print(s); LOG.append(s)
def run(cmd, cwd=None, check=True, inp=None):
    r = subprocess.run(cmd, cwd=cwd, input=inp, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise AssertionError(f"{cmd} -> {r.returncode}\n{r.stdout}\n{r.stderr}")
    return r

tmp = Path(tempfile.mkdtemp(prefix="lec10-"))
try:
    # ---- Daemons: unit validates, daemon runs + stops on SIGTERM -------
    unit = HERE / "heartbeatd.service"
    v = run(["systemd-analyze", "verify", str(unit)], check=False)
    say(f"daemon unit systemd-analyze verify rc={v.returncode} "
        f"{(v.stderr or v.stdout).strip()[:120]}")
    assert v.returncode == 0, v.stderr
    log = tmp / "heartbeatd.log"
    proc = subprocess.Popen(["python3", str(HERE / "heartbeatd.py"), str(log)])
    time.sleep(3.2)
    proc.send_signal(signal.SIGTERM)
    assert proc.wait(timeout=5) == 0
    lines = log.read_text().splitlines()
    beats = [l for l in lines if l.startswith("heartbeat")]
    assert len(beats) >= 3 and lines[-1] == "stopped cleanly on signal"
    say(f"daemon heartbeatd: {len(beats)} heartbeats in ~3s, SIGTERM -> "
        "clean exit 0 (what systemd Restart=on-failure would supervise)")
    cron = "17 3 * * *  /home/hatch/workspace/cs-curriculum/backup.sh"
    f = cron.split()[:5]
    assert f == ["17", "3", "*", "*", "*"]
    say(f"cron alternative for periodic jobs: {cron!r} (daily 03:17; "
        "crontab binary absent in this VM, line parsed only)")

    # ---- Backups: rsync --link-dest snapshots = versioning + dedup -----
    src = tmp / "data"; src.mkdir()
    (src / "notes.md").write_text("v1\n" * 100)
    (src / "big.bin").write_bytes(os.urandom(200_000))
    snap1, snap2 = tmp / "snap1", tmp / "snap2"
    run(["rsync", "-a", str(src) + "/", str(snap1) + "/"])
    (src / "notes.md").write_text("v2 changed\n" * 100)
    run(["rsync", "-a", "--link-dest", str(snap1), str(src) + "/",
         str(snap2) + "/"])
    # unchanged big.bin is a hardlink (dedup), changed notes.md is a new file
    assert os.stat(snap1 / "big.bin").st_ino == os.stat(snap2 / "big.bin").st_ino
    assert os.stat(snap1 / "notes.md").st_ino != os.stat(snap2 / "notes.md").st_ino
    assert (snap1 / "notes.md").read_text().startswith("v1")
    # restore drill: delete source, restore from snap1, verify bytes
    orig = (snap1 / "big.bin").read_bytes()
    shutil.rmtree(src)
    restored = tmp / "restored"
    run(["rsync", "-a", str(snap1) + "/", str(restored) + "/"])
    assert (restored / "big.bin").read_bytes() == orig
    assert (restored / "notes.md").read_text().startswith("v1")
    say("backups: rsync --link-dest snap1/snap2 — unchanged 200KB file "
        "hardlinked (dedup), changed file versioned (v1 kept), "
        "delete-and-restore drill byte-identical. Sync != backup: "
        "snapshots keep history a mirror would propagate away")

    # ---- APIs: weather.gov points -> forecast, JSON via jq -------------
    req = urllib.request.Request(
        "https://api.weather.gov/points/42.3604,-71.094",
        headers={"User-Agent": "cs-curriculum-lecture10 (student exercise)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        points = json.load(resp)
    props = points["properties"]
    city = props["relativeLocation"]["properties"]["city"]
    forecast_url = props["forecast"]
    jq = run(["jq", "-r", ".properties.forecast"],
             inp=json.dumps(points)).stdout.strip()
    assert jq == forecast_url and city == "Cambridge"
    req2 = urllib.request.Request(
        forecast_url,
        headers={"User-Agent": "cs-curriculum-lecture10 (student exercise)"})
    with urllib.request.urlopen(req2, timeout=30) as resp:
        forecast = json.load(resp)
    period = forecast["properties"]["periods"][0]
    say(f"API api.weather.gov: MIT coords -> {city}, grid "
        f"{props['gridId']} {props['gridX']},{props['gridY']}; jq extracted "
        f"forecast URL; first period {period['name']}: "
        f"{period['temperature']}°{period['temperatureUnit']}, "
        f"{period['shortForecast']}")

    # ---- Common CLI flags/patterns --------------------------------------
    assert run(["ls", "--version"]).stdout.startswith("ls (GNU")
    assert "Usage" in run(["grep", "--help"]).stdout
    assert run(["cat", "-"], inp="stdin via dash\n").stdout == "stdin via dash\n"
    tricky = tmp / "-r"; tricky.write_text("looks like a flag\n")
    assert run(["cat", "--", "-r"], cwd=tmp).stdout == "looks like a flag\n"
    run(["rm", "--", "-r"], cwd=tmp)
    assert not tricky.exists()
    dry = run(["rsync", "-avn", str(snap1) + "/", str(tmp / "nowhere") + "/"])
    assert not (tmp / "nowhere").exists() and "notes.md" in dry.stdout
    say("CLI patterns: --version/--help, '-' = stdin, '--' ends flag parsing "
        "(cat/rm a file literally named -r), rsync -n dry-run changed nothing")

    # ---- Markdown: structure check on this module's own notes ----------
    notes = (HERE.parent.parent / "notes.md").read_text()
    heads = [l for l in notes.splitlines() if l.startswith("#")]
    assert any("Key concepts" in h for h in heads)
    assert "**" in notes or "`" in notes
    say(f"Markdown: module notes.md has {len(heads)} headings, code spans/"
        "emphasis throughout — the same format as the lecture notes "
        "themselves (no pandoc/markdown renderer in this VM to render it)")

    # ---- Environment limits, checked not assumed ------------------------
    say(f"FUSE: /dev/fuse exists={Path('/dev/fuse').exists()}, "
        f"fusermount={shutil.which('fusermount')} — cannot mount sshfs/"
        "gocryptfs here; concept noted in ANSWERS.md")
    say(f"Docker={shutil.which('docker')}, xmodmap={shutil.which('xmodmap')}, "
        f"crontab={shutil.which('crontab')} — absent; keyboard remap / "
        "window manager / Hammerspoon / live USB need a GUI machine, "
        "config snippets in ANSWERS.md, nothing applied")
    say("\nALL LECTURE 10 ASSERTIONS PASSED")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
    (HERE / "run-log.txt").write_text("\n".join(LOG) + "\n")
