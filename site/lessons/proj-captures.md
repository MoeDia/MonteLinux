---
id: proj-captures
title: The captures project, told in commits
part: programming
order: 1380
minutes: 25
needs: [rust-small-tool]
---
## idea
A project's history is its story. One commit holds one idea, and its message says that idea in one short sentence.

```term commit message
one short sentence that says what a commit does, as an order: add tests
```

A project that others can trust shows three things. Its tests came first, so you can see what it promises. Its code came second. Its README came last, and says what the code really does.

The log puts the newest commit on top, so read the story from the bottom up. `git log --reverse` turns the list around: the oldest on top.

Git stores each commit as a snapshot of the files plus the name of the commit before it, its parent. The log is that chain, followed from the newest back to the first. Of all a commit holds, only the message says why, which is why it is worth a sentence.

Over the next few lessons you make small projects, one idea each. This first one, captures, finds the month in a screenshot's name. Screenshots on this PC land in `~/Pictures/Screenshots`; the names in this exercise are made up, so the code does not depend on any one naming scheme.

## example
A tiny project, saved in three commits. Its log tells how it was made:

```bash
git init -q -b main captures
cd captures
git config user.name "Ada"
git config user.email "ada@example.org"
echo 'from captures import month' > test_names.py
git add test_names.py
git commit -q -m "add tests"
echo 'month = "2026-11"' > captures.py
git add captures.py
git commit -q -m "add code"
echo "# captures" > README.md
git add README.md
git commit -q -m "add README"
git log --format=%s
```
```output
add README
add code
add tests
```

## exercise
Press Super+Enter: a terminal opens. Make the project and its repository:

```bash
mkdir -p ~/code/projects/captures && cd ~/code/projects/captures
git init -b main
git config user.name "Ada"
git config user.email "ada@example.org"
```

The test comes first. Type `nvim test_names.py`, press Enter, then `i`, and type:

```python
from captures import month

assert month("2026-11-24_0915.png") == "2026-11"
print("ok")
```

Press Esc, type `:wq` and press Enter. Run `python3 test_names.py`: `No module named 'captures'`. The test fails first, as it should. Commit it: `git add test_names.py`, then `git commit -m "add tests"`.

Now write `captures.py` the same way:

```python
def month(name):
    return name[:7]
```

`name[:7]` is the first seven characters of `name`. Run the test again: `ok`. Add `captures.py` and commit it as `add code`. Last, `README.md`: its first line is `# captures`, then an empty line, then one line that says what the project does. Add it and commit it as `add README`. Run `git log --reverse --format=%s`. Is it the story in order? Press `q` if a pager holds the list.

```answer
git log --reverse --format=%s prints, oldest first:
add tests
add code
add README

README.md holds:
# captures

Finds the month a screenshot was taken, from its name.

Each step was: write the file in nvim, git add FILE, git commit -m "MESSAGE".
A friend's project with one commit named "final" cannot show whether the test came before the code, and leaves no earlier step to go back to.
```

## quiz
```quiz
q: How many ideas does one commit hold?
a: One.
```
```quiz
q: Fill the gap: git ___ -m "add tests" saves what was added.
a: commit
```
```quiz
q: Which comes first in a project others can trust: the code, the tests or the README?
a: The tests.
```

## mistakes
- One huge commit named `final`: no one can tell what it changed, or go back to a step. Commit each idea on its own.
- A commit that holds a password or a key: it stays in the history even after you delete the file. Keep secrets out before you `git add`.
- A README written first and never changed: it describes code that no longer exists. Write it last, and change it with the code.

## next
Next: the bookshelf project and its README.
