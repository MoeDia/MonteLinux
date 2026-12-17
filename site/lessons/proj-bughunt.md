---
id: proj-bughunt
title: Project: the trip that is too slow
part: programming
order: 240
minutes: 25
needs: [git-commit]
---
## idea
Nothing new today. You build one small program, and it has a bug in it on purpose. You find the bug with the debugging method, then save the fix with git.

The program works out the average speed of a trip: the kilometres added up, divided by the hours added up. Three legs: 120 km in 1.5 hours, 80 km in 1 hour, 100 km in 2 hours. You expect 300 / 4.5, which is 66.7.

The method is one habit seen from several sides. Say what you expect first, so a wrong answer is a surprise you can name. Put a print inside the loop to see the value at each turn. That one question, "what does the program hold at this point?", finds the line without reading all of them. Then git keeps the story: the buggy file stays in the first commit, and the second commit holds only the fix.

Build it in four pieces:

- The program, with the bug, in its own folder.
- The first commit: the buggy program as it is, so the history shows where you started.
- The hunt: say what you expect, print inside the loop, read what you see.
- The fix and the second commit, so the history tells the story in two lines.

## example
A loop that should add, and a print that shows it does not. Run `mkdir -p ~/code/python && cd ~/code/python`, then save this as `adds.py`:

```python
total = 0
for n in [4, 6]:
    total = n
    print(f"{total=}")
```

Run `python3 adds.py`:

```output
total=4
total=6
```

`f"{total=}"` prints the name, an equals sign and the value. A sum would have ended at 10.

## exercise
Make the folder and the program, bug included:

```bash
mkdir -p ~/code/python/trip && cd ~/code/python/trip
```

```python
km = [120, 80, 100]
hours = [1.5, 1, 2]
total = 0
for k in km:
    total = k
print(f"{total / sum(hours):.1f} km/h")
```

Save it as `trip.py` and run `python3 trip.py`: it says `22.2 km/h`.

Then: run `git init`, and commit the file as it is with the message `add trip`. Hunt the bug with a print inside the loop. Fix it, take the print out again, run it to see `66.7 km/h`, and commit with the message `fix total`. Finish with `git log --format=%s`.

Last, predict by hand: with the third leg at 90 km, what would the fixed program print?

```hint
If git asks who you are, set git config user.name and user.email first, as in the git lessons. Do not git add before the fix is saved.
```

```answer
git init
git add trip.py
git commit -m "add trip"

The hunt: put print(f"{total=}") under total = k, at the same indent. It prints total=120, total=80, total=100: the last leg each turn, never a sum. Each turn throws the old total away.

The fix: take the print out and change total = k into total += k. python3 trip.py now prints 66.7 km/h.

git add trip.py
git commit -m "fix total"
git log --format=%s

The log shows, newest first:
fix total
add trip

With the third leg at 90 km: 290 / 4.5 = 64.4 km/h.
```

## quiz
```quiz
q: What did the print inside the loop show?
a: The last leg each turn, not a sum.
```
```quiz
q: Which commit holds the one-character fix?
a: fix total
```
```quiz
q: What does total = k do in a loop, where total += k was meant?
a: It replaces the total each turn, so only the last value is left.
```

## mistakes
- Fixing the file before the first commit: the history then shows only the good program, and the bug is never recorded. Commit the program as it is first.
- Leaving the debugging print in after the fix: the real output drowns in your notes. Take it out before the second commit, and check with `git diff` that only the fix is left.
- One commit for the fix and some other change: the message cannot say both in one sentence. Keep one idea per commit.

## next
Next: git log and diff, to read what changed between two commits.
