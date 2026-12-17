---
id: lua-strings
title: Lua strings and string.format
part: programming
order: 140
minutes: 20
needs: [lua-values-nil]
---
## idea
Two dots join strings: `"hello, " .. name`. A hash before a string gives its length in bytes: `#"Ada"` is 3. A string never changes; joining makes a new one.

The hash counts bytes, not letters. A letter with an accent, such as é, takes two bytes, so `#"café"` is 5.

`string.format` fills placeholders in a template. A placeholder is a percent sign and a letter. `%s` is for text, `%d` for a whole number, and `%.1f` for a decimal with one digit after the point. The values come after the template, in the same order as the placeholders.

```term placeholder
a spot in a template, such as %s, where string.format puts the next value
```

Lua 5.4 keeps two kinds of number. A whole number is an integer. The slash always gives a float, so `10 / 2` is `5.0`. Two slashes divide and round down, so `10 // 3` is `3`.

```term integer
a whole number, written without quotes or a point, such as 7
```
```term float
a number with a decimal point, such as 3.5
```

Neovim runs an older Lua (LuaJIT, close to Lua 5.1). It has one number type and no `//`. There, `10 / 2` prints `5`. The `lua` command in the terminal is 5.4.

## example
Join text, measure it, and fill a template. Run `mkdir -p ~/code/lua && cd ~/code/lua`, then save this as `strings.lua`:

```lua
local name = "Ada"
local greeting = "hello, " .. name
print(greeting)
print(#greeting)
print(string.format("%s has %d lives", name, 3))
print(string.format("%.1f", 2 / 3))
print(10 / 2, 10 // 3)
```

Run `lua strings.lua`:

```output
hello, Ada
10
Ada has 3 lives
0.7
5.0	3
```

When `print` gets two values, it puts a tab between them.

## exercise
In `~/code/lua`, write `card.lua`. Make `local book = "Ulysses"` and `local pages = 730`. Print one line with `string.format` that reads `Ulysses has 730 pages`, using `%s` and `%d`. Then print the length of `book`. Run `lua card.lua`.

Then try `print(string.format("%d", 2.5))` and read the error. Change it to `2.0`. Why does one work and the other not?

```hint
The template comes first, then the values after commas, in the same order as the placeholders.
```

```answer
local book = "Ulysses"
local pages = 730
print(string.format("%s has %d pages", book, pages))
print(#book)

It prints "Ulysses has 730 pages" and then 7.

2.0 is a float that holds a whole value, so %d accepts it and prints 2. 2.5 has a fraction, so Lua stops with "number has no integer representation".
```

## quiz
```quiz
q: Which sign joins two strings?
a: Two dots: ..
```
```quiz
q: What does #"Lua" give?
a: 3
```
```quiz
q: What does 7 // 2 give in Lua 5.4?
a: 3
```
```quiz
q: What does 10 / 2 print in Lua 5.4?
a: 5.0
```

## mistakes
- Using a plus to join text: Lua tries to add, and `"a" + "b"` fails with an error about arithmetic on a string. Join with two dots.
- Putting a placeholder and its value in different orders: the first placeholder takes the first value, so the text comes out wrong or `%d` fails. Keep the values in the order of the placeholders.
- Expecting `10 / 2` to print `5`: in Lua 5.4 the slash always gives a float, `5.0`. Use `//` when you want a whole number.

## next
Next: tables as lists, Lua's one structure for many things.
