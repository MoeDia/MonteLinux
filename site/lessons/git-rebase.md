---
id: git-rebase
title: Replaying a branch on newer work
part: programming
order: 730
minutes: 15
needs: [git-branches, git-remote]
---
## idea
A branch `idea` began at commit `one`. Then `main` gained `two`. A merge would join the two lines with a commit of its own. A rebase instead lifts idea's commits and sets them down again after `two`.

```term rebase
replaying a branch's commits on top of another commit, so the history is one straight line.
```

`git rebase main`, typed on `idea`, does it. Afterwards the log reads idea, two, one: a single line, and `main` can fast-forward to `idea` with `git merge idea`.

The old `idea` commit is not edited. A commit's name comes from its content and its parent, so on a new parent it must be a new commit. Git makes a copy on top of `two`, and the branch name moves to the copy. The old one lingers a while in the reflog, git's list of where each branch stood, then goes.

```term history rewrite
replacing commits with new ones that have new names, as a rebase does; never do it to commits others already have.
```

Rebase only your own branch, before others take it. If a friend already has `idea`, the rebased copies and their commits no longer match. For a branch others have, bring `main` in with `git merge main` instead: it adds a commit and rewrites nothing.

When both sides changed the same line, a rebase stops with a conflict. Fix the file, `git add` it, then `git rebase --continue`. `git rebase --abort` puts everything back as it was before.

## example
A fresh repository where `main` moves on while `idea` is being written:

```bash
cd ~/code/git
git init -q -b main replay
cd replay
echo one > a.txt
git add a.txt
git commit -q -m "one"
git switch -q -c idea
echo idea > b.txt
git add b.txt
git commit -q -m "idea"
git switch -q main
echo two >> a.txt
git commit -q -am "two"
git switch -q idea
git rebase main
git log --format=%s
```

```output
Successfully rebased and updated refs/heads/idea.
idea
two
one
```

`git reflog -n 3` lists the last moves, the rebase among them.

## exercise
First, guess: in the example, before `git rebase main`, which commit stood on top of `git log` on `idea`? And after?

Then, in `~/code/git/proj`, make a branch `lamp` with one commit that adds `lamp.txt`. Go back to `main` and commit a new file `news.txt`. Go back to `lamp`, replay it on `main`, and look at the last two messages in the log. Then bring `lamp` into `main`.

Last, say why: a friend pulled your branch yesterday. Today you rebase it and push. What goes wrong for the friend, and which command was the safer way to bring `main` in?

```hint
The replayed commit goes after main's newest one.
```

```answer
Before: idea on top, then one; two was not on that line. After: idea, two, one.

git switch -c lamp
echo lamp > lamp.txt
git add lamp.txt
git commit -q -m "lamp"
git switch main
echo news > news.txt
git add news.txt
git commit -q -m "news"
git switch lamp
git rebase main
git log --format=%s -n 2      lamp, then news
git switch main
git merge lamp                Fast-forward

The friend's commits are the old copies, so their branch and yours no longer line up. git merge main would have added a commit and rewritten nothing.
```

## quiz
```quiz
q: Which command replays the branch you stand on after main?
a: `git rebase main`
```

```quiz
q: Does a rebase edit the old commits or make new ones?
a: It makes new ones, with new names.
```

```quiz
q: Which command carries on after you fix a conflict mid-rebase?
a: `git rebase --continue`
```

## mistakes
- Rebasing a branch others already have. Their copies no longer match yours. Merge instead.
- Typing `git rebase main` while standing on `main`. It has nothing to replay. Switch to your branch first.
- Stopping at a conflict. Git says a rebase is in progress. Fix the file, `git add` it, then `git rebase --continue`, or `git rebase --abort` to undo.

## next
Next, lazygit, which shows branches, diffs and commits in one screen.
