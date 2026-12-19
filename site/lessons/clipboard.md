---
id: clipboard
title: What you copy is kept
part: system
order: 140
minutes: 12
needs: [launcher]
---

## idea
The clipboard holds one copy at a time. Each new copy replaces the last. On this PC every copy is also kept in a history, newest first, so an older copy is never lost.

```term clipboard
the one place a copy waits until you paste it
```

```term clipboard history
every copy you made, newest first, kept by cliphist; Super+V opens it
```

A small helper, cliphist, starts with the desktop and stores each copy as it happens: text and pictures alike. The history lives in a file in your home, so it survives a restart. It keeps the newest 750 copies.

`Super+V` opens the history as a rofi list. Text shows as its first line; a picture shows as a small thumbnail. Type to narrow, move with `Up` and `Down`, and press `Enter`. The entry goes back on the clipboard and the list closes. Then paste as usual. `Delete` forgets the chosen copy, and `Shift+Delete` forgets all of them. `Esc` closes the list and changes nothing.

Copy and paste are `Ctrl+C` and `Ctrl+V` in most programs. In the terminal they are `Ctrl+Shift+C` and `Ctrl+Shift+V`, because `Ctrl+C` there stops the running program.

A related tool, `shrink`, makes a smaller copy of a picture or a PDF before you send it. It never touches the original:

```keys
shrink photo.jpg              photo-small.jpg, at most 1920 px wide or tall
shrink photo.png webp         photo-small.webp, the same size limit
shrink letter.pdf pdf-small   letter-small.pdf, lighter pictures inside
```

Use `Delete` after you copied a password by hand, so it does not stay in the history.

## example
Copy two words, then bring back the older one.

```keys
Super+Return     a terminal opens
echo moon sun    type it and press Enter: the line "moon sun" appears
(select moon)    double-click "moon", then Ctrl+Shift+C: moon is copied
(select sun)     double-click "sun", then Ctrl+Shift+C: sun replaces moon
Super+V          the history: sun on top, moon under it
moo              the list narrows to moon
Enter            moon is on the clipboard again; the list closes
Ctrl+Shift+V     moon is pasted at the prompt
```
```output
moon
```

## exercise
Take a full-screen screenshot with `Super+Shift+S`. It is copied as a picture. Find it in the history by its thumbnail. Then make a smaller copy of the newest screenshot file as a webp, and check both files are there.

```hint
Screenshots are saved in `~/Pictures/Screenshots`. `ls -t` lists the newest file first.
```

```answer
Super+Shift+S, then Super+V: the top row is a thumbnail of the screen. Esc closes the list.
In a terminal:
cd ~/Pictures/Screenshots
ls -t
shrink 2026-12-18_14-05-31.png webp      (use the newest name from ls)
ls
Both the .png and the new 2026-12-18_14-05-31-small.webp are there; the original is unchanged.
```

## quiz
```quiz
q: Which key opens the clipboard history?
a: Super+V
```

```quiz
q: In the history, you press Enter on an old copy. Is it pasted?
a: No. It goes back on the clipboard; then you paste it with Ctrl+V (Ctrl+Shift+V in the terminal).
```

```quiz
q: In the history, which key forgets one copy, and which forgets all?
a: Delete forgets one; Shift+Delete forgets all.
```

```quiz
q: What file does shrink letter.pdf pdf-small write, and what happens to letter.pdf?
a: letter-small.pdf, beside it; letter.pdf is left as it was.
```

## mistakes
- Pressing `Ctrl+C` in the terminal to copy: it stops the program running there. Use `Ctrl+Shift+C`.
- Expecting `Enter` in the history to paste: it only puts the copy back. Paste is the next key.
- Selecting text in the terminal and expecting it in the history: a selection alone is not a copy. Press `Ctrl+Shift+C` after selecting.
- Copying a password and forgetting it: it stays in the history across restarts. Press `Super+V`, choose it and press `Delete`.

## next
Next, screenshots and screen recordings, which land on the clipboard and in your Pictures and Videos folders.
