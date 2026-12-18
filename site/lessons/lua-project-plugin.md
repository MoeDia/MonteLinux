---
id: lua-project-plugin
title: A small Neovim plugin of your own
part: programming
order: 810
minutes: 25
needs: [lua-nvim-autocmds-commands, lua-modules-require, lua-errors-pcall]
---
## idea
```term plugin
a Lua module that Neovim loads with `require` and that adds one thing to the editor.
```

This plugin counts the words in the open file, and it has three parts. `wordcount.lua` is the module. `test.lua` proves it works. `README.md` tells the next reader what it is.

The module has two functions on `M`. `count(text)` is pure: text in, number out, no editor needed, so its test needs no editor either. `setup()` is the only part that touches Neovim: it makes the command `:WordCount`, and that command only calls `count`.

```term gmatch
`text:gmatch(pattern)` walks each piece of text that matches; `%S+` is a run of characters that are not spaces.
```

This split is the lesson. The pure function is easy to test. The editor part is a few lines you can read at a glance. `test.lua` calls `count` with known text and uses `assert`, which stops with a message when a result is wrong.

A plugin other people install keeps its module under a folder named `lua/`, and Neovim finds it through its runtime path (see `:help lua-module-load`). Here the files sit flat in one folder so `nvim -l` finds them with no setup. The shape is the same either way: pure work in functions, a `setup` that registers the command, a test that needs no editor, and a README.

## example
In `~/code/lua`, open `nvim count_demo.lua` and type a pure function with a tiny test of its own:

```lua
local M = {}
function M.count(text)
  local n = 0
  for _ in text:gmatch("%S+") do
    n = n + 1
  end
  return n
end

local passed = 0
local function check(got, want)
  assert(got == want, "wanted " .. want .. ", got " .. got)
  passed = passed + 1
end
check(M.count(""), 0)
check(M.count("red  blue\nred"), 3)
print(passed .. " passed")
```

This file uses no `vim`, so plain Lua runs it:

```bash
lua count_demo.lua
```

```output
2 passed
```

## exercise
First, predict: how many pieces does `%S+` find in `"a  b"`, with two spaces? Why not 3? Check with `lua -e`.

Then build the plugin in `~/code/lua`, in three files.

`wordcount.lua`: a module with `M.count(text)` from the example, and `M.setup()`, which makes the command `WordCount` with `vim.api.nvim_create_user_command`. The command's function reads the open file with `vim.api.nvim_buf_get_lines(0, 0, -1, false)`, joins the lines with `table.concat(lines, "\n")`, and prints the count followed by `" words"`. Its last argument is `{}`. End the file with `return M`.

`test.lua`: require `wordcount`, write `check(got, want)` as in the example, and check that `count("")` is 0 and `count("red  blue\nred")` is 3. Call `setup()`. Put two lines into the buffer with `vim.api.nvim_buf_set_lines(0, 0, -1, false, { "one two", "three" })`, run `vim.cmd("WordCount")`, and print how many checks passed.

`README.md`: one line on what the plugin does and how to test it.

Run `nvim --clean -l test.lua 2>&1`. Then make one expected number wrong and run it again: which line does the message name? Put it back.

```hint
`vim.fn.exists(":WordCount")` gives 2 when the command exists, so you can check the command too: `check(vim.fn.exists(":WordCount"), 2)`.
```

```answer
lua -e 'local n = 0 for _ in ("a  b"):gmatch("%S+") do n = n + 1 end print(n)' prints 2. %S+ takes a whole run of characters that are not spaces, so the two spaces only end the first run: the pieces are "a" and "b".

wordcount.lua:

local M = {}

function M.count(text)
  local n = 0
  for _ in text:gmatch("%S+") do
    n = n + 1
  end
  return n
end

function M.setup()
  vim.api.nvim_create_user_command("WordCount", function()
    local lines = vim.api.nvim_buf_get_lines(0, 0, -1, false)
    print(M.count(table.concat(lines, "\n")) .. " words")
  end, {})
end

return M

test.lua:

local wc = require("wordcount")
local passed = 0
local function check(got, want)
  assert(got == want, "wanted " .. want .. ", got " .. got)
  passed = passed + 1
end

check(wc.count(""), 0)
check(wc.count("red  blue\nred"), 3)
wc.setup()
vim.api.nvim_buf_set_lines(0, 0, -1, false, { "one two", "three" })
check(vim.fn.exists(":WordCount"), 2)
vim.cmd("WordCount")
print(passed .. " passed")

README.md:

wordcount: counts the words in the open file with :WordCount. Test: nvim --clean -l test.lua

nvim --clean -l test.lua 2>&1 prints:
3 words
3 passed

With a wrong expected number, assert stops the run and the message names test.lua and the line of the failing check call, with "wanted ..., got ...".
```

## quiz
```quiz
q: Why is `count` a separate function from the command?
a: A pure function can be tested without the editor. The command only calls it.
```

```quiz
q: What does `assert` do when its first argument is false?
a: It raises an error with the message, which stops the test run.
```

```quiz
q: Which flag runs a Lua file in Neovim with no screen?
a: `nvim -l file.lua`
```

## mistakes
- Putting the counting inside the command's function. The test then needs a running editor to reach it. Keep the work in `count`.
- Forgetting to call `setup()`. The command does not exist, and `vim.cmd("WordCount")` fails with "Not an editor command".
- Running `nvim -l` from another folder. `wordcount.lua` is not found. `cd ~/code/lua` first.

## next
Next: SQL, starting with a table and the question you ask it.
