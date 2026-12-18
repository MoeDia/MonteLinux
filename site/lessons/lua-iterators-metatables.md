---
id: lua-iterators-metatables
title: Lua iterators and metatables
part: programming
order: 720
minutes: 20
needs: [lua-errors-pcall]
---
## idea
`for k in f do` calls `f()` each round and stops when it gives `nil`. So any closure that remembers its place, and gives `nil` at the end, is an iterator. `ipairs` and `pairs` work the same way.

```term Lua iterator
a function the generic `for` calls each round until it returns `nil`.
```

A metatable is a second table attached to the first with `setmetatable`. When a key is missing, Lua looks at the metatable's `__index`. When `__index` is a table, the key is looked up there.

```term Lua metatable
a table attached to another with `setmetatable`; its `__index` names where to look for missing keys.
```

That gives you defaults. In the example below, `cfg.color` is not in `cfg`, so Lua finds it in `defaults`. `cfg.shape` is in neither, so it is `nil`. Writing `cfg.color = "blue"` puts the key into `cfg` itself and leaves `defaults` alone.

Light use is enough for now. Neovim's own Lua leans on this for options and defaults, which is where the next lessons go. The rules are in the Lua 5.4 manual: [the for statement](https://www.lua.org/manual/5.4/manual.html#3.3.5) and [metatables](https://www.lua.org/manual/5.4/manual.html#2.4).

## example
In `~/code/lua`, open `nvim upto.lua` and type:

```lua
local function upto(n)
  local i = 0
  return function()
    i = i + 1
    if i <= n then
      return i
    end
  end
end
for k in upto(3) do
  io.write(k, " ")
end
print()

local defaults = { color = "red" }
local cfg = setmetatable({ size = 9 }, { __index = defaults })
print(cfg.size, cfg.color, cfg.shape)
```

```bash
lua upto.lua
```

```output
1 2 3 
9	red	nil
```

`getmetatable` hands back the metatable you attached:

```bash
lua -e 'local m = {} local t = setmetatable({}, m) print(getmetatable(t) == m)'
```

```output
true
```

## exercise
First, predict: with `t = setmetatable({}, { __index = { a = 1 } })`, what does `print(t.a, t.b)` show? Try it with `lua -e`.

Then write `iter.lua`. In it, `evens(n)` returns a closure that gives 2, 4, 6 and so on up to `n`, then `nil`. Loop over `evens(6)` and print each number. Then make `local opts = setmetatable({}, { __index = { tabs = 4 } })` and print `opts.tabs`.

Last, set `opts.tabs = 2` and print it again. Is the default table changed? Then say in your own words how a `for` loop knows when to stop, and how a missing key finds its default.

```hint
The closure adds 2 each round: `i = i + 2`, then returns `i` only while `i <= n`.
```

```answer
print(t.a, t.b) shows: 1	nil

iter.lua:

local function evens(n)
  local i = 0
  return function()
    i = i + 2
    if i <= n then
      return i
    end
  end
end
for k in evens(6) do
  print(k)
end
local opts = setmetatable({}, { __index = { tabs = 4 } })
print(opts.tabs)
opts.tabs = 2
print(opts.tabs)

lua iter.lua prints 2, 4, 6, 4 and 2, one per line.

The default table is not changed: the assignment puts tabs = 2 into opts itself, and the default still says 4.

In words: the loop calls the function each round and stops when it gives nil; the closure remembers its place. A missing key is looked up in the metatable's __index; writing a key changes only the table itself.
```

## quiz
```quiz
q: What ends a generic `for` loop?
a: The iterator function returning `nil`.
```

```quiz
q: Where does Lua look for a key a table does not have?
a: In its metatable's `__index`, when there is one.
```

```quiz
q: Does `cfg.color = "blue"` change the defaults table?
a: No. It puts `color` into `cfg` itself.
```

## mistakes
- Ending the loop with `0` or `false` instead of `nil`. The loop does not stop; only `nil` ends it.
- Expecting `#` or `pairs` to see the defaults. They look at the table itself, not at its `__index`.
- Putting `__index` in the table itself instead of in its metatable. The lookup never happens; pass it as the second argument of `setmetatable`.

## next
Next: git rebase, replaying a branch on top of newer work.
