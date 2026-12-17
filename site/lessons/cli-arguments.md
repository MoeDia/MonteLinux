---
id: cli-arguments
title: A script's keys: command-line arguments
part: programming
order: 160
minutes: 13
needs: [paths-in-code, function-arguments]
---
## idea
Commands like `mkdir trips` or `rg -c word` take words after their name. Your scripts can too.

```term command-line argument
a word typed after the program's name when you run it.
```

```term flag
a command-line argument that starts with - or --, such as --times 2 or -h; it is optional.
```

When the shell starts a program, it hands over the words as a list. Python keeps that list in `sys.argv`, the script's own name first.

The `argparse` module reads that list for you. `add_argument("name")` makes a required word. `add_argument("--times", type=int, default=1)` makes a flag that holds a number and is 1 when left out. `parse_args()` matches each word to an `add_argument` and turns the text into the type you asked for. Give it nothing, and it reads what you typed. It also writes a `--help` page for free.

## example
Open a terminal with `Super+Return` and go to your practice folder:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

First, the raw list the shell hands over:

```bash
python3 -c 'import sys; print(sys.argv)' Ren --times 2
```

```output
['-c', 'Ren', '--times', '2']
```

Now `argparse`. Here the words are handed to it in the code, so you can see what it does with them. Put this in `nvim try_args.py`:

```python
import argparse

p = argparse.ArgumentParser()
p.add_argument("name")
p.add_argument("--times", type=int, default=1)
args = p.parse_args(["Aiko", "--times", "2"])
for i in range(args.times):
    print("hello", args.name)
```

```bash
python3 try_args.py
```

```output
hello Aiko
hello Aiko
```

## exercise
First, guess: in the example, what would `args.times` hold if the words were just `["Aiko"]`?

Then, in `~/code/python`, write `greet.py`: the same program, but with `p.parse_args()` and nothing in its brackets, so it reads what you type. Run `python3 greet.py Ren --times 2`: you should see `hello Ren` twice.

Last, run `python3 greet.py` with no name, then `python3 greet.py -h`. What does each print? Which of it did you not write yourself? Then say in your own words how a flag differs from the name.

```hint
A flag left out takes its default.
```

```answer
args.times is 1, the default.

greet.py:

import argparse

p = argparse.ArgumentParser()
p.add_argument("name")
p.add_argument("--times", type=int, default=1)
args = p.parse_args()
for i in range(args.times):
    print("hello", args.name)

Without a name it stops with a usage line and:
greet.py: error: the following arguments are required: name

-h prints a usage line and a list of the arguments. argparse wrote both.

The name is required and goes by place. A flag starts with - or --, is optional, and has a default.
```

## quiz
```quiz
q: What does the flag `--times` start with?
a: Two dashes, `--`.
```

```quiz
q: Which call reads the words typed after the script's name?
a: `parse_args()`
```

```quiz
q: Which flag prints the help page?
a: `-h`, or `--help`.
```

## mistakes
- Forgetting `type=int`. `args.times` is then text, and `range()` refuses it.
- Leaving a list in `parse_args(["Ren"])` in the real script. It ignores what you typed; leave the brackets empty.
- Typing a long flag with one dash. `--times` needs two.

## next
Next, regex: a pattern that finds text when plain words are not enough.
