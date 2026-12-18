# Lecture 11 Q&A — answers mapped to my route / 答疑对照我的路线

Read in full 2026-12-17 evening (MIT Missing Semester 2020, Lecture 11 Q&A).
No official exercises; `../run_lecture11.py` verifies the checkable claims
by running them (28 assertions, log in `run-log.txt`).

2026-12-17 晚读完。无官方练习；能实测的说法都在 `../run_lecture11.py`
里跑过断言（28 项，日志 `run-log.txt`）。

## The 16 questions, in my own words / 16 个问题，我的理解

1. **OS topics** — processes/signals matter now; virtual memory, interrupts,
   memory management matter when writing low-level/kernel code. Resources:
   MIT 6.828, Tanenbaum, FreeBSD book, Writing an OS in Rust.
   → My route: module 11 (OSTEP + xv6) is exactly this; not needed yet.
   操作系统：进程/信号现在就要懂，虚拟内存等写内核时才要紧。我的模块 11 正是这个。
2. **Tools to prioritize** — keyboard over mouse, editor fluency, automating
   repetitive work, Git + GitHub collaboration.
   优先学：键盘、编辑器、自动化重复劳动、Git/GitHub。模块 0 全覆盖了。
3. **Python vs Bash** — Bash for short one-off command sequences; it breaks
   on spaces in arguments, has no libraries/reuse, magic strings ($?, $@).
   Bigger scripts → Python/Ruby; if a library exists in a language, use it.
   Verified: `for f in $(ls)` split "a b.txt" into [a] [b.txt]; pathlib kept it whole.
   Bash 只适合短的一次性命令串；空格分词实测复现，Python 没这毛病。
4. **source vs ./script.sh** — source runs in the current shell (env, cd,
   functions persist); ./ spawns a child bash, parent unchanged. Verified both.
   source 在当前 shell 跑、改动保留；./ 是子进程，父 shell 不受影响。双向实测。
5. **Where tools live / PATH / FHS** — PATH lookup, `which`/`type`; /bin,
   /sbin, /dev, /etc, /home, /lib, /opt, /sys, /tmp, /usr/{bin,sbin,local/bin}, /var.
   Verified: `type -P` resolution + FHS dirs present on this machine.
   PATH 查找与文件系统层次标准，本机逐目录核对存在。
6. **apt vs pip** — prefer the language package manager + isolated env
   (virtualenv); system manager is system-wide, older, but ships binaries.
   Don't mix both. Verified: venv prefix isolation.
   优先语言包管理器+隔离环境，别混用。venv 隔离实测。
7. **Profiling** — start with print timing (binary-search the slow segment);
   then Callgrind, perf + flamegraphs, language profilers, eBPF/bpftrace
   for syscall waits; back-of-envelope first.
   Verified: print timing separated 0.16 ms vs 33 ms segments.
   先 print 计时二分找慢段，再上 perf/火焰图/eBPF。计时实测。
8. **Browser plugins** — uBlock Origin, Stylus (not Stylish), full-page
   capture, Multi Account Containers, password-manager integration, Vimium.
   浏览器插件清单，记下；密码管理器扩展能防钓鱼域名。
9. **Data wrangling extras** — jq (JSON), pup (HTML), Perl, `column -t`,
   vim macros, Python/pandas, R + ggplot2.
   Verified: jq `max_by(.acc)` over an experiment log; aligned table built
   (this VM has no `column` binary — recorded, Python equivalent used).
   jq 实测；本机无 column 命令，如实记录用 Python 等价。
10. **Docker vs VM** — containers share the host kernel (LXC isolation),
    lower overhead, weaker isolation, same-kernel only; VMs run a whole OS
    stack. Docker on macOS still needs a Linux VM.
    Verified: this machine's kernel/PID 1 read; docker absent here, recorded.
    容器共享宿主内核、虚拟机跑整套 OS。本机无 docker，如实记录。
11. **Choosing an OS/distro** — distros mostly alike; rolling (Arch) vs
    conservative (Debian/Ubuntu LTS); recommendation Debian/Ubuntu;
    macOS is BSD-based; FreeBSD less fragmented; Windows only for Windows dev.
    发行版大同小异，差别在更新策略；推荐 Debian/Ubuntu。
12. **Vim vs Emacs** — instructors use Vim; Emacs fine too, Evil/Doom give
    modal editing, Lisp beats vimscript for extensions. Try both.
    两边都行，我已选 Vim/Neovim 这条路。
13. **ML tips** — log experiments as JSON, aggregate with shell tools;
    automate GPU job submission. Verified with the jq experiment log above.
    实验参数记 JSON、用 shell 聚合——上面 jq 实测就是这个套路。
14. **More Vim tips** — plugins (VimAwesome, dotfiles), marks m<X>/'<X>,
    Ctrl-O/Ctrl-I jump list, undo tree (undotree), :earlier/:later,
    persistent undo (undofile/undodir), leader key, advanced text objects
    (d/<pattern>, cgn). Verified: mark jump, Ctrl-O, d/delta,
    persistent undo surviving across sessions.
    标记、跳转表、d/模式、持久撤销全部实测；持久撤销跨会话恢复成功。
15. **2FA** — password + possession proof; SMS has known issues, prefer
    U2F/YubiKey. Verified by implementing HOTP (RFC 4226 vectors
    755224 / 287082) — TOTP is HOTP with a time counter.
    双因素：密码+持有证明，短信不靠谱、优先 U2F。亲手实现 HOTP 对上 RFC 测试向量。
16. **Browsers** — most are Blink-based; Firefox recommended alternative
    (privacy); Flow not ready (2020 view).
    浏览器多为 Blink 内核，Firefox 是隐私向替代（2020 年观点）。

## Module 0 checkpoint / 模块 0 过关

- Missing Semester 11/11 lectures done (2026-12-14 → 2026-12-17),
  checkpoint line was 8/11, reached 2026-12-16.
- GitHub repo created by the owner 2026-12-17 and pushed
  (xiatianyouyou/cs-curriculum, 131 files, f48ff63; hello.pdf binary local only).
- Honest gaps stay on record in notes.md: lecture 5 remote exercises 3–6
  (no sshd/second VM), lecture 7 rr/Wireshark, lecture 9 ISO/email
  substitutions, GUI/hardware topics absent in this VM.
- Next: module 1 (calculus) + module 2 (Python/CS61A) in parallel,
  the only allowed parallel track.

Missing Semester 11/11 全部完成，过关线 8/11 早在 12-16 已到；
GitHub 仓库主人 12-17 建好并已推送。未做项都在 notes.md 如实标注。
下一站：模块 1 微积分 + 模块 2 Python 并行（唯一允许的并行）。
