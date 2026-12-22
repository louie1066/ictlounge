/* PowerPoint Basic course (powerpoint-course/ pages, built by generate.py from content/powerpoint-course).
   Slides to work on that behave like PowerPoint's, used by the lesson player in js/py-course.js (window.PowerPointCourse).
   Load order: js/word-course.js, this file, js/py-course.js.

   How it works: the presentation is data, a list of slides. Buttons and keys change the data and the slides are drawn again. Checks read
   the data, never the HTML. The text in each box is a Word Basic page (WordCourse.buildPage) with its own window hidden, so typing, phone
   keyboards, selecting and copying work as they do there. Undo, Save and the slide keys are caught here first, before that page sees them,
   so there is one Undo for the whole presentation.

   Parts of this file:
   1. The presentation as data: slides, saved work, what changed
   2. Checks for Submit: slides, text, lines, titles, no_empty, current, show, saved
   3. Solutions as text
   4. Drawing a slide (thumbnails, slide show, phones and examples use the same HTML as ppt_slide_html() in generate.py)
   5. The editor: ribbon, thumbnails, slide, typing box for phones, Undo, Save box, keys
   6. The slide show
   7. Task editor (Submit, Full screen, Reset, Undo reset) and examples on the page ([data-ppt-deck])

   Content format (content/powerpoint-course/section-N.json), for a code step or an example:
     "deck": { "slides": [{"layout": "title", "title": "Bees", "subtitle": "By Sam"}, {"layout": "content", "title": "Where they live", "body": ["In a hive", "In a tree"]}] }
   A box that is left out is empty and shows "Click to add title" (or subtitle, or text). "lock": true locks a slide, "lock": ["title"] one box.
   More options in "deck":
     "at": 2                  the slide that is open at the start (1 if left out)
     "tools": []              leaves out New Slide and the slide show buttons. "tools": ["new"] or ["show"] keeps one of them
     "history": [[...slides], ...]   earlier versions, oldest first: Undo goes back to them
     "save": {"folders": ["Documents", "School"], "name": "Presentation1", "saved": {"name", "folder"}}   as in js/word-course.js
   A task's "solution" is the finished presentation as lines: "Slide 1", "Title: Bees", "Subtitle: By Sam", "- In a hive", then what was done:
     "[Go to slide 3]", "[Run the slide show from slide 1]", "[Save as bee-talk in School]".
   Text inside a box: "\n" starts a new paragraph and "\v" is a line break (Shift + Enter). */
