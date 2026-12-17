---
id: loops-2
title: Step through what happened
part: programming
order: 190
minutes: 13
needs: [loops]
---
## idea
A loop can build something as it goes. Make the variable before the loop, change it inside, and read it after.

```term running total
a variable made before a loop, that each turn adds to.
```

`total = total + n` reads the old total, adds n, and puts the sum back under the same name. Python works out `total + n` first, a new number, and only then points `total` at it. The old number is forgotten. So one name walks through 0, 1, 3, 6, while n walks through 1, 2, 3.

`range(1, 4)` starts at 1 and stops before 4: it gives 1, 2 and 3. With two numbers, the first is where it starts.

Printing the variable on every turn shows each step. That is how you understand a loop, or find what went wrong in one.

```term while
a loop that repeats its block as long as its condition is true.
```

`while` checks its condition before each turn. Something inside must make it false in the end, here `count = count - 1`. If nothing does, it never stops; `Ctrl+C` stops it.

## example
In `~/code/python`, write `grow.py`: a total that grows on each turn, then a count that falls.

```python
total = 0
for n in range(1, 4):
    total = total + n
    print(n, total)
print("total", total)
count = 3
while count > 0:
    print(count)
    count = count - 1
```

```bash
python3 grow.py
```

```output
1 1
2 3
3 6
total 6
3
2
1
```

## exercise
First, guess which numbers `python3 -c 'for n in range(2, 5): print(n)'` prints. Write them down, then run it.

Then write `sum.py` in `~/code/python`. Make `total = 0`. Write a `for` loop over `range(1, 6)` that adds each number to `total` and prints the number and the running total. After the loop, not indented, print the word `total` and the total. Run it and read the five steps.

Last, find the bug. Move `total = 0` inside the loop, as its first line. Guess the six lines, then run it. Why is the last total 5? Put the line back.

```hint
Inside the loop: total = total + n, then print(n, total). After it, at the left edge: print("total", total).
```

```answer
The first command prints 2, 3 and 4.

sum.py:

total = 0
for n in range(1, 6):
    total = total + n
    print(n, total)
print("total", total)

It prints 1 1, 2 3, 3 6, 4 10, 5 15, then total 15. range(1, 6) gives 1 to 5, because the end is left out.

With total = 0 inside the loop, each turn wipes the sum, so each total is just n: 1 1, 2 2, 3 3, 4 4, 5 5, total 5.
```

## quiz
```quiz
q: Which numbers does `range(2, 5)` give?
a: 2, 3, 4
```

```quiz
q: Where is a running total made, before the loop or inside it?
a: Before the loop.
```

```quiz
q: Which keys stop a loop that never ends?
a: `Ctrl+C`
```

## mistakes
- Making the total inside the loop. It starts again from 0 on every turn; make it before.
- Expecting `range(1, 6)` to reach 6. It stops before it.
- A `while` whose condition never turns false. It runs until you press `Ctrl+C`; make sure something in the block changes the condition.

## next
Next, the dictionary, which finds a value by its name instead of its place.
