/* C++ courses (cpp-course, cpp-course-2 and cpp-course-3): the editor inside the lessons, and Submit. window.CppCourse.
   js/py-course.js is the lesson player. It calls CppCourse.editor() for each example (Try it) and each task, and CppCourse.colour() for code.
   js/cpp-run.js compiles and runs (a real compiler in the visitor's browser), js/cpp-help.js explains errors. Code is never uploaded.
   The page looks the same as in the Python courses: the same .py-*, .ce-* and .pc-* styles, plus the .cpp-* ones of the C++ Editor.

   Parts of this file:
   1. Small helpers
   2. Getting the compiler ready, once for the whole page, while the learner reads
   3. The editor: what is on the page
   4. The code box
   5. Output, typing box, errors, tips and files
   6. Compiling and running: one program at a time on the page
   7. Submit: compile once, then run once for each test
   8. Buttons and start-up

   A task ("type": "code" in the lesson file) can have:
     "inputs" and "checks"   one test run, or
     "tests": [{ name, kind, inputs, vfiles, checks }]   one run for each test, with "checks" for the code itself (code_has, code_lacks)
     "vfiles": { "scores.txt": [lines] }   files that are there at the start of every run
   Checks: output_has, output_lacks, output_lines, file_has, code_has, code_lacks (runChecks in js/py-course.js). Comments do not count as code. */
