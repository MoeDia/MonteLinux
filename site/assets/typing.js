// Typing, part of each day: five minutes at the stage you reached, line by line; after a stage's
// last line the next one starts. Five minutes after the first key (kept across a reload) the
// finish button appears and leads to chess.
"use strict";
(function () {
    const SESSION = 300;   // seconds
    const stages = window.STAGES || [], box = document.getElementById("trainer");
    if (!inTurn("typing")) return;
    if (!stages.length) { box.textContent = "No typing stages are installed."; return; }
    const saved = progress().begun;
    let stage, line, typed, keys, errors, started, warned = false;
    let begun = saved && new Date(saved).toDateString() === today() ? saved : 0;   // the session's first key

    box.innerHTML = '<h1></h1><p class="label"></p><p class="goal"></p>' +
        '<figure class="code"><figcaption>type</figcaption><pre class="prompt"></pre></figure>' +
        '<p class="stats"><span id="bar"></span> <b id="lines"></b>   <b id="wpm">0</b> wpm   <b id="acc">100</b> %   <b id="time">0:00</b> of 5:00</p>' +
        '<button class="finish" hidden><kbd>enter</kbd>finish</button>';
    const prompt = box.querySelector(".prompt"), finish = box.querySelector(".finish");
    oneButton(finish, () => {
        const s = progress(); s.part = "chess"; delete s.begun; store.write(s);
        go("chess.html");
    });

    function open(i) {
        stage = i; line = 0; keys = 0; errors = 0; started = 0;
        const s = progress(); s.typing = i; store.write(s);
        box.querySelector("h1").textContent = stages[i].title.toLowerCase();
        box.querySelector(".label").textContent = `typing · stage ${i + 1} of ${stages.length}`;
        box.querySelector(".goal").textContent = stages[i].goal;
        next(0);
    }
    function next(l) { line = l; typed = ""; draw(); }

    function draw() {
        const text = stages[stage].lines[line];
        let good = 0;
        while (good < typed.length && typed[good] === text[good]) good++;
        const span = (cls, t) => { const s = document.createElement("span"); s.className = cls; s.textContent = t; return s; };
        // the caret: a thin green line, like the terminal's
        prompt.replaceChildren(span("typed", text.slice(0, good)), span("typo", text.slice(good, typed.length)),
            span("caret", ""), span("rest", text.slice(typed.length)));
        const n = stages[stage].lines.length, w = 20, fill = Math.round(w * line / n);
        document.getElementById("bar").replaceChildren("[", span("fill", "#".repeat(fill)), "-".repeat(w - fill), "]");
        document.getElementById("lines").textContent = `${line}/${n}`;
        const minutes = started ? (Date.now() - started) / 60000 : 0;
        document.getElementById("wpm").textContent = minutes ? Math.round((keys - errors) / 5 / minutes) : 0;
        document.getElementById("acc").textContent = keys ? Math.round(100 * (keys - errors) / keys) : 100;
        const sec = begun ? Math.floor((Date.now() - begun) / 1000) : 0;
        document.getElementById("time").textContent = Math.floor(sec / 60) + ":" + String(sec % 60).padStart(2, "0");
        if (begun && (Date.now() - begun) / 1000 >= SESSION) finish.hidden = false;
    }

    document.addEventListener("keydown", e => {
        if (e.ctrlKey || e.metaKey || e.altKey) return;
        const text = stages[stage].lines[line];
        if (e.key === "Backspace") { typed = typed.slice(0, -1); e.preventDefault(); draw(); return; }
        if (e.key.length !== 1) return;
        e.preventDefault();
        if (/[\u0600-\u06ff]/.test(e.key)) {   // the Arabic layout is on
            if (!warned) notice("keyboard", "switch to EN: Alt+Shift");
            warned = true;
            return;
        }
        if (!started) started = Date.now();
        if (!begun) { begun = started; const s = progress(); s.begun = begun; store.write(s); }
        keys++;
        if (e.key !== text[typed.length]) errors++;
        typed += e.key;
        if (typed !== text) { draw(); return; }
        if (line + 1 < stages[stage].lines.length) next(line + 1);
        else { notice("stage done", stages[stage].title); open((stage + 1) % stages.length); }
    });
    setInterval(() => { if (begun) draw(); }, 1000);

    const fromHash = stages.findIndex(s => "#" + s.id === location.hash);
    open(fromHash >= 0 ? fromHash : Math.min(progress().typing || 0, stages.length - 1));
})();
