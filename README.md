# CS Self-Study Route / CS 自学路线

A computer science self-study route from undergraduate foundations to PhD-level research, built only from free public materials: the OSSU undergraduate skeleton × Teach Yourself CS × original courses from MIT, Berkeley, CMU, Stanford and Harvard, plus a doctoral research stage.

一条从本科基础学到博士研究的计算机自学路线，全部使用免费公开材料：OSSU 本科骨架 × Teach Yourself CS 九科 × MIT / Berkeley / CMU / Stanford / Harvard 原课 × 博士研究段。

## Rules / 规则

- 26 modules (0–25), in order. No skipping; a module's checkpoint must pass before the next one starts. The only allowed parallel track is mathematics + programming.
- 26 个模块（0–25）按顺序走，不跳关；过关检查点通过才进下一模块。唯一允许的并行是数学 + 编程。
- About 30 hours per week. If time runs short, the total duration stretches — the work is never compressed.
- 每周约 30 小时；时间不够就拉长总时长，不压缩作业量。
- Free materials only. Paywalls stop at the free part; Coursera/edX are audit-only.
- 只用免费材料；付费墙停在免费处，Coursera/edX 只免费旁听。
- Every module keeps bilingual notes (`notes.md`): Key concepts / 核心概念, What I built / 我做了什么, Where I got stuck / 卡点与解决, Checkpoint self-check / 过关自测.
- 每模块一份双语笔记 `notes.md`，固定四段：核心概念、我做了什么、卡点与解决、过关自测。

## Current progress / 当前进度

**Module 0 — Tools, Git & Your Learning System** (started 2026-12-14, checkpoint target 2026-12-27)

**模块 0 — 工具、Git 与学习系统**（2026-12-14 启动，目标 2026-12-27 前过关）

- MIT Missing Semester: lectures 1–8 of 11 done (Shell, Shell Tools & Scripting, Editors/Vim, Data Wrangling, Command-line Environment, Version Control/Git, Debugging and Profiling, Metaprogramming); the 8-lecture checkpoint line is reached. Next: Lecture 9, Security and Cryptography.
- Missing Semester 已完成第 1–8 讲（共 11 讲）：Shell、Shell 工具与脚本、编辑器（Vim）、数据处理、命令行环境、版本控制（Git）、调试与性能分析、元编程；8 讲过关线已到。下一讲：第 9 讲安全与密码学。
- *Pro Git* read in full (all 10 chapters) with hands-on practice logged.
- 《Pro Git》10 章全部读完，实操有日志记录。
- Toolchain verified: Python, GCC, Node.js, Go, JDK, TinyTeX — six Hello Worlds run.
- 工具链实测齐全：Python、GCC、Node.js、Go、JDK、TinyTeX，六种 Hello World 全部跑通。
- Shell exercises done and tested: backup script, batch rename (dry-run by default), log filter.
- Shell 练习完成并实测：备份脚本、批量重命名（默认 dry-run 预演）、日志过滤。

Details and honest gaps (what could not be done in this environment, and why) are in [`00-missing-semester/notes.md`](00-missing-semester/notes.md).

细节和如实标注的未完成项（本环境做不了什么、为什么）在 [`00-missing-semester/notes.md`](00-missing-semester/notes.md)。

## The 26 modules / 26 个模块

| # | Module / 模块 | Main source / 主教材 |
|---|---|---|
| 0 | Tools, Git & learning system / 工具、Git 与学习系统 | MIT Missing Semester |
| 1 | Pre-college math + calculus / 高中数学 + 微积分 | MIT 18.01 / 18.02 |
| 2 | Python / Python 编程 | Berkeley CS61A |
| 3 | C & intro to computing / C 与计算机初识 | Harvard CS50x |
| 4 | Discrete mathematics / 离散数学 | MIT 6.042J |
| 5 | Linear algebra / 线性代数 | MIT 18.06 |
| 6 | Probability & statistics / 概率与统计 | Harvard Stat 110 |
| 7 | Data structures / 数据结构 | Berkeley CS61B (Java) |
| 8 | Algorithms / 算法设计与分析 | MIT 6.006 |
| 9 | Build a computer / 从零造计算机 | Nand2Tetris |
| 10 | Computer systems / 计算机系统 | CMU 15-213 · CS:APP |
| 11 | Operating systems / 操作系统 | OSTEP + MIT xv6 |
| 12 | Computer networks / 计算机网络 | Stanford CS144 |
| 13 | Databases / 数据库系统 | CMU 15-445 · BusTub |
| 14 | Programming languages & compilers / 编程语言与编译器 | Crafting Interpreters |
| 15 | Software engineering & capstone / 软件工程与毕业项目 | — |
| 16 | Artificial intelligence / 人工智能导论 | Berkeley CS188 |
| 17 | Machine learning / 机器学习 | Stanford CS229 |
| 18 | Deep learning / 深度学习 | Karpathy Zero to Hero + fast.ai |
| 19 | Computer vision / 计算机视觉 | Stanford CS231n |
| 20 | Natural language processing / 自然语言处理 | Stanford CS224N |
| 21 | Distributed systems / 分布式系统 | MIT 6.5840 |
| 22 | Computer security (elective) / 计算机安全（选修） | MIT 6.858 |
| 23 | Computer graphics (elective) / 计算机图形学（选修） | Berkeley CS184 |
| 24 | PhD method: 50 papers, survey, 3 reproductions / 博士方法：精读 50 篇、综述、复现 3 篇 | — |
| 25 | PhD research / 博士研究 | Default direction: distributed systems + ML systems / 默认方向：分布式系统 + 机器学习系统 |

## What this is and is not / 能得到与得不到

This route gives the knowledge structure of a top US undergraduate CS program, 8+ large projects, and — in the doctoral stage — independent paper reading, reproduction and thesis-level writing. It gives no degree, credits, certificate, grading, research advisor or compute. It is not a job bootcamp.

能得到：与美国顶尖大学本科 CS 相当的知识体系、至少 8 个大型项目、博士段独立读论文/复现/写论文的能力。得不到：学位、学分、证书、老师批改、研究导师与算力。不是就业速成班。

Total effort is roughly 3,700–5,500 hours. Sources: OSSU Computer Science, Teach Yourself CS, csdiy.wiki, MIT OCW, and the course sites above — all free and public.

总投入约 3,700–5,500 小时。来源：OSSU、Teach Yourself CS、csdiy.wiki、MIT OCW 及上表各课程官网，均为免费公开资源。
