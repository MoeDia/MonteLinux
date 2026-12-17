---
id: git-why
title: Why history is kept
part: programming
order: 320
minutes: 15
needs: [bash-first-script]
---
## idea
A file on its own holds only its latest version. Break your notes on Tuesday, and Monday's good copy is gone.

Git is a program that keeps the history of a folder. Each step you save is called a commit. Git keeps every commit, so you can look back, compare two steps, and return to one.

```term commit
one saved step of a project: its files as they were, a message, who made it and when.
```

```term repository
a folder whose history git keeps, in a hidden folder named `.git` inside it.
```

`git init` makes the `.git` folder. `-b main` names the first line of history main. Git calls a line of history a branch.

```term branch
a line of history in a repository; `main` is the first.
```

`-q` keeps git quiet. `git -C notes status` runs git as if you were inside `notes`.

A new repository is an empty notebook: git records nothing until you ask. Inside a repository, the prompt on this PC shows the branch name in grey after the folder name.

`.git` holds everything git knows. Its `objects` folder keeps the saved files, `refs` names the lines of history, and `HEAD` says which line you are on. Never edit them by hand: git does that. Delete `.git` and the files stay, but the whole history is gone.

## example
Open a terminal with `Super+Return`. Make a practice folder, and in it a new repository called `notes`:

```bash
mkdir -p ~/code/git && cd ~/code/git
git init -q -b main notes
git -C notes status
```

```output
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

Look inside the hidden folder:

```bash
ls notes/.git
```

Among the names are `HEAD`, `objects` and `refs`.

## exercise
First, guess: a name that starts with a dot is hidden, and `ls -a` lists hidden names too. In a new repository, what does `ls` show, and what does `ls -a` show? In `~/code/git`, make a repository `try` and look.

Then make a folder `proj` in `~/code/git`, go into it, and make it a repository with `main` as its first branch. Ask git for its status, and look at the prompt.

Last, think it through: you delete the `.git` folder of a repository and keep its other files. What is lost, and what stays? Which is safer to delete by mistake, `notes.txt` or `.git`?

```hint
Where does git keep the commits: in your files, or in `.git`?
```

```answer
cd ~/code/git
git init -q -b main try
ls try          shows nothing
ls -a try       shows . .. .git

mkdir proj
cd proj
git init -b main
git status      On branch main, No commits yet

The prompt now shows main after the folder name.

Without .git the files stay, but the whole history is lost. notes.txt can come back from a commit; a lost .git cannot come back from anywhere on this PC, as there are no backups. So .git is the dangerous one.
```

## quiz
```quiz
q: Which command makes a folder into a repository?
a: `git init`
```

```quiz
q: Name the hidden folder that holds a repository's history.
a: `.git`
```

```quiz
q: Which command lists a folder's names, hidden ones too?
a: `ls -a`
```

## mistakes
- Running `git init` in your home folder. The whole home becomes one repository, and every folder in it shows a branch. Run `git init` only in a project folder; if it happened, ask before deleting anything.
- Deleting `.git` to start over. The history goes with it.
- Expecting git to save by itself. Nothing is kept until you commit.

## next
Next, your first commit: choose what goes in, then save it with a message.
