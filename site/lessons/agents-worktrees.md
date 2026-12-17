---
id: agents-worktrees
title: Worktrees, a second copy for a second job
part: agents
order: 80
minutes: 15
needs: [agents-headless]
---
## idea
```term worktree
a second working folder of the same git repository, on its own branch, sharing the same history
```

Two agents in one folder collide. Two folders do not. A worktree gives the second agent its own folder and its own branch, while both still belong to one repository.

Claude Code makes one for you:

```bash
claude --worktree NAME
```

The short form is `-w NAME`. It makes the folder `.claude/worktrees/NAME/` on a branch called `worktree-NAME`, and starts the session there. Add `.claude/worktrees/` to the project's `.gitignore`, or git shows the new folder as untracked files.

When you leave a worktree session with no changes, Claude removes the worktree. If it holds work, it asks what to do.

Git sees all of it: `git worktree list` shows every folder, and `git branch` shows the new branch.

The two jobs never meet while the agents work. They meet when you merge the branches. If both changed the same lines, that is where the conflict shows, and you settle it then.

In herdr this becomes one rule: one pane, one worktree, one job. When the job is done, read its branch with `git diff`, then merge it or throw it away.

A subagent can be given its own worktree too, with `isolation: worktree` in its file.

## example
Both the Claude flag and git's own command are on this PC.

```bash
claude --help | grep -o -- '--worktree' | head -1
git worktree -h 2>&1 | grep -c 'git worktree add'
```

```output
--worktree
1
```

## exercise
Let an agent work in a worktree, then find its folder and branch with git.

In a terminal, type `cd /tmp/agents-demo` and `git status`; commit anything left over first. Type `printf '.claude/worktrees/\n' >> .gitignore`, then `git add .gitignore && git commit -m ignore`. Type `claude -w try-one`. Ask `add a line hello to hello.txt`, and when it is done, type `/exit` and keep the worktree when asked. Now type `git worktree list` and `git branch`. What do they show, and is `hello.txt` in `/tmp/agents-demo` changed?

```hint
The edit happened in the worktree's folder, not the main one.
```

```answer
git worktree list shows two folders: /tmp/agents-demo on your main branch, and /tmp/agents-demo/.claude/worktrees/try-one on worktree-try-one. git branch lists worktree-try-one.
hello.txt in /tmp/agents-demo is unchanged; the new line is only in the worktree's copy. To see it, type cd .claude/worktrees/try-one and git diff (or git log -p if the agent committed it).
```

## quiz
```quiz
q: On which branch does claude -w NAME work?
a: worktree-NAME
```

```quiz
q: Two agents in two worktrees edit the same line. When do the two changes meet?
a: At the merge.
```

```quiz
q: Which git command lists the worktrees?
a: git worktree list
```

## mistakes
- Two agents in one folder because a worktree felt like effort: they overwrite each other. One `-w` is all it takes.
- Forgetting `.claude/worktrees/` in `.gitignore`: git shows the worktree's files as new in the main folder. Add the line once per project.
- Merging a branch without reading it: you take in whatever the agent did. Read `git diff` first.

## next
Next, undo: what you can take back, and what you cannot.
