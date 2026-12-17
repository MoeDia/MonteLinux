---
id: proj-bookshelf
title: The bookshelf project and its README
part: programming
order: 1390
minutes: 25
needs: [proj-captures]
---
## idea
A README answers three questions in order: what is this, how do I run it, how do I know it works.

It is often the first file a visitor opens, and code-hosting sites show it on the project's own page. It is written in Markdown.

```term Markdown
plain text with light marks: # starts a heading, four spaces in front make a line code
```

The first line is the project's name, and one sentence under it says what the project does. Under `Run:` stands the command that starts it. Under `Tests:` stands the command that proves it.

Each command stands on a line of its own, with four spaces in front. So a visitor can copy it, and a program can find it.

Those commands must be true. A visitor types them as they stand. If the first one fails, nothing else in the project is believed. So a README is tested like code: take its commands out and run them. Markdown was made to be read as it is, so a README needs no program to make sense; `grep` only looks at how each line begins.

## example
A README for a tiny project, and two ways to read it: its name, then its commands. Save this as `README.md`:

```text
# bookshelf

Counts the books on your shelf.

Run:

    python3 app.py

Tests:

    python3 test_shelf.py
```

```bash
head -n 1 README.md
grep '^    ' README.md
```
```output
# bookshelf
    python3 app.py
    python3 test_shelf.py
```

## exercise
Press Super+Enter: a terminal opens. Make the project:

```bash
mkdir -p ~/code/projects/bookshelf && cd ~/code/projects/bookshelf
git init -b main
git config user.name "Ada"
git config user.email "ada@example.org"
```

The test first. Write `test_shelf.py` with nvim:

```python
from shelf import pages

assert pages([310, 96]) == 406
print("ok")
```

Add it and commit it as `add tests`. Then write `shelf.py`:

```python
def pages(books):
    return sum(books)
```

And `app.py`:

```python
from shelf import pages

print(pages([310, 96, 224]), "pages")
```

Add both and commit them as `add code`. Last, write `README.md`, shaped like the example's: the same name line, `Run:`, `Tests:` and two commands, the sentence in your own words. Add it and commit it as `add README`. Then let the README's commands run themselves; the pipe hands them to bash:

```bash
grep '^    ' README.md | bash
```

Then think, change nothing: a friend renames `app.py` to `main.py` and commits it, with no word in the README. Who finds out, and when?

```hint
Four spaces stand between the two marks of grep '^    '. If nothing prints, check the spaces in front of each command in README.md.
```

```answer
grep '^    ' README.md | bash prints:
630 pages
ok

README.md:
# bookshelf

Adds up the pages of your books.

Run:

    python3 app.py

Tests:

    python3 test_shelf.py

Each file goes in with git add FILE, then git commit -m "MESSAGE": add tests, add code, add README.

The rename: the next visitor finds out, on the first command they type. Running grep '^    ' README.md | bash after the rename would have told the friend first: No such file or directory.
```

## quiz
```quiz
q: Which question does a README answer first?
a: What is this.
```
```quiz
q: In Markdown, which sign starts a heading?
a: #
```
```quiz
q: How many spaces in front of a line make it code in Markdown?
a: Four.
```

## mistakes
- A README that starts with how it was built: a visitor wants to know what it is. Put the name and one sentence first.
- A command that only works on your PC, such as a path in your own home folder: it fails for everyone else. Write commands that run from the project's folder.
- A file renamed in the code and not in the README: the first command a visitor types fails. Run the README's commands after every rename.

## next
Next: the site project and its licence.
