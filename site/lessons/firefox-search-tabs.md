---
id: firefox-search-tabs
title: Finding things fast in Firefox
part: system
order: 340
minutes: 12
needs: [firefox-keys]
---

## idea
The address bar takes two kinds of text. An address, such as `kernel.org`, opens that page. Anything else becomes a search with your search engine.

```term search engine
the site that answers what you type in the address bar; you choose it in Settings, under Search
```

```term search shortcut
a word starting with @, such as @wikipedia, that sends one search straight to one site
```

Type `@` alone in the address bar and Firefox lists the search shortcuts it knows. Pick one, or type it, then a space, then your words. The list depends on your Firefox version and region, so read it once rather than guessing.

Inside a page, `Ctrl+F` opens the find bar at the bottom of the window. It counts as you type: "3 of 14 matches" means you are on the third of fourteen. `Enter` goes to the next match, `Shift+Enter` back one, and `Esc` closes the bar. Capital letters do not matter, and parts of words count too, unless you tick Match Case or Whole Words in the bar.

Two more lists are one key away. `Ctrl+H` opens your history at the side of the window: every page you visited, newest first. Press `Ctrl+H` again to close it. `Ctrl+Shift+Y` opens your downloads in a window of their own. Firefox saves downloads to `~/Downloads`.

Searching again for a page you already saw is slow. Your history has it.

## example
Search Wikipedia straight from the address bar, then find a word in the article.

```keys
Super+D, fire, Enter        Firefox opens
Ctrl+L                      the address is selected
@wikipedia runit, Enter     Wikipedia's article on runit
Ctrl+F                      the find bar opens at the bottom
service, Enter              the next place "service" appears, highlighted
Esc                         the find bar closes
```
```output
runit - Wikipedia
```

If `@wikipedia` is not in your list, type `@` first and choose Wikipedia from what Firefox shows.

## exercise
Predict first, then test. You type each of these into the address bar and press `Enter`: `kernel.org`, `kernel org`, `@wikipedia kernel`. Which opens a page, and which searches, and where? Afterwards, open your history and your downloads with the keyboard, and close them again.

```hint
Look for a dot without spaces, for a space, and for the @.
```

```answer
kernel.org opens the kernel's web site: it looks like an address.
kernel org searches your search engine for the two words: the space makes it a search.
@wikipedia kernel searches Wikipedia for "kernel".
Ctrl+H opens the history at the side; Ctrl+H again closes it.
Ctrl+Shift+Y opens the downloads window; Super+Shift+Q closes that window.
```

## quiz
```quiz
q: In the find bar, which key goes back to the previous match?
a: Shift+Enter
```

```quiz
q: How do you see every search shortcut Firefox knows?
a: Type @ alone in the address bar.
```

```quiz
q: Which keys open your downloads?
a: Ctrl+Shift+Y
```

## mistakes
- Typing an address with a space in it: it becomes a search. Remove the space.
- Scrolling a long page looking for one word: `Ctrl+F` finds it at once.
- Searching the web again for a page you read last week: `Ctrl+H` and a few letters of its title find it.

## next
Next, the two extensions Firefox has here, what extensions may see, and the rules this PC sets for Firefox.
