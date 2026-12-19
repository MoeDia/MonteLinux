#!/bin/sh
# Bring this PC to the repo's files without reinstalling: the home files, the system files,
# the lights program and the boot menu, then reload Sway (the bar restarts with it).
# The session keeps running, so a terminal (and anything in it) survives.
#   sh tools/pc-apply.sh      as the desktop user, on the installed PC
# A change to the session script, a service or the kernel options shows after a restart.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
cp -a "$here/home/." ~/
~/.local/bin/render-levels
~/.local/bin/icons
# the same steps as install/setup.sh, for the files that already exist
sudo sh -eu -c '
cp -dR --preserve=mode,timestamps "$1/rootfs/." /
chmod 440 /etc/sudoers.d/20-power
visudo -cq
dconf update
make -s -C "$1/src/lights" install PREFIX=/usr/local
make -s -C "$1/src/lights" clean
sv restart lights >/dev/null
grub-mkconfig -o /boot/grub/grub.cfg 2>/dev/null
' sh "$here"
swaymsg -q reload
echo applied
