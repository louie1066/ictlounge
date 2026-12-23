/* Find and fix errors, for Excel Expert (Section 5): tracer arrows, Evaluate Formula, green triangles, the Watch Window and circular references.
   Only the excel-expert/ pages load it, before js/excel-advanced.js, which calls it for the sheet options, solution lines and checks below.

   A sheet's options, in its "adv" list:
     "trace"   Formulas > Formula Auditing: Trace Precedents, Trace Dependents and Remove Arrows. A line of text under the sheet says the same as the arrows
     "steps"   Evaluate Formula, with Step In, Step Out and Restart
     "errors"  green triangles, the warning sign beside the selected cell, Error Checking and its options (the rules, see RULES)
     "watch"   the Watch Window, under the sheet. "state": {"watch": ["F10", "Rates!B2"], "tab": "Orders"} starts it with some cells, and names a single sheet
     "loops"   the warning about a circular reference, the status bar and the Circular References list
   Solution lines: "Trace precedents F2" (add " x2" for two clicks), "Trace dependents K2", "Remove arrows", "Evaluate K9" (all the steps), "Convert C4:C6 to number",
     "Ignore error F5", "Rule empty on" (or off; the ids are in RULES), "Add watch F10, K9", "Delete watch F10".
   Checks (each has a "cell"): traced ("dir": "precedents" or "dependents", "levels": 1), evaluated, ignored, no_triangle ("cell": a range: nothing in it has a green triangle),
     rule_on ("rule": "empty"; "cell": any), watching ("is": ["F10", "K9"], the whole list; "cell": any), no_loop ("cell": any: no circular reference on the sheet).

   Different from Excel:
     Evaluate Formula drops the brackets as soon as their inside is worked out (Excel takes one more click). It works out IFS, SWITCH, LET and LAMBDA in one step.
     The arrows cannot be double-clicked, and an arrow from another sheet has the sheet's name beside it.
     The Watch Window is under the sheet, so it does not float, and it has no Book column. Each line has its own Delete Watch button.
     Excel has more rules (such as two-digit years). A formula is inconsistent here when the formulas on both sides of it (or above and below) match each other but not it.
     The circular warning shows once for each sheet on the page. Iterative calculation cannot be turned on here. */
