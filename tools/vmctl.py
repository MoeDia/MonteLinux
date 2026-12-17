#!/usr/bin/env python3
"""Drive a QEMU guest over its serial console (a unix socket).

    vmctl.py SOCKET run 'COMMAND' [--timeout S]   run a shell command, print its output, exit with its status
    vmctl.py SOCKET wait 'TEXT'   [--timeout S]   wait until TEXT appears on the console
    vmctl.py SOCKET send 'TEXT'                    type TEXT (no newline added)

`run` needs a root shell at a prompt; it wraps the command in unique markers so
output and exit status are read back exactly.
"""
import argparse
import re
import socket
import sys
import time
import uuid


def connect(path: str, timeout: float) -> socket.socket:
    end = time.monotonic() + timeout
    while True:
        try:
            s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            s.connect(path)
            return s
        except OSError:
            if time.monotonic() > end:
                raise
            time.sleep(0.5)


def read_until(s: socket.socket, pattern: re.Pattern, timeout: float) -> str:
    buf = b""
    end = time.monotonic() + timeout
    s.settimeout(0.5)
    while time.monotonic() < end:
        try:
            chunk = s.recv(65536)
        except socket.timeout:
            continue
        if not chunk:
            break
        buf += chunk
        text = buf.decode("utf-8", "replace")
        if pattern.search(text):
            return text
    raise TimeoutError(f"timed out after {timeout:.0f}s; last output:\n{buf.decode('utf-8', 'replace')[-2000:]}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("sock")
    ap.add_argument("action", choices=["run", "wait", "send"])
    ap.add_argument("arg")
    ap.add_argument("--timeout", type=float, default=600)
    a = ap.parse_args()
    s = connect(a.sock, 30)
    if a.action == "send":
        s.sendall(a.arg.encode())
        return 0
    if a.action == "wait":
        read_until(s, re.compile(re.escape(a.arg)), a.timeout)
        return 0
    tag = uuid.uuid4().hex[:12]
    # the markers are split in the typed command so the echo never matches
    cmd = f"echo B{tag}; ( {a.arg} ) 2>&1; echo E{tag}:$?\n"
    cmd = cmd.replace(f"B{tag}", f"B''{tag}", 1).replace(f"E{tag}", f"E''{tag}", 1)
    s.sendall(cmd.encode())
    text = read_until(s, re.compile(rf"\nE{tag}:(\d+)"), a.timeout)
    body = text.split(f"B{tag}", 1)[-1]
    out, status = body.rsplit(f"E{tag}:", 1)
    sys.stdout.write(out.strip("\r\n").replace("\r", "") + "\n")
    return int(re.match(r"\d+", status).group())


if __name__ == "__main__":
    sys.exit(main())
