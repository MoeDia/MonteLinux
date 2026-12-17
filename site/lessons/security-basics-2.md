---
id: security-basics-2
title: Keys need permissions
part: programming
order: 520
minutes: 15
needs: [security-basics-1]
---
## idea
Every file belongs to one user, its owner, and to one group. Its permission bits say who may do what.

```term permission bits
three digits for owner, group and everyone else; each digit adds read 4, write 2, execute 1
```

So 6 is read and write, 4 is read only, 0 is nothing. 644 means: you read and write, the others read. On Void a new file is 644, because `/etc/profile` sets `umask 022`: it takes write away from group and others. A new folder gets 755.

`stat -c %a FILE` prints the digits. `stat -c %A FILE` prints them as letters: `-rw-r--r--` is 644. The first character is the kind: - a file, d a folder. Then three letters for each digit: r read, w write, x execute, a dash where a right is missing.

```term chmod
changes a file's permission bits: chmod 600 FILE, or chmod +x FILE for run
```

A file that holds a key should be 600: read and write for you, nothing for anyone else. `export NAME=value` in it puts the variable in bash's own list, so every program bash starts gets a copy. To load such a file, bash runs it inside itself: `. FILE`, a dot and a space.

For a key you really use, give it a file of its own outside any project, such as `~/.config/dues/secrets.sh`, mode 600. To load it in every new terminal, add the line `. ~/.config/dues/secrets.sh` to `~/.bashrc.local`: this PC's `~/.bashrc` reads that file when it exists. Practise with made-up values only.

## example
A file with a made-up key: new, everyone may read it; after `chmod 600`, only you.

```bash
cd ~/code/security
printf 'export APP_KEY=abc123\n' > secrets.sh
stat -c %a secrets.sh
chmod 600 secrets.sh
stat -c %a secrets.sh
stat -c %A secrets.sh
```
```output
644
600
-rw-------
```

## exercise
Put a made-up key in a file only you can read, load it into bash, and let key.py from the last lesson find it.

Press Super+Enter: a terminal opens. Type `cd ~/code/security` and press Enter. Type `nvim secrets.sh`, press i, type `export APP_KEY=abc123`, press Esc and type `:wq`. Check its bits with `stat -c %A secrets.sh`, set them to 600, and check again.

Now use it. Run `python3 key.py`. Then type `. ./secrets.sh` and press Enter: nothing shows. Run `python3 key.py` again.

Last, think: your secrets.sh is 600, but its folder is `drwxrwxrwx`: everyone may write in it. Can another user read the key? Can they make your next `. ./secrets.sh` run their own commands?

```hint
A file's bits guard what is in it. The folder's bits guard which names the folder holds.
```

```answer
stat -c %A secrets.sh shows -rw-r--r-- at first. chmod 600 secrets.sh, then stat shows -rw-------.

python3 key.py prints no key. After . ./secrets.sh it prints key of 6 characters: the key came from a file only you can read, and no command line held it.

The folder: others cannot read the key, the file says 600. But writing in the folder lets them delete secrets.sh and put their own file there under the same name; your next . ./secrets.sh would run whatever they wrote. chmod 700 on the folder closes that hole.
```

## quiz
```quiz
q: Which permission bits make a file readable and writable by you alone?
a: 600
```
```quiz
q: Which command prints a file's permission bits as digits?
a: stat -c %a FILE
```
```quiz
q: What does stat -c %A show for a file with 644?
a: -rw-r--r--
```
```quiz
q: Why does bash secrets.sh not give your shell the key?
a: A child bash runs the exports and they vanish with it. Only . ./secrets.sh runs the file in your own shell.
```

## mistakes
- Writing a real key first and running `chmod 600` after: for that moment the file was readable. Type `umask 077` in that terminal first; new files are then 600 from the start.
- Committing secrets.sh into a repository: 600 means nothing once it is pushed. Keep it outside the project, or name it in `.gitignore`.
- Running `bash secrets.sh`: a child bash runs the exports and they vanish with it. Use `. ./secrets.sh`.

## next
Next: a small tool that puts tests, permissions and a key from the environment together.
