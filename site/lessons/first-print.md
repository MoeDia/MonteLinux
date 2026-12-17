---
id: first-print
title: The first thing the machine says for you
part: programming
order: 10
minutes: 14
needs: [terminal-first-steps, nvim-never-stuck]
---
## idea
A program is a text file of orders. Python reads it from the top line down and does each order in turn.

```term program
a set of orders the computer follows, kept in a file.
```

The smallest useful order is `print`. It writes a line on the screen. The words go between double quotes, so Python can tell your words from its own.

```term print
the Python order that writes what is between its brackets on the screen, then a new line.
```

```term string
text between quotes, kept by Python exactly as you wrote it.
```

A Python file ends in `.py`, and `python3` runs it. Nothing happens while you write. It all happens when you run the file.

```term python3
the program that reads a .py file and does its orders. On Void the command is python3; there is no plain python.
```

Before it does anything, `python3` reads your whole file and turns each line into small steps called bytecode. Then it does the steps one by one. The steps for `print` send your text to the terminal, followed by a new line, and the terminal draws the letters.

## example
Open a terminal with `Super+Return`. Make a practice folder for Python and step into it. The `~` is your home folder.

```bash
mkdir -p ~/code/python && cd ~/code/python
```

Type `nvim hello.py` and press Enter. Press `i`, so your keys type text, and write two lines:

```python
print("Konnichiwa")
print("I am learning Python")
```

Press Esc, type `:wq` and press Enter: the file is saved and nvim closes. Now run it:

```bash
python3 hello.py
```

```output
Konnichiwa
I am learning Python
```

Two orders, two lines, in the order they were written.

To see the small steps Python made, run `python3 -m dis hello.py`. `LOAD_CONST` holds your words; `CALL` is `print` doing its work.

## exercise
In `~/code/python`, make a file `two.py` the same way. Give it two `print` lines: `Ohayou` on the first, `Konnichiwa` on the second.

Before you run it, write down which word you expect on top. Then run `python3 two.py` and compare.

Last, take the quotes away from `Ohayou` and run it again. Read the last line of what Python prints.

```hint
Start with print, then an opening bracket, a quote, the word, a quote, a closing bracket.
```

```answer
two.py:

print("Ohayou")
print("Konnichiwa")

python3 two.py prints:

Ohayou
Konnichiwa

The top line runs first, so Ohayou comes first.

Without quotes, Python stops with NameError: name 'Ohayou' is not defined. With no quotes, it takes Ohayou for a name, not for text.
```

## quiz
```quiz
q: What does `print("Hi")` write?
a: Hi
```

```quiz
q: Which program runs `hello.py` on this PC?
a: `python3`
```

```quiz
q: A file has two print lines. Which one comes out first?
a: The top one. Python reads from the top line down.
```

## mistakes
- No quotes: `print(Konnichiwa)` stops with a NameError, because Python looks for a name. Put text between quotes.
- A capital P: `Print` is not `print`, and Python stops. Python cares about capitals.
- Running the wrong file: `python3 hello.py` runs `hello.py`, not `two.py`. Type the name of the file you mean.
- Typing `python hello.py`: on Void the command is `python3`.

## next
Next, a variable: a name that holds a value.
