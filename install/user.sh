#!/bin/sh
# Finish the user's home. Runs as the user, from setup.sh.
set -eu
part() { echo ":: $*"; }   # the installer's progress bar counts these
here=$(dirname "$0")
# the five folders of ~/.config/user-dirs.dirs; xdg-user-dirs-update points a missing one at ~
mkdir -p ~/Documents ~/Downloads ~/Music ~/Pictures ~/Videos
xdg-user-dirs-update
part 'programs from their own sites'
sh "$here/upstream.sh"
part 'icons and wallpapers'
~/.local/bin/icons
~/.local/bin/render-levels
~/.local/bin/wallpaper cache   # thumbnails of the paintings in ~/Pictures/Wallpapers
part 'editor'
# Neovim's plugins at the versions in lazy-lock.json, so the editor is ready on first start
nvim --headless "+Lazy! restore" +qa
part 'browser'
# a first, invisible Firefox start makes the profile, so the session can give it its style, and
# installs the two extensions, so their welcome tabs open here and never on the screen
firefox --headless about:blank >/dev/null 2>&1 &
ff=$!
for _ in $(seq 120); do
    [ "$(find ~/.config/mozilla/firefox -path '*/extensions/*.xpi' 2>/dev/null | wc -l)" -ge 2 ] && break
    sleep 1
done
sleep 10   # an extension opens its welcome tab just after it is installed
kill "$ff" 2>/dev/null || true
wait "$ff" 2>/dev/null || true
# its blank tab is not a session to bring back on the first real start
rm -rf ~/.config/mozilla/firefox/*/sessionstore-backups ~/.config/mozilla/firefox/*/sessionstore.jsonlz4
