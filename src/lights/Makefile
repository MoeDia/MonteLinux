# lights: `make`, `make test`, `make install` (as root; PREFIX=/usr/local, owned by no package).
# Needs gcc, make and the kernel's userspace headers (Void: kernel-libc-headers). No libraries.
CC      ?= cc
PREFIX  ?= /usr/local
CFLAGS   = -std=c17 -O2 -Wall -Wextra -Wpedantic -Wshadow -Wconversion -Werror \
           -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=3 -fstack-protector-strong -pthread
LDFLAGS  = -pthread -Wl,-z,relro,-z,now

lights: lights.c
	$(CC) $(CFLAGS) -o $@ lights.c $(LDFLAGS)

test-lights: test.c lights.c
	$(CC) $(CFLAGS) -o $@ test.c $(LDFLAGS)

test: test-lights
	./test-lights

install: lights
	install -D -m 755 lights $(DESTDIR)$(PREFIX)/bin/lights
	install -D -m 755 check-lights $(DESTDIR)$(PREFIX)/bin/check-lights

clean:
	rm -f lights test-lights

.PHONY: test install clean
