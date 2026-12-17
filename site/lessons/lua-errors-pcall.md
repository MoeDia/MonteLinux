---
id: lua-errors-pcall
title: Lua errors and pcall
part: programming
order: 540
minutes: 20
needs: [lua-modules-require]
---
## idea
`error(message)` raises an error. The function stops, and so does every function that called it, up to the nearest `pcall`. With no `pcall` at all, the script ends: `lua` prints the message and exits with a failure code.

```term Lua error
a value raised with `error`; it stops the running code until a `pcall` catches it.
```

A string message gets the file and line put in front of it, such as `safe.lua:3: too small`. A second argument of `0` leaves the message exactly as you wrote it.

`pcall(f, arguments)` runs `f` with those arguments. If all goes well, it returns `true` and the results. If `f` raises an error, it returns `false` and the error value, and the program goes on.

```term pcall
runs a function and catches its error, returning `false` and the error value.
```

The error value may be a string or any other value, a table too. A table can carry a code and a message together.

`assert(condition, message)` is a short form. If the condition is `false` or `nil`, it raises an error with the message. Otherwise it returns its arguments.

Not everything missing is an error. A key that is not in a table is simply `nil`; return `nil` and let the caller decide. Raise an error when going on would be wrong. The rules are in the [Lua 5.4 manual, error handling](https://www.lua.org/manual/5.4/manual.html#2.3).

## example
In `~/code/lua`, open `nvim half.lua` and type:

```lua
local function half(n)
  if n % 2 ~= 0 then
    error("odd number", 0)
  end
  return n // 2
end
print(pcall(half, 8))
print(pcall(half, 7))
local ok, e = pcall(error, { code = 404 })
print(ok, e.code)
print(assert(1 + 1 == 2, "never shown"))
```

```bash
lua half.lua
```

```output
true	4
false	odd number
false	404
true	never shown
```

Errors Lua raises itself are caught the same way:

```bash
lua -e 'print(pcall(function() local x = nil; return x.y end))'
```

```output
false	(command line):1: attempt to index a nil value (local 'x')
```

## exercise
First, predict the two values that `print(pcall(error, "boom"))` shows, then run it with `lua -e`.

Then write `safe.lua`. In it, `check(n)` raises `error("too small", 0)` when `n` is below 10, and otherwise returns `n`. Print `pcall(check, 50)` and `pcall(check, 3)`.

Last, change `check` so it raises `error({ code = 7 })` instead, and print the code from the `pcall` result. What does the first value say? Also try the string message without the `0`: what changes?

```hint
For the table, keep both results: `local ok, e = pcall(check, 3)`, then print `ok` and `e.code`.
```

```answer
print(pcall(error, "boom")) shows: false	boom
(error called straight from pcall has no Lua line to add.)

safe.lua:

local function check(n)
  if n < 10 then
    error("too small", 0)
  end
  return n
end
print(pcall(check, 50))
print(pcall(check, 3))

lua safe.lua prints:
true	50
false	too small

With error({ code = 7 }):

local ok, e = pcall(check, 3)
print(ok, e.code)

prints false	7. The first value is false: the call failed, and the second value is whatever error was given.

Without the 0, the message reads safe.lua:3: too small, because Lua adds where the error was raised. A table is never changed.
```

## quiz
```quiz
q: What does `pcall` return when the function fails?
a: `false` and the error value.
```

```quiz
q: How do you pass arguments through `pcall`?
a: After the function: `pcall(f, a, b)`, not `pcall(f(a, b))`.
```

```quiz
q: What does the `0` in `error("too small", 0)` do?
a: It keeps Lua from adding the file name and line number to the message.
```

## mistakes
- Writing `pcall(half(7))` instead of `pcall(half, 7)`. The call happens before `pcall` starts, outside its protection, and the script still stops.
- Ignoring the first value. When it is `false`, the second value is a message, not a result. Always check `ok` before using the result.
- Using `error` where `nil` would do. A missing key is not an error: return `nil` and let the caller decide.

## next
Next, iterators, and a first look at metatables.
