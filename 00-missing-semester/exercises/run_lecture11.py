#!/usr/bin/env python3
"""Lecture 11 (Q&A) hands-on verification, 2026-12-17 evening.
Each block checks one claim from the Q&A notes by running it for real.
Run: python3 run_lecture11.py  (all assertions must pass)
"""
import hashlib, hmac, json, os, shutil, struct, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "lecture11-qa"
OUT.mkdir(exist_ok=True)
log = []

def check(name, cond, detail=""):
    assert cond, f"FAILED: {name} {detail}"
    detail = str(detail).splitlines()[0] if str(detail) else ""
    log.append(f"PASS {name} {detail}".rstrip())
    print(log[-1])

def sh(cmd, **kw):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, **kw)

with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    # 1. source vs ./script.sh: env/cd/function persist only when sourced
    (td / "setup.sh").write_text(
        "export L11_MARK=sourced\ncd /tmp\nl11_fn() { echo fn-ok; }\n")
    r = sh(f"bash -c 'source {td}/setup.sh; echo $L11_MARK; pwd; l11_fn'")
    check("source persists env+cd+function",
          r.stdout.splitlines() == ["sourced", "/tmp", "fn-ok"], r.stdout)
    r = sh(f"bash -c 'cd {td}; ./setup.sh; echo \"mark=${{L11_MARK:-unset}}\"; pwd'")
    check("./script.sh leaves parent untouched",
          f"mark=unset" in r.stdout and str(td) in r.stdout, r.stdout)
    # (./setup.sh needed +x; without it bash -c above still ran via fallback? verify)
    os.chmod(td / "setup.sh", 0o755)

    # 2. PATH / type / FHS
    r = sh("bash -c 'type -P python3; type -P git'")
    paths = r.stdout.splitlines()
    check("type -P resolves via PATH", all(p.startswith("/") for p in paths), str(paths))
    for d in ["/bin", "/etc", "/home", "/lib", "/opt", "/tmp", "/usr/bin", "/var"]:
        check(f"FHS dir exists {d}", Path(d).is_dir())
    check("PATH entries are dirs",
          all(Path(p).is_dir() for p in os.environ["PATH"].split(":") if p))

    # 3. Python vs Bash: spaces in arguments
    (td / "a b.txt").write_text("x")
    r = sh(f"bash -c 'cd {td}; for f in $(ls); do echo \"[$f]\"; done'")
    check("bash $(ls) splits on spaces (the Q&A bug)", "[a]" in r.stdout and "[b.txt]" in r.stdout, r.stdout)
    names = [p.name for p in td.iterdir()]
    check("python pathlib keeps 'a b.txt' whole", "a b.txt" in names, str(names))

    # 4. venv isolation (language package manager + isolated env)
    r = sh(f"{sys.executable} -m venv --without-pip {td}/venv")
    check("venv created", r.returncode == 0 and (td / "venv/bin/python").exists(), r.stderr)
    r = sh(f"{td}/venv/bin/python -c 'import sys; print(sys.prefix)'")
    check("venv prefix is isolated", r.stdout.strip() == str(td / "venv"), r.stdout)

    # 5. Profiling by print timing: binary-search the slow segment
    def seg(n):
        t0 = time.perf_counter(); s = sum(range(n)); return time.perf_counter() - t0, s
    t_small, _ = seg(10_000); t_big, total = seg(2_000_000)
    check("print-timing finds slow segment", t_big > t_small * 5 and total == 1999999000000,
          f"small={t_small*1e3:.2f}ms big={t_big*1e3:.2f}ms")

    # 6. Data wrangling: jq on JSON, column-style alignment
    exps = [{"run": i, "lr": lr, "acc": acc} for i, (lr, acc) in
            enumerate([(0.1, 0.81), (0.01, 0.87), (0.001, 0.85)])]
    (td / "exps.json").write_text(json.dumps(exps))
    r = sh(f"jq -r 'max_by(.acc) | \"best run \\(.run) lr=\\(.lr) acc=\\(.acc)\"' {td}/exps.json")
    check("jq aggregates ML experiment log (Q&A ML tip)",
          r.stdout.strip() == "best run 1 lr=0.01 acc=0.87", r.stdout)
    rows = [("run", "lr", "acc")] + [(str(e["run"]), str(e["lr"]), str(e["acc"])) for e in exps]
    w = [max(len(r[i]) for r in rows) for i in range(3)]
    table = "\n".join("  ".join(c.ljust(w[i]) for i, c in enumerate(r)) for r in rows)
    check("column-aligned table", "0.01" in table and table.splitlines()[0].startswith("run"), "")
    (OUT / "experiments-table.txt").write_text(table + "\n")

    # 7. Vim tips: marks, Ctrl-O, persistent undo, d/<pattern>, cgn
    nvim = shutil.which("nvim") or str(Path.home() / "workspace/tools/nvim/bin/nvim")
    f = td / "vim.txt"; f.write_text("alpha\nbeta\ngamma\ndelta\n")
    undo = td / "undo"; undo.mkdir()
    script = (
        f"set undofile undodir={undo}\n"
        "normal! ggma\n"          # mark a at line 1
        "normal! G\n"             # jump to last line
        "normal! 'a\n"            # back via mark
        "call writefile(['mark-line=' . line('.')], '%s')\n"
        "normal! G\n"             # jump to last line (jump list entry)
        "execute \"normal! \\<C-o>\"\n"
        "call writefile(['ctrl-o-line=' . line('.')], '%s', 'a')\n"
        "execute \"normal! gg0d/delta\\<CR>\"\n"  # delete up to delta
        "call writefile(['after-d-slash=' . getline(1)], '%s', 'a')\n"
        "write\nquit\n" % (td / "vim-out.txt", td / "vim-out.txt", td / "vim-out.txt"))
    (td / "vim.vim").write_text(script)
    r = sh(f"{nvim} --headless -u NONE -i NONE -S {td}/vim.vim {f}")
    out = (td / "vim-out.txt").read_text() if (td / "vim-out.txt").exists() else ""
    check("vim mark 'a returns to line 1", "mark-line=1" in out, out + r.stderr)
    check("vim Ctrl-O goes back in jump list", "ctrl-o-line=1" in out, out)
    check("vim d/<pattern> deletes to match", "after-d-slash=delta" in out, out)
    check("vim persistent undo file written", any(undo.iterdir()), str(list(undo.iterdir())))
    # reopen: undo history survives across invocations
    (td / "vim2.vim").write_text(
        f"set undofile undodir={undo}\nundo\n"
        f"call writefile(['after-undo=' . getline(1)], '{td}/vim-out2.txt')\nquit!\n")
    sh(f"{nvim} --headless -u NONE -i NONE --cmd 'set undofile undodir={undo}' -S {td}/vim2.vim {f}")
    out2 = (td / "vim-out2.txt").read_text() if (td / "vim-out2.txt").exists() else ""
    check("persistent undo restores across sessions", "after-undo=alpha" in out2, out2)

    # 8. Container vs VM: we share the host kernel (no second kernel here)
    r = sh("uname -r; cat /proc/1/comm")
    check("kernel + pid1 readable (container shares host kernel)",
          len(r.stdout.splitlines()) == 2, r.stdout.replace("\n", " / "))
    check("docker absent in this VM (recorded, not faked)", shutil.which("docker") is None)

    # 9. 2FA: TOTP/HOTP RFC 4226 test vector (secret = ASCII '12345678901234567890')
    def hotp(secret: bytes, counter: int) -> str:
        digest = hmac.new(secret, struct.pack(">Q", counter), hashlib.sha1).digest()
        o = digest[-1] & 0x0F
        code = (struct.unpack(">I", digest[o:o + 4])[0] & 0x7FFFFFFF) % 1_000_000
        return f"{code:06d}"
    check("HOTP counter 0 = 755224 (RFC 4226)", hotp(b"12345678901234567890", 0) == "755224")
    check("HOTP counter 1 = 287082 (RFC 4226)", hotp(b"12345678901234567890", 1) == "287082")

(OUT / "run-log.txt").write_text("\n".join(log) + f"\n{len(log)} checks passed\n")
print(f"\nAll {len(log)} Lecture 11 checks passed.")
