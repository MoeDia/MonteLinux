// Shared by every page. One day is: today's lesson, five minutes of typing, one chess puzzle.
// The home page offers only "start"; each part ends with "finish", which leads to the next;
// after the puzzle the day is finished until tomorrow. Progress is kept on this PC.
// The day in progress is s.part: "typing" once its lesson is finished, then "chess"; start
// always resumes it, and the typing and chess pages open only in their turn.
"use strict";
const today = () => new Date().toDateString();
const root = document.body.dataset.root;

const store = {
    read() { try { return JSON.parse(localStorage.getItem("learn") || "{}"); } catch { return {}; } },
    write(s) { try { localStorage.setItem("learn", JSON.stringify(s)); } catch { /* private mode */ } },
};
function progress() {
    const s = store.read();
    if (!s.done || typeof s.done !== "object") s.done = {};
    if (!Array.isArray(s.days)) s.days = [];
    return s;
}
const go = page => { location.href = root + page; };

// a page brought back by Back or Forward is drawn again from the saved progress
addEventListener("pageshow", e => { if (e.persisted) location.reload(); });

function notice(title, text) {
    const n = document.createElement("div");
    n.className = "notice";
    n.innerHTML = "<b></b><span></span>";
    n.querySelector("b").textContent = title;
    n.querySelector("span").textContent = text;
    document.body.append(n);
    setTimeout(() => n.remove(), 6000);
}

// an answer, once opened or closed, gives the focus back, so the next Enter reaches the button
document.addEventListener("click", e => e.target.closest?.("summary")?.blur());

// a page's one button: a click or Enter presses it; Firefox's own Enter action is claimed.
// Enter on an answer or a link opens that instead, and a held Enter presses nothing.
function oneButton(button, act) {
    button.addEventListener("click", act);
    document.addEventListener("keydown", e => {
        if (e.key !== "Enter" || button.hidden || e.repeat || e.ctrlKey || e.altKey || e.metaKey) return;
        if (e.target.closest?.("summary, a")) return;
        e.preventDefault();
        act();
    });
}

// a part's page opened out of turn goes home
function inTurn(part) {
    if (progress().part === part) return true;
    go("index.html");
    return false;
}

// the home page: "day N / total", and start, or finished until tomorrow
const day = document.getElementById("day");
if (day) {
    const s = progress(), lessons = JSON.parse(day.dataset.lessons), total = lessons.length;
    const shown = today(), finished = s.days.includes(shown);
    day.querySelector(".count").textContent = `day ${Math.min(s.days.length + (finished ? 0 : 1), total)} / ${total}`;
    const start = day.querySelector("button"), state = day.querySelector(".state");
    if (finished) { start.hidden = true; state.textContent = "finished. come back tomorrow."; }
    else oneButton(start, () => {
        const s = progress(), next = lessons.find(id => !s.done[id]);
        if (!s.part && next) return go(`lessons/${next}.html`);
        s.part ||= "typing";   // after the last lesson a day is typing and chess
        store.write(s);
        go(`${s.part}.html`);
    });
    // left open overnight, the page wakes up to the new day
    addEventListener("focus", () => { if (today() !== shown) location.reload(); });
}

// the end of a lesson: finish leads to typing. Only the day's next lesson counts; reading
// any other one, finish just goes home.
const finishLesson = document.querySelector(".finish[data-id]");
if (finishLesson) oneButton(finishLesson, () => {
    const s = progress(), { id, after } = finishLesson.dataset;
    if (s.part || s.done[id] || (after && !s.done[after]) || s.days.includes(today())) return go("index.html");
    s.done[id] = today();
    s.part = "typing";
    delete s.begun;
    store.write(s);
    go("typing.html");
});

// the end of the day, called by the chess page once its puzzle is solved
function finishDay() {
    const s = progress();
    if (s.part === "chess") {
        if (!s.days.includes(today())) s.days.push(today());
        delete s.part;
        store.write(s);
    }
    go("index.html");
}
