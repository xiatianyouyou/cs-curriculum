# Lecture 5 — Command-line Environment (2026-12-16)

Source: https://missing.csail.mit.edu/2020/command-line/ (read in full).
Driver: `../run_lecture05_06.py`, outputs in `run-log.txt`. Every item below
was executed unless marked BLOCKED.

## Job control
1. `sleep 10000` backgrounded, stopped (`kill -STOP %1`, the Ctrl-Z
   equivalent), continued with `bg %1`, found with `pgrep -af`, killed with
   `pkill -f` without typing the pid — see `job_control.sh`.
   Gotcha learned for real: running this via `bash -c '...'` makes the
   parent shell's own command line contain the pattern, so `pkill -f`
   kills the parent too. It has to be a script file (and the `[0]` bracket
   trick keeps the pattern from matching itself).
2. `wait $!` for a child process; `pidwait` (`pidwait.sh`) using
   `kill -0` + `sleep 0.2` for a process started in a *different* bash
   session, where `wait` cannot work. Measured blocking time in run-log.
   Second gotcha, found by hanging for real: a finished-but-unreaped
   process is a zombie and `kill -0` still succeeds on it, so naive
   pidwait loops forever; fixed by checking `/proc/<pid>/stat` state `Z`.
- Signals: `sigint.py` captures SIGINT and keeps running (2× SIGINT
  ignored), SIGQUIT kills it (exit -3), SIGTERM exits gracefully (exit 0).
  `nohup sleep` survives SIGHUP. SIGKILL/SIGSTOP cannot be caught.

## Terminal multiplexer
tmux 3.4 is installed. Created detached session `study` with windows
`main`/`logs`, split `main` into panes, sent keys, captured pane output,
verified config (`mouse on`, `history-limit 10000`) from
`../dotfiles/tmux.conf`, killed the session. Creating detached + inspecting
from outside is the same mechanism as `<C-b> d` detach / `tmux a` reattach.
Lecture keybindings: `<C-b> c` new window, `p`/`n`/`N` switch, `,` rename,
`w` list, `"`/`%` split, arrows move, `z` zoom, `[` scrollback.

## Aliases
1. `alias dc='cd'` in `../dotfiles/bashrc`, verified in interactive bash
   (`dc /tmp` works), along with `ll`, `la`/`lla` (composition), `gs`, `gc`,
   `mv -i`, `mkdir -p`, `df -h`. `\ls` bypasses an alias; `unalias` removes.
2. Top-10 history pipeline: this VM has no `~/.bash_history` (commands
   arrive through a tool, no interactive shell), so the pipeline was run
   on a synthetic history file to verify it works — not presented as real
   usage data.

## Dotfiles
1–3. `../dotfiles/` folder under version control (this repo), configs for
   bash (custom PS1 + aliases), git, inputrc (vi mode), tmux; `install.sh`
   symlinks everything into `$HOME`, backing up pre-existing real files,
   idempotent on re-run.
4. Tested on a fresh fake HOME (`/tmp/fakehome-lecture05`) as the new-VM
   stand-in: symlinks resolve, aliases + PS1 load, `git graph` alias and
   excludesfile resolve, tmux loads the config.
5. Migrated: bash/git/inputrc/tmux here; vimrc already tracked at
   `../lecture03-editors/vimrc.mine` (= `~/.vimrc`); ssh config kept as
   `ssh_config.example` template only (never publish real hosts/ports).
6. BLOCKED: publish on GitHub — needs the user's GitHub account (same
   blocker as pushing cs-curriculum).

## Remote machines
1. Key pair already exists in `~/.ssh/` (only the `.pub` fingerprint was
   inspected). Also generated a throwaway ed25519 key with
   `ssh-keygen -a 100 -t ed25519`, loaded it into `ssh-agent`, listed it,
   killed the agent. (Throwaway key had no passphrase for the test; real
   keys should have one.)
2. `Host vm` config with `LocalForward 9999 localhost:8888` written
   (template in dotfiles); effective config verified with `ssh -G -F`
   (hostname/user/port/localforward resolve correctly).
3–6. BLOCKED honestly: no second VM and no sshd on this machine
   (`command -v sshd` empty; apt has no openssh-server candidate), so
   `ssh-copy-id vm`, browsing `http://localhost:9999` through the tunnel,
   and hardening `/etc/ssh/sshd_config` could not be run for real.
   rsync was verified locally instead (second run transfers 0 files —
   same syntax/flags as remote). scp syntax: `scp local vm:path`.
7. Challenge: mosh not installed (and no server) — skipped, noted.
   `-N` = no remote command, `-f` = go to background after auth, so
   background port forwarding is `ssh -N -f -L 9999:localhost:8888 vm`.