(function (G) {
  "use strict";
  var Run = G.CppRun, Help = G.CppHelp;
  if (!Run || !Help) { return; }

  var LIMIT = 8000;         // Submit: milliseconds of running for one test
  var LIMIT_AFTER = 3000;   // the same, once a test has run out of time: the next ones are likely to do so too
  var LONG_RUN = 10000;     // Run: milliseconds before the "still running" note
  var MAX_OUTPUT = 100000;  // characters kept in the output box
  var MAX_UPLOAD = 500 * 1024;
  var OLD = "C++ cannot run in this browser, because it is too old. Use Chrome or Edge 137, Firefox 131, Safari 18.4, or a newer version of one of these.";

  /* ---------- 1. Small helpers ---------- */
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined && text !== null) { e.textContent = text; }
    return e;
  }
  function button(cls, text) { var b = el("button", cls, text); b.type = "button"; return b; }
  function asText(data) { return typeof data === "string" ? data : new TextDecoder().decode(data); }
  function saveFile(name, data, type) {
    var url = URL.createObjectURL(new Blob([data], { type: type || "text/plain" })), a = el("a");
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }
  // The address of the C++ Editor with this code in it (tools/cpp-editor.html reads #code=p<base64url of the text>)
  function toolLink(code, name) {
    var bin = "";
    new TextEncoder().encode(code).forEach(function (b) { bin += String.fromCharCode(b); });
    return "../tools/cpp-editor.html#code=p" + btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "") + "&name=" + encodeURIComponent(name);
  }

  /* ---------- 2. Getting the compiler ready ---------- */
  var supported = Run.supported();
  var isReady = false, asked = false, loadState = null;   // loadState: { text, part, total }, or null when there is nothing to show
  var watchers = [];                                      // every editor on the page: called when loadState changes
  function tell(state) { loadState = state; watchers.forEach(function (fn) { fn(); }); }
  function onState(s) {
    function mb(n) { return Math.round(n / 1e6); }
    if (s.state === "download") { tell({ text: "Getting C++ ready: " + mb(s.loaded) + " of " + mb(s.total) + " MB. You only wait for this once.", part: s.loaded, total: s.total }); }
    else if (s.state === "starting") { tell({ text: "Starting C++…" }); }
    else if (s.state === "ready") { isReady = true; tell(null); }
  }
  // Safe to call again: after a failure it tries again.
  function getReady() {
    var first = !asked;
    asked = true;
    if (!isReady && !loadState) { tell({ text: "Getting C++ ready…" }); }
    return Run.load(first ? onState : undefined).then(function () { isReady = true; tell(null); }, function (error) { isReady = false; tell(null); throw error; });
  }
  // A lesson page fetches the compiler once the page is quiet, so the first Run is quick. Not on mobile data or with Data Saver on (36 MB),
  // and not on notes pages: there it waits for the first Run.
  var net = navigator.connection;
  if (supported && document.querySelector("[data-pc-lesson]") && !(net && (net.saveData || net.type === "cellular"))) {
    var idle = window.requestIdleCallback || function (fn) { return setTimeout(fn, 2500); };
    window.addEventListener("load", function () { idle(function () { getReady().catch(function () { /* Run tries again */ }); }); });
  }

  var current = null;                  // the job running now, on any editor of the page: { stop() }
  var compiling = Promise.resolve();   // the compiler takes one program at a time
  function stop() { if (current) { current.stop(); } }

  /* ---------- 3. The editor ---------- */
  var count = 0;
  // opts: { code, vfiles } for an example, and { code, task, taskId, fileName, onPass } for a task. kit: helpers from js/py-course.js.
  function Editor(mount, opts, kit) {
    var n = ++count, task = opts.task || null;
    var root = el("div", "ce py cpp pc-editor" + (task ? " pc-editor--task" : ""));

    var panel = el("div", "ce-panel py-panel pc-panel");
    var gutter = el("pre", "ce-gutter");
    gutter.setAttribute("aria-hidden", "true");
    var wrap = el("div", "ce-codewrap");
    var pre = el("pre", "ce-highlight");
    pre.setAttribute("aria-hidden", "true");
    var area = el("textarea", "ce-area");
    area.setAttribute("aria-label", task ? "Your C++ code" : "Example C++ code");
    area.setAttribute("wrap", "off");
    area.setAttribute("spellcheck", "false");
    ["autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, "off"); });
    wrap.appendChild(pre);
    wrap.appendChild(area);
    panel.appendChild(gutter);
    panel.appendChild(wrap);
    root.appendChild(panel);

    var bar = el("div", "pc-toolbar");
    var runBtn = button("quiz-button py-run", "▶ Run");
    var stopBtn = button("quiz-button pdf-secondary", "■ Stop");
    stopBtn.hidden = true;
    bar.appendChild(runBtn);
    bar.appendChild(stopBtn);
    var submitBtn, saveBtn, fileInput, resetBtn, undoBtn, result;
    if (task) {
      submitBtn = button("quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");   // gold while it is the next button to press
      saveBtn = button("quiz-button pdf-secondary", "Save");
      saveBtn.title = "Save your program as a .cpp file on this device";
      fileInput = el("input", "visually-hidden py-fileinput");
      fileInput.type = "file";
      fileInput.id = "cpp-file-" + n;
      fileInput.accept = ".cpp,.cc,.cxx,.txt,text/plain";
      var upLabel = el("label", "quiz-button pdf-secondary py-open", "Upload");
      upLabel.htmlFor = fileInput.id;
      upLabel.title = "Open a .cpp file from this device";
      [submitBtn, saveBtn, fileInput, upLabel].forEach(function (b) { bar.appendChild(b); });
    }
    root.appendChild(bar);

    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");
    root.appendChild(status);
    var loadBox = el("div", "cpp-load");
    loadBox.hidden = true;
    var loadText = el("span", "cpp-load-text");
    var loadBar = el("progress", "cpp-load-bar");
    loadBar.setAttribute("aria-label", "Getting C++ ready");
    loadBox.appendChild(loadText);
    loadBox.appendChild(loadBar);
    root.appendChild(loadBox);
    if (!kit.COARSE) { root.appendChild(el("p", "ce-keynote pc-keynote", "Tab adds two spaces. To move to the next button instead, press Esc, then Tab.")); }

    var startFiles = opts.vfiles || (task && task.vfiles) || {};
    if (task) {
      var row = el("p", "pc-reset-row");
      if (!Object.keys(startFiles).length) {   // the tool cannot be given files by a link
        var toolA = el("a", "cpp-toollink", "Open in C++ Editor");
        toolA.target = "_blank";
        toolA.rel = "noopener";
        toolA.appendChild(el("span", "visually-hidden", " (opens in a new tab)"));
        var fresh = function () { toolA.href = toolLink(area.value, opts.fileName); };   // always the code as it is now
        ["pointerdown", "focus", "click"].forEach(function (e) { toolA.addEventListener(e, fresh); });
        toolA.href = toolLink(opts.code, opts.fileName);
        row.appendChild(toolA);
      }
      resetBtn = button("py-linkbtn", "Reset code");
      undoBtn = button("py-linkbtn", "Undo reset");
      undoBtn.hidden = true;
      row.appendChild(resetBtn);
      row.appendChild(undoBtn);
      root.appendChild(row);
    }

    var outWrap = el("div", "pc-outputs"), outCol = el("div", "pc-outcol");
    var outLabel = el("h3", "pc-label", "Output");
    outLabel.id = "cpp-out-" + n;
    var consoleBox = el("div", "py-console pc-console");
    consoleBox.setAttribute("role", "log");
    consoleBox.setAttribute("aria-labelledby", outLabel.id);
    consoleBox.tabIndex = 0;
    var help = el("div", "py-help pc-help");
    help.hidden = true;
    help.appendChild(el("h3", "py-help-title", "What does this error mean?"));
    var helpText = el("div"), full = el("details", "cpp-fullmsg"), fullText = el("pre");
    full.appendChild(el("summary", null, "Show the full message"));
    fullText.tabIndex = 0;
    full.appendChild(fullText);
    var gotoBtn = button("quiz-button pdf-secondary py-goto");
    help.appendChild(helpText);
    help.appendChild(full);
    help.appendChild(gotoBtn);
    var tips = el("div", "cpp-tips");
    tips.hidden = true;
    [outLabel, consoleBox, help, tips].forEach(function (e) { outCol.appendChild(e); });
    outWrap.appendChild(outCol);
    root.appendChild(outWrap);

    var filesBox = el("div", "pc-files"), filesList = el("div", "pc-files-list");
    filesBox.appendChild(el("h3", "pc-label", "Files"));
    filesBox.appendChild(el("p", "cpp-files-note", "Every run starts with the files as they were given."));
    filesBox.appendChild(filesList);
    root.appendChild(filesBox);

    if (task) {
      result = el("div", "pc-result");
      result.hidden = true;
      result.tabIndex = -1;
      root.appendChild(result);
    }
    mount.appendChild(root);

    function say(text, bad) { status.textContent = text; status.classList.toggle("ce-bad", !!bad); }

    /* ---------- 4. The code box ---------- */
    var errorLine = 0;
    function sync() { pre.scrollTop = area.scrollTop; pre.scrollLeft = area.scrollLeft; gutter.scrollTop = area.scrollTop; }
    function paint() {
      pre.innerHTML = Help.colour(area.value) + "\n";
      var lines = area.value.split("\n").length, nums = [];
      for (var i = 1; i <= lines; i++) { nums.push(i === errorLine ? "<span class=\"py-errline\">" + i + "</span>" : String(i)); }
      gutter.innerHTML = nums.join("\n");
      root.style.setProperty("--pc-lines", Math.max(6, Math.min(18, lines + 1)));   // the box grows with the code, from 6 to 18 lines
      sync();
    }
    function setCode(code) {
      area.value = code;
      errorLine = 0;
      area.scrollTop = 0;
      paint();
      if (task) { kit.progress.code[opts.taskId] = code; kit.saveProgress(); }
    }
    function goToLine(line) {
      var lines = area.value.split("\n"), start = 0;
      line = Math.max(1, Math.min(line, lines.length));
      for (var i = 0; i < line - 1; i++) { start += lines[i].length + 1; }
      area.focus();
      area.setSelectionRange(start, start + lines[line - 1].length);
      area.scrollTop = Math.max(0, (line - 3) * (parseFloat(getComputedStyle(area).lineHeight) || 20));
      sync();
    }
    Help.typing(area, function () { run(); });
    area.addEventListener("scroll", sync);
    area.addEventListener("input", function () {
      errorLine = 0;
      paint();
      if (task) {
        kit.progress.code[opts.taskId] = area.value;
        kit.saveProgress(true);
        undoBtn.hidden = true;
        beforeReset = null;
      }
    });

    /* Phones: while the code box is being typed in, the keyboard covers the buttons. They then float just above the keyboard (as in the
       Python lessons). Tapping them must not take focus from the code box, as that would move them before the tap lands. */
    var spacer = null;
    function placeBar() { var v = window.visualViewport; if (v && spacer) { bar.style.top = Math.max(0, v.offsetTop + v.height - bar.offsetHeight) + "px"; } }
    function floatBar() {
      if (spacer || !kit.PHONE.matches || !window.visualViewport || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      spacer = el("div", "pc-toolbar-spacer");
      spacer.style.height = (bar.offsetHeight + 8) + "px";
      root.insertBefore(spacer, bar);
      bar.classList.add("pc-toolbar--float");
      placeBar();
    }
    function landBar() {
      if (!spacer) { return; }
      spacer.remove();
      spacer = null;
      bar.classList.remove("pc-toolbar--float");
      bar.style.top = "";
    }
    function keepCaret(smooth) {   // keeps the line being typed above the keyboard and the floating buttons
      if (!kit.PHONE.matches || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      var cs = getComputedStyle(area), lh = parseFloat(cs.lineHeight) || 20;
      var at = area.getBoundingClientRect().top + (parseFloat(cs.paddingTop) || 0) + (area.value.slice(0, area.selectionStart).split("\n").length - 1) * lh - area.scrollTop;
      var y = kit.scrollFor({ top: at - lh, bottom: at + 2 * lh, height: 3 * lh }, spacer ? bar.offsetHeight + 8 : 0);
      if (y !== null) { window.scrollTo({ top: y, behavior: smooth && !kit.REDUCE ? "smooth" : "auto" }); }
    }
    area.addEventListener("focus", function () { setTimeout(floatBar, 400); kit.waitForSettle(function () { floatBar(); keepCaret(true); }); });
    area.addEventListener("input", function () { requestAnimationFrame(function () { keepCaret(false); }); });
    area.addEventListener("blur", landBar);
    bar.addEventListener("mousedown", function (e) { if (spacer) { e.preventDefault(); } });
    if (window.visualViewport) {
      window.visualViewport.addEventListener("resize", function () {
        if (spacer && (document.activeElement !== area || !kit.keyboardOpen())) { landBar(); }
        else if (spacer) { placeBar(); }
        else if (document.activeElement === area) { floatBar(); }
      });
      window.visualViewport.addEventListener("scroll", placeBar);
    }

    /* ---------- 5. Output, typing box, errors, tips and files ---------- */
    var pending = [], queued = false, note = null, noteTimer = null;
    function flush() {
      queued = false;
      var box = consoleBox.querySelector(".py-inwrap");
      pending.forEach(function (p) { consoleBox.insertBefore(p[1] ? el("span", "cpp-err", p[0]) : document.createTextNode(p[0]), box); });
      pending = [];
      var extra = consoleBox.textContent.length - MAX_OUTPUT;
      while (extra > 0 && consoleBox.firstChild && consoleBox.firstChild !== box) {   // an endless loop that prints
        var first = consoleBox.firstChild, size = first.textContent.length;
        if (size > extra) { first.textContent = first.textContent.slice(extra); } else { first.remove(); }
        extra -= size;
      }
      consoleBox.scrollTop = consoleBox.scrollHeight;
    }
    function write(text, isError) {
      var last = pending[pending.length - 1];
      if (last && last[1] === !!isError) { last[0] += text; } else { pending.push([text, !!isError]); }
      if (!queued) { queued = true; requestAnimationFrame(flush); }
    }
    function newLine() { flush(); if (consoleBox.textContent && !/\n$/.test(consoleBox.textContent)) { write("\n"); flush(); } }

    // "Compiling…" in the output box, with a small turning ring and the seconds
    function showNote(text) {
      hideNote();
      var began = Date.now(), secs = el("span", "cpp-secs");
      note = el("span", "cpp-note");
      var ring = el("span", "cpp-spin");
      ring.setAttribute("aria-hidden", "true");
      secs.setAttribute("aria-hidden", "true");
      note.appendChild(ring);
      note.appendChild(el("span", "cpp-note-text", text));
      note.appendChild(secs);
      consoleBox.appendChild(note);
      noteTimer = setInterval(function () { var s = Math.floor((Date.now() - began) / 1000); if (s >= 2) { secs.textContent = " " + s + " s"; } }, 500);
    }
    function hideNote() { clearInterval(noteTimer); if (note) { note.remove(); note = null; } }

    var waiting = false;   // true while the program waits for a line
    function ask(answer) {
      flush();
      waiting = true;
      var label = el("label", "py-inwrap"), box = el("input", "py-in");
      box.type = "text";
      box.setAttribute("autocomplete", "off");
      box.setAttribute("autocapitalize", "off");
      box.setAttribute("spellcheck", "false");
      label.appendChild(el("span", "visually-hidden", "Type your answer, then press Enter"));
      label.appendChild(box);
      consoleBox.appendChild(label);
      say("Type your answer in the output box, then press Enter.");
      box.addEventListener("keydown", function (e) {
        if (e.key !== "Enter" || e.isComposing) { return; }
        e.preventDefault();
        var value = box.value;
        closeAsk();
        write(value + "\n");
        flush();
        say("Running…");
        answer(value);
      });
      var show = function () {   // above the phone keyboard, once it has finished opening
        kit.waitForSettle(function () { if (label.isConnected) { consoleBox.scrollTop = consoleBox.scrollHeight; kit.reveal(label); } });
      };
      box.addEventListener("focus", show);
      box.focus({ preventScroll: true });
      if (document.activeElement !== box) { show(); }
    }
    function closeAsk() { waiting = false; var b = consoleBox.querySelector(".py-inwrap"); if (b) { b.remove(); } }

    // info: { line, text, html, more } from js/cpp-help.js. log: the compiler's own words, if there are any
    function showError(info, log) {
      newLine();
      consoleBox.appendChild(el("span", "py-errtext", (info.line ? "Error on line " + info.line + ": " : "Error: ") + info.text + "\n"));
      consoleBox.scrollTop = consoleBox.scrollHeight;
      helpText.innerHTML = info.html + (!info.more ? "" : "<p><strong>Fix this one first.</strong> " + (info.more === 1 ?
        "There is 1 more error after it, and it may go away." : "There are " + info.more + " more errors after it, and some may go away.") + "</p>");
      full.hidden = !log;
      full.open = false;
      fullText.textContent = log || "";
      gotoBtn.hidden = !info.line;
      gotoBtn.textContent = info.line ? "Show me line " + info.line : "";
      gotoBtn.setAttribute("data-line", info.line || "");
      help.hidden = false;
      errorLine = info.line || 0;
      paint();
    }
    // Warnings: the program still runs, so they are shown calmly under the output
    function showTips(list) {
      tips.textContent = "";
      tips.hidden = !list.length;
      if (!list.length) { return; }
      tips.appendChild(el("h3", "py-help-title", list.length > 1 ? "Tips" : "Tip"));
      var ul = el("ul");
      list.forEach(function (t) {
        var li = el("li"), words = el("div");
        words.innerHTML = t.html;
        li.appendChild(words);
        if (t.line) {
          var b = button("quiz-button pdf-secondary py-goto", "Show me line " + t.line);
          b.addEventListener("click", function () { goToLine(t.line); });
          li.appendChild(b);
        }
        ul.appendChild(li);
      });
      tips.appendChild(ul);
    }

    function showFiles(now) {
      var names = Object.keys(now).sort();
      filesBox.hidden = !names.length && !Object.keys(startFiles).length;
      filesList.textContent = "";
      if (!names.length) { filesList.appendChild(el("p", "pc-files-none", "No files.")); }
      names.forEach(function (name) {
        var text = asText(now[name]), was = startFiles[name];
        var card = el("div", "pc-vfile"), head = el("div", "pc-files-head"), box = el("pre", "pc-code pc-vfile-text"), save = button("py-linkbtn", "Download");
        head.appendChild(el("p", "pc-file-label", name + (was === undefined ? " (new)" : was !== text ? " (changed)" : "") + (text ? "" : " (empty)")));
        save.setAttribute("aria-label", "Download " + name);
        save.addEventListener("click", function () { saveFile(name.split("/").pop(), now[name]); });
        head.appendChild(save);
        box.appendChild(el("code", null, text.length > 20000 ? text.slice(0, 20000) + "\n…" : text));
        card.appendChild(head);
        card.appendChild(box);
        filesList.appendChild(card);
      });
    }

    function showLoad() {
      loadBox.hidden = !loadState;
      if (!loadState) { return; }
      loadText.textContent = loadState.text + (job ? " Your program will run by itself." : "");
      if (loadState.total) { loadBar.max = loadState.total; loadBar.value = loadState.part; } else { loadBar.removeAttribute("value"); }
    }

    /* ---------- 6. Compiling and running ---------- */
    var job = null;   // this editor's job. A promise of an older job finds that "job" has changed, and does nothing
    function setRunning(on) {
      runBtn.hidden = on;
      stopBtn.hidden = !on;
      if (submitBtn) { submitBtn.disabled = on || !supported; }
      if (on && document.activeElement === runBtn) { stopBtn.focus(); }
      if (!on && document.activeElement === stopBtn) { runBtn.focus(); }
      showLoad();   // the words change while a program waits for the compiler
    }
    function end(me) {
      if (job !== me) { return; }
      job = null;
      if (current === me) { current = null; }
      clearInterval(me.timer);
      hideNote();
      flush();
      closeAsk();
      setRunning(false);
    }

    // Clears the output, compiles, and waits until the output is on the screen. Gives the compiled program, or null when it did not compile
    // or the learner pressed Stop (the page then already says so).
    function prepare(me) {
      var typing = kit.keyboardOpen();   // measured before the keyboard closes
      typing = kit.closeKeyboard() || typing;
      var code = me.code = area.value;
      pending = [];
      consoleBox.textContent = "";
      help.hidden = true;
      showTips([]);
      errorLine = 0;
      paint();
      showFiles(startFiles);
      if (result) { result.hidden = true; }
      setRunning(true);
      say(isReady ? "Compiling…" : "Getting C++ ready…");
      showNote(isReady ? "Compiling…" : "Getting C++ ready…");
      var shown = Promise.resolve(kit.reveal(outCol, typing));
      return getReady().then(function () {
        if (job !== me) { return null; }
        say("Compiling…");
        if (note.children[1].textContent !== "Compiling…") { showNote("Compiling…"); }
        var turn = compiling.then(function () { return job === me ? Run.compile(code) : null; });
        compiling = turn.catch(function () {});
        return turn.then(function (built) {
          return shown.then(function () {
            if (job !== me) { return null; }
            hideNote();
            if (built.ok) { showTips(Help.warnings(built, code) || []); return built; }
            var info = Help.forCompile(built, code) || { line: 0, text: "The program could not be compiled.", html: "" };
            end(me);
            showError(info, built.log);
            say("Your program did not run, because of an error" + (info.line ? " on line " + info.line : "") + ".", true);
            kit.reveal(help);
            me.broken = true;
            return null;
          });
        }, function () {
          if (job !== me) { return null; }
          isReady = false;   // the next Run starts a new compiler
          end(me);
          say("The compiler stopped. Your device may be low on memory. Close other tabs, then try again.", true);
          return null;
        });
      }, function () {
        if (job !== me) { return null; }
        end(me);
        say("C++ could not be loaded. Check your internet connection and try again.", true);
        return null;
      });
    }

    function begin() {
      stop();
      var me = { timer: null };
      me.stop = function () { end(me); Run.stop(); say("Program stopped."); };
      job = current = me;
      return me;
    }

    function run() {
      if (job || !supported) { return; }
      var me = begin();
      prepare(me).then(function (built) {
        if (!built || job !== me) { return; }
        say("Running…");
        var busy = 0;
        me.timer = setInterval(function () {
          busy += waiting ? 0 : 1000;
          if (busy >= LONG_RUN) { clearInterval(me.timer); say("Still running. If your program is stuck in a loop that never ends, click Stop."); }
        }, 1000);
        return Run.run(built.module, { ask: ask, write: write, files: startFiles }).then(function (r) {
          if (job !== me) { return; }
          end(me);
          showFiles(r.files);
          if (r.end === "crash") {
            var info = Help.forCrash(r.crash, me.code);
            showError(info);
            say("Your program stopped because of an error" + (info.line ? " on line " + info.line : "") + ".", true);
            kit.reveal(help);
          } else { say("Program finished." + (r.code ? " It returned the code " + r.code + "." : "")); }
        });
      });
    }

    /* ---------- 7. Submit ---------- */
    var rows = task ? mount.parentNode.querySelectorAll("[data-pc-test]") : [];
    var items = task ? mount.parentNode.querySelectorAll("[data-pc-check]") : [];
    function clearMarks() {
      items.forEach(function (li) {
        li.classList.remove("is-pass", "is-fail");
        li.querySelectorAll(".pc-check-msg, .pc-check-note").forEach(function (m) { m.remove(); });
      });
      rows.forEach(function (row) { markRow(row, null); });
    }
    function markRow(row, ok, message) {
      var box = row.querySelector(".pc-test-result"), cell = box.querySelector(".pc-cell");
      row.classList.remove("is-pass", "is-fail");
      cell.textContent = ok === null ? box.getAttribute("data-idle") : "";
      if (ok === null) { return; }
      row.classList.add(ok ? "is-pass" : "is-fail");
      cell.appendChild(el("strong", "pc-test-verdict", ok ? "✓ Pass" : "✗ Fail"));
      if (message) { cell.appendChild(el("span", "pc-check-msg", message)); }
    }
    function markItem(li, m) {
      if (!li) { return; }
      li.classList.add(m.ok ? "is-pass" : "is-fail");
      if (!m.ok) { li.appendChild(el("span", "pc-check-msg", m.message)); } else if (m.note) { li.appendChild(el("span", "pc-check-note", m.note)); }
    }
    function verdict(good, strong, text, problems) {
      result.className = "pc-result " + (good ? "is-pass" : "is-fail");
      result.textContent = "";
      var p = el("p");
      p.appendChild(el("strong", null, strong));
      p.appendChild(document.createTextNode(" " + text));
      result.appendChild(p);
      if (problems && problems.length) {
        var ul = el("ul", "pc-fail-list");
        problems.forEach(function (x) { var li = el("li"); li.appendChild(el("strong", null, x[0] + ": ")); li.appendChild(document.createTextNode(x[1])); ul.appendChild(li); });
        result.appendChild(ul);
      }
      result.hidden = false;
    }

    // Why a run could not be checked, in one or two sentences. "" when it ended by itself.
    function trouble(r, inputs, code) {
      if (r.end === "time") { return "Your program ran for too long, so it was stopped. It may have a loop that never ends. Does a line inside the loop change the variable in the condition?"; }
      if (r.end === "input") {
        return (inputs.length ? "Your program asked for more answers than this test types (" + inputs.join(", ") + "). Does it ask again after a good answer?"
          : "Your program waits for an answer to be typed, but this test types nothing. Does the task need input?");
      }
      if (r.end === "crash") { return "Your program stopped with an error: " + Help.forCrash(r.crash, code).text.replace(/\.?$/, "."); }
      return "";
    }

    function submit() {
      if (job || !supported) { return; }
      var me = begin(), tests = task.tests || [{ inputs: task.inputs, checks: task.checks }], many = !!task.tests, ends = [];
      clearMarks();
      prepare(me).then(function (built) {
        if (me.broken) { verdict(false, "Not checked yet.", "Your program has an error, so it could not be checked. Read the yellow box to fix it, then click Submit again."); }
        if (!built || job !== me) { return; }
        var limit = LIMIT, chain = Promise.resolve();
        tests.forEach(function (t, k) {
          chain = chain.then(function () {
            if (job !== me) { return null; }
            say(many ? "Checking your program: test " + (k + 1) + " of " + tests.length + "…" : "Checking your program…");
            if (many) { newLine(); write("--- Test " + (k + 1) + ": " + t.name + " ---\n"); }
            return Run.run(built.module, { inputs: t.inputs || [], echo: write, write: write, files: t.vfiles || startFiles, limit: limit }).then(function (r) {
              ends[k] = r;
              if (r.end === "time") { limit = LIMIT_AFTER; }
            });
          });
        });
        return chain.then(function () {
          if (job !== me) { return; }   // Stop was clicked
          end(me);
          mark(me.code, tests, ends, many);
        });
      });
    }

    function mark(code, tests, ends, many) {
      var plain = Help.plain(code), problems = [], crashed = false;
      function look(checks, r) {
        var files = {};
        Object.keys(r.files || {}).forEach(function (k) { files[k] = asText(r.files[k]); });
        return kit.runChecks(checks || [], { output: r.out || "", log: [], files: files }, plain);
      }
      ends.forEach(function (r) {   // the first crash gets the yellow help box
        if (r.end === "crash" && !crashed) { crashed = true; showError(Help.forCrash(r.crash, code)); }
      });
      showFiles(ends[ends.length - 1].files);
      if (!many) {
        var why = trouble(ends[0], tests[0].inputs || [], code);
        if (why) {
          verdict(false, "Not checked yet.", why + (crashed ? " Read the yellow box to fix it, then click Submit again." : ""));
          say("Your program could not be checked.", true);
          kit.reveal(result);
          return;
        }
        look(task.checks, ends[0]).forEach(function (m, k) { markItem(items[k], m); if (!m.ok) { problems.push(["", m.message]); } });
      } else {
        tests.forEach(function (t, k) {
          var message = trouble(ends[k], t.inputs || [], code);
          if (!message) { message = look(t.checks, ends[k]).filter(function (m) { return !m.ok; }).map(function (m) { return m.message; }).join(" "); }
          markRow(rows[k], !message, message);
          if (message) { problems.push([t.name, message]); }
        });
        look(task.checks, {}).forEach(function (m, k) { markItem(items[k], m); if (!m.ok) { problems.push(["Check", m.message]); } });
      }
      var passed = !problems.length;
      if (passed) { verdict(true, "Great work!", many ? "Your program passed all " + tests.length + " tests." : "Your program passed every check."); }
      else if (many) { verdict(false, "Not yet.", problems.length + (problems.length === 1 ? " test or check did" : " tests or checks did") + " not pass. Change your code, then click Submit again.", problems); }
      else { verdict(false, "Not yet.", "Read the red notes in the list above, change your code, then click Submit again."); }
      say(passed ? (many ? "Every test passed." : "Every check passed.") : "Some checks did not pass yet.", !passed);
      if (passed) { opts.onPass(); kit.resultThenContinue(result); } else { kit.reveal(result); }
    }

    /* ---------- 8. Buttons and start-up ---------- */
    var beforeReset = null;
    runBtn.addEventListener("click", run);
    stopBtn.addEventListener("click", stop);
    gotoBtn.addEventListener("click", function () { goToLine(Number(gotoBtn.getAttribute("data-line")) || 1); });
    if (task) {
      submitBtn.addEventListener("click", submit);
      resetBtn.addEventListener("click", function () {
        if (job) { stop(); }
        var mine = area.value;
        setCode(task.starter);
        beforeReset = mine;
        undoBtn.hidden = false;
        say("The starter code is back. Click Undo reset to get your own code back.");
      });
      undoBtn.addEventListener("click", function () {
        if (beforeReset === null) { return; }
        setCode(beforeReset);
        beforeReset = null;
        undoBtn.hidden = true;
        say("Your code is back.");
        area.focus();
      });
      saveBtn.addEventListener("click", function () {
        saveFile(opts.fileName, area.value.replace(/\n?$/, "\n"), "text/x-c++src");
        say("Saved as " + opts.fileName + " in your downloads.");
      });
      fileInput.addEventListener("change", function () {
        var file = fileInput.files && fileInput.files[0];
        fileInput.value = "";
        if (!file) { return; }
        if (file.size > MAX_UPLOAD) { say("That file is too big. Choose a .cpp file smaller than 500 KB.", true); return; }
        file.text().then(function (text) { setCode(text.replace(/\r\n?/g, "\n")); say("Opened “" + file.name + "”."); },
          function () { say("“" + file.name + "” could not be read.", true); });
      });
    }
    watchers.push(showLoad);
    showLoad();
    showFiles(startFiles);
    setCode(opts.code);
    if (!supported) { runBtn.disabled = true; if (submitBtn) { submitBtn.disabled = true; } say(OLD, true); }
    else if (task && task.starter !== opts.code) { say("Your saved code is back from last time."); }
    return { focus: function (quiet) { area.focus(quiet ? { preventScroll: true } : undefined); } };
  }

  G.CppCourse = { colour: Help.colour, editor: function (mount, opts, kit) { return Editor(mount, opts, kit); }, stop: stop };
}(window));
