# Pro Git 精读笔记 / Pro Git Reading Notes

书：Pro Git, Scott Chacon & Ben Straub, 2nd Edition, https://git-scm.com/book/en/v2
日期：2026-12-15（Asia/Shanghai）。练习日志：`exercise-log.txt`（127 条 git 命令实测，722 行，无 fatal）。

## 阅读覆盖（全书读完 / Reading coverage — complete）

2026-12-15 续读：改用官方书籍源仓库 github.com/progit/progit2（CC BY-NC-SA）clone --depth 1 到本地，串行/本地读 AsciiDoc 原文，补齐全部未读部分，未再抓 git-scm.com。**Pro Git 第二版 10 章全部读完**（附录 A/B 不在 10 章范围内，未读）：

- Ch1 Getting Started：8/8 节读完（含 1.7 help 三条命令补读：`git help <verb>` / `git <verb> --help` / `man git-<verb>`）
- Ch2 Git Basics：2.1–2.7 + Summary 读完（续读 recording-changes 629 行、viewing-history 306、undoing 235、remotes 240、tagging 299、aliases 70）
- Ch3 Git Branching：7/7 节读完
- Ch4 Git on the Server：4.1–4.10 读完（续读 ssh-key 57、setting-up-server 149、git-daemon 66、smart-http 72、gitweb 70、gitlab 130、hosted 10、git-on-a-server 101）
- Ch5 Distributed Git：读完（contributing 802 行、maintaining 556 行整文件续读）
- Ch6 GitHub：读完（2-contributing 548 行、3-maintaining 377 行整文件续读）
- Ch7 Git Tools：7.1–7.15 读完（续读 searching 160、rewriting-history 402、reset 331、advanced-merging 682、rerere 255、debugging 149、submodules 1039、bundling 171、replace 211、credentials 203、subtree-merges 103）
- Ch8 Customizing Git：5/5 节读完
- Ch9 Git and Other Systems：读完（client-svn 490、client-hg 396、client-p4 671、import-svn 144、import-hg 124、import-p4 102、import-custom 371）
- Ch10 Git Internals：读完（plumbing-porcelain 37、objects 437、refs 209、packfiles 163、refspec 145、transfer-protocols 292、maintenance 353、environment 237）

---

## Ch1 Getting Started / 入门

### Key concepts / 核心概念
- EN: Git is a distributed VCS: every clone is a full mirror with complete history, unlike centralized VCS (single point of failure) or local VCS (RCS patch sets). Git stores snapshots, not deltas; unchanged files link to existing blobs. Almost all operations are local. Everything is SHA-1 checksummed (40 hex chars) and stored by content hash. Three states: modified → staged → committed, in working tree / staging area (index) / Git directory (.git).
- 中文：Git 是分布式版本控制，每个 clone 都是带完整历史的镜像；集中式有单点故障，本地式（如 RCS 存 patch）易错。Git 存快照不存差异，未变文件只链接已有 blob。几乎所有操作本地完成。一切先 SHA-1 校验、按内容哈希存储。三状态 modified→staged→committed，对应工作区/暂存区/.git 目录。
- 配置三层后者覆盖前者：--system < --global（~/.gitconfig）< --local（.git/config）。身份必设：`git config --global user.name/user.email`，每个 commit 不可变烙入。`git config --list --show-origin` 看来源。帮助：`git <命令> -h` 速查（1.7 三条 manpage 命令原文抓取缺失，未补写）。

### What I built / 我做了什么
- `git --version` = 2.43.0；练习仓库内 `git config user.name "Youyou"`、`user.email`、`git config --list --local` 实测（日志 Ch1/Ch2 段）。

### Where I got stuck / 卡点与解决
- 1.7 代码块上一轮抓取缺失，续读本地原文已补：`git help <verb>`、`git <verb> --help`、`man git-<verb>`。

### Checkpoint self-check / 过关自测
- 能说清快照 vs 差异、三状态三区域、配置三层：Passed（2026-12-15，原文读完）。

## Ch2 Git Basics / Git 基础（读完）

