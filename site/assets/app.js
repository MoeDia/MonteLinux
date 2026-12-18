// Shared by every page: the days line, progress kept on this PC, today, review, the keys.
"use strict";
const DAY = 86400000;
const STEPS = [1, 3, 7, 14];                       // days until a missed lesson returns
const today = () => new Date(new Date().toDateString()).getTime();
const root = document.body.dataset.root;

const store = {
    read() { try { return JSON.parse(localStorage.getItem("learn") || "{}"); } catch { return {}; } },
    write(s) { try { localStorage.setItem("learn", JSON.stringify(s)); } catch { /* private mode */ } },
};
function progress() { const s = store.read(); s.done ||= {}; s.due ||= {}; s.days ||= []; return s; }

// the status line: days with a finished lesson, out of the course's days (one new lesson a day)
(function header() {
    const s = progress(), days = document.querySelector(".bar .days"), done = document.createElement("b");
    done.textContent = s.days.length;
    days.textContent = ` / ${days.dataset.total} days`;
    days.prepend(done);
    document.querySelectorAll("a[data-id]").forEach(a => { if (s.done[a.dataset.id]) a.classList.add("done"); });
})();

function notice(title, text) {
    const n = document.createElement("div");
    n.className = "notice";
    n.innerHTML = "<b></b><span></span>";
    n.querySelector("b").textContent = title;
    n.querySelector("span").textContent = text;
    document.body.append(n);
    setTimeout(() => n.remove(), 6000);
}

// review: "had it" clears the lesson; "missed it" brings it back after 1, 3, 7, 14 days.
// Either way, today comes back with what is next.
const review = document.querySelector(".review");
function answer(had) {
    const id = review.dataset.id, s = progress(), step = s.due[id] ? s.due[id].step : -1;
    s.done[id] = today();
    if (!s.days.includes(today())) s.days.push(today());
    if (had && step < 0) delete s.due[id];
    else {
        const next = had ? step + 1 : 0;
        if (next >= STEPS.length) delete s.due[id];
        else s.due[id] = { step: next, at: today() + STEPS[next] * DAY };
    }
    store.write(s);
    const back = s.due[id];
    notice(had ? "had it" : "missed it", back ? `back in ${STEPS[back.step]} day${STEPS[back.step] > 1 ? "s" : ""}` : "done");
    review.querySelectorAll("button").forEach(b => b.classList.toggle("here", (b.dataset.had === "1") === had));
    setTimeout(() => { location.href = root + "index.html"; }, 900);
}
if (review) review.addEventListener("click", e => { const b = e.target.closest("button"); if (b) answer(b.dataset.had === "1"); });

// today: lessons due for review, then the next new lesson; the first is the one Enter opens
const todayBox = document.getElementById("today");
if (todayBox && window.LESSONS) {
    const s = progress(), byId = Object.fromEntries(LESSONS.map(l => [l.id, l]));
    const due = Object.entries(s.due).filter(([, d]) => d.at <= today()).map(([id]) => byId[id]).filter(Boolean);
    const fresh = LESSONS.find(l => !s.done[l.id]);
    const list = document.createElement("ol");
    list.className = "list";
    const add = (l, why) => {
        const li = document.createElement("li"), a = document.createElement("a"), w = document.createElement("span");
        a.href = "lessons/" + l.id + ".html";
        a.textContent = l.title;
        w.className = "why";
        w.textContent = "  " + why;
        li.append(a, w);
        list.append(li);
    };
    due.forEach(l => add(l, "review"));
    if (fresh) add(fresh, fresh.minutes + " min");
    if (list.firstChild) { list.firstChild.classList.add("here"); todayBox.append(list); }
    else todayBox.innerHTML = "<p>done for today.</p>";
}

// keys: one or two per page, shown on the bottom line
document.addEventListener("keydown", e => {
    if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest("input, textarea")) return;
    // each key the page uses is claimed, so Firefox's own action (Esc stops loading) cannot cancel it
    const act = fn => { e.preventDefault(); fn(); };
    const go = page => act(() => { location.href = root + page; });
    const typing = document.getElementById("trainer");
    if (e.key === "Escape" || (e.key === "q" && !typing)) { if (!todayBox) go("index.html"); return; }
    if (review && (e.key === "1" || e.key === "2")) act(() => answer(e.key === "1"));
    if (!todayBox) return;
    const first = todayBox.querySelector("a");
    if (e.key === "Enter" && first) act(() => first.click());
    if (e.key === "t") go("typing.html");
    if (e.key === "c") go("chess.html");
    if (e.key === "l") go("lessons.html");
});
