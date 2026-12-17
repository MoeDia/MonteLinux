---
id: tab-history-ctrl-r
title: Let the keys remember for you
part: system
order: 250
minutes: 12
needs: [how-a-command-runs]
---

## idea
Typing every name in full is slow and gives typos. Three keys do most of it for you.

```term completion
bash finishing a name you started: a command, a file or a folder
```

`Tab` finishes a name as far as it can. With one match, the whole name appears, with a `/` after a folder. With several, it fills in the part they share and stops. Press `Tab` a second time and bash lists the choices under the line; type one more letter and press `Tab` again.

```term history
the list of commands you ran before, kept in ~/.bash_history between sessions
```

`Up` and `Down` walk through your history, one command at a time. This PC keeps the last 50000 commands. Each one is saved the moment it ends, so a new terminal already knows what you typed in another. A command typed twice is kept once, and a command that starts with a space is not kept at all: useful for a line you do not want to see again.

`Ctrl+R` searches the history. On this PC it opens fzf: a list of your old commands under the prompt, newest and best matches first. Type a few letters from anywhere in the command, and the list narrows. `Up` and `Down` move the green mark. `Enter` puts the marked command on your line without running it, so you can read or change it first; `Enter` again runs it. `Esc` gives up and leaves the line as it was.

```term fzf
a program that filters any list as you type; here it powers Ctrl+R
```

## example
Two files with names that start alike, and what `Tab` does.

```keys
mkdir -p ~/tab-demo && cd ~/tab-demo  Enter   a fresh folder
touch packing.txt packed.sh  Enter           two empty files
ls pack  Tab                                 nothing more: two names share "pack"
Tab                                          bash lists packed.sh and packing.txt
i  Tab                                       the line becomes ls packing.txt
Enter                                        prints packing.txt
```
```output
tab-demo ❯ ls pack
packed.sh    packing.txt
tab-demo ❯ ls packing.txt
packing.txt
```

## exercise
Without typing it again, run the `touch` command from the example a second time, using a search. Then find the `mkdir` command from the example the same way, change `tab-demo` to `tab-demo-2` on the line, and run it.

```hint
Ctrl+R puts the command on the line without running it. The arrow keys move along the line before you press Enter.
```

```answer
Ctrl+R, type touch, Enter    the touch line is on your prompt; Enter runs it
Ctrl+R, type mkdir, Enter    mkdir -p ~/tab-demo && cd ~/tab-demo is on the line
                             move with Left to after tab-demo, type -2 in both places, Enter
```

## quiz
```quiz
q: You press Tab and nothing appears. What does a second Tab do?
a: It lists every name that starts the same way.
```
```quiz
q: After Ctrl+R, does Enter run the marked command?
a: No. It puts it on the line; a second Enter runs it.
```
```quiz
q: How do you run a command without it being saved in the history?
a: Start the line with a space.
```

## mistakes
- Typing a long file name by hand: one wrong letter gives `No such file or directory`. Type three letters and press `Tab`.
- Pressing `Enter` twice on a `Ctrl+R` match you have not read: the second press runs it. Read the line first.
- Pressing `Up` forty times to find an old command: `Ctrl+R` and two letters find it at once.

## next
Next you edit the line itself with a few keys, faster than the arrows.
