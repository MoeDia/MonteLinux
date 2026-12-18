// Shared by every page. One day is: today's lesson, five minutes of typing, one chess puzzle.
// The home page offers only "start"; each part ends with "finish", which leads to the next;
// after the puzzle the day is finished until tomorrow. Progress is kept on this PC.
"use strict";
const today = () => new Date(new Date().toDateString()).getTime();
const root = document.body.dataset.root;

const store = {
    read() { try { return JSON.parse(localStorage.getItem("learn") || "{}"); } catch { return {}; } },
    write(s) { try { localStorage.setItem("learn", JSON.stringify(s)); } catch { /* private mode */ } },
};
function progress() { const s = store.read(); s.done ||= {}; s.days ||= []; return s; }
const go = page => { location.href = root + page; };

function notice(title, text) {
    const n = document.createElement("div");
    n.className = "notice";
    n.innerHTML = "<b></b><span></span>";
    n.querySelector("b").textContent = title;
    n.querySelector("span").textContent = text;
    document.body.append(n);
    setTimeout(() => n.remove(), 6000);
}

// a page's one button: a click or Enter presses it; Firefox's own Enter action is claimed
function oneButton(button, act) {
    button.addEventListener("click", act);
    document.addEventListener("keydown", e => {
        if (e.key === "Enter" && !button.hidden && !e.ctrlKey && !e.altKey && !e.metaKey) { e.preventDefault(); act(); }
    });
}

// the home page: "day N / total", and start, or finished until tomorrow
const day = document.getElementById("day");
if (day) {
    const s = progress(), lessons = JSON.parse(day.dataset.lessons), total = lessons.length;
    const finished = s.days.includes(today());
    day.querySelector(".count").textContent = `day ${Math.min(s.days.length + (finished ? 0 : 1), total)} / ${total}`;
    const start = day.querySelector("button"), state = day.querySelector(".state");
    if (finished) { start.hidden = true; state.textContent = "finished. come back tomorrow."; }
    else oneButton(start, () => {
        const next = lessons.find(id => !s.done[id]);
        go(next ? `lessons/${next}.html` : "typing.html");
    });
}

// the end of a lesson: finish leads to typing
const finishLesson = document.querySelector(".finish[data-id]");
if (finishLesson) oneButton(finishLesson, () => {
    const s = progress();
    s.done[finishLesson.dataset.id] = today();
    store.write(s);
    go("typing.html");
});

// the end of the day, called by the chess page once its puzzle is solved
function finishDay() {
    const s = progress();
    if (!s.days.includes(today())) s.days.push(today());
    store.write(s);
    go("index.html");
}
