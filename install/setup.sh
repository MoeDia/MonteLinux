#!/bin/sh
# Configure a freshly installed system. Runs as root inside it (chroot), from the
# directory holding rootfs/, home/, src/ and install/. Reads the user name, the
# computer name and the password from stdin, one per line.
# No file owned by a package is replaced: package updates never undo this.
set -eu
src=$(cd "$(dirname "$0")/.." && pwd)
part() { echo ":: $*"; }   # the installer's progress bar counts these
IFS= read -r user
IFS= read -r host
IFS= read -r pass

part 'language'
# --- locale, time, name ---------------------------------------------------------
echo "$host" > /etc/hostname
ln -sf /usr/share/zoneinfo/Asia/Dubai /etc/localtime
printf 'LANG=en_US.UTF-8\n' > /etc/locale.conf
# libc-locales is a configuration file: xbps keeps local edits on update
sed -i 's/^#\(en_US.UTF-8 UTF-8\)/\1/' /etc/default/libc-locales
xbps-reconfigure -f glibc-locales

part 'system files'
# --- system files -------------------------------------------------------------
# copied as root, never keeping the source files' owner: everything lands owned by root
cp -dR --preserve=mode,timestamps "$src/rootfs/." /
sed "s/@USER@/$user/" "$src/install/autologin.conf.in" > /etc/sv/agetty-autologin-tty1/conf
chmod 440 /etc/sudoers.d/20-power
dconf update   # compile the desktop defaults in /etc/dconf/db/local.d
printf '%%wheel ALL=(ALL:ALL) ALL\n' > /etc/sudoers.d/10-wheel
chmod 440 /etc/sudoers.d/10-wheel
visudo -cq

# sound: PipeWire with its session manager, the PulseAudio bridge and ALSA
mkdir -p /etc/pipewire/pipewire.conf.d /etc/alsa/conf.d
ln -sf /usr/share/examples/wireplumber/10-wireplumber.conf /etc/pipewire/pipewire.conf.d/
ln -sf /usr/share/examples/pipewire/20-pipewire-pulse.conf /etc/pipewire/pipewire.conf.d/
ln -sf /usr/share/alsa/alsa.conf.d/50-pipewire.conf /etc/alsa/conf.d/
ln -sf /usr/share/alsa/alsa.conf.d/99-pipewire-default.conf /etc/alsa/conf.d/

part 'lights'
# the lights and cooler display
make -C "$src/src/lights" install PREFIX=/usr/local
make -C "$src/src/lights" clean

# --- services -----------------------------------------------------------------
for sv in dbus seatd turnstiled socklog-unix nanoklogd dhcpcd chronyd bluetoothd agetty-autologin-tty1 lights; do
    ln -sf "/etc/sv/$sv" /etc/runit/runsvdir/default/
done

part 'account'
# --- the user -----------------------------------------------------------------
skel=$(mktemp -d)   # empty: every dotfile comes from home/
useradd -m -k "$skel" -s /bin/bash "$user"
rmdir "$skel"
usermod -G wheel,audio,video,input,_seatd,_pipewire,bluetooth,socklog "$user"
printf '%s:%s\n' "$user" "$pass" | chpasswd
unset pass
home=$(getent passwd "$user" | cut -d: -f6)
cp -a "$src/home/." "$home/"
chmod 700 "$home"   # private, as useradd made it; the copy took the folder's own mode
chown -R "$user:$user" "$home"
su - "$user" -c "sh '$src/install/user.sh'"

part 'start-up'
# --- boot ---------------------------------------------------------------------
theme=/boot/grub/themes/void
for f in IBMPlexSans-Regular:14 IBMPlexSans-Medium:14 IBMPlexMono-Regular:11; do
    name=${f%:*} size=${f#*:}
    grub-mkfont -s "$size" -o "$theme/$name-$size.pf2" "/usr/share/fonts/TTF/$name.ttf"
done
# /etc/default/grub is a configuration file: xbps keeps local edits on update
sed -i -e '/^GRUB_TIMEOUT=/d' -e '/^GRUB_TIMEOUT_STYLE=/d' -e '/^GRUB_THEME=/d' \
       -e '/^GRUB_GFXMODE=/d' -e '/^GRUB_CMDLINE_LINUX_DEFAULT=/d' /etc/default/grub
# console=tty3: every start-up and shut-down message goes to screen 3 (Ctrl+Alt+F3), so the
# screen you see stays black until the desktop
cat >> /etc/default/grub <<EOF
GRUB_TIMEOUT=1
GRUB_TIMEOUT_STYLE=hidden
GRUB_GFXMODE=1920x1080,auto
GRUB_THEME=$theme/theme.txt
GRUB_CMDLINE_LINUX_DEFAULT="quiet loglevel=3 console=tty3 vt.global_cursor_default=0 mitigations=off split_lock_detect=off nowatchdog nmi_watchdog=0 preempt=full"
EOF
# first at the fallback path every UEFI firmware tries, then as a named boot entry, which some
# firmware refuses (a full boot list); the PC starts either way
grub-install --target=x86_64-efi --efi-directory=/boot/efi --removable --recheck
grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=void --recheck ||
    echo "no boot entry saved; the PC starts from the fallback path"
part 'last settings'
# the lights program's own user, before the boot image is built: udev names its group in there
useradd -r -U -d /var/empty -s /bin/false -c lights _lights
xbps-reconfigure -fa
# reconfiguring runit-void links its default logins again: screen 1 is the desktop's autologin,
# screen 2 stays as a spare console, screens 3-6 are not needed
rm -f /etc/runit/runsvdir/default/agetty-tty1 /etc/runit/runsvdir/default/agetty-tty[3-6]
# nothing of the install stays behind: root's cache, the downloaded packages
rm -rf /root/.cache /var/cache/xbps/*
