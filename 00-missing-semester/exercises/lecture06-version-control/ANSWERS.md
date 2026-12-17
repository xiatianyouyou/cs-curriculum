# Lecture 6 — Version Control (Git) (2026-12-16)

Source: https://missing.csail.mit.edu/2020/version-control/ (read in full).
Driver: `../run_lecture05_06.py`, outputs in `run-log.txt`.

Data model, in my own words: a blob is file bytes, a tree maps names to
blobs/trees, a commit is parents + author + message + top-level tree.
Objects are content-addressed by SHA-1; references are mutable human names
pointing at commit hashes; HEAD is "where I am". A repo is just objects +
references, so every git command is a manipulation of the commit DAG.
Verified by hand: rebuilt the lecture's `foo/bar.txt` + `baz.txt` tree,
read it back with `git cat-file -p HEAD^{tree}`, confirmed the blob hash
matches `git hash-object`, made a merge commit and counted 2 `parent`
lines, and looked at `.git/refs/heads/main` + `.git/HEAD` as plain files.

## Exercises
1. Pro Git already read in full on 2026-12-15 (all 10 chapters, see
   `../../pro-git/notes.md`), relating commands to the data model above.
2. Cloned https://github.com/missing-semester/missing-semester (861
   commits). History graph viewed with `git log --all --graph --decorate
   --oneline` (merge commits visible). Last person to modify `README.md`:
   Anish Athalye, commit `49f676c` "Tweak text about license"
   (`git log -1 -- README.md`). The `collections:` line of `_config.yml`
   (line 19) was last touched by `a88b4eac` (Anish Athalye, 2020-01-17),
   commit message "Redo lectures as a collection" (`git blame` + `git show`).
3. Sensitive-file purge: committed `secret.txt`, then removed it from all
   history with `git filter-branch --index-filter 'git rm --cached
   --ignore-unmatch secret.txt'`, expired reflogs, `git gc --prune=now`.
   Verified: 0 commits touch `secret.txt`, no reachable object contains the
   secret. Lesson: hashes are rewritten; if it was ever pushed, the secret
   is compromised and must be rotated — force-push is not enough.
   (git-filter-repo not installed; filter-branch used, as in Pro Git notes.)
4. Stash on the clone: appended a line to `README.md`, `git stash push`
   made the tree clean, `git log --all --oneline` unchanged (stash is a
   ref, not a branch commit in the log), `git stash pop` restored the
   change; then discarded it. Useful when you must switch context (pull,
   urgent fix on another branch) without committing half-finished work.
5. `git graph` alias created in real `~/.gitconfig` (this VM's runtime
   redirects git's global config to `/var/lib/hatch/git/config`, so the
   driver sets `GIT_CONFIG_GLOBAL=$HOME/.gitconfig` explicitly — on a
   normal machine plain `git config --global` writes the same file)
   (`log --all --graph --decorate --oneline`) and in `../dotfiles/gitconfig`;
   verified by running `git graph` in cs-curriculum.
6. Global gitignore: `~/.gitignore_global` created (`.DS_Store`, `*~`,
   `*.swp`, …), `git config --global core.excludesfile ~/.gitignore_global`
   set; verified `.DS_Store`/`*.swp` don't show in `git status`.
7. BLOCKED: fork + pull request on GitHub needs the user's GitHub account
   (same blocker as the cs-curriculum push). The fork/PR flow was simulated
   locally with a bare remote + second clone on 2026-12-15 (Pro Git notes).
   The lecture also says only submit useful PRs, don't spam — noted.
