#!/usr/bin/env python3
"""Lecture 7-8 driver: every claim below is asserted, not narrated.
Missing tools (shellcheck/perf/rr/stress/line_profiler/pycallgraph) are
recorded as missing with a stdlib equivalent where one exists."""
import cProfile, io, json, os, pstats, random, re, shutil, socket, subprocess
import sys, tempfile, time, tracemalloc
from pathlib import Path

ROOT = Path(__file__).resolve().parent
L7 = ROOT / "lecture07-debugging"
L8 = ROOT / "lecture08-metaprogramming"
results = {}

def run(cmd, cwd=None, env=None, timeout=60, inp=None):
    e = dict(os.environ); e.update(env or {})
    return subprocess.run(cmd, cwd=cwd, env=e, timeout=timeout, input=inp,
                          capture_output=True, text=True)

# ---------- Lecture 7 ----------
# Ex1: journalctl superuser accesses, last day
r = run(["journalctl", "--since", "1 day ago", "--no-pager", "-q"])
sudo_lines = [l for l in r.stdout.splitlines() if "sudo" in l.lower()]
results["L7ex1_journal_sudo_lines"] = len(sudo_lines)
results["L7ex1_journal_rc"] = r.returncode

# Ex2: pdb on the lecture's buggy bubble_sort (non-interactive session)
buggy = L7 / "bubble_buggy.py"
buggy.write_text(
    "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n"
    "        for j in range(n):\n            if arr[j] > arr[j+1]:\n"
    "                arr[j] = arr[j+1]\n                arr[j+1] = arr[j]\n"
    "    return arr\nprint(bubble_sort([4, 2, 1, 8, 7, 6]))\n")
r = run([sys.executable, "-m", "pdb", str(buggy)],
        inp="b 5\nc\np arr\np j\nq\n")
assert "arr" in r.stdout and "[4, 2, 1, 8, 7, 6]" in r.stdout, r.stdout
results["L7ex2_pdb_breakpoint_inspected"] = True
fixed = L7 / "bubble_fixed.py"
fixed.write_text(
    "def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n"
    "        for j in range(n - 1):\n            if arr[j] > arr[j+1]:\n"
    "                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr\n"
    "assert bubble_sort([4,2,1,8,7,6]) == [1,2,4,6,7,8]\nprint('ok')\n")
assert run([sys.executable, str(fixed)]).stdout.strip() == "ok"
results["L7ex2_two_bugs"] = "range(n) index error + swap without temp"

# Ex3: shellcheck script, fixed version tested with spaces in filenames
results["L7ex3_shellcheck_installed"] = shutil.which("shellcheck") is not None
(L7 / "playlist_bad.sh").write_text(
    "#!/bin/sh\nfor f in $(ls *.m3u)\ndo\n  grep -qi hq.*mp3 $f \\\n"
    "    && echo -e 'Playlist $f contains a HQ file in mp3 format'\ndone\n")
good = L7 / "playlist_fixed.sh"
good.write_text(
    "#!/bin/sh\nfor f in *.m3u; do\n  [ -e \"$f\" ] || continue\n"
    "  if grep -qi 'hq.*mp3' -- \"$f\"; then\n"
    "    printf 'Playlist %s contains a HQ file in mp3 format\\n' \"$f\"\n"
    "  fi\ndone\n")
with tempfile.TemporaryDirectory() as td:
    Path(td, "my list.m3u").write_text("HQ-song.mp3\n")
    Path(td, "other.m3u").write_text("low.mp3\n")
    out = run(["sh", str(good)], cwd=td).stdout
    assert out == "Playlist my list.m3u contains a HQ file in mp3 format\n", out
results["L7ex3_fixed_handles_spaces"] = True
results["L7ex3_bugs"] = ("$(ls) word-splitting, unquoted $f, unquoted regex, "
                         "echo -e not POSIX, single quotes stop $f expanding")

# Specialized tools: strace + AddressSanitizer use-after-free
r = run(["strace", "-e", "trace=openat", "-f", "ls", str(L7)])
assert "openat" in r.stderr
results["L7_strace_openat_seen"] = True
uaf = L7 / "uaf.c"
uaf.write_text("#include <stdlib.h>\n#include <stdio.h>\nint main(void){"
               "char *p=malloc(8); p[0]='x'; free(p); printf(\"%c\\n\",p[0]);"
               "return 0;}\n")
