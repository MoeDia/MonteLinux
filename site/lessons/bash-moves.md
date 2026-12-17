---
id: bash-moves
title: Move around the line you type
part: system
order: 260
minutes: 11
needs: [tab-history-ctrl-r]
---

## idea
Before you press `Enter`, the line you typed can still change. bash lets you edit it with a few keys that are faster than holding an arrow.

```term readline
bash's line editor: it handles every key you press while you type a command
```

```term kill
to cut text out of the line and keep it, so you can paste it back
```

Moving:
- `Ctrl+A` jumps to the start of the line, `Ctrl+E` to the end.
- `Alt+B` jumps back one word, `Alt+F` forward one word.

Cutting and pasting:
- `Ctrl+W` kills the word before the cursor.
- `Ctrl+U` kills everything before the cursor.
- `Ctrl+K` kills everything from the cursor to the end.
- `Alt+D` kills the word after the cursor.
- `Ctrl+Y` pastes back the last thing you killed.

Fixing:
- `Ctrl+_` (Ctrl, Shift and the minus key) undoes your last change to the line.
- `Ctrl+L` clears the screen but keeps the line you are typing.

These cuts live inside bash, not on the desktop clipboard: `Ctrl+Y` pastes them, `Ctrl+Shift+V` does not.

Two keys look alike but do very different things. `Ctrl+C` throws the whole line away without running it, or stops a running program. `Ctrl+D` on an empty line ends the shell, and the terminal window closes with it.

The keys come from readline, which other programs use too, so many of them work in other command lines on this PC as well. `man bash`, in the section READLINE, lists them all.

## example
A long line with a mistake at its start.

```keys
Ctrl+A     the cursor jumps to the start of the line
Ctrl+K     everything from the cursor to the end is cut
Ctrl+Y     the cut text comes back
Ctrl+E     the cursor is at the end again
Ctrl+W     the last word is cut
```
```output
before   cp notes.txt Documents/notes-2026.txt
Ctrl+A   |cp notes.txt Documents/notes-2026.txt
Ctrl+K   |
Ctrl+Y   cp notes.txt Documents/notes-2026.txt|
Ctrl+W   cp notes.txt |
```

## exercise
Type `echo hello world` but do not press `Enter`. Using only the keys of this lesson, no arrows and no mouse, change the line to `echo world hello`, then run it. Write down the keys you used, in order.

```hint
Ctrl+W keeps the word it cuts. Where the cursor stands when you press Ctrl+Y is where it comes back.
```

```answer
Ctrl+W      cuts world; the line is echo hello |
Alt+B       the cursor moves to the start of hello
Ctrl+Y      world comes back before hello: echo world|hello
Space       echo world hello
Enter       prints: world hello
(Other orders work too; what matters is that no arrow was used.)
```

## quiz
```quiz
q: Which key jumps to the start of the line?
a: Ctrl+A
```
```quiz
q: Which key pastes the text you just cut?
a: Ctrl+Y
```
```quiz
q: What does Ctrl+D do on an empty line?
a: It ends the shell, and the terminal closes.
```

## mistakes
- Pressing `Ctrl+U` when you meant `Ctrl+W`: the whole start of the line goes, not one word. `Ctrl+Y` brings it back.
- Cutting a second thing before you paste the first: `Ctrl+Y` gives the newest cut. Paste first, then cut again.
- Expecting `Ctrl+Y` to paste what you copied in Firefox: that is the desktop clipboard; paste it with `Ctrl+Shift+V`.

## next
Next you find files, words and names anywhere in your home with fzf, fd and ripgrep.
