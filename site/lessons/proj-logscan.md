---
id: proj-logscan
title: Project: the log scanner
part: programming
order: 420
minutes: 25
needs: [debugging-method]
---
## idea
Nothing new today. You build one small program from the last few lessons. It uses a pattern, an exception, a small function and a method for finding what went wrong.

The program reads a log of backup lines. It adds up the sizes, counts the lines it cannot read, and prints a short report.

Four ideas work together. A pattern finds the digits and says nothing when there are none, so the function must say it: `raise ValueError(line)` gives the problem a name. `try` and `except` keep one bad line from stopping the whole run, and the loop counts what it caught. When a result looks wrong, you ask the debugging question: what did each piece receive, and what did it give back?

Build it in three pieces and run after each one:

- The log: write `backup.log` with five lines, one of them broken.
- `size(line)`: takes a line and returns its size in megabytes, or raises `ValueError` when the line has none.
- The loop: add the sizes, count the bad lines, print both.

## example
A pattern pulls the digits, and a `try` catches the line that has none. Run `mkdir -p ~/code/python && cd ~/code/python`, then save this as `digits.py`:

```python
import re

for text in ["took 120 ms", "took ? ms"]:
    found = re.findall(r"\d+", text)
    try:
        print(int(found[0]))
    except IndexError:
        print("no number")
```

Run `python3 digits.py`:

```output
120
no number
```

`found` is an empty list for the second line, so `found[0]` raises `IndexError`.

## exercise
In `~/code/python`, make the log:

```bash
mkdir -p ~/code/python && cd ~/code/python
printf 'ok 120 MB\nok 80 MB\nfailed\nok 50 MB\nok 250 MB\n' > backup.log
```

Then build `scan.py` in pieces.

Piece 1: import `re` and write `size(line)`. It finds the digits with `re.findall(r"\d+", line)`, raises `ValueError(line)` when there are none, and otherwise returns the first one as an `int`. Test it with `print(size("ok 120 MB"))`: 120.

Piece 2: replace that print with a loop over the lines of `backup.log`. Keep a `total` and a `bad` count, both starting at 0. Inside the loop, `try` to add `size(line)` to the total; on `ValueError`, add one to `bad`.

Piece 3: print `total 500 MB` and `bad 1` from your two names.

Then predict: change the broken line to `failed 7 times`. What does the report say now?

```hint
The try and the except sit at the same indent, both inside the for. The raise stays in size; the count stays in the loop.
```

```answer
import re


def size(line):
    found = re.findall(r"\d+", line)
    if not found:
        raise ValueError(line)
    return int(found[0])


total = 0
bad = 0
for line in open("backup.log"):
    try:
        total += size(line)
    except ValueError:
        bad += 1

print("total", total, "MB")
print("bad", bad)

It prints:
total 500 MB
bad 1

With "failed 7 times", it prints total 507 MB and bad 0. The 7 looks like a size: a pattern only knows digits, not meaning. The fault is in the pattern, not in the loop.
```

## quiz
```quiz
q: What does raise ValueError(line) do in size?
a: It stops the function and reports the problem to its caller.
```
```quiz
q: Where does the count of bad lines grow?
a: In the except block.
```
```quiz
q: What does re.findall return when nothing matches?
a: An empty list.
```

## mistakes
- Putting the `try` around the whole `for`: the first bad line ends the loop, and the later lines are never read. Put the `try` inside the loop, around the one step.
- Catching every error with a bare `except:`: a typo in your own code is hidden and counted as a bad line. Name `ValueError`.
- Printing a line straight from the file: each line ends in a newline, so `print` shows an empty line after it. Use `line.strip()` when you print it.

## next
Next: regular expressions, patterns that find text when plain words are not enough.