exe = Path(tempfile.mkdtemp()) / "uaf"
c = run(["gcc", "-fsanitize=address", "-g", str(uaf), "-o", str(exe)])
assert c.returncode == 0, c.stderr
r = run([str(exe)])
assert "heap-use-after-free" in (r.stdout + r.stderr), r.stderr[:400]
results["L7_asan_heap_use_after_free"] = True

# Ex5: insertion vs quicksort, cProfile + tracemalloc (line/memory profiler absent)
def insertion(a):
    a = list(a)
    for i in range(1, len(a)):
        k, j = a[i], i - 1
        while j >= 0 and a[j] > k:
            a[j+1] = a[j]; j -= 1
        a[j+1] = k
    return a
def quick_copy(a):
    if len(a) <= 1: return list(a)
    p = a[len(a)//2]
    return (quick_copy([x for x in a if x < p]) + [x for x in a if x == p]
            + quick_copy([x for x in a if x > p]))
def quick_inplace(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo >= hi: return a
    mid = (lo + hi) // 2
    a[mid], a[hi] = a[hi], a[mid]          # pivot to the end (Lomuto)
    p, i = a[hi], lo
    for j in range(lo, hi):
        if a[j] < p: a[i], a[j] = a[j], a[i]; i += 1
    a[i], a[hi] = a[hi], a[i]              # pivot lands at i
    quick_inplace(a, lo, i - 1); quick_inplace(a, i + 1, hi)
    return a
rng = random.Random(42)
data = [rng.randrange(10**6) for _ in range(3000)]
assert insertion(data) == sorted(data) == quick_copy(data)
assert quick_inplace(list(data)) == sorted(data)
prof = {}
for name, fn in [("insertion", insertion), ("quick_copy", quick_copy)]:
    pr = cProfile.Profile(); pr.enable(); fn(data); pr.disable()
    s = io.StringIO(); pstats.Stats(pr, stream=s).sort_stats("tottime").print_stats(3)
    prof[name] = s.getvalue().splitlines()[4].strip()
    tracemalloc.start(); fn(data); _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop(); prof[name + "_peak_bytes"] = peak
assert prof["insertion_peak_bytes"] < prof["quick_copy_peak_bytes"]
results["L7ex5_profile"] = prof
results["L7ex5_tools_missing"] = [t for t in ("perf", "line_profiler",
                                  "memory_profiler") if not shutil.which(t)]

# Ex6: fib call counts (pycallgraph/graphviz absent -> counting equivalent)
def fib_counts(memo):
    counts = {}
    def make(n):
        def f():
            counts[n] = counts.get(n, 0) + 1
            return n if n < 2 else fns[n-1]() + fns[n-2]()
        if memo:
            cache = {}
            def g():
                if "v" not in cache: cache["v"] = f()
                return cache["v"]
            return g
        return f
    fns = {n: make(n) for n in range(10)}
    return fns[9](), counts
val, naive = fib_counts(False); val2, memo = fib_counts(True)
assert val == val2 == 34 and naive[0] == 21 and naive[1] == 34 and memo[0] == 1, (naive, memo)
results["L7ex6_fib9"] = {"value": val, "fib0_naive": naive[0],
                         "fib0_memoized": memo[0],
                         "each_memoized_once": all(v == 1 for v in memo.values())}

# Ex7: who listens on 4444 (lsof + ss), then kill it
srv = subprocess.Popen([sys.executable, "-m", "http.server", "4444"],
                       cwd=L7, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            with socket.create_connection(("127.0.0.1", 4444), 0.2): break
        except OSError: time.sleep(0.1)
    out = run(["lsof", "-i", ":4444", "-sTCP:LISTEN", "-t"]).stdout.split()
    assert str(srv.pid) in out, out
    ss = run(["ss", "-ltnp"]).stdout
    results["L7ex7_pid_found_by_lsof"] = srv.pid
    results["L7ex7_ss_shows_4444"] = ":4444" in ss
finally:
    srv.terminate(); srv.wait(timeout=5)

# Ex8: taskset affinity (stress absent -> CPU burners), 3 workers on 2 CPUs
results["L7ex8_stress_installed"] = shutil.which("stress") is not None
burn = [subprocess.Popen(["taskset", "-c", "0,2", sys.executable, "-c",
        "import time\nt=time.time()\nwhile time.time()-t<2: pass"])
        for _ in range(3)]
time.sleep(0.5)
aff = []
for p in burn:
    st = Path(f"/proc/{p.pid}/status").read_text()
    aff.append(re.search(r"Cpus_allowed_list:\s*(\S+)", st).group(1))
for p in burn: p.wait(timeout=10)
assert all(a == "0,2" for a in aff), aff
results["L7ex8_cpus_allowed"] = aff
results["L7ex8_answer"] = "3 workers share CPUs 0,2: affinity caps them at 2 cores"

# ---------- Lecture 8 ----------
paper = L8 / "paper"
# Ex1+build: make paper.pdf, incremental rebuilds, phony clean
env = {"PATH": os.path.expanduser("~/.TinyTeX/bin/x86_64-linux") + ":" + os.environ["PATH"]}
for f in ("paper.pdf", "plot-data.png", "paper.aux", "paper.log"):
    (paper / f).unlink(missing_ok=True)
r = run(["make"], cwd=paper, env=env); assert (paper / "paper.pdf").exists(), r.stdout + r.stderr
r2 = run(["make"], cwd=paper, env=env)
assert "up to date" in r2.stdout, r2.stdout
time.sleep(1.1); (paper / "data.dat").touch()
r3 = run(["make"], cwd=paper, env=env)
assert "plot.py" in r3.stdout and "pdflatex" in r3.stdout, r3.stdout
time.sleep(1.1); (paper / "paper.tex").touch()
r4 = run(["make"], cwd=paper, env=env)
assert "pdflatex" in r4.stdout and "plot.py" not in r4.stdout, r4.stdout
r5 = run(["make", "clean"], cwd=paper, env=env)
assert not (paper / "paper.pdf").exists() and (paper / "paper.tex").exists()
results["L8ex1_make_incremental_and_clean"] = True

# Ex3: pre-commit hook refuses unbuildable paper, allows good commit
with tempfile.TemporaryDirectory() as td:
    repo = Path(td)
    for f in ("Makefile", "paper.tex", "plot.py", "data.dat"):
        shutil.copy(paper / f, repo / f)
    run(["git", "init", "-q"], cwd=repo)
    run(["git", "config", "user.email", "youyou@example.invalid"], cwd=repo)
    run(["git", "config", "user.name", "Youyou"], cwd=repo)
    hook = repo / "pre-commit.hook"
    hook.write_text("#!/bin/sh\nmake paper.pdf >/dev/null 2>&1 || "
                    "{ echo 'pre-commit: paper does not build'; exit 1; }\n")
    hook.chmod(0o755)
    # This runtime sets core.hooksPath=/dev/null and moves repo hooks
    # aside, so git itself will never run it here; invoke the hook
    # script directly, which is exactly what git would execute.
    ok = run([str(hook)], cwd=repo, env=env)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    run(["git", "add", "-A"], cwd=repo)
    assert run(["git", "commit", "-qm", "paper"], cwd=repo, env=env).returncode == 0
    time.sleep(1.1)  # mtime granularity: make must see paper.tex as newer
    (repo / "paper.tex").write_text("\\documentclass{article}\n\\begin{document}\n\\undefinedcmd{\n")
    bad = run([str(hook)], cwd=repo, env=env)
    assert bad.returncode != 0 and "does not build" in bad.stdout + bad.stderr
results["L8ex3_precommit_blocks_broken"] = True
results["L8ex3_note"] = "runtime disables repo git hooks (core.hooksPath=/dev/null); hook script invoked directly"

# Ex4/5: workflow files exist + parse as YAML-ish (no GitHub repo to enable on)
for wf in ("shellcheck.yml", "proselint.yml"):
    txt = (L8 / "workflows" / wf).read_text()
    assert "jobs:" in txt and "runs-on:" in txt
results["L8ex4_5_workflows_written_not_enabled"] = "no GitHub repo yet (same blocker)"

(L7 / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))
print(json.dumps(results, ensure_ascii=False, indent=1))
print("ALL ASSERTIONS PASSED")
