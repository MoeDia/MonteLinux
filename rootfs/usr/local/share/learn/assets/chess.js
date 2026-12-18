// Chess, the last part of each day: one puzzle, on a board drawn in ASCII like a terminal's:
// each piece four lines of five characters, your side in green, a dot on every empty square.
"use strict";
(function () {
    if (!inTurn("chess")) return;
    const { fromFen, legal, play, san, uci, parse, colour, sq, fileOf, rankOf } = window.ChessRules;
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

    // ---- the day's puzzle: the next one not yet solved; after three wrong moves the right one is named
    const puzzles = window.PUZZLES || [];
    panel.innerHTML = '<h1></h1><p class="say"></p><p class="moves"></p><button class="finish" hidden><kbd>enter</kbd>finish</button>';
    const finish = panel.querySelector(".finish");
    let current = 0;
    oneButton(finish, () => {   // the next day brings the next puzzle (once: not from a second tab)
        const s = progress();
        if (s.part === "chess") { s.chess = (current + 1) % puzzles.length; store.write(s); }
        finishDay();
    });
    function puzzle(i) {
        const pz = puzzles[i];
        current = i;
        pos = fromFen(pz.fen); history = []; last = []; picked = -1;
        const solution = pz.moves.map(t => ({ from: parse(t.slice(0, 2)), to: parse(t.slice(2, 4)), promo: t[4] }));
        let step = 0, before, misses = 0;
        const reply = () => { const m = solution[step++]; move(legal(pos).find(o => uci(o) === uci(m)), false); };
        mode = {
            promo: o => (solution[step] && uci(solution[step]).slice(0, 4) === uci(o).slice(0, 4)) ? solution[step].promo : "q",
            after(m) {
                if (uci(m) !== uci(solution[step])) {
                    history.pop(); pos = before; last = []; draw();
                    misses++;
                    const right = legal(pos).find(o => uci(o) === uci(solution[step]));
                    say(misses >= 3 && right ? `Not this move. Play ${san(pos, right)}.` : "Not this move. Try again.");
                    return;
                }
                step++;
                if (step >= solution.length) {
                    say("Solved.");
                    mode.waiting = true;
                    finish.hidden = false;
                    return;
                }
                say("Good.");
                mode.waiting = true;
                setTimeout(() => { reply(); before = pos; mode.waiting = false; }, 400);
            },
        };
        flip = fromFen(pz.fen).turn === "w";   // the solver plays the side that moves after the first move
        panel.querySelector("h1").textContent = `puzzle ${i + 1}`;
        reply();
        before = pos;
        say((pos.turn === "w" ? "White" : "Black") + " to move: find the best line.");
    }
    if (puzzles.length) puzzle(Math.min(progress().chess || 0, puzzles.length - 1));
})();
