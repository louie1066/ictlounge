/* Word Basic course (word-course/ pages, built by generate.py from content/word-course).
   A page that works like Word's, used by the lesson player in js/py-course.js (window.WordCourse). It must load before py-course.js.

   How it works: the document is data, a list of paragraphs {t: text, k: locked}. Keys and buttons change the data and the page is
   drawn again. Typing that a browser will not let us handle ourselves (phone keyboards, accents, handwriting) is read back from the
   page into the data. Checks read the data, never the HTML, so results are the same in every browser.

   Parts of this file:
   1. The document as data: positions, replace (with locked paragraphs), words, saved work
   2. Checks for Submit: text, paragraphs, words, no_blank_lines, no_space_padding, saved, format, only, contrast, fonts
   3. Solutions as text, and colours for code boxes (none: Word has no code)
   4. The page: drawing it, finding the cursor, typing, phone keyboards, undo and redo, Show/Hide marks, Save box
   5. Task editor (Submit, Full screen, Reset, Undo reset) and examples on the page ([data-wd-doc])

   Section 2 added: looks (a paragraph can have "m", the look of each part of its text), selecting, the clipboard, Find and Replace, and
   spelling marks.
   Section 3 added: the Font buttons (part 1b has the formats as data, "The Font buttons" in part 4 the buttons).
   Section 4 added: the Paragraph buttons (part 1c has paragraph formats as data, "The Paragraph buttons" in part 4 the actions).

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
                                   "biu" bold, italic, underline; "font" font and size; "colour" font colour and highlight; "case" Change Case,
                                   superscript and subscript; "paint" Format Painter and Clear All Formatting; "align" the four align buttons; "line" line
                                   spacing; "space" space before and after; "indent" Decrease and Increase Indent; "tab" one tab stop; "list" Bullets
                                   and Numbering. With "indent", "tab" or "list" the Tab key works as in Word (Esc, then Tab, leaves the page);
                                   "style" the buttons Normal, Heading 1, Heading 2 and Title; "update" the small arrow beside each one, with Update to Match
                                   Selection; "nav" the Navigation pane (it starts closed. With "navopen": true it starts open)
                                   Section 6: "pic" the Pictures button (with "pics": ["frog"], only those drawings), "size" sizing handles and the
                                   Height and Width boxes, "crop", "wrap" Wrap Text, "alt" Alt Text, "caption" Insert Caption. Reset comes with "size" or "crop"
     "styles": {"h1": {"l": "s:20 c:red", "f": "sb:18 sa:4"}}   styles that are different from STYLES below when the page starts
     "web": {"title": "...", "t": "..."}   a small web page above the page, with text to copy that has its own look
     "spell": {"recieve": ["receive"]}     words to mark with a red line, with suggestions. "grammar": {"dogs is": ["dogs are"]} is the same
                                   with a double blue line. This is a list for the lesson, not a real spelling checker
   A paragraph can start with a look: {"t": "...", "look": "web"}, or with a look for each part: {"t": "...", "m": [[4, "b s:16"], [9, ""]]}. A look is a
   list of short words with spaces between them: one of LOOKS below (.wd-look-... in css/styles.css), then b, i, u, f:arial (FONTS), s:16 (points),
   c:red (COLOURS), h:yellow (HIGHLIGHTS), sup or sub. generate.py and scripts/make_word_section3.py write the same words.
   "f" is the format of the whole paragraph, in the same way: al:center (or right, justify), ls:1.5 (line spacing), sb:12 and sa:12 (points before and
   after), in:1 (indent steps), first (first line indent), ts:8 (tab stop, cm), li:bullet or li:number, lv:1 (list level, 0 is the main list),
   st:h1, st:h2 or st:title (its style). A styled paragraph also has the formats of its style written out in "f" and "look": see STYLES, and styled() in
   scripts/make_word_section5.py, which writes them.
   A task's "solution" is the finished page, one line for each paragraph, locked ones too. A last line such as
   "[Save as club-notice in School]" saves the page, and "[Select We meet at four.]" selects those words. "[Format Lost cat: Bold, 24 pt, Dark Red]"
   formats words ("line 2", "everything" and "the 2 in H2O" work too) and "[Clear line 2]" takes formats away. With one of these two, or a [Paragraph ...] line, in a solution, the other text
   keeps the formats it has on the starting page. Pictures: "[Insert Frog under line 2]", "[Insert Frog at the start of line 2]", "[Picture Frog: 6 cm wide,
   Crop left 30%, Square right]" (see readPicWords), "[Alt text Frog: ...]", "[Caption Frog: ...]" and, for a paragraph that is only a picture, "[Frog picture]".
   Line numbers count paragraphs with words. "[Paragraph line 1: Center, 12 pt after]" formats paragraphs ("lines 2-5" and "everything" work too): see
   readParaWords. "[Style lines 2, 5: Heading 1]" gives paragraphs a style and "[Change Heading 1: Dark Red, 24 pt, 12 pt before]" changes a style
   everywhere. Paragraphs from the starting page always keep their paragraph formats.
   Section 7 added: tables (part 1f has tables as data, tableTools() in part 4 the buttons). In "paras" every cell is a paragraph with "c": see readCell. Tools:
     "table" the Table button; "rows" insert and delete rows and columns; "width" column width and AutoFit Contents; "merge" Merge Cells and Split Cells;
     "design" Header Row, Shading and Borders. The Tab key moves from cell to cell. In a solution, a table is one line for each row, "| Monday | Swimming |",
     and lines such as "[Insert row below row 2]", "[Merge row 4, columns 2-6]" and "[Row 1: Bold, Dark Blue shading]" say what was done: see tableJob.
   Line numbers do not count the cells of a table.
   Section 8 added: pages (part 1g has pages as data, pageTools() in part 4 the buttons). A page break is the character "\f" in a paragraph of its own. Paper, margins,
   header, footer and page number are in "page" beside the paragraphs: {"size": "a4", "orient": "landscape", "margins": "narrow" or [top, bottom, left, right] in cm, "header": "...",
     "header_align": "right", "footer": "...", "footer_align": "...", "number": "bottom center"}: see readSetup. A contents list is paragraphs with the styles toct, toc1 and toc2. Tools:
     "setup" Size, Orientation and Margins; "break" Page Break; "header" Header and Footer; "number" Page Number; "contents" Table of Contents and Update Table; "print" the Print
     box with the preview; "pdf" the choice PDF in Save As (needs "save"). With "page" or one of these tools, the paper is drawn page by page.
     In a solution: "[Page break]" and "[Contents list]" are lines of the page. "[Page: A4, Landscape, Narrow margins]", "[Header: Our Club, Right]", "[Footer: ...]", "[Page number: Bottom of
     Page, Center]", "[Print pages 2-3, 1 copy]" and "[Save as PDF club-plan in School]" say what was done. Line numbers do not count the contents list. */
