// Chess: puzzles (Lichess, CC0) and games against Stockfish, on a board of 8 × 104 px.
"use strict";
(function () {
    const { fromFen, legal, play, san, uci, parse, inCheck, colour, sq, fileOf, rankOf } = window.ChessRules;
    const N = 8;

    // ---- view ---------------------------------------------------------------------------
    const boardBox = document.getElementById("board"), panel = document.getElementById("panel"), list = document.getElementById("puzzles");
    let pos, flip = false, picked = -1, last = [], history = [], mode = null;

    function draw() {
        const targets = picked >= 0 ? legal(pos).filter(m => m.from === picked) : [];
        const grid = document.createElement("div");
        grid.className = "board";
        for (let row = 0; row < N; row++) for (let col = 0; col < N; col++) {
            const s = flip ? sq(7 - col, row) : sq(col, 7 - row), cell = document.createElement("div"), c = pos.b[s];
            if ((fileOf(s) + rankOf(s)) % 2) cell.classList.add("light");
            if (last.includes(s)) cell.classList.add("last");
            if (s === picked) cell.classList.add("here");
            if (targets.some(m => m.to === s)) {
                cell.classList.add("target");
                if (c !== "." || (pos.b[picked].toLowerCase() === "p" && s === pos.ep)) cell.classList.add("capture");
            }
            if (c !== ".") {
                const img = document.createElement("img");
                img.src = "chess/pieces/" + colour(c) + c.toUpperCase() + ".svg";
                img.alt = c;
                cell.append(img);
            }
            cell.addEventListener("click", () => tap(s));
            grid.append(cell);
        }
        boardBox.replaceChildren(grid);
        const moves = document.createElement("p");
        moves.className = "moves";
        history.forEach((h, i) => { const sp = document.createElement("span"); sp.textContent = (i % 2 ? "" : (Math.floor(i / 2) + 1) + ". ") + h + " "; if (i === history.length - 1) sp.className = "here"; moves.append(sp); });
        panel.querySelector(".moves")?.replaceWith(moves);
    }

    function tap(s) {
        if (!mode || mode.waiting) return;
        if (picked >= 0) {
            const options = legal(pos).filter(m => m.from === picked && m.to === s);
            if (options.length) { const m = options.find(o => !o.promo || o.promo === (mode.promo?.(o) || "q")); move(m, true); return; }
        }
        picked = colour(pos.b[s]) === pos.turn ? s : -1;
        draw();
    }

    function move(m, byHand) {
        history.push(san(pos, m));
        pos = play(pos, m);
        last = [m.from, m.to];
        picked = -1;
        draw();
        if (byHand) mode.after(m);
    }
    const say = t => { panel.querySelector(".say").textContent = t; };

    function setupPanel(title, actions) {
        panel.innerHTML = '<h3></h3><p class="say"></p><p class="moves"></p>';
        panel.querySelector("h3").textContent = title;
        actions.forEach(([label, fn]) => { const b = document.createElement("button"); b.textContent = label; b.addEventListener("click", fn); panel.append(b); });
    }

    // ---- puzzles --------------------------------------------------------------------------
    const puzzles = window.PUZZLES || [];
    function puzzle(i) {
        const pz = puzzles[i];
        list.querySelectorAll("a").forEach((a, k) => a.classList.toggle("here", k === i));
        pos = fromFen(pz.fen); history = []; last = []; picked = -1;
        const solution = pz.moves.map(t => ({ from: parse(t.slice(0, 2)), to: parse(t.slice(2, 4)), promo: t[4] }));
        let step = 0, before;
        const reply = () => { const m = solution[step++]; move(legal(pos).find(o => uci(o) === uci(m)), false); };
        mode = {
            promo: o => (solution[step] && uci(solution[step]).slice(0, 4) === uci(o).slice(0, 4)) ? solution[step].promo : "q",
            after(m) {
                if (uci(m) !== uci(solution[step])) {
                    say("Not this move. Try again.");
                    history.pop(); pos = before; last = []; draw(); return;
                }
                step++;
                if (step >= solution.length) { say("Solved."); mode.waiting = true; return; }
                say("Good.");
                mode.waiting = true;
                setTimeout(() => { reply(); before = pos; mode.waiting = false; }, 400);
            },
        };
        flip = fromFen(pz.fen).turn === "w";   // the solver plays the side that moves after the first move
        setupPanel(`Puzzle · ${pz.rating}`, [["Next puzzle", () => puzzle((i + 1) % puzzles.length)], ["Play the engine", game]]);
        reply();
        before = pos;
        say((pos.turn === "w" ? "White" : "Black") + " to move: find the best line.");
    }

    // ---- a game against Stockfish ------------------------------------------------------
    let engine = null;
    function game() {
        try { engine = engine || new Worker("chess/engine/stockfish-19-lite-single.js"); }
        catch { say("The engine could not start."); return; }
        pos = fromFen("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1");
        history = []; last = []; picked = -1; flip = false;
        const moves = [];
        let level = 5;
        engine.onmessage = e => {
            const m = /^bestmove (\S+)/.exec(e.data);
            if (!m || m[1] === "(none)") return;
            const found = legal(pos).find(o => uci(o) === m[1]);
            if (found) { moves.push(m[1]); move(found, false); }
            mode.waiting = false;
            if (!legal(pos).length) say(inCheck(pos, pos.turn) ? "Checkmate." : "Stalemate.");
        };
        engine.postMessage("uci");
        const think = () => {
            mode.waiting = true;
            engine.postMessage(`setoption name Skill Level value ${level}`);
            engine.postMessage(`position startpos moves ${moves.join(" ")}`);
            engine.postMessage("go movetime 800");
        };
        mode = { after(m) { moves.push(uci(m)); if (legal(pos).length) think(); else say(inCheck(pos, pos.turn) ? "Checkmate. Well played." : "Stalemate."); } };
        setupPanel("Game · you play White", [["Easier", () => { level = Math.max(0, level - 3); say(`Engine level ${level}`); }],
            ["Harder", () => { level = Math.min(20, level + 3); say(`Engine level ${level}`); }], ["New game", game], ["Puzzles", () => puzzle(0)]]);
        say(`Engine level ${level}. Your move.`);
        draw();
    }

    // ---- start ---------------------------------------------------------------------------------
    // the database's tags read as words: "mateIn1" -> "mate in 1"
    const words = t => t.replace(/([a-z])([A-Z0-9])/g, "$1 $2").toLowerCase();
    const ol = document.createElement("ol");
    puzzles.slice(0, 200).forEach((pz, i) => {
        const li = document.createElement("li"), a = document.createElement("a");
        a.href = "#"; a.textContent = `${i + 1}. ${pz.themes.slice(0, 2).map(words).join(", ")} · ${pz.rating}`;
        a.addEventListener("click", e => { e.preventDefault(); puzzle(i); });
        li.append(a); ol.append(li);
    });
    list.innerHTML = "<h3>Puzzles</h3>";
    list.append(ol);
    if (puzzles.length) puzzle(0); else { panel.innerHTML = '<p class="say"></p><p class="moves"></p>'; game(); }
})();
