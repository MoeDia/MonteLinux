# monte-lights: `make`, `make test`, `make install` (as root; PREFIX=/usr/local, owned by no package).
# Needs gcc, make and the kernel's userspace headers (Void: kernel-libc-headers). No libraries.
CC      ?= cc
PREFIX  ?= /usr/local
CFLAGS   = -std=c17 -O2 -Wall -Wextra -Wpedantic -Wshadow -Wconversion -Werror \
           -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=3 -fstack-protector-strong -pthread
LDFLAGS  = -pthread -Wl,-z,relro,-z,now

monte-lights: monte-lights.c
	$(CC) $(CFLAGS) -o $@ monte-lights.c $(LDFLAGS)

test-monte-lights: test.c monte-lights.c
	$(CC) $(CFLAGS) -o $@ test.c $(LDFLAGS)

test: test-monte-lights
	./test-monte-lights

install: monte-lights
	install -D -m 755 monte-lights $(DESTDIR)$(PREFIX)/bin/monte-lights
	install -D -m 755 monte-check-lights $(DESTDIR)$(PREFIX)/bin/monte-check-lights

clean:
	rm -f monte-lights test-monte-lights

.PHONY: test install clean
