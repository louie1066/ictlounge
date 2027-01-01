/* Data Analysis Advanced (data-course-3/ pages, built by generate.py from content/data-course-3): the editor of the course, a data page.
   The lesson player is js/py-course.js, as in the other coding courses. This file gives it window.DataCourse = { colour, editor }.
   Load order: js/py-help.js (code colours), js/data-python.js (the Python engine), this file, js/py-course.js.

   A program is one text. A line "# Cell 2" on its own starts the next cell, so a saved .py file also runs in real Python.

   Parts of this file:
   1. Python for the whole page: it starts when the lesson opens, and one data page at a time uses it
   2. Cells: from one text to a list of cells, and back
   3. The editor: the cells, Run, Run all, Stop, Submit, Save, Upload and full screen

   Checks (generate.py DATA_CHECK_TYPES), each with "label" and "fail":
     runs                    every cell runs without an error
     py                      "test", a Python expression, is true after all cells have run (_out: printed text, _last: the last value)
     code_has / code_lacks   the code (without comments) matches "pattern", or does not */
(function (G) {
  "use strict";

  var Py = G.DataPy, Help = G.PyHelp;
  if (!Py || !Help) { return; }

  /* ---------- 1. Python for the whole page ---------- */

  var editors = [], owner = null, packages = null, files = {}, filesReady = null, last = { name: "", info: {} };
  var busyWith = null;   // the editor whose code runs or waits now
  var ready = false;

  // "rain.csv trips.csv.gz" -> the files, unzipped, by the name that the code uses
  function getFiles(names) {
    return Promise.all(names.map(function (name) {
      return fetch("../files/data-course-3/" + name).then(function (r) {
        if (!r.ok) { throw new Error(name); }
        return r.arrayBuffer();
      }).then(function (b) {
        var d = new Uint8Array(b), zipped = d[0] === 0x1f && d[1] === 0x8b;   // some servers unzip .gz files on the way
        return zipped ? new Response(new Blob([d]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer() : b;
      }).then(function (b) { files[name.replace(/\.gz$/, "")] = new Uint8Array(b); });
    }));
  }
  function start() {   // safe to call again
    if (packages) { return; }
    var all = Array.prototype.map.call(document.querySelectorAll(".pc-example code, .pc-fillcode"), function (c) { return c.textContent; });
    var names = {};
    document.querySelectorAll("[data-task]").forEach(function (b) { all.push(b.getAttribute("data-task")); });
    document.querySelectorAll("[data-db]").forEach(function (b) { b.getAttribute("data-db").split(/\s+/).forEach(function (n) { names[n] = 1; }); });
    document.querySelectorAll("[data-task]").forEach(function (b) { (JSON.parse(b.getAttribute("data-task")).db || "").split(/\s+/).forEach(function (n) { if (n) { names[n] = 1; } }); });
    packages = /\bpandas\b/.test(all.join("\n")) ? ["pandas"] : ["numpy"];   // NumPy alone starts sooner
    if (/\bmatplotlib\b/.test(all.join("\n"))) { packages.push("matplotlib"); }   // only on pages with charts: 4.65 MB more
    if (/\bscipy\b/.test(all.join("\n"))) { packages.push("scipy"); }   // only on pages with tests: 2.27 MB more
    Py.load(packages).catch(function () { /* said by tell() */ });
    filesReady = getFiles(Object.keys(names)).catch(function (e) { filesReady = null; last = { name: "nofile", info: { file: e.message } }; tellAll(); throw e; });
    filesReady.catch(function () { /* said above */ });
  }
  function tellAll() { editors.forEach(function (ed) { ed.tell(last.name, last.info); }); }
  Py.onstate = function (name, info) {
    ready = name === "ready";
    if (name !== "ready") { owner = null; }
    last = { name: name, info: info };
    tellAll();
  };
  // Gives the page's Python to one editor: no old variables, and the data files as they were
  function take(ed) {
    owner = ed;
    editors.forEach(function (x) { x.forget(); });
    return filesReady.then(function () { return Py.load(null, files); }).then(function () { return Py.reset(); });
  }

  /* ---------- 2. Cells ---------- */

  var MARK = /^# Cell \d+[ \t]*$/;
  function split(text) {
    var cells = [], now = null;
    String(text).replace(/\r\n?/g, "\n").split("\n").forEach(function (line) {
      if (MARK.test(line)) { now = []; cells.push(now); return; }
      if (!now) { now = []; cells.push(now); }
      now.push(line);
    });
    cells = cells.map(function (c) { return c.join("\n").replace(/^\n+|\s+$/g, ""); });
    if (cells.length > 1 && !cells[0] && !MARK.test(String(text).split("\n")[0])) { cells.shift(); }   // empty lines above "# Cell 1"
    return cells.length ? cells : [""];
  }
  function join(cells) {
    return cells.length === 1 ? cells[0] : cells.map(function (c, k) { return "# Cell " + (k + 1) + "\n" + c; }).join("\n\n");
  }
  function bare(code) {   // without comments, for the checks on the code
    return code.replace(/("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|#[^\n]*/g, function (m, text) { return text || ""; });
  }

  /* ---------- 3. The editor ---------- */

  var editorCount = 0;

  // kit: helpers from js/py-course.js. opts: { code, task, taskId, fileName, onPass }
  function makeEditor(mount, opts, kit) {
    var el = kit.el, n = ++editorCount, isTask = !!opts.task, task = opts.task || {}, cells = [], busy = false, giveUp = null, ed = {};
    function button(cls, text, title) { var b = el("button", cls, text); b.type = "button"; if (title) { b.title = title; } return b; }
    var root = el("div", "ce py pc-editor dp" + (isTask ? " pc-editor--task" : ""));

    var line = el("p", "dp-state"), bar = el("progress", "dp-bar"), list = el("div", "dp-cells");
    line.setAttribute("role", "status");
    bar.setAttribute("aria-label", "Download of Python");
    bar.hidden = true;
    root.appendChild(line); root.appendChild(bar); root.appendChild(list);

    var tools = el("div", "pc-toolbar"), thisBtn = button("quiz-button dp-this", ""), allBtn = button("quiz-button dp-all", "▶ Run all", "Run every cell, from top to bottom");
    var stopBtn = button("quiz-button pdf-secondary dp-stop", "■ Stop", "Stop the code that is running"), submitBtn, saveBtn, fileInput, upLabel;
    stopBtn.disabled = true;
    [thisBtn, allBtn, stopBtn].forEach(function (b) { tools.appendChild(b); });
    if (isTask) {
      submitBtn = button("quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");
      tools.appendChild(submitBtn);
    }
    var fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen", "Make the cells bigger");
    fullBtn.setAttribute("aria-pressed", "false");
    tools.appendChild(fullBtn);
    root.appendChild(tools);
    var links = el("p", "pc-reset-row dp-links"), againBtn = button("py-linkbtn", "Restart Python", "Clear every variable"), resetBtn, undoBtn, beforeReset = null;
    if (isTask) {
      resetBtn = button("py-linkbtn", "Reset code");
      undoBtn = button("py-linkbtn", "Undo reset");
      undoBtn.hidden = true;
      saveBtn = button("py-linkbtn", "Save as a file", "Save your code as a .py file on this device");
      fileInput = el("input", "visually-hidden py-fileinput");
      fileInput.type = "file"; fileInput.id = "dp-file-" + n; fileInput.accept = ".py,.txt,text/x-python,text/plain";
      upLabel = el("label", "py-linkbtn dp-upload", "Open a file");
      upLabel.htmlFor = fileInput.id;
      [resetBtn, undoBtn, againBtn, saveBtn, fileInput, upLabel].forEach(function (b) { links.appendChild(b); });
    } else { links.appendChild(againBtn); }
    root.appendChild(links);
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    root.appendChild(status);
    if (!kit.COARSE) { root.appendChild(el("p", "ce-keynote pc-keynote", "Ctrl+Enter runs a cell. Tab adds four spaces. To move to the next button instead, press Esc, then Tab.")); }
    var result = null;
    if (isTask) { result = el("div", "pc-result"); result.hidden = true; result.tabIndex = -1; root.appendChild(result); }
    mount.appendChild(root);

    function say(text, bad) { status.textContent = text; status.classList.toggle("ce-bad", !!bad); }

    /* --- The line above the cells: what Python is doing --- */
    ed.tell = function (name, info) {
      var mb = function (x) { return (x / 1e6).toFixed(1); };
      var getting = name === "loading" && info.net && info.loaded < info.total * 0.99;
      bar.hidden = !getting;
      root.classList.toggle("is-ready", name === "ready");
      if (getting) {
        bar.max = info.total;
        bar.value = info.loaded;
        line.textContent = "Getting Python: " + mb(info.loaded) + " of " + mb(info.total) + " MB. Your browser keeps it for next time.";
      } else if (name === "loading" || name === "starting" || name === "stopped" || !name) { line.textContent = "Python is starting. You can read and type while you wait."; }
      else if (name === "ready") { line.textContent = "Python is ready."; }
      else if (name === "nofile") { line.textContent = "The file " + info.file + " could not be downloaded. Check your internet connection, then load this page again."; }
      else if (name === "failed") {
        line.textContent = info.message === "network" ? "Python could not be downloaded. Check your internet connection, then load this page again."
          : info.message === "old" ? "This browser is too old to run Python. Please update it, or use another browser."
            : info.message === "memory" ? "This device does not have enough free memory for Python. Close other tabs, or use a computer." : "Python could not start in this browser. Try another browser.";
      }
    };
    ed.forget = function () { cells.forEach(function (c) { if (c.ran) { c.ran = false; c.count.textContent = "Not run"; } }); };

    /* --- Phones: the button bar floats above the keyboard while typing, and at the bottom of the screen while code runs, so Stop is always there --- */
    var spacer = null, busyTimer = null, longRun = false, active = null;
    function typing() { return !!active && document.activeElement === active.area && kit.keyboardOpen(); }
    function placeBar() { var vv = window.visualViewport; if (vv && spacer) { tools.style.top = Math.max(0, vv.offsetTop + vv.height - tools.offsetHeight) + "px"; } }
    function floatBar() {
      var want = kit.PHONE.matches && !!window.visualViewport && (typing() || longRun) && !!root.offsetParent;
      if (want && !spacer) {
        spacer = el("div", "pc-toolbar-spacer");
        spacer.style.height = (tools.offsetHeight + 8) + "px";
        tools.parentNode.insertBefore(spacer, tools);
        tools.classList.add("pc-toolbar--float");
      } else if (!want && spacer) {
        spacer.remove(); spacer = null;
        tools.classList.remove("pc-toolbar--float");
        tools.style.top = "";
      }
      placeBar();
    }
    tools.addEventListener("mousedown", function (e) { if (spacer) { e.preventDefault(); } });   // a tap must not close the keyboard before it lands
    if (window.visualViewport) {
      window.visualViewport.addEventListener("resize", floatBar);
      window.visualViewport.addEventListener("scroll", placeBar);
    }
    function keepCaretVisible(smooth) {
      if (!kit.PHONE.matches || !typing()) { return; }
      var a = active.area, cs = getComputedStyle(a), lh = parseFloat(cs.lineHeight) || 24, row = a.value.slice(0, a.selectionStart).split("\n").length - 1;
      var top = a.getBoundingClientRect().top + (parseFloat(cs.paddingTop) || 0) + row * lh;
      var y = kit.scrollFor({ top: top - lh, bottom: top + 2 * lh, height: 3 * lh }, spacer ? tools.offsetHeight + 8 : 0);
      if (y !== null) { window.scrollTo({ top: y, behavior: smooth && !kit.REDUCE ? "smooth" : "auto" }); }
    }

    /* --- One cell --- */
    function makeCell(code, k) {
      var c = { n: k + 1, ran: false, errorLine: 0 }, box = el("section", "dp-cell"), top = el("div", "dp-cell-top");
      box.setAttribute("aria-label", "Cell " + c.n);
      c.count = el("span", "dp-count", "Not run");
      c.go = button("quiz-button dp-run" + (k === 0 ? " py-run" : ""), "▶ Run");
      c.go.setAttribute("aria-label", "Run cell " + c.n);
      top.appendChild(el("strong", "", "Cell " + c.n)); top.appendChild(c.count); top.appendChild(c.go);
      var panel = el("div", "ce-panel py-panel pc-panel dp-panel"), gutter = el("pre", "ce-gutter"), wrap = el("div", "ce-codewrap"), pre = el("pre", "ce-highlight"), area = el("textarea", "ce-area");
      c.area = area;
      gutter.setAttribute("aria-hidden", "true"); pre.setAttribute("aria-hidden", "true");
      area.setAttribute("aria-label", "Python code, cell " + c.n);
      ["autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, "off"); });
      area.setAttribute("spellcheck", "false"); area.setAttribute("wrap", "off");
      wrap.appendChild(pre); wrap.appendChild(area); panel.appendChild(gutter); panel.appendChild(wrap);
      c.out = el("div", "dp-out");
      c.out.hidden = true;
      box.appendChild(top); box.appendChild(panel); box.appendChild(c.out);
      list.appendChild(box);
      c.box = box;

      c.paint = function () {
        var lines = area.value.split("\n").length, nums = [], i;
        for (i = 1; i <= lines; i++) { nums.push(i === c.errorLine ? "<span class=\"py-errline\">" + i + "</span>" : String(i)); }
        pre.innerHTML = Help.colour(area.value) + "\n";
        gutter.innerHTML = nums.join("\n");
        panel.style.setProperty("--dp-lines", Math.max(2, lines));
        pre.scrollLeft = area.scrollLeft;
      };
      c.clear = function () {
        c.out.querySelectorAll(".dp-chart img").forEach(function (i) { URL.revokeObjectURL(i.src); });
        c.out.querySelectorAll(".dp-file a").forEach(function (a) { URL.revokeObjectURL(a.href); });
        c.out.textContent = ""; c.out.hidden = true; c.text = null; c.drew = false; c.errorLine = 0; c.paint();
      };
      function typeText(text) {
        var done = false;
        try { done = document.execCommand("insertText", false, text); } catch (e) { done = false; }
        if (!done) { area.setRangeText(text, area.selectionStart, area.selectionEnd, "end"); area.dispatchEvent(new Event("input", { bubbles: true })); }
      }
      var escaped = false;
      area.addEventListener("keydown", function (e) {
        if ((e.ctrlKey || e.metaKey || e.shiftKey) && e.key === "Enter") { e.preventDefault(); if (!busyWith) { runOne(c); } return; }
        if (e.key === "Escape") { escaped = true; return; }
        if (e.key === "Tab" && !e.ctrlKey && !e.altKey && !e.metaKey) {
          if (escaped) { escaped = false; return; }
          e.preventDefault();
          if (!e.shiftKey) { typeText("    "); return; }
          var from = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1, gap = /^ {0,4}/.exec(area.value.slice(from))[0].length, at = area.selectionStart;
          if (gap) { area.setSelectionRange(from, from + gap); typeText(""); area.setSelectionRange(Math.max(from, at - gap), Math.max(from, at - gap)); }
          return;
        }
        if (e.key === "Enter" && !e.altKey && !e.isComposing) {
          var before = area.value.slice(area.value.lastIndexOf("\n", area.selectionStart - 1) + 1, area.selectionStart), indent = /^[ \t]*/.exec(before)[0];
          e.preventDefault();
          typeText("\n" + indent + (/:\s*(#.*)?$/.test(before) ? "    " : ""));
          return;
        }
        escaped = false;
      });
      area.addEventListener("scroll", function () { pre.scrollLeft = area.scrollLeft; pre.scrollTop = area.scrollTop; });
      area.addEventListener("input", function () {
        c.errorLine = 0; c.paint(); keep(false); runNext(true);
        if (c.ran) { c.ran = false; c.count.textContent = "Changed"; }
        if (undoBtn && !undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; }
        requestAnimationFrame(function () { keepCaretVisible(false); });
      });
      area.addEventListener("focus", function () {
        active = c;
        thisBtn.textContent = "▶ Cell " + c.n;
        thisBtn.setAttribute("aria-label", "Run cell " + c.n);
        setTimeout(floatBar, 400);
        kit.waitForSettle(function () { floatBar(); keepCaretVisible(true); });
      });
      area.addEventListener("blur", function () { escaped = false; setTimeout(floatBar, 0); });
      c.go.addEventListener("click", function () { if (c.running) { stop(); } else { runOne(c); } });
      area.value = code;
      c.paint();
      return c;
    }
    thisBtn.addEventListener("click", function () { if (active) { runOne(active); } });

    function text() { return join(cells.map(function (c) { return c.area.value; })); }
    function keep(now) { if (isTask) { kit.progress.code[opts.taskId] = text(); kit.saveProgress(!now); } }
    function setCode(code) {
      if (busy) { stop(); }
      list.textContent = "";
      active = null;
      cells = split(code).map(makeCell);
      allBtn.hidden = cells.length === 1 && !isTask;
      if (owner === ed) { owner = null; }
      runNext(true);
      keep(true);
    }
    function runNext(on) {   // orange marks Run as the next button while the code has changed since it last ran
      var first = isTask ? allBtn : cells.length > 1 ? allBtn : null;
      if (!first || !isTask || on === first.hasAttribute("data-runfirst")) { return; }
      if (on) { first.setAttribute("data-runfirst", ""); } else { first.removeAttribute("data-runfirst"); }
      kit.refreshNext();
    }

    /* --- Running --- */
    function setBusy(on) {
      busy = on;
      busyWith = on ? ed : null;
      editors.forEach(function (x) { x.lock(on); });
      stopBtn.disabled = !on;
      clearTimeout(busyTimer);
      if (on) { busyTimer = setTimeout(function () { longRun = true; floatBar(); }, 700); } else { longRun = false; floatBar(); }
    }
    ed.lock = function (on) {
      [allBtn, thisBtn, againBtn, submitBtn, resetBtn, undoBtn].forEach(function (b) { if (b) { b.disabled = on; } });
      cells.forEach(function (c) { c.go.disabled = on && !c.running; });
    };
    function stop() {
      if (!busy) { return; }
      if (giveUp) { giveUp(); } else { Py.stop(); }   // still waiting for Python: only the waiting ends, not the start of Python
    }
    stopBtn.addEventListener("click", stop);
    // Resolves true when Python is ready for this editor, false after Stop or if Python cannot start
    function prepare(fresh) {
      var code = text(), quit = new Promise(function (done) { giveUp = function () { done(false); }; });
      start();
      var more = ["pandas", "matplotlib", "scipy"].filter(function (p) { return new RegExp("\\b" + p + "\\b").test(code) && packages.indexOf(p) < 0; });   // the learner's own code may need more
      if (more.length) { packages = packages.concat(more); Py.change(packages).catch(function () { /* said above */ }); }
      if (!ready) { say("Your code runs as soon as Python is ready."); }
      var go = (filesReady || Promise.reject(new Error("file"))).then(function () { return Py.load(); }).then(function () {
        return fresh || owner !== ed ? take(ed) : null;
      }).then(function () { return true; }, function () { return false; });
      return Promise.race([go, quit]).then(function (ok) { giveUp = null; say(""); return ok; });
    }
    function showRunning(c, on) {
      c.running = on;
      c.go.textContent = on ? "■ Stop" : "▶ Run";
      c.go.setAttribute("aria-label", (on ? "Stop cell " : "Run cell ") + c.n);
      c.go.disabled = busy && !on;
    }
    // A chart as a picture, with words for a screen reader and a link that saves it. chart: { png, alt, width } from js/data-worker.js
    function drawChart(chart) {
      var fig = el("figure", "dp-chart"), im = el("img"), save = el("a", "", "Save this chart"), size = new DataView(chart.png.buffer, chart.png.byteOffset);
      im.src = save.href = URL.createObjectURL(new Blob([chart.png], { type: "image/png" }));
      im.alt = chart.alt;
      im.width = size.getUint32(16); im.height = size.getUint32(20);   // from the PNG itself: the page keeps the place before the picture shows
      im.style.width = chart.width + "px";
      save.download = "chart.png";
      fig.appendChild(im); fig.appendChild(save);
      return fig;
    }
    function runCell(c) {   // resolves the engine's answer
      c.clear();
      c.count.textContent = "Running";
      showRunning(c, true);
      return Py.run(c.n, c.area.value, function (t) {
        if (t.type === "file") {   // report.txt: a link that saves it on this device
          var row = el("p", "dp-file", "Your code saved " + t.name + ". "), get = el("a", "", "Download it");
          get.href = URL.createObjectURL(new Blob([t.data]));
          get.download = t.name.split("/").pop();
          get.setAttribute("aria-label", "Download " + t.name);
          row.appendChild(get); c.out.appendChild(row); c.out.hidden = false; c.text = null; c.drew = true;
          return;
        }
        if (t.png) { c.out.appendChild(drawChart(t)); c.out.hidden = false; c.text = null; c.drew = true; return; }   // text after a chart goes below it
        if (!c.text) { c.text = el("pre", "dp-text"); c.out.appendChild(c.text); c.out.hidden = false; }
        c.text.textContent += t;
        c.text.classList.toggle("dp-cols", (c.text.textContent.match(/^.{0,100}\S {2,}\S.{0,100}$/gm) || []).length > 1);   // columns, as info() prints them
      }).then(function (r) { return r; }, function () { return { ended: "stop" }; }).then(function (r) {
        showRunning(c, false);
        c.ran = !r.ended && !r.broken;
        c.count.textContent = !c.ran ? "Not run" : r.error ? "Error" : "Done";
        if (!c.ran) {
          c.out.appendChild(el("p", "dp-ended", r.ended === "time" ? "This cell ran for 30 seconds, so it was stopped. Look for a loop that never ends."
            : r.broken ? "Python ran out of memory and had to start again." : "You stopped this cell. Python starts again, so run your cells from the top."));
        } else if (r.error) {
          c.out.appendChild(Py.errorBox(r.error, c.n));
          if (r.error.cell === c.n) { c.errorLine = r.error.line; c.paint(); }
        } else if (r.value) { c.out.appendChild(r.value.kind === "table" ? Py.table(r.value) : el("pre", "dp-text dp-value", r.value.text)); }
        else if (!c.text && !c.drew) { c.out.appendChild(el("p", "dp-quiet", "Done. This cell has nothing to show.")); }
        c.out.hidden = false;
        r.fine = c.ran && !r.error;
        return r;
      });
    }
    function closeKeyboard() { var was = kit.keyboardOpen(); return kit.closeKeyboard() || was; }
    function runOne(c) {
      if (busyWith) { return; }
      var wait = closeKeyboard();
      setBusy(true);
      prepare(false).then(function (ok) { return ok ? runCell(c) : null; }).then(function (r) {
        setBusy(false);
        if (cells.every(function (x) { return x.ran; })) { runNext(false); }
        if (r) { kit.reveal(c.out, wait); }
      });
    }
    // Runs every cell with no old variables. Stops at the first cell that does not work. Resolves { fine, cell, answer }
    function runEvery() {
      cells.forEach(function (c) { c.clear(); c.count.textContent = "Not run"; c.ran = false; });
      return cells.reduce(function (p, c) {
        return p.then(function (sofar) { return !sofar.fine ? sofar : runCell(c).then(function (r) { return { fine: r.fine, cell: c, answer: r }; }); });
      }, Promise.resolve({ fine: true, cell: cells[0], answer: {} }));
    }
    allBtn.addEventListener("click", function () {
      if (busyWith) { return; }
      var wait = closeKeyboard();
      setBusy(true);
      prepare(true).then(function (ok) { return ok ? runEvery() : null; }).then(function (r) {
        setBusy(false);
        if (!r) { return; }
        runNext(false);
        say(r.fine ? cells.length === 1 ? "" : "All " + cells.length + " cells ran." : "Cell " + r.cell.n + " did not finish, so the cells below it did not run.", !r.fine);
        kit.reveal(r.fine ? cells[0].out : r.cell.out, wait);
      });
    });
    againBtn.addEventListener("click", function () {
      if (busyWith) { return; }
      setBusy(true);
      prepare(true).then(function (ok) {
        setBusy(false);
        if (!ok) { return; }
        cells.forEach(function (c) { c.clear(); c.count.textContent = "Not run"; c.ran = false; });
        say("Python has forgotten every variable. Run your cells from the top.");
      });
    });

    /* --- Submit, Reset, Save, Open --- */
    if (isTask) {
      var items = mount.parentNode.querySelectorAll("[data-pc-check]");
      submitBtn.addEventListener("click", function () {
        if (busyWith) { return; }
        var checks = task.checks || [], wait = closeKeyboard(), ran = null;
        setBusy(true);
        prepare(true).then(function (ok) { return ok ? runEvery() : null; }).then(function (r) {
          ran = r;
          return r && r.fine ? Py.check(cells.map(function (c) { return c.area.value; }), checks.map(function (c) { return c.type === "py" ? c.test : "True"; })) : null;
        }).then(function (answer) { return answer; }, function () { return null; }).then(function (answer) {
          setBusy(false);
          if (!ran || ran.answer.ended === "stop" || answer && answer.ended) { say("Stopped before the checks were finished. Click Submit to try again."); return; }
          runNext(false);
          var code = bare(text()), passed = true;
          items.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); var old = li.querySelector(".pc-check-msg"); if (old) { old.remove(); } });
          checks.forEach(function (c, k) {
            var ok = c.type === "runs" ? ran.fine : c.type === "py" ? !!(answer && answer.tests && answer.tests[k])
              : new RegExp(c.pattern, "m").test(code) === (c.type === "code_has");
            passed = passed && ok;
            if (!items[k]) { return; }
            items[k].classList.add(ok ? "is-pass" : "is-fail");
            if (!ok) { var note = el("span", "pc-check-msg"); note.innerHTML = c.fail; items[k].appendChild(note); }   // our own text, with <code> tags
          });
          result.hidden = false;
          result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
          result.innerHTML = passed ? "<p><strong>Great work!</strong> Your code passed every check.</p>"
            : "<p><strong>Not yet.</strong> " + (ran.fine ? "" : "Cell " + ran.cell.n + " did not finish. Read the message under it. ") + "Read the red notes in the list above, change your code, then click Submit again.</p>";
          say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
          if (passed && opts.onPass) { opts.onPass(); }
          var scroll = function () { if (passed) { kit.revealFinish(result); } else { kit.reveal(result, false); } };
          if (wait) { kit.waitForSettle(scroll); } else { scroll(); }
        });
      });
      resetBtn.addEventListener("click", function () {
        beforeReset = text();
        setCode(task.starter);
        undoBtn.hidden = false;
        say("The starter code is back. Click Undo reset to get your own code back.");
      });
      undoBtn.addEventListener("click", function () {
        if (beforeReset === null) { return; }
        setCode(beforeReset);
        beforeReset = null;
        undoBtn.hidden = true;
        say("Your code is back.");
      });
      saveBtn.addEventListener("click", function () { kit.download(opts.fileName, text() + "\n"); say("Saved as " + opts.fileName + " in your downloads. Click Open a file to open it again."); });
      fileInput.addEventListener("change", function () {
        var file = fileInput.files && fileInput.files[0], reader = new FileReader();
        fileInput.value = "";
        if (!file) { return; }
        if (file.size > 200 * 1024) { say("That file is too big. Choose a program smaller than 200 KB.", true); return; }
        reader.onload = function () { setCode(String(reader.result)); say("Opened “" + file.name + "”."); };
        reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
        reader.readAsText(file);
      });
      var taskBox = mount.closest("[data-pc-task]");
      if (taskBox) { taskBox.wdPage = { get: text, set: setCode, solve: setCode }; }   // the help ladder: "Copy it into my editor" and "Undo copy"
    }

    /* --- Full screen (tablets and larger), as in the other courses --- */
    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", String(on));
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && document.fullscreenElement) { document.exitFullscreen().catch(function () { /* already closed */ }); }
    });
    document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    document.addEventListener("click", function () { setTimeout(function () { if (busy && !root.offsetParent && !root.closest(".hc-full")) { stop(); } }, 0); });   // Back and Continue: hidden code must not run on

    editors.push(ed);
    setCode(opts.code);
    ed.tell(last.name, last.info);
    if (busyWith) { ed.lock(true); }
    start();
    if (isTask && task.starter !== opts.code) { say("Your saved code is back from last time."); }
    return { focus: function (quiet) { cells[0].area.focus(quiet ? { preventScroll: true } : undefined); } };
  }

  G.DataCourse = { colour: Help.colour, editor: makeEditor };
}(window));