(function () {
  "use strict";

  var MORE = (typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {}).WordMore || null;   // js/word-igcse.js, on the pages of Word for IGCSE ICT only

  /* ---------- 1. The document as data ---------- */

  function clean(t) { return String(t == null ? "" : t).replace(/\u00a0/g, " ").replace(/[\u200b\ufeff]/g, "").replace(/\r\n?/g, "\n"); }
  function para(p) {
    if (typeof p === "string") { return { t: clean(p).replace(/\n/g, "\u000b"), k: false }; }
    var t = clean(p.t).replace(/\n/g, "\u000b"), q = { t: t, k: !!(p.lock || p.k) }, m = p.look ? [[t.length, p.look]] : p.m;
    m = m && t ? pack(unpack({ t: t, m: m })) : null;
    if (m) { q.m = m; }
    return withPara(p.c ? withCell(q, p) : q, p.f);
  }
  function withCell(q, p) { if (p.c) { q.c = p.c; } return q; }   // q is in the same table cell as p
  function startParas(doc) { var l = checkTables(((doc && doc.paras) || []).map(para)); return withStyles(l.length ? l : [para("")], doc && doc.page ? withSetup(doc.styles, doc.page) : doc && doc.styles); }
  function copy(paras) { return withStyles(paras.map(function (p) { return withPara(withCell(p.m ? { t: p.t, k: p.k, m: p.m } : { t: p.t, k: p.k }, p), p.f); }), paras.styles); }
  function textOf(paras) { return paras.map(function (p) { return p.t; }).join("\n"); }
  function looksOf(paras) { return JSON.stringify(paras.map(function (p) { return p.c ? [p.m || 0, p.f || 0, p.c] : p.f ? [p.m || 0, p.f] : p.m || 0; })) + (paras.styles ? JSON.stringify(paras.styles) : ""); }
  function same(a, b) { return textOf(a) === textOf(b) && looksOf(a) === looksOf(b); }

  /* Looks: how text looks when it is not the page's own look. "m" is a list of [number of characters, look], such as [[5, "web"], [3, ""]],
     and is left out when the whole paragraph has the page's look. unpack() gives one look for each character. */
  var LOOKS = ["web", "poster", "note"];
  function unpack(p) {
    var out = [];
    (p.m || []).forEach(function (x) { var l = tidy(x[1]); for (var i = 0; i < x[0]; i++) { out.push(l); } });
    while (out.length < p.t.length) { out.push(""); }
    return out.slice(0, p.t.length);
  }
  function pack(list) {
    var m = [];
    list.forEach(function (l) { if (m.length && m[m.length - 1][1] === l) { m[m.length - 1][0]++; } else { m.push([1, l]); } });
    return m.some(function (x) { return x[1]; }) ? m : null;
  }

  /* ---------- 1b. Formats: a look as data ---------- */

  var FONTS = { aptos: "Aptos", arial: "Arial", calibri: "Calibri", comic: "Comic Sans MS", georgia: "Georgia", impact: "Impact", times: "Times New Roman", verdana: "Verdana" };
  var SIZES = [8, 9, 10, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28, 36, 48, 72];
  // Word's standard colours, with a light grey to show weak contrast
  var COLOURS = { auto: ["Automatic", "#1f1f1f"], darkred: ["Dark Red", "#c00000"], red: ["Red", "#ff0000"], orange: ["Orange", "#ffc000"], yellow: ["Yellow", "#ffff00"],
    lightgreen: ["Light Green", "#92d050"], green: ["Green", "#00b050"], lightblue: ["Light Blue", "#00b0f0"], blue: ["Blue", "#0070c0"], darkblue: ["Dark Blue", "#002060"],
    purple: ["Purple", "#7030a0"], lightgrey: ["Light Grey", "#bfbfbf"], white: ["White", "#ffffff"], teal: ["Dark Teal", "#0f4761"] };   // teal: the colour of Word's headings, only on pages with styles. white: only with table shading
  var HIGHLIGHTS = { none: ["No Color", "#ffffff"], yellow: ["Yellow", "#ffff00"], brightgreen: ["Bright Green", "#00ff00"], turquoise: ["Turquoise", "#00ffff"], pink: ["Pink", "#ff00ff"] };
  var BASE = { web: { f: "georgia", s: 16, hex: "#1d4ed8", back: "#fef9c3" }, poster: { f: "impact", s: 16, hex: "#b91c1c" }, note: { fname: "Segoe Print", s: 12, hex: "#15803d" } };

  function readLook(l) {   // "b s:16" -> {b: true, s: 16}
    var o = {};
    String(l || "").split(" ").forEach(function (x) {
      var v = x.slice(2);
      if (LOOKS.indexOf(x) >= 0) { o.base = x; }
      else if (x === "b" || x === "i" || x === "u") { o[x] = true; }
      else if (x === "sup" || x === "sub") { o.v = x; }
      else if (/^f:/.test(x) && FONTS[v]) { o.f = v; }
      else if (/^s:/.test(x) && Number(v) >= 1 && Number(v) <= 200) { o.s = Number(v); }
      else if (/^c:/.test(x) && COLOURS[v]) { o.c = v; }
      else if (/^h:/.test(x) && HIGHLIGHTS[v]) { o.h = v; }
      else if (/^p:/.test(x) && readPic(v)) { o.pic = writePic(readPic(v)); }
      else if (/^ln:[\w.%~!-]+$/.test(x)) { o.ln = x.slice(3); }   // a link on a slide: PowerPoint for IGCSE ICT (js/powerpoint-igcse.js, part 6)
      else if (MORE) { MORE.readLook(o, x); }
    });
    return o;
  }
  function writeLook(o) {   // always in the same order, and without what the page has anyway
    var own = !o.base, out = [];
    if (o.base) { out.push(o.base); }
    ["b", "i", "u"].forEach(function (k) { if (o[k]) { out.push(k); } });
    if (o.f && !(own && o.f === "aptos")) { out.push("f:" + o.f); }
    if (o.s && !(own && o.s === 12)) { out.push("s:" + o.s); }
    if (o.c && !(own && o.c === "auto")) { out.push("c:" + o.c); }
    if (o.h && !(own && o.h === "none")) { out.push("h:" + o.h); }
    if (o.v) { out.push(o.v); }
    if (MORE) { MORE.writeLook(o, out); }
    if (o.ln) { out.push("ln:" + o.ln); }
    if (o.pic) { out.push("p:" + o.pic); }
    return out.join(" ");
  }
  var TIDY = {};
  function tidy(l) { if (!l) { return ""; } if (!(l in TIDY)) { TIDY[l] = writeLook(readLook(l)); } return TIDY[l]; }
  function lookClass(l) {   // the classes in css/styles.css that draw a look
    return l ? l.split(" ").filter(function (x) { return x.indexOf("p:"); }).map(function (x) { return LOOKS.indexOf(x) >= 0 ? "wd-look wd-look-" + x : x.indexOf("ln:") ? "wd-" + x.replace(":", "-") : "wd-ln"; }).join(" ") : "";
  }
  function formatOf(l) {   // what a look comes to: every format, with the page's own where the look says nothing
    var o = readLook(l), b = BASE[o.base] || {};
    return { bold: !!o.b, italic: !!o.i, underline: !!o.u, font: o.f ? FONTS[o.f] : b.fname || FONTS[b.f || "aptos"], size: o.s || b.s || 12,
      colour: o.c ? COLOURS[o.c][0] : b.hex ? "From the website" : "Automatic", highlight: o.h && o.h !== "none" ? HIGHLIGHTS[o.h][0] : "", script: o.v || "",
      hex: o.c ? COLOURS[o.c][1] : b.hex || COLOURS.auto[1], back: o.h ? HIGHLIGHTS[o.h][1] : b.back || "#ffffff" };
  }
  function changeLook(l, set) {   // set: {b: true, s: 16, v: ""...}. {clear: true} leaves only the highlight, as Word does
    var o = readLook(l);
    if (set.clear) { return writeLook({ h: o.h, pic: o.pic, lk: o.lk, bm: o.bm, ln: o.ln }); }
    Object.keys(set).forEach(function (k) { o[k] = set[k]; });
    return writeLook(o);
  }
  /* Changes the look of the characters from a to b: fn(look) gives the new one. Locked paragraphs stay as they are. */
  function reshape(paras, a, b, fn) {
    var base = 0;
    return paras.map(function (p) {
      var from = Math.max(0, a - base), to = Math.min(p.t.length, b - base), q = { t: p.t, k: p.k };
      base += p.t.length + 1;
      if (p.m) { q.m = p.m; }
      withPara(withCell(q, p), p.f);
      if (p.k || from >= to) { return q; }
      var m = pack(unpack(p).map(function (l, n) { return n >= from && n < to ? tidy(keepPic(p.t.charAt(n), l, fn(l))) : l; }));
      if (m) { q.m = m; } else { delete q.m; }
      return q;
    });
  }
  function luminance(hex) {
    var v = [1, 3, 5].map(function (k) { var c = parseInt(hex.substr(k, 2), 16) / 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); });
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
  }
  function contrast(a, b) { var x = luminance(a), y = luminance(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }

  /* Change Case. kind: sentence, lower, upper, each or toggle. Every letter stays one letter, so looks stay in place. */
  function caseOf(t, kind) {
    var start = true, out = "", one = function (c, d) { return d.length === c.length ? d : c; };
    for (var i = 0; i < t.length; i++) {
      var c = t.charAt(i), up = one(c, c.toUpperCase()), low = one(c, c.toLowerCase()), letter = isLetter(c);
      if (kind === "upper") { out += up; }
      else if (kind === "lower") { out += low; }
      else if (kind === "toggle") { out += c === low ? up : low; }
      else if (kind === "each") { out += letter && !isLetter(t.charAt(i - 1)) ? up : low; }
      else {
        out += start && letter ? up : low;
        if (letter) { start = false; } else if (c === "\n" || /\s/.test(c) && /[.!?]/.test(t.charAt(i - 1))) { start = true; }
      }
    }
    return out;
  }
  function nextCase(t) {   // Shift + F3 goes round: lowercase, Capitalize Each Word, UPPERCASE
    return t === t.toLowerCase() ? "each" : t === t.toUpperCase() ? "lower" : "upper";
  }
  function recase(paras, a, b, kind) {
    var base = 0, done = caseOf(textOf(paras).slice(a, b), kind);
    return paras.map(function (p) {
      var from = Math.max(0, a - base), to = Math.min(p.t.length, b - base), at = base + from - a, q = { t: p.t, k: p.k };
      base += p.t.length + 1;
      if (p.m) { q.m = p.m; }
      if (!p.k && from < to) { q.t = p.t.slice(0, from) + done.slice(at, at + to - from) + p.t.slice(to); }
      return withPara(withCell(q, p), p.f);
    });
  }

  /* ---------- 1c. Paragraph formats as data ---------- */

  var LINES = [1, 1.15, 1.5, 2, 2.5, 3], GAPS = [0, 6, 8, 12, 18, 24], STOPS = [4, 6, 8, 10, 12], LEVELS = 3;
  var ALIGN = { left: ["Align Left", "aligned left", "l", "M4 6h16M4 10h10M4 14h16M4 18h10"], center: ["Center", "centred", "e", "M4 6h16M7 10h10M4 14h16M7 18h10"],
    right: ["Align Right", "aligned right", "r", "M4 6h16M10 10h10M4 14h16M10 18h10"], justify: ["Justify", "justified", "j", "M4 6h16M4 10h16M4 14h16M4 18h16"] };

  function readPara(f) {   // "al:center sa:12" -> every paragraph format, with the page's own where f says nothing
    var o = { st: "", al: "left", ls: 1.15, sb: 0, sa: 8, in: 0, first: false, ts: 0, li: "", lv: 0 };
    if (MORE) { MORE.paraStart(o); }
    String(f || "").split(" ").forEach(function (x) {
      var k = x.slice(0, 2), v = x.slice(3);
      if (x === "first") { o.first = true; }
      else if (MORE && MORE.readPara(o, k, v, x)) { return; }
      else if (k === "st" && STYLES[v] && v !== "normal") { o.st = v; }
      else if (k === "al" && ALIGN[v] || k === "li" && (v === "bullet" || v === "number")) { o[k] = v; }
      else if (k === "ls" && LINES.indexOf(Number(v)) >= 0 || (k === "sb" || k === "sa") && (GAPS.indexOf(Number(v)) >= 0 || v === "4" || v === "10") || k === "ts" && STOPS.indexOf(Number(v)) >= 0 ||
        k === "in" && /^[1-8]$/.test(v) || k === "lv" && Number(v) > 0 && Number(v) < LEVELS) { o[k] = Number(v); }
    });
    return o;
  }
  function writePara(o) {   // always in the same order, and without what a paragraph has anyway
    var out = [];
    if (o.st) { out.push("st:" + o.st); }
    if (o.al !== "left") { out.push("al:" + o.al); }
    if (o.ls !== 1.15) { out.push("ls:" + o.ls); }
    if (o.sb) { out.push("sb:" + o.sb); }
    if (o.sa !== 8) { out.push("sa:" + o.sa); }
    if (o.in && !o.li) { out.push("in:" + o.in); }
    if (o.first && !o.li) { out.push("first"); }
    if (o.ts) { out.push("ts:" + o.ts); }
    if (o.li) { out.push("li:" + o.li); if (o.lv) { out.push("lv:" + o.lv); } }
    if (MORE) { MORE.writePara(o, out); }
    return out.join(" ");
  }
  function withPara(q, f) { f = f ? writePara(readPara(f)) : ""; if (f) { q.f = f; } return q; }   // gives paragraph q the format f
  function changePara(f, set) { var o = readPara(f); Object.keys(set).forEach(function (k) { o[k] = set[k]; }); return writePara(o); }
  /* Changes the format of every paragraph the characters from a to b are in: fn(f, paragraph, new format of the one above) gives the new one. Locked paragraphs stay */
  function reform(paras, a, b, fn) {
    var base = 0, out = [];
    paras.forEach(function (p, i) {
      var q = copy([p])[0], end = base + p.t.length;
      if (!p.k && end >= a && (base < b || base === b && a === b)) { delete q.f; withPara(q, fn(p.f || "", p, i ? out[i - 1].f || "" : "")); }
      base = end + 1;
      out.push(q);
    });
    return out;
  }
  function paraClass(f) { return f ? " " + f.split(" ").map(function (x) { return "wd-" + x.replace(/[:.]/g, "-"); }).join(" ") : ""; }   // the classes in css/styles.css
  function listMarks(paras) {   // the bullet or number in front of each paragraph, or "". A list ends at the first paragraph that is not in it
    if (MORE) { return MORE.listMarks(paras); }
    var n = [0, 0, 0];
    return paras.map(function (p) {
      var o = readPara(p.f), v = o.lv;
      if (!o.li) { n = [0, 0, 0]; return ""; }
      for (var k = v + 1; k < LEVELS; k++) { n[k] = 0; }
      if (o.li === "bullet") { return ["\u2022", "\u25e6", "\u25aa"][v]; }
      n[v]++;
      return (v === 0 ? n[v] : v === 1 ? String.fromCharCode(96 + Math.min(n[v], 26)) : ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"][Math.min(n[v], 10) - 1]) + ".";
    });
  }
  /* ---------- 1d. Styles as data ---------- */

  /* A style is a look (l) and a paragraph format (f) with a name. These are Word's own for a new document; the ones a learner has changed are kept in
     "styles" on the list of paragraphs. Giving a paragraph a style writes the style's formats into it, so drawing and checks need nothing new. */
  var STYLES = { normal: { name: "Normal", l: "", f: "" }, h1: { name: "Heading 1", l: "s:20 c:teal", f: "sb:18 sa:4" }, h2: { name: "Heading 2", l: "s:16 c:teal", f: "sb:8 sa:4" },
    title: { name: "Title", l: "s:28", f: "ls:1 sa:4" },
    toct: { name: "TOC Heading", l: "s:20 c:teal", f: "sb:12 sa:4" }, toc1: { name: "TOC 1", l: "", f: "sa:6" }, toc2: { name: "TOC 2", l: "", f: "sa:6 in:1" }, caption: { name: "Caption", l: "i s:9 c:darkblue", f: "ls:1 sa:10" } };
  var LOOK0 = { base: "", b: false, i: false, u: false, f: "aptos", s: 12, c: "auto", h: "none", v: "" };
  function withStyles(list, styles) {   // styles: {h1: {l, f}}, or nothing
    var keep = {};
    if (MORE) { MORE.ownStyles(styles); }
    Object.keys(STYLES).forEach(function (k) {
      var d = styles && styles[k];
      if (!d || typeof d !== "object") { return; }
      d = { l: tidy(String(d.l || "")), f: changePara(String(d.f || ""), { st: "" }), base: d.base };
      if (!d.base) { delete d.base; }
      if (MORE && MORE.keepStyle) { MORE.keepStyle(d, styles[k]); }   // js/word-expert.js: the style of the next paragraph
      if (d.l !== STYLES[k].l || d.f !== STYLES[k].f || STYLES[k].own || d.nx) { keep[k] = d; }
    });
    if (styles && styles.page) { var g = readSetup(styles.page); if (JSON.stringify(g) !== JSON.stringify(readSetup({}))) { keep.page = g; } }   // paper, margins, header and footer: part 1g
    if (Object.keys(keep).length) { list.styles = keep; } else { delete list.styles; }
    return list;
  }
  function styleOf(p) { return readPara(p.f).st || "normal"; }
  function styleDef(paras, k) { return (paras.styles && paras.styles[k]) || STYLES[k]; }
  function fullLook(l) { var o = readLook(l), q = {}; Object.keys(LOOK0).forEach(function (k) { q[k] = o[k] === undefined ? LOOK0[k] : o[k]; }); if (o.pic) { q.pic = o.pic; } return q; }
  /* Moves paragraph p from the style "from" to the style "to". What came from the old style follows. Other formats stay, but with "fresh" (a style button
     was clicked) one that covers more than half of the paragraph goes, and so do paragraph formats such as Center: Word does the same. */
  function restyle(p, from, to, key, fresh) {
    var all = unpack(p).map(fullLook), was = fullLook(from.l), now = fullLook(to.l), q = { t: p.t, k: p.k };
    Object.keys(LOOK0).forEach(function (k) {
      var most = fresh && all.filter(function (o) { return o[k] !== was[k]; }).length > all.length / 2;
      all.forEach(function (o) { if (most || o[k] === was[k]) { o[k] = now[k]; } });
    });
    var m = pack(all.map(writeLook)), f = readPara(p.f), a = readPara(from.f), b = readPara(to.f);
    if (m) { q.m = m; }
    Object.keys(b).forEach(function (k) { if (fresh || f[k] === a[k]) { f[k] = b[k]; } });
    f.st = key === "normal" ? "" : key;
    return withPara(withCell(q, p), writePara(f));
  }
  function giveStyle(paras, list, key) {   // the paragraphs in list get a style
    return withStyles(paras.map(function (p) { return list.indexOf(p) >= 0 ? restyle(p, styleDef(paras, styleOf(p)), styleDef(paras, key), key, true) : p; }), paras.styles);
  }
  function changeStyle(paras, key, def) {   // the style itself changes, and every paragraph that has it (locked ones too: their words stay the same)
    var styles = {}, old = styleDef(paras, key);
    Object.keys(paras.styles || {}).forEach(function (k) { styles[k] = paras.styles[k]; });
    styles[key] = def;
    var out = withStyles([], styles), next = styleDef(out, key);
    paras.forEach(function (p) { out.push(styleOf(p) === key ? restyle(p, old, next, key, false) : p); });
    return out;
  }
  function headings(paras) {   // what the Navigation pane lists: [{i: paragraph, level, t}]
    var out = [];
    paras.forEach(function (p, i) { var s = styleOf(p); if (/^h[1-3]$/.test(s) && words(p.t)) { out.push({ i: i, level: Number(s.charAt(1)), t: (MORE && MORE.headNo ? MORE.headNo(paras, i) : "") + p.t.replace(/\ufffc/g, "").replace(/[\t\u000b]+/g, " ").trim() }); } });
    return out;
  }
  /* ---------- 1e. Pictures as data ---------- */

  /* A picture is one character, PIC, in the text of its paragraph, and its look says all about it: "p:frog;8;6;line;0,0,0,0;alt%20text". So copying, Undo and
     saved work need nothing new. The parts: name; width; height (cm, as shown); wrap (WRAPS); percent cropped at the left, top, right and bottom; alt text,
     or "%" alone for a decorative picture. PICS: the name on the button, and the size a new one has (scripts/make_word_pics.py draws them). */
  var PIC = "\ufffc", PAGE_CM = 16, TALL_CM = 22;
  var PICS = { cat: ["Cat", 6, 6], frog: ["Frog", 8, 6], lighthouse: ["Lighthouse", 6, 8], boat: ["Sailing boat", 12, 8], tree: ["Tree", 6, 7], flower: ["Flower", 5, 6],
    kite: ["Kite", 6, 8], bicycle: ["Bicycle", 9, 6], apple: ["Apple", 5, 5], sun: ["Sun", 5, 5] };
  var WRAPS = { line: "In Line with Text", left: "Square, picture on the left", right: "Square, picture on the right", top: "Top and Bottom" };
  function words(t) { return t.replace(/\ufffc/g, "").trim(); }   // the text of a paragraph without its pictures
  function worded(paras) { return paras.filter(function (p) { return !p.c && !isToc(p) && words(p.t) !== ""; }); }   // table cells and the contents list are not lines
  function cm1(n) { return Math.round(n * 10) / 10; }
  function readPic(s) {   // -> {name, w, h, wrap, crop: [left, top, right, bottom], alt, deco} or null
    var x = String(s).split(";"), d = PICS[x[0]], c = (x[4] || "").split(",").map(Number), alt = "";
    if (!d) { return null; }
    if (c.length !== 4 || c.some(function (n) { return !(n >= 0 && n < 95); }) || c[0] + c[2] > 95 || c[1] + c[3] > 95) { c = [0, 0, 0, 0]; }
    if (x[5] && x[5] !== "%") { try { alt = decodeURIComponent(x[5]); } catch (e) { alt = ""; } }
    return { name: x[0], w: cm1(Number(x[1]) > 0 ? Math.min(PAGE_CM, Number(x[1])) : d[1]), h: cm1(Number(x[2]) > 0 ? Math.min(TALL_CM, Number(x[2])) : d[2]), wrap: WRAPS[x[3]] ? x[3] : "line", crop: c, alt: alt, deco: x[5] === "%", x: x[6] || "" };
  }
  function writePic(o) { return [o.name, cm1(o.w), cm1(o.h), o.wrap, o.crop.map(cm1).join(","), o.deco ? "%" : encodeURIComponent(o.alt)].join(";") + (o.x ? ";" + o.x : ""); }   // x: more settings, for js/word-igcse.js
  function newPic(name) { return { name: name, w: PICS[name][1], h: PICS[name][2], wrap: "line", crop: [0, 0, 0, 0], alt: "", deco: false }; }
  function picIn(l) { var p = readLook(l).pic; return p ? readPic(p) : null; }   // a look -> its picture
  function withPic(l, o) { return changeLook(l, { pic: o ? writePic(o) : "" }); }
  function keepPic(c, was, now) {   // new looks never take a picture away, and text never gets one
    var a = picIn(was), b = picIn(now);
    return c === PIC ? (b && a && b.name === a.name || !a ? now : withPic(now, a)) : b ? withPic(now, null) : now;
  }
  function wholePic(o) { return { w: o.w / (1 - (o.crop[0] + o.crop[2]) / 100), h: o.h / (1 - (o.crop[1] + o.crop[3]) / 100) }; }   // its size with nothing cropped
  function isStretched(o) { var f = wholePic(o), r = f.w / f.h / (PICS[o.name][1] / PICS[o.name][2]); return r > 1.05 || r < 0.95; }
  function pictures(paras) {   // every picture, in order: {i: paragraph, o: place in it, pos, pic}
    var out = [], base = 0;
    paras.forEach(function (p, i) {
      if (p.t.indexOf(PIC) >= 0) { unpack(p).forEach(function (l, n) { var x = p.t.charAt(n) === PIC && picIn(l); if (x) { out.push({ i: i, o: n, pos: base + n, pic: x }); } }); }
      base += p.t.length + 1;
    });
    return out;
  }
  function picturePlace(paras, x) {   // how many paragraphs with words are above the picture, or -1 if it is in the middle of one
    var t = paras[x.i].t, n = worded(paras.slice(0, x.i)).length, before = words(t.slice(0, x.o)), after = words(t.slice(x.o));
    return before && after ? -1 : before ? n + 1 : n;
  }
  function addPicture(paras, name, line, start) {   // a new picture in its own paragraph under a line, or at the start of the line (for solutions)
    var full = worded(paras), p = full[line - 1], look = withPic("", newPic(name));
    if (start) { p.m = pack([look].concat(unpack(p))); p.t = PIC + p.t; } else { paras.splice(p ? paras.indexOf(p) + 1 : 0, 0, para({ t: PIC, look: look })); }
    return paras;
  }
  function captionText(n, t) { t = t.trim(); return "Figure " + n + (t && !/^[.:,)]/.test(t) ? " " : "") + t; }
  function isCaption(p) { return !!p && styleOf(p) === "caption"; }
  function captionNumber(paras, i) { return paras.slice(0, i + 1).filter(isCaption).length + 1; }   // the number for a caption under paragraph i
  function addCaption(paras, i, t) {   // a caption under paragraph i. As in Word, the numbers of the captions below it go up
    var d = styleDef(paras, "caption"), out = copy(paras), n = 0;
    out.splice(i + 1, 0, para({ t: captionText(captionNumber(paras, i), t), look: d.l, f: "st:caption " + d.f + (readPara(paras[i].f).al === "center" ? " al:center" : "") }));
    for (var k = 0, base = 0; k < out.length; k++) {
      var m = isCaption(out[k]) && /^Figure (\d+)/.exec(out[k].t);
      if (isCaption(out[k])) { n++; }
      if (m && Number(m[1]) !== n) { out = withStyles(replace(out, base + 7, base + 7 + m[1].length, String(n)) || out, paras.styles); }
      base += out[k].t.length + 1;
    }
    return out;
  }
  /* What is wrong with a picture, in words that follow its name ("The frog is stretched"), or "". Crop: "crop_left": [30, 60] is the least and the most, in percent */
  function badPicture(paras, x, is) {
    var o = x.pic, bad = "", sides = ["left", "top", "right", "bottom"], f = readPara(paras[x.i].f);
    Object.keys(is).some(function (k) {
      var v = is[k], c = o.crop[sides.indexOf(k.slice(5))];
      if (k === "wrap" && (o.wrap === "left" || o.wrap === "right" ? "square" : o.wrap) !== v) { bad = "is " + (o.wrap === "left" || o.wrap === "right" ? "Square" : WRAPS[o.wrap]); }
      else if (k === "side" && o.wrap !== v) { bad = o.wrap === "left" || o.wrap === "right" ? "is on the " + o.wrap : "is " + WRAPS[o.wrap]; }
      else if (k === "stretched" && isStretched(o) !== v) { bad = v ? "is not stretched" : "is stretched"; }
      else if (k === "width_min" && o.w < v || k === "width_max" && o.w > v) { bad = "is " + o.w + " cm wide"; }
      else if (/^crop_/.test(k) && c < v[0]) { bad = c < 1 ? "is not cropped at the " + k.slice(5) : "needs to lose more at the " + k.slice(5); }
      else if (/^crop_/.test(k) && c > v[1]) { bad = "has lost too much at the " + k.slice(5); }
      else if (k === "cropped" && o.crop.some(function (n) { return n >= 1; }) !== v) { bad = v ? "is not cropped" : "is cropped"; }
      else if (k === "decorative" && o.deco !== v) { bad = v ? "is not marked as decorative" : "is marked as decorative"; }
      else if (k === "alt") {   // true, or a list: the alt text needs one of these words
        var t = loose(o.alt);
        if (o.deco) { bad = "is marked as decorative"; } else if (!t) { bad = "has no alt text"; }
        else if (/^(a |an |the )?(picture|image|photo|drawing) of\b/.test(t)) { bad = "has alt text that starts with \u201c" + o.alt.split(" ").slice(0, 3).join(" ") + "\u201d"; }
        else if (t.length < 8 || Array.isArray(v) && !v.some(function (w) { return t.indexOf(loose(w)) >= 0; })) { bad = "has the alt text \u201c" + short(o.alt) + "\u201d"; }
      }
      else if (k === "after" && picturePlace(paras, x) !== v) { bad = "is in another place"; }
      else if (k === "align" && f.al !== v) { bad = "is " + ALIGN[f.al][1]; }
      return !!bad;
    });
    return bad;
  }
  function readPicWords(t, o) {   // "Not stretched, 6 cm wide, Crop left 30%, Square right, Top and Bottom, Decorative" -> changes picture o. Other words come back
    var rest = [];
    t.split(/, */).forEach(function (w) {
      var x = w.toLowerCase(), m = /^([\d.]+) cm wide$/.exec(x), c = /^crop (left|top|right|bottom) (\d+)%$/.exec(x), k;
      if (x === "not stretched" || x === "reset") { m = newPic(o.name); o.w = m.w; o.h = m.h; o.crop = m.crop; }
      else if (m) { o.h = o.h * Number(m[1]) / o.w; o.w = Number(m[1]); }
      else if (c) { k = ["left", "top", "right", "bottom"].indexOf(c[1]); var f = wholePic(o); o.crop[k] = Number(c[2]); o.w = f.w * (1 - (o.crop[0] + o.crop[2]) / 100); o.h = f.h * (1 - (o.crop[1] + o.crop[3]) / 100); }
      else if (x === "square left" || x === "square right") { o.wrap = x.slice(7); } else if (x === "in line with text") { o.wrap = "line"; } else if (x === "top and bottom") { o.wrap = "top"; }
      else if (x === "decorative") { o.deco = true; o.alt = ""; } else { rest.push(w); }
    });
    return rest;
  }
  function picStyle(o) {   // [size of the box, place of the whole picture in it]: cropping hides what is outside the box. generate.py writes the same
    var a = 1 - (o.crop[0] + o.crop[2]) / 100, b = 1 - (o.crop[1] + o.crop[3]) / 100, n = function (x) { return String(Math.round(x * 100) / 100); };
    return ["--w:" + o.w + ";--h:" + o.h, "width:" + n(100 / a) + "%;height:" + n(100 / b) + "%;left:" + n(-o.crop[0] / a) + "%;top:" + n(-o.crop[1] / b) + "%"];
  }

  /* ---------- 1f. Tables as data ---------- */

  /* Every cell of a table is one paragraph, with its place in "c": "row,column,rows it covers,columns it covers;shading;sides with a border". The first cell of a
     table has two more parts: ";1 if Header Row is on;the width of each column in cm". Rows and columns count from 0. So positions, typing and Undo work as in
     other text. A new line in a cell is a line break. The page draws the cells on a grid (drawPage). */
  var SHADES = { none: ["No Color", ""], lightgrey: ["Light Grey", "#d9d9d9"], lightblue: ["Light Blue", "#d6e6f5"], lightgreen: ["Light Green", "#e2f0d9"], lightyellow: ["Light Yellow", "#fff2cc"],
    lightorange: ["Light Orange", "#fbe4d5"], green: ["Green", "#00b050"], blue: ["Blue", "#0070c0"], darkblue: ["Dark Blue", "#002060"], black: ["Black", "#000000"] };
  var CELL_F = "ls:1 sa:0", MAX_COLS = 6, MAX_ROWS = 8, MIN_COL = 1;
  function readCell(c) {   // -> {r, c, rs, cs, sh, bd, first, head, w} or null
    var x = String(c).split(";"), n = x[0].split(",").map(Number);
    if (n.length !== 4 || n.some(function (v, k) { return !(v >= (k > 1 ? 1 : 0) && v < 60 && v % 1 === 0); })) { return null; }
    return { r: n[0], c: n[1], rs: n[2], cs: n[3], sh: SHADES[x[1]] ? x[1] : "none", bd: (x[2] || "").replace(/[^tlbr]/g, ""), first: x.length > 3, head: x[3] === "1", w: (x[4] || "").split(",").map(Number) };
  }
  function tables(paras) {   // every table: {at: its first paragraph, n: how many cells, rows, head, w: column widths, cells: [{r, c, rs, cs, sh, bd, p}]}
    var out = [], now = null;
    paras.forEach(function (p, i) {
      var o = p.c ? readCell(p.c) : null;
      if (!o) { now = null; return; }
      if (o.first || !now) { now = { at: i, n: 0, rows: 0, head: o.head, w: o.w, cells: [] }; out.push(now); }
      now.n++;
      now.rows = Math.max(now.rows, o.r + o.rs);
      now.cells.push({ r: o.r, c: o.c, rs: o.rs, cs: o.cs, sh: o.sh, bd: o.bd, p: p });
    });
    return out;
  }
  function tableAt(paras, i) { return tables(paras).filter(function (t) { return i >= t.at && i < t.at + t.n; })[0] || null; }
  function cellAt(t, r, c) { return t.cells.filter(function (x) { return r >= x.r && r < x.r + x.rs && c >= x.c && c < x.c + x.cs; })[0]; }
  function checkTables(list) {   // saved work with a broken table: its cells become plain paragraphs. A table always has a paragraph after it
    tables(list).forEach(function (t) {
      var seen = {}, area = 0;
      var ok = t.w.length && t.w.every(function (w) { return w > 0; }) && readCell(t.cells[0].p.c).first && t.cells.every(function (x) {
        for (var r = x.r; r < x.r + x.rs; r++) { for (var c = x.c; c < x.c + x.cs; c++) { if (seen[r + "," + c] || c >= t.w.length) { return false; } seen[r + "," + c] = true; area++; } }
        return true;
      }) && area === t.rows * t.w.length;
      if (!ok) { t.cells.forEach(function (x) { delete x.p.c; }); }
    });
    if (list.length && list[list.length - 1].c) { list.push(para("")); }
    return list;
  }
  function sortCells(t) { t.cells.sort(function (a, b) { return a.r - b.r || a.c - b.c; }); return t; }
  function tableParas(t) {   // the paragraphs of a table, with their places written in
    return sortCells(t).cells.map(function (x, n) {
      x.p.c = [x.r, x.c, x.rs, x.cs].join(",") + ";" + x.sh + ";" + x.bd + (n ? "" : ";" + (t.head ? 1 : 0) + ";" + t.w.map(function (w) { return Math.round(w * 10) / 10; }).join(","));
      return x.p;
    });
  }
  function newCell(like, r, c) { return { r: r, c: c, rs: 1, cs: 1, sh: like ? like.sh : "none", bd: like ? like.bd : "tlbr", p: withPara({ t: "", k: false }, like ? changePara(like.p.f || "", { st: "" }) : CELL_F) }; }
  function newTable(cols, rows) {   // a new table has all its borders, and Header Row is on: the same as in Word
    var t = { rows: rows, head: true, w: [], cells: [] };
    for (var c = 0; c < cols; c++) { t.w.push(PAGE_CM / cols); for (var r = 0; r < rows; r++) { t.cells.push(newCell(null, r, c)); } }
    return sortCells(t);
  }
  function insertRow(t, at, like) {   // a new row at place "at". It looks like row "like"
    var add = [], c, x;
    for (c = 0; c < t.w.length; c++) { x = cellAt(t, at, c); if (!x || x.r === at) { add.push(newCell(cellAt(t, like, c), at, c)); } }
    t.cells.forEach(function (y) { if (y.r >= at) { y.r++; } else if (y.r + y.rs > at) { y.rs++; } });
    t.cells = t.cells.concat(add);
    t.rows++;
  }
  function insertCol(t, at, like) {   // the other columns get narrower if the table would be wider than the page
    var add = [], r, x, sum;
    for (r = 0; r < t.rows; r++) { x = cellAt(t, r, at); if (!x || x.c === at) { add.push(newCell(cellAt(t, r, like), r, at)); } }
    t.cells.forEach(function (y) { if (y.c >= at) { y.c++; } else if (y.c + y.cs > at) { y.cs++; } });
    t.cells = t.cells.concat(add);
    t.w.splice(at, 0, t.w[like]);
    sum = t.w.reduce(function (a, b) { return a + b; }, 0);
    if (sum > PAGE_CM) { t.w = t.w.map(function (w) { return w * PAGE_CM / sum; }); }
  }
  function deleteLines(t, key, a, b) {   // key: "r" for rows or "c" for columns, from a to b
    var span = key + "s", n = b - a + 1;
    t.cells = t.cells.filter(function (x) {
      var end = x[key] + x[span] - 1, gone = Math.max(0, Math.min(end, b) - Math.max(x[key], a) + 1);
      if (gone === x[span]) { return false; }
      x[span] -= gone;
      if (x[key] > b) { x[key] -= n; } else if (x[key] >= a) { x[key] = a; }
      return true;
    });
    if (key === "r") { t.rows -= n; } else { t.w.splice(a, n); }
  }
  function blockIn(t, a, b) {   // the block of cells from cell a to cell b. A merged cell on its edge makes it bigger
    var z = { r1: Math.min(a.r, b.r), c1: Math.min(a.c, b.c), r2: Math.max(a.r + a.rs, b.r + b.rs) - 1, c2: Math.max(a.c + a.cs, b.c + b.cs) - 1 }, was;
    var hits = function () { return t.cells.filter(function (x) { return x.r <= z.r2 && x.r + x.rs > z.r1 && x.c <= z.c2 && x.c + x.cs > z.c1; }); };
    do {
      was = JSON.stringify([z.r1, z.r2, z.c1, z.c2]);
      hits().forEach(function (x) { z.r1 = Math.min(z.r1, x.r); z.c1 = Math.min(z.c1, x.c); z.r2 = Math.max(z.r2, x.r + x.rs - 1); z.c2 = Math.max(z.c2, x.c + x.cs - 1); });
    } while (was !== JSON.stringify([z.r1, z.r2, z.c1, z.c2]));
    z.t = t;
    z.list = hits();
    return z;
  }
  function mergeCells(t, z) {   // the words of all the cells stay, on lines of their own
    var full = z.list.filter(function (x) { return x.p.t; }), one = z.list[0], looks = [];
    full.forEach(function (x, n) { looks = looks.concat(n ? [""] : [], unpack(x.p)); });
    one.p.t = full.map(function (x) { return x.p.t; }).join("\u000b");
    one.p.m = pack(looks);
    if (!one.p.m) { delete one.p.m; }
    var bd = one.bd;
    z.list.forEach(function (x) { if (x.r + x.rs - 1 === z.r2 && x.c + x.cs - 1 === z.c2) { bd = bd.replace(/[br]/g, "") + x.bd.replace(/[tl]/g, ""); } });
    one.r = z.r1; one.c = z.c1; one.rs = z.r2 - z.r1 + 1; one.cs = z.c2 - z.c1 + 1; one.bd = bd;
    t.cells = t.cells.filter(function (x) { return x === one || z.list.indexOf(x) < 0; });
  }
  function splitCell(t, x) {   // a merged cell becomes the cells it was made from. The words stay in the first one
    for (var r = x.r; r < x.r + x.rs; r++) { for (var c = x.c; c < x.c + x.cs; c++) { if (r !== x.r || c !== x.c) { t.cells.push(newCell(x, r, c)); } } }
    x.rs = x.cs = 1;
  }
  function setBorders(t, z, kind) {   // kind: all, outside or none, for a block of cells. Cells beside the block share its lines
    var side = function (x, s, on) { x.bd = x.bd.replace(s, "") + (on ? s : ""); }, edge = kind !== "none", inner = kind === "all";
    z.list.forEach(function (x) {
      side(x, "t", x.r === z.r1 ? edge : inner); side(x, "l", x.c === z.c1 ? edge : inner);
      side(x, "b", x.r + x.rs - 1 === z.r2 ? edge : inner); side(x, "r", x.c + x.cs - 1 === z.c2 ? edge : inner);
    });
    t.cells.forEach(function (x) {
      if (z.list.indexOf(x) >= 0) { return; }
      var across = x.c <= z.c2 && x.c + x.cs > z.c1, down = x.r <= z.r2 && x.r + x.rs > z.r1;
      if (across && x.r + x.rs === z.r1) { side(x, "b", edge); } if (across && x.r === z.r2 + 1) { side(x, "t", edge); }
      if (down && x.c + x.cs === z.c1) { side(x, "r", edge); } if (down && x.c === z.c2 + 1) { side(x, "l", edge); }
    });
  }
  function textCm(t, looks) {   // about how wide a line of text is, in cm. Worked out from the letters, so that every browser gives the same answer
    var sum = 0;
    for (var i = 0; i < t.length; i++) {
      var c = t.charAt(i), o = readLook(looks[i]), w = /[iljI.,:;'|!]/.test(c) ? 0.27 : /[ftr ()\-]/.test(c) ? 0.34 : /[mwMW]/.test(c) ? 0.87 : /[A-Z]/.test(c) ? 0.7 : 0.56;
      sum += w * (o.b ? 1.07 : 1) * (o.s || 12) / 12;
    }
    return sum * 0.445;
  }
  function needCm(p, whole) {   // the width a cell needs for its longest word, or for its longest line (whole)
    var looks = unpack(p), most = 0, at = 0;
    p.t.split(whole ? "\u000b" : /[ \u000b]/).forEach(function (w) { most = Math.max(most, textCm(w, looks.slice(at, at + w.length))); at += w.length + 1; });
    return most + 0.42;
  }
  function colNeeds(t, whole) { return t.w.map(function (w, c) { return Math.max.apply(null, [MIN_COL].concat(t.cells.filter(function (x) { return x.c === c && x.cs === 1; }).map(function (x) { return needCm(x.p, whole); }))); }); }
  function autoFit(t) {   // AutoFit Contents: as wide as the longest line. If that is wider than the page, some lines go on to a second line
    var low = colNeeds(t, false), high = colNeeds(t, true), sum = function (l) { return l.reduce(function (a, b) { return a + b; }, 0); }, spare = PAGE_CM - sum(low), want = sum(high) - sum(low);
    t.w = high;
    if (sum(high) > PAGE_CM) { t.w = low.map(function (w, c) { return spare > 0 ? w + spare * (high[c] - w) / want : w * PAGE_CM / sum(low); }); }
    t.w = t.w.map(function (w) { return Math.ceil(w * 10 - 0.001) / 10; });
    while (sum(t.w) > PAGE_CM + 0.01) { t.w[t.w.indexOf(Math.max.apply(null, t.w))] -= 0.1; }
  }
  function setWidth(t, cols, v) {   // columns get a width of v cm, but the table is never wider than the page. Returns the width they got
    var rest = t.w.reduce(function (a, w, c) { return cols.indexOf(c) >= 0 ? a : a + w; }, 0);
    v = Math.max(MIN_COL, Math.min(v, Math.floor((PAGE_CM - rest) / cols.length * 10 + 0.01) / 10));
    cols.forEach(function (c) { t.w[c] = v; });
    return v;
  }
  function darkShade(k) { return k === "darkblue" || k === "black"; }   // Word shows Automatic text in white on these
  function inCell(f, look, p) {   // a format on the shading of its cell
    var o = p.c && readCell(p.c), l = readLook(look);
    if (!o || o.sh === "none") { return f; }
    if (!f.highlight) { f.back = SHADES[o.sh][1]; }
    if ((!l.c || l.c === "auto") && !l.base && !f.highlight && darkShade(o.sh)) { f.hex = "#ffffff"; }
    return f;
  }
  /* replace() when a cell is touched. In one cell, a new paragraph is a line break. Across cells, only the words go: the cells stay. A table goes only when all
     of it and some text after it are selected */
  function replaceCells(paras, a, b, text, looks, fs) {
    var s = find(paras, a), e = find(paras, b), out, k, base, place, cut = 0;
    if (s.i === e.i) {
      place = paras[s.i].c;
      out = copy(paras);
      delete out[s.i].c;
      out = replace(out, a, b, clean(text).replace(/\n/g, "\u000b"), looks);
      if (out) { out[s.i].c = place; }
      return out;
    }
    var gone = tables(paras).filter(function (t) { return (t.at > s.i || t.at === s.i && s.o === 0) && t.at + t.n - 1 < e.i; });
    if (gone.length) {
      out = copy(paras).filter(function (p, i) { var x = gone.some(function (t) { return i >= t.at && i < t.at + t.n; }); if (x) { cut += p.t.length + 1; } return !x; });
      return replace(out, a, b - cut, text, looks, fs);
    }
    out = copy(paras);
    for (k = e.i, base = b - e.o; k >= s.i; k--) {
      var from = k === s.i ? s.o : 0, to = k === e.i ? e.o : paras[k].t.length;
      if (from < to || k === s.i && text) { out = replace(out, base + from, base + to, k === s.i ? text : "", k === s.i ? looks : undefined); if (!out) { return null; } }
      if (k) { base -= paras[k - 1].t.length + 1; }
    }
    return out;
  }
  function putTable(paras, pos, t) {   // a new table at the cursor: {paras, at} or null in a locked paragraph. An empty line makes room for it
    var f = find(paras, pos), p = paras[f.i], out = copy(paras), cells = tableParas(t), i = f.i + 1;
    if (p.k && f.o > 0 && f.o < p.t.length || p.c) { return null; }
    if (f.o === 0 && p.t !== "" || p.t === "" && (!paras[i] || paras[i].c || p.k)) { i = f.i; }
    else if (p.t === "") { out.splice(f.i, 1); i = f.i; }
    else if (f.o < p.t.length || !paras[i] || paras[i].c) { out = replace(paras, pos, pos, "\n"); }
    out.splice.apply(out, [i, 0].concat(cells));
    return { paras: withStyles(out, paras.styles), at: i };
  }
  function placeOfPara(paras, i) { return paras.slice(0, i).reduce(function (n, p) { return n + p.t.length + 1; }, 0); }
  function placeOfCell(paras, x) {   // the position where a cell starts. x: a cell of a table read from paras, or a copy with the same paragraphs
    var i = paras.indexOf(x.p);
    return placeOfPara(paras, i);
  }
  function blockOf(paras, sel) {   // the selected cells, when the selection goes from one cell to another. null for text
    if (sel.a === sel.b) { return null; }
    var i = find(paras, sel.a).i, j = find(paras, sel.b).i, t = paras[i].c && i !== j ? tableAt(paras, i) : null;
    return t && j < t.at + t.n ? blockIn(t, t.cells[i - t.at], t.cells[j - t.at]) : null;
  }
  function cellClass(p) { var o = readCell(p.c); return " wd-cell" + (darkShade(o.sh) ? " is-dark" : ""); }
  /* How the page draws its tables: {any, css: the style of each paragraph, min: the least width of the page, in em, so that whole words fit on a phone}. The page is a
     grid of 160 columns, 1 mm each. generate.py writes the same (word_table_css) */
  function tableStyles(paras) {
    var list = tables(paras), css = paras.map(function () { return ""; }), row = 1, need = 0;
    if (!list.length) { return { any: false, css: css, min: "" }; }
    paras.forEach(function (p, i) {
      if (!p.c) { css[i] = "grid-row:" + row; row++; return; }
      var t = list.filter(function (x) { return x.at === i; })[0], x0 = [0];
      if (!t) { return; }
      t.w.forEach(function (w) { x0.push(x0[x0.length - 1] + w); });
      t.cells.forEach(function (x, n) {
        var a = Math.round(x0[x.c] * 10), b = Math.min(160, Math.round(x0[x.c + x.cs] * 10)), side = function (s) { return x.bd.indexOf(s) >= 0 ? "solid" : "dotted"; };
        css[i + n] = "grid-area:" + (row + x.r) + "/" + (a + 1) + "/" + (row + x.r + x.rs) + "/" + (b + 1) + ";border-style:" + [side("t"), side("r"), side("b"), side("l")].join(" ") +
          ";border-color:" + ["t", "r", "b", "l"].map(function (s) { return x.bd.indexOf(s) >= 0 ? "#1f1f1f" : "var(--wd-gridline)"; }).join(" ") + (x.sh === "none" ? "" : ";background-color:" + SHADES[x.sh][1]);
        if (x.cs === 1) { need = Math.max(need, Math.min(1, needCm(x.p, false) / t.w[x.c])); }
      });
      row += t.rows;
    });
    return { any: true, css: css, min: Math.round((36 * need + 2.3) * 10) / 10 + "em" };
  }
  /* What is wrong with a table, in words that follow "Your table", or "" */
  function badTable(paras, t, is) {
    if (!t) { return "is not on your page yet"; }
    var bad = "", grid = function (r, c) { var x = cellAt(t, r, c); return x ? x.p : { t: "" }; }, name = function (r, c) { return "row " + (r + 1) + ", column " + (c + 1); };
    var row1 = t.cells.filter(function (x) { return x.r === 0; });
    var each = function (list, fn) { list.some(function (x) { bad = fn(x) || ""; return !!bad; }); };
    Object.keys(is).some(function (k) {
      var v = is[k];
      if (k === "rows" && t.rows !== v) { bad = "has " + t.rows + (t.rows === 1 ? " row" : " rows"); }
      else if (k === "cols" && t.w.length !== v) { bad = "has " + t.w.length + (t.w.length === 1 ? " column" : " columns"); }
      else if (k === "head" && t.head !== v) { bad = v ? "does not have Header Row switched on" : "has Header Row switched on"; }
      else if (k === "cells") {   // the words in each cell, row by row. null: any words, but not empty. true: anything
        v.some(function (row, r) {
          return row.some(function (w, c) {
            var got = grid(r, c).t;
            if (w === true || w === null && got.trim() || typeof w === "string" && loose(got) === loose(w)) { return false; }
            bad = got.trim() ? "says \u201c" + short(got.trim()) + "\u201d in " + name(r, c) : "has an empty cell in " + name(r, c);
            return true;
          });
        });
      }
      else if (k === "has") { v.some(function (w) { if (!t.cells.some(function (x) { return loose(x.p.t) === loose(w); })) { bad = "has no cell that says \u201c" + w + "\u201d"; } return !!bad; }); }
      else if (k === "lacks") { v.some(function (w) { if (t.cells.some(function (x) { return loose(x.p.t) === loose(w); })) { bad = "still has a cell that says \u201c" + w + "\u201d"; } return !!bad; }); }
      else if (k === "full") { each(t.cells, function (x) { return x.p.t.trim() ? "" : "has an empty cell in " + name(x.r, x.c); }); }
      else if (k === "head_look") { each(row1, function (x) { return lettersIn({ p: x.p, a: 0, b: x.p.t.length }).map(function (y) { return badFormat(formatOf(y.look), v); }).filter(Boolean).map(function (w) { return "has \u201c" + short(x.p.t) + "\u201d in the top row, which is " + w; })[0]; }); }
      else if (k === "head_shaded") { each(row1, function (x) { return x.sh === "none" ? "has no shading behind \u201c" + short(x.p.t) + "\u201d" : ""; }); }
      else if (k === "body_shaded") { each(t.cells, function (x) { return x.r && (x.sh !== "none") !== v ? (v ? "has no shading" : "has shading") + " behind \u201c" + short(x.p.t) + "\u201d" : ""; }); }
      else if (k === "borders") {   // all or none
        each(t.cells, function (x) { return v === "all" && x.bd.length < 4 ? "has a line missing at \u201c" + short(x.p.t || "an empty cell") + "\u201d" : v === "none" && x.bd.length ? "still has a line at \u201c" + short(x.p.t || "an empty cell") + "\u201d" : ""; });
      }
      else if (k === "fits") { colNeeds(t, false).some(function (n, c) { if (n > t.w[c] * textWidth(setupOf(paras)) / PAGE_CM + 0.06) { bad = "has a word that does not fit in column " + (c + 1); } return !!bad; }); }
      else if (k === "width") { Object.keys(v).some(function (c) { var w = Math.round(t.w[c - 1] * 10) / 10; if (!(w >= v[c][0] && w <= v[c][1])) { bad = t.w[c - 1] ? "has a column " + c + " that is " + w + " cm wide" : "has no column " + c; } return !!bad; }); }
      else if (k === "align") { Object.keys(v).some(function (c) { each(t.cells, function (x) { var al = readPara(x.p.f).al; return x.r && x.c === c - 1 && al !== v[c] ? "has \u201c" + short(x.p.t) + "\u201d " + ALIGN[al][1] : ""; }); return !!bad; }); }
      else if (k === "cell_align") { var one = readPara(grid(v[0] - 1, v[1] - 1).f).al; if (one !== v[2]) { bad = "has \u201c" + short(grid(v[0] - 1, v[1] - 1).t || "an empty cell") + "\u201d " + ALIGN[one][1]; } }
      else if (k === "merged") {   // [[row, column, rows, columns], ...]: these cells are merged, and no others
        var on = t.cells.filter(function (x) { return x.rs > 1 || x.cs > 1; });
        v.some(function (m) { if (!on.some(function (x) { return x.r === m[0] - 1 && x.c === m[1] - 1 && x.rs === m[2] && x.cs === m[3]; })) { bad = "does not have the right cells merged in row " + m[0]; } return !!bad; });
        if (!bad && on.length > v.length) { each(on, function (x) { return v.some(function (m) { return x.r === m[0] - 1 && x.c === m[1] - 1; }) ? "" : "has a merged cell in " + name(x.r, x.c); }); }
      }
      else if (k === "after") { var above = worded(paras.slice(0, t.at)).length; if (above !== v) { bad = "is in another place"; } }
      return !!bad;
    });
    return bad;
  }
  function tableJob(t, line) {   // one line of a solution, without its brackets, done to table t
    var m = /^Insert (row|column) (below|above|right of|left of) (?:row|column) (\d+)$/.exec(line), n = function (k) { return Number(m[k]) - 1; }, z, after;
    if (m) { after = m[2] === "below" || m[2] === "right of" ? 1 : 0; (m[1] === "row" ? insertRow : insertCol)(t, n(3) + after, n(3)); return; }
    m = /^Delete (row|column) (\d+)$/.exec(line);
    if (m) { deleteLines(t, m[1].charAt(0), n(2), n(2)); return; }
    m = /^Merge (row|column) (\d+), (?:rows|columns) (\d+)-(\d+)$/.exec(line);
    if (m) { mergeCells(sortCells(t), m[1] === "row" ? blockIn(t, cellAt(t, n(2), n(3)), cellAt(t, n(2), n(4))) : blockIn(t, cellAt(t, n(3), n(2)), cellAt(t, n(4), n(2)))); return; }
    m = /^Split row (\d+), column (\d+)$/.exec(line);
    if (m) { splitCell(t, cellAt(t, n(1), n(2))); return; }
    m = /^Header Row (on|off)$/.exec(line);
    if (m) { t.head = m[1] === "on"; return; }
    m = /^(?:Row (\d+)|Column (\d+)|Cell row (\d+), column (\d+)|Table): (.+)$/.exec(line);
    if (!m) { return; }
    z = m[1] ? blockIn(t, cellAt(t, n(1), 0), cellAt(t, n(1), t.w.length - 1)) : m[2] ? blockIn(t, cellAt(t, 0, n(2)), cellAt(t, t.rows - 1, n(2))) : m[3] ? blockIn(t, cellAt(t, n(3), n(4)), cellAt(t, n(3), n(4))) : blockIn(t, cellAt(t, 0, 0), cellAt(t, t.rows - 1, t.w.length - 1));
    m[5].split(/, */).forEach(function (w) {
      var x = w.toLowerCase(), sh = /^(.+) shading$/.exec(x), wide = /^([\d.]+) cm wide$/.exec(x), al = readParaWords(w), f = readFormats(w);
      if (sh) { z.list.forEach(function (c) { c.sh = sh[1] === "no" ? "none" : keyOf(SHADES, sh[1]) || c.sh; }); }
      else if (wide) { setWidth(t, [n(2)], Number(wide[1])); }
      else if (x === "autofit contents") { autoFit(t); }
      else if (/ borders?$/.test(x)) { setBorders(t, z, x === "all borders" ? "all" : x === "no border" ? "none" : "outside"); }
      else if (!al.unknown) { z.list.forEach(function (c) { var g = changePara(c.p.f, al); delete c.p.f; withPara(c.p, g); }); }
      else if (!f.unknown) { z.list.forEach(function (c) { c.want = changeLook(c.want || unpack(c.p)[0] || "", f); }); }   // the words are put in later: see parseSolution
    });
  }

  /* ---------- 1g. Pages as data ---------- */

  /* The paper of the whole document is in "page" in paras.styles, so Undo, copying and saved work need nothing new: {size, land (landscape), m: [top, bottom, left,
     right] in cm, h: [header, align], f: [footer, align], n: "" or the place of the page number, such as "bottom center"}. Nothing there: A4, portrait, Normal margins. */
  var BRK = "\f";
  var PAPER = { a4: ["A4", 21, 29.7], a5: ["A5", 14.8, 21], letter: ["Letter", 21.6, 27.9] };
  var MARGINS = { normal: ["Normal", 2.54, 2.54], narrow: ["Narrow", 1.27, 1.27], moderate: ["Moderate", 2.54, 1.91], wide: ["Wide", 2.54, 5.08] };   // top and bottom, left and right
  var SPOTS = { left: "Left", center: "Center", right: "Right" };
  function readSetup(x) {   // "page" of a lesson, or saved work -> the full settings
    var named = MARGINS[x.margins] || (Array.isArray(x.margins) || Array.isArray(x.m) ? null : MARGINS.normal), m = named ? [named[1], named[1], named[2], named[2]] : (x.m || x.margins).map(Number);
    var line = function (t, al) { return [String(t || "").replace(/[\n\f\u000b\ufffc]/g, " ").slice(0, 80), SPOTS[al] ? al : "left"]; }, h = x.h || [x.header, x.header_align], f = x.f || [x.footer, x.footer_align];
    if (m.length !== 4 || m.some(function (v) { return !(v >= 0 && v <= 8); })) { m = [2.54, 2.54, 2.54, 2.54]; }
    var g = { size: PAPER[x.size] ? x.size : "a4", land: x.land === true || x.orient === "landscape", m: m, h: line(h[0], h[1]), f: line(f[0], f[1]), n: /^(top|bottom) (left|center|right)$/.test(x.n || x.number || "") ? x.n || x.number : "" };
    return MORE ? MORE.readSetup(g, x) : g;
  }
  function withSetup(styles, g) { var o = {}; Object.keys(styles || {}).forEach(function (k) { o[k] = styles[k]; }); o.page = g; return o; }
  function setupOf(paras) { return readSetup((paras.styles && paras.styles.page) || {}); }
  function setPage(paras, fn) { var g = setupOf(paras); fn(g); return withStyles(paras, withSetup(paras.styles, g)); }   // fn changes the settings
  function paperCm(g) { var p = PAPER[g.size]; return g.land ? { w: p[2], h: p[1] } : { w: p[1], h: p[2] }; }
  function textWidth(g) { return Math.max(2, paperCm(g).w - g.m[2] - g.m[3]); }
  function marginName(g) { return Object.keys(MARGINS).filter(function (k) { var x = MARGINS[k]; return g.m[0] === x[1] && g.m[1] === x[1] && g.m[2] === x[2] && g.m[3] === x[2]; })[0] || ""; }
  function isToc(p) { return /(^| )st:toc/.test(p.f || ""); }
  function isBrk(p) { return p.t.indexOf(BRK) >= 0 || !!MORE && MORE.isBreak(p); }

  /* Which page each paragraph is on: {of: [page, counted from 0], n: how many pages}. Worked out from the letters (textCm), not from the screen, so that every browser and
     every phone gives the same page numbers. Pages end between paragraphs or table rows, and a heading stays with the text under it. */
  function pagesOf(paras) {
    if (MORE && setupOf(paras).flow) { return MORE.pagesOf(paras); }
    var g = setupOf(paras), room = Math.max(3, paperCm(g).h - g.m[0] - g.m[1]), wide = textWidth(g), blocks = [], of = [], page = 0, y = 0, after = 0, wait = false, list = tables(paras);
    function tall(p, w) {   // the height of the lines of a paragraph, in cm
      var o = readPara(p.f), looks = unpack(p), at = 0, h = 0, size = readLook(styleDef(paras, styleOf(p)).l).s || 12;
      p.t.replace(/\f/g, "").split("\u000b").forEach(function (bit) {
        var l = looks.slice(at, at + bit.length), most = l.reduce(function (m, x) { return Math.max(m, readLook(x).s || 12); }, 0) || size, pics = l.map(function (x) { return picIn(x); }).filter(Boolean);
        var n = Math.max(1, Math.ceil(textCm(bit.replace(/\ufffc/g, ""), l) / Math.max(1, w - o.in * 1.27 - (o.li ? 0.8 * (o.lv + 1) : 0)) - 0.001));
        h += pics.length && !words(bit) ? Math.max.apply(null, pics.map(function (x) { return x.h; })) : n * most * 1.22 * o.ls * 0.03528 + pics.reduce(function (m, x) { return m + (x.wrap === "top" ? x.h : x.wrap === "line" ? x.h / 2 : 0); }, 0);
        at += bit.length + 1;
      });
      return h;
    }
    for (var i = 0; i < paras.length; i++) {
      var p = paras[i], o = readPara(p.f), t = p.c ? list.filter(function (x) { return i >= x.at && i < x.at + x.n; })[0] : null;
      if (t) {
        var row = t.cells[i - t.at].r, h = 0, from = i;
        for (; i < t.at + t.n && t.cells[i - t.at].r === row; i++) { var x = t.cells[i - t.at], sum = t.w.slice(x.c, x.c + x.cs).reduce(function (a, b) { return a + b; }, 0); h = Math.max(h, x.rs > 1 ? 0 : tall(x.p, sum * wide / PAGE_CM - 0.38) + 0.16); }
        i--;
        blocks.push({ from: from, to: i, h: h, sb: 0, sa: 0 });
      } else { blocks.push({ from: i, to: i, h: isBrk(p) && !words(p.t) ? 0 : tall(p, wide), sb: o.sb * 0.03528, sa: o.sa * 0.03528, brk: isBrk(p), head: !!words(p.t) && /^h[12]$/.test(o.st) }); }
    }
    blocks.forEach(function (b, n) {
      var need = b.brk && !b.h ? 0 : (y ? Math.max(after, b.sb) : 0) + b.h;
      if (wait) { page++; y = 0; need = b.h; wait = false; }
      else if (y && y + need > room + 0.01) {
        page++; y = 0; need = b.h;
        for (var k = n - 1; k > 0 && blocks[k].head && blocks[k].page === page - 1 && blocks[k - 1].page === page - 1; k--) { blocks[k].page = page; need += blocks[k].h + blocks[k].sa; }
      }
      b.page = page;
      y += need;
      after = b.sa;
      if (b.brk) { wait = true; }
    });
    blocks.forEach(function (b) { for (var k = b.from; k <= b.to; k++) { of[k] = b.page; } });
    return { of: of, n: page + 1 };
  }

  // The contents list: a heading, then a line for each Heading 1 and Heading 2: "Safety", a tab and the page number
  function tocAt(paras) { var at = -1, n = 0; paras.forEach(function (p, i) { if (isToc(p) && (at < 0 || i === at + n)) { if (at < 0) { at = i; } n++; } }); return at < 0 ? null : { at: at, n: n }; }
  function tocLine(level, t, page) { return para({ t: t + (page ? "\t" + page : ""), f: "st:toc" + level + " " + STYLES["toc" + level].f }); }
  function tocHeads(paras) { var o = pagesOf(paras); return tocWant(paras).map(function (h) { return { i: h.i, level: h.level, t: h.t, page: MORE && MORE.pageLabel ? MORE.pageLabel(paras, o.of[h.i]) : o.of[h.i] + 1 }; }); }
  function tocWant(paras) { return MORE && MORE.tocWant ? MORE.tocWant(paras, headings(paras)) : headings(paras); }   // js/word-advanced.js: a list with fewer levels
  function buildToc(paras, at, n) {   // a new list in place of n paragraphs. The page numbers are filled in when the list has its full length
    var out = copy(paras), list = tocWant(out);
    out.splice.apply(out, [at, n, para({ t: "Contents", look: STYLES.toct.l, f: "st:toct " + STYLES.toct.f + (MORE && MORE.tocKeep && n ? MORE.tocKeep(out[at]) : "") })].concat(list.length ? list.map(function (h) { return tocLine(h.level, h.t, 1); }) : [tocLine(1, "No table of contents entries found.")]));
    if (!out[at + 1 + Math.max(1, list.length)]) { out.push(para("")); }
    tocHeads(out).forEach(function (h, k) { out[at + 1 + k].t = h.t + "\t" + h.page; });
    return out;
  }
  function tocLines(paras) {   // the lines of the list: [{i, t, page}]
    return paras.map(function (p, i) { var m = isToc(p) && styleOf(p) !== "toct" && /^([^]*)\t(\d+|[ivxlc]+)\s*$/i.exec(p.t); return m ? { i: i, t: m[1], page: Number(m[2]) || m[2] } : null; }).filter(Boolean);
  }
  function tocNumbers(paras) {   // Update page numbers only: the words of the list stay as they are
    var out = copy(paras), heads = tocHeads(out);
    tocLines(out).forEach(function (l) { var h = heads.filter(function (x) { return loose(x.t) === loose(l.t); })[0]; if (h) { out[l.i].t = l.t + "\t" + h.page; } });
    return out;
  }
  function badToc(paras) {   // what is wrong with the contents list, in words, or ""
    var lines = tocLines(paras), heads = tocHeads(paras), has = function (list, t) { return list.some(function (x) { return loose(x.t) === loose(t); }); }, bad;
    if (!tocAt(paras)) { return "is not on your page"; }
    bad = heads.filter(function (h) { return !has(lines, h.t); })[0];
    if (bad) { return "does not have \u201c" + short(bad.t) + "\u201d in it"; }
    bad = lines.filter(function (l) { return !has(heads, l.t); })[0];
    if (bad) { return "still says \u201c" + short(bad.t) + "\u201d, but no heading says that"; }
    if (lines.length !== heads.length) { return "does not match your headings"; }
    bad = lines.filter(function (l, k) { return loose(l.t) !== loose(heads[k].t) || l.page !== heads[k].page; })[0];
    return bad ? "has the wrong page number or place for \u201c" + short(bad.t) + "\u201d" : "";
  }
  /* What is wrong with the pages, in words that follow "Your document", or "" (WORD_PAGE_KEYS in generate.py) */
  function badPage(paras, is) {
    var g = setupOf(paras), n = pagesOf(paras).n, bad = "", spot = function (v) { v = v.split(" "); return "at the " + v[0] + (v[1] === "center" ? ", in the center" : ", on the " + v[1]); };
    Object.keys(is).some(function (k) {
      var v = is[k], hf = k.charAt(0) === "h" ? g.h : g.f, name = k.split("_")[0];
      if (k === "size" && g.size !== v) { bad = "has the page size " + PAPER[g.size][0]; }
      else if (k === "orient" && (g.land ? "landscape" : "portrait") !== v) { bad = "is " + (g.land ? "landscape" : "portrait"); }
      else if (k === "margins" && marginName(g) !== v) { bad = "has " + (marginName(g) ? MARGINS[marginName(g)][0] : "other") + " margins"; }
      else if ((k === "header" || k === "footer") && loose(hf[0]) !== loose(v)) { bad = hf[0].trim() ? "has the " + k + " \u201c" + short(hf[0].trim()) + "\u201d" : "has no words in the " + k; }
      else if ((k === "header_align" || k === "footer_align") && hf[1] !== v) { bad = "has the " + name + " " + ALIGN[hf[1]][1]; }
      else if (k === "number" && !(v === true ? g.n : v === false ? !g.n : g.n === v || g.n.split(" ")[0] === v)) { bad = g.n ? "has the page number " + spot(g.n) : "has no page number"; }
      else if (k === "pages" && n !== v) { bad = "has " + n + (n === 1 ? " page" : " pages"); }
      return !!bad;
    });
    return bad;
  }
  function badBreak(paras, words) {   // is there a page break before the paragraph with these words?
    var i = -1, k;
    paras.some(function (p, n) { if (!p.c && !isToc(p) && loose(p.t) === loose(words)) { i = n; } return i >= 0; });
    if (i < 0) { return "has no line that says \u201c" + words + "\u201d"; }
    for (k = i - 1; k >= 0 && paras[k].t.trim() === "" && !isBrk(paras[k]); k--) { /* empty lines are for another check */ }
    return k >= 0 && isBrk(paras[k]) ? "" : "has no page break before \u201c" + words + "\u201d";
  }
  function readPages(t, n) {   // "2-3" or "1, 3" -> [2, 3]. Nothing typed: all pages. null: not a range of these pages
    var out = [];
    if (!t.trim()) { for (var k = 1; k <= n; k++) { out.push(k); } return out; }
    var ok = t.split(",").every(function (x) { var m = /^\s*(\d+)\s*(?:[-\u2013]\s*(\d+)\s*)?$/.exec(x), a = m && Number(m[1]), b = m && Number(m[2] || m[1]); if (!m || a < 1 || b > n || a > b) { return false; } for (; a <= b; a++) { if (out.indexOf(a) < 0) { out.push(a); } } return true; });
    return ok ? out.sort(function (a, b) { return a - b; }) : null;
  }
  function pdfText(paras) { return textOf(paras) + JSON.stringify(setupOf(paras)); }   // to see if the document has changed since the PDF was made

  function badPara(p, is) {   // what is wrong with a paragraph, in words, or ""
    var o = readPara(p.f), out = [];
    Object.keys(is).forEach(function (k) {
      var v = is[k], tabs = p.t.split("\t").length - 1;
      if (k === "style") { if (STYLES[styleOf(p)].name !== v) { out.push("in the " + STYLES[styleOf(p)].name + " style"); } }
      else if (k === "align" && o.al !== v) { out.push(ALIGN[o.al][1]); }
      else if (k === "line" && o.ls !== v) { out.push(o.ls.toFixed(o.ls === 1.15 ? 2 : 1) + " line spacing"); }
      else if (k === "before" && o.sb !== v) { out.push(o.sb + " pt before"); }
      else if (k === "after" && o.sa !== v) { out.push(o.sa + " pt after"); }
      else if (k === "indent" && o.in !== v) { out.push(o.in ? "indented " + o.in + (o.in === 1 ? " step" : " steps") : "not indented"); }
      else if (k === "first" && o.first !== v) { out.push(o.first ? "a first line indent" : "no first line indent"); }
      else if (k === "tab" && o.ts !== v) { out.push(o.ts ? "a tab stop at " + o.ts + " cm" : "no tab stop"); }
      else if (k === "tabs" && tabs !== v) { out.push(tabs === 1 ? "1 tab" : tabs + " tabs"); }
      else if (k === "list" && (o.li || "none") !== v) { out.push(o.li === "bullet" ? "in a bulleted list" : o.li ? "in a numbered list" : "not in a list"); }
      else if (k === "level" && o.li && o.lv + 1 !== v) { out.push(o.lv ? "in a sub-list" : "in the main list"); }
    });
    return out.join(" and ");
  }

  /* The part of the page a check or a solution line is about: [{p: paragraph, a, b}]. c: {para}, {words, every} or nothing for the whole page.
     "part" is a piece of the words, such as the 2 in H2O */
  function partsOf(paras, c) {
    var full = worded(paras);
    if (c.para) { return full[c.para - 1] ? [{ p: full[c.para - 1], a: 0, b: full[c.para - 1].t.length }] : []; }
    if (!c.words) { return paras.filter(function (p) { return words(p.t) !== ""; }).map(function (p) { return { p: p, a: 0, b: p.t.length }; }); }
    var out = [];
    var skip = c.part ? Math.max(0, c.words.indexOf(c.part)) : 0;
    paras.forEach(function (p) { findAll([{ t: p.t }], c.words, { whole: true }).forEach(function (h) { out.push({ p: p, a: h.a + skip, b: c.part ? h.a + skip + c.part.length : h.b }); }); });
    return c.every ? out : out.slice(0, 1);
  }
  function lettersIn(part) {   // the look of each letter and number in a part (spaces and full stops do not matter)
    var l = unpack(part.p), out = [];
    for (var i = part.a; i < part.b; i++) { if (/[0-9]/.test(part.p.t.charAt(i)) || isLetter(part.p.t.charAt(i))) { out.push({ at: i, look: l[i] }); } }
    return out;
  }
  function badFormat(f, is) {   // what is wrong with a format, in words, or ""
    var out = [];
    Object.keys(is).forEach(function (k) {
      var v = is[k];
      if (k === "bold" || k === "italic" || k === "underline") { if (f[k] !== v) { out.push(f[k] ? k : "not " + k); } }
      else if (k === "size" && f.size !== v || k === "size_min" && f.size < v || k === "size_max" && f.size > v) { out.push(f.size + " pt"); }
      else if (k === "font" && f.font !== v) { out.push("in " + f.font); }
      else if (k === "colour" && (v === true ? f.colour === "Automatic" : f.colour !== v)) { out.push(f.colour === "Automatic" ? "in the normal colour" : "coloured " + f.colour); }
      else if (k === "highlight" && (v === true ? !f.highlight : f.highlight !== v)) { out.push(f.highlight ? "highlighted in " + f.highlight : "not highlighted"); }
      else if (k === "script" && f.script !== v) { out.push(f.script === "sup" ? "superscript" : f.script === "sub" ? "subscript" : "on the normal line"); }
    });
    return out.join(" and ");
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
     looks: the look of each new character. Without it, new text looks like the text it replaces, or the text before it, or the paragraph's style.
     fs: the format of each whole paragraph in the new text, for pasting. */
  function replace(paras, a, b, text, looks, fs) {
    var s = find(paras, a), e = find(paras, b), i = s.i, j = e.i, k;
    for (k = i; k <= j; k++) { if (paras[k].c) { return replaceCells(paras, a, b, text, looks, fs); } }
    for (k = i + 1; k < j; k++) { if (paras[k].k) { return null; } }
    var put = looks ? clean(text) : clean(text).replace(/\ufffc/g, ""), parts = (paras[i].t.slice(0, s.o) + put + paras[j].t.slice(e.o)).split("\n");
    var made = parts.map(function (t) { return { t: t, k: false }; });
    var own = styleDef(paras, styleOf(paras[i])).l;
    if (looks || paras[i].m || paras[j].m || own) {
      var li = unpack(paras[i]), side = a < b && li[s.o] !== undefined ? li[s.o] : li[s.o - 1], was = side === undefined ? own : side, at = 0;
      var all = li.slice(0, s.o).concat(put.split("").map(function (c, n) { return looks ? c === PIC ? looks[n] || "" : withoutPic(looks[n]) : withoutPic(was); }), unpack(paras[j]).slice(e.o));
      made.forEach(function (p) { var m = pack(all.slice(at, at + p.t.length)); if (m) { p.m = m; } at += p.t.length + 1; });
    }
    if (paras[i].f || paras[j].f) {   // new paragraphs are like the one they came from. When whole paragraphs go, the text after them keeps its own format
      var gone = i !== j && s.o === 0 && e.o < paras[j].t.length;
      made.forEach(function (p, n) { withPara(p, (i !== j && n === made.length - 1 && (n || gone) ? paras[j] : paras[i]).f); });
    }
    if (fs && s.o === 0) { made.slice(0, -1).forEach(function (p, n) { if (typeof fs[n] === "string") { delete p.f; withPara(p, fs[n]); } }); }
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

  function withoutPic(l) { return l && l.indexOf("p:") >= 0 ? withPic(l, null) : l || ""; }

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

  function countWords(paras) { var m = textOf(paras).replace(/\ufffc/g, "").match(/[^\s\u000b]+/g); return m ? m.length : 0; }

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

  /* Work kept in the browser: {"p": [text, or [text, 1] if locked, or [text, 0 or 1, looks or 0, paragraph format, table cell]], "s": what was saved, "st": changed styles}. Old work whose locked paragraphs no longer match the
     lesson (the lesson was changed) is left out. */
  function readEdits(code, start) {
    if (!code) { return null; }
    var e = code;
    if (typeof code === "string") { try { e = JSON.parse(code); } catch (err) { return null; } }
    if (!e || !Array.isArray(e.p) || !e.p.length) { return null; }
    var list = e.p.map(function (x) { return Array.isArray(x) ? para({ t: String(x[0]), k: !!x[1], m: Array.isArray(x[2]) ? x[2] : null, f: typeof x[3] === "string" ? x[3] : "", c: typeof x[4] === "string" ? x[4] : "" }) : { t: String(x), k: false }; });
    var locks = function (l) { return l.filter(function (p) { return p.k; }).map(function (p) { return p.t; }).join("\n"); };
    if (locks(list) !== locks(start)) { return null; }
    var s = e.s && typeof e.s === "object" && e.s.name ? { name: String(e.s.name), folder: String(e.s.folder || ""), text: String(e.s.text || "") } : null;
    if (s && e.s.type) { s.type = String(e.s.type); }
    return { paras: withStyles(checkTables(list), e.st), saved: s, jobs: e.j && typeof e.j === "object" ? e.j : {} };
  }
  function startSaved(doc) {   // "save": {"saved": {"name", "folder"}}: the page starts as a file that is already saved
    var s = doc && doc.save && doc.save.saved;
    if (s && MORE) { return { name: s.name, folder: s.folder, type: s.type || "docx", text: MORE.stamp(startParas(doc)) }; }
    return s ? { name: s.name, folder: s.folder, text: textOf(startParas(doc)) } : null;
  }
  function writeEdits(paras, saved, start, first, jobs) {   // first: what was saved at the start (startSaved). jobs: {print, pdf} (Section 8)
    jobs = jobs && Object.keys(jobs).length ? jobs : null;
    if (!jobs && same(paras, start) && JSON.stringify(saved || null) === JSON.stringify(first || null)) { return ""; }
    var e = { p: paras.map(function (p) { return p.c ? [p.t, p.k ? 1 : 0, p.m || 0, p.f || "", p.c] : p.f ? [p.t, p.k ? 1 : 0, p.m || 0, p.f] : p.m ? [p.t, p.k ? 1 : 0, p.m] : p.k ? [p.t, 1] : p.t; }) };
    if (saved) { e.s = saved; }
    if (paras.styles) { e.st = paras.styles; }
    if (jobs) { e.j = jobs; }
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
  function plain(s) { return clean(s).replace(/\ufffc/g, "").replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/[\u2013\u2014]/g, "-").replace(/\u2026/g, "..."); }
  function loose(s) { return plain(s).toLowerCase().replace(/[\s\u000b]+/g, " ").replace(/ ([.,!?;:])/g, "$1").trim(); }
  function strict(s) { return plain(s).replace(/^[ \u000b]+|[ \u000b]+$/g, ""); }
  function nameKey(s) { return loose(bareName(s)).replace(/[-_ ]+/g, " "); }
  function short(t) { t = t.replace(/\u000b/g, " "); return t.length > 60 ? t.slice(0, 57) + "..." : t; }

  function wordAt(t, i) { var a = i, b = i; while (/\S/.test(t.charAt(a - 1))) { a--; } while (/\S/.test(t.charAt(b))) { b++; } return t.slice(a, b); }

  /* checks: see WORD_CHECK_TYPES in generate.py. ex.saved: {name, folder, text} or null. Returns [{ok, message}]. "{got}" in a fail message is
     what was found. */
  function runChecks(checks, paras, ex) {
    var full = worded(paras);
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
        var list = paras.filter(function (p) { return !p.c && !isBrk(p); });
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
        var odd = paras.filter(function (p) { return p.m && unpack(p).some(function (l, n) { return l && p.t.charAt(n) !== PIC && /\S/.test(p.t.charAt(n)); }); });
        ok = !odd.length;
        got = odd.length ? "\u201c" + short(odd[0].t) + "\u201d" : "";
      } else if (c.type === "format") {   // the words, paragraph or page have every format in "is"
        var parts = partsOf(paras, c), wrong = "";
        parts.some(function (x) { return lettersIn(x).some(function (y) { wrong = badFormat(formatOf(y.look), c.is); return !!wrong; }); });
        ok = parts.length > 0 && !wrong;
        got = parts.length ? wrong : "missing from your page";
      } else if (c.type === "only") {   // nothing outside "words" (a list) has the format "key"
        var free = [];
        (c.words || []).forEach(function (w) { free = free.concat(partsOf(paras, { words: w, every: true })); });
        partsOf(paras, {}).some(function (x) {
          return lettersIn(x).some(function (y) {
            var has = formatOf(y.look)[c.key];
            if (!has || free.some(function (z) { return z.p === x.p && y.at >= z.a && y.at < z.b; })) { return false; }
            got = "\u201c" + short(wordAt(x.p.t, y.at)) + "\u201d";
            return true;
          });
        });
        ok = !got;
      } else if (c.type === "contrast") {   // every letter can be read: at least 4.5 to 1 against the colour behind it
        partsOf(paras, {}).some(function (x) {
          return lettersIn(x).some(function (y) {
            var f = inCell(formatOf(y.look), y.look, x.p);
            if (contrast(f.hex, f.back) >= 4.5) { return false; }
            got = "\u201c" + short(wordAt(x.p.t, y.at)) + "\u201d";
            return true;
          });
        });
        ok = !got;
      } else if (c.type === "paragraph") {   // paragraph "para", or "paras" from one to another, or all of them, have every format in "is"
        var some = c.para ? full.slice(c.para - 1, c.para) : c.paras ? full.slice(c.paras[0] - 1, c.paras[1]) : full, amiss = "";
        some.some(function (p) { amiss = badPara(p, c.is); if (amiss && !c.para) { amiss = "\u201c" + short(p.t.trim().replace(/\t+/g, " ")) + "\u201d has a problem: " + amiss; } return !!amiss; });
        ok = some.length === (c.para ? 1 : c.paras ? c.paras[1] - c.paras[0] + 1 : full.length) && some.length > 0 && !amiss;
        got = amiss || "missing from your page";
      } else if (c.type === "style_look") {   // the style itself has every format in "is", and so does all the text that uses it
        var key = keyOf(STYLES_BY_NAME, c.style.toLowerCase()), def = styleDef(paras, key), users = full.filter(function (p) { return styleOf(p) === key; });
        got = "is " + badFormat(formatOf(def.l), c.is);
        ok = got === "is ";
        if (ok) { users.some(function (p) { return lettersIn({ p: p, a: 0, b: p.t.length }).some(function (y) { var w = badFormat(formatOf(y.look), c.is); if (w) { ok = false; got = "is right, but \u201c" + short(p.t) + "\u201d is " + w; } return !!w; }); }); }
        if (ok && !users.length) { ok = false; got = "is not used on your page"; }
      } else if (c.type === "heading_order") {   // the first heading is a Heading 1, so no Heading 2 is without a Heading 1 above it
        var heads = headings(paras);
        ok = heads.length > 0 && heads[0].level === 1;
        got = heads.length ? "\u201c" + short(heads[0].t) + "\u201d is a Heading 2 with no Heading 1 above it" : "there are no headings yet";
      } else if (c.type === "picture") {   // the picture "name" is on the page and is as in "is": see badPicture
        var mine = pictures(paras).filter(function (x) { return x.pic.name === c.name; });
        mine.some(function (x, n) { var w = badPicture(paras, x, c.is || {}); if (!n || !w) { got = w; } return !w; });   // one that is right is enough
        if (!mine.length) { got = "is not on your page"; }
        ok = !got;
      } else if (c.type === "pictures") {
        var count = pictures(paras).length;
        ok = ("is" in c ? count === c.is : true) && ("min" in c ? count >= c.min : true) && ("max" in c ? count <= c.max : true);
        got = String(count);
      } else if (c.type === "caption") {   // a real caption (Insert Caption) under the picture "name", with "has": one of these words
        var under = pictures(paras).filter(function (x) { return x.pic.name === c.name; }).map(function (x) { return paras[x.i + 1]; })[0], said = isCaption(under) ? loose(under.t) : "";
        got = !isCaption(under) ? "has no caption under it" : "has the caption \u201c" + short(under.t) + "\u201d";
        ok = /^figure \d+/.test(said) && words(said.replace(/^figure \d+/, "")).length > 2 && (!c.has || c.has.some(function (w) { return said.indexOf(loose(w)) >= 0; }));
      } else if (c.type === "table") {   // the first table (or number "n") is as in "is": see badTable
        got = badTable(paras, tables(paras)[(c.n || 1) - 1], c.is || {});
        ok = !got;
      } else if (c.type === "tables") {
        var many = tables(paras).length;
        ok = many === c.is;
        got = String(many);
      } else if (c.type === "page") {   // paper, margins, header, footer, page number and how many pages: see badPage
        got = badPage(paras, c.is || {});
        ok = !got;
      } else if (c.type === "page_break") {   // a page break right before the line "before"
        got = badBreak(paras, c.before);
        ok = !got;
      } else if (c.type === "page_breaks") {
        var cuts = paras.filter(isBrk).length;
        ok = cuts === c.is;
        got = String(cuts);
      } else if (c.type === "contents") {   // a contents list that matches the headings and their pages
        got = badToc(paras);
        if (!got && "after" in c && worded(paras.slice(0, tocAt(paras).at)).length !== c.after) { got = "is in another place"; }
        ok = !got;
      } else if (c.type === "printed") {   // the Print box was used for "pages" (a list), and "copies"
        var pr = ex && ex.jobs && ex.jobs.print;
        got = !pr ? "nothing yet" : "page" + (pr.pages.length === 1 ? " " : "s ") + pr.pages.join(", ") + (pr.copies > 1 ? ", " + pr.copies + " copies" : "");
        ok = !!pr && (!c.pages || pr.pages.join() === c.pages.join()) && (!c.copies || pr.copies === c.copies);
      } else if (c.type === "pdf") {   // Save As was used with the type PDF, and nothing has changed since
        var pdf = ex && ex.jobs && ex.jobs.pdf;
        if (!pdf) { got = "is not there yet"; } else if ("name" in c && nameKey(pdf.name) !== nameKey(c.name)) { got = "is called " + pdf.name + ".pdf"; }
        else if ("folder" in c && loose(pdf.folder) !== loose(c.folder)) { got = "is in the folder " + pdf.folder; } else if (pdf.text !== pdfText(paras)) { got = "is older than your last changes"; } else { ok = true; }
      } else if (c.type === "fonts") {   // how many different fonts the page uses
        var used = [];
        partsOf(paras, {}).forEach(function (x) { lettersIn(x).forEach(function (y) { var n = formatOf(y.look).font; if (used.indexOf(n) < 0) { used.push(n); } }); });
        ok = used.length > 0 && used.length <= c.max;
        got = used.length + " fonts (" + used.join(", ") + ")";
      } else if (c.type === "selected") {
        var pick = String((ex && ex.selected) || "");
        ok = norm(pick) === norm(c.is);
        got = pick.trim() ? "\u201c" + short(pick.trim().replace(/\n/g, " ")) + "\u201d is selected" : "nothing is selected";
      } else if (MORE && MORE.checks[c.type]) {   // the checks of js/word-igcse.js: what is wrong, in words, or ""
        got = MORE.checks[c.type](c, paras, ex || {});
        ok = !got;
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
    var save = null, select = null, forms = [], shapes = [], styles = [], pics = [], jobs = [], grids = [], out = [], locks = (start || []).filter(function (p) { return p.k; }), locked = locks.map(function (p) { return p.t; });
    var setups = [], done = {};
    lines.forEach(function (l) {
      var m = /^\[(Page|Header|Footer|Page number): ?([^]*?)\]$/.exec(l);
      if (m) { setups.push(m); return; }
      if (l === "[Page break]") { out.push({ t: BRK, k: false }); return; }
      if (l === "[Contents list]") { out.push(para({ t: "Contents", f: "st:toct" })); return; }   // the list is made at the end, when all the headings are there
      m = /^\[Print (?:page|pages) ([\d, -]+?)(?:, (\d+) cop(?:y|ies))?\]$/.exec(l);
      if (m) { done.print = { pages: readPages(m[1], 99), copies: Number(m[2] || 1) }; return; }
      m = /^\[Save as PDF (.+) in (.+)\]$/.exec(l);
      if (m) { done.pdf = { name: m[1], folder: m[2] }; return; }
      m = /^\[Save as (.+) in (.+)\]$/.exec(l);
      if (m) { save = { name: m[1], folder: m[2] }; return; }
      m = /^\[Select ([^]+)\]$/.exec(l);
      if (m) { select = m[1]; return; }
      m = /^\[Format (.+): (.+)\]$/.exec(l) || /^\[(Clear) (.+)\]$/.exec(l);
      if (m) { forms.push(m[1] === "Clear" && /^\[Clear/.test(l) ? { on: m[2], set: { clear: true } } : { on: m[1], set: readFormats(m[2]) }); return; }
      m = /^\[Paragraph (.+): (.+)\]$/.exec(l);
      if (m) { shapes.push({ on: m[1], set: readParaWords(m[2]) }); return; }
      m = /^\[(Style|Change) (.+): (.+)\]$/.exec(l);
      if (m) { styles.push(m[1] === "Style" ? { on: m[2], key: keyOf(STYLES_BY_NAME, m[3].toLowerCase()) } : { key: keyOf(STYLES_BY_NAME, m[2].toLowerCase()), change: m[3] }); return; }
      if (/^\|.*\|$/.test(l)) {   // a row of a table
        var row = l.slice(1, -1).split("|").map(function (x) { return x.trim(); });
        if (out.length && out[out.length - 1].grid) { out[out.length - 1].grid.push(row); } else { grids.push({ t: "", grid: [row] }); out.push(grids[grids.length - 1]); }
        return;
      }
      if (/^\[(Insert (row|column)|Delete (row|column)|Merge|Split|Header Row|Row|Column|Cell|Table)\b/.test(l)) { jobs.push(l.slice(1, -1)); return; }
      m = /^\[(Insert|Picture|Alt text|Caption) ([^:\]]+?)(?: (under|at the start of) line (\d+))?(?:: ([^]+))?\]$/.exec(l);
      if (m && picName(m[2])) { pics.push({ job: m[1], name: picName(m[2]), start: m[3] === "at the start of", line: Number(m[4]), t: m[5] || "" }); return; }
      m = /^\[(.+) picture\]$/.exec(l);
      if (m && picName(m[1])) { out.push({ t: "", k: false, only: picName(m[1]) }); return; }
      var k = locked.length && locked[0] === clean(l);
      if (k) { locked.shift(); }
      out.push(k ? copy([locks.shift()])[0] : { t: clean(l), k: false });
    });
    if (!out.length) { out.push(para("")); }
    var left = (start || []).filter(function (p) { return !p.c; });   // text that was on the starting page keeps its formats, then each format line is done in turn
    out.forEach(function (p) {
      if (p.grid) { return; }
      var key = function (q) { return q.t.replace(/\ufffc/g, "").toLowerCase(); }, only = p.only, k = -1;
      left.some(function (q, n) { if (only ? !words(q.t) && pictures([q]).some(function (x) { return x.pic.name === only; }) : key(q) === p.t.toLowerCase() && (p.t || q.t.indexOf(PIC) < 0)) { k = n; } return k >= 0; });
      delete p.only;
      if (k >= 0 && left[k].t.indexOf(PIC) >= 0) { p.t = left[k].t; p.m = left[k].m; }
      if (k >= 0) { if ((forms.length || shapes.length || styles.length || left[k].f) && left[k].m && !p.k) { p.m = left[k].m; } if (left[k].f) { p.f = left[k].f; } left.splice(k, 1); }
    });
    grids.forEach(function (g, n) {   // a table on the starting page keeps its formats: the jobs are done to it, and then the words are put in
      var t = tables(copy(start || []))[n] || newTable(g.grid[0].length, g.grid.length);
      if (!n) { jobs.forEach(function (x) { tableJob(t, x); }); }
      sortCells(t);
      g.grid.forEach(function (row, r) {
        t.cells.filter(function (c) { return c.r === r; }).forEach(function (c, k) {
          var w = (row[k] || "").replace(/ \/ /g, "\u000b"), l = c.want || unpack(c.p)[0] || "";
          if (c.p.t !== w || c.want) { c.p.t = w; c.p.m = pack(w.split("").map(function () { return l; })); if (!c.p.m) { delete c.p.m; } }
        });
      });
      out.splice.apply(out, [out.indexOf(g), 1].concat(tableParas(t)));
    });
    withStyles(out, start && start.styles);
    setups.forEach(function (m) {
      setPage(out, function (g) {
        var w = m[2].split(/, */), al = w[w.length - 1].toLowerCase();
        if (m[1] === "Page") { w.forEach(function (x) { x = x.toLowerCase(); var e = / margins$/.test(x) && MARGINS[x.replace(/ margins$/, "")]; if (PAPER[x]) { g.size = x; } else if (e) { g.m = [e[1], e[1], e[2], e[2]]; } else { g.land = x === "landscape"; } }); return; }
        if (m[1] === "Page number") { g.n = w[0].toLowerCase().split(" ")[0] + " " + al; return; }
        if (SPOTS[al] && w.length > 1) { w.pop(); } else { al = "left"; }
        g[m[1].charAt(0).toLowerCase()] = [w.join(", "), al];
      });
    });
    styles.forEach(function (x) {
      if (x.change) {
        var old = styleDef(out, x.key), look = [], shape = [];
        x.change.split(/, */).forEach(function (w) { (readParaWords(w).unknown ? look : shape).push(w); });
        out = changeStyle(out, x.key, { l: look.length ? changeLook(old.l, readFormats(look.join(", "))) : old.l, f: shape.length ? changePara(old.f, readParaWords(shape.join(", "))) : old.f });
        return;
      }
      var nums = (x.on.match(/\d+(?:-\d+)?/g) || []).map(function (n) { return n.split("-").map(Number); }), full = worded(out);
      out = giveStyle(out, full.filter(function (p, n) { return !p.k && (x.on === "everything" || nums.some(function (r) { return n + 1 >= r[0] && n + 1 <= (r[1] || r[0]); })); }), x.key);
    });
    shapes.forEach(function (x) {
      var m = /^lines? (\d+)(?:-(\d+))?$/.exec(x.on), full = worded(out);
      (m ? full.slice(m[1] - 1, m[2] || m[1]) : full).forEach(function (p) { if (p.k) { return; } var f = changePara(p.f, x.set); delete p.f; withPara(p, f); });
    });
    if (forms.length) {
      forms.forEach(function (x) {
        var line = /^line (\d+)$/.exec(x.on), bit = /^the (\S+) in (\S+)$/.exec(x.on), c = bit ? { words: bit[2], part: bit[1], every: true } : x.on === "everything" ? {} : line ? { para: Number(line[1]) } : { words: x.on, every: true };
        partsOf(out, c).forEach(function (y) {
          var base = 0, i = out.indexOf(y.p);
          out.slice(0, i).forEach(function (p) { base += p.t.length + 1; });
          var now = reshape(out, base + y.a, base + y.b, function (l) { return changeLook(l, x.set); })[i];
          if (now.m) { y.p.m = now.m; } else { delete y.p.m; }
        });
      });
    }
    pics.forEach(function (x) {   // in the order they are written
      if (x.job === "Insert") { out = addPicture(out, x.name, x.line, x.start); return; }
      var at = pictures(out).filter(function (y) { return y.pic.name === x.name; })[0];
      if (!at) { return; }
      if (x.job === "Caption") { out = addCaption(out, at.i, x.t); return; }
      if (x.job === "Alt text") { at.pic.alt = x.t; at.pic.deco = false; }
      else { readPicWords(x.t, at.pic).forEach(function (w) { var f = changePara(out[at.i].f, readParaWords(w)); delete out[at.i].f; withPara(out[at.i], f); }); }
      out = withStyles(reshape(out, at.pos, at.pos + 1, function (l) { return withPic(l, at.pic); }), out.styles);
    });
    var toc = tocAt(out);
    if (toc && lines.indexOf("[Contents list]") >= 0) { out = buildToc(out, toc.at, toc.n); }
    if (done.pdf) { done.pdf.text = pdfText(out); }
    return { paras: out, jobs: done, save: save, select: select, forms: forms, shapes: shapes, styles: styles, missing: locked };
  }
  function keyOf(list, name) { return Object.keys(list).filter(function (k) { return (typeof list[k] === "string" ? list[k] : list[k][0]).toLowerCase() === name; })[0]; }
  var STYLES_BY_NAME = { normal: "Normal", h1: "Heading 1", h2: "Heading 2", title: "Title", caption: "Caption" };
  function picName(t) { return keyOf(PICS, String(t).toLowerCase()); }   // "Sailing boat" -> "boat"
  function readFormats(t) {   // "Bold, 24 pt, Arial, Dark Red, Yellow highlight, Superscript, Not bold" -> {b: true, s: 24, ...}
    var set = {};
    t.toLowerCase().split(/, */).forEach(function (w) {
      var off = /^not /.test(w), x = w.replace(/^not /, ""), size = /^(\d+) pt$/.exec(x), hi = /^(.+) highlight$/.exec(x);
      if (x === "bold" || x === "italic" || x === "underline") { set[x.charAt(0)] = !off; }
      else if (size) { set.s = Number(size[1]); }
      else if (hi) { set.h = hi[1] === "no" ? "none" : keyOf(HIGHLIGHTS, hi[1]); }
      else if (x === "superscript" || x === "subscript") { set.v = off ? "" : x.slice(0, 3); }
      else if (keyOf(FONTS, x)) { set.f = keyOf(FONTS, x); }
      else if (keyOf(COLOURS, x)) { set.c = keyOf(COLOURS, x); }
      else { set.unknown = w; }
    });
    return set;
  }
  function readParaWords(t) {   // "Center, 1.5 line spacing, 12 pt after, Bullets, Level 2" -> {al: "center", ls: 1.5, ...}
    var set = {};
    t.toLowerCase().split(/, */).forEach(function (w) {
      var m = /^([\d.]+) line spacing$/.exec(w), g = /^(\d+) pt (before|after)$/.exec(w), n = /^(indent|level) (\d)$/.exec(w), s = /^tab stop (\d+) cm$/.exec(w);
      var al = Object.keys(ALIGN).filter(function (k) { return ALIGN[k][0].toLowerCase() === w; })[0];
      if (al) { set.al = al; } else if (m) { set.ls = Number(m[1]); } else if (g) { set[g[2] === "before" ? "sb" : "sa"] = Number(g[1]); }
      else if (n) { set[n[1] === "indent" ? "in" : "lv"] = Number(n[2]) - (n[1] === "indent" ? 0 : 1); } else if (s) { set.ts = Number(s[1]); }
      else if (w === "no indent") { set.in = 0; } else if (/^(no )?first line indent$/.test(w)) { set.first = w.charAt(0) !== "n"; } else if (w === "no tab stop") { set.ts = 0; }
      else if (w === "bullets") { set.li = "bullet"; } else if (w === "numbering") { set.li = "number"; } else if (w === "no list") { set.li = ""; set.lv = 0; }
      else { set.unknown = w; }
    });
    return set;
  }
  function escHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }

  /* ---------- 4. The page ---------- */

  var DOC = typeof document !== "undefined" ? document : null;
  var MAC = typeof navigator !== "undefined" && /Mac|iPhone|iPad/.test(navigator.platform || "");
  var UNDO_MAX = 100;
  var PIC_DIR = (function () { var s = DOC && DOC.querySelector('script[src*="word-course.js"]'); return s ? s.getAttribute("src").replace(/js\/word-course\.js.*$/, "images/word-pics/") : ""; }());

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

  ICON.paint = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h13v6H4zM17 6h3v7h-9v3M9 16h4v5H9z"/></svg>';
  ICON.clear = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17L9 4l4 9M5 13h6M13 20l-3-3 7-7 4 4-6 6z"/></svg>';

  var lineIcon = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  ICON.line = lineIcon("M11 6h10M11 12h10M11 18h10M5 5v14M2.5 7.5L5 5l2.5 2.5M2.5 16.5L5 19l2.5-2.5");
  ICON.out = lineIcon("M4 5h16M12 10h8M12 14h8M4 19h16M8 9l-4 3 4 3");
  ICON.in = lineIcon("M4 5h16M12 10h8M12 14h8M4 19h16M4 9l4 3-4 3");
  ICON.bullet = lineIcon("M9 6h12M9 12h12M9 18h12M4 6h.01M4 12h.01M4 18h.01").replace("<path", '<path stroke-width="1.8"').replace("</svg>", '<path stroke-width="4" d="M4 6h.01M4 12h.01M4 18h.01"/></svg>');
  ICON.number = lineIcon("M10 6h11M10 12h11M10 18h11M3.5 5l1.5-1v5M3.5 14.5c0-2 3-1.6 3 0 0 1.2-3 2.2-3 3.5h3.2");

  ICON.nav = lineIcon("M4 4h16v16H4zM10 4v16M5.8 8h2.4M5.8 11.5h2.4M5.8 15h2.4");

  // --- Reading the page: every browser keeps typed text a little differently, so positions are worked out from the text itself
  function isBreak(n) { return n.nodeType === 1 && n.nodeName === "BR"; }
  function isPic(n) { return n.nodeType === 1 && (n.hasAttribute("data-pic") || n.hasAttribute("data-brk")); }   // a picture or a page break: one character that cannot be typed in
  function lenOf(n) {
    if (n.nodeType === 3) { return n.data.replace(/[\u200b\ufeff]/g, "").length; }
    if (isPic(n)) { return 1; }
    if (isBreak(n)) { return n.hasAttribute("data-lb") ? 1 : 0; }
    var t = 0;
    for (var c = n.firstChild; c; c = c.nextSibling) { t += lenOf(c); }
    return t;
  }
  function readNode(n) {
    if (n.nodeType === 3) { return clean(n.data); }
    if (isPic(n)) { return n.hasAttribute("data-brk") ? n.getAttribute("data-brk") || BRK : PIC; }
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
      if (isPic(n)) { if (n.contains(node)) { return true; } total += 1; return false; }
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
      if (isBreak(n) || isPic(n)) {
        if (isPic(n) || n.hasAttribute("data-lb")) {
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
    var paras = copy(start), saved = null, undo = [], redo = [], jobs = {}, sel = { a: 0, b: 0 }, marks = !!cfg.marks, lastKind = "", composing = false, before = null;
    var pend = null, copied = null, paintWait = false;   // pend: the look for the next typing, when a Font button is clicked with nothing selected
    var android = /Android/i.test(navigator.userAgent);
    var has = function (t) { return (cfg.tools || []).indexOf(t) >= 0; }, hits = [], hit = null, ignored = {}, spells = !!(cfg.spell || cfg.grammar);
    var tableAny = ["table", "rows", "width", "merge", "design"].some(has) || start.some(function (p) { return p.c; });
    var tabKey = has("indent") || has("tab") || has("list") || tableAny || !!MORE && (has("tabs") || has("bullets")), leaving = false;   // the Tab key works on the page, until Esc is pressed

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
    var env = MORE ? moreEnv() : null;
    var navBtn = null, fontBar = fontButtons(), boxDone = null, picTools = pictureTools(), tabTools = tableTools(), pgTools = env && cfg.page && cfg.page.flow ? MORE.pageTools(env) : pageTools(), exTools = env ? MORE.tools(env) : null;   // boxDone: finishes an open Alt Text box when the learner clicks Submit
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
    page.setAttribute("aria-label", "Word page. Click here and type." + (tabKey ? " To leave the page, press Escape, then Tab." : ""));
    page.setAttribute("spellcheck", "false");
    page.setAttribute("autocorrect", "off");
    page.setAttribute("autocomplete", "off");
    page.setAttribute("autocapitalize", "off");
    page.setAttribute("translate", "no");
    page.setAttribute("data-gramm", "false");   // Grammarly would change the page
    desk.appendChild(pgTools.any ? pgTools.paper(page) : page);
    if (picTools.bar) { picTools.listen(); }
    if (tableAny) { tabTools.listen(); }
    var bar = elx("div", "wd-statusbar"), wordsEl = elx("span", null, "");
    var pageEl = elx("span", null, "Page 1 of 1");
    bar.appendChild(pageEl);
    bar.appendChild(wordsEl);
    var navBox = elx("nav", "wd-nav"), main = has("nav") ? elx("div", "wd-main") : desk;   // the Navigation pane sits beside the page (above it on phones)
    if (has("nav")) { navBox.setAttribute("aria-label", "Navigation pane"); navBox.hidden = !cfg.navopen; main.appendChild(navBox); main.appendChild(desk); }
    if (picTools.bar) { desk.appendChild(picTools.frame); }
    [titleBar, ribbon, exTools && exTools.bar, picTools.bar, tabTools.bar, pgTools.bar, saveBox, toolBox, pgTools.strip, main, bar].filter(Boolean).forEach(function (x) { app.appendChild(x); });
    if (web) { root.appendChild(web); }
    root.appendChild(app);

    // Touch screens: phone keyboards have no Delete key and no arrow keys
    var keys = elx("div", "wd-keys");
    keys.setAttribute("role", "group");
    keys.setAttribute("aria-label", "Keys");
    [["\u25c0", "Move left", function () { move(charBefore(text(), sel.a !== sel.b ? sel.a + 1 : sel.a)); }],
      ["\u25b6", "Move right", function () { move(charAfter(text(), sel.a !== sel.b ? sel.b - 1 : sel.b)); }],
      ["Backspace", "Backspace", function () { erase("back"); }], ["Delete", "Delete", function () { erase("fwd"); }]].concat(!has("select") ? [] : [
        ["Select word", "Select word", pickWord], ["Select paragraph", "Select paragraph", pickPara]]).concat(!tabKey ? [] : [
          ["Tab", "Tab", function () { tabPress(false); }], ["Shift + Tab", "Shift + Tab", function () { tabPress(true); }]]).forEach(function (d) {
      var b = elx("button", "wd-key", d[0]);
      b.type = "button";
      b.setAttribute("aria-label", d[1]);
      b.addEventListener("mousedown", function (e) { e.preventDefault(); });
      b.addEventListener("click", function () { if (composing) { finish(); } d[2](); });
      keys.appendChild(b);
    });
    root.appendChild(keys);
    if (!o.noHelp) {
      root.appendChild(elx("p", "wd-keynote", "Click or tap the page, then type." + (start.some(function (p) { return p.k; }) ? " Text with a grey background is locked." : "") + (tabKey ? " Leaving with the keyboard? Press Esc, then Tab." : "")));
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
    var picQueue = [];
    function picHtml(o) {
      if (MORE) { return MORE.picHtml(o); }
      var s = picStyle(o), alt = (o.deco ? "" : o.alt || PICS[o.name][0] + " (this picture has no alt text)").replace(/[<>]/g, " ").replace(/&/g, "&amp;").replace(/"/g, "&quot;");
      return '<span class="wd-pic wd-pic-' + o.wrap + '" data-pic="' + o.name + '" contenteditable="false" style="' + s[0] + '"><img src="' + PIC_DIR + o.name + '.svg" alt="' + alt + '" draggable="false" style="' + s[1] + '"></span>';
    }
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
      return h === "" || /[\u000b\ufffc\f]$/.test(t) ? h + "<br>" : h;
    }
    function tocHtml(t) {   // a line of the contents list: the tab is drawn as a row of dots
      var k = t.lastIndexOf("\t");
      return k < 0 ? lineHtml(t, null) : '<span class="wd-toc-t">' + escHtml(t.slice(0, k)) + '</span><span class="wd-toc-dots">\t</span><span>' + escHtml(t.slice(k + 1)) + "</span>";
    }
    function bitHtml(bit) { if (bit.indexOf(BRK) >= 0) { return bit.split(BRK).map(bitHtml).join('<span class="wd-brk" data-brk="" contenteditable="false"></span>'); } return picTools.bar ? wordHtml(bit).replace(/\ufffc/g, function () { var o = picQueue.shift(); return o ? picHtml(o) : ""; }) : wordHtml(bit); }
    function wordHtml(bit) { return MORE ? (MORE.hyphens && env ? MORE.hyphens(env, marks ? escHtml(bit).replace(/ /g, '<span class="wd-sp"> </span>') : escHtml(bit)) : marks ? escHtml(bit).replace(/ /g, '<span class="wd-sp"> </span>') : escHtml(bit)).replace(/\t/g, '<span class="wd-tabx' + (marks ? " wd-tab" : "") + '">\t</span>') : marks ? escHtml(bit).replace(/ /g, '<span class="wd-sp"> </span>').replace(/\t/g, '<span class="wd-tab">\t</span>') : escHtml(bit); }
    function paint() {   // the classes for each paragraph: looks, spelling marks and found words. null where there are none
      var all = paras.map(function (p) { return p.m ? unpack(p).map(lookClass) : null; });
      var add = function (h, cls) {
        var f = find(paras, h.a), list = all[f.i] || (all[f.i] = paras[f.i].t.split("").map(function () { return ""; }));
        for (var k = f.o; k < f.o + h.b - h.a; k++) { list[k] = (list[k] ? list[k] + " " : "") + cls; }
      };
      if (spells) { slips().forEach(function (h) { add(h, h.grammar ? "wd-err wd-err-g" : "wd-err"); }); }
      if (env && MORE.marksOn) { MORE.marksOn(env, paras, add); }   // js/word-expert.js: words in the wrong language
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
      fontBar.show();
      picTools.show();
      tabTools.show();
      pgTools.show();
      if (exTools) { exTools.show(); }
    }
    function showCount() {
      var n = countWords(paras), some = has("select") && sel.a !== sel.b ? countWords([{ t: spans(sel.a, sel.b).map(function (x) { return text().slice(x.a, x.b); }).join(" ") }]) : 0;
      wordsEl.textContent = (some ? some + " of " : "") + n + (n === 1 ? " word" : " words");
    }
    function drawPage() {
      var cl = paint(), list = listMarks(paras);
      var grid = tableStyles(paras);
      picQueue = pictures(paras).map(function (x) { return x.pic; });
      paras.forEach(function (p, i) {
        var node = page.childNodes[i], want = MORE && MORE.isBreak(p) ? MORE.breakHtml(p) : (isToc(p) || MORE && MORE.dotted && MORE.dotted(p)) && p.t.indexOf("\t") >= 0 ? tocHtml(p.t) : lineHtml(p.t, cl[i]), cls = "wd-p" + (isBrk(p) ? " wd-brkline" : "") + (p.k ? " is-locked" : "") + (p.t === "" ? " is-empty" : "") + paraClass(p.f) + (list[i] && list[i + 1] ? " wd-tight" : "") + (p.c ? cellClass(p) : "");
        if (!node || node.nodeName !== "P") {
          var fresh = elx("p");
          if (node) { page.replaceChild(fresh, node); } else { page.appendChild(fresh); }
          node = fresh;
        }
        if (node.innerHTML !== want) { node.innerHTML = want; }
        if (node.className !== cls) { node.className = cls; }
        if ((node.getAttribute("data-mark") || "") !== list[i]) { if (list[i]) { node.setAttribute("data-mark", list[i]); } else { node.removeAttribute("data-mark"); } }
        var css = MORE ? MORE.paraCss(p, i, paras, grid.css[i], pgTools.any) : grid.css[i] + pgTools.top(i);
        if ((node.getAttribute("style") || "") !== css) { if (css) { node.setAttribute("style", css); } else { node.removeAttribute("style"); } }
      });
      page.classList.toggle("has-table", grid.any);
      page.style.minWidth = grid.any && !pgTools.any ? grid.min : "";   // on paper with pages, a table is as wide as the text
      while (page.childNodes.length > paras.length) { page.removeChild(page.lastChild); }
    }
    function drawTitle() {
      if (env && MORE.title(env, fileName, saveState)) { return; }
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
      if ((has("nav") || pgTools.any) && !root.closest(".hc-full")) {   // this page scrolls inside its own box
        var dr = desk.getBoundingClientRect(), dd = r.bottom > dr.bottom - 12 ? r.bottom - dr.bottom + 36 : r.top < dr.top + 4 ? r.top - dr.top - 20 : 0;
        if (dd) { dd = -desk.scrollTop + (desk.scrollTop += dd, desk.scrollTop); r = { top: r.top - dd, bottom: r.bottom - dd }; }
      }
      var vv = window.visualViewport, low = vv ? vv.offsetTop + vv.height : window.innerHeight, high = (vv ? vv.offsetTop : 0) + 80;
      var d = r.bottom > low - 24 ? r.bottom - low + 48 : r.top < high ? r.top - high : 0;
      if (d && root.closest(".hc-full")) { desk.scrollTop += d; } else if (d) { window.scrollBy({ top: d, behavior: "instant" }); }
    }
    function move(pos) { pend = null; sel = { a: pos, b: pos }; lastKind = ""; if (!focused()) { page.focus({ preventScroll: true }); } showSel(); follow(); }

    // --- Changing the document. Every change goes through change(), which keeps the old version for Undo
    function changed() {
      if (paras[paras.length - 1].c) { paras.push(para("")); }   // there is always a line under a table
      if (saved && isCloud(saved.folder)) { saved.text = text(); }   // AutoSave
      draw();
      if (o.onChange) { o.onChange(writeEdits(paras, saved, start, startSaved(cfg), jobs)); }
    }
    function change(a, b, put, kind, looks, fs) {
      var z = a === sel.a && b === sel.b ? block() : null;
      if (z) { return emptyCells(z, put); }   // typing or Delete with several cells selected
      if (!looks) { put = clean(put).replace(/\ufffc/g, ""); }   // a picture always comes with its look
      if (pend !== null && !looks && put && kind === "type" && a === b) { looks = clean(put).split("").map(function () { return pend; }); }   // Bold was switched on for new typing
      if (kind !== "type" || put) { pend = null; }
      var tr = env && MORE.tracked ? MORE.tracked(env, a, b, clean(put), looks, kind) : null;   // js/word-advanced.js: Track Changes and protected forms
      if (tr && tr.no) { say(tr.no, true); return false; }
      var next = tr ? tr.paras : replace(paras, a, b, put, looks, fs), at0 = find(paras, a), head = paras[at0.i];
      if (next && put === "\n" && a === b && styleOf(head) !== "normal" && !head.c && at0.o === head.t.length) {   // Enter at the end of a heading: Normal text comes next, as in Word
        next[at0.i + 1] = withPara({ t: "", k: false }, styleDef(paras, "normal").f);
        if (MORE && MORE.nextStyle) { MORE.nextStyle(paras, head, next[at0.i + 1]); }
      }
      if (next) { withStyles(next, paras.styles); }
      if (next && put.indexOf(BRK) >= 0) { next.forEach(function (p) { if (p.t === BRK) { delete p.f; delete p.m; } }); }   // a page break has no style of its own
      if (!next) {
        say("That text is part of the question, so it is locked. Type above it or below it: press Enter to start a new paragraph.", true);
        return false;
      }
      if (same(next, paras)) { if (tr) { sel = { a: tr.at, b: tr.at }; } return true; }
      // Undo takes back one word at a time, or one run of Backspace or Delete
      var old = text(), join = kind && kind === lastKind && sel.a === a && !redo.length && undo.length &&
        !(kind === "type" && /\S/.test(put) && /[\s\u000b]$/.test(old.slice(0, a)));
      if (kind === "back" && kind === lastKind && sel.a === b) { join = undo.length > 0; }
      if (!join) { undo.push({ p: paras, a: sel.a, b: sel.b }); if (undo.length > UNDO_MAX) { undo.shift(); } }
      redo = [];
      paras = next;
      var at = tr ? tr.at : a + clean(put).length;
      sel = { a: at, b: at };
      lastKind = kind || "";
      if (status.classList.contains("ce-bad")) { say(""); }
      changed();
      return true;
    }
    function edit(a, b, put, kind, looks, fs) { var ok = change(a, b, put, kind, looks, fs); draw(); showSel(); follow(); return ok; }
    function erase(how) {
      var t = text(), a = sel.a, b = sel.b;
      if (a === b && how === "back" && paraBack()) { return; }
      if (a !== b && how === "back" && tabTools.backspace()) { return; }
      if (pgTools.any && pgTools.erase(how)) { return; }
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
      pend = null;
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
      if (ok && env && MORE.tracked && jobs.track) { before = null; if (readPage(page) !== text()) { composing = false; draw(); showSel(); } return; }   // a deleted letter stays on the page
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
      if (/^insert(Text|Paragraph|LineBreak)$/.test(type) && readSel() && picTools.at()) { picTools.leave(); }   // typing goes after a selected picture, not in place of it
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
      if (type === "insertText" || type === "insertReplacementText") { edit(sel.a, sel.b, put || "", type === "insertText" ? "type" : ""); if (put === " ") { autoList(); } }
      else if (type === "insertFromPaste") { paste(put || "", textOnly); textOnly = false; }
      else if (type === "insertParagraph") {   // the new paragraph goes on with the same look, as in Word
        if (listEnd() || tabTools.enterAbove()) { return; }
        var on = lookHere(), was = styleOf(herePara());
        if (edit(sel.a, sel.b, "\n", "") && fontBar.any && was === "normal" && find(paras, sel.a).o === paras[find(paras, sel.a).i].t.length) { pend = on; fontBar.show(); }
      }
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
      var was = text();
      readBack();
      if (!composing) { draw(); showSel(); if (text() !== was) { autoList(); } }
      follow();
    });
    page.addEventListener("keydown", function (e) {
      if (e.isComposing || e.keyCode === 229) { return; }
      var ctrl = (MAC ? e.metaKey : e.ctrlKey) && !e.altKey, k = (e.key || "").toLowerCase();
      textOnly = false;
      if (has("find") && k === "h" && e.ctrlKey && !e.altKey) { e.preventDefault(); openFind(); return; }   // Ctrl + H on a Mac too
      if (spells && k === "f7") { e.preventDefault(); spellNext(sel.a, true); return; }
      if (has("break") && k === "enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); pgTools.addBreak(); return; }
      if (fontBar.key(e, k)) { e.preventDefault(); return; }
      if (/^arrow/.test(k) && tableAny && !e.ctrlKey && !e.altKey && !e.metaKey && tabTools.arrow(k.slice(5), e.shiftKey)) { e.preventDefault(); return; }
      if (tabKey && k === "tab" && !e.ctrlKey && !e.altKey && !e.metaKey && !leaving) { e.preventDefault(); tabPress(e.shiftKey); return; }
      if (k !== "shift") { leaving = k === "escape"; if (leaving && tabKey) { say("Press Tab to leave the page."); } }
      if (!ctrl) { if (/^(arrow|home|end|page)/.test(k)) { lastKind = ""; pend = null; } return; }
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
      var fi = find(paras, sel.a), whole = fi.o === 0;   // whole paragraphs take their paragraph formats and styles with them
      var z = block();
      if (z) {   // cells: tabs between the cells and a new line for each row, as when Word's cells are pasted into other programs
        bit = ""; looks = [];
        z.list.forEach(function (x, n) { var gap = !n ? "" : z.list[n - 1].r === x.r ? "\t" : "\n"; bit += gap + x.p.t; looks = looks.concat(gap ? [""] : [], unpack(x.p)); });
        CLIP = { text: bit.replace(/\u000b/g, "\n").replace(/\ufffc/g, "[picture]"), raw: bit, looks: looks, fs: null, smart: false };
        return;
      }
      CLIP = { text: bit.replace(/\u000b/g, "\n").replace(/\ufffc/g, "[picture]"), raw: bit, looks: looks, fs: whole ? paras.slice(fi.i, fi.i + bit.split("\n").length - 1).map(function (p) { return p.f || ""; }) : null,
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
      if (plain) { put = put.replace(/\ufffc/g, ""); var side =  f.o ? unpack(paras[f.i])[f.o - 1] : ""; looks = put.split("").map(function () { return side; }); }   // the look of the text before it
      if (!put) { return; }
      if (mine && CLIP.smart) {   // a space between words that would touch
        if (isLetter(t.charAt(a - 1)) || /[.,!?;:]/.test(t.charAt(a - 1))) { put = " " + put; looks = looks && [looks[0] && plain ? looks[0] : ""].concat(looks); }
        if (isLetter(t.charAt(b))) { put += " "; looks = looks && looks.concat([""]); }
      }
      if (edit(a, b, put, "", looks || undefined, mine && !plain && put === CLIP.raw ? CLIP.fs : null) && has("clip")) { say(plain ? "Pasted the words only." : "Pasted."); }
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
      fontBar.show();
    }
    function pickWord() {
      var t = text(), a = sel.a, b = sel.a;
      if (!isLetter(t.charAt(a)) && !isLetter(t.charAt(a - 1))) { say("Tap a word first, then Select word.", true); return; }
      while (isLetter(t.charAt(a - 1))) { a--; }
      while (isLetter(t.charAt(b))) { b++; }
      pick(a, b);
      fontBar.paintNow();
    }
    function pickPara() {   // from the start of the paragraph to its end, with its paragraph mark
      var t = text(), a = sel.a, b = sel.b > sel.a && t.charAt(sel.b - 1) === "\n" ? sel.b - 1 : sel.b;
      a = t.lastIndexOf("\n", a - 1) + 1;
      if (sel.a === 0) { a = 0; }
      b = t.indexOf("\n", b);
      if (b >= 0 && paras[find(paras, a).i].c) { pick(a, Math.max(a, b)); return; }   // only this cell
      pick(a, b < 0 ? t.length : b + 1);
      if (!paintWait) { fontBar.paintNow(); }
    }
    page.addEventListener("dblclick", function () {   // some browsers take the space after the word too
      if (!readSel()) { return; }
      var bit = text().slice(sel.a, sel.b);
      if (/\S\s+$/.test(bit)) { pick(sel.a, sel.a + bit.replace(/\s+$/, "").length); }
    });
    page.addEventListener("click", function (e) {
      if (e.detail === 3 && readSel()) { pickPara(); }
    });
    page.addEventListener("mousedown", function (e) {   // a drag that starts on selected text makes a new selection. Browsers would try to move the text
      if (e.button || e.detail > 1 || e.shiftKey || !focused() || window.getSelection().isCollapsed) { return; }
      window.getSelection().collapse(page, 0);
    });
    page.addEventListener("mousedown", function (e) {   // a click in the left margin selects the line beside it, as in Word
      if (e.button || e.detail > 1 || !has("select") || !window.getSelection().modify) { return; }
      var line = Array.prototype.filter.call(page.childNodes, function (p) { var r = p.getBoundingClientRect(); return e.clientY >= r.top && e.clientY <= r.bottom; }).sort(function (p, q) { return p.getBoundingClientRect().left - q.getBoundingClientRect().left; })[0];
      if (!line || e.clientX >= line.getBoundingClientRect().left - 2) { return; }
      var x = line.getBoundingClientRect().left + 3, c = DOC.caretPositionFromPoint ? DOC.caretPositionFromPoint(x, e.clientY) : null;
      var g = !c && DOC.caretRangeFromPoint ? DOC.caretRangeFromPoint(x, e.clientY) : null, node = c ? c.offsetNode : g && g.startContainer, off = c ? c.offset : g && g.startOffset;
      if (!node || !page.contains(node)) { return; }
      e.preventDefault();
      page.focus({ preventScroll: true });
      if (tabTools.pickRow(Array.prototype.indexOf.call(page.childNodes, line))) { return; }
      var s = window.getSelection();
      s.collapse(node, off);
      s.modify("move", "backward", "lineboundary");
      s.modify("extend", "forward", "lineboundary");
      readSel();
      lastKind = "";
      showCount();
    });

    // --- The Font buttons (Section 3). A click changes the look of the selected text, or of the word the cursor is in; anywhere else it waits for the next typing
    function lookHere() {   // the look at the cursor, or of the first selected character
      if (pend !== null) { return pend; }
      var f = find(paras, sel.a), l = unpack(paras[f.i]);
      if (sel.a !== sel.b && l[f.o] === undefined && paras[f.i + 1]) { return unpack(paras[f.i + 1])[0] || ""; }
      if (!l.length) { return styleDef(paras, styleOf(paras[f.i])).l; }
      var got = (sel.a !== sel.b ? l[f.o] : l[f.o - 1] !== undefined ? l[f.o - 1] : l[f.o]) || "";
      return MORE && sel.a === sel.b ? MORE.typed(got, l[f.o]) : got;
    }
    function block() { return tableAny ? blockOf(paras, sel) : null; }   // the selected cells, when there are two or more
    function spans(a, b) {   // the text a button works on: from a to b, or the selected cells one by one
      var z = a === sel.a && b === sel.b ? block() : null;
      return z ? z.list.map(function (x) { var p = placeOfCell(paras, x); return { a: p, b: p + x.p.t.length }; }) : [{ a: a, b: b }];
    }
    function reshapeAll(r, fn) { return spans(r.a, r.b).reduce(function (l, x) { return reshape(l, x.a, x.b, fn); }, paras); }
    function emptyCells(z, put) {   // the words go from all the selected cells, and new words go in the first one
      put = clean(put).replace(/\ufffc/g, "").replace(/\n/g, "\u000b");
      var list = spans(sel.a, sel.b), next = paras, at = list[0].a;
      for (var i = list.length - 1; i >= 0; i--) { next = replace(next, list[i].a, list[i].b, i ? "" : put); }
      swapKeep(next);
      sel = { a: at + put.length, b: at + put.length };
      lastKind = put ? "type" : "";   // the rest of the word is the same step for Undo
      draw();
      return true;
    }
    function looksIn(a, b) {
      if (a === sel.a && b === sel.b && block()) { return spans(a, b).reduce(function (l, x) { return l.concat(looksIn1(x.a, x.b)); }, []); }
      return looksIn1(a, b);
    }
    function looksIn1(a, b) {   // the looks of the selected letters (spaces count only if there is nothing else)
      var all = [], solid = [], base = 0;
      paras.forEach(function (p) {
        unpack(p).forEach(function (l, n) { if (base + n >= a && base + n < b && !p.k) { all.push(l); if (/\S/.test(p.t.charAt(n))) { solid.push(l); } } });
        base += p.t.length + 1;
      });
      return solid.length ? solid : all;
    }
    function reach() {   // what a button works on: the selection, or the whole word around the cursor
      var t = text(), a = sel.a, b = sel.b;
      if (a !== b) { return { a: a, b: b }; }
      if (!isLetter(t.charAt(a)) || !isLetter(t.charAt(a - 1))) { return null; }
      while (isLetter(t.charAt(a - 1))) { a--; }
      while (isLetter(t.charAt(b))) { b++; }
      return { a: a, b: b };
    }
    function swapKeep(next) {   // one step for Undo, and the same text stays selected
      if (!next.styled) { withStyles(next, paras.styles); }
      delete next.styled;
      if (same(next, paras)) { return false; }
      var keep = sel;
      undo.push({ p: paras, a: sel.a, b: sel.b });
      if (undo.length > UNDO_MAX) { undo.shift(); }
      redo = [];
      paras = next;
      sel = keep;
      lastKind = "";
      pend = null;
      changed();
      return true;
    }
    function ready() {   // before every button: the cursor is where the page says, and the page has the focus
      if (composing) { finish(); }
      if (focused()) { readSel(); } else if (!(touchy() && picTools.at())) { page.focus({ preventScroll: true }); }   // no phone keyboard for a picture
      showSel();
    }
    function touchy() { return !!(window.matchMedia && window.matchMedia("(pointer: coarse)").matches); }
    function lockedOnly(r) { if (looksIn(r.a, r.b).length) { return false; } if (tableAny && !paras[find(paras, r.a).i].k) { say("Those cells are empty. Type in them first, then change how the words look.", true); return true; } say("That text is locked, so its look cannot change.", true); return true; }
    function applyLook(fn, done, later) {
      ready();
      var r = reach();
      if (!r) {
        if (later) { pend = tidy(fn(lookHere())); fontBar.show(); say(later); } else { say("Select some text first.", true); }
        return;
      }
      if (lockedOnly(r)) { return; }
      swapKeep(reshapeAll(r, fn));
      showSel();
      fontBar.show();
      say(done);
    }
    function toggle(key, value, name) {
      ready();
      var r = reach(), list = r ? looksIn(r.a, r.b) : [lookHere()], set = {};
      var on = !(list.length && list.every(function (l) { return readLook(l)[key] === value; }));
      set[key] = on ? value : key === "v" ? "" : false;
      applyLook(function (l) { return changeLook(l, set); }, name + (on ? " is on." : " is off."), name + (on ? " is on for the next words you type." : " is off for the next words you type."));
    }
    function setSize(n) { applyLook(function (l) { return changeLook(l, { s: n }); }, "The size is " + n + " pt.", "The next words you type will be " + n + " pt."); }
    function setCase(kind) {
      ready();
      var r = reach();
      if (!r) { say("Select some text first.", true); return; }
      if (lockedOnly(r)) { return; }
      kind = kind || nextCase(text().slice(r.a, r.b));
      swapKeep(spans(r.a, r.b).reduce(function (l, x) { return recase(l, x.a, x.b, kind); }, paras));
      showSel();
      say("The capital letters have changed.");
    }

    // --- The Paragraph buttons (Section 4). They change every paragraph the selection touches, or the one the cursor is in
    function herePara() { return paras[find(paras, sel.a).i]; }
    function touched() {   // the paragraphs a button works on. Empty ones are left out when there are others
      var list = [], z = block();
      if (z) { return z.list.map(function (x) { return x.p; }); }
      reform(paras, sel.a, sel.b, function (f, p) { list.push(p); return f; });
      var full = list.filter(function (p) { return p.t.trim() !== ""; });
      return full.length ? full : list;
    }
    function applyPara(fn, done) {
      ready();
      var list = touched();
      if (!list.length) { say("That text is locked, so it cannot change.", true); return; }
      var z = spans(sel.a, sel.b), from = Math.min(sel.a, z[0].a), to = Math.max(sel.b, z[z.length - 1].b);
      swapKeep(reform(paras, from, to, function (f, p, up) { return list.indexOf(p) >= 0 ? fn(f, p, up) : f; }));
      showSel();
      fontBar.show();
      say(done);
    }
    function setPara(set, done) { applyPara(function (f) { return changePara(f, set); }, done); }
    function allPara(key, value) { return touched().every(function (p) { return readPara(p.f)[key] === value; }); }
    function toggleAlign(k) {   // the same button again goes back to Align Left, as in Word
      ready();
      var to = k !== "left" && allPara("al", k) ? "left" : k;
      setPara({ al: to }, "The text is " + ALIGN[to][1] + ".");
    }
    function toggleList(kind) {
      ready();
      var off = touched().length > 0 && allPara("li", kind);
      setPara(off ? { li: "", lv: 0 } : { li: kind, in: 0, first: false }, off ? "The list is off." : kind === "bullet" ? "Bullets are on." : "Numbering is on.");
    }
    function shift(d, byTab) {   // Increase and Decrease Indent, Tab and Shift + Tab. In a list they change the level
      ready();
      var before0 = paras, note = "";
      applyPara(function (f, p, up) {
        var o = readPara(f), u = readPara(up);
        if (o.li) {
          var top = u.li ? Math.min(LEVELS - 1, u.lv + 1) : 0, to = Math.max(0, Math.min(top, o.lv + d));
          if (to === o.lv && !note) { note = d < 0 ? "This item is already in the main list." : u.li ? "This item cannot move further in." : "The first item stays in the main list. Move an item below it instead."; }
          return changePara(f, { lv: to });
        }
        if (byTab && d > 0 && !o.first && !o.in) { return changePara(f, { first: true }); }
        if (byTab && d < 0 && o.first) { return changePara(f, { first: false }); }
        return changePara(f, { in: Math.max(0, Math.min(8, o.in + d)) });
      }, "");
      var now = readPara(herePara().f);
      say(paras === before0 ? note : now.li ? (now.lv ? "The item is in a sub-list." : "The item is in the main list.") : now.first && byTab ? "The first line is indented." : now.in ? "The paragraph is indented." : "The indent has gone.");
    }
    function tabPress(back) {
      ready();
      if (tabTools.next(back)) { return; }
      var f = find(paras, sel.a), p = paras[f.i], o = readPara(p.f), many = touched().length > 1, first = f.o === 0 && sel.a === sel.b;
      if (many || back || first && (o.li || p.t !== "")) { shift(back ? -1 : 1, first && !many); return; }
      if (edit(sel.a, sel.b, "\t", "") && o.li) { say("That put a tab in the text. To start a sub-list, put the cursor at the start of the item first."); }
    }
    function paraBack() {   // Backspace at the start of a paragraph takes off its bullet or number, then its indent, before it joins the line above
      var f = find(paras, sel.a), p = paras[f.i], o = readPara(p.f);
      if (f.o || p.k || !(o.li || o.first || o.in)) { return false; }
      setPara(o.li ? { li: "", lv: 0 } : o.first ? { first: false } : { in: o.in - 1 }, o.li ? "The item is out of the list." : "The indent has changed.");
      return true;
    }
    function listEnd() {   // Enter on an empty list item: a sub-list item moves out, a main one ends the list
      var p = herePara(), o = readPara(p.f);
      if (p.t !== "" || p.k || !o.li || sel.a !== sel.b) { return false; }
      setPara(o.lv ? { lv: o.lv - 1 } : { li: "" }, o.lv ? "The item is back one level." : "The list has ended.");
      return true;
    }
    function autoList() {   // "* " or "1. " at the start of a paragraph starts a list. Undo brings the typed characters back
      if (!has("list") || sel.a !== sel.b) { return; }
      var f = find(paras, sel.a), p = paras[f.i], m = /^(\*|1\.) $/.exec(p.t.slice(0, f.o)), at = sel.a - f.o;
      if (!m || p.k || readPara(p.f).li) { return; }
      swapKeep(reform(replace(paras, at, sel.a, ""), at, at, function (x) { return changePara(x, { li: m[1] === "*" ? "bullet" : "number", in: 0, first: false }); }));
      sel = { a: at, b: at };
      showSel();
      fontBar.show();
      say(m[1] === "*" ? "A bulleted list has started." : "A numbered list has started.");
    }

    // --- The Styles buttons and the Navigation pane (Section 5)
    function setStyle(key) {
      ready();
      var list = touched();
      if (!list.length) { say("That text is locked, so its style cannot change.", true); return; }
      swapKeep(giveStyle(paras, list, key));
      showSel();
      fontBar.show();
      say(list.length > 1 ? list.length + " paragraphs now have the " + STYLES[key].name + " style." : "The paragraph has the " + STYLES[key].name + " style.");
    }
    function matchStyle(key) {   // Update to Match Selection: the style takes the look of the selected text, and that paragraph gets the style too
      ready();
      var p = herePara(), next = changeStyle(paras, key, { l: lookHere(), f: p.f || "" }), i = paras.indexOf(p), n;
      if (styleOf(p) !== key && !p.k) { next[i] = restyle(p, styleDef(paras, styleOf(p)), styleDef(next, key), key, true); }
      next.styled = true;   // it brings its own styles
      n = next.filter(function (q) { return styleOf(q) === key && q.t.trim(); }).length;
      if (!swapKeep(next)) { say(STYLES[key].name + " already looks like this. Change the look of one heading first, then try again."); return; }
      showSel();
      fontBar.show();
      say(STYLES[key].name + " has changed. " + (n === 1 ? "1 paragraph uses" : n + " paragraphs use") + " it.");
    }
    var navSeen = "";
    function toggleNav() { navBox.hidden = !navBox.hidden; navSeen = ""; showNav(); say(navBox.hidden ? "The Navigation pane is closed." : "The Navigation pane is open."); }
    function showNav() {
      if (!has("nav")) { return; }
      var list = headings(paras), at = find(paras, sel.a).i, now = -1, want;
      navBtn.setAttribute("aria-pressed", navBox.hidden ? "false" : "true");
      list.forEach(function (h, n) { if (h.i <= at) { now = n; } });
      want = JSON.stringify([list, now]);
      if (navBox.hidden || want === navSeen) { return; }
      navSeen = want;
      navBox.textContent = "";
      navBox.appendChild(elx("p", "wd-nav-title", "Navigation"));
      if (!list.length) { navBox.appendChild(elx("p", "wd-nav-none", "No headings yet. Text with the style Heading 1 or Heading 2 shows here.")); return; }
      var ul = elx("ul", "wd-nav-list");
      list.forEach(function (h, n) {
        var li = elx("li"), b = elx("button", "wd-nav-go wd-nav-" + h.level, h.t);
        b.type = "button";
        if (n === now) { b.setAttribute("aria-current", "true"); }
        b.addEventListener("mousedown", function (e) { e.preventDefault(); });
        b.addEventListener("click", function () { goTo(h); });
        li.appendChild(b);
        ul.appendChild(li);
      });
      navBox.appendChild(ul);
      var cur = ul.querySelector("[aria-current]"), box = navBox.getBoundingClientRect(), c = cur && cur.getBoundingClientRect();   // the current heading stays in view in a long list
      if (c && (c.top < box.top || c.bottom > box.bottom)) { navBox.scrollTop += c.top - box.top - box.height / 2; }
    }
    function goTo(h) {   // the cursor goes to the heading, and the heading to the top of the page box. On touch screens the keyboard stays closed
      if (composing) { finish(); }
      var pos = 0, touch = window.matchMedia && window.matchMedia("(pointer: coarse)").matches, node = page.childNodes[h.i];
      paras.slice(0, h.i).forEach(function (p) { pos += p.t.length + 1; });
      pend = null;
      lastKind = "";
      if (!touch || focused()) { page.focus({ preventScroll: true }); }
      sel = { a: pos, b: pos };
      showSel();
      desk.scrollTop += node.getBoundingClientRect().top - desk.getBoundingClientRect().top - 12;
      showCount();
      fontBar.show();
      say("You are at " + h.t + ".");
    }

    // --- Pictures (Section 6). A picture is selected when the selection is just its one character. The frame with the handles lies over the page, not in it
    function pictureTools() {
      var any = ["pic", "size", "crop", "wrap", "alt", "caption"].some(has) || pictures(start).length > 0;
      if (!any) { return { bar: null, show: function () {}, at: function () { return null; } }; }
      var B = {}, open = "", cropping = false, busy = false, hBox = null, wBox = null;
      var tab = elx("div", "wd-ribbon wd-picbar"), frame = elx("div", "wd-frame"), ghost = elx("img", "wd-ghost"), win = elx("div", "wd-win"), bright = elx("img");
      tab.setAttribute("role", "group");
      tab.setAttribute("aria-label", "Picture Format");
      tab.appendChild(elx("span", "wd-picbar-name", "Picture Format"));
      tab.hidden = true;
      frame.hidden = true;
      frame.setAttribute("aria-hidden", "true");   // the Height, Width and Crop buttons do the same jobs without a mouse
      ghost.alt = bright.alt = "";
      win.appendChild(bright);
      frame.appendChild(ghost);
      frame.appendChild(win);
      ["nw", "n", "ne", "e", "se", "s", "sw", "w"].forEach(function (d) { var h = elx("span", "wd-h wd-h-" + d); h.addEventListener("pointerdown", function (e) { drag(e, d, h); }); frame.appendChild(h); });

      function at() {   // the selected picture, or null
        if (sel.b !== sel.a + 1) { return null; }
        var f = find(paras, sel.a), p = paras[f.i];
        return p.t.charAt(f.o) === PIC ? picIn(unpack(p)[f.o]) : null;
      }
      function node() { var n = pictures(paras).filter(function (x) { return x.pos < sel.a; }).length; return page.querySelectorAll("[data-pic]")[n] || null; }
      function leave() { cropping = false; sel = { a: sel.b, b: sel.b }; showSel(); }   // the cursor goes after the picture
      function choose(el) {   // a click or tap on a picture
        var x = pictures(paras)[Array.prototype.indexOf.call(page.querySelectorAll("[data-pic]"), el)];
        if (!x) { return; }
        if (composing) { finish(); }
        cropping = false;
        sel = { a: x.pos, b: x.pos + 1 };
        lastKind = "";
        pend = null;
        if (touchy()) { page.blur(); } else if (!focused()) { page.focus({ preventScroll: true }); }
        showSel();
        draw();
        say("The picture is selected: " + PICS[x.pic.name][0] + ".");
      }
      function set(fn, done) {   // changes the selected picture, as one step for Undo
        var o = at(), p = herePara();
        if (!o) { say("Click a picture first.", true); return false; }
        if (p.k) { say("That picture is locked, so it cannot change.", true); return false; }
        fn(o);
        swapKeep(reshape(paras, sel.a, sel.b, function (l) { return withPic(l, o); }));
        draw();
        showSel();
        if (done) { say(done); }
        return true;
      }
      function insert(name) {
        if (at()) { leave(); }
        var a = sel.a, look = withPic(withoutPic(lookHere()), newPic(name));
        if (!change(a, sel.b, PIC, "", [look])) { return; }
        sel = { a: a, b: a + 1 };
        lastKind = "";
        if (!touchy() && !focused()) { page.focus({ preventScroll: true }); }
        draw();
        showSel();
        var n = node();
        if (n) { n.scrollIntoView({ block: "nearest", behavior: "instant" }); }
        layout();
        say(PICS[name][0] + ": the picture is on your page, and it is selected.");
      }
      function setCrop(on) {
        cropping = on && !!at();
        layout();
        if (B.crop) { B.crop.setAttribute("aria-pressed", cropping ? "true" : "false"); }
      }
      function add(name, cls, label, title, fn, menu) {
        B[name] = ribbonButton(cls + (menu ? " wd-rb-menu" : ""), label, "", title, fn);
        if (menu) { B[name].setAttribute("aria-expanded", "false"); }
        return B[name];
      }
      function start1(name, title) {   // opens the box under the buttons. The same button closes it again
        if (open === name && !toolBox.hidden) { shutTool(!touchy()); return false; }
        if (composing) { finish(); }
        if (focused()) { readSel(); }
        setCrop(false);
        toolStart(title);
        open = name;
        if (B[name].hasAttribute("aria-expanded")) { B[name].setAttribute("aria-expanded", "true"); }
        return true;
      }
      function list(name, title, items, cls) {
        return function (e) {
          if (!start1(name, title)) { return; }
          var row = elx("div", "wd-menu " + cls);
          items().forEach(function (x) {
            var b = elx("button", "wd-opt");
            b.type = "button";
            if (x.pic) { var i = elx("img"); i.src = MORE ? MORE.picSrc(x.pic) : PIC_DIR + x.pic + ".svg"; i.alt = ""; b.appendChild(i); }
            b.appendChild(elx("span", null, x.label));
            if ("on" in x) { b.setAttribute("aria-pressed", x.on ? "true" : "false"); }
            b.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
            b.addEventListener("click", function () { shutTool(!touchy()); x.go(); });
            row.appendChild(b);
          });
          toolBox.appendChild(row);
          if (e.detail === 0) { (row.querySelector('[aria-pressed="true"]') || row.firstChild).focus({ preventScroll: true }); }
        };
      }
      if (has("pic")) { add("pic", "wd-rb-pic", "Pictures", "Insert a picture", list("pic", "Pictures", function () { return (cfg.pics || Object.keys(PICS)).map(function (k) { return { pic: k, label: PICS[k][0], go: function () { insert(k); } }; }); }, "wd-menu-pics"), true); }
      if (has("caption")) { add("caption", "wd-rb-caption", "Insert Caption", "Insert Caption", captionBox); }
      if (has("wrap")) {
        tab.appendChild(add("wrap", "wd-rb-wrap", "Wrap Text", "Wrap Text", list("wrap", "Wrap Text", function () {
          var o = at() || {};
          return Object.keys(WRAPS).map(function (k) { return { label: WRAPS[k], on: o.wrap === k, go: function () { set(function (p) { p.wrap = k; }, "Wrap Text: " + WRAPS[k] + "."); } }; });
        }, "wd-menu-wrap"), true));
      }
      if (has("crop")) {
        tab.appendChild(add("crop", "wd-rb-crop", "Crop", "Crop", function () {
          if (!at()) { return; }
          if (!toolBox.hidden) { shutTool(false); }
          setCrop(!cropping);
          say(cropping ? "Drag the black handles inwards. Then click Crop again, or press Esc." : "Cropping has finished. The hidden parts are still in the file.");
        }));
        B.crop.setAttribute("aria-pressed", "false");
      }
      if (has("alt")) { tab.appendChild(add("alt", "wd-rb-alt", "Alt Text", "Alt Text", altBox)); }
      if (has("size")) {
        var size = function (label, key, other) {
          var l = elx("label", "wd-cmbox"), i = elx("input");
          i.type = "number"; i.min = "1"; i.max = String(key === "w" ? PAGE_CM : TALL_CM); i.step = "0.1"; i.inputMode = "decimal";
          l.appendChild(elx("span", null, label));
          l.appendChild(i);
          l.appendChild(elx("span", null, "cm"));
          tab.appendChild(l);
          i.addEventListener("change", function () {   // the other side follows, as Lock aspect ratio is on in Word
            var v = Number(i.value);
            if (!(v >= 1)) { show(); say("Type a size of 1 cm or more.", true); return; }
            set(function (o) { var k = Math.min(v / o[key], PAGE_CM / o.w, TALL_CM / o.h); o[other] = o[other] * k; o[key] = o[key] * k; }, "The size has changed.");
            show();
          });
          i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); i.blur(); } });
          return i;
        };
        hBox = size("Height", "h", "w");
        wBox = size("Width", "w", "h");
      }
      if (has("size") || has("crop")) {
        tab.appendChild(add("reset", "wd-rb-reset", "Reset Picture & Size".replace("&", "&amp;"), "Reset Picture & Size", function () {
          setCrop(false);
          set(function (o) { var n = newPic(o.name); o.w = n.w; o.h = n.h; o.crop = n.crop; }, "The picture has its first size and shape again.");
        }));
      }

      function altBox() {
        var o = at();
        if (!o || !start1("alt", "Alt Text")) { return; }
        var l = elx("label", "wd-field wd-altfield"), t = elx("textarea"), d = elx("label", "wd-tick"), c = elx("input"), row = elx("p", "wd-savebox-buttons");
        l.appendChild(elx("span", null, "Describe the picture for someone who cannot see it"));
        t.rows = 2; t.maxLength = 250; t.value = o.alt;
        l.appendChild(t);
        c.type = "checkbox"; c.checked = o.deco;
        d.appendChild(c);
        d.appendChild(elx("span", null, "Mark as decorative"));
        t.disabled = c.checked;
        c.addEventListener("change", function () { t.disabled = c.checked; });
        [l, d, row].forEach(function (x) { toolBox.appendChild(x); });
        var spot = sel, keep = function () {
          sel = spot;
          set(function (p) { p.deco = c.checked; p.alt = c.checked ? "" : t.value.replace(/\s+/g, " ").trim(); }, c.checked ? "The picture is marked as decorative." : t.value.trim() ? "The alt text is saved with the picture." : "The picture has no alt text.");
        };
        toolButton(row, "Done", true, function () { boxDone = null; shutTool(false); keep(); if (!touchy()) { page.focus({ preventScroll: true }); showSel(); } });
        toolButton(row, "Cancel", false, function () { shutTool(!touchy()); });
        boxDone = function () { shutTool(false); keep(); };
        t.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); row.firstChild.click(); } });
        t.focus({ preventScroll: true });
      }
      function captionBox() {
        if (focused()) { readSel(); }
        var o = at(), i = find(paras, sel.a).i;
        if (!o) { say("Click a picture first, then click Insert Caption.", true); return; }
        if (isCaption(paras[i + 1])) { say("This picture has a caption already. Click in the caption to change it.", true); return; }
        if (o.wrap === "left" || o.wrap === "right") { say("A caption needs a line of its own. Choose In Line with Text or Top and Bottom first.", true); return; }
        if (!start1("caption", "Caption")) { return; }
        var l = elx("label", "wd-field"), wrap = elx("span", "wd-namewrap"), t = elx("input", "wd-caption-in"), row = elx("p", "wd-savebox-buttons"), n = captionNumber(paras, i);
        l.appendChild(elx("span", null, "Type the caption after the number"));
        t.type = "text"; t.maxLength = 120; t.autocomplete = "off"; t.spellcheck = false;
        wrap.appendChild(elx("span", "wd-ext", "Figure " + n));
        wrap.appendChild(t);
        l.appendChild(wrap);
        toolBox.appendChild(l);
        toolBox.appendChild(row);
        var spot = sel;
        toolButton(row, "OK", true, function () {
          shutTool(false);
          sel = spot;
          swapKeep(addCaption(paras, i, t.value.replace(/\s+/g, " ")));
          draw();
          if (!touchy()) { page.focus({ preventScroll: true }); showSel(); }
          say("The caption is under the picture: Figure " + n + ".");
        });
        toolButton(row, "Cancel", false, function () { shutTool(!touchy()); });
        toolBox.appendChild(row);
        t.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); row.firstChild.click(); } });
        t.focus({ preventScroll: true });
      }

      // The frame: a line round the picture and its handles. With Crop on, the whole picture shows faintly behind the part that stays
      var geo = null;   // {x, y: the top left corner of the whole picture on the desk, cm: pixels in a cm}
      function place(o) {
        var f = wholePic(o), px = function (e, x, y, w, h) { e.style.left = x + "px"; e.style.top = y + "px"; e.style.width = w + "px"; e.style.height = h + "px"; };
        px(frame, geo.x + o.crop[0] / 100 * f.w * geo.cm, geo.y + o.crop[1] / 100 * f.h * geo.cm, o.w * geo.cm, o.h * geo.cm);
        if (cropping) { [ghost, bright].forEach(function (e) { px(e, -o.crop[0] / 100 * f.w * geo.cm, -o.crop[1] / 100 * f.h * geo.cm, f.w * geo.cm, f.h * geo.cm); }); }
      }
      function measure(o, n) {
        var r = n.getBoundingClientRect(), d = desk.getBoundingClientRect(), f = wholePic(o), cm = r.width / o.w;
        geo = { cm: cm, x: r.left - d.left - desk.clientLeft + desk.scrollLeft - o.crop[0] / 100 * f.w * cm, y: r.top - d.top - desk.clientTop + desk.scrollTop - o.crop[1] / 100 * f.h * cm };
      }
      function layout() {
        var o = at(), n = o && node();
        frame.hidden = !n || !n.getBoundingClientRect().width;
        if (frame.hidden) { return; }
        frame.className = "wd-frame" + (cropping ? " is-crop" : has("size") && !herePara().k ? " is-size" : "");
        var file = MORE ? MORE.picSrc(o.name) : PIC_DIR + o.name + ".svg";
        if (cropping && ghost.getAttribute("src") !== file) { ghost.src = bright.src = file; }
        if (MORE && MORE.turned(o)) { MORE.frameTurned(frame, n, desk); return; }
        measure(o, n);
        place(o);
      }
      function drag(e, d, h) {
        var o = at(), n = node(), x0 = e.clientX, y0 = e.clientY;
        if (!o || !n || e.button || herePara().k) { return; }
        e.preventDefault();
        e.stopPropagation();
        measure(o, n);
        busy = true;
        try { h.setPointerCapture(e.pointerId); } catch (err) { /* an older browser: the drag still works over the handle */ }
        var w0 = o.w, h0 = o.h, c0 = o.crop.slice(), whole = wholePic(o), cm = geo.cm;
        function go(ev) {
          var dx = (ev.clientX - x0) / cm, dy = (ev.clientY - y0) / cm;
          if (cropping) {
            var lim = function (v, other) { return Math.max(0, Math.min(90 - other, v)); };
            if (/w/.test(d)) { o.crop[0] = lim(c0[0] + dx / whole.w * 100, c0[2]); }
            if (/e/.test(d)) { o.crop[2] = lim(c0[2] - dx / whole.w * 100, c0[0]); }
            if (/n/.test(d)) { o.crop[1] = lim(c0[1] + dy / whole.h * 100, c0[3]); }
            if (/s/.test(d)) { o.crop[3] = lim(c0[3] - dy / whole.h * 100, c0[1]); }
            o.w = whole.w * (1 - (o.crop[0] + o.crop[2]) / 100);
            o.h = whole.h * (1 - (o.crop[1] + o.crop[3]) / 100);
            place(o);
            return;
          }
          var kx = (/w/.test(d) ? -dx : dx) / w0, ky = (/n/.test(d) ? -dy : dy) / h0, k;
          if (d.length === 2) {   // a corner keeps the proportions
            k = 1 + (Math.abs(kx) > Math.abs(ky) ? kx : ky);
            k = Math.min(Math.max(k, 1 / w0, 1 / h0), PAGE_CM / w0, TALL_CM / h0);
            o.w = w0 * k;
            o.h = h0 * k;
          } else if (d === "e" || d === "w") { o.w = Math.min(PAGE_CM, Math.max(1, w0 * (1 + kx))); } else { o.h = Math.min(TALL_CM, Math.max(1, h0 * (1 + ky))); }
          n.style.setProperty("--w", o.w);
          n.style.setProperty("--h", o.h);
          measure(o, n);
          place(o);
        }
        function end(ev) {
          h.removeEventListener("pointermove", go);
          h.removeEventListener("pointerup", end);
          h.removeEventListener("pointercancel", end);
          busy = false;
          if (ev.type === "pointercancel") { draw(); return; }
          var was = at();
          set(function (p) { p.w = o.w; p.h = o.h; p.crop = o.crop; });
          var now = at();
          say(cropping ? "The faint part is hidden. Click Crop again, or press Esc, when you have finished." : isStretched(now) && !isStretched(was) ? "The picture is stretched: a side handle changes only one side." : "The picture is " + now.w + " cm wide and " + now.h + " cm high.");
        }
        h.addEventListener("pointermove", go);
        h.addEventListener("pointerup", end);
        h.addEventListener("pointercancel", end);
      }

      function show() {   // the tab shows only when a picture is selected, as in Word. The page stays where it is on the screen
        if (busy) { return; }
        var o = at();
        if (!o && cropping) { setCrop(false); }
        if (tab.children.length > 1 && tab.hidden === !!o) {
          var y = desk.getBoundingClientRect().top, d;
          tab.hidden = !o;
          d = desk.getBoundingClientRect().top - y;
          if (d && !root.closest(".hc-full") && (d < 0 || y - d > 80)) { window.scrollBy({ top: d, behavior: "instant" }); }
        }
        if (o && hBox) { if (DOC.activeElement !== hBox) { hBox.value = o.h; } if (DOC.activeElement !== wBox) { wBox.value = o.w; } }
        layout();
      }
      function listen() {
        var chosen = false;
        page.addEventListener("mousedown", function (e) {
          var el = e.target.closest && e.target.closest("[data-pic]");
          if (!el || e.button) { return; }
          e.preventDefault();
          e.stopImmediatePropagation();
          chosen = true;
          choose(el);
        });
        desk.addEventListener("click", function (e) { if (chosen) { chosen = false; e.stopImmediatePropagation(); } }, true);   // the frame came under the pointer, so this click is not one on the desk
        root.addEventListener("keydown", function (e) { if (cropping && (e.key === "Escape" || e.key === "Enter")) { e.preventDefault(); e.stopPropagation(); setCrop(false); say("Cropping has finished. The hidden parts are still in the file."); } }, true);
        DOC.addEventListener("mousedown", function (e) { if (cropping && !tab.contains(e.target) && !frame.contains(e.target)) { setCrop(false); } });
        window.addEventListener("resize", layout);
        if (window.ResizeObserver) { new ResizeObserver(function () { if (!busy) { layout(); } }).observe(page); }
      }
      return { bar: tab, frame: frame, show: show, at: at, set: set, choose: choose, leave: leave, listen: listen, closed: function () { if (open && B[open] && B[open].hasAttribute("aria-expanded")) { B[open].setAttribute("aria-expanded", "false"); } open = ""; } };
    }

    // --- Tables (Section 7). The buttons work on the cell the cursor is in, or on the selected cells
    function tableTools() {
      var none = { bar: null, show: function () {}, listen: function () {}, closed: function () {}, next: function () { return false; }, backspace: function () { return false; }, enterAbove: function () { return false; }, arrow: function () { return false; }, pickRow: function () { return false; } };
      if (!tableAny) { return none; }
      var B = {}, open = "", wBox = null, bars = elx("div", "wd-tabbars"), lay = tabRow("Table Layout"), des = tabRow("Table Design"), rule = elx("div", "wd-colrule");
      bars.hidden = true;
      rule.hidden = true;
      function tabRow(name) {
        var d = elx("div", "wd-ribbon wd-picbar");
        d.setAttribute("role", "group");
        d.setAttribute("aria-label", name);
        d.appendChild(elx("span", "wd-picbar-name", name));
        return d;
      }
      function add(row, name, label, title, fn) { B[name] = ribbonButton("wd-rb-" + name, label, "", title || label, fn); if (row) { row.appendChild(B[name]); } return B[name]; }
      function area() {   // the block a button works on, with a table that can be changed. null outside a table
        var i = find(paras, sel.a).i, z = block(), t, s;
        if (!paras[i].c) { return null; }
        t = tableAt(copy(paras), i);
        if (!z) { s = t.cells[i - t.at]; return blockIn(t, s, s); }
        return blockIn(t, t.cells.filter(function (x) { return x.r === z.list[0].r && x.c === z.list[0].c; })[0], t.cells.filter(function (x) { var e = z.list[z.list.length - 1]; return x.r === e.r && x.c === e.c; })[0]);
      }
      function put(z, spot) {   // the changed table goes back on the page, as one step for Undo. spot: {r, c} for the cursor, or nothing to keep the selection
        var t = z.t, old = tableAt(paras, find(paras, sel.a).i), list = t.cells.length ? tableParas(t) : [], next = copy(paras);
        next.splice.apply(next, [old.at, old.n].concat(list));
        if (!swapKeep(next)) { return; }
        if (spot) {
          var x = list.length && cellAt(t, Math.min(spot.r, t.rows - 1), Math.min(spot.c, t.w.length - 1)), pos = x ? placeOfCell(paras, x) : placeOfPara(paras, old.at);
          sel = { a: pos, b: pos };
        }
        draw();
        showSel();
        follow();
      }
      function act(fn) {   // fn(z): changes z.t and returns what to say, or [what to say, where the cursor goes]
        return function () {
          ready();
          var z = area(), res;
          if (!z) { say("Click in the table first.", true); return; }
          res = fn(z);
          if (!res) { return; }
          if (typeof res === "string") { put(z); say(res); } else { put(z, res[1]); say(res[0]); }
        };
      }
      function list(name, title, items) {   // choices in the box under the buttons
        return function (e) {
          if (open === name && !toolBox.hidden) { shutTool(!touchy()); return; }
          if (composing) { finish(); }
          if (focused()) { readSel(); }
          if (!area()) { say("Click in the table first.", true); return; }
          toolStart(title);
          open = name;
          B[name].setAttribute("aria-expanded", "true");
          var row = elx("div", "wd-menu");
          items.forEach(function (x) {
            var b = elx("button", "wd-opt"), dot;
            b.type = "button";
            if ("hex" in x) { dot = elx("span", "wd-dot"); dot.style.background = x.hex || "#ffffff"; b.appendChild(dot); }
            b.appendChild(elx("span", null, x.label));
            b.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
            b.addEventListener("click", function () { shutTool(true); x.go(); });
            row.appendChild(b);
          });
          toolBox.appendChild(row);
          if (e.detail === 0) { row.firstChild.focus({ preventScroll: true }); }
        };
      }
      function menu(row, name, label, title, items) { add(row, name, label, title, list(name, title, items)).classList.add("wd-rb-menu"); B[name].setAttribute("aria-expanded", "false"); }
      function choose(z) {   // selects a block of cells
        var one = z.list[0], end = z.list[z.list.length - 1], t = tables(paras).filter(function (x) { return x.cells.some(function (y) { return y.p === one.p; }); })[0];
        if (!t) { return; }
        pick(placeOfCell(paras, one), placeOfCell(paras, end) + end.p.t.length);
        draw();
      }
      function here() {   // {t, x}: the table and the cell the cursor is in, on the page as it is
        var i = find(paras, sel.a).i, t = tableAt(paras, i);
        return t ? { t: t, x: t.cells[i - t.at] } : null;
      }
      function pickLines(key) {
        return function () {
          ready();
          var h = here(), z = block() || h && blockIn(h.t, h.x, h.x), t = h && h.t;
          if (!z) { say("Click in the table first.", true); return; }
          var r1 = key === "r" ? z.r1 : 0, r2 = key === "r" ? z.r2 : t.rows - 1, c1 = key === "c" ? z.c1 : 0, c2 = key === "c" ? z.c2 : t.w.length - 1;
          choose(blockIn(t, cellAt(t, r1, c1), cellAt(t, r2, c2)));
          say(key === "r" ? "The row is selected." : key === "c" ? "The column is selected." : "The whole table is selected.");
        };
      }
      // Insert > Table: point at the squares, or type the numbers (phones and keyboards)
      function insertBox(e) {
        if (open === "table" && !toolBox.hidden) { shutTool(!touchy()); return; }
        if (composing) { finish(); }
        if (focused()) { readSel(); }
        if (paras[find(paras, sel.a).i].c) { say("The cursor is in a table. Click outside the table first.", true); return; }
        toolStart("Insert Table");
        open = "table";
        B.table.setAttribute("aria-expanded", "true");
        var name = elx("p", "wd-tgrid-name", "Point at the squares, then click."), grid = elx("div", "wd-tgrid"), row = elx("p", "wd-savebox-buttons"), num = function (label, most, v) {
          var l = elx("label", "wd-cmbox"), i = elx("input");
          i.type = "number"; i.min = "1"; i.max = String(most); i.value = String(v); i.inputMode = "numeric";
          l.appendChild(elx("span", null, label));
          l.appendChild(i);
          i.addEventListener("keydown", function (ev) { if (ev.key === "Enter") { ev.preventDefault(); ok.click(); } });
          row.appendChild(l);
          return i;
        };
        grid.setAttribute("aria-hidden", "true");   // the number boxes do the same job
        for (var k = 0; k < MAX_COLS * MAX_ROWS; k++) { grid.appendChild(elx("span", "wd-tsq")); }
        var at = function (ev) { var n = Array.prototype.indexOf.call(grid.children, ev.target); return n < 0 ? null : [n % MAX_COLS + 1, Math.floor(n / MAX_COLS) + 1]; };
        grid.addEventListener("mouseover", function (ev) {
          var x = at(ev);
          if (!x) { return; }
          Array.prototype.forEach.call(grid.children, function (q, n) { q.classList.toggle("is-on", n % MAX_COLS < x[0] && Math.floor(n / MAX_COLS) < x[1]); });
          name.textContent = x[0] + "x" + x[1] + " Table (" + plural(x[0], "column") + ", " + plural(x[1], "row") + ")";
        });
        grid.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
        grid.addEventListener("click", function (ev) { var x = at(ev); if (x) { insert(x[0], x[1]); } });
        toolBox.appendChild(name);
        toolBox.appendChild(grid);
        var cols = num("Number of columns", MAX_COLS, 3), rows = num("Number of rows", MAX_ROWS, 3);
        var ok = toolButton(row, "OK", true, function () {
          var c = Math.round(Number(cols.value)), n = Math.round(Number(rows.value));
          if (!(c >= 1 && c <= MAX_COLS && n >= 1 && n <= MAX_ROWS)) { say("On this page, a table can have 1 to " + MAX_COLS + " columns and 1 to " + MAX_ROWS + " rows.", true); return; }
          insert(c, n);
        });
        toolButton(row, "Cancel", false, function () { shutTool(!touchy()); });
        toolBox.appendChild(row);
        if (e.detail === 0) { cols.focus({ preventScroll: true }); cols.select(); }
      }
      function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
      function insert(c, n) {
        var res = putTable(paras, sel.b, newTable(c, n)), pos;
        shutTool(false);
        if (!res) { say("That text is locked. Click above it or below it first.", true); return; }
        swapKeep(res.paras);
        pos = placeOfPara(paras, res.at);
        page.focus({ preventScroll: true });
        sel = { a: pos, b: pos };
        draw();
        showSel();
        follow();
        say("The table has " + plural(c, "column") + " and " + plural(n, "row") + ". Type in the first cell, then press Tab.");
      }
      if (has("table")) { add(null, "table", "Table", "Insert a table", insertBox).classList.add("wd-rb-menu"); B.table.setAttribute("aria-expanded", "false"); }
      if (["rows", "width", "merge", "design"].some(has)) {
        menu(lay, "tselect", "Select", "Select", [{ label: "Select Column", go: pickLines("c") }, { label: "Select Row", go: pickLines("r") }, { label: "Select Table", go: pickLines("t") }].concat(!touchy() ? [] : [   // a phone has no easy way to drag across cells
          { label: "Add the cell on the right", go: function () { arrow("right", true, true); } }, { label: "Add the cell below", go: function () { arrow("down", true, true); } }]));
      }
      if (has("rows")) {
        menu(lay, "tdelete", "Delete", "Delete", [
          { label: "Delete Columns", go: act(function (z) { var n = z.c2 - z.c1 + 1; deleteLines(z.t, "c", z.c1, z.c2); return [n === 1 ? "The column is gone." : n + " columns are gone.", { r: z.r1, c: z.c1 }]; }) },
          { label: "Delete Rows", go: act(function (z) { var n = z.r2 - z.r1 + 1; deleteLines(z.t, "r", z.r1, z.r2); return [n === 1 ? "The row is gone." : n + " rows are gone.", { r: z.r1, c: z.c1 }]; }) },
          { label: "Delete Table", go: act(function (z) { z.t.cells = []; return ["The table is gone.", { r: 0, c: 0 }]; }) }]);
        var full = function (z, col) { if (col ? z.t.w.length < 10 : z.t.rows < 30) { return false; } say("The table is big enough for this page.", true); return true; };
        add(lay, "above", "Insert Above", "Insert a row above", act(function (z) { if (full(z)) { return null; } insertRow(z.t, z.r1, z.r1); return ["There is a new row above.", { r: z.r1, c: z.c1 }]; }));
        add(lay, "below", "Insert Below", "Insert a row below", act(function (z) { if (full(z)) { return null; } insertRow(z.t, z.r2 + 1, z.r2); return ["There is a new row below.", { r: z.r2 + 1, c: z.c1 }]; }));
        add(lay, "toleft", "Insert Left", "Insert a column to the left", act(function (z) { if (full(z, true)) { return null; } insertCol(z.t, z.c1, z.c1); return ["There is a new column on the left.", { r: z.r1, c: z.c1 }]; }));
        add(lay, "toright", "Insert Right", "Insert a column to the right", act(function (z) { if (full(z, true)) { return null; } insertCol(z.t, z.c2 + 1, z.c2); return ["There is a new column on the right.", { r: z.r1, c: z.c2 + 1 }]; }));
      }
      if (has("merge")) {
        add(lay, "merge", "Merge Cells", "Merge Cells", act(function (z) {
          if (z.list.length < 2) { say("Select two or more cells first. Drag across them, or hold Shift and press an arrow key.", true); return null; }
          var n = z.list.length, spot = { r: z.r1, c: z.c1 };
          mergeCells(z.t, z);
          return [n + " cells are now one cell.", spot];
        }));
        add(lay, "split", "Split Cells", "Split Cells", act(function (z) {
          var big = z.list.filter(function (x) { return x.rs > 1 || x.cs > 1; }), spot = { r: z.r1, c: z.c1 };
          if (!big.length) { say("On this page, Split Cells works on a cell that was merged.", true); return null; }
          big.forEach(function (x) { splitCell(z.t, x); });
          return ["The cell is split again.", spot];
        }));
      }
      if (has("width")) {
        var l = elx("label", "wd-cmbox"), unit = elx("span", null, "cm");
        wBox = elx("input");
        wBox.type = "number"; wBox.min = String(MIN_COL); wBox.max = String(PAGE_CM); wBox.step = "0.1"; wBox.inputMode = "decimal";
        [elx("span", null, "Width"), wBox, unit].forEach(function (x) { l.appendChild(x); });
        lay.appendChild(l);
        wBox.addEventListener("change", function () {
          var v = Number(wBox.value), z = area(), cols = [], got;
          if (!z) { return; }
          if (!(v >= MIN_COL)) { show(); say("Type a width of 1 cm or more.", true); return; }
          for (var c = z.c1; c <= z.c2; c++) { cols.push(c); }
          got = setWidth(z.t, cols, Math.round(v * 10) / 10);
          put(z);
          wBox.value = got;
          say(got < v - 0.05 ? "The column is " + got + " cm wide. There is no room for more: the page is " + PAGE_CM + " cm wide." : "The column is " + got + " cm wide.");
        });
        wBox.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); wBox.blur(); } });
        add(lay, "autofit", "AutoFit Contents", "AutoFit Contents", act(function (z) { autoFit(z.t); return "Each column is now as wide as its words need."; }));
      }
      if (has("design")) {
        add(des, "headrow", "Header Row", "Header Row", act(function (z) { z.t.head = !z.t.head; return z.t.head ? "Header Row is on: the top row is the header." : "Header Row is off."; }));
        menu(des, "shading", "Shading", "Shading", Object.keys(SHADES).map(function (k) {
          return { label: SHADES[k][0], hex: SHADES[k][1], go: act(function (z) { z.list.forEach(function (x) { x.sh = k; }); return k === "none" ? "The shading has gone." : "The shading is " + SHADES[k][0] + "."; }) };
        }));
        menu(des, "borders", "Borders", "Borders", [["No Border", "none"], ["All Borders", "all"], ["Outside Borders", "outside"]].map(function (x) {
          return { label: x[0], go: act(function (z) { setBorders(z.t, z, x[1]); return x[1] === "none" ? "The lines have gone. The dotted lines on the screen do not print." : x[0] + ": done."; }) };
        }));
      }
      [lay, des].forEach(function (x) { if (x.children.length > 1) { bars.appendChild(x); } });

      function show() {   // the tabs show only when the cursor is in a table, as in Word. The page stays where it is on the screen
        var h = here(), z = block(), on = h ? z ? z.list : [h.x] : [], y, d;
        if (bars.children.length && bars.hidden === !!h) {
          y = desk.getBoundingClientRect().top;
          bars.hidden = !h;
          d = desk.getBoundingClientRect().top - y;
          if (d && !root.closest(".hc-full") && (d < 0 || y - d > 80)) { window.scrollBy({ top: d, behavior: "instant" }); }
        }
        Array.prototype.forEach.call(page.childNodes, function (n, i) { if (n.classList && paras[i]) { n.classList.toggle("is-picked", !!z && on.some(function (x) { return x.p === paras[i]; })); } });
        page.classList.toggle("has-block", !!z);
        if (!h) { return; }
        if (wBox && DOC.activeElement !== wBox) { wBox.value = Math.round(h.t.w[z ? z.c1 : h.x.c] * 10) / 10; }
        if (B.headrow) { B.headrow.setAttribute("aria-pressed", h.t.head ? "true" : "false"); }
      }
      function next(back) {   // the Tab key: the next cell and its words, or a new row after the last cell
        var h = here(), k, x;
        if (!h) { return false; }
        k = h.t.cells.indexOf(h.x) + (back ? -1 : 1);
        if (k < 0) { say("This is the first cell."); return true; }
        if (k >= h.t.cells.length) {
          if (h.t.rows >= 30) { say("The table is big enough for this page.", true); return true; }
          var z = area();
          insertRow(z.t, z.t.rows, z.t.rows - 1);
          put(z, { r: z.t.rows - 1, c: 0 });
          say("There is a new row.");
          return true;
        }
        x = h.t.cells[k];
        pick(placeOfCell(paras, x), placeOfCell(paras, x) + x.p.t.length);
        follow();
        return true;
      }
      function backspace() {   // Backspace with the whole table selected takes the table away. Delete takes only the words
        var z = block();
        if (!z || z.list.length !== z.t.cells.length) { return false; }
        act(function (y) { y.t.cells = []; return ["The table is gone.", { r: 0, c: 0 }]; })();
        return true;
      }
      function enterAbove() {   // Enter at the start of a table at the top of the page makes a line above it, as in Word
        if (sel.a || sel.b || !paras[0].c) { return false; }
        swapKeep([para("")].concat(copy(paras)));
        sel = { a: 0, b: 0 };
        draw();
        showSel();
        say("There is a line above the table now.");
        return true;
      }
      function arrow(way, shift, one) {   // up and down go to the cell above or below. With Shift, the arrow keys select more cells or fewer
        if (one) { ready(); } else { readSel(); }
        var h = here(), z = block(), t = h && h.t, d = way === "up" || way === "left" ? -1 : 1, up = way === "up" || way === "down", box, y, x, pos;
        if (!h || !shift && (!up || z)) { return false; }
        if (shift) {
          if (!z && !up && !one) { return false; }   // letters in one cell
          z = z || blockIn(t, h.x, h.x);
          var a = up ? "r1" : "c1", b = up ? "r2" : "c2", most = up ? t.rows - 1 : t.w.length - 1;
          if (d > 0) { z[b] = Math.min(most, z[b] + 1); } else if (z[b] > z[a]) { z[b]--; } else { z[a] = Math.max(0, z[a] - 1); }
          choose(blockIn(t, cellAt(t, z.r1, z.c1), cellAt(t, z.r2, z.c2)));
          return true;
        }
        y = window.getSelection().rangeCount && window.getSelection().getRangeAt(0).getBoundingClientRect();
        box = page.childNodes[t.at + t.cells.indexOf(h.x)].getBoundingClientRect();
        if (y && y.height && (d > 0 ? box.bottom - y.bottom : y.top - box.top) > y.height) { return false; }   // there is another line in this cell
        x = d > 0 ? cellAt(t, h.x.r + h.x.rs, h.x.c) : h.x.r ? cellAt(t, h.x.r - 1, h.x.c) : null;
        if (!x && d < 0 && !t.at) { return true; }
        pos = x ? placeOfCell(paras, x) + Math.min(sel.a - placeOfCell(paras, h.x), x.p.t.length) : d > 0 ? placeOfPara(paras, t.at + t.n) : placeOfPara(paras, t.at - 1);
        move(pos);
        return true;
      }
      function pickRow(i) {   // a click in the margin beside a table
        var t = paras[i] && paras[i].c && tableAt(paras, i), x = t && t.cells[i - t.at];
        if (!x) { return false; }
        choose(blockIn(t, cellAt(t, x.r, 0), cellAt(t, x.r + x.rs - 1, t.w.length - 1)));
        return true;
      }
      // Dragging the line at the right of a column (mouse). On touch screens the Width box does this
      function edgeAt(e) {   // {t, c, r}: the table, the column whose right edge is under the pointer, and that edge
        var hit = null;
        if (!has("width") || e.pointerType === "touch") { return null; }
        tables(paras).some(function (t) {
          return t.cells.some(function (x, n) {
            var r = page.childNodes[t.at + n].getBoundingClientRect();
            if (e.clientY >= r.top && e.clientY <= r.bottom && Math.abs(e.clientX - r.right) <= 5) { hit = { t: t, c: x.c + x.cs - 1, x: r.right, w: r.width / t.w.slice(x.c, x.c + x.cs).reduce(function (a, b) { return a + b; }, 0) }; }
            return !!hit;
          });
        });
        return hit;
      }
      function listen() {
        desk.appendChild(rule);
        page.addEventListener("pointermove", function (e) { if (!e.buttons) { page.style.cursor = edgeAt(e) ? "col-resize" : ""; } });
        page.addEventListener("mousedown", function (e) {
          var g = e.button ? null : edgeAt(e), x0 = e.clientX, dx = 0, d, first, last;
          if (!g) { return; }
          e.preventDefault();
          e.stopImmediatePropagation();
          first = page.childNodes[g.t.at].getBoundingClientRect();
          last = page.childNodes[g.t.at + g.t.n - 1].getBoundingClientRect();
          d = desk.getBoundingClientRect();
          var line = function () { rule.style.left = g.x + dx - d.left + desk.scrollLeft - desk.clientLeft + "px"; rule.style.top = first.top - d.top + desk.scrollTop - desk.clientTop + "px"; rule.style.height = last.bottom - first.top + "px"; };
          var end = g.c === g.t.w.length - 1, sum = g.t.w.reduce(function (a, b) { return a + b; }, 0), low = (MIN_COL - g.t.w[g.c]) * g.w, high = (end ? PAGE_CM - sum : g.t.w[g.c + 1] - MIN_COL) * g.w;
          var go = function (ev) { dx = Math.max(low, Math.min(high, ev.clientX - x0)); line(); };
          var stop = function () {
            DOC.removeEventListener("mousemove", go);
            DOC.removeEventListener("mouseup", stop);
            rule.hidden = true;
            page.style.cursor = "";
            if (Math.abs(dx) < 1) { return; }
            var next = copy(paras), t = tableAt(next, g.t.at), cm = dx / g.w;
            t.w[g.c] += cm;
            if (!end) { t.w[g.c + 1] -= cm; }
            tableParas(t);
            swapKeep(next);
            draw();
            showSel();
            say("The column is " + Math.round(t.w[g.c] * 10) / 10 + " cm wide.");
          };
          rule.hidden = false;
          line();
          DOC.addEventListener("mousemove", go);
          DOC.addEventListener("mouseup", stop);
        }, true);
      }
      return { bar: bars, show: show, listen: listen, next: next, backspace: backspace, enterAbove: enterAbove, arrow: arrow, pickRow: pickRow, closed: function () { if (open && B[open]) { B[open].setAttribute("aria-expanded", "false"); } open = ""; } };
    }

    // --- Pages (Section 8). The paper is drawn behind the words ("sheets"), so the page stays one box to type in. The words of each new page are moved down to their own sheet
    function pageTools() {
      var none = { any: false, bar: null, strip: null, show: function () {}, top: function () { return ""; }, closed: function () {}, leave: function () {} };
      if (!cfg.page && !["setup", "break", "header", "number", "contents", "print", "pdf"].some(has)) { return none; }
      var B = {}, open = "", bar = elx("div", "wd-pgbars"), strip = elx("div", "wd-strip"), paper = elx("div", "wd-paper"), sheets = elx("div", "wd-sheets"), hfRow = group("Header & Footer"), hf = null, hfInput = elx("input", "wd-hf-input");
      var tops = [], css = [], minis = [], view = null, GAP = 18, spot = [];   // tops: extra space above the first paragraph of a page. spot: {top, bottom, head, foot} of each sheet
      sheets.setAttribute("aria-hidden", "true");
      strip.setAttribute("role", "group");
      strip.setAttribute("aria-label", "Your pages");
      hfRow.hidden = true;
      hfInput.type = "text";
      hfInput.maxLength = 80;
      hfInput.autocomplete = "off";
      hfInput.spellcheck = false;
      hfInput.hidden = true;
      function group(name) {
        var d = elx("div", "wd-ribbon wd-picbar");
        d.setAttribute("role", "group");
        d.setAttribute("aria-label", name);
        d.appendChild(elx("span", "wd-picbar-name", name));
        return d;
      }
      function add(row, name, label, title, fn) { B[name] = ribbonButton("wd-rb-" + name, label, "", title || label, fn); row.appendChild(B[name]); return B[name]; }
      function pause() { if (composing) { finish(); } if (focused()) { readSel(); } }
      function menu(row, name, label, title, items) {   // items(): the choices, in the box under the buttons
        add(row, name, label, title, function (e) {
          if (open === name && !toolBox.hidden) { shutTool(!touchy()); return; }
          pause();
          toolStart(title);
          open = name;
          B[name].setAttribute("aria-expanded", "true");
          var box = elx("div", "wd-menu");
          items().forEach(function (x) {
            var b = elx("button", "wd-opt", x.label);
            b.type = "button";
            if ("on" in x) { b.setAttribute("aria-pressed", x.on ? "true" : "false"); }
            b.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
            b.addEventListener("click", function () { shutTool(!touchy() && !x.stay); x.go(); });
            box.appendChild(b);
          });
          toolBox.appendChild(box);
          if (e.detail === 0) { box.firstChild.focus({ preventScroll: true }); }
        }).classList.add("wd-rb-menu");
        B[name].setAttribute("aria-expanded", "false");
      }
      function set(fn, done) {   // one step for Undo
        var next = setPage(copy(paras), fn);
        next.styled = true;
        if (swapKeep(next)) { say(done); } else { say("It was like that already."); }
        showSel();
      }
      function count() { var n = pagesOf(paras).n; return n === 1 ? " There is 1 page." : " There are " + n + " pages."; }

      // Layout: Size, Orientation, Margins
      if (has("setup")) {
        var lay = group("Layout");
        menu(lay, "margins", "Margins", "Margins", function () {
          var now = marginName(setupOf(paras));
          return Object.keys(MARGINS).map(function (k) { var x = MARGINS[k]; return { label: x[0], on: k === now, go: function () { set(function (g) { g.m = [x[1], x[1], x[2], x[2]]; }, "The margins are " + x[0] + ": " + x[1] + " cm at the top and bottom, " + x[2] + " cm on the left and right."); } }; })
            .concat([{ label: "Custom Margins", on: !now, stay: true, go: custom }]);
        });
        menu(lay, "orient", "Orientation", "Orientation", function () {
          return [false, true].map(function (l) { var w = l ? "Landscape" : "Portrait"; return { label: w, on: setupOf(paras).land === l, go: function () { set(function (g) { g.land = l; }, "The page is " + w.toLowerCase() + " now."); say("The page is " + w.toLowerCase() + " now." + count()); } }; });
        });
        menu(lay, "paper", "Size", "Size", function () {
          return Object.keys(PAPER).map(function (k) { var x = PAPER[k]; return { label: x[0] + " (" + x[1] + " x " + x[2] + " cm)", on: setupOf(paras).size === k, go: function () { set(function (g) { g.size = k; }, "The page size is " + x[0] + " now."); } }; });
        });
        bar.appendChild(lay);
      }
      function custom() {   // Custom Margins: four numbers in cm
        toolStart("Custom Margins");
        var row = elx("p", "wd-savebox-buttons"), g = setupOf(paras), boxes = ["Top", "Bottom", "Left", "Right"].map(function (w, k) {
          var l = elx("label", "wd-cmbox"), i = elx("input");
          i.type = "number"; i.min = "0"; i.max = "8"; i.step = "0.1"; i.inputMode = "decimal"; i.value = String(g.m[k]);
          l.appendChild(elx("span", null, w));
          l.appendChild(i);
          l.appendChild(elx("span", null, "cm"));
          i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok.click(); } });
          row.appendChild(l);
          return i;
        });
        var ok = toolButton(row, "OK", true, function () {
          var m = boxes.map(function (i) { return Math.round(Number(i.value) * 100) / 100; }), p = paperCm(setupOf(paras));
          if (m.some(function (v, k) { return boxes[k].value === "" || !(v >= 0 && v <= 8); }) || p.w - m[2] - m[3] < 4 || p.h - m[0] - m[1] < 4) { say("Use numbers from 0 to 8, and leave at least 4 cm for the text.", true); return; }
          shutTool(!touchy());
          set(function (x) { x.m = m; }, "The margins have changed.");
        });
        toolButton(row, "Cancel", false, function () { shutTool(!touchy()); });
        toolBox.appendChild(row);
        boxes[0].focus({ preventScroll: true });
        boxes[0].select();
      }

      // Insert: Page Break, Header, Footer, Page Number
      var ins = group("Insert");
      function addBreak() {
        ready();
        var f = find(paras, sel.a), p = paras[f.i], next = paras[f.i + 1], put;
        if (p.c || isToc(p) || paras[find(paras, sel.b).i].c) { say("Click outside the " + (isToc(p) ? "contents list" : "table") + " first.", true); return; }
        put = f.o === 0 ? BRK + "\n" : sel.a === sel.b && f.o === p.t.length && next && !next.c && words(next.t) ? "\n" + BRK : "\n" + BRK + "\n";
        if (!edit(sel.a, sel.b, put, "", put.split("").map(function () { return ""; }), f.o === 0 ? [""] : null)) { return; }
        if (put === "\n" + BRK) { move(sel.a + 1); draw(); }
        say("The page ends here, and the text after the page break starts a new page." + count());
      }
      function erase(how) {   // Backspace and Delete take away a page break with its line
        var f = find(paras, sel.a), p = paras[f.i], prev = paras[f.i - 1], next = paras[f.i + 1], from = sel.a, to = sel.b, whole = sel.b - sel.a === 1 && p.t === BRK;
        if (sel.a === sel.b) {
          if (/^(word)?back$/.test(how) && p.t === "" && prev && prev.t === BRK && next && !next.c) { edit(from, from + 1, "", how); return true; }   // an empty line at the top of a page goes first
          if (/^(word)?back$/.test(how) && f.o === 0 && prev && prev.t === BRK) { from -= 2; }
          else if (p.t === BRK && (how === "back" ? f.o === 1 : f.o === 0)) { from -= f.o; to = from + 2; }
          else if (/fwd$/.test(how) && f.o === p.t.length && next && next.t === BRK) { to += 2; }
          else { return false; }
        } else if (whole) { to++; } else { return false; }
        if (to > text().length) { to = text().length; }
        if (edit(from, to, "", "")) { say("The page break is gone." + count()); }
        return true;
      }
      if (has("break")) { add(ins, "break", "Page Break", "Page Break (Ctrl + Enter)", addBreak); }
      if (has("header")) {
        [["h", "header", "Header"], ["f", "footer", "Footer"]].forEach(function (x) {
          menu(ins, x[1], x[2], x[2], function () {
            return [{ label: "Edit " + x[2], stay: true, go: function () { edithf(x[0]); } }, { label: "Remove " + x[2], go: function () { leave(); set(function (g) { g[x[0]] = ["", "left"]; if (g.n && g.n.charAt(0) === (x[0] === "h" ? "t" : "b")) { g.n = ""; } }, "The " + x[1] + " is empty."); } }];
          });
        });
      }
      if (has("number")) {
        menu(ins, "number", "Page Number", "Page Number", function () {
          var now = setupOf(paras).n, out = [];
          ["top", "bottom"].forEach(function (a) { Object.keys(SPOTS).forEach(function (b) { out.push({ label: (a === "top" ? "Top" : "Bottom") + " of Page, " + SPOTS[b], on: now === a + " " + b, go: function () { set(function (g) { g.n = a + " " + b; }, "Every page has its own number now, at the " + a + "."); } }); }); });
          return out.concat([{ label: "Remove Page Numbers", go: function () { set(function (g) { g.n = ""; }, "The page numbers are gone."); } }]);
        });
      }
      if (ins.children.length > 1) { bar.appendChild(ins); }

      // Typing in a header or footer: a text box on the paper, as the words in the middle of the page become grey
      ["left", "center", "right"].forEach(function (k) { add(hfRow, "hf" + k, "", ALIGN[k][0], function () { set(function (g) { g[hf.on][1] = k; }, "The " + (hf.on === "h" ? "header" : "footer") + " is " + ALIGN[k][1] + "."); hfInput.focus({ preventScroll: true }); }).innerHTML = lineIcon(ALIGN[k][3]); });
      add(hfRow, "hfgo", "Go to Footer", "", function () { edithf(hf.on === "h" ? "f" : "h", hf.k); });
      add(hfRow, "hfshut", "Close Header and Footer", "Close Header and Footer (Esc)", function () { leave(); if (!touchy()) { page.focus({ preventScroll: true }); showSel(); } say("You are back in the main text."); });
      function edithf(on, k) {
        pause();
        shutTool(false);
        hf = { on: on, k: k === undefined ? pagesOf(paras).of[find(paras, sel.a).i] : k, step: false };
        hfRow.hidden = false;
        hfInput.hidden = false;
        hfInput.value = setupOf(paras)[on][0];
        hfInput.setAttribute("aria-label", on === "h" ? "Header" : "Footer");
        page.classList.add("is-dim");
        show();
        var s = spot[hf.k];
        if (s) { desk.scrollTop = on === "h" ? s.top - 10 : s.bottom - desk.clientHeight + 40; }
        hfInput.focus({ preventScroll: true });
        hfInput.setSelectionRange(hfInput.value.length, hfInput.value.length);
        var r = hfInput.getBoundingClientRect(), low = window.visualViewport ? window.visualViewport.height : window.innerHeight;
        if (r.bottom > low - 20 || r.top < 90) { window.scrollBy({ top: r.top - low / 2, behavior: "instant" }); }
        say("Type the " + (on === "h" ? "header" : "footer") + ". It shows on every page.");
      }
      function leave() { if (!hf) { return; } hf = null; hfRow.hidden = true; hfInput.hidden = true; page.classList.remove("is-dim"); show(); }
      hfInput.addEventListener("input", function () {   // all the typing in one visit is one step for Undo
        if (!hf) { return; }
        var next = setPage(copy(paras), function (g) { g[hf.on][0] = hfInput.value; });
        if (hf.step) { paras = next; changed(); return; }
        next.styled = true;
        if (swapKeep(next)) { hf.step = true; }
      });
      hfInput.addEventListener("keydown", function (e) {
        if (e.key === "Escape" || e.key === "Enter") { e.preventDefault(); e.stopPropagation(); if (e.key === "Escape") { B.hfshut.click(); } else { say("On our page, a header or footer has one line. Press Esc to go back to your text."); } }
      });
      var hear = [function () { page.addEventListener("focus", leave); }];   // the page is made after the buttons, so listening starts in paper()
      hear.push(function () { page.addEventListener("dblclick", function (e) {
        if (!has("header")) { return; }
        var y = e.clientY - paper.getBoundingClientRect().top;
        spot.some(function (s, k) { var on = y >= s.top && y < s.top + s.head ? "h" : y <= s.bottom && y > s.bottom - s.foot ? "f" : ""; if (on) { e.preventDefault(); edithf(on, k); } return !!on; });
      }); });

      // References: Table of Contents, Update Table
      if (has("contents")) {
        var refs = group("References");
        add(refs, "toc", "Table of Contents", "Insert an automatic table of contents", function () {
          ready();
          if (tocAt(paras)) { say("There is a contents list already. Choose Update Table to change it.", true); return; }
          var f = find(paras, sel.a), p = paras[f.i], empty = p.t === "" && !p.k && !p.c, at = p.c ? tableAt(paras, f.i).at : f.i + (f.o && !empty ? 1 : 0), next = buildToc(paras, at, empty ? 1 : 0), pos;
          swapKeep(next);
          pos = placeOfPara(paras, at);
          move(pos);
          draw();
          say(headings(paras).length ? "Word made the list from your headings." : "The list is empty, because no text has the style Heading 1 or Heading 2 yet.");
        });
        add(refs, "tocup", "Update Table", "Update the table of contents", function () {
          pause();
          if (!tocAt(paras)) { say("There is no contents list yet. Click Table of Contents first.", true); return; }
          toolStart("Update Table of Contents");
          open = "tocup";
          var row = elx("p", "wd-savebox-buttons"), picks = ["Update page numbers only", "Update entire table"].map(function (w, k) {
            var l = elx("label", "wd-tick"), i = elx("input");
            i.type = "radio";
            i.name = "toc" + Math.random();
            i.checked = !k;
            i.addEventListener("change", function () { picks.forEach(function (x) { x.checked = x === i; }); });
            l.appendChild(i);
            l.appendChild(elx("span", null, w));
            toolBox.appendChild(l);
            return i;
          });
          toolButton(row, "OK", true, function () {
            var all = picks[1].checked, t = tocAt(paras), next = all ? buildToc(paras, t.at, t.n) : tocNumbers(paras);
            shutTool(false);
            var did = swapKeep(next);
            if (did) { sel = { a: placeOfPara(paras, t.at), b: placeOfPara(paras, t.at) }; draw(); }
            if (!touchy()) { page.focus({ preventScroll: true }); showSel(); }
            say(!did ? "Nothing in the list had to change." : all ? "The list matches your headings and pages again." : "The page numbers are right again. The words in the list did not change.");
          });
          toolButton(row, "Cancel", false, function () { shutTool(!touchy()); });
          toolBox.appendChild(row);
          picks[0].focus({ preventScroll: true });
        });
        bar.appendChild(refs);
      }
      hear.push(function () { page.addEventListener("click", function (e) {   // a click on a line of the list goes to its heading
        var p = e.target.closest && e.target.closest(".wd-p"), i = p ? Array.prototype.indexOf.call(page.children, p) : -1, l;
        if (i < 0 || !paras[i] || !isToc(paras[i]) || String(window.getSelection())) { return; }
        l = tocLines(paras).filter(function (x) { return x.i === i; })[0];
        var h = l && headings(paras).filter(function (x) { return loose(x.t) === loose(l.t); })[0];
        if (h) { goTo(h); } else if (l) { say("No heading says \u201c" + short(l.t) + "\u201d now. Update the table.", true); }
      }); });

      // File: Print, with the preview. Practice only: nothing is printed
      if (has("print")) {
        var file = group("File");
        add(file, "print", "Print", "Print and preview", function () {
          if (open === "print" && !toolBox.hidden) { shutTool(!touchy()); return; }
          pause();
          toolStart("Print");
          open = "print";
          B.print.setAttribute("aria-expanded", "true");
          var box = elx("div", "wd-print"), side = elx("div", "wd-print-side"), row = elx("p", "wd-savebox-buttons"), field = function (label, type, v) {
            var l = elx("label", "wd-field"), i = elx("input");
            i.type = type; i.value = v; i.autocomplete = "off";
            l.appendChild(elx("span", null, label));
            l.appendChild(i);
            side.appendChild(l);
            return i;
          };
          var copies = field("Copies", "number", "1"), range = field("Pages (empty: all pages)", "text", "");
          copies.min = "1"; copies.max = "99"; copies.inputMode = "numeric";
          range.placeholder = "such as 2-4";
          range.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok.click(); } });
          view = { k: 0, el: elx("div", "wd-print-view"), sheet: elx("div", "wd-print-sheet"), name: elx("span", "wd-print-name"), was: "" };
          var nav = elx("p", "wd-print-nav"), back = elx("button", "wd-key", "\u25c0"), on = elx("button", "wd-key", "\u25b6");
          back.type = on.type = "button";
          back.setAttribute("aria-label", "Page before");
          on.setAttribute("aria-label", "Next page");
          back.addEventListener("click", function () { view.k--; preview(); });
          on.addEventListener("click", function () { view.k++; preview(); });
          view.back = back; view.on = on;
          view.name.setAttribute("role", "status");
          [back, view.name, on].forEach(function (x) { nav.appendChild(x); });
          view.el.appendChild(view.sheet);
          view.el.appendChild(nav);
          var ok = toolButton(row, "Print", true, function () {
            var n = pagesOf(paras).n, list = readPages(range.value, n), c = Math.round(Number(copies.value));
            if (!list) { say("Type page numbers from 1 to " + n + ", such as " + (n > 2 ? "2-3" : "1") + ", or leave the box empty for all pages.", true); return; }
            if (!(c >= 1 && c <= 99)) { say("Copies needs a number from 1 to 99.", true); return; }
            jobs.print = { pages: list, copies: c };
            shutTool(!touchy());
            changed();
            say("Practice only: nothing was printed. In Word, the printer would now print " + (list.length === 1 ? "page " : "pages ") + (list.length > 2 && list[list.length - 1] - list[0] === list.length - 1 ? list[0] + "-" + list[list.length - 1] : list.join(", ")) + (c > 1 ? ", " + c + " copies." : "."));
          });
          toolButton(row, "Close", false, function () { shutTool(!touchy()); });
          side.appendChild(elx("p", "wd-print-note", "This is for practice. Nothing is printed."));
          side.appendChild(row);
          box.appendChild(side);
          box.appendChild(view.el);
          toolBox.appendChild(box);
          preview();
        });
        B.print.setAttribute("aria-expanded", "false");
        bar.appendChild(file);
      }
      function preview() {
        var n = pagesOf(paras).n, g = setupOf(paras), p = paperCm(g), k = view.k = Math.max(0, Math.min(n - 1, view.k)), scale = Math.min(16, (view.el.clientWidth - 4) / p.w, 420 / p.h), h = miniHtml(k) + scale + JSON.stringify(g);
        view.name.textContent = "Page " + (k + 1) + " of " + n;
        view.back.disabled = k === 0;
        view.on.disabled = k === n - 1;
        if (view.was !== h) { view.was = h; view.sheet.textContent = ""; view.sheet.appendChild(mini(k, scale)); }
      }

      // A small picture of a page, in its true shape: for the row "Your pages" and the print preview
      function miniHtml(k) {
        var was = marks, of = pagesOf(paras).of, list = listMarks(paras), grid = tableStyles(paras), g = setupOf(paras), out = "";
        marks = false;
        paras.forEach(function (p, i) {
          if (of[i] !== k || isBrk(p) && !words(p.t)) { return; }
          picQueue = pictures([p]).map(function (x) { return x.pic; });
          out += '<p class="wd-p' + paraClass(p.f) + (list[i] && list[i + 1] ? " wd-tight" : "") + (p.c ? cellClass(p) : "") + '"' + (list[i] ? ' data-mark="' + list[i] + '"' : "") + (grid.css[i] ? ' style="' + grid.css[i] + '"' : "") + ">" + ((isToc(p) || MORE && MORE.dotted && MORE.dotted(p)) && p.t.indexOf("\t") >= 0 ? tocHtml(p.t) : lineHtml(p.t, p.m ? unpack(p).map(lookClass) : null)) + "</p>";
        });
        marks = was;
        return '<div class="wd-mini-hf" style="top:' + Math.min(1.25, g.m[0] / 2) + 'cm">' + hfHtml(g, "h", k) + '</div><div class="wd-mini-text wd-static-page' + (grid.any ? " has-table" : "") + '">' + out + '</div><div class="wd-mini-hf" style="bottom:' + Math.min(1.25, g.m[1] / 2) + 'cm">' + hfHtml(g, "f", k) + "</div>";
      }
      function hfHtml(g, on, k) {
        var num = g.n.split(" "), mine = num[0] === (on === "h" ? "top" : "bottom");
        return (g[on][0] ? '<div style="text-align:' + g[on][1] + '">' + escHtml(g[on][0]) + "</div>" : "") + (mine ? '<div style="text-align:' + num[1] + '">' + (k + 1) + "</div>" : "");
      }
      function mini(k, scale) {   // scale: pixels for each cm
        var g = setupOf(paras), p = paperCm(g), box = elx("div", "wd-mini"), inner = elx("div", "wd-mini-in");
        box.style.width = p.w * scale + "px";
        box.style.height = p.h * scale + "px";
        inner.style.cssText = "width:" + p.w + "cm;height:" + p.h + "cm;padding:" + [g.m[0], g.m[3], g.m[1], g.m[2]].join("cm ") + "cm;--wd-l:" + g.m[2] + "cm;--wd-r:" + g.m[3] + "cm;transform:scale(" + scale / 37.795 + ")";
        inner.innerHTML = miniHtml(k);
        inner.querySelectorAll("[contenteditable]").forEach(function (x) { x.removeAttribute("contenteditable"); });
        box.appendChild(inner);
        return box;
      }
      function drawStrip(n) {
        var g = JSON.stringify(setupOf(paras));
        for (var k = 0; k < n; k++) {
          var h = miniHtml(k) + g;
          if (minis[k] === h) { continue; }
          minis[k] = h;
          var b = elx("button", "wd-thumb");
          b.type = "button";
          b.setAttribute("aria-label", "Go to page " + (k + 1));
          b.setAttribute("data-k", k);
          b.appendChild(mini(k, 4.4));
          b.appendChild(elx("span", null, String(k + 1)));
          if (strip.children[k]) { strip.replaceChild(b, strip.children[k]); } else { strip.appendChild(b); }
        }
        while (strip.children.length > n) { strip.removeChild(strip.lastChild); }
        minis.length = n;
      }
      strip.addEventListener("click", function (e) { var b = e.target.closest(".wd-thumb"), s = b && spot[Number(b.getAttribute("data-k"))]; if (s) { desk.scrollTo({ top: Math.max(0, s.top), behavior: "auto" }); say("Page " + (Number(b.getAttribute("data-k")) + 1) + " is showing."); } });

      function place() {   // puts the sheets behind the words, and moves the first words of each page down to their own sheet
        var w = paper.clientWidth;
        if (!w || page.children.length !== paras.length) { return; }   // this step is not on the screen yet
        var g = setupOf(paras), p = paperCm(g), cm = w / p.w, pg = pagesOf(paras), rows = function (on) { return (g[on][0] || hf && hf.on === on ? 1 : 0) + (g.n.charAt(0) === (on === "h" ? "t" : "b") ? 1 : 0); };
        var head = Math.max(12, g.m[0] * cm, rows("h") ? 16 + 26 * rows("h") : 0), foot = Math.max(12, g.m[1] * cm, rows("f") ? 16 + 26 * rows("f") : 0), sides = [Math.max(8, g.m[2] * cm), Math.max(8, g.m[3] * cm)];
        page.style.padding = head + "px " + sides[1] + "px " + foot + "px " + sides[0] + "px";
        page.style.setProperty("--wd-tw", textWidth(g));
        var box = page.getBoundingClientRect().top, first = [], last = [], tall = p.h * cm, y = 0, table = page.classList.contains("has-table");
        pg.of.forEach(function (k, i) { if (first[k] === undefined) { first[k] = i; } last[k] = i; });
        var size = first.map(function (i, k) { return page.children[last[k]].getBoundingClientRect().bottom - page.children[i].getBoundingClientRect().top; }), next = [];
        var start0 = page.children[0].getBoundingClientRect().top - box;
        spot = [];
        size.forEach(function (h, k) {
          var top = y, text = k ? y + head : start0, end = Math.max(top + tall, text + h + foot);
          spot.push({ top: top, bottom: end, head: head, foot: foot });
          if (k + 1 < size.length) { next[first[k + 1]] = Math.round((end + GAP + head - text - h - (table ? parseFloat(getComputedStyle(page.children[last[k]]).marginBottom) || 0 : 0)) * 10) / 10; }
          y = end + GAP;
        });
        tables(paras).forEach(function (t) { t.cells.forEach(function (x, k) { if (k && next[t.at + k] === undefined && t.cells[k - 1].r === x.r) { next[t.at + k] = next[t.at + k - 1]; } }); });   // a table row on a new page: all its cells move down
        tops = next;
        css = tableStyles(paras).css;
        Object.keys(next).map(Number).concat(Array.prototype.map.call(page.children, function (n, i) { return n.style.marginTop && !tops[i] ? i : -1; }).filter(function (i) { return i >= 0; })).forEach(function (i) {
          var want = css[i] + top(i), n = page.children[i];
          if ((n.getAttribute("style") || "") !== want) { if (want) { n.setAttribute("style", want); } else { n.removeAttribute("style"); } }
        });
        page.style.minHeight = y - GAP + "px";
        while (sheets.children.length < spot.length) { var d = elx("div", "wd-sheet"); d.appendChild(elx("div", "wd-hf wd-hf-h")); d.appendChild(elx("div", "wd-hf wd-hf-f")); sheets.appendChild(d); }
        while (sheets.children.length > spot.length) { sheets.removeChild(sheets.lastChild); }
        spot.forEach(function (s, k) {
          var d = sheets.children[k];
          d.style.top = s.top + "px";
          d.style.height = s.bottom - s.top + "px";
          ["h", "f"].forEach(function (on, n) {
            var e = d.children[n], h = hfHtml(g, on, k);
            if (hf && hf.on === on && hf.k === k) { h = '<div>\u00a0</div>' + (rows(on) > 1 ? hfHtml({ h: ["", ""], f: ["", ""], n: g.n }, on, k) : ""); }   // the text box is here
            if (e.innerHTML !== h) { e.innerHTML = h; }
            e.style.left = sides[0] + "px";
            e.style.right = sides[1] + "px";
          });
        });
        if (hf) {
          hf.k = Math.min(hf.k, spot.length - 1);
          var s = spot[hf.k];
          hfInput.style.left = sides[0] + "px";
          hfInput.style.width = w - sides[0] - sides[1] + "px";
          hfInput.style.textAlign = g[hf.on][1];
          hfInput.style.top = (hf.on === "h" ? s.top + 6 : s.bottom - 6 - 26 * rows("f") - 8) + "px";
        }
      }
      function top(i) { return tops[i] ? (css[i] ? ";" : "") + "margin-top:" + tops[i] + "px" : ""; }
      function show() {
        var pg = pagesOf(paras), g = setupOf(paras), at = pg.of[find(paras, sel.a).i] || 0;
        paper.style.maxWidth = paperCm(g).w * 1.334 + "rem";
        pageEl.textContent = "Page " + (at + 1) + " of " + pg.n;
        drawStrip(pg.n);
        place();
        Array.prototype.forEach.call(strip.children, function (b, k) { b.classList.toggle("is-here", k === at); });
        if (hf) { ["left", "center", "right"].forEach(function (k) { B["hf" + k].setAttribute("aria-pressed", g[hf.on][1] === k ? "true" : "false"); }); B.hfgo.firstChild.textContent = hf.on === "h" ? "Go to Footer" : "Go to Header"; B.hfgo.setAttribute("aria-label", B.hfgo.textContent); B.hfgo.title = B.hfgo.textContent; if (hfInput.value !== g[hf.on][0]) { hfInput.value = g[hf.on][0]; } }
        if (view && open === "print") { preview(); }
      }
      bar.appendChild(hfRow);
      if (window.ResizeObserver) { new ResizeObserver(function () { place(); if (view && open === "print") { preview(); } }).observe(paper); }
      app.classList.add("is-paged");
      return { any: true, bar: bar, strip: strip, show: show, top: top, erase: erase, addBreak: addBreak, leave: leave,
        paper: function (pageBox) { pageBox.classList.add("is-paged"); [sheets, pageBox, hfInput].forEach(function (x) { paper.appendChild(x); }); hear.forEach(function (fn) { fn(); }); return paper; },
        closed: function () { open = ""; view = null; Object.keys(B).forEach(function (k) { if (B[k].hasAttribute("aria-expanded")) { B[k].setAttribute("aria-expanded", "false"); } }); } };
    }

    function clearLook() { applyLook(function (l) { return changeLook(l, { clear: true }); }, "The text has its normal look again. A highlight stays: use No Color to remove it.", "The next words you type will have the normal look."); }

    function fontButtons() {
      var none = { any: false, show: function () {}, key: function () { return false; }, paintNow: function () {} };
      if (!["biu", "font", "colour", "case", "paint", "align", "line", "space", "indent", "tab", "list", "style", "nav"].some(has)) { return none; }
      var B = {}, open = "", listen = function () {};
      function on(b, yes) { if (b) { b.setAttribute("aria-pressed", yes ? "true" : "false"); } }
      function menu(name, title, items) {   // the choices open in the box under the buttons, so the text stays selected
        return function (e) {
          if (open === name && !toolBox.hidden) { shutTool(true); return; }
          if (composing) { finish(); }
          if (focused()) { readSel(); }
          if (hits.length) { hits = []; hit = null; draw(); }
          toolStart(title);
          open = name;
          B[name].setAttribute("aria-expanded", "true");
          var row = elx("div", "wd-menu wd-menu-" + name), now = formatOf(lookHere());
          now.para = readPara(herePara().f);
          items.forEach(function (x) {
            var b = elx("button", "wd-opt" + (x.cls ? " " + x.cls : ""));
            b.type = "button";
            if (x.hex) { var dot = elx("span", "wd-dot"); dot.style.background = x.hex; b.appendChild(dot); }
            b.appendChild(elx("span", null, x.label));
            if (x.is) { b.setAttribute("aria-pressed", x.is(now) ? "true" : "false"); }
            b.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
            b.addEventListener("click", function () { shutTool(true); x.go(); });
            row.appendChild(b);
          });
          toolBox.appendChild(row);
          if (e.detail === 0) { (row.querySelector('[aria-pressed="true"]') || row.firstChild).focus({ preventScroll: true }); }   // opened with the keyboard
        };
      }
      function menuButton(name, cls, label, icon, title, items) {
        B[name] = ribbonButton(cls + " wd-rb-menu", label, icon, title, menu(name, title, items));
        B[name].setAttribute("aria-expanded", "false");
      }
      if (has("font")) {
        menuButton("font", "wd-rb-font", "Aptos", "", "Font", Object.keys(FONTS).map(function (k) {
          return { label: FONTS[k], cls: "wd-f-" + k, is: function (f) { return f.font === FONTS[k]; }, go: function () { applyLook(function (l) { return changeLook(l, { f: k }); }, "The font is " + FONTS[k] + ".", "The next words you type will be in " + FONTS[k] + "."); } };
        }));
        menuButton("size", "wd-rb-size", "12", "", "Font Size", SIZES.map(function (n) { return { label: String(n), is: function (f) { return f.size === n; }, go: function () { setSize(n); } }; }));
      }
      if (has("biu")) {
        B.b = ribbonButton("wd-rb-bold", "B", "", "Bold (Ctrl + B)", function () { toggle("b", true, "Bold"); });
        B.i = ribbonButton("wd-rb-italic", "I", "", "Italic (Ctrl + I)", function () { toggle("i", true, "Italic"); });
        B.u = ribbonButton("wd-rb-underline", "U", "", "Underline (Ctrl + U)", function () { toggle("u", true, "Underline"); });
      }
      if (has("case")) {
        B.sub = ribbonButton("wd-rb-sub", "x\u2082", "", "Subscript", function () { toggle("v", "sub", "Subscript"); });
        B.sup = ribbonButton("wd-rb-sup", "x\u00b2", "", "Superscript", function () { toggle("v", "sup", "Superscript"); });
        menuButton("case", "wd-rb-case", "Aa", "", "Change Case", [["Sentence case.", "sentence"], ["lowercase", "lower"], ["UPPERCASE", "upper"], ["Capitalize Each Word", "each"], ["tOGGLE cASE", "toggle"]].map(function (x) {
          return { label: x[0], go: function () { setCase(x[1]); } };
        }));
      }
      if (has("colour")) {
        menuButton("high", "wd-rb-high", "Highlight", "", "Text Highlight Color", Object.keys(HIGHLIGHTS).map(function (k) {
          return { label: HIGHLIGHTS[k][0], hex: HIGHLIGHTS[k][1], is: function (f) { return f.highlight === (k === "none" ? "" : HIGHLIGHTS[k][0]); },
            go: function () { applyLook(function (l) { return changeLook(l, { h: k }); }, k === "none" ? "The highlight has gone." : "The highlight is " + HIGHLIGHTS[k][0] + ".", ""); } };
        }));
        menuButton("colour", "wd-rb-colour", "A", "", "Font Color", Object.keys(COLOURS).filter(function (k) { return k === "white" ? has("design") || has("white") : k !== "teal" || has("style"); }).map(function (k) {
          return { label: COLOURS[k][0], hex: COLOURS[k][1], is: function (f) { return f.colour === COLOURS[k][0]; },
            go: function () { applyLook(function (l) { return changeLook(l, { c: k }); }, "The font colour is " + COLOURS[k][0] + ".", "The next words you type will be " + COLOURS[k][0] + "."); } };
        }));
        B.colour.querySelector("span").className = "wd-colour-a";
      }
      var brush = null, since = 0, timer = 0;   // brush: {look, many}, while the Format Painter is on
      function paintOff(word) { brush = null; page.classList.remove("is-paint"); on(B.paint, false); if (word) { say(word); } }
      function paintOn() {
        ready();
        if (sel.a !== sel.b && lockedOnly(sel)) { return; }
        brush = { look: lookHere(), many: false, a: sel.a, b: sel.b };
        since = Date.now();
        page.classList.add("is-paint");
        on(B.paint, true);
        say("The look is copied. Now select the text you want to change. Double-click Format Painter to use it many times.");
      }
      function paintNow() {
        if (!brush) { return; }
        var r = reach(), look = brush.look;
        if (!r || r.a === brush.a && r.b === brush.b) { return; }
        if (lockedOnly(r)) { return; }
        swapKeep(reshapeAll(r, function () { return look; }));
        showSel();
        fontBar.show();
        if (brush.many) { brush.a = r.a; brush.b = r.b; say("Painted. Select the next text, or press Esc to stop."); } else { paintOff("Painted."); }
      }
      function soon(ms) { clearTimeout(timer); timer = setTimeout(function () { paintWait = false; if (brush && !composing) { if (focused()) { readSel(); } paintNow(); } }, ms); }
      if (has("paint")) {
        B.paint = ribbonButton("wd-rb-paint", "Format Painter", ICON.paint, "Format Painter", function () {
          if (brush && !brush.many && Date.now() - since < 600) { brush.many = true; say("Format Painter stays on. Select each piece of text, then press Esc to stop."); return; }
          if (brush) { paintOff("Format Painter is off."); return; }
          paintOn();
        });
        B.clear = ribbonButton("wd-rb-clear", "Clear All Formatting", ICON.clear, "Clear All Formatting", clearLook);
        listen = function () {
          page.addEventListener("mousedown", function () { clearTimeout(timer); if (brush) { paintWait = true; brush.a = brush.b = -1; } });
          DOC.addEventListener("mouseup", function (e) {   // a drag paints at once; a click waits, in case it is a double-click or a third click
            if (!brush || !paintWait) { return; }
            soon(e.detail > 2 || e.detail < 2 && !window.getSelection().isCollapsed ? 30 : 380);
          });
          DOC.addEventListener("selectionchange", function () {   // a phone's own selection handles send no mouse events
            if (brush && focused() && !paintWait && window.matchMedia && window.matchMedia("(pointer: coarse)").matches && !window.getSelection().isCollapsed) { soon(1200); }
          });
          page.addEventListener("keyup", function (e) { if (brush && e.key === "Shift") { soon(30); } });   // selected with Shift and the arrow keys
          root.addEventListener("keydown", function (e) { if (brush && e.key === "Escape") { e.preventDefault(); paintOff("Format Painter is off."); } });
        };
      }
      var pick1 = function (key, list, name, unit) {   // the choices of a Paragraph menu
        return list.map(function (n) {
          var label = key === "ls" ? n.toFixed(n === 1.15 ? 2 : 1) : key === "ts" && !n ? "None" : n + unit;
          return { label: label, is: function (f) { return f.para[key] === n; }, go: function () { var set = {}; set[key] = n; setPara(set, name + (key === "ts" && !n ? " has gone." : " is " + label + ".")); } };
        });
      };
      if (has("align")) { Object.keys(ALIGN).forEach(function (k) { B[k] = ribbonButton("wd-rb-" + k, "", lineIcon(ALIGN[k][3]), ALIGN[k][0] + " (Ctrl + " + ALIGN[k][2].toUpperCase() + ")", function () { toggleAlign(k); }); }); }
      if (has("line")) { menuButton("ls", "wd-rb-line", "", ICON.line, "Line and Paragraph Spacing", pick1("ls", LINES, "The line spacing", "")); }
      if (has("space")) {
        menuButton("sb", "wd-rb-before", "Before", "", "Spacing Before", pick1("sb", GAPS, "The space before", " pt"));
        menuButton("sa", "wd-rb-after", "After", "", "Spacing After", pick1("sa", GAPS, "The space after", " pt"));
      }
      if (has("list")) {
        B.bullet = ribbonButton("wd-rb-bullet", "", ICON.bullet, "Bullets (Ctrl + Shift + L)", function () { toggleList("bullet"); });
        B.number = ribbonButton("wd-rb-number", "", ICON.number, "Numbering", function () { toggleList("number"); });
      }
      if (has("indent")) {
        ribbonButton("wd-rb-outdent", "", ICON.out, "Decrease Indent (Ctrl + Shift + M)", function () { shift(-1, false); });
        ribbonButton("wd-rb-indent", "", ICON.in, "Increase Indent (Ctrl + M)", function () { shift(1, false); });
      }
      if (has("tab")) { menuButton("ts", "wd-rb-tab", "Tab stop", "", "Tab stop position", pick1("ts", [0].concat(STOPS), "The tab stop", " cm")); }
      if (has("style")) {
        ["normal", "h1", "h2", "title"].forEach(function (k) {
          B["st-" + k] = ribbonButton("wd-rb-style wd-rb-st-" + k, STYLES[k].name, "", "Style: " + STYLES[k].name + ({ normal: " (Ctrl + Shift + N)", h1: " (Ctrl + Alt + 1)", h2: " (Ctrl + Alt + 2)" }[k] || ""), function () { setStyle(k); });
          on(B["st-" + k], false);
          if (!has("update")) { return; }
          menuButton("up-" + k, "wd-rb-up wd-rb-up-" + k, "", "", "Change the style " + STYLES[k].name, [{ label: "Update " + STYLES[k].name + " to Match Selection", go: function () { matchStyle(k); } }]);
          B["st-" + k].addEventListener("contextmenu", function (e) { e.preventDefault(); B["up-" + k].click(); });   // a right-click, as in Word
        });
      }
      if (has("nav")) { navBtn = ribbonButton("wd-rb-nav", "Navigation Pane", ICON.nav, "Navigation Pane", toggleNav); }
      ["b", "i", "u", "sub", "sup", "paint", "left", "center", "right", "justify", "bullet", "number"].forEach(function (k) { on(B[k], false); });

      return {
        any: true, paintNow: paintNow, listen: function () { listen(); },   // listen: called once the page has been made
        off: function () { if (brush) { paintOff(""); } },
        closed: function () { if (open && B[open]) { B[open].setAttribute("aria-expanded", "false"); } open = ""; },
        show: function () {   // the buttons show the look at the cursor, or what all the selected text has
          var list = pend === null && sel.a !== sel.b ? looksIn(sel.a, sel.b) : [], all;
          if (!list.length) { list = [lookHere()]; }
          list = list.filter(function (l, n) { return list.indexOf(l) === n; }).map(formatOf);
          all = function (k, v) { return list.every(function (f) { return f[k] === v; }); };
          on(B.b, all("bold", true));
          on(B.i, all("italic", true));
          on(B.u, all("underline", true));
          on(B.sub, all("script", "sub"));
          on(B.sup, all("script", "sup"));
          if (B.font) {   // empty when the selected text has more than one font or size, as in Word
            var name = all("font", list[0].font) ? list[0].font : "\u00a0", size = all("size", list[0].size) ? String(list[0].size) : "\u00a0";
            B.font.firstChild.textContent = name;
            B.font.setAttribute("aria-label", "Font: " + (name.trim() || "more than one"));
            B.size.firstChild.textContent = size;
            B.size.setAttribute("aria-label", "Font Size: " + (size.trim() || "more than one"));
          }
          if (B.colour) { B.colour.querySelector("span").style.borderBottomColor = list[0].hex; }
          if (B.left || B.bullet) {
            var ps = touched();
            ["left", "center", "right", "justify"].forEach(function (x) { on(B[x], ps.length > 0 && allPara("al", x)); });
            ["bullet", "number"].forEach(function (x) { on(B[x], ps.length > 0 && allPara("li", x)); });
          }
          if (B["st-h1"]) { var ss = touched().map(styleOf); Object.keys(STYLES).forEach(function (x) { on(B["st-" + x], ss.length > 0 && ss.every(function (y) { return y === x; })); }); }
          showNav();
        },
        key: function (e, k) {   // the shortcuts, only for buttons this page has
          var ctrl = MAC ? e.metaKey : e.ctrlKey, alt = e.altKey, gr = e.getModifierState && e.getModifierState("AltGraph");
          if (k === "f3" && e.shiftKey && B.case) { setCase(""); return true; }
          if (e.ctrlKey && k === " " && !alt && !e.shiftKey && B.clear) { clearLook(); return true; }
          if (!alt && !gr && B.bullet && ctrl && e.shiftKey && k === "l") { toggleList("bullet"); return true; }
          if (!alt && !gr && has("indent") && k === "m" && (MAC ? e.shiftKey && (e.ctrlKey || e.metaKey) : e.ctrlKey)) { shift(MAC ? e.ctrlKey ? 1 : -1 : e.shiftKey ? -1 : 1, false); return true; }
          if (!ctrl || gr) { return false; }
          if (B["st-h1"] && (alt && (e.code === "Digit1" || e.code === "Digit2") || !alt && e.shiftKey && k === "n")) { setStyle(alt ? "h" + e.code.slice(5) : "normal"); return true; }
          var al = !alt && !e.shiftKey && B.left && Object.keys(ALIGN).filter(function (x) { return ALIGN[x][2] === k; })[0];
          if (al) { toggleAlign(al); return true; }
          if (alt) {
            if (e.code === "KeyC" && B.paint) { paintOn(); if (brush) { copied = brush.look; paintOff("The look is copied. Select other text and press Ctrl + Alt + V."); } return true; }
            if (e.code === "KeyV" && B.paint && copied !== null) { applyLook(function () { return copied; }, "Painted.", ""); return true; }
            return false;
          }
          if (!e.shiftKey && B.b && (k === "b" || k === "i" || k === "u")) { toggle(k, true, { b: "Bold", i: "Italic", u: "Underline" }[k]); return true; }
          if (e.shiftKey && B.sup && (k === "+" || k === "=")) { toggle("v", "sup", "Superscript"); return true; }
          if (e.shiftKey && B.size && (k === ">" || k === "." || k === "<" || k === ",")) {
            var now = formatOf(lookHere()).size, up = k === ">" || k === ".", list = SIZES.filter(function (n) { return up ? n > now : n < now; });
            if (list.length) { setSize(up ? list[0] : list[list.length - 1]); }
            return true;
          }
          return false;
        }
      };
    }

    // --- Find and Replace, and spelling: both use the box under the buttons
    function shutTool(back) {
      if (fontBar.any) { fontBar.closed(); }
      if (picTools.bar) { picTools.closed(); }
      tabTools.closed();
      pgTools.closed();
      if (exTools) { exTools.closed(); }
      boxDone = null;
      toolBox.hidden = true;
      toolBox.textContent = "";
      hits = [];
      hit = null;
      draw();
      if (back) { page.focus({ preventScroll: true }); showSel(); }
    }
    function toolStart(title) {
      if (fontBar.any) { fontBar.closed(); }
      if (picTools.bar) { picTools.closed(); }
      tabTools.closed();
      pgTools.closed();
      if (exTools) { exTools.closed(); }
      boxDone = null;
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
      withStyles(next, paras.styles);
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
      if (readSel() && sel.b !== was) { lastKind = ""; pend = null; }
      if (has("select")) { showCount(); }
      fontBar.show();
      picTools.show();
      tabTools.show();
    });
    page.addEventListener("focus", function () { leaving = false; app.classList.add("is-on"); setTimeout(follow, 350); });
    page.addEventListener("blur", function () { app.classList.remove("is-on"); if (composing) { finish(); } });
    desk.addEventListener("click", function (e) { if (e.target === desk) { move(text().length); } });

    // --- Saving: the Save As box (a practice one: nothing is written to the learner's computer)
    function doSave() {
      if (composing) { finish(); }
      if (env && cfg.save) { MORE.save(env, false); return; }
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
      var ext = elx("span", "wd-ext", ".docx"), kind = elx("select"), l3 = elx("label", "wd-field");
      wrap.appendChild(ext);
      [["docx", "Word Document (*.docx)"], ["pdf", "PDF (*.pdf)"]].forEach(function (x) { var op = elx("option", null, x[1]); op.value = x[0]; kind.appendChild(op); });
      l3.appendChild(elx("span", null, "Save as type"));
      l3.appendChild(kind);
      kind.addEventListener("change", function () { ext.textContent = "." + kind.value; });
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
      (has("pdf") ? [l1, l3, l2, msg, row] : [l1, l2, msg, row]).forEach(function (x) { saveBox.appendChild(x); });
      function close() { saveBox.hidden = true; page.focus({ preventScroll: true }); showSel(); }
      function go() {
        var n = bareName(name.value), bad = badName(n);
        if (bad) { msg.textContent = bad; name.focus(); return; }
        if (kind.value === "pdf") {   // practice only: no file is made
          n = n.replace(/\.pdf$/i, "").trim() || "Document1";
          jobs.pdf = { name: n, folder: folder.value, text: pdfText(paras) };
          close();
          changed();
          say("Practice only: no file was made. In Word, you would now have " + n + ".pdf in " + folder.value + ", and your .docx file would stay as it was.");
          return;
        }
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
      ribbonButton("wd-rb-saveas", "Save As", "", "Save As: choose a new name or folder", function () { if (composing) { finish(); } if (env) { MORE.save(env, true); } else { openSave(); } });
      ribbon.insertBefore(ribbon.lastChild, undoBtn);
    }

    // --- What js/word-igcse.js can use of this page
    function moreEnv() {
      return { cfg: cfg, has: has, mount: mount, get root() { return root; }, get app() { return app; }, get page() { return page; }, get desk() { return desk; }, get toolBox() { return toolBox; }, get pageEl() { return pageEl; }, get ribbon() { return ribbon; },
        get paras() { return paras; }, set paras(v) { paras = v; }, get sel() { return sel; }, set sel(v) { sel = v; }, get saved() { return saved; }, set saved(v) { saved = v; }, get jobs() { return jobs; },
        get marks() { return marks; }, get composing() { return composing; }, get pics() { return picTools; }, get tabs() { return tabTools; }, get start() { return start; }, set lastKind(v) { lastKind = v; }, elx: elx, ribbonButton: ribbonButton, toolStart: toolStart, toolButton: toolButton, shutTool: shutTool, say: say, ready: ready, touched: touched, applyPara: applyPara,
        applyLook: applyLook, reach: reach, lookHere: lookHere, herePara: herePara, swapKeep: swapKeep, change: change, edit: edit, changed: changed, draw: draw, showSel: showSel, follow: follow, move: move, pick: pick, block: block,
        text: text, finish: finish, focused: focused, readSel: readSel, touchy: touchy, lineHtml: function (t, looks, pics) { if (pics) { picQueue = pics; } return lineHtml(t, looks); }, paint: paint, goTo: goTo, setHits: function (l, h) { hits = l; hit = h; } };
    }

    // --- Starting, saved work and Reset
    function setAll(code) {   // code: saved work, or "" for the starting page
      var e = readEdits(code, start);
      paras = e ? copy(e.paras) : copy(start);
      saved = e ? e.saved : startSaved(cfg);
      jobs = e ? e.jobs : {};
      pgTools.leave();
      undo = e ? [] : ((cfg.history || []).map(function (h) { return { p: startParas({ paras: h }), a: 0, b: 0 }; }));
      redo = [];
      sel = pgTools.any ? { a: 0, b: 0 } : { a: text().length, b: text().length };   // a document with pages opens on page 1
      lastKind = "";
      composing = false;
      saveBox.hidden = true;
      toolBox.hidden = true;
      pend = null;
      if (fontBar.any) { fontBar.closed(); fontBar.off(); }
      hits = [];
      hit = null;
      ignored = {};
      page.textContent = "";
      draw();
      showSel();
      return !!e;
    }
    if (fontBar.any) { fontBar.listen(); }
    setAll(o.edits || "");
    if (marks) { markBtn.setAttribute("aria-pressed", "true"); }

    return {
      root: root, tools: tools, say: say, finish: function () { if (composing) { finish(); } if (boxDone) { boxDone(); } },
      paras: function () { return paras; }, saved: function () { return saved; },
      jobs: function () { return jobs; },
      edits: function () { return writeEdits(paras, saved, start, startSaved(cfg), jobs); }, setEdits: setAll,
      apply: function (solution) {   // the help ladder's "Copy it into my editor". js/word-igcse.js: the finished page itself
        var s = MORE && solution && solution.paras ? MORE.finished(solution) : parseSolution(solution, start);
        undo.push({ p: paras, a: sel.a, b: sel.b });
        redo = [];
        paras = s.paras;
        if (s.save) { saved = { name: s.save.name, folder: s.save.folder, text: MORE ? MORE.stamp(paras) : textOf(paras) }; if (s.save.type) { saved.type = s.save.type; } }
        else if (saved) { saved.text = MORE ? MORE.stamp(paras) : textOf(paras); }
        jobs = s.jobs;
        pgTools.leave();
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

    function marks() { return runChecks(task.checks || [], pg.paras(), { saved: pg.saved(), selected: pg.selected(), jobs: pg.jobs() }); }
    if (box) { box.xlMark = function () { pg.finish(); return marks(); }; }   // a practice exam marks every task at the end

    submit.addEventListener("click", function () {
      var typing = kit.keyboardOpen ? kit.keyboardOpen() : false;
      pg.finish();
      typing = (kit.closeKeyboard ? kit.closeKeyboard() : false) || typing;
      if (box && box.examSaved && box.examSaved(result)) { pg.say("Submitted."); return; }   // a practice exam is on (Word Expert, js/excel-exam.js): no marks yet
      var results = marks();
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
      var go = function () { if (passed && kit.resultThenContinue) { kit.resultThenContinue(result); } else if (kit.reveal) { kit.reveal(result, false); } };   // a pass shows the result, then glides to Continue (the page is too tall to show both)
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
        solve: function (solution) { pg.apply(task.finish || solution); keep(pg.edits(), true); }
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
  if (DOC && !MORE) {   // with js/word-igcse.js: at the end of this file
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); }
  }

  // The certificate on the last lesson ("certificate": true in the section file): type a name, then print only the certificate.
  // Same markup and print rules as the Logo and HTML courses (generate.py pc_certificate, css .lc-cert and body.lc-print-cert).
  function initCertificate() {
    var box = DOC.querySelector("[data-lc-cert-box]");
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]");
    var name = box.querySelector("[data-lc-cert-name]");
    var print = box.querySelector("[data-lc-cert-print]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    function cleanUp() {
      DOC.body.classList.remove("lc-print-cert");
      var old = DOC.querySelector(".lc-print-copy");
      if (old) { old.parentNode.removeChild(old); }
    }
    print.addEventListener("click", function () {
      var copy = DOC.createElement("div");
      copy.className = "lc-print-copy";
      copy.appendChild(box.querySelector("[data-lc-cert]").cloneNode(true));
      copy.querySelector("[data-lc-cert]").removeAttribute("data-lc-cert");
      DOC.body.appendChild(copy);
      DOC.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initCertificate); } else { initCertificate(); }
  }

  var api = { colour: escHtml, editor: makeEditor, buildPage: buildPage, runChecks: runChecks, replace: replace, startParas: startParas, startSaved: startSaved, textOf: textOf,
    countWords: countWords, parseSolution: parseSolution, readEdits: readEdits, writeEdits: writeEdits, badName: badName, charBefore: charBefore,
    charAfter: charAfter, wordBefore: wordBefore, wordAfter: wordAfter, findAll: findAll, replaceAll: replaceAll, unpack: unpack,
    tidy: tidy, formatOf: formatOf, changeLook: changeLook, reshape: reshape, caseOf: caseOf, nextCase: nextCase, contrast: contrast, looksOf: looksOf,
    readPara: readPara, changePara: changePara, listMarks: listMarks, STYLES: STYLES, giveStyle: giveStyle, changeStyle: changeStyle, styleOf: styleOf, headings: headings,
    PIC: PIC, PICS: PICS, readPic: readPic, writePic: writePic, pictures: pictures, addCaption: addCaption, isStretched: isStretched,
    tables: tables, newTable: newTable, putTable: putTable, tableParas: tableParas, blockIn: blockIn, insertRow: insertRow, insertCol: insertCol, deleteLines: deleteLines, mergeCells: mergeCells,
    splitCell: splitCell, setBorders: setBorders, autoFit: autoFit, setWidth: setWidth, SHADES: SHADES,
    BRK: BRK, setupOf: setupOf, setPage: setPage, pagesOf: pagesOf, buildToc: buildToc, tocNumbers: tocNumbers, badToc: badToc, tocLines: tocLines, readPages: readPages, isToc: isToc };
  if (MORE) {
    api.k = { LOOK0: LOOK0, BASE: BASE, para: para, copy: copy, find: find, withStyles: withStyles, withPara: withPara, writePara: writePara, readLook: readLook, writeLook: writeLook, styleDef: styleDef, restyle: restyle, reform: reform, STYLES_BY_NAME: STYLES_BY_NAME,
      loose: loose, plain: plain, short: short, words: words, worded: worded, elx: elx, escHtml: escHtml, lineIcon: lineIcon, lookClass: lookClass, FONTS: FONTS, SIZES: SIZES, COLOURS: COLOURS, ALIGN: ALIGN, PAPER: PAPER, MARGINS: MARGINS, paperCm: paperCm, readSetup: readSetup, withSetup: withSetup,
      readCell: readCell, tableAt: tableAt, cellAt: cellAt, sortCells: sortCells, newCell: newCell, placeOfPara: placeOfPara, placeOfCell: placeOfCell, picIn: picIn, withPic: withPic, wholePic: wholePic, picStyle: picStyle, WRAPS: WRAPS, badName: badName, bareName: bareName, badFormat: badFormat, lettersIn: lettersIn, partsOf: partsOf,
      isBrk: isBrk, pdfText: pdfText, readPages: readPages, pack: pack, checkTables: checkTables, sameText: same, needCm: needCm, colNeeds: colNeeds, UI: DOC, PIC_DIR: PIC_DIR, headings: headings, restyleAll: giveStyle, isCaption: isCaption, putTable: putTable, readPic: readPic, blockOf: blockOf };
    MORE.init(api);
    if (DOC) { if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); } }
  }
  if (typeof window !== "undefined") { window.WordCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
