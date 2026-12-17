---
id: fzf-fd-ripgrep
title: Find a file, a word, a name
part: system
order: 270
minutes: 13
needs: [bash-moves]
---

## idea
Three small tools find things for you. Each does one job.

```term fd
finds files and folders by a part of their name, in the folder you are in and below
```

```term ripgrep
the command `rg`: finds a word inside files and prints the file, the line number and the line
```

```term fzf
a list you narrow by typing; the letters you type only have to appear in order
```

Use `fd` when you remember part of a name: `fd invoice` finds `invoice-march.pdf` anywhere below you. It skips hidden files unless you add `-H`.

Use `rg` when you remember a word inside: `rg rice` finds every line that says rice. Add `-l` to get only the file names, and `-n` for line numbers.

Use `fzf` when you want to pick from a list by hand. Anything that prints lines can feed it. On this PC, `fzf` on its own lists your files through `fd` (the setting is `FZF_DEFAULT_COMMAND` in `~/.bashrc`).

fzf also gives Bash three keys:

- `Ctrl+T` opens a list of files and folders below you. The one you pick is typed into the command line.
- `Alt+C` opens a list of folders. The one you pick becomes your folder.
- `Ctrl+R` searches your command history in the same kind of list.

Both `fd` and `rg` skip what a project's `.gitignore` file lists, such as build folders. That is one reason they are fast.

## example
Make three small files in a practice folder, then ask each tool.

```bash
mkdir -p ~/try/notes ~/try/books && cd ~/try
printf 'buy rice\ncall home\n' > notes/todo.txt
printf 'read chapter 3\nbuy tea\n' > notes/study.txt
printf 'chess book\n' > books/chess.txt
fd txt | sort
rg --no-heading --sort path -n buy
printf 'notes/todo.txt\nnotes/study.txt\nbooks/chess.txt\n' | fzf -f stud
```

```output
books/chess.txt
notes/study.txt
notes/todo.txt
notes/study.txt:2:buy tea
notes/todo.txt:1:buy rice
notes/study.txt
```

`fzf -f stud` filters without opening a window, so you can see what it would pick.

## exercise
Stay in `~/try`. Type `bat ` (with a space), then press `Ctrl+T`. Pick `chess.txt` by typing a few letters and pressing `Enter`, then press `Enter` again. Next, find every file below `~/try` that holds the word `tea`, printing only the file names.

```hint
A word inside files is a job for `rg`. One option prints names only.
```

```answer
Ctrl+T puts the chosen path on the line, so the command becomes `bat books/chess.txt`, and bat shows the file.

For the word:

rg -l tea

It prints notes/study.txt.
```

## quiz
```quiz
q: You remember a file is called something like "invoice". Which tool do you use?
a: fd, for example `fd invoice`.
```

```quiz
q: Which rg option prints only the names of the files that match?
a: -l
```

```quiz
q: Which key opens fzf's list of folders and moves you into the one you pick?
a: Alt+C
```

## mistakes
- Searching for a file name with `rg`: it looks inside files, not at names. Use `fd` for names.
- Expecting `fd` to show hidden files such as `.bashrc`: it skips them. Add `-H`.
- Piping into `rg` and expecting it to search your files: with a pipe it reads what was piped in. Give it a folder, or drop the pipe.

## next
Next you meet three more small tools that replace old ones: zoxide, eza and bat.
