---
id: debugging-method
title: A bug is found by method
part: programming
order: 410
minutes: 15
needs: [small-project]
---
## idea
Some programs run without any error message and still answer wrong. There is no traceback to read, so you need a method.

```term bug
a gap between what you expected a program to do and what it really did.
```

Do not guess and change things. Follow four steps, in this order.

- Say what you expected. Write the number or the text down before you look at the code.
- See what really happened. Run the program and read its output.
- Find where the two differ. Measure the gap: its size, its sign, or the first item it touches often points to one place.
- Change one thing there, and run again.

If a change does not help, put it back before you try the next. Two guesses stacked on each other hide the cause, and when it finally works you will not know which change fixed it.

Most bugs are found in the third step, not by staring at the code. Once you know where expected and real part ways, the fix is usually small.

## example
Open a terminal with `Super+Return`. Make a practice folder and go into it:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

Three books on a reading log. The total should be 220 + 96 + 310 = 626. Save this as `log.py` and run it with `python3 log.py`:

```python
pages = [220, 96, 310]
total = 0
for i in range(1, len(pages)):
    total = total + pages[i]
print(total)
```

```output
406
```

You expected 626 and got 406. Measure the gap:

```bash
python3 -c 'print(626 - 406)'
python3 -c 'print(list(range(1, 3)))'
```

```output
220
[1, 2]
```

The gap is 220, exactly the first book. `range(1, 3)` gives 1, then 2. Lists count from 0, so `pages[0]`, the 220, is never added. `range(len(pages))` starts at 0, and with that one change the program prints 626.

## exercise
First, guess which numbers `range(1, 4)` gives, then check with `python3 -c 'print(list(range(1, 4)))'`.

Then type the example into `~/code/python/log.py` with `nvim log.py`, run it, and follow the four steps out loud. Fix it with one change and run it again.

Last, a puzzle. A friend fixed the same bug with two changes at once: `range(1,` became `range(0,`, and `total = 0` became `total = 1`. Their program prints 627. Which change was the fix, and which one is a new bug? Write the four steps of the method, and why you change one thing at a time, in a note of your own.

```hint
`range` stops before its second number. In the puzzle, compare 627 with 626.
```

```answer
range(1, 4) gives [1, 2, 3].

log.py, fixed:

pages = [220, 96, 310]
total = 0
for i in range(len(pages)):
    total = total + pages[i]
print(total)

It prints 626.

The puzzle: range(0, is the fix. total = 1 is a new bug: it adds 1 to every total, so 626 becomes 627.

The note: say what you expected; see what happened; find where the two differ, by the gap; change one thing and run again. One change at a time, so you know which one fixed it.
```

## quiz
```quiz
q: Is a bug a gap or a crash?
a: A gap between what you expected and what really happened. A crash is only one kind.
```

```quiz
q: Where does `range(1, 3)` start, and where does it stop?
a: It starts at 1 and stops before 3: it gives 1 and 2.
```

```quiz
q: How many things do you change before you run again?
a: One.
```

## mistakes
- Changing several lines at once. When it works, you do not know which one fixed it. Change one thing, then run.
- Keeping a change that did not help. It may add a second bug. Put it back first.
- Guessing before you have said what you expected. Without the expected value you cannot measure a gap.

## next
Next, prints that make a program say what it sees, step by step.
