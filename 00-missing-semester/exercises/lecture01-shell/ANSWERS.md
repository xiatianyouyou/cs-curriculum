# Lecture 1 — Course Overview + The Shell / 练习记录 (2026-12-14)

Source: https://missing.csail.mit.edu/2020/course-shell/

1. `echo $SHELL` → `/bin/bash`. Right shell. / 是 bash，没问题。
2. `mkdir /tmp/missing` done. / 已建。
3. `touch`: creates an empty file / updates timestamps. (No `man` in this VM;
   checked `touch --help` instead.) / 本机没有 man，用 --help 查的。
4. `touch semester` in /tmp/missing. / 已建空文件。
5. Wrote two lines with single quotes so `!` and `#` stay literal:
   `echo '#!/bin/sh' > semester`, then the curl line with `>>`.
   单引号让 `!`、`#` 原样写入，不被 shell 展开。
6. `./semester` → Permission denied, exit 126. `ls -l` showed `-rw-rw----`:
   no `x` bit, so the kernel refuses to execute it.
   没有执行位，内核拒绝执行。
7. `sh semester` works: I explicitly start the `sh` interpreter and pass the
   file as an argument; sh only needs read permission.
   显式启动解释器只需要读权限，所以能跑。
8. `chmod`: change file mode bits (`chmod --help`; no man here).
9. `chmod +x semester` → `-rwxrwx---`, `./semester` runs. The shell/kernel
   knows to use `sh` from the shebang line `#!/bin/sh` on line 1.
   靠第一行 shebang 知道用 sh 解释。
10. `./semester | grep -i '^last-modified:' > ~/last-modified.txt`
    → `Last-Modified: Thu, 08 Oct 2026 16:46:36 GMT` (saved beside this file).
11. Battery / CPU temperature from /sys: NOT DONE — this VM has no
    /sys/class/power_supply entries and no thermal_zone, so there is nothing
    to read. Recorded honestly, not faked.
    本机是虚拟机，没有电池和温度传感器读数，做不了，如实记。
