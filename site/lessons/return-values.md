---
id: return-values
title: A function can answer
part: programming
order: 260
minutes: 12
needs: [reading-tracebacks]
---
## idea
A function can hand a value back to the line that called it, instead of printing it.

```term return
return VALUE ends the function and hands VALUE back to where it was called
```

In the example, `double` prints nothing itself. The call `double(4)` is replaced by its answer, 8. Then `x = double(4)` keeps that 8 in `x`.

A call that returns can sit anywhere a value can: inside `print`, inside a sum, inside another call. `double(x) + 1` is 16 + 1. Think of a call as a question with a blank for its answer. Python runs the block, `return` fills the blank, and the rest of the line goes on with that value, as if you had typed it there.

`return` also ends the function at once. Lines below it in the block never run.

`print` and `return` are not the same. `print` shows a value on the screen, and it is gone. `return` gives the value to the program, which can keep it.

```term None
Python's value for nothing: what a function answers when it never reaches a return
```

A function with no `return` still answers. It answers `None`.

## example
A function that answers. The call is asked, its answer is kept, then used twice:

```python
def double(n):
    return n * 2

x = double(4)
print(x)
print(double(x) + 1)
```
```output
8
17
```

## exercise
Predict first: this file runs. What are the two lines it prints?

```python
def half(n):
    print(n / 2)

x = half(10)
print(x)
```

Then press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim area.py`, press Enter, then `i`. Write a function `area(width, height)` that returns the width times the height. At the left edge below it, keep `area(3, 4)` in `x` and print `x`. On the last line, print `area(5, 5) + 1`. Press Esc, type `:wq`, press Enter, and run `python3 area.py`.

```hint
In the prediction, half shows 5.0 itself. Then ask: what does half hand back to x?
```
```answer
The prediction prints 5.0, then None: half never reaches a return, so x holds None.

area.py:

def area(width, height):
    return width * height


x = area(3, 4)
print(x)
print(area(5, 5) + 1)

It prints 12, then 26.

If you write print(width * height) instead of return, the run prints 12, None and 25, then stops with TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'.
```

## quiz
```quiz
q: What does a function answer when it never reaches a return?
a: None
```
```quiz
q: def double(n) returns n * 2. What does double(3) + 1 work out to?
a: 7
```
```quiz
q: Which word hands a value back to the caller?
a: return
```

## mistakes
- Using `print` where `return` is meant: the screen shows the value, but the program gets `None`. Use `return` when the caller needs the value.
- Writing lines under `return` in the block: they never run. Put them before the `return`.
- Calling without keeping the answer: `area(3, 4)` alone works out 12 and drops it. Keep it in a name, or use it at once.

## next
Next: scope, why a name made inside a function is gone when it ends.
