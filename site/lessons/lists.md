---
id: lists
title: One name for many things
part: programming
order: 170
minutes: 13
needs: [comparisons]
---
## idea
A list keeps several values under one name, in order. Write them between square brackets, with commas between.

```term list
several values in order under one name, written between square brackets: ["code", "web"].
```

You reach one value by its place, its index, in square brackets after the name. Counting starts at zero: `desks[0]` is the first, `desks[1]` the second. An index is how many steps a value is from the start, and the first is no steps away.

```term list index
a value's place in a list, counted from 0; a negative one counts from the end.
```

A negative index counts back from the end: `desks[-1]` is the last, `desks[-2]` the one before it. That works however long the list is.

`len` gives how many values a list holds, as it gave the length of a string. `.append` is a method: it adds one value at the end, and the list grows. `in` asks whether a value is in the list, and answers `True` or `False`.

```term method
an order that belongs to a value and is written after a dot: desks.append("music").
```

## example
In `~/code/python`, desks kept in one list:

```python
desks = ["code", "web", "games"]
desks.append("music")
print(desks[0], len(desks))
print(desks[-1])
print("web" in desks)
```

```output
code 4
music
True
```

To see every method a list has, `append` among them:

```bash
python3 -c 'print([m for m in dir([]) if not m.startswith("_")])'
```

## exercise
First, guess. For `desks = ["code", "web", "games"]`, what are `desks[1]` and `desks[-1]`? Check with `python3 -c 'desks = ["code", "web", "games"]; print(desks[1], desks[-1])'`.

Then write `shelf.py` in `~/code/python`. Make a list called `books` with three titles of your choice, but not "Ulysses". Add a fourth, `"Emma"`, with `append`. Print the last one using `[-1]`. Print how many there are. Print whether `"Ulysses"` is in the list. Run it. Then change one title to Ulysses and run it again: the last line turns `True`.

Last, find the bug. A list of three books, and `print(books[3])` stops with IndexError. Why? Fix it two ways: with a number, and with `-1`.

```hint
Count from zero: three values have the places 0, 1 and 2.
```

```answer
desks[1] is web, desks[-1] is games.

shelf.py:

books = ["Kokoro", "Snow Country", "Sanshiro"]
books.append("Emma")
print(books[-1])
print(len(books))
print("Ulysses" in books)

It prints Emma, 4, False.

The bug: three values end at place 2, so books[3] is past the end. books[2] is the third and last; books[-1] is the last too.
```

## quiz
```quiz
q: For `["a", "b", "c"]`, what is `[0]`?
a: a
```

```quiz
q: What does `len(["a", "b", "c"])` give?
a: 3
```

```quiz
q: What does `"z" in ["a", "b"]` give?
a: False
```

## mistakes
- Counting from 1. The first value is `[0]`.
- An index past the end. Three values end at `[2]`; IndexError says so. Use `[-1]` for the last.
- Forgetting the dot. `append` is a method: `books.append("Emma")`.

## next
Next, loops: doing the same thing once for each value of a list.
