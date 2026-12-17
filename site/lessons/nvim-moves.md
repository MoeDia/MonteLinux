---
id: nvim-moves
title: The editor's moves
part: programming
order: 750
minutes: 20
needs: [nvim-his-config]
---
## idea
In normal mode you move and change text with small sentences of keys.

```term motion
a key that moves the cursor: h j k l, w and b, 0 and $, gg and G
```

h j k l are left, down, up, right. w jumps a word forward, b one back. 0 goes to the start of the line, $ to its end. gg is the top of the file, G the bottom.

A number before a key repeats it. This PC's config turns on relative line numbers, so each line shows its distance from the cursor: `5j` lands on the line marked 5.

The changing keys: x deletes a letter. dd deletes a whole line and keeps it. p puts it back: a line goes below the cursor, a letter after it. P puts it above, or before. yy copies a line; the config sets `clipboard=unnamedplus`, so it also lands on the desktop's clipboard. u undoes, Ctrl+R redoes. `3dd` deletes three lines.

```term register
a place Neovim keeps text you deleted or copied, for p to put back
```

dd then p is how you move a line. Every line you delete with dd also goes into register 1; the one before moves to 2, and so on up to 9.

Why h j k l? On the ADM-3A terminal that Vi was written on, those four keys carried the arrows. They sit under your right hand, so you move without leaving the letters. Go slowly; u is always there, and the config keeps undo even after you close the file.

## example
Two small repairs, typed as normal-mode keys. On the first line, l steps onto the e, x cuts it, p puts it back after the h: teh becomes the. Then j goes down a line, and dd p swaps that line with the one below.

```bash
cd ~/code/nvim
printf 'teh cat\nline two\nline one\n' > t.txt
nvim --clean -n --headless +'normal! lxp' +'normal! jddp' +'wq' t.txt 2>/dev/null
cat t.txt
```
```output
the cat
line one
line two
```

## exercise
Put three lines in order using only moves, dd and p.

Press Super+Enter: a terminal opens. Type `cd ~/code/nvim` and press Enter. Type `nvim sort.txt` and press Enter. Press i. Type c, Enter, a, Enter, b, then press Esc. Now make the order a, b, c. Type `:wq` and press Enter, then `cat sort.txt`.

Then predict before you try: a file has five lines, one to five, and the cursor is on one. You press `3dd`, then G, then p. What is the new order?

```hint
After dd the cursor sits on the line that moved up. p puts a line below the cursor.
```

```answer
gg goes to c. dd takes it; the cursor is now on a. j goes to b. p puts c below b. The file reads a, b, c.

The prediction: four, five, one, two, three. After 3dd the cursor sits on four, G goes to five, and p puts the three lines below it. Pressing u instead of p would have undone the 3dd and put one, two, three back on top.
```

## quiz
```quiz
q: Which keys delete a whole line?
a: dd
```
```quiz
q: Which key goes to the bottom of the file?
a: G
```
```quiz
q: Which key undoes the last change, and which keys redo it?
a: u undoes; Ctrl+R redoes.
```

## mistakes
- Typing dd in insert mode: it becomes text. Press Esc first.
- Mixing up p and P: p puts a line below and a letter after; P puts it above and before. If it lands wrong, press u and try the other.
- Many changes, then panic: u undoes one change at a time, as far back as you need.

## next
Next: finding files and changing a word everywhere at once.
