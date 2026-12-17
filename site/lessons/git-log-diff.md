---
id: git-log-diff
title: Reading what changed
part: programming
order: 340
minutes: 15
needs: [git-commit]
---
## idea
`git diff` shows what you changed and have not chosen with `git add` yet. `git log` shows the commits already made.

```term diff
the lines that differ between two versions of a file: `-` for a line taken out, `+` for one put in.
```

Read a plain diff from the top. `--- a/hello.py` is the file as last committed; `+++ b/hello.py` is the file now. Skip the `index` line.

```term hunk
one block of a diff: an `@@` line with where it starts, then its lines.
```

`@@ -1 +1 @@` says: line 1 before, line 1 after. A changed line shows twice: once with a minus, the old one, once with a plus, the new one. An unmarked line did not change: it shows where you are.

On this PC, git shows diffs through delta, a program that makes them easier to read. It draws the file name as a header, numbers the lines, and colours taken-out lines red and put-in lines green. Red only means taken out, not wrong. When a diff or log is longer than the screen, it opens page by page: Space for the next page, `q` to leave. `git --no-pager diff` prints the plain form.

`git commit -a` adds every changed file git already tracks, then commits. It skips new files: those still need `git add`.

Read the diff before every `git add`. After it, `git diff --staged` shows what the commit will hold. It is the cheapest review you will get, and it catches the stray print you forgot.

## example
In the `proj` repository from the last lesson, change one line and look:

```bash
cd ~/code/git/proj
echo 'print("hello")' > hello.py
git --no-pager diff
```

```output
diff --git a/hello.py b/hello.py
index b80e322..11b15b1 100644
--- a/hello.py
+++ b/hello.py
@@ -1 +1 @@
-print("hi")
+print("hello")
```

The two codes on the `index` line may differ on your PC. Now the same through delta, then commit and list the history:

```bash
git diff
git commit -q -am "say hello in full"
git log --format=%s
```

```output
say hello in full
add hello
```

`git show --stat` shows the newest commit's author, date and message, and which files it changed by how many lines.

## exercise
First, guess: in `~/code/git/try`, `a.txt` holds one line, `one`, committed. You write `two` over it. How many lines does the diff mark, and with which signs? Make it happen and check.

Then, in `~/code/git/proj`, open `hello.py` in nvim and change `hello` to `hello there`. Read the diff, commit with `-am` and a fitting message, and look at `git diff` again and at `git log --oneline`.

Last, find the bug. A friend's diff reads `-total = 0` and `+total = 1`, then `-print(total)` and `+print(totl)`. They commit it as "start the total at one". What else did they change, and what does it break?

```hint
Read each minus line against the plus line under it, letter by letter.
```

```answer
In try:

cd ~/code/git/try
echo one > a.txt
git add a.txt
git commit -q -m "add a"
echo two > a.txt
git diff

Two lines are marked: -one and +two.

In proj, after the edit, git diff shows hello taken out and hello there put in. Then:

git commit -am "say hello there"
git diff                 shows nothing: all is saved
git log --oneline        three commits, the newest on top

The friend also changed print(total) to print(totl), a typo. Python stops with NameError: name 'totl' is not defined. The diff showed it before the commit.
```

## quiz
```quiz
q: Which command shows what changed since the last commit, not yet added?
a: `git diff`
```

```quiz
q: Which sign marks a line put in, in a diff?
a: `+`
```

```quiz
q: Which key leaves git's page by page view?
a: `q`
```

## mistakes
- Committing without reading the diff. The stray print goes into the history. Run `git diff` before every `git add`.
- `git commit -a` on a new file. It is not tracked yet, so it is left out. `git add` it first.
- Taking the red lines for errors. Red only means taken out.

## next
Next, a branch: a safe place to try something without touching `main`.
