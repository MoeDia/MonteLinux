---
id: function-arguments
title: Arguments give a function something to use
part: programming
order: 240
minutes: 12
needs: [functions]
---
## idea
A function with empty brackets does the same work every time. When the brackets hold something, one block can give many results.

```term parameter
a name between a def's brackets; inside the block it holds what the call handed in.
```

```term argument
a value between a call's brackets; it goes to the parameter in the same place.
```

`hello("Aiko")` runs the block with `name` holding `"Aiko"`. The next call runs it again with `"Ren"`. One block, two results.

The commands you type in the terminal work the same way. In `mkdir trips`, `mkdir` is the work and `trips` is its argument.

A function can take more than one, with commas between them: `def shout(text, times)`. The arguments are matched in order: the first goes to the first parameter, the second to the second. Give too few, and Python stops at once with an error that names the one missing.

Each call first does an assignment for each parameter: `text = "go"`, `times = 3`. Then the block runs. When it ends, those names are gone again; the next call makes them afresh.

## example
Open a terminal with `Super+Return`. Make a practice folder and go into it:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

Open `nvim hello.py`, press `i`, and type one function called by two people:

```python
def hello(name):
    print("hello", name)

hello("Aiko")
hello("Ren")
```

Press Esc, type `:wq` and press Enter. Run it:

```bash
python3 hello.py
```

```output
hello Aiko
hello Ren
```

Python can list the names a function's block uses, the parameters first:

```bash
python3 -c $'def shout(text, times):\n    for i in range(times):\n        print(text)\nprint(shout.__code__.co_varnames)'
```

```output
('text', 'times', 'i')
```

## exercise
First, guess: with the example's `hello`, what does `hello("Aiko Ren")` print, and is it one line or two?

Then, in `~/code/python`, write `repeat.py`. Define a function `shout` with two parameters, `text` and `times`. Its block is a `for` loop over `range(times)` that prints `text`. Below it, call `shout("go", 3)` and then `shout("stop", 1)`. Run it with `python3 repeat.py`: you should see four lines.

Last, two bugs, one at a time. Change the last call to `shout("stop")` and run it; read the last line of the error. Then make it `shout(1, "stop")` and run it again. Which error tells you the name of what is missing? Put the call back to `shout("stop", 1)`.

```hint
Two parameters, two levels of indent: the loop inside the def, the print inside the loop.
```

```answer
hello("Aiko Ren") prints one line, hello Aiko Ren: one string is one argument.

repeat.py:

def shout(text, times):
    for i in range(times):
        print(text)

shout("go", 3)
shout("stop", 1)

It prints go three times, then stop.

shout("stop") ends in:
TypeError: shout() missing 1 required positional argument: 'times'

shout(1, "stop") ends in:
TypeError: 'str' object cannot be interpreted as an integer

Only the first names what is missing: times.
```

## quiz
```quiz
q: In `def hello(name)`, what is `name` called?
a: A parameter.
```

```quiz
q: In `hello("Ren")`, what is `"Ren"` called?
a: An argument.
```

```quiz
q: `def f(a, b)` is called as `f(1, 2)`. What does `b` hold?
a: 2. Arguments are matched by place.
```

## mistakes
- Putting arguments in the wrong order. They go by place, not by what they mean. Check the order in the `def` line.
- Giving one argument too few. Python stops with a `TypeError` that names the missing parameter; add it to the call.
- Putting quotes around a name you meant to pass. `hello("name")` prints the word name; write `hello(name)` to pass what the variable holds.

## next
Next, a traceback: the lines Python prints when it stops, read from the bottom up.
