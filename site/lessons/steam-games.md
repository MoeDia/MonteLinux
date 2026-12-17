---
id: steam-games
title: Steam, a plain package
part: system
order: 470
minutes: 12
needs: [updates, workspaces]
---

## idea
Steam is installed like every other program here: as a Void package, updated by `update` with everything else. There is no second installer and no separate store of apps.

Steam needs a little more than most packages, and all of it was set up at install.

- **Two extra repositories.** Steam is not open source, so it lives in Void's `nonfree` repository. Most games are 32-bit inside, so they also need the `multilib` repositories. `xbps-query -L` lists every repository this PC uses.
- **The 32-bit graphics stack.** Packages ending in `-32bit`, such as `mesa-dri-32bit` and `mesa-vulkan-radeon-32bit`, let 32-bit games draw on the AMD card.
- **More open files.** Proton can need hundreds of thousands of open files per game. `/etc/security/limits.d/20-games.conf` raises the limit to 524288.

```term Proton
Valve's tool, inside Steam, that runs a game made for another system on Linux
```

```term multilib
Void's repositories of 32-bit libraries for a 64-bit PC
```

The steam package carries its own notes on all of this, in a file named `README.voidlinux`. `xbps-query -f steam | grep README` prints where it is.

Games open on workspace 3. The Sway config has the line `assign [class="^steam_app_.*$"] workspace number 3`: every window Steam starts for a game is sent there. Steam's own window stays where you opened it. `Super+3` takes you to the game; `Super+1` back to your work.

Start Steam from the launcher: `Super+D`, type `steam`, `Enter`. To choose a Proton version for one game, open its Properties in your library, then its Compatibility page.

## example
Check the open-files limit that games get.

```bash
ulimit -n
```
```output
524288
```

That number comes from `/etc/security/limits.d/20-games.conf`. It applies to every program started in this login, Steam included.

## exercise
Confirm the three pieces Steam relies on: the repositories, one 32-bit graphics package, and the open-files limit. Then find the steam package's own notes.

```hint
xbps-query -L lists repositories; xbps-query -S NAME shows one installed package.
```

```answer
xbps-query -L                          # lists the repositories, including nonfree and multilib
xbps-query -S mesa-vulkan-radeon-32bit # shows the installed 32-bit Vulkan driver
ulimit -n                              # 524288
xbps-query -f steam | grep README      # the path of README.voidlinux; open it with less
```

## quiz
```quiz
q: Why does Steam need the multilib repositories?
a: Most games are 32-bit inside, and multilib holds the 32-bit libraries they need.
```

```quiz
q: A game starts. Which workspace does its window open on, and why?
a: Workspace 3: the Sway config assigns windows whose class starts with steam_app_ to workspace 3.
```

```quiz
q: How is Steam updated?
a: With everything else, by update (sudo xbps-install -Su).
```

## mistakes
- Looking for the game on the workspace you started it from: it opened on 3. Press `Super+3`.
- Installing Steam a second way, from a download on the web: two Steams, two libraries. Use the Void package only.
- Changing Proton for every game: most run on the default. Choose a version only for a game that fails.

## next
Next, meet the small service that keeps the case lights in step with the monitor.
