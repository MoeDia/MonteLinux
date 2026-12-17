---
id: paths-in-code
title: Paths, now inside a program
part: programming
order: 340
minutes: 12
needs: [files-writing]
---
## idea
In the shell a path is text. In Python it can be text too, but `pathlib` gives you something better.

```term Path
pathlib's value for a path: it joins with /, knows its parts, and reads and writes its file
```

`Path("books") / "read.txt"` joins the two with the right slash. Here `/` is not division: after a Path, it means "inside".

A Path knows its parts. `name` is the last part, `read.txt`.

```term suffix
the end of a file's name from its last dot: .txt in read.txt
```

`stem` is the name without its suffix. `parent` is everything before the last part.

A Path never touches the disk until you ask. These ask: `exists()`, `mkdir()`, `write_text(TEXT)` and `read_text()`. Joining only makes a new Path value in memory. `exists()` asks the kernel about that path, and turns its answer into `True` or `False`.

A relative Path starts from the working folder, like any relative path. `Path.home()` is your home folder, from anywhere. So `Path.home() / "code folder" / "py"` names the same folder wherever the program runs.

## example
A path to a book list, built and asked questions. Nothing on the disk is touched.

```python
from pathlib import Path

p = Path("books") / "read.txt"
print(p)
print(p.name)
print(p.stem)
print(p.suffix)
print(p.parent)
```
```output
books/read.txt
read.txt
read
.txt
books
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim paths.py`, press Enter, then `i`. Write a program that:

1. makes `p`, the path `list.txt` inside a folder `data`;
2. prints its name, its suffix and its parent;
3. makes the folder `data`, quietly if it is already there;
4. writes `hi` into the file, then prints whether it exists and what it holds.

Press Esc, type `:wq`, press Enter, and run `python3 paths.py` twice.

Then predict: you type `cd /` and run `python3 ~/code/python/paths.py`. Where does it try to make `data`, and what happens?

```hint
p.parent.mkdir(exist_ok=True) makes the folder and stays quiet if it is there.
```
```answer
paths.py:

from pathlib import Path

p = Path("data") / "list.txt"
print(p.name)
print(p.suffix)
print(p.parent)
p.parent.mkdir(exist_ok=True)
p.write_text("hi")
print(p.exists())
print(p.read_text())

It prints list.txt, .txt, data, True, hi, and the second run prints the same.

From /, it prints the first three lines, then tries to make /data and stops with PermissionError: only root may write there. Path.home() / "code folder" / "py" / "data" / "list.txt" works from anywhere.
```

## quiz
```quiz
q: What does print(Path("a") / "b.txt") write?
a: a/b.txt
```
```quiz
q: Which part of a Path is .txt in read.txt?
a: The suffix.
```
```quiz
q: Which Path is your home folder, from anywhere?
a: Path.home()
```
```quiz
q: What do the parts of Path("notes") / "japan" / "kanji.md" give for .suffix and .parent?
a: .md and notes/japan
```

## mistakes
- Joining with `+`: `"data" + "list.txt"` gives `datalist.txt`, with no slash, and plain text has no `.name`. Use `Path(...) / ...`.
- Thinking `Path("x")` makes `x`: nothing is on the disk until `write_text` or `mkdir`. Call one of them.
- `mkdir` without `exist_ok=True`: the second run stops with FileExistsError. Add `exist_ok=True`.
- A relative path in a program run from elsewhere: it starts where you are, not where the program is. Build it from `Path.home()`.

## next
Next: command-line arguments, the words you type after a program's name, read inside it.
