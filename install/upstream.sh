#!/bin/sh
# Programs that Void does not package, from their official releases. Runs as the user and
# installs into ~/.local.
set -eu
bin=$HOME/.local/bin
mkdir -p "$bin"

fetch() {   # name url sha256: download into $tmp, and stop if it is not the pinned file
    tmp=$(mktemp)
    curl -fsSL --retry 3 -o "$tmp" "$2"
    echo "$3  $tmp" | sha256sum -c --quiet || { rm -f "$tmp"; echo "$1: checksum mismatch" >&2; exit 1; }
}

# herdr 0.9.5, pinned by checksum
fetch herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-linux-x86_64 \
    14d9e8bc8b4a9e0118d77c32266f76d461f09b40342eb23752960bd89f59929d
install -m 755 "$tmp" "$bin/herdr"
rm -f "$tmp"

# LocalSend 1.19.1, pinned by checksum: files to and from phones and PCs on the home network
fetch localsend https://github.com/localsend/localsend/releases/download/v1.19.1/LocalSend-1.19.1-linux-x86-64.tar.gz \
    da61fe11af4ce680082206cd8b59dcad214a960dd2336956fea04a7145b8a28e
app=$HOME/.local/lib/localsend
rm -rf "$app"
mkdir -p "$app" ~/.local/share/icons/hicolor/256x256/apps
tar -xzf "$tmp" -C "$app"
rm -f "$tmp"
ln -sf "$app/localsend_app" "$bin/localsend"
ln -sf "$app/data/flutter_assets/assets/img/logo-256.png" ~/.local/share/icons/hicolor/256x256/apps/localsend.png

# Claude Code, from its official installer, which verifies its own download. Saved first: a
# failed download must stop the install, not run half a script.
tmp=$(mktemp)
curl -fsSL --retry 3 -o "$tmp" https://claude.ai/install.sh
bash "$tmp"
rm -f "$tmp"
# what the installer leaves behind besides the program: npm's log and update check, backups of
# a config that has never been edited
rm -rf ~/.npm ~/.claude/backups ~/.claude/downloads
