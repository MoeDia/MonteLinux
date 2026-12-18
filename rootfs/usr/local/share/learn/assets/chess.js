// Chess: puzzles (Lichess, CC0) and games against Stockfish, on a board drawn in ASCII like a terminal's:
// each piece four lines of five characters, your side in green, a dot on every empty square.
"use strict";
(function () {
    const { fromFen, legal, play, san, uci, parse, inCheck, colour, sq, fileOf, rankOf } = window.ChessRules;
    const N = 8;
    const ART = {
        k: [" _+_ ", " )_( ", " | | ", "/___\\"],
        q: [" \\|/ ", " )_( ", " | | ", "/___\\"],
        r: ["|_|_|", " | | ", " | | ", "/___\\"],
        b: ["  o  ", " (/) ", " | | ", "/___\\"],
        n: [" __  ", "/ o\\ ", "\\_  )", "/___\\"],
        p: ["     ", "  o  ", " ( ) ", " /_\\ "],
    };

    // ---- view ---------------------------------------------------------------------------
    const boardBox = document.getElementById("board"), panel = document.getElementById("panel");
    let pos, flip = false, picked = -1, last = [], history = [], mode = null;

    function draw() {
        const targets = picked >= 0 ? legal(pos).filter(m => m.from === picked) : [];
        const grid = document.createElement("div"), label = text => { const d = document.createElement("i"); d.textContent = text; grid.append(d); };
        grid.className = "board";
        for (let row = 0; row < N; row++) {
            label(flip ? row + 1 : 8 - row);
            for (let col = 0; col < N; col++) {
                const s = flip ? sq(7 - col, row) : sq(col, 7 - row), cell = document.createElement("div"), c = pos.b[s];
                if ((fileOf(s) + rankOf(s)) % 2) cell.classList.add("light");
                if (last.includes(s)) cell.classList.add("last");
                if (s === picked) cell.classList.add("here");
                if (targets.some(m => m.to === s)) {
                    cell.classList.add("target");
                    if (c !== "." || (pos.b[picked].toLowerCase() === "p" && s === pos.ep)) cell.classList.add("capture");
                }
                if (c === ".") cell.textContent = "·";
                else {
                    const art = document.createElement("pre");
                    art.textContent = ART[c.toLowerCase()].join("\n");
                    cell.append(art);
                    cell.classList.add(colour(c) === (flip ? "b" : "w") ? "mine" : "theirs");   // you play the side at the bottom
                }
                cell.addEventListener("click", () => tap(s));
                grid.append(cell);
            }
        }
        label("");
        for (let col = 0; col < N; col++) label("abcdefgh"[flip ? 7 - col : col]);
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

    // the panel's actions: a key each, shown as [key] label and pressed from the keyboard
    let actions = [];
    function setupPanel(title, acts) {
        actions = acts;
        panel.innerHTML = '<h1></h1><p class="say"></p><p class="moves"></p>';
        panel.querySelector("h1").textContent = title;
        acts.forEach(([key, label, fn]) => {
            const b = document.createElement("button"), k = document.createElement("kbd");
            k.textContent = key;
            b.append(k, label);
            b.addEventListener("click", fn);
            panel.append(b);
        });
    }
    document.addEventListener("keydown", e => {
        if (e.ctrlKey || e.metaKey || e.altKey) return;
        const a = actions.find(([key]) => key === e.key);
        if (a) a[2]();
    });

    // ---- puzzles --------------------------------------------------------------------------
    const puzzles = window.PUZZLES || [];
    function puzzle(i) {
        const pz = puzzles[i];
        const s = progress(); s.chess = i; store.write(s);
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
                if (step >= solution.length) {
                    say("Solved.");
                    mode.waiting = true;
                    const s = progress(); s.chess = (i + 1) % puzzles.length; store.write(s);
                    return;
                }
                say("Good.");
                mode.waiting = true;
                setTimeout(() => { reply(); before = pos; mode.waiting = false; }, 400);
            },
        };
        flip = fromFen(pz.fen).turn === "w";   // the solver plays the side that moves after the first move
        setupPanel(`puzzle ${i + 1} · ${pz.rating}`, [["n", "next puzzle", () => puzzle((i + 1) % puzzles.length)], ["e", "play the engine", game]]);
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
        setupPanel("game · you play white", [["-", "easier", () => { level = Math.max(0, level - 3); say(`Engine level ${level}`); }],
            ["+", "harder", () => { level = Math.min(20, level + 3); say(`Engine level ${level}`); }], ["n", "new game", game],
            ["p", "puzzles", () => puzzle(progress().chess || 0)]]);
        say(`Engine level ${level}. Your move.`);
        draw();
    }

    // ---- start: the next puzzle not yet solved -------------------------------------------
    if (puzzles.length) puzzle(Math.min(progress().chess || 0, puzzles.length - 1));
    else { panel.innerHTML = '<p class="say"></p><p class="moves"></p>'; game(); }
})();
