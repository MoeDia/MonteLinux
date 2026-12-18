---
id: screenshots-recordings
title: Screenshots, recordings and reading text
part: system
order: 150
minutes: 13
needs: [clipboard]
---

## idea
A screenshot is taken with a key, never by opening a program first. This keyboard has no Print key, so the keys use `S`, for screen.

```term screenshot
a picture of what the screen shows, kept as a .png file
```

`Super+Shift+S` takes the whole screen at once. It saves a file in `~/Pictures/Screenshots`, named after the moment, like `2026-12-18_14-05-31.png`, and copies the picture to the clipboard.

`Super+S` takes a region. The screen waits for you to drag a box; `Esc` gives up. When you let go, the box opens in satty, a small drawing window. Pick a tool from its bar at the top (pen, arrow, box, text, blur and more) and mark the picture. Then:

```keys
Enter     copy the marked picture to the clipboard; satty closes
Ctrl+S    save it in ~/Pictures/Screenshots; satty closes
Ctrl+Z    undo the last mark
Esc       close satty, nothing kept
```

satty closes after a copy or a save, so choose one. A region shot becomes a file only with `Ctrl+S`.

```term satty
the small window where you draw on a region screenshot before you copy or save it
```

`Super+R` starts a recording of the whole screen, without sound. A red square and the time show on the bar, like `■ 0:12`. `Super+R` again stops it. The video is saved in `~/Videos/Recordings` as an `.mp4`. When it stops, the file is put on the clipboard, so you can paste it into a chat or a file manager.

```term recording
a video of the screen, saved as an .mp4 file
```

The launcher has one more: "Read text". Drag a box round any words on the screen, English or Arabic, and their text is copied. A notice shows the first words it read. Nothing is saved as a file.

## example
A region shot of the clock, marked and copied.

```keys
Super+S          the screen waits; the pointer is a cross
(drag a box)     drag round the clock on the bar and let go
(box tool)       click the rectangle in satty's bar; drag a frame round the time
Enter            the marked picture is copied; satty closes
Super+V          the history: a thumbnail of the clock on top
Esc              the history closes
```
```output
a thumbnail of the clock, with your frame, at the top of the clipboard history
```

## exercise
Record five seconds of the screen and find the video. Then use "Read text" to copy the words of this exercise's first sentence, and paste them into a terminal.

```hint
The launcher is `Super+D`; type "read". The terminal pastes with `Ctrl+Shift+V`.
```

```answer
Super+R: the red square and the time appear on the bar. Count to five. Super+R again: the square goes.
In a terminal:
ls ~/Videos/Recordings
The newest name, like 2026-12-18_14-10-02.mp4, is the recording.
Super+D, type "read", Enter. Drag a box round the sentence: a notice shows "text copied" and the first words.
In the terminal, Ctrl+Shift+V pastes the sentence as text.
```

## quiz
```quiz
q: Which key takes the whole screen at once, saved and copied?
a: Super+Shift+S
```

```quiz
q: You took a region with Super+S and pressed Enter in satty. Is there a new file in ~/Pictures/Screenshots?
a: No. Enter only copies; Ctrl+S saves the file.
```

```quiz
q: Where do recordings go, and how do you stop one?
a: ~/Videos/Recordings; press Super+R again.
```

## mistakes
- Pressing `Enter` in satty and looking for the file: it was only copied. Press `Ctrl+S` when you want a file.
- Forgetting a recording is running: the red square on the bar says it is. Press `Super+R` to stop it.
- Expecting sound in a recording: these recordings have none.
- Pressing `Super+Shift+R` for a recording: that is the resize mode for windows. Press `Esc` to leave it, then `Super+R`.

## next
Next, volume and brightness: their keys, the bar, and the small pop-up that shows the level.
