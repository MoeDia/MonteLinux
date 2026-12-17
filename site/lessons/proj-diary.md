---
id: proj-diary
title: Project: a diary on a branch
part: programming
order: 310
minutes: 25
needs: [nvim-moves]
---
## idea
Nothing new today. You build one small thing from what you know: a diary kept in git. Each day goes in on a branch of its own, comes into main, and main is sent to a second copy.

Build it in four pieces and look after each one.

- The first day on main, saved as a commit.
- A branch for the second day, with a diff read before the commit.
- The merge: main takes the day in.
- A remote: a second copy that holds the whole history.

The pieces fit in one line. A commit keeps a step. `git diff` shows what changed before you save it. A branch keeps an experiment away from main, and a merge takes it in. Because main had nothing new of its own, the merge only moves main forward: git calls that a fast-forward.

```term fast-forward
a merge where main had no new commits, so git only moves main up to the branch
```

On this PC `git diff` goes through delta: new lines are green, with their line numbers. `git --no-pager diff` shows git's own plain form, where a new line starts with `+`.

In the editor, o and dd are the same habit as the commits: small steps, one at a time.

## example
A branch holds a day that main has not seen yet. The merge brings it in, and the log lists both days.

```bash
mkdir -p ~/code/git && cd ~/code/git
git init -q -b main d
cd d
git config user.name "Ada"
git config user.email "ada@example.org"
echo "monday: quiet" > diary.txt
git add diary.txt
git commit -q -m "add diary"
git switch -q -c tuesday
echo "tuesday: rain" >> diary.txt
git commit -q -am "add tuesday"
git switch -q main
git merge -q tuesday
git log --format=%s
```
```output
add tuesday
add diary
```

## exercise
Build the diary in the four pieces.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/git/diary && cd ~/code/git/diary` and press Enter, then `git init`. If git later asks who you are, run `git config user.name "Ada"` and `git config user.email "ada@example.org"` here.

Piece 1: `nvim diary.txt`, press i, type `monday: quiet`, press Esc, type `:wq`. Then `git add diary.txt` and `git commit -m "add diary"`.

Piece 2: `git switch -c tuesday`. Open diary.txt in nvim, press G, then o, type `tuesday: rain`, Esc, `:wq`. Run `git diff` and read it; press q if it waits. Then `git commit -a -m "add tuesday"`.

Piece 3: `git switch main`, then `cat diary.txt`: one line. `git merge tuesday`, then `cat diary.txt` again.

Piece 4: `git init --bare ../diary.git`, then `git remote add origin ../diary.git`, then `git push -u origin main`.

Last, check the copy: `git -C ../diary.git log --oneline main`.

```hint
Always `git switch main` before the merge: a merge brings the other branch into the one you stand on.
```

```answer
Piece 2: the diff shows tuesday: rain as a new line (green in delta, with + in front in git's plain form); monday: quiet is shown unchanged, without a sign.

Piece 3: before the merge, main's diary.txt has one line. git merge tuesday says Fast-forward, and then the file has two: monday: quiet and tuesday: rain.

Piece 4: the push sends main to ../diary.git. git -C ../diary.git log --oneline main lists two commits: add tuesday on top, add diary below.

To put tuesday's line above monday's in nvim: with the cursor on tuesday's line, dd then P.
```

## quiz
```quiz
q: What does git merge say when main has nothing new of its own?
a: Fast-forward
```
```quiz
q: Which command shows what you changed and have not yet added?
a: git diff
```
```quiz
q: What does the -u in git push -u origin main remember?
a: That main goes to origin's main, so a plain git push works from then on.
```

## mistakes
- Merging while still on the branch: git says Already up to date and nothing changes. `git switch main` first.
- Writing the line in nvim and leaving with `:q!`: the line is thrown away and the diff is empty. Leave with `:wq`.
- A plain `git push` before the first `-u` push: git does not know where to send main. Push once with `-u origin main`.

## next
Next: tests first, writing down what a program must do before it does it.
