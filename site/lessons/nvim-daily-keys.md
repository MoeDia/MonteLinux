---
id: nvim-daily-keys
title: The daily keys, Space and a letter
part: programming
order: 330
minutes: 20
needs: [nvim-use-cases]
---
## idea
Most daily jobs in Neovim are a short key or two. Some come from this PC's config, many are built into Neovim itself.

```keys
Space f    find a file
Space g    search the text of every file
Space b    switch between open files
```

Code keys work when a language server runs for the file. The config turns on servers for Python, C, Rust, Lua and Bash, if they are installed.

```term language server
a program that reads your code as you type, and tells Neovim about names, errors and fixes
```

```keys
grn        rename the name under the cursor everywhere
gra        offer a fix or action for this spot
grr        list every place that uses this name
gO         list this file's functions and names
K          show what the name under the cursor is
]d         jump to the next problem
[d         jump to the previous problem
Ctrl+W d   show the problem on this line in a small window
```

Windows are built in: Ctrl+W v splits to the right, Ctrl+W s below, Ctrl+W h j k l move left, down, up, right, Ctrl+W q closes one.

Completion appears as you type: Ctrl+N and Ctrl+P choose, Ctrl+Y accepts, Ctrl+E hides it. Brackets and quotes close themselves. `saiw)` puts brackets around the word under the cursor; `sd)` takes them off again.

Git: the left column marks changed lines. For commits, type `lg` in a terminal: lazygit.

Undo survives closing the file. The config sets `undofile`, so the history is kept in `~/.local/state/nvim/undo`.

## example
Undo that outlives Neovim. A file says one. Neovim adds a line two, saves and ends. A second Neovim presses u and saves: the line two is gone. `--clean` leaves your config out, so the example turns `undofile` on by hand.

```bash
cd "$(mktemp -d)"
printf 'one\n' > u.txt
nvim --clean -n --headless --cmd 'set undofile undodir=.' +'normal! otwo' +'wq' u.txt 2>/dev/null
nvim --clean -n --headless --cmd 'set undofile undodir=.' +'normal! u' +'wq' u.txt 2>/dev/null
cat u.txt
```
```output
one
```

## exercise
Undo a change after closing and reopening the file, then work with two windows.

Press Super+Enter: a terminal opens. Type `cd ~/code/nvim` and press Enter. Type `nvim undo.txt` and press Enter. Press i, type one, press Esc, type `:wq` and press Enter. Open it again with `nvim undo.txt`. Press o, type two, press Esc, type `:wq` and press Enter. Open it a third time and press u. Type `:wq`, then `cat undo.txt`.

Predict before the second part: with undo.txt open, you press Ctrl+W v. How many windows show the file, and which keys move the cursor to the right one? Open it, try Ctrl+W v, Ctrl+W h and Ctrl+W l, then Ctrl+W q. Leave with `:qa`.

```hint
One u undoes one change. The line two was the last change.
```

```answer
After one u the line two is gone, though you closed the file in between. cat undo.txt shows: one. A second u would undo your first line too.

Ctrl+W v shows the same file in two windows, side by side; the new one opens on the right, because the config sets splitright. Ctrl+W l moves to the right window, Ctrl+W h back to the left. Ctrl+W q closes the window you are in, and :qa leaves all of them.
```

## quiz
```quiz
q: Which keys rename a name everywhere, with a language server running?
a: grn
```
```quiz
q: Which keys split the window to the right?
a: Ctrl+W v
```
```quiz
q: Which keys jump to the next problem in the file?
a: ]d
```

## mistakes
- Pressing Space in insert mode: it types a space. Press Esc first.
- Trying grn in a plain text file: no language server runs for it, so nothing happens. Code keys work in code files.
- Pressing u too many times: each u undoes one more change, even changes from last week. Ctrl+R redoes.

## next
Next: keeping a key in a file that only you can read.
