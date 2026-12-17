#!/bin/sh
# Start the emulated Void build host (x86_64 under QEMU TCG on the Mac).
# Its serial console is the unix socket $VM/build.sock; drive it with tools/vmctl.py.
set -eu
VM=${VM:-$HOME/vm/monte}
[ -f "$VM/build.pid" ] && kill "$(cat "$VM/build.pid")" 2>/dev/null && sleep 2
rm -f "$VM/build.sock"
exec qemu-system-x86_64 -accel tcg,thread=multi -cpu max -smp 4 -m 4096 \
    -drive file="$VM/build.qcow2",if=virtio \
    -nic user,model=virtio-net-pci \
    -display none -serial unix:"$VM/build.sock",server,nowait \
    -daemonize -pidfile "$VM/build.pid"
