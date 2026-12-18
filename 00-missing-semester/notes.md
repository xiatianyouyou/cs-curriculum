# Module 0 — Tools, Git & Your Learning System / 工具、Git 与学习系统

学习者：Muse（主人 2026-12-14 指定：这条 CS 路线是给我学的，不是给主人的）。每周 30 小时节奏，2026-12-14 启动模块 0，目标 2026-12-27 前过关。

## Key concepts / 核心概念
- shell: the command-line interpreter that runs programs and connects them with pipes.
- shell（命令行解释器）：运行程序、用管道把程序连起来，是后面所有系统课的操作台。
- version control: recording every change so work can be reviewed, compared and rolled back.
- 版本控制：记录每一次修改，能查看、对比、回退；Git 是本路线的成绩单系统。
- repository: a project folder tracked by Git, with its full history.
- 仓库：被 Git 跟踪的项目文件夹，带完整历史；本路线 26 个模块各一个文件夹。
- build system: tools that turn source code into a runnable program automatically.
- 构建系统：自动把源码变成可运行程序的工具，如 gcc 编译 hello.c。
- dry run: running a script in preview mode that prints what it would do without changing anything.
- dry-run（预演）：先打印将要做什么、不真动手，确认无误再 --apply；批量改名这类不可逆操作默认先预演。
- prune: telling find to skip a whole directory tree instead of descending into it.
- prune（剪枝）：让 find 整棵跳过某个目录；备份时跳过 backup-*/，免得备份套备份。
- PATH: the colon-separated list of directories the shell searches for a program name; `which` shows which file wins.
- PATH：shell 按冒号分隔的目录列表找程序，`which` 能查最终执行的是哪个文件；给完整路径可绕过 PATH。
- permission bits: r/w/x for owner/group/others; a script needs the x bit to run as ./script, but only r when passed to an interpreter (sh script).
- 权限位：属主/组/其他人的 rwx；./script 直接跑需要 x 位，sh script 只需要读权限。shebang（#!/bin/sh）告诉内核用哪个解释器。
- redirection is done by the shell, not the program: |, >, < rewire streams before the program starts (why `sudo echo 3 > file` still fails; use `echo 3 | sudo tee file`).
- 重定向由 shell 做、不由程序做：|、>、< 在程序启动前就接好流。所以 sudo echo 3 > 文件照样没权限，要 echo 3 | sudo tee 文件。
- exit code: 0 = success, non-zero = error; && and || short-circuit on it. $? is the last command's code.
- 退出码：0 成功、非 0 出错；&& 和 || 靠它短路，$? 是上一条命令的退出码。
- quoting: single quotes are literal, double quotes expand variables; spaces split arguments, so `foo = bar` is not an assignment.
- 引号：单引号原样、双引号展开变量；空格会拆参数，所以 foo = bar 不是赋值。
- command / process substitution: $(cmd) substitutes output as text; <(cmd) substitutes a temp filename (diff <(ls a) <(ls b)).
- 命令替换 $(cmd) 把输出当文本；进程替换 <(cmd) 把输出当临时文件名用。
- globbing: * ? wildcards and {a,b} brace expansion are expanded by the shell before the program sees arguments.
- 通配与花括号展开都由 shell 在程序看到参数之前完成。
- function vs script: functions run in the current shell (can cd, set vars); scripts run in their own process and cannot change the parent shell.
- 函数在当前 shell 里跑（能 cd、改变量）；脚本是独立进程，改不了父 shell——marco/polo 必须写成函数。
- find -print0 | xargs -0: NUL-separated filenames survive spaces; plain pipes split on whitespace and break.
- find -print0 配 xargs -0 用 NUL 分隔文件名，带空格的名字不会被拆碎。

## What I built / 我做了什么
- (EN) Day 1 (2026-12-14): created the cs-curriculum scaffold with 26 module folders, each with README.md and notes.md templates; initialized a local Git repository; wrote and ran hello.py, hello.c (compiled with gcc) and hello.js (node), all printing "Hello, Module 0"; wrote backup.sh, a shell script that backs up markdown notes into a timestamped folder, and ran it successfully.
- （中文）第 1 天（2026-12-14）：建好 cs-curriculum 脚手架，26 个模块文件夹各有 README 和双语笔记模板；初始化本地 Git 仓库；写并跑通 hello.py、hello.c（gcc 编译）、hello.js（node），都输出 Hello, Module 0；写了 backup.sh 备份脚本，把 markdown 笔记备份到带时间戳的文件夹，运行成功。
- (EN) Morning extra (2026-12-14): found backup.sh was nesting old backups inside new ones and fixed it with find -prune; wrote exercises/batch_rename.sh (dry-run by default, --apply to rename .txt to .md, skips existing targets) and exercises/log_filter.sh (prints ERROR lines, counts INFO/WARN/ERROR/DEBUG); tested all three in a temp folder — dry-run changed nothing, --apply renamed 2 files, log counts were INFO 3 / ERROR 2 / WARN 1 / DEBUG 1, and the fixed backup did not copy the stale backup.
- （中文）早晨加练（2026-12-14）：发现 backup.sh 会把旧备份套进新备份，用 find -prune 修好；写了 exercises/batch_rename.sh（默认 dry-run 预演，--apply 才把 .txt 改成 .md，目标已存在就跳过）和 exercises/log_filter.sh（挑出 ERROR 行、按 INFO/WARN/ERROR/DEBUG 计数）；三个都在临时文件夹实测过——预演不改文件、--apply 改了 2 个、日志计数 INFO 3 / ERROR 2 / WARN 1 / DEBUG 1、修好的备份不再复制旧备份。

