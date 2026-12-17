---
id: files-and-paths
title: Paths name places
part: system
order: 190
minutes: 12
needs: [terminal-first-steps]
---

## idea
Every file and folder on this PC hangs in one tree. Its top is a folder named only `/`. There are no drive letters: a second disk or a USB stick shows up as one more folder somewhere in the tree.

```term path
the folder names on the way to a file or folder, joined by /, such as Pictures/Screenshots
```

```term absolute path
a path that starts with /, at the top of the tree; it names the same place from anywhere
```

```term working folder
the folder the shell is in now; pwd prints it, and the prompt shows its last name
```

```term relative path
a path with no / in front; it starts in the working folder
```

So `/home/you/Pictures/Screenshots` is absolute: it works wherever you are. `Pictures/Screenshots` is relative: it works only from your home.

Three short names help. `~` is your home: bash turns it into `/home/` and your name before the command runs, so `~/Pictures` is absolute too. `..` is the folder above the one you are in. `.` is the folder you are in.

Paths use `/`, never `\`. Names can hold spaces, but then the shell splits them into two words; put the name in quotes, `"My Notes"`, or let `Tab` finish it for you.

One thing is special on this PC: `cd` also remembers the folders you visit and can jump back to them by a part of their name. A later lesson shows that. Every other command, such as `ls`, has no memory: a relative path for it always starts where you are.

## example
Walk down the tree and back up.

```keys
cd /usr/share  Enter     from the very top: the prompt reads share ❯
pwd  Enter               /usr/share
cd ..  Enter             one folder up: the prompt reads usr ❯
cd ~/Pictures  Enter     home, then Pictures, in one step
ls ..  Enter             the folder above Pictures: your home's folders
```
```output
share ❯ pwd
/usr/share
share ❯ cd ..
usr ❯ cd ~/Pictures
Pictures ❯
```

## exercise
Start at home with `cd`. Using relative paths only, go into `Pictures`, then from there into `Music` in two steps or one. Print where you are. Then predict: from `/`, what does `cd ..` do? Try it and print where you are.

```hint
From Pictures, Music is next door: one folder up, then down into Music.
```

```answer
cd
cd Pictures
cd ../Music        up to your home, then into Music
pwd                /home/you/Music
cd /
cd ..
pwd                /   (the top has nothing above it, so you stay there)
```

## quiz
```quiz
q: Is ~/Downloads an absolute or a relative path?
a: Absolute: bash turns ~ into /home/you first.
```
```quiz
q: Which two characters name the folder above?
a: ..
```
```quiz
q: You are in /home/you/Music. Where does ls ../Pictures look?
a: In /home/you/Pictures.
```

## mistakes
- Typing `cd..` with no space: bash looks for a program named `cd..` and finds none. Put a space: `cd ..`.
- Mixing up `/` and `~`: `/` is the top of the whole tree, `~` is only your home.
- Typing a name with a space bare, like `ls My Notes`: `ls` looks for two things, `My` and `Notes`. Quote it, `ls "My Notes"`, or use `Tab`.

## next
Next you see what your home folder holds, and which folders the desktop uses for screenshots, recordings and music.
