#!/bin/sh
# Install a minimal Void (glibc) onto /dev/vda inside the live VM: the build host
# that runs void-mklive. BIOS boot, one ext4 partition, serial console.
set -eu
disk=/dev/vda
repo=https://repo-default.voidlinux.org/current

printf 'label: dos\n,,L,*\n' | sfdisk -q "$disk"
mkfs.ext4 -q -F -L buildroot "${disk}1"
mount "${disk}1" /mnt
mkdir -p /mnt/var/db/xbps/keys
cp /var/db/xbps/keys/* /mnt/var/db/xbps/keys/
XBPS_ARCH=x86_64 xbps-install -Sy -r /mnt -R "$repo" \
    base-system grub git make qemu-user-static squashfs-tools xorriso mtools \
    dosfstools e2fsprogs liblz4 curl ImageMagick
for d in dev proc sys; do mount --rbind "/$d" "/mnt/$d"; done
cp /etc/resolv.conf /mnt/etc/
chroot /mnt /bin/sh -eu <<'EOF'
echo build > /etc/hostname
echo 'LABEL=buildroot / ext4 defaults 0 1' > /etc/fstab
echo 'root:build' | chpasswd
ln -sf /etc/sv/dhcpcd /etc/runit/runsvdir/default/
ln -sf /etc/sv/agetty-ttyS0 /etc/runit/runsvdir/default/
sed -i 's/^#\?GRUB_CMDLINE_LINUX_DEFAULT=.*/GRUB_CMDLINE_LINUX_DEFAULT="console=ttyS0,115200 loglevel=4"/' /etc/default/grub
printf 'GRUB_TERMINAL=serial\nGRUB_SERIAL_COMMAND="serial --speed=115200"\nGRUB_TIMEOUT=1\n' >> /etc/default/grub
grub-install --target=i386-pc /dev/vda
xbps-reconfigure -fa
EOF
echo BUILD-HOST-INSTALLED
