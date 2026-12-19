---
id: nvim-his-config
title: Your editor's config, line by line
part: programming
order: 740
minutes: 20
needs: [nvim-never-stuck]
---
## idea
Your editor is one small Lua file: `~/.config/nvim/init.lua`, about 65 lines. Read it top to bottom, like a short story in five parts.

- **The leader.** `vim.g.mapleader = " "` makes Space the leader. It comes first, because every key that names the leader reads it at the moment it is made.
- **Smooth scrolling.** The `mini.animate` part makes a jump glide line by line, for a tenth of a second, so your eye can follow where the text went.
- **Options.** `local o = vim.o`, then one line per setting: `o.number`, `o.relativenumber`, `o.scrolloff = 6`, `o.undofile`, `o.clipboard = "unnamedplus"` and so on.
- **lazy.nvim.** A few lines fetch the plugin manager if it is missing. The first start needs the internet once; after that, plugins are kept in `~/.local/share/nvim/lazy`, and their exact versions are written to `~/.config/nvim/lazy-lock.json`.
- **Plugins.** `require("lazy").setup({ ... })` lists them: fzf-lua (a finder, with its three keys), treesitter (colours code by its grammar), gitsigns (git marks in the left column), lspconfig, mini.nvim (pairs, surround, the status line), blink.cmp (completion) and conform (tidies a file on save).
- **Colours and language servers.** The `void` colour scheme, then a loop that turns on the servers for C, Rust, Lua, Bash and Python.

```term leader
the key that begins your own commands; here it is Space, so Space f is leader, then f
```
```term option
one setting of Neovim's, with a name and a value; :set name? shows it, :help 'name' explains it
```

Neovim reads the file once, when it starts. A change shows only in a new Neovim.

## example
A config of three lines, written like the real one, and Neovim asked what it made of them. `-u init.lua` starts Neovim with this file instead of yours. Each `lua` line prints one answer: the option's value, what Space f does, and the description the key carries.

Save this as init.lua in `~/code/nvim`:

```lua
vim.g.mapleader = " "
vim.o.scrolloff = 6
vim.keymap.set("n", "<leader>f", "<cmd>FzfLua files<cr>", { desc = "files" })
```
```bash
cd ~/code/nvim
nvim --clean -u init.lua --headless \
  +'lua io.stdout:write(vim.o.scrolloff, "\n")' \
  +'lua io.stdout:write(vim.fn.maparg("<Space>f", "n"), "\n")' \
  +'lua io.stdout:write(vim.fn.maparg("<Space>f", "n", false, true).desc, "\n")' +q
```
```output
6
<Cmd>FzfLua files<CR>
files
```

The real file makes the same key a little differently: lazy.nvim's `keys = { ... }` list. It creates the key and loads fzf-lua the first time you press it.

## exercise
Read the real config and find one option in it, changing nothing.

Press Super+Enter: a terminal opens. Type `nvim ~/.config/nvim/init.lua` and press Enter. Type `/scrolloff` and press Enter: the cursor jumps to it. Type `:set scrolloff?` and press Enter: Neovim shows the value. Type `:help 'scrolloff'` and press Enter: the help opens in a window of its own; type `:q` and press Enter to close it. Type `:Lazy` and press Enter: a window lists the plugins; press q to close it.

Now the question. Which option makes `5j` land on the line whose number says 5? Find it in the options part, then leave with `:q`.

```hint
The numbers down the left side show the distance from the cursor's line, not the line's place in the file.
```

```answer
:set scrolloff? shows scrolloff=6: six lines of air stay above and below the cursor.

The option is o.relativenumber = true. With it, every line shows its distance from the cursor, so 5j moves exactly to the line marked 5. o.number = true makes the cursor's own line show its real number.

If you changed nothing, :q leaves without a question. If Neovim says E37, you typed something by mistake: leave with :q!.
```

## quiz
```quiz
q: Which file does Neovim start from on this PC?
a: ~/.config/nvim/init.lua
```
```quiz
q: Which command shows an option's value, for scrolloff?
a: :set scrolloff?
```
```quiz
q: Why does vim.g.mapleader come before the plugin list?
a: A key that uses <leader> reads it when the key is made; set later, those keys would use the old leader, a backslash.
```

## mistakes
- Changing the file and expecting the change at once: Neovim read it when it started. Leave and start a new Neovim.
- A typo in the Lua file: Neovim starts with an error that names the file and the line. Read it, open the file, fix that line.
- Deleting a plugin line to "clean up": its keys and features go with it. Read what a line does with `:help` or the plugin's own page before you remove it.

## next
Next: the moves that change text with a few keys in normal mode.
