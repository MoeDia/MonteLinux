---
id: the-bar
title: The bar and what it tells you
part: system
order: 60
minutes: 10
needs: [workspaces]
---

## idea
The bar is the black line along the top of the screen, with a thin grey rule under it. It is drawn by a program called Waybar. It is not a window: it never takes the focus, and it is always there. Read it from left to right.

```term Waybar
the program that draws the bar and keeps each part of it up to date
```

On the left: your desks, as numbers.

In the middle: the time, 12-hour, with the seconds in grey.

On the right:

- A play or pause sign, only while music or a video is playing or paused. `⏸` means it is playing; click it to pause. `▶` means it is paused.
- A red square and a running time, only while the screen is being recorded.
- The volume: a speaker, a number from 0 to 100, and a short line that fills with it. A faint number means the sound is muted. Click the number to mute or unmute; turn the mouse wheel over it to change the volume by 5.
- The monitor's brightness: a sun, a number and a line.
- The date, as a short weekday and day/month, like `Wed 16/12`. Rest the mouse on it and a month calendar appears, today in green.
- The keyboard layout, `EN ع`. The bright one is active. A click switches, like `Alt+Shift`.

```term tooltip
a small box that appears while the mouse rests on something, and goes when it leaves
```

There is no tray of icons. Each thing you need has a part of the bar or a key.

## example
Ask the bar two things with the mouse:

```keys
rest on the date      a calendar of this month appears; today is green
move away             the calendar goes
click the volume      the number turns faint: muted
click it again        the number is bright: sound is back
```
```output
the bar answers the mouse without opening a window
```

## exercise
Turn the mouse wheel over the volume number, up three clicks and down three clicks. Watch the number. By how much does one click change it? Then find, without the mouse, which keyboard layout is active.

```hint
Read the number before and after one click.
```

```answer
Each click changes the volume by 5: up three clicks adds 15, down three takes it back. The active layout is the bright one of EN and ع at the right end of the bar.
```

## quiz
```quiz
q: Where do you look to see today's date in a calendar?
a: Rest the mouse on the date at the right of the bar.
```
```quiz
q: The volume number is faint. What does that mean?
a: The sound is muted.
```
```quiz
q: A red square with a time appears on the right. What is happening?
a: The screen is being recorded.
```

## mistakes
- Looking for a tray of small icons: there is none. Each program has a part of the bar or a key.
- Clicking the date and waiting for a menu: nothing opens. The calendar shows when the mouse rests on it.
- Thinking the play sign is missing because music is broken: it shows only while something is playing or paused.

## next
Next: the launcher, the quickest way to start any program.
