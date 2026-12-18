// Shared by every page: the header, progress kept on this PC, today's plan, review, outline.
"use strict";
const DAY = 86400000;
const STEPS = [1, 3, 7, 14];                       // days until a missed lesson returns
const today = () => new Date(new Date().toDateString()).getTime();

const store = {
    read() { try { return JSON.parse(localStorage.getItem("learn") || "{}"); } catch { return {}; } },
    write(s) { try { localStorage.setItem("learn", JSON.stringify(s)); } catch { /* private mode */ } },
};
function progress() { const s = store.read(); s.done ||= {}; s.due ||= {}; s.days ||= []; return s; }

// header: the date, and this week like the bar's workspaces (today bracketed, days with work muted)
(function header() {
    const now = new Date(), s = progress();
    document.querySelector(".bar .date").textContent =
        now.toLocaleDateString("en-GB", { weekday: "short" }) + " " +
        String(now.getDate()).padStart(2, "0") + "/" + String(now.getMonth() + 1).padStart(2, "0");
    const monday = today() - ((now.getDay() + 6) % 7) * DAY, week = document.querySelector(".week");
    for (let d = 0; d < 7; d++) {
        const t = monday + d * DAY, i = document.createElement("i");
        i.textContent = "MTWTFSS"[d];
        if (t === today()) i.className = "today";
        else if (s.days.includes(t)) i.className = "done";
        week.append(i);
    }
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

// review: "Had it" clears the lesson; "Missed it" brings it back after 1, 3, 7, 14 days
const review = document.querySelector(".review");
if (review) {
    const id = review.dataset.id;
    const answer = had => {
        const s = progress(), step = s.due[id] ? s.due[id].step : -1;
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
        notice(had ? "Had it" : "Missed it", back ? `back in ${STEPS[back.step]} day${STEPS[back.step] > 1 ? "s" : ""}` : "done");
        review.querySelectorAll("button").forEach(b => b.classList.toggle("here", (b.dataset.had === "1") === had));
    };
    review.addEventListener("click", e => { const b = e.target.closest("button"); if (b) answer(b.dataset.had === "1"); });
    document.addEventListener("keydown", e => {
        if (e.target.closest("input, textarea") || e.ctrlKey || e.metaKey || e.altKey) return;
        if (e.key === "1") answer(true);
        if (e.key === "2") answer(false);
    });
}

// outline: the section being read is lit
const outline = document.querySelectorAll(".outline a");
if (outline.length) {
    const lit = () => {
        let current = outline[0];
        outline.forEach(a => { const h = document.getElementById(a.hash.slice(1)); if (h && h.getBoundingClientRect().top < 120) current = a; });
        outline.forEach(a => a.classList.toggle("here", a === current));
    };
    addEventListener("scroll", lit, { passive: true });
    lit();
}

// today: lessons due for review, then the next new lesson of the course
const todayBox = document.getElementById("today");
if (todayBox && window.LESSONS) {
    const s = progress(), byId = Object.fromEntries(LESSONS.map(l => [l.id, l]));
    const due = Object.entries(s.due).filter(([, d]) => d.at <= today()).map(([id]) => byId[id]).filter(Boolean);
    const fresh = LESSONS.find(l => !s.done[l.id]);
    const list = document.createElement("ol");
    list.className = "list";
    const add = (l, why) => {
        const li = document.createElement("li"), a = document.createElement("a");
        a.href = "lessons/" + l.id + ".html";
        a.textContent = l.title + " · " + why;
        li.append(a);
        list.append(li);
    };
    due.forEach(l => add(l, "review"));
    if (fresh) add(fresh, fresh.minutes + " min");
    if (!list.children.length) todayBox.innerHTML = "<p>Everything is done. Come back tomorrow.</p>";
    else todayBox.append(list);
}
