---
id: volume-and-brightness
title: Volume and brightness
part: system
order: 160
minutes: 12
needs: [the-bar]
---

## idea
Volume and monitor brightness each have two keys, plus one for mute:

```keys
Super+=          volume up 5 %
Super+-          volume down 5 %
Super+0          mute, or unmute
Super+Shift+=    brightness up 5 %
Super+Shift+-    brightness down 5 %
```

Each press shows a small pop-up for one second, low in the middle of the screen: an icon, a line that fills with the level, and the level itself, like `40%`. The bar does not show them: the pop-up appears when they change.

```term level pop-up
the box that shows the new level for a second after a volume or brightness key
```

All five keys run one script, `~/.local/bin/level`. For volume it asks PipeWire, the sound system, through its command `wpctl`. Volume stops at 100 %. For brightness it talks to the monitor itself over its cable, using a standard called DDC/CI and the program ddcutil. So the monitor's own backlight changes, the same as its buttons would do.

```term DDC/CI
a way for the PC to set a monitor's own settings, like brightness, over the video cable
```

The pop-up is drawn by eww. It shows pictures drawn in advance, one per level in steps of 5, kept in `~/.cache/levels`. That is why the numbers always land on a multiple of 5.

ddcutil needs to reach the monitor's control line. A rule in `/etc/udev/rules.d/60-i2c-display.rules` lets the `video` group use it, and your user is in that group. A monitor is slow to answer, so the script remembers the last brightness and a key press never waits for it.

## example
Read the volume and the brightness from a terminal, the way the script does.

```bash
wpctl get-volume @DEFAULT_AUDIO_SINK@
ddcutil --brief getvcp 10
```
```output
Volume: 0.40
VCP 10 C 50 100
```

The volume is 40 %. Code `10` is brightness: it is at 50, out of 100. Now set the brightness to 30 directly:

```bash
ddcutil setvcp 10 30
```
```output
the monitor dims after a moment
```

## exercise
Mute the sound with the key and read the volume line again in the terminal: what is added? Then set brightness back to 50 with `ddcutil`. Notice that the next key press starts from the old number, and make the script read the monitor again.

```hint
The script keeps the last brightness in a small file under `$XDG_RUNTIME_DIR/level`. Removing it makes the script ask the monitor again on the next key.
```

```answer
Super+0, then:
wpctl get-volume @DEFAULT_AUDIO_SINK@
Volume: 0.40 [MUTED]
Super+0 again unmutes.
ddcutil setvcp 10 50
The script still has the number from before: it remembered it.
rm "$XDG_RUNTIME_DIR/level/brightness"
Press Super+Shift+= once: the script reads 50 from the monitor, adds 5, and the pop-up shows 55%.
```

## quiz
```quiz
q: Which key turns the brightness up?
a: Super+Shift+=
```

```quiz
q: What does ddcutil change: a picture filter, or the monitor's own brightness?
a: The monitor's own brightness, over DDC/CI, like its buttons.
```

```quiz
q: Which group lets your user talk to the monitor with ddcutil?
a: video
```

```quiz
q: Why does the volume number always end in 0 or 5?
a: The levels move in steps of 5, and the pop-up pictures are drawn for each step of 5.
```

## mistakes
- Pressing the brightness keys and seeing nothing at once: the monitor takes a moment to answer. Wait before pressing again.
- Changing brightness with the monitor's own buttons, then trusting the pop-up: the next key starts from the remembered value. Remove `$XDG_RUNTIME_DIR/level/brightness`, as in the exercise, or log in again.
- Turning a song up past 100 % and hearing nothing louder: 100 % is the top on purpose. Turn up the speakers instead.
- Running `ddcutil` and getting a "no monitor" answer: try `ddcutil detect`. If it lists none, check DDC/CI is on in the monitor's own menu.

## next
Next, the look of the desktop: its dark colours, icons, fonts, and how to pick a wallpaper.
