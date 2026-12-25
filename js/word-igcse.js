/* Word for IGCSE ICT (word-igcse/ pages, built by generate.py from content/word-igcse).
   More tools for the Word-style page of js/word-course.js (window.WordMore). It must load before js/word-course.js, which calls init() at its end.
   Word Basic and the PowerPoint courses do not load this file, so nothing here changes them.

   Parts of this file:
   1. More paragraph and text formats as data, and how the page draws them
   2. The layout of the pages: lines, columns, sections and page numbers, worked out from the letters, so every browser gives the same answer
   3. The paper: sheets, headers and footers in three parts, zoom, small pages, print box (pageTools)
   4. The tools: boxes with fields, menus, files, Save As with a file type, Screenshot (tools)
   5. Checks for Submit
   6. Styles with your own names: "styles" in tools gives the list of styles, New Style and Modify Style
   7. Breaks and columns: "breaks" and "cols" in tools

   Content format (content/word-igcse/section-N.json), more than in js/word-course.js:
     "page": {"flow": true, ...}   the pages of this file. Its header and footer are one text with tabs between the left, center and right part, and with fields:
                                   {FILENAME}, {FILENAME \p}, {DATE}, {TIME}, {PAGE} and {NUMPAGES}
     "tools": "open" with "files": [{"name", "paras", "page", "styles"}]   the Open box; "save" with "save"; "snip" Screenshot; "hf" header and footer; "print"; "setup"
     "finish"                      the finished page of a task: {"paras", "page", "styles", "saved", "jobs"}. "solution" then has the steps in words
   A paragraph format ("f") can also have: any number in ls, sb and sa; il, ir, fi, hg (indent from the left, from the right, first line, hanging, in cm); tb:l4|d12 (tab stops);
   bp, tp (place of the bullet and of the text, in cm); bu (bullet), nu (number style); kn, kl, nw (Keep with next, Keep lines together, no Widow/Orphan control); dc (drop cap lines);
   st:x-LC-Body (a style with its own name; a space is written _). A look can also have ac (All caps), lk:... (link) and bm:... (bookmark).
   Breaks are a paragraph with one of BREAKS. The settings of the section above a section break are in its "sx" (see readSec); those of the last section are in "page". */
