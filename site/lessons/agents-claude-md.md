---
id: agents-claude-md
title: CLAUDE.md, the page Claude reads first
part: agents
order: 20
minutes: 15
needs: [agents-session]
---
## idea
Claude starts each session knowing nothing of yesterday. `CLAUDE.md` is what it is told first, every time.

```term CLAUDE.md
a plain text file that Claude Code reads at the start of every session in its folder
```

Three places count:

- `~/.claude/CLAUDE.md` is yours, for every project on this PC.
- `CLAUDE.md` in a project folder is for that project, and can be shared through git.
- `CLAUDE.local.md` beside it is yours alone for that project, and stays out of git.

Put in it what is true in every session: how to build, how to test, where things live, what never to touch. Keep it under 200 lines; past that, each rule gets lost among the rest.

A line such as `@docs/style.md` in `CLAUDE.md` pulls that file in too. That is an import.

```term import
a line starting with @ and a path, which adds that file to what Claude reads first
```

`CLAUDE.md` is advice, not a lock. Claude treats it as context and usually follows it, but nothing forces it. To forbid an action for certain, use a permission deny rule or a hook; both come in later lessons.

Inside a session, `/memory` lists the memory files that were loaded, so you can see what Claude was told.

Never put a password, key or token in `CLAUDE.md`. Everything in it is sent to the model with every session.

## example
Write a project page for Claude in the practice folder and read it back.

```bash
cd /tmp/agents-demo
printf '# Notes\n\nTests: bash tests/run.sh\nNever edit out/.\n' > CLAUDE.md
cat CLAUDE.md
```

```output
# Notes

Tests: bash tests/run.sh
Never edit out/.
```

## exercise
Four lines are on offer for `CLAUDE.md`: the test command; today's bug; the database password; the rule that a test comes before every fix. Decide which belong there and why. Then check what a session loads.

In a terminal, type `cd /tmp/agents-demo`, then `claude`. Type `/memory` and read the list of files. Press `Esc`, then `/exit`.

```hint
Ask of each line: is it still true tomorrow, and is it safe to send to a model every time?
```

```answer
The test command and the test-first rule belong in CLAUDE.md: they are true in every session.
Today's bug does not: it is stale tomorrow, so say it in the session's first message.
The password never goes in: CLAUDE.md is sent to the model in every session.

/memory should list the CLAUDE.md you wrote in /tmp/agents-demo, and ~/.claude/CLAUDE.md if that file exists.
```

## quiz
```quiz
q: Which file holds your own rules for every project?
a: ~/.claude/CLAUDE.md
```

```quiz
q: Which command lists the memory files loaded in a session?
a: /memory
```

```quiz
q: Is CLAUDE.md a lock or advice?
a: Advice. A deny rule or a hook is the lock.
```

## mistakes
- Putting today's task in `CLAUDE.md`: it is wrong tomorrow and misleads every later session. Say the task in the session instead.
- A `CLAUDE.md` of 600 lines: rules drown each other. Keep it under 200 lines and move detail into imported files.
- Treating `CLAUDE.md` as a lock: Claude can still do what it says not to. Use a deny rule or a hook for "never".

## next
Next, permission modes and plan mode: how much Claude may do before it asks you.
