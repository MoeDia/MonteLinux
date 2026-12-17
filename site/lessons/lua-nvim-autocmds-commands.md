---
id: lua-nvim-autocmds-commands
title: Lua in Neovim: autocommands and commands
part: programming
order: 570
minutes: 20
needs: [lua-nvim-options-keymaps]
---
## idea
Some things should happen by themselves: when a file is saved, when a window opens, when a file of some type is loaded. Neovim calls those moments events, and a function can wait for one.

```term Neovim autocommand
a function Neovim calls each time an event happens, made with `nvim_create_autocmd`.
```

The first argument is the event, such as `BufWritePre` (just before a file is saved), `FileType`, or `User`, which only your own code fires. The second is a table: `pattern` says which files or names, `callback` is the function. Neovim hands the function one table about the event, with fields such as `ev.match`, `ev.file` and `ev.buf`.

```term augroup
a named bucket of autocommands; making it again with `clear = true` empties it first, so nothing runs twice.
```

Without a group, loading the same file twice would add the callback twice, and it would then run twice.

```term Neovim user command
a colon command of your own, made with `nvim_create_user_command`; its name starts with a capital letter.
```

`nargs = 1` means the command takes one word. Its function receives a table; `o.args` is the text typed after the name.

```term API
the functions a program offers for other code to call.
```

These calls are Neovim's API, under `vim.api`. They exist only inside Neovim, so these files run with `nvim -l`, not with `lua`. Keep the real work in a module's function and let the autocommand or command only call it; the next lesson's plugin is built that way. See `:help nvim_create_autocmd()` and `:help autocmd-events`.

## example
In `~/code/lua`, open `nvim events.lua` and type:

```lua
local group = vim.api.nvim_create_augroup("mine", { clear = true })
vim.api.nvim_create_autocmd("User", {
  group = group,
  pattern = "Ping",
  callback = function(ev)
    print("got " .. ev.match)
  end,
})
vim.api.nvim_create_user_command("Hello", function(o)
  print("hello " .. o.args)
end, { nargs = 1 })
vim.api.nvim_exec_autocmds("User", { pattern = "Ping" })
vim.cmd("Hello world")
```

```bash
nvim --clean -l events.lua 2>&1
```

```output
got Ping
hello world
```

`nvim_exec_autocmds` fires the event by hand; `vim.cmd` runs a colon command. To see what waits on an event in the real editor, type `:autocmd BufWritePre` inside Neovim. This PC's config formats code on save, so you will find an entry there.

## exercise
First, predict: a file makes a group, one autocommand in it on `User` with pattern `X` that prints `x`, and fires the event once. How many times does `x` print? Write the three lines and run them.

Then write `cmds.lua`. Make an augroup `"mine"`. In it, an autocommand on the `User` event with pattern `"Saved"` whose callback prints `saved`. Make the user command `Greet` with `nargs = 1` that prints `"hi " .. o.args`. Fire the event with `vim.api.nvim_exec_autocmds`, then run `vim.cmd("Greet ada")`. Run it with `nvim --clean -l cmds.lua 2>&1`.

Last, fire the event twice. Does `saved` print twice? Then what does `clear = true` protect you from?

```hint
The autocommand: `vim.api.nvim_create_autocmd("User", { group = g, pattern = "Saved", callback = function() print("saved") end })`.
```

```answer
The warm-up prints x once: one event, one call.

cmds.lua:

local g = vim.api.nvim_create_augroup("mine", { clear = true })
vim.api.nvim_create_autocmd("User", {
  group = g,
  pattern = "Saved",
  callback = function()
    print("saved")
  end,
})
vim.api.nvim_create_user_command("Greet", function(o)
  print("hi " .. o.args)
end, { nargs = 1 })
vim.api.nvim_exec_autocmds("User", { pattern = "Saved" })
vim.cmd("Greet ada")

It prints:
saved
hi ada

Firing the event twice prints saved twice: two events, two calls. That is right. clear = true matters only when the group is made again, for example when you reload the file: it removes the old autocommands first, so the callback is not added a second time.
```

## quiz
```quiz
q: What does `clear = true` do?
a: It empties the group before it is filled again, so reloading a file does not add every autocommand twice.
```

```quiz
q: What is passed to an autocommand's callback?
a: One table about the event, with fields such as `match`, `file` and `buf`.
```

```quiz
q: How must a user command's name start?
a: With a capital letter.
```

## mistakes
- Leaving out the group, or making it with `clear = false`. Reloading the file runs every callback twice. Always use a group with `clear = true`.
- Naming a user command in lower case. Neovim refuses it: the name must start with a capital letter.
- Forgetting `nargs`. The command then refuses any argument. Set `nargs = 1`, or `"*"` for any number.

## next
Next, a small Neovim plugin of your own, tested without a screen.