### Key concepts / 核心概念
- EN: Two ways to get a repo: `git init` in an existing directory (creates .git skeleton, nothing tracked yet), or `git clone <url>` which copies nearly all data and full history — clone, not checkout. Then `git add` + `git commit -m` for the initial commit.
- 中文：两种拿仓库方式：已有目录 `git init`（建 .git 骨架，尚无跟踪），或 `git clone <url>` 拷下几乎全部数据与完整历史——是 clone 不是 checkout。随后 add + commit 做初始提交。
- EN (2.2-2.7): Tracked files are unmodified/modified/staged; `git status -s` left column=index, right=worktree, `??`=untracked. `git add` stages content as of that moment — edit after staging needs re-add. `.gitignore` glob with `/` anchoring, `!` negation, `**`. `git diff` worktree vs index; `git diff --staged` index vs HEAD. `git commit -a` only tracked; `git rm --cached` untracks keeping file; `git mv` = mv+rm+add, rename inferred. History: `git log -p -2`, `--stat`, `--pretty=format:"%h %an %ar %s"`, author vs committer, `--graph`, filters `--since/--author/--grep/-S/--no-merges`. Undo: `--amend` replaces last commit (never amend pushed), `git restore --staged` unstage, `git restore` discards worktree changes permanently; committed content almost always recoverable. Remotes: `git remote -v/add/show/rename/remove`; fetch downloads without merging, pull=fetch+merge; push rejected if others pushed first. Tags: annotated (full object, tagger/date/message/GPG, recommended) vs lightweight pointer; push needs explicit tag/`--tags`/`--follow-tags`; checkout tag = detached HEAD. Aliases via `git config --global alias.st status`, `!` prefix runs external commands.
- 中文（2.2–2.7）：已跟踪文件分未改/已改/已暂存；`git status -s` 左列暂存区、右列工作区、`??` 未跟踪。`git add` 暂存的是那一刻的内容，暂存后再改要再 add。`.gitignore` 用 glob，`/` 锚定、`!` 取反、`**` 嵌套。`git diff` 工作区对暂存区，`--staged` 暂存区对 HEAD。`commit -a` 只含已跟踪；`rm --cached` 只取消跟踪保留文件；`mv` 等价 mv+rm+add，重命名事后推断。历史：`log -p -2`、`--stat`、`--pretty=format`、author 与 committer 之别、`--graph`、过滤 `--since/--author/--grep/-S/--no-merges`。撤销：`--amend` 替换上次提交（不 amend 已推送）、`restore --staged` 取消暂存、`restore` 丢弃工作区修改且不可逆；已提交内容几乎总能恢复。远程：`remote -v/add/show/rename/remove`；fetch 只下载不合并，pull=fetch+merge；别人先推则 push 被拒。标签：附注标签是完整对象（打标者/日期/消息/GPG，推荐）vs 轻量指针；push 默认不推标签，要显式推/`--tags`/`--follow-tags`；检出标签进 detached HEAD。别名 `alias.st status`，`!` 开头跑外部命令。

### What I built / 我做了什么
- 实测：`git init -b main`、.gitignore 忽略 *.log（app.log 未被跟踪）、`git status --short`、`git add`、`git diff` / `git diff --staged`、两次 commit、`git log --oneline --decorate --graph --all`、`git show --stat HEAD`、`git commit --amend` 改错字提交信息、`git restore README.md` 丢弃未暂存改动、附注标签 `git tag -a v1.0 -m`、`git tag -l`、别名 `git config alias.st "status --short"` 后 `git st`。全部在日志 Ch1/Ch2 段。

### Where I got stuck / 卡点与解决
- 续读补实操：log pretty/patch/stat、reset --soft、revert、轻量+附注标签（日志续读段）。

### Checkpoint self-check / 过关自测
- init/add/commit/log/tag/alias/amend/restore/revert 实操 + 原文精读：Passed（2026-12-15，全章读完）。

## Ch3 Git Branching / 分支

