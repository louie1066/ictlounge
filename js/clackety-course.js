/* Code with Clackety (clackety-course/ pages, built by generate.py from content/clackety-course). The lesson player is js/py-course.js, the same
   as the other courses. This file puts the site's real Clackety tool (clackety/, in a frame) into the tasks and marks the work, as window.ClacketyCourse.
   There is one Clackety on a page: it opens when a task comes on screen. "?course" gives it a saving place of its own (clackety/js/project/storage.js).

   A code step has "clack": {
     start    the project the task begins with: files/clackety-course/<start>.clackety.json. If the learner made it in the lesson before, theirs is used
     answer   the finished project: the help steps load it, and passing the task keeps the learner's own under this name for the next lesson
     sprite   the sprite whose blocks are on show at the start
     allowed  the block types in the palette (leave it out for all of them) }

   Checks, each with "label" and "fail" (what to say when Clackety's own checker gives no better message):
     did      every name in "press" has been used: a button's id or words, "tab:looks", "sprite:Moth", "go", "stopped", "new", "opened"
     title    the project has a new name (not "not")
     own_words  the first "say ... and hold" of "sprite" is not "not" any more
     sprite   there is a sprite called "name"
     setting  "key" (such as turnStyle or size) of "sprite" is "is"
     backdrop the stage shows the backdrop called "is"
     names    every name in "names" exists, of kind "kind" (variable, list or message). "own": the sprite it must belong to
     uses     scripts of "sprite" (or any sprite) hold at least "min" blocks of the types in "blocks"
     runs     Clackety's checker (clackety/js/learn/checker.js) runs the project once for each of "runs". "any": true, one good run is enough

   Parts: 1. Marking (also used by scripts/check_clackety_course.js, without a page)   2. The tool in a frame   3. The task   4. Certificate and start */
