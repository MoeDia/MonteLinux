# make check: every check that runs on a development machine.
#   shell scripts   shellcheck, 0 findings
#   Python          compiles
#   chess rules     perft against published counts
#   learning site   lessons parse and the committed site is up to date
#   lights          unit tests (Linux only: they need the kernel's headers)
SHELL := /bin/sh
HASH := \#
SCRIPTS := $(shell git ls-files | while read -r f; do [ -f "$$f" ] && [ ! -L "$$f" ] && head -1 "$$f" | grep -qE '^$(HASH)!.*(sh|bash)' && echo "$$f"; done)

.PHONY: check site
check:
	shellcheck -x $(SCRIPTS)
	shellcheck -s bash home/.bashrc home/.bash_profile
	shellcheck -s sh rootfs/etc/runit/core-services/90-cpu-performance.sh rootfs/etc/runit/core-services/95-trim.sh
	python3 -c 'import sys; [compile(open(f, encoding="utf-8").read(), f, "exec") for f in sys.argv[1:]]' home/.local/bin/render-levels home/.local/bin/play home/.local/bin/pointer home/.local/bin/torrent tools/audit-shots.py tools/build-site.py tools/vmctl.py
	node tools/test-chess.js
	python3 tools/build-site.py --check
	@if [ "$$(uname)" = Linux ]; then $(MAKE) -C src/lights test; else echo "lights: skipped (Linux only)"; fi
	@echo "make check: all passed"

site:
	python3 tools/build-site.py
