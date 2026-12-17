---
id: nvim-never-stuck
title: Never stuck in the editor
part: programming
order: 250
minutes: 15
needs: [git-remote]
---
## idea
Neovim is the editor on this PC. It has modes, and in its resting mode every key is a command, not a letter.

```term normal mode
Neovim's resting mode: each key is a command (move, delete, save); nothing is typed into the file
```
```term insert mode
the mode where keys type text into the file; i enters it, Esc leaves it
```

The status line at the bottom names the mode at its left: Normal or Insert. In a narrow window it shrinks to N or I. When you feel lost, press Esc twice. You are back in normal mode, and every way out starts there.

A colon opens the command line at the bottom of the screen. `:w` saves. `:q` leaves. `:wq` does both. `:q!` leaves and throws your changes away. `:e!` stays, but throws the changes away and loads the file as it was last saved.

If you type `:q` with unsaved work, Neovim refuses and says so in red: `E37: No write since last change`. Nothing is lost. Choose `:wq` to keep the work or `:q!` to drop it.

Why modes at all? Neovim comes from Vi, an older editor, and keeps its idea: most time in an editor is spent moving and changing text, not typing it. So the plain letters do that work, with no Ctrl to hold.

## example
A script can drive Neovim with no window. Each `+'...'` is a command, as if typed after a colon. `normal! o` is the key o in normal mode: it opens a line below, then types the rest. The second run deletes a line with `dd`, then leaves with `:q!`, which throws that change away.

```bash
mkdir -p ~/code/nvim && cd ~/code/nvim
printf 'one\n' > notes.txt
nvim --clean -n --headless +'normal! otwo' +'normal! othree' +'wq' notes.txt 2>/dev/null
cat notes.txt
nvim --clean -n --headless +'normal! dd' +'q!' notes.txt 2>/dev/null
cat notes.txt
```
```output
one
two
three
one
two
three
```

On this PC `cat` is bat, so the lines come inside a frame with line numbers. The words are the same.

## exercise
Write a file of three lines in Neovim, save it and leave. First predict: in insert mode you type `:q`. Does Neovim close?

Press Super+Enter: a terminal opens. Type `cd ~/code/nvim` and press Enter. Type `nvim notes.txt` and press Enter. Press `dG` to empty the file from the example. Press i: the status line says Insert. Type one, Enter, two, Enter, three. Now type `:q` and look. Then press Esc, type `:wq` and press Enter. Type `cat notes.txt` and press Enter.

```hint
In insert mode every key is typed into the file, the colon too.
```

```answer
:q typed in insert mode lands in the file as text; it does not close anything. So after "three" the line reads "three:q". Press Esc, then u to undo it, or x three times to remove it, and then :wq.

The file ends with exactly three lines: one, two, three.

If you had made a mess and wanted the saved file back, :q! (leave without saving) or :e! (reload the saved file) both give you that. :w and :wq would save the mess.
```

## quiz
```quiz
q: Which key brings you back to normal mode?
a: Esc
```
```quiz
q: Which command leaves and throws your changes away?
a: :q!
```
```quiz
q: What does Neovim do when you type :q with unsaved changes?
a: It refuses with E37: No write since last change. Use :wq or :q!.
```

## mistakes
- Typing `:q` in insert mode: it goes into the file as text. Press Esc first.
- `:q!` when you meant `:wq`: your changes are gone, with no question asked. Read the command before you press Enter.
- Ctrl+Z in normal mode, hoping to undo: it stops Neovim and hides it behind the shell. Type `fg` and press Enter to get it back; undo is u.

## next
Next you read this PC's Neovim config, the one file that decides how the editor behaves.