(function () {
  "use strict";

  var W = null, K = null, STYLES = null;   // js/word-course.js: its functions, its inner parts and its styles
  var MORE = { init: init };
  function init(api) { W = api; K = api.k; STYLES = api.STYLES; K.LOOK0.ac = false; TOOLS.forEach(function (f) { if (f.init) { f.init(); } }); }
  function el(tag, cls, text) { return K.elx(tag, cls, text); }
  function r2(n) { return Math.round(n * 100) / 100; }

  /* ---------- 1. Formats as data ---------- */

  var NUMS = { il: [0, 15], ir: [0, 15], fi: [0, 10], hg: [0, 10], bp: [0, 15], tp: [0, 15], rh: [0, 20], dc: [2, 5] };   // number formats: the least and the most
  var WORDS = { bu: /^(disc|circle|square|arrow|tick|diamond)$/, nu: /^(123|abc|ABC|iii|III|123p|abcp)$/, tb: /^([lcrd]\d+(\.\d+)?\|?)+$/, va: /^[mb]$/, td: /^(up|dn)$/, bw: /^[\d.,]+$/, sx: /^[\d.,;/-]*$/ };
  var FLAGS = ["kn", "kl", "nw"], KEYS = Object.keys(NUMS).concat(Object.keys(WORDS));
  MORE.paraStart = function (o) { Object.keys(NUMS).forEach(function (k) { o[k] = k === "bp" || k === "tp" ? -1 : 0; }); Object.keys(WORDS).forEach(function (k) { o[k] = ""; }); FLAGS.forEach(function (k) { o[k] = false; }); };
  MORE.readPara = function (o, k, v, x) {   // one word of a paragraph format. true: it is done
    var n = Number(v);
    if (FLAGS.indexOf(x) >= 0) { o[x] = true; return true; }
    if (k === "ls" && n >= 0.5 && n <= 6 || (k === "sb" || k === "sa") && v !== "" && n >= 0 && n <= 200) { o[k] = n; return true; }
    if (NUMS[k]) { if (v !== "" && n >= NUMS[k][0] && n <= NUMS[k][1]) { o[k] = n; } return true; }
    if (WORDS[k]) { if (WORDS[k].test(v)) { o[k] = v; } return true; }
    if (k === "st" && /^x-/.test(v)) { own(v); o.st = v; return true; }
    return false;
  };
  MORE.writePara = function (o, out) {
    KEYS.forEach(function (k) { if (typeof o[k] === "number" ? o[k] > (k === "bp" || k === "tp" ? -1 : 0) : o[k]) { out.push(k + ":" + o[k]); } });
    FLAGS.forEach(function (k) { if (o[k]) { out.push(k); } });
  };
  MORE.readLook = function (o, x) { if (x === "ac") { o.ac = true; } else if (/^(lk|bm):/.test(x)) { o[x.slice(0, 2)] = x.slice(3); } };
  MORE.writeLook = function (o, out) { if (o.ac) { out.push("ac"); } ["lk", "bm"].forEach(function (k) { if (o[k]) { out.push(k + ":" + o[k]); } }); };

  // Styles with a name of their own: the key is "x-" and the name
  function styleKey(name) { return "x-" + name.trim().replace(/ /g, "_"); }
  function own(key) { if (!STYLES[key]) { var name = key.slice(2).replace(/_/g, " "); STYLES[key] = { name: name, l: "", f: "", own: true }; } return key; }
  MORE.ownStyles = function (styles) { Object.keys(styles || {}).forEach(function (k) { if (/^x-/.test(k)) { own(k); } }); };
  function keyByName(paras, name) {   // the key of a style with exactly this name, or ""
    return Object.keys(STYLES).filter(function (k) { return STYLES[k].name === name && (!STYLES[k].own || paras.styles && paras.styles[k]); })[0] || "";
  }

  var BULLETS = { disc: "\u2022", circle: "\u25e6", square: "\u25aa", arrow: "\u27a2", tick: "\u2713", diamond: "\u2756" };
  var NUMBERS = { "123": "1, 2, 3 with a full stop", "123p": "1, 2, 3 with a bracket", abc: "a, b, c", abcp: "a, b, c with a bracket", ABC: "A, B, C", iii: "i, ii, iii", III: "I, II, III" };
  function roman(n) { return ["", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv", "xvi", "xvii", "xviii", "xix", "xx"][Math.min(n, 20)]; }
  MORE.listMarks = function (paras) {   // as listMarks() in js/word-course.js, with the bullet shape and the number style of each paragraph
    var n = [0, 0, 0];
    return paras.map(function (p) {
      var o = W.readPara(p.f), v = o.lv, k, c;
      if (!o.li) { n = [0, 0, 0]; return ""; }
      for (k = v + 1; k < 3; k++) { n[k] = 0; }
      if (o.li === "bullet") { return BULLETS[o.bu] || ["\u2022", "\u25e6", "\u25aa"][v]; }
      n[v]++;
      k = o.nu || ["123", "abc", "iii"][v];
      c = String.fromCharCode(96 + Math.min(n[v], 26));
      return ({ "123": n[v], "123p": n[v], abc: c, abcp: c, ABC: c.toUpperCase(), iii: roman(n[v]), III: roman(n[v]).toUpperCase() })[k] + (/p$/.test(k) ? ")" : ".");
    });
  };

  // Where the lines of a paragraph start, in cm: {left, right, first (from left), hang (the place of the bullet, before the text)}
  function place(o) {
    if (o.li) { var b = o.bp >= 0 ? o.bp : 0.63 + 1.27 * o.lv, t = o.tp >= 0 ? o.tp : b + 0.63; return { left: t, right: o.ir, first: 0, hang: t - b }; }
    return { left: o.in * 1.27 + o.il + (o.hg || 0), right: o.ir, first: o.hg ? -o.hg : o.fi || (o.first ? 1.27 : 0), hang: 0 };
  }
  function tight(paras, i, o) { var q = paras[i + 1]; return !!o.li && o.sa === 8 && !!q && !!W.readPara(q.f).li; }   // no gap between list items, as in Word's List Paragraph style
  var INCSS = {};
  MORE.paraCss = function (p, i, paras, grid, paged) {   // the style of paragraph i. grid: the place of a table cell on the page
    var key = (p.f || "") + "|" + (tight(paras, i, W.readPara(p.f)) ? 1 : 0), o, g, css = INCSS[key];
    if (css === undefined) {
      o = W.readPara(p.f); g = place(o);
      css = "--wd-ls:" + r2(o.ls * 1.22) + ";--wd-sb:calc(" + o.sb + "*var(--pt));--wd-sa:calc(" + (/1$/.test(key) ? 0 : o.sa) + "*var(--pt))";
      if (g.left) { css += ";--wd-in:calc(" + r2(g.left) + "*var(--wd-cm))"; }
      if (g.first) { css += ";text-indent:calc(" + r2(g.first) + "*var(--wd-cm))"; }
      if (o.li) { css += ";--hg:calc(" + r2(-g.hang) + "*var(--wd-cm))"; }
      if (g.right) { css += ";padding-right:calc(" + r2(g.right) + "*var(--wd-cm))"; }
      INCSS[key] = css;
    }
    grid = grid || "";
    if (paged) { grid = grid.replace(/grid-(area|row):[^;]*;?/, ""); }
    return grid + (grid && !/;$/.test(grid) ? ";" : "") + css + (p.c ? MORE.cellCss(p) : "");
  };
  MORE.cellCss = function () { return ""; };   // tables: see TOOLS

  // Breaks: a paragraph with one character. Each of them is white space, so it is never a word of the page
  var BREAKS = { "\u1680": ["Section Break (Continuous)", "cont"], "\u205f": ["Section Break (Next Page)", "next"], "\u2000": ["Column Break", "col"], "\f": ["Page Break", "page"] };
  MORE.isBreak = function (p) { return p.t.length === 1 && p.t !== "\f" && !!BREAKS[p.t]; };
  function breakOf(p) { return p.t.length === 1 && BREAKS[p.t] ? BREAKS[p.t][1] : ""; }
  MORE.breakHtml = function (p) { return '<span class="wd-brk" data-brk="' + p.t + '" data-name="' + BREAKS[p.t][0] + '" contenteditable="false"></span>'; };

  /* The settings of a section, as one text: "columns,space between them,widths with /,line between;landscape;top,bottom,left,right margin;gutter" */
  function readSec(s, g) {
    var x = String(s || "").split(";"), c = (x[0] || "").split(","), m = (x[2] || "").split(",").map(Number), w = (c[2] || "").split("/").filter(Boolean).map(Number);
    var o = { cols: Math.max(1, Math.min(3, Number(c[0]) || 1)), gap: c[1] === undefined || c[1] === "" ? 1.25 : Number(c[1]), w: w, line: c[3] === "1", land: x[1] === "1", m: m.length === 4 && m.every(function (v) { return v >= 0; }) ? m : g ? g.m : [2.54, 2.54, 2.54, 2.54], gut: Number(x[3]) || 0 };
    if (o.w.length !== o.cols) { o.w = []; }
    return o;
  }
  function writeSec(o) { return [o.cols, o.gap, o.w.join("/"), o.line ? 1 : 0].join(",") + ";" + (o.land ? 1 : 0) + ";" + o.m.join(",") + ";" + o.gut; }
  MORE.readSetup = function (g, x) {   // the settings of the whole document (and of its last section)
    if (!x.flow) { return g; }
    g.flow = true;
    g.sx = typeof x.sx === "string" ? x.sx : "";
    if (x.sx === undefined && (x.cols || x.gutter)) { g.sx = writeSec({ cols: x.cols || 1, gap: x.gap === undefined ? 1.25 : x.gap, w: x.widths || [], line: false, land: g.land, m: g.m, gut: x.gutter || 0 }); }
    var line = function (t) { return [String(t || "").replace(/[\n\f\u000b\ufffc]/g, " ").slice(0, 240), "left"]; };
    g.h = line(x.h ? x.h[0] : x.header);
    g.f = line(x.f ? x.f[0] : x.footer);
    g.n = "";
    return g;
  };
  function sections(paras) {   // [{from, to, end: the break that ends it, set}]
    var g = W.setupOf(paras), out = [], from = 0;
    paras.forEach(function (p, i) {
      var b = breakOf(p);
      if (b === "cont" || b === "next") { out.push({ from: from, to: i, end: b, set: readSec(W.readPara(p.f).sx || writeSec(lastSec(g)), g) }); from = i + 1; }
    });
    out.push({ from: from, to: paras.length - 1, end: "", set: lastSec(g) });
    return out;
  }
  function lastSec(g) { var s = readSec(g.sx, g); s.land = g.land; s.m = g.m; return s; }
  function sectionAt(paras, i) { var n = 0; sections(paras).some(function (s, k) { n = k; return i >= s.from && i <= s.to; }); return n; }
  function setSection(paras, k, fn) {   // changes the settings of section k: fn(settings)
    var list = sections(paras), s = list[k], out = W.k.copy(paras);
    fn(s.set);
    if (s.end) { var p = out[s.to]; p.f = K.writePara(Object.assign(W.readPara(p.f), { sx: writeSec(s.set) })); return out; }
    return W.setPage(out, function (g) { g.land = s.set.land; g.m = s.set.m; g.sx = writeSec(s.set); });
  }
  function geometry(set, g) {   // the paper of a section and the place of its columns, in cm: {w, h, m, left, wide, cols: [{x, w}]}
    var p = K.PAPER[g.size], w = set.land ? p[2] : p[1], h = set.land ? p[1] : p[2], wide = Math.max(2, w - set.m[2] - set.m[3] - set.gut), cols = [], x = 0, k, one = (wide - set.gap * (set.cols - 1)) / set.cols;
    for (k = 0; k < set.cols; k++) { var cw = set.w[k] || one; cols.push({ x: x, w: cw }); x += cw + set.gap; }
    return { w: w, h: h, m: set.m, left: set.m[2] + set.gut, wide: wide, cols: cols, room: Math.max(3, h - set.m[0] - set.m[1]) };
  }

  /* ---------- 2. The layout ---------- */

  var PT = 0.03528, FACTOR = { times: 0.9, calibri: 0.91, verdana: 1.17, impact: 0.95, comic: 1.08 };   // PT: 1 point in cm. FACTOR: how wide a font is beside Arial
  function charEm(c) { return /[iljI.,:;'|!\u2019]/.test(c) ? 0.25 : /[ftr ()\-]/.test(c) ? 0.31 : /[mwMW]/.test(c) ? 0.83 : /[A-Z]/.test(c) ? 0.68 : 0.545; }
  function charCm(c, o) { return charEm(o.ac ? c.toUpperCase() : c) * (o.s || 12) * PT * (o.b ? 1.06 : 1) * (FACTOR[o.f] || 1) * (o.v ? 0.66 : 1); }
  var LINES = {};
  function linesOf(p, width, paras) {   // the lines of a paragraph in a column of this width: [{a, b, h}], and extra: height of pictures above and below
    var size = K.readLook(W.k.styleDef(paras, W.styleOf(p)).l).s || 12, key = width.toFixed(2) + "|" + size + "|" + (p.f || "") + "|" + JSON.stringify(p.m || 0) + "|" + p.t, out = LINES[key];
    if (out) { return out; }
    var o = W.readPara(p.f), g = place(o), looks = W.unpack(p).map(K.readLook), t = p.t, floats = [], y = 0, a = 0, x = 0, last = -1, big = 0, tall = 0, i, c, l, w, unit = 1.22 * o.ls * PT;
    out = [];
    var stops = (o.tb ? o.tb.split("|").filter(Boolean) : o.ts ? ["l" + o.ts] : []).map(function (s) { return { k: s.charAt(0), at: Number(s.slice(1)) }; });
    var avail = function () { var f = floats.filter(function (q) { return q.y + q.h > y + 0.05; }).reduce(function (m, q) { return m + q.w; }, 0); return Math.max(1.2, width - g.left - g.right - (out.length ? 0 : g.first) - f - (o.dc && out.length < o.dc ? 0.75 * o.dc * PT * 14 : 0)); };
    var end = function (b) { var h = Math.max((big || size) * unit, tall); out.push({ a: a, b: b, h: h }); y += h; a = b; x = 0; last = -1; big = 0; tall = 0; };
    for (i = 0; i < t.length; i++) {
      c = t.charAt(i); l = looks[i];
      if (c === "\u000b") { end(i + 1); continue; }
      if (c === W.PIC && l.pic) {
        var pic = W.readPic(l.pic), at = MORE.picPlace(pic);
        if (at === "float") { floats.push({ y: y, h: pic.h + 0.2, w: pic.w + 0.32 }); } else if (at === "block") { if (i > a) { end(i); } tall = pic.h; end(i + 1); } else if (at === "line") { x += pic.w; tall = Math.max(tall, pic.h); }
        continue;
      }
      if (c === "\t") {
        var here = x + g.left + (out.length ? 0 : g.first), s = stops.filter(function (q) { return q.at > here + 0.05; })[0];
        if (g.first < 0 && !out.length && here < g.left - 0.05 && !(s && s.at < g.left)) { x = -g.first; } else if (!s) { x = (Math.floor(here / 1.27 + 0.05) + 1) * 1.27 - g.left; } else if (s.k === "l") { x = s.at - g.left; } else {
          var seg = t.slice(i + 1).split(/[\t\u000b]/)[0], wide = seg.split("").reduce(function (n, q, k) { return n + charCm(q, looks[i + 1 + k]); }, 0);
          x = Math.max(x + 0.1, s.at - g.left - (s.k === "c" ? wide / 2 : wide));
        }
        last = i; continue;
      }
      w = charCm(c, l);
      if (!(c === " " || c === "\u00a0") && x + w > avail() + 0.001 && last >= a) { var from = last + 1; end(from); for (var k = from; k < i; k++) { x += charCm(t.charAt(k), looks[k]); big = Math.max(big, looks[k].s || 12); } }
      x += w;
      if (!l.v) { big = Math.max(big, l.s || 12); }
      if (c === " " || c === "-") { last = i; }
    }
    if (a < t.length || !out.length || /\u000b$/.test(t)) { end(t.length); }
    var low = floats.reduce(function (m, q) { return Math.max(m, q.y + q.h); }, 0);
    if (low > y) { out[out.length - 1].h += low - y; }
    out = out.map(function (q) { return { a: q.a, b: q.b, h: q.h }; });
    if (Object.keys(LINES).length > 4000) { LINES = {}; }
    LINES[key] = out;
    return out;
  }
  function cellHeight(x, w, paras) { var o = W.readPara(x.p.f); return o.td ? Math.max(1, K.needCm(x.p, true)) : linesOf(x.p, Math.max(0.6, w - 0.38), paras).reduce(function (n, l) { return n + l.h; }, 0) + (o.sb + o.sa) * PT + 0.16; }
  MORE.cellHeight = cellHeight;

  function unitsOf(paras, s, geo) {   // what fills a section: paragraphs with their lines, and table rows
    var out = [], width = geo.cols[0].w, i;
    for (i = s.from; i <= s.to; i++) {
      var p = paras[i], o = W.readPara(p.f), b = breakOf(p), t = p.c ? K.tableAt(paras, i) : null;
      if (t) {
        var row = t.cells[i - t.at].r, list = [], h = 0;
        for (; i <= s.to && i < t.at + t.n && t.cells[i - t.at].r === row; i++) {
          var x = t.cells[i - t.at], q = W.readPara(x.p.f);
          list.push(i);
          h = Math.max(h, q.rh, x.rs > 1 ? 0 : cellHeight(x, t.w.slice(x.c, x.c + x.cs).reduce(function (m, n) { return m + n; }, 0), paras));
        }
        i--;
        var up = t.cells.some(function (x) { return x.r < row && x.r + x.rs > row; }), next = row + 1 < t.rows;
        out.push({ cells: list, h: h, sb: 0, sa: 0, kn: next && list.some(function (k) { return W.readPara(paras[k].f).kn; }) || up && false, at: t.at });
      } else if (b) { out.push({ i: i, brk: b, h: 0, sb: 0, sa: 0 }); }
      else { out.push({ i: i, lines: linesOf(p, width, paras), sb: o.sb * PT, sa: (tight(paras, i, o) ? 0 : o.sa) * PT, kn: o.kn || !!K.words(p.t) && /^h[12]$/.test(o.st), kl: o.kl, nw: o.nw }); }
    }
    return out;
  }
  /* Puts the units into columns. from: {page, y (used on that page)}, limit: the height of the columns on page "last". Returns {frags, page, y} */
  function fill(units, geo, from, limit, sec, last) {
    var col = 0, page = from.page, top = from.y, y = 0, low = 0, frags = [], after = 0, n = geo.cols.length;
    var room = function () { return (page === last && limit ? limit : geo.room - top) - y; };
    var next = function (whole) { low = Math.max(low, y); col++; y = 0; after = 0; if (col >= n || whole) { col = 0; page++; top = 0; low = 0; } };
    var add = function (f, h) { f.page = page; f.col = col; f.sec = sec; f.y = y; frags.push(f); y += h; };
    units.forEach(function (u) {
      if (u.brk) { add({ i: u.i, a: 0, b: 1, brk: true }, 0); if (u.brk === "col") { next(); } else if (u.brk === "page") { next(true); } return; }
      var gap = y > 0.001 || !frags.length ? after + u.sb : 0, h, k, a = 0, left;
      if (u.cells) {
        h = u.h;
        if ((y > 0.001 || top) && after + h > room() + 0.01) { carry(); }
        add({ cells: u.cells, i: u.cells[0], a: 0, b: 0, u: u, gap: y > 0.001 ? after : 0 }, (y > 0.001 ? after : 0) + h);
        after = 0; return;
      }
      left = u.lines;
      for (;;) {
        var space = room() - gap, fit = 0, sum = 0;
        for (k = a; k < left.length && sum + left[k].h <= space + 0.01; k++) { sum += left[k].h; fit++; }
        var rest = left.length - a;
        if (fit < rest) {
          if (u.kl && (y > 0.001 || top)) { fit = 0; }
          if (!u.nw && left.length > 1) { if (fit === 1 && a === 0 && (y > 0.001 || top)) { fit = 0; } if (rest - fit === 1) { fit -= 1; if (fit === 1 && a === 0) { fit = 0; } } }
          if (fit <= 0 && y < 0.001 && !top) { fit = Math.max(1, Math.min(rest, 1)); sum = left[a].h; }
          if (fit > 0) { sum = 0; for (k = a; k < a + fit; k++) { sum += left[k].h; } }
        }
        if (fit > 0) { add({ i: u.i, a: a, b: a + fit, n: left.length, u: u, gap: a ? 0 : gap }, (a ? 0 : gap) + sum); a += fit; }
        if (a >= left.length) { break; }
        if (!a) { carry(); gap = y > 0.001 ? after + u.sb : 0; } else { next(); gap = 0; }
      }
      after = u.sa;
    });
    function carry() {   // the next unit starts a new column. Paragraphs above it with Keep with next go too
      var back = [], f, at = frags.length ? { page: page, col: col } : null;
      while (at && frags.length > 1) {
        f = frags[frags.length - 1];
        var q = frags[frags.length - 2];
        if (!f.u || !f.u.kn || f.a || f.page !== at.page || f.col !== at.col || q.page !== at.page || q.col !== at.col) { break; }
        back.unshift(frags.pop());
      }
      if (back.length) { y = back[0].y; }
      next();
      back.forEach(function (x) { var h = x.u.cells ? x.u.h : x.u.lines.reduce(function (m, l) { return m + l.h; }, 0), gp = y > 0.001 ? after + x.u.sb : 0; add(x.cells ? { cells: x.cells, i: x.i, a: 0, b: 0, u: x.u, gap: gp } : { i: x.i, a: 0, b: x.b, n: x.n, u: x.u, gap: gp }, gp + h); after = x.u.sa; });
    }
    return { frags: frags, page: page, y: top + Math.max(low, y), after: after };
  }
  var LAID = typeof WeakMap === "function" ? new WeakMap() : null;
  function layout(paras) {   // {frags, of: [the page of each paragraph], n, secs, geos, first: [the section that gives each page its paper]}
    var key = K.textKey ? K.textKey(paras) : W.textOf(paras) + W.looksOf(paras), old = LAID && LAID.get(paras);
    if (old && old.key === key) { return old; }
    var g = W.setupOf(paras), secs = sections(paras), at = { page: 0, y: 0 }, out = { key: key, frags: [], of: [], secs: secs, geos: [], first: [0], lead: [] }, was = null;
    secs.forEach(function (s, k) {
      var geo = geometry(s.set, g), units = unitsOf(paras, s, geo), res, prev = secs[k - 1];
      if (prev && (prev.end === "next" || was.w !== geo.w || was.m[0] !== geo.m[0] || was.m[1] !== geo.m[1])) { at = { page: at.page + 1, y: 0 }; }
      if (at.y) { at.y += at.after || 0; out.lead[k] = at.after || 0; }   // the space after the last paragraph above this section
      res = fill(units, geo, at, 0, k, -1);
      if (s.end === "cont" && geo.cols.length > 1) {   // Word makes the columns the same length above a continuous break (on the last page of the section)
        for (var h = 0.6, end = res.page, top = end === at.page ? at.y : 0, again; h < geo.room - top; h += 0.2) { again = fill(units, geo, at, h, k, end); if (again.page === end) { res = again; break; } }
      }
      res.frags.forEach(function (f) { out.frags.push(f); (f.cells || [f.i]).forEach(function (i) { if (out.of[i] === undefined) { out.of[i] = f.page; } }); if (out.first[f.page] === undefined) { out.first[f.page] = k; } });
      out.geos.push(geo);
      at = { page: res.page, y: res.y, after: res.after };
      was = geo;
    });
    out.n = at.page + 1;
    for (var k = 0; k < out.n; k++) { if (out.first[k] === undefined) { out.first[k] = secs.length - 1; } }
    if (LAID) { LAID.set(paras, out); }
    return out;
  }
  MORE.pagesOf = function (paras) { var l = layout(paras); return { of: l.of, n: l.n }; };
  MORE.picPlace = function (o) { return o.wrap === "left" || o.wrap === "right" ? "float" : o.wrap === "top" ? "block" : "line"; };
  MORE.picHtml = function (o) {
    var s = K.picStyle(o), alt = (o.deco ? "" : o.alt || W.PICS[o.name][0] + " (this picture has no alt text)").replace(/[<>]/g, " ").replace(/&/g, "&amp;").replace(/"/g, "&quot;");
    return '<span class="wd-pic wd-pic-' + o.wrap + '" data-pic="' + o.name + '" contenteditable="false" style="' + s[0] + '"><img src="' + MORE.picSrc(o.name) + '" alt="' + alt + '" draggable="false" style="' + s[1] + '"></span>';
  };
  MORE.picSrc = function (name) { return K.PIC_DIR + name + ".svg"; };

  /* ---------- 3. The paper ---------- */

  function two(n) { return (n < 10 ? "0" : "") + n; }
  function fieldText(code, c) {   // {PAGE} -> what the field shows. c: {name, folder, k, n}
    var d = new Date();
    if (/^FILENAME/.test(code)) { return (/\\p/.test(code) ? "C:\\Users\\Sam\\" + (c.folder || "Documents") + "\\" : "") + c.name; }
    if (/^DATE/.test(code)) { return two(d.getDate()) + "/" + two(d.getMonth() + 1) + "/" + d.getFullYear(); }
    if (/^TIME/.test(code)) { return two(d.getHours()) + ":" + two(d.getMinutes()); }
    return code === "PAGE" ? String(c.k + 1) : code === "NUMPAGES" ? String(c.n) : "{" + code + "}";
  }
  function hfParts(t) { var x = String(t || "").split("\t"); return [x[0] || "", x[1] || "", x.slice(2).join(" ") || ""]; }
  function hfHtml(g, on, c) {
    return hfParts(g[on][0]).map(function (t, k) { return '<span class="wd-hf3-' + "lcr".charAt(k) + '">' + K.escHtml(t).replace(/\{ *([A-Z]+(?: \\p)?) *\}/g, function (m, code) { return '<span class="wd-field-in">' + K.escHtml(fieldText(code, c)) + "</span>"; }) + "</span>"; }).join("");
  }
  function docName(env) { var s = env.saved; return s ? s.name + "." + (s.type || "docx") : env.jobs.opened || (env.cfg.save && env.cfg.save.name || "Document1") + (env.cfg.save && env.cfg.save.name ? ".docx" : ""); }

  /* The page tools for a document with "flow": the same parts as pageTools() in js/word-course.js. Every paragraph has a place on the paper; one that goes on in the
     next column or page is drawn in two parts (.wd-frag) */
  MORE.pageTools = function (env) {
    var bar = el("div", "wd-pgbars"), strip = el("div", "wd-strip"), paper = el("div", "wd-paper"), sheets = el("div", "wd-sheets"), hfRow = el("div", "wd-ribbon wd-picbar"), boxes = [], hf = null, spots = [], S = 30, zoom = 0, GAP = 18, B = {}, view = null, codes = false;
    var has = env.has;
    sheets.setAttribute("aria-hidden", "true");
    strip.setAttribute("role", "group");
    strip.setAttribute("aria-label", "Your pages");
    hfRow.setAttribute("role", "group");
    hfRow.setAttribute("aria-label", "Header & Footer");
    hfRow.appendChild(el("span", "wd-picbar-name", "Header & Footer"));
    hfRow.hidden = true;
    ["Left", "Center", "Right"].forEach(function (w, k) {
      var i = el("input", "wd-hf-input");
      i.type = "text"; i.maxLength = 90; i.autocomplete = "off"; i.spellcheck = false; i.hidden = true;
      i.style.textAlign = w.toLowerCase();
      i.addEventListener("focus", function () { if (hf) { hf.at = k; } });
      i.addEventListener("input", typed);
      i.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); B.shut.click(); } else if (e.key === "Enter") { e.preventDefault(); } });
      boxes.push(i);
    });
    function set(fn, done) { var next = W.setPage(K.copy(env.paras), fn); next.styled = true; if (env.swapKeep(next)) { env.say(done); } else { env.say("It was like that already."); } env.showSel(); }
    function typed() {   // all the typing in one visit is one step for Undo
      if (!hf) { return; }
      var t = boxes.map(function (b) { return b.value.replace(/\t/g, " "); }).join("\t").replace(/\t+$/, ""), next = W.setPage(K.copy(env.paras), function (g) { g[hf.on][0] = t; });
      if (hf.step) { env.paras = next; env.changed(); return; }
      next.styled = true;
      if (env.swapKeep(next)) { hf.step = true; }
    }
    function putField(code) { var b = boxes[hf.at], a = b.selectionStart, z = b.selectionEnd; b.value = b.value.slice(0, a) + code + b.value.slice(z); typed(); b.focus({ preventScroll: true }); b.setSelectionRange(a + code.length, a + code.length); }
    function word(on) { return on === "h" ? "header" : "footer"; }
    function edithf(on, k) {
      if (env.composing) { env.finish(); }
      env.shutTool(false);
      hf = { on: on, k: k === undefined ? layout(env.paras).of[K.find(env.paras, env.sel.a).i] || 0 : k, at: 0, step: false };
      hfRow.hidden = false;
      boxes.forEach(function (b, n) { b.hidden = false; b.value = hfParts(W.setupOf(env.paras)[on][0])[n]; b.setAttribute("aria-label", (on === "h" ? "Header, " : "Footer, ") + ["left", "center", "right"][n]); });
      env.page.classList.add("is-dim");
      show();
      var s = spots[hf.k];
      if (s) { env.desk.scrollTop = on === "h" ? s.top - 10 : s.bottom - env.desk.clientHeight + 60; }
      boxes[0].focus({ preventScroll: true });
      var r = boxes[0].getBoundingClientRect(), low = window.visualViewport ? window.visualViewport.height : window.innerHeight;
      if (r.bottom > low - 20 || r.top < 90) { window.scrollBy({ top: r.top - low / 2, behavior: "instant" }); }
      env.say("The " + word(on) + " has three places: left, center and right. A field shows its code here, such as {PAGE}. Click Close to see the result.");
    }
    function leave() { if (!hf) { return; } hf = null; hfRow.hidden = true; boxes.forEach(function (b) { b.hidden = true; }); env.page.classList.remove("is-dim"); show(); }
    var ui = kit(env, B);
    if (has("hf")) {
      var ins = ui.group("Insert");
      [["h", "Header"], ["f", "Footer"]].forEach(function (x) {
        ui.menu(ins, "hf" + x[0], x[1], x[1], function () { return [{ label: "Edit " + x[1], go: function () { edithf(x[0]); } }, { label: "Remove " + x[1], go: function () { leave(); set(function (g) { g[x[0]] = ["", "left"]; }, "The " + word(x[0]) + " is empty."); } }]; });
      });
      bar.appendChild(ins);
      ui.menu(hfRow, "align", "Insert Alignment Tab", "Insert Alignment Tab", function () { return ["Left", "Center", "Right"].map(function (w, k) { return { label: w, stay: true, go: function () { boxes[k].focus({ preventScroll: true }); env.say("You are at the " + (k === 1 ? "center" : w.toLowerCase() + " margin") + " now."); } }; }); });
      ui.menu(hfRow, "info", "Document Info", "Document Info", function () { return [{ label: "File Name", stay: true, go: function () { putField("{FILENAME}"); env.say("The file name is added as a field."); } }, { label: "File Path", stay: true, go: function () { putField("{FILENAME \\p}"); env.say("The file path is added: the folders and the file name."); } }]; });
      ui.button(hfRow, "date", "Date & Time", "Date & Time", function () {
        var at = hf.at, now = { k: 0, n: 1, name: "" }, d = fieldText("DATE", now), t = fieldText("TIME", now);
        ui.form("Date and Time", [{ k: "f", label: "Available formats", type: "pick", v: "DATE", opts: [["DATE", d], ["TIME", t]] }, { k: "auto", label: "Update automatically", type: "tick", v: false }], function (v) {
          hf.at = at;
          putField(v.auto ? "{" + v.f + "}" : v.f === "DATE" ? d : t);
          env.say(v.auto ? "A field is added. Word changes it to the current " + (v.f === "DATE" ? "date" : "time") + "." : "Normal text is added. It will not change.");
        }, { back: function () { boxes[at].focus({ preventScroll: true }); } });
      });
      ui.menu(hfRow, "num", "Page Number", "Page Number", function () {
        var all = function (t, w) { return { label: w, stay: true, go: function () { boxes.forEach(function (b, k) { b.value = k === 1 ? t : ""; }); typed(); boxes[1].focus({ preventScroll: true }); env.say("Word put a new " + word(hf.on) + " here. Any other text in it has gone. Undo brings it back."); } }; };
        return [{ label: "Current Position: Plain Number", stay: true, go: function () { putField("{PAGE}"); env.say("The page number is where your cursor was."); } }, { label: "Current Position: Page X of Y", stay: true, go: function () { putField("Page {PAGE} of {NUMPAGES}"); env.say("The page number and the number of pages are where your cursor was."); } },
          all("{PAGE}", (hf.on === "h" ? "Top" : "Bottom") + " of Page: Plain Number 2"), all("Page {PAGE} of {NUMPAGES}", (hf.on === "h" ? "Top" : "Bottom") + " of Page: Page X of Y")];
      });
      ui.button(hfRow, "codes", "Field codes", "Show or hide field codes (Alt + F9)", function () { codes = !codes; B.codes.setAttribute("aria-pressed", codes ? "true" : "false"); show(); env.say(codes ? "Every page shows the codes of the fields." : "Every page shows the results of the fields."); });
      B.codes.setAttribute("aria-pressed", "false");
      ui.button(hfRow, "go", "Go to Footer", "", function () { edithf(hf.on === "h" ? "f" : "h", hf.k); });
      ui.button(hfRow, "shut", "Close Header and Footer", "Close Header and Footer (Esc)", function () { codes = false; B.codes.setAttribute("aria-pressed", "false"); leave(); env.shutTool(!env.touchy()); env.say("You are back in the main text."); });
    }
    PAGE_TOOLS.forEach(function (f) { f(env, ui, bar, { set: set }); });
    if (has("print")) {
      var file = ui.group("File");
      ui.button(file, "print", "Print", "Print and preview", function () {
        if (!ui.start("print", "Print")) { return; }
        var box = el("div", "wd-print"), row = el("p", "wd-savebox-buttons");
        view = { k: 0, el: el("div", "wd-print-view"), sheet: el("div", "wd-print-sheet"), name: el("span", "wd-print-name") };
        var nav = el("p", "wd-print-nav"), back = el("button", "wd-key", "\u25c0"), on = el("button", "wd-key", "\u25b6");
        back.type = on.type = "button";
        back.setAttribute("aria-label", "Page before");
        on.setAttribute("aria-label", "Next page");
        back.addEventListener("click", function () { view.k--; preview(); });
        on.addEventListener("click", function () { view.k++; preview(); });
        view.back = back; view.on = on;
        [back, view.name, on].forEach(function (x) { nav.appendChild(x); });
        view.el.appendChild(view.sheet); view.el.appendChild(nav);
        row.appendChild(el("span", "wd-print-note", "This is for practice. Nothing is printed. "));
        env.toolButton(row, "Close", false, function () { env.shutTool(!env.touchy()); });
        box.appendChild(view.el); env.toolBox.appendChild(box); env.toolBox.appendChild(row);
        env.jobs.looked = true;
        preview();
      });
      bar.appendChild(file);
    }
    bar.appendChild(hfRow);
    function preview() {
      var n = layout(env.paras).n, s;
      view.k = Math.max(0, Math.min(n - 1, view.k));
      s = spots[view.k];
      view.name.textContent = "Page " + (view.k + 1) + " of " + n;
      view.back.disabled = view.k === 0;
      view.on.disabled = view.k === n - 1;
      view.sheet.textContent = "";
      if (s) { view.sheet.appendChild(mini(view.k, Math.min(1, (view.el.clientWidth - 4) / s.w, 420 / (s.bottom - s.top)))); }
    }

    // A small copy of page k. scale: beside the page on the screen
    function mini(k, scale) {
      var s = spots[k], box = el("div", "wd-mini"), inner = el("div", "wd-page is-paged is-flow wd-mini-flow"), sh = sheets.children[k];
      box.style.width = s.w * scale + "px";
      box.style.height = (s.bottom - s.top) * scale + "px";
      inner.style.cssText = env.page.style.cssText + ";min-height:0;width:" + paper.offsetWidth + "px;transform:scale(" + scale + ") translate(" + -s.left + "px," + -s.top + "px)";
      if (sh) { inner.appendChild(sh.cloneNode(true)); }
      Array.prototype.forEach.call(env.page.children, function (p) {
        if (p.classList.contains("is-split")) { if (Array.prototype.some.call(p.children, function (f) { return Number(f.getAttribute("data-k")) === k; })) { inner.appendChild(p.cloneNode(true)); } } else if (Number(p.getAttribute("data-k")) === k) { inner.appendChild(p.cloneNode(true)); }
      });
      inner.querySelectorAll("[contenteditable]").forEach(function (x) { x.removeAttribute("contenteditable"); });
      box.appendChild(inner);
      return box;
    }
    var timer = 0;
    function drawStrip() {
      strip.textContent = "";
      spots.forEach(function (s, k) {
        var b = el("button", "wd-thumb");
        b.type = "button";
        b.setAttribute("aria-label", "Go to page " + (k + 1));
        b.setAttribute("data-k", k);
        b.appendChild(mini(k, 120 / (S * 29.7)));
        b.appendChild(el("span", null, String(k + 1)));
        strip.appendChild(b);
      });
      here();
    }
    function here() { var at = layout(env.paras).of[K.find(env.paras, env.sel.a).i] || 0; Array.prototype.forEach.call(strip.children, function (b, k) { b.classList.toggle("is-here", k === at); }); return at; }
    strip.addEventListener("click", function (e) { var b = e.target.closest(".wd-thumb"), s = b && spots[Number(b.getAttribute("data-k"))]; if (s) { env.desk.scrollTo({ top: Math.max(0, s.top), behavior: "auto" }); env.say("Page " + (Number(b.getAttribute("data-k")) + 1) + " is showing."); } });

    function put() {   // puts the sheets and every paragraph in their places
      var room = env.desk.clientWidth - 30, page = env.page;
      if (!env.desk.clientWidth || page.children.length !== env.paras.length) { return; }   // this step is not on the screen yet
      var l = layout(env.paras), g = W.setupOf(env.paras), wide = l.geos.reduce(function (m, q) { return Math.max(m, q.w); }, 0), size;
      S = Math.round((zoom ? zoom : Math.max(30, Math.min(38, room / Math.min(wide, 21)))) * 10) / 10;
      size = r2(S * 12 * PT);
      page.style.fontSize = size + "px";
      page.style.setProperty("--S", S + "px");
      page.style.setProperty("--pt", r2(S * PT) + "px");
      paper.style.width = wide * S + "px";
      paper.style.maxWidth = "none";
      sheets.style.fontSize = size + "px";
      // Paragraphs in two or more parts
      var parts = {};
      l.frags.forEach(function (f) { if (!f.cells) { (parts[f.i] = parts[f.i] || []).push(f); } });
      if (!env.composing) {
        var cl = null;
        env.paras.forEach(function (p, i) {
          var n = page.children[i], x = parts[i];
          n.classList.toggle("is-split", !!x && x.length > 1);
          if (!x || x.length < 2) { return; }
          cl = cl || env.paint();
          var lines = linesOf(p, l.geos[x[0].sec].cols[0].w, env.paras), h = x.map(function (f) { var a = lines[f.a].a, b = lines[f.b - 1].b; return '<span class="wd-frag" data-k="' + f.page + '">' + env.lineHtml(p.t.slice(a, b), cl[i] ? cl[i].slice(a, b).concat([""]) : null) + "</span>"; }).join("");
          if (n.innerHTML !== h) { n.innerHTML = h; }
        });
      }
      // Widths first, then heights, then places
      var jobs = [], nodeOf = function (f) { var x = parts[f.i]; return x.length > 1 && page.children[f.i].classList.contains("is-split") ? page.children[f.i].children[x.indexOf(f)] : page.children[f.i]; };
      l.frags.forEach(function (f) {
        var geo = l.geos[f.sec], c = geo.cols[f.col], x0 = (wide - geo.w) / 2 + geo.left + c.x;
        (f.cells || [f.i]).forEach(function (i) {
          var o = W.readPara(env.paras[i].f), q = place(o), n = f.cells ? page.children[i] : nodeOf(f), left = x0, w = c.w, cell = null;
          if (f.cells) { var t = K.tableAt(env.paras, i); cell = t.cells[i - t.at]; left += t.w.slice(0, cell.c).reduce(function (m, v) { return m + v; }, 0); w = t.w.slice(cell.c, cell.c + cell.cs).reduce(function (m, v) { return m + v; }, 0); n.style.height = "auto"; }
          else { left += q.left; w -= q.left; }
          n.style.position = "absolute";
          n.style.left = left * S + "px";
          n.style.width = w * S + (cell ? 1 : 0) + "px";
          n.setAttribute("data-k", f.page);
          jobs.push({ f: f, n: n, i: i, cell: cell });
        });
      });
      Object.keys(parts).forEach(function (i) { var n = page.children[i]; if (n.classList.contains("is-split")) { n.style.position = "absolute"; n.style.left = "0"; n.style.top = "0"; n.style.width = "100%"; } });
      if (MORE.fitTabs) { MORE.fitTabs(page, env.paras, S); }
      jobs.forEach(function (j) { j.h = j.n.offsetHeight; });
      var Y = 0, k = 0, y = null, band = -1, base = 0, colY = [], low = 0, tops = [], spanned = [], lined = [], now = null;
      var foot = function () { var geo = l.geos[l.first[k]], end = Math.max(Y + geo.h * S, low + Math.max(12, geo.m[1] * S)); spots[k] = { top: Y, bottom: end, left: (wide - geo.w) / 2 * S, w: geo.w * S, geo: geo }; Y = end + GAP; };
      spots = [];
      var at = 0;
      while (at < jobs.length) {
        var f = jobs[at].f, list = [], geo;
        while (at < jobs.length && jobs[at].f === f) { list.push(jobs[at]); at++; }
        while (f.page > k) { foot(); k++; band = -1; }
        geo = l.geos[f.sec];
        if (band !== f.sec) { base = band < 0 ? Y + geo.m[0] * S : low + (l.lead[f.sec] || 0) * S; band = f.sec; colY = []; low = base; now = l.secs[f.sec].set.line && geo.cols.length > 1 ? { k: k, geo: geo, a: base, b: base } : null; if (now) { lined.push(now); } }
        if (colY[f.col] === undefined) { colY[f.col] = base; }
        y = colY[f.col] + (f.gap || 0) * S;
        if (f.cells) {
          var h = Math.max.apply(null, [f.u.h * S * 0.5].concat(list.map(function (j) { return j.cell.rs > 1 ? 0 : Math.max(j.h, W.readPara(env.paras[j.i].f).rh * S); })));
          list.forEach(function (j) { tops.push([j.n, y, j.cell.rs > 1 ? null : h]); if (j.cell.rs > 1) { spanned.push({ j: j, y: y, left: j.cell.rs }); } });
          y += h - 1;
          spanned.forEach(function (x) { if (x.left > 0) { x.left--; x.end = y + 1; } });
        } else { tops.push([list[0].n, y, null]); y += f.brk ? 0 : list[0].h; }
        colY[f.col] = y;
        low = Math.max(low, y);
        if (now) { now.b = low; }
      }
      foot();
      while (k + 1 < l.n) { k++; low = 0; foot(); }
      spanned.forEach(function (x) { tops.push([x.j.n, x.y, x.end - x.y]); });
      tops.forEach(function (x) { x[0].style.top = Math.round(x[1] * 10) / 10 + "px"; if (x[2] !== null) { x[0].style.height = x[2] + "px"; } });
      paper.style.height = page.style.height = Y - GAP + "px";
      while (sheets.children.length < spots.length) { var d = el("div", "wd-sheet"); d.appendChild(el("div", "wd-hf3")); d.appendChild(el("div", "wd-hf3")); sheets.appendChild(d); }
      while (sheets.children.length > spots.length) { sheets.removeChild(sheets.lastChild); }
      var name = docName(env);
      lined.forEach(function (x) { if (spots[x.k]) { spots[x.k].lines = (spots[x.k].lines || []).concat([x]); } });
      spots.forEach(function (s, n) {
        var d = sheets.children[n], m = s.geo.m, side = { left: s.geo.left * S + "px", right: m[3] * S + "px" };
        d.style.cssText = "top:" + s.top + "px;height:" + (s.bottom - s.top) + "px;left:" + s.left + "px;width:" + s.w + "px";
        ["h", "f"].forEach(function (on, q) {
          var e = d.children[q], html = hf && hf.on === on && hf.k === n ? "" : codes ? hfParts(g[on][0]).map(function (t, z) { return '<span class="wd-hf3-' + "lcr".charAt(z) + '">' + K.escHtml(t.replace(/\{ */g, "{ ").replace(/ *\}/g, " }")) + "</span>"; }).join("") : hfHtml(g, on, { k: n, n: spots.length, name: name, folder: env.saved && env.saved.folder });
          if (e.innerHTML !== html) { e.innerHTML = html; }
          e.style.left = side.left; e.style.right = side.right;
          e.style[on === "h" ? "top" : "bottom"] = Math.min(1.25, m[on === "h" ? 0 : 1] / 2) * S + "px";
        });
        while (d.children.length > 2) { d.removeChild(d.lastChild); }
        (s.lines || []).forEach(function (x) { x.geo.cols.slice(1).forEach(function (c, q) { var e = el("div", "wd-colline"); e.style.cssText = "left:" + (x.geo.left + (x.geo.cols[q].x + x.geo.cols[q].w + c.x) / 2) * S + "px;top:" + (x.a - s.top) + "px;height:" + (x.b - x.a) + "px"; d.appendChild(e); }); });
      });
      if (hf) {
        hf.k = Math.min(hf.k, spots.length - 1);
        var s = spots[hf.k], x0 = s.left + s.geo.left * S, w3 = (s.w - s.geo.left * S - s.geo.m[3] * S) / 3;
        boxes.forEach(function (b, n) { b.style.left = x0 + n * w3 + "px"; b.style.width = w3 - 4 + "px"; b.style.top = (hf.on === "h" ? s.top + 8 : s.bottom - 42) + "px"; });
      }
    }
    function show() {
      var l = layout(env.paras);
      put();
      env.pageEl.textContent = "Page " + (here() + 1) + " of " + l.n;
      if (hf) { B.go.firstChild.textContent = hf.on === "h" ? "Go to Footer" : "Go to Header"; B.go.setAttribute("aria-label", B.go.textContent); hfParts(W.setupOf(env.paras)[hf.on][0]).forEach(function (t, n) { if (boxes[n].value !== t && boxes[n].value.replace(/\t/g, " ") !== t) { boxes[n].value = t; } }); }
      clearTimeout(timer);
      timer = setTimeout(function () { if (env.desk.clientWidth) { drawStrip(); if (view && ui.open() === "print") { preview(); } } }, 150);
    }
    function cut(kind) {   // puts a break at the cursor. kind: a key of BREAKS
      env.ready();
      var f = K.find(env.paras, env.sel.a), p = env.paras[f.i], out, at, b = K.para({ t: kind });
      if (p.c) { env.say("Click outside the table first.", true); return false; }
      if (p.k) { env.say("That text is locked. Click above it or below it first.", true); return false; }
      if (/cont|next/.test(BREAKS[kind][1])) { b.f = "sx:" + writeSec(sections(env.paras)[sectionAt(env.paras, f.i)].set); }
      out = K.copy(env.paras);
      if (f.o === 0) { out.splice(f.i, 0, b); at = f.i + 1; }
      else if (f.o === p.t.length) { out.splice(f.i + 1, 0, b); at = f.i + 2; if (!out[at] || out[at].c) { out.splice(at, 0, K.para("")); } }
      else { out = W.replace(out, env.sel.a, env.sel.a, "\n"); out.splice(f.i + 1, 0, b); at = f.i + 2; }
      env.swapKeep(out);
      env.sel = { a: K.placeOfPara(env.paras, at), b: K.placeOfPara(env.paras, at) };
      env.draw(); env.showSel(); env.follow();
      env.say(BREAKS[kind][0] + ": done. Click \u00b6 to see it.");
      return true;
    }
    function erase(how) {   // Backspace and Delete take away a break with its line
      var f = K.find(env.paras, env.sel.a), p = env.paras[f.i], i = -1, n, out, a;
      if (env.sel.b - env.sel.a <= 1 && breakOf(p) && (env.sel.b > env.sel.a || (how === "back" ? f.o === 1 : f.o === 0))) { i = f.i; }
      else if (env.sel.a !== env.sel.b) { return false; }
      else if (how === "back" && f.o === 0 && f.i && breakOf(env.paras[f.i - 1])) { i = f.i - 1; }
      else if (how === "fwd" && f.o === p.t.length && env.paras[f.i + 1] && breakOf(env.paras[f.i + 1])) { i = f.i + 1; }
      if (i < 0) { return false; }
      n = BREAKS[env.paras[i].t][0];
      out = K.copy(env.paras);
      out.splice(i, 1);
      if (!out.length) { out.push(K.para("")); }
      a = Math.max(0, K.placeOfPara(env.paras, i));
      env.swapKeep(out);
      env.sel = { a: a, b: a };
      env.draw(); env.showSel();
      env.say(n + ": gone." + (/Section/.test(n) ? " The text above it now has the layout of the section below." : ""));
      return true;
    }
    env.cut = cut;
    env.app.classList.add("is-paged");
    return { any: true, bar: bar, strip: strip, show: show, top: function () { return ""; }, erase: erase, addBreak: function () { cut("\f"); }, leave: leave,
      paper: function (page) {
        page.classList.add("is-paged", "is-flow");
        [sheets, page].concat(boxes).forEach(function (x) { paper.appendChild(x); });
        page.addEventListener("focus", leave);
        page.addEventListener("dblclick", function (e) { if (!has("hf")) { return; } var y = e.clientY - paper.getBoundingClientRect().top; spots.some(function (s, k) { var on = y >= s.top && y < s.top + s.geo.m[0] * S ? "h" : y <= s.bottom && y > s.bottom - s.geo.m[1] * S ? "f" : ""; if (on) { e.preventDefault(); edithf(on, k); } return !!on; }); });
        page.addEventListener("keydown", function (e) { if (e.altKey && e.key === "F9") { e.preventDefault(); codes = !codes; show(); env.say(codes ? "Every page shows the codes of the fields." : "Every page shows the results of the fields."); } });
        setTimeout(function () {   // zoom buttons in the bar under the page
          var row = el("span", "wd-zoom"), say = el("span", null, ""), step = function (d, w) { var b = el("button", "wd-zoom-b", d < 0 ? "\u2212" : "+"); b.type = "button"; b.title = w; b.setAttribute("aria-label", w); b.addEventListener("click", function () { zoom = Math.max(18, Math.min(60, Math.round((S + d * 6) / 6) * 6)); show(); env.showSel(); }); return b; };
          [step(-1, "Zoom out"), say, step(1, "Zoom in")].forEach(function (x) { row.appendChild(x); });
          env.pageEl.parentNode.appendChild(row);
          if (window.ResizeObserver) { new ResizeObserver(function () { show(); }).observe(env.desk); }
        }, 0);
        return paper;
      },
      closed: function () { ui.closed(); view = null; } };
  };

  /* ---------- 4. The tools ---------- */

  var PAGE_TOOLS = [], TOOLS = [];   // PAGE_TOOLS: fn(env, ui, bar, {set}) for pages with "flow". TOOLS: fn(env, ui, bars) for every page

  /* Buttons, menus and boxes with fields, for one set of buttons. B: its buttons */
  function kit(env, B) {
    var open = "";
    var ui = {
      open: function () { return open; },
      group: function (name) { var d = el("div", "wd-ribbon wd-picbar"); d.setAttribute("role", "group"); d.setAttribute("aria-label", name); d.appendChild(el("span", "wd-picbar-name", name)); return d; },
      button: function (row, name, label, title, fn) { B[name] = env.ribbonButton("wd-rb-" + name, label.replace(/&/g, "&amp;"), "", title || label, fn); if (row) { row.appendChild(B[name]); } return B[name]; },
      start: function (name, title) {   // opens the box under the buttons. The same button closes it again
        if (open === name && !env.toolBox.hidden) { env.shutTool(!env.touchy()); return false; }
        if (env.composing) { env.finish(); }
        if (env.focused()) { env.readSel(); }
        env.toolStart(title);
        open = name;
        if (B[name] && B[name].hasAttribute("aria-expanded")) { B[name].setAttribute("aria-expanded", "true"); }
        return true;
      },
      menu: function (row, name, label, title, items) {
        ui.button(row, name, label, title, function (e) {
          if (!ui.start(name, title)) { return; }
          var box = el("div", "wd-menu");
          items().forEach(function (x) {
            var b = el("button", "wd-opt" + (x.cls ? " " + x.cls : ""));
            b.type = "button";
            if (x.pic) { var i = el("img"); i.src = MORE.picSrc(x.pic); i.alt = ""; b.appendChild(i); }
            b.appendChild(el("span", null, x.label));
            if ("on" in x) { b.setAttribute("aria-pressed", x.on ? "true" : "false"); }
            b.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
            b.addEventListener("click", function () { env.shutTool(!env.touchy() && !x.stay); x.go(); });
            box.appendChild(b);
          });
          env.toolBox.appendChild(box);
          if (e.detail === 0 && box.firstChild) { box.firstChild.focus({ preventScroll: true }); }
        }).classList.add("wd-rb-menu");
        B[name].setAttribute("aria-expanded", "false");
        return B[name];
      },
      /* A box with fields: {k, label, type: "num", "text", "pick" (opts: [[value, name]]) or "tick", v, unit, min, max, step, sub: a heading above it, wide}. ok(values) gives a text if something is wrong */
      form: function (title, fields, ok, o) {
        o = o || {};
        if (o.name) { if (!ui.start(o.name, title)) { return null; } } else { env.toolStart(title); }
        var get = {}, box = el("div", "wd-form"), msg = el("p", "wd-savebox-msg"), row = el("p", "wd-savebox-buttons");
        msg.setAttribute("role", "alert");
        fields.forEach(function (f) {
          if (f.sub) { box.appendChild(el("p", "wd-form-sub", f.sub)); }
          var l = el("label", f.type === "tick" ? "wd-tick" : f.type === "num" ? "wd-cmbox" : "wd-field"), i;
          if (f.type === "pick") { i = el("select"); f.opts.forEach(function (x) { var op = el("option", null, x[1]); op.value = x[0]; i.appendChild(op); }); i.value = f.v; }
          else { i = el("input"); i.type = f.type === "tick" ? "checkbox" : f.type === "num" ? "number" : "text"; i.autocomplete = "off"; i.spellcheck = false; if (f.type === "tick") { i.checked = !!f.v; } else { i.value = f.v === undefined ? "" : f.v; } if (f.type === "num") { i.min = f.min || 0; i.max = f.max || 100; i.step = f.step || "any"; i.inputMode = "decimal"; } if (f.wide) { i.style.width = "min(24rem, 100%)"; } }
          i.setAttribute("data-k", f.k);
          (f.type === "tick" ? [i, el("span", null, f.label)] : [el("span", null, f.label), i].concat(f.unit ? [el("span", null, f.unit)] : [])).forEach(function (x) { l.appendChild(x); });
          if (f.disabled) { i.disabled = true; }
          i.addEventListener("keydown", function (e) { if (e.key === "Enter" && f.type !== "tick") { e.preventDefault(); go.click(); } });
          if (f.change) { i.addEventListener("change", function () { f.change(get); }); }
          get[f.k] = i;
          box.appendChild(l);
        });
        env.toolBox.appendChild(box);
        if (o.note) { env.toolBox.appendChild(el("p", "wd-form-note", o.note)); }
        env.toolBox.appendChild(msg);
        var go = env.toolButton(row, o.ok || "OK", true, function () {
          var v = {}, bad = "";
          fields.forEach(function (f) {
            var i = get[f.k];
            v[f.k] = f.type === "tick" ? i.checked : f.type === "num" ? Number(i.value) : i.value;
            if (f.type === "num" && !bad && !i.disabled && (i.value === "" || !(v[f.k] >= (f.min || 0) && v[f.k] <= (f.max || 100)))) { bad = f.label + ": type a number from " + (f.min || 0) + " to " + (f.max || 100) + "."; }
          });
          bad = bad || o.check && o.check(v) || "";
          if (bad) { msg.textContent = bad; return; }
          env.shutTool(!env.touchy() && !o.back);
          ok(v);
          if (o.back) { o.back(); }
        });
        env.toolButton(row, "Cancel", false, function () { env.shutTool(!env.touchy() && !o.back); if (o.back) { o.back(); } });
        env.toolBox.appendChild(row);
        var first = fields.filter(function (f) { return !f.disabled; })[0];
        if (first) { get[first.k].focus({ preventScroll: true }); if (first.type === "num" || first.type === "text") { get[first.k].select(); } }
        return get;
      },
      closed: function () { if (open && B[open] && B[open].hasAttribute("aria-expanded")) { B[open].setAttribute("aria-expanded", "false"); } open = ""; }
    };
    return ui;
  }

  MORE.tools = function (env) {
    var B = {}, ui = kit(env, B), bars = el("div", "wd-exbars"), shows = [];
    TOOLS.forEach(function (f) { if (typeof f === "function") { var s = f(env, ui, bars, B); if (s) { shows.push(s); } } });
    return { bar: bars.children.length ? bars : null, show: function () { shows.forEach(function (s) { s(); }); }, closed: ui.closed };
  };

  // Files: Open, Save and Save As with a file type
  var TYPES = { docx: "Word Document (*.docx)", rtf: "Rich Text Format (*.rtf)", txt: "Plain Text (*.txt)", pdf: "PDF (*.pdf)" };
  MORE.title = function (env, name, state) {
    var s = env.saved, old = /\.rtf$/i.test(s ? "." + (s.type || "docx") : env.jobs.opened || "");
    name.textContent = docName(env) + (old ? " - Compatibility Mode" : "") + " - Word";
    state.textContent = !env.cfg.save ? "" : !s ? "Not saved yet" : s.text === MORE.stamp(env.paras) ? "Saved to " + s.folder : "Changes not saved";
    state.classList.toggle("is-off", !!env.cfg.save && (!s || s.text !== MORE.stamp(env.paras)));
    return true;
  };
  MORE.stamp = function (paras) { var t = W.textOf(paras) + W.looksOf(paras), h = 5381, i; for (i = 0; i < t.length; i++) { h = (h * 33 ^ t.charCodeAt(i)) >>> 0; } return h.toString(36) + "." + t.length; };   // a short sign of the words and formats, to see if anything has changed since Save
  MORE.save = function (env, as) {
    var s = env.saved;
    if (s && !as) { s.text = MORE.stamp(env.paras); env.changed(); env.say("Saved again as " + docName(env) + " in " + s.folder + "."); return; }
    var ui = kit(env, {}), was = env.jobs.opened, type = s ? s.type || "docx" : was && /\.rtf$/i.test(was) ? "rtf" : "docx";
    ui.form("Save As", [{ k: "name", label: "File name", type: "text", v: s ? s.name : was ? was.replace(/\.\w+$/, "") : env.cfg.save.name || "Document1", wide: true }, { k: "type", label: "Save as type", type: "pick", v: type, opts: Object.keys(TYPES).map(function (k) { return [k, TYPES[k]]; }) },
      { k: "folder", label: "Folder", type: "pick", v: s ? s.folder : (env.cfg.save.folders || ["Documents"])[0], opts: (env.cfg.save.folders || ["Documents"]).map(function (x) { return [x, x]; }) }], function (v) {
      var n = v.name.trim().replace(new RegExp("\\." + v.type + "$", "i"), "").trim();
      if (v.type === "pdf") { env.jobs.pdf = { name: n, folder: v.folder, text: K.pdfText(env.paras) }; env.changed(); env.say("Practice only: no file was made. In Word, you would now have " + n + ".pdf in " + v.folder + "."); return; }
      env.saved = { name: n, folder: v.folder, type: v.type, text: MORE.stamp(env.paras) };
      env.changed();
      env.say("Saved as " + n + "." + v.type + " in " + v.folder + ".");
    }, { ok: "Save", check: function (v) { return K.badName(v.name); } });
  };
  TOOLS.push(function (env, ui, bars, B) {
    if (env.has("open")) {
      var b = ui.menu(null, "open", "Open", "Open a file", function () {
        return (env.cfg.files || []).map(function (f) { return { label: f.name, go: function () {
          var next = W.startParas({ paras: f.paras, page: f.page || env.cfg.page, styles: f.styles });
          next.styled = true;
          env.sel = { a: 0, b: 0 };
          env.jobs.opened = f.name;
          env.saved = null;
          env.swapKeep(next);
          env.sel = { a: 0, b: 0 };
          env.draw();
          env.changed();
          env.say(f.name + " is open." + (/\.rtf$/.test(f.name) ? " It is a Rich Text file, so the title bar says Compatibility Mode." : ""));
        } }; });
      });
      env.ribbon.insertBefore(b, env.ribbon.firstChild);
    }
    if (env.has("snip")) {
      ui.button(null, "snip", "Screenshot", "Take a screenshot of the open box", function () {
        var t = env.toolBox.hidden ? "" : env.toolBox.getAttribute("aria-label"), codes = env.root.querySelector('.wd-rb-codes[aria-pressed="true"]');
        if (!t && codes) { t = "Field codes"; }
        if (!t) { env.say("Open a box first. Then the screenshot can show it.", true); return; }
        env.jobs.snips = (env.jobs.snips || []).filter(function (x) { return x !== t; }).concat([t]);
        env.changed();
        env.say("Your screenshot shows this box: " + t + ". In the exam, paste it into your Evidence Document.");
      });
    }
  });
  MORE.finished = function (d) {   // the finished page of a task ("finish")
    var p = W.startParas(d), s = d.saved ? { name: d.saved.name, folder: d.saved.folder, type: d.saved.type } : null;
    return { paras: p, save: s, jobs: MORE.finishedJobs(d, p), select: null };
  };
  MORE.finishedJobs = function (d, p) { var j = {}; Object.keys(d.jobs || {}).forEach(function (k) { j[k] = d.jobs[k]; }); if (j.pdf) { j.pdf = { name: j.pdf.name, folder: j.pdf.folder, text: K.pdfText(p) }; } return j; };

  /* ---------- 5. Checks ---------- */

  /* Each check gives back what is wrong, in words that follow "Your document" or the name of the thing, or "" */
  function trim(t) { return String(t || "").trim(); }
  function fieldKey(t) { return trim(t).replace(/\{ *([A-Z]+)( \\p)? *\}/g, "{$1$2}"); }
  MORE.checks = {
    // "is": {left, center, right} of the header or footer ("on"). A text is compared without capitals, unless "exact". true: any words
    header_part: function (c, paras) {
      var parts = hfParts(W.setupOf(paras)[c.on === "header" ? "h" : "f"][0]), bad = "";
      ["left", "center", "right"].some(function (k, n) {
        if (!(k in c.is)) { return false; }
        var want = c.is[k], got = trim(parts[n]), same = want === true ? !!got : c.exact ? fieldKey(got) === fieldKey(want) : K.loose(fieldKey(got)) === K.loose(fieldKey(want));
        var fixed = /\{(DATE|TIME)\}/.test(want) && /^\d\d[/:]/.test(got);
        if (!same) { bad = fixed ? "has a date or time in the " + c.on + " that is typed, not a field" : got ? "has \u201c" + K.short(got) + "\u201d " + (k === "center" ? "in the center" : "on the " + k) + " of the " + c.on : "has nothing " + (k === "center" ? "in the center" : "on the " + k) + " of the " + c.on; }
        return !same;
      });
      return bad;
    },
    // Saved with the exact "name", the "file_type" and in the "folder", with nothing changed since
    file: function (c, paras, ex) {
      var s = ex.saved;
      if (!s) { return "is not saved yet"; }
      if ("name" in c && s.name !== c.name) { return "is called " + s.name + (s.name.toLowerCase() === c.name.toLowerCase() ? " (look at the capital letters)" : ""); }
      if ("file_type" in c && (s.type || "docx") !== c.file_type) { return "is saved as a ." + s.type + " file"; }
      if ("folder" in c && s.folder !== c.folder) { return "is in the folder " + s.folder; }
      return s.text && s.text !== MORE.stamp(paras) ? "has changes you made after the last save" : "";
    },
    opened: function (c, paras, ex) { var o = ex.jobs && ex.jobs.opened; return o === c.is ? "" : o ? "is " + o : "is not open yet"; },
    margins_are: function (c, paras) {   // "is": [top, bottom, left, right], and "gutter"
      var s = sections(paras)[0].set, names = ["top", "bottom", "left", "right"], k = names.filter(function (w, n) { return Math.abs(s.m[n] - c.is[n]) > 0.011; })[0];
      return k ? "has a " + k + " margin of " + s.m[names.indexOf(k)] + " cm" : "gutter" in c && Math.abs(s.gut - c.gutter) > 0.011 ? "has a gutter of " + s.gut + " cm" : "";
    },
    evidence: function (c, paras, ex) { var l = ex.jobs && ex.jobs.snips || []; return l.some(function (x) { return x.indexOf(c.has) >= 0; }) ? "" : l.length ? "shows only: " + l.join(", ") : "is not there yet"; },
    previewed: function (c, paras, ex) { return ex.jobs && ex.jobs.looked ? "" : "was not looked at yet"; }
  };

  // Layout: Margins (with Custom Margins and the gutter), Orientation, Size
  function marginBox(env, ui, B) {
    var s = sections(env.paras)[sectionAt(env.paras, K.find(env.paras, env.sel.a).i)].set, names = ["Top", "Bottom", "Left", "Right"], many = sections(env.paras).length > 1;
    ui.form("Page Setup", names.map(function (w, k) { return { k: "m" + k, label: w, type: "num", v: s.m[k], unit: "cm", max: 8 }; }).concat([{ k: "gut", label: "Gutter", type: "num", v: s.gut, unit: "cm", max: 5 }]).concat(many ? [{ k: "to", label: "Apply to", type: "pick", v: "sec", opts: [["sec", "This section"], ["all", "Whole document"]] }] : []), function (v) {
      var m = names.map(function (w, k) { return r2(v["m" + k]); });
      eachSection(env, v.to !== "all" && many, function (x) { x.m = m; x.gut = r2(v.gut); });
      env.say("The margins have changed.");
    }, { check: function (v) { var p = K.paperCm(W.setupOf(env.paras)); return p.w - v.m2 - v.m3 - v.gut < 4 || p.h - v.m0 - v.m1 < 4 ? "Leave at least 4 cm for the text." : ""; } });
  }
  function eachSection(env, one, fn) {   // fn(settings) for the section with the cursor, or for all of them. One step for Undo
    var at = sectionAt(env.paras, K.find(env.paras, env.sel.a).i), next = env.paras;
    sections(env.paras).forEach(function (s, k) { if (!one || k === at) { next = setSection(next, k, fn); } });
    next.styled = true;
    env.swapKeep(next);
    env.showSel();
  }
  PAGE_TOOLS.push(function (env, ui, bar, page) {
    if (!env.has("setup")) { return; }
    var lay = ui.group("Layout");
    ui.menu(lay, "margins", "Margins", "Margins", function () {
      return Object.keys(K.MARGINS).map(function (k) { var x = K.MARGINS[k]; return { label: x[0], go: function () { eachSection(env, false, function (s) { s.m = [x[1], x[1], x[2], x[2]]; }); env.say("The margins are " + x[0] + "."); } }; }).concat([{ label: "Custom Margins", stay: true, go: function () { marginBox(env, ui); } }]);
    });
    ui.menu(lay, "orient", "Orientation", "Orientation", function () { return [false, true].map(function (l) { return { label: l ? "Landscape" : "Portrait", go: function () { eachSection(env, sections(env.paras).length > 1, function (s) { s.land = l; }); env.say((sections(env.paras).length > 1 ? "This section is " : "The page is ") + (l ? "landscape" : "portrait") + " now."); } }; }); });
    ui.menu(lay, "paper", "Size", "Size", function () { return Object.keys(K.PAPER).map(function (k) { var x = K.PAPER[k]; return { label: x[0] + " (" + x[1] + " x " + x[2] + " cm)", on: W.setupOf(env.paras).size === k, go: function () { page.set(function (g) { g.size = k; }, "The page size is " + x[0] + " now."); } }; }); });
    bar.appendChild(lay);
  });

  /* A page to look at, not to type on ([data-wd-view]): "Predict" questions and finished pages */
  function views() {
    document.querySelectorAll("[data-wd-view]").forEach(function (h) {
      var d;
      try { d = JSON.parse(h.getAttribute("data-wd-view")); } catch (e) { return; }
      h.textContent = "";
      d.tools = [];
      var pg = W.buildPage(h, { doc: d, noHelp: true }), page = h.querySelector(".wd-page");
      page.setAttribute("contenteditable", "false");
      page.setAttribute("aria-readonly", "true");
      h.classList.add("is-view");
      return pg;
    });
  }
  TOOLS.push({ init: function () { if (typeof document === "undefined") { return; } if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", views); } else { setTimeout(views, 0); } } });

  /* ---------- 6. Styles with your own names (Section 2) ---------- */

  function styleList(paras) { return ["normal", "h1", "h2", "title"].concat(Object.keys(paras.styles || {}).filter(function (k) { return /^x-/.test(k); }).sort(function (a, b) { return STYLES[a].name < STYLES[b].name ? -1 : 1; })); }
  function styleFields(paras, look, para, base, name) {   // the fields of the New Style and Modify Style boxes
    var f = W.formatOf(look), l = K.readLook(look), o = W.readPara(para), pick = function (list, fn) { return Object.keys(list).map(function (k) { return [k, fn(list[k])]; }); };
    return [{ k: "name", label: "Name", type: "text", v: name }, { k: "base", label: "Style based on", type: "pick", v: base || "normal", opts: styleList(paras).filter(function (k) { return STYLES[k].name !== name; }).map(function (k) { return [k, STYLES[k].name]; }) },
      { k: "font", label: "Font", type: "pick", v: Object.keys(K.FONTS).filter(function (k) { return K.FONTS[k] === f.font; })[0] || "aptos", opts: pick(K.FONTS, function (x) { return x; }), sub: "Font" }, { k: "size", label: "Size", type: "num", v: f.size, unit: "pt", min: 6, max: 72 },
      { k: "b", label: "Bold", type: "tick", v: l.b }, { k: "i", label: "Italic", type: "tick", v: l.i }, { k: "u", label: "Underline", type: "tick", v: l.u }, { k: "ac", label: "All caps", type: "tick", v: l.ac },
      { k: "c", label: "Color", type: "pick", v: l.c || "auto", opts: pick(K.COLOURS, function (x) { return x[0]; }).filter(function (x) { return x[0] !== "white" && x[0] !== "teal" || l.c === x[0]; }) },
      { k: "al", label: "Alignment", type: "pick", v: o.al, opts: [["left", "Left"], ["center", "Centered"], ["right", "Right"], ["justify", "Justified"]], sub: "Paragraph" }, { k: "ls", label: "Line spacing: Multiple", type: "num", v: o.ls, min: 0.5, max: 6, step: 0.05 },
      { k: "sb", label: "Before", type: "num", v: o.sb, unit: "pt", max: 200 }, { k: "sa", label: "After", type: "num", v: o.sa, unit: "pt", max: 200 },
      { k: "li", label: "Bullet", type: "pick", v: o.li === "bullet" ? o.bu || "disc" : "", opts: [["", "None"]].concat(Object.keys(BULLETS).map(function (k) { return [k, BULLETS[k] + " " + k]; })) }];
  }
  function styleFrom(v, old) {   // the values of the box -> {l, f, base}. old: a paragraph format that keeps its other settings
    var o = W.readPara(old || "");
    o.st = ""; o.al = v.al; o.ls = v.ls; o.sb = v.sb; o.sa = v.sa; o.li = v.li ? "bullet" : o.li === "number" ? "number" : ""; o.bu = v.li && v.li !== "disc" ? v.li : "";
    return { l: K.writeLook({ b: v.b, i: v.i, u: v.u, ac: v.ac, f: v.font, s: v.size, c: v.c, h: "none", v: "" }), f: K.writePara(o), base: v.base };
  }
  function changeStyle(paras, key, def) {   // changes a style, and the styles that are based on it get what they had from it
    var old = W.k.styleDef(paras, key), out = W.changeStyle(paras, key, def), was = K.readLook(old.l), now = K.readLook(def.l), a = W.readPara(old.f), b = W.readPara(def.f);
    Object.keys(paras.styles || {}).forEach(function (k) {
      var d = paras.styles[k], l, o;
      if (k === key || (d.base || "normal") !== key || !/^x-/.test(k)) { return; }
      l = K.readLook(d.l); o = W.readPara(d.f);
      ["b", "i", "u", "f", "s", "c", "ac"].forEach(function (x) { if ((l[x] || "") === (was[x] || "")) { if (now[x]) { l[x] = now[x]; } else { delete l[x]; } } });
      Object.keys(b).forEach(function (x) { if (x !== "st" && o[x] === a[x]) { o[x] = b[x]; } });
      out = changeStyle(out, k, { l: K.writeLook(l), f: K.writePara(o), base: d.base });
    });
    return out;
  }
  TOOLS.push(function (env, ui, bars) {
    if (!env.has("styles")) { return null; }
    var row = ui.group("Styles"), B = {};
    function modify(key) {
      var d = K.styleDef(env.paras, key), name = STYLES[key].name;
      ui.form("Modify Style: " + name, styleFields(env.paras, d.l, d.f, d.base, name).map(function (f) { if (f.k === "name") { f.disabled = true; } return f; }), function (v) {
        var next = changeStyle(env.paras, key, styleFrom(v, d.f));
        next.styled = true;
        if (!env.swapKeep(next)) { env.say("The style " + name + " is the same as before."); return; }
        env.showSel();
        var n = next.filter(function (p) { return W.styleOf(p) === key && p.t.trim(); }).length;
        env.say("The style " + name + " has changed. " + n + (n === 1 ? " paragraph uses" : " paragraphs use") + " it.");
      }, { note: name === "Normal" ? "Styles that are based on Normal change too." : "" });
    }
    B.list = ui.menu(row, "stylelist", "Styles", "Styles", function () {
      return styleList(env.paras).map(function (k) { return { label: STYLES[k].name, on: env.touched().length > 0 && env.touched().every(function (p) { return W.styleOf(p) === k; }), go: function () {
        env.ready();
        var list = env.touched();
        if (!list.length) { env.say("That text is locked.", true); return; }
        env.swapKeep(K.restyleAll(env.paras, list, k)); env.showSel();
        env.say((list.length > 1 ? list.length + " paragraphs have" : "The paragraph has") + " the style " + STYLES[k].name + ".");
      } }; });
    });
    ui.button(row, "newstyle", "New Style", "Create New Style from Formatting", function () {
      if (env.focused()) { env.readSel(); }
      var p = env.herePara(), used = W.styleOf(p);
      ui.form("Create New Style from Formatting", styleFields(env.paras, W.unpack(p)[0] || K.styleDef(env.paras, used).l, p.f || "", used, "Style1"), function (v) {
        var key = styleKey(v.name), d = styleFrom(v, ""), styles = Object.assign({}, env.paras.styles || {}), next;
        own(key);
        styles[key] = d;
        next = K.withStyles(K.copy(env.paras), styles);
        next.styled = true;
        var i = env.paras.indexOf(p), out = p.k || !p.t.trim() ? next : K.restyleAll(next, [next[i]], key);
        out.styled = true;
        env.swapKeep(out); env.showSel();
        env.say("There is a new style: " + STYLES[key].name + "." + (p.k || !p.t.trim() ? "" : " The paragraph with your cursor has it."));
      }, { check: function (v) { return !v.name.trim() ? "Type a name for the style." : keyByName(env.paras, v.name.trim()) ? "There is a style with this name already. Use Modify Style to change it." : ""; }, note: "The box starts with the look of the paragraph where your cursor is." });
    });
    ui.menu(row, "modstyle", "Modify Style", "Modify Style", function () { return styleList(env.paras).map(function (k) { return { label: STYLES[k].name, stay: true, go: function () { modify(k); } }; }); });
    bars.appendChild(row);
    return function () { var l = env.touched().map(W.styleOf), one = l.length && l.every(function (x) { return x === l[0]; }) ? STYLES[l[0]].name : "Styles"; B.list.firstChild.textContent = "Style: " + one; B.list.setAttribute("aria-label", "Styles. Now: " + one); };
  });
  TOOLS.push({ init: function () {   // every font size from 6 to 72 points, and All caps
    if (typeof document === "undefined") { return; }
    var css = ".wd-ac{text-transform:uppercase}", s = document.createElement("style");
    for (var n = 6; n <= 72; n++) { css += ".wd-s-" + n + "{font-size:" + Math.round(n / 12 * 1000) / 1000 + "em}"; }
    s.textContent = css;
    document.head.appendChild(s);
  } });
  function badLook(look, para, is) {   // what is wrong with a style, or with a paragraph, in words. is: as in the box
    var f = W.formatOf(look), l = K.readLook(look), o = W.readPara(para), out = "", yes = function (w, v) { return v ? "is " + w : "is not " + w; };
    Object.keys(is).some(function (k) {
      var v = is[k];
      if (k === "font" && f.font !== v) { out = "has the font " + f.font; }
      else if (k === "size" && f.size !== v) { out = "has the size " + f.size + " pt"; }
      else if (k === "bold" && f.bold !== v) { out = yes("bold", f.bold); } else if (k === "italic" && f.italic !== v) { out = yes("italic", f.italic); } else if (k === "underline" && f.underline !== v) { out = yes("underlined", f.underline); }
      else if (k === "caps" && !!l.ac !== v) { out = yes("in all caps", !!l.ac); }
      else if (k === "colour" && f.colour !== v) { out = "has the color " + f.colour; }
      else if (k === "align" && o.al !== v) { out = "is " + K.ALIGN[o.al][1]; }
      else if (k === "line" && o.ls !== v) { out = "has the line spacing " + o.ls; }
      else if (k === "before" && o.sb !== v) { out = "has " + o.sb + " pt before"; }
      else if (k === "after" && o.sa !== v) { out = "has " + o.sa + " pt after"; }
      else if (k === "bullet" && (o.li === "bullet" ? o.bu || "disc" : "") !== v) { out = o.li === "bullet" ? "has the bullet " + (o.bu || "disc") : "has no bullet"; }
      return !!out;
    });
    return out;
  }
  MORE.checks.style_def = function (c, paras) {   // the style with exactly this name has every setting in "is". "base": the name of the style it is based on
    var key = keyByName(paras, c.style), d = key && K.styleDef(paras, key), near = Object.keys(paras.styles || {}).filter(function (k) { return STYLES[k] && STYLES[k].name.toLowerCase().replace(/[^a-z0-9]/g, "") === c.style.toLowerCase().replace(/[^a-z0-9]/g, ""); })[0];
    if (!key) { return near ? "is called " + STYLES[near].name + ", which is not exactly the same" : "is not there yet"; }
    return badLook(d.l, d.f, c.is) || (c.base && STYLES[d.base || "normal"].name !== c.base ? "is based on " + STYLES[d.base].name : "");
  };
  MORE.checks.style_used = function (c, paras) {   // the paragraphs that start with these words ("on") have the style, and no look of their own. "only": no other paragraph has it
    var key = keyByName(paras, c.style), bad = "", d = key && K.styleDef(paras, key), mine = [];
    if (!key) { return "The style " + c.style + " is not there yet"; }
    c.on.some(function (w) {
      var p = paras.filter(function (q) { return K.loose(q.t).indexOf(K.loose(w)) === 0; })[0], o;
      if (!p) { bad = "\u201c" + w + "\u201d is missing"; return true; }
      mine.push(p);
      if (W.styleOf(p) !== key) { bad = "\u201c" + K.short(p.t) + "\u201d has the style " + STYLES[W.styleOf(p)].name; }
      else {
        o = W.readPara(p.f); o.st = "";
        if (!c.free && (K.writePara(o) !== K.writePara(W.readPara(d.f)) || K.lettersIn({ p: p, a: 0, b: p.t.length }).some(function (y) { var l = K.readLook(y.look), e = K.readLook(d.l); return ["f", "s", "b", "i", "u", "c", "ac"].some(function (x) { return (l[x] || "") !== (e[x] || ""); }); }))) { bad = "\u201c" + K.short(p.t) + "\u201d has the style, but also a look of its own"; }
      }
      return !!bad;
    });
    if (!bad && c.only) { paras.some(function (p) { if (p.t.trim() && W.styleOf(p) === key && mine.indexOf(p) < 0) { bad = "\u201c" + K.short(p.t) + "\u201d has the style too, but it should not"; } return !!bad; }); }
    return bad;
  };

  /* ---------- 7. Breaks and columns (Section 3) ---------- */

  function setColumns(env, fn, to) {   // fn(settings). to: "sel" (Word puts a continuous break above and below the selected text), "sec" or "all". One step for Undo
    var a = K.find(env.paras, env.sel.a).i, b = K.find(env.paras, env.sel.b), last = b.o === 0 && b.i > a ? b.i - 1 : b.i, next = K.copy(env.paras), k = 0, sx, count = sections(env.paras).length;
    if (to === "sel") {
      sx = "sx:" + writeSec(sections(env.paras)[sectionAt(env.paras, a)].set);
      while (a < last && breakOf(next[a])) { a++; }
      if (last + 1 < next.length && !/cont|next/.test(breakOf(next[last + 1])) && next.slice(last + 1).some(function (p) { return p.t.trim(); })) { next.splice(last + 1, 0, K.para({ t: "\u1680", f: sx })); }
      if (a > 0 && !/cont|next/.test(breakOf(next[a - 1]))) { next.splice(a, 0, K.para({ t: "\u1680", f: sx })); a++; }
      next = K.withStyles(next, env.paras.styles);
    }
    sections(next).forEach(function (s, n) { if (to === "all" || a >= s.from && a <= Math.max(s.to, s.from)) { k = n; next = setSection(next, n, fn); } });
    next.styled = true;
    var did = env.swapKeep(next), pos = K.placeOfPara(env.paras, Math.min(a, env.paras.length - 1));
    env.sel = { a: pos, b: pos };
    env.draw(); env.showSel();
    return { did: did, added: sections(env.paras).length - count, k: k };
  }
  function toward(env) { return env.sel.a !== env.sel.b && K.find(env.paras, env.sel.a).i !== K.find(env.paras, env.sel.b).i ? "sel" : sections(env.paras).length > 1 ? "sec" : "all"; }
  function saidCols(r, n) { return (r.did ? (n === 1 ? "The text is in one column." : "The text is in " + n + " columns.") : "It was like that already.") + (r.added ? " Word added " + r.added + (r.added === 1 ? " section break." : " section breaks.") + " Click \u00b6 to see " + (r.added === 1 ? "it." : "them.") : ""); }
  PAGE_TOOLS.push(function (env, ui, bar) {
    if (!env.has("breaks") && !env.has("cols")) { return; }
    var row = ui.group("Page Setup");
    if (env.has("breaks")) { ui.menu(row, "breaks", "Breaks", "Breaks", function () { return [["\f", "Page"], ["\u2000", "Column"], ["\u205f", "Section Breaks: Next Page"], ["\u1680", "Section Breaks: Continuous"]].map(function (x) { return { label: x[1], go: function () { env.cut(x[0]); } }; }); }); }
    if (env.has("cols")) {
      ui.menu(row, "cols", "Columns", "Columns", function () {
        return [["One", 1], ["Two", 2], ["Three", 3]].map(function (x) { return { label: x[0], go: function () { var r = setColumns(env, function (s) { s.cols = x[1]; s.gap = 1.25; s.w = []; }, toward(env)); env.say(saidCols(r, x[1])); } }; }).concat([{ label: "More Columns", stay: true, go: more }]);
      });
    }
    function more() {
      var s = sections(env.paras)[sectionAt(env.paras, K.find(env.paras, env.sel.a).i)].set, geo = geometry(s, W.setupOf(env.paras)), to = toward(env), keep = env.sel, room = r2(geo.wide);
      var sync = function (g) {   // Equal column width: Word works out the widths
        var n = Number(g.n.value) || 1, gap = Number(g.gap.value) || 0, one = r2((room - gap * (n - 1)) / n), k;
        for (k = 0; k < 3; k++) { g["w" + k].disabled = g.eq.checked || k >= n; if (g.eq.checked) { g["w" + k].value = k < n ? one : ""; } else if (k >= n) { g["w" + k].value = ""; } else if (g["w" + k].value === "") { g["w" + k].value = one; } }
      };
      var g = ui.form("Columns", [{ k: "n", label: "Number of columns", type: "num", v: s.cols, min: 1, max: 3, step: 1, change: sync }, { k: "eq", label: "Equal column width", type: "tick", v: !s.w.length, change: sync }, { k: "ln", label: "Line between", type: "tick", v: s.line },
        { k: "w0", label: "Column 1", type: "num", v: r2(geo.cols[0].w), unit: "cm", min: 1, max: 30, sub: "Width and spacing" }, { k: "w1", label: "Column 2", type: "num", v: geo.cols[1] ? r2(geo.cols[1].w) : "", unit: "cm", min: 1, max: 30 }, { k: "w2", label: "Column 3", type: "num", v: geo.cols[2] ? r2(geo.cols[2].w) : "", unit: "cm", min: 1, max: 30 },
        { k: "gap", label: "Spacing", type: "num", v: s.gap, unit: "cm", max: 8, change: sync }, { k: "to", label: "Apply to", type: "pick", v: to, opts: (to === "sel" ? [["sel", "Selected text"]] : []).concat(sections(env.paras).length > 1 ? [["sec", "This section"]] : []).concat([["all", "Whole document"]]) }], function (v) {
        env.sel = keep;
        var r = setColumns(env, function (x) { x.cols = v.n; x.gap = r2(v.gap); x.w = v.eq || v.n === 1 ? [] : [v.w0, v.w1, v.w2].slice(0, v.n).map(r2); x.line = v.ln; }, v.to);
        env.say(saidCols(r, v.n));
      }, { check: function (v) { var n = v.n, sum = [v.w0, v.w1, v.w2].slice(0, n).reduce(function (a, b) { return a + b; }, 0) + v.gap * (n - 1); return n % 1 ? "Type a whole number of columns." : !v.eq && sum > room + 0.02 ? "The columns and the spaces are " + r2(sum) + " cm together. The page has only " + room + " cm of room." : ""; }, note: "The text area of this section is " + room + " cm wide." });
      sync(g);
    }
    bar.appendChild(row);
  });
  function holding(paras, start) {   // the section with the paragraph that starts with these words
    var i = -1;
    paras.some(function (p, n) { if (K.loose(p.t).indexOf(K.loose(start)) === 0 && p.t.trim()) { i = n; } return i >= 0; });
    return i < 0 ? null : { i: i, s: sections(paras)[sectionAt(paras, i)] };
  }
  MORE.checks.section = function (c, paras) {   // the section that holds the paragraph "with" is as in "is": cols, gap, widths, line, orient, margins, gutter
    var h = holding(paras, c["with"]), out = "", s;
    if (!h) { return "is missing"; }
    s = h.s.set;
    Object.keys(c.is).some(function (k) {
      var v = c.is[k], near = function (a, b) { return Math.abs(a - b) < 0.03; };
      if (k === "cols" && s.cols !== v) { out = "is in " + s.cols + (s.cols === 1 ? " column" : " columns"); }
      else if (k === "gap" && !near(s.gap, v)) { out = "has " + s.gap + " cm between the columns"; }
      else if (k === "widths" && !(s.w.length === v.length && v.every(function (w, n) { return near(w, s.w[n]); }))) { out = s.w.length ? "has columns of " + s.w.join(" and ") + " cm" : "has columns of the same width"; }
      else if (k === "line" && s.line !== v) { out = s.line ? "has a line between the columns" : "has no line between the columns"; }
      else if (k === "orient" && s.land !== (v === "landscape")) { out = "is " + (s.land ? "landscape" : "portrait"); }
      else if (k === "gutter" && !near(s.gut, v)) { out = "has a gutter of " + s.gut + " cm"; }
      else if (k === "margins") { ["top", "bottom", "left", "right"].some(function (w, n) { if (!near(s.m[n], v[n])) { out = "has a " + w + " margin of " + s.m[n] + " cm"; } return !!out; }); }
      return !!out;
    });
    return out;
  };
  MORE.checks.break_before = function (c, paras) {   // the break "brk" (cont, next, col or page) is right above the paragraph "with"
    var h = holding(paras, c["with"]), k, b, name = function (x) { return Object.keys(BREAKS).filter(function (q) { return BREAKS[q][1] === x; }).map(function (q) { return BREAKS[q][0]; })[0]; };
    if (!h) { return "is missing"; }
    for (k = h.i - 1; k >= 0 && !paras[k].t.trim() && !breakOf(paras[k]); k--) { /* empty lines are for another check */ }
    b = k >= 0 ? breakOf(paras[k]) : "";
    return b === c.brk ? "" : b ? "has a " + name(b) + " above it" : "has no break above it";
  };
  MORE.checks.breaks = function (c, paras) {   // how many breaks of this kind there are: "is"
    var n = paras.filter(function (p) { return breakOf(p) === c.brk; }).length;
    return n === c.is ? "" : String(n);
  };

  MORE.layout = layout; MORE.sections = sections; MORE.setSection = setSection; MORE.linesOf = linesOf; MORE.styleKey = styleKey; MORE.BREAKS = BREAKS;
  if (typeof window !== "undefined") { window.WordMore = MORE; } else if (typeof globalThis !== "undefined") { globalThis.WordMore = MORE; }
}());
