#!/bin/sh
# Install dotfiles by symlinking into $HOME (Lecture 5 dotfiles ex3).
# Idempotent: existing real files are backed up to <name>.bak.<timestamp>,
# existing symlinks are replaced. Usage: ./install.sh [target_home]
set -eu
SRC=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DEST=${1:-$HOME}
mkdir -p "$DEST"
link() {
    src="$SRC/$1"; dst="$DEST/$2"
    if [ -e "$dst" ] && [ ! -L "$dst" ]; then
        mv "$dst" "$dst.bak.$(date +%Y%m%d%H%M%S)"
        echo "backed up existing $dst"
    fi
    ln -sfn "$src" "$dst"
    echo "linked $dst -> $src"
}
link bashrc           .bashrc
link gitconfig        .gitconfig
link gitignore_global .gitignore_global
link inputrc          .inputrc
link tmux.conf        .tmux.conf
# ssh_config.example is a template: copy+edit manually, never auto-install.
echo "done. (ssh_config.example: copy to ~/.ssh/config and edit by hand)"
