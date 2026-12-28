/* The hands-on activities of the Computer Basics courses (/computer-course/ and later levels), as window.PcLab.
   A step whose "win" has a "lab" name opens an activity instead of the practice PC, e.g. {"lab": "bench", ...}.
   Load order: js/win-run.js, js/win-course.js, the win-* app files, js/pc-world.js, this file, the lab files (js/pc-lab-*.js), js/py-course.js.
   The rules of every activity also run in node (scripts/test_win_course.js with WIN_OUT set). Nothing here can touch the visitor's own computer.

   HOW TO WRITE AN ACTIVITY (in a file of its own, loaded after this one):
     PcLab.add("lamp", {
       init: function (cfg) { return { on: !!cfg.on }; },       // the starting state: plain data only (it is saved as JSON)
       acts: {                                                  // everything a learner can do. No DOM in here.
         press: function (s, args, cfg) { if (s.broken) { PcLab.no("The bulb is broken."); } s.on = !s.on; }
       },
       draw: function (box, ui) { ... },                        // once: build the DOM in box
       update: function (box, ui) { ... }                       // after every action, and at the start: show ui.s
     });
   ui: s (the state now; always read ui.s, it is replaced on Start again), cfg (the step's "win"), act(name, args) -> {ok, message},
       say(text, bad) (one line under the activity, read aloud), el(tag, class, text), button(class, text, fn), task (true in a marked task).
   PcLab.no(text) refuses an action: nothing changes, the text is shown, and the try is kept in s.tried. Good actions are kept in s.log.
   Checks are the practice PC's own (js/win-run.js, mark): {"type": "is", "what": "on", "is": true} and {"type": "did", "act": "press"}. */
