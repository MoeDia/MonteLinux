---
id: when-a-notice-asks
title: Notices, and the ones that ask
part: system
order: 130
minutes: 11
needs: [six-keys]
---

## idea
A notice is a small box at the top right of the screen. A program sends it to tell you something: a timer ended, a drive is safe to pull out, a download finished. On this PC the program that draws them is fnott.

```term notice
a short message a program shows at the top right of the screen for a few seconds
```

```term fnott
the program that draws notices on this PC
```

Most notices just tell, then go. A normal notice stays for six seconds. A critical one, with a red frame, stays until you close it, because red means something is live or wrong. A click on a notice closes it.

A few notices also ask. They carry actions, such as "Open" or "Eject". fnott does not draw buttons for them. Instead, `fnottctl actions` opens the actions of the newest notice as a rofi list. Pick one with the arrows and `Enter`, the same as any other menu.

```term action
a choice a notice offers, like Open or Eject; picking it tells the sending program what to do
```

`fnottctl` is the small command that controls fnott from a terminal:

```keys
fnottctl actions        pick one of the newest notice's actions in a rofi list
fnottctl dismiss        close the newest notice
fnottctl dismiss all    close every notice on screen
fnottctl list           show the numbers of the notices on screen
```

No key is bound to these: you type them when you need them. A notice that asks never acts by itself. Closing it without picking simply means "no answer".

You can send notices yourself with `notify-send`. That is useful in scripts, and it is how this lesson lets you practise.

## example
Send a critical notice that asks a question, and answer it from a second terminal.

```bash
notify-send -u critical -A yes=Yes -A no=No "Tea" "Put the kettle on?"
```
```output
a notice with a red frame at the top right: Tea / Put the kettle on?
the terminal waits; it prints nothing yet
```

In a second terminal (`Super+Return`):

```keys
fnottctl actions    a rofi list opens with two rows: Yes, No
Enter               Yes is chosen; the notice closes
```
```output
yes
```

The word `yes` appears in the first terminal: the name of the action you chose.

## exercise
Send yourself a normal notice that says "stretch your legs", watch how long it stays, then send a critical one and close it from the terminal instead of with the mouse.

```hint
`-u critical` makes a notice stay. One fnottctl command closes the newest notice.
```

```answer
notify-send "Break" "stretch your legs"
It shows at the top right and goes by itself after about six seconds.
notify-send -u critical "Break" "stretch your legs"
It has a red frame and stays. Close it with:
fnottctl dismiss
(fnottctl dismiss all would close every notice at once.)
```

## quiz
```quiz
q: How long does a normal notice stay on this PC?
a: About six seconds.
```

```quiz
q: Which command shows the actions of the newest notice, as a rofi list?
a: fnottctl actions
```

```quiz
q: A red-framed notice has been on screen for a minute. Why is it still there?
a: It is critical: critical notices stay until you close them.
```

## mistakes
- Looking for buttons on a notice: fnott shows none. Type `fnottctl actions` to see its choices.
- Clicking a notice that asks, to answer it: a click closes it and never shows the list of choices. Use `fnottctl actions` first.
- Waiting for a critical notice to go away: it never will by itself. Click it or type `fnottctl dismiss`.
- Running `fnottctl actions` after the notice went: there is nothing left to answer. Act within six seconds, or ask the program again.

## next
Next, the clipboard: what you copy is kept in a history, and `Super+V` brings it back.
