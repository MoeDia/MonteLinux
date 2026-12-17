---
id: agents-parallel
title: Several agents, no collisions
part: agents
order: 110
minutes: 15
needs: [agents-models]
---
## idea
Three agents are not three times faster if they share a folder. They are three times the mess. The rule is one pane, one worktree, one job.

```term job
one clear task for one agent: its own folder, a sentence for when it is done, and a branch to read
```

herdr can make the worktree for you: `herdr worktree create` makes a worktree and opens it as a workspace in one step. Start the agent there. Write the job as a sentence you could hand to a colleague: the goal, the files, what done means.

While they work, watch the states in the sidebar: working, blocked, idle, done. A blocked agent waits for you, and nobody else will answer it, so go there first.

For scripts, `herdr agent wait` waits for an agent to reach a state, for example `herdr agent wait w1:p1 --until done`, where `w1:p1` names the workspace and pane.

When a job is done, read its branch with `git diff`, merge it, then remove the worktree with `herdr worktree remove`.

Split jobs along files that do not depend on each other. A job that touches the same file as another will meet it at the merge, and a job with no sentence for done never ends.

These subcommands are herdr 0.9's. `herdr worktree --help` and `herdr agent wait --help` show the exact arguments your version takes.

## example
herdr has commands for worktrees and for waiting on an agent.

```bash
herdr worktree --help | grep -c create
herdr agent wait --help | grep -o -- '--until' | head -1
```

```output
1
--until
```

## exercise
Lay out a workspace for parallel jobs, detach, and come back. Then plan three jobs.

In a terminal, type `herdr`. Press `Ctrl+B` then `c`: a new tab. Press `Ctrl+B` then `v`: a split. Press `Ctrl+B` then `q` to detach, and type `herdr`: it is back as you left it.

Now plan: three jobs are waiting. Write a new lesson file; change one colour in a config file; rename a function used everywhere in the project. Which two can run at the same time, and which must run alone?

```hint
Ask which job touches files the others touch.
```

```answer
Writing the lesson and changing the colour touch different files, so they can run at the same time, each in its own worktree and pane. The rename touches every file, so it runs alone, before or after the other two.
```

## quiz
```quiz
q: How many agents should one worktree hold?
a: One.
```

```quiz
q: Which state needs you first?
a: blocked
```

```quiz
q: Three agents in three worktrees; two edit the same function. Where does it hurt?
a: At the merge, where git shows the conflict.
```

## mistakes
- Two agents in one worktree: they overwrite each other. Give each its own.
- Splitting a job along files that depend on each other: each half breaks the other. Split along independent files.
- Merging a branch you did not read: you take in mistakes unseen. Read `git diff` first.

## next
Next, one real task from start to finish, done well and done badly.