(function (G) {
  "use strict";

  var node = typeof module !== "undefined" && module.exports;
  var Win = node ? require("./win-run.js") : G.WinRun;
  var LABS = {};

  function copy(v) { return v === undefined ? v : JSON.parse(JSON.stringify(v)); }
  function Refused(text) { this.message = text; }
  function no(text) { throw new Refused(text); }

  /* ---------- 1. The machine: an activity without a screen ---------- */

  function machine(cfg) {
    var lab = LABS[cfg.lab];
    if (!lab) { throw new Error("There is no activity called " + cfg.lab); }
    var m = { s: null, startBad: [], bad: [], listeners: [] };
    m.on = function (fn) { m.listeners.push(fn); };
    m.reset = function () { m.s = lab.init(copy(cfg)); m.s.log = []; m.s.tried = []; };
    m.act = function (name, args) {
      var before = JSON.stringify(m.s), out = { ok: true, message: "" };
      args = copy(args) || {};
      try {
        if (!lab.acts[name]) { throw new Error("The activity " + cfg.lab + " has no action " + name); }
        out.message = lab.acts[name](m.s, args, cfg) || "";
        m.s.log.push([name, args]);
      } catch (e) {
        if (!(e instanceof Refused)) { throw e; }
        m.s = JSON.parse(before);
        m.s.tried.push([name, args]);
        out = { ok: false, message: e.message };
      }
      m.listeners.forEach(function (fn) { fn(name, args, out); });
      return out;
    };
    m.save = function () { return JSON.stringify({ lab: cfg.lab, s: m.s }); };
    m.load = function (text) {
      try { var d = JSON.parse(text); if (d.lab === cfg.lab && d.s && d.s.log) { m.s = d.s; return true; } } catch (e) { /* old or damaged work: start fresh */ }
      return false;
    };
    m.reset();
    return m;
  }
  function mark(task, m) { return Win.mark(task, m); }
  function solve(task, m) {
    m = m || machine(task.win);
    m.bad = [];
    (task.win["do"] || []).forEach(function (step, i) {
      var r = m.act(step[0], step[1]);
      if (!r.ok) { m.bad.push({ i: i, name: step[0], args: step[1], message: r.message }); }
    });
    return m;
  }

  G.PcLab = { add: function (name, lab) { LABS[name] = lab; }, no: no, machine: machine, mark: mark, solve: solve, labs: LABS };

  if (node) {   // node: the same three calls as js/win-run.js, for practice PCs and activities alike
    require("./pc-world.js");
    module.exports = {
      machine: function (win) { return win && win.lab ? machine(win) : Win.machine(win); },
      mark: function (task, m) { return task.win.lab ? mark(task, m) : Win.mark(task, m); },
      solve: function (task) { return task.win.lab ? solve(task) : Win.solve(task); },
      labs: LABS
    };
    require("fs").readdirSync(__dirname).filter(function (f) { return /^pc-lab-.+\.js$/.test(f); }).forEach(function (f) { require("./" + f); });
    return;
  }

  /* ---------- 2. The screen: the activity with Submit, Start again, Undo and Full screen ---------- */

  var DOC = G.document;
  function el(tag, cls, text) { var n = DOC.createElement(tag); if (cls) { n.className = cls; } if (text !== undefined) { n.textContent = text; } return n; }
  function button(cls, text, fn) { var b = el("button", cls, text); b.type = "button"; if (fn) { b.addEventListener("click", fn); } return b; }

  function makeEditor(mount, opts, kit) {
    var isTask = !!opts.task, task = opts.task || {}, cfg = isTask ? task.win : opts.win, lab = LABS[cfg.lab];
    var root = el("div", "ce pc-editor pc-editor--lab" + (isTask ? " pc-editor--task" : " pc-editor--try"));
    var box = el("div", "lab lab--" + cfg.lab), told = el("p", "lab-say"), status = el("p", "pc-status"), bar = el("div", "pc-toolbar");
    box.tabIndex = -1;
    told.setAttribute("role", "status");
    status.setAttribute("role", "status");
    var m = machine(cfg), before = null, result = null, saveTimer = null;

    function say(text, bad) { told.textContent = text || ""; told.classList.toggle("is-bad", !!bad); }
    var ui = {
      cfg: cfg, task: isTask, el: el, button: button, say: say,
      act: function (name, args) { return m.act(name, args); }
    };
    Object.defineProperty(ui, "s", { get: function () { return m.s; } });
    function show() { lab.update(box, ui); }
    function keep() {
      G.clearTimeout(saveTimer); saveTimer = null;
      if (!isTask) { return; }
      kit.progress.code[opts.taskId] = m.save();
      kit.saveProgress();
    }
    m.on(function (name, args, out) {
      say(out.message, !out.ok);
      show();
      if (isTask && !saveTimer) { saveTimer = G.setTimeout(keep, 300); }
    });

    root.appendChild(box); root.appendChild(told); root.appendChild(bar); root.appendChild(status);
    var againBtn = button("quiz-button pdf-secondary", "Start again"), undoBtn, submitBtn;
    if (isTask) {
      submitBtn = button("quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");
      undoBtn = button("quiz-button pdf-secondary", "Undo");
      undoBtn.title = "Get your work back";
      undoBtn.hidden = true;
      bar.appendChild(submitBtn); bar.appendChild(againBtn); bar.appendChild(undoBtn);
      result = el("div", "pc-result"); result.hidden = true; result.tabIndex = -1;
      root.appendChild(result);
    } else { bar.appendChild(againBtn); }
    mount.appendChild(root);

    function clearMarks() {
      mount.parentNode.querySelectorAll("[data-pc-check]").forEach(function (li) {
        li.classList.remove("is-pass", "is-fail");
        var old = li.querySelector(".pc-check-msg");
        if (old) { old.remove(); }
      });
    }
    function restore(text) { m.reset(); if (text) { m.load(text); } say(""); show(); }

    againBtn.addEventListener("click", function () {
      var was = m.save(), used = m.s.log.length > 0;
      restore(""); keep(); clearMarks();
      if (result) { result.hidden = true; }
      if (used && isTask) { before = was; undoBtn.hidden = false; }
      status.textContent = "The activity is back to how it started." + (used && isTask ? " Click Undo to get your work back." : "");
    });
    if (isTask) {
      undoBtn.addEventListener("click", function () {
        if (before === null) { return; }
        restore(before); before = null; undoBtn.hidden = true; keep();
        status.textContent = "Your work is back.";
      });
      submitBtn.addEventListener("click", function () {
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        keep(); clearMarks();
        var items = mount.parentNode.querySelectorAll("[data-pc-check]");
        var marks = mark(task, m), passed = marks.every(function (k) { return k.ok; });
        marks.forEach(function (k, i) {
          if (!items[i]) { return; }
          items[i].classList.add(k.ok ? "is-pass" : "is-fail");
          if (!k.ok) { items[i].appendChild(el("span", "pc-check-msg", k.message)); }
        });
        result.hidden = false;
        result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.innerHTML = passed ? "<p><strong>Great work!</strong> Your work passed every check.</p>"
          : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your work, then click Submit again.</p>";
        status.textContent = passed ? "Every check passed." : "Some checks did not pass yet.";
        if (passed && opts.onPass) { opts.onPass(); }
        var scroll = function () { if (passed) { kit.resultThenContinue(result); } else { kit.reveal(result, false); } };
        if (typing) { kit.waitForSettle(scroll); } else { scroll(); }
      });
      G.addEventListener("pagehide", keep);
    }

    var back = isTask && opts.code && m.load(opts.code);
    lab.draw(box, ui);
    show();
    if (back && m.s.log.length) { status.textContent = "Your work from last time is back."; }

    var taskBox = isTask ? mount.closest("[data-pc-task]") : null;
    if (taskBox) {   // the help ladder of js/py-course.js
      taskBox.wdPage = {
        get: function () { return m.save(); },
        set: function (v) { restore(v); keep(); },
        solve: function () { m.reset(); solve(task, m); say(""); show(); keep(); clearMarks(); result.hidden = true; }
      };
    }
    return { focus: function () { try { box.focus({ preventScroll: true }); } catch (e) { box.focus(); } }, ui: ui };
  }

  var practicePC = G.WinCourse.editor;
  G.WinCourse.editor = function (mount, opts, kit) {
    var start = opts.task ? opts.task.win : opts.win;
    return start && start.lab ? makeEditor(mount, opts, kit) : practicePC(mount, opts, kit);
  };
}(typeof window !== "undefined" ? window : globalThis));
