# login shell: on tty1, start the desktop; elsewhere, a normal shell
export PATH="$HOME/.local/bin:$PATH"
# shellcheck source=/dev/null
[ -f ~/.bashrc ] && . ~/.bashrc
export XDG_CURRENT_DESKTOP=sway XDG_SESSION_TYPE=wayland
# every GTK app dark, however it is started (directly, or by the session bus)
export GTK_THEME=Adwaita:dark
# and Qt apps (Syncplay) in the colours and font of the GTK ones
export QT_QPA_PLATFORMTHEME=gtk3
# games: keep up to 12 GB of compiled shaders (Mesa's default is 1 GB), so big games recompile less
export MESA_SHADER_CACHE_MAX_SIZE=12G
if [ -z "${WAYLAND_DISPLAY:-}" ] && [ "$(tty)" = /dev/tty1 ]; then
    mkdir -p "${XDG_STATE_HOME:-$HOME/.local/state}"
    # the session bus, PipeWire and mpd run as turnstile user services (~/.config/service)
    exec sway >"${XDG_STATE_HOME:-$HOME/.local/state}/sway.log" 2>&1
fi
