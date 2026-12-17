# MonteLinux · bash (interactive). The dune setup, in bash: a one-line prompt
# (folder · branch · ❯, the ❯ coral after a failed command), fzf, zoxide, eza, bat, delta.
case $- in *i*) ;; *) return ;; esac

HISTSIZE=50000
HISTFILESIZE=50000
HISTCONTROL=ignoreboth:erasedups
shopt -s histappend checkwinsize autocd cdspell
PROMPT_COMMAND='history -a'

_monte_prompt() {
    local s=$? dir=${PWD/#$HOME/\~} branch
    dir=${dir##*/}; [ -z "$dir" ] && dir=/
    branch=$(git symbolic-ref --short HEAD 2>/dev/null)
    local mark='\[\e[38;2;235;211;162m\]❯'
    [ "$s" -ne 0 ] && mark='\[\e[38;2;245;142;132m\]❯'
    PS1="\[\e[38;2;243;116;32m\]${dir}\[\e[0m\]${branch:+ \[\e[38;2;170;153;119m\]$branch} ${mark}\[\e[0m\] "
}
PROMPT_COMMAND="_monte_prompt; $PROMPT_COMMAND"

export EDITOR=nvim VISUAL=nvim PAGER=less MANPAGER="sh -c 'col -bx | bat -l man -p'"
export FZF_DEFAULT_COMMAND='fd --type f --hidden --exclude .git'
export FZF_DEFAULT_OPTS="--height 40% --layout reverse --border none --info inline --prompt '❯ ' --pointer ' ' --marker ' '
  --color fg:#aa9977,bg:-1,hl:#f37420,fg+:#ebd3a2,bg+:-1,hl+:#f37420,info:#6d6450,prompt:#f37420,pointer:#f37420,marker:#ebd3a2,spinner:#6d6450,header:#aa9977,border:#36342c"
export EZA_COLORS='di=38;2;151;172;200:ex=38;2;150;209;170:ln=38;2;120;205;208:da=38;2;109;100;80:ur=38;2;226;181;64:uw=38;2;245;142;132:ux=38;2;150;209;170'
export BAT_THEME=ansi

command -v zoxide >/dev/null && eval "$(zoxide init bash --cmd cd)"
# shellcheck source=/dev/null
[ -f /usr/share/fzf/key-bindings.bash ] && . /usr/share/fzf/key-bindings.bash

alias ls='eza --group-directories-first' ll='eza -l --git --group-directories-first' \
      la='eza -la --git --group-directories-first' tree='eza --tree --level 2' \
      cat='bat --paging=never' lg=lazygit top=btop vim=nvim vi=nvim g=git
update() { sudo xbps-install -Su && monte-icons; }   # updates only when you ask

# shellcheck source=/dev/null
[ -f ~/.bashrc.local ] && . ~/.bashrc.local
