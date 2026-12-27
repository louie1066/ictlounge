/* The Command Prompt course (cmd-course/ pages, built by generate.py from content/cmd-course).
   The lesson player is js/py-course.js, the same as the other coding courses. This file gives it what is different for the
   Command Prompt, as window.CmdCourse. Load order: js/cmd-run.js (the practice PC), this file, js/py-course.js.
   The styles are in css/cmd-course.css.

   Parts of this file:
   1. Colours for Command Prompt code
   2. The Command Prompt window: the text, the prompt, typing, keys, questions and waiting
   3. The Notepad panel, for batch files
   4. The editor. Two kinds:
      - Try it: the example's lines as chips to tap (or the example file in Notepad), with a "Run next line" button
      - a task: Notepad (if it has a file), the window, Submit, Start again, Full screen and the saved work

   The certificate is printed by js/py-course.js. */
(function (G) {
  "use strict";

  var Cmd = G.CmdRun || (typeof require === "function" ? require("./cmd-run.js") : null);
  if (!Cmd) { return; }

  /* ---------- 1. Colours ---------- */

  var WORDS = {};
  Cmd.names.concat(["if", "for", "in", "do", "else", "not", "exist", "defined", "errorlevel", "goto", "call", "rem"]).forEach(function (w) { WORDS[w] = 1; });
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function span(cls, t) { return "<span class=\"ce-" + cls + "\">" + esc(t) + "</span>"; }
  // "quoted text", %%f %~n1 %1 %name% !name!, /switches, words, and the signs that end the text of ECHO
  var CODE_RE = /("[^"]*"?)|(%%~?[A-Za-z]*[A-Za-z]|%~[A-Za-z]*\d|%[\d*]|%[^%\s"=][^%"\n]*%|![^!\s"]+!)|((?:\/(?:\?|-?[A-Za-z0-9]+(?::-?[A-Za-z0-9]*)?))+)|([A-Za-z]+)|([&|<>=])/g;
  function colourLine(line) {
    var m = /^(\s*@?\s*)(rem(?![^\s]).*|::.*)$/i.exec(line), out = "", last = 0, k, plain = false, isSet = false, before, after, word;
    if (m) { return esc(m[1]) + span("com", m[2]); }
    m = /^(\s*)(:[^\s:]+)(.*)$/.exec(line);
    if (m) { return esc(m[1]) + span("fn", m[2]) + esc(m[3]); }
    CODE_RE.lastIndex = 0;
    while ((k = CODE_RE.exec(line)) !== null) {
      before = line.charAt(k.index - 1); after = line.slice(CODE_RE.lastIndex);
      out += esc(line.slice(last, k.index));
      last = CODE_RE.lastIndex;
      if (k[1]) { out += span("str", k[0]); }
      else if (k[2]) { out += span("fn", k[0]); }
      else if (k[3]) {   // a switch stands after a space, or right after its command (dir/b)
        word = /[A-Za-z]*$/.exec(line.slice(0, k.index))[0].toLowerCase();
        out += /^\s?$/.test(before) || !plain && WORDS[word] === 1 ? span("num", k[0]) : esc(k[0]);
      }
      else if (k[5]) {
        out += esc(k[0]);
        if (k[0] === "=") { if (isSet) { plain = true; } } else { plain = false; isSet = false; }
      } else {
        word = k[0].toLowerCase();
        if (!plain && WORDS[word] === 1 && !/[\w\\.\-:\/]/.test(before) && !/^(?:[\w\\\-]|\.\w)/.test(after)) {
          if (word === "rem" && /(^|[&(|])\s*$/.test(line.slice(0, k.index))) { return out + span("com", line.slice(k.index)); }
          out += span("kw", k[0]);
          if (word === "echo" || word === "title") { plain = true; }
          if (word === "set") { isSet = true; }
          if (word === "goto" || word === "call") {   // the label after it
            m = /^(\s+)(:[^\s:]+|[A-Za-z_]\w*(?![\w.\\]))/.exec(after);
            if (m && (word === "goto" || m[2].charAt(0) === ":")) { out += m[1] + span("fn", m[2]); last += m[0].length; CODE_RE.lastIndex = last; }
          }
        } else { out += esc(k[0]); }
      }
    }
    return out + esc(line.slice(last));
  }
  function colour(text) { return String(text).split("\n").map(colourLine).join("\n"); }

  if (typeof document === "undefined") {
    G.CmdCourse = { colour: colour };
    if (typeof module !== "undefined" && module.exports) { module.exports = G.CmdCourse; }
    return;
  }

  /* ---------- 2. The Command Prompt window ---------- */

  var editorCount = 0;
  // The 16 colours of the console, for the COLOR command: background digit, then text digit
  var CONSOLE = ["#0c0c0c", "#0037da", "#13a10e", "#3a96dd", "#c50f1f", "#881798", "#c19c00", "#cccccc", "#767676", "#3b78ff", "#16c60c", "#61d6d6", "#e74856", "#b4009e", "#f9f1a5", "#f2f2f2"];
  var TOUCH_KEYS = ["Tab", "↑", "\\", "/", "\"", "*", ">", "|", "%", ":", "."];

  function copy(a, b) { var out = {}, k; for (k in a) { out[k] = a[k]; } for (k in b) { out[k] = b[k]; } return out; }

  // o: { kit, el, button, id, before (runs before every command), after (runs after every change) }
  function makeWindow(o) {
    var el = o.el, kit = o.kit, m = null, shownI = 0, shownLen = 0, shownArr = null, hist = 0, tabs = null, timer = null, keyShown = "";
    var win = el("div", "cmd-win"), bar = el("div", "cmd-title"), scroll = el("div", "cmd-screen"), log = el("div", "cmd-text"), form = el("form", "cmd-line");
    win.setAttribute("role", "region");
    win.setAttribute("aria-label", "Command Prompt");
    bar.appendChild(el("span", "cmd-title-icon", ">_"));
    bar.lastChild.setAttribute("aria-hidden", "true");
    bar.appendChild(el("span", "", "Command Prompt"));
    scroll.tabIndex = 0;
    scroll.setAttribute("aria-label", "Text in the Command Prompt window");
    log.setAttribute("role", "log");
    log.setAttribute("aria-live", "polite");
    var row = el("div", "cmd-row"), prompt = el("label", "cmd-prompt"), input = el("input", "cmd-input"), enter = el("button", "cmd-key cmd-enter", "Enter");
    var hidden = el("span", "visually-hidden"), answers = el("div", "cmd-answers"), note = el("p", "cmd-wait"), touch = el("div", "cmd-touch");
    input.type = "text"; input.id = "cmd-input-" + o.id; prompt.htmlFor = input.id;
    ["autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { input.setAttribute(a, "off"); });
    input.setAttribute("spellcheck", "false");
    input.setAttribute("enterkeyhint", "enter");
    enter.type = "submit";
    note.setAttribute("role", "status");
    row.appendChild(prompt); row.appendChild(input); row.appendChild(enter);
    touch.setAttribute("role", "group"); touch.setAttribute("aria-label", "Extra keys");
    TOUCH_KEYS.forEach(function (k) {
      var b = o.button("cmd-key", k);
      if (k === "↑") { b.setAttribute("aria-label", "Earlier command"); }
      b.addEventListener("click", function () { touchKey(k); });
      touch.appendChild(b);
    });
    form.appendChild(row); form.appendChild(answers); form.appendChild(note); form.appendChild(touch);
    scroll.appendChild(log); scroll.appendChild(form);
    win.appendChild(bar); win.appendChild(scroll);
    // Buttons inside the window must not take the focus from the input, or the phone keyboard closes
    form.addEventListener("mousedown", function (e) { if (e.target.tagName === "BUTTON" && document.activeElement === input) { e.preventDefault(); } });

    /* --- Showing --- */
    function add(kind, text) {
      var parts = kind === "in" && /^([A-Z]:\\[^>\n]*>)([^]*)$/i.exec(text);
      function piece(cls, t) { var s = el("span", cls); s.textContent = t; log.appendChild(s); }
      if (parts) { piece("cmd-in-prompt", parts[1]); piece("cmd-in", parts[2]); } else { piece("cmd-" + kind, text); }
    }
    function render() {
      var s = m.screen, i, t;
      if (s !== shownArr) { log.textContent = ""; shownArr = s; shownI = 0; shownLen = 0; }   // CLS, or another PC
      for (i = shownI; i < s.length; i++) {
        t = i === shownI ? s[i].t.slice(shownLen) : s[i].t;
        if (t) { add(s[i].k, t); }
      }
      if (s.length) { shownI = s.length - 1; shownLen = s[shownI].t.length; }
    }
    function toEnd() { scroll.scrollTop = scroll.scrollHeight; scroll.scrollLeft = 0; }
    function colours() {
      var c = m.colour;
      win.classList.toggle("cmd-win--colour", !!c);
      if (c) {
        win.style.setProperty("--cmd-bg", CONSOLE[parseInt(c.charAt(0), 16)]);
        win.style.setProperty("--cmd-fg", CONSOLE[parseInt(c.charAt(1), 16)]);
      } else { win.style.removeProperty("--cmd-bg"); win.style.removeProperty("--cmd-fg"); }
    }
    function stopTimer() { if (timer) { clearInterval(timer); timer = null; } }
    function anyKey() { return m.state === "wait"; }
    function state() {
      var s = m.state, key = s === "key" || anyKey(), keys = s === "key" && m.ask.keys;
      prompt.textContent = s === "ready" ? m.prompt() : "";
      hidden.textContent = s === "ready" ? " Type a command, then press Enter" : s === "line" ? "Type your answer, then press Enter" : "Press a key";
      prompt.appendChild(hidden);
      prompt.classList.toggle("cmd-prompt--empty", s !== "ready");
      input.placeholder = s === "line" ? "Type your answer" : key ? "Press a key" : "";
      var want = key ? "k" + (keys || "") + "|" + m.history.length + "|" + m.log.length : "";
      if (want === keyShown) { return; }
      keyShown = want;
      stopTimer(); answers.textContent = ""; note.textContent = "";
      if (!key) { return; }
      (keys ? keys.split("") : [""]).forEach(function (k) {
        var b = o.button("cmd-key cmd-answer", k || (s === "wait" ? "Skip the wait" : "Press a key"));
        b.addEventListener("click", function () { press(k || "\r"); input.focus({ preventScroll: true }); });
        answers.appendChild(b);
      });
      if (s === "wait") { countDown(m.ask.secs); }
    }
    function countDown(secs) {   // real seconds, but never more than 5: this is practice
      if (!(secs >= 0)) { return; }
      var left = Math.min(secs, 5), mine = m;
      function tell() { note.textContent = "Waiting " + left + (left === 1 ? " second" : " seconds") + (secs > 5 ? " (shortened from " + secs + ")" : "") + ". Press a key to skip."; }
      tell();
      timer = setInterval(function () {
        left -= 1;
        if (mine !== m || m.state !== "wait") { stopTimer(); return; }
        if (left <= 0) { stopTimer(); press(""); } else { tell(); }
      }, 1000);
    }
    function update() { render(); colours(); state(); toEnd(); }
    function changed() { update(); o.after(); keepRow(); }

    /* --- Typing --- */
    function send(text) {   // a command, or the answer to a question
      o.before();
      if (m.state === "ready") { m.type(text); hist = commands().length; } else { m.answer(text); }
      input.value = ""; tabs = null;
      changed();
    }
    function press(k) {
      if (m.state === "wait") { stopTimer(); m.answer(""); } else if (m.state === "key") { m.answer(k); } else { return; }
      input.value = "";
      changed();
    }
    function halt() { stopTimer(); m.stop(); input.value = ""; changed(); }
    function commands() { return m.log.filter(function (x) { return x[0] === "c" && x[1].trim(); }).map(function (x) { return x[1]; }); }
    function older(step) {
      var list = commands();
      hist = Math.max(0, Math.min(list.length, hist + step));
      input.value = list[hist] || "";
      tabs = null;
      setTimeout(function () { input.setSelectionRange(input.value.length, input.value.length); }, 0);
    }
    function complete() {
      if (!tabs || tabs.list[tabs.at] !== input.value) {
        o.before();
        tabs = { list: m.complete(input.value), at: -1 };
      }
      if (!tabs.list.length) { return; }
      tabs.at = (tabs.at + 1) % tabs.list.length;
      input.value = tabs.list[tabs.at];
    }
    function insert(ch) {
      var a = input.selectionStart, b = input.selectionEnd;
      input.value = input.value.slice(0, a) + ch + input.value.slice(b);
      input.setSelectionRange(a + 1, a + 1);
      tabs = null;
    }
    function touchKey(k) {
      if (m.state === "key") { if (k !== "Tab" && k !== "↑") { press(k); } }
      else if (m.state === "wait") { press(""); }
      else if (k === "Tab") { complete(); }
      else if (k === "↑") { older(-1); }
      else { insert(k); }
      input.focus({ preventScroll: true });
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (m.state === "key" || m.state === "wait") { press("\r"); } else { send(input.value); }
    });
    input.addEventListener("keydown", function (e) {
      var k = e.key;
      if (e.ctrlKey && (k === "c" || k === "C") && m.state !== "ready" && input.selectionStart === input.selectionEnd) { e.preventDefault(); halt(); return; }
      if (e.ctrlKey || e.metaKey || e.altKey || e.isComposing) { return; }
      if (m.state === "key" || m.state === "wait") {
        if (k === "Tab" || k === "Shift" || k === "CapsLock" || k === "Unidentified" || k === "Process" || /^F\d/.test(k)) { return; }
        e.preventDefault();
        if (!e.repeat) { press(k.length === 1 ? k : "\r"); }
        return;
      }
      if (k === "Enter") { e.preventDefault(); if (!e.repeat) { send(input.value); } }
      else if (k === "ArrowUp" && m.state === "ready") { e.preventDefault(); older(-1); }
      else if (k === "ArrowDown" && m.state === "ready") { e.preventDefault(); older(1); }
      else if (k === "Tab" && !e.shiftKey && m.state === "ready" && input.value) {
        var was = input.value;
        complete();
        if (tabs && tabs.list.length && (tabs.list.length > 1 || input.value !== was)) { e.preventDefault(); }   // nothing to finish: Tab moves on as usual
      } else if (k === "Escape" && input.value) { e.preventDefault(); input.value = ""; tabs = null; }
    });
    input.addEventListener("input", function () {   // phone keyboards do not say which key: the letter arrives here
      if (m.state === "key" || m.state === "wait") { var v = input.value.slice(-1); input.value = ""; if (v) { press(v); } return; }
      tabs = null;
    });
    scroll.addEventListener("click", function (e) {
      if (e.target.closest("button, input, label") || String(window.getSelection())) { return; }
      if (m.state === "wait") { press(""); }
      input.focus({ preventScroll: true });
    });

    /* --- Phones: the prompt row stays above the keyboard --- */
    function keepRow() {
      if (!kit.PHONE.matches || document.activeElement !== input || !kit.keyboardOpen()) { return; }
      toEnd();
      var y = kit.scrollFor(form.getBoundingClientRect());   // the input, its buttons and the extra keys
      if (y !== null) { window.scrollTo({ top: y, behavior: "auto" }); }
    }
    input.addEventListener("focus", function () { kit.waitForSettle(keepRow); });

    return {
      node: win, input: input, send: send, press: press, update: update,
      machine: function (next) {
        if (next) { stopTimer(); m = next; shownArr = null; keyShown = ""; input.value = ""; tabs = null; hist = commands().length; update(); }
        return m;
      },
      type: function (text) { input.value = text; tabs = null; input.focus({ preventScroll: true }); },
      focus: function (quiet) { input.focus(quiet ? { preventScroll: true } : undefined); }
    };
  }

  /* ---------- 3. The Notepad panel ---------- */

  // o: { el, button, id, machine() (the PC now), after (the file was saved), say(text, bad) }
  function makeNotepad(o) {
    var el = o.el, path = null, dirty = false, loaded = "", timer = null;
    var pad = el("div", "cmd-pad"), head = el("div", "cmd-pad-head"), title = el("h3", "cmd-pad-title"), close = o.button("cmd-pad-x", "✕");
    var wrap = el("div", "cmd-pad-wrap"), pre = el("pre", "cmd-pad-code"), area = el("textarea", "cmd-pad-area"), foot = el("div", "cmd-pad-foot");
    var saveBtn = o.button("quiz-button pdf-secondary cmd-pad-save", "Save"), status = el("p", "cmd-pad-status");
    pad.hidden = true;
    close.setAttribute("aria-label", "Close Notepad");
    pre.setAttribute("aria-hidden", "true");
    ["autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, "off"); });
    area.setAttribute("spellcheck", "false");
    area.setAttribute("wrap", "off");
    status.setAttribute("role", "status");
    head.appendChild(title); head.appendChild(close);
    wrap.appendChild(pre); wrap.appendChild(area);
    foot.appendChild(saveBtn); foot.appendChild(status);
    pad.appendChild(head); pad.appendChild(wrap); pad.appendChild(foot);

    function sync() { pre.scrollTop = area.scrollTop; pre.scrollLeft = area.scrollLeft; }
    function paint() {
      pre.innerHTML = colour(area.value) + "\n";
      pad.style.setProperty("--cmd-lines", Math.max(5, Math.min(16, area.value.split("\n").length + 1)));
      sync();
    }
    function show(text) { area.value = text; loaded = text; dirty = false; area.scrollTop = 0; area.scrollLeft = 0; paint(); }
    // Saves the file into the PC, if it was changed. Saving again and again keeps only the last copy in the list of what was done
    function save() {
      clearTimeout(timer);
      if (!path || !dirty) { return true; }
      var m = o.machine(), last = m.log[m.log.length - 1], full = m.full(path);
      if (last && last[0] === "f" && last[1] === full) { m.log.pop(); }
      if (!m.edit(full, area.value)) { status.textContent = "Access is denied. Windows does not let you save here."; return false; }
      dirty = false; loaded = area.value;
      return true;
    }
    function saveNow() {
      dirty = true;   // Save always makes the file, even an empty one
      if (!save()) { return; }
      status.textContent = "Saved. Now type its name in the window below.";
      o.after();
    }
    area.addEventListener("scroll", sync);
    area.addEventListener("input", function () {
      dirty = true; status.textContent = ""; paint();
      clearTimeout(timer);
      timer = setTimeout(function () { if (save()) { o.after(); } }, 800);
    });
    area.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && (e.key === "s" || e.key === "S")) { e.preventDefault(); saveNow(); }
    });
    saveBtn.addEventListener("click", saveNow);

    return {
      node: pad, area: area, save: save, close: close,
      open: function (file, closable) {
        var m = o.machine(), text;
        save();
        path = m.full(file);
        text = m.read(path) || "";
        title.textContent = "Notepad: " + m.base(path);
        area.setAttribute("aria-label", "Text of " + m.base(path));
        close.hidden = !closable;
        status.textContent = "";
        pad.hidden = false;
        show(text);
      },
      shut: function () { save(); path = null; pad.hidden = true; },
      path: function () { return pad.hidden ? null : path; },
      reload: function () {   // a command may have changed the file
        if (pad.hidden || dirty) { return; }
        var text = o.machine().read(path);
        if (text !== null && text !== loaded) { show(text); }
      },
      drop: function () { clearTimeout(timer); dirty = false; },
      repaint: paint
    };
  }

  /* ---------- 4. The editor ---------- */

  // kit: helpers from js/py-course.js. opts: { code, task, taskId, fileName, onPass, cmd }
  function makeEditor(mount, opts, kit) {
    var el = kit.el, n = ++editorCount, isTask = !!opts.task, task = opts.task || {}, cmd = (isTask ? task.cmd : opts.cmd) || {};
    var hasFile = !!cmd.edit, lines = isTask ? [] : String(opts.code || "").split("\n").filter(function (l) { return l.trim(); });
    function button(cls, text, title) { var b = el("button", cls, text); b.type = "button"; if (title) { b.title = title; } return b; }
    var root = el("div", "ce pc-editor pc-editor--cmd" + (isTask ? " pc-editor--task" : " pc-editor--try"));
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    function say(text, bad) { status.textContent = text; status.classList.toggle("ce-bad", !!bad); }
    function newPc() { return Cmd.machine(!isTask && hasFile ? copy(cmd, { file: String(opts.code || "").replace(/\n+$/, "").split("\n") }) : cmd); }

    var pc = makeWindow({
      kit: kit, el: el, button: button, id: n,
      before: function () { pad.save(); },
      after: afterChange
    });
    var pad = makeNotepad({
      el: el, button: button, id: n,
      machine: function () { return pc.machine(); },
      after: function () { keep(); },
      say: say
    });

    function keep() {
      if (!isTask) { return; }
      kit.progress.code[opts.taskId] = pc.machine().save();
      kit.saveProgress();
    }
    function mainFile() { return pc.machine().file || null; }
    function afterChange() {
      var m = pc.machine(), file = m.edited;
      showHelp(m.tip);
      if (file) {
        m.edited = null;
        pad.open(file, file !== mainFile());
        pad.area.focus({ preventScroll: true });
        kit.reveal(pad.node, false);
      } else { pad.reload(); }
      keep();
    }

    /* --- Try it: the lines as chips --- */
    var next = 0, chips = [];
    function mark() { chips.forEach(function (c, i) { c.classList.toggle("is-next", i === next); }); }
    if (!isTask) {
      if (hasFile) {
        var label = mount.querySelector(".pc-file-label");
        if (label) { label.hidden = true; }   // the Notepad title has the name
      } else if (lines.length) {
        var box = el("div", "cmd-chips");
        box.appendChild(el("p", "cmd-chips-label", "Tap a line to type it:"));
        lines.forEach(function (line, i) {
          var c = button("cmd-chip", "");
          c.innerHTML = colour(line);
          c.addEventListener("click", function () { next = i; mark(); pc.type(line); });
          chips.push(c);
          box.appendChild(c);
        });
        root.appendChild(box);
        mark();
      }
    }

    /* --- The yellow "Fix this" box --- */
    var help = el("div", "py-help pc-help"), helpText = el("p", "lc-help-text");
    help.hidden = true; help.setAttribute("role", "status");
    help.appendChild(el("h3", "py-help-title", "Fix this")); help.appendChild(helpText);
    function showHelp(tip) {
      help.hidden = !tip;
      if (tip && helpText.textContent !== tip) { helpText.textContent = tip; }
    }

    root.appendChild(pad.node);
    if (!isTask && hasFile) { root.appendChild(el("p", "cmd-hint", "Now type " + (cmd.run && cmd.run[0] || cmd.edit) + " and press Enter.")); }
    root.appendChild(pc.node);

    /* --- Buttons --- */
    var bar = el("div", "pc-toolbar"), runBtn = null, submitBtn, againBtn, undoBtn, fullBtn, before = null;
    if (!isTask || hasFile) {
      runBtn = button("quiz-button py-run", !isTask && !hasFile ? "▶ Run next line" : "▶ Run", hasFile ? "Save the file and run it" : "Type the next line and run it");
      bar.appendChild(runBtn);
    }
    if (isTask) {
      submitBtn = button("quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");
      againBtn = button("quiz-button pdf-secondary", "Start again", "Put the practice PC back to how the task started");
      undoBtn = button("quiz-button pdf-secondary", "Undo", "Get your work back");
      undoBtn.hidden = true;
      fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen", "Make the window bigger");
      fullBtn.setAttribute("aria-pressed", "false");
      [submitBtn, againBtn, undoBtn, fullBtn].forEach(function (b) { bar.appendChild(b); });
    }
    root.appendChild(bar);
    root.appendChild(status);
    root.appendChild(help);
    var result = null;
    if (isTask) { result = el("div", "pc-result"); result.hidden = true; result.tabIndex = -1; root.appendChild(result); }
    mount.appendChild(root);

    // Saves the file and types the commands that run it
    function runFile() {
      var m = pc.machine();
      pad.save();
      if (m.state !== "ready") { m.stop(); pc.update(); }
      (cmd.run && cmd.run.length ? cmd.run : [m.base(m.file || cmd.edit)]).forEach(function (line) {
        if (pc.machine().state === "ready") { pc.send(line); }
      });
      if (pc.machine().state !== "ready") { pc.focus(true); }
      showWindow();
    }
    function showWindow() { if (!pc.machine().edited) { kit.reveal(pc.node, false); } }
    if (runBtn) {
      runBtn.addEventListener("click", function () {
        if (hasFile) { runFile(); return; }
        if (!lines.length) { pc.focus(); return; }
        var m = pc.machine();
        if (m.state === "wait") { pc.press(""); }
        else {
          pc.send(lines[next]);
          next = (next + 1) % lines.length;
          mark();
        }
        if (pc.machine().state !== "ready") { pc.focus(true); }
        showWindow();
      });
    }

    function restore(saved) {   // saved: the text that machine.save() gave
      var m = newPc();
      if (saved) { m.load(saved); }
      pad.drop();
      pc.machine(m);
      if (hasFile) { pad.open(m.file, false); } else { pad.shut(); }
      showHelp(null);
    }
    function clearMarks() {
      mount.parentNode.querySelectorAll("[data-pc-check]").forEach(function (li) {
        li.classList.remove("is-pass", "is-fail");
        var old = li.querySelector(".pc-check-msg");
        if (old) { old.remove(); }
      });
    }

    /* --- Submit, Start again, Undo, Full screen --- */
    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", String(on));
      pad.repaint(); pc.update();
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    if (isTask) {
      submitBtn.addEventListener("click", function () {
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        pad.save(); keep(); clearMarks();
        var items = mount.parentNode.querySelectorAll("[data-pc-check]");
        var marks = Cmd.mark(task, pc.machine()), passed = marks.every(function (k) { return k.ok; });
        marks.forEach(function (k, i) {
          if (!items[i]) { return; }
          items[i].classList.add(k.ok ? "is-pass" : "is-fail");
          if (!k.ok) { items[i].appendChild(el("span", "pc-check-msg", k.message)); }
        });
        result.hidden = false;
        result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.innerHTML = passed ? "<p><strong>Great work!</strong> Your work passed every check.</p>"
          : "<p><strong>Not yet.</strong> Read the red notes in the list above" + (help.hidden ? "" : " and the yellow box") + ", change your work, then click Submit again.</p>";
        say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
        if (passed && opts.onPass) { opts.onPass(); }
        var scroll = function () { if (passed) { kit.revealFinish(pc.node); } else { kit.reveal(result, false); } };
        if (typing) { kit.waitForSettle(scroll); } else { scroll(); }
      });
      againBtn.addEventListener("click", function () {
        pad.save();
        var was = pc.machine().save();
        if (was !== "[]") { before = was; undoBtn.hidden = false; }
        restore(""); keep(); clearMarks(); result.hidden = true;
        say("The practice PC is back to how the task started." + (was !== "[]" ? " Click Undo to get your work back." : ""));
      });
      undoBtn.addEventListener("click", function () {
        if (before === null) { return; }
        restore(before); before = null; undoBtn.hidden = true; keep();
        say("Your work is back.");
      });
      fullBtn.addEventListener("click", function () {
        var on = !fullBox.classList.contains("hc-full");
        setFull(on);
        if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
        if (!on && document.fullscreenElement) { document.exitFullscreen().catch(function () { /* already closed */ }); }
      });
      document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });
    }
    pad.close.addEventListener("click", function () { pad.shut(); keep(); pc.focus(); });
    // Leaving the page: keep what is in Notepad
    if (isTask) { window.addEventListener("pagehide", function () { pad.save(); keep(); }); }

    /* --- Start: a new PC, or the saved work --- */
    var saved = "";
    if (isTask && opts.code) {
      try { if (Array.isArray(JSON.parse(opts.code))) { saved = opts.code; } } catch (e) { saved = ""; }
    }
    restore(saved);
    if (saved && saved !== "[]") { say("Your work from last time is back."); }

    /* --- The help ladder (js/py-course.js) puts the solution on the practice PC with these --- */
    var taskBox = isTask ? mount.closest("[data-pc-task]") : null;
    if (taskBox) {
      taskBox.wdPage = {
        get: function () { pad.save(); return pc.machine().save(); },
        set: function (v) { restore(v); keep(); },
        solve: function () {
          restore("");
          Cmd.solve(task, pc.machine());
          pc.machine().edited = null;
          if (hasFile) { pad.open(mainFile(), false); }
          pc.update(); keep(); clearMarks(); result.hidden = true;
        }
      };
    }

    return {
      focus: function (quiet) {
        if (isTask && hasFile) { pad.area.focus(quiet ? { preventScroll: true } : undefined); } else { pc.focus(quiet); }
      }
    };
  }

  G.CmdCourse = { colour: colour, editor: makeEditor };
  if (typeof module !== "undefined" && module.exports) { module.exports = G.CmdCourse; }
}(typeof window !== "undefined" ? window : globalThis));
