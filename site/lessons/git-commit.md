---
id: git-commit
title: A commit, one idea
part: programming
order: 30
minutes: 15
needs: [git-why]
---
## idea
A commit takes two commands. `git add` chooses what goes in; `git commit` saves it, with a message.

```term commit message
one short sentence that says what a commit does, as an order: "add tests".
```

`git status --short` shows each file's state in two marks: the first for what `git add` has chosen, the second for changes not chosen yet. `??` means git sees the file but does not track it. After `git add`, `A` means it is added: it will go into the next commit. After the commit, status shows nothing: every file is saved as it is.

Choosing first matters. A commit should hold one idea, so its message can say it in one sentence. Two changes, two commits.

Git writes who made each commit. Tell it once, for every repository on this PC, with `git config --global user.name` and `git config --global user.email`. They go into `~/.gitconfig`. Any name and address work for practice.

`git log --oneline` lists the commits, newest first: a short code and the message for each.

The short code is the start of the commit's full name: forty characters, a to f and 0 to 9. Git computes it from the commit's files, message, author and time. Change one letter, and the name changes. That is how git knows a commit was never altered.

## example
Tell git your name once:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.org"
```

Then give a book list its first saved step:

```bash
cd ~/code/git
git init -q -b main shelf
cd shelf
echo "The Hobbit" > books.txt
git status --short
git add books.txt
git status --short
git commit -q -m "add the first book"
git log --format=%s
```

```output
?? books.txt
A  books.txt
add the first book
```

## exercise
First, guess: you make a file and run `git status --short` before and after `git add`. Which marks do you see each time? Try it in `~/code/git/try` with an empty file `a.txt`.

Then, in `~/code/git/proj`, write `hello.py` with one line, `print("hi")`. Commit it with the message `add hello`. Read what `git commit` prints, then list the history with `git log --oneline`.

Last, choose: you fixed a typo in `hello.py` and wrote a new file `notes.txt` about something else. One commit or two? Write the `git add` and `git commit` lines you would type, in order.

```hint
For the last part, ask whether one sentence can say both changes.
```

```answer
In try: touch a.txt, then git status --short shows ?? a.txt. After git add a.txt it shows A  a.txt.

In proj:

cd ~/code/git/proj
nvim hello.py            (write print("hi"), then :wq)
git add hello.py
git commit -m "add hello"

git prints, in square brackets, the branch, (root-commit) for the first commit and a short code, then the message, then a line about the file it saved. git log --oneline shows the code, (HEAD -> main) and add hello. HEAD -> main says you are on main.

Two commits, one idea each:

git add hello.py
git commit -m "fix a typo in hello"
git add notes.txt
git commit -m "add notes"
```

## quiz
```quiz
q: Which marks does `git status --short` show for a file git does not track?
a: `??`
```

```quiz
q: Which command chooses what goes into the next commit?
a: `git add`
```

```quiz
q: Which command lists each commit as its short code and message, one line each?
a: `git log --oneline`
```

## mistakes
- `git commit` before `git add`. Git says "nothing added to commit" and saves nothing. Add first.
- One commit for two changes. Its message cannot say both in one sentence. Add and commit them one at a time.
- A message like "stuff". In a month it tells you nothing. Say what the commit does.

## next
Next: a small project with a bug on purpose, where a trip's average speed comes out wrong.
