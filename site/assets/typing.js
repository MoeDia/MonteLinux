// Typing: pick a stage, type each line; speed, accuracy and time update as you go.
"use strict";
(function () {
    const stages = window.STAGES || [], list = document.getElementById("stages"), box = document.getElementById("trainer");
    if (!stages.length) { box.textContent = "No typing stages are installed."; return; }
    let stage, line, typed, keys, errors, started;

    const ol = document.createElement("ol");
    stages.forEach((s, i) => {
        const li = document.createElement("li"), a = document.createElement("a");
        a.href = "#" + s.id;
        a.textContent = s.title;
        a.addEventListener("click", e => { e.preventDefault(); open(i); });
        li.append(a);
        ol.append(li);
    });
    list.innerHTML = "<h3>Stages</h3>";
    list.append(ol);

    box.innerHTML = '<p class="label"></p><h1></h1><p class="goal"></p><div class="prompt"></div>' +
        '<div class="stats"><div><b id="wpm">0</b><span class="label">speed · wpm</span></div>' +
        '<div><b id="acc">100</b><span class="label">accuracy · %</span></div>' +
        '<div><b id="time">0:00</b><span class="label">time</span></div></div>';
    const prompt = box.querySelector(".prompt");

    function open(i) {
        stage = i; line = 0; keys = 0; errors = 0; started = 0;
        ol.querySelectorAll("a").forEach((a, k) => a.classList.toggle("here", k === i));
        box.querySelector(".label").textContent = `Stage ${i + 1} of ${stages.length}`;
        box.querySelector("h1").textContent = stages[i].title;
        box.querySelector(".goal").textContent = stages[i].goal;
        next(0);
    }
    function next(l) { line = l; typed = ""; draw(); }

    function draw() {
        const text = stages[stage].lines[line];
        let good = 0;
        while (good < typed.length && typed[good] === text[good]) good++;
        const span = (cls, t) => { const s = document.createElement("span"); s.className = cls; s.textContent = t; return s; };
        prompt.replaceChildren(span("typed", text.slice(0, good)), span("typo", text.slice(good, typed.length)),
            span("caret", ""), span("rest", text.slice(typed.length)));
        const minutes = started ? (Date.now() - started) / 60000 : 0;
        document.getElementById("wpm").textContent = minutes ? Math.round((keys - errors) / 5 / minutes) : 0;
        document.getElementById("acc").textContent = keys ? Math.round(100 * (keys - errors) / keys) : 100;
        const sec = started ? Math.floor((Date.now() - started) / 1000) : 0;
        document.getElementById("time").textContent = Math.floor(sec / 60) + ":" + String(sec % 60).padStart(2, "0");
    }

    document.addEventListener("keydown", e => {
        if (stage === undefined || e.ctrlKey || e.metaKey || e.altKey) return;
        const text = stages[stage].lines[line];
        if (e.key === "Backspace") { typed = typed.slice(0, -1); e.preventDefault(); draw(); return; }
        if (e.key.length !== 1) return;
        e.preventDefault();
        if (!started) started = Date.now();
        keys++;
        if (e.key !== text[typed.length]) errors++;
        typed += e.key;
        if (typed === text) next((line + 1) % stages[stage].lines.length); else draw();
    });
    setInterval(() => { if (started) draw(); }, 1000);

    const fromHash = stages.findIndex(s => "#" + s.id === location.hash);
    open(fromHash >= 0 ? fromHash : 0);
})();
