---
id: least-privilege
title: Only the access the job needs
part: programming
order: 630
minutes: 15
needs: [security-basics-2]
---
## idea
A file nobody should change can be made read-only. Taking away the write bit costs nothing, and a slip, a bug or a stranger's program can no longer spoil it.

```term least privilege
giving a person or program only the access its job needs, and nothing more.
```

```term read-only
a file with no write bit: it can be read, and nothing can change it.
```

Ask of every program and every key: what does the job need? A report only reads, so it gets read access. A copy job copies, so it never needs to delete. A command that needs the administrator once uses `sudo` once, such as `sudo xbps-install -Su`, not a root shell that stays administrator for every line after it.

The gain is smaller damage. A mistake or a break-in can only do what the access allows. A program that cannot write cannot ruin the file.

The kernel checks the bits on every open. It asks who is acting and what the bits give that person. A program you start can do exactly what you can do, no more and no less. `id` shows who you are and which groups you are in; the bits are read against that.

Void follows the same rule for its own services. Each one is a runit service, and many of them, such as the database server, run as their own small user instead of root, so a fault in one cannot touch your files.

## example
Open a terminal with `Super+Return`. Make a practice folder and go into it:

```bash
mkdir -p ~/code/security && cd ~/code/security
```

Make a ledger, take away its write bits, and try to change it:

```bash
printf 'paid\n' > ledger.txt
chmod 444 ledger.txt
stat -c %a ledger.txt
echo oops >> ledger.txt || echo refused
cat ledger.txt
id -un
```

```output
444
bash: ledger.txt: Permission denied
refused
paid
you
```

The last line is your user name. The bits 444 give read and nothing else, to you, your group and everyone.

## exercise
First, guess: a file has mode 444, and you type `echo x >> thatfile`. Is the line added or refused?

Then, in `~/code/security`, check the ledger's bits as letters with `stat -c %A ledger.txt`. Give yourself the write bit back with `chmod 644 ledger.txt`, add the line `more`, and print the file.

Last, choose and say why. A script only counts the lines of a log: which access does it need, read, write or both? And a job needs to run one command as the administrator: why is `sudo` for that one command safer than a root shell?

```hint
In 444, each 4 is the read bit and nothing else is set.
```

```answer
The guess: refused.

stat -c %A ledger.txt
-r--r--r--

chmod 644 ledger.txt
echo more >> ledger.txt
cat ledger.txt
paid
more

The last one: the script needs read only, since it counts and never changes the log. One sudo command gives the administrator's access to that command alone; a root shell keeps it for every mistyped line after.
```

## quiz
```quiz
q: Which bit does a read-only file lack?
a: The write bit.
```

```quiz
q: Which mode is read-only for everyone?
a: 444
```

```quiz
q: A job needs the administrator once. One `sudo` command, or a root shell?
a: One `sudo` command.
```

## mistakes
- Making a file read-only, then wondering why your own edit is refused. Give yourself the write bit back first: `chmod u+w FILE`.
- Using a root shell for one job. Every later mistake then runs as the administrator. Put `sudo` in front of the one command instead.
- Giving a key or a program more access than the job needs. A leak or a bug then costs more. Start from nothing and add only what fails.

## next
Next, a small project where these ideas meet.
