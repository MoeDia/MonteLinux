#!/bin/sh
# Capture the screens tools/audit-shots.py measures from the test VM, then run the audit.
#   VM=~/vm/... tools/vm-shots.sh OUT_DIR
# Needs vncdotool and Pillow in $VM/venv.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
VM=${VM:-$HOME/vm/void}
out=${1:?output folder}
mkdir -p "$out"
vnc() { "$VM/venv/bin/vncdo" -s 127.0.0.1::5901 "$@"; }
guest() {
    python3 -I "$here/vmctl.py" "$VM/test.sock" run "
export XDG_RUNTIME_DIR=/run/user/\$(id -u) WAYLAND_DISPLAY=wayland-1 PATH=\$HOME/.local/bin:\$PATH
for s in \$XDG_RUNTIME_DIR/sway-ipc.*.sock; do export SWAYSOCK=\$s; done
export DBUS_SESSION_BUS_ADDRESS=unix:path=\$XDG_RUNTIME_DIR/bus
$1" --timeout 120 >/dev/null
}
guest 'swaymsg -q "[app_id=.*] kill"; pkill -x gtklock; sleep 1'
vnc mousemove 1919 540 pause 1 capture "$out/desktop.png"
vnc key super-d pause 3 capture "$out/launcher.png" pause 0.6 capture "$out/launcher-blink.png" key esc pause 1
vnc key super-shift-e pause 3 capture "$out/power.png" key esc pause 1
# shellcheck disable=SC2016  # $HOME expands inside the VM
guest '(sleep 1; eww open level --arg "picture=$HOME/.cache/levels/osd-volume-50.png" --duration 5s >/dev/null 2>&1 &)'
vnc pause 3 capture "$out/level.png"
guest '(lock >/dev/null 2>&1 &); sleep 4'
vnc key t key e key s pause 1 capture "$out/lock.png"
guest 'pkill -x gtklock'
"$VM/venv/bin/python" -I "$here/audit-shots.py" "$out"
