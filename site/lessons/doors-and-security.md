---
id: doors-and-security
title: Doors, and who may knock
part: system
order: 520
minutes: 14
needs: [the-network]
---

## idea
A program that waits for connections listens at a numbered door, a port. The address it listens on decides who can knock.

```term port
a numbered door on one machine, from 1 to 65535; a program listens at it
```

- `127.0.0.1` (or `[::1]`) means this PC alone. Nobody else can reach it.
- `0.0.0.0` (or `[::]`) means every address, so other machines on the network too.

On this PC almost nothing listens. mpd waits on `127.0.0.1:6600`, so only programs on this PC, like rmpc and the bar, can control the music. chronyd keeps a small control door on `127.0.0.1` too. Transmission opens a door to other machines while it runs: its peer port, 51413 unless you change it in its Preferences, so other people's torrent programs can reach it. Close Transmission and the door closes.

```term firewall
rules in the kernel that decide which connections may reach a door
```

Whether a firewall is installed, check rather than assume: `xbps-query -l | grep -E 'nftables|iptables'`. The router at home also stands between this PC and the internet.

Two more doors are inside the PC.

- **sudo.** Members of the `wheel` group may run any command as root, after typing their password. Three commands need no password: `zzz`, `reboot` and `poweroff`, so the power menu works. `sudo -l` shows exactly this.
- **The CPU.** The kernel starts with `mitigations=off`. That makes the CPU faster, but removes protections against a family of attacks in which one program reads another's memory through the CPU itself. The trade was made on purpose. Keep Firefox updated, since web pages run code.

Firefox has rules of its own, set for everyone in `/etc/firefox/policies/policies.json`: no telemetry, HTTPS-only, tracking protection on. `about:policies` in Firefox lists them.

## example
List every listening door, with the program where you own it.

```bash
ss -tulpn
```
```output
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:Port Process
udp   UNCONN 0      0          127.0.0.1:323       0.0.0.0:*
udp   UNCONN 0      0              [::1]:323          [::]:*
tcp   LISTEN 0      5          127.0.0.1:6600      0.0.0.0:*    users:(("mpd",pid=1043,fd=8))
```

Your list will look something like this. Lines for system services show no program name unless you add `sudo` in front.

## exercise
Open Transmission from the launcher, then run `ss -tulpn` again. Find its new lines and say who can reach them. Close Transmission and check that they are gone. Then run `sudo -l` and read which commands need no password.

```hint
Look for the port number Transmission's Preferences show on its Network page.
```

```answer
With Transmission open, new lines appear on its peer port (51413 by default),
listening on 0.0.0.0 and [::]: other machines can reach them.
After closing Transmission, those lines are gone.

sudo -l
    (ALL : ALL) ALL
    (root) NOPASSWD: /usr/bin/zzz, /usr/bin/reboot, /usr/bin/poweroff
```

## quiz
```quiz
q: mpd listens on 127.0.0.1:6600. Can a phone at home reach it?
a: No: 127.0.0.1 is this PC alone.
```

```quiz
q: Which commands may you run with sudo without a password?
a: zzz, reboot and poweroff, for the power menu. Everything else asks for your password.
```

```quiz
q: What does mitigations=off trade away?
a: Protections against attacks where one program reads another's memory through the CPU, in exchange for speed.
```

## mistakes
- Reading `0.0.0.0` as "nothing": it means every address. That door is open to the network.
- Assuming a firewall is there because another PC had one: check with `xbps-query -l`.
- Leaving Transmission open all day without need: its door stays open while it runs. Close it when the downloads are done.

## next
Next, put the whole system part together in one review.
