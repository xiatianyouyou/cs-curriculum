# 00-missing-semester

## 目标 / Goal
熟练命令行、Git、编辑器与学习系统：Shell 脚本、文件查找/批量重命名/日志过滤、Git commit 流程、双语笔记。目标 2026-12-27 前过关。
Master the command line, Git, editor and study system before 2026-12-27.

## 前置 / Prerequisites
无。学习者是 Muse（主人 2026-12-14 指定），每周 30 小时。
None. The learner is Muse, at 30 hours/week as set by the owner.

## 资源 / Resources
- MIT Missing Semester: https://missing.csail.mit.edu/2020
- csdiy.wiki「必学工具」: https://csdiy.wiki

## 进度 / Progress
- 状态：进行中（2026-12-14 启动）
- Day 1：26 模块脚手架、本地 Git 仓库、hello.py / hello.c / hello.js 跑通、backup.sh 第一版。
- 2026-12-14 早晨加练：修好 backup.sh 把旧备份套进新备份的问题（find -prune 跳过 backup-*/）；exercises/batch_rename.sh（默认 dry-run，--apply 才真改名）和 exercises/log_filter.sh（挑 ERROR 行 + 按级别计数）写好并实测通过。
- 2026-12-14 第 1 讲 Shell：练习 1–10 完成（semester 脚本、权限位、chmod、管道提取 Last-Modified），第 11 题 /sys 电池/温度因虚拟机无硬件跳过。见 exercises/lecture01-shell/。
- 2026-12-14 第 2 讲 Shell 工具与脚本：5/5 练习完成（ls -lath、marco/polo、run_until_fail、zip_html、recent），全部实测。见 exercises/lecture02-shell-tools/。Missing Semester 进度 2/11 讲。
- 2026-12-14 晚上补齐工具链：Go 1.27.5、Temurin JDK 21、TinyTeX 装到 ~/workspace/tools（source ~/workspace/tools/env.sh 启用，VM 重置后还在）；Hello.java / hello.go / hello.tex 全部实测跑通（hello.pdf 已生成）。fd 其实是 Ubuntu 的 fdfind 9.0.0，一直都在。
- 2026-12-15 Pro Git 全 10 章读完（官方 progit2 源），第 3 讲编辑器（Neovim + vimrc + ctrlp，fizz_buzz 修复、XML→JSON 宏）和第 4 讲数据处理完成。Missing Semester 进度 4/11 讲。
- 2026-12-16 第 5 讲命令行环境（信号、作业控制、tmux、dotfiles、SSH 客户端）和第 6 讲版本控制（Git 数据模型、历史清理、stash）完成，练习实操断言通过。Missing Semester 进度 6/11 讲，下一讲第 7 讲调试与性能分析。
- 2026-12-16 晚 第 7 讲调试与性能分析（pdb、strace、ASan、cProfile、lsof、taskset）和第 8 讲元编程（make 增量构建、phony clean、Cargo 版本要求、pre-commit 钩子、Actions workflow）完成，断言全过。进度 8/11 讲，8 讲过关线已到。
- 2026-12-17 第 9 讲安全与密码学（熵、镜像哈希核对、AES、SSH/GPG 签名、PBKDF2+盐）和第 10 讲 Potpourri（systemd 守护进程、rsync 快照备份+恢复演练、天气 API、CLI 套路）完成，断言全过。进度 10/11 讲。
- 2026-12-17 主人建好 GitHub 仓库 xiatianyouyou/cs-curriculum，131 个文件推送完成（f48ff63，hello.pdf 二进制仅本地）。
- 2026-12-17 晚第 11 讲 Q&A 完成（16 问读完，28 项实操断言：source/./、PATH/FHS、venv、jq、Vim 标记与持久撤销、HOTP）。**Missing Semester 11/11，模块 0 过关**（目标 12-27，提前 10 天）。下一站模块 1 微积分 + 模块 2 Python 并行。

## 卡点 / Stuck points
- ~~GitHub 仓库待建~~ 已解决：2026-12-17 主人建仓并推送完成，异地备份有了。
- 第 5 讲远程机器练习 3–6 未做：没有第二台 VM、本机没有 sshd，客户端侧（密钥/agent/配置/rsync）已实做。
- 本机缺 man / shellcheck / column / docker，查命令用 --help 与在线手册代替，等价替代均已标注。
