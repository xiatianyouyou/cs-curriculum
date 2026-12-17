# Lecture 2 — Shell Tools and Scripting / 练习记录 (2026-12-14)

Source: https://missing.csail.mit.edu/2020/shell-tools/

1. `ls -lath --color=always`
   - `-l` long format, `-a` all incl. hidden, `-t` sort by mtime (recency),
     `-h` human-readable sizes, `--color=always` colorized.
   长格式、含隐藏文件、按修改时间排序、人类可读大小、带颜色。实测通过。
2. `marco.sh`: functions `marco`/`polo` saving `$PWD` in `$MARCO_DIR`.
   Must be functions sourced into the current shell — a script runs in its
   own process and cannot change the parent shell's cwd. Tested: marco in
   /tmp, cd /, polo returns to /tmp; polo without marco exits 1.
   必须是 source 进当前 shell 的函数，子进程改不了父 shell 的目录。
3. `flaky.sh` (lecture's script) + `run_until_fail.sh`: loops, captures
   stdout/stderr to temp files, on failure prints both and the run count.
   Tested: failed on run #5, stdout "Something went wrong",
   stderr "The error was using magic numbers".
   循环跑到失败，分别捕获标准输出/错误并报告次数；实测第 5 次失败。
4. `zip_html.sh`: `find "$dir" -type f -iname '*.html' -print0 | xargs -0 zip "$archive"`.
   `-print0`/`-0` use NUL separators so filenames with spaces survive.
   Tested with `sub dir/my page.html` — zipped correctly, notes.txt excluded.
   用 NUL 分隔，带空格的文件名不会被拆碎；实测通过。
5. (Advanced) `recent.sh`: `find "$dir" -type f -printf '%T@ %p\n' | sort -rn | head`.
   `%T@` is mtime as epoch float, so numeric reverse sort = newest first.
   Tested on /tmp/htmltest: newest three listed, old.txt (2026-12-10) excluded.
   按 mtime 数值倒序即最新在前；实测通过。

Extra sanity checks run: `"$foo"` expands vs `'$foo'` literal;
`false || echo` short-circuit; `$#`, `$$`; process substitution
`diff <(ls a) <(ls b)`. All behaved as the lecture says.
