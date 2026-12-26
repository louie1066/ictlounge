/* The BASIC course "Code Like It's 1982" (basic-course/ pages, built by generate.py from content/basic-course).
   The lesson player is js/py-course.js, the same as the other coding courses. This file gives it what is different for BASIC,
   as window.BasicCourse. Load order: js/basic-run.js (the language), js/basic-screen.js (the screen), this file, js/py-course.js.

   Parts of this file:
   1. Colours for BASIC code
   2. Running a program for Submit (no screen, no waiting), and the checks
   3. The editor. Two kinds:
      - the usual one: a code box, Run, and the screen beside it
      - "typein" tasks: the program is a list you cannot edit. You type one line or command at a time under the screen, as on a 1982 computer
   4. The finished game on the course start page
   5. The certificate on the last lesson

   Checks (each has "label" and "fail"):
     valid         the program has no mistakes and runs without an error
     output_has    the screen shows "text" at the end (capitals, commas and extra spaces do not matter)
     output_lacks  the screen does not show "text"
     order         the screen shows every item of "text" (a list), in this order
     output_lines  at least "min" rows of the screen have something on them
     line          there is a line with the number "n" (and its code matches "pattern")
     no_line       there is no line with the number "n"
     typed         typein tasks: a command that matches "pattern" was typed, such as LIST
     code_has / code_lacks   the program matches "pattern" ("min" times), or does not
     at            the screen shows "text" with its first letter at "row", "col" (0, 0 is the top left corner)
     colour        "part" is "ink", "paper" or "border" and "n" the colour number. ink and paper look at the first letter of "text"
                   on the screen. paper without "text": the whole picture has that paper colour
     notes         BEEP played at least "min" notes. With "list", such as [0, 4, 7], the first notes are these
     lasts         the program takes at least "min" fiftieths of a second (PAUSE and BEEP take time)
     picture       the pictures from "letter" on have these "rows": 8 numbers for each picture, as set by POKE USR
     drawn         the screen shows "rows" (8 numbers for each square, side by side) in the colour "ink", starting at "row", "col" if given
     endless       "yes" true: the program is still running after 30 seconds. false: it ends by itself
     again         runs the program once more, typing "inputs", with "seed" for RND, then every check in "checks" must pass on that run

   Random numbers: a task's "seed" (1 if not given) decides what RND gives on Submit, so marking is the same every time. For the first
   INT (RND*10)+1 of a program, seed 1 gives 1, seed 524 gives 7 and seed 786 gives 10. For INT (RND*6)+1 they give 1, 4 and 6. */
