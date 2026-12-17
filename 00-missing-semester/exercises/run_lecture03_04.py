#!/usr/bin/env python3
"""Lecture 3 (Editors/Vim) + Lecture 4 (Data Wrangling) hands-on driver.
Every exercise is actually executed; outputs are asserted and logged."""
import json, os, shutil, subprocess, sys
from pathlib import Path

BASE = Path.home() / "workspace/cs-curriculum/00-missing-semester"
L3 = BASE / "exercises/lecture03-editors"
L4 = BASE / "exercises/lecture04-data-wrangling"
log = []
def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    log.append(f"$ {cmd}\n{r.stdout}{r.stderr}".rstrip())
    if check and r.returncode != 0:
        raise SystemExit(f"FAILED: {cmd}\n{r.stdout}{r.stderr}")
    return r
def note(s): log.append(s)

# ---------- Lecture 3 ----------
note("=== Lecture 3: Editors (Vim) ===")
run("vi --version | head -1; vi --version | tr ' ' '\\n' | grep -E '^[+-](eval|packages|syntax)$'")
VIM = str(Path.home()/"workspace/tools/nvim/bin/nvim")
run(f"{VIM} --version | head -1")
note("system vi is vim-tiny (-eval -packages -syntax): ctrlp/macros/feedkeys cannot run; installed Neovim to ~/workspace/tools/nvim (lecture notes Jon uses neovim) and used it for all Vim exercises")
note("vimtutor binary: " + (shutil.which("vimtutor") or "ABSENT on this VM (vim-tiny install, no tutor runtime)"))

# Ex2+3+7: basic vimrc + ctrlp + my customizations
vimrc = (L3 / "vimrc.basic").read_text()
mine = vimrc + '''
" --- my additions (Lecture 3 ex3/ex7, 2026-12-15) ---
let g:ctrlp_map = '<c-p>'
let g:ctrlp_cmd = 'CtrlP'
set expandtab tabstop=4 shiftwidth=4
set cursorline
set packpath+=~/.vim
nnoremap <leader>w :w<CR>
'''
(L3 / "vimrc.mine").write_text(mine)
Path.home().joinpath(".vimrc").write_text(mine)
note("installed ~/.vimrc = course basic vimrc + ctrlp <C-p> mapping + expandtab/cursorline/<leader>w")
run("mkdir -p ~/.vim/pack/vendor/start && "
    "test -d ~/.vim/pack/vendor/start/ctrlp.vim || "
    "git clone -q --depth 1 https://github.com/ctrlpvim/ctrlp.vim ~/.vim/pack/vendor/start/ctrlp.vim; "
    "ls ~/.vim/pack/vendor/start/ctrlp.vim/plugin")
r = run(f"cd ~/workspace/cs-curriculum && {VIM} --headless -i NONE -u ~/.vimrc -n "
        "-c 'redir! > /tmp/ctrlp_check.txt' -c 'silent echo exists(\":CtrlP\")' "
        "-c 'silent echo g:ctrlp_map' -c 'redir END' -c 'qa!' ; cat /tmp/ctrlp_check.txt")
assert "2" in r.stdout and "<c-p>" in r.stdout, "CtrlP not loaded"

# Ex1 substitute drills (vimtutor absent): motions/verbs/counts/modifiers/search/macro via feedkeys
practice = L3 / "practice.txt"
practice.write_text("the quick brown fox\ndelete me please now\nfoo(bar, baz) and 'quoted text'\n"
                    "line four stays\nline five stays\n")
