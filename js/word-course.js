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

   Section 2 added: looks (a paragraph can have "m", the look of each part of its text), selecting, the clipboard, Find and Replace, and
   spelling marks.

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
     "tools": ["select", "clip", "text", "find"]   adds Select All; Cut, Copy and Paste; Keep Text Only; Replace (section 1 pages have none)
     "web": {"title": "...", "t": "..."}   a small web page above the page, with text to copy that has its own look
     "spell": {"recieve": ["receive"]}     words to mark with a red line, with suggestions. "grammar": {"dogs is": ["dogs are"]} is the same
                                   with a double blue line. This is a list for the lesson, not a real spelling checker
   A paragraph can start with a look: {"t": "...", "look": "web"}. The looks are LOOKS below, drawn by .wd-look-... in css/styles.css.
   A task's "solution" is the finished page, one line for each paragraph, locked ones too. A last line such as
   "[Save as club-notice in School]" saves the page, and "[Select We meet at four.]" selects those words. */
(function () {
  "use strict";

  /* ---------- 1. The document as data ---------- */

  function clean(t) { return String(t == null ? "" : t).replace(/\u00a0/g, " ").replace(/[\u200b\ufeff]/g, "").replace(/\r\n?/g, "\n"); }
  function para(p) {
    if (typeof p === "string") { return { t: clean(p).replace(/\n/g, "\u000b"), k: false }; }
    var t = clean(p.t).replace(/\n/g, "\u000b"), q = { t: t, k: !!(p.lock || p.k) }, m = p.look ? [[t.length, p.look]] : p.m;
    if (m && t) { q.m = m; }
    return q;
  }
  function startParas(doc) { var l = ((doc && doc.paras) || []).map(para); return l.length ? l : [para("")]; }
  function copy(paras) { return paras.map(function (p) { return p.m ? { t: p.t, k: p.k, m: p.m } : { t: p.t, k: p.k }; }); }
  function textOf(paras) { return paras.map(function (p) { return p.t; }).join("\n"); }
  function looksOf(paras) { return JSON.stringify(paras.map(function (p) { return p.m || 0; })); }
  function same(a, b) { return textOf(a) === textOf(b) && looksOf(a) === looksOf(b); }

  /* Looks: how text looks when it is not the page's own look. "m" is a list of [number of characters, look], such as [[5, "web"], [3, ""]],
     and is left out when the whole paragraph has the page's look. unpack() gives one look for each character. */
  var LOOKS = ["web", "poster", "note"];
  function unpack(p) {
    var out = [];
    (p.m || []).forEach(function (x) { for (var i = 0; i < x[0]; i++) { out.push(LOOKS.indexOf(x[1]) < 0 ? "" : x[1]); } });
    while (out.length < p.t.length) { out.push(""); }
    return out.slice(0, p.t.length);
  }
  function pack(list) {
    var m = [];
    list.forEach(function (l) { if (m.length && m[m.length - 1][1] === l) { m[m.length - 1][0]++; } else { m.push([1, l]); } });
    return m.some(function (x) { return x[1]; }) ? m : null;
  }

  function find(paras, pos) {   // position -> {i: paragraph, o: place in it}
    for (var i = 0; i < paras.length; i++) {
      if (pos <= paras[i].t.length) { return { i: i, o: Math.max(0, pos) }; }
      pos -= paras[i].t.length + 1;
    }
    var last = paras.length - 1;
    return { i: last, o: paras[last].t.length };
  }

  /* Puts text in place of the characters from a to b. "\n" in text starts a new paragraph. Returns the new list of paragraphs, or
     null if a locked paragraph would change or go. A new paragraph can always start above or below a locked one.
     looks: the look of each new character. Without it, new text looks like the text it replaces, or the text before it. */
  function replace(paras, a, b, text, looks) {
    var s = find(paras, a), e = find(paras, b), i = s.i, j = e.i, k;
    for (k = i + 1; k < j; k++) { if (paras[k].k) { return null; } }
    var put = clean(text), parts = (paras[i].t.slice(0, s.o) + put + paras[j].t.slice(e.o)).split("\n");
    var made = parts.map(function (t) { return { t: t, k: false }; });
    if (looks || paras[i].m || paras[j].m) {
      var li = unpack(paras[i]), was = (a < b && li[s.o] !== undefined ? li[s.o] : li[s.o - 1]) || "", at = 0;
      var all = li.slice(0, s.o).concat(put.split("").map(function (c, n) { return looks ? looks[n] || "" : was; }), unpack(paras[j]).slice(e.o));
      made.forEach(function (p) { var m = pack(all.slice(at, at + p.t.length)); if (m) { p.m = m; } at += p.t.length + 1; });
    }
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

  /* Every place where words are found: [{a, b}]. o: {match (same capitals), whole (whole words only)}. Locked paragraphs are left out. */
  function findAll(paras, words, o) {
    var out = [], base = 0, w = clean(words), low = function (x) { return o && o.match ? x : x.toLowerCase(); };
    w = low(w);
    paras.forEach(function (p) {
      var t = low(p.t), i = w && !p.k ? t.indexOf(w) : -1;
      while (i >= 0) {
        var ok = !(o && o.whole) || !(isLetter(t.charAt(i - 1)) && isLetter(w.charAt(0))) && !(isLetter(t.charAt(i + w.length)) && isLetter(w.charAt(w.length - 1)));
        if (ok) { out.push({ a: base + i, b: base + i + w.length }); }
        i = t.indexOf(w, i + (ok ? w.length : 1));
      }
      base += p.t.length + 1;
    });
    return out;
  }
  function isLetter(c) { return !!c && (/[0-9'\u2019]/.test(c) || c.toLowerCase() !== c.toUpperCase()); }
  function likeCase(found, put, match) {   // Word keeps a capital at the start of the word it replaces, unless Match case is on
    return !match && put && put === put.toLowerCase() && found.charAt(0) !== found.charAt(0).toLowerCase() ? put.charAt(0).toUpperCase() + put.slice(1) : put;
  }
  function replaceAll(paras, words, put, o) {   // -> {paras, n}
    var hits = findAll(paras, words, o), t = textOf(paras), next = paras;
    for (var i = hits.length - 1; i >= 0; i--) { next = replace(next, hits[i].a, hits[i].b, likeCase(t.slice(hits[i].a, hits[i].b), put, o && o.match)) || next; }
    return { paras: next, n: hits.length };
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

  /* Work kept in the browser: {"p": [text, or [text, 1] if locked, or [text, 0 or 1, looks]], "s": what was saved}. Old work whose locked paragraphs no longer match the
     lesson (the lesson was changed) is left out. */
  function readEdits(code, start) {
    if (!code) { return null; }
    var e = code;
    if (typeof code === "string") { try { e = JSON.parse(code); } catch (err) { return null; } }
    if (!e || !Array.isArray(e.p) || !e.p.length) { return null; }
    var list = e.p.map(function (x) { return Array.isArray(x) ? para({ t: String(x[0]), k: !!x[1], m: Array.isArray(x[2]) ? x[2] : null }) : { t: String(x), k: false }; });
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
    var e = { p: paras.map(function (p) { return p.m ? [p.t, p.k ? 1 : 0, p.m] : p.k ? [p.t, 1] : p.t; }) };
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
      } else if (c.type === "no_extra_spaces") {   // two spaces together, or a space at the start of a paragraph
        var extra = (textOf(paras).match(/ {2,}(?=\S)|^ (?=\S)/gm) || []).length;
        ok = extra === 0;
        got = String(extra);
      } else if (c.type === "plain_look") {   // no text with a look of its own, such as text pasted from a website
        var odd = paras.filter(function (p) { return p.m; });
        ok = !odd.length;
        got = odd.length ? "\u201c" + short(odd[0].t) + "\u201d" : "";
      } else if (c.type === "selected") {
        var pick = String((ex && ex.selected) || "");
        ok = norm(pick) === norm(c.is);
        got = pick.trim() ? "\u201c" + short(pick.trim().replace(/\n/g, " ")) + "\u201d is selected" : "nothing is selected";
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

  function parseSolution(lines, start) {   // -> {paras, save: {name, folder} or null, select: words or null}
    if (typeof lines === "string") { lines = lines.split("\n"); }
    var save = null, select = null, out = [], locks = (start || []).filter(function (p) { return p.k; }), locked = locks.map(function (p) { return p.t; });
    lines.forEach(function (l) {
      var m = /^\[Save as (.+) in (.+)\]$/.exec(l);
      if (m) { save = { name: m[1], folder: m[2] }; return; }
      m = /^\[Select ([^]+)\]$/.exec(l);
      if (m) { select = m[1]; return; }
      var k = locked.length && locked[0] === clean(l);
      if (k) { locked.shift(); }
      out.push(k ? copy([locks.shift()])[0] : { t: clean(l), k: false });
    });
    return { paras: out.length ? out : [para("")], save: save, select: select, missing: locked };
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

  var CLIP = null;   // the last text cut or copied on any page: {text, looks, smart}. The computer's own clipboard gets the words too

  /* Builds one Word-style page in mount. o: { doc, edits (saved work), task, kit, onChange(code), noHelp }. */
  function buildPage(mount, o) {
    var cfg = o.doc || {}, kit = o.kit || {};
    var start = startParas(cfg);
    var paras = copy(start), saved = null, undo = [], redo = [], sel = { a: 0, b: 0 }, marks = !!cfg.marks, lastKind = "", composing = false, before = null;
    var android = /Android/i.test(navigator.userAgent);
    var has = function (t) { return (cfg.tools || []).indexOf(t) >= 0; }, hits = [], hit = null, ignored = {}, spells = !!(cfg.spell || cfg.grammar);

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
    if (has("select")) { ribbonButton("wd-rb-all", "Select All", "", "Select All (Ctrl + A)", function () { if (composing) { finish(); } pick(0, text().length); }); }
    if (has("clip")) {
      ribbonButton("wd-rb-cut", "Cut", "", "Cut (Ctrl + X)", function () { cutCopy("cut"); });
      ribbonButton("wd-rb-copy", "Copy", "", "Copy (Ctrl + C)", function () { cutCopy("copy"); });
      ribbonButton("wd-rb-paste", "Paste", "", "Paste (Ctrl + V)", function () { pasteButton(false); });
    }
    if (has("text")) { ribbonButton("wd-rb-text", "Keep Text Only", "", "Paste, Keep Text Only (Ctrl + Shift + V)", function () { pasteButton(true); }); }
    if (has("find")) { ribbonButton("wd-rb-find", "Replace", "", "Find and Replace (Ctrl + H)", function () { if (composing) { finish(); } openFind(); }); }
    if (spells) { ribbonButton("wd-rb-spell", "Check spelling", "", "Check spelling and grammar (F7)", function () { if (composing) { finish(); } spellNext(sel.a, true); }); }

    var saveBox = elx("div", "wd-savebox");
    saveBox.hidden = true;
    var toolBox = elx("div", "wd-savebox wd-toolbox");   // Find and Replace, or a spelling suggestion
    toolBox.hidden = true;
    var web = cfg.web ? webBox() : null;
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
    [titleBar, ribbon, saveBox, toolBox, desk, bar].forEach(function (x) { app.appendChild(x); });
    if (web) { root.appendChild(web); }
    root.appendChild(app);

    // Touch screens: phone keyboards have no Delete key and no arrow keys
    var keys = elx("div", "wd-keys");
    keys.setAttribute("role", "group");
    keys.setAttribute("aria-label", "Keys");
    [["\u25c0", "Move left", function () { move(charBefore(text(), sel.a !== sel.b ? sel.a + 1 : sel.a)); }],
      ["\u25b6", "Move right", function () { move(charAfter(text(), sel.a !== sel.b ? sel.b - 1 : sel.b)); }],
      ["Backspace", "Backspace", function () { erase("back"); }], ["Delete", "Delete", function () { erase("fwd"); }]].concat(!has("select") ? [] : [
        ["Select word", "Select word", pickWord], ["Select paragraph", "Select paragraph", pickPara]]).forEach(function (d) {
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
    function lineHtml(t, looks) {   // looks: a class for each character, or nothing
      var h = t.split("\u000b").map(function (bit) {
        var from = 0, out = "", cls = looks ? looks.splice(0, bit.length + 1) : null;
        while (cls && from < bit.length) {
          var to = from + 1;
          while (to < bit.length && cls[to] === cls[from]) { to++; }
          out += cls[from] ? '<span class="' + cls[from] + '">' + bitHtml(bit.slice(from, to)) + "</span>" : bitHtml(bit.slice(from, to));
          from = to;
        }
        return cls ? out : bitHtml(bit);
      }).join('<br data-lb="">');
      return h === "" || /\u000b$/.test(t) ? h + "<br>" : h;
    }
    function bitHtml(bit) { return marks ? escHtml(bit).replace(/ /g, '<span class="wd-sp"> </span>').replace(/\t/g, '<span class="wd-tab">\t</span>') : escHtml(bit); }
    function paint() {   // the classes for each paragraph: looks, spelling marks and found words. null where there are none
      var all = paras.map(function (p) { return p.m ? unpack(p).map(function (l) { return l ? "wd-look wd-look-" + l : ""; }) : null; });
      var add = function (h, cls) {
        var f = find(paras, h.a), list = all[f.i] || (all[f.i] = paras[f.i].t.split("").map(function () { return ""; }));
        for (var k = f.o; k < f.o + h.b - h.a; k++) { list[k] = (list[k] ? list[k] + " " : "") + cls; }
      };
      if (spells) { slips().forEach(function (h) { add(h, h.grammar ? "wd-err wd-err-g" : "wd-err"); }); }
      hits.forEach(function (h) { add(h, hit && h.a === hit.a ? "wd-hit is-now" : "wd-hit"); });
      return all;
    }
    function draw() {
      if (!composing) { drawPage(); }   // never while a phone keyboard is in the middle of a word
      page.classList.toggle("has-marks", marks);
      showCount();
      undoBtn.disabled = !undo.length;
      redoBtn.disabled = !redo.length;
      drawTitle();
    }
    function showCount() {
      var n = countWords(paras), some = has("select") && sel.a !== sel.b ? countWords([{ t: text().slice(sel.a, sel.b) }]) : 0;
      wordsEl.textContent = (some ? some + " of " : "") + n + (n === 1 ? " word" : " words");
    }
    function drawPage() {
      var cl = paint();
      paras.forEach(function (p, i) {
        var node = page.childNodes[i], want = lineHtml(p.t, cl[i]), cls = "wd-p" + (p.k ? " is-locked" : "") + (p.t === "" ? " is-empty" : "");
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
    function change(a, b, put, kind, looks) {
      var next = replace(paras, a, b, put, looks);
      if (!next) {
        say("That text is part of the question, so it is locked. Type above it or below it: press Enter to start a new paragraph.", true);
        return false;
      }
      if (same(next, paras)) { return true; }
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
    function edit(a, b, put, kind, looks) { var ok = change(a, b, put, kind, looks); draw(); showSel(); follow(); return ok; }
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
      else if (type === "insertFromPaste") { paste(put || "", textOnly); textOnly = false; }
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
      textOnly = false;
      if (has("find") && k === "h" && e.ctrlKey && !e.altKey) { e.preventDefault(); openFind(); return; }   // Ctrl + H on a Mac too
      if (spells && k === "f7") { e.preventDefault(); spellNext(sel.a, true); return; }
      if (!ctrl) { if (/^(arrow|home|end|page)/.test(k)) { lastKind = ""; } return; }
      if (k === "a") { e.preventDefault(); pick(0, text().length); return; }
      if (k === "v" && e.shiftKey) { textOnly = true; }   // the browser sends the paste next
      if (k === "f" && has("find")) { e.preventDefault(); openFind(); return; }
      if (k === "z") { e.preventDefault(); if (e.shiftKey) { goForward(); } else { goBack(); } }
      else if (k === "y") { e.preventDefault(); goForward(); }
      else if (k === "s" && !e.shiftKey) { e.preventDefault(); doSave(); }
      else if ((k === "*" || k === "8" || e.code === "Digit8") && e.shiftKey) { e.preventDefault(); setMarks(!marks); }
      else if ((k === "home" || k === "end") && !e.shiftKey) { e.preventDefault(); move(k === "home" ? 0 : text().length); }
    });
    page.addEventListener("copy", copyOut);
    page.addEventListener("cut", function (e) { if (copyOut(e)) { cutOut(); } });
    function copyOut(e) {
      readSel();
      if (sel.a === sel.b || !e.clipboardData) { return false; }
      take();
      e.clipboardData.setData("text/plain", CLIP.text);
      e.preventDefault();
      if (has("clip") && e.type === "copy") { say("Copied. Click where you want the text, then paste."); }
      return true;
    }

    // --- The clipboard. Looks stay with text cut or copied on our pages; text from other programs comes in as words only
    var textOnly = false;
    function take() {
      var t = text(), bit = t.slice(sel.a, sel.b), looks = [];
      paras.forEach(function (p, i) { looks = looks.concat(i ? [""] : [], unpack(p)); });
      looks = looks.slice(sel.a, sel.b);
      // The last paragraph has no paragraph mark of its own in the data. Taken whole, it is given one, as in Word
      if (sel.b === t.length && paras.length > 1 && (sel.a === 0 || t.charAt(sel.a - 1) === "\n")) { bit += "\n"; looks.push(""); }
      CLIP = { text: bit.replace(/\u000b/g, "\n"), raw: bit, looks: looks,
        smart: isLetter(bit.charAt(0)) && /\S$/.test(bit) && !isLetter(t.charAt(sel.a - 1)) && !isLetter(t.charAt(sel.b)) };
    }
    function cutOut() {   // whole words take one of the spaces beside them away too, as in Word
      var t = text(), a = sel.a, b = sel.b;
      if (CLIP.smart && t.charAt(b) !== "" && /[ .,!?;:\n]/.test(t.charAt(b)) && t.charAt(a - 1) === " ") { a--; }
      else if (CLIP.smart && t.charAt(b) === " " && (a === 0 || t.charAt(a - 1) === "\n")) { b++; }
      if (edit(a, b, "", "")) { say("Cut. The text is on the clipboard. Click where you want it, then paste."); }
    }
    function paste(words, plain) {
      var t = text(), a = sel.a, b = sel.b, mine = CLIP && clean(words) === CLIP.text, put = mine ? CLIP.raw : clean(words), looks = mine && !plain ? CLIP.looks : null, f = find(paras, a);
      if (plain) { var side = f.o ? unpack(paras[f.i])[f.o - 1] : ""; looks = put.split("").map(function () { return side; }); }   // the look of the text before it
      if (!put) { return; }
      if (mine && CLIP.smart) {   // a space between words that would touch
        if (isLetter(t.charAt(a - 1)) || /[.,!?;:]/.test(t.charAt(a - 1))) { put = " " + put; looks = looks && [looks[0] && plain ? looks[0] : ""].concat(looks); }
        if (isLetter(t.charAt(b))) { put += " "; looks = looks && looks.concat([""]); }
      }
      if (edit(a, b, put, "", looks || undefined) && has("clip")) { say(plain ? "Pasted the words only." : "Pasted."); }
    }
    function cutCopy(what) {
      if (composing) { finish(); }
      if (focused()) { readSel(); }
      if (sel.a === sel.b) { say("Select some text first.", true); return; }
      if (!focused()) { page.focus({ preventScroll: true }); showSel(); }
      var done = false;
      try { done = DOC.execCommand(what); } catch (e) { /* the browser said no: use our own clipboard */ }
      if (!done || !CLIP) { take(); if (what === "cut") { cutOut(); } else { say("Copied. Click where you want the text, then paste."); } }
    }
    function pasteButton(plain) {
      if (composing) { finish(); }
      if (focused()) { readSel(); } else { page.focus({ preventScroll: true }); showSel(); }
      if (!CLIP) { say("The clipboard is empty. Select some text and click Copy or Cut first." + (cfg.web ? " You can copy the text on the web page above." : ""), true); return; }
      paste(CLIP.text, plain);
    }
    function webBox() {   // a small web page with text to copy
      var box = elx("div", "wd-web"), words = elx("p", "wd-web-text"), b = elx("button", "quiz-button pdf-secondary", "Copy this text");
      box.setAttribute("role", "group");
      box.setAttribute("aria-label", "Web page: " + cfg.web.title);
      box.appendChild(elx("p", "wd-web-bar", cfg.web.title));
      words.appendChild(elx("span", "wd-look wd-look-web", cfg.web.t));
      box.appendChild(words);
      box.appendChild(b);
      b.type = "button";
      var grab = function (t) { CLIP = { text: clean(t), raw: clean(t), looks: t.split("").map(function () { return "web"; }), smart: false }; say("Copied from the web page. Click your page where you want the text, then paste."); };
      b.addEventListener("click", function () {
        grab(cfg.web.t);
        if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(cfg.web.t).catch(function () { /* our own clipboard has it */ }); }
      });
      words.addEventListener("copy", function (e) {
        var t = String(window.getSelection());
        if (t && e.clipboardData) { grab(t); e.clipboardData.setData("text/plain", t); e.preventDefault(); }
      });
      return box;
    }

    // --- Selecting
    function pick(a, b) {
      sel = { a: a, b: b };
      lastKind = "";
      if (!focused()) { page.focus({ preventScroll: true }); }
      showSel();
      showCount();
    }
    function pickWord() {
      var t = text(), a = sel.a, b = sel.a;
      if (!isLetter(t.charAt(a)) && !isLetter(t.charAt(a - 1))) { say("Tap a word first, then Select word.", true); return; }
      while (isLetter(t.charAt(a - 1))) { a--; }
      while (isLetter(t.charAt(b))) { b++; }
      pick(a, b);
    }
    function pickPara() {   // from the start of the paragraph to its end, with its paragraph mark
      var t = text(), a = sel.a, b = sel.b > sel.a && t.charAt(sel.b - 1) === "\n" ? sel.b - 1 : sel.b;
      a = t.lastIndexOf("\n", a - 1) + 1;
      if (sel.a === 0) { a = 0; }
      b = t.indexOf("\n", b);
      pick(a, b < 0 ? t.length : b + 1);
    }
    page.addEventListener("dblclick", function () {   // some browsers take the space after the word too
      if (!readSel()) { return; }
      var bit = text().slice(sel.a, sel.b);
      if (/\S\s+$/.test(bit)) { pick(sel.a, sel.a + bit.replace(/\s+$/, "").length); }
    });
    page.addEventListener("click", function (e) {
      if (e.detail === 3 && readSel()) { pickPara(); }
    });
    page.addEventListener("mousedown", function (e) {   // a click in the left margin selects the line beside it, as in Word
      if (e.button || e.detail > 1 || !has("select") || !window.getSelection().modify) { return; }
      var line = Array.prototype.filter.call(page.childNodes, function (p) { var r = p.getBoundingClientRect(); return e.clientY >= r.top && e.clientY <= r.bottom; })[0];
      if (!line || e.clientX >= line.getBoundingClientRect().left - 2) { return; }
      var x = line.getBoundingClientRect().left + 3, c = DOC.caretPositionFromPoint ? DOC.caretPositionFromPoint(x, e.clientY) : null;
      var g = !c && DOC.caretRangeFromPoint ? DOC.caretRangeFromPoint(x, e.clientY) : null, node = c ? c.offsetNode : g && g.startContainer, off = c ? c.offset : g && g.startOffset;
      if (!node || !page.contains(node)) { return; }
      e.preventDefault();
      page.focus({ preventScroll: true });
      var s = window.getSelection();
      s.collapse(node, off);
      s.modify("move", "backward", "lineboundary");
      s.modify("extend", "forward", "lineboundary");
      readSel();
      lastKind = "";
      showCount();
    });

    // --- Find and Replace, and spelling: both use the box under the buttons
    function shutTool(back) {
      toolBox.hidden = true;
      toolBox.textContent = "";
      hits = [];
      hit = null;
      draw();
      if (back) { page.focus({ preventScroll: true }); showSel(); }
    }
    function toolStart(title) {
      toolBox.textContent = "";
      toolBox.hidden = false;
      toolBox.setAttribute("role", "group");
      toolBox.setAttribute("aria-label", title);
      toolBox.appendChild(elx("p", "wd-savebox-title", title));
      toolBox.onkeydown = function (e) { if (e.key === "Escape") { e.preventDefault(); shutTool(true); } };
    }
    function toolButton(row, label, main, fn) {
      var b = elx("button", "quiz-button" + (main ? "" : " pdf-secondary"), label);
      b.type = "button";
      b.addEventListener("click", fn);
      row.appendChild(b);
      return b;
    }
    function showSpot(h) {   // scrolls the page so the found word can be seen (inside the page box in full screen)
      var el = page.querySelector(".wd-hit.is-now");
      if (h && el) { el.scrollIntoView({ block: "nearest", behavior: "instant" }); }
    }
    function openFind() {
      var start0 = sel.a !== sel.b && text().slice(sel.a, sel.b).indexOf("\n") < 0 ? text().slice(sel.a, sel.b) : "";
      toolStart("Find and Replace");
      var field = function (label, cls, value) {
        var l = elx("label", "wd-field"), i = elx("input", cls);
        l.appendChild(elx("span", null, label));
        i.type = "text";
        i.autocomplete = "off";
        i.spellcheck = false;
        i.setAttribute("autocapitalize", "off");
        i.value = value;
        l.appendChild(i);
        toolBox.appendChild(l);
        return i;
      };
      var tick = function (label, cls) {
        var l = elx("label", "wd-tick"), i = elx("input", cls);
        i.type = "checkbox";
        l.appendChild(i);
        l.appendChild(elx("span", null, label));
        ticks.appendChild(l);
        i.addEventListener("change", look);
        return i;
      };
      var what = field("Find what", "wd-find-what", start0), put = field("Replace with", "wd-find-put", ""), ticks = elx("p", "wd-ticks");
      toolBox.appendChild(ticks);
      var match = tick("Match case", "wd-find-match"), whole = tick("Find whole words only", "wd-find-whole");
      var msg = elx("p", "wd-tool-msg"), row = elx("p", "wd-savebox-buttons"), from = sel.a;
      msg.setAttribute("role", "status");
      var opts = function () { return { match: match.checked, whole: whole.checked }; };
      function look() {
        hits = findAll(paras, what.value, opts());
        hit = null;
        draw();
        msg.textContent = !what.value ? "" : hits.length ? hits.length + (hits.length === 1 ? " match" : " matches") : "No matches.";
      }
      function next() {
        look();
        if (!what.value) { msg.textContent = "Type the words to find first."; what.focus(); return; }
        if (!hits.length) { return; }
        hit = hits.filter(function (h) { return h.a >= from; })[0] || hits[0];
        from = hit.b;
        sel = { a: hit.a, b: hit.b };
        draw();
        showSpot(hit);
        msg.textContent = "Match " + (hits.indexOf(hit) + 1) + " of " + hits.length;
      }
      what.addEventListener("input", function () { from = 0; look(); });
      toolButton(row, "Find Next", true, next);
      toolButton(row, "Replace", false, function () {
        if (!hit) { next(); return; }   // as in Word: the first click finds a match, the next one changes it
        var h = hit, now = text().slice(h.a, h.b), word = likeCase(now, put.value, match.checked);
        if (change(h.a, h.b, word, "")) { from = h.a + word.length; }
        next();
        if (!hits.length) { msg.textContent = "Changed. There are no more matches."; }
      });
      toolButton(row, "Replace All", false, function () {
        if (!what.value) { next(); return; }
        var res = replaceAll(paras, what.value, put.value, opts());
        if (res.n) { swapIn(res.paras); }
        look();
        msg.textContent = res.n ? "All done. " + res.n + (res.n === 1 ? " change was made." : " changes were made.") : "No matches, so nothing was changed.";
      });
      toolButton(row, "Close", false, function () { shutTool(true); });
      toolBox.insertBefore(msg, null);
      toolBox.appendChild(row);
      what.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); next(); } });
      look();
      what.focus();
      what.select();
    }
    function swapIn(next) {   // many changes at once, one step for Undo
      undo.push({ p: paras, a: sel.a, b: sel.b });
      redo = [];
      paras = next;
      sel = { a: 0, b: 0 };
      lastKind = "";
      changed();
    }

    function slips() {   // the marked words, in order: [{a, b, fix, grammar}]
      var out = [];
      [["spell", false], ["grammar", true]].forEach(function (k) {
        Object.keys(cfg[k[0]] || {}).forEach(function (w) {
          if (ignored[w]) { return; }
          findAll(paras, w, { whole: true }).forEach(function (h) { out.push({ a: h.a, b: h.b, word: w, fix: cfg[k[0]][w], grammar: k[1] }); });
        });
      });
      return out.sort(function (x, y) { return x.a - y.a; });
    }
    function spellNext(from, first) {
      var list = slips(), s = list.filter(function (x) { return x.b > from; })[0] || list[0];
      if (!s) { shutTool(true); say(first ? "There are no marked words." : "The check is finished. Now read your work yourself."); return; }
      openSlip(s);
    }
    function openSlip(s) {
      var words = text().slice(s.a, s.b);
      hits = [{ a: s.a, b: s.b }];
      hit = hits[0];
      sel = { a: s.a, b: s.b };
      draw();
      toolStart(s.grammar ? "Grammar" : "Spelling");
      var p = elx("p", "wd-slip"), row = elx("p", "wd-savebox-buttons");
      p.appendChild(DOC.createTextNode(s.grammar ? "Check these words: " : "Not in the word list: "));
      p.appendChild(elx("strong", null, words));
      toolBox.appendChild(p);
      s.fix.forEach(function (f) {
        toolButton(row, likeCase(words, f), true, function () { var w = likeCase(words, f); if (change(s.a, s.b, w, "")) { spellNext(s.a + w.length); } });
      });
      toolButton(row, "Ignore", false, function () { ignored[s.word] = true; spellNext(s.b); });
      toolButton(row, "Close", false, function () { shutTool(true); });
      toolBox.appendChild(row);
      row.firstChild.focus({ preventScroll: true });
      showSpot(hit);
    }
    function slipAt(e) {
      if (!e.target.closest || !e.target.closest(".wd-err")) { return null; }
      var a = placeOf(page, e.target, 0);
      return slips().filter(function (s) { return a >= s.a && a < s.b; })[0] || null;
    }
    page.addEventListener("contextmenu", function (e) {   // right-click a marked word, as in Word
      var s = spells && slipAt(e);
      if (s) { e.preventDefault(); openSlip(s); }
    });
    if (spells && window.matchMedia && window.matchMedia("(pointer: coarse)").matches) {
      page.addEventListener("click", function (e) { var s = !composing && slipAt(e); if (s) { openSlip(s); } });
    }
    ["dragstart", "drop"].forEach(function (n) { page.addEventListener(n, function (e) { e.preventDefault(); }); });
    DOC.addEventListener("selectionchange", function () {    // the cursor moved: the next typing is a new step for Undo
      if (composing || !focused()) { return; }
      var was = sel.b;
      if (readSel() && sel.b !== was) { lastKind = ""; }
      if (has("select")) { showCount(); }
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
      toolBox.hidden = true;
      hits = [];
      hit = null;
      ignored = {};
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
        shutTool(false);
        if (s.select) { var at = text().indexOf(s.select); pick(at, at + s.select.length); }
      },
      selected: function () { return text().slice(sel.a, sel.b); },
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
      var results = runChecks(task.checks || [], pg.paras(), { saved: pg.saved(), selected: pg.selected() });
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
    charAfter: charAfter, wordBefore: wordBefore, wordAfter: wordAfter, findAll: findAll, replaceAll: replaceAll, unpack: unpack };
  if (typeof window !== "undefined") { window.WordCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
