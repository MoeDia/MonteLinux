---
id: the-bar
title: The bar and what it tells you
part: system
order: 60
minutes: 10
needs: [workspaces]
---

## idea
The bar is three small dark boxes along the top of the screen, framed like windows, with the wallpaper between them. It is drawn by a program called Waybar. It is not a window: it never takes the focus, and it is always there. Read it from left to right.

```term Waybar
the program that draws the bar and keeps each part of it up to date
```

The left box: your desks, as numbers; the green one is the desk you are on.

The middle box: the time, 12-hour, the seconds in green. Click it for the timer; while one runs, the time left and a circle that slowly empties show beside it. Click again and the menu closes.

The right box:

- A play or pause sign, only while music or a video is playing or paused. `⏸` means it is playing; click it to pause. `▶` means it is paused.
- A red square and a running time, only while the screen is being recorded.
- Your user name, in green.
- The date, as a short weekday and day/month, like `Wed 16/12`. Click it and a month calendar appears, today in green; click again and it goes.
- The keyboard layout you are typing in: `EN` or `ع`. A click switches, like `Alt+Shift`.

```term tooltip
a small box that appears while the mouse rests on something, and goes when it leaves
```

There is no tray of icons. Volume and brightness are not on the bar either: their keys show a small pop-up with the level when you change them. Each thing you need has a part of the bar or a key.

## example
Ask the bar two things with the mouse:

```keys
click the date        a calendar of this month appears; today is green
click it again        the calendar goes
click EN              the layout switches: ع shows instead
click ع               back to EN
```
```output
the bar answers the mouse without opening a window
```

## exercise
Without the mouse: find which desk you are on, which keyboard layout is active, and switch the layout and back.

```hint
Green on the left box marks the desk. The layout key is `Alt+Shift`.
```

```answer
The desk is the green number in the left box. The layout is the last thing in the right box: EN or ع. Alt+Shift switches it, and Alt+Shift again brings it back.
```

## quiz
```quiz
q: Where do you look to see today's date in a calendar?
a: Click the date at the right of the bar.
```
```quiz
q: Where do you see the volume?
a: Not on the bar: change it with its keys and a small pop-up shows the level, like 40%.
```
```quiz
q: A red square with a time appears on the right. What is happening?
a: The screen is being recorded.
```

## mistakes
- Looking for a tray of small icons: there is none. Each program has a part of the bar or a key.
- Resting the mouse on the date and waiting: nothing shows. Click it.
- Thinking the play sign is missing because music is broken: it shows only while something is playing or paused.

## next
Next: the launcher, the quickest way to start any program.
