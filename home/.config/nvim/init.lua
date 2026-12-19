-- Neovim. Plugins are pinned in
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

-- lazy.nvim itself, at the commit the lockfile names
local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.uv.fs_stat(lazypath) then
  local lock = vim.json.decode(table.concat(vim.fn.readfile(vim.fn.stdpath("config") .. "/lazy-lock.json"), "\n"))
  vim.fn.system({ "git", "clone", "--filter=blob:none", "https://github.com/folke/lazy.nvim.git", lazypath })
  vim.fn.system({ "git", "-C", lazypath, "checkout", "-q", lock["lazy.nvim"].commit })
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
      -- smooth scrolling, and nothing else moves: a jump glides line by line for 0.12 s at most,
      -- at the screen's 144 steps a second; a held key is never made to wait
      local animate = require("mini.animate")
      local off = { enable = false }
      animate.setup({ cursor = off, resize = off, open = off, close = off,
        scroll = { timing = function(_, n) return math.min(120 / n, 7) end,
          subscroll = animate.gen_subscroll.equal({ max_output_steps = 17 }) } })
    end },
  { "saghen/blink.cmp", version = "1.*", opts = {
      keymap = { preset = "default" },
      -- words only (this PC's fonts have no icon glyphs), and no scrollbar over the frame
      completion = { menu = { border = "single", scrollbar = false,
        draw = { columns = { { "label", "label_description", gap = 1 } } } }, documentation = { window = { border = "single" } } },
      appearance = { use_nvim_cmp_as_default = false },
    } },
  { "stevearc/conform.nvim", opts = { format_on_save = { timeout_ms = 1000, lsp_format = "fallback" } } },
}, {
  install = { colorscheme = { "void" } },
  change_detection = { notify = false },
  -- plain characters: this PC's fonts have no icon glyphs
  ui = { border = "single", icons = { cmd = ":", config = "*", event = "@", favorite = "*", ft = "#", init = "*",
    import = ">", keys = "k", lazy = "z", loaded = "o", not_loaded = ".", plugin = "+", runtime = "r",
    require = "r", source = "s", start = ">", task = "-", list = { "-", "-", "-", "-" } } },
  rocks = { enabled = false },
})

vim.cmd.colorscheme("void")

-- language servers that Void packages; enabled only when installed
for _, server in ipairs({ "clangd", "rust_analyzer", "lua_ls", "bashls", "pyright" }) do
  pcall(vim.lsp.enable, server)
end
vim.diagnostic.config({ virtual_text = true, float = { border = "single" } })
