-- MonteLinux colour scheme for Neovim. docs/design/README.md §2, §6.13.
-- Backgrounds are NONE so foot's 98 % shows through; one orange (the cursor and mode only).
vim.cmd("highlight clear")
vim.g.colors_name = "monte"
vim.o.termguicolors = true
vim.o.background = "dark"

local c = {
  ink = "#ebd3a2", muted = "#aa9977", faint = "#6d6450", line = "#36342c", strong = "#524d3f",
  band = "#2d2c26", accent = "#f37420", bwhite = "#f5ecc2",
  red = "#f58e84", green = "#96d1aa", yellow = "#e2b540", blue = "#97acc8",
  magenta = "#ca92a8", cyan = "#78cdd0",
}
local function hi(group, spec) vim.api.nvim_set_hl(0, group, spec) end

hi("Normal", { fg = c.ink, bg = "NONE" })
hi("NormalNC", { fg = c.ink, bg = "NONE" })
hi("NormalFloat", { fg = c.ink, bg = "NONE" })
hi("FloatBorder", { fg = c.strong, bg = "NONE" })
hi("Comment", { fg = c.faint, italic = false })
hi("Constant", { fg = c.magenta })
hi("String", { fg = c.green })
hi("Character", { fg = c.green })
hi("Number", { fg = c.magenta })
hi("Boolean", { fg = c.magenta })
hi("Identifier", { fg = c.ink })
hi("Function", { fg = c.blue })
hi("Statement", { fg = c.yellow })
hi("Keyword", { fg = c.yellow })
hi("Operator", { fg = c.muted })
hi("PreProc", { fg = c.cyan })
hi("Type", { fg = c.cyan })
hi("Special", { fg = c.cyan })
hi("Delimiter", { fg = c.muted })
hi("Underlined", { fg = c.blue, underline = true })
hi("Error", { fg = c.red })
hi("Todo", { fg = c.bwhite, bold = true })

hi("Cursor", { fg = "#111314", bg = c.accent })
hi("CursorLine", { bg = "NONE" })
hi("CursorLineNr", { fg = c.ink, bold = true })
hi("LineNr", { fg = c.faint })
hi("SignColumn", { bg = "NONE" })
hi("Visual", { bg = c.band })
hi("Search", { fg = "#111314", bg = c.yellow })
hi("IncSearch", { fg = "#111314", bg = c.accent })
hi("MatchParen", { fg = c.bwhite, bold = true })
hi("WinSeparator", { fg = c.line })
hi("VertSplit", { fg = c.line })
hi("StatusLine", { fg = c.muted, bg = "NONE" })
hi("StatusLineNC", { fg = c.faint, bg = "NONE" })
hi("ModeMsg", { fg = c.accent, bold = true })
hi("Pmenu", { fg = c.muted, bg = "#111314" })
hi("PmenuSel", { fg = c.ink, bg = "#111314", bold = true })
hi("PmenuSbar", { bg = "#111314" })
hi("PmenuThumb", { bg = c.strong })
hi("Folded", { fg = c.faint, bg = "NONE" })
hi("NonText", { fg = c.line })
hi("Whitespace", { fg = c.line })
hi("EndOfBuffer", { fg = "#111314" })
hi("Title", { fg = c.ink, bold = true })
hi("Directory", { fg = c.blue })
hi("DiagnosticError", { fg = c.red })
hi("DiagnosticWarn", { fg = c.yellow })
hi("DiagnosticInfo", { fg = c.blue })
hi("DiagnosticHint", { fg = c.cyan })
hi("DiffAdd", { fg = c.green, bg = "NONE" })
hi("DiffDelete", { fg = c.red, bg = "NONE" })
hi("DiffChange", { fg = c.yellow, bg = "NONE" })
hi("GitSignsAdd", { fg = c.green })
hi("GitSignsChange", { fg = c.yellow })
hi("GitSignsDelete", { fg = c.red })
