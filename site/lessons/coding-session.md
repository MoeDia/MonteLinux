---
id: coding-session
title: A coding session, start to finish
part: programming
order: 785
minutes: 20
needs: [nvim-daily-keys, tests-first, git-commit, fzf-fd-ripgrep, zoxide-eza-bat]
---

## idea
Coding well is mostly a habit: one small change at a time, each one proven before the next. This PC's tools fit that habit, and each does one part of it.

The loop:

1. **Go there.** `cd` jumps to a folder you have visited before by a piece of its name, thanks to zoxide. `ls` shows what is inside, folders first.
2. **Find.** In Neovim, `Space f` finds a file and `Space g` searches every file's text. In the terminal, `fd` finds names and `rg` finds words.
3. **Test first.** Write the test that says what the change should do, run it and watch it fail. A test that never failed proves nothing.
4. **Change.** Edit in Neovim. The language server marks mistakes as you type; `]d` jumps to the next one and `K` explains a name. In Lua and C, saving also formats the file; `:ConformInfo` shows what formats the file you have open.
5. **Run.** Run the test again in a second terminal beside the editor. Green before you go on.
6. **Look.** `git diff` shows exactly what changed, red out and green in, through delta.
7. **Keep.** `lg` opens lazygit: stage what belongs together and commit it with one sentence that says what the code now does.

```term loop
the same short cycle, again and again: test, change, run, look, keep
```

Two windows side by side are enough: Neovim on the left, a terminal on the right for running and for git. `Super+Return` opens the second terminal; Sway puts it beside the first.

When you forget a command, `tldr` and a name shows short examples, and `man` and a name the full manual.

## example
A short session in `~/code/test`, the folder from the lesson on tests. Open a terminal and type:

```bash
cd test
ls
git status --short
```

`cd test` lands in `~/code/test` from anywhere, because you have been there before. If git answers that this is not a repository, type `git init -b main` and commit the two files first, as in the lesson on commits.

Open Neovim in the left terminal:

```bash
nvim
```

```keys
Space f        type "total", Enter: total.py opens
Space g        type "def ": every function in the folder
]d             jump to the next problem the server found
K              what the name under the cursor is
:w             save
```

In the right terminal:

```bash
python3 test.py
git diff
lg
```

```output
ok
git diff shows your new lines in green, removed ones in red
lazygit opens with the changed files on the left
```

In lazygit, `Space` stages the file under the cursor, `c` asks for the commit message, `Enter` commits, and `q` leaves.

## exercise
Add a function `best(numbers)` to total.py that returns the largest number in the list. Follow the loop: the test first, see it fail, write the function, see the test pass, read the diff, commit.

```hint
In test.py, change the first line to `from total import total, best` and add `assert best([25, 40, 15]) == 40` above the print. Run it before best exists.
```

```answer
The first run stops with ImportError: cannot import name 'best' from 'total'. That is the failing test.

In total.py, add:
def best(numbers):
    return max(numbers)

Run python3 test.py: ok. git diff shows the new lines in green. In lazygit: Space on test.py and on total.py, c, the message "total.py finds the best day", Enter.
```

## quiz
```quiz
q: Why run a new test before writing the code?
a: To see it fail. A test that never failed may not test anything.
```

```quiz
q: Which key in Neovim searches the text of every file?
a: Space g
```

```quiz
q: What should a commit message say?
a: What the code now does, in one sentence.
```

## mistakes
- Changing many things before running anything: when it breaks, you cannot tell which change did it. Run the tests after each small change.
- Committing everything at once with `git add .`: unrelated changes end up in one commit. Stage in lazygit what belongs together.
- Ignoring the marks in the left column: they are the language server telling you about a problem now, before Python does later. Press `]d` and read them.

## next
Next you write Lua for Neovim itself, starting with options and keys.
