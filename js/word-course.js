/* Word Basic course (word-course/ pages, built by generate.py from content/word-course).
   A page that works like Word's, used by the lesson player in js/py-course.js (window.WordCourse). It must load before py-course.js.

   How it works: the document is data, a list of paragraphs {t: text, k: locked}. Keys and buttons change the data and the page is
   drawn again. Typing that a browser will not let us handle ourselves (phone keyboards, accents, handwriting) is read back from the
   page into the data. Checks read the data, never the HTML, so results are the same in every browser.

   Parts of this file:
   1. The document as data: positions, replace (with locked paragraphs), words, saved work
   2. Checks for Submit: text, paragraphs, words, no_blank_lines, no_space_padding, saved
   3. Solutions as text, and colours for code boxes (none: Word has no code)
   4. The page: drawing it, finding the cursor, typing, phone keyboards, undo and redo, Show/Hide marks, Save box
   5. Task editor (Submit, Full screen, Reset, Undo reset) and examples on the page ([data-wd-doc])

   A position is a number: every character counts 1, and so does the end of each paragraph. "\v" inside a paragraph is a line break
   (Shift + Enter).

   Content format (content/word-course/section-N.json), for a code step or an example:
     "doc": { "paras": ["Dear Ana,", {"t": "Type under this line.", "lock": true}] }
   Locked paragraphs are tinted and cannot be changed. More options:
     "history": [[...paras], ...]  earlier versions of the page, oldest first: Undo goes back to them (lesson on Undo)
     "marks": true                 starts with paragraph marks and spaces showing
     "resize": true                adds a Narrow page button, to watch word wrap
     "save": {"folders": ["Documents", "School"], "name": "Document1"}   adds Save and the Save As box (a folder whose name starts
                                   with "OneDrive" turns AutoSave on). "saved": {"name", "folder"} in it starts with a saved file
   A task's "solution" is the finished page, one line for each paragraph, locked ones too. A last line such as
   "[Save as club-notice in School]" saves the page. */
