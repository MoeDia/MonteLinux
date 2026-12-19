#!/bin/sh
# Bring the test VM's installed system to the pushed commit of a branch, then restart its
# desktop session. Runs over the VM's serial console (logged in as the test user).
#   vm-sync.sh [branch]      default: design
set -eu
here=$(cd "$(dirname "$0")" && pwd)
VM=${VM:-$HOME/vm/void}
branch=${1:-design}
# the pushed copy of this repo, as an archive from its GitHub address
slug=$(git -C "$here" remote get-url origin | sed -E 's#.*github\.com[:/]##; s#\.git$##')
python3 -I "$here/vmctl.py" "$VM/test.sock" run "
t=\$(mktemp -d)
for i in 1 2 3 4 5; do curl -fsSL https://codeload.github.com/$slug/tar.gz/refs/heads/$branch -o \$t/a.tgz && break; sleep 2; done
tar -xzf \$t/a.tgz -C \$t --strip-components=1
cp -a \$t/home/. ~/
~/.local/bin/render-levels
~/.local/bin/icons
echo test | sudo -S -p '' cp -dR --preserve=mode,timestamps \$t/rootfs/. /
rm -rf \$t
pkill -x sway
until pgrep -x waybar >/dev/null; do sleep 1; done
echo synced
" --timeout 300
