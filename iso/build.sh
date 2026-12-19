#!/bin/sh
# Build the installer ISO inside the Void build host. Usage: iso/build.sh OUTPUT.iso
# void-mklive is pinned to one exact commit (1 Nov 2026), new enough for Void's current kernel.
set -eu
out=$(realpath -m "${1:?usage: iso/build.sh OUTPUT.iso}")
here=$(cd "$(dirname "$0")/.." && pwd)
# the ISO is built from the last commit: refuse to silently leave out uncommitted work
[ -z "$(git -C "$here" status --porcelain)" ] || { echo "commit or stash your changes first" >&2; exit 1; }
MKLIVE_SHA=92e580a90a5e806649f95b772650f03a598c9f35
work=${WORK:-/var/tmp/iso}
mkdir -p "$work"
if [ ! -d "$work/void-mklive" ]; then
    git clone -q https://github.com/void-linux/void-mklive "$work/void-mklive"
fi
git -C "$work/void-mklive" fetch -q origin "$MKLIVE_SHA"
git -C "$work/void-mklive" checkout -q "$MKLIVE_SHA"
[ "$(git -C "$work/void-mklive" rev-parse HEAD)" = "$MKLIVE_SHA" ] || { echo "void-mklive is not at $MKLIVE_SHA"; exit 1; }

inc="$work/include"
rm -rf "$inc"; mkdir -p "$inc/usr/share/installer" "$inc/usr/local/bin"
# only the files that get installed (the paintings among them, in home/Pictures/Wallpapers)
git -C "$here" archive --format=tar HEAD rootfs home src install | tar -x -C "$inc/usr/share/installer"
install -m 755 "$here/iso/installer" "$inc/usr/local/bin/installer"
# the installer starts by itself on the first screen; screens 2 to 6 keep a login (root, voidlinux)
install -Dm 755 "$here/iso/installer-service" "$inc/etc/sv/installer/run"
mkdir -p "$inc/etc/runit/runsvdir/default" "$inc/etc/sv/agetty-tty1"
ln -s /etc/sv/installer "$inc/etc/runit/runsvdir/default/installer"
touch "$inc/etc/sv/agetty-tty1/down"

# Test builds (TEST=1) compress quickly and add a root console on the serial port,
# which tools/vmctl.py drives in the test VM. The release uses xz and no serial console.
if [ "${TEST:-0}" = 1 ]; then
    comp="-s lzo -i lz4"
    cmdline="console=tty0 console=ttyS0,115200"
    ln -s /etc/sv/agetty-ttyS0 "$inc/etc/runit/runsvdir/default/agetty-ttyS0"
else
    comp="-s xz -i xz"
    cmdline="quiet loglevel=3 console=tty3 vt.global_cursor_default=0"
fi

cd "$work/void-mklive"
# the USB goes straight to the installer; Esc at power-on still shows the menu of other ways to start
sed -i 's/^timeout=.*/timeout=1/; s/^timeout_style=.*/timeout_style=hidden/' grub/grub_void.cfg.pre
# A light live system: it only runs the installer, which downloads the PC's system (with all
# its firmware) from the repository. So: Void's minimal base, the held kernel and the tools the
# installer calls; none of the firmware packages the kernel's linux-base would bring
# (iso/postsetup adds the wired Realtek files and drops translations and manuals).
# shellcheck disable=SC2086  # $comp is two options on purpose
./mklive.sh -a x86_64 -T "Void Linux" -k us -l en_US.UTF-8 $comp -C "$cmdline" \
    -r https://repo-fastly.voidlinux.org/current \
    -b base-minimal -v linux6.18 -g "linux-firmware-network linux-firmware-broadcom linux-firmware-amd linux-firmware-nvidia linux-firmware-intel sof-firmware alsa-firmware" \
    -x "$here/iso/postsetup" \
    -p "bash kmod eudev kbd ncurses iproute2 iputils ca-certificates dhcpcd curl e2fsprogs dosfstools grub-x86_64-efi efibootmgr" \
    -I "$inc" -o "$out"
