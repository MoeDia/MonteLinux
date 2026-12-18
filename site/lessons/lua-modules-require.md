---
id: lua-modules-require
title: Lua modules and require
part: programming
order: 690
minutes: 20
needs: [lua-functions-closures]
---
## idea
Put related functions in one file. In it, make a local table `M`, hang the functions on it, and end the file with `return M`. That file is a module.

```term Lua module
a file that builds a table of functions and returns it.
```

`require("shapes")` looks for `shapes.lua`, starting in the folder you ran `lua` from. The first time, it runs the file and keeps what the file returned. The second time, it hands back the same table without running the file again.

```term require
the call that loads a Lua module once and returns its table.
```

`require` keeps each answer in the table `package.loaded`, under the module's name. That is how it knows a module is already loaded.

Keep helpers `local` inside the module file. Only what you put on `M` can be reached from outside. The rest stays private, so you can change it without breaking the files that use the module.

Neovim's own Lua settings are built the same way: a plugin is a module, and `require("name")` loads it. The details are in the [Lua 5.4 manual, modules](https://www.lua.org/manual/5.4/manual.html#6.3).

## example
In `~/code/lua`, open `nvim shapes_demo.lua`. This example keeps the module's body in `package.preload`, so it fits in one file. `require` runs that body once and keeps the answer:

```lua
package.preload["shapes"] = function()
  print("loading shapes")
  local M = {}
  function M.area(w, h)
    return w * h
  end
  return M
end
local a = require("shapes")
local b = require("shapes")
print(a.area(3, 4))
print(a == b)
```

```bash
lua shapes_demo.lua
```

```output
loading shapes
12
true
```

"loading shapes" prints once, and `a` and `b` are the same table. Now look at what is loaded at start; Lua's own `string` library is there too:

```bash
lua -e 'print(type(package.loaded), package.loaded.string == string)'
```

```output
table	true
```

## exercise
In `~/code/lua`, make two files. `mathx.lua` is a module with one function, `double(n)`, which returns `n * 2`. `main.lua` loads it with `require` and prints `mathx.double(21)`. Run `lua main.lua`.

Then add a `local function secret()` to `mathx.lua` that returns 1, but do not put it on `M`. Before you try it, predict what `print(mathx.secret)` in `main.lua` shows.

```hint
`mathx.lua` starts with `local M = {}` and ends with `return M`. The function goes on `M` between those lines.
```

```answer
mathx.lua:

local M = {}
function M.double(n)
  return n * 2
end
return M

main.lua:

local mathx = require("mathx")
print(mathx.double(21))

lua main.lua prints 42.

After adding local function secret() to mathx.lua, print(mathx.secret) prints nil. A local function is not on M, so nothing outside the file can reach it.
```

## quiz
```quiz
q: What does a Lua module return?
a: A table, usually called `M`, holding its public functions.
```

```quiz
q: What happens at the second `require` of the same name?
a: It returns the same table from `package.loaded` without running the file again.
```

```quiz
q: How do you load `mathx.lua`?
a: `require("mathx")`, without the `.lua`.
```

## mistakes
- Forgetting `return M` at the end. `require` then gives back `true`, not your table, and the first call fails with "attempt to index a boolean value".
- Writing `require("mathx.lua")`. The name has no extension; Lua adds it.
- Running `lua` from another folder. `require` looks in the folder you are in first, and does not find the file. `cd` into the project folder first.

## next
Next: a small project that counts the words in a text.
