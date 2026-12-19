# The owner's bugs and changes (19 Dec 2026)

Fixed before the walk through `pc-checklist.md`. Ticked only when the real screen shows it.
For the walk, the session runs each check on the screen, slowly, one by one, and the owner says
what they saw.

## Installing and updating
- [ ] 1. LocalSend, on this PC and in what the project installs, so every install from the ISO has it.
- [ ] 2. Faster package downloads during the install.
- [ ] 3. The ISO's installer gets a simple, friendly interface, less intimidating (the owner named the look to aim for in chat).
- [ ] 4. LibreOffice: only the Word, Excel and PowerPoint equivalents.
- [x] 5. Boot fully silent and hidden: white text flashes briefly on the way.

## Lock screen
- [x] 6. The lock screen shows the same picture as the desktop.
- [x] 7. After waking it, the monitor never goes off while the password is typed: 8 s from the last key (owner, walkthrough).
- [x] 8. After locking, about 8 s before everything goes off (5 now).

## The look
- [ ] 9. Text is smooth (anti-aliased) in Firefox's top bar and everywhere else.
- [ ] 10. A smaller pointer.
- [ ] 11. No empty spaces in Firefox's top bar.
- [ ] 12. Notices: text and font as in the terminal.
- [ ] 13. The calendar and the notices line up with the window frames.

## The bar
- [ ] 14. A click on the clock opens the timer.
- [ ] 15. The calendar opens on a click on the date, not on hover.
- [x] 16. No play sign in the bar at all; the shortcut stays (owner, walkthrough).
- [ ] 17. The media button controls the right source (it drove a closed YouTube video whose tab was still open).
- [x] 18. ع is centred in the layout sign when switching.
- [x] 19. The red recording sign is centred and aligned.

## Pop-ups and menus
- [ ] 20. Timer: a small pop-up with presets (10, 15 minutes and so on) and a custom time; what is left shows by the clock with a small hourglass.
- [ ] 21. Wallpaper picker redesigned: spacing and alignment are wrong.
- [ ] 22. Clipboard menu redesigned.
- [ ] 23. Clipboard menu: delete one entry, delete all.
- [ ] 24. Bluetooth menu: cleaner and larger; its key pressed again behaves.
- [ ] 25. Bluetooth menu closes with the normal close key.
- [ ] 26. Volume and brightness pop-ups: no glitches; brightness works (broken now).
- [ ] 27. The calculator works, menu and function (broken now).
- [ ] 28. WireMix: an icon in the launcher, and a key of its own.

## Apps and keys
- [ ] 29. Neovim: no glitches, such as the small artifact when a command starts.
- [ ] 30. Transmission goes; a lighter, faster terminal torrent app comes.
- [ ] 31. Torrents (rTorrent, chosen by the owner): grab a magnet link, drop it in and pick which files to download, all quickly.
- [ ] 32. Thunar: a double click on a picture opens it.
- [ ] 33. Thunar: the top bar redesigned, aligned.
- [ ] 34. Thunar: USB drives mount by themselves; its pop-ups look right.
- [ ] 35. Super+Shift+R works.
- [ ] 36. Text files (.md, .txt and so on) open in Neovim.

## Added on 19 Dec 2026, evening
- [x] 37. The PC starts at the lock screen, never at an open desktop.
- [ ] 38. The bar shows each USB drive, with a proper Eject.
- [ ] 39. Questions such as "Save Document?" have a frame and a clean design.
- [ ] 40. The launcher, the calculator, and every menu: no horizontal lines.
- [ ] 41. The music player fits the theme.
- [ ] 42. Wallpaper picker: no lines, title and painter on top, opens at the picture in use, no search.
- [ ] 43. Nothing flickers, pops in late or jumps.
- [ ] 44. Smooth scrolling, at the screen's 144 Hz.
- [ ] 45. A wide hunt for bugs nobody reported. Found and fixed:
  - the screen fell from 144 to 120 Hz at every reload of Sway;
  - every restart of the bar left its helper programs running;
  - the menus drew first and filled in after; the clipboard closed and reopened at each delete;
  - the bar showed for 40 ms before the lock at start;
  - a file chosen in Thunar turned black on blue when another window had the keys;
  - Firefox's right-click menu, address list and find bar were grey; its scrolling jumped;
  - Syncplay was white; LibreOffice flashed its logo for one frame;
  - reopening a torrent's file list cancelled the torrent; its list used under half its window;
  - Arabic was blank in the terminal and in an ill-matched font in notices.
  - the installer stayed with a download server that had turned slow (10 minutes for 1 %);
  - a fresh install: LibreOffice opened with a white welcome box, LocalSend was pink, the home folder was readable by every account.
  - Enter in the screenshot editor did nothing; now it copies and closes, as the lesson says.

## From the walkthrough (19 Dec 2026)
- [x] 48. Awake again behind the lock, everything goes off after the same 8 s.
- [x] 49. A wrong password is refused at once (2 s before).
- [ ] 50. The bar's boxes have a Void green frame.
- [ ] 51. The timer's menu closes on a second click, and one click picks a row in every menu.
- [ ] 52. The timer shows a circle that empties, not an hourglass.
- [ ] 53. The calendar's month and year are centred between their arrows; clicks beside the letters count.
- [ ] 54. The timer's circle is Void green; the clock stands in the middle of its box.
- [ ] 55. Quick clicks on the calendar never send the year to 0.
- [ ] 56. Every pop-up is the active window: green frame, grey windows behind, and the close key means it (it closed the window behind).
- [ ] 57. A YouTube video left paused on another page does not start again from the key.
