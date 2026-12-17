# Regenerating the renders and re-running the audit

Run everything from this folder (`docs/design/source/`).

## What you need
- Python 3, standard library only.
- Firefox, for headless screenshots.
- Inputs that are not stored in the repo:
  - **`wall/*.jpg`:** the five paintings. Download them from the Commons links in `../CREDITS.md`, resize to 2000 px wide, and save as `wave.jpg`, `kanbara.jpg`, `annunciation.jpg`, `tempest.jpg` and `venus.jpg`.
  - **`icons/papirus-<name>.svg`:** Papirus app icons (GPL-3.0) for `firefox`, `org.xfce.thunar` (= `system-file-manager`), `transmission`, `libreoffice-writer`, `steam` and `folder-orange`. Set `ENSO_ICONS` to their folder if it isn't `icons/`.
  - **`logo/voidlogo-enso.png`:** copy it from `../assets/logo/`.

## Build the pages
```
python3 -I gen.py            # writes *.html (a page is rewritten only when its content changes)
```

## Screenshot them (1920 × 1080)
`shot.sh` runs this command for each page given to it:
```
firefox --headless --profile "$(mktemp -d)" --screenshot "$PWD/<page>.png" --window-size=1920,1080 "file://$PWD/<page>.html"
```
On macOS the binary is `/Applications/Firefox.app/Contents/MacOS/firefox`.

- **Batch size:** run 10–15 pages per call.
- **Shoot these last:** `bar-options` and `osd-compare` zoom into other pages' PNGs, so shoot them after the rest.

## Run the audit
```
python3 -I chk/audit.py > chk/audit.md      # about 5 minutes; run it in the foreground
```
- **Output:** a PASS/FAIL row per check, and `chk/inventory.md`, the 308-surface inventory with its coverage.
- **Stale renders:** a page whose PNG is older than its HTML fails, so a forgotten screenshot can't pass.
- **Approved state:** D13 measured 988 PASS, 0 FAIL.

## Files
| File | What it is |
|---|---|
| `gen.py` | builds every page |
| `base.css` | tokens and component styles |
| `recolor.py` | recolours the Chessnut pieces |
| `recolor_logo.py` | recolours Void's logo |
| `void.txt` | fastfetch's ASCII logo |
| `chk/audit.py` | the main checks |
| `chk/boxes.py` | finds framed boxes and measures their padding |
| `chk/inventory.py` | every surface and its symmetry, centring and grid checks |
| `chk/measure.py`, `chk/runs.py` | PNG decoding and ink runs |
| `pieces/chessnut/` | the original Chessnut pieces, Apache-2.0 (see `../CREDITS.md`) |