(function (root) {
  "use strict";

  /* ---------- 1. Marking ---------- */

  function lower(s) { return String(s).trim().toLowerCase(); }
  function spriteOf(project, name) { return project.sprites.find(function (s) { return lower(s.name) === lower(name); }) || null; }
  function firstSaid(sprite) {            // the words in the first "say ... and hold for" block
    let said = null;
    (function walk(block) {
      if (!block || said !== null) { return; }
      if (block.type === "lo_say_for") { const slot = block.inputs && block.inputs.TEXT; said = slot && slot.shadow && !slot.block ? String(slot.shadow.fields.TEXT) : ""; return; }
      Object.keys(block.inputs || {}).forEach(function (k) { walk(block.inputs[k].block); });
      walk(block.next && block.next.block);
    }({ inputs: Object.fromEntries((sprite.blocks.blocks || []).map(function (b, i) { return [i, { block: b }]; })) }));
    return said;
  }
  function checker(C, start, project, part, fallback) {   // "" when Clackety's checker is happy, or what is wrong
    const got = C.Checker.check(Object.assign({ starter: start }, part), project);
    if (got.ok) { return ""; }
    const bad = got.results.find(function (r) { return !r.ok; });
    return bad && bad.message !== "Something is not right yet." ? bad.message : fallback;
  }
  // One line for each check: { ok, message }. start: the project the task began with. did: { name: true } for each thing the learner has used
  function mark(C, project, checks, start, did) {
    return checks.map(function (c) {
      const who = c.sprite ? spriteOf(project, c.sprite) : null;
      let bad = "";
      if (c.sprite && !who) { bad = "There is no sprite called " + c.sprite + ". Check its name under the stage."; }
      else if (c.type === "did") { bad = c.press.every(function (p) { return did && did[p]; }) ? "" : c.fail; }
      else if (c.type === "title") { bad = lower(project.title) !== lower(c.not) ? "" : c.fail; }
      else if (c.type === "own_words") { const said = firstSaid(who); bad = said && lower(said) !== lower(c.not) ? "" : c.fail; }
      else if (c.type === "sprite") { bad = spriteOf(project, c.name) ? "" : c.fail; }
      else if (c.type === "setting") { bad = who[c.key] === c.is ? "" : c.fail; }
      else if (c.type === "backdrop") {
        const stage = project.sprites.find(function (s) { return s.kind === "stage"; }), on = stage.costumes.find(function (x) { return x.id === stage.costume; });
        bad = on && lower(on.name) === lower(c.is) ? "" : c.fail;
      } else if (c.type === "names") {
        const missing = c.names.find(function (n) { return !project.names.some(function (x) { return x.kind === c.kind && lower(x.name) === lower(n); }); });
        const owner = c.own && spriteOf(project, c.own), entry = owner && project.names.find(function (x) { return x.kind === c.kind && lower(x.name) === lower(c.names[0]) && x.scope === owner.id; });
        bad = missing ? "There is no " + c.kind + " called \u201C" + missing + "\u201D yet. Check the spelling." : c.own && !entry ? c.fail : "";
      } else if (c.type === "uses") {
        bad = checker(C, start, project, { checks: [{ type: "uses", sprite: c.sprite, blocks: c.blocks, min: c.min, fail: c.fail }], runs: [] }, c.fail);
      } else if (c.type === "runs") {
        const found = c.any ? c.runs.map(function (r) { return checker(C, start, project, { runs: [r] }, c.fail); }) : [checker(C, start, project, { runs: c.runs }, c.fail)];
        bad = found.some(function (m) { return !m; }) ? "" : found[0];
      }
      return { ok: !bad, message: bad };
    });
  }
  if (typeof module !== "undefined" && module.exports) { module.exports = { mark: mark }; return; }

  function el(tag, cls, text, parent) {
    const e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function button(cls, text, parent, fn) { const b = el("button", cls, text, parent); b.type = "button"; b.addEventListener("click", fn); return b; }

  /* ---------- 2. The tool in a frame ---------- */

  const SELF = document.currentScript, VERSION = new URL(SELF.src).search, files = {};
  const SMALL = window.matchMedia("(max-width: 767.98px), (max-height: 479.98px)");
  const SPLIT = window.matchMedia("(min-width: 1100px) and (min-height: 480px)");   // full screen with the steps beside the tool (the same as in css/clackety-course.css)
  let active = null;                      // the task on screen, which has the frame

  function load(name) {                   // a project file, fetched once
    if (!files[name]) {
      files[name] = fetch(new URL("../files/clackety-course/" + name + ".clackety.json", SELF.src).href + VERSION).then(function (r) {
        if (!r.ok) { throw new Error(name + ": " + r.status); }
        return r.json();
      });
      files[name].catch(function () { delete files[name]; });   // no connection: the next try asks again
    }
    return files[name].then(function (p) { return JSON.parse(JSON.stringify(p)); });
  }
  /* When Clackety opens a list, the browser scrolls everything round it to show the focus, this page too. Keep the page where the learner put it. */
  function hold(w) {
    const css = w.document.createElement("style");      // a low screen: a long list, such as the keys, must fit above or below its block
    css.textContent = "@media (max-height: 780px) { .blocklyDropDownContent { max-height: 170px !important; overflow-y: auto } }";
    w.document.head.appendChild(css);
    [[w.HTMLElement, "focus"], [w.SVGElement, "focus"], [w.Element, "scrollIntoView"]].forEach(function (pair) {
      const own = pair[0].prototype[pair[1]];
      pair[0].prototype[pair[1]] = function () {
        const x = window.scrollX, y = window.scrollY, out = own.apply(this, arguments);
        window.scrollTo({ left: x, top: y, behavior: "instant" });
        return out;
      };
    });
  }

  function openFrame(place) {             // gives a promise of the Clackety object inside the new frame
    const frame = el("iframe", "clk-frame", null, place);
    frame.title = "Clackety, the block programming tool";
    frame.setAttribute("allow", "fullscreen; microphone");
    frame.src = new URL("../clackety/?course", SELF.src).href;
    const ready = new Promise(function (done, failed) {
      const began = Date.now(), timer = window.setInterval(function () {
        let C = null;
        try { C = frame.contentWindow.Clackety; } catch (e) { /* not our page: give up below */ }
        if (C && C.ready) { window.clearInterval(timer); hold(frame.contentWindow); done(C); }
        else if (!frame.isConnected || Date.now() - began > 30000) { window.clearInterval(timer); failed(new Error("Clackety did not start")); }
      }, 60);
    });
    return { frame: frame, ready: ready };
  }
  function matchTheme(C) { if (C.Theme && C.Theme.mode !== document.documentElement.getAttribute("data-theme")) { C.Theme.toggle(); } }

  /* ---------- 3. The task ---------- */

  // Used by js/py-course.js. kit: its helpers. opts: { code (the learner's saved work), task: { clack, checks, done }, taskId, onPass }
  function editor(mount, opts, kit) {
    const task = opts.task, clack = task.clack, box = mount.closest("[data-pc-task]"), step = mount.closest("[data-pc-step]"), slot = "task:" + opts.taskId;
    const items = Array.from(box.querySelectorAll("[data-pc-check]")), steps = Array.from(step.querySelectorAll(".clk-steps > li"));
    const tool = el("div", "clk-tool", null, mount), guide = el("div", "clk-guide", null, tool), place = el("div", "clk-place", null, tool);
    const bar = el("div", "pc-toolbar", null, mount), result = el("div", "pc-result", null, mount), row = el("p", "pc-reset-row", null, mount);
    let C = null, frame = null, did = {}, at = 0, before = null, first = null, away = null, anyway = false, offs = [];
    result.hidden = true;
    result.tabIndex = -1;

    // The step guide: one written step at a time, right above the tool (also when the tool fills the screen)
    const words = el("p", "clk-guide-words", null, guide), keys = el("p", "clk-guide-keys", null, guide);
    words.setAttribute("aria-live", "polite");
    const back = button("quiz-button pdf-secondary", "\u2190 Previous step", keys, function () { turn(at - 1); });
    const next = button("quiz-button pdf-secondary", "Next step \u2192", keys, function () { turn(at + 1); });
    const full = button("quiz-button pdf-secondary clk-full", "\u26F6 Full screen", keys, function () { big(!tool.classList.contains("is-full")); });
    // After a click with the mouse or a finger the keys go to the tool again, or the space key of a game would press this button
    keys.addEventListener("click", function (e) { if (e.detail && frame) { frame.focus(); } });
    const fab = document.querySelector(".pc-cheat-fab"), fabHome = fab && fab.parentNode;   // the cheat sheet button sits in the guide while the tool is open
    // Full screen on a wide screen: every step in a list on the left, with Submit under it, and the tool on the right
    const list = el("ol", "clk-side-steps", null, guide), side = el("div", "clk-side-check", null, guide);
    const rows = steps.map(function (li, k) {
      const row = el("li", null, null, list);
      row.innerHTML = li.innerHTML;         // our own written step, from this page
      row.tabIndex = 0;
      row.addEventListener("click", function (e) { if (!e.target.closest("details")) { turn(k); } });
      row.addEventListener("keydown", function (e) { if (e.key === "Enter" && e.target === row) { turn(k); } });
      return row;
    });
    const sideSubmit = button("quiz-button pc-submit", "\u2713 Submit", side, function () { check(); });
    const sideResult = el("div", "clk-side-result", null, side);
    sideResult.setAttribute("role", "status");
    function inView() {                     // the step in use stays visible in the list, without moving the page
      if (!tool.classList.contains("is-full") || !SPLIT.matches) { return; }
      const r = rows[at].getBoundingClientRect(), v = list.getBoundingClientRect();
      if (r.top < v.top) { list.scrollTop += r.top - v.top; } else if (r.bottom > v.bottom) { list.scrollTop += Math.min(r.bottom - v.bottom, r.top - v.top); }
    }
    function turn(to) {
      at = Math.max(0, Math.min(steps.length - 1, to));
      words.innerHTML = "<strong>Step " + (at + 1) + " of " + steps.length + "</strong> " + steps[at].innerHTML;   // our own written step, from this page
      back.disabled = at === 0;
      next.disabled = at === steps.length - 1;
      steps.forEach(function (li, k) { li.classList.toggle("is-now", k === at); rows[k].classList.toggle("is-now", k === at); });
      inView();
      if (C) { keep(); }
    }
    function big(on) {
      tool.classList.toggle("is-full", on);
      document.documentElement.classList.toggle("clk-full-open", on);
      full.textContent = on ? "\u2715 Close full screen" : "\u26F6 Full screen";
      if (on) { inView(); } else { tool.scrollIntoView({ block: "nearest" }); }
    }
    tool.addEventListener("keydown", function (e) { if (e.key === "Escape" && tool.classList.contains("is-full")) { big(false); full.focus(); } });

    const submit = button("quiz-button pc-submit", "\u2713 Submit", bar, check);
    submit.setAttribute("data-pc-action", "");
    const undo = button("py-linkbtn", "Undo reset", row, function () { const b = before; before = null; undo.hidden = true; show(b.p, b.did); });
    const ours = button("py-linkbtn", "Use our project", row, function () { again(true); });
    const reset = button("py-linkbtn", "Start this task again", row, function () { again(false); });
    ours.title = "Start from our finished work of the lesson before, not your own";
    undo.hidden = ours.hidden = true;
    ready(false);
    function ready(on) { submit.disabled = sideSubmit.disabled = reset.disabled = ours.disabled = !on; }

    function clear() {
      result.hidden = true;
      sideResult.textContent = "";
      items.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); const m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
    }
    function now() { C.Editor.save(); return C.Store.getProject(); }
    function keep(done) {                 // saves the work with the course progress
      if (!C || away) { return; }
      const text = JSON.stringify({ p: C.Store.getProject(), did: did, at: at });
      if (text.length > 700000) { C.Dialogs.toast("This project is too big to keep in the lesson. Use Project, then Save to a file.", { kind: "error" }); return; }
      opts.code = kit.progress.code[opts.taskId] = text;
      kit.saveProgress(!done);
    }
    function used(name) { if (name && !did[name]) { did[name] = true; keep(); } }

    function show(project, seen) {        // puts a project in the tool
      if (!C) { return; }
      did = Object.assign({}, seen);
      away = null;
      clear();
      C.Player.stop();
      C.Store.setProject(project, { slot: slot, reason: "open" });
      C.Editor.setAllowed(clack.allowed || null);
      const target = C.Store.sprites().find(function (s) { return lower(s.name) === lower(clack.sprite || ""); });
      if (clack.sprite === "Stage") { C.Store.select(C.Store.stage().id); } else if (target) { C.Store.select(target.id); }
      keep();
    }
    function mine() {                     // the learner's own project from the lesson before
      const text = kit.progress.code["clack-" + clack.start];
      try { return text ? JSON.parse(text) : null; } catch (e) { return null; }
    }
    function again(fromOurs) {
      before = { p: JSON.parse(JSON.stringify(now())), did: did };
      const own = fromOurs ? null : mine();
      (own ? Promise.resolve(own) : load(clack.start)).then(function (p) { show(p, {}); undo.hidden = false; turn(0); });
    }

    function listen() {
      const doc = frame.contentDocument;
      doc.addEventListener("click", function (e) {
        const b = e.target.closest ? e.target.closest("button") : null;
        if (!b || b.disabled) { return; }
        used(b.dataset.cat ? "tab:" + b.dataset.cat : b.classList.contains("sprite-tile") ? "sprite:" + b.title.replace(/ \(hidden\)$/, "") : b.id || b.textContent.trim());
        if (b.id === "btn-stop") { used("stopped"); }
      }, true);
      const on = function (name, fn) { offs.push(C.Bus.on(name, fn)); };
      on("run:start", function () { used("go"); });
      on("project:changed", function () { undo.hidden = true; if (!result.hidden && !result.classList.contains("is-pass")) { clear(); } keep(); });
      on("project:loaded", function (d) {
        if (d.slot === slot) { return; }
        if (d.slot.indexOf("learn:") === 0) {   // one of Clackety's own challenges: not the work of this lesson
          away = el("p", "clk-away", "You have opened one of Clackety\u2019s own challenges. ");
          tool.insertBefore(away, place);
          button("quiz-button pdf-secondary", "Go back to the lesson project", away, function () { const kept = JSON.parse(opts.code); this.parentNode.remove(); show(kept.p, kept.did); });
          return;
        }
        if (away) { away.remove(); away = null; }
        C.Editor.setAllowed(clack.allowed || null);
        used(d.reason === "new" ? "new" : d.reason === "open" ? "opened" : "");
        keep();
      });
    }

    function small() {                    // phones: the tool needs a bigger screen for this
      place.textContent = "";
      const note = el("div", "clk-small", null, place);
      el("p", null, "This task needs a bigger screen. Please switch to a tablet, laptop or desktop computer for it.", note);
      el("p", null, "To carry on from here on another device, use Save progress at the end of this page, then Load progress on the course start page. Reading and questions work well on a phone.", note);
      button("quiz-button pdf-secondary", "Use it on this small screen anyway", note, function () { anyway = true; open(); });
    }
    function open() {                     // the step is on screen: Clackety opens here
      if (active === me && frame) { return; }
      if (active && active !== me) { active.close(); }
      active = me;
      if (SMALL.matches && !anyway) { guide.hidden = true; small(); return; }
      guide.hidden = false;
      if (fab) { keys.appendChild(fab); }
      place.textContent = "";
      const wait = el("p", "clk-wait", "Clackety is loading\u2026", place), got = openFrame(place);
      frame = got.frame;
      Promise.all([got.ready, load(clack.start)]).then(function (r) {
        if (active !== me || frame !== got.frame) { return; }
        C = r[0];
        first = r[1];
        wait.remove();
        frame.classList.add("is-ready");
        matchTheme(C);
        C.Shell.closePanel();
        let saved = null;
        try { saved = opts.code ? JSON.parse(opts.code) : null; } catch (e) { /* not our work: begin again */ }
        const own = mine();
        ours.hidden = !own;
        at = saved && saved.at || 0;
        show(saved && saved.p || own || first, saved && saved.did);
        turn(at);
        listen();
        ready(true);
        if (kit.refreshNext) { kit.refreshNext(); }
      }).catch(function (e) {
        if (active !== me) { return; }
        window.console.error(e);
        wait.textContent = "Clackety could not be loaded. Check your connection and reload the page.";
      });
    }
    const me = {
      close: function () {                // another step is on screen
        if (C) { try { now(); C.Player.stop(); keep(true); } catch (e) { /* the frame has gone */ } }
        offs.forEach(function (off) { off(); });
        offs = [];
        big(false);
        if (fab) { fabHome.appendChild(fab); }
        C = frame = null;
        away = null;
        tool.querySelectorAll(".clk-away").forEach(function (x) { x.remove(); });
        place.textContent = "";
        ready(false);
        active = null;
      },
      theme: function () { if (C) { matchTheme(C); } }
    };

    function check() {
      clear();
      const beside = tool.classList.contains("is-full") && SPLIT.matches;   // the result shows under the steps: stay in full screen
      if (!beside) { big(false); }
      const got = mark(C, now(), task.checks || [], first, did), pass = got.every(function (r) { return r.ok; }), wrong = got.find(function (r) { return !r.ok; });
      items.forEach(function (li, k) {
        li.classList.add(got[k].ok ? "is-pass" : "is-fail");
        if (!got[k].ok) { el("span", "pc-check-msg", got[k].message, li); }
      });
      result.hidden = false;
      result.className = "pc-result " + (pass ? "is-pass" : "is-fail");
      result.textContent = "";
      const p = el("p", null, null, result);
      el("strong", null, pass ? "Great work! " : "Not yet. ", p);
      p.appendChild(document.createTextNode(pass ? task.done || "Your project passes every check." : wrong.message));
      if (pass) {
        if (clack.answer) { kit.progress.code["clack-" + clack.answer] = JSON.stringify(C.Store.getProject()); }
        keep(true);
        if (opts.onPass) { opts.onPass(); }
        if (kit.revealFinish) { kit.revealFinish(result); }
      } else if (kit.reveal) { kit.reveal(result, false); }
      if (beside) {
        el("strong", null, pass ? "Great work! Close full screen, then carry on with the lesson." : "Not yet.", sideResult);
        const notes = el("ul", null, null, sideResult);
        items.forEach(function (li, k) {
          const label = li.cloneNode(true), msg = label.querySelector(".pc-check-msg");
          if (msg) { msg.remove(); }
          el("li", got[k].ok ? "is-pass" : "is-fail", (got[k].ok ? "\u2713 " : "\u2717 ") + label.textContent.trim().replace(/^\u25cb\s*/, "") + (got[k].ok ? "" : ": " + got[k].message), notes);
        });
        inView();
      }
      return got;
    }

    box.wdPage = {                        // the help steps in js/py-course.js put the finished project in the tool with these
      get: function () { return C ? JSON.stringify({ p: now(), did: did }) : "null"; },
      set: function (v) { const d = JSON.parse(v); if (d && C) { show(d.p, d.did); } },
      solve: function () {
        if (!C) { return; }
        const seen = Object.assign({}, did);
        (task.checks || []).forEach(function (c) { if (c.type === "did") { c.press.forEach(function (p) { seen[p] = true; }); } });
        load(clack.answer).then(function (p) { show(p, seen); });
      }
    };
    turn(0);
    const look = function () { if (step.classList.contains("is-current")) { open(); } else if (active === me) { me.close(); } };
    new MutationObserver(look).observe(step, { attributes: true, attributeFilter: ["class"] });
    look();
    return { focus: function () { if (frame) { frame.focus(); } }, check: check };
  }

  /* ---------- 4. Certificate and start ---------- */

  // The certificate on the last lesson, with the same markup and print rules as the other courses (generate.py, pc_certificate)
  function certificate(box) {
    const input = box.querySelector("[data-lc-cert-input]"), name = box.querySelector("[data-lc-cert-name]");
    try { const saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* storage may be off */ }
    });
    function cleanUp() { document.body.classList.remove("lc-print-cert"); document.querySelectorAll(".lc-print-copy").forEach(function (x) { x.remove(); }); }
    box.querySelector("[data-lc-cert-print]").addEventListener("click", function () {
      const copy = el("div", "lc-print-copy", null, document.body), cert = box.querySelector("[data-lc-cert]").cloneNode(true);
      cert.removeAttribute("data-lc-cert");
      copy.appendChild(cert);
      document.body.classList.add("lc-print-cert");
      window.print();
      window.setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }
  document.querySelectorAll("[data-lc-cert-box]").forEach(certificate);
  new MutationObserver(function () { if (active) { active.theme(); } }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  root.ClacketyCourse = {
    editor: editor, mark: mark,
    colour: function (t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }   // js/py-course.js asks for this: there is no code to colour
  };
}(typeof window === "undefined" ? globalThis : window));
