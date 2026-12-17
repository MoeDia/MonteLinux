#!/bin/bash
cd "$(dirname "$0")" || exit 1
for f in "$@"; do timeout 120 /Applications/Firefox.app/Contents/MacOS/firefox --headless --profile "$(mktemp -d)" --screenshot "$PWD/$f.png" --window-size=1920,1080 "file://$PWD/$f.html" >/dev/null 2>&1; echo "$f" >> rounds.log; done
