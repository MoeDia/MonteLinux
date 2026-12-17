---
id: syncplay-and-mpv
title: Films with mpv, together with Syncplay
part: system
order: 370
minutes: 14
needs: [opening-files]
---

## idea
mpv plays every video on this PC. Open a film from Thunar, or type `mpv` and the file's name in a terminal. The window holds only the picture; move the mouse and a small bar of controls appears at the bottom.

```term mpv
the video player: one window, the picture, and keys for everything
```

mpv is set up in `~/.config/mpv/mpv.conf`. It decodes on the graphics card and falls back to the processor by itself, so every format plays. Motion follows the 144 Hz screen. It keeps a large cache in memory, so jumping back or forward a little never waits for the disk. When you quit with `q`, it remembers the position, and the film resumes there next time. At the end, the last frame stays on screen.

The keys you need: `Space` pauses and plays. `Left` and `Right` jump 5 seconds, `Up` and `Down` a minute. `f` toggles fullscreen. `9` and `0` change mpv's own volume, `m` mutes. `j` changes the subtitles, `#` the audio track. `s` saves a picture of the frame to `~/Pictures/Screenshots`. `q` quits. The full list is in `man mpv`.

```term Syncplay
a program that keeps two or more video players in step over the internet
```

```term room
a name on a Syncplay server; everyone who types the same room name watches together
```

With Syncplay, you and a friend each play your own copy of the same film. Only play, pause, the position and chat travel between you, never the film. Open Syncplay from the launcher. Its first window asks for a server (the public ones are `syncplay.pl`, ports 8995 to 8999), your name, a room and the path to the player (`/usr/bin/mpv`). Then pick the file, and tick "I'm ready to watch!" when you are.

## example
Play a film and use the keys.

```bash
mpv ~/Videos/film.mkv
```
```keys
Space          the film pauses
Right          5 seconds forward
f              fullscreen
q              mpv closes and remembers the position
```
```output
 (+) Video --vid=1 (h264 1920x1080 23.976fps)
 (+) Audio --aid=1 (aac 2ch 48000Hz)
AV: 00:00:12 / 01:42:10 (0%)
```

The terminal shows what mpv found in the file and the time as it plays. Your file's name and details will differ.

## exercise
Your friend sends you the room name `sunday.film.k7` and says to use `syncplay.pl:8999`. Start Syncplay, join that room with your copy of the film, and say what you do when you are ready. Then answer: if you pause, what happens on your friend's screen?

```hint
The first Syncplay window has a field for the server, one for your name and one for the default room.
```

```answer
Super+D, type syncplay, Enter.
Server address: syncplay.pl:8999. Username: any name. Default room: sunday.film.k7.
Path to media player: /usr/bin/mpv. Store the settings and run Syncplay.
Open your copy of the film from Syncplay's window; mpv starts.
Tick "I'm ready to watch!".
When you pause, your friend's mpv pauses too: Syncplay sends the pause, not the film.
In Syncplay's chat you can also type /r and a name to change room.
```

## quiz
```quiz
q: Which mpv key pauses and plays?
a: Space
```

```quiz
q: You quit a film halfway with q. What happens when you open it again?
a: It resumes where you stopped: mpv.conf has save-position-on-quit.
```

```quiz
q: What travels between you and your friend in Syncplay?
a: Only play, pause, the position and chat; each of you plays your own file.
```

## mistakes
- Two different releases of the film: their length or size differs, and Syncplay warns you. Get the same file as your friend.
- A room name anyone could guess, like `movie`: strangers can join. Add a few odd letters and digits.
- Expecting the desktop's media keys to control mpv: they control the music player and players that announce themselves to the desktop. Type `playerctl -l` to see which players they can reach; use mpv's own keys in its window.

## next
Next, downloading with torrents in Transmission.
