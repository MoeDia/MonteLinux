#!/bin/sh
# Build the MonteLinux ISO inside the Void build host. Usage: iso/build.sh OUTPUT.iso
# void-mklive is pinned to one exact commit (1 Nov 2026), new enough for Void's current kernel.
set -eu
out=${1:?usage: iso/build.sh OUTPUT.iso}
here=$(cd "$(dirname "$0")/.." && pwd)
MKLIVE_SHA=92e580a90a5e806649f95b772650f03a598c9f35
work=${WORK:-/var/tmp/monte-iso}
mkdir -p "$work"
if [ ! -d "$work/void-mklive" ]; then
    git clone -q https://github.com/void-linux/void-mklive "$work/void-mklive"
fi
git -C "$work/void-mklive" checkout -q "$MKLIVE_SHA"
[ "$(git -C "$work/void-mklive" rev-parse HEAD)" = "$MKLIVE_SHA" ] || { echo "void-mklive is not at $MKLIVE_SHA"; exit 1; }

inc="$work/include"
rm -rf "$inc"; mkdir -p "$inc/opt" "$inc/usr/local/bin"
git -C "$here" archive --format=tar --prefix=montelinux/ HEAD | tar -x -C "$inc/opt"
install -m 755 "$here/iso/monte-install" "$inc/usr/local/bin/monte-install"
install -Dm 644 "$here/iso/issue" "$inc/etc/issue"   # the live login text

cd "$work/void-mklive"
# test builds (FAST=1) compress quickly; the release uses xz
if [ "${FAST:-0}" = 1 ]; then comp="-s lzo -i lz4"; else comp="-s xz -i xz"; fi
# shellcheck disable=SC2086  # $comp is two options on purpose
./mklive.sh -a x86_64 -T "MonteLinux" -k us -l en_US.UTF-8 $comp \
    -p "dosfstools e2fsprogs grub-x86_64-efi efibootmgr curl" \
    -I "$inc" -o "$out"
