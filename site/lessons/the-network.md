---
id: the-network
title: The network, one cable and dhcpcd
part: system
order: 460
minutes: 12
needs: [services-runit]
---

## idea
This PC reaches the internet through one ethernet cable. There is no Wi-Fi setup and no network menu. When the cable is in, it works.

The service that makes it work is `dhcpcd`. When the cable connects, dhcpcd asks the router for an address. The router answers with three things: an address for this PC, the way out to the internet, and the servers that turn names like `voidlinux.org` into numbers.

```term IP address
the number that names this PC on the network, like 192.168.1.23
```

```term router
the box at home that hands out addresses and passes traffic to the internet
```

```term DNS
the service that turns a name like voidlinux.org into an IP address
```

Three commands show each piece:

- `ip -br addr` lists the network devices and their addresses, one line each.
- `ip route` shows the way out: the line starting `default via` names the router.
- `cat /etc/resolv.conf` shows the DNS servers, on lines starting `nameserver`.

Then `ping -c 3 voidlinux.org` tests all of it at once: the name must be looked up and the packets must travel out and back.

The clock depends on the network too. The `chronyd` service asks time servers for the exact time and keeps the clock right. `chronyc tracking` shows how close it is.

If the network breaks, go in order: the cable, then `sudo sv status dhcpcd`, then `sudo sv restart dhcpcd`, then the three commands above. The step that fails tells you where the problem is.

## example
```bash
ip -br addr
```
```output
lo               UNKNOWN        127.0.0.1/8 ::1/128
enp5s0           UP             192.168.1.23/24 fe80::2d8:61ff:fe12:3456/64
```

`lo` is the PC talking to itself. The second line is the cable: `UP` means it is connected, and `192.168.1.23/24` is the address the router gave. Your device name and numbers will differ.

## exercise
Walk the whole path once: the address, the way out, the DNS servers, a ping to voidlinux.org, and the state of the dhcpcd service. Write down the router's address from `ip route`.

```hint
The router is the address after "default via".
```

```answer
ip -br addr                  # the cable's line says UP, with an address
ip route                     # default via 192.168.1.1 dev enp5s0 ... : the router is 192.168.1.1
cat /etc/resolv.conf         # nameserver lines: the DNS servers
ping -c 3 voidlinux.org      # three replies, then a summary with 0% packet loss
sudo sv status dhcpcd        # run: dhcpcd: (pid ...) ...s
```

## quiz
```quiz
q: Which service asks the router for this PC's address?
a: dhcpcd
```

```quiz
q: In the output of ip route, what does the line starting "default via" tell you?
a: The router's address: the way out to the internet.
```

```quiz
q: ping -c 3 1.1.1.1 works but ping -c 3 voidlinux.org fails. Which piece is broken?
a: DNS: numbers travel, but names are not turned into numbers. Look at /etc/resolv.conf.
```

## mistakes
- Restarting the PC first when the network drops: it hides the cause. Check the cable, then `sudo sv restart dhcpcd`, then the three commands.
- Running `ping voidlinux.org` without `-c 3`: it never stops by itself. Press `Ctrl+C` to stop it.
- Reading `lo` as the network: it is only the PC itself. Look at the other line.

## next
Next, see how Steam runs here, as a plain Void package.
