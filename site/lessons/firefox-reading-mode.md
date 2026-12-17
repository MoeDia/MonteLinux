---
id: firefox-reading-mode
title: Long reading, calm
part: system
order: 360
minutes: 10
needs: [firefox-keys]
---

## idea
A long web page is mostly not text: menus, pictures, boxes at the side. Firefox can take that away in two ways, and they work well together.

```term Reader View
the page's article alone, in the font, size and colours you choose, shown in place of the page
```

`Ctrl+Alt+R` turns Reader View on. The article's text takes the page's place, with its headings, paragraphs and links, and nothing else. While a page has an article to offer, the address bar shows a Reader View button. A column of buttons at the left sets the rest: Text and layout holds the font, the text size and the spacing; Theme holds the colours. The text size is one setting for every article, not one per page. `Ctrl+Alt+R` again brings the page back.

`F11` makes Firefox fullscreen: no tabs, no address bar, only the page. `Super+F` does the same from Sway's side, for any window. Press the same key again to leave.

`Ctrl+=` makes the page itself larger, one step a press. `Ctrl+-` makes it smaller, and `Ctrl+0` puts it back to its own size. Firefox remembers the zoom for each site.

`Ctrl+F` still works in Reader View, so you can find your place again.

A shop page or a search results page has no article. Reader View has nothing to show there, and the button does not appear.

## example
Make a long article calm in three steps.

```keys
Super+D, fire, Enter                          Firefox opens
Ctrl+L, en.wikipedia.org/wiki/Hokusai, Enter  the article on the painter
Ctrl+Alt+R                                    Reader View: the text alone
F11                                           no tabs, no toolbar
F11, Ctrl+Alt+R                               back to the normal page
```
```output
Hokusai
```

The article's title sits at the top of Reader View, above the text.

## exercise
Predict first: in Reader View you make the text two steps larger on one article, then open Reader View on a second article. Is the second one larger too? Test it with two Wikipedia articles. Then make a normal page much too large with `Ctrl+=`, and put it back with one key.

```answer
Yes: Reader View's text size is one setting for every article, so the second article is larger too.
Ctrl+= several times makes the page larger; Ctrl+0 puts it back to its own size at once.
```

## quiz
```quiz
q: Which keys turn Reader View on and off?
a: Ctrl+Alt+R
```

```quiz
q: Which key leaves Firefox's fullscreen?
a: F11 again
```

```quiz
q: Which keys put a zoomed page back to its own size?
a: Ctrl+0
```

## mistakes
- Zooming every article by hand at night: set Reader View's text size once; it applies to all articles.
- Looking for a close button in fullscreen: there is none. Press `F11` (or `Super+F` if you used that).
- Pressing `Ctrl+Alt+R` on a shop page and waiting: there is no article, so nothing happens.

## next
Next, films with mpv, and watching one at the same moment as a friend with Syncplay.
