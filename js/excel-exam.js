/* Practice exams (Excel Expert, Section 10): the timer, the task list, "Mark for review" and the result page. Only the pages of excel-expert/, access-expert/ and word-expert/ load it.
   js/py-course.js calls ExcelExam.init for a lesson with "exam" (see make_excel_expert_section10.py), and tells it which step is on the screen.

   A lesson has: a start step ("exam_part": "start"), the tasks (code steps with "exam": {"project", "task", "area", "study"}) and a result step ("exam_part": "result").
   Three phases, saved with the course progress under "exam|<lesson id>" (so Save progress and Load progress keep them):
     new   only the start step. Continue is hidden, and Start the exam opens task 1.
     on    the exam. No checks, hints, help or cheat sheet are shown, and Submit only says that the answer is saved. Every task can be opened from the list.
     done  Finish the exam marks every sheet as it is at that moment. After that the tasks are ordinary practice tasks: Submit says what is wrong.
   The timer counts only while the page is open. At 0 it says so, but nothing is locked. */
(function () {
  "use strict";
  var DOC = document;

  function init(lesson, kit) {
    var el = kit.el, cfg = JSON.parse(lesson.getAttribute("data-exam")), id = lesson.getAttribute("data-pc-lesson"), key = "exam|" + id;
    var limit = cfg.minutes * 60000, startBox = lesson.querySelector("[data-exam-start]"), resultBox = lesson.querySelector("[data-exam-result]"), last = kit.steps.length - 1;
    var tasks = kit.steps.map(function (s, i) { return { step: s, at: i }; }).filter(function (t) { return t.step.hasAttribute("data-exam-area"); });
    tasks.forEach(function (t, k) {
      t.n = k + 1;
      t.project = Number(t.step.getAttribute("data-exam-project"));
      t.name = t.step.getAttribute("data-exam-name");
      t.label = "Project " + t.project + ", task " + t.step.getAttribute("data-exam-task");
      t.short = t.project + "." + t.step.getAttribute("data-exam-task");
      t.title = t.step.querySelector(".pc-step-title").textContent.replace(/^[^:]*:\s*/, "");
      t.area = t.step.getAttribute("data-exam-area");
      t.box = t.step.querySelector("[data-pc-task]");
    });
    var st = null, current = 0, lastTick = Date.now(), lastSave = Date.now(), warned = "";

    /* ---------- Saved state ---------- */
    try { st = JSON.parse(kit.progress.code[key] || ""); } catch (e) { st = null; }
    if (!st || typeof st !== "object" || !/^(on|done)$/.test(st.phase)) { st = { phase: "new", timer: true }; }
    st.used = Number(st.used) || 0; st.at = Math.min(Math.max(Number(st.at) || 0, 0), last);
    st.saved = st.saved || {}; st.flag = st.flag || {}; st.marks = st.marks || {};
    function keep() { kit.progress.code[key] = JSON.stringify(st); kit.saveProgress(); }

    function phase(p) {
      st.phase = p;
      lesson.classList.toggle("exam-new", p === "new");
      lesson.classList.toggle("is-exam", p === "on");
      DOC.documentElement.classList.toggle("exam-on", p === "on");   // css: no Cheat sheet button in the exam
      lesson.classList.toggle("exam-done", p === "done");
    }

    /* ---------- The bar above a task: time, Mark for review and the task list ---------- */
    var bar = el("section", "ex-bar"), time = el("p", "ex-time"), timeWord = el("span", null, "Time left: "), clock = el("strong"), said = el("p", "ex-said");
    var tools = el("div", "ex-tools"), flagBtn = btn("Mark for review", function () { var t = taskAt(current); if (!t) { return; } if (st.flag[t.n]) { delete st.flag[t.n]; } else { st.flag[t.n] = 1; } keep(); draw(); }, true);
    var timerBtn = btn("Turn timer off", function () { st.timer = !st.timer; lastTick = Date.now(); keep(); draw(); }, true);
    var list = el("details", "ex-list"), sum = el("summary", null, "All tasks"), listIn = el("div", "ex-list-in");
    bar.setAttribute("aria-label", "Exam tools");
    said.setAttribute("role", "status");
    time.appendChild(timeWord); time.appendChild(clock);
    list.appendChild(sum); list.appendChild(listIn);
    [time, flagBtn, timerBtn].forEach(function (x) { tools.appendChild(x); });
    [tools, said, list].forEach(function (x) { bar.appendChild(x); });
    kit.stepsBox.parentNode.insertBefore(bar, kit.stepsBox);

    function btn(text, fn, second) {
      var b = el("button", "quiz-button" + (second ? " pdf-secondary" : ""), text);
      b.type = "button";
      b.addEventListener("click", fn);
      return b;
    }
    function taskAt(i) { return tasks.filter(function (t) { return t.at === i; })[0] || null; }
    function group(into, item) {   // the tasks under the names of their projects
      var ul = null, p = 0;
      tasks.forEach(function (t) {
        if (t.project !== p) { p = t.project; into.appendChild(el("p", "ex-project", "Project " + p + ": " + t.name)); ul = el("ul", "ex-tasks"); into.appendChild(ul); }
        var li = el("li"); item(t, li); ul.appendChild(li);
      });
    }
    function mmss(ms) { var s = Math.max(0, Math.ceil(ms / 1000)), m = Math.floor(s / 60); s = s % 60; return m + ":" + (s < 10 ? "0" : "") + s; }
    function paintTime() {
      time.hidden = !st.timer;
      var left = limit - st.used;
      timeWord.textContent = left > 0 ? "Time left: " : "";
      clock.textContent = left > 0 ? mmss(left) : "Time is up";
      time.classList.toggle("is-low", left <= 5 * 60000);
      var w = !st.timer ? "" : left <= 0 ? "Time is up. In the real exam you stop here. On this page you can go on, or see your result." : left <= 5 * 60000 ? "5 minutes left." : left <= 10 * 60000 ? "10 minutes left." : "";
      if (w !== warned) { warned = w; said.textContent = w; }   // said once, not every second
    }
    function draw() {
      var t = taskAt(current);
      bar.hidden = st.phase !== "on" || !t;
      if (t) { flagBtn.textContent = st.flag[t.n] ? "⚑ Marked for review" : "⚐ Mark for review"; flagBtn.setAttribute("aria-pressed", st.flag[t.n] ? "true" : "false"); }
      timerBtn.textContent = st.timer ? "Turn timer off" : "Turn timer on";
      paintTime();
      listIn.textContent = "";
      group(listIn, function (x, li) {
        var b = btn(x.short, function () { list.open = false; kit.show(x.at, true); }, true), words = x.label + (st.saved[x.n] ? ", submitted" : "") + (st.flag[x.n] ? ", marked for review" : "");
        b.className += " ex-jump" + (st.saved[x.n] ? " is-saved" : "") + (x.at === current ? " is-here" : "");
        if (st.saved[x.n]) { b.textContent += " ✓"; }
        if (st.flag[x.n]) { b.textContent += " ⚑"; }
        b.setAttribute("aria-label", words);
        if (x.at === current) { b.setAttribute("aria-current", "step"); }
        li.appendChild(b);
      });
      var go = btn("Go to the summary", function () { list.open = false; kit.show(last, true); }, true);
      go.className += " ex-go";
      listIn.appendChild(go);
      if (current === last && st.phase === "on") { summary(); }
    }

    setInterval(function () {
      var now = Date.now(), gone = Math.min(now - lastTick, 70000);   // a computer that was asleep does not use up the time
      lastTick = now;
      if (st.phase !== "on" || !st.timer) { return; }
      st.used += gone;
      paintTime();
      if (now - lastSave > 10000) { lastSave = now; keep(); }
    }, 1000);
    window.addEventListener("pagehide", function () { if (st.phase === "on") { keep(); } });

    /* ---------- Start ---------- */
    function drawStart() {
      startBox.textContent = "";
      if (st.phase === "new") {
        var lab = el("label", "ex-check"), tick = el("input");
        tick.type = "checkbox"; tick.checked = true;
        lab.appendChild(tick); lab.appendChild(DOC.createTextNode(" Use the timer (" + cfg.minutes + " minutes)"));
        startBox.appendChild(lab);
        var go = btn("Start the exam", function () { st.timer = tick.checked; st.used = 0; lastTick = Date.now(); phase("on"); keep(); drawStart(); kit.show(tasks[0].at, true); });
        go.className += " pc-gold";
        startBox.appendChild(go);
      } else {
        startBox.appendChild(el("p", null, st.phase === "on" ? "You have started this exam." : "You have finished this exam: " + score() + " of " + tasks.length + "."));
        startBox.appendChild(st.phase === "on" ? btn("Go on with the exam", function () { kit.show(st.at > 0 ? st.at : tasks[0].at, true); }) : btn("See your result", function () { kit.show(last, true); }));
      }
    }

    /* ---------- Summary, marks and result ---------- */
    function score() { return tasks.filter(function (t) { return st.marks[t.n]; }).length; }
    function minutes(ms) { var m = Math.max(1, Math.round(ms / 60000)); return m + (m === 1 ? " minute" : " minutes"); }
    function markAll() {
      st.marks = {};
      tasks.forEach(function (t) {
        var m = null;
        try { m = t.box.xlMark(); } catch (e) { m = null; }
        st.marks[t.n] = m && m.length && m.every(function (x) { return x.ok; }) ? 1 : 0;
      });
    }
    function summary() {
      resultBox.textContent = "";
      var open = tasks.filter(function (t) { return !st.saved[t.n]; }).length, flags = Object.keys(st.flag).length;
      resultBox.appendChild(el("p", null, "You submitted " + (tasks.length - open) + " of " + tasks.length + " tasks. " + (flags ? flags + (flags === 1 ? " task is" : " tasks are") + " marked for review." : "No task is marked for review.")));
      group(resultBox, function (t, li) {
        li.className = "ex-row";
        li.appendChild(link(t));
        li.appendChild(el("span", "ex-note", (st.saved[t.n] ? "✓ Submitted" : "Not submitted") + (st.flag[t.n] ? " · ⚑ Review" : "")));
      });
      resultBox.appendChild(el("p", null, "You can go back to any task. When you finish the exam, all your " + (window.AccessLab ? "databases" : window.WordMore ? "documents" : "sheets") + " are marked as they are now."));
      var fin = btn("Finish the exam", function () { markAll(); phase("done"); keep(); drawStart(); result(); draw(); kit.show(last, true); });
      fin.className += " pc-gold ex-finish";
      resultBox.appendChild(fin);
    }
    function link(t) {
      var b = el("button", "py-linkbtn ex-link", t.short + " " + t.title);
      b.type = "button";
      b.addEventListener("click", function () { kit.show(t.at, true); });
      return b;
    }
    function result() {
      resultBox.textContent = "";
      var n = score(), good = n >= cfg.goal, head = el("div", "pc-result ex-score " + (good ? "is-pass" : "is-again"));
      head.appendChild(el("p", "ex-big", n + " of " + tasks.length));
      head.appendChild(el("p", null, good ? "Well done! You reached our goal of " + cfg.goal + "." : "Our goal is " + cfg.goal + ". Now you know what to study next."));
      if (st.timer) { head.appendChild(el("p", null, "You used " + minutes(st.used) + ". The limit is " + cfg.minutes + " minutes.")); }
      resultBox.appendChild(head);
      resultBox.appendChild(el("h3", null, "Your marks for each area"));
      var ul = el("ul", "ex-areas");
      cfg.areas.forEach(function (a) {
        var mine = tasks.filter(function (t) { return t.area === a.id; }), got = mine.filter(function (t) { return st.marks[t.n]; }).length, li = el("li"), track = el("span", "ex-track"), fill = el("span", "ex-fill");
        li.appendChild(el("span", "ex-area", a.name)); li.appendChild(el("strong", null, got + " of " + mine.length));
        fill.style.width = (100 * got / mine.length) + "%"; track.appendChild(fill); track.setAttribute("aria-hidden", "true"); li.appendChild(track);
        ul.appendChild(li);
      });
      resultBox.appendChild(ul);
      resultBox.appendChild(el("h3", null, "Every task"));
      group(resultBox, function (t, li) {
        var ok = !!st.marks[t.n], a;
        li.className = "ex-row " + (ok ? "is-right" : "is-wrong");
        li.appendChild(el("span", "ex-mark", ok ? "✓" : "✗")).setAttribute("aria-hidden", "true");
        li.appendChild(el("span", "visually-hidden", ok ? "Right: " : "Not right yet: "));
        li.appendChild(link(t));
        if (!ok) { a = el("a", "ex-note", "Study: " + t.step.getAttribute("data-exam-study-title")); a.href = t.step.getAttribute("data-exam-study") + ".html"; li.appendChild(a); }
      });
      resultBox.appendChild(el("p", null, "Open a task to try it again. Submit now tells you what to fix. The marks above do not change."));
      var again = btn("Start this exam again", function () { again.hidden = true; ask.hidden = false; yes.focus(); }, true), ask = el("div", "ex-ask");
      var yes = btn("Yes, delete my answers", function () {
        tasks.forEach(function (t) { var k = t.box.getAttribute("data-pc-task"); delete kit.progress.code[k]; delete kit.progress.help[k]; });
        delete kit.progress.code[key]; kit.progress.reached[id] = 0;
        kit.writeProgress(); window.location.reload();
      }), no = btn("No, keep them", function () { ask.hidden = true; again.hidden = false; again.focus(); }, true);
      ask.hidden = true;
      ask.appendChild(el("p", null, "This deletes all your answers and marks for this exam."));
      ask.appendChild(yes); ask.appendChild(no);
      resultBox.appendChild(again); resultBox.appendChild(ask);
    }

    // The task editors (js/excel-course.js and js/excel-vba.js) call this after Submit. true: the exam is on, so nothing is marked
    tasks.forEach(function (t) {
      t.box.examSaved = function (box) {
        if (st.phase !== "on") { return false; }
        st.saved[t.n] = 1; keep(); draw();
        box.hidden = false;
        box.className = "pc-result ex-saved";
        box.innerHTML = "<p><strong>Submitted.</strong> You see your marks at the end. You can still change your answer.</p>";
        return true;
      };
    });

    phase(st.phase);
    drawStart();
    if (st.phase === "done") { result(); }
    return {
      first: st.phase === "new" ? 0 : st.phase === "done" ? last : st.at,
      shown: function (i) {
        current = i;
        lesson.classList.toggle("exam-last", i === last);   // css: no Finish lesson before the exam is finished
        if (st.phase === "on") { if (i > 0) { st.at = i; keep(); } if (i === last) { list.open = false; } }
        draw();
      }
    };
  }

  window.ExcelExam = { init: init };
}());