### Key concepts / 核心概念
- EN: A branch is a lightweight movable pointer to a commit (a 41-byte file with a 40-char SHA-1); HEAD points to the current branch. Commit objects hold tree pointer, author, message, parent(s). Fast-forward merge just moves the pointer; diverged history needs a three-way merge (two tips + common ancestor) creating a merge commit. Conflicts pause the merge; fix markers, `git add`, commit. Remote-tracking branches (`origin/master`) are local bookmarks updated only on network contact; `git pull` ≈ fetch + merge. Rebase replays commits onto another base for linear history — never rebase commits others may have based work on.
- 中文：分支是指向 commit 的轻量可移动指针（存 40 字符 SHA-1 的小文件），HEAD 指向当前分支。commit 对象含 tree 指针、作者、信息、parent。Fast-forward 只移指针；历史分叉要三方合并（两端 + 共同祖先）生成 merge commit。冲突会暂停合并，改标记、add、commit 收尾。远程跟踪分支（origin/master）是本地书签，联网时才更新；pull ≈ fetch + merge。Rebase 把提交逐个重放到新基底上使历史线性——铁律：不 rebase 别人可能已基于其工作的提交。
- 关键命令：`git switch -c feature`、`git merge --no-ff`、`git branch -d/-D`、`git branch --merged/--no-merged`、`git push origin serverfix:awesomebranch`、`git checkout --track origin/serverfix`、`git branch -vv`、`git rebase main`、`git rebase --onto master server client`、`git pull --rebase`。

### What I built / 我做了什么
- 实测：feature 分支提交、main 分叉提交、`git merge --no-ff feature` 生成合并提交、删分支；topic 分支 rebase 到前进后的 main 再 fast-forward 合并；`git log --graph --all` 看分叉与线性化（日志 Ch3 段，最终图可见 merge 菱形 + topic 线性段）。

### Where I got stuck / 卡点与解决
- 无卡点；merge 与 rebase 两种整合都实测，最终 snapshot 相同、历史形状不同，与原文一致。

### Checkpoint self-check / 过关自测
- 建/切/合/删分支、rebase、看 graph：Passed（2026-12-15）。

## Ch4 Git on the Server / 服务器（读完）

