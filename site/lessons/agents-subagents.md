---
id: agents-subagents
title: Subagents, a helper with its own room
part: agents
order: 50
minutes: 15
needs: [agents-herdr]
---
## idea
```term subagent
a helper Claude starts for one job, with its own context, tools and rules
```

A subagent does not see your conversation. Claude hands it a job in words, it works in its own context, and only its short answer comes back. All the reading it did stays out of your main context.

That is the use: a search through forty files, a review of a long diff, a test run with pages of output. Your main conversation stays small and sharp.

Three come built in at the time of writing: **Explore** reads and searches, **Plan** plans, **general-purpose** does the rest. You can ask for one by name, for example "use the Explore subagent to find every use of load_config".

Your own subagents are Markdown files: in `.claude/agents/` of a project, or in `~/.claude/agents/` for every project. The top of the file needs two fields, `name` and `description`. The description tells Claude when to use it, so write it as "use this when ...".

```term frontmatter
the lines between two --- lines at the top of such a file, holding fields like name and description
```

A subagent spends the same usage as your main conversation. It saves room in your context, not money. And because it knows nothing of your talk, a one-word job makes it guess: give it the goal, the files, and what a good answer looks like.

## example
A subagent of your own is one small file.

```bash
mkdir -p /tmp/agents-demo/.claude/agents
printf -- '---\nname: reviewer\ndescription: Use this to review a diff for mistakes.\n---\nRead the diff you are given and list real mistakes, shortest first.\n' > /tmp/agents-demo/.claude/agents/reviewer.md
head -4 /tmp/agents-demo/.claude/agents/reviewer.md
```

```output
---
name: reviewer
description: Use this to review a diff for mistakes.
---
```

## exercise
Send a small search to a subagent and see how little it adds to your context.

In a terminal, type `cd /tmp/agents-demo`, then `claude`. Type `use the Explore subagent to count the files in this folder, including hidden ones` and press `Enter`. Watch for the line that names the subagent. Read the answer. Then type `/context`. Then decide: of these three jobs, which would you hand to a subagent? Find every use of one function in a big project; fix one typo you can see on screen; review a long diff.

```hint
A subagent pays off when the job reads a lot and answers in a few lines.
```

```answer
The session shows a line naming the Explore subagent, then a short answer. /context shows your main context grew only by that answer, not by everything Explore read.

The search and the diff review go to a subagent: they read much and answer short. The typo is faster done in the main session or by hand; starting a helper costs more than the job.
```

## quiz
```quiz
q: Does a subagent see your conversation?
a: No. It only gets the job it is handed in words.
```

```quiz
q: Where do your own subagents live for one project?
a: In .claude/agents/ of that project.
```

```quiz
q: What comes back to your main conversation from a subagent?
a: Its short answer, not the files it read.
```

## mistakes
- A one-word job such as "review it": the subagent does not know what you decided or what the file is for, so it guesses. Say the goal and the files.
- Sending a tiny job to a subagent: the start-up costs more than the job. Do it in the main session.
- Thinking it is free: it counts toward the same usage limit. It saves context, not usage.

## next
Next, skills, hooks and MCP: three ways to give Claude more to work with.
