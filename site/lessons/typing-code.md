---
id: typing-code
title: Typing code
part: typing
order: 40
minutes: 15
needs: [typing-daily]
---

## idea

Code is typed differently from prose. It is full of symbols, every character matters, and one wrong quote or bracket can break the whole line. Speed matters less than in prose; being exact matters more.

Three habits help.

**Shift with the other hand.** For a capital or a symbol on the right half of the keyboard, hold the left Shift with your left little finger; for the left half, use the right Shift. `(` and `)` sit on `9` and `0`, so they need the left Shift. `!` and `@` sit on `1` and `2`, so they need the right Shift.

**Type pairs whole.** When you open a bracket or a quote, you will need to close it. Many programmers type the pair first, `()` or `""`, then step back inside. Either way, check that every opening has its closing before you press Enter.

**Let the shell type for you.** In the terminal, bash completes names when you press Tab, and recalls earlier commands so you do not retype them. Fewer keys typed means fewer mistakes.

These are bash's standard editing keys:

```keys
Tab       complete a command, file or folder name
Up        show the previous command
Ctrl+R    search earlier commands as you type
Ctrl+A    jump to the start of the line
Ctrl+E    jump to the end of the line
Ctrl+W    delete the word before the cursor
Ctrl+U    delete from the cursor to the start of the line
```

In Python, indentation is part of the code. Indent with four spaces per level, and never mix tabs and spaces in one file.

The last three typing stages, "Bash commands", "Python" and "Code, mixed", train exactly this.

## example

Open a terminal and type the start of a path, then press Tab:

```bash
cd /usr/sha
```

Bash completes it, because only one folder in `/usr` starts with `sha`:

```output
cd /usr/share/
```

Press Enter, then press Up: the same command comes back, ready to edit.

## exercise

Before typing this Python line, count its brackets and quotes. How many pairs of each are there? Then type it into a file in your editor without looking down.

```python
print(f"{name!r} has {len(items)} items")
```

```answer
Brackets: two pairs of round brackets, print( ... ) and len( ... ); and two pairs of curly brackets, {name!r} and {len(items)}.
Quotes: one pair of double quotes, around the f-string.
A useful check before pressing Enter: count openings and closings of each kind; they must match.
```

## quiz

```quiz
q: Which hand holds Shift when you type "(" ?
a: The left hand, because ( is on the 9 key, on the right half of the keyboard.
```

```quiz
q: Which key completes a file name in bash?
a: Tab.
```

```quiz
q: How many spaces make one indent level in Python?
a: Four, by the standard style. Never mix tabs and spaces in one file.
```

## mistakes

- **Retyping long commands.** Every retype is a chance for a typo. Press Up or Ctrl+R to bring the command back and edit it.
- **Looking down for symbols.** The eyes leave the screen and the line breaks. Practise the "Symbols" stage until you can find them by feel.
- **Holding Shift with the same hand that presses the key.** The hand twists and slows down. Use the Shift on the other side.

## next

Next, practise the "Bash commands" stage until it is as easy as the sentences were.
