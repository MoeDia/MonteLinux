---
id: debugging-review
title: All the bug habits, together
part: programming
order: 230
minutes: 15
needs: [debugging-tools]
---
## idea
This lesson puts the debugging habits together, in order. Each one is a step you already know.

- Say what you expected, and work it out by hand first.
- Run it and read what comes back. An error? Read the last line of the traceback first: it names the error.
- Cut in the middle with a print, or stop there with `breakpoint()`. Right in the middle means the bug is below; wrong means it is above.
- Look closely at what is left, often a single line.
- Fix one thing, then run again.

Bugs come in two kinds. Some stop the program with an error that names its line, such as a `TypeError`. Others give no error at all and simply answer wrong; only your expected value catches them. That is why saying what you expect comes first: without it, a wrong answer with no error looks fine.

## example
In `~/code/python`, your typing speeds from three lessons, in words a minute. You expect the average: 60 + 72 + 63 is 195, and 195 / 3 is 65.0. Save this as `speed.py` and run it:

```python
line = "60 72 63"
speeds = line.split()
total = 0
for s in speeds:
    total = total + int(s)
print(total / len(line))
```

```output
24.375
```

No error, but wrong. Cut in the middle: `print(f"{total=}")` after the loop shows `total=195`. Right, so the bug is below, in the last line. `print(f"{len(line)=}")` shows `len(line)=8`. `len(line)` counts the characters of the text, digits and spaces. The number of speeds is `len(speeds)`, 3. One word was wrong, and the program never said so. With `len(speeds)`, it prints 65.0.

## exercise
First, guess what `len("60 72 63")` and `len("60 72 63".split())` give, then check:

```bash
python3 -c 'print(len("60 72 63"), len("60 72 63".split()))'
```

Then your practice minutes this week, added up. Save this as `practice.py`, say what you expect, and run it:

```python
line = "30 45 20"
total = 0
for m in line.split():
    total = total + m
print(f"{total} minutes")
```

Read the last line of what comes back, then the line above it. Fix the one thing and run it again.

Last, find a bug in your head. Someone starts with `total = ""` instead of `total = 0`, and does not change the loop. Will Python stop with an error? What does the program print?

```hint
The error is a `TypeError`. It names two kinds, `int` and `str`: `total` is a number, `m` is text. `int()` turns text into a number.
```

```answer
The first check prints 8 3.

practice.py, fixed (line 4):

line = "30 45 20"
total = 0
for m in line.split():
    total = total + int(m)
print(f"{total} minutes")

It prints "95 minutes". int(m) turns each piece of text into a number before it is added.

The last one: no error, since text plus text is allowed. It glues the pieces together and prints "304520 minutes".
```

## quiz
```quiz
q: What does `len("hi you")` give?
a: 6: five letters and the space.
```

```quiz
q: What does `int("45") + 1` give?
a: 46
```

```quiz
q: Which kind of error does `30 + "45"` raise?
a: `TypeError`
```

## mistakes
- Running before saying what you expect. A wrong answer with no error then looks fine. Work the answer out by hand first.
- Fixing three things at once. When it works, you do not know which fix did it. Fix one, run, then the next.
- Reading a traceback from the top. The last line names the error; the line above it shows where.

## next
Next, why a project's history is worth keeping, with git.
