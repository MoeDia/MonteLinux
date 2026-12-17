---
id: dictionaries
title: A small tool of data
part: programming
order: 200
minutes: 13
needs: [loops-2]
---
## idea
A list finds a value by its place. A dictionary finds it by a name.

```term dictionary
pairs of a name and its value between curly braces: {"Kokoro": 1914}.
```

```term dictionary key
the name a dictionary finds a value by; each one is there once.
```

Read a value with its key in square brackets: `years["Kokoro"]` is 1914. Assign to a key to add a pair, or to change the value of one that is there. The pairs stay in the order you added them.

`.items()` gives every pair, key and value together. So `for title, year in years.items():` takes two names, one for each half.

Asking for a key that is not there stops the program with a KeyError. `.get(key, other)` is the safe way: it gives the value, or `other` when the key is missing.

A dictionary does not search its pairs one by one. It turns each key into a number, its hash, and that number says where the pair is kept. So finding one key among a million is as quick as among three. This is also why each key is there once: the same key always gives the same place.

## example
In `~/code/python`, two books and the year each came out, then a third:

```python
years = {"Kokoro": 1914, "Emma": 1815}
years["Walden"] = 1854
print(years["Kokoro"])
for title, year in years.items():
    print(title, year)
print(years.get("Ulysses", "not here"))
```

```output
1914
Kokoro 1914
Emma 1815
Walden 1854
not here
```

## exercise
First, guess. Does `python3 -c 'd = {"a": 1}; d["a"] = 2; print(d)'` print one pair or two? Run it.

Then write `ages.py` in `~/code/python`. Make a dictionary `ages` with Ada, 11, and Moe, 30. On the next line, add Ken, 7, by assigning. Print Ada's age by key. Loop over `ages.items()` and print each as `Ada is 11`, with an f-string. Last, print `ages.get("Nobody", 0)`. Run it.

Then add `print(ages["Nobody"])` as the last line and run it again. Read the last line of the error: which word names the problem? Remove the line.

```hint
ages = {"Ada": 11, "Moe": 30}, then ages["Ken"] = 7. The loop: for name, age in ages.items():
```

```answer
The first command prints one pair, {'a': 2}: the new value replaced the old.

ages.py:

ages = {"Ada": 11, "Moe": 30}
ages["Ken"] = 7
print(ages["Ada"])
for name, age in ages.items():
    print(f"{name} is {age}")
print(ages.get("Nobody", 0))

It prints 11, Ada is 11, Moe is 30, Ken is 7, then 0.

The extra line ends in KeyError: 'Nobody', the key that is missing.
```

## quiz
```quiz
q: Which brackets hold a dictionary's pairs?
a: Curly braces: { }
```

```quiz
q: Which method gives every key and value together?
a: `.items()`
```

```quiz
q: What does `{"a": 1}.get("b", 0)` give?
a: 0
```

## mistakes
- Reading a missing key with square brackets. That is a KeyError; use `.get` when the key may be missing.
- Looping over the dictionary itself and expecting the values. It gives the keys; use `.items()` for both.
- Using the same key twice. The second value replaces the first.

## next
Next, a small project that puts lists, loops and dictionaries to work together.
