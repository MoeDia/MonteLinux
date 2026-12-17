---
id: agents-headless
title: Headless, Claude as a command
part: agents
order: 70
minutes: 15
needs: [agents-extend]
---
## idea
```term headless
Claude run once from the command line, with no screen to talk to: it answers and exits
```

Type `claude -p` with your question in quotes. It prints the answer and returns to the shell prompt. Because it is a plain command, it works in pipes and scripts:

```bash
cat error.log | claude -p "what failed here?"
```

The shape of the answer is chosen with `--output-format`: `text` for people, `json` for a script that reads fields, `stream-json` for a live feed. The exit code is 0 when it worked, so `$?` and `&&` work as with any command.

There is nobody to ask. A call that would need your permission is refused unless you allowed it beforehand, in the settings or with `--allowedTools`. So a headless run does only what you named, and a run that needs to edit a file you did not allow simply does not edit it.

Use it for small jobs that repeat and have a clear end: a summary of the last commits, a look at a diff before you commit. Talks with back and forth stay in a normal session.

Try every headless call by hand before you put it in a script, and allow only the tools that job needs. `claude --help` lists the flags of your version.

## example
The flags for one-shot use are in the help.

```bash
claude --help | grep -o -- '--print' | head -1
claude --help | grep -o -- '--output-format' | head -1
```

```output
--print
--output-format
```

`-p` is the short form of `--print`.

## exercise
Run Claude twice as a command: once alone, once at the end of a pipe. Then check its exit code.

In a terminal, type `cd /tmp/agents-demo`. Type `claude -p "say hello in five words"` and read the answer. Type `echo $?`. Then type `git log --oneline | claude -p "summarise these commits in one line"`. Which of these three jobs suits a headless run: a daily summary of your commits, a long talk about a design, a check of your diff before each commit?

```hint
A headless job has one clear question and one clear end.
```

```answer
The first run prints five words and returns to the prompt; echo $? prints 0. The pipe sends the commit list as input, and the answer is one line about it.

The daily summary and the pre-commit check suit headless runs: one question, one answer. The design talk needs a back and forth, so it belongs in a normal session.
```

## quiz
```quiz
q: Which flag prints the answer and exits?
a: -p (--print)
```

```quiz
q: A headless run needs to edit a file, and you allowed nothing. What happens?
a: The edit is refused; the file stays as it was.
```

```quiz
q: Which output format is for a script that reads fields?
a: json
```

## mistakes
- Putting a headless call in a script before trying it by hand: the script fails in ways you never saw. Run it in the terminal first.
- Allowing every tool to make it work: the run can then do anything. Name only the tools the job needs.
- Expecting a question back: nobody is there to answer, so it stops or refuses. Put everything it needs in the prompt.

## next
Next, worktrees: a second copy of the folder for a second job.
