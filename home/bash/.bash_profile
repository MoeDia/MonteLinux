# login shell: on tty1, start the desktop; elsewhere, a normal shell
# shellcheck source=/dev/null
[ -f ~/.bashrc ] && . ~/.bashrc
if [ -z "${WAYLAND_DISPLAY:-}" ] && [ "$(tty)" = /dev/tty1 ]; then
    exec dbus-run-session sway >"${XDG_STATE_HOME:-$HOME/.local/state}/sway.log" 2>&1
fi
