#!/bin/sh
# The UEFI test PC (x86_64 under QEMU TCG): 1920x1080 virtio display, 60 GB disk.
#   vm-test.sh new ISO   fresh disk and UEFI variables, boot the ISO (serial: $VM/test.sock)
#   vm-test.sh boot      boot the installed disk
#   vm-test.sh rescue ISO   boot the ISO, keeping the installed disk and UEFI variables
# Port 8088 on the Mac reaches port 8088 in the guest (screenshots are fetched from there).
# The screen is drawn with VNC on 127.0.0.1:5901 (vncdo/viewer), so keys can be typed in.
set -eu
VM=${VM:-$HOME/vm/void}
FW=/opt/homebrew/share/qemu
mode=${1:?new ISO | boot | rescue ISO}
[ -f "$VM/test.pid" ] && kill "$(cat "$VM/test.pid")" 2>/dev/null && sleep 2
rm -f "$VM/test.sock"
if [ "$mode" = new ]; then
    rm -f "$VM/test.qcow2" "$VM/test-vars.fd"
    qemu-img create -q -f qcow2 "$VM/test.qcow2" 60G
    : > "$VM/test-vars.fd"; truncate -s 540672 "$VM/test-vars.fd"
fi
if [ "$mode" != boot ]; then
    # bootindex puts the ISO first: with any bootindex set, the firmware offers only marked devices
    set -- -drive file="${2:?ISO path}",media=cdrom,if=none,id=cd -device ide-cd,drive=cd,bootindex=0
else
    set -- -boot c
fi
exec qemu-system-x86_64 -accel tcg,thread=multi -cpu max -smp 4 -m 3584 \
    -drive if=pflash,format=raw,readonly=on,file="$FW/edk2-x86_64-code.fd" \
    -drive if=pflash,format=raw,file="$VM/test-vars.fd" \
    -drive file="$VM/test.qcow2",if=none,id=disk -device virtio-blk-pci,drive=disk,addr=0x4,bootindex=1 \
    -device virtio-vga,xres=1920,yres=1080 -display vnc=127.0.0.1:1 \
    -device qemu-xhci -device usb-tablet \
    -audiodev none,id=snd0 -device intel-hda -device hda-duplex,audiodev=snd0 \
    -nic user,model=virtio-net-pci,hostfwd=tcp:127.0.0.1:8088-:8088 \
    -serial unix:"$VM/test.sock",server,nowait \
    -daemonize -pidfile "$VM/test.pid" "$@"
