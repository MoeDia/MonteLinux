#!/bin/sh
# Build the MonteLinux ISO inside the Void build host. Usage: iso/build.sh OUTPUT.iso
# void-mklive is pinned to the tag that made Void's 20250202 images.
set -eu
out=${1:?usage: iso/build.sh OUTPUT.iso}
here=$(cd "$(dirname "$0")/.." && pwd)
MKLIVE_TAG=v20250202
MKLIVE_SHA=97416b732b5e3277580e21c8c2aa1bcc501ee527
work=${WORK:-/var/tmp/monte-iso}
mkdir -p "$work"
if [ ! -d "$work/void-mklive" ]; then
    git clone -q --branch "$MKLIVE_TAG" https://github.com/void-linux/void-mklive "$work/void-mklive"
fi
[ "$(git -C "$work/void-mklive" rev-parse HEAD)" = "$MKLIVE_SHA" ] || { echo "void-mklive is not $MKLIVE_TAG"; exit 1; }

inc="$work/include"
rm -rf "$inc"; mkdir -p "$inc/opt" "$inc/usr/local/bin"
git -C "$here" archive --format=tar --prefix=montelinux/ HEAD | tar -x -C "$inc/opt"
install -m 755 "$here/iso/monte-install" "$inc/usr/local/bin/monte-install"

cd "$work/void-mklive"
./mklive.sh -a x86_64 -T "MonteLinux" -k us -l en_US.UTF-8 \
    -p "dosfstools e2fsprogs grub-x86_64-efi efibootmgr curl" \
    -I "$inc" -o "$out"
