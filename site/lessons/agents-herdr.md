---
id: agents-herdr
title: herdr, a room for several agents
part: agents
order: 40
minutes: 15
needs: [agents-modes]
---
## idea
```term herdr
a terminal program that holds several panes, one agent session in each, and shows which needs you
```

```term pane
one rectangle of the terminal with its own program running in it
```

You start it by typing `herdr` in foot. Each Claude Code session runs in a pane of its own, and a sidebar shows the state of each one:

- **working**: it is busy.
- **blocked**: it asks you something and waits.
- **idle**: it has finished and waits for words.
- **done**: idle, and you have not looked at it yet.

A blocked agent marks its pane, its tab and its workspace as blocked too, so you can see from afar where you are needed.

The prefix key is `Ctrl+B`: press it, let go, then press one more key.

```keys
Ctrl+B then ?    list every herdr key
Ctrl+B then v    split: a new pane to the right
Ctrl+B then c    a new tab
Ctrl+B then q    detach: herdr leaves, the agents keep working
```

After a detach, typing `herdr` again brings everything back as you left it. A background part of herdr, its server, holds the panes while no window shows them.

One job for each pane. Two agents that edit the same files in one folder will overwrite each other's work.

The keys above are herdr 0.9's. If one does nothing, `Ctrl+B` then `?` and `herdr --help` show the ones your version uses.

## example
The program names itself without opening its window.

```bash
herdr --version
herdr --help | head -1
```

```output
herdr 0.9.5
herdr — terminal workspace manager for AI coding agents
```

Your version number and wording may differ.

## exercise
Run two agents side by side, detach, and bring them back.

In a terminal, type `cd /tmp/agents-demo`, then `herdr`. Press `Ctrl+B`, then `?`, read the keys, and press `Esc`. Press `Ctrl+B`, then `v`: a second pane opens. In each pane type `claude`. In one of them ask `list the files here`, and watch its state in the sidebar change. Now press `Ctrl+B`, then `q`. Type `herdr` again. What do you find, and what was holding it while you were away?

```hint
Detaching closes the view, not the programs.
```

```answer
Both panes come back, each with its Claude session as you left it; the one you asked has finished its answer. While no window showed them, herdr's server kept the panes and their programs running. To end a session for real, type /exit in its pane.
```

## quiz
```quiz
q: Which state means an agent waits for your answer?
a: blocked
```

```quiz
q: Which keys list all herdr keys?
a: Ctrl+B, then ?
```

```quiz
q: Two agents work in one folder. One renames a function; the other edits a file that calls it. What goes wrong?
a: The second edits against a name that no longer exists, so its work breaks. Give each job its own files, or its own copy of the folder.
```

## mistakes
- Two agents on one folder at once: they overwrite each other. Give each its own job and files; worktrees, a later lesson, make this safe.
- Trusting "idle" blindly: an odd question can look idle. Glance at the pane before you move on.
- Closing the terminal and thinking all is lost: detach with `Ctrl+B` then `q`, and type `herdr` to come back.

## next
Next, subagents: a helper Claude starts for one job, with a room of its own.