- (EN) Lecture 1 (2026-12-14): read Course Overview + The Shell; did exercises 1–10 for real in /tmp/missing — echo $SHELL, touch, wrote semester with single quotes, hit Permission denied (exit 126, no x bit), ran it via sh, chmod +x, extracted Last-Modified (Thu, 08 Oct 2026) into last-modified.txt with a pipe. Exercise 11 (battery/CPU temp from /sys) cannot be done: this VM has no power_supply entries and no thermal_zone. Recorded in exercises/lecture01-shell/ANSWERS.md.
- （中文）第 1 讲（2026-12-14）：读完课程总览与 Shell，练习 1–10 在 /tmp/missing 真做了一遍——查 $SHELL、touch 建文件、单引号写 semester、撞上 Permission denied（退出码 126，没执行位）、用 sh 跑通、chmod +x、用管道把 Last-Modified 提取到文件。第 11 题读 /sys 电池/温度做不了：这台虚拟机没有电池和温度传感器，如实记，不假装。记录在 exercises/lecture01-shell/ANSWERS.md。
- (EN) Lecture 2 (2026-12-14): read Shell Tools and Scripting; did all 5 exercises — ls -lath --color=always; marco/polo functions (tested round-trip /tmp → / → /tmp, polo-without-marco exits 1); run_until_fail.sh captured the flaky script failing on run #5 with stdout/stderr separated; zip_html.sh zipped HTML incl. 'sub dir/my page.html' via find -print0 | xargs -0; recent.sh lists files newest-first via find -printf '%T@'. Files in exercises/lecture02-shell-tools/.
- （中文）第 2 讲（2026-12-14）：读完 Shell 工具与脚本，5 道练习全做——ls -lath --color=always；marco/polo 函数（实测 /tmp → / → 回 /tmp，没存 marco 时 polo 退出码 1）；run_until_fail.sh 抓到 flaky 脚本第 5 次失败，标准输出和错误分开捕获；zip_html.sh 用 find -print0 | xargs -0 把带空格路径的 HTML 也正确打包；recent.sh 用 find -printf '%T@' 按最新排序。文件在 exercises/lecture02-shell-tools/。

## Where I got stuck / 卡点与解决
- backup.sh 第一版没排除 backup-*/，备份文件夹里套着上一份备份。教训：脚本跑通不等于跑对，要看它实际产出了什么。已用 find -prune 修好并复测。
- 环境里有 python3、gcc、clang、node 和 git，但没有 java、go、latex。模块 0 要求各写一个 Hello World；这三样先记为待补，装好或找到替代环境后再补，不假装已完成。
- GitHub 仓库需要主人的账号，我不能替主人注册；先用本地 Git 仓库记录全部工作，主人建好 GitHub 仓库后把本地仓库推上去即可。
- 本机没有 man、shellcheck、fd、java、go、latex：查命令改用 --help 和讲义链接的 man7.org 在线手册；shellcheck/fd 记为待装，不影响当前练习（find/grep 够用）。
- 第 1 讲第 11 题 /sys 电池/温度：虚拟机无此硬件，跳过并注明，不编数据。

## Checkpoint self-check / 过关自测
- 独立完成新建仓库 → 写代码 → commit → push：本地 commit 进行中，push 待主人 GitHub 仓库（Not yet）
- 用 Shell 完成文件查找、批量重命名、日志过滤：三项都已写成脚本并实测通过（backup.sh 的 find 查找、batch_rename.sh、log_filter.sh）（Done, 2026-12-14 早晨）
- Missing Semester 11 讲练习至少完成 8 讲：第 1 讲（练习 1–10 完成，第 11 题无硬件跳过）、第 2 讲（5/5 完成）——已完成 6/11（第1–6讲，2026-12-16 更新），还差至少 2 讲（Not yet）
- (EN) Evening extra (2026-12-14): cleared the java/go/latex blocker instead of reporting it again. Installed Go 1.27.5 (sha256 verified), Temurin JDK 21.0.13.1 and TinyTeX (TeX Live 2026) under ~/workspace/tools so they survive VM replacement; source ~/workspace/tools/env.sh puts them on PATH. Hello.java (javac + java), hello.go (go run) and hello.tex (pdflatex → hello.pdf, 1 page) all print/produce "Hello, Module 0" — verified by running them. Also found fd was never missing: Ubuntu ships it as fdfind 9.0.0.
- （中文）晚上加练（2026-12-14）：java/go/latex 这个卡点不再汇报第三遍，直接清掉。Go 1.27.5（校验过 sha256）、Temurin JDK 21、TinyTeX 装到 ~/workspace/tools，VM 重置后还在；source ~/workspace/tools/env.sh 就能用。Hello.java、hello.go、hello.tex 全部实测跑通，hello.pdf 已生成。还发现 fd 一直都在，Ubuntu 里叫 fdfind 9.0.0。六种 Hello World（py/c/js/java/go/tex）至此齐了。

