---
id: launcher
title: One key to any program
part: system
order: 70
minutes: 10
needs: [six-keys]
---

## idea
The launcher is the quickest way to start anything. Press `Super+D`. A box opens in the middle of the screen. Its empty field reads "what now?", and below it a short list of programs.

```term rofi
the program that draws the launcher and every other menu on this PC
```

Type part of a name. The list shrinks to what matches. `Enter` starts the row that is chosen; its text is green. `Down` and `Up` choose another row. `Esc` closes the launcher without starting anything.

```term match
a list entry whose name holds the letters you typed
```

The launcher remembers what you start. Programs you use often move up the list, so after a few days two or three letters are enough.

Besides the installed programs, a few small tools of this PC live in the launcher too:

- **Learn**: this course.
- **Wallpapers**: pick the picture behind your windows.
- **Timer**: a timer or a stopwatch.
- **Keys**: every key, the same list as `Super+/`.
- **Read text**: copy the text in a part of the screen.

Each program in the list comes with its own icon. The launcher does not run commands or answer sums; those have their own places: the terminal and the calculator.

## example
Start Firefox in four key presses:

```keys
Super+D        the launcher opens: "what now?"
fir            the list narrows to Firefox
Enter          Firefox opens
```
```output
a Firefox window on the current desk
```

## exercise
Open the launcher and type `t`. Count the rows. Then add letters one by one until only Timer is left. How many letters did you need? Press `Esc` instead of `Enter`.

```hint
Every name that holds the letters stays in the list, not only names that start with them.
```

```answer
After t many rows stay, because many names hold a t. tim is usually enough to leave Timer alone or on top. Esc closes the launcher and starts nothing.
```

## quiz
```quiz
q: Which chord opens the launcher?
a: Super+D
```
```quiz
q: How do you close the launcher without starting anything?
a: Press Esc.
```
```quiz
q: Which launcher entry opens this course?
a: Learn
```

## mistakes
- Typing the whole name: two or three letters usually do. Look at the chosen row, then press `Enter`.
- Typing a sum like `12*7` into the launcher: nothing matches. Use the calculator, `Super+C`.
- Pressing `Enter` with no match: nothing starts. Delete a letter or two with `Backspace` and check the spelling.

## next
Next: the calculator, one key away.
