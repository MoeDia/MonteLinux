---
id: opening-files
title: Opening files with Thunar, imv, zathura and LibreOffice
part: system
order: 310
minutes: 15
needs: [home-folders]
---

## idea
Each kind of file has one program on this PC that opens it.

- **Thunar** shows your folders and files in a window. Start it from the launcher: `Super+D`, type `thunar`, `Enter`.
- **imv** shows pictures.
- **zathura** shows PDFs.
- **LibreOffice** opens and writes documents, spreadsheets and slides. Start Writer, Calc or Impress from the launcher. It saves in its own format; choose **File, Save As** for a Word file, or **File, Export as PDF**.
- **mpv** plays video, in a lesson of its own.

Double-click a file in Thunar, or press `Enter` on it, and it opens in its program. Right-click it and choose **Open With** to pick another one. `Ctrl+H` shows hidden files, and `Ctrl+L` lets you type a path.

Thunar's right-click menu holds two extra actions:

- **Unpack here**, on an archive (zip, tar, 7z, rar, iso and more), unpacks it into a new folder beside it, named after the archive.
- **Pack as zip**, on a selection, packs it into one zip beside it, named after the first file you picked.

In the terminal, `xdg-open FILE` opens a file in its program.

```term file type
a label such as image/png or application/pdf that tells the PC what a file holds
```

`xdg-mime query filetype FILE` prints a file's type. `xdg-mime query default TYPE` prints which program opens that type.

A few keys, from the programs' manual pages:

- imv: arrow left and right for the previous and next picture, `+` and `-` to zoom, `r` to reset the zoom, `f` for full screen, `q` to quit.
- zathura: `J` and `K` for the next and previous page, `j` and `k` to scroll, `/` to search, `a` to fit the page, `s` to fit the width, `Tab` for the table of contents, `q` to quit.

## example
Open every screenshot you have taken in imv, then step through them.

```bash
imv ~/Pictures/Screenshots/*.png
```

```keys
Right      the next screenshot
Left       the one before
+          zoom in
r          back to the normal zoom
q          imv closes
```

```output
a window with the first screenshot; its file name shows in the title
```

## exercise
In Thunar, make a folder `~/try/pack` with two small files in it. Pack both files as one zip. Delete the two files, then get them back from the zip with Thunar's actions. Last, find out from the terminal which program opens a PDF.

```hint
Select both files with `Ctrl` and a click before you right-click. Both actions are near the bottom of the right-click menu.
```

```answer
Super+D, type thunar, Enter. Go to try, right-click the empty space, Create Folder, name it pack. Inside, make two files with right-click, Create Document, Empty File.

Select both (click the first, Ctrl+click the second), right-click, Pack as zip. A zip appears, named after the first file.

Delete the two files. Right-click the zip, Unpack here. A folder named after the zip appears with both files in it.

In the terminal:

xdg-mime query default application/pdf

It prints the name of a .desktop file with zathura in it: zathura opens PDFs.
```

## quiz
```quiz
q: Which Thunar action turns a zip into a folder beside it?
a: Unpack here
```

```quiz
q: Which command opens a file in its program from the terminal?
a: xdg-open FILE
```

```quiz
q: In zathura, which keys go to the next and the previous page?
a: J and K (or Page Down and Page Up)
```

```quiz
q: In imv, which key closes it?
a: q
```

## mistakes
- Unpacking an archive by double-click and expecting a folder: Thunar opens it in another program, if any. Use **Unpack here**.
- Packing one file of a folder and expecting the whole folder: **Pack as zip** packs exactly what you selected. Select the folder itself to pack all of it.
- Opening a PDF from a website and expecting zathura: Firefox shows PDFs itself. Save it first, then open it from Thunar.

## next
Next you plug in a USB drive, open it and eject it safely.
