/* Fast data entry for Excel Expert (Section 1, lessons 3 to 7): Fill Series, Flash Fill, number format codes and the Rules Manager.
   Only the excel-expert/ pages load it, before js/excel-tables.js. js/excel-advanced.js calls it for the sheet options, solution lines and checks below;
   js/excel-course.js calls it to show a number with a format code and to read "stop" and "none" rules.

   A sheet's options, in its "adv" list:
     "series"  Home > Fill > Series: Rows or Columns, Linear, Growth or Date, a step value and a stop value
     "flash"   Data > Flash Fill (Ctrl + E), and the grey preview while a second example is typed
     "codes"   Home > Number: a format list and Custom (Format Cells > Number > Custom)
     "manage"  Conditional Formatting > Manage Rules (the sheet also needs "cond": true; one sheet only)
   Starting rules ("cf") can have "stop": true (Stop If True) and "style": "none" (No Format Set).
   Solution lines: "Fill series A2: Columns, Linear, step 5, stop 100", "Fill series A2:A9: Columns, Growth, step 2", "Fill series A2:A9: Columns, Weekday, step 1"
     (Day, Weekday, Month or Year: a Date series), "Flash fill B2", "Format A2:A6: Custom #,##0" (as in js/excel-advanced.js), "Rule 2: move up", "Rule 1: move down",
     "Rule 3: delete", "Rule 1: applies to E2:E7", "Rule 1: stop on", "Rule 1: stop off", "Rule 1: greater than 100 (green)".
   Checks: rules ("is": [{"range", "op", "v", "style", "stop"}] is the whole list, top rule first; a part that is left out is not checked) and
     coloured ("cell": "F2:F7", "is": ["green", "yellow", ""]: how each cell looks; "try": [{"set": {"F2": "10"}, "is": [...]}] looks again after a change).

   Different from Excel:
     Flash Fill knows these patterns only: a whole cell, a word or a group of digits (counted from the start or from the end), the first letters of a word,
       capital or small letters, and the same words or signs added in every row. Excel may guess differently from one example.
     Fill Series needs a step above 0 for Growth, and it stops with a message when the sheet on the page has no room for the whole series.
     Format codes take 0 # ? , . % @ "words" \x and the usual signs. Colours such as [Red], conditions such as [>100], fractions and E+ are not read.
     The Rules Manager always lists the rules of the whole sheet, and one rule covers one range. */
