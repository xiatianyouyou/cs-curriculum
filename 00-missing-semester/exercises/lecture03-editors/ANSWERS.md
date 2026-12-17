# Lecture 3 — Editors (Vim) 练习记录（2026-12-15）

驱动脚本：`../run_lecture03_04.py`，完整输出：`run-log.txt`（全部断言通过）。

环境事实：系统 `vi` 是 Vim 9.1 的 vim-tiny 构建（-eval -packages -syntax），
没有 vimtutor、跑不了插件和宏。已把 Neovim 0.13.0 装到 `~/workspace/tools/nvim`
（讲义里 Jon 用的就是 neovim），`source ~/workspace/tools/env.sh` 后可用。
以下练习全部用 Neovim 以 feedkeys 喂真实按键完成，不是手写结果文件。

1. vimtutor：本机无此程序，未假装完成。用等价 drill 覆盖其核心技能并断言：
   `ciw`、`dw`、`f(`+`ci(`、`da'`、`yy`/`p`、`u`、`<C-r>`、`:%s///g`、宏 `qa...q`/`@a`
   （见 drill.vim / practice.txt）。
2. 课程 basic vimrc 下载为 vimrc.basic，装到 ~/.vimrc（我的版本 vimrc.mine）。
3. ctrlp.vim 克隆到 ~/.vim/pack/vendor/start/，vimrc 里加 `g:ctrlp_map='<c-p>'`
   与 `set packpath+=~/.vim`；无头验证 `exists(":CtrlP")==2`。
4. Demo fizz_buzz：只用 Vim 按键修好 5 个问题（main 没被调用、从 0 开始、
   15 的倍数分行打印、5 的倍数打印 fizz、硬编码 10），见 fix_fizzbuzz.vim；
   `python3 fizz_buzz.py 15` 输出逐行断言通过。
5. 接下来一个月全用 Vim 编辑：2026-12-15 起的持续承诺，今天不能算完成。
6. 其他工具 Vim 绑定：~/.inputrc 写 `set editing-mode vi`；shell-vim.sh 里
   `export EDITOR=.../nvim` + `set -o vi`（已实测 vi 模式 on）。
7. 进一步定制 vimrc：expandtab/tabstop=4、cursorline、`<leader>w` 保存。
8. 进阶 XML→JSON：用宏 e（格式化一行）/p（一个人）/q（一个人+下一个）+
   `999@q` 把 example-data.xml 转成 people.json，`json.loads` 验证 250 人。
   坑：录制宏会当场执行一遍，第一条记录要单独收尾，不能从头重放。
