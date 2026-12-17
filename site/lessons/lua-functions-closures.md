---
id: lua-functions-closures
title: Lua functions and closures
part: programming
order: 680
minutes: 20
needs: [lua-tables-maps]
---
## idea
`function` makes a function. In Lua a function is a value like any other: it can sit in a local name, in a table, or be passed to another function. `return` hands values back, and it may hand back several at once.

```term Lua function
a named piece of work; it takes values in and may hand values back.
```

A function written inside another function can use the outer one's local names. When the outer function ends, the inner one keeps those names alive. That pair is a closure.

```term Lua closure
a function together with the outer local names it uses; they stay alive as long as it does.
```

Each call of the outer function makes a fresh set of local names. So two closures made by two calls count apart: they do not share anything.

Write `local function name`, not a bare `function name`. A bare one is global: any file can see it and change it by accident.

The full rules are in the [Lua 5.4 manual, function definitions](https://www.lua.org/manual/5.4/manual.html#3.4.11).

## example
Open a terminal with `Super+Return` and make a practice folder:

```bash
mkdir -p ~/code/lua && cd ~/code/lua
nvim funcs.lua
```

Press `i` and type this. One function returns two values; the other remembers a count:

```lua
local function area(w, h)
  return w * h, w + h
end
local a, sum = area(3, 4)
print(a, sum)

local function counter()
  local n = 0
  return function()
    n = n + 1
    return n
  end
end
local next_id = counter()
print(next_id(), next_id(), next_id())
```

Press Esc, type `:wq` and press Enter. Run it:

```bash
lua funcs.lua
```

```output
12	7
1	2	3
```

A function can also live in a table and be called from there:

```bash
lua -e 'local t = { hi = function() return "hi" end } print(t.hi())'
```

```output
hi
```

## exercise
First, predict: you make two counters, `local a = counter()` and `local b = counter()`, then run `print(a(), a(), b())`. What does it print? Add those lines to `funcs.lua` and check.

Then write `greet.lua` with two functions: `greet(name)`, which returns `"hello, "` joined to the name, and `double(n)`, which returns `n * 2`. Print `greet("Ada")` and `double(21)`.

Last, write `adder(k)`, which returns a function that adds `k` to its argument. Make `local plus5 = adder(5)` and print `plus5(10)`. Which name does the inner function keep alive?

```hint
adder returns a function: `return function(x) return x + k end`. The `k` comes from adder's own argument.
```

```answer
The two counters print 1, 2 and 1, with tabs between them: b has its own n, which starts at 0.

greet.lua:

local function greet(name)
  return "hello, " .. name
end
local function double(n)
  return n * 2
end
print(greet("Ada"))
print(double(21))

lua greet.lua prints:
hello, Ada
42

The adder:

local function adder(k)
  return function(x)
    return x + k
  end
end
local plus5 = adder(5)
print(plus5(10))

It prints 15. The inner function keeps k: adder has finished, yet plus5 still sees k as 5, because the closure holds it.
```

## quiz
```quiz
q: Can a Lua function return two values?
a: Yes: `return a, b`, and the caller writes `local x, y = f()`.
```

```quiz
q: What is a closure?
a: A function together with the outer local names it uses. They stay alive as long as the function does.
```

```quiz
q: What does a function without `return` give back?
a: `nil`
```

## mistakes
- Forgetting `return`. The function hands back nothing, and the caller sees `nil`. Check the last line of the function.
- Leaving out `local` before `function`. The name becomes global and can clash with another file. Write `local function`.
- Expecting two counters to share a count. Each call of `counter()` makes its own `n`; share a count by making one counter and passing it around.

## next
Next, modules: a file that hands back a table of functions.
