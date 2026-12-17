---
id: lua-values-nil
title: Lua values, local, and nil
part: programming
order: 640
minutes: 20
needs: [bash-pipes-redirects]
---
## idea
Lua is a small language. Neovim runs it for its settings and plugins, and this PC has Lua 5.4: the command is `lua`.

`local` makes a name that lives in this file only. Always write `local`. A name without it is global, and every file can reach it.

```term local
makes a name that is private to its block or file; without it, the name is global
```

A value has a type, and `type()` tells it. The type names are string, number, boolean, nil, table and function.

```term nil
the value that means "nothing here"; a name that was never given a value holds nil
```

Only two values count as false: `nil` and `false`. Everything else counts as true, even `0` and the empty string `""`. Python and bash differ here, so this catches people coming from either.

A name is not tied to one type. After `local x = 3` you may write `x = "three"`. Lua does not stop you; you stop yourself. The value carries its type, and the name is only a label stuck on it, so the label can move to a value of another type.

Reading a name nobody gave a value is not an error in Lua. You simply get `nil`.

## example
A name, three values, and a name with nothing. Make a folder for Lua and open a file:

```bash
mkdir -p ~/code/lua && cd ~/code/lua
nvim first.lua
```

Press `i`, type these lines, press Esc, type `:wq` and press Enter.

```lua
local name = "Ada"
local lives = 3
local boss
print(type(name))
print(type(lives))
print(boss)
print(type(boss))
if 0 then print("0 counts as true") end
if nil then print("yes") else print("nil counts as false") end
```

Run it with `lua first.lua`:

```output
string
number
nil
nil
0 counts as true
nil counts as false
```

## exercise
In `~/code/lua`, write `vals.lua`. Make `local name = "Ada"` and `local lives = 3`. Print `name`. Print `type(lives)`. Make `local boss` with no value and print `type(boss)`. Run `lua vals.lua`: you should see three lines.

Then predict before you try: add `if boss then print("a boss waits") else print("no boss") end`. What prints? Change `local boss` to `local boss = false`. Does the output change?

```hint
nil and false are the only two false values.
```

```answer
local name = "Ada"
local lives = 3
print(name)
print(type(lives))
local boss
print(type(boss))

It prints Ada, number, nil.

The if line prints "no boss" both times. A boss that was never given a value holds nil, a boss made as false holds false, and both take the else branch.
```

## quiz
```quiz
q: Which two values count as false in Lua?
a: nil and false
```
```quiz
q: What does local do?
a: It keeps the name private to its file or block.
```
```quiz
q: What does type(nil) give?
a: nil (as a string: "nil")
```

## mistakes
- Forgetting `local`: the name becomes global, and another file can overwrite it. Write `local` every time you make a name.
- Thinking `0` is false, as in bash: in Lua the `if` runs. Test for the value you mean, such as `if lives == 0 then`.
- Reading a name nobody gave a value, often a typo: you get `nil`, not an error, and the bug shows up later. When a value is unexpectedly `nil`, check the spelling of the name first.

## next
Next: strings, the text values, and how to join and format them.