(function (G) {
  "use strict";

  var Basic = G.BasicRun || (typeof require === "function" ? require("./basic-run.js") : null);
  if (!Basic) { return; }

  /* ---------- 1. Colours ---------- */

  var WORDS = {};
  Basic.WORDS.commands.concat(Basic.WORDS.functions, Basic.WORDS.other).forEach(function (w) { WORDS[w] = 1; });
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function span(cls, t) { return "<span class=\"ce-" + cls + "\">" + esc(t) + "</span>"; }
  // REM and the rest of its line, text in quote marks, GO TO / GO SUB, words, numbers
  var CODE_RE = /(\bREM\b.*)|("[^"]*"?)|(\bGO +(?:TO|SUB)\b)|([A-Za-z][A-Za-z0-9]*\$?)|(\d+(?:\.\d+)?)/gi;
  function colour(text) {
    return text.split("\n").map(function (line) {
      var m = /^(\s*\d+)(.*)$/.exec(line), out = m ? span("fn", m[1]) : "", rest = m ? m[2] : line, last = 0, k;
      CODE_RE.lastIndex = 0;
      while ((k = CODE_RE.exec(rest)) !== null) {
        out += esc(rest.slice(last, k.index)) + (k[1] ? span("com", k[0]) : k[2] ? span("str", k[0]) : k[3] ? span("kw", k[0])
          : k[4] ? (WORDS[k[0].toUpperCase()] ? span("kw", k[0]) : esc(k[0])) : span("num", k[0]));
        last = CODE_RE.lastIndex;
      }
      return out + esc(rest.slice(last));
    }).join("\n");
  }

  /* ---------- 2. Submit: running and checking ---------- */

  var LIMIT = 1500;   // frames: 30 seconds of the program's own time. A program that never ends is stopped there and still checked

  // Runs a whole program at once. Returns { text (the screen), error: {line, message} or null, endless, lines }
  function run(text, inputs, seed) {
    var m = new Basic.Machine({ seed: seed || 1 }), errors = m.load(text), answers = (inputs || []).slice(), i = 0, notes = [];
    if (errors.length) { return { text: "", error: errors[0], endless: false, lines: m.lines, m: m, notes: notes, frames: 0 }; }
    m.onBeep = function (secs, freq) { notes.push(Math.round(12 * Math.log(freq / 261.63) / Math.LN2)); };
    m.start();
    for (; i < LIMIT; i++) {
      if (m.state === "running") { m.frame(); }
      else if (m.state === "asking" && answers.length) { m.answer(String(answers.shift())); }
      else { break; }
    }
    return { text: m.text(), error: m.state === "error" ? m.error : null, endless: i >= LIMIT, lines: m.lines, m: m, notes: notes, frames: i };
  }
  // Where a text starts on the screen: the square's number, or -1. Capitals do not matter
  function whereIs(m, text) {
    var rows = m.text().split("\n"), r, c;
    for (r = 0; r < Math.min(22, rows.length); r++) { c = rows[r].toLowerCase().indexOf(text.toLowerCase()); if (c !== -1) { return r * 32 + c; } }
    return -1;
  }
  function hasColour(m, c) {
    if (c.part === "border") { return m.border === c.n; }
    var shift = c.part === "paper" ? 3 : 0, at = c.text ? whereIs(m, c.text) : -1, k;
    if (c.text) { return at !== -1 && ((m.attr[at] >> shift) & 7) === c.n; }
    for (k = 0; k < 704; k++) { if (((m.attr[k] >> shift) & 7) !== c.n) { return false; } }
    return true;
  }
  // Pictures. wrongRow: the first row (0 to 7) that differs from the numbers in the check, with its letter, or null when all are right
  function wrongRow(m, c) {
    var first = c.letter.charCodeAt(0) - 97, k;
    for (k = 0; k < c.rows.length; k++) { if (m.udg[first * 8 + k] !== c.rows[k]) { return { letter: String.fromCharCode(97 + first + (k >> 3)), row: k & 7 }; } }
    return null;
  }
  function isDrawn(m, c) {
    var wide = c.rows.length / 8;
    function here(at) {
      return c.rows.every(function (v, k) { return m.pix[(at + (k >> 3)) * 8 + (k & 7)] === v; }) &&
        (c.ink === undefined || Array.apply(null, Array(wide)).every(function (_, k) { return (m.attr[at + k] & 7) === c.ink; }));
    }
    if (c.row !== undefined) { return here(c.row * 32 + c.col); }
    for (var at = 0; at < 704; at++) { if (at % 32 + wide <= 32 && here(at)) { return true; } }
    return false;
  }
  function loose(text) {
    return String(text).toLowerCase().replace(/[,;:!?"'()]/g, " ").replace(/\.(?!\d)/g, " ").replace(/\s+/g, " ").trim();
  }
  // Marks a program. typed: the commands typed in a typein task. Returns { marks: [{ok, message}], res }
  function mark(checks, text, inputs, typed, seed) {
    var res = run(text, inputs, seed), joined = res.text.replace(/\n/g, "");
    var seen = [loose(res.text), loose(joined)];   // joined: a long text can run on to the next row in the middle of a word
    var marks = checks.map(function (c) {
      var ok = false, hits, line, note = "";
      switch (c.type) {
        case "valid": ok = !res.error && res.lines.length > 0; break;
        case "output_has": ok = seen.some(function (s) { return s.indexOf(loose(c.text)) !== -1; }); break;
        case "output_lacks": ok = !res.error && !seen.some(function (s) { return s.indexOf(loose(c.text)) !== -1; }); break;
        case "order":
          ok = seen.some(function (s) { var at = 0; return c.text.every(function (t) { var k = s.indexOf(loose(t), at); at = k + loose(t).length; return k !== -1; }); });
          break;
        case "output_lines": ok = res.text.split("\n").filter(function (l) { return l.trim(); }).length >= c.min; break;
        case "line":
          line = res.lines.filter(function (l) { return l.n === c.n; })[0];
          ok = !!line && !!line.src && (!c.pattern || new RegExp(c.pattern, "i").test(line.src));
          break;
        case "no_line": ok = !res.lines.some(function (l) { return l.n === c.n && l.src; }); break;
        case "typed": ok = (typed || []).some(function (t) { return new RegExp(c.pattern, "i").test(t); }); break;
        case "code_has":
          hits = text.match(new RegExp(c.pattern, "gim")) || [];
          ok = hits.length >= (c.min || 1);
          break;
        case "at":
          line = (res.text.split("\n")[c.row] || "").toLowerCase();
          ok = line.substr(c.col, c.text.length) === c.text.toLowerCase() && !(c.col && line.charAt(c.col - 1).trim());
          break;
        case "colour": ok = !res.error && hasColour(res.m, c); break;
        case "notes": ok = res.notes.length >= (c.min || 1) && (c.list || []).every(function (p, k) { return res.notes[k] === p; }); break;
        case "lasts": ok = !res.error && res.frames >= c.min; break;
        case "picture":
          hits = wrongRow(res.m, c);
          ok = !hits;
          if (hits) { note = " Look at row " + hits.row + " of picture " + hits.letter + ". Row 0 is the top row."; }
          break;
        case "drawn": ok = !res.error && isDrawn(res.m, c); break;
        case "endless": ok = !res.error && res.lines.length > 0 && res.endless === c.yes; break;
        case "again": ok = mark(c.checks, text, c.inputs, typed, c.seed).marks.every(function (k) { return k.ok; }); break;
        case "code_lacks": ok = !new RegExp(c.pattern, "im").test(text); break;
      }
      return { ok: ok, message: c.fail + note };
    });
    return { marks: marks, res: res };
  }

  /* ---------- 3. The editor ---------- */

  var editorCount = 0;

  // kit: helpers from js/py-course.js. opts: { code, task, taskId, fileName, onPass }
  function makeEditor(mount, opts, kit) {
    var el = kit.el, n = ++editorCount, isTask = !!opts.task, task = opts.task || {}, typein = !!task.typein, typed = [];
    function button(cls, text, title) { var b = el("button", cls, text); b.type = "button"; if (title) { b.title = title; } return b; }
    var root = el("div", "ce py pc-editor pc-editor--html pc-editor--basic" + (isTask ? " pc-editor--task" : "") + (typein ? " bsc-typein" : ""));

    var codeHead = el("div", "hc-colhead hc-codehead");
    codeHead.appendChild(el("h3", "pc-label", "Your program"));
    root.appendChild(codeHead);

    // Code box: a transparent textarea over a coloured <pre>. No row numbers beside it, because BASIC lines have their own numbers
    var panel = el("div", "ce-panel py-panel pc-panel"), wrap = el("div", "ce-codewrap"), pre = el("pre", "ce-highlight"), area = el("textarea", "ce-area");
    pre.setAttribute("aria-hidden", "true");
    area.setAttribute("aria-label", typein ? "Your program. Type lines in the box under the screen" : isTask ? "Your BASIC program" : "Example BASIC program");
    ["autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, "off"); });
    area.setAttribute("spellcheck", "false");
    area.setAttribute("wrap", "off");
    area.readOnly = typein;
    wrap.appendChild(pre); wrap.appendChild(area); panel.appendChild(wrap); root.appendChild(panel);

    var bar = el("div", "pc-toolbar"), runBtn = button("quiz-button py-run", "▶ Run", "Run your program"), submitBtn, saveBtn, fileInput;
    bar.appendChild(runBtn);
    if (isTask) {
      submitBtn = button("quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");
      saveBtn = button("quiz-button pdf-secondary", "Save", "Save your program as a .bas file on this device");
      fileInput = el("input", "visually-hidden py-fileinput");
      fileInput.type = "file"; fileInput.id = "bsc-file-" + n; fileInput.accept = ".bas,.txt,text/plain";
      var upLabel = el("label", "quiz-button pdf-secondary py-open", "Upload");
      upLabel.htmlFor = fileInput.id; upLabel.title = "Open a BASIC program from this device";
      [submitBtn, saveBtn, fileInput, upLabel].forEach(function (b) { bar.appendChild(b); });
    }
    var fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen", "Make the code box and the screen bigger");
    fullBtn.setAttribute("aria-pressed", "false");
    bar.appendChild(fullBtn);
    root.appendChild(bar);
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    root.appendChild(status);
    if (!kit.COARSE && !typein) { root.appendChild(el("p", "ce-keynote pc-keynote", "Ctrl+Enter runs your program.")); }
    var resetBtn, undoBtn, beforeReset = null;
    if (isTask) {
      var resetRow = el("p", "pc-reset-row");
      resetBtn = button("py-linkbtn", "Reset code"); undoBtn = button("py-linkbtn", "Undo reset"); undoBtn.hidden = true;
      resetRow.appendChild(resetBtn); resetRow.appendChild(undoBtn); root.appendChild(resetRow);
    }

    // The yellow "Fix this" box, the screen, and (typein) the typing box under it
    var outWrap = el("div", "pc-outputs"), help = el("div", "py-help pc-help hc-help"), helpText = el("p", "lc-help-text"), gotoBtn = button("quiz-button pdf-secondary py-goto", "");
    help.hidden = true; help.setAttribute("role", "status");
    help.appendChild(el("h3", "py-help-title", "Fix this")); help.appendChild(helpText); help.appendChild(gotoBtn);
    outWrap.appendChild(help);
    var drawBox = el("div", "hc-previewbox bsc-screenbox"), drawHead = el("div", "hc-colhead"), stage = el("div", "bsc-stage");
    drawHead.appendChild(el("h3", "pc-label", "Screen"));
    drawBox.appendChild(drawHead); drawBox.appendChild(stage); outWrap.appendChild(drawBox); root.appendChild(outWrap);
    var typeForm = null, typeBox, typeNote;
    if (typein) {
      typeForm = el("form", "bsc-type");
      var typeLabel = el("label", "bsc-type-label", "Type a line or a command, then press Enter:"), typeRow = el("div", "bsc-type-row"), enter = el("button", "quiz-button", "Enter");
      typeBox = el("input", "bs-field bsc-type-box"); typeBox.type = "text"; typeBox.id = "bsc-type-" + n; typeLabel.htmlFor = typeBox.id;
      ["autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { typeBox.setAttribute(a, "off"); });
      typeBox.setAttribute("spellcheck", "false"); typeBox.setAttribute("enterkeyhint", "enter");
      enter.type = "submit";
      typeNote = el("p", "bsc-type-note"); typeNote.setAttribute("role", "status");
      typeRow.appendChild(typeBox); typeRow.appendChild(enter);
      typeForm.appendChild(typeLabel); typeForm.appendChild(typeRow); typeForm.appendChild(typeNote);
      drawBox.appendChild(typeForm);
    }
    var result = null;
    if (isTask) { result = el("div", "pc-result"); result.hidden = true; result.tabIndex = -1; root.appendChild(result); }
    mount.appendChild(root);

    // A program that reads the keys gets the left, right and fire buttons of the game on touch screens (keys o, p and space)
    var screen = G.BasicScreen.mount(stage, { embed: true, pad: /INKEY\$/i.test(opts.code + (task.solution || "")), name: "lesson", loading: typein ? "" : "My program", label: "The screen of your BASIC program", onStop: ended });
    var cover = el("p", "bsc-cover", "Press ▶ Run to see your program here.");
    if (!typein) { stage.querySelector(".bs-view").appendChild(cover); }

    /* --- Phones: while typing, the button bar floats just above the keyboard, as in the other courses --- */
    var spacer = null;
    function placeBar() { var vv = window.visualViewport; if (vv && spacer) { bar.style.top = Math.max(0, vv.offsetTop + vv.height - bar.offsetHeight) + "px"; } }
    function floatBar() {
      if (spacer || !kit.PHONE.matches || !window.visualViewport || document.activeElement !== area || area.readOnly || !kit.keyboardOpen()) { return; }
      spacer = el("div", "pc-toolbar-spacer"); spacer.style.height = (bar.offsetHeight + 8) + "px";
      bar.parentNode.insertBefore(spacer, bar); bar.classList.add("pc-toolbar--float"); placeBar();
    }
    function unfloatBar() { if (spacer) { spacer.remove(); spacer = null; bar.classList.remove("pc-toolbar--float"); bar.style.top = ""; } }
    function keepCaretVisible(smooth) {
      if (!kit.PHONE.matches || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      var cs = getComputedStyle(area), lh = parseFloat(cs.lineHeight) || 20, row = area.value.slice(0, area.selectionStart).split("\n").length - 1;
      var top = area.getBoundingClientRect().top + (parseFloat(cs.paddingTop) || 0) + row * lh - area.scrollTop;
      var y = kit.scrollFor({ top: top - lh, bottom: top + 2 * lh, height: 3 * lh }, spacer ? bar.offsetHeight + 8 : 0);
      if (y !== null) { window.scrollTo({ top: y, behavior: smooth && !kit.REDUCE ? "smooth" : "auto" }); }
    }
    area.addEventListener("focus", function () { setTimeout(floatBar, 400); kit.waitForSettle(function () { floatBar(); keepCaretVisible(true); }); });
    area.addEventListener("blur", unfloatBar);
    bar.addEventListener("mousedown", function (e) { if (spacer) { e.preventDefault(); } });
    if (window.visualViewport) {
      window.visualViewport.addEventListener("resize", function () {
        if (spacer && (document.activeElement !== area || !kit.keyboardOpen())) { unfloatBar(); } else if (spacer) { placeBar(); } else if (document.activeElement === area) { floatBar(); }
      });
      window.visualViewport.addEventListener("scroll", placeBar);
    }

    /* --- The code box --- */
    function sync() { pre.scrollTop = area.scrollTop; pre.scrollLeft = area.scrollLeft; }
    function paint() {
      pre.innerHTML = colour(area.value) + "\n";
      root.style.setProperty("--pc-lines", Math.max(6, Math.min(18, area.value.split("\n").length + 1)));
      sync();
    }
    function keep(now) { if (isTask) { kit.progress.code[opts.taskId] = area.value; kit.saveProgress(!now); } }
    function runNext(on) {   // orange marks Run as the next button while the program has changed since the last run
      if (on === runBtn.hasAttribute("data-runfirst")) { return; }
      if (on) { runBtn.setAttribute("data-runfirst", ""); } else { runBtn.removeAttribute("data-runfirst"); }
      if (kit.refreshNext) { kit.refreshNext(); }
    }
    function fresh() {   // typein: the machine holds the same program as the list
      if (typein) { screen.stop(); screen.machine.load(area.value); screen.machine.reset(); screen.paint(); }
    }
    function setCode(text) { area.value = text; area.scrollTop = 0; paint(); fresh(); runNext(!typein); keep(true); }
    area.addEventListener("scroll", sync);
    area.addEventListener("input", function () {
      paint(); fresh(); runNext(!typein); keep(false);
      if (undoBtn && !undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; }
      requestAnimationFrame(function () { keepCaretVisible(false); });
    });
    area.addEventListener("keydown", function (e) { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); runCode(); } });

    function say(text, bad) { status.textContent = text; status.classList.toggle("ce-bad", !!bad); }
    function showHelp(error) {   // error: { line, row, message } or null
      help.hidden = !error;
      if (!error) { return; }
      helpText.textContent = error.message;
      var row = error.row || area.value.split("\n").findIndex(function (l) { return parseInt(l, 10) === error.line; }) + 1;
      gotoBtn.hidden = typein || !row;
      gotoBtn.textContent = "Show me " + (error.line ? "line " + error.line : "row " + row);
      gotoBtn.setAttribute("data-row", row);
    }
    gotoBtn.addEventListener("click", function () {
      var row = Number(gotoBtn.getAttribute("data-row")), lines = area.value.split("\n"), start = lines.slice(0, row - 1).join("\n").length + (row > 1 ? 1 : 0);
      area.focus(); area.setSelectionRange(start, start + (lines[row - 1] || "").length);
      area.scrollTop = Math.max(0, (row - 3) * (parseFloat(getComputedStyle(area).lineHeight) || 20)); sync();
    });

    /* --- Run --- */
    function ended(why, error) {
      if (why === "error") { showHelp(error); say("Your program stopped. Read the yellow box to fix it.", true); kit.reveal(help, false); return; }
      say(why === "stopped" ? "Stopped. Press ▶ Run to start again." : "");
    }
    function runCode() {
      var typing = kit.keyboardOpen();
      typing = kit.closeKeyboard() || typing;
      screen.stop(); showHelp(null); say(""); cover.hidden = true; runNext(false);
      if (typein) { typed.push("RUN"); }
      Promise.resolve(kit.reveal(drawBox, typing)).then(function () {
        var errors = screen.run(area.value);
        if (errors.length) { showHelp(errors[0]); say("Your program cannot start yet. Read the yellow box to fix it.", true); kit.reveal(help, false); }
      });
    }
    runBtn.addEventListener("click", runCode);
    // Back, Continue and leaving the step: a hidden program must not go on playing
    document.addEventListener("click", function () { setTimeout(function () { if (!root.offsetParent && !root.closest(".hc-full")) { screen.stop(); } }, 0); });

    /* --- Typing one line at a time (typein tasks) --- */
    function listing() { return screen.machine.lines.map(function (l) { return l.n + " " + l.src; }).join("\n"); }
    if (typein) {
      typeForm.addEventListener("submit", function (e) {
        e.preventDefault();
        var text = typeBox.value.trim(), m = /^(\d+)\s*(.*)$/.exec(text), had, bad;
        if (!text) { return; }
        had = m && screen.machine.lines.some(function (l) { return l.n === Number(m[1]); });
        bad = screen.type(text);
        showHelp(null); say("");
        typeNote.classList.toggle("ce-bad", !!bad);
        if (bad) { typeNote.textContent = bad; typeBox.select(); return; }
        typeBox.value = "";
        if (m) {
          area.value = listing(); paint(); keep(true);
          typeNote.textContent = "Line " + Number(m[1]) + (m[2] ? had ? " was changed." : " was added." : had ? " was deleted." : " was not in your program.");
        } else { typed.push(text); typeNote.textContent = ""; }
      });
    }

    /* --- Submit, Reset, Save, Upload --- */
    if (isTask) {
      var items = mount.parentNode.querySelectorAll("[data-pc-check]");
      submitBtn.addEventListener("click", function () {
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        items.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); var old = li.querySelector(".pc-check-msg"); if (old) { old.remove(); } });
        var out = mark(task.checks || [], area.value, task.inputs, typed, task.seed), passed = out.marks.every(function (k) { return k.ok; });
        out.marks.forEach(function (k, i) {
          if (!items[i]) { return; }
          items[i].classList.add(k.ok ? "is-pass" : "is-fail");
          if (!k.ok) { items[i].appendChild(el("span", "pc-check-msg", k.message)); }
        });
        cover.hidden = true; runNext(false);
        screen.settle(area.value, task.inputs, task.seed);
        showHelp(out.res.error);
        result.hidden = false;
        result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.innerHTML = passed ? "<p><strong>Great work!</strong> Your program passed every check.</p>"
          : "<p><strong>Not yet.</strong> Read the red notes in the list above" + (out.res.error ? " and the yellow box" : "") + ", change your program, then click Submit again.</p>";
        say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
        if (passed && opts.onPass) { opts.onPass(); }
        var scroll = function () { if (passed) { kit.revealFinish(drawBox); } else { kit.reveal(result, false); } };
        if (typing) { kit.waitForSettle(scroll); } else { scroll(); }
      });
      resetBtn.addEventListener("click", function () {
        beforeReset = area.value; typed = [];
        setCode(task.starter); showHelp(null); undoBtn.hidden = false;
        say("The starter code is back. Click Undo reset to get your own code back.");
      });
      undoBtn.addEventListener("click", function () {
        if (beforeReset === null) { return; }
        setCode(beforeReset); beforeReset = null; undoBtn.hidden = true;
        say("Your code is back.");
      });
      saveBtn.addEventListener("click", function () { kit.download(opts.fileName, area.value); say("Saved as " + opts.fileName + " in your downloads. Click Upload to open it again."); });
      fileInput.addEventListener("change", function () {
        var file = fileInput.files && fileInput.files[0], reader = new FileReader();
        fileInput.value = "";
        if (!file) { return; }
        if (file.size > 200 * 1024) { say("That file is too big. Choose a program smaller than 200 KB.", true); return; }
        reader.onload = function () { setCode(String(reader.result).replace(/\r\n?/g, "\n")); say("Opened “" + file.name + "”."); };
        reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
        reader.readAsText(file);
      });
    }

    /* --- Full screen (tablets and larger), as in the HTML course --- */
    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", String(on));
      paint(); screen.paint();
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && document.fullscreenElement) { document.exitFullscreen().catch(function () { /* already closed */ }); }
    });
    document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    setCode(opts.code);
    if (isTask && task.starter !== opts.code) { say("Your saved code is back from last time."); }
    return { focus: function (quiet) { (typein ? typeBox : area).focus(quiet ? { preventScroll: true } : undefined); } };
  }

  /* ---------- 4. The finished game on the start page ---------- */

  function initGame() {
    var box = document.querySelector("[data-bsc-game]"), src = document.getElementById("bsc-game-code");
    if (box && src && G.BasicScreen) {
      G.BasicScreen.mount(box, { program: src.textContent.trim(), name: "star-rescue", pad: true, poster: 90, loading: "Star Rescue", label: "Star Rescue, a space game. Shoot meteors and aliens, catch astronauts." });
    }
  }

  /* ---------- 5. The certificate on the last lesson: type a name, then print only the certificate ---------- */

  // Same markup and print rules as the other courses (generate.py pc_certificate, css .lc-cert and body.lc-print-cert)
  function initCertificate() {
    var box = document.querySelector("[data-lc-cert-box]");
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]"), name = box.querySelector("[data-lc-cert-name]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    function cleanUp() {
      var old = document.querySelector(".lc-print-copy");
      document.body.classList.remove("lc-print-cert");
      if (old) { old.remove(); }
    }
    box.querySelector("[data-lc-cert-print]").addEventListener("click", function () {
      var copy = document.createElement("div"), cert = box.querySelector("[data-lc-cert]").cloneNode(true);
      copy.className = "lc-print-copy";
      cert.removeAttribute("data-lc-cert");
      copy.appendChild(cert);
      document.body.appendChild(copy);
      document.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }

  function start() { initGame(); initCertificate(); }
  if (typeof document !== "undefined") {
    if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", start); } else { start(); }
  }

  G.BasicCourse = { colour: colour, editor: makeEditor, run: run, mark: mark };
  if (typeof module !== "undefined" && module.exports) { module.exports = G.BasicCourse; }
}(typeof window !== "undefined" ? window : globalThis));
