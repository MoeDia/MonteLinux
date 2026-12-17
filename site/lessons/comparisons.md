---
id: comparisons
title: True and False
part: programming
order: 160
minutes: 13
needs: [if-else]
---
## idea
Every condition is worked out to a value: `True` or `False`. You can print it.

```term boolean
one of the two values True and False; every condition is worked out to one.
```

Six signs compare two values. `==` asks "equal", and `!=` "not equal". `<` asks "less than", and `>` "more than". `<=` and `>=` add "or equal": `3 >= 3` is `True`.

Conditions join with three words. `and` is `True` only when both sides are `True`. `or` is `True` when at least one side is. `not` turns `True` into `False`, and `False` into `True`.

`n > 5 and n < 10` asks: is n between 5 and 10? For 7, both sides are `True`, so the whole is `True`.

`and` stops early. If its left side is `False`, the whole cannot be `True`, so Python does not even look at the right side. `or` stops early too, at the first `True`. That is why `age > 0 and 100 / age > 2` never divides by zero: for age 0 the left side is already `False`.

Strings compare too, character by character, by each character's number. In plain words that is alphabet order: `"ant" < "bee"` is `True`. But every capital comes before every small letter, so `"Zebra" < "ant"` is `True` as well.

## example
In `~/code/python`, one number asked four questions:

```python
n = 7
print(n == 7)
print(n != 7)
print(n > 5 and n < 10)
print(n < 5 or n > 10)
```

```output
True
False
True
False
```

The numbers behind three letters show why capitals come first:

```bash
python3 -c 'print(ord("Z"), ord("a"), ord("b"))'
```

```output
90 97 98
```

## exercise
First, guess True or False for `4 != 4`, `not 4 == 4` and `"b" > "a"`. Check each with `python3 -c 'print(4 != 4)'` and so on.

Then write `truth.py` in `~/code/python`. Put 7 in a variable `n`. Print four comparisons, one a line: n equal to 7; n not equal to 7; n more than 5 and less than 10; n less than 5 or more than 10. Write down your four guesses, then run it and compare.

Last, find the bug. This line should print `True` for 7: `print(n > 5 and < 10)`. Python stops with a SyntaxError before running anything. Fix it. Then guess what `print(5 < n < 10)` writes, and try it.

```hint
Each side of and is a whole question: n > 5 is one, n < 10 is the other.
```

```answer
4 != 4 is False, not 4 == 4 is False, "b" > "a" is True.

truth.py prints True, False, True, False. The last is False because 7 is neither under 5 nor over 10: both sides of or are False.

The fix: print(n > 5 and n < 10)

5 < n < 10 is Python's way to write the same question in one go. It prints True.
```

## quiz
```quiz
q: What does `print(3 != 4)` write?
a: True
```

```quiz
q: What does `print(not 2 > 1)` write?
a: False
```

```quiz
q: What does `print(1 > 2 or 2 > 1)` write?
a: True. One side is True, and that is enough for or.
```

## mistakes
- One `=` where you mean `==`. `n = 7` stores, `n == 7` asks.
- Half a question after `and`. `n > 5 and < 10` is an error; write `n` on both sides.
- Writing `true` or `false` in small letters. Python knows only `True` and `False`, with capitals.

## next
Next, lists: one name for many values, and `in`, a question that answers `True` or `False`.
