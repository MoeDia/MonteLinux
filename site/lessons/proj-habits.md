---
id: proj-habits
title: The habit tracker and its .gitignore
part: programming
order: 1410
minutes: 25
needs: [proj-site]
---
## idea
A `.gitignore` lists what git must not record: private files, caches, secrets. Each line is a pattern for names.

```term .gitignore
a file of patterns, one a line; git leaves out the untracked files whose names match
```

A name alone, like `habits.json`, matches that name anywhere below. A slash at the end, like `__pycache__/`, matches folders only. A star stands for any letters: `*.log` is every name that ends in `.log`. A line that starts with `#` is a note for people.

What goes in? Three kinds of files.

Files a program makes again by itself. Python keeps bytecode in `__pycache__`; a compiler makes a program.

Files that are yours alone, such as the habits you ticked.

Files that hold a secret, such as a key. Those belong outside the project too.

The `.gitignore` itself is committed, so the next person has it. Make it the first commit: it only speaks for files git does not track yet. A file already committed stays tracked, whatever the list says.

## example
A folder with three things git does not track, before and after a `.gitignore`:

```bash
git init -q -b main habits
cd habits
mkdir __pycache__
touch __pycache__/habits.pyc habits.py habits.json
git status --short
printf '__pycache__/\nhabits.json\n' > .gitignore
echo "with a .gitignore"
git status --short
```
```output
?? __pycache__/
?? habits.json
?? habits.py
with a .gitignore
?? .gitignore
?? habits.py
```

## exercise
Press Super+Enter: a terminal opens. Make the project, and a file that stands for the days you ticked:

```bash
mkdir -p ~/code/projects/habits && cd ~/code/projects/habits
git init -b main
git config user.name "Ada"
git config user.email "ada@example.org"
touch habits.json
git status --short
```

Write `.gitignore` with nvim: two lines, `__pycache__/` and `habits.json`. Run `git status --short`: `habits.json` is gone from the list. Add `.gitignore` and commit it as `add .gitignore`. Then write `test_habits.py`; `x` is a day done, a dot a day missed:

```python
from habits import streak

assert streak("xx.xxx") == 3
assert streak("xx.") == 0
print("ok")
```

Add it and commit it as `add tests`. Then write `habits.py`:

```python
def streak(days):
    return len(days.split(".")[-1])
```

Run `python3 test_habits.py`: `ok`. Python made `__pycache__` as it loaded `habits.py`; `ls` shows it. Add `habits.py` and commit it as `add code`. Write a `README.md` as in the bookshelf project, with `python3 test_habits.py` under Tests. Commit it as `add README`. Run `git status --short`: nothing.

Then think, change nothing: a friend commits `key.txt`, then writes `key.txt` into `.gitignore` and commits again. Does git still track `key.txt`? Can a stranger with a copy of the project read the key?

```hint
days.split(".") cuts the text at each dot; [-1] is the last piece. For the friend: which files does .gitignore speak for?
```

```answer
The first git status --short shows: ?? habits.json

git ls-files lists what git tracks, and the private file and the cache are not in it:
.gitignore
README.md
habits.py
test_habits.py

The friend: git still tracks key.txt, because it was committed first. git rm --cached key.txt stops that and keeps the file. But the first commit still holds the key, so any copy of the project can read it. The key itself must be changed.
```

## quiz
```quiz
q: What do you call a file of name patterns that git leaves out?
a: .gitignore
```
```quiz
q: Does .gitignore hide a file that is already committed?
a: No.
```
```quiz
q: What does a slash at the end of a pattern match?
a: Folders only.
```

## mistakes
- Writing `.gitignore` after the first commit: what is tracked stays tracked. Commit the `.gitignore` first.
- A secret kept in the project and hidden by `.gitignore`: one `git add -f`, and it is out. Keep secrets outside the project folder.
- Leaving `.gitignore` itself untracked: the next person has no list. Commit it like any other file.

## next
Next: the snake game and `make test`.
