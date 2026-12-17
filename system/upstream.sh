#!/bin/sh
# Programs not in Void's repos, from their official releases, each pinned by version and
# SHA-256 (docs/decisions.md). Run as the user; installs into ~/.local/bin. Re-run to update
# only after changing a pin here.
set -eu
bin=$HOME/.local/bin
mkdir -p "$bin"

fetch() {   # name version url sha256
    tmp=$(mktemp)
    curl -fsSL --retry 3 -o "$tmp" "$3"
    echo "$4  $tmp" | sha256sum -c --quiet || { rm -f "$tmp"; echo "upstream: $1 $2 failed its checksum" >&2; exit 1; }
    install -m 755 "$tmp" "$bin/$1"
    rm -f "$tmp"
}

# herdr: the terminal agent multiplexer (Apache-2.0)
fetch herdr v0.9.5 https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-linux-x86_64 \
    14d9e8bc8b4a9e0118d77c32266f76d461f09b40342eb23752960bd89f59929d

# Claude Code: Anthropic's official native installer (it verifies its own download).
# Sign-in and settings are the owner's.
command -v claude >/dev/null || curl -fsSL https://claude.ai/install.sh | bash
