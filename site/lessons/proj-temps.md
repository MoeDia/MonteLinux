---
id: proj-temps
title: Project: the weather table
part: programming
order: 280
minutes: 20
needs: [scope]
---
## idea
There is nothing new here. You build one small program from tools you have: a function with a parameter, a `return`, and names that stay inside.

The program prints a table of temperatures: each in Celsius and in Fahrenheit, with a word for how it feels.

Build it in three pieces and run after each one.

1. `to_f(c)`: takes Celsius and returns Fahrenheit.
2. `feel(c)`: takes Celsius and returns `"cold"`, `"mild"` or `"hot"`.
3. The loop at the bottom: for each Celsius in a list, call both functions and print one line.

Three ideas work together. The parameter `c` exists only inside its function, so the `c` of the loop and the `c` of `to_f` never meet. A `return` hands a value back, so the call `to_f(c)` stands for its answer in the print. A function that returns early, like `feel`, ends at the first `return` it reaches, so its `if` lines need no `else`.

## example
One function converts, one line uses its answer:

```python
def to_f(c):
    return c * 9 / 5 + 32

print(to_f(100))
```
```output
212.0
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim temps.py`, press Enter, then `i`.

Piece 1: write `to_f` as in the example, and `print(to_f(100))` at the left edge. Press Esc, type `:wq`, press Enter. Run `python3 temps.py`: `212.0`.

Piece 2: above the print, write `feel(c)`: under 10 is cold, over 24 is hot, anything else is mild. Change the last line to `print(feel(100))`. Run it: `hot`.

Piece 3: replace the print line with a loop over `[0, 18, 30]` that prints each Celsius, its Fahrenheit and its feel on one line.

Then predict: what does `feel(10)` give, since 10 is neither under 10 nor over 24?

```hint
Each return sits on its own line, indented under its if. The final return "mild" is indented once, not twice, so it runs when neither if did.
```
```answer
temps.py:

def to_f(c):
    return c * 9 / 5 + 32


def feel(c):
    if c < 10:
        return "cold"
    if c > 24:
        return "hot"
    return "mild"


for c in [0, 18, 30]:
    print(c, to_f(c), feel(c))

It prints:
0 32.0 cold
18 64.4 mild
30 86.0 hot

feel(10) is mild: both conditions are false.
```

## quiz
```quiz
q: What does return do in feel?
a: It hands a value back and ends the function.
```
```quiz
q: Which name holds what the call hands in, the parameter or the argument?
a: The parameter.
```
```quiz
q: What does feel(18) give?
a: mild
```

## mistakes
- Writing `print` instead of `return` inside `to_f`: the function prints the number itself and the table shows `None` in its place. Use `return`.
- Forgetting the indent under `def`: Python stops with an IndentationError. Indent the body by four spaces.
- Expecting the function to see the loop's `c`: it only sees its own `c`, the argument handed in. Pass the value in the call.

## next
Next: sets and tuples, the other ways to hold data.
