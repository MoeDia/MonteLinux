---
id: sound-pipewire
title: Sound with PipeWire and wiremix
part: system
order: 390
minutes: 14
needs: [volume-and-brightness, terminal-first-steps]
---

## idea
Every sound on this PC goes through one program, PipeWire. Firefox, mpv, the music player and games all hand their sound to it, and PipeWire sends it to your speakers or headphones.

```term PipeWire
the program that carries all sound (and screen sharing) between programs and devices
```

```term sink
a place sound can go: speakers, headphones, a monitor's speakers; the default sink gets new sound
```

PipeWire has helpers, all loaded with it. WirePlumber decides what connects to what and remembers your choices. A Pulse bridge lets programs written for the older PulseAudio system play through PipeWire. ALSA links let the oldest programs do the same. These links live in `/etc/pipewire/pipewire.conf.d/` and `/etc/alsa/conf.d/`.

PipeWire runs as your own user service, started at login from `~/.config/service/pipewire`. If it crashes, runit starts it again. If sound ever stops everywhere, restart it:

```bash
SVDIR=~/.config/service sv restart pipewire
```

`wpctl` is the command-line tool. `wpctl status` lists the devices, sinks and sources; a `*` marks the default. `wpctl set-default` with an ID number from that list makes another sink the default. The volume keys, `Super+-`, `Super+=` and `Super+0`, use `wpctl` too.

wiremix is the mixer: press `Super+M`, or start Sound from the launcher. Its tabs are playback, recording, output, input and configuration. `Tab` and `Shift+Tab` (or `L` and `H`) change tab. `j` and `k` move. `h` and `l` change the volume, `m` mutes, `d` makes the chosen device the default. `Enter` opens a list to send a program's sound somewhere else. `?` shows help, `q` quits.

## example
See where sound goes now.

```bash
wpctl status
```
```output
PipeWire 'pipewire-0' [...]
Audio
 ├─ Devices:
 │      45. Navi 44 HDMI/DP Audio Controller   [alsa]
 │      46. Family 17h HD Audio Controller     [alsa]
 ├─ Sinks:
 │  *   51. Family 17h HD Audio Controller Analog Stereo [vol: 0.40]
 │      52. Navi 44 HDMI/DP Audio Controller Digital Stereo (HDMI) [vol: 1.00]
 ├─ Sources:
 ...
```

Your names and numbers will differ. The `*` shows the default sink, and `vol: 0.40` means 40 %.

## exercise
Sound plays from the speakers, but you want it on the monitor's speakers (HDMI). Do it twice: once with `wpctl`, once in wiremix. Then check the result.

```hint
In wpctl, the number to use is the one in front of the sink's name.
```

```answer
With wpctl: run wpctl status, read the number of the HDMI sink (52 in the example), then
  wpctl set-default 52
and run wpctl status again: the * is now in front of it.
In wiremix: press Super+M, then Tab until the output tab, move to the HDMI device with j or k, press d.
New sound now goes to the monitor. Press q to leave wiremix.
```

## quiz
```quiz
q: Which command lists the sound devices and shows the default?
a: wpctl status
```

```quiz
q: In wpctl status, what marks the default sink?
a: A * in front of its number.
```

```quiz
q: Sound has stopped in every program. What do you restart, and how?
a: PipeWire, your user service: SVDIR=~/.config/service sv restart pipewire
```

## mistakes
- Restarting PipeWire with `sudo`: it is your own service, not a system one. Run `sv` without `sudo`, with `SVDIR=~/.config/service`.
- Typing `pactl`: it is not installed here. Use `wpctl` or wiremix.
- Turning a program's volume to zero in wiremix and forgetting: the desktop's volume keys change the sink, not that program. Look at the playback tab when one program stays silent.

## next
Next, Bluetooth headphones and other devices with bluetui.
