---
id: lights-and-cooler
title: The lights follow the monitor
part: system
order: 480
minutes: 12
needs: [services-runit, lock-screen]
---

## idea
The lights in this PC are one steady Void green, the colour of `#478061` on a screen: the motherboard's lights, the keyboard, and the logo on the graphics card. The small display on the CPU cooler shows the CPU temperature. You never set any of it. It follows one rule:

- the monitor is on: everything is lit, the cooler shows the temperature;
- the monitor is off, or the PC sleeps: everything is off, at the same moment.

There are no fades and no colour cycles.

One program does this, `lights`. It runs as a system service, `/etc/sv/lights`, started at boot like any other. Its run file does a little setup as root, then starts the program as a user of its own, `_lights`, which may touch only the four lighting devices and nothing else. It can never read your key presses.

```term daemon
a program that waits in the background for requests; here, lights daemon is the service itself
```

Other programs tell it what happened:

- The lock script: 8 seconds after `Super+Escape`, the monitor goes off and the script runs `lights off`. The cooler display needs 3 seconds to go dark, so `lights soon` tells it at 5 seconds, and all of it goes dark together. A key or the mouse brings both back with `lights on`.
- Sleep: from the power menu, `zzz` runs the hooks in `/etc/zzz.d`. One sends `lights sleep` before, another `lights wake` after.

You can ask it yourself. `lights status` prints what it found. `check-lights` is a test for the real hardware: it turns everything on, then off, then on again, and prints PASS or FAIL for each device. It pauses so you can look.

## example
```bash
lights status
```
```output
lights on
motherboard ok
keyboard ok
card ok
display ok
temperature 41
```

The first line is what the lights should show now. Each device line says `ok`, `missing` (not found) or `failed` (found, but it did not take the last change). The last line is the CPU temperature in °C, as sent to the cooler.

## exercise
Lock the screen and watch the lights. Then, back at the desk, run `lights status` and `check-lights`, and read each device's result. If one says FAIL, check that the service is running.

```hint
A system service needs sudo for sv status.
```

```answer
Super+Escape: the screen locks; 8 s later the monitor and every light go off together.
A key brings them back; type your password to unlock.

lights status            # lights on, then one line per device
check-lights             # on, off, on again; PASS or FAIL per device, and the temperature
sudo sv status lights    # run: lights: (pid ...) ...s, if any device failed
```

## quiz
```quiz
q: What turns the lights off when you lock the screen?
a: The lock script: 8 s after locking it turns the monitor off and runs lights off.
```

```quiz
q: What does "missing" mean in lights status?
a: The service did not find that device, for example because it is unplugged.
```

```quiz
q: Which user does the lights program run as, and why?
a: _lights, a user that may touch only the four lighting devices, so it cannot read key presses.
```

## mistakes
- Thinking the lights broke when they went dark with a locked screen: that is the rule at work. Press a key.
- Running `lights on` to light the case while the monitor is off: the next lock or wake sets them again. The monitor's state decides.
- Restarting the service with `sv restart lights` and no `sudo`: it is a system service. Use `sudo sv restart lights`.

## next
Next, follow this PC from the power button to the desktop.
