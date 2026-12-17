---
id: agents-extend
title: Skills, hooks and MCP
part: agents
order: 60
minutes: 15
needs: [agents-subagents]
---
## idea
Three ways to give Claude Code more, and they differ in who decides.

```term skill
a folder with a file SKILL.md: a recipe Claude reads when the job fits it
```

```term hook
a shell command that runs by itself when an event happens, such as before a tool runs
```

```term MCP
a standard plug: a separate program, an MCP server, that gives Claude new tools, such as a database
```

A **skill** is read when Claude judges it fits, or when you call it by name. Skills live in `~/.claude/skills/NAME/` for every project, or `.claude/skills/NAME/` for one.

A **hook** runs every time its event happens, and Claude cannot skip it. Hooks are set in the settings file, each under an event such as `PreToolUse`, `PostToolUse`, `Notification`, `SessionStart` or `Stop`. A hook that exits with code 2 blocks the action. Inside a session, `/hooks` shows them.

An **MCP server** adds tools that Claude may call. You add one with `claude mcp add`, list them with `claude mcp list`, and inside a session `/mcp` shows which are connected. Every server's tool list takes room in the context, so add only the ones you use.

When something must happen every time, use a hook, not a sentence in `CLAUDE.md`. `CLAUDE.md` is advice; a hook is a rule.

The event names and commands above are from Claude Code 2.1. `claude mcp --help` and `/hooks` show what your version has.

## example
The program manages MCP servers with commands of its own.

```bash
claude mcp --help | grep -c '^  add '
claude mcp --help | grep -o '^  list'
```

```output
1
  list
```

So `claude mcp add` and `claude mcp list` both exist. `claude mcp --help` shows the rest.

## exercise
Look at what is set up, then sort three wishes into skill, hook or MCP.

In a terminal, type `claude mcp list` and read it. Type `claude`, then `/mcp`, read it, and press `Esc`. Type `/hooks`, read the events, press `Esc`, then `/exit`.

The wishes: always mention the date in answers; never let Claude touch the file `.env`; let Claude read the issues in your task tracker.

```hint
"Never" is a rule, not advice. A tool that reaches another program is a plug.
```

```answer
The date: advice, so a line in CLAUDE.md or a skill.
The .env file: a rule, so a hook that blocks it (exit code 2) or a permission deny rule.
The task tracker: an MCP server that gives Claude tools to read it.
```

## quiz
```quiz
q: You want a formatter to run after every file Claude edits. Skill, hook or MCP?
a: A hook, on the PostToolUse event.
```

```quiz
q: Which exit code of a hook blocks the action?
a: 2
```

```quiz
q: Which file marks a folder as a skill?
a: SKILL.md
```

## mistakes
- A rule in `CLAUDE.md` that must never break: Claude may still break it. Use a hook or a deny rule.
- Adding many MCP servers: their tool lists fill the context before you type a word. Keep the ones you use.
- A hook that prints a lot: its output clogs the session. Make hooks quiet unless something is wrong.

## next
Next, headless: Claude as a plain command in a script.
