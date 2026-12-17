---
id: git-branches
title: A branch as a safe experiment
part: programming
order: 350
minutes: 15
needs: [git-log-diff]
---
## idea
A branch lets you try an idea without touching `main`. A good idea comes back in; a bad one is deleted, and `main` never saw it.

`git switch -c shout` makes a branch called `shout`, starting where you stand, and moves you onto it. Commits made there go on `shout` only. `git switch main` goes back: git puts main's files in your folder again. `git branch` lists the branches, with a star by yours. The prompt on this PC shows the branch you stand on.

```term merge
bringing the commits of one branch into the branch you stand on.
```

`git merge shout`, typed on `main`, brings shout's commits into `main`. If `main` had nothing new since `shout` began, git only moves `main` forward to shout's last commit. It says Fast-forward.

```term fast-forward
a merge where your branch had no new commits: git only moves it forward, with no commit of its own.
```

Had `main` moved on too, git would join the two lines in a merge commit of its own. When both changed the same line, it stops and asks you to choose: that is a conflict.

Once merged, a branch has done its work. `git branch -d shout` deletes it; the commits stay, on `main`. For a branch never merged, `-d` refuses: that keeps you from losing work by mistake.

A branch is only a name for one commit, its newest, kept in a small file in `.git`. Each new commit on the branch moves the name forward. Making one costs almost nothing, so make one for every idea.

## example
A new repository, an idea tried on its own branch, then brought into `main`:

```bash
cd ~/code/git
git init -q -b main lamp
cd lamp
echo 'print("hello")' > hello.py
git add hello.py
git commit -q -m "say hello"
git switch -q -c shout
echo 'print("HELLO")' > hello.py
git commit -q -am "shout"
git switch -q main
cat hello.py
git merge -q shout
git branch --show-current
cat hello.py
```

```output
print("hello")
main
print("HELLO")
```

The file that is the branch `main` holds its newest commit's full name:

```bash
cat .git/refs/heads/main
```

## exercise
First, in `~/code/git/try`, save what is there with `git commit -qam "two"`, so `a.txt` holds `two` on `main`. Now guess: on a new branch `idea`, you change it to `three` and commit. Then you switch back to `main`. What does `a.txt` hold? Try it.

Then, in `~/code/git/proj`, make a branch `shout`. In nvim, turn the greeting in `hello.py` into capitals (with the cursor on the word, `gUiw` does it). Commit, go back to `main`, look at the file, merge `shout`, look again, and delete the branch.

Last, two questions. You want to rename every variable in a project, and you are not sure it is a good idea: on `main`, or on a branch? And on `main` you type `git branch -d test` for a branch with two commits never merged: what does git do, and why is that kind?

```hint
`git switch` puts the files of the branch you go to in your folder.
```

```answer
In try: a.txt holds two again on main, what main last saved. three waits on idea.

In proj:

git switch -c shout          Switched to a new branch 'shout'
nvim hello.py                (gUiw on the word, then :wq)
git commit -am "shout"
git switch main
cat hello.py                 small letters again
git merge shout              Updating ..., Fast-forward
cat hello.py                 capitals
git branch -d shout          Deleted branch shout

The renaming goes on a branch, so a failed idea is one git branch -d away and main stays clean. git branch -d test refuses: the branch is not fully merged, and deleting it would lose two commits.
```

## quiz
```quiz
q: Which command makes a branch called `idea` and moves onto it?
a: `git switch -c idea`
```

```quiz
q: Which word does git print when a merge only moves the branch forward?
a: Fast-forward
```

```quiz
q: Which command deletes the merged branch `idea`?
a: `git branch -d idea`
```

## mistakes
- Trying a risky idea on `main`. When it fails there is nothing clean to go back to. Make a branch first.
- Forgetting which branch you are on. Look at the prompt, or the first line of `git status`.
- Forcing a delete with `git branch -D`. It throws away commits never merged. Use `-d`, and read why it refuses.

## next
Next, a remote: a second copy of the repository, kept somewhere else.
