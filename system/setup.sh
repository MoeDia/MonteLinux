#!/bin/sh
# Runs inside the new system (chroot) as root. Reads the user name and password
# from stdin, one per line. Everything it writes is ours: no package-owned file is
# edited, so `xbps-install -Su` never overwrites or conflicts with it.
set -eu
M=/opt/montelinux
IFS= read -r user
IFS= read -r pass

echo monte > /etc/hostname
ln -sf /usr/share/zoneinfo/Asia/Dubai /etc/localtime
printf 'LANG=en_US.UTF-8\n' > /etc/locale.conf
sed -i 's/^#\(en_US.UTF-8 UTF-8\)/\1/' /etc/default/libc-locales   # (xbps keeps local edits on update)
xbps-reconfigure -f glibc-locales

# system files of ours (each path is absent from every package)
cp -a "$M/system/etc/." /etc/

# the user
useradd -m -G wheel,audio,video,input,_seatd,bluetooth -s /bin/bash "$user"
printf '%s:%s\n' "$user" "$pass" | chpasswd
unset pass
printf '%%wheel ALL=(ALL:ALL) ALL\n' > /etc/sudoers.d/10-wheel
chmod 440 /etc/sudoers.d/10-wheel

# auto-login on tty1 through a service of our own (agetty-tty1 stays stock)
sed "s/@USER@/$user/" "$M/system/sv/agetty-autologin-tty1/conf.in" > /etc/sv/agetty-autologin-tty1/conf
for sv in dbus seatd dhcpcd chronyd bluetoothd agetty-autologin-tty1; do
    ln -sf "/etc/sv/$sv" /etc/runit/runsvdir/default/
done
rm -f /etc/runit/runsvdir/default/agetty-tty1

# the user's configs: linked from the repo copy with stow, owned by the user
chown -R "$user:$user" "$M/home"
su - "$user" -c "xdg-user-dirs-update && cd $M/home && stow --target=\$HOME --restow */ && MONTE=$M ~/.local/bin/monte-icons && MONTE=$M ~/.local/bin/monte-render-levels"

# boot: GRUB on the EFI partition, our theme, hidden unless Shift is held
grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=MonteLinux --recheck
xbps-reconfigure -fa
