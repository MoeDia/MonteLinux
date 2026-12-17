---
id: c-diff-patch
title: A change kept as a file: diff and patch
part: programming
order: 1310
minutes: 25
needs: [c-config-header, git-log-diff]
---
## idea
A patch is a change written down as a file. `diff -u` compares an old file with a new one and prints what changed. Saved to a file, that is a patch, and `patch` or `git apply` can make the same change again, on another copy, on another day.

```term patch
a file listing changes to files: lines removed start with -, lines added with +, between unchanged lines.
```

A patch is made of hunks. Each starts with an `@@` line: `@@ -23,6 +23,6 @@` says "in the old file, 6 lines from line 23; in the new one, 6 lines from line 23". The lines that start with a space are unchanged context, three above and three below each change.

```term hunk
one block of a diff or a patch: an `@@` line saying where it starts, then its lines.
```

```term context lines
the unchanged lines a patch shows around a change, so the place can be found again.
```

The context is what makes a patch travel. If the file has moved by a few lines, the tool finds the context nearby and applies the change there. If the context itself has changed, it stops rather than guess.

`patch -p1 < file.patch` applies a patch; `-p1` drops the first folder from each path in it, so `greet/greet.c` becomes `greet.c`. In a git repository, `git diff` writes the patch and `git apply` reads it. `git apply --check` tests a patch without changing anything, and `-R` undoes one.

Patches are for your own code, or for a copy of someone's program that you build yourself. The programs Void installs are never patched on this PC: an update would replace them anyway.

## example
Use the greet program from the last lesson. Copy it, change one line in the copy, and compare:

```bash
cd ~/code/c
cp -r greet greet-new
nvim greet-new/greet.c
```

In the copy, change the `printf` line so it ends the greeting with `!`: `%s%s, %s!%s\n`. Save, then:

```bash
diff -u greet/greet.c greet-new/greet.c
```

```output
--- greet/greet.c	(date and time)
+++ greet-new/greet.c	(date and time)
@@ -23,6 +23,6 @@
             text = greetings[i].text;
         }
     }
-    printf("%s%s, %s%s\n", color, text, name, PLAIN);
+    printf("%s%s, %s!%s\n", color, text, name, PLAIN);
     return 0;
 }
```

Save it as a patch and apply it to the original. `diff` comes with Void's base system, but `patch` may not: if `command -v patch` prints nothing, install it with `sudo xbps-install patch`.

```bash
diff -u greet/greet.c greet-new/greet.c > shout.patch
cd greet
patch -p1 < ../shout.patch
make && ./greet
```

```output
patching file greet.c
gcc -std=c23 -Wall -Wextra -Werror -g -o greet greet.c
Good evening, friend!
```

`patch -R -p1 < ../shout.patch` takes it out again.

## exercise
Now the git way, with a change that spans two files. In `~/code/c/greet`, undo the last patch, then make a repository of the three files you wrote:

```bash
patch -R -p1 < ../shout.patch
git init
git add greet.c config.def.h Makefile
git commit -m "Greet by the hour"
```

Add a setting, `exclaim`: a line `static const bool exclaim = true;` in config.def.h under `color`, and in greet.c a printf that adds `"!"` when it is true and `""` when not. Save the change with `git diff > ../exclaim.patch`, then throw it away with `git restore greet.c config.def.h`. Check that the patch applies, apply it, and run `make`. Read gcc's error carefully, fix it, and run `./greet`.

```hint
The new printf: `printf("%s%s, %s%s%s\n", color, text, name, exclaim ? "!" : "", PLAIN);`. For the error: which config file does greet.c include, and did the patch touch it?
```

```answer
exclaim.patch looks like this (the index numbers differ):

diff --git a/config.def.h b/config.def.h
--- a/config.def.h
+++ b/config.def.h
@@ -1,5 +1,6 @@
 static const char *name = "friend";
 static const char *color = GREEN;
+static const bool exclaim = true;
 static const struct greeting greetings[] = {
     {.from = 0, .text = "Good night"},
     {.from = 5, .text = "Good morning"},
diff --git a/greet.c b/greet.c
--- a/greet.c
+++ b/greet.c
@@ -23,6 +23,6 @@ int main(void)
             text = greetings[i].text;
         }
     }
-    printf("%s%s, %s%s\n", color, text, name, PLAIN);
+    printf("%s%s, %s%s%s\n", color, text, name, exclaim ? "!" : "", PLAIN);
     return 0;
 }

Apply it:

git apply --check ../exclaim.patch
git apply ../exclaim.patch
make

gcc stops: 'exclaim' undeclared. The patch added the setting to config.def.h, but greet.c includes config.h, which was copied earlier. Add the same line to config.h:

static const bool exclaim = true;

Then make && ./greet prints the greeting with a "!". To undo the whole patch: git apply -R ../exclaim.patch
```

## quiz
```quiz
q: What is one `@@` block of a patch called?
a: A hunk.
```

```quiz
q: What does `-p1` tell `patch`?
a: To drop the first folder from each path in the patch, so `greet/greet.c` becomes `greet.c`.
```

```quiz
q: Which `git apply` option tests a patch without changing any file?
a: `--check`
```

## mistakes
- Adding a new setting to config.def.h only. Your config.h, copied earlier, lacks it, and gcc says it is undeclared. Add the line to config.h too.
- Applying the same patch twice. The second time the change is already there, and the tool stops or asks to reverse it. Check first with `git apply --check`.
- Running `git diff > x.patch` with other changes in the folder. They all land in the patch. Name the files, `git diff greet.c config.def.h`, or commit the rest first.
- Patching a program Void installed. An update replaces it. Keep patches for your own code.

## next
Next, the C track is done: go on to Rust, which keeps C's speed and lets the compiler catch these memory bugs for you.
