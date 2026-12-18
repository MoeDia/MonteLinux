#!/bin/sh
# Programs that Void does not package, from their official releases. Runs as the user and
# installs into ~/.local/bin.
set -eu
bin=$HOME/.local/bin
mkdir -p "$bin"

fetch() {   # name url sha256
    tmp=$(mktemp)
    curl -fsSL --retry 3 -o "$tmp" "$2"
    echo "$3  $tmp" | sha256sum -c --quiet || { rm -f "$tmp"; echo "$1: checksum mismatch" >&2; exit 1; }
    install -m 755 "$tmp" "$bin/$1"
    rm -f "$tmp"
}

# herdr 0.9.5, pinned by checksum
fetch herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-linux-x86_64 \
    14d9e8bc8b4a9e0118d77c32266f76d461f09b40342eb23752960bd89f59929d

# Claude Code, from its official installer, which verifies its own download. Saved first: a
# failed download must stop the install, not run half a script.
tmp=$(mktemp)
curl -fsSL --retry 3 -o "$tmp" https://claude.ai/install.sh
bash "$tmp"
rm -f "$tmp"
# what the installer leaves behind besides the program: npm's log and update check, backups of
# a config that has never been edited
rm -rf ~/.npm ~/.claude/backups ~/.claude/downloads
