---
id: copy-move-remove
title: Copy, move, remove
part: system
order: 210
minutes: 13
needs: [files-and-paths]
---

## idea
Three commands change files. `cp` copies, `mv` moves, `rm` removes. `cp` and `mv` take two paths: first the file you have, then where it goes. `rm` takes the files to remove.

```term redirect
the > sign: what a command prints goes into the file on its right, replacing what the file held
```

So `echo Kyoto > plan.txt` makes a file `plan.txt` that holds one word. `mkdir` makes a folder; `mkdir -p` makes every missing folder on the way and stays quiet if it exists.

`cp plan.txt plan-2.txt` makes a second file with the same contents. `mv` moves: `mv draft.txt ..` puts the file one folder up. Moved inside the same folder, a file only gets a new name: that is how you rename. Folders need `cp -r` to copy, because `cp` alone copies only files.

`rm` removes for good, at once. There is no undo and no trash in the terminal, and this PC keeps no backups. Two habits keep you safe. Read the name twice before `Enter`. Add `-i`, and `rm` asks before each file. The same `-i` makes `cp` and `mv` ask before they replace a file of the same name, which they otherwise do without a word.

Two commands here look different from other systems. `ls` is really eza, set up in `~/.bashrc`: it shows folders first and in colour. `cat` is really bat: it prints a file with a frame and line numbers. Both are aliases, short names for a longer command; a later lesson shows how to see them.

## example
Make a plan, copy it, rename the copy, and remove it.

```keys
mkdir -p ~/Documents/trips  Enter   a folder, and Documents too if it was missing
cd ~/Documents/trips  Enter         the prompt reads trips ❯
echo Kyoto > plan.txt  Enter        a file holding the word Kyoto
cp plan.txt plan-2.txt  Enter       a second file with the same word
mv plan-2.txt draft.txt  Enter      the copy is renamed
rm -i draft.txt  Enter              rm asks first; type y and Enter
ls  Enter                           plan.txt alone again
```
```output
trips ❯ rm -i draft.txt
rm: remove regular file 'draft.txt'? y
trips ❯ ls
plan.txt
```

## exercise
In `~/Documents/trips`, make a folder `japan` and move `plan.txt` into it. Copy it inside `japan` as `osaka.txt`. Then write `Nara` into a new file `note.txt` in `trips`, and copy it over `japan/plan.txt` with the option that asks first. Answer no. Check that `japan/plan.txt` still says Kyoto.

```hint
mv with a folder as the last path puts the file inside that folder under the same name.
```

```answer
cd ~/Documents/trips
mkdir japan
mv plan.txt japan
cp japan/plan.txt japan/osaka.txt
echo Nara > note.txt
cp -i note.txt japan/plan.txt     cp: overwrite 'japan/plan.txt'? n
cat japan/plan.txt                Kyoto, shown by bat with a line number
```

## quiz
```quiz
q: Which command renames a file?
a: mv
```
```quiz
q: Which option makes cp, mv and rm ask before they act?
a: -i
```
```quiz
q: Where does a file go after rm?
a: Nowhere: it is gone for good. There is no trash in the terminal.
```

## mistakes
- `rm` on the wrong name: the file is gone at once. Use `rm -i` when in doubt, and read the line before `Enter`.
- `cp` or `mv` onto a name that exists: the old file is replaced without a word. Add `-i`.
- `rm` on a folder: it refuses. `rm -r` removes a folder and everything in it, so list it with `ls` first and read the path twice.

## next
Next you read the messages a command prints when something goes wrong.
