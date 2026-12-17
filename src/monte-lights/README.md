# monte-lights

Every light in the PC (MSI Mystic Light board, Redragon K617, Gigabyte RX 9060 XT logo) steady
Orange `#f37420` at 50 %, and the cooler display (USB 1a2c:4184) showing the CPU temperature,
while the monitor is on. Monitor off or asleep: all of it off, at the same moment. No fades.

Built from FK 1.0's `kawa-rgb`: same device bytes, without the dimming, the per-device red, the
flash writes and the test path override.

## Commands

| Command | Does |
|---|---|
| `monte-lights on` / `off` | the monitor came on / went off |
| `monte-lights sleep` / `wake` | zzz's hooks |
| `monte-lights status` | what the service found: each device `ok`, `missing` or `failed`, and the temperature |
| `monte-lights daemon` | the service itself |
| `monte-check-lights` | hardware test: on, off, PASS/FAIL per device |

Every request waits for the service's answer, sent after the devices took the change.

## How it follows the monitor

The monitor goes off only through one rule: `monte-lock`'s swayidle (`output * power off` 5 s
after locking, `power on` on a key press, and `power on` after unlocking). So the lights are told
in the same commands, not by watching Sway:

```sh
swayidle -w timeout 5 'swaymsg "output * power off"; monte-lights off' \
            resume  'swaymsg "output * power on"; monte-lights on' &
...
swaymsg "output * power on" >/dev/null
monte-lights on >/dev/null || true
```

Why not `swaymsg -t subscribe '["output"]'`: per sway-ipc(7) (sway master, read 2026-12-17) the
output event says only `"change": "unspecified"` and is documented for outputs added, removed or
reconfigured; it does not say a power change sends one. A watcher would also be one more process
in the session that can die. Calling `monte-lights` next to the `swaymsg` that turns the monitor
off cannot miss.

**Not yet wired:** `home/bin/.local/bin/monte-lock` needs the lines above.

## Sleep

`/etc/zzz.d/suspend/10-monte-lights` sends `sleep` (all off, waits for the answer);
`/etc/zzz.d/resume/10-monte-lights` sends `wake` (reopens every device, shows the monitor's state).
If a sleep happens without the hooks, the daemon notices the jump in the boot clock and reopens
everything anyway.

## Service and permissions

`/etc/sv/monte-lights/run` runs as root only to create the `_montelights` user, load `i2c-dev`,
re-apply udev and make `/run/monte-lights` (mode 2750, group wheel). It then starts the daemon
as `_montelights` with `chpst`; the daemon also sets no-new-privileges.
`/etc/udev/rules.d/60-monte-lights.rules` gives `_montelights` the four device nodes and nothing
else (the K617's key interface stays root's). Wheel members can talk to the socket.

## Build

```sh
make            # warning-free under -Wall -Wextra -Wpedantic -Wshadow -Wconversion -Werror
make test       # unit tests of the pure parts
sudo make install   # /usr/local/bin/monte-lights, /usr/local/bin/monte-check-lights
```

Needs gcc, make and `kernel-libc-headers`.