(function () {
  "use strict";
  var X = null, said = "", book = null;   // book: the workbook whose sheet names and names are on show
  var RULES = [["error", "Cells containing formulas that result in an error", true], ["text", "Numbers formatted as text or preceded by an apostrophe", true],
    ["differs", "Formulas inconsistent with other formulas in the region", true], ["omits", "Formulas which omit cells in a region", true], ["empty", "Formulas referring to empty cells", false]];
  var NAMES = { "#DIV/0!": "Divide by Zero Error", "#N/A": "Value Not Available Error", "#NAME?": "Invalid Name Error", "#REF!": "Invalid Cell Reference Error", "#VALUE!": "Error in Value", "#NUM!": "Number Error" };
  var LISTS = /^(SUM|AVERAGE|COUNT|COUNTA|MIN|MAX|MEDIAN|SUBTOTAL)$/, SINGLE = /^(IF|IFERROR|ROUND|ROUNDUP|ROUNDDOWN|INT|ABS|MOD|SQRT|AND|OR|NOT|LEFT|RIGHT|MID|LEN|UPPER|LOWER)$/, WHOLE = /^(IFS|SWITCH|LET|LAMBDA)$/;
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  function keyOf(b) { return X.refKey(b.c1, b.r1); }
  function list(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }
  function plain(raw) { return raw.split(/("(?:[^"]|"")*")/).map(function (p, i) { return i % 2 ? p : p.replace(/\s/g, "").toUpperCase(); }).join(""); }

  /* ---------- 1. State ----------
     On doc: watch ([{ s: the number of the sheet, k: "F10" }]) and rules ({ empty: true }: only what differs from RULES).
     On each sheet, in s.au: edges (the arrows: { from, to, f: the formula in "to", d: "p" or "d" }), ign ({ key: its content }: ignored errors) and ev ({ key: formula }: evaluated to the end). */
  function start(doc, sheet) {
    doc.watch = []; doc.rules = {};
    if (sheet.state && sheet.state.tab && doc.tabs.length === 1) { doc.tabs[0] = sheet.state.tab; }
    doc.sheets.forEach(function (s) { s.au = { edges: [], ign: {}, ev: {} }; });
    ((sheet.state && sheet.state.watch) || []).forEach(function (t) { var w = place(doc, t); if (w) { doc.watch.push(w); } });
  }
  function meta(doc) {   // what a saved sheet keeps, or undefined when nothing here is in use
    var m = { watch: doc.watch || [], rules: doc.rules || {}, s: doc.sheets.map(function (s) { return s.au || {}; }) };
    return m.watch.length || Object.keys(m.rules).length || m.s.some(function (a) { return (a.edges || []).length || Object.keys(a.ign || {}).length || Object.keys(a.ev || {}).length; }) ? copy(m) : undefined;
  }
  function setMeta(doc, m) {
    doc.watch = copy(m ? m.watch : []); doc.rules = copy(m ? m.rules : {});
    doc.sheets.forEach(function (s, i) { var a = m && m.s[i] || {}; s.au = { edges: copy(a.edges || []), ign: copy(a.ign || {}), ev: copy(a.ev || {}) }; });
  }
  function place(doc, t) {   // "F10" or "Rates!B2" -> { s, k }
    var i = t.lastIndexOf("!"), n = i < 0 ? doc.active : doc.tabs.map(function (x) { return x.toUpperCase(); }).indexOf(X.sheetKey(t.slice(0, i))), r = X.parseRef(t.slice(i + 1));
    return n < 0 || !r ? null : { s: n, k: X.refKey(r.col, r.row) };
  }
  function proper(id) {   // RATES -> Rates: a sheet or a name as the learner wrote it
    var all = book ? book.tabs.concat(book.fixed ? [book.fixed.name] : [], Object.keys(book.names || {})) : [];
    return all.filter(function (t) { return t && String(t).toUpperCase() === String(id).toUpperCase(); })[0] || id;
  }
  function other(doc, i) {
    var o = doc.sheets[1 - i];
    return doc.sheets.length < 2 ? doc.fixed : { key: doc.tabs[1 - i].toUpperCase(), name: doc.tabs[1 - i], tab: doc.tabs[i], file: false, live: true, cells: o.cells, fmts: o.fmts };
  }
  function live(doc, i) { return X.makeSheet(doc.sheets[i].cells, doc.names, other(doc, i)); }

  /* ---------- 2. Which cells a formula uses ---------- */
  function sources(raw, names) {   // [{ sheet, box: "C2" or "F2:F9", src }]
    var out = [], seen = {};
    function add(sheet, box, src, single, fn) { var id = sheet + "!" + box; if (!seen[id]) { seen[id] = true; out.push({ sheet: sheet, box: box, src: src, single: single, fn: fn || "" }); } }
    function walk(n, fn) {
      if (!n || !n.type) { return; }
      if (n.type === "ref") { add(n.sheet, X.refKey(n.ref.col, n.ref.row), n.src, true, fn); }
      else if (n.type === "range") { add(n.sheet, X.boxText({ c1: Math.min(n.from.col, n.to.col), c2: Math.max(n.from.col, n.to.col), r1: Math.min(n.from.row, n.to.row), r2: Math.max(n.from.row, n.to.row) }), n.src, false, fn); }
      else if (n.type === "name") { var k = X.findName(names || {}, n.v), p = k === null ? null : X.nameParts(names[k]); if (p && p.box && X.boxOf(p.box)) { add(p.sheet.toUpperCase(), X.boxText(X.boxOf(p.box)), n.v, p.box.indexOf(":") === -1, fn); } }
      [n.l, n.r, n.a, n.fn].forEach(function (x) { walk(x, fn); });
      (n.args || []).forEach(function (x) { walk(x, n.name); });
    }
    try { walk(X.parseFormula(raw.slice(1)), ""); } catch (e) { return []; }
    return out;
  }
  // Every formula of sheet i with what it uses. A reference to the sheet's own name counts as this sheet
  function uses(doc, i) {
    var s = doc.sheets[i], own = doc.tabs[i].toUpperCase(), out = {};
    book = doc;
    Object.keys(s.cells).forEach(function (k) { if (X.isFormula(s.cells[k])) { out[k] = sources(s.cells[k], doc.names).map(function (x) { return Object.assign(x, { sheet: x.sheet === own ? "" : x.sheet && proper(x.sheet) }); }); } });
    return out;
  }
  function loops(doc, i) {   // the cells of sheet i that are part of a circular reference, in reading order
    var u = uses(doc, i), out = [];
    function next(k) { var o = []; (u[k] || []).forEach(function (x) { if (!x.sheet) { X.boxKeys(X.boxOf(x.box)).forEach(function (q) { if (u[q]) { o.push(q); } }); } }); return o; }
    Object.keys(u).forEach(function (k) {
      var seen = {}, todo = next(k);
      while (todo.length && !seen[k]) { var q = todo.pop(); if (!seen[q]) { seen[q] = true; todo = todo.concat(next(q)); } }
      if (seen[k]) { out.push(k); }
    });
    return out.sort(function (a, b) { var p = X.parseRef(a), q = X.parseRef(b); return p.row - q.row || p.col - q.col; });
  }

  /* ---------- 3. Tracer arrows ---------- */
  function near(u, k, d) {   // the arrows that belong to one cell: from what it uses ("p"), or to the formulas that use it ("d")
    if (d === "p") { return (u[k] || []).map(function (x) { return { from: (x.sheet ? x.sheet + "!" : "") + x.box, to: k }; }); }
    return Object.keys(u).filter(function (f) { return u[f].some(function (x) { return !x.sheet && X.inBox(X.boxOf(x.box), k); }); }).map(function (f) { return { from: k, to: f }; });
  }
  function level(u, k, d, n) {   // the arrows of level n (1 is the first), without the arrows of the levels before it
    var had = {}, front = [k], out = [];
    for (var q = 1; q <= n; q++) {
      out = []; var done = {};
      front.forEach(function (c) { if (done[c]) { return; } done[c] = true; near(u, c, d).forEach(function (e) { var id = e.from + ">" + e.to; if (!had[id]) { had[id] = true; out.push(e); } }); });
      front = [];
      out.forEach(function (e) { if (d === "d") { front.push(e.to); } else if (e.from.indexOf("!") === -1) { front = front.concat(X.boxKeys(X.boxOf(e.from)).filter(function (c) { return u[c]; })); } });
      if (!out.length) { break; }
    }
    return out;
  }
  function edges(s) { s.au.edges = s.au.edges.filter(function (e) { return s.cells[e.to] === e.f; }); return s.au.edges; }   // an arrow goes when its formula changes
  function traceOp(doc, s, op) {
    var i = doc.sheets.indexOf(s), u = uses(doc, i), have = {}, n, now;
    if (op.d === "p" && !X.isFormula(s.cells[op.key] || "")) { return "The Trace Precedents command needs a cell with a formula. " + op.key + (s.cells[op.key] ? " holds a typed value." : " is empty."); }
    edges(s).forEach(function (e) { have[e.from + ">" + e.to] = true; });
    for (n = 1; n < 30; n++) {
      now = level(u, op.key, op.d, n);
      if (!now.length) { return n > 1 ? "There are no more levels. In Excel, you hear a beep." : op.d === "p" ? op.key + " does not use any other cells." : "No formula on this sheet uses " + op.key + "."; }
      var fresh = now.filter(function (e) { return !have[e.from + ">" + e.to]; });
      if (fresh.length) {
        fresh.forEach(function (e) { s.au.edges.push({ from: e.from, to: e.to, f: s.cells[e.to], d: op.d }); });
        said = n > 1 ? "Level " + n + " shows now. " + words(fresh, op.d) : words(fresh, op.d);
        return "";
      }
    }
    return "";
  }
  function words(es, d) {   // "F2 uses C2, D2 and E2." or "K2 is used by G2 and G3."
    var by = {}, order = [];
    es.forEach(function (e) { var a = d === "p" ? e.to : e.from, b = d === "p" ? e.from : e.to; if (!by[a]) { by[a] = []; order.push(a); } by[a].push(b); });
    return order.map(function (a) { return a + (d === "p" ? " uses " : " is used by ") + list(by[a]) + "."; }).join(" ");
  }

  /* ---------- 4. Green triangles ---------- */
  function ruleOn(doc, id) { return Object.prototype.hasOwnProperty.call(doc.rules || {}, id) ? doc.rules[id] : RULES.filter(function (r) { return r[0] === id; })[0][2]; }
  function textNumber(raw) { return /^'\s*[+-]?[\d.,]*\d%?\s*$/.test(raw || ""); }
  function numberIn(raw) { return raw.slice(1).trim().replace(/,/g, ""); }
  function flags(doc, i, all) {   // { F6: { rule, title, fix: { say, raw } } }. all: with the ignored ones
    var s = doc.sheets[i], out = {}, sh = live(doc, i), u = uses(doc, i), loop = {};
    loops(doc, i).forEach(function (k) { loop[k] = true; });
    function f(c, r) { return c > 0 && r > 0 ? s.cells[X.refKey(c, r)] || "" : ""; }
    function pair(raw, a, b, dc, dr) {   // a and b are the formulas before and after this one: -1 no pattern, 0 this one is different, 1 it matches
      if (!X.isFormula(a) || !X.isFormula(b) || plain(X.shiftFormula(a, 2 * dc, 2 * dr)) !== plain(b)) { return -1; }
      return plain(X.shiftFormula(a, dc, dr)) === plain(raw) ? 1 : 0;
    }
    function numberAt(c, r, me) { var k = c > 0 && r > 0 ? X.refKey(c, r) : ""; return k && k !== me && typeof sh.value(k) === "number" && (s.cells[k] || "") !== ""; }
    function omits(k, p) {   // a total that leaves out a number next to its range
      var hit = null;
      u[k].some(function (x) {
        var b = X.boxOf(x.box), n = Object.assign({}, b), up;
        if (x.single || x.sheet || !LISTS.test(x.fn) || !x.src || x.src.indexOf(":") === -1) { return false; }
        up = b.c1 === b.c2 && b.c1 === p.col; if (!up && !(b.r1 === b.r2 && b.r1 === p.row)) { return false; }
        if (up) { while (numberAt(b.c1, n.r2 + 1, k)) { n.r2++; } while (numberAt(b.c1, n.r1 - 1, k)) { n.r1--; } }
        else { while (numberAt(n.c2 + 1, b.r1, k)) { n.c2++; } while (numberAt(n.c1 - 1, b.r1, k)) { n.c1--; } }
        if (X.boxText(n) !== X.boxText(b)) { hit = { say: "Update Formula to Include Cells", raw: s.cells[k].replace(new RegExp(x.src.replace(/\$/g, "\\$"), "i"), X.boxText(n)) }; }
        return !!hit;
      });
      return hit;
    }
    Object.keys(s.cells).forEach(function (k) {
      var raw = s.cells[k], p = X.parseRef(k), v, hit = null, fix;
      if (!all && s.au && s.au.ign[k] === raw || loop[k]) { return; }
      if (!X.isFormula(raw)) { if (textNumber(raw) && ruleOn(doc, "text")) { out[k] = { rule: "text", title: "Number Stored as Text", fix: { say: "Convert to Number", raw: numberIn(raw) } }; } return; }
      v = sh.value(k);
      if (X.isErr(v)) { if (ruleOn(doc, "error")) { out[k] = { rule: "error", title: NAMES[v.code] || "Error " + v.code, fix: null }; } return; }
      if (ruleOn(doc, "differs")) {
        var col = pair(raw, f(p.col, p.row - 1), f(p.col, p.row + 1), 0, 1), row = pair(raw, f(p.col - 1, p.row), f(p.col + 1, p.row), 1, 0);
        if (col === 0 && row !== 1) { hit = { say: "Copy Formula from Above", raw: X.shiftFormula(f(p.col, p.row - 1), 0, 1) }; }
        else if (row === 0 && col !== 1) { hit = { say: "Copy Formula from Left", raw: X.shiftFormula(f(p.col - 1, p.row), 1, 0) }; }
        if (hit) { out[k] = { rule: "differs", title: "Inconsistent Formula", fix: hit }; return; }
      }
      if (ruleOn(doc, "omits") && (fix = omits(k, p))) { out[k] = { rule: "omits", title: "Formula Omits Adjacent Cells", fix: fix }; return; }
      if (ruleOn(doc, "empty") && u[k].some(function (x) { return x.single && !x.sheet && (s.cells[x.box] || "") === ""; })) { out[k] = { rule: "empty", title: "Formula Refers to Empty Cells", fix: null }; }
    });
    return out;
  }
  function inOrder(o) { return Object.keys(o).sort(function (a, b) { var p = X.parseRef(a), q = X.parseRef(b); return p.row - q.row || p.col - q.col; }); }

  /* ---------- 5. Evaluate Formula ----------
     A formula is a tree. next() finds the part that Excel works out next, reduce() puts its value in its place, and draw() writes the formula as pieces:
     { t: text, u: underlined (next), i: italic (the last result) }. */
  function tree(raw) { return copy(X.parseFormula(raw.slice(1))); }
  function next(n) {
    var i, hit, a;
    if (!n || n.done || /^(num|str|bool|err|blank|range|sref|spill)$/.test(n.type)) { return null; }
    if (n.type === "ref" || n.type === "name") { return n; }
    if (n.type === "neg" || n.type === "pct") { return next(n.a) || n; }
    if (n.type === "bin") { return next(n.l) || next(n.r) || n; }
    if (n.type !== "call" || WHOLE.test(n.name)) { return n; }
    if (n.name === "IF" && n.args.length > 1) {   // the test first, then only the part that is needed
      if ((hit = next(n.args[0]))) { return hit; }
      var t = known(n.args[0]);
      a = X.isErr(t) || typeof t === "string" ? null : n.args[t ? 1 : 2];
      return a && next(a) || n;
    }
    for (i = 0; i < n.args.length; i++) {
      a = n.args[i];
      if (!SINGLE.test(n.name) && /^(ref|name)$/.test(a.type)) { continue; }   // SUM(B2,C2) reads its cells itself
      if ((hit = next(a))) { return hit; }
    }
    return n;
  }
  function known(n) { return n.done ? n.v : n.type === "err" ? new X.XlError(n.v) : n.v; }
  function whole(n) {   // the tree as the engine reads it
    if (!n || typeof n !== "object") { return n; }
    if (n.done) { return n.v === null ? { type: "blank" } : X.isErr(n.v) ? { type: "err", v: n.v.code } : { type: typeof n.v === "number" ? "num" : typeof n.v === "boolean" ? "bool" : "str", v: n.v }; }
    var o = Object.assign({}, n);
    ["l", "r", "a", "fn"].forEach(function (k) { if (o[k]) { o[k] = whole(o[k]); } });
    if (o.args) { o.args = o.args.map(whole); }
    return o;
  }
  function reduce(n, calc) { var v = calc(whole(n)); n.done = true; n.v = v; return v; }
  function shown(v) { return v === null ? "0" : typeof v === "string" ? '"' + v.replace(/"/g, '""') + '"' : X.display(v); }
  function draw(n, hot, last) {
    var out = [];
    function put(t, u, i) { var z = out[out.length - 1]; if (z && z.u === u && z.i === i) { z.t += t; } else { out.push({ t: t, u: u, i: i }); } }
    function go(n1, u) {
      var here = u || n1 === hot, w = function (t) { put(t, here, false); };
      if (n1.done) { put(shown(n1.v), here, n1 === last); return; }
      if (n1.par) { w("("); }
      if (n1.type === "bin") { go(n1.l, here); w(n1.op); go(n1.r, here); }
      else if (n1.type === "neg") { w("-"); go(n1.a, here); }
      else if (n1.type === "pct") { go(n1.a, here); w("%"); }
      else if (n1.type === "call" || n1.type === "apply") { if (n1.fn) { go(n1.fn, here); } else { w(n1.name); } w("("); n1.args.forEach(function (a, i) { if (i) { w(","); } go(a, here); }); w(")"); }
      else if (n1.type === "ref" || n1.type === "range") { w((n1.sheet ? X.quoteSheet(proper(n1.sheet)) + "!" : "") + n1.src); }
      else if (n1.type === "blank") { w(""); }
      else { w(n1.type === "str" ? shown(n1.v) : n1.type === "name" ? proper(n1.v) : n1.type === "err" || n1.type === "sref" ? String(n1.v) : X.display(n1.v)); }
      if (n1.par) { w(")"); }
    }
    go(n, false);
    return out;
  }
  // One formula being worked out: { parts(), step(), at(): the cell that is underlined (for Step In), done() }
  function evaluator(raw, calc) {
    var t = tree(raw), last = null;
    return { parts: function () { return draw(t, next(t), last); }, step: function () { var n = next(t); if (n) { reduce(n, calc); last = n; } },
      at: function () { var n = next(t); return n && n.type === "ref" && !n.sheet ? X.refKey(n.ref.col, n.ref.row) : ""; }, done: function () { return !next(t); } };
  }
  function steps(raw, sh) { var e = evaluator(raw, sh.work), out = [], n = 0, say = function () { return e.parts().map(function (p) { return p.u ? "[" + p.t + "]" : p.t; }).join("").replace(/\]\[/g, ""); }; out.push(say()); while (!e.done() && n++ < 200) { e.step(); out.push(say()); } return out; }   // for the tests: ["[B2]+C2", ...]
  function worker(doc, i) { var sh = live(doc, i); book = doc; return function (ast) { try { var v = X.evalNode(sh.names(ast), sh.value); return v === undefined ? null : v; } catch (e) { if (X.isErr(e)) { return e; } if (e && e.circular) { return 0; } throw e; } }; }

  /* ---------- 6. Solution lines, changes and checks ---------- */
  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    var m, R = "([A-Za-z]{1,3}\\d+(?::[A-Za-z]{1,3}\\d+)?)";
    if ((m = /^Trace (precedents|dependents) ([A-Za-z]{1,3}\d+)(?: x(\d))?$/i.exec(t))) { return { trace: true, d: m[1].charAt(0).toLowerCase(), key: m[2].toUpperCase(), n: Number(m[3] || 1) }; }
    if (/^Remove arrows$/i.test(t)) { return { clear: "all" }; }
    if ((m = /^Evaluate ([A-Za-z]{1,3}\d+)$/i.exec(t))) { return { ev: m[1].toUpperCase() }; }
    if ((m = new RegExp("^Convert " + R + " to number$", "i").exec(t))) { return X.boxOf(m[1].toUpperCase()) ? { num: m[1].toUpperCase() } : null; }
    if ((m = /^Ignore error ([A-Za-z]{1,3}\d+)$/i.exec(t))) { return { ign: m[1].toUpperCase() }; }
    if ((m = /^Rule (\w+) (on|off)$/i.exec(t))) { return RULES.some(function (r) { return r[0] === m[1].toLowerCase(); }) ? { rule: m[1].toLowerCase(), on: /n$/i.test(m[2]) } : null; }
    if ((m = /^(Add|Delete) watch (.+)$/i.exec(t))) { return { watch: m[2].split(/\s*,\s*/), off: /^d/i.test(m[1]) }; }
    return undefined;
  }
  function apply(doc, s, op) {
    said = "";
    var i = doc.sheets.indexOf(s), why = "", keys;
    if (op.trace) { for (var n = 0; n < (op.n || 1) && !why; n++) { why = traceOp(doc, s, op); } return why; }
    if (op.clear) { var had = edges(s).length; s.au.edges = op.clear === "all" ? [] : s.au.edges.filter(function (e) { return e.d !== op.clear; }); said = had ? "The arrows are gone." : "There are no arrows on this sheet."; return ""; }
    if (op.ev) { if (!X.isFormula(s.cells[op.ev] || "")) { return "Evaluate Formula needs a cell with a formula."; } s.au.ev[op.ev] = s.cells[op.ev]; return ""; }
    if (op.ign) { if (!flags(doc, i)[op.ign]) { return op.ign + " has no green triangle."; } s.au.ign[op.ign] = s.cells[op.ign]; said = "The triangle on " + op.ign + " is gone. The cell did not change."; return ""; }
    if (op.reset) { doc.sheets.forEach(function (x) { x.au.ign = {}; }); said = "Errors that you ignored show their triangles again."; return ""; }
    if (op.rule) { if (op.on === RULES.filter(function (r) { return r[0] === op.rule; })[0][2]) { delete doc.rules[op.rule]; } else { doc.rules[op.rule] = op.on; } return ""; }
    if (op.watch) {
      op.watch.some(function (t) {
        var w = place(doc, t), at = -1;
        if (!w) { why = "Type a cell, such as F10."; return true; }
        doc.watch.forEach(function (x, q) { if (x.s === w.s && x.k === w.k) { at = q; } });
        if (op.off) { if (at < 0) { why = t + " is not in the Watch Window."; } else { doc.watch.splice(at, 1); said = w.k + " is not in the Watch Window now. The cell did not change."; } }
        else if (at >= 0) { why = w.k + " is in the Watch Window already. Each cell can have only one watch."; }
        else { doc.watch.push(w); said = op.watch.length > 1 ? op.watch.length + " cells are in the Watch Window now." : w.k + " is in the Watch Window now."; }
        return !!why;
      });
      return why;
    }
    if (s.prot) { return "The sheet is protected. Unprotect it first."; }
    if (op.num) {
      keys = X.boxKeys(X.boxOf(op.num)).filter(function (k) { return textNumber(s.cells[k]); });
      if (!keys.length) { return "There are no numbers stored as text in " + op.num + "."; }
      keys.forEach(function (k) { s.cells[k] = numberIn(s.cells[k]); });
      said = list(keys) + (keys.length > 1 ? " hold numbers now." : " holds a number now.");
      return "";
    }
    if (op.set) { s.cells[op.set.key] = op.set.raw; said = op.set.key + " holds " + op.set.raw + " now."; return ""; }
    return "";
  }
  var CHECKS = ["traced", "evaluated", "ignored", "no_triangle", "rule_on", "watching", "no_loop"];
  function check(c, s, doc, i) {
    var got = "", k = c.cell;
    if (c.type === "traced") {
      var u = uses(doc, i), have = {}, d = c.dir.charAt(0), q, miss = 0;
      edges(s).forEach(function (e) { have[e.from + ">" + e.to] = true; });
      for (q = 1; q <= (c.levels || 1); q++) { level(u, k, d, q).forEach(function (e) { if (!have[e.from + ">" + e.to]) { miss = miss || q; } }); }
      return { ok: !miss, got: miss > 1 ? "Level " + miss + " of the arrows for " + k + " does not show yet" : "There are no arrows for the " + c.dir + " of " + k + " yet" };
    }
    if (c.type === "evaluated") { return { ok: s.au.ev[k] === s.cells[k], got: s.au.ev[k] ? "The formula in " + k + " has changed since then" : "You have not gone through all the steps of " + k + " yet" }; }
    if (c.type === "ignored") { return { ok: s.au.ign[k] === s.cells[k], got: flags(doc, i)[k] ? k + " still has its green triangle" : k + " was changed, not ignored" }; }
    if (c.type === "no_triangle") { var fl = flags(doc, i, !c.ignore), bad = inOrder(fl).filter(function (x) { return X.inBox(X.boxOf(k), x); }); return { ok: !bad.length, got: bad.length ? bad[0] + " has a problem: " + fl[bad[0]].title : "" }; }
    if (c.type === "rule_on") { return { ok: ruleOn(doc, c.rule), got: "The rule is still off" }; }
    if (c.type === "no_loop") { var lp = loops(doc, i); return { ok: !lp.length, got: "Circular References: " + lp[0] }; }
    var want = c.is.map(function (t) { return place(doc, t); }), same = function (a) { return function (b) { return a.s === b.s && a.k === b.k; }; };
    want.some(function (w) { if (!doc.watch.some(same(w))) { got = w.k + " is not in the Watch Window yet"; } return !!got; });
    if (!got) { doc.watch.some(function (w) { if (!want.some(same(w))) { got = w.k + " should not be in the Watch Window"; } return !!got; }); }
    return { ok: !got, got: got };
  }

  /* ---------- 7. On the page ----------
     c: what js/excel-course.js lets the advanced file use. h: { on, doc(), sheet(), run(op, said, what), go(n) } from js/excel-advanced.js */
  var NS = "http://www.w3.org/2000/svg";
  function attach(c, h) {
    var on = h.on, elx = c.elx, art = null, says = null, sign = null, box = null, bar = null, warned = null, open = false, now = {}, tap = c.coarse ? "tap" : "click";
    function key() { var a = c.sel(); return X.refKey(a.col, a.row); }
    function at() { return h.doc().active; }
    function ready() { return !c.editing() || c.commit(); }
    function button(cls, text, fn, label) { var b = elx("button", cls, text); b.type = "button"; if (label) { b.setAttribute("aria-label", label); } b.addEventListener("click", fn); return b; }
    function goTo(k) { var p = X.parseRef(k); c.select(p.col, p.row, true); }

    // --- Arrows ---
    function trace(d) { if (ready()) { h.run({ trace: true, d: d, key: key() }); } }
    function svg(name, at1) { var e = document.createElementNS(NS, name); Object.keys(at1).forEach(function (k) { e.setAttribute(k, at1[k]); }); return e; }
    function paintArrows() {
      var s = h.sheet(), es = edges(s), sh = es.length ? live(h.doc(), at()) : null, table = c.scroll.querySelector("table"), lines = [];
      art.textContent = ""; art.style.width = table.offsetWidth + "px"; art.style.height = table.offsetHeight + "px";
      es.forEach(function (e) {
        var far = e.from.indexOf("!") !== -1, b = far ? null : X.boxOf(e.from), a = far ? null : c.tds[keyOf(b)], z = c.tds[e.to], bad = !far && X.boxKeys(b).some(function (k) { return X.isErr(sh.value(k)); });
        if (!z || !far && !a) { return; }
        var g = svg("g", { "class": "xl-arrow" + (far ? " is-far" : bad ? " is-bad" : "") }), x1, y1, x2, y2, L = z.offsetLeft, T = z.offsetTop, W = z.offsetWidth, H = z.offsetHeight;
        if (far) { x1 = Math.max(12, L - 34); y1 = T > 40 ? T - 14 : T + H + 14; g.appendChild(svg("rect", { x: x1 - 9, y: y1 - 7, width: 18, height: 14, "class": "xl-arrow-sheet" })); }
        else {
          x1 = a.offsetLeft + (a.offsetLeft === L && a.offsetTop > T ? 24 : 9); y1 = a.offsetTop + a.offsetHeight * 0.72;
          if (b.c1 !== b.c2 || b.r1 !== b.r2) { var y = c.tds[X.refKey(b.c2, b.r2)]; if (y) { g.appendChild(svg("rect", { x: a.offsetLeft + 1, y: a.offsetTop + 1, width: y.offsetLeft + y.offsetWidth - a.offsetLeft - 2, height: y.offsetTop + y.offsetHeight - a.offsetTop - 2, "class": "xl-arrow-box" })); } }
        }
        if (!far && a === z) { return; }
        // (an arrow that goes up in the same column starts more to the right, so that a loop shows two lines)
        x2 = x1 < L ? L + 7 : x1 > L + W ? L + W - 7 : x1; y2 = y1 < T ? T + 7 : y1 > T + H ? T + H - 7 : y1;   // the arrow stops at the edge, so the number stays easy to read
        var r = Math.atan2(y2 - y1, x2 - x1), p = function (d, q) { return (x2 - 10 * Math.cos(r) + d * Math.cos(r + q)).toFixed(1) + " " + (y2 - 10 * Math.sin(r) + d * Math.sin(r + q)).toFixed(1); };
        g.appendChild(svg("path", { d: "M" + x1 + " " + y1 + "L" + x2 + " " + y2, "class": "xl-arrow-line" }));
        if (!far) { g.appendChild(svg("circle", { cx: x1, cy: y1, r: 3.5, "class": "xl-arrow-dot" })); }
        g.appendChild(svg("path", { d: "M" + x2 + " " + y2 + "L" + p(5, Math.PI / 2) + "L" + p(5, -Math.PI / 2) + "Z", "class": "xl-arrow-dot" }));
        art.appendChild(g);
        if (bad) { lines.push("The red arrow from " + e.from + " to " + e.to + " leads to an error."); }
      });
      var t = [words(es.filter(function (e) { return e.d === "p"; }), "p"), words(es.filter(function (e) { return e.d === "d"; }), "d")].concat(lines.filter(function (x, i) { return lines.indexOf(x) === i; })).filter(Boolean);
      says.hidden = !t.length; says.textContent = t.length ? "Arrows: " + t.join(" ") : "";
    }

    // --- Green triangles ---
    function paintSign() {
      var k = key(), f = now[k], td = c.tds[k];
      sign.hidden = !f || !td || c.editing();
      if (sign.hidden) { return; }
      var w = sign.offsetWidth, left = td.offsetLeft - w - 2;
      if (X.parseRef(k).col === 1) { left = td.offsetLeft + td.offsetWidth + 2; }
      sign.style.left = left + "px"; sign.style.top = td.offsetTop + (td.offsetHeight - sign.offsetHeight) / 2 + "px";
      sign.setAttribute("aria-label", "Error options for " + k + ": " + f.title); sign.title = f.title;
    }
    function openError(k, walk) {
      var f = now[k], P, menu = elx("div", "xl-em-list");
      if (!f) { return; }
      c.panelOpen(k + ": " + f.title, "xl-errbox"); P = c.panel();
      function item(t, fn) { var b = button("quiz-button pdf-secondary", t, fn); menu.appendChild(b); return b; }
      function done(op, what) { if (h.run(op, "", what)) { c.closePanel(false); if (walk) { check1(); } else { c.focusGrid(); } } }
      if (f.fix) {
        item(f.fix.say, function () {
          if (f.rule === "text") {   // every number stored as text in the selected cells
            var b = c.box(), box1 = X.inBox(b, k) ? X.boxText(b) : k, shut = X.boxKeys(X.boxOf(box1)).filter(function (q) { return textNumber(h.sheet().cells[q]) && c.given(q); });
            if (shut.length) { c.say(shut[0] + " is part of the task, so it is locked.", true); return; }
            done({ num: box1 }, "the numbers are text again"); return;
          }
          if (c.given(k)) { c.say(k + " is part of the task, so it is locked.", true); return; }
          done({ set: { key: k, raw: f.fix.raw } }, "the old formula is back");
        });
      }
      if (f.rule === "error" && on.steps) { item("Show Calculation Steps\u2026", function () { openSteps(); }); }
      item("Ignore Error", function () { done({ ign: k }); });
      if (!c.given(k)) { item("Edit in Formula Bar", function () { c.closePanel(false); c.bar.focus(); }); }
      item("Error Checking Options\u2026", openRules);
      if (walk && Object.keys(now).length > 1) { item("Next", function () { var a = inOrder(now), n = a[(a.indexOf(k) + 1) % a.length]; goTo(n); openError(n, true); }); }
      item("Close", function () { c.closePanel(); });
      P.appendChild(menu); menu.firstChild.focus({ preventScroll: true });
      c.say(k + " has a green triangle: " + f.title + ".");
    }
    function check1() {   // Formulas > Error Checking: goes from one triangle to the next
      if (!ready()) { return; }
      var a = inOrder(now);
      if (!a.length) { c.closePanel(false); c.say("The error check is complete for this sheet. There are no green triangles."); return; }
      goTo(a[0]); openError(a[0], true);
    }
    function openRules() {
      if (!ready()) { return; }
      c.panelOpen("Error Checking Options", "xl-rulebox");
      var P = c.panel(), set = elx("fieldset", "xl-panel-set"), ticks = RULES.map(function (r) {
        var l = elx("label", "xl-panel-choice"), i = elx("input"); i.type = "checkbox"; i.checked = ruleOn(h.doc(), r[0]); l.appendChild(i); l.appendChild(elx("span", null, r[1])); set.appendChild(l); return i;
      });
      set.insertBefore(elx("legend", null, "Error checking rules"), set.firstChild); P.appendChild(set);
      var row = c.panelButtons("OK", function () {
        RULES.forEach(function (r, n) { if (ticks[n].checked !== ruleOn(h.doc(), r[0])) { h.run({ rule: r[0], on: ticks[n].checked }); } });
        c.closePanel(false); c.focusGrid(); c.say(Object.keys(now).length ? "Green triangles now: " + list(inOrder(now)) + "." : "There are no green triangles now.");
      });
      row.appendChild(button("quiz-button pdf-secondary", "Reset Ignored Errors", function () { h.run({ reset: true }); }));
      ticks[0].focus({ preventScroll: true });
    }

    // --- Evaluate Formula ---
    function openSteps() {
      if (!ready()) { return; }
      var k0 = key(), s = h.sheet(), calc = worker(h.doc(), at()), stack = [], P, body = elx("div", "xl-ev"), row, go, inn, out;
      if (!X.isFormula(s.cells[k0] || "")) { c.say("Evaluate Formula needs a cell with a formula. " + key() + (s.cells[k0] ? " holds a typed value." : " is empty."), true); return; }
      try { stack.push({ k: k0, e: evaluator(s.cells[k0], calc) }); } catch (x) { c.say("Excel cannot read this formula. Check the brackets and commas first.", true); return; }
      c.panelOpen("Evaluate Formula", "xl-evbox"); P = c.panel();
      body.setAttribute("role", "status");
      P.appendChild(body); P.appendChild(elx("p", "xl-ce-note", "The underlined part is next. The newest result is in italics."));
      row = elx("div", "xl-panel-buttons");
      go = button("quiz-button xl-panel-ok", "Evaluate", step); inn = button("quiz-button pdf-secondary", "Step In", stepIn); out = button("quiz-button pdf-secondary", "Step Out", stepOut);
      [go, inn, out, button("quiz-button pdf-secondary", "Close", function () { c.closePanel(); })].forEach(function (b) { row.appendChild(b); });
      P.appendChild(row);
      function top() { return stack[stack.length - 1]; }
      function paint() {
        body.textContent = "";
        stack.forEach(function (x) {
          var p = elx("p", "xl-ev-line"), f = elx("span", "xl-ev-f");
          p.appendChild(elx("strong", null, x.k + " = "));
          x.e.parts().forEach(function (q) { var e = elx(q.u ? "u" : q.i ? "em" : "span", null, q.t); if (q.u && q.i) { e = elx("u"); e.appendChild(elx("em", null, q.t)); } f.appendChild(e); });
          p.appendChild(f); body.appendChild(p);
        });
        var all = stack.length === 1 && top().e.done(), k = top().e.at();
        go.textContent = all ? "Restart" : "Evaluate";
        inn.disabled = !k || !X.isFormula(s.cells[k] || "") || stack.some(function (x) { return x.k === k; });
        out.disabled = stack.length < 2;
        if (all && s.au.ev[k0] !== s.cells[k0]) { h.run({ ev: k0 }); }
      }
      function step() {
        if (stack.length === 1 && top().e.done()) { stack = [{ k: k0, e: evaluator(s.cells[k0], calc) }]; paint(); return; }
        if (top().e.done()) { stepOut(); return; }
        top().e.step(); paint();
      }
      function stepIn() { var k = top().e.at(); stack.push({ k: k, e: evaluator(s.cells[k], calc) }); paint(); go.focus({ preventScroll: true }); }
      function stepOut() { stack.pop(); top().e.step(); paint(); go.focus({ preventScroll: true }); }
      paint(); go.focus({ preventScroll: true });
      c.say("Evaluate Formula: " + tap + " Evaluate to work out the underlined part of " + k0 + ".");
    }

    // --- Watch Window ---
    function paintWatch() {
      var d = h.doc(), table, body, shs = {};
      box.hidden = !open;
      if (!open) { return; }
      var list1 = box.querySelector(".xl-watch-list"); list1.textContent = "";
      if (!d.watch.length) { list1.appendChild(elx("p", "xl-er-none", "No watches yet. Select a cell, then " + tap + " Add Watch.")); return; }
      table = elx("table", "xl-watch-table"); body = elx("thead"); var hr = elx("tr");
      ["Sheet", "Name", "Cell", "Value", "Formula", ""].forEach(function (t) { var th = elx("th", null, t); th.scope = "col"; if (!t) { th.setAttribute("aria-label", "Delete"); } hr.appendChild(th); });
      body.appendChild(hr); table.appendChild(body); body = elx("tbody");
      d.watch.forEach(function (w) {
        var s = d.sheets[w.s], sh = shs[w.s] = shs[w.s] || live(d, w.s), raw = s.cells[w.k] || "", tr = elx("tr"), full = (d.sheets.length > 1 ? d.tabs[w.s] + "!" : "") + w.k;
        var name = Object.keys(d.names || {}).filter(function (n) { return d.names[n] === full; })[0] || "", v = X.fmtValue(raw === "" ? null : sh.value(w.k), s.fmts[w.k], raw);
        function td(lab, x) { var e = elx("td"); e.setAttribute("data-l", lab); if (typeof x === "string") { e.textContent = x; if (!x) { e.className = "is-none"; } } else { e.appendChild(x); } tr.appendChild(e); return e; }
        td("Sheet", d.tabs[w.s]); td("Name", name); td("Cell", button("xl-watch-go", w.k, function () { if (!ready()) { return; } h.go(w.s); goTo(w.k); c.focusGrid(); }, "Go to " + full));
        td("Value", v || "(empty)").classList.add("xl-watch-v"); td("Formula", X.isFormula(raw) ? raw : "").classList.add("xl-watch-f");
        td("", button("xl-rb xl-rb-adv", "Delete Watch", function () { h.run({ watch: [full], off: true }); }, "Delete Watch: " + full));
        body.appendChild(tr);
      });
      table.appendChild(body); list1.appendChild(table);
    }
    function addWatch() {
      if (!ready()) { return; }
      var d = h.doc(), i = elx("input", "xl-dv-in"), l = elx("label", "xl-panel-field"), b = c.box();
      function abs(col, r) { return "$" + X.numToCol(col) + "$" + r; }
      c.panelOpen("Add Watch", "xl-addwatch");
      i.type = "text"; i.maxLength = 40; i.spellcheck = false; i.setAttribute("autocomplete", "off"); i.setAttribute("autocapitalize", "off");
      i.value = "=" + X.quoteSheet(d.tabs[d.active]) + "!" + abs(b.c1, b.r1) + (b.c1 === b.c2 && b.r1 === b.r2 ? "" : ":" + abs(b.c2, b.r2));
      l.appendChild(elx("span", null, "Select the cells that you would like to watch")); l.appendChild(i); c.panel().appendChild(l);
      function ok() {
        var t = i.value.trim().replace(/^=/, "").replace(/\$/g, ""), n = t.lastIndexOf("!"), b1 = X.boxOf(t.slice(n + 1).toUpperCase()), pre = n < 0 ? "" : t.slice(0, n + 1), ks = b1 ? X.boxKeys(b1) : [];
        if (!b1 || !place(d, pre + ks[0])) { c.say("Type a cell on one of the sheets, such as F10.", true); i.focus(); return; }
        if (ks.length > 12) { c.say("Choose 12 cells or fewer. Watch only the cells that matter.", true); i.focus(); return; }
        var fresh = ks.filter(function (k) { var w = place(d, pre + k); return !d.watch.some(function (x) { return x.s === w.s && x.k === w.k; }); });
        open = true;
        if (h.run({ watch: (fresh.length ? fresh : ks).map(function (k) { return pre + k; }) })) { c.closePanel(false); c.focusGrid(); }
      }
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } });
      c.panelButtons("Add", ok); i.focus({ preventScroll: true }); i.select();
    }
    function toggleWatch() { if (!ready()) { return; } open = !open; paintWatch(); c.say(open ? "The Watch Window is open under the sheet." : "The Watch Window is closed. Your watches are still there."); }

    // --- Circular references ---
    function openLoops() {
      if (!ready()) { return; }
      var a = loops(h.doc(), at()), menu = elx("div", "xl-em-list");
      if (!a.length) { c.say("There is no circular reference on this sheet."); return; }
      c.panelOpen("Circular References", "xl-errbox");
      a.forEach(function (k) { menu.appendChild(button("quiz-button pdf-secondary", k + ": " + h.sheet().cells[k], function () { c.closePanel(false); goTo(k); c.focusGrid(); c.say("Check the formula in " + k + "."); })); });
      menu.appendChild(button("quiz-button pdf-secondary", "Close", function () { c.closePanel(); }));
      c.panel().appendChild(menu); menu.firstChild.focus({ preventScroll: true });
    }
    function warn() {
      c.panelOpen("Circular reference", "xl-panel--warn xl-loopbox");
      c.panel().appendChild(elx("p", null, "There is a circular reference. A formula uses its own cell, straight away or through other cells, so Excel may not calculate it correctly. Change the formula, or move it to another cell."));
      var row = elx("div", "xl-panel-buttons"), ok = button("quiz-button xl-panel-ok", "OK", function () { c.closePanel(); });
      row.appendChild(ok); c.panel().appendChild(row); ok.focus({ preventScroll: true });
    }
    function paintLoops() {
      var d = h.doc(), a = loops(d, at()), far = !a.length && d.sheets.length > 1 && loops(d, 1 - at()).length;
      bar.textContent = a.length ? "Status bar: Circular References: " + a[0] : far ? "Status bar: Circular References" : "Status bar: Ready";
      bar.classList.toggle("is-late", !!a.length || !!far);
      if (warned === null) { warned = a.length > 0; return; }   // a sheet that starts with one has only the status bar
      if (a.length && !warned) { warned = true; setTimeout(function () { if (loops(h.doc(), at()).length && !c.editing()) { warn(); } }, 0); }
    }

    return {
      ribbon: function (group, btn) {
        var g = group("Formulas > Formula Auditing");
        if (on.trace) {
          btn(g, "xl-rb-adv", "Trace Precedents", "Trace Precedents: arrows from the cells that this formula uses", function () { trace("p"); });
          btn(g, "xl-rb-adv", "Trace Dependents", "Trace Dependents: arrows to the formulas that use this cell", function () { trace("d"); });
          btn(g, "xl-rb-adv", "Remove Arrows", "Remove Arrows: clear all the arrows", function () { if (ready()) { h.run({ clear: "all" }); } });
        }
        if (on.errors) { btn(g, "xl-rb-adv", "Error Checking\u2026", "Error Checking: go from one green triangle to the next", check1); btn(g, "xl-rb-adv", "Options\u2026", "File > Options > Formulas: the error checking rules", openRules); }
        if (on.loops) { btn(g, "xl-rb-adv", "Circular References", "Error Checking > Circular References: the cells in a loop", openLoops); }
        if (on.steps) { btn(g, "xl-rb-adv", "Evaluate Formula\u2026", "Evaluate Formula: work out the formula in this cell step by step", openSteps); }
        if (on.watch) { btn(g, "xl-rb-adv", "Watch Window", "Watch Window: open or close the list of cells that you watch", toggleWatch); }
      },
      place: function () {
        if (on.trace) { art = svg("svg", { "class": "xl-arrows", "aria-hidden": "true" }); c.scroll.appendChild(art); says = elx("p", "xl-calcbar xl-traced"); says.hidden = true; says.setAttribute("role", "status"); c.root.appendChild(says); }
        if (on.errors) {
          sign = button("xl-errsign", "!", function (e) { e.stopPropagation(); if (ready()) { openError(key()); } }); sign.hidden = true; c.scroll.appendChild(sign);
          ["pointerdown", "mousedown", "touchstart", "dblclick", "keydown"].forEach(function (n) { sign.addEventListener(n, function (e) { e.stopPropagation(); }, { passive: true }); });
        }
        if (on.loops) { bar = elx("p", "xl-calcbar"); bar.setAttribute("role", "status"); c.root.appendChild(bar); }
        if (on.watch) {
          box = elx("div", "xl-watch"); box.setAttribute("role", "region"); box.setAttribute("aria-label", "Watch Window"); box.hidden = true;
          var head = elx("div", "xl-watch-head"); head.appendChild(elx("strong", null, "Watch Window")); if (!c.cfg.lockAll) { head.appendChild(button("xl-rb xl-rb-adv", "Add Watch\u2026", addWatch)); }
          box.appendChild(head); box.appendChild(elx("div", "xl-watch-list")); c.root.appendChild(box);
          open = h.doc().watch.length > 0;
        }
      },
      load: function () { warned = null; if (on.watch && h.doc().watch.length) { open = true; } },
      onSel: function () { if (sign) { paintSign(); } },
      paint: function () {
        if (on.errors) {
          now = flags(h.doc(), at());
          Object.keys(c.tds).forEach(function (k) { var f = now[k]; c.tds[k].classList.toggle("has-err", !!f); if (f) { c.tds[k].setAttribute("aria-label", c.tds[k].getAttribute("aria-label") + ", green triangle: " + f.title); } });
          paintSign();
        }
        if (on.trace) { paintArrows(); }
        if (on.loops) { paintLoops(); }
        if (on.watch) { paintWatch(); }
      },
      help: function () {
        return (on.trace ? " Trace: " + tap + " a cell, then Trace Precedents or Trace Dependents. Again: one more level." : "") + (on.errors ? " Green triangle: " + tap + " the cell, then the warning sign beside it." : "")
          + (on.steps ? " Evaluate Formula: " + tap + " a cell with a formula, then the button." : "") + (on.watch ? " Watch Window: it opens under the sheet. Add Watch adds the selected cells." : "") + (on.loops ? " The status bar under the sheet names a cell in a circular reference." : "");
      }
    };
  }

  var api = { use: function (lib) { X = lib; }, start: start, meta: meta, setMeta: setMeta, parseLine: parseLine, apply: apply, said: function () { return said; }, checks: CHECKS, check: check, attach: attach,
    options: ["trace", "steps", "errors", "watch", "loops"], flags: flags, loops: loops, steps: function (doc, k) { return steps(doc.sheets[doc.active].cells[k], { work: worker(doc, doc.active) }); } };
  if (typeof window !== "undefined") { window.ExcelAudit = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
