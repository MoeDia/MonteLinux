---
id: review-1
title: Review: nothing new, all together
part: programming
order: 220
minutes: 13
needs: [dictionaries]
---
## idea
Nothing new here. Every line of the example is a tool you already have.

The dictionary holds pairs. The loop takes one pair a turn. The `if` picks one of two prints. The running total grows by one book each turn.

A real program is these tools side by side. The hard part is not knowing them. It is the order you put them in.

So build in tiny steps. Write one line, run it, read what it says. Only then write the next. When the output surprises you, print the variable you are unsure of. The program prints what it thinks, and that is often not what you thought.

Read the indents too. `pages = pages + n` sits inside the loop, so it runs once for each book. `print("pages", pages)` is back at the left edge, so it runs once, after the loop.

Python runs a file from the top, one line at a time. A loop sends it back up to the loop's first line, once for each pair. The running total is one box that each turn writes a new number into.

## example
A shelf, read in one go: a dictionary, a loop, a choice and a running total.

```python
books = {"Kokoro": 248, "Snow Country": 175}
pages = 0
for title, n in books.items():
    pages = pages + n
    if n > 200:
        print(title, "long")
    else:
        print(title, "short")
print("pages", pages)
```
```output
Kokoro long
Snow Country short
pages 423
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim review.py`, press Enter, then `i`. Make a dictionary `desks`: code 3, web 1, games 2. Add a loop over `desks.items()`. Each turn prints, on one line, the name, its windows, and `busy` if more than 2, else `quiet`. Last, add a running total and print it at the left edge: `total 6`. Save with Esc and `:wq`, then run `python3 review.py`. Run it after each step, not only at the end.

Then find the bug: this prints `total 2`, not `total 6`. Why?

```text
for name, windows in desks.items():
    total = 0
    total = total + windows
print("total", total)
```

```hint
Watch the line that puts 0 in the total: how many times does it run?
```
```answer
review.py:

desks = {"code": 3, "web": 1, "games": 2}
total = 0
for name, windows in desks.items():
    total = total + windows
    if windows > 2:
        print(f"{name} {windows} busy")
    else:
        print(f"{name} {windows} quiet")
print("total", total)

It prints:
code 3 busy
web 1 quiet
games 2 quiet
total 6

The bug: total = 0 sits inside the loop, so it starts again at 0 every turn and only the last desk, games 2, is left. Make total = 0 once, before the loop.
```

## quiz
```quiz
q: Where must a running total start, inside or before the loop?
a: Before the loop.
```
```quiz
q: What does print(5 > 2 and 1 > 2) write?
a: False
```
```quiz
q: In which order does a dictionary give back its pairs?
a: The order you put them in.
```

## mistakes
- The running total made inside the loop: it starts again at 0 every turn. Make it once, before the loop.
- The last print indented: it runs once a turn, not once at the end. Put it back at the left edge.
- Writing the whole file, then running it: one surprise hides among ten lines. Run after each line or two.

## next
Next: a function, one name for a piece of work you can run again and again.
