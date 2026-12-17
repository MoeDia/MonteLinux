---
id: agents-session
title: Claude Code, one session from start to finish
part: agents
order: 10
minutes: 15
needs: [git-log-diff]
---
## idea
Claude Code is an assistant that works in the terminal. You start it with `claude` in a folder, type what you want in plain words, and press `Enter`. It may then read files, run commands and edit files, and it asks you before it does so.

```term session
one conversation with Claude Code, kept with the folder it was started in
```

```term context
everything Claude holds in mind during a session: your words, its answers, the files it read
```

The model itself does not run on this PC; there is no local model here. Each turn sends the whole context to Anthropic's servers, and the answer comes back. A longer context means more to send, more of your usage spent, and more chance that an early detail gets lost.

The context is not endless. When it fills up, the oldest parts are summarised. That is called compacting.

A few commands steer a session:

```keys
/clear      start a new conversation with an empty context
/compact    summarise the conversation so far to make room
/context    show how full the context is
Ctrl+C      stop what Claude is doing
/exit       end the session
```

From the shell, `claude -c` continues the newest conversation of the folder you are in, and `claude -r` lists older ones so you can pick.

The rule for a good day: one job, one session. When the job changes, `/clear`. Start Claude in the project's folder, never in your home folder, so it only reaches what the job needs.

Commands and flags change between versions. `claude --help` lists the flags of the version on this PC, and `/help` inside a session lists the commands.

## example
Make a small practice folder with git, then ask the program about its own flags. Nothing is sent to the servers yet.

```bash
mkdir -p /tmp/agents-demo && cd /tmp/agents-demo
git init -q
printf 'one\n' > hello.txt
git add hello.txt && git commit -qm one
claude --help | head -1
claude --help | grep -c -- '-c, --continue'
```

```output
Usage: claude [options] [command] [prompt]
1
```

The first line says how to call it. The `1` says the help has one line about `-c, --continue`. If you see `0`, read `claude --help` yourself: flags can change between versions.

## exercise
Open a session, look at its context, leave it, and come back to the same conversation.

Press `Super+Enter` to open a terminal. Type `cd /tmp/agents-demo` (if the folder is gone after a restart, make it again as in the example). Type `claude`. Ask: `what is in hello.txt?` Then type `/context` and read which part is biggest. Type `/exit`. Now type `claude -c`. What do you see, and why is that different from typing `claude` alone?

```hint
-c means continue. Plain claude starts fresh.
```

```answer
claude -c brings back the conversation you just left: your question about hello.txt and its answer are still on screen, and the context still holds them. Plain claude would open a new conversation with an empty context. Type /exit to leave again. To pick an older conversation instead, use claude -r and press Esc to leave its list.
```

## quiz
```quiz
q: You worked an hour on one job and now want help with something unrelated. /clear or /compact?
a: /clear. A new job needs an empty context; /compact is for making room in the same job.
```

```quiz
q: Which flag continues the newest conversation of the folder you are in?
a: -c (--continue)
```

```quiz
q: Which command shows how full the context is?
a: /context
```

## mistakes
- Running every job in one long session: the context fills with old matter and early choices get lost. Use `/clear` when the job changes.
- Typing `/clear` in the middle of a job: the files stay, but what Claude knew about the job is gone. Use `/compact` instead, or write a short note of where you are first.
- Starting `claude` in your home folder: it can read far more than the job needs. `cd` into the project first.

## next
Next, CLAUDE.md: the page Claude reads first in every session.
