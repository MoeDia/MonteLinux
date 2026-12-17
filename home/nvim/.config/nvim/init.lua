-- MonteLinux · Neovim: a small config of its own (docs/decisions.md). Plugins are pinned in
-- lazy-lock.json, so an update never changes them unless you run :Lazy update.
vim.g.mapleader = " "
local o = vim.o
o.number = true
o.relativenumber = true
o.signcolumn = "yes"
o.cursorline = true
o.scrolloff = 6
o.splitright = true
o.splitbelow = true
o.ignorecase = true
o.smartcase = true
o.undofile = true
o.expandtab = true
o.shiftwidth = 4
o.tabstop = 4
o.laststatus = 3
o.showmode = false
o.winborder = "single"
o.clipboard = "unnamedplus"
o.updatetime = 250

local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.uv.fs_stat(lazypath) then
  vim.fn.system({ "git", "clone", "--filter=blob:none", "--branch=stable",
    "https://github.com/folke/lazy.nvim.git", lazypath })
end
vim.opt.rtp:prepend(lazypath)

require("lazy").setup({
  { "ibhagwan/fzf-lua", opts = { winopts = { border = "single" } },
    keys = {
      { "<leader>f", "<cmd>FzfLua files<cr>", desc = "files" },
      { "<leader>g", "<cmd>FzfLua live_grep<cr>", desc = "grep" },
      { "<leader>b", "<cmd>FzfLua buffers<cr>", desc = "buffers" },
    } },
  { "nvim-treesitter/nvim-treesitter", branch = "main", build = ":TSUpdate" },
  { "lewis6991/gitsigns.nvim", opts = {} },
  { "neovim/nvim-lspconfig" },
  { "echasnovski/mini.nvim", config = function()
      require("mini.pairs").setup()
      require("mini.surround").setup()
      require("mini.statusline").setup({ use_icons = false })
    end },
  { "saghen/blink.cmp", version = "1.*", opts = {
      keymap = { preset = "default" },
      completion = { menu = { border = "single" }, documentation = { window = { border = "single" } } },
      appearance = { use_nvim_cmp_as_default = false },
    } },
  { "stevearc/conform.nvim", opts = { format_on_save = { timeout_ms = 1000, lsp_format = "fallback" } } },
}, {
  install = { colorscheme = { "monte" } },
  change_detection = { notify = false },
  ui = { border = "single" },
  rocks = { enabled = false },
})

vim.cmd.colorscheme("monte")

-- language servers that Void packages; enabled only when installed
for _, server in ipairs({ "clangd", "rust_analyzer", "lua_ls", "bashls", "pyright" }) do
  pcall(vim.lsp.enable, server)
end
vim.diagnostic.config({ virtual_text = true, float = { border = "single" } })
