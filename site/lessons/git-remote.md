---
id: git-remote
title: Sharing a repository, with a key
part: programming
order: 70
minutes: 15
needs: [git-branches]
---
## idea
A remote is a second copy of your repository, somewhere else: on a server, or on another disk. If your disk dies, the history lives on.

```term remote
another copy of a repository that yours sends commits to and fetches them from; usually on a server.
```

`git remote add origin ../remote.git` gives the copy a short name. `origin` is the usual first name. `git remote -v` lists the names and where each points.

```term push
sending your new commits to a remote, so its branch has them too.
```

`git push -u origin main` sends main's commits to `origin`. `-u` also remembers the pair: after it, a plain `git push` or `git pull` knows where to go. `git pull` is the other way: it fetches new commits from the remote and merges them into your branch. A remote made with `git init --bare` holds only the history, no files to edit.

Here the remote is a folder on this PC, so it works offline. A real server differs only in its address, such as `git@host:you/proj.git`, and in proving who you are. Over ssh it asks for no account password: it checks a key pair.

```term private key
the half of a key pair that stays on your machine and proves you are you; never shared, with anyone.
```

```term public key
the half of a key pair you hand out, in the file ending `.pub`; it can check a proof, never make one.
```

The public key goes to the server once. Then on each push, ssh proves you hold the private key, without sending it. A passphrase, if you set one, guards the key itself. Anyone with your private key is you: it never goes in a repository, a chat or a note.

## example
Make an empty bare repository next to `proj`, and push to it:

```bash
cd ~/code/git
git init -q --bare -b main remote.git
cd proj
git remote add origin ../remote.git
git push -q -u origin main
git rev-parse --abbrev-ref main@{upstream}
```

```output
origin/main
```

`main` now follows `origin/main`, the remote's main. Ask the remote for its newest commit:

```bash
git -C ../remote.git log --oneline -n 1
```

It shows your newest commit, the same code and message as in `proj`.

A key pair, made in a throw-away folder, to see its two files. `-N ""` means no passphrase, fine only for this look:

```bash
cd "$(mktemp -d)" && ssh-keygen -q -t ed25519 -N "" -C test -f key && ls && cat key.pub
```

```output
key  key.pub
ssh-ed25519 AAAA... test
```

The long middle part of the last line differs every time.

## exercise
First, guess: you commit twice and never push. Your disk dies. How many of those commits does the remote have?

Then, in `~/code/git/try`, do the same as the example with a second bare repository, `try-remote.git`: add it as `origin`, check with `git remote -v`, push `main` with `-u`, and read `git status`. Did anything ask for a password?

Last, choose and say why. A website asks you to paste a key, and you have two files: `id_ed25519` and `id_ed25519.pub`. Which one goes in? A friend keeps the other file in their project's repository, "so it is backed up". What can anyone who clones that repository do?

```hint
Read the two key boxes again: which half is for handing out?
```

```answer
None: only pushed commits are on the remote.

cd ~/code/git
git init --bare -b main try-remote.git
cd try
git remote add origin ../try-remote.git
git remote -v                 origin twice, for fetch and for push
git push -u origin main       * [new branch] main -> main, and a line that main now tracks origin/main
git status                    Your branch is up to date with 'origin/main'.

Nothing asked for a password: the remote is a folder on this PC.

id_ed25519.pub goes in. Anyone who clones the friend's repository holds the private key, so servers take them for the friend: they can push, delete and read whatever the key opens. The key must be replaced at once: make a new pair and remove the old public key from every server.
```

## quiz
```quiz
q: Which command sends main's commits to `origin` and remembers the pair?
a: `git push -u origin main`
```

```quiz
q: Which file of a key pair goes to the server, by its ending?
a: The one ending `.pub`.
```

```quiz
q: Which command lists a repository's remotes and where each points?
a: `git remote -v`
```

## mistakes
- Thinking a commit is on the server before `git push`. It is only on your disk until you push.
- Pasting the file without `.pub` into a website. That is the private key. Make a new pair and use the `.pub` file.
- Typing your account password for a push over ssh. The key pair is the proof; check that your public key is on the server.

## next
Next: how to open Neovim and leave it, so you are never stuck in the editor.
