---
id: data-structures
title: Sets and tuples
part: programming
order: 110
minutes: 13
needs: [dictionaries, scope]
---
## idea
A list keeps order and allows repeats. A dictionary finds a value by its key. Two more ways to hold data answer two other questions.

```term set
values with no repeats and no order, written {"a", "b"}; set(a_list) drops the repeats.
```

```term tuple
a few values held together, written (3, 4); it cannot be changed once made.
```

Ask three questions. Can a value repeat? Does the order matter? Will it change? A list says yes, yes, yes. A set says no, no, yes. A tuple says yes, yes, no. Pick the one that fits, and Python guards the rest for you.

A set keeps its values in a table, so asking "is this value in it?" takes the same short time however many values it holds. That is why a set drops repeats so quickly, and why `in` on a set is fast. A tuple is made once and never changed, which makes it safe to share between parts of a program.

Unpacking takes a tuple apart: `x, y = (3, 4)` puts 3 in `x` and 4 in `y`.

## example
Open a terminal with `Super+Return` and go to your practice folder:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

In `nvim books.py`, a list that repeats a book, a set that cannot, and a tuple:

```python
books = ["Kokoro", "Snow Country", "Kokoro"]
print(len(books))
print(len(set(books)))
print("Kokoro" in set(books))
spot = (3, 4)
x, y = spot
print(x, y)
```

```bash
python3 books.py
```

```output
3
2
True
3 4
```

## exercise
First, guess: what does `len({"a", "b", "a"})` give?

Then write `unique.py` in `~/code/python`. Start with the list `names = ["Kokoro", "Snow Country", "Kokoro"]`. Make a set of it called `unique` and print its length. A set has no order, so loop over `sorted(unique)` and print each name. Run it with `python3 unique.py`: you should see three lines.

Last, try to change a tuple, and read the last line of the error:

```bash
python3 -c "p = (3, 4); p[0] = 9"
```

Which word in it says why it failed? Then say in your own words when you would pick a list, a set or a tuple.

```hint
Count each different value once.
```

```answer
len({"a", "b", "a"}) is 2: a and b.

unique.py:

names = ["Kokoro", "Snow Country", "Kokoro"]
unique = set(names)
print(len(unique))
for n in sorted(unique):
    print(n)

It prints 2, then Kokoro, then Snow Country.

The tuple line ends in:
TypeError: 'tuple' object does not support item assignment
The word is tuple: a tuple cannot be changed.

Pick a list when values repeat, keep their order and change. Pick a set to drop repeats or to ask "is it in?" quickly. Pick a tuple for a few values that belong together and stay fixed.
```

## quiz
```quiz
q: Which holds no repeats, a list or a set?
a: A set.
```

```quiz
q: Can a tuple be changed once made?
a: No. Make a new one instead.
```

```quiz
q: How many values are in `set(["a", "a"])`?
a: One.
```

## mistakes
- Expecting a set to keep its order. It does not, so wrap it in `sorted()` when you print.
- Writing `{}` for an empty set. That is an empty dictionary; use `set()`.
- Trying to change a tuple. Python stops with a `TypeError`; build a new tuple instead.

## next
Next, reading a file line by line, into the lists and sets you now know.
