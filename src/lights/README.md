# lights

Every light in the PC (MSI Mystic Light board, Redragon K617, Gigabyte RX 9060 XT logo) steady
Void green (`#478061`, sent as 12, 64, 10 so LEDs show it green, not blue), and the cooler display (USB 1a2c:4184) showing the CPU temperature,
while the monitor is on. Monitor off or asleep: all of it off, at the same moment. No fades.

It never writes a device's flash: before the service starts, each device shows its own stored effect.

## Commands

| Command | Does |
|---|---|
| `lights on` / `off` | the monitor came on / went off |
| `lights soon` | the monitor goes off in 3 s: the cooler display stops now, the rest stays on |
| `lights sleep` / `wake` | zzz's hooks |
| `lights status` | what the service found: each device `ok`, `missing` or `failed`, and the temperature |
| `lights daemon` | the service itself |
| `check-lights` | hardware test: on, off, PASS/FAIL per device |

Every request waits for the service's answer, sent after the devices took the change.

## How it follows the monitor

The monitor goes off only through one rule: `lock`'s swayidle (`output * power off` 5 s
after locking, `power on` on a key press, and `power on` after unlocking). So the lights are told
in the same commands, not by watching Sway:

```sh
swayidle -w timeout 2 'lights soon' resume 'lights on' \
            timeout 5 'swaymsg "output * power off"; lights off' \
            resume  'swaymsg "output * power on"; lights on' &
...
swaymsg "output * power on" >/dev/null
lights on >/dev/null || true
```

Why not `swaymsg -t subscribe '["output"]'`: per sway-ipc(7) (sway master, read 2026-12-17) the
output event says only `"change": "unspecified"` and is documented for outputs added, removed or
reconfigured; it does not say a power change sends one. A watcher would also be one more process
in the session that can die. Calling `lights` next to the `swaymsg` that turns the monitor
off cannot miss.

**The cooler display has no instant off.** It goes dark 3 s after the last temperature, whatever it
is sent (an off frame, silence, even a USB disconnect: timed on the PC, 19 Dec 2026). So `lights soon`
stops it 3 s before the monitor goes off. A key in those 3 s brings the temperature back before it
ever goes dark.

## Sleep

`/etc/zzz.d/suspend/10-lights` sends `sleep` (all off, waits for the answer);
`/etc/zzz.d/resume/10-lights` sends `wake` (reopens every device, shows the monitor's state).
If a sleep happens without the hooks, the daemon notices the jump in the boot clock and reopens
everything anyway.

## Service and permissions

`/etc/sv/lights/run` runs as root only to create the `_lights` user, load `i2c-dev`,
re-apply udev and make `/run/lights` (mode 2750, group wheel). It then starts the daemon
as `_lights` with `chpst`; the daemon also sets no-new-privileges.
`/etc/udev/rules.d/60-lights.rules` gives `_lights` the four device nodes and nothing
else (the K617's key interface stays root's). Wheel members can talk to the socket.

## Build

```sh
make            # warning-free under -Wall -Wextra -Wpedantic -Wshadow -Wconversion -Werror
make test       # unit tests of the pure parts
sudo make install   # /usr/local/bin/lights, /usr/local/bin/check-lights
```

Needs gcc, make and `kernel-libc-headers`.
