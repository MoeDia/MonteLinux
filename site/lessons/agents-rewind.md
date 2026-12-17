---
id: agents-rewind
title: Undo, and what it cannot take back
part: agents
order: 90
minutes: 15
needs: [agents-worktrees]
---
## idea
```term checkpoint
a saved state of the files, taken before each of your prompts, so you can go back to it
```

Every prompt that starts a turn makes a checkpoint. Type `/rewind`, or press `Esc` twice on an empty prompt, and pick a point in the list. Claude Code puts the files back as they were, and the conversation too if you choose.

It has a hole. Only the edits Claude makes with its own edit tools are tracked. Edits made by a shell command it ran, such as `rm` or `sed`, are not, and neither are changes made by any other program. If the agent ran `sed` on a file, the checkpoint does not know. Only the most recent checkpoints are kept (100 in Claude Code 2.1).

So the real undo is git. Git sees every change in the folder, whoever made it, and its commits stay after the program is closed.

The habit:

- Commit before you hand over a job, so the folder is clean.
- Let the agent work.
- Read `git diff` when it ends.
- Keep it with a commit, or throw it away with `git restore .`

```term restore
git restore: put files back as they are in the last commit, throwing away changes not yet committed
```

The checkpoint is a quick step back for the mistake you see at once. Git is the floor for the one you find an hour later.

## example
Both ways back are on this PC: the program's own and git's.

```bash
claude --help | grep -o -- '--continue' | head -1
git restore -h 2>&1 | head -1
```

```output
--continue
usage: git restore [<options>] [--source=<branch>] <file>...
```

## exercise
Make a change through Claude, open the rewind list, then use git to see and undo the change.

In a terminal, type `cd /tmp/agents-demo` and `git status`; it should be clean. Type `claude`. Ask `add a line two to hello.txt`, and allow the edit. Press `Esc` twice on the empty prompt and read the list of points. Press `Esc` to leave it, then `/exit`. Type `git diff`. Then type `git restore hello.txt` and `git diff` again. What did each `git diff` show?

```hint
git restore puts the file back as it is in the last commit.
```

```answer
The first git diff shows one added line, + two, in hello.txt: the change you can always read, whoever made it. After git restore hello.txt, the second git diff shows nothing: the file is back to the last commit.
The rewind list showed one point for each prompt you sent in that session.
```

## quiz
```quiz
q: An agent edits one file with its edit tool, then runs sed on another. You rewind. Which file comes back?
a: Only the first. The sed change was made by a shell command, which checkpoints do not track.
```

```quiz
q: Which keys open the rewind list from an empty prompt?
a: Esc, Esc
```

```quiz
q: Before a long job on a project that matters: a checkpoint, a commit, or both?
a: Both, but the commit is the one that cannot be lost.
```

## mistakes
- Trusting `/rewind` after the agent ran shell commands that changed files: those changes stay. Check with `git diff`.
- Handing over a long job with uncommitted work in the folder: your work and the agent's mix, and neither can be undone alone. Commit first.
- Reading the agent's summary and not the diff: the summary says what it meant to do. The diff shows what it did.

## next
Next, which model, how hard it thinks, and the usage limit.
