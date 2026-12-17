---
id: http-basics
title: HTTP, how a browser and a server talk
part: programming
order: 380
minutes: 14
needs: [json-and-csv]
---
## idea
Every page you open is a short talk in plain text. The browser asks for a path. The server answers.

```term HTTP
the plain text a browser and a server send each other: a question, then an answer.
```

```term server
a program that waits for questions and answers each one.
```

```term status code
the number that starts an answer: 200 means here it is, 404 means no such file.
```

The question is short: `GET /hello.txt HTTP/1.1`, a few header lines, and an empty line. The answer has three parts: the status code, a few header lines such as `Content-Type`, which says what kind of file follows, and the body, the file itself.

A browser does exactly this for the page, and again for each picture and style file the page names.

`127.0.0.1` is the address of your own PC. A server bound to it can only be reached from this PC, which is what you want while you practise. A port is a numbered door on that address; two servers cannot use the same one.

Python comes with both halves: `http.server` is a small server that hands out the files in a folder, and `urllib.request` is a client that asks for them.

## example
In `~/code/python`, make a file for the server to hand out:

```bash
echo "hello from the server" > hello.txt
```

Then a tiny server in your program, and a client asking it for that file. The thread line lets the server run beside the rest of the program; port 0 lets the system pick a free door. Save it as `http1.py` and run `python3 http1.py`:

```python
import http.server
import threading
import urllib.request

server = http.server.HTTPServer(("127.0.0.1", 0), http.server.SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever, daemon=True).start()
reply = urllib.request.urlopen(f"http://127.0.0.1:{server.server_port}/hello.txt")
print(reply.status, reply.headers["Content-Type"])
print(reply.read().decode(), end="")
```

```output
127.0.0.1 - - [18/Dec/2026 21:41:07] "GET /hello.txt HTTP/1.1" 200 -
200 text/plain
hello from the server
```

The first line is the server's own log: who asked, when, what, and the status code it gave. Your two lines follow.

## exercise
First, guess: if you ask the example's server for `/nothing.txt`, which status code comes back?

Then change `hello.txt` in the `urlopen` line to `nothing.txt` and run again. Python stops with an error. Which number in its last line is the status code? Put `hello.txt` back.

Last, watch a browser do the same talk. In the same folder, start Python's server on its own:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open Firefox at `http://127.0.0.1:8000/hello.txt`. Press `Ctrl+Shift+E` to open the Network panel, then `F5` to load the page again. Click the line for `hello.txt` and find its status and its `Content-Type`. Back in the terminal, read the server's log lines, then stop it with `Ctrl+C`.

```hint
The server looks for the file in the folder you started it in. A file that is not there is the classic 404.
```

```answer
The guess: 404.

The last line reads:
urllib.error.HTTPError: HTTP Error 404: File not found
The 404 is the status code; "File not found" is its short name.

In Firefox's Network panel the hello.txt line shows status 200 and Content-Type text/plain. The terminal shows one log line per question, such as "GET /hello.txt HTTP/1.1" 200. If you load a path that is not there, the panel and the log both show 404.
```

## quiz
```quiz
q: Which status code means here it is?
a: 200
```

```quiz
q: Which status code means no such file?
a: 404
```

```quiz
q: Is `127.0.0.1` your own PC or a far server?
a: Your own PC.
```

## mistakes
- Starting a server on a port something else already uses. Python stops with "Address already in use". Pick another number, or stop the other server.
- Forgetting that a server runs on until you stop it. Stop `python3 -m http.server` with `Ctrl+C`. In the example, `daemon=True` ends it with the program.
- Calling 404 a bug in your code. It is an honest answer: that path is not there. Check the path and the folder the server started in.

## next
Next, a first web page of your own, written by hand.
