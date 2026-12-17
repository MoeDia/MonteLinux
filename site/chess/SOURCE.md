# Sources for the chess files

## Puzzles: `puzzles.json`

- **Source:** the Lichess open database, puzzles section, https://database.lichess.org/#puzzles
- **File:** `lichess_db_puzzle.csv.zst` (311,006,374 bytes, `Last-Modified: Tue, 01 Dec 2026 20:55:29 GMT`; the page says "This file was last updated on 2026-12-02").
- **Licence:** CC0 (public domain). Checked on https://database.lichess.org/ on 18 Dec 2026. The page header says:

  > Database exports are released under the Creative Commons CC0 license. Use them for research, commercial purpose, publication, anything you like. You can download, modify and redistribute them, without asking for permission.

  The licence link on that page points to https://tldrlegal.com/license/creative-commons-cc0-1.0-universal. (The same page puts only the broadcast games under CC BY-SA 4.0; no broadcast data is used here.)
- **How they were chosen:** the first 1,500,000 rows of the CSV were streamed (the file is ordered by puzzle id, not by rating or theme). Rows were kept when Popularity >= 85, NbPlays >= 1000 and RatingDeviation <= 90. In each rating band, puzzles were ranked by popularity, then plays, and taken in turn from each main theme so the themes stay spread out, with at most 45 endgames per band.
- **Bands (100 each, 600 in all):** 600-899, 900-1199, 1200-1499, 1500-1799, 1800-2099, 2100-2399.
- **Fields:** `id`, `fen`, `moves`, `rating`, `themes`, copied unchanged from the CSV columns PuzzleId, FEN, Moves (split on spaces), Rating, Themes (split on spaces). The array is sorted by band, then rating.
- **Reading a puzzle:** moves are UCI. `fen` is the position before the opponent's move. The first move is the opponent's move; show the board after it. The second move starts the solution, and the solver plays every other move after that. For mate puzzles, any move that mates in one also counts.
- **Checked:** every move of all 600 puzzles was replayed with python-chess 2.0.0: all legal, and every puzzle tagged `mate` ends in checkmate.

## Engine: `engine/`

- **Package:** npm `stockfish` 19.0.2 (Stockfish.js by Nathan Rugg, Stockfish 19), published 10 Dec 2026.
- **Source URL:** https://registry.npmjs.org/stockfish/-/stockfish-19.0.2.tgz (integrity `sha512-07S8KS41u7LbhlI3cgdl//zeJtBk9/ul3Q2FId9gWXNRXCoNn3D+iURp8DxYDEZtXhrx8lk6MeZR/jg46/eKIA==`, matched after download). The same files are on https://github.com/nmrugg/stockfish.js/releases/tag/v19.0.2.
- **Build:** "Lite, single-threaded", the one the package README recommends: no threads, no `SharedArrayBuffer`, no cross-origin isolation needed. It reports `id name Stockfish 19 Lite WASM`.
- **Files, unmodified, copied from `package/bin/` and `package/Copying.txt`:**

  | File | Bytes | SHA-256 |
  | --- | --- | --- |
  | `stockfish-19-lite-single.js` | 28,360 | `2ecba87750dc4dbd47085c1975610980f0cedba87ebab2e47a91f43ba5c3404c` |
  | `stockfish-19-lite-single.wasm` | 1,845,971 | `ee4f115bdb2d32cadf96cada104a05b5ec257d7ad6f57582190b49bc71f096de` |
  | `LICENSE` (the package's `Copying.txt`, GPL-3.0) | 35,821 | `0b383d5a63da644f628d99c33976ea6487ed89aaa59f0b3257992deac1171e6b` |

- **Licence:** GPL-3.0 (package.json `"license": "GPL-3.0"`; the README says the engine code is GPL v3, see `Copying.txt`). Anyone given the site must be able to get the source: https://github.com/nmrugg/stockfish.js (tag v19.0.2) and https://github.com/official-stockfish/Stockfish.
- **Use:** `new Worker("engine/stockfish-19-lite-single.js")`, then UCI over `postMessage`. The `.js` file fetches the `.wasm` file next to it.
- **Known limit (tested 18 Dec 2026, Firefox 162.0 headless on macOS):** loaded from `file://`, Firefox refuses to start any Web Worker, even a one-line one, so the engine does not start. Served from `http://127.0.0.1`, the same files answer `uciok` and `bestmove e2e4` at depth 12. The site needs a local web server, or another way to load the engine, before games and review work.
