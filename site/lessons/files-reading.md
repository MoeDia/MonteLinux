---
id: files-reading
title: Reading a file
part: programming
order: 310
minutes: 12
needs: [loops, scope]
---
## idea
Programs mostly deal with files. Before a program can read one, it opens it.

```term open
open("books.txt") gives you the file, ready to read; the name is looked for in the working folder.
```

```term with
with open(NAME) as f: keeps the file open for its block, and closes it when the block ends.
```

Inside the block, `f` stands for the file. A `for` over `f` gives one line at a time. Each line still has its newline at its end.

```term newline
the invisible character that ends a line, written \n in Python.
```

So `print(line)` alone would print each title, then an empty line: `print` adds a newline to the one already there. `strip()` takes the newline off, and any spaces at the ends too.

`f.read()` is the other way in. It returns the whole file as one string, newlines and all.

```term enumerate
enumerate(f, 1) gives pairs: a count from 1, and each line; for number, line in it takes both.
```

The name `books.txt` is a relative path. Python looks for it in the folder you ran the program from, not the folder the program is in.

## example
Open a terminal with `Super+Return` and go to your practice folder. Make a file of three books:

```bash
mkdir -p ~/code/python && cd ~/code/python
printf 'Kokoro\nSnow Country\nThe Hobbit\n' > books.txt
```

In `nvim show.py`, a program that prints them, one a line:

```python
with open("books.txt") as f:
    for line in f:
        print(line.strip())
```

```bash
python3 show.py
```

```output
Kokoro
Snow Country
The Hobbit
```

`repr` shows a string with its hidden characters. Here is what one line really holds:

```bash
python3 -c 'print(repr(open("books.txt").readline()))'
```

```output
'Kokoro\n'
```

## exercise
First, guess: in the example, `print(line.strip())` becomes `print(line)`. What do you see now, line by line?

Then, in `~/code/python`, make a file of three lines with `printf 'one\ntwo\nthree\n' > notes.txt`. Write `read.py`: open `notes.txt` with `with`, loop over `enumerate(f, 1)`, and print the number and the stripped line. Run it with `python3 read.py`. You should see `1 one`, `2 two`, `3 three`.

Last, find the bug. Go to your home with `cd ~`, then run `python3 code/python/read.py`. Read the last line of the traceback. The program is the same, so why does it fail now? Go back with `cd ~/code/python`.

```hint
In the first part, remember what each line still holds at its end. In the last part, ask where Python looks for notes.txt.
```

```answer
With print(line), each title is followed by an empty line: print adds a newline to the one the line already has.

read.py:

with open("notes.txt") as f:
    for number, line in enumerate(f, 1):
        print(number, line.strip())

Run from your home, it ends in FileNotFoundError: Python looks for notes.txt in the folder you ran it from, your home, and it is not there.
```

## quiz
```quiz
q: Which method takes the newline off the end of a line?
a: `strip()`
```

```quiz
q: Which method returns the whole file as one string?
a: `read()`
```

```quiz
q: With `enumerate(f, 1)`, from which number does the count start?
a: 1
```

## mistakes
- Printing a line without `strip()`. An empty line follows each one; strip the line first.
- Running the program from another folder. Python looks for the file there and stops with `FileNotFoundError`; `cd` to the file's folder first.
- Using `f` after its `with` block. The file is closed by then; do the reading inside the block.

## next
Next, writing a file, so what a program works out is still there tomorrow.