(function () {
  "use strict";

  /* ---------- 1. The document as data ---------- */

  function clean(t) { return String(t == null ? "" : t).replace(/\u00a0/g, " ").replace(/[\u200b\ufeff]/g, "").replace(/\r\n?/g, "\n"); }
  function para(p) { return typeof p === "string" ? { t: clean(p).replace(/\n/g, "\u000b"), k: false } : { t: clean(p.t).replace(/\n/g, "\u000b"), k: !!(p.lock || p.k) }; }
  function startParas(doc) { var l = ((doc && doc.paras) || []).map(para); return l.length ? l : [para("")]; }
  function copy(paras) { return paras.map(function (p) { return { t: p.t, k: p.k }; }); }
  function textOf(paras) { return paras.map(function (p) { return p.t; }).join("\n"); }
  function same(a, b) { return textOf(a) === textOf(b); }

  function find(paras, pos) {   // position -> {i: paragraph, o: place in it}
    for (var i = 0; i < paras.length; i++) {
      if (pos <= paras[i].t.length) { return { i: i, o: Math.max(0, pos) }; }
      pos -= paras[i].t.length + 1;
    }
    var last = paras.length - 1;
    return { i: last, o: paras[last].t.length };
  }

  /* Puts text in place of the characters from a to b. "\n" in text starts a new paragraph. Returns the new list of paragraphs, or
     null if a locked paragraph would change or go. A new paragraph can always start above or below a locked one. */
  function replace(paras, a, b, text) {
    var s = find(paras, a), e = find(paras, b), i = s.i, j = e.i, k;
    for (k = i + 1; k < j; k++) { if (paras[k].k) { return null; } }
    var parts = (paras[i].t.slice(0, s.o) + clean(text) + paras[j].t.slice(e.o)).split("\n");
    var made = parts.map(function (t) { return { t: t, k: false }; });
    var first = paras[i].k, last = j !== i && paras[j].k;
    if (first && i === j) {
      if (made[0].t === paras[i].t) { made[0].k = true; }
      else if (made[made.length - 1].t === paras[i].t) { made[made.length - 1].k = true; }
      else { return null; }
    } else {
      if (first && last && made.length < 2) { return null; }
      if (first) { if (made[0].t !== paras[i].t) { return null; } made[0].k = true; }
      if (last) { if (made[made.length - 1].t !== paras[j].t) { return null; } made[made.length - 1].k = true; }
    }
    return copy(paras.slice(0, i)).concat(made, copy(paras.slice(j + 1)));
  }

  function countWords(paras) { var m = textOf(paras).match(/[^\s\u000b]+/g); return m ? m.length : 0; }

  var SEG = typeof Intl !== "undefined" && Intl.Segmenter ? new Intl.Segmenter(undefined, { granularity: "grapheme" }) : null;
  function charBefore(text, pos) {   // where the character before pos starts (an emoji can be several units long)
    if (pos <= 0) { return 0; }
    var from = Math.max(0, pos - 40), bit = text.slice(from, pos), at = pos - 1;
    if (SEG) { Array.from(SEG.segment(bit)).forEach(function (s) { at = from + s.index; }); return at; }
    return /[\udc00-\udfff]/.test(text.charAt(pos - 1)) && pos > 1 ? pos - 2 : pos - 1;
  }
  function charAfter(text, pos) {
    if (pos >= text.length) { return text.length; }
    if (SEG) { var f = SEG.segment(text.slice(pos, pos + 40))[Symbol.iterator]().next().value; return pos + f.segment.length; }
    return /[\ud800-\udbff]/.test(text.charAt(pos)) ? pos + 2 : pos + 1;
  }
  function wordBefore(text, pos) {   // Ctrl + Backspace
    if (pos > 0 && text.charAt(pos - 1) === "\n") { return pos - 1; }
    var m = /(?:[^\s\u000b]+[ \t\u000b]*|[ \t\u000b]+)$/.exec(text.slice(0, pos));
    return m ? pos - m[0].length : Math.max(0, pos - 1);
  }
  function wordAfter(text, pos) {    // Ctrl + Delete
    if (text.charAt(pos) === "\n") { return pos + 1; }
    var m = /^(?:[^\s\u000b]+[ \t\u000b]*|[ \t\u000b]+)/.exec(text.slice(pos));
    return m ? pos + m[0].length : Math.min(text.length, pos + 1);
  }

  /* Work kept in the browser: {"p": [text or [text, 1] if locked], "s": what was saved}. Old work whose locked paragraphs no longer match the
     lesson (the lesson was changed) is left out. */
  function readEdits(code, start) {
    if (!code) { return null; }
    var e = code;
    if (typeof code === "string") { try { e = JSON.parse(code); } catch (err) { return null; } }
    if (!e || !Array.isArray(e.p) || !e.p.length) { return null; }
    var list = e.p.map(function (x) { return Array.isArray(x) ? { t: String(x[0]), k: !!x[1] } : { t: String(x), k: false }; });
    var locks = function (l) { return l.filter(function (p) { return p.k; }).map(function (p) { return p.t; }).join("\n"); };
    if (locks(list) !== locks(start)) { return null; }
    var s = e.s && typeof e.s === "object" && e.s.name ? { name: String(e.s.name), folder: String(e.s.folder || ""), text: String(e.s.text || "") } : null;
    return { paras: list, saved: s };
  }
  function startSaved(doc) {   // "save": {"saved": {"name", "folder"}}: the page starts as a file that is already saved
    var s = doc && doc.save && doc.save.saved;
    return s ? { name: s.name, folder: s.folder, text: textOf(startParas(doc)) } : null;
  }
  function writeEdits(paras, saved, start, first) {   // first: what was saved at the start (startSaved)
    if (same(paras, start) && JSON.stringify(saved || null) === JSON.stringify(first || null)) { return ""; }
    var e = { p: paras.map(function (p) { return p.k ? [p.t, 1] : p.t; }) };
    if (saved) { e.s = saved; }
    return JSON.stringify(e);
  }

  /* File names */
  function badName(name) {   // what is wrong with a file name, or ""
    if (!name.trim()) { return "Type a file name first."; }
    var m = /[\\\/:*?"<>|]/.exec(name);
    return m ? "A file name cannot have " + m[0] + " in it. Take it out and try again." : "";
  }
  function bareName(name) { return String(name).trim().replace(/\.docx$/i, "").trim(); }
  function isCloud(folder) { return /^OneDrive/i.test(folder || ""); }

  /* ---------- 2. Checks for Submit ---------- */

  // Capital letters, curly quotes, long dashes and extra spaces do not matter, unless a check has "exact": true (then only spaces at the ends)
  function plain(s) { return clean(s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/[\u2013\u2014]/g, "-").replace(/\u2026/g, "..."); }
  function loose(s) { return plain(s).toLowerCase().replace(/[\s\u000b]+/g, " ").replace(/ ([.,!?;:])/g, "$1").trim(); }
  function strict(s) { return plain(s).replace(/^[ \u000b]+|[ \u000b]+$/g, ""); }
  function nameKey(s) { return loose(bareName(s)).replace(/[-_ ]+/g, " "); }
  function short(t) { t = t.replace(/\u000b/g, " "); return t.length > 60 ? t.slice(0, 57) + "..." : t; }

  /* checks: see WORD_CHECK_TYPES in generate.py. ex.saved: {name, folder, text} or null. Returns [{ok, message}]. "{got}" in a fail message is
     what was found. */
  function runChecks(checks, paras, ex) {
    var full = paras.filter(function (p) { return p.t.trim() !== ""; });
    var saved = (ex && ex.saved) || null;
    return checks.map(function (c) {
      var ok = false, got = "", norm = c.exact ? strict : loose;
      if (c.type === "text") {
        var where = c.para ? (full[c.para - 1] ? full[c.para - 1].t : "") : textOf(paras).replace(/\n/g, c.exact ? "\n" : " ");
        var t = norm(where);
        ok = "is" in c ? t === norm(c.is) : "lacks" in c ? t.indexOf(norm(c.lacks)) < 0 : t.indexOf(norm(c.has)) >= 0 && (c.has !== "" || t !== "");
        got = where.trim() ? "\u201c" + short(where.trim()) + "\u201d" : "nothing yet";
      } else if (c.type === "paragraphs" || c.type === "words") {
        var n = c.type === "words" ? countWords(paras) : full.length;
        ok = ("is" in c ? n === c.is : true) && ("min" in c ? n >= c.min : true) && ("max" in c ? n <= c.max : true);
        got = String(n);
      } else if (c.type === "no_blank_lines") {   // Enter pressed to make a gap. An empty last line is fine
        var list = paras.slice();
        while (list.length > 1 && list[list.length - 1].t.trim() === "") { list.pop(); }
        var blanks = list.filter(function (p) { return p.t.trim() === ""; }).length;
        ok = blanks === 0;
        got = String(blanks);
      } else if (c.type === "no_space_padding") {   // spaces used to move text along
        var pad = paras.filter(function (p) { return /^ {2,}\S| {3,}\S/.test(p.t); }).length;
        ok = pad === 0;
        got = String(pad);
      } else if (c.type === "saved") {
        if (!saved) { got = "is not saved yet"; }
        else if ("folder" in c && loose(saved.folder) !== loose(c.folder)) { got = "is in the folder " + saved.folder; }
        else if ("name" in c && nameKey(saved.name) !== nameKey(c.name) || "has" in c && nameKey(saved.name).indexOf(nameKey(c.has)) < 0) { got = "is called " + saved.name + ".docx"; }
        else if (saved.text !== textOf(paras)) { got = "has changes you made after the last save"; }
        else { ok = true; }
      }
      return { ok: ok, message: ok ? "" : String(c.fail || "").split("{got}").join(got) };
    });
  }

  /* ---------- 3. Solutions as text ---------- */

  function parseSolution(lines, start) {   // -> {paras, save: {name, folder} or null}
    if (typeof lines === "string") { lines = lines.split("\n"); }
    var save = null, out = [], locked = (start || []).filter(function (p) { return p.k; }).map(function (p) { return p.t; });
    lines.forEach(function (l) {
      var m = /^\[Save as (.+) in (.+)\]$/.exec(l);
      if (m) { save = { name: m[1], folder: m[2] }; return; }
      var k = locked.length && locked[0] === clean(l);
      if (k) { locked.shift(); }
      out.push({ t: clean(l), k: k });
    });
    return { paras: out.length ? out : [para("")], save: save, missing: locked };
  }
  function escHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }

  /* ---------- 4. The page ---------- */

  var DOC = typeof document !== "undefined" ? document : null;
  var MAC = typeof navigator !== "undefined" && /Mac|iPhone|iPad/.test(navigator.platform || "");
  var UNDO_MAX = 100;

  function elx(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined) { e.textContent = text; }
    return e;
  }

  var ICON = {
    undo: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6L4 11l5 5M4 11h10a5 5 0 0 1 0 10h-3"/></svg>',
    redo: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l5 5-5 5M20 11H10a5 5 0 0 0 0 10h3"/></svg>',
    save: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6"/></svg>'
  };

  // --- Reading the page: every browser keeps typed text a little differently, so positions are worked out from the text itself
  function isBreak(n) { return n.nodeType === 1 && n.nodeName === "BR"; }
  function lenOf(n) {
    if (n.nodeType === 3) { return n.data.replace(/[\u200b\ufeff]/g, "").length; }
    if (isBreak(n)) { return n.hasAttribute("data-lb") ? 1 : 0; }
    var t = 0;
    for (var c = n.firstChild; c; c = c.nextSibling) { t += lenOf(c); }
    return t;
  }
  function readNode(n) {
    if (n.nodeType === 3) { return clean(n.data); }
    if (isBreak(n)) { return n.hasAttribute("data-lb") ? "\u000b" : ""; }
    var t = "";
    for (var c = n.firstChild; c; c = c.nextSibling) { t += readNode(c); }
    return t;
  }
  function readPage(page) {   // the text on the page, one line for each block
    var out = [];
    for (var c = page.firstChild; c; c = c.nextSibling) { out.push(readNode(c)); }
    return out.join("\n");
  }
  function placeOf(page, node, off) {   // a place in the page's HTML -> a position
    var total = 0, c, k;
    if (node === page) {
      for (k = 0, c = page.firstChild; c && k < off; c = c.nextSibling, k++) { total += lenOf(c) + 1; }
      return c ? total : Math.max(0, total - 1);
    }
    for (c = page.firstChild; c && !c.contains(node); c = c.nextSibling) { total += lenOf(c) + 1; }
    if (!c) { return null; }
    (function walk(n) {
      if (n === node) {
        if (n.nodeType === 3) { total += clean(n.data.slice(0, off)).length; }
        else { for (var i = 0; i < off && i < n.childNodes.length; i++) { total += lenOf(n.childNodes[i]); } }
        return true;
      }
      if (n.nodeType === 3 || isBreak(n)) { total += lenOf(n); return false; }
      for (var ch = n.firstChild; ch; ch = ch.nextSibling) { if (walk(ch)) { return true; } }
      return false;
    }(c));
    return total;
  }
  function placeAt(page, paras, pos) {   // a position -> a place in the page's HTML
    var f = find(paras, pos), p = page.childNodes[f.i], rest = f.o, hit = null;
    if (!p) { return { node: page, off: 0 }; }
    (function walk(n) {
      if (hit) { return; }
      if (n.nodeType === 3) { if (rest <= n.data.length) { hit = { node: n, off: rest }; } else { rest -= n.data.length; } return; }
      if (isBreak(n)) {
        if (n.hasAttribute("data-lb")) {
          if (rest === 0) { hit = { node: n.parentNode, off: Array.prototype.indexOf.call(n.parentNode.childNodes, n) }; return; }
          rest -= 1;
          if (rest === 0 && !(n.nextSibling && !isBreak(n.nextSibling))) { hit = { node: n.parentNode, off: Array.prototype.indexOf.call(n.parentNode.childNodes, n) + 1 }; }
        }
        return;
      }
      for (var c = n.firstChild; c && !hit; c = c.nextSibling) { walk(c); }
    }(p));
    return hit || { node: p, off: 0 };
  }

  /* Builds one Word-style page in mount. o: { doc, edits (saved work), task, kit, onChange(code), noHelp }. */
  function buildPage(mount, o) {
    var cfg = o.doc || {}, kit = o.kit || {};
    var start = startParas(cfg);
    var paras = copy(start), saved = null, undo = [], redo = [], sel = { a: 0, b: 0 }, marks = !!cfg.marks, lastKind = "", composing = false, before = null;
    var android = /Android/i.test(navigator.userAgent);

    // --- The window: title bar, buttons, page, status bar
    var root = elx("div", "wd" + (o.task ? " wd--task" : ""));
    var app = elx("div", "wd-app");
    var titleBar = elx("div", "wd-title"), fileName = elx("span", "wd-file"), saveState = elx("span", "wd-savestate");
    titleBar.appendChild(fileName);
    titleBar.appendChild(saveState);
    var ribbon = elx("div", "wd-ribbon");
    ribbon.setAttribute("role", "group");
    ribbon.setAttribute("aria-label", "Page buttons");
    function ribbonButton(cls, label, icon, title, fn) {
      var b = elx("button", "wd-rb " + cls);
      b.type = "button";
      b.innerHTML = (icon || "") + (label ? "<span>" + label + "</span>" : "");
      b.title = title;
      b.setAttribute("aria-label", title);
      b.addEventListener("mousedown", function (e) { e.preventDefault(); });   // the cursor stays in the page (and a phone's keyboard stays open)
      b.addEventListener("click", fn);
      ribbon.appendChild(b);
      return b;
    }
    var saveBtn = cfg.save ? ribbonButton("wd-rb-save", "Save", ICON.save, "Save (Ctrl + S)", function () { doSave(); }) : null;
    var undoBtn = ribbonButton("wd-rb-undo", "Undo", ICON.undo, "Undo (Ctrl + Z)", function () { goBack(); });
    var redoBtn = ribbonButton("wd-rb-redo", "Redo", ICON.redo, "Redo (Ctrl + Y)", function () { goForward(); });
    var markBtn = ribbonButton("wd-rb-marks", "\u00b6", "", "Show or hide paragraph marks and spaces", function () { setMarks(!marks); });
    markBtn.setAttribute("aria-pressed", "false");
    var wideBtn = cfg.resize ? ribbonButton("wd-rb-wide", "Narrow page", "", "Make the page narrower or wider", function () {
      var on = page.classList.toggle("is-narrow");
      wideBtn.firstChild.textContent = on ? "Wide page" : "Narrow page";
      say(on ? "The page is narrow. The words moved to new lines by themselves." : "The page is wide again. The words moved back by themselves.");
    }) : null;
    if (wideBtn) { wideBtn.removeAttribute("aria-label"); }

    var saveBox = elx("div", "wd-savebox");
    saveBox.hidden = true;
    var desk = elx("div", "wd-desk");
    var page = elx("div", "wd-page");
    page.setAttribute("contenteditable", "true");
    page.setAttribute("role", "textbox");
    page.setAttribute("aria-multiline", "true");
    page.setAttribute("aria-label", "Word page. Click here and type.");
    page.setAttribute("spellcheck", "false");
    page.setAttribute("autocorrect", "off");
    page.setAttribute("autocomplete", "off");
    page.setAttribute("autocapitalize", "off");
    page.setAttribute("translate", "no");
    page.setAttribute("data-gramm", "false");   // Grammarly would change the page
    desk.appendChild(page);
    var bar = elx("div", "wd-statusbar"), wordsEl = elx("span", null, "");
    bar.appendChild(elx("span", null, "Page 1 of 1"));
    bar.appendChild(wordsEl);
    [titleBar, ribbon, saveBox, desk, bar].forEach(function (x) { app.appendChild(x); });
    root.appendChild(app);

    // Touch screens: phone keyboards have no Delete key and no arrow keys
    var keys = elx("div", "wd-keys");
    keys.setAttribute("role", "group");
    keys.setAttribute("aria-label", "Keys");
    [["\u25c0", "Move left", function () { move(charBefore(text(), sel.a !== sel.b ? sel.a + 1 : sel.a)); }],
      ["\u25b6", "Move right", function () { move(charAfter(text(), sel.a !== sel.b ? sel.b - 1 : sel.b)); }],
      ["Backspace", "Backspace", function () { erase("back"); }], ["Delete", "Delete", function () { erase("fwd"); }]].forEach(function (d) {
      var b = elx("button", "wd-key", d[0]);
      b.type = "button";
      b.setAttribute("aria-label", d[1]);
      b.addEventListener("mousedown", function (e) { e.preventDefault(); });
      b.addEventListener("click", function () { if (composing) { finish(); } d[2](); });
      keys.appendChild(b);
    });
    root.appendChild(keys);
    if (!o.noHelp) {
      root.appendChild(elx("p", "wd-keynote", "Click or tap the page, then type." + (start.some(function (p) { return p.k; }) ? " Text with a grey background is locked." : "")));
    }
    var status = elx("p", "pc-status wd-status");
    status.setAttribute("role", "status");
    var tools = elx("div", "pc-toolbar wd-tools");
    root.appendChild(tools);
    root.appendChild(status);
    mount.appendChild(root);
    function say(t, bad) { status.textContent = t || ""; status.classList.toggle("ce-bad", !!bad); }
    function text() { return textOf(paras); }

    // --- Drawing. Only paragraphs that look different are drawn again, so a phone keyboard is not disturbed while it is writing a word
    function lineHtml(t) {
      var h = t.split("\u000b").map(function (bit) {
        return marks ? escHtml(bit).replace(/ /g, '<span class="wd-sp"> </span>') : escHtml(bit);
      }).join('<br data-lb="">');
      return h === "" || /\u000b$/.test(t) ? h + "<br>" : h;
    }
    function draw() {
      if (!composing) { drawPage(); }   // never while a phone keyboard is in the middle of a word
      page.classList.toggle("has-marks", marks);
      var n = countWords(paras);
      wordsEl.textContent = n + (n === 1 ? " word" : " words");
      undoBtn.disabled = !undo.length;
      redoBtn.disabled = !redo.length;
      drawTitle();
    }
    function drawPage() {
      paras.forEach(function (p, i) {
        var node = page.childNodes[i], want = lineHtml(p.t), cls = "wd-p" + (p.k ? " is-locked" : "") + (p.t === "" ? " is-empty" : "");
        if (!node || node.nodeName !== "P") {
          var fresh = elx("p");
          if (node) { page.replaceChild(fresh, node); } else { page.appendChild(fresh); }
          node = fresh;
        }
        if (node.innerHTML !== want) { node.innerHTML = want; }
        if (node.className !== cls) { node.className = cls; }
        if (node.hasAttribute("style")) { node.removeAttribute("style"); }
      });
      while (page.childNodes.length > paras.length) { page.removeChild(page.lastChild); }
    }
    function drawTitle() {
      fileName.textContent = (saved ? saved.name + ".docx" : (cfg.save && cfg.save.name) || "Document1") + " - Word";
      saveState.textContent = !cfg.save ? "" : !saved ? "Not saved yet" : isCloud(saved.folder) ? "AutoSave: On. Saved to " + saved.folder : saved.text === text() ? "Saved to " + saved.folder : "Changes not saved";
      saveState.classList.toggle("is-off", !!cfg.save && (!saved || saved.text !== text()));
    }
    function focused() { return DOC.activeElement === page; }
    function readSel() {   // the cursor or selection on the page -> sel
      var s = window.getSelection();
      if (!s || !s.rangeCount || !page.contains(s.anchorNode) || !page.contains(s.focusNode)) { return false; }
      var a = placeOf(page, s.anchorNode, s.anchorOffset), b = placeOf(page, s.focusNode, s.focusOffset);
      if (a === null || b === null) { return false; }
      sel = { a: Math.min(a, b), b: Math.max(a, b) };
      return true;
    }
    function showSel() {   // sel -> the cursor on the page
      if (!focused()) { return; }
      var a = placeAt(page, paras, sel.a), b = sel.b === sel.a ? a : placeAt(page, paras, sel.b), s = window.getSelection();
      if (s.rangeCount && s.anchorNode === a.node && s.anchorOffset === a.off && s.focusNode === b.node && s.focusOffset === b.off) { return; }
      s.setBaseAndExtent(a.node, a.off, b.node, b.off);
    }
    function follow() {   // keeps the cursor above a phone's keyboard and below the site header
      if (!focused()) { return; }
      var s = window.getSelection();
      if (!s.rangeCount) { return; }
      var r = s.getRangeAt(0).getBoundingClientRect(), f = find(paras, sel.b);
      if (!r.height) { r = (page.childNodes[f.i] || page).getBoundingClientRect(); }
      var vv = window.visualViewport, low = vv ? vv.offsetTop + vv.height : window.innerHeight, high = (vv ? vv.offsetTop : 0) + 80;
      var d = r.bottom > low - 24 ? r.bottom - low + 48 : r.top < high ? r.top - high : 0;
      if (d && root.closest(".hc-full")) { page.parentNode.scrollTop += d; } else if (d) { window.scrollBy({ top: d, behavior: "instant" }); }
    }
    function move(pos) { sel = { a: pos, b: pos }; lastKind = ""; if (!focused()) { page.focus({ preventScroll: true }); } showSel(); follow(); }

    // --- Changing the document. Every change goes through change(), which keeps the old version for Undo
    function changed() {
      if (saved && isCloud(saved.folder)) { saved.text = text(); }   // AutoSave
      draw();
      if (o.onChange) { o.onChange(writeEdits(paras, saved, start, startSaved(cfg))); }
    }
    function change(a, b, put, kind) {
      var next = replace(paras, a, b, put);
      if (!next) {
        say("That text is part of the question, so it is locked. Type above it or below it: press Enter to start a new paragraph.", true);
        return false;
      }
      if (textOf(next) === text()) { return true; }
      // Undo takes back one word at a time, or one run of Backspace or Delete
      var old = text(), join = kind && kind === lastKind && sel.a === a && !redo.length && undo.length &&
        !(kind === "type" && /\S/.test(put) && /[\s\u000b]$/.test(old.slice(0, a)));
      if (kind === "back" && kind === lastKind && sel.a === b) { join = undo.length > 0; }
      if (!join) { undo.push({ p: paras, a: sel.a, b: sel.b }); if (undo.length > UNDO_MAX) { undo.shift(); } }
      redo = [];
      paras = next;
      var at = a + clean(put).length;
      sel = { a: at, b: at };
      lastKind = kind || "";
      if (status.classList.contains("ce-bad")) { say(""); }
      changed();
      return true;
    }
    function edit(a, b, put, kind) { change(a, b, put, kind); draw(); showSel(); follow(); }
    function erase(how) {
      var t = text(), a = sel.a, b = sel.b;
      if (a === b) {
        if (how === "back") { a = charBefore(t, b); } else if (how === "fwd") { b = charAfter(t, a); }
        else if (how === "wordback") { a = wordBefore(t, b); } else if (how === "wordfwd") { b = wordAfter(t, a); }
      }
      if (a === b) { return; }
      edit(a, b, "", how === "back" || how === "fwd" ? how : "");
    }
    function swap(from, to, word) {
      if (composing) { finish(); }
      if (!from.length) { say("There is nothing to " + word + "."); return; }
      to.push({ p: paras, a: sel.a, b: sel.b });
      var v = from.pop();
      paras = v.p;
      sel = { a: v.a, b: v.b };
      lastKind = "";
      changed();
      showSel();
      follow();
      say(word === "undo" ? "Undone. Redo brings it back." : "Redone.");
    }
    function goBack() { swap(undo, redo, "undo"); }
    function goForward() { swap(redo, undo, "redo"); }
    function setMarks(on) {
      marks = on;
      markBtn.setAttribute("aria-pressed", on ? "true" : "false");
      draw();
      showSel();
      say(on ? "Marks are showing: a dot for each space and \u00b6 at the end of each paragraph. They do not print." : "Marks are hidden.");
    }

    /* Phone keyboards, accents and some spelling tools write on the page themselves. We compare the page with the data and make the
       same change to the data. If it touched locked text, the page is drawn again as it was. */
    function readBack() {
      var now = readPage(page), old = text();
      if (now === old) { readSel(); return; }
      var a = 0, x = old.length, y = now.length;
      while (a < x && a < y && old.charAt(a) === now.charAt(a)) { a++; }
      while (x > a && y > a && old.charAt(x - 1) === now.charAt(y - 1)) { x--; y--; }
      readSel();
      var caret = sel, put = now.slice(a, y);
      sel = before || { a: x, b: x };
      var ok = change(a, x, put, put && a === x ? "type" : "");
      if (ok) { sel = caret; }
      before = null;
      if (!ok) { composing = false; draw(); showSel(); }
    }
    function finish() {   // a word being written by a phone keyboard is finished
      composing = false;
      readBack();
      draw();
      showSel();
    }

    page.addEventListener("beforeinput", function (e) {
      var type = e.inputType || "";
      if (composing && !/^(insertParagraph|insertLineBreak|history)/.test(type)) { return; }
      if (type === "insertCompositionText") { return; }
      readSel();
      before = { a: sel.a, b: sel.b };
      if (!e.cancelable) { return; }   // the browser makes this change; the input event reads it back
      if (android && (type === "insertText" || type === "deleteContentBackward") && sel.a === sel.b && type !== "insertParagraph") {
        if (!(type === "deleteContentBackward" && (find(paras, sel.a).o === 0 || paras[find(paras, sel.a).i].t.length === 1))) { return; }   // Android keyboards lose their place if we take over
      }
      e.preventDefault();
      if (composing) { finish(); }
      var range = e.getTargetRanges && e.getTargetRanges()[0], put = e.data;
      if (put === null && e.dataTransfer) { put = e.dataTransfer.getData("text/plain"); }
      if (range && /^(insertReplacementText|delete.*Line.*|deleteEntire.*)$/.test(type)) {
        var ra = placeOf(page, range.startContainer, range.startOffset), rb = placeOf(page, range.endContainer, range.endOffset);
        if (ra !== null && rb !== null) { sel = { a: Math.min(ra, rb), b: Math.max(ra, rb) }; }
      }
      if (type === "insertText" || type === "insertReplacementText") { edit(sel.a, sel.b, put || "", type === "insertText" ? "type" : ""); }
      else if (type === "insertFromPaste") { edit(sel.a, sel.b, put || "", ""); }   // the words only, no formats
      else if (type === "insertParagraph") { edit(sel.a, sel.b, "\n", ""); }
      else if (type === "insertLineBreak") { edit(sel.a, sel.b, "\u000b", ""); }
      else if (type === "deleteContentBackward") { erase("back"); }
      else if (type === "deleteContentForward") { erase("fwd"); }
      else if (type === "deleteWordBackward") { erase("wordback"); }
      else if (type === "deleteWordForward") { erase("wordfwd"); }
      else if (/^delete/.test(type) && type !== "deleteByDrag") { erase(/Forward/.test(type) ? "fwd" : "back"); }
      else if (type === "historyUndo") { goBack(); }
      else if (type === "historyRedo") { goForward(); }
    });
    page.addEventListener("compositionstart", function () { readSel(); before = { a: sel.a, b: sel.b }; composing = true; });
    page.addEventListener("compositionend", function () { setTimeout(function () { if (composing) { finish(); } }, 0); });
    page.addEventListener("input", function () {
      readBack();
      if (!composing) { draw(); showSel(); }
      follow();
    });
    page.addEventListener("keydown", function (e) {
      if (e.isComposing || e.keyCode === 229) { return; }
      var ctrl = (MAC ? e.metaKey : e.ctrlKey) && !e.altKey, k = (e.key || "").toLowerCase();
      if (!ctrl) { if (/^(arrow|home|end|page)/.test(k)) { lastKind = ""; } return; }
      if (k === "z") { e.preventDefault(); if (e.shiftKey) { goForward(); } else { goBack(); } }
      else if (k === "y") { e.preventDefault(); goForward(); }
      else if (k === "s" && !e.shiftKey) { e.preventDefault(); doSave(); }
      else if ((k === "*" || k === "8" || e.code === "Digit8") && e.shiftKey) { e.preventDefault(); setMarks(!marks); }
      else if ((k === "home" || k === "end") && !e.shiftKey) { e.preventDefault(); move(k === "home" ? 0 : text().length); }
    });
    page.addEventListener("copy", copyOut);
    page.addEventListener("cut", function (e) { if (copyOut(e)) { edit(sel.a, sel.b, "", ""); } });
    function copyOut(e) {
      readSel();
      if (sel.a === sel.b || !e.clipboardData) { return false; }
      e.clipboardData.setData("text/plain", text().slice(sel.a, sel.b).replace(/\u000b/g, "\n"));
      e.preventDefault();
      return true;
    }
    ["dragstart", "drop"].forEach(function (n) { page.addEventListener(n, function (e) { e.preventDefault(); }); });
    DOC.addEventListener("selectionchange", function () {    // the cursor moved: the next typing is a new step for Undo
      if (composing || !focused()) { return; }
      var was = sel.b;
      if (readSel() && sel.b !== was) { lastKind = ""; }
    });
    page.addEventListener("focus", function () { app.classList.add("is-on"); setTimeout(follow, 350); });
    page.addEventListener("blur", function () { app.classList.remove("is-on"); if (composing) { finish(); } });
    desk.addEventListener("click", function (e) { if (e.target === desk) { move(text().length); } });

    // --- Saving: the Save As box (a practice one: nothing is written to the learner's computer)
    function doSave() {
      if (composing) { finish(); }
      if (!cfg.save) { say("This page keeps your work by itself, so there is nothing to save here. In Word, Ctrl + S saves your document."); return; }
      if (saved) { saved.text = text(); changed(); say("Saved again as " + saved.name + ".docx in " + saved.folder + "."); return; }
      openSave();
    }
    function openSave() {
      saveBox.textContent = "";
      saveBox.hidden = false;
      saveBox.setAttribute("role", "group");
      saveBox.setAttribute("aria-label", "Save As");
      saveBox.appendChild(elx("p", "wd-savebox-title", "Save As"));
      var l1 = elx("label", "wd-field"), name = elx("input");
      l1.appendChild(elx("span", null, "File name"));
      name.type = "text";
      name.maxLength = 80;
      name.autocomplete = "off";
      name.spellcheck = false;
      name.value = saved ? saved.name : (cfg.save.name || "Document1");
      var wrap = elx("span", "wd-namewrap");
      wrap.appendChild(name);
      wrap.appendChild(elx("span", "wd-ext", ".docx"));
      l1.appendChild(wrap);
      var l2 = elx("label", "wd-field"), folder = elx("select");
      l2.appendChild(elx("span", null, "Folder"));
      (cfg.save.folders || ["Documents"]).forEach(function (f) { var op = elx("option", null, f); op.value = f; folder.appendChild(op); });
      if (saved) { folder.value = saved.folder; }
      l2.appendChild(folder);
      var msg = elx("p", "wd-savebox-msg"), row = elx("p", "wd-savebox-buttons");
      msg.setAttribute("role", "alert");
      var ok = elx("button", "quiz-button wd-save-ok", "Save"), no = elx("button", "quiz-button pdf-secondary", "Cancel");
      ok.type = no.type = "button";
      row.appendChild(ok);
      row.appendChild(no);
      [l1, l2, msg, row].forEach(function (x) { saveBox.appendChild(x); });
      function close() { saveBox.hidden = true; page.focus({ preventScroll: true }); showSel(); }
      function go() {
        var n = bareName(name.value), bad = badName(n);
        if (bad) { msg.textContent = bad; name.focus(); return; }
        saved = { name: n, folder: folder.value, text: text() };
        close();
        changed();
        say("Saved as " + n + ".docx in " + saved.folder + "." + (isCloud(saved.folder) ? " AutoSave is on, so new changes are saved for you." : ""));
      }
      ok.addEventListener("click", go);
      no.addEventListener("click", function () { close(); say("Not saved."); });
      saveBox.onkeydown = function (e) { if (e.key === "Escape") { e.preventDefault(); close(); } else if (e.key === "Enter" && e.target === name) { e.preventDefault(); go(); } };
      name.focus();
      name.select();
    }
    if (cfg.save) {
      ribbonButton("wd-rb-saveas", "Save As", "", "Save As: choose a new name or folder", function () { if (composing) { finish(); } openSave(); });
      ribbon.insertBefore(ribbon.lastChild, undoBtn);
    }

    // --- Starting, saved work and Reset
    function setAll(code) {   // code: saved work, or "" for the starting page
      var e = readEdits(code, start);
      paras = e ? copy(e.paras) : copy(start);
      saved = e ? e.saved : startSaved(cfg);
      undo = e ? [] : ((cfg.history || []).map(function (h) { return { p: startParas({ paras: h }), a: 0, b: 0 }; }));
      redo = [];
      sel = { a: text().length, b: text().length };
      lastKind = "";
      composing = false;
      saveBox.hidden = true;
      page.textContent = "";
      draw();
      showSel();
      return !!e;
    }
    setAll(o.edits || "");
    if (marks) { markBtn.setAttribute("aria-pressed", "true"); }

    return {
      root: root, tools: tools, say: say, finish: function () { if (composing) { finish(); } },
      paras: function () { return paras; }, saved: function () { return saved; },
      edits: function () { return writeEdits(paras, saved, start, startSaved(cfg)); }, setEdits: setAll,
      apply: function (solution) {   // the help ladder's "Copy it into my editor"
        var s = parseSolution(solution, start);
        undo.push({ p: paras, a: sel.a, b: sel.b });
        redo = [];
        paras = s.paras;
        if (s.save) { saved = { name: s.save.name, folder: s.save.folder, text: textOf(paras) }; }
        else if (saved) { saved.text = textOf(paras); }
        sel = { a: text().length, b: text().length };
        lastKind = "";
        draw();
      },
      focus: function () { page.focus(); }
    };
  }

  /* ---------- 5. Task editor and examples ---------- */

  /* The task editor used by js/py-course.js. kit: its helpers (el, progress, saveProgress, reveal, revealFinish, closeKeyboard,
     waitForSettle, keyboardOpen). opts: { code (the learner's work), task, taskId, onPass }. */
  function makeEditor(mount, opts, kit) {
    var task = opts.task || {}, isTask = !!opts.task;
    var box = mount.closest ? mount.closest("[data-pc-task]") : null;
    var beforeReset = null, undoBtn = null;
    function keep(code, now) { kit.progress.code[opts.taskId] = code; kit.saveProgress(!now); }
    var pg = buildPage(mount, {
      doc: task.doc, edits: opts.code, task: isTask, kit: kit,
      onChange: function (code) {
        if (!isTask) { return; }
        keep(code);
        if (undoBtn && !undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; }
      }
    });
    if (!isTask) { return { focus: pg.focus }; }
    var submit = kit.el("button", "quiz-button pc-submit", "\u2713 Submit");
    submit.type = "button";
    submit.setAttribute("data-pc-action", "");
    pg.tools.appendChild(submit);
    var fullBtn = kit.el("button", "quiz-button pdf-secondary hc-fullbtn", "\u26f6 Full screen");
    fullBtn.type = "button";
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = "Make the page bigger";
    pg.tools.appendChild(fullBtn);
    var result = kit.el("div", "pc-result");
    result.hidden = true;
    result.tabIndex = -1;
    pg.root.appendChild(result);
    var resetRow = kit.el("p", "pc-reset-row"), resetBtn = kit.el("button", "py-linkbtn", "Reset page");
    undoBtn = kit.el("button", "py-linkbtn", "Undo reset");
    resetBtn.type = undoBtn.type = "button";
    undoBtn.hidden = true;
    resetRow.appendChild(undoBtn);
    resetRow.appendChild(resetBtn);
    pg.root.appendChild(resetRow);
    var items = box ? box.querySelectorAll("[data-pc-check]") : [];

    submit.addEventListener("click", function () {
      var typing = kit.keyboardOpen ? kit.keyboardOpen() : false;
      pg.finish();
      typing = (kit.closeKeyboard ? kit.closeKeyboard() : false) || typing;
      var results = runChecks(task.checks || [], pg.paras(), { saved: pg.saved() });
      var passed = results.every(function (m) { return m.ok; });
      items.forEach(function (li, k) {
        li.classList.remove("is-pass", "is-fail");
        var old = li.querySelector(".pc-check-msg"), m = results[k];
        if (old) { old.remove(); }
        if (!m) { return; }
        li.classList.add(m.ok ? "is-pass" : "is-fail");
        if (!m.ok) { li.appendChild(kit.el("span", "pc-check-msg", m.message)); }
      });
      result.hidden = false;
      result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
      result.innerHTML = passed
        ? "<p><strong>Great work!</strong> Your page passed every check.</p>"
        : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your page, then click Submit again.</p>";
      pg.say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
      if (passed && opts.onPass) { opts.onPass(); }
      var go = function () { if (passed && kit.revealFinish) { kit.revealFinish(pg.root); } else if (kit.reveal) { kit.reveal(result, false); } };
      if (typing && kit.waitForSettle) { kit.waitForSettle(go); } else { go(); }
    });
    resetBtn.addEventListener("click", function () {
      beforeReset = pg.edits();
      pg.setEdits("");
      keep("", true);
      undoBtn.hidden = false;
      pg.say("The page is back to how it started. Click Undo reset to get your own work back.");
    });
    undoBtn.addEventListener("click", function () {
      if (beforeReset === null) { return; }
      pg.setEdits(beforeReset);
      keep(beforeReset, true);
      beforeReset = null;
      undoBtn.hidden = true;
      pg.say("Your work is back.");
    });
    // The help ladder in js/py-course.js copies a solution in with these ("Copy it into my editor" and "Undo copy")
    if (box) {
      box.wdPage = {
        get: function () { return pg.edits(); },
        set: function (v) { pg.setEdits(v); keep(pg.edits(), true); },
        solve: function (solution) { pg.apply(solution); keep(pg.edits(), true); }
      };
    }

    // Full screen (tablets and larger), as in the other course editors
    var fullBox = box || pg.root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      fullBox.classList.toggle("wd-full", on);
      DOC.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "\u2715 Exit full screen" : "\u26f6 Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && DOC.fullscreenElement && DOC.exitFullscreen) { DOC.exitFullscreen().catch(function () {}); }
    });
    DOC.addEventListener("fullscreenchange", function () { if (!DOC.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    if (opts.code) { pg.say("Your saved work is back from last time."); }
    return { focus: pg.focus };
  }

  function initExamples() {
    DOC.querySelectorAll("[data-wd-doc]").forEach(function (holder, k) {
      var doc;
      try { doc = JSON.parse(holder.getAttribute("data-wd-doc")); } catch (e) { return; }
      holder.textContent = "";
      var pg = buildPage(holder, { doc: doc, noHelp: k > 0 });
      var rb = elx("button", "quiz-button pdf-secondary", "Reset");
      rb.type = "button";
      rb.title = "Put the example back as it was";
      rb.addEventListener("click", function () { pg.setEdits(""); pg.say("The example is back as it was."); });
      pg.tools.appendChild(rb);
      holder.classList.add("is-live");
    });
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); }
  }

  var api = { colour: escHtml, editor: makeEditor, buildPage: buildPage, runChecks: runChecks, replace: replace, startParas: startParas, startSaved: startSaved, textOf: textOf,
    countWords: countWords, parseSolution: parseSolution, readEdits: readEdits, writeEdits: writeEdits, badName: badName, charBefore: charBefore,
    charAfter: charAfter, wordBefore: wordBefore, wordAfter: wordAfter };
  if (typeof window !== "undefined") { window.WordCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