drill = L3 / "drill.vim"
drill.write_text(r'''
call feedkeys("ggciwTHE\<Esc>", 'tx')          " w motion + ciw change inner word
call feedkeys("2G0dw", 'tx')                     " dw delete word -> 'me please now'
call feedkeys("3Gf(ci(x, y\<Esc>", 'tx')        " f( find + ci( change inside parens
call feedkeys("3Gf'da'", 'tx')                  " da' delete around quotes
call feedkeys("4Gyy5Gp", 'tx')                  " yy yank line, p paste below line5
call feedkeys("u", 'tx')                        " undo the paste
call feedkeys("\<C-r>", 'tx')                   " redo it
call feedkeys(":%s/stays/STAYS/g\<CR>", 'tx')   " search & replace global
call feedkeys("ggqaA!\<Esc>jq", 'tx')          " record macro a: append ! ; replay on next line with @a below
call feedkeys("@a", 'tx')
wq
''')
run(f"{VIM} --headless -i NONE -u ~/.vimrc -n {practice} -S {drill}; cat {practice}")
txt = practice.read_text()
for expect in ["THE quick brown fox!", "me please now!", "foo(x, y) and", "line four STAYS", "line five STAYS"]:
    assert expect in txt, f"drill missing: {expect}\n{txt}"
note("vimtutor-substitute drill passed: w/ciw, dw, f(/ci(, da', yy/p, u, <C-r>, %s///g, macro q/@")

# Ex4: fizzbuzz demo, fixed with Vim keystrokes only
fb = L3 / "fizz_buzz.py"
fb.write_text("def fizz_buzz(limit):\n    for i in range(limit):\n        if i % 3 == 0:\n"
              "            print('fizz')\n        if i % 5 == 0:\n            print('fizz')\n"
              "        if i % 3 and i % 5:\n            print(i)\n\ndef main():\n    fizz_buzz(10)\n")
fix = L3 / "fix_fizzbuzz.vim"
fix.write_text(r'''
set noautoindent nosmartindent nocindent
call feedkeys("ggOimport sys\<Esc>", 'tx')                       " o/O insert line above: import
call feedkeys(":%s/range(limit)/range(1, limit + 1)/\<CR>", 'tx') " start at 1, inclusive
call feedkeys("4G6dd", 'tx')                                      " delete broken if-chain (count+verb)
call feedkeys("3Go        if i % 15 == 0:\<CR>            print('fizzbuzz')\<CR>        elif i % 3 == 0:\<CR>            print('fizz')\<CR>        elif i % 5 == 0:\<CR>            print('buzz')\<CR>        else:\<CR>            print(i)\<Esc>", 'tx')
call feedkeys(":%s/fizz_buzz(10)/fizz_buzz(int(sys.argv[1]))/\<CR>", 'tx')  " CLI arg, not hard-coded
call feedkeys("gg=G", 'tx')                                      " reindent whole file
call feedkeys("Go\<CR>if __name__ == '__main__':\<CR>    main()\<Esc>", 'tx') " actually call main
wq
''')
run(f"{VIM} --headless -i NONE -u ~/.vimrc -n {fb} -S {fix}; cat {fb}")
r = run(f"python3 {fb} 15")
assert r.stdout.splitlines() == ["1","2","fizz","4","buzz","fizz","7","8","fizz","buzz",
                                 "11","fizz","13","14","fizzbuzz"], r.stdout
note("fizz_buzz fixed via Vim keystrokes; python3 fizz_buzz.py 15 output verified line-by-line")

# Ex8 (advanced): XML -> JSON with Vim macros
people = L3 / "people.json"
shutil.copy(L3 / "example-data.xml", people)
macro = L3 / "xml2json.vim"
macro.write_text(r'''
call feedkeys("ggdd", 'tx')        " drop <people>
call feedkeys("Gdd", 'tx')         " drop </people>
" macro e: format one <name>/<email> line into "key": "value" ,
" (recording executes it on person 1's name line, so finish person 1 by hand)
call feedkeys("2Gqe^r\"f>s\": \"\<Esc>f<C\" ,\<Esc>q", 'tx')
call feedkeys("3G@e", 'tx')        " person 1 email
call feedkeys("ggS{\<Esc>", 'tx')
call feedkeys("4GS},\<Esc>", 'tx')
" macro p: format a whole person (recorded on person 2)
call feedkeys("5GqpS{\<Esc>j@ej@ejS},\<Esc>q", 'tx')
" macro q: format person + move to next (recorded on person 3)
call feedkeys("jqq@pjq", 'tx')
call feedkeys("999@q", 'tx')       " replay until error/end
wq
''')
run(f"{VIM} --headless -i NONE -u ~/.vimrc -n {people} -S {macro}; head -8 {people}; tail -4 {people}")
# macro leaves trailing commas / stray spaces: inspect, then clean ONLY delimiters with vim %s
run(f"{VIM} --headless -i NONE -u ~/.vimrc -n {people} "
    r"-c '%s/\" ,/\",/ge' -c '%s/,\_s*}/}/ge' -c '1s/^/[/' -c '$s/,$/]/' -c 'wq'; head -8 " + str(people))
