#!/bin/sh
# Start every chosen app in the test VM's desktop and check it opens a window; run every
# command-line tool once. Prints PASS/FAIL per app and exits non-zero on any FAIL.
#   VM=~/vm/... tools/vm-apptest.sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
VM=${VM:-$HOME/vm/void}
python3 -I "$here/vmctl.py" "$VM/test.sock" run "$(cat "$here/apptest-guest.sh")" --timeout 1500
