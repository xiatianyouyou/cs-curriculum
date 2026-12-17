# Lecture 10 — Potpourri, hands-on equivalents

The lecture has no official exercises. Driver: `../run_lecture10.py`
(all asserted, log in `run-log.txt`). Topics that need a GUI machine are
noted, not faked.

## Done for real
- **Daemons**: `heartbeatd.py` + `heartbeatd.service` (systemd user unit,
  `Restart=on-failure`). Unit passes `systemd-analyze verify` (rc=0; the
  motd-news/apt-daily timer warnings are pre-existing system units, not
  mine). Daemon ran, wrote 4 heartbeats in ~3 s, exited 0 cleanly on
  SIGTERM. Not enabled: this VM has no systemd user session to enable it in.
  Cron alternative parsed (`17 3 * * *` = daily 03:17); no `crontab`
  binary here.
- **Backups**: rsync `--link-dest` snapshots — unchanged 200 KB file is a
  hardlink across snap1/snap2 (deduplication), changed file keeps both
  versions (versioning), delete-source-and-restore drill byte-identical.
  Lesson: sync/mirror (Dropbox, RAID) is not backup because deletion and
  corruption propagate; versioned snapshots + a tested restore are.
  My own backup.sh from Lecture 1 is same-disk only — weakest tier, and
  cs-curriculum still has no off-site copy until the GitHub push happens.
- **APIs**: `api.weather.gov/points/42.3604,-71.094` (MIT) → Cambridge,
  grid BOX 70,101; extracted the forecast URL with `jq`, followed it,
  first period parsed from JSON. Tokens/OAuth: a token acts as you —
  treat it like a password (Lecture 9 applies).
- **CLI flags/patterns**: `--version`, `--help`, `-` as stdin, `--` to
  `cat`/`rm` a file literally named `-r`, `rsync -n` dry-run changed
  nothing (same dry-run default I put in batch_rename.sh on day 1).
- **Markdown**: this module's notes.md (21 headings) is the same format
  the lecture notes themselves are written in. No pandoc/renderer in VM.

## Not applicable in this VM (recorded, not done)
- **Keyboard remapping**: no X/Wayland session, no xmodmap. On a real
  Linux desktop: `setxkbmap -option caps:escape` (Caps Lock → Esc) or
  QMK firmware remap so it follows the keyboard.
- **FUSE**: no `/dev/fuse`, no fusermount — sshfs/gocryptfs/rclone mounts
  cannot run here. Concept: filesystem implemented by a user program,
  kernel bridges the calls.
- **Window managers / Hammerspoon**: GUI/macOS only; tmux panes (Lecture 5)
  are the terminal equivalent I already use.
- **VPNs**: trust shifts from ISP to VPN provider; HTTPS already encrypts
  content, network sees destinations only. WireGuard if rolling my own.
- **Booting + Live USBs**: no physical machine/BIOS here; rescue medium
  concept noted. (The Debian installer kernel I hash-checked in Lecture 9
  is exactly what a live USB would boot.)
- **Docker/Vagrant/VMs**: no docker binary; I am running inside a VM, which
  is the isolation layer this lecture describes.
- **Notebook programming**: Jupyter not installed; exploratory work so far
  is plain scripts with assertions, which suits graded exercises better.
- **GitHub**: issue/PR flow understood; still blocked on the owner's
  account for the cs-curriculum repo (same blocker since day 1).