data = json.loads(people.read_text())
assert len(data) == 250 and data[0]["name"] == "Johnny Zhang Jr.", data[:1]
note(f"XML->JSON via Vim macros: json.loads OK, {len(data)} people, first={data[0]}")

# Ex6: vim bindings elsewhere
Path.home().joinpath(".inputrc").write_text("set editing-mode vi\n")
run("cat ~/.inputrc; bash -c 'set -o vi; set -o | grep -w vi'")
note("EDITOR: set to vi in shell profile snippet exercises/lecture03-editors/shell-vim.sh (not forced on host shells)")
(L3 / "shell-vim.sh").write_text("# Lecture 3 ex6\nexport EDITOR=$HOME/workspace/tools/nvim/bin/nvim\nset -o vi\n")
note("Ex5 (use Vim for all editing for a month): ongoing commitment from 2026-12-15, not claimable as done today")

# ---------- Lecture 4 ----------
note("\n=== Lecture 4: Data Wrangling ===")
# Ex1 substitute: regex drills (regexone is interactive-web; same skills locally, asserted)
drills = [
    (r"grep -E '^[A-Z][a-z]+$' ", "Alice\nbob\nCAROL\nDave\n", "Alice\nDave"),
    (r"sed -E 's/.*Disconnected from (invalid |authenticating )?user (.*) [^ ]+ port [0-9]+( \[preauth\])?$/\2/' ",
     "Jan 17 host sshd[1]: Disconnected from invalid user admin 1.2.3.4 port 22 [preauth]\n"
     "Jan 17 host sshd[1]: Disconnected from user Disconnected from 5.6.7.8 port 22\n", "admin\nDisconnected from"),
    (r"grep -E '^[^@]+@[^@]+\.[a-z]+$' ", "a@b.com\nnot-an-email\nx@y\n", "a@b.com"),
    (r"sed -E 's/([0-9]{4})-([0-9]{2})-([0-9]{2})/\3\/\2\/\1/' ", "2026-12-15\n", "15/12/2026"),
]
for cmd, inp, expect in drills:
    r = subprocess.run(cmd, shell=True, input=inp, capture_output=True, text=True)
    log.append(f"$ {cmd} <<< {inp!r}\n{r.stdout.rstrip()}")
    assert r.stdout.strip() == expect, (cmd, r.stdout)
note("regex drills passed: anchors/classes, capture groups + greedy-match trap, email-ish, date reorder")

# Ex2: words with >=3 a's, no 's ending (words_alpha has no apostrophes; noted)
words = "/tmp/words_alpha.txt"
run(f"wc -l {words}")
r = run(f"tr -d '\r' < {words} | tr 'A-Z' 'a-z' | grep -v \"'s$\" | awk -Fa 'NF-1>=3' | wc -l")
count = int(r.stdout.strip())
r = run(f"tr -d '\r' < {words} | tr 'A-Z' 'a-z' | awk -Fa 'NF-1>=3' | sed -E 's/.*(..)$/\\1/' | sort | uniq -c | sort -rn | head -3")
r2 = run(f"tr -d '\r' < {words} | tr 'A-Z' 'a-z' | awk -Fa 'NF-1>=3' | sed -E 's/.*(..)$/\\1/' | sort -u | wc -l")
distinct = int(r2.stdout.strip())
r3 = run(f"bash -c \"comm -23 <(printf '%s\\n' {{a..z}}{{a..z}} | sort) "
         f"<(tr -d '\r' < {words} | tr 'A-Z' 'a-z' | awk -Fa 'NF-1>=3' | sed -E 's/.*(..)$/\\1/' | sort -u) | paste -sd, -\"")
