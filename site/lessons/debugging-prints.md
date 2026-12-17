---
id: debugging-prints
title: Make the program say what it does
part: programming
order: 200
minutes: 15
needs: [debugging-method]
---
## idea
The method's third step asks where expected and real differ. When you cannot see it in the code, make the program tell you, with a print in the right place.

```term f"{total=}"
an f-string with `=` after a name prints the name, an `=`, then the value, for example `total=220`.
```

Where the print goes is half the work. A print inside a loop speaks once a turn, so it shows the order things happen in. A print after the loop speaks only once, with the end result, and hides the turn where things went wrong. Put the print right where you suspect the values go wrong.

Name every value you print. A bare `220` on a line could be anything; `total=220` can only be one thing. The `=` form does the naming for you, and it works on a whole calculation too: `f"{n * 2 = }"` prints `n * 2 = 10` when `n` is 5, spaces kept.

When the bug is fixed, the print has done its job. Take it out, or the real output drowns in your notes.

## example
In `~/code/python`, the same three books, added another way, with one print inside the loop. Save it as `sumup.py` and run `python3 sumup.py`:

```python
total = 0
for n in [220, 96, 310]:
    total = n
    print(f"{n=} {total=}")
print(total)
```

```output
n=220 total=220
n=96 total=96
n=310 total=310
310
```

`total` is always equal to `n`. The old total is thrown away on each turn, never added to, so the 626 you expected became 310, the last book. The fix is `total = total + n`.

## exercise
First, guess what `python3 -c 'pages = 96; print(f"{pages=}")'` prints, then run it.

Then type the example into `sumup.py`, run it, and find the first line where `total` comes out wrong. Fix the line, delete the print inside the loop, and run it again.

Last, a puzzle. This program should count colours, but it prints `{'red': 3, 'blue': 2, 'green': 2}` for two reds, one blue and one green:

```python
counts = {}
for word in ["red", "blue", "red", "green"]:
    counts[word] = counts.get(word, 1) + 1
print(counts)
```

Add `print(f"{word=} {counts=}")` below the counting line, at the same indent. At which word does the first count go wrong, and why?

```hint
In `sumup.py`, does `total=` ever hold two books at once? In the puzzle, read the very first line the print writes.
```

```answer
The first line prints pages=96.

sumup.py, fixed:

total = 0
for n in [220, 96, 310]:
    total = total + n
print(total)

It prints 626.

The puzzle goes wrong at once: the first line is word='red' counts={'red': 2}. A new word starts at 1 from get(word, 1), then gets 1 more. The default must be 0: counts.get(word, 0) + 1.
```

## quiz
```quiz
q: What does `print(f"{x=}")` show when `x` is 3?
a: `x=3`
```

```quiz
q: Where does a print go to speak on every turn of a loop?
a: Inside the loop, indented with the loop's body.
```

```quiz
q: What do you do with your prints once the bug is fixed?
a: Take them out.
```

## mistakes
- A print after the loop. It shows only the end, not the turn where things went wrong. Put it inside.
- A print with no name, just the value. You cannot tell your notes from the real output. Use `f"{name=}"`.
- Leaving the prints in once the bug is fixed. The program's real output gets lost among them.

## next
Next, cutting a long program in halves, to find the bad line in few steps.
