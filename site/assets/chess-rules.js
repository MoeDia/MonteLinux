// Chess rules: positions from FEN, legal moves, making moves, SAN. Used by chess.js and by
// tools/test-chess.js (perft against published counts).
"use strict";
(function (scope) {
    const FILES = "abcdefgh", N = 8;
    const sq = (f, r) => r * N + f, fileOf = s => s % N, rankOf = s => Math.floor(s / N);
    const name = s => FILES[fileOf(s)] + (rankOf(s) + 1), parse = t => sq(FILES.indexOf(t[0]), +t[1] - 1);
    const colour = p => p === "." ? null : (p === p.toUpperCase() ? "w" : "b");

    // ---- position ---------------------------------------------------------------------
    function fromFen(fen) {
        const [rows, turn, castle, ep] = fen.split(" ");
        const b = Array(64).fill(".");
        rows.split("/").forEach((row, i) => {
            let f = 0;
            for (const c of row) { if (/\d/.test(c)) f += +c; else b[sq(f++, 7 - i)] = c; }
        });
        return { b, turn, castle: castle === "-" ? "" : castle, ep: ep === "-" ? -1 : parse(ep) };
    }
    const copy = p => ({ b: p.b.slice(), turn: p.turn, castle: p.castle, ep: p.ep });

    function attacked(p, s, by) {
        const b = p.b, f = fileOf(s), r = rankOf(s);
        const at = (df, dr) => { const ff = f + df, rr = r + dr; return ff >= 0 && ff < N && rr >= 0 && rr < N ? b[sq(ff, rr)] : null; };
        const is = (c, t) => c && colour(c) === by && c.toLowerCase() === t;
        const pr = by === "w" ? -1 : 1;
        if (is(at(-1, pr), "p") || is(at(1, pr), "p")) return true;
        for (const [df, dr] of [[1, 2], [2, 1], [-1, 2], [-2, 1], [1, -2], [2, -1], [-1, -2], [-2, -1]]) if (is(at(df, dr), "n")) return true;
        for (const [df, dr] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) {
            if (is(at(df, dr), "k")) return true;
            for (let k = 1; ; k++) {
                const c = at(df * k, dr * k);
                if (c === null) break;
                if (c === ".") continue;
                const t = c.toLowerCase(), straight = df === 0 || dr === 0;
                if (colour(c) === by && (t === "q" || (straight ? t === "r" : t === "b"))) return true;
                break;
            }
        }
        return false;
    }
    const inCheck = (p, side) => attacked(p, p.b.indexOf(side === "w" ? "K" : "k"), side === "w" ? "b" : "w");

    function pseudo(p) {
        const out = [], b = p.b, me = p.turn, them = me === "w" ? "b" : "w";
        const push = (from, to, promo) => {
            if (promo) for (const q of "qrbn") out.push({ from, to, promo: q }); else out.push({ from, to });
        };
        for (let s = 0; s < 64; s++) {
            const c = b[s];
            if (colour(c) !== me) continue;
            const t = c.toLowerCase(), f = fileOf(s), r = rankOf(s);
            const add = (df, dr, slide) => {
                for (let k = 1; ; k++) {
                    const ff = f + df * k, rr = r + dr * k;
                    if (ff < 0 || ff >= N || rr < 0 || rr >= N) break;
                    const to = sq(ff, rr), occ = b[to];
                    if (colour(occ) === me) break;
                    out.push({ from: s, to });
                    if (occ !== "." || !slide) break;
                }
            };
            if (t === "p") {
                const dir = me === "w" ? 1 : -1, start = me === "w" ? 1 : 6, last = me === "w" ? 7 : 0;
                const one = sq(f, r + dir);
                if (b[one] === ".") {
                    push(s, one, r + dir === last);
                    if (r === start && b[sq(f, r + 2 * dir)] === ".") push(s, sq(f, r + 2 * dir));
                }
                for (const df of [-1, 1]) {
                    const ff = f + df;
                    if (ff < 0 || ff >= N) continue;
                    const to = sq(ff, r + dir);
                    if (colour(b[to]) === them || to === p.ep) push(s, to, r + dir === last);
                }
            } else if (t === "n") for (const [df, dr] of [[1, 2], [2, 1], [-1, 2], [-2, 1], [1, -2], [2, -1], [-1, -2], [-2, -1]]) add(df, dr, false);
            else if (t === "k") {
                for (const [df, dr] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) add(df, dr, false);
                const home = me === "w" ? 0 : 7, K = me === "w" ? "K" : "k", Q = me === "w" ? "Q" : "q";
                if (s === sq(4, home) && !inCheck(p, me)) {
                    if (p.castle.includes(K) && b[sq(5, home)] === "." && b[sq(6, home)] === "." &&
                        !attacked(p, sq(5, home), them) && !attacked(p, sq(6, home), them)) out.push({ from: s, to: sq(6, home) });
                    if (p.castle.includes(Q) && b[sq(3, home)] === "." && b[sq(2, home)] === "." && b[sq(1, home)] === "." &&
                        !attacked(p, sq(3, home), them) && !attacked(p, sq(2, home), them)) out.push({ from: s, to: sq(2, home) });
                }
            } else {
                const dirs = t === "r" ? [[1, 0], [-1, 0], [0, 1], [0, -1]] : t === "b" ? [[1, 1], [1, -1], [-1, 1], [-1, -1]]
                    : [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
                for (const [df, dr] of dirs) add(df, dr, true);
            }
        }
        return out;
    }

    function play(p, m) {
        const q = copy(p), b = q.b, c = b[m.from], t = c.toLowerCase(), me = p.turn;
        if (t === "p" && m.to === p.ep) b[sq(fileOf(m.to), rankOf(m.from))] = ".";
        if (t === "k" && Math.abs(fileOf(m.to) - fileOf(m.from)) === 2) {
            const home = rankOf(m.from), kingside = fileOf(m.to) === 6;
            b[sq(kingside ? 5 : 3, home)] = b[sq(kingside ? 7 : 0, home)];
            b[sq(kingside ? 7 : 0, home)] = ".";
        }
        b[m.to] = m.promo ? (me === "w" ? m.promo.toUpperCase() : m.promo) : c;
        b[m.from] = ".";
        q.ep = t === "p" && Math.abs(rankOf(m.to) - rankOf(m.from)) === 2 ? (m.from + m.to) / 2 : -1;
        const lose = { 0: "Q", 7: "K", 56: "q", 63: "k" };
        if (t === "k") q.castle = q.castle.replace(me === "w" ? /[KQ]/g : /[kq]/g, "");
        for (const s of [m.from, m.to]) if (lose[s]) q.castle = q.castle.replace(lose[s], "");
        q.turn = me === "w" ? "b" : "w";
        return q;
    }
    const legal = p => pseudo(p).filter(m => !inCheck(play(p, m), p.turn));
    const uci = m => name(m.from) + name(m.to) + (m.promo || "");

    function san(p, m) {
        const c = p.b[m.from], t = c.toLowerCase(), capture = p.b[m.to] !== "." || (t === "p" && m.to === p.ep);
        let s;
        if (t === "k" && Math.abs(fileOf(m.to) - fileOf(m.from)) === 2) s = fileOf(m.to) === 6 ? "O-O" : "O-O-O";
        else if (t === "p") s = (capture ? FILES[fileOf(m.from)] + "x" : "") + name(m.to) + (m.promo ? "=" + m.promo.toUpperCase() : "");
        else {
            const twins = legal(p).filter(o => o.to === m.to && o.from !== m.from && p.b[o.from] === c);
            let dis = "";
            if (twins.length) dis = twins.some(o => fileOf(o.from) === fileOf(m.from)) ? (twins.some(o => rankOf(o.from) === rankOf(m.from)) ? name(m.from) : String(rankOf(m.from) + 1)) : FILES[fileOf(m.from)];
            s = c.toUpperCase() + dis + (capture ? "x" : "") + name(m.to);
        }
        const after = play(p, m);
        if (inCheck(after, after.turn)) s += legal(after).length ? "+" : "#";
        return s;
    }

    scope.ChessRules = { fromFen, legal, play, san, uci, parse, name, inCheck, colour, sq, fileOf, rankOf };
})(typeof window !== "undefined" ? window : globalThis);