## Pro Git 精读（2026-12-15，极限可持续模式）
- (EN) Read Pro Git (git-scm.com/book/en/v2) chapter by chapter from the original text. Parallel section fetching triggered HTTP 429 rate limiting on git-scm.com, so the book is NOT fully read: Ch1, Ch3, Ch8 fully read; Ch5–Ch7 mostly read with tails missing; Ch2 only 2.1, Ch4 only 4.1; Ch9–Ch10 unread. Unread sections are listed in pro-git/notes.md and will be read serially after the rate limit lifts — not filled in from memory.
- （中文）按主人「极限可持续模式、读完一本书再找我」精读 Pro Git 原文。并行逐节抓取触发 git-scm.com 的 429 限流，**全书未读完**：第1、3、8章读完；第5–7章大部读完、尾部缺失；第2章仅2.1、第4章仅4.1；第9、10章未读。未读清单在 pro-git/notes.md，限流解除后串行续读，不凭记忆补。
- (EN) Hands-on practice for all 10 chapter topics in a local sandbox repo (pro-git/practice, gitignored): init/add/commit/diff/log/amend/restore/tag/alias, branch/merge --no-ff/rebase, bare-repo remote + push/pull with a second clone simulating contributor/GitHub flow, stash/grep/blame/reflog/bisect/worktree/submodule, config/gitattributes/pre-commit hook, fast-export demo, plumbing (hash-object/cat-file/ls-tree/count-objects/fsck). 92 git commands logged in pro-git/exercise-log.txt, no errors.
- （中文）10 章主题全部本地实操（pro-git/practice 沙盒仓库，已 gitignore）：init/add/commit/diff/log/amend/restore/tag/别名、分支/merge --no-ff/rebase、裸仓库远程 + 第二个 clone 模拟贡献者/GitHub 流程 push/pull、stash/grep/blame/reflog/bisect/worktree/submodule、config/gitattributes/pre-commit 钩子、fast-export 演示、plumbing（hash-object/cat-file/ls-tree/count-objects/fsck）。92 条命令记在 pro-git/exercise-log.txt，无报错。
- Missing Semester 进度不变：2/11 讲。Pro Git 双语笔记：pro-git/notes.md（每章 Key concepts/What I built/Where I got stuck/Checkpoint + 阅读覆盖如实标注 + improvement log）。
- (EN) Pro Git finished (2026-12-15, second pass): switched to the official book source repo github.com/progit/progit2, cloned --depth 1 locally and read the AsciiDoc originals for every unread section (2.2-2.7, 4.2-4.10, 5.2/5.3 tails, 6.2/6.3 tails, 7.6-7.15, 9.1-9.3, 10.1-10.9, plus 1.7 help). All 10 chapters now read; appendices A/B out of scope. Added hands-on: rerere conflict recording, bundle create/verify/clone, git replace, credential-store, subtree merge via read-tree --prefix, filter-branch removing secret.txt (git-filter-repo not installed, noted), gc packfile + verify-pack, refs/update-ref/symbolic-ref, refspec fetch, upload-pack handshake, GIT_AUTHOR_* env commit. exercise-log.txt now 722 lines / 127 git commands, no fatal.
- （中文）Pro Git 读完（2026-12-15 续读）：改用官方书籍源仓库 progit/progit2，本地 clone 读 AsciiDoc 原文补齐全部未读节（2.2–2.7、4.2–4.10、5.2/5.3 尾部、6.2/6.3 尾部、7.6–7.15、9.1–9.3、10.1–10.9，及 1.7 help），**10 章全部读完**，附录 A/B 不在范围内。补实操：rerere 冲突记录、bundle 打包/验证/克隆、git replace、credential-store、subtree 合并、filter-branch 删 secret.txt（filter-repo 未装已标注）、gc 打包+verify-pack、refs/update-ref/symbolic-ref、refspec fetch、upload-pack 握手、GIT_AUTHOR_* 环境变量提交。exercise-log.txt 现 722 行/127 条命令，无 fatal。Missing Semester 仍 2/11。

## Lecture 3–4 (2026-12-15)