(function () {
  "use strict";
  var X = null;
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  function cap(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function tidyNum(n) { return Number(n.toPrecision(12)); }   // 0.3, not 0.30000000000000004

  /* ---------- 1. Number format codes ----------
     read(code) -> undefined (a date or time code: js/excel-course.js reads it), null (not a code this page can use) or a list of sections,
     each a list of { k: "d" (a digit place, t: 0 # or ?), "." , "," , "%", "@", "g" (General) or "t" (text) , t } */
  var known = {};
  function read(code) {
    code = String(code);
    if (Object.prototype.hasOwnProperty.call(known, code)) { return known[code]; }
    return (known[code] = readNew(code));
  }
  function readNew(code) {
    var bare = code.replace(/"[^"]*"/g, "").replace(/\\[\s\S]/g, "").replace(/General/gi, "0");
    if (/[dmyhs]/i.test(bare)) { return undefined; }
    if (/[A-Za-z\[\]*_"]/.test(bare)) { return null; }
    var out = [[]], re = /"([^"]*)"|\\([\s\S])|(General)|(;)|([0#?])|([.,%@])|([\s\S])/gi, m;
    while ((m = re.exec(code))) {
      var s = out[out.length - 1];
      if (m[1] !== undefined) { s.push({ k: "t", t: m[1] }); }
      else if (m[2] !== undefined) { s.push({ k: "t", t: m[2] }); }
      else if (m[3]) { s.push({ k: "g" }); }
      else if (m[4]) { out.push([]); }
      else if (m[5]) { s.push({ k: "d", t: m[5] }); }
      else if (m[6]) { s.push({ k: m[6], t: m[6] }); }
      else { s.push({ k: "t", t: m[7], raw: true }); }
    }
    if (out.length > 4) { return null; }
    var bad = out.some(function (s2, i) {
      var dots = s2.filter(function (x) { return x.k === "."; }).length, at = s2.some(function (x) { return x.k === "@"; }), num = s2.some(function (x) { return x.k === "d" || x.k === "g"; });
      return dots > 1 || at && num || at && i !== out.length - 1 || num && s2.some(function (x) { return x.raw && x.t === "/"; });   // # ?/? is a fraction
    });
    var real = out.some(function (s3) { return s3.some(function (x) { return x.k === "d" || x.k === "g" || x.k === "@"; }); });
    return bad || !real && out.length < 2 && !out[0].length ? null : out;
  }
  function digits(sec, v) {   // v is 0 or more
    var toks = sec.map(function (x) { return { k: x.k, t: x.t, s: x.k === "t" ? x.t : "" }; }), dot = -1, ints = [], decs = [], pct = 0, last = -1, group = false, scale = 0;
    toks.forEach(function (x, i) { if (x.k === "." && dot < 0) { dot = i; } if (x.k === "%") { pct++; x.s = "%"; } if (x.k === "d") { (dot < 0 ? ints : decs).push(i); last = i; } });
    toks.forEach(function (x, i) { if (x.k === ",") { if (i > last) { scale++; } else if (dot < 0 || i < dot) { group = true; } } });
    v = v * Math.pow(100, pct) / Math.pow(1000, scale);
    var p = X.fixed(v, decs.length).split("."), whole = p[0] === "0" ? "" : p[0], part = p[1] || "", pos = 0, on = false;
    var put = function (ch) { var t = ch + (group && pos % 3 === 0 && pos > 0 ? "," : ""); pos++; return t; };
    for (var i2 = ints.length - 1; i2 >= 0; i2--) {   // the digits go into their places from the right
      var tk = toks[ints[i2]], n = whole.length - 1 - pos;
      tk.s = n >= 0 ? put(whole.charAt(n)) : tk.t === "0" ? put("0") : tk.t === "?" ? " " : "";
      if (i2 === 0) { while (whole.length - 1 - pos >= 0) { tk.s = put(whole.charAt(whole.length - 1 - pos)) + tk.s; } }
    }
    if (!ints.length && dot >= 0 && whole) { toks[dot].s = whole; }
    if (dot >= 0) { toks[dot].s += "."; }
    for (var j = decs.length - 1; j >= 0; j--) {
      var c = part.charAt(j), q = toks[decs[j]];
      if (c !== "0") { on = true; }
      q.s = on || q.t === "0" ? c : q.t === "?" ? " " : "";
    }
    return toks.map(function (x) { return x.s; }).join("");
  }
  // What a cell shows with this code. v: a number or text
  function show(v, code) {
    var secs = (read(code) || []).slice(), text = null, s, minus = "";
    if (secs.length === 4 || secs.length && secs[secs.length - 1].some(function (x) { return x.k === "@"; })) { text = secs.pop(); }
    if (typeof v === "string") { return text ? text.map(function (x) { return x.k === "@" ? v : x.t || ""; }).join("") : v; }
    if (!secs.length) { return X.display(v); }
    if (v < 0) { if (secs.length > 1) { s = secs[1]; } else { s = secs[0]; minus = "-"; } } else { s = v === 0 && secs.length > 2 ? secs[2] : secs[0]; }
    if (s.some(function (x) { return x.k === "g"; })) { return minus + s.map(function (x) { return x.k === "g" ? X.display(Math.abs(v)) : x.t || ""; }).join(""); }
    var out = digits(s, Math.abs(v));
    return (minus && /[1-9]/.test(out) ? minus : "") + out;
  }

  /* ---------- 2. Fill Series ----------
     op: { box, down (true: Columns), type: "linear", "growth", "day", "weekday", "month" or "year", step, stop (or null) } */
  function dateText(n) { return X.fmtDate(n, false); }
  function plusMonths(start, n) {   // 31 January and 1 month is the last day of February
    var p = X.ymd(start), m = p.m - 1 + n, y = p.y + Math.floor(m / 12), d = p.d, s = null;
    m = ((m % 12) + 12) % 12 + 1;
    while (s === null && d > 27) { s = X.dateSerial(y, m, d); d--; }
    return s === null ? X.dateSerial(y, m, p.d) : s;
  }
  function plusWorkdays(start, n) {
    var d = start, left = Math.abs(n);
    while (left) { d += n < 0 ? -1 : 1; if (X.ymd(d).w % 6) { left--; } }
    return d;
  }
  function seriesValue(first, op, k) {
    switch (op.type) {
      case "growth": return tidyNum(first * Math.pow(op.step, k));
      case "weekday": return plusWorkdays(first, op.step * k);
      case "month": return plusMonths(first, op.step * k);
      case "year": return plusMonths(first, op.step * k * 12);
      default: return tidyNum(first + op.step * k);
    }
  }
  function fillSeries(s, names, op, size) {
    var b = X.boxOf(op.box), date = /^(day|weekday|month|year)$/.test(op.type), sh = X.makeSheet(s.cells, names), lanes = [], n = 0, i, why = "";
    var one = op.down ? b.r1 === b.r2 : b.c1 === b.c2, most = op.down ? size.rows : size.cols;
    if (one && op.stop === null) { return "Type a stop value, or select the cells to fill before you open the box."; }
    if (op.type === "growth" && op.step <= 0) { return "On this page, Growth needs a step value above 0."; }
    if (op.step === 0) { return "The step value is 0, so every number would be the same. Type a different step."; }
    if (date && op.step % 1) { return "Type a whole number for the step of a date series."; }
    for (i = op.down ? b.c1 : b.r1; i <= (op.down ? b.c2 : b.r2); i++) {
      var home = op.down ? X.refKey(i, b.r1) : X.refKey(b.c1, i), v = sh.value(home), isDate = X.dateKind(X.effFmt(s.fmts[home], s.cells[home] || "")) === "date";
      if (typeof v !== "number") { return home + " must hold the first " + (date ? "date" : "number") + " of the series. " + (v === null ? "It is empty." : "It holds text."); }
      if (date && !isDate) { return home + " holds a number, not a date. Choose Linear or Growth."; }
      lanes.push({ at: i, first: v, date: isDate });
    }
    var plan = [];
    lanes.forEach(function (L) {
      for (var k = 1; !why; k++) {
        var p = (op.down ? b.r1 : b.c1) + k, x = seriesValue(L.first, op, k), up = op.type === "growth" ? L.first * op.step > L.first : op.step > 0;
        if (op.stop !== null && (up ? x > op.stop + 1e-9 : x < op.stop - 1e-9)) { break; }
        if (!one && p > (op.down ? b.r2 : b.c2)) { break; }
        if (p > most) { why = "This small sheet has no room for the whole series. Check the step value and the stop value."; break; }
        plan.push([op.down ? X.refKey(L.at, p) : X.refKey(p, L.at), L.date ? dateText(x) : String(x), op.down ? X.refKey(L.at, b.r1) : X.refKey(b.c1, L.at)]);
        n++;
      }
    });
    if (why) { return why; }
    if (!n) { return "Nothing to fill: the series is past the stop value already. To count down, type a step value below 0."; }
    plan.forEach(function (x) {
      s.cells[x[0]] = x[1];
      if (s.fmts[x[2]]) { var f = copy(s.fmts[x[2]]); delete f.mg; if (Object.keys(f).length) { s.fmts[x[0]] = f; } }
    });
    said = "Filled " + plan[0][0] + (n > 1 ? " to " + plan[n - 1][0] : "") + ". The last value is " + plan[n - 1][1] + ".";
    return "";
  }

  /* ---------- 3. Flash Fill ----------
     A program is a list of parts: { l: "text to add" } or { c: column, k: "s" (the whole cell), "w" (a word) or "d" (a group of digits), i: which one
     (0 is the first, -1 the last), f: "same", "upper", "lower", "proper", "one" (first letter), "oneU", "oneL", "2", "3" (first letters) }. */
  function pieces(text, k) { return k === "s" ? (text === "" ? [] : [text]) : text.match(k === "d" ? /\d+/g : /[A-Za-z0-9\u00c0-\u024f]+/g) || []; }
  var FORMS = { same: function (t) { return t; }, upper: function (t) { return t.toUpperCase(); }, lower: function (t) { return t.toLowerCase(); },
    proper: function (t) { return t.toLowerCase().replace(/(^|[^a-z\u00e0-\u024f])([a-z\u00e0-\u024f])/g, function (a, b, c) { return b + c.toUpperCase(); }); },
    one: function (t) { return t.charAt(0); }, oneU: function (t) { return t.charAt(0).toUpperCase(); }, oneL: function (t) { return t.charAt(0).toLowerCase(); },
    2: function (t) { return t.slice(0, 2); }, 3: function (t) { return t.slice(0, 3); } };
  var PRICE = { same: 0, proper: 0.3, upper: 0.3, lower: 0.3, one: 0.7, oneU: 0.8, oneL: 0.8, 2: 1.2, 3: 1.2 };
  function runPart(p, row) {
    if ("l" in p) { return p.l; }
    var ps = pieces(row[p.c] || "", p.k), t = ps[p.i < 0 ? ps.length + p.i : p.i];
    return t === undefined ? null : FORMS[p.f](t);
  }
  function runProg(prog, row) {
    var out = "", ok = prog.every(function (p) { var t = runPart(p, row); if (t === null) { return false; } out += t; return true; });
    return ok ? out : null;
  }
  function programs(row, want) {   // the cheapest ways to build want from this row
    var atoms = [], KEEP = 120, best = [[{ cost: 0, prog: [] }]], i;
    Object.keys(row).forEach(function (c) {
      ["s", "w", "d"].forEach(function (k) {
        var ps = pieces(row[c], k);
        ps.forEach(function (t, n) {
          Object.keys(FORMS).forEach(function (f) {
            var v = FORMS[f](t), base = k === "s" ? 1 : k === "w" ? 1.2 : 1.4;
            if (v === "" || f !== "same" && f !== "one" && v === t || /^\d/.test(t) && f !== "same" && f !== "2" && f !== "3") { return; }
            atoms.push({ v: v, cost: base + PRICE[f] + n * 0.02, p: { c: c, k: k, i: n, f: f } });
            if (k !== "s") { atoms.push({ v: v, cost: base + PRICE[f] + 0.1 + (ps.length - 1 - n) * 0.02, p: { c: c, k: k, i: n - ps.length, f: f } }); }
          });
        });
      });
    });
    for (i = 0; i < want.length; i++) {
      (best[i] || []).forEach(function (b) {
        var add = function (end, cost, p) { (best[end] = best[end] || []).push({ cost: b.cost + cost, prog: b.prog.concat([p]) }); }, last = b.prog[b.prog.length - 1];
        var inWord = !!last && "l" in last && /[A-Za-z0-9\u00c0-\u024f]$/.test(last.l);   // typed letters go on: a letter of "example" is not somebody's initial
        atoms.forEach(function (a) { if (want.substr(i, a.v.length) === a.v && (!inWord || a.v.length > 2)) { add(i + a.v.length, a.cost, a.p); } });
        var ch = want.charAt(i), dear = /[A-Za-z0-9\u00c0-\u024f]/.test(ch) ? (inWord ? 0.3 : 2) : 0.3;
        if (last && "l" in last) { best[i + 1] = best[i + 1] || []; best[i + 1].push({ cost: b.cost + dear, prog: b.prog.slice(0, -1).concat([{ l: last.l + ch }]) }); } else { add(i + 1, dear, { l: ch }); }
      });
      if (best[i + 1]) { best[i + 1].sort(function (a, b) { return a.cost - b.cost; }); best[i + 1] = best[i + 1].slice(0, KEEP); }
    }
    return (best[want.length] || []).filter(function (b) { return b.prog.some(function (p) { return "c" in p; }); });
  }
  function findProg(examples) {   // [{ row, want }] -> a program that makes every example, or null
    var hit = null;
    if (!examples.length || examples.some(function (e) { return e.want.length > 60; })) { return null; }
    examples.some(function (e) {   // a later example can hold the pattern that the first one hides
      programs(e.row, e.want).some(function (b) {
        if (examples.every(function (x) { return runProg(b.prog, x.row) === x.want; })) { hit = b.prog; return true; }
        return false;
      });
      return !!hit;
    });
    return hit;
  }
  // The list beside a cell: its rows, the text in the other columns, and what is typed in this column already. skip: a cell that is being typed in
  function besides(s, names, key, size, skip) {
    var p = X.parseRef(key), sh = X.makeSheet(s.cells, names), has = function (c, r) { return c >= 1 && c <= size.cols && r >= 1 && r <= size.rows && (s.cells[X.refKey(c, r)] || "") !== ""; }, side = 0, b, out, c, r;
    [p.col - 1, p.col + 1].some(function (x) { for (var q = 1; q <= size.rows; q++) { if (has(x, q)) { side = x; return true; } } return false; });
    if (!side) { return null; }
    r = p.row;
    while (r > 1 && !has(side, r)) { r--; }
    if (!has(side, r)) { return null; }
    b = { c1: side, c2: side, r1: r, r2: r };
    while (has(side, b.r1 - 1)) { b.r1--; }
    while (has(side, b.r2 + 1)) { b.r2++; }
    var any = function (x) { for (var q = b.r1; q <= b.r2; q++) { if (has(x, q)) { return true; } } return false; };
    while (b.c1 > 1 && (any(b.c1 - 1) || b.c1 - 1 === p.col)) { b.c1--; }
    while (b.c2 < size.cols && (any(b.c2 + 1) || b.c2 + 1 === p.col)) { b.c2++; }
    var T = names && Object.keys(names).some(function (k) { var m = /^([A-Z]+)(\d+):.*\|/.exec(names[k]); return m && Number(m[2]) === b.r1 + 1; });
    if (T || (s.fmts[X.refKey(side, b.r1)] || {}).b) { b.r1++; }   // the headings are not data
    out = { rows: [], col: p.col };
    for (r = b.r1; r <= b.r2; r++) {
      var row = {}, k2 = X.refKey(p.col, r);
      for (c = b.c1; c <= b.c2; c++) { if (c !== p.col && has(c, r)) { var kk = X.refKey(c, r); row[X.numToCol(c)] = X.fmtValue(sh.value(kk), s.fmts[kk], s.cells[kk]); } }
      out.rows.push({ key: k2, row: row, want: k2 === skip ? "" : (s.cells[k2] || "").replace(/^'/, "") });
    }
    return out;
  }
  var NO_PATTERN = "Excel did not find a pattern. Type one or two clear examples in this column, in rows next to the data, and try again.";
  function flash(s, names, key, size) {
    var g = besides(s, names, key, size), ex, prog, n = 0, first = "", last = "", miss = 0;
    if (!g) { return "Flash Fill needs data in the column next to this one."; }
    ex = g.rows.filter(function (r) { return r.want !== ""; });
    if (!ex.length) { return "Type the first answer yourself, to show the pattern. Then use Flash Fill."; }
    if (ex.length === g.rows.length) { return "Every row in this column is full already. Flash Fill only fills empty cells."; }
    prog = findProg(ex);
    if (!prog) { return NO_PATTERN; }
    g.rows.forEach(function (r) {
      if (r.want !== "") { return; }
      var t = runProg(prog, r.row);
      if (t === null) { miss++; return; }
      s.cells[r.key] = t; n++; first = first || r.key; last = r.key;
    });
    if (!n) { return NO_PATTERN; }
    said = "Flash Fill typed " + n + " answer" + (n > 1 ? "s" : "") + " (" + first + (n > 1 ? " to " + last : "") + "). Check every row." + (miss ? " " + miss + " row" + (miss > 1 ? "s do" : " does") + " not fit the pattern." : "");
    return "";
  }
  function guess(s, names, key, size) {   // what Flash Fill would type now: { key: text } for the empty cells and for key, or null
    var g = besides(s, names, key, size, key), prog = g && findProg(g.rows.filter(function (r) { return r.want !== ""; })), out = {};
    if (!prog) { return null; }
    g.rows.forEach(function (r) { var t = r.want === "" ? runProg(prog, r.row) : null; if (t !== null) { out[r.key] = t; } });
    return out[key] === undefined ? null : out;
  }

  /* ---------- 4. The Rules Manager ---------- */
  function ruleWords(r) { return (r.op === "formula" ? "Formula: " + r.v : "Cell Value " + { gt: ">", lt: "<", eq: "=" }[r.op] + " " + (typeof r.v === "number" ? X.display(r.v) : '"' + r.v + '"')); }
  // Changes a copy of the rules. Returns the new list, or a sentence
  function changeRule(list, op) {
    var i = op.n - 1, r = list[i];
    list = copy(list);
    if (!r) { return "There is no rule number " + op.n + "."; }
    if (op.move) {
      var j = i + op.move;
      if (j < 0 || j >= list.length) { return "This rule is at the " + (op.move < 0 ? "top" : "bottom") + " already."; }
      list[i] = list[j]; list[j] = copy(r);
    } else if (op.del) { list.splice(i, 1); }
    else {
      if (op.range) { list[i].range = op.range; }
      if (op.stop !== undefined) { if (op.stop) { list[i].stop = true; } else { delete list[i].stop; } }
      if (op.set) { list[i].op = op.set.op; list[i].v = op.set.v; if (op.set.style) { list[i].style = op.set.style; } }
    }
    return list;
  }

  /* ---------- 5. Solution lines, changes and checks ---------- */
  var said = "", TYPES = ["linear", "growth", "day", "weekday", "month", "year"], STYLES = "red|yellow|green|none";
  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    var m, R = "([A-Za-z]{1,3}\\d+(?::[A-Za-z]{1,3}\\d+)?)", b;
    if (/^Fill series\s/i.test(t)) {
      m = new RegExp("^Fill series " + R + ": (Rows|Columns), (\\w+), step (-?[\\d.]+)(?:, stop (\\S+))?$", "i").exec(t);
      if (!m || !X.boxOf(m[1].toUpperCase()) || TYPES.indexOf(m[3].toLowerCase()) === -1) { return null; }
      var stop = m[5] === undefined ? null : X.typedValue(m[5]);
      return stop !== null && typeof stop !== "number" ? null : { series: { box: X.boxText(X.boxOf(m[1].toUpperCase())), down: /^c/i.test(m[2]), type: m[3].toLowerCase(), step: Number(m[4]), stop: stop } };
    }
    if (/^Flash fill\b/i.test(t)) { m = /^Flash fill ([A-Za-z]{1,3}\d+)$/i.exec(t); return m && X.parseRef(m[1]) ? { flash: m[1].toUpperCase() } : null; }
    if (!(m = /^Rule (\d+): (.+)$/i.exec(t))) { return undefined; }
    var n = Number(m[1]), what = m[2];
    if (/^move up$/i.test(what)) { return { rule: { n: n, move: -1 } }; }
    if (/^move down$/i.test(what)) { return { rule: { n: n, move: 1 } }; }
    if (/^delete$/i.test(what)) { return { rule: { n: n, del: true } }; }
    if ((m = /^stop (on|off)$/i.exec(what))) { return { rule: { n: n, stop: /on/i.test(m[1]) } }; }
    if ((m = new RegExp("^applies to " + R + "$", "i").exec(what))) { b = X.boxOf(m[1].toUpperCase()); return b ? { rule: { n: n, range: X.boxText(b) } } : null; }
    if ((m = new RegExp("^formula (=.+?)(?: \\((" + STYLES + ")\\))?$", "i").exec(what))) { return X.syntaxProblem(m[1]) ? null : { rule: { n: n, set: { op: "formula", v: m[1], style: m[2] } } }; }
    if ((m = new RegExp("^(greater than|less than|equal to) (.+?)(?: \\((" + STYLES + ")\\))?$", "i").exec(what))) { return { rule: { n: n, set: { op: { g: "gt", l: "lt", e: "eq" }[m[1].charAt(0).toLowerCase()], v: X.cfCrit(m[2]), style: m[3] } } }; }
    return null;
  }
  function apply(s, op, doc, size) {
    said = "";
    if (op.series) { return fillSeries(s, doc.names, op.series, size); }
    if (op.flash) { return flash(s, doc.names, op.flash, size); }
    if (op.rule) { var l = changeRule(doc.cf || [], op.rule); if (typeof l === "string") { return l; } doc.cf = l; }
    return "";
  }
  var CHECKS = ["rules", "coloured"];
  function check(c, s, doc, other) {
    var cf = doc.cf || [], got = "", COL = { red: "red", yellow: "yellow", green: "green", "": "no colour" };
    if (c.type === "rules") {
      c.is.some(function (w, i) {
        var r = cf[i];
        if (!r) { got = cf.length ? "There " + (cf.length === 1 ? "is only 1 rule" : "are only " + cf.length + " rules") : "There are no rules yet"; }
        else if (w.op && (r.op !== w.op || w.v !== undefined && r.v !== w.v)) { got = "Rule " + (i + 1) + " from the top is: " + ruleWords(r); }
        else if (w.range && r.range !== w.range) { got = "Rule " + (i + 1) + " applies to " + r.range + ", not " + w.range; }
        else if (w.style && r.style !== w.style) { got = "Rule " + (i + 1) + " uses " + (r.style === "none" ? "no format" : r.style); }
        else if (w.stop !== undefined && !!r.stop !== w.stop) { got = "Stop If True is " + (r.stop ? "on" : "off") + " for rule " + (i + 1); }
        return !!got;
      });
      if (!got && cf.length > c.is.length) { got = "There " + (cf.length - c.is.length === 1 ? "is one rule" : "are " + (cf.length - c.is.length) + " rules") + " too many"; }
      return { ok: !got, got: got };
    }
    var keys = X.boxKeys(X.boxOf(c.cell));
    [{ set: {}, is: c.is }].concat(c["try"] || []).some(function (t) {
      var cells = Object.assign({}, s.cells, t.set), sh = X.makeSheet(cells, doc.names, other), when = Object.keys(t.set).map(function (k) { return k + " is " + t.set[k]; }).join(" and ");
      return keys.some(function (k, i) {
        var now = X.cfStyleAt(cf, sh, cells, k);
        if (now !== t.is[i]) { got = k + " has " + COL[now] + (when ? " when " + when : "") + ", but it should have " + COL[t.is[i]]; }
        return !!got;
      });
    });
    return { ok: !got, got: got };
  }

  /* ---------- 6. On the page ----------
     c: what js/excel-course.js lets the advanced file use. h: { on, sheet(), names(), run(op, said, what) } from js/excel-advanced.js */
  var LISTED = [["general", "General"], ["number", "Number"], ["currency", "Currency"], ["percent", "Percentage"], ["custom", "Custom"]];
  var READY = ["0", "0.00", "#,##0", "#,##0.00", "000", "0%", '0 "kg"', '0;-0;"None"'];
  function attach(c, h) {
    var on = h.on, elx = c.elx, ctl = {}, ghost = null;
    function key() { var a = c.sel(); return X.refKey(a.col, a.row); }
    function size() { return { cols: c.cfg.cols, rows: c.cfg.rows }; }
    function field(words, el, cls) { var l = elx("label", "xl-panel-field" + (cls ? " " + cls : "")); l.appendChild(elx("span", null, words)); l.appendChild(el); return l; }
    function input(value, max) {
      var i = elx("input", "xl-dv-in"); i.type = "text"; i.value = value; i.maxLength = max; i.spellcheck = false;
      ["autocomplete", "autocorrect", "autocapitalize"].forEach(function (a) { i.setAttribute(a, "off"); });
      return i;
    }
    function onEnter(el, fn) { el.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); fn(); } }); }
    function select(list, value) { var s = elx("select", "xl-rsel"); list.forEach(function (x) { var o = elx("option", null, x[1]); o.value = x[0]; s.appendChild(o); }); if (value !== undefined) { s.value = value; } return s; }
    function choices(title, name, list, at, fn) {   // a set of round buttons, as in Excel's Series box
      var set = elx("fieldset", "xl-panel-set"), row = elx("div", "xl-panel-row");
      set.appendChild(elx("legend", null, title)); set.appendChild(row);
      list.forEach(function (x) {
        var l = elx("label", "xl-panel-choice"), i = elx("input");
        i.type = "radio"; i.name = name + "-" + c.n; i.value = x[0]; i.checked = x[0] === at;
        i.addEventListener("change", function () { if (fn) { fn(x[0]); } });
        l.appendChild(i); l.appendChild(elx("span", null, x[1])); row.appendChild(l);
      });
      return { el: set, val: function () { return set.querySelector("input:checked").value; } };
    }

    // --- Home > Fill > Series ---
    function openSeries() {
      if (c.editing() && !c.commit()) { return; }
      var b = c.box(), P, tall = b.r2 > b.r1 && b.r2 - b.r1 >= b.c2 - b.c1, s = h.sheet(), top = X.refKey(b.c1, b.r1), isDate = X.dateKind(X.effFmt(s.fmts[top], s.cells[top] || "")) === "date";
      c.panelOpen("Series", "xl-seriesbox"); P = c.panel();
      var way = choices("Series in", "xl-sw", [["rows", "Rows"], ["cols", "Columns"]], tall ? "cols" : "rows");
      var unit = select([["day", "Day"], ["weekday", "Weekday"], ["month", "Month"], ["year", "Year"]]), unitF = field("Date unit", unit);
      var type = choices("Type", "xl-st", [["linear", "Linear"], ["growth", "Growth"], ["date", "Date"]], isDate ? "date" : "linear", function (v) { unitF.hidden = v !== "date"; });
      var step = input("1", 12), stop = input("", 12), row = elx("div", "xl-panel-row");
      unitF.hidden = !isDate;
      P.appendChild(way.el); P.appendChild(type.el);
      row.appendChild(field("Step value", step)); row.appendChild(field("Stop value", stop)); row.appendChild(unitF);
      P.appendChild(row);
      P.appendChild(elx("p", "xl-ce-note", "The series starts at " + top + ". Rows go across the sheet. Columns go down."));
      function ok() {
        var st = step.value.trim(), en = stop.value.trim(), sv = X.typedValue(st), ev = en === "" ? null : X.typedValue(en), t = type.val();
        if (typeof sv !== "number") { c.say("Type a number in the Step value box, such as 5.", true); step.focus(); return; }
        if (ev !== null && typeof ev !== "number") { c.say("Type a number in the Stop value box, such as 100.", true); stop.focus(); return; }
        if (h.run({ series: { box: X.boxText(b), down: way.val() === "cols", type: t === "date" ? unit.value : t, step: sv, stop: ev } }, "", "the series is gone")) { c.closePanel(false); c.focusGrid(); }
      }
      onEnter(step, ok); onEnter(stop, ok);
      c.panelButtons("OK", ok);
      step.focus(); step.select();
      c.say("Choose Rows or Columns, type the step and the stop, then click OK.");
    }

    // --- Data > Flash Fill, and the preview ---
    function doFlash() {
      if (c.editing() && !c.commit()) { return; }
      dropGhost();
      h.run({ flash: key() }, "", "the Flash Fill answers are gone");
    }
    function dropGhost() { if (!ghost) { return; } var g = ghost; ghost = null; g.keys.forEach(function (k) { var td = c.tds[k]; if (td) { td.classList.remove("xl-ghost"); td.firstChild.textContent = g.was[k]; } }); }
    function preview() {
      var ed = c.editing(), t, all, typed;
      dropGhost();
      if (!ed || ed.from === "bar") { return; }
      typed = c.cellIn.value;
      if (typed === "" || typed.charAt(0) === "=") { return; }
      t = h.sheet(); all = guess(t, h.names(), ed.key, size());
      if (!all || all[ed.key].slice(0, typed.length) !== typed) { return; }
      ghost = { key: ed.key, text: all[ed.key], keys: Object.keys(all).filter(function (k) { return k !== ed.key; }), was: {} };
      if (!ghost.keys.length) { ghost = null; return; }
      ghost.keys.forEach(function (k) { var td = c.tds[k]; ghost.was[k] = td.firstChild.textContent; td.firstChild.textContent = all[k]; td.classList.add("xl-ghost"); });
      c.say("Preview: Excel suggests " + ghost.text + " here and fills the grey cells. Press Enter to accept, or keep typing.");
    }
    if (on.flash && !c.cfg.lockAll) {
      c.cellIn.addEventListener("input", preview);
      c.scroll.addEventListener("keyup", function (e) { if (e.key.length === 1 && !e.ctrlKey && !e.metaKey && !ghost) { preview(); } });   // the first letter opens the box, with no input event
      c.cellIn.addEventListener("blur", function () { dropGhost(); });
      c.scroll.addEventListener("keydown", function (e) {
        if ((e.ctrlKey || e.metaKey) && !e.shiftKey && !e.altKey && (e.key === "e" || e.key === "E")) { e.preventDefault(); e.stopImmediatePropagation(); doFlash(); return; }
        if (!ghost) { return; }
        if (e.key === "Escape") { e.preventDefault(); e.stopImmediatePropagation(); dropGhost(); c.say("The preview is gone. Keep typing."); return; }
        if (e.key !== "Enter") { return; }
        e.preventDefault(); e.stopImmediatePropagation();
        var g = ghost, p = X.parseRef(g.key);
        dropGhost();
        c.cellIn.value = g.text;
        if (c.commit()) { h.run({ flash: g.key }, "", "the Flash Fill answers are gone"); c.select(p.col, Math.min(p.row + 1, c.cfg.rows), true); c.focusGrid(); }
      }, true);
    }

    // --- Format Cells > Number > Custom ---
    function openCode() {
      if (c.editing() && !c.commit()) { return; }
      var k = key(), s = h.sheet(), b = X.boxText(c.box()), v = X.makeSheet(s.cells, h.names()).value(k), e = X.effFmt(s.fmts[k], s.cells[k] || ""), P;
      var now = { custom: e.code, number: (e.sep ? "#,##0" : "0") + (e.dp ? "." + "0".repeat(e.dp) : ""), currency: "$#,##0.00", percent: "0%" }[e.nf] || "General";
      c.panelOpen("Format Cells: Number > Custom (" + b + ")", "xl-codebox"); P = c.panel();
      var inp = input(now, 60), list = select([["", "Pick a code\u2026"]].concat(READY.map(function (x) { return [x, x]; }))), sample = elx("p", "xl-code-sample"), row = elx("div", "xl-panel-row");
      sample.setAttribute("role", "status");
      row.appendChild(field("Type (the format code)", inp, "xl-code-type")); row.appendChild(field("Or start from", list));
      P.appendChild(sample); P.appendChild(row);
      P.appendChild(elx("p", "xl-ce-note", "The sample shows " + k + ". Codes can use 0 # , . % and ; and words in quotation marks."));
      function code() { return inp.value.trim().replace(/[\u201c\u201d]/g, '"'); }   // some phones type curly quotes
      function good() { return code() !== "" && !!X.codeParts(code()); }
      function draw() { sample.textContent = good() ? "Sample: " + (X.fmtValue(v, { nf: "custom", code: code() }, "") || "(nothing)") : code() === "" ? "Type a code, such as #,##0." : "Excel cannot use this code. Put words in quotation marks, as in 0 \"kg\"."; sample.classList.toggle("ce-bad", !good()); }
      function ok() {
        if (!good()) { draw(); inp.focus(); return; }
        var t = code();
        c.closePanel(false);
        if (/^general$/i.test(t)) { c.format({ set: "nf", value: "general" }, "General format"); } else { c.format({ custom: t }, "format " + t); }
        c.focusGrid();
      }
      list.addEventListener("change", function () { if (list.value) { inp.value = list.value; list.value = ""; draw(); inp.focus(); } });
      inp.addEventListener("input", draw);
      onEnter(inp, ok);
      c.panelButtons("OK", ok);
      draw(); inp.focus(); inp.select();
    }

    // --- Conditional Formatting > Manage Rules ---
    function openRules() {
      if (c.cfg.lockAll || c.editing() && !c.commit()) { return; }
      var work = copy(c.get().cf), at = 0, edit = false, P, list, bar, STY = c.styles;
      if (!work.length) { c.say("There are no rules on this sheet yet. Make one with the buttons above the sheet."); return; }
      c.panelOpen("Conditional Formatting Rules Manager", "xl-rulesbox"); P = c.panel();
      P.appendChild(elx("p", "xl-ce-note", "Show formatting rules for: This Worksheet. The top rule comes first."));
      bar = elx("div", "xl-rm-bar"); list = elx("ol", "xl-rm-list");
      P.appendChild(bar); P.appendChild(list);
      function tool(text, title, fn) { var b = elx("button", "xl-rb xl-rb-adv", text); b.type = "button"; b.title = title; b.addEventListener("click", fn); bar.appendChild(b); return b; }
      var bEdit = tool("Edit Rule\u2026", "Change the value and the colours of the chosen rule", function () { if (!take()) { return; } edit = !edit; draw(edit ? "value" : ""); });
      var bDel = tool("Delete Rule", "Delete the chosen rule", function () { if (!take()) { return; } work.splice(at, 1); at = Math.max(0, Math.min(at, work.length - 1)); edit = false; draw("pick"); c.say("The rule is off the list. Click OK to keep the change."); });
      var bUp = tool("\u25b2 Move Up", "Move the chosen rule up", function () { shift(-1); });
      var bDown = tool("\u25bc Move Down", "Move the chosen rule down", function () { shift(1); });
      function shift(d) { if (!take()) { return; } var l = changeRule(work, { n: at + 1, move: d }); if (typeof l === "string") { c.say(l, true); return; } work = l; at += d; draw("pick"); c.say("This rule is number " + (at + 1) + " now. Click OK to keep the change."); }
      var fields = [];
      function take() {   // reads the boxes into work; false when one of them is wrong
        return fields.every(function (f) { var why = f.read(); if (why) { c.say(why, true); f.el.focus(); } return !why; });
      }
      function draw(focus) {
        list.textContent = ""; fields = [];
        [bEdit, bDel].forEach(function (b) { b.disabled = !work.length; });
        bUp.disabled = !work.length || at === 0; bDown.disabled = !work.length || at === work.length - 1;
        bEdit.setAttribute("aria-pressed", edit ? "true" : "false");
        if (!work.length) { list.appendChild(elx("li", "xl-rm-none", "No rules are left. Click OK to keep the change.")); }
        work.forEach(function (r, i) {
          var li = elx("li", "xl-rm-rule" + (i === at ? " is-at" : "")), head = elx("label", "xl-rm-head"), pick = elx("input"), sw = elx("span", "xl-rm-swatch", r.style === "none" ? "No Format Set" : "AaBbCc"), low = elx("div", "xl-rm-low");
          pick.type = "radio"; pick.name = "xl-rm-" + c.n; pick.checked = i === at;
          pick.setAttribute("aria-label", "Choose rule " + (i + 1));
          pick.addEventListener("change", function () { if (!take()) { draw(); return; } at = i; edit = false; draw("pick"); });
          sw.style.backgroundColor = STY[r.style][1]; sw.style.color = STY[r.style][2];
          head.appendChild(pick); head.appendChild(elx("strong", null, (i + 1) + ". " + ruleWords(r))); head.appendChild(sw);
          li.appendChild(head);
          if (i === at && edit) {
            var er = elx("div", "xl-rm-edit"), val = input(r.op === "formula" ? r.v : typeof r.v === "number" ? String(r.v) : r.v, 80), kind = r.op === "formula" ? null : select([["gt", "greater than"], ["lt", "less than"], ["eq", "equal to"]], r.op), sty = select(Object.keys(STY).map(function (k) { return [k, STY[k][0]]; }), r.style);
            if (kind) { er.appendChild(field("Cell value is", kind)); }
            er.appendChild(field(kind ? "Value" : "Formula", val)); er.appendChild(field("Format", sty));
            li.appendChild(er);
            fields.push({ el: val, read: function () {
              var t = val.value.trim().replace(/[\u201c\u201d]/g, '"');
              if (t === "") { return "Type a value for the rule."; }
              if (!kind) { if (t.charAt(0) !== "=") { return "A formula rule starts with =."; } var bad = X.syntaxProblem(t); if (bad) { return bad; } }
              r.op = kind ? kind.value : "formula"; r.v = kind ? X.cfCrit(t) : t; r.style = sty.value;
              return "";
            } });
            if (focus === "value") { setTimeout(function () { val.focus(); val.select(); }, 0); }
          }
          var rng = input("=" + r.range.replace(/([A-Z]+)(\d+)/g, "$$$1$$$2"), 24), st = elx("label", "xl-panel-choice"), tick = elx("input");
          tick.type = "checkbox"; tick.checked = !!r.stop;
          tick.addEventListener("change", function () { if (tick.checked) { r.stop = true; } else { delete r.stop; } });
          st.appendChild(tick); st.appendChild(elx("span", null, "Stop If True"));
          fields.push({ el: rng, read: function () { var b = X.boxOf(rng.value.trim().replace(/^=/, "").replace(/\$/g, "").toUpperCase()); if (!b || b.c2 > c.cfg.cols || b.r2 > c.cfg.rows) { return "Type the cells in the Applies to box as a range, such as =$E$2:$E$7."; } r.range = X.boxText(b); return ""; } });
          low.appendChild(field("Applies to", rng)); low.appendChild(st);
          li.appendChild(low);
          list.appendChild(li);
          if (focus === "pick" && i === at) { setTimeout(function () { pick.focus({ preventScroll: true }); }, 0); }
        });
      }
      function ok() {
        if (!take()) { return; }
        var same = JSON.stringify(work) === JSON.stringify(c.get().cf);
        c.closePanel(false);
        if (same) { c.say("The rules are the same as before."); } else { c.setCf(work, work.length ? "The rules are saved. The top rule is: " + ruleWords(work[0]) + "." : "There are no rules on this sheet now."); }
        c.focusGrid();
      }
      draw("pick");
      c.panelButtons("OK", ok);
      c.say("Choose a rule, then use the buttons. Click OK to keep the changes.");
    }

    return {
      ribbon: function (group, btn, pick) {
        var g;
        if (on.series) { g = group("Home > Editing"); btn(g, "xl-rb-adv", "Fill > Series\u2026", "Fill > Series: fill cells with numbers or dates that follow a rule", openSeries); }
        if (on.flash) {
          g = group("Data > Data Tools");
          ctl.flash = btn(g, "xl-rb-adv", "Flash Fill", "Flash Fill (Ctrl + E): fill this column by copying the pattern in your examples", doFlash);
          ctl.flash.addEventListener("mousedown", function (e) { e.preventDefault(); });
        }
        if (on.codes) {
          g = group("Home > Number");
          ctl.nf = pick(g, "xl-rs-nf", "Number format", LISTED, function (v) { if (v === "custom") { openCode(); } else { c.format({ set: "nf", value: v }, LISTED.filter(function (x) { return x[0] === v; })[0][1] + " format"); } });
          btn(g, "xl-rb-adv", "Custom\u2026", "Format Cells > Number > Custom: type your own format code", openCode);
        }
        if (on.manage) { g = group("Manage colour rules"); ctl.man = btn(g, "xl-rb-adv", "Manage Rules\u2026", "Conditional Formatting > Manage Rules: see, edit, move and delete your colour rules", openRules); }
      },
      refresh: function () { if (ctl.nf) { var s = h.sheet(), nf = X.effFmt(s.fmts[key()], s.cells[key()] || "").nf; ctl.nf.value = LISTED.some(function (x) { return x[0] === nf; }) ? nf : "general"; } },
      help: function () {
        var t = c.coarse ? "tap" : "click";
        return (on.series ? " Series: " + t + " the first number, then Fill > Series." : "") + (on.flash ? " Flash Fill: type an example, then " + t + " Flash Fill or press Ctrl + E." : "")
          + (on.codes ? " Format codes: select the cells, then " + t + " Custom." : "") + (on.manage ? " Manage Rules lists every colour rule on the sheet." : "");
      }
    };
  }

  var api = { use: function (lib) { X = lib; }, read: read, show: show, parseLine: parseLine, apply: apply, said: function () { return said; }, changeRule: changeRule, findProg: findProg, runProg: runProg, guess: guess, checks: CHECKS, check: check, attach: attach };
  if (typeof window !== "undefined") { window.ExcelEntry = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
