#!/usr/bin/env python3
"""Lecture 5 (Command-line Environment) + Lecture 6 (Version Control/Git)
hands-on driver, 2026-12-16. Every exercise is actually executed;
outputs are asserted and logged to each lecture's run-log.txt.
Blocked items (no sshd/VM, no GitHub account) are recorded, not faked."""
import os, shutil, signal, subprocess, sys, time
from pathlib import Path

BASE = Path.home() / "workspace/cs-curriculum/00-missing-semester"
L5 = BASE / "exercises/lecture05-command-line"
L6 = BASE / "exercises/lecture06-version-control"
DOT = BASE / "exercises/dotfiles"
log = []
def run(cmd, cwd=None, check=True, env=None):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True,
                       text=True, env=e, executable="/bin/bash")
    log.append(f"$ {cmd}\n{r.stdout}{r.stderr}".rstrip())
    if check and r.returncode != 0:
        raise SystemExit(f"FAILED: {cmd}\n{r.stdout}{r.stderr}")
    return r
def note(s): log.append(s)

# ================= Lecture 5 =================
note("=== Lecture 5: Command-line Environment ===")

# --- Signals: SIGINT captured+ignored, SIGQUIT kills; SIGTERM graceful ---
note("-- Signals (sigint.py) --")
p = subprocess.Popen([sys.executable, str(L5 / "sigint.py")],
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
time.sleep(0.5); p.send_signal(signal.SIGINT); time.sleep(0.3)
p.send_signal(signal.SIGINT); time.sleep(0.3)
assert p.poll() is None, "SIGINT should have been ignored"
p.send_signal(signal.SIGQUIT)
out, _ = p.communicate(timeout=5)
note(f"sigint.py after 2xSIGINT + SIGQUIT: exit={p.returncode}\n{out.strip()[-200:]}")
assert out.count("not stopping") == 2 and p.returncode == -signal.SIGQUIT

p = subprocess.Popen([sys.executable, str(L5 / "sigint.py")],
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
time.sleep(0.4); p.send_signal(signal.SIGTERM)
out, _ = p.communicate(timeout=5)
note(f"sigint.py after SIGTERM: exit={p.returncode}, graceful={'gracefully' in out}")
assert p.returncode == 0 and "gracefully" in out
run("kill -l | head -2")

# --- Job control ex1: sleep 10000, Ctrl-Z/bg equivalent, pgrep/pkill ---
note("-- Job control ex1: background, STOP/bg, pgrep -af, pkill (no pid typed) --")
r = run(f"bash {L5}/job_control.sh")
assert "KILLED-BY-PKILL" in r.stdout and "sleep 10000" in r.stdout

# nohup ignores SIGHUP
r = run(r"""
cd /tmp
nohup sleep 10001 >/dev/null 2>&1 &
pid=$!; sleep 0.2; kill -HUP $pid; sleep 0.2
if kill -0 $pid 2>/dev/null; then echo SURVIVED-HUP; kill $pid; else echo DIED; fi
""")
assert "SURVIVED-HUP" in r.stdout

# --- Job control ex2: wait (child) + pidwait (non-child, other session) ---
note("-- Job control ex2: wait + pidwait --")
t0 = time.time()
r = run("sleep 2 & wait $!; echo waited-for-child")
assert "waited-for-child" in r.stdout and time.time() - t0 >= 2
# limiting process started in a DIFFERENT bash session: wait cannot work
sleeper = subprocess.Popen(["bash", "-c", "sleep 3; echo done"],
                           stdout=subprocess.PIPE, text=True)
time.sleep(0.2)
t0 = time.time()
r = run(f"source {L5}/pidwait.sh; pidwait {sleeper.pid}; echo pidwait-returned")
elapsed = time.time() - t0
sleeper.wait()
note(f"pidwait on non-child pid {sleeper.pid}: blocked {elapsed:.1f}s")
assert "pidwait-returned" in r.stdout and elapsed >= 2

# --- Terminal multiplexer: tmux sessions/windows/panes, detach/reattach ---
note("-- tmux --")
run("tmux -V")
S = "tmux -L cslec5"
run(f"{S} kill-server 2>/dev/null; {S} -f {DOT}/tmux.conf new-session -d -s study -n main")
run(f"{S} new-window -t study -n logs; {S} split-window -h -t study:main; "
    f"{S} send-keys -t study:main.1 'echo pane-one' Enter; sleep 0.5; "
    f"{S} list-sessions; {S} list-windows -t study; {S} list-panes -t study:main")
r = run(f"{S} capture-pane -p -t study:main.1 | head -3")
assert "pane-one" in r.stdout
r = run(f"{S} show-options -g mouse; {S} show-options -g history-limit; "
        f"{S} list-keys | grep -E 'bind-key.*[|] ' | head -2")
assert "mouse on" in r.stdout and "10000" in r.stdout
run(f"{S} kill-session -t study; {S} kill-server 2>/dev/null; echo tmux-cleaned")
note("detach/reattach: session created detached (-d) and inspected from "
     "outside = same mechanism as <C-b> d + tmux a; keybindings from lecture "
     "(C-b c/p/n/,/w, \" % splits, z zoom, [ scrollback) noted in ANSWERS.md")

# --- Aliases ex1+ex2 ---
note("-- Aliases --")
r = run(f"bash --rcfile {DOT}/bashrc -i -c 'alias dc; alias ll; dc /tmp; pwd' 2>/dev/null")
assert "alias dc='cd'" in r.stdout and "/tmp" in r.stdout
note("history ex2: this VM has no ~/.bash_history (commands arrive via tool, "
     "no interactive shell history) — pipeline demonstrated on a synthetic "
     "history file instead, not presented as my real top-10:")
run(r"""printf '1  git status\n2  ls -lh\n3  git status\n4  cd ..\n5  git commit\n6  ls -lh\n7  git status\n' > /tmp/fake_history
awk '{$1="";print substr($0,2)}' /tmp/fake_history | sort | uniq -c | sort -n | tail -n 10""")

# --- Dotfiles ex1-5 (ex6 publish: blocked, GitHub account) ---
note("-- Dotfiles: install into fresh fake HOME (new-VM stand-in) --")
fake = Path("/tmp/fakehome-lecture05")
shutil.rmtree(fake, ignore_errors=True); fake.mkdir(parents=True)
(fake / ".bashrc").write_text("# pre-existing real file, must be backed up\n")
r = run(f"sh {DOT}/install.sh {fake}; ls -la {fake}")
assert "backed up" in r.stdout
for name in [".bashrc", ".gitconfig", ".gitignore_global", ".inputrc", ".tmux.conf"]:
    assert (fake / name).is_symlink(), name
r = run(f"HOME={fake} bash -i -c 'alias dc; echo PS1=$PS1' 2>/dev/null")
assert "alias dc='cd'" in r.stdout
# NOTE: this VM's runtime redirects git's global config to
# /var/lib/hatch/git/config (missing), so HOME alone does not select the
# config file; GIT_CONFIG_GLOBAL points git at the installed dotfile,
# which is exactly what ~/.gitconfig would be on a normal machine.
r = run(f"GIT_CONFIG_GLOBAL={fake}/.gitconfig git config --get alias.graph; "
        f"GIT_CONFIG_GLOBAL={fake}/.gitconfig git config --get core.excludesfile")
assert "log --all --graph --decorate --oneline" in r.stdout
r = run(f"tmux -L cslec5b -f {fake}/.tmux.conf new-session -d -s t && "
        f"tmux -L cslec5b show-options -g mouse && tmux -L cslec5b kill-server")
assert "mouse on" in r.stdout
# idempotent second run
run(f"sh {DOT}/install.sh {fake} | tail -1")
note("dotfiles ex5 (migrate configs): bash/git/inputrc/tmux migrated; vimrc "
     "already tracked at lecture03-editors/vimrc.mine (= ~/.vimrc). "
     "ex6 publish on GitHub: BLOCKED, needs user's GitHub account.")

# --- Remote machines: client side real; server side blocked (no sshd/VM) ---
note("-- Remote machines / SSH --")
run("ls -la ~/.ssh/ | grep -v '^total'; ssh-keygen -lf ~/.ssh/id_ed25519.pub")
note("existing key pair present (only .pub inspected). Throwaway key + agent:")
run(r"""
rm -rf /tmp/ssh-test && mkdir -p /tmp/ssh-test/.ssh && chmod 700 /tmp/ssh-test/.ssh
ssh-keygen -q -a 100 -t ed25519 -f /tmp/ssh-test/.ssh/id_ed25519 -N '' -C lecture05-test
ssh-keygen -lf /tmp/ssh-test/.ssh/id_ed25519.pub
eval $(ssh-agent -s) >/dev/null && ssh-add -q /tmp/ssh-test/.ssh/id_ed25519 && ssh-add -l && ssh-agent -k >/dev/null
""")
note("(throwaway key has no passphrase for the test; real keys should have "
     "one + ssh-agent, per lecture)")
# ssh config resolution without a server: ssh -G prints effective config
cfg = Path("/tmp/ssh-test/config")
cfg.write_text("Host vm\n    User student\n    HostName 192.0.2.10\n"
               "    Port 2222\n    IdentityFile ~/.ssh/id_ed25519\n"
               "    LocalForward 9999 localhost:8888\n")
r = run(f"ssh -G -F {cfg} vm | grep -E '^(hostname|user|port|localforward|identityfile) '")
assert "192.0.2.10" in r.stdout and "9999" in r.stdout
note("ssh -N -f (challenge ex7): -N = no remote command, -f = background "
     "after auth; background port-forward = ssh -N -f -L 9999:localhost:8888 vm. "
     "Not run live: no server to forward to.")
# rsync local demo (same syntax as remote; second run transfers nothing)
r = run(r"""
rm -rf /tmp/rsync-src /tmp/rsync-dst && mkdir -p /tmp/rsync-src/sub
echo hello > /tmp/rsync-src/a.txt; echo world > /tmp/rsync-src/sub/b.txt
rsync -av /tmp/rsync-src/ /tmp/rsync-dst/
echo '--- second run (incremental) ---'
rsync -av /tmp/rsync-src/ /tmp/rsync-dst/ | grep -cE '^(a|sub)/' || echo '0 files transferred'
""")
assert "0 files transferred" in r.stdout
note("BLOCKED (honest): Remote ex3-6 need a VM/sshd — this machine has no "
     "sshd (command -v sshd empty, apt has no openssh-server candidate) and "
     "no second VM. ssh-copy-id / python -m http.server 8888 via "
     "localhost:9999 / sshd_config hardening / mosh (not installed) not "
     "faked; client-side key, agent, config, rsync done for real above.")

(L5 / "run-log.txt").write_text("\n".join(log) + "\n")
log5_len = len(log)

# ================= Lecture 6 =================
note("=== Lecture 6: Version Control (Git) ===")
note("ex1: Pro Git already read in full 2026-12-15 (all 10 chapters, "
     "pro-git/notes.md) — data model below relates commands to it.")

# --- Data model: blob/tree/commit, content addressing, refs, DAG ---
note("-- Data model demo (lecture example tree) --")
demo = Path("/tmp/git-model-demo"); shutil.rmtree(demo, ignore_errors=True)
r = run(f"""
mkdir -p {demo}/foo && cd {demo} && git init -q -b main
git config user.name Muse && git config user.email muse@local
echo 'hello world' > foo/bar.txt
echo 'git is wonderful' > baz.txt
git add . && git commit -qm 'snapshot 1'
echo "HEAD tree:"; git cat-file -p HEAD^{{tree}}
echo "baz.txt blob:"; git cat-file -p HEAD:baz.txt
echo "commit object:"; git cat-file -p HEAD | head -6
echo "hash-object of same content:"; echo 'git is wonderful' | git hash-object --stdin
""")
assert "git is wonderful" in r.stdout and "blob" in r.stdout and "tree" in r.stdout
# merge commit has two parents (DAG, not linear); refs are mutable pointers
r = run(f"""
cd {demo}
git checkout -qb feature && echo feature > f.txt && git add . && git commit -qm 'feature'
git checkout -q main && echo main-work > m.txt && git add . && git commit -qm 'main work'
git merge -q --no-ff feature -m 'merge feature'
echo "merge commit parents:"; git cat-file -p HEAD | grep -c '^parent'
git log --all --graph --decorate --oneline
echo "refs are files pointing at hashes:"; cat .git/refs/heads/main; cat .git/HEAD
""")
assert "\n2\n" in "\n" + r.stdout and "ref: refs/heads/main" in r.stdout

# --- ex2: clone class website repo, explore history ---
note("-- ex2: missing-semester/missing-semester clone --")
clone = Path("/tmp/missing-semester-clone")
if not (clone / ".git").exists():
    run("git clone -q https://github.com/missing-semester/missing-semester "
        "/tmp/missing-semester-clone")
run(f"cd {clone} && git log --oneline | wc -l && git log --all --graph --decorate --oneline | head -12")
r = run(f"cd {clone} && git log -1 --format='%h %an %ad %s' --date=short -- README.md")
note("last README.md modifier (git log -- README.md): see line above")
r = run(f"cd {clone} && grep -n 'collections:' _config.yml && "
        f"git blame -L $(grep -n 'collections:' _config.yml | cut -d: -f1),+1 _config.yml")
blame_hash = r.stdout.splitlines()[-1].split()[0]
r = run(f"cd {clone} && git show -s --format='%H %an %ad %s' {blame_hash}")
note("collections: line commit message = last field above")

# --- ex4: stash on the clone ---
note("-- ex4: stash --")
r = run(f"""
cd {clone} && git checkout -q -- README.md
echo 'lecture06 stash experiment' >> README.md
git status --porcelain
git stash push -m 'lecture06 experiment'
echo 'after stash:'; git status --porcelain; echo '(clean)'
git log --all --oneline | head -3
echo 'stash list:'; git stash list
git stash pop
git diff --stat
git checkout -q -- README.md
echo 'restored clean:'; git status --porcelain; echo '(clean)'
""")
assert "lecture06 experiment" in r.stdout

# --- ex3: delete sensitive file from history ---
note("-- ex3: purge secret.txt from history (filter-branch; filter-repo absent) --")
sec = Path("/tmp/git-secret-demo"); shutil.rmtree(sec, ignore_errors=True)
r = run(f"""
mkdir -p {sec} && cd {sec} && git init -q -b main
git config user.name Muse && git config user.email muse@local
echo 'public' > app.txt && git add . && git commit -qm 'add app'
echo 'SECRET-DO-NOT-SHARE' > secret.txt && git add . && git commit -qm 'oops secret'
echo 'more' >> app.txt && git add . && git commit -qm 'more app'
echo 'before purge, commits touching secret.txt:'; git log --all --oneline -- secret.txt | wc -l
FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch --force --index-filter \\
  'git rm -q --cached --ignore-unmatch secret.txt' --prune-empty --tag-name-filter cat -- --all >/dev/null 2>&1
rm -rf .git/refs/original/ && git reflog expire --expire=now --all && git gc -q --prune=now
echo 'after purge, commits touching secret.txt:'; git log --all --oneline -- secret.txt | wc -l
echo 'secret in any reachable object:'; git grep -l SECRET $(git rev-list --all) 2>/dev/null || echo none
git log --all --graph --decorate --oneline
""")
assert "after purge" in r.stdout and "\n0\n" in r.stdout and "none" in r.stdout
note("lesson: hashes rewritten; if already pushed, secret is compromised — "
     "rotate it, force-push alone is not enough (Pro Git Ch7).")

# --- ex5+ex6: git graph alias + global gitignore (real ~/.gitconfig) ---
note("-- ex5/ex6: alias + global ignore --")
# Write the real ~/.gitconfig / ~/.gitignore_global. GIT_CONFIG_GLOBAL is
# set explicitly because this VM's runtime redirects git global config to
# /var/lib/hatch/git/config; on a normal machine plain --global does this.
G = "GIT_CONFIG_GLOBAL=$HOME/.gitconfig"
run(f"touch ~/.gitconfig && {G} git config --global alias.graph "
    "'log --all --graph --decorate --oneline'")
run(f"cp {DOT}/gitignore_global ~/.gitignore_global && "
    f"{G} git config --global core.excludesfile ~/.gitignore_global")
r = run(f"{G} git config --global --list; cd ~/workspace/cs-curriculum && {G} git graph | head -5")
assert "alias.graph=log --all --graph --decorate --oneline" in r.stdout
r = run(f"cd {demo} && touch .DS_Store scratch.swp && {G} git status --porcelain; echo '(ignored files absent above)'")
assert ".DS_Store" not in r.stdout.split("(ignored")[0]
note("ex7 fork + PR on GitHub: BLOCKED, needs user's GitHub account "
     "(same blocker as cs-curriculum push; local fork/PR flow simulated "
     "2026-12-15 in pro-git practice).")

(L6 / "run-log.txt").write_text("\n".join(log[log5_len:]) + "\n")
print("\n".join(log))
print("\nALL ASSERTIONS PASSED")
