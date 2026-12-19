---
id: bluetooth
title: Bluetooth with bluetui
part: system
order: 400
minutes: 12
needs: [sound-pipewire]
---

## idea
Bluetooth on this PC has three parts. The `bluetoothd` system service talks to the Bluetooth radio; runit starts it at boot. Your user is in the `bluetooth` group, so you may use it without `sudo`. And bluetui is the window where you find, pair and connect devices.

```term pair
introduce a device to this PC once, so they trust each other from then on
```

```term connect
start using a paired device now; a paired device can be disconnected and connected again any time
```

`Super+Shift+B` opens bluetui in a floating window in the middle of the screen. It has three boxes: the adapter (this PC's radio), paired devices, and new devices. `Tab` moves between the boxes. `j` and `k` (or the arrow keys) move inside one. The bottom of the window lists the keys for the chosen box.

To add headphones: put them in pairing mode (their manual says how; often a long press). Press `s` to start scanning. They appear under new devices. Move to them and press `Space` or `Enter` to pair. If a code appears, check it matches and press `Enter`. They move to paired devices. There, `Space` or `Enter` connects and disconnects, `t` trusts (so they may connect by themselves), `u` unpairs, and `e` renames. In the adapter box, `o` turns the radio on and off. `q` quits, and so does `Super+Shift+B` again.

Bluetooth headphones are a sink in PipeWire like any other. When they connect, they appear in `wpctl status` and in wiremix.

## example
Check the service, then open bluetui.

```bash
sudo sv status bluetoothd
```
```output
run: bluetoothd: (pid 812) 5310s
```
```keys
Super+Shift+B     bluetui opens, floating, centred
Tab               the next box is chosen
s                 scanning starts; new devices appear
q                 bluetui closes
```

`run:` means the service is running; the numbers will differ.

## exercise
Pair and connect a pair of Bluetooth headphones, then make them the place sound goes. If you have none, write down the keys you would press, in order.

```hint
After pairing, the headphones are a new sink. The sound lesson showed two ways to make a sink the default.
```

```answer
Put the headphones in pairing mode.
Super+Shift+B opens bluetui. Press Tab until the new devices box, press s to scan.
Move to the headphones with j or k and press Space (or Enter) to pair; confirm a code with Enter if asked.
In paired devices, choose them and press Space to connect; t trusts them for next time.
Press q. Then wpctl status: note the headphones' sink number and run wpctl set-default with it,
or open wiremix, go to the output tab, choose them and press d.
```

## quiz
```quiz
q: Which keys open bluetui?
a: Super+Shift+B
```

```quiz
q: In bluetui, which key starts and stops scanning?
a: s
```

```quiz
q: What is the difference between pairing and connecting?
a: Pairing introduces the device once; connecting starts using a paired device now.
```

## mistakes
- Scanning while the headphones are not in pairing mode: they never appear. Put them in pairing mode first, then press `s`.
- Pairing again every time: a paired device only needs connecting. Trust it with `t` so it can connect by itself.
- Headphones connected but no sound in them: they are not the default sink yet. Use `wpctl set-default` or `d` in wiremix.

## next
Next, your music library with mpd and rmpc.
