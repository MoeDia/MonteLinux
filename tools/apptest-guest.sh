#!/bin/sh
# Runs inside the test VM as the test user (sent by vm-apptest.sh): start every app, check it opens
# a window; run every command-line tool once. Exits non-zero on any FAIL.
XDG_RUNTIME_DIR="/run/user/$(id -u)"
for s in "$XDG_RUNTIME_DIR"/sway-ipc.*.sock; do SWAYSOCK=$s; done
export XDG_RUNTIME_DIR SWAYSOCK WAYLAND_DISPLAY=wayland-1 PATH="$HOME/.local/bin:$PATH"
export DBUS_SESSION_BUS_ADDRESS="unix:path=$XDG_RUNTIME_DIR/bus"
fails=0
window() {   # name, criteria, command...: start it, wait up to 60 s for its window, close it
    n=$1 c=$2; shift 2
    swaymsg -q exec "$*"
    for _ in $(seq 60); do
        id=$(swaymsg -t get_tree | jq -r "[.. | objects | select($c)][0].id // empty")
        if [ -n "$id" ]; then
            echo "PASS $n"; swaymsg -q "[con_id=$id] kill"; sleep 1; return
        fi
        sleep 1
    done
    echo "FAIL $n (no window)"; fails=$((fails + 1))
}
tool() {     # name, command: must exit 0
    if sh -c "$2" >/dev/null 2>&1; then echo "PASS $1"; else echo "FAIL $1"; fails=$((fails + 1)); fi
}
img=$HOME/.cache/levels/osd-volume-50.png
window foot          ".app_id == \"foot-test\""                foot --app-id foot-test
window firefox       ".app_id == \"firefox\""                  firefox --new-instance
window thunar        ".app_id == \"thunar\""                   thunar
window localsend     ".app_id == \"org.localsend.localsend_app\""             "$HOME/.local/bin/localsend"
window libreoffice   ".app_id == \"libreoffice-writer\" or .app_id == \"soffice\"" libreoffice --writer
window zathura       ".app_id == \"org.pwmt.zathura\""         zathura
window mpv           ".app_id == \"mpv\""                      mpv --idle --force-window
window imv           ".app_id == \"imv\""                      imv "$img"
window satty         ".app_id == \"com.gabm.satty\""           satty --filename "$img"
window syncplay      ".app_id == \"syncplay\" or .window_properties.class == \"Syncplay\"" syncplay
window bluetui       ".app_id == \"popup-bluetooth\""          "$HOME/.local/bin/popup" bluetooth bluetui --ascii
window wiremix       ".app_id == \"wiremix\""                  foot --app-id wiremix wiremix
window rmpc          ".app_id == \"rmpc\""                     foot --app-id rmpc rmpc
window btop          ".app_id == \"btop\""                     foot --app-id btop btop
window nvim          ".app_id == \"nvim\""                     foot --app-id nvim nvim
window herdr         ".app_id == \"herdr\""                    foot --app-id herdr herdr
tool foot-config   "foot --check-config"
tool claude      "claude --version"
tool lazygit     "lazygit --version"
tool git-delta   "delta --version"
tool fzf         "fzf --version"
tool zoxide      "zoxide --version"
tool eza         "eza --version"
tool bat         "bat --version"
tool ripgrep     "rg --version"
tool fd          "fd --version"
tool pfetch      "pfetch"
tool tldr        "tldr --version"
tool python-uv   "python3 --version && uv --version"
tool lua         "lua5.4 -v"
tool c-tools     "gcc --version && make --version && gdb --version && valgrind --version"
tool rust        "rustc --version && cargo --version"
tool postgresql  "psql --version"
tool ddcutil     "ddcutil --version"
tool ocr         "tesseract-ocr --list-langs | grep -qx ara && tesseract-ocr --list-langs | grep -qx eng"
tool calculator  "qalc -t 2+2 | grep -q 4"
tool clipboard   "echo test | wl-copy && wl-paste | grep -qx test"
tool screenshot  "grim /tmp/apptest.png && test -s /tmp/apptest.png"
tool recording   "wf-recorder --help"
tool mpd         "mpc status"
tool steam       "command -v steam"
tool lights      "command -v lights && command -v check-lights"
echo "failed: $fails"
[ "$fails" -eq 0 ]
