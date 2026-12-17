# login shell: on tty1, start the desktop; elsewhere, a normal shell
# shellcheck source=/dev/null
[ -f ~/.bashrc ] && . ~/.bashrc
# a virtual machine has no GPU: draw in software there (test VMs only)
grep -qi qemu /sys/class/dmi/id/sys_vendor 2>/dev/null && export WLR_RENDERER=pixman WLR_NO_HARDWARE_CURSORS=1
export XDG_CURRENT_DESKTOP=sway XDG_SESSION_TYPE=wayland MOZ_ENABLE_WAYLAND=1
if [ -z "${WAYLAND_DISPLAY:-}" ] && [ "$(tty)" = /dev/tty1 ]; then
    exec dbus-run-session sway >"${XDG_STATE_HOME:-$HOME/.local/state}/sway.log" 2>&1
fi