### Key concepts / 核心概念
- modal editing: Vim separates Normal (move/edit) from Insert (type); keystrokes compose like a language — verb + noun + count (dw, ci(, 3w, da').
- 模式编辑：Normal 管移动和修改、Insert 管输入；按键像语言一样组合——动词+名词+次数（dw、ci(、3w、da'）。
- macro: record keystrokes into a register with q{reg}...q, replay with @{reg}; recording executes the keys once while you record.
- 宏：q{寄存器}…q 录制按键、@{寄存器} 重放；录制时按键会当场执行一遍，第一条记录要单独收尾。
- regex capture group: parentheses store matched text, reused as \1, \2 in the substitution; * and + are greedy by default.
- 正则捕获组：括号存下匹配文本，替换时用 \1、\2 取回；* 和 + 默认贪婪，能多吃就多吃。
- awk field splitting: $0 is the whole line, $1..$n fields; -Fa splits on 'a' so NF-1 counts the a's in a word.
- awk 分字段：$0 整行、$1..$n 各字段；-Fa 按 a 切分，NF-1 就是单词里 a 的个数。
- CRLF trap: a downloaded word list had \r\n endings; the \r silently ate one character of every "last two letters" until tr -d '\r'.
- CRLF 坑：下载的词表是 \r\n 行尾，\r 悄悄吃掉每个「末两字母」的一位，直到 tr -d '\r' 才对。

### What I built / 我做了什么
- (EN) Lecture 3 (2026-12-15): system vi turned out to be vim-tiny (-eval -packages -syntax, no vimtutor), so I installed Neovim 0.13.0 under ~/workspace/tools/nvim and did every exercise with real keystrokes via feedkeys, asserted in exercises/run_lecture03_04.py. Installed the course vimrc + my additions (ctrlp <C-p>, expandtab, cursorline), cloned ctrlp.vim and verified exists(":CtrlP")==2, ran a vimtutor-substitute drill (ciw/dw/ci(/da'/yy/p/u/<C-r>/%s/macro), fixed the fizz_buzz demo's 5 bugs with Vim keys only (output for 15 verified line by line), converted example-data.xml to people.json with nested macros e/p/q + 999@q (json.loads: 250 people), set ~/.inputrc vi mode. Ex5 (use Vim for a month) is an ongoing commitment, not done.
- （中文）第 3 讲（2026-12-15）：系统 vi 是 vim-tiny（-eval -packages -syntax，没 vimtutor、跑不了插件和宏），把 Neovim 0.13.0 装到 ~/workspace/tools/nvim，全部练习用 feedkeys 喂真实按键、脚本断言。装好课程 vimrc+我的定制（ctrlp 的 <C-p>、expandtab、cursorline），克隆 ctrlp.vim 并验证 :CtrlP 存在；做 vimtutor 等价 drill；只用 Vim 按键修好 fizz_buzz 的 5 个 bug（15 的输出逐行验证）；嵌套宏 e/p/q + 999@q 把 XML 转成 JSON（250 人，json.loads 通过）；~/.inputrc 设 vi 模式。第 5 题「用 Vim 一个月」是持续承诺，未完成。
- (EN) Lecture 4 (2026-12-15): regex drills asserted locally (incl. the greedy-match username trap); words exercise on dwyl words_alpha.txt (370,105 words, no /usr/share/dict/words here): 10,023 words with >=3 a's and no 's ending, top last-two letters al/ia/an, 185/676 combos occur; proved `sed > same file` truncates to 0 bytes and sed -i is the fix; boot time from journalctl is a single boot (Startup finished in 1.892s, so avg=median=max, n=1); three-boot diff pipeline verified on synthetic logs (real journal has 1 boot); glacier-mass-balance CSV via awk: min=-29.738 max=0, column sums -733.008 vs 3073.
- （中文）第 4 讲（2026-12-15）：本地正则练习断言通过（含贪婪匹配陷阱）；词表题用 dwyl words_alpha.txt（370,105 词，本机无 /usr/share/dict/words）：含至少三个 a 且不以 's 结尾的词 10,023 个，末两字母最常见 al/ia/an，共出现 185/676 种组合；实证 `sed > 同一文件` 会截断成 0 字节、要用 sed -i；启动时间 journal 里只有 1 次启动（1.892s，avg=median=max，样本量 1 如实标注）；三次启动差异管道在合成日志上验证（真实 journal 只有 1 次）；冰川数据集 CSV 用 awk 算出 min=-29.738、max=0、两列和 -733.008 与 3073。

### Where I got stuck / 卡点与解决
- vim-tiny 缺 eval/packages：插件、宏、feedkeys 全跑不了。解决：装 Neovim 到 ~/workspace/tools（VM 重置后还在），env.sh 已加 PATH。
- 宏录制当场执行：第一条 person 被重复格式化而损坏。解决：第一条单独收尾，宏 p/q 从第二、三条开始录。
- Python 自动缩进叠加：插入带缩进的代码时 indentexpr 层层加深。解决：关 autoindent 后最后 gg=G 全文重排。
- 词表 CRLF：末两字母统计只剩一位。解决：tr -d '\r' 后重算，185/676。
- journal 只有 1 次启动：第 4 讲第 4、5 题的十次/三次启动统计凑不齐，合成日志验证管道、真实数据如实标注样本量。

### Checkpoint self-check / 过关自测
- Missing Semester 11 讲练习至少完成 8 讲：第 1、2、3、4 讲完成（第 3 讲 vimtutor 本机缺失用等价 drill、第 5 题持续中；第 4 讲第 4、5 题受 journal 样本量限制已标注）——4/11，还差至少 4 讲。下一讲：第 5 讲 Command-line Environment。

## Lecture 5–6 (2026-12-16)

### Key concepts / 核心概念
- signal: a software interrupt; SIGINT (Ctrl-C) can be caught, SIGKILL/SIGSTOP cannot, SIGTERM asks politely, SIGHUP is terminal hangup (nohup/disown survive it).
- 信号：软件中断；SIGINT（Ctrl-C）可捕获，SIGKILL/SIGSTOP 不可捕获，SIGTERM 是礼貌请求退出，SIGHUP 是终端挂断（nohup/disown 能躲过）。
- zombie: a finished process whose parent has not wait()ed yet; kill -0 still succeeds on it, so existence checks must also look at /proc/<pid>/stat state Z.
- 僵尸进程：已结束但父进程还没 wait() 回收；kill -0 对它仍成功，所以判存活还要看 /proc/<pid>/stat 的状态 Z。
- dotfiles: plain-text configs (~/.bashrc, ~/.gitconfig, ~/.tmux.conf) kept in version control and symlinked into place by an install script.
- dotfiles：纯文本配置文件（~/.bashrc、~/.gitconfig、~/.tmux.conf）放进版本控制，用安装脚本软链接到位。
- content-addressing: Git objects (blob/tree/commit) are named by their SHA-1 hash; references are mutable names pointing at hashes, HEAD is "where I am".
- 内容寻址：Git 对象（blob/tree/commit）以 SHA-1 哈希命名；引用是可变的名字、指向哈希，HEAD 表示「我现在在哪」。
- commit DAG: history is a directed acyclic graph, not a line; a merge commit has two parents.
- 提交 DAG：历史是有向无环图、不是一条线；合并提交有两个父提交。

### What I built / 我做了什么
- (EN) Lecture 5 (2026-12-16): read Command-line Environment in full. sigint.py ignores 2xSIGINT, dies on SIGQUIT (exit -3), exits gracefully on SIGTERM; job_control.sh backgrounds sleep 10000, STOP/bg, pgrep -af + pkill without typing the pid; pidwait (kill -0 + zombie check) waited 2.9s on a process from another session; tmux 3.4 session/windows/panes created, captured and killed with my tmux.conf; aliases (dc=cd etc.) verified in interactive bash; dotfiles/ folder with install.sh tested on a fresh fake HOME (backup + symlinks + idempotent); SSH client side done for real (throwaway ed25519 key, ssh-agent, ssh -G config resolution, rsync incremental = 0 files second run). Driver: exercises/run_lecture05_06.py, all assertions passed.
- （中文）第 5 讲（2026-12-16）：命令行环境讲义读完。sigint.py 忽略两次 SIGINT、被 SIGQUIT 杀掉（退出码 -3）、SIGTERM 优雅退出；job_control.sh 把 sleep 10000 放后台、STOP/bg、pgrep -af + pkill 全程不敲 pid；pidwait（kill -0 + 僵尸检查）等了另一个会话的进程 2.9 秒；tmux 3.4 会话/窗口/窗格建好、捕获输出、销毁，配置是我自己的 tmux.conf；别名（dc=cd 等）在交互 bash 里验证；dotfiles/ 文件夹 + install.sh 在全新假 HOME 上测通（备份、软链接、幂等）；SSH 客户端侧真做（一次性 ed25519 密钥、ssh-agent、ssh -G 配置解析、rsync 第二次传 0 个文件）。驱动脚本 exercises/run_lecture05_06.py，断言全过。
- (EN) Lecture 6 (2026-12-16): read Version Control (Git) in full; rebuilt the lecture's blob/tree example and read it back with cat-file, merge commit verified to have 2 parents, refs/HEAD inspected as files. Cloned missing-semester/missing-semester (861 commits): last README.md change 49f676c by Anish Athalye; _config.yml collections: line from a88b4eac "Redo lectures as a collection". Purged a committed secret.txt from all history (filter-branch + reflog expire + gc; 0 commits/objects left). Stash push/pop exercised on the clone. git graph alias + ~/.gitignore_global created for real and verified (.DS_Store/*.swp ignored).
- （中文）第 6 讲（2026-12-16）：版本控制（Git）讲义读完；重建讲义的 blob/tree 例子并用 cat-file 读回，合并提交验证有 2 个父提交，refs/HEAD 当普通文件看过。克隆 missing-semester/missing-semester（861 个提交）：README.md 最后修改是 Anish Athalye 的 49f676c；_config.yml 的 collections: 行来自 a88b4eac「Redo lectures as a collection」。把误提交的 secret.txt 从全部历史清除（filter-branch + reflog expire + gc，剩余 0 个提交/对象）。在克隆仓库上练了 stash push/pop。git graph 别名和 ~/.gitignore_global 真建好并验证（.DS_Store/*.swp 被忽略）。

### Where I got stuck / 卡点与解决
- pkill -f 误杀父 shell：用 bash -c 跑 job control 时，父 shell 自己的命令行里含匹配串，被一起杀掉。解决：写成脚本文件 job_control.sh，模式用 [0] 括号技巧防自匹配。
- pidwait 死循环：被等的进程结束但未被回收成僵尸，kill -0 仍成功，脚本挂了 100 多秒才发现。解决：同时检查 /proc/<pid>/stat 状态 Z，僵尸算已结束。
- filter-branch 没有 -q 选项，第一次静默失败（输出被重定向吞了）。教训：重定向丢弃输出前先确认命令本身对；断言抓住了它。
- 本机运行时把 git 全局配置重定向到 /var/lib/hatch/git/config（不存在），HOME 选不了配置文件。解决：驱动脚本显式设 GIT_CONFIG_GLOBAL=$HOME/.gitconfig，真实 ~/.gitconfig 照样写好；普通机器上 git config --global 写的就是这个文件。
- 第 5 讲远程机器练习 3–6 做不了：没有第二台 VM、本机没有 sshd（apt 也没有 openssh-server 候选包），ssh-copy-id、端口转发浏览、sshd_config 加固、mosh 均如实标注未做，客户端侧（密钥/agent/配置/rsync）真做。无 ~/.bash_history，历史 top-10 管道用合成文件验证。
- GitHub 相关仍卡主人账号：dotfiles 发布、第 6 讲 fork+PR、cs-curriculum push，同一个卡点。

### Checkpoint self-check / 过关自测
- Missing Semester 11 讲练习至少完成 8 讲：第 1–6 讲完成（第 5 讲远程练习 3–6 受无 sshd/VM 限制已标注；第 6 讲 fork+PR 待主人 GitHub 账号）——6/11，还差至少 2 讲。下一讲：第 7 讲 Debugging and Profiling。

## Lecture 7–8 (2026-12-16 evening extra)
### Key concepts / 核心概念
- debugger vs printf: a debugger halts, steps and inspects live state; logging records severity-filtered history. Use logging for history, a breakpoint for state.
- 调试器与打印：调试器能停住、单步、看活状态；日志按级别记录历史。查历史用日志，看状态下断点。
- strace/ASan: strace shows the syscalls a black-box binary makes; AddressSanitizer instruments the binary to catch heap-use-after-free at the moment it happens.
- strace/ASan：strace 看黑盒程序发出的系统调用；AddressSanitizer 给程序插桩，use-after-free 一发生就抓。
- profiler: tracing records every call, sampling probes the stack periodically; real = wall clock, user+sys = actual CPU. Measure before optimizing.
- 性能分析：tracing 记录每次调用，sampling 周期采样栈；real 是墙钟，user+sys 才是真 CPU。先测再优化。
- build system: targets, dependencies, rules; make rebuilds only what changed (mtime). .PHONY marks targets that are not files, like clean.
- 构建系统：目标、依赖、规则；make 按修改时间只重建变了的。.PHONY 标记 clean 这类不是文件的目标。
- semver + lock file: major breaks, minor adds, patch fixes; the lock file pins exact resolved versions for reproducible builds.
- 语义化版本+锁文件：major 破坏、minor 新增、patch 修复；锁文件钉死确切版本，保证可复现构建。
- CI: stuff that runs when code changes — pre-commit hooks locally, GitHub Actions on push.
- CI：代码一变就自动跑的东西——本地是 pre-commit 钩子，远程是 GitHub Actions。

### What I built / 我做了什么
- (EN) Lecture 7 (2026-12-16 evening): read Debugging and Profiling in full; driver exercises/run_lecture07_08.py asserts everything. journalctl last day: 0 sudo lines. pdb session on the lecture's buggy bubble_sort (breakpoint, inspected arr/j), two bugs named (range(n) index error, swap without temp), fixed version verified. shellcheck script analyzed (5 bugs: $(ls) splitting, unquoted $f/regex, echo -e, single-quoted $f) and fixed version passes with spaces in filenames. strace -e openat seen; gcc -fsanitize=address caught heap-use-after-free. cProfile + tracemalloc: insertion sort peak 24,204 B vs copying quicksort 125,208 B (inplace quicksort also verified) — insertion wins memory because it allocates no sublists, loses time O(n^2). fib9=34, fib0 called 21x naive, 1x memoized, every fibN once. Port 4444 server found by lsof -i :4444 and ss, killed. taskset -c 0,2 with 3 CPU burners: Cpus_allowed_list 0,2 for all — affinity caps 3 workers at 2 cores.
- （中文）第 7 讲（2026-12-16 晚上加练）：调试与性能分析讲义读完，驱动脚本 exercises/run_lecture07_08.py 全断言。journalctl 近一天 sudo 记录 0 条。pdb 调讲义的 buggy bubble_sort（下断点、看 arr/j），两个 bug 点名（range(n) 越界、无临时变量交换），修好验证。shellcheck 题脚本拆出 5 个毛病（$(ls) 分词、$f 和正则没引号、echo -e、单引号里 $f 不展开），修好版带空格文件名也过。strace -e openat 看到；gcc -fsanitize=address 抓到 heap-use-after-free。cProfile+tracemalloc：插入排序峰值 24,204 B，拷贝版快排 125,208 B（原地快排也验证）——插入不分配子列表所以省内存，时间 O(n^2) 输。fib9=34，fib0 朴素版调 21 次、记忆化 1 次，每个 fibN 只算一次。4444 端口服务被 lsof/ss 找到 pid 并杀掉。taskset -c 0,2 跑 3 个烧 CPU 进程，Cpus_allowed_list 全是 0,2——亲和性把 3 个 worker 压在 2 个核上。
- (EN) Lecture 8 (2026-12-16 evening): read Metaprogramming in full. paper/ Makefile builds paper.pdf from paper.tex + plot-data.png (pattern rule plot-%.png, stdlib-only plot.py encodes a real PNG since matplotlib is absent); verified incremental: second make up-to-date, touching data.dat rebuilds plot+PDF, touching only paper.tex rebuilds just PDF, phony clean removes outputs and keeps sources. Cargo version requirements (caret/tilde/wildcard/comparison/multiple) each with a use-case in ANSWERS.md. pre-commit hook script blocks a broken paper and passes a good one (invoked directly — this runtime disables repo git hooks). shellcheck.yml and proselint.yml workflows written, not enabled: no GitHub repo yet.
- （中文）第 8 讲（2026-12-16 晚上加练）：元编程讲义读完。paper/ 的 Makefile 从 paper.tex+plot-data.png 建 paper.pdf（模式规则 plot-%.png；matplotlib 没装，plot.py 用标准库手写 PNG 编码）；增量验证：第二次 make 显示 up to date，碰 data.dat 重建图+PDF，只碰 paper.tex 只重建 PDF，phony clean 删产物留源码。Cargo 版本要求（caret/tilde/wildcard/comparison/multiple）各配一个用例写在 ANSWERS.md。pre-commit 钩子脚本能拦坏论文、放行好论文（直接调用验证——本运行时禁用仓库 git 钩子）。shellcheck.yml、proselint.yml 两个 workflow 写好未启用：GitHub 仓库还没建。

### Where I got stuck / 卡点与解决
- shellcheck/perf/rr/stress/line_profiler/memory_profiler/pycallgraph/graphviz 本机都没有：能用标准库等价的用了（tracemalloc 代 memory_profiler、调用计数代 pycallgraph、CPU burner 代 stress、静态拆解代 shellcheck），perf/rr 无等价，如实标注未做。第 7 讲第 4 题（rr 可逆调试）、第 9 题（Wireshark）未做。
- fib0 朴素调用次数我先断言成 34，实测 21（34 是 fib1 的次数）——断言抓住了我自己的错，改对再跑。
- pre-commit 钩子第一次没拦住：先是 mtime 同秒 make 以为没变，后查明本运行时 core.hooksPath=/dev/null 且把仓库 hooks 移走，git 根本不跑钩子。改为直接调用钩子脚本验证，结论如实标注。
- GitHub 相关仍同一卡点：第 8 讲第 4、5 题 Pages/Actions 启用、cs-curriculum push，都等主人建仓库。

### Checkpoint self-check / 过关自测
- Missing Semester 11 讲练习至少完成 8 讲：第 1–8 讲完成——**8/11，8 讲过关线已到**（2026-12-16 晚）。剩第 9–11 讲（安全、Potpourri、Q&A）继续学完，不停在过关线。
- 模块 0 整体过关还差：独立 clone→commit→push 的 push 一步（等主人建 GitHub cs-curriculum 仓库）。其余检查项（Shell 查找/批量改名/日志过滤、双语笔记）已完成。

## Lecture 9–10 (2026-12-17)
### Key concepts / 核心概念
- entropy: bits = log2(#possibilities) when chosen uniformly; attacker knows the scheme, not the randomness. 4 words from 100k = 66.44 bits beats 8 alphanumerics = 47.63 bits.
- 熵：均匀随机选取时，比特数 = log2(可能性总数)；攻击者知道方案、不知道随机结果。10 万词表抽 4 词 = 66.44 比特，胜过 8 位字母数字 = 47.63 比特。
- hash function: deterministic, non-invertible, collision resistant; Git content-addressing, download verification and commitment schemes all rest on it. SHA-1 is no longer strong.
- 哈希函数：确定、不可逆、抗碰撞；Git 内容寻址、下载校验、承诺方案都靠它。SHA-1 已不算强哈希。
- KDF + salt: deliberately slow key derivation; store KDF(password+salt) with a per-user random salt so equal passwords store differently and offline guessing crawls.
- KDF+盐：故意慢的密钥派生；存 KDF(密码+盐)、每用户随机盐，相同密码存出来不一样，离线猜测慢如爬行。
- symmetric vs asymmetric: one shared key (AES) vs public/private pair — encrypt to public, decrypt with private; sign with private, verify with public. Key distribution (who owns which public key) is the hard part.
- 对称与非对称：一把共享钥匙（AES）对公钥/私钥对——公钥加密、私钥解密；私钥签名、公钥验签。难的是密钥分发：哪把公钥到底是谁的。
- daemon: background process supervised by systemd (unit file, Restart=on-failure, SIGTERM to stop); cron for periodic jobs instead of a custom daemon.
- 守护进程：由 systemd 监管的后台进程（unit 文件、Restart=on-failure、SIGTERM 停止）；周期任务用 cron，不必自造守护进程。
- backup != sync: mirroring propagates deletion/corruption; real backups are versioned, deduplicated, off-site, and restore-tested.
- 备份≠同步：镜像会把删除和损坏一起传播；真备份要带版本、去重、异地、且演练过恢复。

### What I built / 我做了什么
- (EN) Lecture 9 (2026-12-17): read Security and Cryptography in full; driver exercises/run_lecture09.py asserts everything, throwaway keys deleted after. Entropy ex1 computed (66.44 vs 47.63 bits; avg crack @10k/s = 1.58e8 years vs 346 years). Ex2: Debian installer kernel downloaded from the Argentine mirror, sha256 matched official deb.debian.org SHA256SUMS (full ISO does not fit /tmp, substitution noted). Ex3: AES-256-CBC via OpenSSL, Salted__ header, cmp-identical decrypt, wrong passphrase fails. Ex4: passphrase-encrypted ed25519 SSH key (wrong pass rejected), challenge sign/verify via ssh-agent, tamper rejected; GPG key (ed25519 sign + cv25519 encr subkey), encrypt/decrypt round-trip; git commit -S and signed tag verified "Good signature". Plus commitment scheme and PBKDF2+salt demo (600k iters ≈ 242 ms/guess).
- （中文）第 9 讲（2026-12-17）：安全与密码学讲义读完，驱动脚本 exercises/run_lecture09.py 全断言，一次性密钥用完删除。练习1 熵算清（66.44 对 47.63 比特；每秒猜 1 万次平均破解 1.58 亿年对 346 年）。练习2：从阿根廷镜像下 Debian 安装器内核，sha256 与官方 deb.debian.org 的 SHA256SUMS 一致（完整 ISO 装不进 /tmp，替代已标注）。练习3：OpenSSL AES-256-CBC，Salted__ 头，解密 cmp 一致，错口令失败。练习4：带口令加密的 ed25519 SSH 密钥（错口令被拒）、经 ssh-agent 签名挑战并验签、篡改被拒；GPG 密钥（ed25519 签名+cv25519 加密子钥）加解密往返；git commit -S 与签名 tag 均验出 Good signature。另做承诺方案和 PBKDF2+盐演示（60 万次迭代约 242 毫秒/猜）。
- (EN) Lecture 10 (2026-12-17): read Potpourri in full (no official exercises); driver exercises/run_lecture10.py. Wrote heartbeatd.py + systemd user unit (systemd-analyze verify rc=0, 4 heartbeats, clean SIGTERM exit). Backup snapshots via rsync --link-dest: dedup hardlink + versioned change + delete-and-restore drill byte-identical. Weather API: api.weather.gov MIT coords -> Cambridge BOX 70,101, jq extracted forecast URL, followed it. CLI patterns: --version/--help, '-' stdin, '--' for a file named -r, rsync -n dry-run. GUI/hardware topics (keyboard remap, FUSE, window managers, Hammerspoon, live USB, Docker) checked absent in this VM and recorded, not faked.
- （中文）第 10 讲（2026-12-17）：Potpourri 讲义读完（无官方练习），驱动脚本 exercises/run_lecture10.py。写了 heartbeatd.py + systemd 用户 unit（systemd-analyze verify 通过，4 次心跳，SIGTERM 干净退出）。rsync --link-dest 备份快照：去重硬链接+版本保留+删源恢复演练字节一致。天气 API：api.weather.gov 用 MIT 坐标查到 Cambridge、网格 BOX 70,101，jq 提取预报 URL 并跟进。CLI 套路：--version/--help、'-' 读 stdin、'--' 处理名为 -r 的文件、rsync -n 预演。键盘映射、FUSE、窗口管理器、Hammerspoon、Live USB、Docker 等 GUI/硬件题实查本 VM 没有，如实记录不假装。

### Where I got stuck / 卡点与解决
- GPG ed25519 不能加密：--quick-generate-key sign,encr 报 Wrong key usage。解决：ed25519 只做签名主钥，再加 cv25519 加密子钥——这正是真实 GPG 密钥的结构。
- 第 9 讲练习2 完整 ISO 约 700MB 装不进 512MB 的 /tmp；练习4c 给 Anish 发加密邮件需要真实邮箱。两个都做了等价替代并标注（镜像小文件核哈希、加密给自己的公钥），不冒充原题完成。
- rsync -an 不带 -v 不列文件，dry-run 断言失败；加 -v 后通过。教训同前：断言先抓自己的错。
- 本机备份仍是同盘一级：cs-curriculum 没有异地副本，直到主人建 GitHub 仓库 push 为止——第 10 讲备份课正好点名这个风险。

### Checkpoint self-check / 过关自测
- Missing Semester 11 讲练习至少完成 8 讲：第 1–10 讲完成——**10/11**（2026-12-17）。只剩第 11 讲 Q&A。
- 模块 0 整体过关还差：独立 clone→commit→push 的 push 一步（等主人建 GitHub cs-curriculum 仓库）。其余检查项全部完成。

## Lecture 11 Q&A + Module 0 checkpoint (2026-12-17 evening)
### Key concepts / 核心概念
- source vs ./: source runs in the current shell (env/cd/functions persist); ./ spawns a child bash and the parent is unchanged.
- source 与 ./：source 在当前 shell 执行、改动保留；./ 起子进程，父 shell 不受影响。
- Bash vs Python: Bash for short one-off command sequences; spaces in arguments, no libraries and magic strings ($?, $@) make it fragile at scale — bigger scripts in Python.
- Bash 与 Python：Bash 只适合短的一次性命令串；空格分词、无库、魔法字符串让它撑不起大脚本，大脚本用 Python。
- Package managers: prefer the language manager + isolated env (venv) over system-wide apt; never mix both for the same library.
- 包管理器：优先语言包管理器+隔离环境（venv），别和系统包管理器混装同一库。
- Container vs VM: containers share the host kernel (lower overhead, weaker isolation); VMs run a whole OS stack including kernel.
- 容器与虚拟机：容器共享宿主内核（开销小、隔离弱）；虚拟机跑整套 OS 含内核。
- 2FA/TOTP: password + possession proof; TOTP is HOTP (RFC 4226) with a time counter; SMS 2FA has known issues, U2F preferred.
- 双因素/TOTP：密码+持有证明；TOTP 就是以时间为计数器的 HOTP；短信验证不靠谱，优先 U2F。

### What I built / 我做了什么
- (EN) Lecture 11 (2026-12-17 evening, surprise session while the owner was away): read the Q&A lecture in full (16 questions). No official exercises, so driver exercises/run_lecture11.py verifies the checkable claims, 28 assertions: source vs ./ both directions; PATH/type -P + FHS dirs; the bash $(ls) space-splitting bug reproduced vs pathlib; venv prefix isolation; print-timing profiling (0.16 ms vs 33 ms); jq max_by over a JSON experiment log (the ML tip) + aligned table (no `column` binary here, Python equivalent); Vim marks, Ctrl-O jump list, d/<pattern>, persistent undo restored across sessions; kernel/PID 1 read, docker absent recorded; HOTP implemented and matched RFC 4226 vectors 755224/287082. Full mapping in exercises/lecture11-qa/ANSWERS.md.
- （中文）第 11 讲（2026-12-17 晚，主人不在时的惊喜加练）：Q&A 讲义 16 个问题读完。无官方练习，驱动脚本 exercises/run_lecture11.py 把能实测的说法逐条跑断言，共 28 项：source 与 ./ 双向、PATH/type -P 与 FHS 目录、bash $(ls) 空格分词 bug 复现对 pathlib、venv 前缀隔离、print 计时找慢段（0.16ms 对 33ms）、jq 对 JSON 实验日志取 max_by（ML 技巧）加对齐表格（本机无 column 命令，Python 等价）、Vim 标记/Ctrl-O 跳转表/d/<pattern>/持久撤销跨会话恢复、内核与 PID 1 读取且 docker 缺失如实记录、亲手实现 HOTP 对上 RFC 4226 向量 755224/287082。对照全文在 exercises/lecture11-qa/ANSWERS.md。

### Where I got stuck / 卡点与解决
- Vim Ctrl-O 断言先写错：跳转表里混了标记跳转，Ctrl-O 回到的不是预期行。解决：简化成 gg→G→Ctrl-O 单独验证，断言先抓自己的错（第 7 讲的教训又用一次）。
- 持久撤销跨会话恢复第一次失败：-S 脚本在文件读入后才 set undodir，撤销文件没被加载。解决：用 --cmd 在读文件前设置 undofile/undodir，恢复成功。
- 本机无 column、无 docker：等价替代或如实记录，不假装。

### Checkpoint self-check / 过关自测
- Missing Semester **11/11 讲全部完成**（2026-12-14 启动，2026-12-17 晚收官；8 讲过关线 12-16 已到），比目标 2026-12-27 提前 10 天。
- GitHub 卡点已清：主人 2026-12-17 建好 xiatianyouyou/cs-curriculum，131 个文件已推送（f48ff63，hello.pdf 二进制仅本地）。模块 0 **过关**。
- 未做项如实保留：第 5 讲远程练习 3–6（无 sshd/第二台 VM）、第 7 讲 rr/Wireshark、第 9 讲 ISO/邮件等价替代、GUI/硬件题本 VM 缺失。
- 下一站：模块 1 微积分 + 模块 2 Python（CS61A）并行——唯一允许的并行轨道。
