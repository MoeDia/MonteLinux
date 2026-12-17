---
id: if-else
title: A program that chooses
part: programming
order: 140
minutes: 13
needs: [input]
---
## idea
Until now every line ran, every time. `if` runs some lines only when a condition is true. `else` gives the lines for when it is not.

```term condition
a question with a yes or no answer, such as age >= 18.
```

Python writes yes as `True` and no as `False`. `>=` asks "at least", `>` asks "more than", and `==` asks "equal".

```term indented block
the indented lines under a line that ends with a colon; they run together, or not at all.
```

The `if` line ends with a colon. The lines that belong to it are indented by four spaces. The indent is not decoration: it is how Python knows where the block ends. Exactly one of the two blocks runs, never both, and the lines after them run either way.

One `=` puts a value into a variable. Two, `==`, ask whether two values are equal.

A condition is worked out to a value, `True` or `False`, just as `2 + 3` is worked out to 5. You can print it. At an `if`, Python checks the condition, jumps to the block whose turn it is, and carries on after it.

## example
In `~/code/python`, write `gate.py`, a door that opens from 18:

```python
age = 15
if age >= 18:
    print("open")
else:
    print("closed")
print("bye")
```

```bash
python3 gate.py
```

```output
closed
bye
```

A condition is a value too:

```bash
python3 -c 'age = 15; print(age >= 18, type(age >= 18))'
```

```output
False <class 'bool'>
```

## exercise
First, guess True or False for `3 > 3`, `3 >= 3` and `"a" == "a"`. Check each with `python3 -c 'print(3 > 3)'` and so on.

Then write `door.py` in `~/code/python`. Read a number with `input` and `int`, as `tea.py` did, and keep it in `age`. If it is 18 or more, print `open`. Otherwise print `closed`. Run it three times: it waits without a question, so type 5, then 18, then 40. Say what you expect before each.

Last, add a third choice. Between `if` and `else`, an `elif` line asks another condition, and is checked only if the first was false. Print `soon` for 16 and 17.

```hint
The condition for open is age >= 18. Four spaces before each print. elif age >= 16: goes between the if block and else.
```

```answer
3 > 3 is False, 3 >= 3 is True, "a" == "a" is True.

door.py:

age = int(input())
if age >= 18:
    print("open")
elif age >= 16:
    print("soon")
else:
    print("closed")

5 gives closed, 18 gives open, 40 gives open, 16 and 17 give soon.
18 or more is open, so 18 itself counts: the sign is >=, not >.
```

## quiz
```quiz
q: What does `print(4 >= 4)` write?
a: True
```

```quiz
q: What does `print(5 > 5)` write?
a: False
```

```quiz
q: How does Python know which lines belong to an `if`?
a: They are indented under it.
```

## mistakes
- One `=` in a condition: `if age = 18:` is an error. Compare with `==`.
- A missing colon at the end of the `if`, `elif` or `else` line. Python stops with a SyntaxError.
- Uneven indents. Every line of a block starts with the same four spaces.

## next
Next, all six ways to compare, and joining conditions with `and`, `or` and `not`.
