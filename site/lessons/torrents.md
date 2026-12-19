---
id: torrents
title: Torrents and magnet links
part: system
order: 380
minutes: 11
needs: [opening-files]
---

## idea
A torrent downloads a file in small pieces from many computers at once, instead of from one server. While you download, you also send pieces you already have to others. That is called seeding.

```term torrent
a small file, or a magnet link, that describes a download and how to find the people who share it
```

```term magnet link
a link starting with magnet: that does the job of a torrent file, without a file
```

```term seeding
sending the pieces you have to other people; it goes on while the torrent stays in the list
```

rTorrent is the program that downloads. It works out of sight; two keys are all you need.

`Super+Shift+T` takes the magnet link you copied. A window lists the files inside, each with its size, and nothing downloads until you choose. `Space` ticks a file, `Ctrl+A` ticks all or none, typing narrows the list, and `Enter` downloads what is ticked. `Esc` cancels, and nothing is kept. Clicking a magnet link in Firefox, or opening a `.torrent` file in Thunar, opens the same window.

`Super+T` opens your list: how far each torrent is and how fast. There, `Enter` on one opens its files again, so you can take more or fewer. `Alt+C` copies its magnet link, to send to someone. `Alt+P` pauses it or carries on, `Alt+O` opens its folder, and `Delete` takes it off the list while the files stay. `Alt+W` shows rTorrent itself.

Downloads go to `~/Downloads`. They carry on in the background when every window is closed. After a restart, the next `Super+T` starts them again where they stopped.

Download only what you have the right to download, such as Linux images and freely licensed films.

## example
A page offers a free film as a magnet link. Take the film and leave the rest.

```keys
(copy the link)   in Firefox: right-click it, Copy Link
Super+Shift+T     a window lists the files inside
Ctrl+A            every tick goes
mp4               the list narrows to the film
Space             the film is ticked
Enter             the window closes and the download starts
Super+T           the list shows how far it is
```
```output
 38%  Film                                                  4.2 MB/s
```

The name and the speed depend on the torrent and on how many people share it.

## exercise
A download finished. You want to watch the film, send its magnet link to a friend, then stop seeding but keep the file. Which keys do you press, and in what order?

```hint
Everything starts from the list, `Super+T`. The last step takes the torrent off the list.
```

```answer
Super+T, choose the torrent, Alt+O: its folder opens in Thunar; open the film from there.
Super+T, choose it, Alt+C: the magnet link is copied; paste it to your friend.
Super+T, choose it, Delete: it leaves the list and the seeding stops. The file stays.
Alt+P also stops the seeding, but leaves the torrent in the list.
```

## quiz
```quiz
q: Which key takes the magnet link you copied?
a: Super+Shift+T
```

```quiz
q: How do you take one more file from a torrent you already have?
a: Super+T, Enter on it, tick the file with Space, then Enter.
```

```quiz
q: Does Delete in the list erase the downloaded files?
a: No. The torrent leaves the list; the files stay in ~/Downloads.
```

## mistakes
- Pressing `Super+Shift+T` before copying the link: a notice says no link is copied. Right-click the link, Copy Link, then press it again.
- Expecting `Delete` to free disk space: it keeps the files. Delete them in Thunar.
- Waiting on a link that never shows its files: nobody who has them is online. Press `Esc` and try another link.
- Downloading something from an unknown source and running it: a torrent can carry anything. Open only files you trust, and never run a program from one.

## next
Next, how sound works on this PC: PipeWire, and wiremix to pick where it goes.
