# bash (interactive): a one-line prompt
# (folder · branch · ❯, the ❯ red after a failed command), fzf, zoxide, eza, bat, delta.
case $- in *i*) ;; *) return ;; esac

HISTSIZE=50000
HISTFILESIZE=50000
HISTCONTROL=ignoreboth:erasedups
shopt -s histappend checkwinsize autocd cdspell
PROMPT_COMMAND='history -a'

_prompt() {
    local s=$? dir=${PWD/#$HOME/\~} branch
    dir=${dir##*/}; [ -z "$dir" ] && dir=/
    branch=$(git symbolic-ref --short HEAD 2>/dev/null)
    local mark='\[\e[37m\]❯'
    [ "$s" -ne 0 ] && mark='\[\e[31m\]❯'
    PS1="\[\e[32m\]${dir}\[\e[0m\]${branch:+ \[\e[38;2;143;143;143m\]$branch} ${mark}\[\e[0m\] "
}
PROMPT_COMMAND="_prompt; $PROMPT_COMMAND"

# the plain text screens (Ctrl+Alt+F2) start with no cursor, since start-up shows none
[ "$TERM" != linux ] || setterm --cursor on
export EDITOR=nvim VISUAL=nvim PAGER=less MANPAGER="sh -c 'col -bx | bat -l man -p'"
export FZF_DEFAULT_COMMAND='fd --type f --hidden --exclude .git'
export FZF_DEFAULT_OPTS="--height 40% --layout reverse --border none --no-separator --info inline --prompt '❯ ' --pointer ' ' --marker ' ' --gutter ' '
  --color fg:#8f8f8f,bg:-1,hl:#62b086,fg+:#62b086,bg+:-1,hl+:#62b086,info:#727272,prompt:#8f8f8f,pointer:#62b086,marker:#cccccc,spinner:#727272,header:#8f8f8f,border:#333333"
export EZA_COLORS='di=34:ex=32:ln=36:da=90:ur=33:uw=31:ux=32:uu=37:gu=37'
export BAT_THEME=ansi
# pfetch: Void's small logo and five facts; names in green, values in the text colour
export PF_INFO='ascii os kernel uptime pkgs memory' PF_COL1=2 PF_COL2=7

command -v zoxide >/dev/null && eval "$(zoxide init bash --cmd cd)"
# shellcheck source=/dev/null
[ -f /usr/share/fzf/key-bindings.bash ] && . /usr/share/fzf/key-bindings.bash

alias ls='eza --group-directories-first' ll='eza -l --git --group-directories-first' \
      la='eza -la --git --group-directories-first' tree='eza --tree --level 2' \
      cat='bat -pp' lg=lazygit top=btop vim=nvim vi=nvim g=git
# updates only when you ask, and leaves nothing behind: unneeded packages, kernels older than
# the running one and the downloads go; a new default beside a file you changed is named
update() {
    sudo sh -ec '
        xbps-install -Syu xbps
        xbps-install -u
        xbps-remove -oy
        vkpurge rm all
        rm -rf /var/cache/xbps/*
        find /etc -name "*.new-*" -printf "new default, yours was kept: %p\n"
    ' && icons
}

# shellcheck source=/dev/null
if [ -f ~/.bashrc.local ]; then . ~/.bashrc.local; fi
