/* The VBA code box (Excel Expert, Section 9 Macros and VBA). Only the excel-expert/ pages load it. js/excel-course.js opens it for a task with "vba" (see makeEditor there).

   NOTHING RUNS HERE. The box holds text: the learner types or pastes a macro, and Submit reads the text and looks for the important lines. Nothing leaves the page.
   A task: "vba": {"start": [lines], "paste": true}. "solution" is the finished code. paste: the empty box asks for code from Excel.
   Checks (each has a label and a fail message, and never needs a cell):
     vba_whole  the code is complete: "name" is there as Sub name() ... End Sub, quotes are closed, and every For, If, With and Do has its end. The message says what is missing.
     vba_has    "re" (or one of the list "any") is found. Regular expressions, capitals do not matter. "in": "FormatReport" looks only inside that macro. "min": at least so many times.
     vba_lacks  "re" is not found.
   Before a check, tidy() takes out comments and extra spaces and joins lines that end with " _", because the recorder writes all of these.
   Example boxes (generate.py, pc_vba) with data-vba-copy get a Copy code button. */
(function () {
  "use strict";
  var DOC = typeof document !== "undefined" ? document : null;

  /* ---------- 1. Reading the code ---------- */
  function cutComment(line) {   // the line without its comment. A ' inside quotes is not a comment
    var q = false, i;
    for (i = 0; i < line.length; i++) {
      if (line.charAt(i) === '"') { q = !q; } else if (line.charAt(i) === "'" && !q) { return line.slice(0, i); }
    }
    return /^\s*Rem(\s|$)/i.test(line) ? "" : line;
  }
  function squeeze(line) {   // one space between words, but text in quotes stays as it is
    return line.split('"').map(function (p, i) { return i % 2 ? p : p.replace(/\s+/g, " "); }).join('"').trim();
  }
  function lines(code) {
    return String(code || "").replace(/\r\n?/g, "\n").replace(/\u00a0/g, " ").split("\n").map(cutComment).join("\n").replace(/ _[ \t]*\n/g, " ")
      .split("\n").map(squeeze).filter(function (l) { return l !== ""; });
  }
  function tidy(code) { return lines(code).join("\n"); }
  function macro(code, name) {   // the lines of one macro, or null
    var out = null, done = null;
    lines(code).forEach(function (l) {
      var m = /^(?:(?:Public|Private) )?Sub ([A-Za-z]\w*) ?(?:\(.*\))?$/i.exec(l);
      if (m && m[1].toLowerCase() === name.toLowerCase() && !done) { out = []; }
      if (out && !done) { out.push(l); if (/^End Sub$/i.test(l)) { done = out; } }
    });
    return done ? done.join("\n") : null;
  }
  var OPEN = [[/^(?:(?:Public|Private) )?Sub\b/i, "Sub", "End Sub"], [/^(?:(?:Public|Private) )?Function\b/i, "Function", "End Function"], [/^For\b/i, "For", "Next"],
    [/^If\b.*\bThen$/i, "If", "End If"], [/^With\b/i, "With", "End With"], [/^Do\b/i, "Do", "Loop"], [/^Select Case\b/i, "Select Case", "End Select"]];
  var CLOSE = [[/^End Sub$/i, "Sub"], [/^End Function$/i, "Function"], [/^Next\b/i, "For"], [/^End If$/i, "If"], [/^End With$/i, "With"], [/^Loop\b/i, "Do"], [/^End Select$/i, "Select Case"]];
  function endOf(kind) { return OPEN.filter(function (o) { return o[1] === kind; })[0][2]; }
  function problem(code, name) {   // "" or a sentence for the learner
    var all = lines(code), stack = [], why = "", subs = [];
    if (!all.length) { return "The box is empty."; }
    if (/[\u201c\u201d\u2018\u2019]/.test(all.join("\n"))) { return "The code has curly quotes. VBA needs straight quotes, like this: \""; }
    all.forEach(function (l) {
      var o, c, top = stack[stack.length - 1], m;
      if (why) { return; }
      if ((l.match(/"/g) || []).length % 2) { why = "A double quote is missing in this line: " + l; return; }
      m = /^(?:(?:Public|Private) )?Sub (.*)$/i.exec(l);
      if (m) {
        if (!/^[A-Za-z]\w* ?(\(.*\))?$/.test(m[1])) { why = "The macro name in this line is not right: " + l + ". A name starts with a letter and has no spaces."; return; }
        subs.push(m[1].replace(/ ?\(.*$/, "").toLowerCase());
      }
      c = CLOSE.filter(function (x) { return x[0].test(l); })[0];
      if (c) {
        if (!top) { why = l + " has no " + c[1] + " before it."; return; }
        if (top !== c[1]) { why = l + " comes too early. The " + top + " before it has no " + endOf(top) + "."; return; }
        stack.pop(); return;
      }
      if (/^If\b/i.test(l) && !/\bThen\b/i.test(l)) { why = "This line needs Then at the end: " + l; return; }
      if (/^Else(If\b.*)?$/i.test(l) && top !== "If") { why = "Else must be between If and End If."; return; }
      o = OPEN.filter(function (x) { return x[0].test(l); })[0];
      if (o) {
        if ((o[1] === "Sub" || o[1] === "Function") && stack.length) { why = "The macro before this line has no End Sub: " + l; return; }
        stack.push(o[1]);
      } else if (!stack.length && !/^(Option|Dim|Private|Public|Const|Attribute)\b/i.test(l)) { why = "This line is not inside a macro: " + l; }
    });
    if (!why && stack.length) { why = "There is a " + stack[stack.length - 1] + " with no " + endOf(stack[stack.length - 1]) + "."; }
    if (!why && name && subs.indexOf(name.toLowerCase()) === -1) { why = subs.length ? "There is no macro with the name " + name + ". Check the name in the Sub line." : "The code needs a line with Sub " + name + "() and a line with End Sub."; }
    return why;
  }
  function count(text, re) { return (text.match(new RegExp(re, "gim")) || []).length; }
  function mark(checks, code) {
    var text = tidy(code);
    return checks.map(function (c) {
      if (c.type === "vba_whole") { var p = problem(code, c.name); return { ok: !p, message: p }; }
      var part = c["in"] ? macro(code, c["in"]) : text, any = c.any || [c.re], ok;
      if (part === null) { return { ok: false, message: "There is no complete macro with the name " + c["in"] + "." }; }
      ok = c.type === "vba_lacks" ? !!text && !any.some(function (r) { return count(part, r) > 0; }) : any.some(function (r) { return count(part, r) >= (c.min || 1); });
      return { ok: ok, message: ok ? "" : c.fail };
    });
  }

  /* ---------- 2. Colours (the same words as PC_VBA_WORDS in generate.py) ---------- */
  var WORDS = "Sub|End|Function|Dim|As|Long|String|Integer|Double|Boolean|If|Then|Else|ElseIf|For|To|Step|Next|Each|In|With|Do|While|Until|Loop|Select|Case|Set|And|Or|Not|True|False|Option|Explicit|Exit|Public|Private|Const|Nothing";
  var TOKEN = new RegExp("('.*)|(\"[^\"\\n]*\"?)|(\\b\\d+(?:\\.\\d+)?\\b)|(\\.\\w+)|(\\b(?:" + WORDS + ")\\b)", "g");
  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function colour(code) {
    var out = "", at = 0;
    String(code).replace(TOKEN, function (all, com, str, num, dot, kw, pos) {
      out += esc(code.slice(at, pos)) + (dot ? esc(dot) : '<span class="' + (com ? "ce-com" : str ? "ce-str" : num ? "ce-num" : "ce-kw") + '">' + esc(all) + "</span>");
      at = pos + all.length;
      return all;
    });
    return out + esc(code.slice(at));
  }

  /* ---------- 3. The box in a task ---------- */
  function editor(mount, opts, kit) {
    var task = opts.task, el = kit.el, first = (task.vba.start || []).join("\n"), before = null;
    var box = mount.closest("[data-pc-task]"), items = box.querySelectorAll("[data-pc-check]"), id = "vba-" + opts.taskId;
    var root = el("div", "ce vba-box"), label = el("label", "vba-label", task.vba.paste ? "Paste your code here:" : "VBA code:");
    label.htmlFor = id;
    var wrap = el("div", "vba-wrap ce-codewrap"), pre = el("pre", "ce-highlight"), area = el("textarea", "ce-area");
    pre.setAttribute("aria-hidden", "true");
    area.id = id; area.spellcheck = false; area.wrap = "off";
    ["autocapitalize", "autocomplete", "autocorrect"].forEach(function (a) { area.setAttribute(a, "off"); });
    if (task.vba.paste) { area.placeholder = "Sub ...()"; }
    wrap.appendChild(pre); wrap.appendChild(area);
    var tools = el("div", "pc-tools vba-tools"), submit = el("button", "quiz-button pc-submit", "✓ Submit"), reset = el("button", "py-linkbtn", task.vba.paste ? "Clear the box" : "Reset code"), undo = el("button", "py-linkbtn", "Undo");
    var status = el("p", "vba-status"), result = el("div", "pc-result"), row = el("p", "pc-reset-row");
    submit.type = reset.type = undo.type = "button";
    submit.setAttribute("data-pc-action", "");
    status.setAttribute("role", "status");
    undo.hidden = true; result.hidden = true; result.tabIndex = -1;
    tools.appendChild(submit); row.appendChild(undo); row.appendChild(reset);
    [label, wrap, tools, status, result, row].forEach(function (n) { root.appendChild(n); });
    mount.appendChild(root);

    function paint() { pre.innerHTML = colour(area.value) + "\n"; follow(); }
    function follow() { pre.scrollTop = area.scrollTop; pre.scrollLeft = area.scrollLeft; }
    function keep() { kit.progress.code[opts.taskId] = area.value === first ? "" : area.value; kit.saveProgress(true); }
    function put(t) { area.value = t; paint(); keep(); }
    area.addEventListener("scroll", follow);
    area.addEventListener("input", function () { paint(); keep(); undo.hidden = true; });
    reset.addEventListener("click", function () { before = area.value; put(first); undo.hidden = false; status.textContent = task.vba.paste ? "The box is empty." : "The code is back to how it started."; });
    undo.addEventListener("click", function () { put(before); undo.hidden = true; status.textContent = "Your code is back."; });
    submit.addEventListener("click", function () {
      if (box.examSaved && box.examSaved(result)) { status.textContent = "Submitted."; return; }   // a practice exam is on (js/excel-exam.js): no marks yet
      var typing = (kit.closeKeyboard ? kit.closeKeyboard() : false), marks = mark(task.checks || [], area.value), passed = marks.every(function (m) { return m.ok; });
      items.forEach(function (li, k) {
        var old = li.querySelector(".pc-check-msg"), m = marks[k];
        li.classList.remove("is-pass", "is-fail");
        if (old) { old.remove(); }
        li.classList.add(m.ok ? "is-pass" : "is-fail");
        if (!m.ok) { li.appendChild(el("span", "pc-check-msg", m.message)); }
      });
      result.hidden = false;
      result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
      result.innerHTML = passed ? "<p><strong>Great work!</strong> Your code has every important line.</p>"
        : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your code, then click Submit again.</p>";
      status.textContent = passed ? "Every check passed." : "Some checks did not pass yet.";
      if (passed && opts.onPass) { opts.onPass(); }
      var go = function () { if (passed && kit.revealFinish) { kit.revealFinish(root); } else if (kit.reveal) { kit.reveal(result, false); } };
      if (typing && kit.waitForSettle) { kit.waitForSettle(go); } else { go(); }
    });
    box.xlMark = function () { return mark(task.checks || [], area.value); };
    box.xlSheet = { get: function () { return area.value; }, set: put, what: "code box", mine: "code" };   // the help steps in js/py-course.js copy a solution in with these
    area.value = opts.code || first;
    paint();
    if (opts.code) { status.textContent = "Your saved code is back from last time."; }
    return { focus: function (quiet) { area.focus(quiet ? { preventScroll: true } : undefined); } };
  }

  /* ---------- 4. Copy code buttons on the examples ---------- */
  function initCopy() {
    DOC.querySelectorAll("[data-vba-copy]").forEach(function (box) {
      var b = DOC.createElement("button"), code = box.querySelector("code"), said = DOC.createElement("span");
      b.type = "button"; b.className = "quiz-button pdf-secondary vba-copy"; b.textContent = "Copy code";
      said.className = "vba-status"; said.setAttribute("role", "status");
      b.addEventListener("click", function () {
        function pick() { var r = DOC.createRange(), s = window.getSelection(); r.selectNodeContents(code); s.removeAllRanges(); s.addRange(r); said.textContent = "The code is selected. Press Ctrl + C to copy it."; }
        if (!navigator.clipboard || !navigator.clipboard.writeText) { pick(); return; }
        navigator.clipboard.writeText(code.textContent).then(function () { said.textContent = "Copied. Paste it into a module in Excel."; }, pick);
      });
      box.appendChild(b); box.appendChild(said);
    });
  }
  if (DOC) { if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initCopy); } else { initCopy(); } }

  var api = { editor: editor, mark: mark, problem: problem, tidy: tidy, colour: colour };
  if (typeof window !== "undefined") { window.ExcelVba = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
