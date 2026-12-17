---
id: debugging-bisect
title: Cut the problem in halves
part: programming
order: 450
minutes: 15
needs: [debugging-prints]
---
## idea
A program of many steps answers wrong, and any step could be to blame. Do not read them one by one from the top: check the middle.

```term halving
checking the value in the middle of what is left: wrong there, the bug is above; right there, it is below.
```

Every cut throws away half of what is left. Ten cuts find one line among a thousand, because 2 doubled ten times is 1024.

Halving needs one thing from you: you must know what the value should be at the point you check. A print in the middle cannot tell right from wrong unless you can.

It works on anything you can cut in two: the lines of a program, the commands of a shell pipe, or the days in a project's history. A pipe is halved by running only its first commands and reading what comes out. Git, which you meet soon, halves its history with `git bisect`.

Sometimes each step does its own job well and the bug is their order. Halving finds the first place the value goes wrong; then read that step and the one before it together.

## example
In `~/code/python`, a file name for your notes on a book, made in four steps. You expect `The-Hobbit.md`. Save this as `slug.py` and run `python3 slug.py`:

```python
name = "  the hobbit  "
name = name.replace(" ", "-")
name = name.strip()
name = name.title()
name = name + ".md"
print(name)
```

```output
--The-Hobbit--.md
```

`.replace(" ", "-")` turns every space into a dash. `.strip()` takes spaces off both ends. `.title()` starts each word with a capital.

Cut in the middle: after line 3, `name` should be `the hobbit` or `the-hobbit`, with no dashes at the ends. A `print(f"{name=}")` there shows `name='--the-hobbit--'`. Already wrong, so the bug is in lines 1 to 3. Cut again: after line 2 the ends are already dashes. Line 1 is the plain title, so line 2 is where it goes wrong. The spaces at the ends became dashes before `.strip()` could take them away. Swap lines 2 and 3.

A pipe halves the same way. Run only its first half:

```bash
printf '  the hobbit  \n' | tr ' ' '-'
```

```output
--the-hobbit--
```

## exercise
First, guess what `"  a b  ".strip()` and `"a b".replace(" ", "-")` give, then check:

```bash
python3 -c 'print("  a b  ".strip(), "a b".replace(" ", "-"))'
```

Then type the example into `slug.py` and find the bad line by halving, not by reading. Inside Neovim, `:!python3 %` runs the file you are in (`%` stands for its name); Enter takes you back. Move the print up a line between runs. Fix the program by swapping two lines.

Last, think it through. A program has 1000 lines and its last line prints a wrong value. Each run, you print one value in the middle of what is left. At most how many runs until one line is left?

```hint
In the last one, halve 1000 again and again: 500, 250, 125, and on, until 1.
```

```answer
The first check prints: a b a-b

slug.py, fixed:

name = "  the hobbit  "
name = name.strip()
name = name.replace(" ", "-")
name = name.title()
name = name + ".md"
print(name)

It prints The-Hobbit.md. Now strip takes the spaces off first, then replace turns the one space left into a dash.

The last one: 10 runs, since 2 doubled ten times is 1024, more than 1000.
```

## quiz
```quiz
q: The value is right in the middle. Is the bug above or below?
a: Below.
```

```quiz
q: About how many cuts find one line among a thousand?
a: About 10.
```

```quiz
q: Which Neovim command runs the Python file you are in?
a: `:!python3 %`
```

## mistakes
- Checking every line from the top. It works, but ten cuts beat a thousand looks.
- Printing in the middle without knowing what the value should be there. Decide the right value first, then print.
- Fixing a step that works. Here `replace` and `strip` were each right; their order was not.

## next
Next, a debugger, which stops a program and lets you look inside without adding prints.
