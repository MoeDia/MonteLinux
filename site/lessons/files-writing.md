---
id: files-writing
title: Writing something down
part: programming
order: 320
minutes: 12
needs: [files-reading]
---
## idea
`open` takes a second argument, the mode. It says what you will do with the file.

```term mode
open's second argument: "r" to read (the default), "w" to write anew, "a" to add at the end.
```

If the file is there, `"w"` empties it first, at once. So open with `"w"` only a file you mean to replace.

`"a"` never empties anything. Both `"w"` and `"a"` make the file if it is not there. Each write goes after what the file already holds.

```term write
f.write(TEXT) puts exactly TEXT in the file: nothing added, not even a newline.
```

So each line you write ends with your own `\n`. Without it, Kokoro and Snow Country run together as KokoroSnow Country.

The `with` block matters even more here. `write` does not go to the disk each time.

```term buffer
a piece of memory where written text waits, to go to the disk in one big piece.
```

A few big writes are much faster than many small ones. Closing the file empties the buffer, so the end of the `with` block is the moment it is all saved.

A file outlives the program. One program writes it today; another, or the same one, reads it tomorrow.

## example
Open a terminal with `Super+Return` and go to your practice folder:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

In `nvim log.py`, a reading log: one book written, one added, then the file read back.

```python
with open("read.txt", "w") as f:
    f.write("Kokoro\n")

with open("read.txt", "a") as f:
    f.write("Snow Country\n")

with open("read.txt") as f:
    for line in f:
        print(line.strip())
```

```bash
python3 log.py
```

```output
Kokoro
Snow Country
```

`write` answers how many characters it took. Here, Kokoro and its newline:

```bash
python3 -c 'f = open("w.txt", "w"); print(f.write("Kokoro\n")); f.close()'
```

```output
7
```

## exercise
First, guess: you run `log.py` a second time. How many lines does `read.txt` hold now, and why?

Then, in `~/code/python`, write `save.py`. Open `squares.txt` with `"w"` and, for `n` in `range(1, 6)`, write `f"{n} {n * n}\n"`. The `f` before the quotes makes an f-string; the `f` before `.write` is the file. After that block, at the left edge, open `squares.txt` again to read and `print(f.read())`. Run it: five lines, `1 1` up to `5 25`, then one empty line. Then `cat squares.txt` shows the same five, from the file.

Last, two questions. The reading log should keep every book you finish, day after day: which mode should it use, `"w"` or `"a"`? And if you leave the `\n` out of `save.py`, what does `cat squares.txt` show?

```hint
Follow the first open in log.py: what does "w" do to a file that is already there?
```

```answer
Two lines again: "w" empties the file, then "a" adds Snow Country.

save.py:

with open("squares.txt", "w") as f:
    for n in range(1, 6):
        f.write(f"{n} {n * n}\n")

with open("squares.txt") as f:
    print(f.read())

The empty line at the end: read() keeps the last \n, and print adds one more.

The log uses "a", or each run wipes it.

Without \n the file is one line: 1 12 43 94 165 25
```

## quiz
```quiz
q: Which mode adds at the end and empties nothing?
a: `"a"`
```

```quiz
q: What does `"w"` do to a file that is already there?
a: It empties it first.
```

```quiz
q: What must each written line end with, so the lines stay apart?
a: `\n`
```

## mistakes
- Opening a file with `"w"` to add to it. It is emptied first and the old lines are gone; use `"a"`.
- Leaving out `\n`. The lines run together into one; end each write with `\n`.
- Reading the file inside the writing block. Part of the text may still be in the buffer; close the writing block first.

## next
Next, JSON and CSV: two ways to write data down that other programs can read.
