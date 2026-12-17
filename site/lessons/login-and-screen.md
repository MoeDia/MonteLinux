---
id: login-and-screen
title: From power button to desktop
part: system
order: 20
minutes: 10
needs: [how-to-use-this-course]
---

## idea
One person uses this PC. So when you press the power button, nothing asks for your name or password. The PC starts quietly, logs you in by itself, and the desktop appears.

```term auto-login
the PC logs in your user by itself at start, with no password asked
```

Your password still matters. You type it in two places: on the lock screen, and when a command asks for the right to change the system. Keep it to yourself.

The desktop is plain on purpose. There is a wallpaper, the windows you open, and one bar at the bottom of the screen. There is no start button, no tray of small icons, and no title bars on windows. You reach things by keys, and the bar tells you what is going on.

```term bar
the black capsule along the bottom edge: sound and time on the left, your desks in the middle, date, brightness and keyboard layout on the right
```

At the right end of the bar you see `EN ع`. The bright one is the keyboard layout you are typing in: English or Arabic. `Alt+Shift` switches between them.

```term window
a program's own rectangle on the screen; it stays until you close it
```

The first window most people open is the terminal, a window where you type commands. It shows two names that were chosen when this PC was installed: your user name and the computer's name.

## example
Open a terminal and ask the PC who you are:

```keys
Super+Return   a terminal window opens and fills the screen
whoami         then Enter: your user name
hostname       then Enter: the computer's name
```
```output
the two names you typed when this PC was installed, one under the other
```

## exercise
Open a terminal with `Super+Return`. Press `Alt+Shift` and type a few letters: they come out in Arabic. Look at the bar's right end while you do it. Press `Alt+Shift` again and check you are back in English. Then close the terminal with `Super+Shift+Q`.

```hint
Watch which of EN and ع is bright before and after each switch.
```

```answer
After the first Alt+Shift, ع turns bright and EN goes faint, and the letters you type are Arabic. After the second, EN is bright again. Super+Shift+Q closes the window.
```

## quiz
```quiz
q: Does this PC ask for your password when it starts?
a: No. It logs you in by itself.
```
```quiz
q: Name the two places where you do type your password.
a: The lock screen, and a command that asks for the right to change the system.
```
```quiz
q: Which keys switch the keyboard between English and Arabic?
a: Alt+Shift.
```

## mistakes
- Typing a command and getting Arabic letters: the layout was switched by a stray `Alt+Shift`. Look at the bar, then press `Alt+Shift` once.
- Looking for a start button or a tray: there is none. Keys and the launcher open everything.
- Caps Lock on when typing a password: the password is refused. Turn Caps Lock off and type it again.

## next
Next come the six keys that open almost everything on this PC.
