#!/bin/sh
# Finish the user's home. Runs as the user, from setup.sh.
set -eu
here=$(dirname "$0")
# the five folders of ~/.config/user-dirs.dirs; xdg-user-dirs-update points a missing one at ~
mkdir -p ~/Documents ~/Downloads ~/Music ~/Pictures ~/Videos
xdg-user-dirs-update
sh "$here/upstream.sh"
~/.local/bin/icons
~/.local/bin/render-levels
~/.local/bin/wallpaper cache   # thumbnails of the paintings in ~/Pictures/Wallpapers
# Neovim's plugins at the versions in lazy-lock.json, so the editor is ready on first start
nvim --headless "+Lazy! restore" +qa
# a first, invisible Firefox start makes the profile, so the session can give it its style
shot=$(mktemp)
timeout 60 firefox --headless --screenshot "$shot" about:blank >/dev/null 2>&1 || true
rm -f "$shot"
