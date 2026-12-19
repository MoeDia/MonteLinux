---
id: music-mpd-rmpc
title: Music with mpd and rmpc
part: system
order: 410
minutes: 14
needs: [sound-pipewire]
---

## idea
Music on this PC is two programs. mpd plays; rmpc is the screen you control it from. Close rmpc and the music keeps playing, because mpd does the playing.

```term mpd
the music player daemon: a program with no window that plays your music in the background
```

```term queue
the list of songs mpd will play, in order; you add songs or albums to it
```

mpd runs as your own user service, started at login from `~/.config/service/mpd`. Its settings are in `~/.config/mpd/mpd.conf`. It reads your music from `~/Music` and notices new files there by itself, so copying an album into `~/Music` is all it takes. It listens only on this PC (127.0.0.1, port 6600), and remembers where it stopped when you log out.

rmpc opens from the launcher as **Music**, or in a terminal: type `rmpc`. Its keys are set in `~/.config/rmpc/config.ron`. The tabs are numbered: `1` Queue, `2` Folders, `3` Artists, `4` Album artists, `5` Albums, `6` Playlists, `7` Search. `Tab` goes to the next tab. `j` and `k` move, `l` and `h` go into a folder and back out. `a` adds the chosen item to the queue, `Enter` in the queue plays it. `p` pauses and plays, `>` next song, `<` previous, `f` and `b` seek, `.` and `,` change the volume. `z` repeat, `x` random. In the queue, `d` removes a song and `D` empties it. `?` shows every key; `q` quits rmpc.

You do not need rmpc open to control music. `Super+\` plays and pauses, `Super+]` goes to the next song, `Super+[` to the previous one. These keys go to mpd when it is playing or paused, and to other players otherwise. The bar shows ⏸ while music plays and ▶ while it is paused; click it to toggle.

`mpc` is the same control in one line, for the terminal.

## example
Fill the queue and play from the terminal.

```bash
mpc update
mpc add /
mpc play
mpc status
```
```output
Artist - Song title
[playing] #1/120   0:03/3:55 (1%)
volume: 40%   repeat: off   random: off   single: off   consume: off
```

`mpc add /` adds everything in `~/Music`. The names and numbers will be yours.

## exercise
Copy one album folder into `~/Music`. Open rmpc, find the album in the Albums tab, put only that album in the queue, and play it. Then close rmpc and skip a song without opening it again.

```hint
Empty the queue first, so only the album is in it.
```

```answer
cp -r /path/to/album ~/Music/   (mpd notices it; mpc update rescans if it does not show)
rmpc, then 1 for the Queue tab and D to empty it.
5 for the Albums tab, move to the album with j/k, press a to add it.
1 for the Queue, Enter on the first song: it plays.
q closes rmpc; the music goes on. Super+] skips to the next song.
```

## quiz
```quiz
q: Which program plays the music, and which one only shows it?
a: mpd plays; rmpc is the screen to control it.
```

```quiz
q: Where does mpd look for your music?
a: ~/Music
```

```quiz
q: Which desktop key plays and pauses music, without any window open?
a: Super+\
```

```quiz
q: In rmpc, which key adds the chosen album to the queue?
a: a
```

## mistakes
- Quitting rmpc to stop the music: it keeps playing. Press `p` before quitting, or `Super+\` any time.
- Putting music outside `~/Music`: mpd never sees it. Move or copy it into `~/Music`.
- Music silent after a crash: check the service with `sv status ~/.config/service/mpd`, and restart it with `SVDIR=~/.config/service sv restart mpd`.

## next
Next, btop: what the PC is doing right now.