(function () {
  "use strict";

  var DOC = typeof document !== "undefined" ? document : null;
  var W = typeof window !== "undefined" && window.WordCourse ? window.WordCourse : typeof require === "function" ? require("./word-course.js") : null;

  /* ---------- 1. The presentation as data ---------- */

  // Each layout and its boxes, in reading order. generate.py has the same list (PPT_LAYOUTS); the places are in css/styles.css (.ppt-box-...)
  var LAYOUTS = { title: ["Title Slide", ["title", "subtitle"]], content: ["Title and Content", ["title", "body"]] };
  var PROMPTS = { title: "Click to add title", subtitle: "Click to add subtitle", body: "Click to add text" };
  var BOX_NAMES = { title: "Title", subtitle: "Subtitle", body: "Text" };
  var UNDO_MAX = 100, nextId = 1;

  function clean(t) { return String(t == null ? "" : t).replace(/\u00a0/g, " ").replace(/[\u200b\ufeff]/g, "").replace(/\r\n?/g, "\n"); }
  function boxesOf(s) { return LAYOUTS[s.lay][1]; }
  // A slide is never changed: a change makes a new one, so Undo can keep the old ones. from: its place in the starting presentation (-1: a new slide)
  function makeSlide(lay, text, locks, from, id) { return { id: id || nextId++, lay: lay, text: text, locks: locks || [], from: from === undefined ? -1 : from }; }
  function readSlide(x, i) {
    var lay = LAYOUTS[x.layout] ? x.layout : "content", text = {};
    LAYOUTS[lay][1].forEach(function (b) { text[b] = clean(Array.isArray(x[b]) ? x[b].join("\n") : x[b]); });
    return makeSlide(lay, text, x.lock === true ? LAYOUTS[lay][1].slice() : x.lock || [], i);
  }
  function startSlides(deck) { var l = ((deck && deck.slides) || []).map(readSlide); return l.length ? l : [readSlide({ layout: "title" }, 0)]; }
  function newSlide(like) { return makeSlide(like && like.lay !== "title" ? like.lay : "content", like && like.lay !== "title" ? blank(like.lay) : blank("content")); }   // after a Title Slide comes Title and Content
  function blank(lay) { var t = {}; LAYOUTS[lay][1].forEach(function (b) { t[b] = ""; }); return t; }
  function withText(s, box, t) { var text = {}; boxesOf(s).forEach(function (b) { text[b] = b === box ? t : s.text[b]; }); return makeSlide(s.lay, text, s.locks, s.from, s.id); }
  function sameSlide(a, b) { return a === b || a.lay === b.lay && boxesOf(a).every(function (x) { return a.text[x] === b.text[x]; }); }
  function sameDeck(a, b) { return a.length === b.length && a.every(function (s, i) { return sameSlide(s, b[i]); }); }
  function deckText(slides) { return JSON.stringify(slides.map(function (s) { return [s.lay, s.text]; })); }   // to see if anything changed after the last save
  function isLocked(s, box) { return s.locks.indexOf(box) >= 0; }
  function linesOf(t) { return t.split("\n").filter(function (x) { return x.trim() !== ""; }); }
  function isEmpty(s) { return boxesOf(s).every(function (b) { return s.text[b].trim() === ""; }); }

  function diff(old, now) {   // the part of a text that changed: {a: where it starts, x: its end in the old text, y: its end in the new text}
    var a = 0, x = old.length, y = now.length;
    while (a < x && a < y && old.charAt(a) === now.charAt(a)) { a++; }
    while (x > a && y > a && old.charAt(x - 1) === now.charAt(y - 1)) { x--; y--; }
    return { a: a, x: x, y: y };
  }
  function whereChanged(from, to) {   // Undo and Redo go to the slide that changes: {i: its place in "to", box, pos: the cursor}
    for (var i = 0; i < Math.max(from.length, to.length); i++) {
      var f = from[i], t = to[i];
      if (f && t && f.id === t.id) {
        if (sameSlide(f, t)) { continue; }
        var box = boxesOf(t).filter(function (b) { return f.text[b] !== t.text[b]; })[0];
        return { i: i, box: box, pos: box ? diff(f.text[box], t.text[box]).y : 0 };
      }
      return { i: Math.max(0, Math.min(from.length > to.length ? i - 1 : i, to.length - 1)) };   // a slide came or went
    }
    return { i: 0 };
  }

  /* Work kept in the browser: {"v": 1, "s": [[layout, place in the starting presentation, {box: text}]], "at", "sv": what was saved, "sh": slide shows}.
     Old work whose locked boxes no longer match the lesson is left out. */
  function readEdits(code, start) {
    if (!code) { return null; }
    var e = code;
    if (typeof code === "string") { try { e = JSON.parse(code); } catch (err) { return null; } }
    if (!e || !Array.isArray(e.s) || !e.s.length) { return null; }
    var used = {}, slides = [];
    for (var i = 0; i < e.s.length; i++) {
      var x = e.s[i];
      if (!Array.isArray(x) || !LAYOUTS[x[0]] || !x[2] || typeof x[2] !== "object") { return null; }
      var from = start[x[1]] && !used[x[1]] ? x[1] : -1, text = {};
      if (from >= 0) { used[from] = true; }
      LAYOUTS[x[0]][1].forEach(function (b) { text[b] = clean(x[2][b]); });
      slides.push(makeSlide(x[0], text, from >= 0 ? start[from].locks : [], from));
    }
    if (start.some(function (s, k) { return s.locks.length && !slides.some(function (y) { return y.from === k && y.lay === s.lay && s.locks.every(function (b) { return y.text[b] === s.text[b]; }); }); })) { return null; }
    var v = e.sv && typeof e.sv === "object" && e.sv.name ? { name: String(e.sv.name), folder: String(e.sv.folder || ""), text: String(e.sv.text || "") } : null;
    return { slides: slides, at: Math.max(0, Math.min(Number(e.at) || 0, slides.length - 1)), saved: v, shows: Array.isArray(e.sh) ? e.sh.filter(Array.isArray) : [] };
  }
  function startSaved(deck) {   // "save": {"saved": {"name", "folder"}}: the presentation starts as a file that is already saved
    var s = deck && deck.save && deck.save.saved;
    return s ? { name: s.name, folder: s.folder, text: deckText(startSlides(deck)) } : null;
  }
  function startAt(deck, start) { return Math.max(0, Math.min((Number(deck && deck.at) || 1) - 1, start.length - 1)); }
  function writeEdits(st, start, first, at0) {   // st: {slides, at, saved, shows}. "" when nothing is different from the start
    if (sameDeck(st.slides, start) && st.at === at0 && !st.shows.length && JSON.stringify(st.saved || null) === JSON.stringify(first || null)) { return ""; }
    var e = { v: 1, s: st.slides.map(function (s) { return [s.lay, s.from, s.text]; }), at: st.at };
    if (st.saved) { e.sv = st.saved; }
    if (st.shows.length) { e.sh = st.shows; }
    return JSON.stringify(e);
  }

  /* File names, with the same rules as in js/word-course.js */
  function bareName(name) { return String(name).trim().replace(/\.pptx$/i, "").trim(); }
  function isCloud(folder) { return /^OneDrive/i.test(folder || ""); }

  /* ---------- 2. Checks for Submit ---------- */

  // Capital letters, curly quotes, long dashes and extra spaces do not matter, unless a check has "exact": true
  function plain(s) { return clean(s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/[\u2013\u2014]/g, "-"); }
  function loose(s) { return plain(s).toLowerCase().replace(/\s+/g, " ").replace(/ ([.,!?;:])/g, "$1").trim(); }
  function strict(s) { return plain(s).trim(); }
  function endless(s) { return loose(s).replace(/[.!]+$/, ""); }   // a full stop at the end does not matter
  function nameKey(s) { return loose(bareName(s)).replace(/[-_ ]+/g, " "); }
  function short(t) { t = t.replace(/\s+/g, " ").trim(); return t.length > 60 ? t.slice(0, 57) + "..." : t; }
  function shown(t) { return t.trim() ? "\u201c" + short(t) + "\u201d" : "empty"; }
  function between(n, c) { return ("is" in c ? n === c.is : true) && ("min" in c ? n >= c.min : true) && ("max" in c ? n <= c.max : true); }

  /* st: {slides, at, saved, shows}. {got} in a fail message is replaced with what was found. Slide and line numbers start at 1. */
  function runChecks(checks, st) {
    return checks.map(function (c) {
      var ok = false, got = "", s = c.slide ? st.slides[c.slide - 1] : null, n;
      if (c.slide && !s && c.type !== "current") { return { ok: false, message: "There is no slide " + c.slide + " yet. Your presentation has " + st.slides.length + (st.slides.length === 1 ? " slide." : " slides.") }; }
      if (c.type === "slides") {
        n = st.slides.length;
        ok = between(n, c);
        got = String(n);
      } else if (c.type === "text") {   // one box, or line "line" of it, or (with no "slide") the whole presentation. "is" can be a list: any one of them
        var t = s ? s.text[c.box] || "" : st.slides.map(function (x) { return boxesOf(x).map(function (b) { return x.text[b]; }).join("\n"); }).join("\n");
        if (c.line) { t = linesOf(t)[c.line - 1] || ""; }
        var f = c.exact ? strict : loose;
        ok = "is" in c ? [].concat(c.is).some(function (w) { return c.exact ? f(t) === f(w) : endless(t) === endless(w); }) : "has" in c ? f(t).indexOf(f(c.has)) >= 0 : f(t).indexOf(f(c.lacks)) < 0;
        got = shown(t);
      } else if (c.type === "lines") {   // how many lines with words a box has
        n = linesOf(s.text[c.box] || "").length;
        ok = between(n, c);
        got = String(n);
      } else if (c.type === "titles") {   // every slide has a title, and no two are the same
        var seen = {};
        st.slides.some(function (x, i) {
          var k = loose(x.text.title || "");
          got = !k ? "Slide " + (i + 1) + " has no title" : seen[k] ? "Slides " + seen[k] + " and " + (i + 1) + " have the same title" : "";
          seen[k] = i + 1;
          return !!got;
        });
        ok = !got;
      } else if (c.type === "no_empty") {
        n = st.slides.map(function (x, i) { return isEmpty(x) ? i + 1 : 0; }).filter(Boolean);
        ok = !n.length;
        got = n.join(", ");
      } else if (c.type === "current") {   // the slide that is open
        ok = st.at === c.slide - 1;
        got = String(st.at + 1);
      } else if (c.type === "show") {   // the slide show ran from slide "from" to the last slide. shows: [first slide, last slide seen, how many slides there were]
        n = st.slides.length;
        var mine = st.shows.filter(function (x) { return x[0] === (c.from || 1); });
        ok = mine.some(function (x) { return x[1] === n && x[2] === n; });
        got = !st.shows.length ? "has not started yet" : !mine.length ? "started from slide " + st.shows[st.shows.length - 1][0] : "ended before the last slide";
      } else if (c.type === "saved") {
        var v = st.saved;
        if (!v) { got = "is not saved yet"; }
        else if ("folder" in c && loose(v.folder) !== loose(c.folder)) { got = "is in the folder " + v.folder; }
        else if ("name" in c && nameKey(v.name) !== nameKey(c.name)) { got = "is called " + v.name + ".pptx"; }
        else if (v.text !== deckText(st.slides)) { got = "has changes you made after the last save"; }
        else { ok = true; }
      }
      return { ok: ok, message: ok ? "" : String(c.fail || "").split("{got}").join(got) };
    });
  }

  /* ---------- 3. Solutions as text ---------- */

  function parseSolution(lines, start) {   // -> {slides, at, shows, save: {name, folder} or null}
    var raw = [], at = 0, shows = [], save = null, m;
    (Array.isArray(lines) ? lines : String(lines).split("\n")).forEach(function (l) {
      var cur = raw[raw.length - 1];
      if (/^Slide \d+$/.test(l)) { raw.push({}); }
      else if ((m = /^(Title|Subtitle): ?(.*)$/.exec(l)) && cur) { cur[m[1].toLowerCase()] = m[2]; }
      else if ((m = /^- (.*)$/.exec(l)) && cur) { cur.body = (cur.body ? cur.body + "\n" : "") + m[1]; }
      else if ((m = /^\[Go to slide (\d+)\]$/.exec(l))) { at = Number(m[1]) - 1; }
      else if ((m = /^\[Run the slide show from slide (\d+)\]$/.exec(l))) { shows.push(Number(m[1])); at = raw.length - 1; }
      else if ((m = /^\[Save as (.+) in (.+)\]$/.exec(l))) { save = { name: m[1], folder: m[2] }; }
      else if (l.trim()) { throw new Error("A solution line that is not understood: " + l); }
    });
    var used = {}, find = function (r, i) {   // the slide it was at the start: the one with the same title, or the one in the same place
      var hit = -1;
      start.forEach(function (s, k) { if (hit < 0 && !used[k] && s.text.title && loose(s.text.title) === loose(r.title || "")) { hit = k; } });
      if (hit < 0 && start[i] && !used[i] && !isLocked(start[i], "title") && !raw.some(function (q) { return start[i].text.title && loose(q.title || "") === loose(start[i].text.title); })) { hit = i; }
      if (hit >= 0) { used[hit] = true; }
      return hit;
    };
    var slides = raw.map(function (r, i) {
      var k = find(r, i), lay = k >= 0 ? start[k].lay : "subtitle" in r ? "title" : "content", text = {};
      LAYOUTS[lay][1].forEach(function (b) { text[b] = r[b] || ""; });
      return makeSlide(lay, text, k >= 0 ? start[k].locks : [], k, k >= 0 ? start[k].id : 0);
    });
    return { slides: slides, at: at, save: save, shows: shows.map(function (f) { return [f, slides.length, slides.length]; }),
      lost: start.filter(function (s, k) { return s.locks.length && !slides.some(function (x) { return x.from === k && s.locks.every(function (b) { return x.text[b] === s.text[b]; }); }); }).length };
  }

  /* ---------- 4. Drawing a slide ---------- */

  function escHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function linesHtml(t) { return t.split("\n").map(function (l) { return '<span class="ppt-line' + (l.trim() ? "" : " is-empty") + '">' + (escHtml(l).replace(/\u000b/g, "<br>") || "<br>") + "</span>"; }).join(""); }
  function slideHtml(s, prompts) {   // the boxes of a slide. prompts: empty boxes say "Click to add title". In a slide show they do not
    return boxesOf(s).map(function (b) {
      var empty = s.text[b].trim() === "";
      return '<span class="ppt-box ppt-box-' + b + " ppt-in-" + s.lay + (empty ? " is-empty" : "") + '">' + (empty ? prompts ? '<span class="ppt-prompt">' + PROMPTS[b] + "</span>" : "" : '<span class="ppt-text">' + linesHtml(s.text[b]) + "</span>") + "</span>";
    }).join("");
  }
  function slideName(s, i) { return "Slide " + (i + 1) + (s.text.title.trim() ? ": " + short(s.text.title) : ", no title yet"); }

  function elx(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined && text !== null) { e.textContent = text; }
    return e;
  }
  function button(cls, text, fn) { var b = elx("button", cls, text); b.type = "button"; b.addEventListener("click", fn); return b; }

  /* ---------- 5. The editor ---------- */

  var MAC = typeof navigator !== "undefined" && /Mac|iPhone|iPad/.test(navigator.platform || "");
  var line = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  var ICON = {
    save: line("M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6"), undo: line("M9 7L4 12l5 5M4 12h10a5 5 0 0 1 0 10h-2"), redo: line("M15 7l5 5-5 5M20 12H10a5 5 0 0 0 0 10h2"),
    add: line("M3 6h18v12H3zM12 9v6M9 12h6"), show: line("M3 4h18v12H3zM12 16v4M8 20h8M10 7.5l5 2.5-5 2.5z"), here: line("M3 4h18v12H3zM12 16v4M8 20h8M8 10h7M12 7l3 3-3 3")
  };
  var SMALL = 600, WIDE = 800;   // widths of the lesson box: under SMALL, text is typed in a box under the slide. From WIDE, the thumbnails are beside the slide

  /* Builds one presentation in mount. o: { deck, edits (saved work), task, onChange(code), noHelp }. */
  function buildDeck(mount, o) {
    var cfg = o.deck || {}, start = startSlides(cfg), first = startSaved(cfg), at0 = startAt(cfg, start);
    var st = { slides: start, at: at0, saved: first, shows: [] }, undo = [], redo = [], last = null;   // last: the last typing, so that a word is one step for Undo
    var has = function (t) { return !cfg.tools || cfg.tools.indexOf(t) >= 0; };
    var editors = {}, small = null, open = "", putting = false;   // open: the box that is in the typing box (small screens). putting: text goes into a box from here, not from the learner

    var root = elx("div", "wd ppt" + (o.task ? " ppt--task" : "")), app = elx("div", "wd-app ppt-app");
    var titleBar = elx("div", "wd-title"), fileName = elx("span", "wd-file"), saveState = elx("span", "wd-savestate");
    titleBar.appendChild(fileName);
    titleBar.appendChild(saveState);
    var ribbon = elx("div", "wd-ribbon");
    ribbon.setAttribute("role", "group");
    ribbon.setAttribute("aria-label", "Presentation buttons");
    function ribbonButton(cls, label, icon, title, fn) {
      var b = button("wd-rb " + cls, null, fn);
      b.innerHTML = (icon || "") + "<span>" + label + "</span>";
      b.title = title;
      b.setAttribute("aria-label", title);
      b.addEventListener("mousedown", function (e) { e.preventDefault(); });   // the cursor stays in its box (and a phone's keyboard stays open)
      ribbon.appendChild(b);
      return b;
    }
    if (cfg.save) {
      ribbonButton("ppt-rb-save", "Save", ICON.save, "Save (Ctrl + S)", doSave);
      ribbonButton("ppt-rb-saveas", "Save As", "", "Save As: choose a new name or folder", openSave);
    }
    var undoBtn = ribbonButton("ppt-rb-undo", "Undo", ICON.undo, "Undo (Ctrl + Z)", function () { step(undo, redo, "undo"); });
    var redoBtn = ribbonButton("ppt-rb-redo", "Redo", ICON.redo, "Redo (Ctrl + Y)", function () { step(redo, undo, "redo"); });
    if (has("new")) { ribbonButton("ppt-rb-new", "New Slide", ICON.add, "New Slide (Ctrl + M)", addSlide); }
    if (has("show")) {
      ribbonButton("ppt-rb-show", "From Beginning", ICON.show, "Slide show, From Beginning (F5)", function () { runShow(0); });
      ribbonButton("ppt-rb-here", "From Current Slide", ICON.here, "Slide show, From Current Slide (Shift + F5)", function () { runShow(st.at); });
    }
    var saveBox = elx("div", "wd-savebox");
    saveBox.hidden = true;
    var work = elx("div", "ppt-work"), thumbs = elx("div", "ppt-thumbs"), desk = elx("div", "ppt-desk"), slideEl = elx("div", "ppt-slide is-live");
    thumbs.setAttribute("role", "group");
    thumbs.setAttribute("aria-label", "Thumbnails");
    slideEl.setAttribute("role", "group");
    slideEl.tabIndex = -1;
    desk.appendChild(slideEl);
    var panel = elx("div", "ppt-panel");   // small screens: the typing box under the slide
    desk.appendChild(panel);
    work.appendChild(thumbs);
    work.appendChild(desk);
    var bar = elx("div", "wd-statusbar"), where = elx("span"), full = elx("span", "ppt-toomuch");
    bar.appendChild(where);
    bar.appendChild(full);
    [titleBar, ribbon, saveBox, work, bar].forEach(function (x) { app.appendChild(x); });
    root.appendChild(app);
    if (!o.noHelp) { root.appendChild(elx("p", "wd-keynote")); }
    var status = elx("p", "pc-status wd-status"), tools = elx("div", "pc-toolbar wd-tools");
    status.setAttribute("role", "status");
    root.appendChild(tools);
    root.appendChild(status);
    mount.appendChild(root);
    function say(t, bad) { status.textContent = t || ""; status.classList.toggle("ce-bad", !!bad); }

    function here() { return st.slides[st.at]; }
    function keyOf(s, box) { return s.id + " " + box; }
    function tell() { if (o.onChange) { o.onChange(writeEdits(st, start, first, at0)); } }

    // --- The text boxes. Each one is made the first time it is needed and then kept, so its cursor and keyboard are not disturbed
    function editorFor(s, box) {
      var k = keyOf(s, box), e = editors[k];
      if (e) { return e; }
      e = editors[k] = { id: s.id, box: box, holder: elx("div", "ppt-ed ppt-ed-" + box) };
      e.pg = W.buildPage(e.holder, { noHelp: true, doc: { paras: s.text[box].split("\n") }, onChange: function () { if (!putting) { typed(e); } } });
      e.page = e.holder.querySelector(".wd-page");
      e.page.setAttribute("aria-label", BOX_NAMES[box] + " box. " + PROMPTS[box] + ".");
      e.page.addEventListener("focus", function () { if (e.holder.parentNode) { e.holder.parentNode.classList.add("is-on"); } });
      e.page.addEventListener("blur", function () { if (e.holder.parentNode) { e.holder.parentNode.classList.remove("is-on"); } });
      return e;
    }
    function textIn(e) { return W.textOf(e.pg.paras()); }
    function fill(e, t) {   // the data goes into its box, if it is different there
      if (textIn(e) === t) { return; }
      putting = true;
      e.pg.setEdits(JSON.stringify({ p: t.split("\n") }));
      putting = false;
    }
    function setCaret(e, pos) {
      var before = textIn(e).slice(0, pos), i = before.split("\n").length - 1, left = pos - (before.lastIndexOf("\n") + 1), p = e.page.childNodes[i];
      if (!p) { return; }
      var walk = DOC.createTreeWalker(p, 4), n, node = p, off = 0;
      while ((n = walk.nextNode())) { node = n; off = Math.min(left, n.data.length); if (left <= n.data.length) { break; } left -= n.data.length; }
      window.getSelection().setBaseAndExtent(node, off, node, off);
    }
    function enter(box, pos) {   // the cursor goes into a box of the slide that is open
      var s = here(), e;
      if (!box || isLocked(s, box)) { slideEl.focus({ preventScroll: true }); return; }
      if (small) { openPanel(box); }
      e = editorFor(s, box);
      e.page.focus({ preventScroll: true });
      setCaret(e, pos === undefined ? s.text[box].length : pos);
    }

    // --- Changes. Every change makes new slides and keeps the old ones for Undo
    function keepOld() { undo.push(st.slides); if (undo.length > UNDO_MAX) { undo.shift(); } redo = []; }
    function typed(e) {
      var i = st.slides.map(function (s) { return s.id; }).indexOf(e.id), now = textIn(e);
      if (i < 0) { return; }
      var old = st.slides[i].text[e.box];
      if (old === now) { return; }
      // Undo takes back one word at a time, or one run of Backspace or Delete, as in Word Basic
      var d = diff(old, now), put = now.slice(d.a, d.y), kind = put === "\n" ? "" : d.x === d.a ? "type" : put ? "fix" : "cut";
      var goesOn = last && last.key === keyOf(e, e.box) && !redo.length && undo.length && (
        kind === "type" ? last.kind === "type" && d.a === last.end && !(/\S/.test(put) && /[\s\u000b]$/.test(old.slice(0, d.a))) :
          kind === "fix" ? last.kind === "type" && d.x === last.end :   // a phone keyboard corrects the word it is writing
            kind === "cut" ? last.kind === "cut" && (d.x === last.end || d.a === last.end) : false);
      if (!goesOn) { keepOld(); }
      last = kind ? { key: keyOf(e, e.box), kind: kind === "fix" ? "type" : kind, end: d.y } : null;
      st.slides = st.slides.map(function (s, k) { return k === i ? withText(s, e.box, now) : s; });
      changed();
    }
    function changed() {
      if (st.saved && isCloud(st.saved.folder)) { st.saved = { name: st.saved.name, folder: st.saved.folder, text: deckText(st.slides) }; }   // AutoSave
      if (status.classList.contains("ce-bad")) { say(""); }
      draw();
      tell();
    }
    function addSlide() {
      settle();
      keepOld();
      last = null;
      st.slides = st.slides.slice();
      st.slides.splice(st.at + 1, 0, newSlide(here()));
      st.at += 1;
      open = "";
      changed();
      if (!small) { enter("title"); }
      say("Slide " + (st.at + 1) + " is new. " + (small ? "Tap a box on it to type." : "Type its title, or click another box."));
    }
    function step(from, to, word) {   // Undo and Redo
      settle();
      if (!from.length) { say("There is nothing to " + word + "."); return; }
      var now = st.slides, had = app.contains(DOC.activeElement);
      to.push(now);
      st.slides = from.pop();
      last = null;
      var w = whereChanged(now, st.slides);
      st.at = w.i;
      if (small && !w.box) { open = ""; }
      changed();
      if (had && w.box && (!small || open)) { enter(w.box, w.pos); }
      else if (had && !app.contains(DOC.activeElement)) { slideEl.focus({ preventScroll: true }); }   // its box has gone, and the next key must still come here
      say(word === "undo" ? "Undone. Redo brings it back." : "Redone.");
    }
    function settle() { Object.keys(editors).forEach(function (k) { editors[k].pg.finish(); }); }   // a word that a phone keyboard is still writing is finished first
    function goTo(i, focus) {
      settle();
      if (i < 0 || i >= st.slides.length || i === st.at) { return; }
      st.at = i;
      last = null;
      open = "";
      draw();
      tell();
      if (focus) { slideEl.focus({ preventScroll: true }); }
    }

    // --- Drawing
    function draw() {
      var s = here(), live = {};
      st.slides.forEach(function (x) { boxesOf(x).forEach(function (b) { live[keyOf(x, b)] = x; }); });
      Object.keys(editors).forEach(function (k) { var e = editors[k]; if (live[k]) { fill(e, live[k].text[e.box]); } else if (e.holder.parentNode) { e.holder.parentNode.removeChild(e.holder); } });
      drawSlide(s);
      drawThumbs();
      undoBtn.disabled = !undo.length;
      redoBtn.disabled = !redo.length;
      where.textContent = "Slide " + (st.at + 1) + " of " + st.slides.length;
      var v = st.saved, was = v && v.text === deckText(st.slides);
      fileName.textContent = (v ? v.name + ".pptx" : (cfg.save && cfg.save.name) || "Presentation1") + " - PowerPoint";
      saveState.textContent = !cfg.save ? "" : !v ? "Not saved yet" : isCloud(v.folder) ? "AutoSave: On. Saved to " + v.folder : was ? "Saved to " + v.folder : "Changes not saved";
      saveState.classList.toggle("is-off", !!cfg.save && !was);
      measure();
    }
    var onShow = "";   // which slide and which kind of boxes are drawn now
    function drawSlide(s) {
      var want = s.id + (small ? " small" : " big");
      slideEl.setAttribute("aria-label", slideName(s, st.at));
      if (small) {
        if (onShow !== want || slideEl.getAttribute("data-text") !== deckText([s]) + open) {
          slideEl.innerHTML = slideHtml(s, true);
          slideEl.setAttribute("data-text", deckText([s]) + open);
          boxesOf(s).forEach(function (b, i) {
            var el = slideEl.children[i];
            if (isLocked(s, b)) { el.classList.add("is-locked"); return; }
            el.setAttribute("role", "button");
            el.setAttribute("data-box", b);
            el.tabIndex = 0;
            el.setAttribute("aria-label", BOX_NAMES[b] + ": " + (s.text[b].trim() || "empty") + ". Tap to type.");
            el.classList.toggle("is-on", b === open);
          });
        }
        drawPanel();
      } else if (onShow !== want) {
        slideEl.textContent = "";
        slideEl.removeAttribute("data-text");
        panel.textContent = "";
        boxesOf(s).forEach(function (b) {
          var el = elx("div", "ppt-box ppt-box-" + b + " ppt-in-" + s.lay);
          if (isLocked(s, b)) { el.className += " is-locked"; el.innerHTML = '<span class="ppt-text">' + linesHtml(s.text[b]) + "</span>"; }
          else { el.setAttribute("data-prompt", PROMPTS[b]); el.setAttribute("data-box", b); el.appendChild(editorFor(s, b).holder); }
          slideEl.appendChild(el);
        });
      }
      if (!small) { boxesOf(s).forEach(function (b, i) { slideEl.children[i].classList.toggle("is-empty", s.text[b] === "" && !isLocked(s, b)); }); }
      onShow = want;
    }
    function drawPanel() {
      var s = here(), key = open ? keyOf(s, open) : "";
      if (panel.getAttribute("data-key") === key && panel.firstChild) { return; }
      panel.textContent = "";
      panel.setAttribute("data-key", key);
      if (!open) { panel.appendChild(elx("p", "ppt-panel-hint", boxesOf(s).every(function (b) { return isLocked(s, b); }) ? "This slide is locked." : "Tap a box on the slide to type in it.")); return; }
      var head = elx("p", "ppt-panel-head");
      head.appendChild(elx("span", null, BOX_NAMES[open] + " box, slide " + (st.at + 1)));
      head.appendChild(button("ppt-panel-done", "Done", function () { settle(); open = ""; if (DOC.activeElement) { DOC.activeElement.blur(); } onShow = ""; draw(); }));
      panel.appendChild(head);
      panel.appendChild(editorFor(s, open).holder);
    }
    function openPanel(box) {
      if (open !== box) { settle(); open = box; last = null; onShow = ""; draw(); }
    }
    function drawThumbs() {
      st.slides.forEach(function (s, i) {
        var b = thumbs.children[i], html = '<span class="ppt-thumb-n" aria-hidden="true">' + (i + 1) + '</span><span class="ppt-slide" aria-hidden="true">' + slideHtml(s, false) + "</span>";
        if (!b) {
          b = button("ppt-thumb", null, function () { goTo(Array.prototype.indexOf.call(thumbs.children, this), false); });
          thumbs.appendChild(b);
        }
        if (b._html !== html) { b.innerHTML = b._html = html; }
        b.setAttribute("aria-label", slideName(s, i));
        if (i === st.at) { b.setAttribute("aria-current", "true"); } else { b.removeAttribute("aria-current"); }
      });
      while (thumbs.children.length > st.slides.length) { thumbs.removeChild(thumbs.lastChild); }
      var now = thumbs.children[st.at], tr = thumbs.getBoundingClientRect(), r = now.getBoundingClientRect();   // the open slide's thumbnail stays in view, without moving the web page
      if (r.left < tr.left || r.right > tr.right) { thumbs.scrollLeft += r.left - tr.left - 12; }
      if (r.top < tr.top || r.bottom > tr.bottom) { thumbs.scrollTop += r.top - tr.top - 12; }
    }
    function measure() {   // PowerPoint makes the text smaller when a box is too full. Here the box says so
      var too = Array.prototype.filter.call(slideEl.children, function (el) {
        var t = el.querySelector(small ? ".ppt-text" : ".wd-page, .ppt-text"), over = !!t && el.clientHeight > 0 && t.scrollHeight > el.clientHeight + 3;
        el.classList.toggle("is-full", over);
        return over;
      }).length;
      full.textContent = too ? "Too much text for the box. PowerPoint would make it smaller." : "";
    }
    function resize() {
      var w = app.clientWidth;
      if (!w) { return; }   // this step of the lesson is not on show
      var next = w < SMALL, note = root.querySelector(".wd-keynote");
      app.classList.toggle("is-wide", w >= WIDE);
      if (next !== small) {
        small = next;
        app.classList.toggle("is-small", small);
        onShow = "";
        panel.removeAttribute("data-key");
        open = "";
        if (note) { note.textContent = (small ? "Tap a box on the slide, then type in the box under it." : "Click a box on the slide, then type.") + (start.some(function (s) { return s.locks.length; }) ? " Boxes with a grey background are locked." : ""); }
        draw();
      } else { measure(); }
    }

    // --- Mouse, touch and keys
    slideEl.addEventListener("click", function (e) {
      var el = e.target.closest("[data-box]");
      if (small && el) { enter(el.getAttribute("data-box")); return; }
      if (e.target.closest(".is-locked")) { say("That box is part of the question, so it is locked.", true); }
    });
    slideEl.addEventListener("mousedown", function (e) {   // a click in the empty part of a box puts the cursor at the end of its text
      var el = e.target.closest("[data-box]");
      if (small || !el || e.target.closest(".wd-page")) { return; }
      e.preventDefault();
      enter(el.getAttribute("data-box"));
    });
    app.addEventListener("beforeinput", function (e) {   // Undo from a phone's keyboard, a shake or the browser's menu
      if (/^history/.test(e.inputType || "") && e.target.closest && e.target.closest(".wd-page")) { e.preventDefault(); e.stopPropagation(); step(e.inputType === "historyUndo" ? undo : redo, e.inputType === "historyUndo" ? redo : undo, e.inputType === "historyUndo" ? "undo" : "redo"); }
    }, true);
    app.addEventListener("keydown", function (e) {   // before the text box sees the key
      if (e.isComposing || e.keyCode === 229) { return; }
      var k = (e.key || "").toLowerCase(), cmd = (MAC ? e.metaKey : e.ctrlKey) && !e.altKey, inSave = saveBox.contains(e.target), onThumb = e.target.closest(".ppt-thumb"), hit = true;
      if (k === "f5" || MAC && e.metaKey && k === "enter") {
        var fromHere = k === "f5" ? e.shiftKey : !e.shiftKey;
        if (has("show")) { runShow(fromHere ? st.at : 0); } else { say("There is no slide show in this step."); }
      } else if (k === "m" && e.ctrlKey && !e.altKey && !e.shiftKey) { if (has("new")) { addSlide(); } else { say("You do not need a new slide here."); } }
      else if (cmd && k === "s" && !e.shiftKey) { doSave(); }
      else if (inSave) { hit = false; }
      else if (cmd && k === "z") { if (e.shiftKey) { step(redo, undo, "redo"); } else { step(undo, redo, "undo"); } }
      else if (cmd && k === "y") { step(redo, undo, "redo"); }
      else if (cmd && k === "d") { say("You learn how to duplicate a slide in Section 2."); }
      else if ((k === "pagedown" || k === "pageup") && !e.ctrlKey) { goTo(st.at + (k === "pagedown" ? 1 : -1), true); }
      else if (onThumb && /^arrow(up|down|left|right)$/.test(k)) { goTo(st.at + (/down|right/.test(k) ? 1 : -1)); thumbs.children[st.at].focus({ preventScroll: true }); }
      else if ((k === "enter" || k === " ") && e.target.getAttribute("role") === "button") { enter(e.target.getAttribute("data-box")); }
      else if (k === "escape" && e.target.closest(".wd-page")) { slideEl.focus({ preventScroll: true }); }
      else { hit = false; }
      if (hit) { e.preventDefault(); e.stopPropagation(); }
    }, true);

    // --- Saving: a practice Save As box, as in Word Basic. Nothing is written to the learner's computer
    function doSave() {
      settle();
      if (!cfg.save) { say("Your work here is kept for you, so there is nothing to save. In PowerPoint, Ctrl + S saves your presentation."); return; }
      if (!st.saved) { openSave(); return; }
      st.saved = { name: st.saved.name, folder: st.saved.folder, text: deckText(st.slides) };
      changed();
      say("Saved again as " + st.saved.name + ".pptx in " + st.saved.folder + ".");
    }
    function openSave() {
      settle();
      saveBox.textContent = "";
      saveBox.hidden = false;
      saveBox.setAttribute("role", "group");
      saveBox.setAttribute("aria-label", "Save As");
      saveBox.appendChild(elx("p", "wd-savebox-title", "Save As"));
      var l1 = elx("label", "wd-field"), l2 = elx("label", "wd-field"), name = elx("input"), wrap = elx("span", "wd-namewrap"), folder = elx("select"), msg = elx("p", "wd-savebox-msg"), row = elx("p", "wd-savebox-buttons");
      name.type = "text";
      name.maxLength = 80;
      name.autocomplete = "off";
      name.spellcheck = false;
      name.value = st.saved ? st.saved.name : cfg.save.name || "Presentation1";
      wrap.appendChild(name);
      wrap.appendChild(elx("span", "wd-ext", ".pptx"));
      l1.appendChild(elx("span", null, "File name"));
      l1.appendChild(wrap);
      (cfg.save.folders || ["Documents"]).forEach(function (f) { var op = elx("option", null, f); op.value = f; folder.appendChild(op); });
      if (st.saved) { folder.value = st.saved.folder; }
      l2.appendChild(elx("span", null, "Folder"));
      l2.appendChild(folder);
      msg.setAttribute("role", "alert");
      function close() { saveBox.hidden = true; slideEl.focus({ preventScroll: true }); }
      function go() {
        var n = bareName(name.value), bad = W.badName(n);
        if (bad) { msg.textContent = bad; name.focus(); return; }
        st.saved = { name: n, folder: folder.value, text: deckText(st.slides) };
        close();
        changed();
        say("Saved as " + n + ".pptx in " + st.saved.folder + "." + (isCloud(st.saved.folder) ? " AutoSave is on, so new changes are saved for you." : ""));
      }
      row.appendChild(button("quiz-button wd-save-ok", "Save", go));
      row.appendChild(button("quiz-button pdf-secondary", "Cancel", function () { close(); say("Not saved."); }));
      [l1, l2, msg, row].forEach(function (x) { saveBox.appendChild(x); });
      saveBox.onkeydown = function (e) { if (e.key === "Escape") { e.preventDefault(); close(); } else if (e.key === "Enter" && e.target === name) { e.preventDefault(); go(); } };
      name.focus();
      name.select();
    }

    function runShow(from) {
      settle();
      if (DOC.activeElement && DOC.activeElement !== DOC.body) { DOC.activeElement.blur(); }   // a phone's keyboard closes
      openShow(st.slides, from, function (at, far) {
        var run = [from + 1, far + 1, st.slides.length];
        st.shows = st.shows.filter(function (x) { return x.join() !== run.join(); }).concat([run]).slice(-12);
        open = "";
        st.at = at;   // PowerPoint goes back to the last slide that was on the screen
        last = null;
        draw();
        tell();
        slideEl.focus({ preventScroll: true });
        say("The slide show has ended.");
      });
    }

    function setAll(code) {   // code: saved work, or "" for the starting presentation
      var e = readEdits(code, start);
      st = e ? { slides: e.slides, at: e.at, saved: e.saved, shows: e.shows } : { slides: start, at: at0, saved: first, shows: [] };
      undo = e ? [] : (cfg.history || []).map(function (h) { return h.map(function (x, i) { var s = readSlide(x, i); return start[i] ? makeSlide(s.lay, s.text, start[i].locks, i, start[i].id) : s; }); });
      redo = [];
      last = null;
      open = "";
      onShow = "";
      panel.removeAttribute("data-key");
      saveBox.hidden = true;
      draw();
      return !!e;
    }
    setAll(o.edits || "");
    resize();
    if (window.ResizeObserver) { new ResizeObserver(resize).observe(app); } else { window.addEventListener("resize", resize); }

    return {
      root: root, tools: tools, say: say, finish: settle, state: function () { return st; },
      edits: function () { return writeEdits(st, start, first, at0); }, setEdits: setAll,
      apply: function (solution) {   // the help ladder's "Copy it into my editor"
        var s = parseSolution(solution, start);
        keepOld();
        last = null;
        st = { slides: s.slides, at: s.at, shows: s.shows, saved: s.save ? { name: s.save.name, folder: s.save.folder, text: deckText(s.slides) } : st.saved ? { name: st.saved.name, folder: st.saved.folder, text: deckText(s.slides) } : null };
        open = "";
        onShow = "";
        draw();
      },
      focus: function () { slideEl.focus({ preventScroll: true }); }
    };
  }

  /* ---------- 6. The slide show ---------- */

  /* Shows the slides one at a time over the whole window, and on the full screen where the browser allows it (iPhones do not).
     done(at, far): the last slide on the screen, and the furthest one. */
  function openShow(slides, from, done) {
    var at = from, far = from, over = false, ended = false, wasFull = false;
    var box = elx("div", "ppt-show"), stage = elx("div", "ppt-stage"), slide = elx("div", "ppt-slide"), end = elx("p", "ppt-show-end", "End of slide show, click to exit."), bar = elx("div", "ppt-show-bar"), count = elx("span", "ppt-show-n");
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-modal", "true");
    box.setAttribute("aria-label", "Slide show");
    stage.tabIndex = -1;
    stage.setAttribute("aria-live", "polite");
    stage.appendChild(slide);
    stage.appendChild(end);
    var back = button("ppt-show-btn", "\u25c0 Back", function () { go(-1); }), next = button("ppt-show-btn", "Next \u25b6", function () { go(1); }), stop = button("ppt-show-btn ppt-show-stop", "End show", finish);
    [back, count, next, stop].forEach(function (x) { bar.appendChild(x); });
    box.appendChild(stage);
    box.appendChild(bar);
    (DOC.fullscreenElement || DOC.body).appendChild(box);
    DOC.documentElement.classList.add("ppt-showing");

    function draw() {
      slide.hidden = over;
      end.hidden = !over;
      if (!over) { slide.innerHTML = slideHtml(slides[at], false); far = Math.max(far, at); }
      back.disabled = at === 0 && !over;
      count.textContent = over ? "End" : (at + 1) + " / " + slides.length;
      count.setAttribute("aria-label", over ? "End of the slide show" : "Slide " + (at + 1) + " of " + slides.length);
      if (back.disabled && DOC.activeElement === back) { stage.focus({ preventScroll: true }); }
    }
    function go(d) {
      if (over) { if (d > 0) { finish(); return; } over = false; }
      else if (d > 0 && at === slides.length - 1) { over = true; }
      else { at = Math.max(0, at + d); }
      draw();
    }
    function finish() {
      if (ended) { return; }
      ended = true;
      DOC.removeEventListener("fullscreenchange", onFull);
      DOC.documentElement.classList.remove("ppt-showing");
      var gone = false, clear = function () { if (!gone) { gone = true; box.parentNode.removeChild(box); done(at, far); } };   // the cursor can only go back to the slide when the show has gone
      if (wasFull && DOC.fullscreenElement === box) { box.classList.add("is-over"); DOC.exitFullscreen().then(clear, clear); setTimeout(clear, 600); }   // taken away too early, it would close the lesson's own full screen too
      else { clear(); }
    }
    function onFull() { if (DOC.fullscreenElement === box) { wasFull = true; } else if (wasFull) { finish(); } }   // Esc leaves the full screen before the page sees the key
    stage.addEventListener("click", function () { go(1); });
    box.addEventListener("keydown", function (e) {
      var k = e.key, onButton = e.target.closest("button");
      if (k === "Tab") {   // Tab stays in the show
        var list = [back, next, stop].filter(function (b) { return !b.disabled; }), i = list.indexOf(DOC.activeElement);
        e.preventDefault();
        list[(i + (e.shiftKey ? (i < 0 ? list.length : list.length - 1) : 1)) % list.length].focus();
        return;
      }
      if (e.ctrlKey || e.metaKey || e.altKey) { return; }
      if ((k === "Enter" || k === " ") && onButton) { return; }
      if (k === "Escape") { finish(); }
      else if (/^(ArrowRight|ArrowDown|PageDown|Enter| |n|N)$/.test(k)) { go(1); }
      else if (/^(ArrowLeft|ArrowUp|PageUp|Backspace|p|P)$/.test(k)) { go(-1); }
      else if (k === "Home" || k === "End") { over = false; at = k === "Home" ? 0 : slides.length - 1; draw(); }
      else if (k !== "F5") { return; }
      e.preventDefault();
      e.stopPropagation();
    });
    DOC.addEventListener("fullscreenchange", onFull);
    draw();
    stage.focus({ preventScroll: true });
    if (box.requestFullscreen) { box.requestFullscreen().catch(function () { /* the show already covers the window */ }); }
  }

  /* ---------- 7. Task editor and examples ---------- */

  /* The task editor used by js/py-course.js, with the same buttons as makeEditor in js/word-course.js. kit: the lesson player's helpers.
     opts: { code (the learner's work), task, taskId, onPass }. */
  function makeEditor(mount, opts, kit) {
    var task = opts.task || {}, isTask = !!opts.task, box = mount.closest("[data-pc-task]"), beforeReset = null, undoBtn = null;
    function keep(code, now) { kit.progress.code[opts.taskId] = code; kit.saveProgress(!now); }
    var pg = buildDeck(mount, {
      deck: task.deck, edits: opts.code, task: isTask,
      onChange: function (code) {
        if (!isTask) { return; }
        keep(code);
        if (undoBtn && !undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; }
      }
    });
    if (!isTask) { return { focus: pg.focus }; }
    var submit = button("quiz-button pc-submit", "\u2713 Submit", mark), fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "\u26f6 Full screen", toggleFull);
    submit.setAttribute("data-pc-action", "");
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = "Make the slides bigger";
    pg.tools.appendChild(submit);
    pg.tools.appendChild(fullBtn);
    var result = elx("div", "pc-result"), resetRow = elx("p", "pc-reset-row");
    result.hidden = true;
    result.tabIndex = -1;
    pg.root.appendChild(result);
    undoBtn = button("py-linkbtn", "Undo reset", function () {
      if (beforeReset === null) { return; }
      pg.setEdits(beforeReset);
      keep(beforeReset, true);
      beforeReset = null;
      undoBtn.hidden = true;
      pg.say("Your work is back.");
    });
    undoBtn.hidden = true;
    resetRow.appendChild(undoBtn);
    resetRow.appendChild(button("py-linkbtn", "Reset slides", function () {
      beforeReset = pg.edits();
      pg.setEdits("");
      keep("", true);
      undoBtn.hidden = false;
      pg.say("The slides are back to how they started. Click Undo reset to get your own work back.");
    }));
    pg.root.appendChild(resetRow);
    var items = box ? box.querySelectorAll("[data-pc-check]") : [];

    function mark() {
      var typing = kit.keyboardOpen ? kit.keyboardOpen() : false;
      pg.finish();
      typing = (kit.closeKeyboard ? kit.closeKeyboard() : false) || typing;
      var results = runChecks(task.checks || [], pg.state()), passed = results.every(function (m) { return m.ok; });
      items.forEach(function (li, k) {
        var old = li.querySelector(".pc-check-msg"), m = results[k];
        li.classList.remove("is-pass", "is-fail");
        if (old) { old.remove(); }
        if (!m) { return; }
        li.classList.add(m.ok ? "is-pass" : "is-fail");
        if (!m.ok) { li.appendChild(elx("span", "pc-check-msg", m.message)); }
      });
      result.hidden = false;
      result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
      result.innerHTML = passed
        ? "<p><strong>Great work!</strong> Your slides passed every check.</p>"
        : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your slides, then click Submit again.</p>";
      pg.say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
      if (passed && opts.onPass) { opts.onPass(); }
      var go = function () { if (passed && kit.revealFinish) { kit.revealFinish(pg.root); } else if (kit.reveal) { kit.reveal(result, false); } };
      if (typing && kit.waitForSettle) { kit.waitForSettle(go); } else { go(); }
    }
    if (box) {   // the help ladder in js/py-course.js uses the same three functions as for a Word Basic page
      box.wdPage = {
        get: pg.edits,
        set: function (v) { pg.setEdits(v); keep(pg.edits(), true); },
        solve: function (solution) { pg.apply(solution); keep(pg.edits(), true); }
      };
    }

    // Full screen (tablets and larger), as in the other course editors
    var fullBox = box || pg.root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      fullBox.classList.toggle("ppt-full", on);
      DOC.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "\u2715 Exit full screen" : "\u26f6 Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    function toggleFull() {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && DOC.fullscreenElement && DOC.exitFullscreen) { DOC.exitFullscreen().catch(function () {}); }
    }
    DOC.addEventListener("fullscreenchange", function () { if (!DOC.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    if (opts.code) { pg.say("Your saved work is back from last time."); }
    return { focus: pg.focus };
  }

  function initExamples() {
    DOC.querySelectorAll("[data-ppt-deck]").forEach(function (holder, k) {
      var deck;
      try { deck = JSON.parse(holder.getAttribute("data-ppt-deck")); } catch (e) { return; }
      holder.textContent = "";
      var pg = buildDeck(holder, { deck: deck, noHelp: k > 0 });
      var rb = button("quiz-button pdf-secondary", "Reset", function () { pg.setEdits(""); pg.say("The slides are back as they were."); });
      rb.title = "Put the slides back as they were";
      pg.tools.appendChild(rb);
      holder.classList.add("is-live");
    });
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); }
  }

  var api = { colour: escHtml, editor: makeEditor, buildDeck: buildDeck, runChecks: runChecks, parseSolution: parseSolution, startSlides: startSlides, startSaved: startSaved, startAt: startAt,
    readEdits: readEdits, writeEdits: writeEdits, deckText: deckText, sameDeck: sameDeck, whereChanged: whereChanged, slideHtml: slideHtml, LAYOUTS: LAYOUTS };
  if (typeof window !== "undefined") { window.PowerPointCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
