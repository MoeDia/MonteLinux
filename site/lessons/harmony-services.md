---
id: harmony-services
title: Harmony, programs as services
part: projects
order: 60
minutes: 20
needs: [harmony-memory]
---
## idea
So far your programs ran, printed and ended. A service stays up and answers others.

```term service
a program that keeps running in the background and waits for requests
```

```term socket
an address, or a special file, where a program listens and others connect
```

```term client
a program that connects to a service and asks it something
```

On this PC, runit keeps services running. A runit service is a folder with one executable file in it, `run`, which starts the program with `exec`. If the program dies, runit starts it again, until you say `sv down`.

System services live in `/var/service`. Your own live in `~/.config/service`, where a runit of your own, started at login, watches for new folders; PipeWire and mpd already run there. `sv status`, `sv up` and `sv down` take the service's path.

A web server listens on a socket: here the address 127.0.0.1, which only this PC can reach, and port 8765. HTTP is only text over that socket. curl, Firefox and a Python script are all clients of it.

PostgreSQL is a service too. A table belongs to the database, and each client borrows rows by asking.

Your desktop works the same way. Sway is a service for windows: foot and Firefox are its clients, and each talks to it over a socket, a file in `$XDG_RUNTIME_DIR`. Sway runs one loop: take what happens next, deal with it quickly, wait again. A program in such a loop must never wait long for one thing, or everything else waits too.

## example
A service folder holds one small script.

```bash
mkdir -p ~/code/harmony/hi/www
printf 'hi\n' > ~/code/harmony/hi/www/index.html
printf '#!/bin/sh\nexec /usr/bin/python3 -m http.server 8765 --bind 127.0.0.1 --directory www\n' > ~/code/harmony/hi/run
chmod +x ~/code/harmony/hi/run
cat ~/code/harmony/hi/run
```

```output
#!/bin/sh
exec /usr/bin/python3 -m http.server 8765 --bind 127.0.0.1 --directory www
```

runit starts `run` inside the service's folder, so `www` means `~/code/harmony/hi/www`.

## exercise
Run the folder as one of your services, ask it something, stop it, and take it away.

Type `ln -s ~/code/harmony/hi ~/.config/service/hi` and wait five seconds. Type `sv status ~/.config/service/hi`. Type `curl -s http://127.0.0.1:8765/`. Then type `sv down ~/.config/service/hi`, run the same `curl` line again, and type `echo $?`. Predict what is left before you run it. Last, type `rm ~/.config/service/hi`.

```hint
After sv down, nobody listens at the port.
```

```answer
sv status prints a line starting with run:, the service's path, its process number and how many seconds it has run.
curl prints hi: the service handed out www/index.html.
After sv down, curl prints nothing and echo $? prints 7: curl could not connect, because nothing listens there now.
rm takes the link away, so runit stops watching it. Your folder in ~/code/harmony/hi stays.
```

## quiz
```quiz
q: What does runit run to start a service?
a: The executable file run in the service's folder.
```

```quiz
q: What do you call a program that asks a service something?
a: A client.
```

```quiz
q: Which program puts every window on your screen, with foot and Firefox as its clients?
a: Sway.
```

## mistakes
- Binding to `0.0.0.0` when `127.0.0.1` is enough: the service then answers the whole network. Bind to `127.0.0.1` for anything only you use.
- A web server without `--directory`: it hands out the folder it started in. Always name the folder to share.
- Forgetting to stop a test service: next time the port is taken and you read "Address already in use". `sv down` it, and remove the link.

## next
Next, which language for which job, read from your own PC.
