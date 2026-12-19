---
id: menus
title: Menus for power, keys and time
part: system
order: 90
minutes: 12
needs: [launcher]
---

## idea
Every menu on this PC is drawn by rofi, the same program as the launcher. Each is a square box in the middle of the screen with a short list. The chosen row has green text. `Up` and `Down` move, typing narrows the list, `Enter` does the chosen row, and `Esc` closes the menu without doing anything.

Four menus are worth knowing now:

- **Power**, `Super+Shift+E`: Lock, Sleep, Restart, Power off. The first row is chosen when it opens, so `Enter` right away locks the screen.
- **Keys**, `Super+/`, or Keys in the launcher: every key of the desktop, read from Sway's own settings. Type a word to narrow it. It only shows; `Enter` and `Esc` both close it.
- **Timer**, a click on the clock, or Timer in the launcher: 5, 10, 15, 30 or 60 minutes, or the stopwatch. What is left shows beside the clock, with a circle that slowly empties. When the time is up, a notice tells you. While a timer runs, the menu's first row stops it. Pick stopwatch once to start it and again to stop it; a notice shows the time it ran.
- **Screen sharing**: when a program, such as Firefox in a video call, asks to share your screen, a menu asks which screen. Pick it with `Enter`, or refuse with `Esc`.

```term notice
a small box in the top-right corner that tells you something, then goes away by itself
```

A row you type yourself also works. In the timer, type `7` and press `Enter` for a 7-minute timer. If your number also matches a row (like `3`, which matches `30`), press `Ctrl+Return` instead: it takes exactly what you typed.

## example
Set a short timer:

```keys
Super+D        the launcher
tim  Enter     the timer menu: 5, 10, 15, 30, 60, stopwatch
Down  Enter    10 minutes are set; the menu closes
```
```output
10:00, counting down, beside the clock, and a full green circle that slowly empties; at the end a notice reads "10 min are up"
```

## exercise
Open the power menu and move the chosen row to Power off without pressing `Enter`. Close it with `Esc`. Then open the key list and find which key opens Bluetooth.

```hint
In the key list, type blue.
```

```answer
Super+Shift+E, then Down three times reaches Power off; Esc closes the menu and nothing happens. In the key list, typing blue leaves the line for Super+Shift+B, which opens bluetui.
```

## quiz
```quiz
q: Which row is chosen when the power menu opens?
a: Lock, the first row.
```
```quiz
q: Where do you find the timer?
a: Click the clock, or start Timer from the launcher.
```
```quiz
q: How do you stop the stopwatch?
a: Open Timer again and pick stopwatch; a notice shows how long it ran.
```

## mistakes
- Pressing `Enter` in the power menu just to look: the screen locks. Use `Esc` to leave.
- Typing `3` in the timer and pressing `Enter`: the row 30 matches, so you get 30 minutes. Use `Ctrl+Return` for exactly what you typed.
- Choosing Restart or Power off with unsaved work: programs close without asking. Save first.

## next
Next: why every list on this PC works the same way, and the keys they share.
