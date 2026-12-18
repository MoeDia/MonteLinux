---
id: big-o
title: How work grows with the input
part: programming
order: 380
minutes: 15
needs: [data-structures]
---
## idea
A program that is fast on ten books can crawl on ten thousand. What matters is how its work grows when the input grows.

Take a search that walks a list from the front until it finds the value it wants. If the value sits last, the loop walks every item. Ten items, ten steps; a hundred items, a hundred steps. The work grows in step with the input.

```term big-O
how the steps grow as the input grows; O(n) grows in step with n.
```

```term quadratic
steps that grow with the square of the input: ten times the input, a hundred times the steps.
```

Big-O drops the small print. It does not say how many seconds; it says what a bigger input does to the work. A walk over a list is O(n). A loop inside a loop over the same list is O(n * n): every item is paired with every item. Doubling the input doubles an O(n) walk and makes an O(n * n) one four times the work, so the two part ways quickly.

Pick by growth, not by feel. This is also why `x in a_set` beats `x in a_list` on a big list: the list is walked, the set is not.

## example
Open a terminal with `Super+Return` and go to your practice folder:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

In `nvim growth.py`, count the steps of a search that walks a list from the front:

```python
def steps(items, want):
    n = 0
    for x in items:
        n += 1
        if x == want:
            break
    return n

for size in (10, 100, 1000):
    print(size, steps(list(range(size)), size - 1))
```

```bash
python3 growth.py
```

```output
10 10
100 100
1000 1000
```

## exercise
First, guess: the search runs on 2000 items, the wanted value last. How many steps?

Then, in `~/code/python`, write `pairs.py`: set `pairs = 0`, then a `for a in range(30):` loop with a `for b in range(30):` loop inside it that adds 1 to `pairs`. After both loops, at the left edge, print `pairs`. Run it. Change both 30s to 60 and run it again. How many times more steps for twice the input?

```hint
The wanted value is last, so every item is walked: the steps equal the size.
```

```answer
2000 steps.

pairs.py:

pairs = 0
for a in range(30):
    for b in range(30):
        pairs += 1
print(pairs)

It prints 900. With 60 it prints 3600: twice the input, four times the steps. That growth is O(n * n).
```

## quiz
```quiz
q: A walk over a list of n items is O(what)?
a: O(n).
```

```quiz
q: Twice the input in a loop inside a loop: how many times the steps?
a: Four times.
```

```quiz
q: Does big-O give a time in seconds?
a: No. It says how the steps grow with the input.
```

## mistakes
- Reading O(n) as "n seconds". It counts how steps grow, not time.
- Expecting twice the input to cost twice the work in a loop inside a loop. It costs four times.
- Counting only one of two nested loops. The work is the product of the loops.

## next
Next: `try` and `except`, catching the failure of one step and carrying on.