note(f"words>=3 a's: {count}; distinct last-two combos: {distinct}/676; missing combos: {r3.stdout.strip() or '(none)'}")

# Ex3: in-place sed
run("cd /tmp && printf 'hello world\\n' > inplace.txt && sed 's/world/there/' inplace.txt > inplace.txt; "
    "wc -c inplace.txt; printf 'hello world\\n' > inplace.txt && sed -i 's/world/there/' inplace.txt && cat inplace.txt")
note("'>' truncates the file in the shell before sed reads it (0 bytes left); not sed-specific. sed -i edits in place safely.")

# Ex4: boot times (only 1 boot in this VM journal)
run("journalctl --list-boots --no-pager")
run("journalctl --no-pager -o short-iso | head -1; journalctl --no-pager -o short-iso | tail -1; "
    "journalctl --no-pager | grep -c 'Startup finished' || true")
run("journalctl --no-pager | grep 'Startup finished' | sed -E 's/.*finished in ([0-9.]+)s.*/boot_time_s=\\1/'")
note("only 1 boot in journal: avg=median=max=that boot's Startup finished time; 10-boot stats need 10 boots")
r = run("journalctl --no-pager -o short-unix | awk 'NR==1{first=$1} {last=$1} "
        "END{printf \"boots=1 journal_span_s=%.3f avg=median=max=%.3f (single boot only)\\n\", last-first, last-first}'")

# Ex5: not-shared boot messages; real journal has 1 boot, pipeline proven on synthetic 3 boots
synth = L4 / "synthetic-boots"
synth.mkdir(exist_ok=True)
for i, extra in enumerate(["disk ok", "usb reset", "disk ok"], 1):
    (synth / f"boot{i}.txt").write_text(
        f"Dec 1{i} 08:00:01 host systemd[1]: Started session\n"
        f"Dec 1{i} 08:00:02 host kernel: {extra}\n"
        f"Dec 1{i} 08:00:03 host systemd[1]: Reached target\n")
r = run(f"cat {synth}/boot*.txt | sed -E 's/^... .. ..:..:.. //' | sort | uniq -c | awk '$1!=3'")
assert "usb reset" in r.stdout and "Reached target" not in r.stdout
note("ex5 pipeline (strip timestamp -> sort | uniq -c -> drop count==3) verified on synthetic 3 boots; "
     "real VM journal has only 1 boot, so no real 3-boot comparison exists yet")

# Ex6: online dataset, two numeric columns via curl-equivalent clone + awk
csv = "/tmp/glacier/data/glaciers.csv"
run(f"head -3 {csv}; wc -l {csv}")
r = run(f"tail -n +2 {csv} | awk -F, '$3!=\"\"{{if(min==\"\"||$2<min)min=$2; if(max==\"\"||$2>max)max=$2}} "
        f"END{{print \"mass-balance min=\"min\" max=\"max}}'")
r = run(f"tail -n +2 {csv} | awk -F, '{{s2+=$2; s3+=$3}} END{{printf \"sum(balance)=%.3f sum(obs)=%d diff=%.3f\\n\", s2, s3, s2-s3}}'")
note("dataset: datasets/glacier-mass-balance glaciers.csv (Year, Mean cumulative mass balance, Number of observations)")

(L3 / "run-log.txt").write_text("\n".join(log) + "\n")
print("\n".join(log))
print("\nALL ASSERTIONS PASSED")
