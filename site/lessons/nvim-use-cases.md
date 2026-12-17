---
id: nvim-use-cases
title: Editing real files
part: programming
order: 300
minutes: 20
needs: [nvim-moves, first-print]
---
## idea
Real work is finding things, and changing many at once.

This PC's config gives three finder keys, from the fzf-lua plugin. Each opens a list you narrow by typing a few letters; Enter opens the choice, Esc closes the list.

```keys
Space f    find a file in the folder where you started Neovim
Space g    search the text of every file there, as you type
Space b    switch between the files you have open
```

Behind them run two terminal tools of this PC: fd lists the files, ripgrep reads their text. Inside a git repository both skip what `.gitignore` names.

To change a word everywhere in a file, use a command.

```term substitute
:%s/old/new/g, Neovim's find and replace: % means every line, g every match on a line
```

Without `%`, only the cursor's line changes. Without `g`, only the first match on each line changes.

To run the file you are editing, type `:!python3 %` and press Enter. `:!` runs a shell command, and `%` stands for the current file's name. Its output shows at the bottom; press Enter to come back.

Before a big change, commit, so git holds the old version.

## example
One word changed in a whole file, twice: once without g, once with it. The copy one.py keeps the second Konnichiwa on its last line.

Save this as hi.py in `~/code/nvim`:

```python
print("Konnichiwa")
print("Konnichiwa, Konnichiwa")
```
```bash
cd ~/code/nvim
cp hi.py one.py
nvim --clean -n --headless +'%s/Konnichiwa/Hello/' +'wq' one.py 2>/dev/null
nvim --clean -n --headless +'%s/Konnichiwa/Hello/g' +'wq' hi.py 2>/dev/null
python3 one.py
python3 hi.py
```
```output
Hello
Hello, Konnichiwa
Hello
Hello, Hello
```

## exercise
Copy your first program, change its greeting inside Neovim, run it from Neovim, then find which files still hold the old word.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. If `hello.py` from your first program is not there, make it: `printf 'print("Konnichiwa")\n' > hello.py`. Type `cp hello.py hi.py`, then `nvim hi.py`. Type `:%s/Konnichiwa/Hello/g` and press Enter. Type `:w` and press Enter. Type `:!python3 %` and press Enter, read the output, press Enter again.

Now press Space, then g, and type Konnichiwa. Which files still hold it, and why is hi.py not one of them? Press Esc, then `:q`.

```hint
The substitute ran in hi.py alone. hello.py was never opened.
```

```answer
:!python3 % prints Hello.

Space g lists hello.py (and any other file in ~/code/python that says Konnichiwa). hi.py is not in the list: you replaced the word in the copy only, so it now says Hello.
```

## quiz
```quiz
q: Which keys open the finder for files in the folder where Neovim started?
a: Space f
```
```quiz
q: Which command changes old to new on every line, every match?
a: :%s/old/new/g
```
```quiz
q: Which command runs the Python file you are editing?
a: :!python3 %
```

## mistakes
- Forgetting the `%`: `:s/old/new/g` changes only the cursor's line. Undo with u and add the `%`.
- Forgetting the `g`: a line with two matches keeps the second. Add `g` at the end.
- Replacing a short word: `:%s/in/on/g` also changes print into pront. Search first with `/in` to see what matches, and u is there after.

## next
Next: a project that puts git and the editor to work together, a diary kept on a branch.
