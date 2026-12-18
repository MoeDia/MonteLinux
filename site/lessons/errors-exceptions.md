---
id: errors-exceptions
title: A failure has a name
part: programming
order: 350
minutes: 12
needs: [paths-in-code, function-arguments]
---
## idea
When Python cannot go on, it raises an exception.

```term exception
what Python raises when a step cannot go on: a name for the kind of failure, and a message.
```

The name comes first on the traceback's last line. Each name means one kind of failure:

- `NameError`: a name Python does not know.
- `TypeError`: the wrong kind of value, such as `"pages: " + 220`.
- `ValueError`: the right kind, a wrong value, such as `int("two hundred")`.
- `FileNotFoundError`: no file at that path.
- `ZeroDivisionError`: a division by zero.

Your own code can raise one too.

```term raise
stops the function at once with an exception you name: raise ValueError("why").
```

Raise when a value makes no sense, such as a book of zero pages. Carrying on would only spread the bad value further. Pick the name that fits, and write a message that says what was wrong.

An exception is a value, like a number or a text. `raise` throws it up out of the function, to the caller: the line that called it. Then to the caller's caller. If nobody catches it, it reaches the top, and Python prints the traceback and stops.

## example
Open a terminal with `Super+Return` and go to your practice folder:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

A page count written in words, not digits. Put one line in `count.py`:

```python
pages = int("two hundred")
```

Run it and keep only the last line Python prints. Base 10 means ordinary digits, 0 to 9.

```bash
python3 count.py 2>&1 | tail -n 1
```

```output
ValueError: invalid literal for int() with base 10: 'two hundred'
```

An exception is a value with a name and a message:

```bash
python3 -c 'e = ValueError("pages must be 1 or more"); print(type(e).__name__, "|", e)'
```

```output
ValueError | pages must be 1 or more
```

## exercise
First, guess which name ends each of these: `10 / 0`, then `int("12a")`, then `open("nothing.txt")`, then `"pages: " + 220`.

Then, in `~/code/python`, write `pages.py`. Define `set_pages(n)`: if `n` is less than 1, raise a `ValueError` with the message `pages must be 1 or more, not` and the number; otherwise return `n`. Below it, print `set_pages(220)` and then `set_pages(0)`. Run it: 220, then a traceback. Run it again with `2>&1 | tail -n 1` to keep only the `ValueError` line.

Last, two puzzles. If the last line becomes `print(set_pages("300"))`, quotes included, which name ends the run, and why not `ValueError`? And which two lines, after the first `raise`, would refuse more than 5000 pages too?

```hint
For each, ask: a wrong kind of value, or a wrong value of the right kind? In the puzzle, look at what < compares.
```

```answer
10 / 0: ZeroDivisionError. int("12a"): ValueError. open("nothing.txt"): FileNotFoundError. "pages: " + 220: TypeError.

pages.py:

def set_pages(n):
    if n < 1:
        raise ValueError(f"pages must be 1 or more, not {n}")
    return n


print(set_pages(220))
print(set_pages(0))

The last line of the run:
ValueError: pages must be 1 or more, not 0

set_pages("300") ends in TypeError: < cannot compare text with a number.

The two lines, at the same indent as the first if:

    if n > 5000:
        raise ValueError(f"pages must be 5000 or fewer, not {n}")
```

## quiz
```quiz
q: Which exception does `int("abc")` raise?
a: `ValueError`
```

```quiz
q: Which exception does `"pages: " + 220` raise?
a: `TypeError`
```

```quiz
q: Which word stops a function with an exception you name?
a: `raise`
```

## mistakes
- Reading only the message. The name before it says which kind of failure; read it first.
- Raising without a message. Whoever reads it learns nothing; say what was wrong and the value.
- Carrying on with a value that makes no sense. The bad value spreads; raise as soon as you see it.

## next
Next: command-line arguments, the words you type after a script's name, read inside it.