### Key concepts / 核心概念
- EN: A remote is generally a bare repository (no working directory, just .git contents). Four protocols: Local (path or file://; simple, uses file permissions, no protection from damage), Smart HTTP (single URL, auth prompt, popular), Dumb HTTP (bare repo served as static files + post-update hook), SSH (encrypted/authenticated, no anonymous access), Git protocol (port 9418, no auth/crypto, fastest, avoid due to MITM risk).
- 中文：远程一般是裸仓库（无工作目录，只有 .git 内容）。四种协议：Local（路径或 file://，简单、用文件权限、不防损坏）、Smart HTTP（单 URL、按需认证、最流行）、Dumb HTTP（裸仓库当静态文件服务 + post-update 钩子）、SSH（加密认证、无匿名访问）、Git 协议（9418 端口、无认证加密、最快、有中间人风险应避免）。
- EN (4.2-4.10): SSH public key auth (`ssh-keygen -o`, .pub shareable, private secret, ssh-agent for passphrase). Server setup: dedicated `git` user, .ssh 700 / authorized_keys 600, bare repo `git init --bare --shared`, restrict with git-shell + authorized_keys options (no-port-forwarding,no-pty...). Git Daemon: git:// unauthenticated, port 9418, needs `git-daemon-export-ok` file, systemd unit. Smart HTTP: git-http-backend CGI, GIT_PROJECT_ROOT/GIT_HTTP_EXPORT_ALL, auth by web server (Basic Auth only on receive-pack), use SSL. GitWeb: read-only web UI, `git instaweb` temporary or Apache CGI permanent. GitLab: full self-hosted (Omnibus), users/groups/namespaces, Private/Internal/Public visibility, hooks, Merge Requests. Hosted options save maintenance; GitHub biggest. Minimal server = SSH account + shared bare repo.
- 中文（4.2–4.10）：SSH 公钥认证（`ssh-keygen -o`，.pub 可外发、私钥保密、ssh-agent 免输 passphrase）。服务器搭建：专用 git 用户、.ssh 700/authorized_keys 600、裸仓库 `git init --bare --shared`、git-shell + authorized_keys 限制选项收紧。Git Daemon：git:// 无认证、9418 端口、需 `git-daemon-export-ok` 标记、systemd 守护。Smart HTTP：git-http-backend CGI、GIT_PROJECT_ROOT/GIT_HTTP_EXPORT_ALL、认证由 Web 服务器做（只对 receive-pack 要求登录）、走 SSL。GitWeb：只读网页界面，`git instaweb` 临时或 Apache CGI 常驻。GitLab：完整自托管（Omnibus）、用户/组/命名空间、Private/Internal/Public 可见性、hooks、Merge Request。托管免维护，GitHub 最大。最小服务器 = SSH 账号 + 共享裸仓库。

### What I built / 我做了什么
- 实测 Local 协议全流程：`git clone --bare practice server.git` 建裸仓库、`git remote add origin <本地路径>`、`git push -u origin main`、`git push origin v1.0` 推标签（日志 Ch4 段）。

### Where I got stuck / 卡点与解决
- 无真实服务器/SSH 目标：用本地裸仓库模拟，协议层只验证了 Local；SSH/HTTP/Git 协议待有服务器时再练，标注不假装。

### Checkpoint self-check / 过关自测
- 裸仓库 + push（含标签）+ 原文精读：Passed（2026-12-15，全章读完）；SSH/GitLab/GitWeb/SmartHTTP 部署需真实服务器，未实操部署，标注。

## Ch5 Distributed Git / 分布式 Git（读完）

### Key concepts / 核心概念
- EN: Every developer is both node and hub. Workflows: Centralized (one hub; second pusher must fetch+merge, non-fast-forward rejected), Integration-Manager (own public repo + pull request to maintainer; GitHub fork model), Dictator & Lieutenants (Linux kernel, layered integration). Commit guidelines: `git diff --check`, one logical changeset per commit, subject ≤50 chars, blank line, body with motivation, imperative mood. Maintainers apply email patches via `git apply` (no commit created) or `git am` (creates commit, keeps author), or fetch contributor branches as remotes.
- 中文：每个开发者既是节点又是枢纽。工作流：集中式（单一枢纽，后 push 者须先 fetch+merge，非快进被拒）、Integration-Manager（自有公开仓库 + 请维护者 pull，GitHub fork 即此）、Dictator & Lieutenants（Linux 内核分层集成）。提交规范：`git diff --check` 查空白、每 commit 一个逻辑变更、主题 ≤50 字符、空行、正文写动机、祈使句。维护者用 `git apply`（不建 commit）或 `git am`（建 commit、保留作者）应用邮件补丁，或把贡献者仓库加为 remote 拉分支。
- EN (5.2/5.3 tails): Private Managed Team pushes feature branches (`git push -u origin featureA`, refspec `featureB:featureBee`); Forked Public Project keeps master tracking upstream, `git request-pull`, rebase+force-push own fork branch or squash-merge into fresh branch per maintainer feedback; email workflow `git format-patch -M`, `git send-email`/`imap-send`. Maintaining: judge introduced work with `git log contrib --not master` and three-dot `git diff master...contrib` (merge-base), integration via merge / master+develop / master-next-seen-maint / cherry-pick; release with signed tags, `git describe`, `git archive`, `git shortlog` changelog.
- 中文（5.2/5.3 尾部）：私有受管团队推 feature 分支（`push -u`、refspec 改名推）；Fork 公开项目 master 只跟踪上游、`git request-pull`、按维护者意见 rebase 强推自己 fork 或 squash 合并到新分支；邮件流 `format-patch -M` + `send-email`/`imap-send`。维护：用 `log contrib --not master` 与三点 `diff master...contrib`（共同祖先）判断引入内容；集成方式 merge / master+develop / master-next-seen-maint / cherry-pick；发布用签名标签、`git describe`、`git archive`、`git shortlog` 生成 changelog。

### What I built / 我做了什么
- 实测贡献者流程：clone 裸仓库为 clone2，以 Contributor 身份提交并 push；主仓库 `git fetch origin`、`git log main..origin/main` 预览待拉提交、`git pull --ff-only` 拉入（日志 Ch4/Ch5/Ch6 段）。

### Where I got stuck / 卡点与解决
- 无卡点；非快进拒绝场景未专门制造，集中式工作流的拒绝逻辑已读原文，未实测，标注。

### Checkpoint self-check / 过关自测
- 双仓库贡献-拉取闭环 + 原文精读：Passed（2026-12-15，全章读完）。

## Ch6 GitHub（读完）

### Key concepts / 核心概念
- EN: GitHub productizes Integration-Manager as Fork → topic branch → Pull Request → discussion/iteration → merge. SSH keys in account settings; commit email maps to user; enable 2FA. PR refs exposed as `refs/pull/<n>/head` and `/merge`, fetchable via refspec `+refs/pull/*/head:refs/remotes/origin/pr/*`. Organizations + Teams manage permissions in bulk. Webhooks POST JSON on events; API with personal access tokens (rate limits: 60/hr unauthenticated, 5000/hr authenticated); commit statuses let CI report on PRs.
- 中文：GitHub 把 Integration-Manager 产品化为 Fork → topic branch → Pull Request → 讨论迭代 → merge。账号设置加 SSH 公钥；commit 邮箱映射用户；开 2FA。PR 以 `refs/pull/<n>/head` 与 `/merge` 伪分支暴露，可用 refspec 一次 fetch 全部 PR。Organization + Teams 批量管权限。Webhook 在事件时 POST JSON；API 用 personal access token（限流：未认证 60 次/时、认证 5000 次/时）；commit status 让 CI 给 PR 回报结果。
- EN (6.2/6.3 tails): PRs are conversations — append commits, don't re-roll patches; fix PR conflicts by merging upstream (not rebasing/force-pushing an open PR; push new branch + new PR instead); references `#num`, `user#num`, full SHA create trackbacks; GFM task lists, fenced code, quoting, emoji. Sync fork via pull upstream + push origin, or split fetch/push defaults (pushDefault). Maintaining: PR refs `refs/pull/<n>/head|merge` fetchable by refspec, PR-on-PR, @mentions/notifications (web vs threaded email), README/CONTRIBUTING special files, default branch and ownership transfer in Settings.
- 中文（6.2/6.3 尾部）：PR 是对话——追加 commit 不重滚补丁；PR 冲突优先 merge 上游（不 rebase/强推已开 PR，改推新分支开新 PR）；`#编号`、`user#编号`、完整 SHA 引用生成 trackback；GFM 任务列表、代码围栏、引用、emoji。同步 fork：拉上游推自己，或分离 fetch/push 默认（pushDefault）。维护：PR 伪分支 `refs/pull/<n>/head|merge` 用 refspec 拉取、PR 套 PR、@提及与通知（Web vs 线程邮件）、README/CONTRIBUTING 特殊文件、Settings 改默认分支与转移所有权。

### What I built / 我做了什么
- GitHub 账号需主人本人注册，我不能代注册：用本地裸仓库 + clone2 模拟 fork/PR 的 push-pull 闭环（见 Ch5 实操），日志中已标注。主人建好 cs-curriculum 仓库后即可真 push。

### Where I got stuck / 卡点与解决
- 卡点：无 GitHub 账号权限。解决：本地模拟 + 标注，待主人建仓库。

### Checkpoint self-check / 过关自测
- GitHub Flow 概念 + 原文精读：Passed（2026-12-15，全章读完）；真实 fork/PR 实操：Not yet（待主人账号）。

## Ch7 Git Tools / Git 工具（读完）

### Key concepts / 核心概念
- EN: Revision selection: short SHA, reflog (`HEAD@{5}`, local only), ancestors (`HEAD^`, `HEAD~3`, `^2` for second parent), ranges (`A..B`, three-dot `A...B` with `--left-right`). Interactive staging `git add -p` splits hunks into logical commits. Stash stack (`push/list/apply/pop/drop`, `-u` untracked, `--keep-index`); `git clean -d -n` preview before destructive clean. GPG signing tags/commits, `git merge --verify-signatures`. Searching: `git grep -n`, pickaxe `git log -S`, `git log -L :func:file`. Rewriting history only before pushing; `rebase -i` pick/reword/edit/squash/fixup/drop. Reset three trees (HEAD/Index/Working): --soft/--mixed/--hard stop at successive steps. Advanced merging: stage 1/2/3 = base/ours/theirs, `-Xignore-all-space`, `--conflict=diff3`. Rerere reuses recorded conflict resolutions.
- 中文：版本选择：短 SHA、reflog（`HEAD@{5}`，纯本地）、祖先（`HEAD^`、`HEAD~3`、`^2` 第二父）、范围（`A..B`、三点 `A...B` 配 `--left-right`）。`git add -p` 按 hunk 拆逻辑提交。Stash 栈（push/list/apply/pop/drop，`-u` 含未跟踪，`--keep-index`）；`git clean` 先 `-d -n` 预览。GPG 签名标签/提交，`git merge --verify-signatures`。搜索：`git grep -n`、pickaxe `git log -S`、`git log -L :函数:文件`。改写历史只在 push 前；`rebase -i` 的 pick/reword/edit/squash/fixup/drop。Reset 三棵树（HEAD/Index/工作区）：--soft/--mixed/--hard 依次停步。高级合并：stage 1/2/3 = 祖先/我方/对方，`-Xignore-all-space`，`--conflict=diff3`。Rerere 复用已记录的冲突解决。
- EN (7.6-7.15 tails + rest): Searching tail: pickaxe `git log -S`, `-G regex`, line log `git log -L :func:file`. Rewriting tail: squash/fixup, split via edit+reset HEAD^, drop; filter-branch nuclear option (book warns: prefer git-filter-repo) for removing files/subdirectory/email rewrite — all SHAs change. Reset tail: path reset unstages, checkout vs reset table (checkout moves HEAD itself and is worktree-safe without paths; reset moves branch HEAD points to). Advanced merging tail: stage1/2/3, merge-file re-merge, diff3 conflict style, combined diff `--cc`, undo merges (reset --hard local vs revert -m 1 shared; un-revert before re-merge), -Xours/-Xtheirs and `-s ours` fake merge. Rerere records conflict resolutions for reuse. Debugging: blame (-L, -C copy detection), bisect + `bisect run` script (exit 0=good). Submodules: separate repo as subdir, 160000 entry, .gitmodules, --recurse-submodules, detached HEAD caution, push --recurse-submodules=check/on-demand. Bundling: offline single-file transfer, verify/list-heads, incremental bundles. Replace: refs/replace grafts history without rewriting. Credentials: cache (memory 15min) / store (plaintext) / osxkeychain / GCM, helper protocol get/store/erase. Subtree merges: read-tree --prefix + merge -Xsubtree, all code in one repo but complex.
- 中文（7.6–7.15）：搜索尾部 pickaxe `log -S`、`-G` 正则、行日志 `log -L :函数:文件`。改写尾部 squash/fixup、edit+reset 拆分、drop；filter-branch 核选项（书中警告改用 git-filter-repo）删文件/子目录变根/改邮箱——所有 SHA 全变。Reset 尾部带路径 reset 取消暂存、checkout 与 reset 对照表（checkout 移 HEAD 本身、无路径时工作区安全；reset 移 HEAD 所指分支）。高级合并尾部 stage1/2/3、merge-file 重合并、diff3 冲突样式、combined diff `--cc`、撤销合并（本地 reset --hard vs 已共享 revert -m 1；再合并前先 un-revert）、-Xours/-Xtheirs 与 `-s ours` 假合并。Rerere 记录冲突解法复用。调试 blame（-L、-C 追复制来源）、bisect + `bisect run` 脚本（退出 0=good）。子模块独立仓库作子目录、160000 条目、.gitmodules、--recurse-submodules、detached HEAD 小心、push --recurse-submodules 检查。Bundle 离线单文件传输、verify/list-heads、增量包。Replace 用 refs/replace 嫁接历史不重写。凭据 cache（内存15分钟）/store（明文）/osxkeychain/GCM，helper 协议 get/store/erase。子树合并 read-tree --prefix + merge -Xsubtree，全代码一仓但流程复杂。

### What I built / 我做了什么
- 实测：`git show HEAD~1 --stat`、`git stash push -u -m` / list / pop、`git grep -n`、`git blame`、`git reflog -5`、`git bisect start/bad/good/reset`、`git worktree add/list/remove`、本地 submodule（`-c protocol.file.allow=always submodule add`，`git submodule status`，ls-tree 中 submod 为 160000 commit 条目）。日志 Ch7 段。

### Where I got stuck / 卡点与解决
- submodule 用本地路径默认被 file 协议限制拦：加 `-c protocol.file.allow=always` 解决（仅本地练习仓库，未改全局配置）。

### Checkpoint self-check / 过关自测
- stash/grep/blame/reflog/bisect/worktree/submodule + 续读补实操 rerere冲突记录/bundle打包克隆/replace/credential-store/subtree合并/filter-branch删secret.txt（filter-repo 未装标注）：Passed（2026-12-15，全章读完）。

## Ch8 Customizing Git / 定制 Git

### Key concepts / 核心概念
- EN: Three layers: config (system/global/local; core.editor, commit.template, core.pager, color.ui, core.autocrlf — Windows true, Linux/macOS input, core.whitespace, server-side receive.denyNonFastForwards/denyDeletes/fsckObjects), attributes (.gitattributes per-path: binary, diff=word textconv, ident, clean/smudge filters — note filter driver config does not propagate with the repo, export-ignore/export-subst, merge=ours), hooks (.git/hooks, remove .sample + chmod +x; client hooks not copied on clone, enforce policy server-side: pre-commit/prepare-commit-msg/commit-msg/post-commit, pre-rebase, pre-push, server pre-receive/update/post-receive).
- 中文：三层定制：配置（system/global/local；core.editor、commit.template、core.pager、color.ui、core.autocrlf——Windows 用 true、Linux/macOS 用 input、core.whitespace、服务端 receive.denyNonFastForwards/denyDeletes/fsckObjects）、属性（.gitattributes 按路径：binary、diff=word 转文本、ident、clean/smudge 过滤器——注意过滤器驱动配置不随仓库传播、export-ignore/export-subst、merge=ours）、钩子（.git/hooks，去 .sample 后缀 + chmod +x；客户端钩子 clone 时不复制，强制策略放服务端：pre-commit/prepare-commit-msg/commit-msg/post-commit、pre-rebase、pre-push、服务端 pre-receive/update/post-receive）。

### What I built / 我做了什么
- 实测：`git config core.editor true`、写 pre-commit 钩子（echo 提示）并在 commit 时触发、`.gitattributes` 写 `*.md text` 并 `git check-attr text -- README.md` 验证生效（日志 Ch8 段）。

### Where I got stuck / 卡点与解决
- 无卡点。

### Checkpoint self-check / 过关自测
- config/attributes/hooks 三件套实操：Passed（2026-12-15）。

## Ch9 Git and Other Systems / Git 与其他系统（读完）

### Key concepts / 核心概念
- EN: Git as client: git-svn bidirectional bridge (`git svn clone -s`, `dcommit` rewrites SHAs with git-svn-id, linear history only, rebase not merge); git-remote-hg helper (bookmark≈branch, Hg branch heavyweight, never rewrite); Perforce via Git Fusion (server bridge, usermap, view mapping) or git-p4 (client, shallow clone, submit linearizes merges). Migrating: SVN import with authors-file + --no-metadata + ref cleanup; Hg via hg-fast-export; P4 via Fusion/git-p4 @all; custom importer via git fast-import stream (mark/from/data, deleteall + M 644 inline).
- 中文：Git 作客户端：git-svn 双向桥（`git svn clone -s` 标准布局、`dcommit` 加 git-svn-id 重写 SHA、只能线性、用 rebase 不用 merge）；git-remote-hg 助手（bookmark≈branch、Hg branch 重量级、不可改写历史）；Perforce 用 Git Fusion（服务端桥、用户映射、view 路径映射）或 git-p4（客户端、浅克隆、submit 线性化合并）。迁移：SVN 导入配 authors-file + --no-metadata + 引用清理；Hg 用 hg-fast-export；P4 用 Fusion/git-p4 @all；自定义导入用 git fast-import 流（mark/from/data、deleteall + M 644 inline）。

### What I built / 我做了什么
- 本机无 SVN 等其他 VCS，未做迁移实操；仅演练 `git fast-export HEAD~1..HEAD` 看迁移用的流格式输出（日志 Ch9 段），标注为格式演示、非迁移实测。

### Where I got stuck / 卡点与解决
- 卡点：无 SVN/Hg/P4 环境。解决：原文读完，迁移实操标注待有源仓库时再做；fast-export 格式已演示。

### Checkpoint self-check / 过关自测
- 原文精读：Passed（2026-12-15，全章读完）；真实迁移实操 Not yet（无源系统）。

## Ch10 Git Internals / Git 内部原理（读完）

### Key concepts / 核心概念
- EN: Plumbing (low-level scriptable) vs porcelain (~30 friendly commands); .git core = objects/refs/HEAD/index. Objects: content-addressable key-value, blob (content only), tree (mode+type+SHA+name), commit (tree/parents/author/committer/message), annotated tag; storage header `<type> <size>\0`+content, SHA-1, zlib. Refs: files holding SHAs, HEAD symbolic ref vs detached, update-ref/symbolic-ref, remote refs as read-only bookmarks. Packfiles: loose→pack+idx, delta compression (newest full, older delta), dangling stay loose, verify-pack -v. Refspec: `[+]src:dst`, default fetch `+refs/heads/*:refs/remotes/origin/*`, push/delete (`:topic`). Transfer: dumb HTTP (GET info/refs, guess layout, no write) vs smart (upload-pack/receive-pack, pkt-line 4-hex length, 0000 flush, capabilities, want/have/done negotiation). Maintenance: gc --auto thresholds, packed-refs, recovery via reflog then fsck dangling, remove large objects via verify-pack+rev-list+filter-branch+prune. Environment: GIT_DIR/GIT_WORK_TREE/GIT_INDEX_FILE, GIT_AUTHOR_*/GIT_COMMITTER_* override config, GIT_SSH_COMMAND, GIT_TRACE* debugging.
- 中文：Plumbing 底层可脚本串联 vs porcelain 约30个友好命令；.git 核心 objects/refs/HEAD/index。对象：内容寻址键值存储，blob 只存内容、tree 存 mode+type+SHA+文件名、commit 存 tree/parent/作者/提交者/消息、附注标签为第四种对象；存储 header `<type> <size>\0`+内容算 SHA-1 再 zlib。引用：存 SHA 的文件，HEAD 符号引用 vs detached，update-ref/symbolic-ref，远程引用是只读书签。Packfile：松散对象打包成 pack+idx，delta 压缩（最新版完整、旧版存 delta），悬空对象保持松散，verify-pack -v 查看。Refspec：`[+]src:dst`，默认 fetch `+refs/heads/*:refs/remotes/origin/*`，push/删除（`:topic`）。传输：哑 HTTP（GET info/refs 猜布局、不能写）vs 智能协议（upload-pack/receive-pack，pkt-line 4位十六进制长度、0000 结束、capabilities、want/have/done 协商）。维护：gc --auto 阈值、packed-refs、恢复先 reflog 后 fsck 悬空对象、删大对象 verify-pack+rev-list+filter-branch+prune。环境变量：GIT_DIR/GIT_WORK_TREE/GIT_INDEX_FILE、GIT_AUTHOR_*/GIT_COMMITTER_* 覆盖配置、GIT_SSH_COMMAND、GIT_TRACE* 调试。

### What I built / 我做了什么
- 实测 plumbing 命令：`git hash-object -w --stdin` 写 blob 并得哈希、`git cat-file -p/-t HEAD` 看 commit 对象、`git ls-tree HEAD` 列 tree（submod 为 160000 commit）、`git rev-parse HEAD`、`git count-objects -v`（48 个松散对象）、`git fsck --no-dangling` 无报错（日志 Ch10 段）。

### Where I got stuck / 卡点与解决
- 续读补实操：gc 打包+verify-pack、show-ref/symbolic-ref/update-ref/for-each-ref、ls-remote、refspec fetch dry-run、upload-pack 协议握手、fsck、reflog expire dry-run、GIT_AUTHOR_* 环境变量提交。

### Checkpoint self-check / 过关自测
- plumbing/packfile/refs/refspec/transfer/env 实操 + 原文精读：Passed（2026-12-15，全章读完）。

---

## Improvement log / 自我复盘

- 踩坑：5 个分身并行逐节抓同一站点，触发 429 限流，整本书只读到约一半章节。规则：**同一站点逐节抓取必须串行 + 间隔，禁止并行突发**；并行只用于不同站点/不同任务。续读清单已列在文首，限流解除后串行补读，补完再更新本笔记覆盖状态。
- 踩坑：submodule 本地路径被 file 协议限制拦。规则：本地 submodule 练习用 `-c protocol.file.allow=always` 单次放行，不改全局配置。
- 规则：读不到就标注读不到，实操做过不等于原文读过；笔记每章分开写「原文覆盖」与「实操」，不混报。
- 续读完成（2026-12-15）：改用官方源仓库 progit/progit2 本地 AsciiDoc 原文补齐全部未读节，10 章读完；补实操 rerere/bundle/replace/credential/subtree/filter-branch/packfile/refs/refspec/transfer/env，日志增至 722 行、127 条 git 命令、无 fatal（origin 不存在的 fetch 报错已剔除并用 subproj 远程重跑）。规则更新：抓站限流时优先找官方源仓库本地读，不重试原站。
- 验证（交付前已跑）：exercise-log.txt 722 行、127 条 git 命令、无 fatal；练习仓库最终 `git log --graph --all` 含 merge 菱形、tag v1.0、submodule 提交；`git fsck` 无报错。本笔记与模块 notes 更新后在 cs-curriculum 仓库 commit，commit 号见回报。
