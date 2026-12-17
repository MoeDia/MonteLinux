---
id: torrents
title: Torrents with Transmission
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
sending the pieces you have to other people; it goes on while the torrent stays in Transmission
```

Transmission is the torrent program on this PC. Open it from the launcher: `Super+D`, type `trans`, `Enter`. The window is a list of torrents, each with a bar that fills as it downloads.

A torrent comes in two ways. A `.torrent` file: open it with File, Open (`Ctrl+O`). A magnet link: copy it, then File, Open URL (`Ctrl+U`) and paste it. When you click a magnet link in Firefox, it asks which program to use; choose Transmission. Before the download starts, Transmission shows the files inside and where it will save them. Downloads go to `~/Downloads` unless you choose another folder.

The Torrent menu does the rest. Start is `Ctrl+S`, Pause is `Ctrl+P`. Open Folder (`Ctrl+E`) shows the files in Thunar. Remove torrent (`Delete`) takes it off the list and keeps the files. Delete Files and Remove (`Shift+Delete`) erases the files too. Edit, Preferences holds the download folder, speed limits and when seeding stops.

Download only what you have the right to download, such as Linux images and freely licensed films.

## example
Add a magnet link you copied from a site that offers a free Linux image.

```keys
Super+D, trans, Enter     Transmission opens, an empty list
Ctrl+U                    a box asks for the URL
Ctrl+V, Open              the magnet link is pasted and added
Open (in the next box)    the download starts, saved to ~/Downloads
```
```output
linux-live-image.iso
Downloading from 12 of 40 connected peers
[=========>               ] 38%
```

The name, the numbers and the speed depend on the torrent and on how many people share it.

## exercise
A download finished. You want to watch the film, then stop seeding but keep the file. Which menu items do you use, and in what order? Which item must you avoid?

```answer
Torrent, Open Folder (Ctrl+E) shows the file in Thunar; open it from there.
To stop seeding and keep the file: select the torrent and use Torrent, Remove torrent (Delete).
Avoid Delete Files and Remove (Shift+Delete): it erases the downloaded file as well.
Pause (Ctrl+P) also stops seeding, but leaves the torrent in the list.
```

## quiz
```quiz
q: Which keys add a magnet link?
a: Ctrl+U (File, Open URL), then paste the link.
```

```quiz
q: Where do downloads go unless you choose otherwise?
a: ~/Downloads
```

```quiz
q: What is the difference between Remove torrent and Delete Files and Remove?
a: Remove torrent keeps the files; Delete Files and Remove erases them too.
```

## mistakes
- Quitting Transmission the moment a download finishes: the torrent stops seeding. That is your choice to make, but know that it happens.
- Pressing `Shift+Delete` to tidy the list: the downloaded files are erased. Use `Delete` to keep them.
- Downloading something from an unknown source and running it: a torrent can carry anything. Open only files you trust, and never run a program from one.

## next
Next, how sound works on this PC: PipeWire, and wiremix to pick where it goes.
