#!/bin/sh
# Finish the user's home. Runs as the user, from setup.sh.
set -eu
here=$(dirname "$0")
xdg-user-dirs-update
sh "$here/upstream.sh"
~/.local/bin/icons
~/.local/bin/render-levels
