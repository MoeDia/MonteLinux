---
id: zoxide-eza-bat
title: cd, ls and cat, a little smarter
part: system
order: 280
minutes: 12
needs: [fzf-fd-ripgrep]
---

## idea
Three commands you type every day work a little better on this PC. You type the old names; newer tools answer.

```term zoxide
a tool that remembers the folders you visit and jumps to the best match for a word you type
```

```term eza
a file lister: like the classic `ls`, with folders first, colours and readable sizes
```

```term bat
a file reader: like the classic `cat`, with colours and line numbers
```

**cd is zoxide.** `~/.bashrc` starts zoxide with `--cmd cd`, so `cd` itself learns. A real path works as always: `cd ~/Documents`. A word that is not a folder here becomes a search: `cd docu` jumps to the folder you visit most whose own name contains `docu`, in capitals or not. `cd -` goes back to the folder before. `cdi` opens an fzf list of every folder zoxide knows, to pick by hand. zoxide only knows folders you have visited once.

**ls is eza.** Four short names are set in `~/.bashrc`:

- `ls`: names, folders first.
- `ll`: one per line, with sizes, dates and git state.
- `la`: the same, with hidden files too.
- `tree`: a tree two levels deep.

**cat is bat.** `cat file` prints the file in colour, with line numbers and a header, and never stops to page. `bat file` does the same in a pager: scroll, then press `q`. When you pipe bat into another command, it prints plain text, so pipes still work.

Manual pages are shown through bat too, which is why `man` has colours.

## example
Teach zoxide a folder, leave, and jump back by a part of its name.

```bash
cd ~/Documents
cd /
cd docu
pwd
```

```output
/home/you/Documents
```

`you` stands for your user name. zoxide matched `docu` to the folder you just visited.

## exercise
Visit `~/try/notes` (from the previous lesson) once with its full path. Then go to `/tmp`, and get back to it by typing only one short word. Once there, list it with sizes and dates, and print `todo.txt` with line numbers.

```hint
The word only has to match part of the folder's own name. Look at the four `ls` names above for the one with sizes.
```

```answer
cd ~/try/notes
cd /tmp
cd notes
ll
cat todo.txt

`cd notes` lands in ~/try/notes because zoxide has seen it. `ll` shows the two files with size and date. `cat` (bat) prints "buy rice" and "call home" with 1 and 2 beside them.
```

## quiz
```quiz
q: You type `cd music` and there is no folder called music where you are. What happens?
a: zoxide jumps to the folder you visit most whose own name contains "music", if it knows one.
```

```quiz
q: Which command shows hidden files too, one per line?
a: la
```

```quiz
q: Which command lets you pick a remembered folder from a list?
a: cdi
```

## mistakes
- Expecting zoxide to find a folder you have never opened: it does not know it yet. Visit it once with its full path.
- Typing a very short word such as `cd n`: it may match a folder you did not mean. Look at the prompt, which shows the folder's name, after you jump.
- Reading a long file with `cat` and losing the top: `cat` never pages. Use `bat file` and scroll, then `q`.

## next
Next you look at what Void is and where its files live.
