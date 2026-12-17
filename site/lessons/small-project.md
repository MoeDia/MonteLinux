---
id: small-project
title: A small tool, one piece at a time
part: programming
order: 210
minutes: 15
needs: [try-except]
---
## idea
Today you build a tool from what you know: a function, a file, a dictionary, a loop and a `try`. It counts the words in a text file.

```term split()
text.split() cuts the text at spaces and line breaks, and gives a list of the words
```

The counting line, `counts[word] = counts.get(word, 0) + 1`, reads: the word's count so far, or 0 when it is new, plus 1.

Never type a whole program and then run it. Plan it in pieces, each small enough to check:

- Read the file's words, or nothing when the file is missing.
- Count the words in a dictionary.
- Print each word with its count.

Run after every piece. When a run goes wrong, the bug is in the few lines you just typed.

A dictionary keeps its keys in the order they arrived. So the counts print in the order the words were first seen. The loop walks the words once; each word costs one quick look-up and one store, however long the dictionary grows.

Python's own toolbox already holds a word counter, `collections.Counter`. Building one yourself first shows you what it does.

## example
A line of colours, cut into words, then counted. Run `mkdir -p ~/code/python && cd ~/code/python`, then save this as `colours.py`:

```python
line = "red blue red"
words = line.split()
print(words)
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
print(counts)
```

Run `python3 colours.py`:

```output
['red', 'blue', 'red']
{'red': 2, 'blue': 1}
```

## exercise
Make a file of words first:

```bash
mkdir -p ~/code/python && cd ~/code/python
printf 'red blue red green blue red\n' > words.txt
```

Build `count.py` in three pieces, running `python3 count.py` after each.

Piece 1: a function `count_words(path)` that reads the file's words inside a `try`, and returns `{}` when the file is not found. For now it returns the list of words. Print `count_words("words.txt")` and `count_words("none.txt")`: six words, then `{}`.

Piece 2: instead of returning the words, count them into a dictionary and return that.

Piece 3: loop over the result's `.items()` and print each word and its count on its own line; keep the `none.txt` line.

Then predict: run `printf 'Red blue\n' >> words.txt`. What does the tool print now, and why is `Red` not counted with `red`? Which line would you change?

```hint
In piece 1 the function returns words, the list; a missing file already gives {}.
```

```answer
def count_words(path):
    try:
        with open(path) as f:
            words = f.read().split()
    except FileNotFoundError:
        return {}
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


for word, n in count_words("words.txt").items():
    print(word, n)
print(count_words("none.txt"))

It prints:
red 3
blue 2
green 1
{}

After the extra line it prints red 3, blue 3, green 1, Red 1, then {}. A key must match letter for letter. Change the read line to words = f.read().lower().split() so every letter is small. Put words.txt back with the first printf.
```

## quiz
```quiz
q: What does "red blue".split() give?
a: ['red', 'blue']
```
```quiz
q: What does counts.get("pink", 0) give when pink is not a key?
a: 0
```
```quiz
q: What does "a  b\nc".split() give?
a: ['a', 'b', 'c']. Any run of spaces or line breaks cuts.
```
```quiz
q: When do you run a program you are building?
a: After every piece.
```

## mistakes
- Typing the whole program before the first run: when it fails, the bug could be anywhere. Run after every piece.
- Writing `counts[word] = counts[word] + 1` for a new word: Python stops with a `KeyError`. Use `counts.get(word, 0) + 1`, which gives 0 for a new word.
- Putting the printing inside `count_words`: the function can no longer be reused, and its caller gets `None`. Let the function answer with a value, and let the caller print.

## next
Next: a method for finding a bug, when a program runs but answers wrong.
