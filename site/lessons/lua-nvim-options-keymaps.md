---
id: lua-nvim-options-keymaps
title: Lua in Neovim: options and keymaps
part: programming
order: 560
minutes: 20
needs: [lua-iterators-metatables, nvim-daily-keys]
---
## idea
Neovim runs Lua itself, so the language you just learnt now changes the editor. A setting is one assignment; a key is one call.

`vim.o` is the table of Neovim's options: `vim.o.shiftwidth = 2` is the same as `:set shiftwidth=2`. Strings, numbers and true or false go in as they are. For an option that is a list, `vim.opt` takes a Lua table and gives it methods: `vim.opt.listchars:get()` reads it back as a table.

`vim.g` holds global variables. `vim.g.mapleader` is the one Neovim reads when it meets `<leader>` in a key, so set it before any key that uses it.

```term Neovim keymap
one key, or a few, bound to an action with `vim.keymap.set(mode, key, action, options)`.
```

The mode is a letter: `"n"` normal, `"i"` insert, `"x"` selection; a table of letters binds several. The action is a string of keys, like `"<Cmd>write<CR>"`, or a Lua function. The options table can hold `desc`, the words a key finder shows (on this PC, `:FzfLua keymaps` lists every key with its `desc`). Write one, always.

This PC's own `~/.config/nvim/init.lua` works exactly this way. Its first line sets the leader to Space; then it sets options with `vim.o`, such as `number`, `relativenumber` and `shiftwidth = 4`. Open it and read it: you can now follow every line of that part.

One catch: Neovim's Lua is LuaJIT, which speaks Lua 5.1 plus a few extras, not the Lua 5.4 of the `lua` command. In Neovim, `//`, `&` and `|`, `<const>`, `<close>`, the `utf8` library and `math.type` are missing. In plain `lua` there is no `vim` table at all. See `:help lua-vim-options` and `:help vim.keymap.set()`.

## example
`nvim -l` runs a Lua file with no screen; `--clean` leaves out this PC's own config, so you start from Neovim's defaults. In `~/code/lua`, open `nvim opts.lua` and type:

```lua
vim.o.shiftwidth = 2
vim.opt.listchars = { tab = "> ", trail = "-" }
print(vim.o.shiftwidth .. " " .. vim.opt.listchars:get().trail)
vim.g.mapleader = " "
vim.keymap.set("n", "<leader>w", "<Cmd>write<CR>", { desc = "save the file" })
local k = vim.fn.maparg(" w", "n", false, true)
print(k.lhs .. " " .. k.desc)
```

Run it. Headless Neovim writes its messages to the error stream, so `2>&1` brings them to the terminal:

```bash
nvim --clean -l opts.lua 2>&1
```

```output
2 -
<Space>w save the file
```

`vim.fn` calls any of Neovim's built-in functions; `maparg` looks up what a key does.

## exercise
First, predict: `vim.o.number = true` is the Lua form of which `:set` command?

Then write `keys.lua`. Set the leader to Space and `shiftwidth` to 4. Bind `<leader>q` in normal mode to `"<Cmd>quit<CR>"` with `desc = "quit"`. Look the key up with `vim.fn.maparg(" q", "n", false, true)` and print the shift width and the key's `desc` on one line. Run it with `nvim --clean -l keys.lua 2>&1`.

Last, add a key bound in both normal and insert mode: `Ctrl+S` (written `<C-s>`) runs `"<Cmd>write<CR>"` with `desc = "save"`. Before you run it, predict what `print(vim.fn.maparg("<C-s>", "i", false, true).desc)` prints.

```hint
Both modes at once: `vim.keymap.set({ "n", "i" }, "<C-s>", "<Cmd>write<CR>", { desc = "save" })`.
```

```answer
vim.o.number = true is :set number.

keys.lua:

vim.g.mapleader = " "
vim.o.shiftwidth = 4
vim.keymap.set("n", "<leader>q", "<Cmd>quit<CR>", { desc = "quit" })
local k = vim.fn.maparg(" q", "n", false, true)
print(vim.o.shiftwidth .. " " .. k.desc)
vim.keymap.set({ "n", "i" }, "<C-s>", "<Cmd>write<CR>", { desc = "save" })
print(vim.fn.maparg("<C-s>", "i", false, true).desc)

nvim --clean -l keys.lua 2>&1 prints:
4 quit
save

To keep a key of your own in the real editor, add the same vim.keymap.set line at the end of ~/.config/nvim/init.lua and restart Neovim.
```

## quiz
```quiz
q: What is `vim.o.shiftwidth = 2` the same as?
a: `:set shiftwidth=2`
```

```quiz
q: Which call binds a key?
a: `vim.keymap.set(mode, key, action, options)`
```

```quiz
q: Why set `vim.g.mapleader` first?
a: Keys that use `<leader>` read it when they are made. Keys made earlier keep the old leader.
```

## mistakes
- Setting `vim.g.mapleader` after the keymaps. Those keys keep the old leader. Put it at the top, as this PC's `init.lua` does.
- Making a key with no `desc`. A key finder shows it blank, and in a month you will not know what it does.
- Running `nvim -l` without `2>&1` and seeing nothing. Headless Neovim writes its messages to the error stream.
- Using `//` or `utf8` in Neovim's Lua. LuaJIT does not have them; use `math.floor(a / b)` instead of `a // b`.

## next
Next, autocommands and commands of your own.
