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
   8. Paragraphs, tab stops and lists: "para", "tabs", "bullets", "sort" and "dropcap" in tools
   9. Tables: "insfile" (with "files"), "totable", "lines", "cells", "splitcells" and "fit" in tools, beside those of js/word-course.js
  10. Pictures and objects: "picsize", "rotate", "picwrap", "position", "corrections", "shapes", "pane", "excel" (with "excel": {"chart", "cells"}) and "shot" (with "shots") in tools
  11. "bookmark" and "link" (with "linkfiles") in tools. "flow" adds Line and Page Breaks to the Paragraph box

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
  function init(api) { W = api; K = api.k; STYLES = api.STYLES; K.LOOK0.ac = false; [DRAWN, SHAPES].forEach(function (l) { Object.keys(l).forEach(function (k) { W.PICS[k] = l[k].slice(0, 3); }); }); TOOLS.forEach(function (f) { if (f.init) { f.init(); } }); }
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
    return grid + (grid && !/;$/.test(grid) ? ";" : "") + css + (p.c ? MORE.cellCss(p, i, paras) : "");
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
    var o = W.readPara(p.f), g = place(o), looks = W.unpack(p).map(K.readLook), t = p.t, floats = [], y = 0, a = 0, x = 0, last = -1, big = 0, tall = 0, foot = 0, i, c, l, w, unit = 1.22 * o.ls * PT;
    out = [];
    var stops = (o.tb ? o.tb.split("|").filter(Boolean) : o.ts ? ["l" + o.ts] : []).map(function (s) { return { k: s.charAt(0), at: Number(s.slice(1)) }; });
    var avail = function () { var f = floats.filter(function (q) { return q.y + q.h > y + 0.05; }).reduce(function (m, q) { return m + q.w; }, 0); return Math.max(1.2, width - g.left - g.right - (out.length ? 0 : g.first) - f - (o.dc && out.length < o.dc ? 0.75 * o.dc * PT * 14 : 0)); };
    var end = function (b) { var h = Math.max((big || size) * unit, tall) + foot; out.push({ a: a, b: b, h: h }); y += h; a = b; x = 0; last = -1; big = 0; tall = 0; foot = 0; };   // foot: the footnotes of this line, at the foot of the page (js/word-advanced.js)
    for (i = 0; i < t.length; i++) {
      c = t.charAt(i); l = looks[i];
      if (c === "\u000b") { end(i + 1); continue; }
      if (c === W.PIC && l.pic) {
        var pic = W.readPic(l.pic), at = MORE.picPlace(pic);
        if (MORE.noteCm) { foot += MORE.noteCm(pic, width); }
        var box = boxOf(pic), px = readX(pic);
        if (at === "float") { floats.push({ y: y, h: box.h + 0.2 + (px.vp || 0), w: box.w + 0.32 + (px.hp || 0) }); } else if (at === "block") { if (i > a) { end(i); } tall = box.h + 0.25; end(i + 1); } else if (at === "line") { x += box.w; tall = Math.max(tall, box.h); }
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
      else { out.push({ i: i, lines: linesOf(p, width, paras), sb: o.sb * PT, sa: (tight(paras, i, o) ? 0 : o.sa) * PT, kn: o.kn || !!K.words(p.t) && /^h[1-3]$/.test(o.st), kl: o.kl, nw: o.nw, pb: o.pb }); }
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
      if (u.pb && (y > 0.001 || top)) { next(true); }   // Page break before (js/word-expert.js)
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
  /* A picture has more settings here, in "x" (see readPic): words with "~" between them. k: tight, front or behind (Square and Top and Bottom are in "wrap"). r: turned, in degrees. fh and fv: flipped. br and ct:
     brightness and contrast, -100 to 100. ha: left, center or right, for a picture with no text beside it. hr: what it is lined up with, margin or column. hp and vp: cm from the left, and cm below the top of the
     paragraph. g: its group. z: its layer. fill and tx: the color and the words of a shape */
  var XN = { r: 1, br: 1, ct: 1, hp: 1, vp: 1, z: 1 };
  function readX(o) {
    var x = {};
    String(o.x || "").split("~").forEach(function (w) { var m = /^([a-z]+)(?::(.*))?$/.exec(w); if (m) { x[m[1]] = m[2] === undefined ? true : XN[m[1]] ? Number(m[2]) || 0 : m[1] === "tx" ? decodeURIComponent(m[2]) : m[2]; } });
    return x;
  }
  function writeX(o, x) { o.x = Object.keys(x).sort().filter(function (k) { return x[k] !== undefined && x[k] !== "" && x[k] !== false && x[k] !== 0; }).map(function (k) { return x[k] === true ? k : k + ":" + (k === "tx" ? encodeURIComponent(x[k]) : XN[k] ? r2(x[k]) : x[k]); }).join("~"); return o; }
  function boxOf(o) {   // the room that a turned picture needs, in cm
    var a = (readX(o).r || 0) * Math.PI / 180, c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a));
    return { w: r2(o.w * c + o.h * s), h: r2(o.w * s + o.h * c) };
  }
  function wrapOf(o) { return readX(o).k || (o.wrap === "left" || o.wrap === "right" ? "square" : o.wrap); }
  var WRAP = { line: "In Line with Text", square: "Square", tight: "Tight", top: "Top and Bottom", behind: "Behind Text", front: "In Front of Text" };
  /* The drawings of this course: name -> [file name, width and height in cm, round]. They are images/word-igcse/pic-....svg */
  var DRAWN = { watch: ["watch.png", 6, 6, true], tram: ["tram.png", 9, 6], tower: ["tower.png", 6, 8], plan: ["plan.png", 10, 7], cellar: ["cellar.png", 8, 6], balloon: ["balloon.png", 6, 8], lantern: ["lantern.png", 5, 7], snail: ["snail.png", 8, 5],
    visitors: ["Chart of visitors", 10, 6], tickets: ["Screenshot of the ticket page", 10, 6], stalls: ["Chart of stalls", 10, 6] };
  var SHAPES = { srect: ["Rectangle", 5, 2.5], soval: ["Oval", 4, 3], sarrow: ["Right arrow", 3.5, 1.6], sstar: ["Star", 3, 3], stext: ["Text Box", 4, 1.2] };
  var FILLS = { blue: ["Blue", "#0070c0", "#ffffff"], green: ["Green", "#007a37", "#ffffff"], yellow: ["Yellow", "#ffe066", "#1f1f1f"], red: ["Red", "#c00000", "#ffffff"], white: ["White", "#ffffff", "#1f1f1f"] };
  MORE.picPlace = function (o) { var k = wrapOf(o); return k === "front" || k === "behind" ? "none" : k === "square" || k === "tight" ? "float" : k === "top" ? "block" : "line"; };
  function shapeSvg(name, w, h, fill, words) {   // a shape as a drawing, with its words in the middle
    var f = FILLS[fill] || FILLS[name === "stext" ? "white" : "blue"], W1 = w * 100, H1 = h * 100, st = ' fill="' + f[1] + '" stroke="#1f1f1f" stroke-width="4"', out, pts = [], i, a, lines = [""], most = (name === "soval" || name === "sstar" ? 0.6 : 0.88) * w / (12 * PT);
    if (name === "soval") { out = '<ellipse cx="' + W1 / 2 + '" cy="' + H1 / 2 + '" rx="' + (W1 / 2 - 3) + '" ry="' + (H1 / 2 - 3) + '"' + st + "/>"; }
    else if (name === "sarrow") { out = '<path d="M3 ' + H1 * 0.27 + "H" + (W1 - H1 * 0.6) + "V4L" + (W1 - 5) + " " + H1 / 2 + "L" + (W1 - H1 * 0.6) + " " + (H1 - 4) + "V" + H1 * 0.73 + 'H3z"' + st + "/>"; }
    else if (name === "sstar") { for (i = 0; i < 10; i++) { a = Math.PI * (i / 5 - 0.5); pts.push(r2(W1 / 2 + Math.cos(a) * (i % 2 ? 0.2 : 0.48) * W1) + "," + r2(H1 * 0.53 + Math.sin(a) * (i % 2 ? 0.2 : 0.48) * H1)); } out = '<polygon points="' + pts.join(" ") + '"' + st + "/>"; }
    else { out = '<rect x="2" y="2" width="' + (W1 - 4) + '" height="' + (H1 - 4) + '"' + st + "/>"; }
    String(words || "").split(" ").forEach(function (q) { var t = lines[lines.length - 1], n = (t ? t + " " : "") + q; if (t && n.split("").reduce(function (m, c) { return m + charEm(c); }, 0) > most) { lines.push(q); } else { lines[lines.length - 1] = n; } });
    out += lines.map(function (t, k) { return '<text x="' + W1 / 2 + '" y="' + (H1 / 2 + 15 + (k - (lines.length - 1) / 2) * 50) + '" text-anchor="middle" font-family="Carlito, Calibri, Arial, sans-serif" font-size="42" fill="' + f[2] + '">' + K.escHtml(t) + "</text>"; }).join("");
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W1 + " " + H1 + '" preserveAspectRatio="none">' + out + "</svg>";
  }
  MORE.picHtml = function (o) {
    var x = readX(o), s = K.picStyle(o), shape = SHAPES[o.name], b = boxOf(o), k = wrapOf(o), turn = (x.r || 0) % 360, cm = "*var(--wd-cm))", css = "--w:" + b.w + ";--h:" + b.h, cls = k === "square" || k === "tight" ? o.wrap === "right" ? "right" : "left" : k === "top" ? "top" : k === "line" ? "line" : "free";
    var name = shape ? shape[0] + (x.tx ? ": " + x.tx : "") : o.alt || W.PICS[o.name][0] + " (this picture has no alt text)", alt = (o.deco ? "" : name).replace(/[<>]/g, " ").replace(/&/g, "&amp;").replace(/"/g, "&quot;");
    var flip = (x.fh ? " scaleX(-1)" : "") + (x.fv ? " scaleY(-1)" : ""), look = x.br > 0 ? ";opacity:" + r2(1 - x.br / 100) : x.br ? ";filter:brightness(" + r2(1 + x.br / 100) + ")" : "", light = (x.br > 0 ? ";background:#ffffff" : "") + (x.ct ? ";filter:contrast(" + r2(x.ct > 0 ? 1 / Math.max(0.05, 1 - x.ct / 100) : 1 + x.ct / 100) + ")" : "");   // brighter: mixed with white
    if (cls === "left" || cls === "right") { css += ";z-index:1"; }   // it can reach into the next paragraph, and a click there is still a click on the picture
    if (cls === "left" && x.hp) { css += ";margin-left:calc(" + x.hp + cm; }
    if ((cls === "left" || cls === "right") && x.vp) { css += ";margin-top:calc(" + x.vp + cm; }
    if (k === "tight" && (DRAWN[o.name] || [])[3]) { css += ";shape-outside:ellipse(50% 50%);shape-margin:calc(0.3*var(--wd-cm))"; }
    if (cls === "top" && x.ha) { css += x.ha === "center" ? ";margin-left:auto;margin-right:auto" : x.ha === "right" ? ";margin-left:auto" : ""; }
    if (cls === "free") { css += (x.ha === "right" ? ";right:0" : x.ha === "center" ? ";left:calc(50% - " + r2(b.w / 2) + cm : ";left:calc(" + (x.hp || 0) + cm) + ";top:calc(" + (x.vp || 0) + cm + ";z-index:" + ((k === "behind" ? -20 : 5) + (x.z || 0)); }
    var img = '<img src="' + (shape ? "data:image/svg+xml," + encodeURIComponent(shapeSvg(o.name, o.w, o.h, x.fill, x.tx)) : MORE.picSrc(o.name)) + '" alt="' + alt + '" draggable="false" style="' + s[1] + look + '">';
    if (turn) { img = '<span class="wd-turn" style="width:calc(' + o.w + cm + ";height:calc(" + o.h + cm + ";transform:translate(-50%,-50%) rotate(" + turn + "deg)" + flip + light + '">' + img + "</span>"; } else { css += light + (flip ? ";transform:" + flip.trim() : ""); }
    return '<span class="wd-pic wd-pic-' + cls + (x.g ? " is-grouped" : "") + '" data-pic="' + o.name + '" contenteditable="false" style="' + css + '">' + img + "</span>";
  };
  MORE.picSrc = function (name) { return DRAWN[name] ? K.PIC_DIR.replace("word-pics/", "word-igcse/pic-") + name + ".svg" : SHAPES[name] ? "data:image/svg+xml," + encodeURIComponent(shapeSvg(name, SHAPES[name][1], SHAPES[name][2])) : K.PIC_DIR + name + ".svg"; };
  MORE.turned = function (o) { return !!((readX(o).r || 0) % 360); };
  MORE.frameTurned = function (frame, n, desk) {   // a turned picture has a plain frame. Its size is in the Size box
    var r = n.getBoundingClientRect(), d = desk.getBoundingClientRect();
    frame.className = "wd-frame";
    frame.style.left = r.left - d.left - desk.clientLeft + desk.scrollLeft + "px"; frame.style.top = r.top - d.top - desk.clientTop + desk.scrollTop + "px"; frame.style.width = r.width + "px"; frame.style.height = r.height + "px";
  };

  /* ---------- 3. The paper ---------- */

  function two(n) { return (n < 10 ? "0" : "") + n; }
  function fieldText(code, c) {   // {PAGE} -> what the field shows. c: {name, folder, k, n}
    var d = new Date(), more = MORE.hfField && MORE.hfField(code, c);   // js/word-expert.js: StyleRef and properties
    if (more) { return more; }
    if (/^FILENAME/.test(code)) { return (/\\p/.test(code) ? "C:\\Users\\Sam\\" + (c.folder || "Documents") + "\\" : "") + c.name; }
    if (/^DATE/.test(code)) { return two(d.getDate()) + "/" + two(d.getMonth() + 1) + "/" + d.getFullYear(); }
    if (/^TIME/.test(code)) { return two(d.getHours()) + ":" + two(d.getMinutes()); }
    return code === "PAGE" ? String(c.label || c.k + 1) : code === "NUMPAGES" ? String(c.n) : "{" + code + "}";
  }
  function hfParts(t) { var x = String(t || "").split("\t"); return [x[0] || "", x[1] || "", x.slice(2).join(" ") || ""]; }
  function hfHtml(g, on, c) {
    return hfParts(g[on][0]).map(function (t, k) { return '<span class="wd-hf3-' + "lcr".charAt(k) + '">' + K.escHtml(t).replace(/\{ *([A-Z]+(?: \\p| [\w &;]+)?) *\}/g, function (m, code) { return '<span class="wd-field-in">' + K.escHtml(fieldText(code, c)) + "</span>"; }) + "</span>"; }).join("");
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
      var t = boxes.map(function (b) { return b.value.replace(/\t/g, " "); }).join("\t").replace(/\t+$/, ""), at = slot(hf.on), next = W.setPage(K.copy(env.paras), function (g) { g[at][0] = t; });
      if (hf.step) { env.paras = next; env.changed(); return; }
      next.styled = true;
      if (env.swapKeep(next)) { hf.step = true; }
    }
    function putField(code) { var b = boxes[hf.at], a = b.selectionStart, z = b.selectionEnd; b.value = b.value.slice(0, a) + code + b.value.slice(z); typed(); b.focus({ preventScroll: true }); b.setSelectionRange(a + code.length, a + code.length); }
    function word(on) { return on === "h" ? "header" : "footer"; }
    function slot(on) { return MORE.hfSlot ? MORE.hfSlot(env.paras, hf ? hf.k : 0, on) : on; }   // js/word-advanced.js: a different first page, odd and even pages
    function edithf(on, k) {
      if (env.composing) { env.finish(); }
      env.shutTool(false);
      hf = { on: on, k: k === undefined ? layout(env.paras).of[K.find(env.paras, env.sel.a).i] || 0 : k, at: 0, step: false };
      hfRow.hidden = false;
      boxes.forEach(function (b, n) { b.hidden = false; b.value = hfParts(W.setupOf(env.paras)[slot(on)][0])[n]; b.setAttribute("aria-label", (on === "h" ? "Header, " : "Footer, ") + ["left", "center", "right"][n]); });
      env.page.classList.add("is-dim");
      show();
      var s = spots[hf.k];
      if (s) { env.desk.scrollTop = on === "h" ? s.top - 10 : s.bottom - env.desk.clientHeight + 60; }
      boxes[0].focus({ preventScroll: true });
      var r = boxes[0].getBoundingClientRect(), low = window.visualViewport ? window.visualViewport.height : window.innerHeight;
      if (r.bottom > low - 20 || r.top < 90) { window.scrollBy({ top: r.top - low / 2, behavior: "instant" }); }
      env.say((MORE.hfName ? MORE.hfName(env, hf) : "The " + word(on)) + " has three places: left, center and right. A field shows its code here, such as {PAGE}. Click Close to see the result.");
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
          all("{PAGE}", (hf.on === "h" ? "Top" : "Bottom") + " of Page: Plain Number 2"), all("Page {PAGE} of {NUMPAGES}", (hf.on === "h" ? "Top" : "Bottom") + " of Page: Page X of Y")].concat(MORE.numMore ? MORE.numMore(env, hf, ui, edithf) : []);
      });
      ui.button(hfRow, "codes", "Field codes", "Show or hide field codes (Alt + F9)", function () { codes = !codes; B.codes.setAttribute("aria-pressed", codes ? "true" : "false"); show(); env.say(codes ? "Every page shows the codes of the fields." : "Every page shows the results of the fields."); });
      B.codes.setAttribute("aria-pressed", "false");
      ui.button(hfRow, "go", "Go to Footer", "", function () { edithf(hf.on === "h" ? "f" : "h", hf.k); });
      ui.button(hfRow, "shut", "Close Header and Footer", "Close Header and Footer (Esc)", function () { codes = false; B.codes.setAttribute("aria-pressed", "false"); leave(); env.shutTool(!env.touchy()); env.say("You are back in the main text."); });
    }
    PAGE_TOOLS.forEach(function (f) { f(env, ui, bar, { set: set, hfRow: hfRow, edithf: edithf, get hf() { return hf; } }); });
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
          var lines = linesOf(p, l.geos[x[0].sec].cols[0].w, env.paras), q = p.t.indexOf(W.PIC) >= 0 && W.k.pack(W.unpack(p)) ? W.pictures([p]).map(function (o) { return o.pic; }) : null, h = x.map(function (f) { var a = lines[f.a].a, b = lines[f.b - 1].b; return '<span class="wd-frag" data-k="' + f.page + '">' + env.lineHtml(p.t.slice(a, b), cl[i] ? cl[i].slice(a, b).concat([""]) : null, q) + "</span>"; }).join("");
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
        var d = sheets.children[n], m = s.geo.m, gp = MORE.hfFor ? MORE.hfFor(env.paras, l, g, n) : g, side = { left: s.geo.left * S + "px", right: m[3] * S + "px" };
        d.style.cssText = "top:" + s.top + "px;height:" + (s.bottom - s.top) + "px;left:" + s.left + "px;width:" + s.w + "px";
        ["h", "f"].forEach(function (on, q) {
          var e = d.children[q], html = hf && hf.on === on && hf.k === n ? "" : codes ? hfParts(gp[on][0]).map(function (t, z) { return '<span class="wd-hf3-' + "lcr".charAt(z) + '">' + K.escHtml(t.replace(/\{ */g, "{ ").replace(/ *\}/g, " }")) + "</span>"; }).join("") : hfHtml(gp, on, { k: n, label: gp.label, n: spots.length, name: name, folder: env.saved && env.saved.folder, env: env });
          if (e.innerHTML !== html) { e.innerHTML = html; }
          e.style.left = side.left; e.style.right = side.right;
          e.style[on === "h" ? "top" : "bottom"] = Math.min(1.25, m[on === "h" ? 0 : 1] / 2) * S + "px";
        });
        while (d.children.length > 2) { d.removeChild(d.lastChild); }
        (s.lines || []).forEach(function (x) { x.geo.cols.slice(1).forEach(function (c, q) { var e = el("div", "wd-colline"); e.style.cssText = "left:" + (x.geo.left + (x.geo.cols[q].x + x.geo.cols[q].w + c.x) / 2) * S + "px;top:" + (x.a - s.top) + "px;height:" + (x.b - x.a) + "px"; d.appendChild(e); }); });
        if (MORE.sheetMore) { MORE.sheetMore(env, d, n, { l: l, S: S, s: s, page: page, last: n === spots.length - 1 }); }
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
      if (hf) { B.go.firstChild.textContent = hf.on === "h" ? "Go to Footer" : "Go to Header"; B.go.setAttribute("aria-label", B.go.textContent); hfParts(W.setupOf(env.paras)[slot(hf.on)][0]).forEach(function (t, n) { if (boxes[n].value !== t && boxes[n].value.replace(/\t/g, " ") !== t) { boxes[n].value = t; } }); }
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
    if (s && !as) { s.text = MORE.stamp(env.paras); if (MORE.onSaved) { MORE.onSaved(env); } env.changed(); env.say("Saved again as " + docName(env) + " in " + s.folder + "."); return; }
    var ui = kit(env, {}), kinds = MORE.typesFor ? MORE.typesFor(env, TYPES) : TYPES, was = env.jobs.opened, type = s ? s.type || "docx" : was && /\.rtf$/i.test(was) ? "rtf" : "docx";
    ui.form("Save As", [{ k: "name", label: "File name", type: "text", v: s ? s.name : was ? was.replace(/\.\w+$/, "") : env.cfg.save.name || "Document1", wide: true }, { k: "type", label: "Save as type", type: "pick", v: type, opts: Object.keys(kinds).map(function (k) { return [k, kinds[k]]; }), change: MORE.typeChange },
      { k: "folder", label: "Folder", type: "pick", v: s ? s.folder : (env.cfg.save.folders || ["Documents"])[0], opts: (env.cfg.save.folders || ["Documents"]).map(function (x) { return [x, x]; }) }], function (v) {
      var n = v.name.trim().replace(new RegExp("\\." + v.type + "$", "i"), "").trim();
      if (v.type === "pdf") { env.jobs.pdf = { name: n, folder: v.folder, text: K.pdfText(env.paras) }; env.changed(); env.say("Practice only: no file was made. In Word, you would now have " + n + ".pdf in " + v.folder + "."); return; }
      env.saved = { name: n, folder: v.folder, type: v.type, text: MORE.stamp(env.paras) };
      if (MORE.onSaved) { MORE.onSaved(env); }
      env.changed();
      env.say("Saved as " + n + "." + v.type + " in " + v.folder + ".");
    }, { ok: "Save", check: function (v) { return K.badName(v.name); } });
  };
  TOOLS.push(function (env, ui, bars, B) {
    if (env.has("open")) {
      var b = ui.menu(null, "open", "Open", "Open a file", function () {
        return (env.cfg.files || []).filter(function (f) { return !/\.csv$/.test(f.name); }).map(function (f) { return { label: f.name, go: function () {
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
        var done = !env.toolBox.hidden && /All done\. (\d+)/.exec(env.toolBox.textContent);
        if (done) { t += ": " + done[1] + (done[1] === "1" ? " change" : " changes"); }   // the number that Word shows after Replace All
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

  function styleList(paras) { return ["normal", "h1", "h2"].concat(STYLES.h3 ? ["h3"] : [], ["title"],Object.keys(paras.styles || {}).filter(function (k) { return /^x-/.test(k); }).sort(function (a, b) { return STYLES[a].name < STYLES[b].name ? -1 : 1; })); }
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

  /* ---------- 8. Paragraphs, tab stops and lists (Section 4) ---------- */

  /* Every tab is a box (.wd-tabx) that is as wide as its tab stop needs. S: pixels in a cm. The widths come from the letters on the screen, so the text lines up exactly */
  MORE.fitTabs = function (page, paras, S) {
    paras.forEach(function (p, i) {
      if (p.t.indexOf("\t") < 0 || !page.children[i]) { return; }
      var node = page.children[i], tabs = Array.prototype.slice.call(node.querySelectorAll(".wd-tabx")), o = W.readPara(p.f), g = place(o), from = node.getBoundingClientRect().left - g.left * S;
      if (p.c || node.classList.contains("is-split")) { from = node.getBoundingClientRect().left; g = { left: 0, first: 0 }; }
      var stops = (o.tb ? o.tb.split("|").filter(Boolean) : o.ts ? ["l" + o.ts] : []).map(function (s) { return { k: s.charAt(0), at: Number(s.slice(1)) }; });
      if (g.first < 0) { stops.push({ k: "l", at: g.left }); }
      stops.sort(function (a, b) { return a.at - b.at; });
      tabs.forEach(function (t) { t.style.width = "0px"; });
      tabs.forEach(function (t, n) {
        var x = (t.getBoundingClientRect().left - from) / S, s = stops.filter(function (q) { return q.at > x + 0.03; })[0], to = s ? s.at : (Math.floor(x / 1.27 + 0.03) + 1) * 1.27, w = 0;
        if (s && s.k !== "l") {   // how wide the text is up to the next tab, line break or decimal point
          var r = document.createRange(), walk = document.createTreeWalker(node, 5), end = null, on = false, q;
          r.setStartAfter(t);
          while ((q = walk.nextNode()) && !end) {
            if (!on) { on = q === t; continue; }
            if (t.contains(q)) { continue; }
            if (q === tabs[n + 1] || q.nodeName === "BR") { end = [q.parentNode, Array.prototype.indexOf.call(q.parentNode.childNodes, q)]; } else if (s.k === "d" && q.nodeType === 3 && /[.,]\d/.test(q.data)) { end = [q, q.data.search(/[.,]\d/)]; }
          }
          if (end) { r.setEnd(end[0], end[1]); } else { r.setEndAfter(node.lastChild); }
          w = r.getBoundingClientRect().width / S;
          if (s.k === "c") { w /= 2; }
        }
        t.style.width = Math.max(0.08, to - w - x) * S + "px";
      });
    });
  };
  TOOLS.push(function (env) {   // pages without paper: the tabs are measured each time the page is drawn
    if (env.cfg.page) { return null; }
    var seen = null, fit = function () {
      if (!env.page) { return; }
      if (!seen && window.ResizeObserver) { seen = new ResizeObserver(function () { fit(); }); seen.observe(env.page); }
      var w = env.page.clientWidth; if (w && !env.composing) { var c = getComputedStyle(env.page); MORE.fitTabs(env.page, env.paras, (w - parseFloat(c.paddingLeft) - parseFloat(c.paddingRight)) / 16); }
    };
    return fit;
  });

  function each(env, fn, done) { env.applyPara(function (f, p, up) { var o = W.readPara(f); fn(o, p, up); return K.writePara(o); }, done); }
  function firstPara(env) { var l = env.touched(); return W.readPara((l[0] || env.herePara()).f); }
  function listSet(o, kind, look) { o.li = kind; o.bu = kind === "bullet" && look !== "disc" ? look : ""; o.nu = kind === "number" ? look : ""; o.in = 0; o.first = false; o.hg = 0; o.fi = 0; o.il = 0; if (!kind) { o.lv = 0; o.bp = -1; o.tp = -1; } }
  TOOLS.push(function (env, ui, bars) {
    var row = ui.group("Paragraph"), T = { list: "Bullets", num: "Numbering" };
    if (env.has("bullets")) {
      ui.menu(row, "bul", T.list, "Bullets", function () { return Object.keys(BULLETS).map(function (k) { return { label: BULLETS[k] + " " + k, go: function () { env.ready(); each(env, function (o) { listSet(o, "bullet", k); }, "The list has the bullet " + BULLETS[k] + "."); } }; }).concat([{ label: "None", go: function () { env.ready(); each(env, function (o) { listSet(o, "", ""); }, "The bullets are gone."); } }]); });
      ui.menu(row, "num2", T.num, "Numbering", function () { return ["123", "123p", "abc", "abcp", "ABC", "iii", "III"].map(function (k) { return { label: NUMBERS[k], go: function () { env.ready(); each(env, function (o) { listSet(o, "number", k); }, "The list counts " + NUMBERS[k] + "."); } }; }).concat([{ label: "None", go: function () { env.ready(); each(env, function (o) { listSet(o, "", ""); }, "The numbers are gone."); } }]); });
      ui.button(row, "adjust", "Adjust List Indents", "Adjust List Indents", function () {
        if (env.focused()) { env.readSel(); }
        var o = firstPara(env), g;
        if (!o.li) { env.say("Click in a list first.", true); return; }
        g = place(o);
        ui.form("Adjust List Indents", [{ k: "bp", label: o.li === "bullet" ? "Bullet position" : "Number position", type: "num", v: r2(g.left - g.hang), unit: "cm", max: 12 }, { k: "tp", label: "Text indent", type: "num", v: r2(g.left), unit: "cm", max: 14 }], function (v) {
          each(env, function (q) { if (q.li) { q.bp = r2(v.bp); q.tp = r2(v.tp); } }, "The bullet is at " + r2(v.bp) + " cm and the text at " + r2(v.tp) + " cm.");
        }, { check: function (v) { return v.tp <= v.bp ? "The text must start after the bullet." : ""; }, note: "Both numbers count from the left margin." });
      });
    }
    if (env.has("para")) {
      ui.button(row, "para", "Paragraph box", "Paragraph", function () {
        if (env.focused()) { env.readSel(); }
        var all = function (k, v) { var l = env.touched(); return (l.length ? l : [env.herePara()]).every(function (p) { return !!W.readPara(p.f)[k] === v; }); };   // a tick only if all the selected paragraphs have it
        var o = firstPara(env), g = place(o), sp = o.li ? "hang" : g.first < 0 ? "hang" : g.first > 0 ? "first" : "none", by = o.li ? g.hang : Math.abs(g.first);
        ui.form("Paragraph", [{ k: "al", label: "Alignment", type: "pick", v: o.al, opts: [["left", "Left"], ["center", "Centered"], ["right", "Right"], ["justify", "Justified"]], sub: "Indents and Spacing" },
          { k: "il", label: "Left", type: "num", v: r2(o.li ? g.left - g.hang : g.left + Math.min(0, g.first)), unit: "cm", max: 12, sub: "Indentation" }, { k: "ir", label: "Right", type: "num", v: o.ir, unit: "cm", max: 12 },
          { k: "sp", label: "Special", type: "pick", v: sp, opts: [["none", "(none)"], ["first", "First line"], ["hang", "Hanging"]], change: function (q) { if (q.sp.value !== "none" && !(Number(q.by.value) > 0)) { q.by.value = "1.27"; } if (q.sp.value === "none") { q.by.value = ""; } } }, { k: "by", label: "By", type: "text", v: by ? r2(by) : "" },
          { k: "sb", label: "Before", type: "num", v: o.sb, unit: "pt", max: 200, sub: "Spacing" }, { k: "sa", label: "After", type: "num", v: o.sa, unit: "pt", max: 200 }, { k: "ls", label: "Line spacing: Multiple, at", type: "num", v: o.ls, min: 0.5, max: 6 }].concat(!env.has("flow") ? [] : [
            { k: "wo", label: "Widow/Orphan control", type: "tick", v: all("nw", false), sub: "Line and Page Breaks" }, { k: "kn", label: "Keep with next", type: "tick", v: all("kn", true) }, { k: "kl", label: "Keep lines together", type: "tick", v: all("kl", true) }]), function (v) {
          var n = r2(Number(v.by) || 0);
          each(env, function (q) {
            q.al = v.al; q.ir = r2(v.ir); q.sb = v.sb; q.sa = v.sa; q.ls = v.ls;
            if (q.li) { q.bp = r2(v.il); q.tp = r2(v.il + (v.sp === "hang" && n ? n : 0.63)); } else { q.in = 0; q.first = false; q.il = r2(v.il); q.fi = v.sp === "first" ? n : 0; q.hg = v.sp === "hang" ? n : 0; }
            if (env.has("flow")) { q.nw = !v.wo; q.kn = v.kn; q.kl = v.kl; }
          }, "The paragraph settings have changed.");
        }, { check: function (v) { return v.sp !== "none" && !(Number(v.by) > 0 && Number(v.by) <= 10) ? "By: type a number from 0.1 to 10." : ""; } });
      });
    }
    if (env.has("tabs")) {
      ui.button(row, "tabs", "Tabs", "Tabs", function () { if (ui.start("tabs", "Tabs")) { tabBox(); } });
    }
    function stopsOf(o) { return o.tb ? o.tb.split("|").filter(Boolean) : o.ts ? ["l" + o.ts] : []; }
    var KINDS = { l: "Left", c: "Center", r: "Right", d: "Decimal" };
    function setStops(list, done) { list.sort(function (a, b) { return Number(a.slice(1)) - Number(b.slice(1)); }); each(env, function (q) { q.ts = 0; q.tb = list.join("|"); }, done); }
    function tabBox() {
      var box = env.toolBox, list = stopsOf(firstPara(env)), form = el("div", "wd-form"), now = el("div", "wd-menu"), rowb = el("p", "wd-savebox-buttons"), msg = el("p", "wd-savebox-msg"), l1 = el("label", "wd-cmbox"), pos = el("input"), l2 = el("label", "wd-field"), al = el("select");
      Array.prototype.slice.call(box.children, 1).forEach(function (x) { box.removeChild(x); });
      msg.setAttribute("role", "alert");
      pos.type = "number"; pos.min = "0.1"; pos.max = "20"; pos.step = "any"; pos.inputMode = "decimal"; pos.setAttribute("data-k", "pos"); al.setAttribute("data-k", "al");
      [el("span", null, "Tab stop position"), pos, el("span", null, "cm")].forEach(function (x) { l1.appendChild(x); });
      Object.keys(KINDS).forEach(function (k) { var op = el("option", null, KINDS[k]); op.value = k; al.appendChild(op); });
      l2.appendChild(el("span", null, "Alignment")); l2.appendChild(al);
      form.appendChild(l1); form.appendChild(l2);
      list.forEach(function (s) { var b = el("button", "wd-opt", "Clear " + s.slice(1) + " cm, " + KINDS[s.charAt(0)]); b.type = "button"; b.addEventListener("click", function () { setStops(list.filter(function (x) { return x !== s; }), "The tab stop at " + s.slice(1) + " cm is gone."); tabBox(); }); now.appendChild(b); });
      if (!list.length) { now.appendChild(el("span", "wd-form-note", "No tab stops yet. Word uses its own stops, every 1.27 cm.")); }
      [form, now, msg, rowb].forEach(function (x) { box.appendChild(x); });
      var add = function () {
        var n = r2(Number(pos.value));
        if (!(n > 0 && n <= 20)) { msg.textContent = "Type a position from 0.1 to 20 cm."; return; }
        setStops(list.filter(function (x) { return Number(x.slice(1)) !== n; }).concat([al.value + n]), "There is a " + KINDS[al.value].toLowerCase() + " tab stop at " + n + " cm.");
        tabBox();
      };
      env.toolButton(rowb, "Set", true, add);
      env.toolButton(rowb, "Clear All", false, function () { setStops([], "All the tab stops are gone."); tabBox(); });
      env.toolButton(rowb, "Close", false, function () { env.shutTool(!env.touchy()); });
      pos.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); add(); } });
      pos.focus({ preventScroll: true });
    }
    if (env.has("sort")) {
      ui.button(row, "sort", "Sort", "Sort", function () {
        if (env.focused()) { env.readSel(); }
        if (MORE.sortTable && env.herePara().c) { MORE.sortTable(env, ui); return; }
        var list = env.touched(), keep = env.sel;
        if (list.length < 2) { env.say("Select the lines that you want to sort first.", true); return; }
        ui.form("Sort Text", [{ k: "type", label: "Type", type: "pick", v: list.every(function (p) { return /^\s*[\d.,]+/.test(p.t); }) ? "num" : "text", opts: [["text", "Text"], ["num", "Number"]] }, { k: "dir", label: "Order", type: "pick", v: "up", opts: [["up", "Ascending"], ["down", "Descending"]] }], function (v) {
          env.sel = keep;
          var at = list.map(function (p) { return env.paras.indexOf(p); }), next = K.copy(env.paras), sorted = at.map(function (i) { return next[i]; }).sort(function (a, b) { return compare(a.t, b.t, v.type, v.dir); });
          at.forEach(function (i, n) { next[i] = sorted[n]; });
          env.swapKeep(K.withStyles(next, env.paras.styles)); env.showSel();
          env.say("The " + at.length + " lines are sorted.");
        });
      });
    }
    if (env.has("dropcap")) {
      ui.menu(row, "dropcap", "Drop Cap", "Drop Cap", function () { return [["None", 0], ["Dropped, 2 lines", 2], ["Dropped, 3 lines", 3], ["Dropped, 4 lines", 4]].map(function (x) { return { label: x[0], go: function () { env.ready(); var n = 0; each(env, function (o) { o.dc = n++ ? o.dc : x[1]; }, x[1] ? "The first letter is " + x[1] + " lines high." : "The drop cap is gone."); } }; }); });
    }
    if (row.children.length > 1) { bars.appendChild(row); }
    return null;
  });
  function compare(a, b, type, dir) {
    var x, num = function (t) { var m = /-?[\d.]+/.exec(String(t).replace(/,(?=\d{3})/g, "")); return m ? Number(m[0]) : Infinity; };
    x = type === "num" ? num(a) - num(b) : String(a).trim().localeCompare(String(b).trim(), "en", { sensitivity: "base" });
    return dir === "down" ? -x : x;
  }
  MORE.compare = compare;

  /* The paragraphs that start with these words ("on") are as in "is": left, right, first, hanging (cm), before, after (pt), line, align, tabs ([["l", 4], ["d", 12]]), bullet, number, bullet_at, text_at (cm),
     level, keep_next, keep_lines, widow, dropcap */
  MORE.checks.para = function (c, paras) {
    var bad = "", near = function (a, b) { return Math.abs(a - b) < 0.03; }, KIND = { l: "left", c: "center", r: "right", d: "decimal" };
    c.on.some(function (w) {
      var p = paras.filter(function (q) { return K.loose(q.t).indexOf(K.loose(w)) === 0; })[0], o = p && W.readPara(p.f), g = p && place(o), out = "";
      if (!p) { bad = "\u201c" + w + "\u201d is missing"; return true; }
      Object.keys(c.is).some(function (k) {
        var v = c.is[k], left = o.li ? g.left - g.hang : g.left + Math.min(0, g.first), stops, want;
        if (k === "left" && !near(left, v)) { out = "has a left indent of " + r2(left) + " cm"; } else if (k === "right" && !near(o.ir, v)) { out = "has a right indent of " + o.ir + " cm"; }
        else if (k === "first" && !near(Math.max(0, g.first), v)) { out = g.first > 0 ? "has a first line indent of " + r2(g.first) + " cm" : "has no first line indent"; }
        else if (k === "hanging" && !near(Math.max(0, -g.first), v)) { out = g.first < 0 ? "has a hanging indent of " + r2(-g.first) + " cm" : "has no hanging indent"; }
        else if (k === "before" && o.sb !== v) { out = "has " + o.sb + " pt before"; } else if (k === "after" && o.sa !== v) { out = "has " + o.sa + " pt after"; } else if (k === "line" && !near(o.ls, v)) { out = "has the line spacing " + o.ls; }
        else if (k === "align" && o.al !== v) { out = "is " + K.ALIGN[o.al][1]; }
        else if (k === "tabs") {
          stops = o.tb ? o.tb.split("|").filter(Boolean) : o.ts ? ["l" + o.ts] : []; want = v.map(function (x) { return x[0] + x[1]; });
          if (stops.join("|") !== want.join("|")) { out = stops.length ? "has the tab stops " + stops.map(function (s) { return s.slice(1) + " cm " + KIND[s.charAt(0)]; }).join(", ") : "has no tab stops"; }
        }
        else if (k === "bullet" && (o.li === "bullet" ? o.bu || "disc" : "") !== v) { out = o.li === "bullet" ? "has the bullet " + (o.bu || "disc") : "has no bullet"; }
        else if (k === "number" && (o.li === "number" ? o.nu || ["123", "abc", "iii"][o.lv] : "") !== v) { out = o.li === "number" ? "is in a list that counts " + NUMBERS[o.nu || ["123", "abc", "iii"][o.lv]] : "is not in a numbered list"; }
        else if (k === "level" && o.lv + 1 !== v) { out = o.lv ? "is in the sub-list" : "is in the main list"; }
        else if (k === "bullet_at" && !(o.li && near(g.left - g.hang, v))) { out = o.li ? "has its bullet or number at " + r2(g.left - g.hang) + " cm" : "is not in a list"; }
        else if (k === "text_at" && !(o.li && near(g.left, v))) { out = o.li ? "has its text at " + r2(g.left) + " cm" : "is not in a list"; }
        else if (k === "keep_next" && o.kn !== v) { out = o.kn ? "has Keep with next on" : "does not have Keep with next"; } else if (k === "keep_lines" && o.kl !== v) { out = o.kl ? "has Keep lines together on" : "does not have Keep lines together"; }
        else if (k === "widow" && o.nw === v) { out = o.nw ? "does not have Widow/Orphan control" : "has Widow/Orphan control on"; }
        else if (k === "dropcap" && o.dc !== v) { out = o.dc ? "has a drop cap of " + o.dc + " lines" : "has no drop cap"; }
        return !!out;
      });
      if (out) { bad = "\u201c" + K.short(p.t.trim().replace(/\t+/g, " ")) + "\u201d " + out; }
      return !!bad;
    });
    return bad;
  };
  MORE.checks.order = function (c, paras) {   // the paragraphs in "is" stand in this order
    var last = -1, bad = "", prev = "";
    c.is.some(function (w) {
      var i = -1;
      paras.some(function (p, n) { if (K.loose(p.t).indexOf(K.loose(w)) === 0) { i = n; } return i >= 0; });
      if (i < 0) { bad = "\u201c" + w + "\u201d is missing"; } else if (i < last) { bad = "\u201c" + w + "\u201d comes before \u201c" + prev + "\u201d"; }
      last = i; prev = w;
      return !!bad;
    });
    return bad;
  };

  /* ---------- 9. Tables (Section 5) ---------- */

  /* "bw" on a cell: how thick its lines are, in points: top, left, bottom, right. Lines of 0.5 pt need no "bw". A line inside the table belongs to two cells, so each one draws half of it */
  var SIDES = ["t", "l", "b", "r"], WEIGHTS = [0.5, 1, 1.5, 2.25, 3, 4.5];
  function weights(x) {   // the four weights of cell x. 0: no line
    var o = W.readPara(x.p.f), w = o.bw ? o.bw.split(",").map(Number) : [];
    return SIDES.map(function (s, k) { return x.bd.indexOf(s) < 0 ? 0 : w[k] || 0.5; });
  }
  function setWeights(x, w) {
    var o = W.readPara(x.p.f);
    x.bd = SIDES.filter(function (s, k) { return w[k]; }).join("");
    o.bw = w.some(function (v) { return v && v !== 0.5; }) ? w.map(function (v) { return v || 0.5; }).join(",") : "";
    x.p.f = K.writePara(o);
  }
  MORE.cellCss = function (p, i, paras) {
    var o = W.readPara(p.f), css = "", t, x, edge, w;
    if (o.bw) {
      t = K.tableAt(paras, i); x = t.cells[i - t.at]; w = weights(x);
      edge = [x.r === 0, x.c === 0, x.r + x.rs === t.rows, x.c + x.cs === t.w.length];
      css += ";border-width:" + [0, 3, 2, 1].map(function (k) { return edge[k] ? "max(1px,calc(" + w[k] + "*var(--pt) + 0.1px))" : "max(1px,calc((" + w[k] + "*var(--pt) + 1.2px)/2))"; }).join(" ");
    }
    if (o.rh) { css += ";min-height:calc(" + o.rh + "*var(--wd-cm))"; }
    if (o.va) { css += ";align-content:" + (o.va === "m" ? "center" : "end"); }
    if (o.td) { css += ";white-space:nowrap;writing-mode:vertical-rl" + (o.td === "up" ? ";writing-mode:sideways-lr" : ""); if (!o.va) { css += ";align-content:start"; } }
    return css.replace(/\*var\(--pt\)/g, " * var(--pt)");
  };
  function setLines(t, z, out, inn) {   // the lines around a block of cells and inside it, in points. 0 hides them. The cells beside the block share its lines
    z.list.forEach(function (x) { setWeights(x, [x.r === z.r1 ? out : inn, x.c === z.c1 ? out : inn, x.r + x.rs - 1 === z.r2 ? out : inn, x.c + x.cs - 1 === z.c2 ? out : inn]); });
    t.cells.forEach(function (x) {
      if (z.list.indexOf(x) >= 0) { return; }
      var across = x.c <= z.c2 && x.c + x.cs > z.c1, down = x.r <= z.r2 && x.r + x.rs > z.r1, w = weights(x);
      if (across && x.r === z.r2 + 1) { w[0] = out; } if (down && x.c === z.c2 + 1) { w[1] = out; } if (across && x.r + x.rs === z.r1) { w[2] = out; } if (down && x.c + x.cs === z.c1) { w[3] = out; }
      setWeights(x, w);
    });
  }
  function splitInto(t, x, cols, rows) {   // one cell becomes cols x rows cells. The words stay in the first one. Returns what is wrong, or ""
    var c0 = x.c, r0 = x.r, k, j, w, add = [];
    if (cols > 1 && x.cs === 1) {
      w = t.w[c0] / cols;
      t.cells.forEach(function (y) { if (y === x) { return; } if (y.c > c0) { y.c += cols - 1; } else if (y.c + y.cs > c0) { y.cs += cols - 1; } });
      t.w.splice(c0, 1); for (k = 0; k < cols; k++) { t.w.splice(c0, 0, w); }
      x.cs = cols;
    } else if (cols > x.cs) { return "This cell was merged from " + x.cs + " columns. Split it into " + x.cs + " or fewer."; }
    if (rows > 1 && x.rs === 1) {
      t.cells.forEach(function (y) { if (y === x) { return; } if (y.r > r0) { y.r += rows - 1; } else if (y.r + y.rs > r0) { y.rs += rows - 1; } });
      t.rows += rows - 1; x.rs = rows;
    } else if (rows > x.rs) { return "This cell was merged from " + x.rs + " rows. Split it into " + x.rs + " or fewer."; }
    var cs = x.cs, rs = x.rs, cw = Math.floor(cs / cols), rw = Math.floor(rs / rows), cells = [];
    for (j = 0; j < rows; j++) {
      for (k = 0; k < cols; k++) {
        var y = j || k ? K.newCell(x, 0, 0) : x;
        cells.push([y, r0 + j * rw, c0 + k * cw, j === rows - 1 ? rs - rw * j : rw, k === cols - 1 ? cs - cw * k : cw]);
        if (y !== x) { add.push(y); }
      }
    }
    cells.forEach(function (q) { q[0].r = q[1]; q[0].c = q[2]; q[0].rs = q[3]; q[0].cs = q[4]; });
    t.cells = t.cells.concat(add);
    return "";
  }
  function roomFor(paras, i) {   // how wide a table at paragraph i can be: the column it is in, or 16 cm on a page without paper
    if (!W.setupOf(paras).flow) { return 16; }
    return geometry(sections(paras)[sectionAt(paras, i)].set, W.setupOf(paras)).cols[0].w;
  }
  MORE.roomFor = roomFor;
  function total(t) { return t.w.reduce(function (a, b) { return a + b; }, 0); }
  function fitTo(t, room) { var k = room / total(t); t.w = t.w.map(function (w) { return Math.floor(w * k * 100) / 100; }); }
  function sortRows(t, keys, head) {   // keys: [{c, type, dir}]
    var rows = [], from = head ? 1 : 0, r;
    for (r = from; r < t.rows; r++) { rows.push(t.cells.filter(function (x) { return x.r === r; })); }
    var word = function (row, c) { var x = row.filter(function (y) { return y.c === c; })[0]; return x ? x.p.t : ""; };
    rows.sort(function (a, b) { var n = 0; keys.some(function (k) { n = compare(word(a, k.c), word(b, k.c), k.type, k.dir); return n; }); return n; });
    rows.forEach(function (row, n) { row.forEach(function (x) { x.r = from + n; }); });
  }
  MORE.tableOps = { setLines: setLines, splitInto: splitInto, sortRows: sortRows, fitTo: fitTo };
  function onTable(env, fn) {   // fn(t, z): changes table t for the block of cells z. It returns what to say, "!" and what is wrong, or [what to say, true: the cursor goes to the first cell of the block]
    env.ready();
    var i = K.find(env.paras, env.sel.a).i, z = env.block(), next, t, x, res, list;
    if (!env.paras[i].c) { env.say("Click in the table first.", true); return; }
    next = K.copy(env.paras); t = K.tableAt(next, i); x = t.cells[i - t.at];
    z = z ? W.blockIn(t, K.cellAt(t, z.r1, z.c1), K.cellAt(t, z.r2, z.c2)) : W.blockIn(t, x, x);
    var at = t.at, n = t.n, spot = [z.r1, z.c1];
    res = fn(t, z, next, i);
    if (typeof res === "string" && res.charAt(0) === "!") { env.say(res.slice(1), true); return; }
    list = K.withStyles(W.tableParas(t), env.paras.styles);
    next.splice.apply(next, [at, n].concat(list));
    if (!env.swapKeep(K.withStyles(next, env.paras.styles))) { return; }
    if (typeof res !== "string") { x = K.cellAt(K.tableAt(env.paras, at), spot[0], spot[1]); var pos = K.placeOfCell(env.paras, x); env.sel = { a: pos, b: pos }; res = res[0]; }
    env.draw(); env.showSel(); env.say(res);
  }
  function tableHere(env) { var i = K.find(env.paras, env.sel.a).i, t = env.paras[i].c ? K.tableAt(env.paras, i) : null; return t ? { t: t, x: t.cells[i - t.at] } : null; }
  MORE.sortTable = function (env, ui) {
    var h = tableHere(env), t = h.t, names = [], c, x;
    if (t.cells.some(function (y) { return y.rs > 1 || y.cs > 1; })) { env.say("This table has merged cells, so it cannot be sorted. Sort first, then merge.", true); return; }
    for (c = 0; c < t.w.length; c++) { x = K.cellAt(t, 0, c).p.t.trim(); names.push([String(c), "Column " + (c + 1) + (x ? ": " + K.short(x) : "")]); }
    var kind = [["text", "Text"], ["num", "Number"]], dir = [["up", "Ascending"], ["down", "Descending"]];
    ui.form("Sort the table", [{ k: "head", label: "My list has a header row", type: "tick", v: true }, { k: "c1", label: "Sort by", type: "pick", v: String(h.x.c), opts: names, sub: "First" }, { k: "type", label: "Type", type: "pick", v: "text", opts: kind }, { k: "dir", label: "Order", type: "pick", v: "up", opts: dir },
      { k: "c2", label: "Then by", type: "pick", v: "", opts: [["", "(none)"]].concat(names), sub: "When two rows are equal" }, { k: "type2", label: "Type", type: "pick", v: "text", opts: kind }, { k: "dir2", label: "Order", type: "pick", v: "up", opts: dir }], function (v) {
      onTable(env, function (q) {
        sortRows(q, [{ c: Number(v.c1), type: v.type, dir: v.dir }].concat(v.c2 === "" ? [] : [{ c: Number(v.c2), type: v.type2, dir: v.dir2 }]), v.head);
        return "The rows are sorted by " + names[Number(v.c1)][1].replace(/^Column \d+: /, "") + ". Every row stayed together.";
      });
    });
  };
  TOOLS.push(function (env, ui, bars, B) {
    var top = ui.group("Insert"), row = ui.group("Table"), wt = function (v) { return v ? v + " pt" : "No line"; };
    if (env.has("insfile")) {
      ui.menu(top, "insfile", "Text from File", "Text from File", function () {
        return env.cfg.files.filter(function (f) { return /\.csv$/.test(f.name); }).map(function (f) { return { label: f.name, go: function () {
          env.ready();
          var i = K.find(env.paras, env.sel.b).i, next = K.copy(env.paras), add = W.startParas({ paras: f.paras }), a;
          if (next[i].c) { env.say("Click outside the table first.", true); return; }
          if (!next[i].t && !next[i].c) { next.splice.apply(next, [i, 1].concat(add)); } else { i++; next.splice.apply(next, [i, 0].concat(add)); }
          env.swapKeep(K.withStyles(K.checkTables(next), env.paras.styles));
          a = K.placeOfPara(env.paras, i);
          env.sel = { a: a, b: a + add.map(function (p) { return p.t; }).join("\n").length };
          env.draw(); env.showSel(); env.follow();
          env.say("The text of " + f.name + " is on the page, and its lines are selected.");
        } }; });
      });
    }
    if (env.has("totable")) {
      ui.button(top, "totable", "Convert Text to Table", "Convert Text to Table", function () {
        if (env.focused()) { env.readSel(); }
        var list = env.touched(), keep = env.sel, most = function (sep) { return Math.max.apply(null, list.map(function (p) { return p.t.split(sep).length; })); };
        if (list.length < 2 || list.some(function (p) { return p.c; })) { env.say("Select all the lines of the text first.", true); return; }
        var by = most(",") > 1 ? "," : most("\t") > 1 ? "\t" : ",";
        ui.form("Convert Text to Table", [{ k: "cols", label: "Number of columns", type: "num", v: most(by), min: 1, max: 10 }, { k: "sep", label: "Separate text at", type: "pick", v: by, opts: [[",", "Commas"], ["\t", "Tabs"], [";", "Semicolons"]], change: function (q) { q.cols.value = most(q.sep.value); } }], function (v) {
          env.sel = keep;
          var n = Math.round(v.cols), at = env.paras.indexOf(env.touched()[0]), parts = env.touched().map(function (p) { return p.t.split(v.sep); }), t = W.newTable(n, parts.length), next = K.copy(env.paras);
          t.cells.forEach(function (x) { x.p.t = (parts[x.r][x.c] || "").trim(); });
          fitTo(t, Math.min(16, roomFor(env.paras, at)));
          next.splice.apply(next, [at, parts.length].concat(W.tableParas(t)));
          env.swapKeep(K.withStyles(K.checkTables(next), env.paras.styles));
          var pos = K.placeOfPara(env.paras, at); env.sel = { a: pos, b: pos };
          env.draw(); env.showSel(); env.follow();
          env.say("The table has " + n + " columns and " + parts.length + " rows.");
        }, { check: function (v) { return most(v.sep) < 2 ? "There are none of these in the text." : v.cols < 1 ? "Type the number of columns." : ""; } });
      });
    }
    if (env.has("lines")) {
      ui.button(row, "lines", "Borders and Shading", "Borders and Shading", function () {
        if (env.focused()) { env.readSel(); }
        var h = tableHere(env), z = env.block(), opts = [0].concat(WEIGHTS).map(function (v) { return [String(v), wt(v)]; }), w;
        if (!h) { env.say("Click in the table first.", true); return; }
        w = weights(h.t.cells[0]);
        ui.form("Borders and Shading", [{ k: "to", label: "Apply to", type: "pick", v: "table", opts: [["table", "Table"], ["cells", z ? "Selected cells" : "Cell"]] }, { k: "out", label: "Outside lines", type: "pick", v: String(w[0]), opts: opts }, { k: "inn", label: "Inside lines", type: "pick", v: String(w[3]), opts: opts }], function (v) {
          onTable(env, function (t, q) {
            setLines(t, v.to === "table" ? W.blockIn(t, t.cells[0], t.cells[t.cells.length - 1]) : q, Number(v.out), Number(v.inn));
            return "Outside: " + wt(Number(v.out)) + ". Inside: " + wt(Number(v.inn)) + ".";
          });
        });
      });
    }
    if (env.has("cells")) {
      ui.button(row, "rowh", "Row Height", "Row Height", function () {
        if (env.focused()) { env.readSel(); }
        var h = tableHere(env);
        if (!h) { env.say("Click in the table first.", true); return; }
        ui.form("Row Height", [{ k: "to", label: "Rows", type: "pick", v: "sel", opts: [["sel", "Selected rows"], ["all", "All rows"]] }, { k: "h", label: "Height, at least", type: "num", v: W.readPara(h.x.p.f).rh || 0.6, unit: "cm", max: 10 }], function (v) {
          onTable(env, function (t, z) {
            t.cells.forEach(function (x) { if (v.to === "all" || x.r <= z.r2 && x.r + x.rs > z.r1) { var o = W.readPara(x.p.f); o.rh = r2(v.h); x.p.f = K.writePara(o); } });
            return "The height is " + r2(v.h) + " cm.";
          });
        });
      });
      var set = function (key, v, say) { return function () { onTable(env, function (t, z) { z.list.forEach(function (x) { var o = W.readPara(x.p.f); o[key] = v; x.p.f = K.writePara(o); }); return say; }); }; };
      ui.menu(row, "valign", "Vertical Alignment", "Vertical Alignment", function () { return [{ label: "Top", go: set("va", "", "The text is at the top of the cell.") }, { label: "Center", go: set("va", "m", "The text is in the middle of the cell.") }, { label: "Bottom", go: set("va", "b", "The text is at the bottom of the cell.") }]; });
      ui.menu(row, "textdir", "Text Direction", "Text Direction", function () { return [{ label: "Horizontal", go: set("td", "", "The text goes across again.") }, { label: "Rotate all text 90\u00b0", go: set("td", "dn", "The text reads down.") }, { label: "Rotate all text 270\u00b0", go: set("td", "up", "The text reads up.") }]; });
    }
    if (env.has("splitcells")) {
      ui.button(row, "splitcells", "Split Cells", "Split Cells", function () {
        if (env.focused()) { env.readSel(); }
        if (!tableHere(env)) { env.say("Click in the table first.", true); return; }
        ui.form("Split Cells", [{ k: "cols", label: "Number of columns", type: "num", v: 2, min: 1, max: 5 }, { k: "rows", label: "Number of rows", type: "num", v: 1, min: 1, max: 5 }], function (v) {
          onTable(env, function (t, z) {
            if (z.list.length > 1) { return "!Click in one cell only."; }
            var bad = splitInto(t, z.list[0], Math.round(v.cols), Math.round(v.rows));
            return bad ? "!" + bad : ["The cell is now " + Math.round(v.cols * v.rows) + " cells.", true];
          });
        }, { check: function (v) { return v.cols * v.rows < 2 ? "Type 2 or more for the columns or the rows." : ""; } });
      });
    }
    if (env.has("fit")) {
      ui.menu(row, "fit", "AutoFit", "AutoFit", function () {
        return [{ label: "AutoFit Contents", go: function () { onTable(env, function (t, z, all, i) { var room = roomFor(all, i); W.autoFit(t); if (total(t) > room) { fitTo(t, room); } return "Each column is as wide as its words need."; }); } },
          { label: "AutoFit Window", go: function () { onTable(env, function (t, z, all, i) { fitTo(t, roomFor(all, i)); return "The table is now as wide as the text."; }); } }];
      });
    }
    if (top.children.length > 1) { bars.appendChild(top); }
    if (row.children.length > 1) { bars.appendChild(row); }
    return null;
  });

  /* The first table (or number "n") is as in "is": out and in (points, 0 for no line), room (true: it is not wider than its column, "full": it is exactly as wide), row_height {"1": cm} ("all" for every row),
     valign {"1": "center"} (row, or "all"), direction {"1,2": "up"} (row,column, or a row), style, sorted {col, type, dir}, after (points above the paragraph below the table) */
  MORE.checks.table_is = function (c, paras) {
    var t = W.tables(paras)[(c.n || 1) - 1], is = c.is_ || c.is, bad = "", last;
    if (!t) { return "is not on your page yet"; }
    last = K.sortCells({ cells: t.cells.slice() }).cells;
    var name = function (x) { return "\u201c" + K.short(x.p.t || "an empty cell") + "\u201d"; }, VA = { "": "top", m: "center", b: "bottom" }, rows = function (key, x) { return key === "all" || String(x.r + 1) === key || x.r + 1 + "," + (x.c + 1) === key; };
    Object.keys(is).some(function (k) {
      var v = is[k];
      if (k === "out" || k === "in") {
        last.some(function (x) {
          var w = weights(x), edge = [x.r === 0, x.c === 0, x.r + x.rs === t.rows, x.c + x.cs === t.w.length];
          return w.some(function (q, n) { if (edge[n] === (k === "out") && q !== v) { bad = "has " + (q ? "a line of " + q + " pt" : "no line") + (k === "out" ? " on the outside, at " : " on the inside, at ") + name(x); } return !!bad; });
        });
      } else if (k === "room") {
        var room = roomFor(paras, t.at), wide = total(t);
        if (wide > room + 0.06) { bad = "is " + r2(wide) + " cm wide, but there is only room for " + r2(room) + " cm"; } else if (v === "full" && wide < room - 0.1) { bad = "is " + r2(wide) + " cm wide, but the text is " + r2(room) + " cm wide"; }
      } else if (k === "row_height" || k === "valign" || k === "direction") {
        Object.keys(v).some(function (key) {
          return last.some(function (x) {
            var o = W.readPara(x.p.f);
            if (!rows(key, x)) { return false; }
            if (k === "row_height" && Math.abs((o.rh || 0) - v[key]) > 0.01) { bad = "has " + (o.rh ? "a height of " + o.rh + " cm" : "no exact height") + " in row " + (x.r + 1); }
            else if (k === "valign" && VA[o.va || ""] !== v[key]) { bad = "has " + name(x) + " at the " + VA[o.va || ""]; }
            else if (k === "direction" && (o.td || "") !== v[key]) { bad = "has " + name(x) + ({ up: " reading up", dn: " reading down" }[o.td] || " reading across"); }
            return !!bad;
          });
        });
      } else if (k === "style") {
        last.some(function (x) { var key = W.readPara(x.p.f).st || "", nm = key.indexOf("x-") === 0 ? key.slice(2).replace(/_/g, " ") : "Normal"; if (nm !== v) { bad = "has " + name(x) + " in the style " + nm; } return !!bad; });
      } else if (k === "sorted") {
        for (var r = 2; r < t.rows && !bad; r++) { var a = K.cellAt(t, r - 1, v.col - 1).p, b = K.cellAt(t, r, v.col - 1).p; if (compare(a.t, b.t, v.type || "text", v.dir || "up") > 0) { bad = "has \u201c" + a.t + "\u201d above \u201c" + b.t + "\u201d"; } }
      } else if (k === "after") { var p = paras[t.at + t.n], sb = p ? W.readPara(p.f).sb : 0; if (sb !== v) { bad = "has " + sb + " pt below it"; } }
      return !!bad;
    });
    return bad;
  };

  /* ---------- 10. Pictures and other objects (Section 6) ---------- */

  function onPic(env, fn, say) { return env.pics.set(function (o) { var x = readX(o); fn(o, x); writeX(o, x); }, say); }
  function putObject(env, name, fn) {   // a new picture or shape at the cursor
    env.ready();
    if (env.pics.at()) { env.pics.leave(); }
    var i = K.find(env.paras, env.sel.a), o = K.wholePic ? { name: name, w: W.PICS[name][1], h: W.PICS[name][2], wrap: "line", crop: [0, 0, 0, 0], alt: "", deco: false } : null, x = {}, a = env.sel.a;
    if (env.paras[i.i].c) { env.say("Click outside the table first.", true); return false; }
    fn(o, x); writeX(o, x);
    if (!env.change(a, env.sel.b, W.PIC, "", [K.withPic(K.withPic(env.lookHere(), null), o)])) { return false; }
    env.sel = { a: a, b: a + 1 }; env.lastKind = "";
    env.draw(); env.showSel();
    return true;
  }
  function toStart(env) {   // the anchor of the selected picture goes to the start of its paragraph
    var f = K.find(env.paras, env.sel.a), p = env.paras[f.i], t = p.t.slice(0, f.o).replace(/\ufffc/g, ""), looks, next, q;
    if (!t) { return; }
    next = K.copy(env.paras); q = next[f.i]; looks = W.unpack(q);
    var l = looks.splice(f.o, 1)[0]; looks.unshift(l);
    q.t = W.PIC + q.t.slice(0, f.o) + q.t.slice(f.o + 1); q.m = K.pack(looks);
    var a = K.placeOfPara(env.paras, f.i);
    env.swapKeep(K.withStyles(next, env.paras.styles)); env.sel = { a: a, b: a + 1 }; env.draw(); env.showSel();
  }
  function setWrap(o, x, k) {
    delete x.k;
    if (k === "square" || k === "tight") { o.wrap = o.wrap === "right" || x.ha === "right" ? "right" : "left"; if (k === "tight") { x.k = "tight"; } delete x.ha; }
    else if (k === "top") { o.wrap = "top"; delete x.hp; delete x.vp; } else if (k === "line") { o.wrap = "line"; ["ha", "hr", "hp", "vp", "z", "g"].forEach(function (q) { delete x[q]; }); } else { if (o.wrap === "right") { x.ha = "right"; } o.wrap = "line"; x.k = k; }
  }
  TOOLS.push(function (env, ui, bars, B) {
    var ins = ui.group("Insert"), fmt = ui.group("Picture"), any = ["picsize", "rotate", "picwrap", "position", "corrections", "shapes", "pane"].some(env.has), LETTER = { left: "Left", center: "Center", right: "Right" };
    if (env.has("shapes")) {
      ui.menu(ins, "shapes", "Shapes", "Shapes", function () { return ["srect", "soval", "sarrow", "sstar"].map(function (k) { return { pic: k, label: SHAPES[k][0], go: function () { if (putObject(env, k, function (o, x) { x.k = "front"; x.vp = 0.2; x.z = top(env); })) { env.say(SHAPES[k][0] + ": the shape is in front of the text."); } } }; }); });
      ui.button(ins, "textbox", "Text Box", "Text Box", function () { ui.form("Text Box", [{ k: "t", label: "Words in the box", type: "text", v: "", wide: true }], function (v) { if (putObject(env, "stext", function (o, x) { x.k = "front"; x.tx = v.t.trim(); x.vp = 0.2; x.z = top(env); })) { env.say("The text box is in front of the text."); } }, { check: function (v) { return v.t.trim() ? "" : "Type the words first."; } }); });
    }
    if (env.has("excel")) {   // cfg.excel: {"chart": name, "cells": [[...]]}
      ui.menu(ins, "excel", "Paste from Excel", "Paste from Excel", function () {
        var e = env.cfg.excel, l = [];
        if (e.chart) { l.push({ pic: e.chart, label: "The chart", go: function () { if (putObject(env, e.chart, function (o, x) { o.wrap = "line"; })) { env.say("The chart is on your page, and it is selected."); } } }); }
        if (e.cells) { l.push({ label: "The cells A1 to " + "ABCDEF".charAt(e.cells[0].length - 1) + e.cells.length, go: function () {
          env.ready();
          var t = W.newTable(e.cells[0].length, e.cells.length), res;
          t.cells.forEach(function (x) { x.p.t = e.cells[x.r][x.c]; });
          fitTo(t, Math.min(16, roomFor(env.paras, K.find(env.paras, env.sel.a).i)));
          res = K.putTable(env.paras, env.sel.b, t);
          if (!res) { env.say("Click outside the table first.", true); return; }
          env.swapKeep(res.paras); var a = K.placeOfPara(env.paras, res.at); env.sel = { a: a, b: a }; env.draw(); env.showSel(); env.say("The cells are a table on your page.");
        } }); }
        return l;
      });
    }
    if (env.has("shot")) { ui.menu(ins, "shot", "Screenshot of a window", "Screenshot", function () { return env.cfg.shots.map(function (k) { return { pic: k, label: DRAWN[k][0], go: function () { if (putObject(env, k, function () {})) { env.say("The screenshot is on your page, and it is selected."); } } }; }); }); }
    if (env.has("pane")) { ui.button(ins, "pane", "Selection Pane", "Selection Pane", function () { if (ui.start("pane", "Selection Pane")) { pane(); } }); }
    if (env.has("picsize")) {
      ui.button(fmt, "picsize", "Size", "Layout: Size", function () {
        var o = env.pics.at(), spot = env.sel; if (!o) { return; }
        var x = readX(o), p = W.PICS[o.name], ratio = o.w / o.h, tie = function (from) { return function (q) { if (!q.lock.checked) { return; } if (from === "w" && Number(q.w.value) > 0) { q.h.value = r2(Number(q.w.value) / ratio); } if (from === "h" && Number(q.h.value) > 0) { q.w.value = r2(Number(q.h.value) * ratio); } }; };
        ui.form("Layout: Size", [{ k: "h", label: "Height", type: "num", v: o.h, unit: "cm", max: 20, change: tie("h") }, { k: "w", label: "Width", type: "num", v: o.w, unit: "cm", max: 16, change: tie("w") }, { k: "lock", label: "Lock aspect ratio", type: "tick", v: true }].concat(env.has("rotate") ? [{ k: "r", label: "Rotation", type: "num", v: x.r || 0, unit: "\u00b0", max: 359 }] : []), function (v) {
          env.sel = spot;
          onPic(env, function (q, y) { q.w = Number(v.w); q.h = Number(v.h); if (v.r !== undefined) { y.r = Math.round(v.r) % 360; } }, "The picture is " + r2(v.w) + " cm wide and " + r2(v.h) + " cm high" + (v.r ? ", turned by " + Math.round(v.r) + " degrees" : "") + ".");
        }, { check: function (v) { return v.w < 0.5 || v.h < 0.5 ? "Type a size of 0.5 cm or more." : ""; }, note: "The first size of this picture is " + p[1] + " cm wide and " + p[2] + " cm high." });
      });
    }
    if (env.has("rotate")) {
      ui.menu(fmt, "rotate", "Rotate", "Rotate", function () {
        var by = function (d) { return function () { onPic(env, function (o, x) { x.r = ((x.r || 0) + d + 360) % 360; }, d > 0 ? "The picture is turned to the right." : "The picture is turned to the left."); }; }, flip = function (k, t) { return function () { onPic(env, function (o, x) { x[k] = !x[k]; }, t); }; };
        return [{ label: "Rotate Right 90\u00b0", go: by(90) }, { label: "Rotate Left 90\u00b0", go: by(-90) }, { label: "Flip Vertical", go: flip("fv", "The picture is flipped: top and bottom have changed places.") }, { label: "Flip Horizontal", go: flip("fh", "The picture is flipped: left and right have changed places.") }];
      });
    }
    if (env.has("picwrap")) {
      ui.menu(fmt, "picwrap", "Wrap Text", "Wrap Text", function () {
        var o = env.pics.at(), now = o && wrapOf(o);
        return Object.keys(WRAP).map(function (k) { return { label: WRAP[k], on: now === k, go: function () { if (k !== "line") { toStart(env); } onPic(env, function (q, x) { setWrap(q, x, k); if (k === "front" || k === "behind") { x.z = x.z || top(env); } }, "Wrap Text: " + WRAP[k] + "."); } }; });
      });
    }
    if (env.has("position")) {
      ui.button(fmt, "position", "Position", "Layout: Position", function () {
        var o = env.pics.at(), spot = env.sel, x = o && readX(o), k = o && wrapOf(o);
        if (!o) { return; }
        if (k === "line") { env.say("This picture is in line with the text, like a letter. Choose another Wrap Text first.", true); return; }
        var side = k === "square" || k === "tight", ha = side ? x.hp ? "abs" : o.wrap : x.ha || "abs";
        if (k === "top" && !x.ha) { ha = "left"; }
        ui.form("Layout: Position", [{ k: "ha", label: "Alignment", type: "pick", v: ha, opts: [["left", "Left"], ["center", "Centered"], ["right", "Right"], ["abs", "Absolute position"]], sub: "Horizontal" }, { k: "hr", label: "Relative to", type: "pick", v: x.hr || "column", opts: [["margin", "Margin"], ["column", "Column"]] }, { k: "hp", label: "Absolute position", type: "num", v: x.hp || 0, unit: "cm", max: 15 },
          { k: "vp", label: "Absolute position", type: "num", v: x.vp || 0, unit: "cm below the top of the paragraph", max: 15, sub: "Vertical" }], function (v) {
          env.sel = spot; toStart(env);
          onPic(env, function (q, y) {
            y.hr = v.hr; y.vp = r2(v.vp); y.hp = v.ha === "abs" ? r2(v.hp) : 0;
            if (side) { q.wrap = v.ha === "right" ? "right" : "left"; } else { y.ha = v.ha === "abs" ? "" : v.ha; }
          }, "The picture has a new place.");
        }, { check: function (v) { return side && v.ha === "center" ? "On this page, a centered picture needs Top and Bottom." : ""; }, note: "0 cm below the paragraph: the top of the picture is level with the first line." });
      });
    }
    if (env.has("corrections")) {
      ui.button(fmt, "corrections", "Corrections", "Picture Corrections", function () {
        var o = env.pics.at(), spot = env.sel, x; if (!o) { return; } x = readX(o);
        ui.form("Picture Corrections", [{ k: "br", label: "Brightness", type: "num", v: x.br || 0, unit: "%", min: -100, max: 100 }, { k: "ct", label: "Contrast", type: "num", v: x.ct || 0, unit: "%", min: -100, max: 100 }], function (v) {
          env.sel = spot; onPic(env, function (q, y) { y.br = Math.round(v.br); y.ct = Math.round(v.ct); }, "Brightness " + Math.round(v.br) + "%, contrast " + Math.round(v.ct) + "%.");
        }, { note: "0% is the picture as it was. A number below 0 makes it darker, or its colors closer together." });
      });
    }
    if (env.has("shapes")) {
      ui.menu(fmt, "fill", "Shape Fill", "Shape Fill", function () { return Object.keys(FILLS).map(function (k) { return { label: FILLS[k][0], go: function () { onPic(env, function (o, x) { if (SHAPES[o.name]) { x.fill = k; } }, "The fill is " + FILLS[k][0] + "."); } }; }); });
      ui.button(fmt, "words", "Edit Text", "Edit Text", function () { var o = env.pics.at(), spot = env.sel; if (!o || !SHAPES[o.name]) { return; } ui.form("Edit Text", [{ k: "t", label: "Words in the shape", type: "text", v: readX(o).tx || "", wide: true }], function (v) { env.sel = spot; onPic(env, function (q, x) { x.tx = v.t.trim(); }, "The words are in the shape."); }); });
    }
    function names() { var n = {}; return W.pictures(env.paras).map(function (q) { var l = W.PICS[q.pic.name][0], x = readX(q.pic); n[l] = (n[l] || 0) + 1; return { q: q, x: x, label: l + (n[l] > 1 ? " " + n[l] : "") + (x.tx ? ": " + x.tx : "") }; }); }
    function pane(note) {   // the list of all objects, the front one at the top
      var box = env.toolBox, list = names().sort(function (a, b) { return (b.x.k === "behind" ? -99 : 0) + (b.x.z || 0) - (a.x.k === "behind" ? -99 : 0) - (a.x.z || 0); }), menu = el("div", "wd-form"), row = el("p", "wd-savebox-buttons"), msg = el("p", "wd-savebox-msg");
      Array.prototype.slice.call(box.children, 1).forEach(function (c) { box.removeChild(c); });
      msg.setAttribute("role", "alert");
      box.appendChild(el("p", "wd-form-note", list.length ? "Tick the objects. The object at the top of the list is in front." : "There are no objects on this page yet."));
      list.forEach(function (n, k) { var l = el("label", "wd-tick"), i = el("input"); i.type = "checkbox"; i.setAttribute("data-k", "o" + k); l.appendChild(i); l.appendChild(el("span", null, n.label + (n.x.g ? " (Group " + n.x.g + ")" : ""))); n.box = i; menu.appendChild(l); });
      box.appendChild(menu); box.appendChild(msg); box.appendChild(row);
      if (note) { env.say(note); }
      var run = function (least, fn, say) { return function () {
        var on = list.filter(function (n) { return n.box.checked; }), next = env.paras;
        on.forEach(function (n) { if (n.x.g) { list.forEach(function (m) { if (m.x.g === n.x.g && on.indexOf(m) < 0) { on.push(m); } }); } });   // a group stays together
        if (on.length < least) { msg.textContent = least > 1 ? "Tick two or more objects first." : "Tick an object first."; return; }
        if (on.some(function (n) { return wrapOf(n.q.pic) === "line"; })) { msg.textContent = "An object in line with the text cannot be in a group or a layer. Choose another Wrap Text for it."; return; }
        var g = String(1 + list.reduce(function (m, n) { return Math.max(m, Number(n.x.g) || 0); }, 0)), zs = list.map(function (n) { return n.x.z || 0; }), hi = Math.max.apply(null, zs), lo = Math.min.apply(null, zs);
        on.forEach(function (n, k) { fn(n.x, g, hi + on.length - k, lo - 1 - k); var o = writeX(n.q.pic, n.x); next = W.reshape(next, n.q.pos, n.q.pos + 1, function (l) { return K.withPic(l, o); }); });
        env.swapKeep(next); env.draw(); pane(say);
      }; };
      env.toolButton(row, "Group", true, run(2, function (x, g) { x.g = g; }, "The objects are one group."));
      env.toolButton(row, "Ungroup", false, run(1, function (x) { delete x.g; }, "The objects are single again."));
      env.toolButton(row, "Bring to Front", false, run(1, function (x, g, hi) { x.z = hi; if (x.k === "behind") { x.k = "front"; } }, "It is in front of the other objects."));
      env.toolButton(row, "Send to Back", false, run(1, function (x, g, hi, lo) { x.z = lo; }, "It is behind the other objects."));
      env.toolButton(row, "Close", false, function () { env.shutTool(!env.touchy()); });
    }
    if (ins.children.length > 1) { bars.appendChild(ins); }
    if (!any || fmt.children.length < 2) { return null; }
    fmt.hidden = true; bars.appendChild(fmt);
    return function () { var o = env.pics.at(), shape = o && SHAPES[o.name]; fmt.hidden = !o; ["fill", "words"].forEach(function (k) { if (B[k]) { B[k].hidden = !shape; } }); if (B.corrections) { B.corrections.hidden = !!shape; } };
  });
  function top(env) { return 1 + W.pictures(env.paras).reduce(function (m, q) { return Math.max(m, readX(q.pic).z || 0); }, 0); }

  /* The picture "name" is as in "is": width, height (cm), stretched, rotate (degrees), flip ("", "h", "v"), wrap, side (left, center, right), rel (margin, column), below (cm below the top of the paragraph), left (cm),
     brightness, contrast, in (it is anchored in the paragraph that starts with these words), under (the paragraph above it starts so), words, fill, group (it is in one group with this object), above (it is in front of this object), count, alt */
  MORE.checks.pic_is = function (c, paras) {
    var all = W.pictures(paras), mine = all.filter(function (q) { return q.pic.name === c.name && (!c.says || K.loose(readX(q.pic).tx || "") === K.loose(c.says)); }), is = c.is, out = "";
    if (!mine.length) { return "is not on your page"; }
    mine.some(function (q, n) {
      var o = q.pic, x = readX(o), bad = "", k = wrapOf(o), side = k === "square" || k === "tight" ? x.hp ? "" : o.wrap : x.ha || (k === "top" ? "left" : ""), get = function (name) { return all.filter(function (y) { return y.pic.name === name; })[0]; };
      Object.keys(is).some(function (w) {
        var v = is[w], p = paras[q.i], y;
        if (w === "width" && Math.abs(o.w - v) > 0.051) { bad = "is " + o.w + " cm wide"; } else if (w === "height" && Math.abs(o.h - v) > 0.051) { bad = "is " + o.h + " cm high"; }
        else if (w === "stretched" && W.isStretched(o) !== v) { bad = v ? "is not stretched" : "is stretched"; }
        else if (w === "rotate" && (x.r || 0) % 360 !== v) { bad = x.r ? "is turned by " + x.r + "\u00b0" : "is not turned"; }
        else if (w === "flip" && (x.fh ? "h" : "") + (x.fv ? "v" : "") !== v) { bad = x.fh || x.fv ? "is flipped " + (x.fh && x.fv ? "both ways" : x.fh ? "horizontally" : "vertically") : "is not flipped"; }
        else if (w === "wrap" && k !== v) { bad = "is " + WRAP[k]; }
        else if (w === "side" && side !== v) { bad = side ? "is on the " + side : "is not lined up with a side"; }
        else if (w === "rel" && (x.hr || "column") !== v) { bad = "is lined up with the " + (x.hr || "column"); }
        else if (w === "below" && Math.abs((x.vp || 0) - v) > 0.051) { bad = "is " + (x.vp || 0) + " cm below the top of the paragraph"; }
        else if (w === "left" && (x.ha || Math.abs((x.hp || 0) - v) > 0.051)) { bad = "is " + (x.ha ? "lined up " + x.ha : (x.hp || 0) + " cm from the left"); }
        else if (w === "brightness" && (x.br || 0) !== v) { bad = "has a brightness of " + (x.br || 0) + "%"; } else if (w === "contrast" && (x.ct || 0) !== v) { bad = "has a contrast of " + (x.ct || 0) + "%"; }
        else if (w === "in" && K.loose(p.t.replace(/\ufffc/g, "")).indexOf(K.loose(v)) !== 0) { bad = "is in another paragraph"; }
        else if (w === "under" && !(paras[q.i - 1] && K.loose(paras[q.i - 1].t.replace(/\ufffc/g, "")).indexOf(K.loose(v)) === 0)) { bad = "is in another place"; }
        else if (w === "at_start" && q.o) { bad = "is not at the start of the paragraph"; }
        else if (w === "words" && K.loose(x.tx || "") !== K.loose(v)) { bad = x.tx ? "says \u201c" + x.tx + "\u201d" : "has no words"; }
        else if (w === "fill" && (x.fill || (o.name === "stext" ? "white" : "blue")) !== v) { bad = "is " + (FILLS[x.fill || "blue"][0]).toLowerCase(); }
        else if (w === "group") { y = get(v); if (!x.g || !y || readX(y.pic).g !== x.g) { bad = "is not in a group with the " + W.PICS[v][0].toLowerCase(); } }
        else if (w === "above") { y = get(v); if (!y || (x.k === "behind" ? -99 : 0) + (x.z || 0) <= (readX(y.pic).k === "behind" ? -99 : 0) + (readX(y.pic).z || 0)) { bad = "is behind the " + W.PICS[v][0].toLowerCase(); } }
        else if (w === "count" && mine.length !== v) { bad = "is there " + mine.length + " times"; }
        else if (w === "alt" && (o.deco || K.loose(o.alt || "").length < 8)) { bad = o.alt ? "has a very short alt text" : "has no alt text"; }
        return !!bad;
      });
      if (!n || !bad) { out = bad; }
      return !bad;
    });
    return out;
  };

  /* ---------- 11. Bookmarks and links (Section 7) ---------- */

  /* A link is a look: lk:b,Name (a bookmark), lk:f,file, lk:w,address of a web page or lk:m,e-mail address, with the address encoded. A bookmark is the look bm:Name on the words that it marks */
  MORE.typed = function (l, next) {   // the look of a letter that is typed after a link: not a link, unless the cursor is inside it
    if (!/(^| )(lk|bm):/.test(l)) { return l; }
    var o = K.readLook(l), n = K.readLook(next || "");
    if (o.lk !== n.lk) { delete o.lk; } if (o.bm !== n.bm) { delete o.bm; }
    return K.writeLook(o);
  };
  var LINKS = { b: "Place in This Document", f: "Existing File", w: "Web Page", m: "E-mail Address" };
  function readLink(v) { var m = /^([bfwm]),(.*)$/.exec(v || ""); return m ? { to: m[1], at: decodeURIComponent(m[2]) } : null; }
  function marked(paras, key) {   // every bookmark (key bm) or link (key lk): [{v, a, b, i, t}]
    var out = [], base = 0;
    paras.forEach(function (p, i) {
      var now = null;
      W.unpack(p).forEach(function (l, n) { var v = l.indexOf(key + ":") >= 0 ? K.readLook(l)[key] : ""; if (now && now.v === v) { now.b = base + n + 1; now.t += p.t.charAt(n); } else { now = v ? { v: v, a: base + n, b: base + n + 1, i: i, t: p.t.charAt(n) } : null; if (now) { out.push(now); } } });
      base += p.t.length + 1;
    });
    return out;
  }
  function setLook(env, a, b, key, v) { env.swapKeep(W.reshape(env.paras, a, b, function (l) { var o = K.readLook(l); if (v) { o[key] = v; } else { delete o[key]; } return K.writeLook(o); })); env.draw(); env.showSel(); }
  function linkAt(env) { return marked(env.paras, "lk").filter(function (q) { return env.sel.a >= q.a && env.sel.a <= q.b && env.sel.b <= q.b; })[0] || null; }
  function badLink(to, at) {
    if (!at) { return to === "b" ? "Choose a bookmark. If the list is empty, make the bookmark first." : "Type the address."; }
    if (to === "w" && !/^https?:\/\/[^\s/.]+(\.[^\s/.]+)+(\/\S*)?$/.test(at)) { return "A web address starts with https:// and has no spaces."; }
    if (to === "m" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(at)) { return "An e-mail address has one @ and no spaces."; }
    return "";
  }
  TOOLS.push(function (env, ui, bars) {
    var row = ui.group("Links");
    if (env.has("bookmark")) { ui.button(row, "bookmark", "Bookmark", "Bookmark", function () { if (ui.start("bookmark", "Bookmark")) { box(); } }); }
    function box() {
      var b = env.toolBox, list = marked(env.paras, "bm"), l = el("label", "wd-field"), i = el("input"), menu = el("div", "wd-menu"), msg = el("p", "wd-savebox-msg"), rowb = el("p", "wd-savebox-buttons"), spot = env.sel;
      Array.prototype.slice.call(b.children, 1).forEach(function (c) { b.removeChild(c); });
      msg.setAttribute("role", "alert"); i.type = "text"; i.autocomplete = "off"; i.spellcheck = false; i.maxLength = 40; i.setAttribute("data-k", "name");
      l.appendChild(el("span", null, "Bookmark name")); l.appendChild(i); b.appendChild(l);
      list.forEach(function (q) { var x = el("button", "wd-opt", q.v); x.type = "button"; x.addEventListener("click", function () { i.value = q.v; }); menu.appendChild(x); });
      if (!list.length) { menu.appendChild(el("span", "wd-form-note", "There are no bookmarks in this document yet.")); }
      [menu, msg, rowb].forEach(function (x) { b.appendChild(x); });
      var here = function () { return list.filter(function (q) { return q.v === i.value.trim(); })[0]; };
      env.toolButton(rowb, "Add", true, function () {
        var n = i.value.trim();
        if (!/^[A-Za-z][A-Za-z0-9_]*$/.test(n)) { msg.textContent = !n ? "Type a name first." : / /.test(n) ? "A bookmark name cannot have a space. Use _ or no space." : "A bookmark name starts with a letter and has only letters, numbers and _."; return; }
        if (spot.a === spot.b) { msg.textContent = "Select the words for the bookmark first."; return; }
        var next = env.paras; list.filter(function (q) { return q.v === n; }).forEach(function (q) { next = W.reshape(next, q.a, q.b, function (k) { var o = K.readLook(k); delete o.bm; return K.writeLook(o); }); });
        env.paras = next; env.sel = spot;
        setLook(env, spot.a, spot.b, "bm", n); env.shutTool(!env.touchy()); env.say("The bookmark " + n + " is there. You see it with \u00b6 on, in grey brackets.");
      });
      env.toolButton(rowb, "Delete", false, function () { var q = here(); if (!q) { msg.textContent = "Choose a bookmark in the list first."; return; } setLook(env, q.a, q.b, "bm", ""); box(); env.say("The bookmark is gone. The words are still there."); });
      env.toolButton(rowb, "Go To", false, function () { var q = here(); if (!q) { msg.textContent = "Choose a bookmark in the list first."; return; } env.shutTool(false); env.sel = { a: q.a, b: q.b }; env.showSel(); env.follow(); env.say("This is the bookmark " + q.v + "."); });
      env.toolButton(rowb, "Close", false, function () { env.shutTool(!env.touchy()); });
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); rowb.firstChild.click(); } });
      i.focus({ preventScroll: true });
    }
    if (env.has("link")) {
      ui.button(row, "link", "Link", "Insert Link or Edit Link", function () {
        if (env.focused()) { env.readSel(); }
        var q = linkAt(env), was = q && readLink(q.v), spot = q ? { a: q.a, b: q.b } : env.sel, many = env.text().slice(spot.a, spot.b).indexOf("\n") >= 0, names = marked(env.paras, "bm").map(function (x) { return x.v; }), files = env.cfg.linkfiles || [], sw = function (g) { ["b", "f", "w", "m"].forEach(function (k) { g[k].parentNode.hidden = g.to.value !== k; }); };
        if (spot.a === spot.b) { env.say("Select the words for the link first.", true); return; }
        if (many) { env.say("Select words in one paragraph only.", true); return; }
        var to = was ? was.to : "b", get = function (k, d) { return was && was.to === k ? was.at : d; };
        var g = ui.form(q ? "Edit Hyperlink" : "Insert Hyperlink", [{ k: "to", label: "Link to", type: "pick", v: to, opts: Object.keys(LINKS).map(function (k) { return [k, LINKS[k]]; }), change: sw }, { k: "b", label: "Bookmark", type: "pick", v: get("b", names[0] || ""), opts: names.length ? names.map(function (n) { return [n, n]; }) : [["", "(no bookmarks)"]] },
          { k: "f", label: "File", type: "pick", v: get("f", files[0] || ""), opts: files.length ? files.map(function (n) { return [n, n]; }) : [["", "(no files)"]] }, { k: "w", label: "Address", type: "text", v: get("w", ""), wide: true }, { k: "m", label: "E-mail address", type: "text", v: get("m", ""), wide: true }], function (v) {
          env.sel = spot; setLook(env, spot.a, spot.b, "lk", v.to + "," + encodeURIComponent(v[v.to].trim())); env.say("The words are a link now: " + LINKS[v.to] + ", " + v[v.to].trim() + ".");
        }, { check: function (v) { return badLink(v.to, v[v.to].trim()); }, note: "Text to display: " + env.text().slice(spot.a, spot.b) });
        var f = {}; ["to", "b", "f", "w", "m"].forEach(function (k) { f[k] = env.toolBox.querySelector("[data-k=" + k + "]"); }); sw(f); return g;
      });
      ui.button(row, "openlink", "Open Link", "Open Link (Ctrl + click)", function () {
        env.ready();
        var q = linkAt(env), v = q && readLink(q.v), to;
        if (!q) { env.say("Click in a link first.", true); return; }
        env.jobs.tried = (env.jobs.tried || []).filter(function (x) { return x !== q.t; }).concat([q.t]); env.changed();
        if (v.to === "b") {
          to = marked(env.paras, "bm").filter(function (x) { return x.v === v.at; })[0];
          if (!to) { env.say("This link does not work: there is no bookmark called " + v.at + ".", true); return; }
          env.sel = { a: to.a, b: to.b }; env.showSel(); env.follow(); env.say("The link works. It goes to the bookmark " + v.at + ".");
        } else if (v.to === "f" && (env.cfg.linkfiles || []).indexOf(v.at) < 0) { env.say("This link does not work: there is no file called " + v.at + ".", true); } else { env.say("The link opens: " + v.at + "."); }
      });
      ui.button(row, "unlink", "Remove Link", "Remove Hyperlink", function () { env.ready(); var q = linkAt(env); if (!q) { env.say("Click in a link first.", true); return; } setLook(env, q.a, q.b, "lk", ""); env.say("The link is gone. The words are still there."); });
    }
    if (row.children.length > 1) { bars.appendChild(row); }
    return null;
  });

  // The bookmark "name" is on the words "on" (its paragraph starts with them)
  MORE.checks.bookmark = function (c, paras) {
    var l = marked(paras, "bm"), q = l.filter(function (x) { return x.v === c.name; })[0], near = l.filter(function (x) { return x.v.toLowerCase() === c.name.toLowerCase(); })[0];
    if (c.none) { return q ? "is still there" : ""; }
    return !q ? near ? "is called " + near.v + " (look at the capital letters)" : "is not there yet" : K.loose(paras[q.i].t).indexOf(K.loose(c.on)) === 0 ? "" : "is at \u201c" + K.short(paras[q.i].t) + "\u201d";
  };
  // The words "words" are a link: "is" {to: b, f, w or m, at}. With "none": they are not a link. They can stand in more than one place: "in" is the start of the paragraph
  MORE.checks.link = function (c, paras) {
    var l = marked(paras, "lk"), q = l.filter(function (x) { return K.loose(x.t) === K.loose(c.words) && (!c.in || K.loose(paras[x.i].t).indexOf(K.loose(c.in)) === 0); })[0], v = q && readLink(q.v), part = l.filter(function (x) { return x.t.indexOf(c.words) >= 0 || c.words.indexOf(x.t.trim()) >= 0; })[0], at = function (t) { return t.toLowerCase().replace(/\/$/, ""); };
    if (c.none) { return q || part ? "is still a link" : ""; }
    if (!q) { return part ? "is not exactly the link: the link is on \u201c" + part.t + "\u201d" : "is not a link yet"; }
    if (v.to !== c.is.to) { return "links to: " + LINKS[v.to]; }
    if (c.is.to === "b" && !marked(paras, "bm").some(function (x) { return x.v === v.at; })) { return "links to a bookmark that is not there"; }
    return at(v.at) === at(c.is.at) ? "" : "links to " + v.at;
  };
  MORE.checks.tried = function (c, paras, ex) { var l = ex.jobs && ex.jobs.tried || [], bad = c.is.filter(function (w) { return !l.some(function (x) { return K.loose(x) === K.loose(w); }); }); return bad.length ? "\u201c" + bad[0] + "\u201d" : ""; };

  /* How the pages come out. "is": pages (how many), blank (how many pages have no words), together: [[start, start], ...] (these paragraphs are in the same column of the same page), whole: [start, ...] (these paragraphs are not split),
     last_lines: the least number of lines of a split paragraph on each side */
  MORE.checks.flows = function (c, paras) {
    var l = layout(paras), is = c.is, bad = "", find = function (w) { for (var i = 0; i < paras.length; i++) { if (K.loose(paras[i].t).indexOf(K.loose(w)) === 0) { return i; } } return -1; };
    var parts = function (w) { var i = find(w); return l.frags.filter(function (f) { return (f.cells || [f.i]).indexOf(i) >= 0; }); }, name = function (w) { return "\u201c" + w + "\u201d"; };
    if ("pages" in is && l.n !== is.pages) { bad = "has " + l.n + (l.n === 1 ? " page" : " pages"); }
    if (!bad && "blank" in is) { var full = {}; l.frags.forEach(function (f) { if (!f.brk && (f.cells || [f.i]).some(function (i) { return paras[i].t.trim(); })) { full[f.page] = 1; } }); var n = l.n - Object.keys(full).length; if (n !== is.blank) { bad = "has " + n + " empty " + (n === 1 ? "page" : "pages"); } }
    if (!bad && is.together) { is.together.some(function (x) { var a = parts(x[0]), b = parts(x[1]); if (!a.length || !b.length) { bad = "does not have " + name(a.length ? x[1] : x[0]); } else if (a[a.length - 1].page !== b[0].page || a[a.length - 1].col !== b[0].col) { bad = "has " + name(x[0]) + " and " + name(x[1]) + (a[a.length - 1].page !== b[0].page ? " on different pages" : " in different columns"); } return !!bad; }); }
    if (!bad && is.whole) { is.whole.some(function (w) { if (parts(w).length > 1) { bad = "has " + name(w) + " in two parts"; } return !!bad; }); }
    return bad;
  };

  MORE.layout = layout; MORE.sections = sections; MORE.setSection = setSection; MORE.linesOf = linesOf; MORE.styleKey = styleKey; MORE.BREAKS = BREAKS; MORE.kit = kit; MORE.trim = trim; MORE.docName = docName; MORE.PAGE_TOOLS = PAGE_TOOLS; MORE.hfParts = hfParts;   // for js/word-advanced.js
  MORE.styleKit = { fields: styleFields, from: styleFrom, change: changeStyle, own: own, key: keyByName, bad: badLook, list: styleList };   // for js/word-expert.js
  if (typeof window !== "undefined") { window.WordMore = MORE; } else if (typeof globalThis !== "undefined") { globalThis.WordMore = MORE; }
}());
