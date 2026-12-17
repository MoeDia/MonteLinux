---
id: agents-models
title: Model, effort and the usage limit
part: agents
order: 100
minutes: 15
needs: [agents-rewind]
---
## idea
Claude Code can use more than one model, and each can think more or less before it answers.

```term model
the AI that writes Claude's answers; it runs on Anthropic's servers, not on this PC
```

```term effort
how long the model thinks before it answers: low is quick and spends little, max is slow and thorough
```

```term limit
the usage limit: the work your plan allows in a session and in a week
```

`/model` switches the model in a session and saves it as your default; `claude --model NAME` starts one session on a chosen one. The names include short aliases such as `sonnet`, `opus` and `haiku`, and `opusplan`, which plans with one model and does the work with another. The list changes over time, so read it in `/model` rather than from memory. `/effort` sets how hard it thinks, from low to max.

Match the job to the pair. A rename across a folder is mechanical: a quick model at low effort. A design that must be right needs a strong model at high effort. It is how hard the job is that counts, not how big.

`/usage` shows what you have used and where your plan stands. When you reach a limit, Claude Code says so, for the session or for the week. The plans' exact numbers are not something to quote from memory: read `/usage`.

Work stopped by the limit is not lost. The conversation is still there, and `claude -c` continues it later.

## example
The model and the effort are flags, and both are in the help.

```bash
claude --help | grep -o -- '--model' | head -1
claude --help | grep -o -- '--effort' | head -1
```

```output
--model
--effort
```

## exercise
Look at the choices you have, then pick a pair for two jobs.

In a terminal, type `claude`. Type `/model`, read the choices, press `Esc`. Type `/effort`, read the levels, press `Esc`. Type `/usage` and read where you stand. Type `/exit`.

Now choose: job one renames one word in 40 files; job two plans a big change and then carries it out. Which model and effort for each?

```hint
Ask which part of each job needs judgment.
```

```answer
Job one: a quick model at low effort; the work is mechanical.
Job two: opusplan, if your /model list offers it: the planning needs judgment, and the doing is plain work. Otherwise plan with a strong model at high effort, then switch to a quicker one for the doing.
```

## quiz
```quiz
q: Which command switches the model?
a: /model
```

```quiz
q: Which command shows how much of your plan you have used?
a: /usage
```

```quiz
q: Which flag sets how hard the model thinks for one session?
a: --effort
```

## mistakes
- Max effort for a mechanical job: it spends usage and time for nothing. Use low.
- Reaching the limit in the middle of a job you never committed: the files are left half-changed. Commit before long jobs.
- Quoting a plan's limit from memory: plans change. Read `/usage`.

## next
Next, several agents at once in herdr, without collisions.
