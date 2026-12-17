---
id: agents-task
title: One real task, done well and done badly
part: agents
order: 120
minutes: 20
needs: [agents-parallel]
---
## idea
```term brief
the first lines you give an agent: the goal, the files, what done looks like, what not to touch
```

Done badly: "make it better", in the main folder, with changes uncommitted, in a mode that never asks. The agent guesses the goal, edits what it likes, and you read its summary and trust it. If it is wrong, you cannot see where.

Done well, in six steps:

- **Commit** what you have. A clean folder is the floor.
- **Plan** first: `Shift+Tab` until plan mode, so it reads and proposes and edits nothing.
- **Brief** it: goal, files, done, not to touch.
- **Work**: approve the plan, and let it work in a worktree.
- **Read** `git diff`, not the summary. Run the tests.
- **Keep or drop**: commit it, or throw it away. If the summary and the diff differ, the diff is right.

The good way takes ten minutes more. The bad way can cost the afternoon.

None of it is clever. It is how you would hand a job to a person you have just met. The brief narrows what the agent reaches, plan mode checks the idea before any file changes, the worktree contains the damage, and the diff tells you what really happened. Keep the habit every time: an agent is quick enough to make a large mistake in a minute.

## example
The same task asked two ways. The job is the same; the first ask is the bad one.

```text
make it better

in hello.txt, add a line "three"; do not touch other files; done is when git diff shows only that line
```

The second names the file, the change, the limit and what done looks like.

## exercise
Do one small task the good way, all six steps.

In a terminal, type `cd /tmp/agents-demo` and `git status`; commit anything left over. Type `claude`. Press `Shift+Tab` until plan mode shows. Type the second brief from the example and press `Enter`. Read the plan and approve it. When it is done, type `/exit`. Type `git diff` and check it. Commit with `git commit -am three`.

Then write a four-line brief for a job of your own: goal, files, done, not to touch. Which line would the agent get wrong first if you left it out?

```hint
Without a line for done, who decides when to stop?
```

```answer
git diff shows one added line, + three, in hello.txt, and no other file. If it shows more, the agent went beyond the brief: throw it away with git restore . and try again with a tighter brief.

For your own brief: if "done" is missing, the agent decides when the job is finished, and so decides when to stop. If "not to touch" is missing, it may change files you never mentioned.
```

## quiz
```quiz
q: Which of the six steps catches "the agent edited a file I never mentioned"?
a: Reading the diff.
```

```quiz
q: Which mode proposes and edits nothing?
a: Plan mode.
```

```quiz
q: The summary says one thing and the diff another. Which do you believe?
a: The diff.
```

## mistakes
- "Make it better" as the whole brief: the agent guesses the goal and the scope. Write goal, files, done and not to touch.
- Starting with uncommitted work in the folder: your changes and the agent's mix. Commit first.
- Trusting the summary and skipping the diff: mistakes pass unseen. Always read `git diff`.

## next
This ends the agents track; use the same six steps for every job you hand to an agent from now on.
