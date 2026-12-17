---
id: harmony-data-between
title: Harmony, data between programs
part: projects
order: 30
minutes: 15
needs: [harmony-same-program]
---
## idea
Programs hand each other bytes, and nothing else. Text is an agreement about which numbers mean which letters.

```term byte
8 bits: one small number from 0 to 255; memory and files are rows of them
```

```term UTF-8
the usual way to store text as bytes on Linux: one to four bytes for each character
```

In `café`, the c, a and f are one byte each: 63, 61, 66 in hex. The é takes two: c3 a9. Read with another agreement, the same two bytes show as Ã©. So bytes and letters are counted apart: `wc -c` counts bytes, `wc -m` counts characters.

On one PC, bytes travel three ways. A pipe: one program's output is the next one's input, and the kernel carries it. A file: one program writes, another reads later. An exit code: one number, saying whether it worked.

```term exit code
the number a command ends with: 0 when it worked, 1 to 255 when it did not; $? shows the last one
```

JSON is the shape many programs share for data with parts.

```term JSON
text with a fixed shape for data: braces for things, brackets for lists, quotes around words
```

One program writes `{"name":"mochi","age":3}`. Another, in any language, reads it and takes out `name`. Bash is the glue: it starts the programs, joins them with pipes and reads their exit codes.

In a pipe, `$?` holds only the last program's code. The others are in `${PIPESTATUS[@]}`.

## example
The bytes behind one word with an accent.

```bash
printf 'café' | od -An -tx1
```

```output
 63 61 66 c3 a9
```

`od` prints each byte as two hex digits: four letters, five bytes.

## exercise
One file, two readers in two languages, and an exit code that tells you when the data is broken.

In `~/code/harmony`, first predict, then type `printf 'café\n' | wc -c` and the same with `wc -m`.

Type `echo '{"name":"mochi","age":3}' > pet.json` and `jq -r .name pet.json`. Then type `nvim age.py` and write:

```python
import json

with open("pet.json") as f:
    print(json.load(f)["age"])
```

Save and quit, and type `python3 age.py`. Last, type `echo '{"name"' | jq .` and then `echo $?`. What number does jq leave when the shape is broken?

```hint
The newline counts too, in both counts.
```

```answer
wc -c prints 6 (c, a, f, two bytes for é, a newline); wc -m prints 5.
jq -r .name prints mochi; python3 age.py prints 3. Two programs in two languages read one file.
jq prints an error about the broken input, and echo $? prints 5: not 0, so it failed.
```

## quiz
```quiz
q: How many bytes is é in UTF-8?
a: Two.
```

```quiz
q: In a pipe, whose exit code does $? hold?
a: Only the last program's. The others are in ${PIPESTATUS[@]}.
```

```quiz
q: What carries the bytes from echo to jq in echo '{}' | jq .?
a: A pipe, kept by the kernel.
```

## mistakes
- Counting letters with `wc -c`: it counts bytes, and é is two. Use `wc -m` for characters.
- Ignoring the exit code: a tool can print something and still have failed. Check `$?`, or join commands with `&&`.
- Taking `$?` for the whole pipe: it is only the last program's code. Read `${PIPESTATUS[@]}`.

## next
Next, the C ABI: how one language calls functions written in another.
