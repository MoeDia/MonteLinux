---
id: loops
title: Do it again, and again
part: programming
order: 180
minutes: 13
needs: [lists]
---
## idea
`for` runs the lines under it once for each value of a list. On each turn, the name after `for` holds the next value.

```term loop
lines that run again and again: once for each value (for), or while a condition holds (while).
```

As with `if`, the `for` line ends with a colon, and the lines it repeats are indented. A line after the loop, not indented, runs once, when the loop is over.

A `for` loop asks the list for its next value, gives it the name, and runs the block. Then it asks again. When there is none left, Python goes on to the first line after the block.

`range(3)` gives the numbers 0, 1 and 2: three numbers, counted from zero as list places are. So `for i in range(3)` repeats something three times.

```term range
range(n) gives the whole numbers from 0 up to, not including, n.
```

The name after `for` is a variable like any other. Choose one that says what it holds: `for title in books` reads almost as English.

## example
In `~/code/python`, one loop over a list, one loop that counts:

```python
for desk in ["code", "web"]:
    print(desk)
for i in range(3):
    print(i)
print("done")
```

```output
code
web
0
1
2
done
```

To see what `range` holds, turn it into a list:

```bash
python3 -c 'print(list(range(5)))'
```

```output
[0, 1, 2, 3, 4]
```

## exercise
First, guess. How many lines does `for i in range(4): print(i)` write, and what is the last? Check with `python3 -c 'for i in range(4): print(i)'`.

Then write `each.py` in `~/code/python`. Make a list `books` with two titles: `"Kokoro"` and `"Emma"`. Write a `for` loop that prints each title with its length, as `Kokoro 6`. After the loop, not indented, print `done`. Run it.

Last, guess, then try. Indent the `print("done")` line by four spaces, so it sits inside the loop. How many times does `done` print now?

```hint
for title in books: then, indented, an f-string with {title} and {len(title)}.
```

```answer
range(4) writes four lines, 0 to 3; the last is 3.

each.py:

books = ["Kokoro", "Emma"]
for title in books:
    print(f"{title} {len(title)}")
print("done")

It prints Kokoro 6, Emma 4, done. The last print has no indent, so it belongs to the file and not to the loop: it runs once.

Indented, done prints once a turn: twice.
```

## quiz
```quiz
q: How many numbers does `range(5)` give?
a: 5
```

```quiz
q: What is the last number of `range(5)`?
a: 4
```

```quiz
q: A line after a loop has no indent. How many times does it run?
a: Once, when the loop is over.
```

## mistakes
- A missing colon at the end of the `for` line. Python stops with a SyntaxError.
- Indenting a line that should run once. It then runs every turn; move it to the left edge.
- Expecting `range(3)` to reach 3. It stops before it, at 2.

## next
Next, loops that build something as they go: a total that grows, and `while`.
