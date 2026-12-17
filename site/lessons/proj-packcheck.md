---
id: proj-packcheck
title: Project: the packing report
part: programming
order: 130
minutes: 15
needs: [bash-pipes-redirects]
---
## idea
Nothing new today. You build one small script from the bash you have learnt: a shebang, a loop, an if, a test by exit code, and a pipe.

The script reads your packing list and prints one line for each thing you need: packed or missing. Then, at the prompt, a pipe picks out the missing ones.

Four ideas work together. The loop gives one name at a time. The `if` reads grep's exit code: 0 when the word is found, 1 when it is not. `grep -q` prints nothing; it only answers with that code. The script prints plain lines, so any other command can read them through a pipe. A script that prints simple lines can join in with other programs, which is the way of the shell.

Never type the whole script and then run it. Build it in three pieces and run after each one:

- The loop: one line for each item.
- The `if` inside it: packed when `grep -q` finds the item in `packing.txt`, missing when not.
- The pipe: at the prompt, `./report.sh | grep missing` shows only the missing lines.

## example
A loop asks one question about each word, and an `if` answers it. Press Super+Enter: a terminal opens. Type:

```bash
mkdir -p ~/code/bash && cd ~/code/bash
echo "passport" > list.txt
for item in passport umbrella
do
  if grep -q "$item" list.txt; then echo "$item: yes"; else echo "$item: no"; fi
done
```

```output
passport: yes
umbrella: no
```

## exercise
In `~/code/bash`, make the packing list first:

```bash
printf 'passport\ncharger\n' > packing.txt
```

Then write `report.sh` with `nvim report.sh`, in three pieces, running it after each.

Piece 1: the shebang `#!/usr/bin/env bash`, then a loop over `passport charger umbrella` that echoes each name. Save, run `chmod +x report.sh`, then `./report.sh`: three names print.

Piece 2: replace the echo with an `if`: `item: packed` when `grep -q` finds it in `packing.txt`, `item: missing` when not.

Piece 3: run `./report.sh | grep missing`. Then save the report with `./report.sh > report.txt` and count its lines with `wc -l < report.txt`.

Predict before you try: add `sandwich` to the loop. What does `./report.sh | grep missing` show now?

```hint
The loop body sits between do and done. The if inside it needs its own fi, before done.
```

```answer
#!/usr/bin/env bash
for item in passport charger umbrella
do
  if grep -q "$item" packing.txt; then
    echo "$item: packed"
  else
    echo "$item: missing"
  fi
done

./report.sh prints:
passport: packed
charger: packed
umbrella: missing

./report.sh | grep missing shows only "umbrella: missing", and wc -l < report.txt prints 3.

With sandwich added, the pipe shows two lines: umbrella: missing and sandwich: missing.
```

## quiz
```quiz
q: Which word closes an if?
a: fi
```
```quiz
q: Which exit code does grep -q give when the word is not found?
a: 1
```
```quiz
q: Which sign gives a script's lines to grep?
a: The pipe, |
```

## mistakes
- Forgetting `fi` before `done`: bash waits for more and prints a syntax error about an unexpected `done`. Close every `if` with `fi` inside the loop.
- Writing `[grep -q ...]` or `[ grep -q ... ]`: the brackets are their own command, and the test goes wrong. `grep` is a command, so the `if` takes it with no brackets.
- Leaving the quotes off `$item`: a name with a space splits into two words. Write `"$item"`.

## next
Next: functions and arguments, which make a script do one job with any input.
