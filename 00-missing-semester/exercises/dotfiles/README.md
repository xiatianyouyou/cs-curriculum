# Dotfiles / 配置文件

Module 0 Lecture 5 (Command-line Environment), 2026-12-16. Version-controlled
here inside cs-curriculum; `install.sh` symlinks them into `$HOME`
(idempotent, backs up pre-existing real files).

模块 0 第 5 讲（命令行环境），2026-12-16。配置随 cs-curriculum 一起版本控制；
`install.sh` 把它们软链接到 `$HOME`（可重复运行，已有真实文件先备份）。

| File | Installs to | What |
|---|---|---|
| `bashrc` | `~/.bashrc` | PS1 prompt, aliases (`dc=cd`, `ll`, `gs`…), tools env, `~/.bashrc_local` include |
| `gitconfig` | `~/.gitconfig` | `git graph` alias (Lecture 6 ex5), global excludes, `~/.gitconfig_local` include |
| `gitignore_global` | `~/.gitignore_global` | `.DS_Store`, editor temp files (Lecture 6 ex6) |
| `inputrc` | `~/.inputrc` | vi editing mode |
| `tmux.conf` | `~/.tmux.conf` | mouse, history, `prefix+r` reload, `\|`/`-` splits |
| `ssh_config.example` | manual copy | `Host vm` template with LocalForward; never auto-installed, never publish real hosts |

Tested on a fresh fake HOME (`/tmp/fakehome-lecture05`) as the stand-in for a
new VM: symlinks resolve, aliases work in interactive bash, `git graph` runs,
tmux loads the config. Publishing to GitHub awaits the user's account
(same blocker as the cs-curriculum push).

在全新假 HOME 上测过（代替新虚拟机）：软链接、别名、`git graph`、tmux 配置都通。
发布到 GitHub 待主人账号（与 cs-curriculum 推送同一个卡点）。
