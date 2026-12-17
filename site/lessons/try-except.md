---
id: try-except
title: Try one step, and catch its failure
part: programming
order: 390
minutes: 12
needs: [errors-exceptions]
---
## idea
Some failures are normal. A file may not be there yet; a line of text may not be a number. For those, you catch the exception instead of letting the program stop.

```term try
runs its block; if an exception rises in it, the rest of the block is skipped
```
```term except
except NAME: the block that runs instead, when an exception of that name rises in the try
```

When an exception rises inside a `try`, Python reads the `except` lines below it, top to bottom. The first whose name fits runs, and the exception is done. If none fits, the exception rises on to the caller, as before, and may end in a traceback. `except ValueError as e:` also gives the exception a name, `e`, so you can print its message.

Always name the exception you expect. A bare `except:`, with no name, catches every exception, typos included. Then a `NameError` from a misspelt name looks like a missing file, and you hunt the wrong bug.

Use `try` where failure is part of normal life, not to hide mistakes. Keep the `try` block small: only the one step that can fail. A wrong value from your own code still deserves its traceback.

## example
Three page counts from a reading log, one written in words. The bad one becomes 0, and the run goes on. Run `mkdir -p ~/code/python && cd ~/code/python`, then save this as `pages.py`:

```python
for text in ["220", "two hundred", "96"]:
    try:
        pages = int(text)
    except ValueError:
        pages = 0
    print(text, "->", pages)
```

Run `python3 pages.py`:

```output
220 -> 220
two hundred -> 0
96 -> 96
```

`int("two hundred")` raises `ValueError`. Python jumps to the `except` block, so `pages` is 0, and the loop goes on.

## exercise
Make a small file to read, then a function that reads its first line and copes when the file is missing:

```bash
mkdir -p ~/code/python && cd ~/code/python
printf 'one\ntwo\nthree\n' > notes.txt
```

Write `safe.py` with a function `load(path)`. Inside a `try`, it opens the file and returns its first line, stripped. If the file is not found, it returns `"missing"`. Below the function, print `load("notes.txt")` and `load("nothing.txt")`. Run `python3 safe.py`: you should see `one`, then `missing`.

Then find the bug without running it: someone changes `open(path)` to `open(pth)` and the `except FileNotFoundError:` to a bare `except:`. Both lines now print `missing`. Why?

```hint
Ask which exception open(pth) raises before it ever looks for a file.
```

```answer
def load(path):
    try:
        with open(path) as f:
            return f.readline().strip()
    except FileNotFoundError:
        return "missing"


print(load("notes.txt"))
print(load("nothing.txt"))

The bug: pth is a name that was never given a value, so NameError rises. The bare except catches it as if the file were missing. With except FileNotFoundError, the NameError goes through with its traceback, which points straight at the typo.
```

## quiz
```quiz
q: Which block runs when an exception of its name rises in the try?
a: except
```
```quiz
q: Do the lines after the failing one in a try block run?
a: No, they are skipped.
```
```quiz
q: What does this print? try: print("a"); n = int("x"); print("b") except ValueError: print("c"), then print("d").
a: a, c, d. The line that would print b is skipped.
```

## mistakes
- A bare `except:`: it hides every mistake, typos included, and the program quietly does the wrong thing. Name the exception: `except FileNotFoundError:`.
- Wrapping a whole program in one `try`: any failure anywhere lands in the same `except`, and you cannot tell what broke. Put only the one step that can fail inside.
- Expecting the lines after the failing one in the `try` block to run: they are skipped. Put what must happen either way after the whole `try`/`except`.

## next
Next: a small project of your own, built one piece at a time.
