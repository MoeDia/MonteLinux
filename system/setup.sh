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
chmod 440 /etc/sudoers.d/10-wheel /etc/sudoers.d/20-monte-power
visudo -cq

# auto-login on tty1 through a service of our own (agetty-tty1 stays stock)
sed "s/@USER@/$user/" "$M/system/sv/agetty-autologin-tty1/conf.in" > /etc/sv/agetty-autologin-tty1/conf
# the lights and cooler display (src/monte-lights)
make -C "$M/src/monte-lights" install PREFIX=/usr/local
make -C "$M/src/monte-lights" clean
chmod 755 /etc/zzz.d/suspend/10-monte-lights /etc/zzz.d/resume/10-monte-lights /etc/sv/monte-lights/run
for sv in dbus seatd dhcpcd chronyd bluetoothd agetty-autologin-tty1 monte-lights; do
    ln -sf "/etc/sv/$sv" /etc/runit/runsvdir/default/
done
rm -f /etc/runit/runsvdir/default/agetty-tty1

# the user's configs: linked from the repo copy with stow, owned by the user
chown -R "$user:$user" "$M/home"
su - "$user" -c "xdg-user-dirs-update && cd $M/home && stow --target=\$HOME --restow */ && mkdir -p ~/.config/btop && cp -n $M/system/defaults/btop/btop.conf ~/.config/btop/ && mkdir -p ~/.config/Thunar && cp -n $M/system/defaults/Thunar/uca.xml ~/.config/Thunar/ && git config --global include.path ~/.gitconfig.monte && $M/system/upstream.sh && MONTE=$M ~/.local/bin/monte-icons && MONTE=$M ~/.local/bin/monte-render-levels"

# boot: GRUB on the EFI partition, our theme, hidden unless a key is held (Esc or Shift)
theme=/boot/grub/themes/monte
mkdir -p "$theme"
cp "$M"/system/grub/monte/* "$theme/"
for f in IBMPlexSans-Regular:14 IBMPlexSans-Medium:14 IBMPlexMono-Regular:11; do
    name=${f%:*} size=${f#*:}
    grub-mkfont -s "$size" -o "$theme/$name-$size.pf2" "/usr/share/fonts/TTF/$name.ttf"
done
# /etc/default/grub is xbps-managed config: local edits are kept on update (xbps writes .new-*)
sed -i -e '/^GRUB_TIMEOUT=/d' -e '/^GRUB_TIMEOUT_STYLE=/d' -e '/^GRUB_THEME=/d' \
       -e '/^GRUB_GFXMODE=/d' -e '/^GRUB_CMDLINE_LINUX_DEFAULT=/d' /etc/default/grub
cat >> /etc/default/grub <<EOF
GRUB_TIMEOUT=1
GRUB_TIMEOUT_STYLE=hidden
GRUB_GFXMODE=1920x1080
GRUB_THEME=$theme/theme.txt
GRUB_CMDLINE_LINUX_DEFAULT="quiet loglevel=3"
EOF
grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=MonteLinux --recheck
xbps-reconfigure -fa
