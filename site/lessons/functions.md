---
id: functions
title: A function names a piece of work
part: programming
order: 230
minutes: 12
needs: [loops]
---
## idea
A function gives a few lines of work one name. You write it once, then run it as often as you like.

```term function
a block of work with a name, written once with def and run each time it is called.
```

`def` starts it. Then the name, then empty brackets, then a colon, like `if` and `for`. The lines under it are indented: they are its block. Those lines print nothing yet. They teach Python a new word.

```term call
the function's name with brackets after it, tea(): it runs the function's block, then goes on.
```

Each call runs the whole block, top to bottom. Then Python goes back to the line after the call.

Why bother? Change a line in one place, and every call changes. A name also says what the lines are for. Name a function after what it does: small letters, an underscore between words, such as `make_tea`.

`def` makes a function, then puts it in a variable with the function's name. So `tea` is a name like any other; it just holds work, not a number. Python reads a file from the top, so the `def` must come before the first call.

## example
In `~/code/python`, write `kettle.py`: two lines of work, given one name, then done twice.

```python
def tea():
    print("boil the water")
    print("pour")

tea()
tea()
```

```bash
python3 kettle.py
```

```output
boil the water
pour
boil the water
pour
```

What does the name itself hold? Add `print(tea)` at the end: it prints `<function tea at` and a memory address. That is the work itself, not yet run.

## exercise
First, guess the order. A file has these four lines. Which two lines does it print, top one first?

```text
def a():
    print("one")
print("two")
a()
```

Then write `welcome.py` in `~/code/python`. Define a function `greet`. Its block prints `Welcome`, then `Have a good day`. Below it, at the left edge, call `greet()` on three lines. Run it and count the lines: six?

Last, find the bug. In nvim, move the first `greet()` line to the very top of the file, above the `def` (`dd` cuts a line, `gg` goes to the top, `P` puts the line above the cursor). Save, run it, and read the last line of the error. Why does Python not know `greet` yet? Move the line back.

```hint
Python reads from the top. A def line only teaches a name; the block runs at the call.
```

```answer
The four lines print two, then one: the def only teaches a(), and a() runs after print("two").

welcome.py:

def greet():
    print("Welcome")
    print("Have a good day")

greet()
greet()
greet()

It prints six lines. Change the text in one place and all three change.

With a call above the def, Python stops with NameError: name 'greet' is not defined. On that line, the def has not been read yet.
```

## quiz
```quiz
q: Which word starts a function?
a: `def`
```

```quiz
q: A file has one def with two prints, and three calls. How many lines does it print?
a: 6
```

```quiz
q: What do you type to call a function named `tea`?
a: `tea()`
```

## mistakes
- Forgetting the brackets. `tea` alone names the work but runs nothing; write `tea()`.
- Calling a function above its `def` line. Python stops with a NameError; put the `def` first.
- Forgetting the colon after `def tea()`, or the indent under it.

## next
Next, arguments, so one function can greet Aiko, then Ren.
