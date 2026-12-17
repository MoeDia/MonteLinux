---
id: agents-modes
title: Permission modes and plan mode
part: agents
order: 30
minutes: 15
needs: [agents-claude-md]
---
## idea
```term mode
a permission mode: a setting that decides which actions Claude may do without asking you first
```

Six modes exist at the time of writing:

- `default` asks before edits and commands.
- `acceptEdits` lets file edits pass without asking.
- `plan` lets Claude read and explore, but not edit.
- `auto` lets actions pass while a checker watches.
- `dontAsk` refuses whatever would need to ask.
- `bypassPermissions` lets everything pass with no checks.

`Shift+Tab` cycles through the common ones in a session. The bottom line of the screen names the mode you are in. `claude --permission-mode NAME` starts a session in a chosen mode; `claude --help` lists the names your version knows.

```term plan
plan mode: Claude reads and explores, then writes a plan; nothing is edited until you approve it
```

Use plan mode when the job is big or unclear. You read the plan, correct it in words, and only then let work start.

`bypassPermissions` is for a throwaway container or virtual machine, never for your own PC.

Each time Claude wants to run a tool, rules are looked up in order: first deny rules, then ask rules, then allow rules. The first that matches decides; if none matches, the mode decides. That is why a deny rule beats everything, in every mode.

## example
The program names the flag for modes in its own help.

```bash
claude --help | grep -c -- '--permission-mode'
claude --help | grep -o 'acceptEdits' | head -1
```

```output
1
acceptEdits
```

## exercise
Start a session, find plan mode, and get a plan without any file changing.

In a terminal, type `cd /tmp/agents-demo`, then `claude`. Press `Shift+Tab` and read the bottom line. Press it again until you reach plan mode. Type `write a plan to add a line saying hello to a new file hello2.txt` and press `Enter`. Read the plan. When it asks whether to go ahead, choose to keep planning. Type `/exit`. Then type `ls` and `git status`. Has anything changed?

```hint
In plan mode Claude may read and propose, nothing more.
```

```answer
Nothing changed: ls shows no hello2.txt, and git status says the working tree is clean (apart from CLAUDE.md if you did not commit it in the last lesson). Plan mode only reads and writes a plan into the conversation. Files change only after you approve the plan.
```

## quiz
```quiz
q: You ask Claude to rename a function used in forty files. Which mode do you start in?
a: Plan mode: the change is wide, so read the plan before one file moves.
```

```quiz
q: Which rules are checked first?
a: Deny rules. No mode and no allow rule overrides them.
```

```quiz
q: Which keys cycle the permission modes in a session?
a: Shift+Tab
```

## mistakes
- Using `bypassPermissions` on your own PC to save a few clicks: one slip then has no brake. Keep it for a throwaway machine.
- Approving a plan without reading it: that is the same as having no plan. Read it, and correct it in words.
- Allowing a whole command such as `rm` for good: every later `rm` then passes. Allow it once, and add a deny rule for what must never be touched.

## next
Next, herdr: one window that holds several agent sessions side by side.
