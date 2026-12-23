/* Excel Tables and structured references for Excel Expert (Section 1). Only the excel-expert/ pages load it, before js/excel-advanced.js, which calls it
   when a sheet has "tables" in its "adv" list. js/excel-course.js calls it to read references such as Orders[Total] and [@Price] in formulas.

   A table is kept with the names of the sheet, because Excel treats a table name as a name too: names.Orders = "A2:D6|TB". The box holds the data rows
   only (the headings are the row above). After the | come its marks: T for a Total Row (the row under the box) and B for banded rows. So Undo, saved
   work and formulas already know about it.

   A sheet's options: "adv": ["tables"], and "tables": {"Orders": {"box": "A1:D6", "total": true, "band": false}} starts with a table ("box" has the
     headings and the data, not the Total Row). Such a sheet needs "filter": {"box": "A1:D6"} too, because a new table has filter arrows. One sheet only.
   Solution lines: "Table A1:D6 as Orders", "Rename table Orders to Jobs", "Total row on", "Total row off", "Total row C: Average", "Banded rows off",
     "Add table row", "Convert table to range". On a sheet with two tables, end the line with "in Orders".
     Typing under a table, a formula in an empty column and a new heading work in "A7: Mug" lines as they do on the page.
   Checks: table ("name", "box" with the headings and the data, "total": true or false, "band", or "none": true for no table at all) and
     uses_table ("cell": "D2:D6", "refs": ["[@Price]", "[@Quantity]"]: every cell uses all of these).

   Different from Excel: [Price] with no @ outside a function is refused with a hint; a Total Row or a new row moves whole sheet rows down when
   something is under the table; a pasted row does not make the table grow (typing does); Ctrl + T cannot work, because the browser uses it for a new tab. */
(function () {
  "use strict";
  var X = null;
  var FNS = [["", "None"], ["101", "Average"], ["103", "Count"], ["102", "Count Numbers"], ["104", "Max"], ["105", "Min"], ["109", "Sum"]];
  var LOOK = { head: "#1f5f8b", band: "#dcebf6" };
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  function up(t) { return String(t).toUpperCase(); }

  /* ---------- 1. The tables of a sheet ---------- */
  function read(name, ref) {   // names.Orders -> { name, c1, c2, head, r1, r2, total, band }, or null when the name is not a table
    var m = /^([A-Z]+\d+(?::[A-Z]+\d+)?)\|([TB]*)$/.exec(String(ref)), b = m && X.boxOf(m[1]);
    return b ? { name: name, c1: b.c1, c2: b.c2, head: b.r1 - 1, r1: b.r1, r2: b.r2, total: m[2].indexOf("T") !== -1, band: m[2].indexOf("B") !== -1 } : null;
  }
  function write(names, t) { names[t.name] = boxOfT(t) + "|" + (t.total ? "T" : "") + (t.band ? "B" : ""); }
  function boxOfT(t) { return X.refKey(t.c1, t.r1) + ":" + X.refKey(t.c2, t.r2); }
  function list(names) { return Object.keys(names || {}).map(function (k) { return read(k, names[k]); }).filter(Boolean); }
  function end(t) { return t.r2 + (t.total ? 1 : 0); }
  function whole(t) { return { c1: t.c1, c2: t.c2, r1: t.head, r2: end(t) }; }
  function full(t) { return X.refKey(t.c1, t.head) + ":" + X.refKey(t.c2, t.r2); }   // the headings and the data
  function at(names, key) { return list(names).filter(function (t) { return X.inBox(whole(t), key); })[0] || null; }
  function named(names, text) { return list(names).filter(function (t) { return up(t.name) === up(text); })[0] || null; }
  function headText(cells, c, r) { var v = X.typedValue(cells[X.refKey(c, r)] || ""); return v === null ? "" : X.display(v); }
  function heads(cells, t) { var out = []; for (var c = t.c1; c <= t.c2; c++) { out.push(headText(cells, c, t.head)); } return out; }
  function colOf(cells, t, text) { var i = heads(cells, t).map(up).indexOf(up(text)); return i < 0 ? 0 : t.c1 + i; }
  function start(sheet, out) {   // the tables a sheet starts with go in its names
    Object.keys((sheet && sheet.tables) || {}).forEach(function (k) {
      var s = sheet.tables[k], b = X.boxOf(s.box);
      if (b && b.r2 > b.r1) { write(out, { name: k, c1: b.c1, c2: b.c2, r1: b.r1 + 1, r2: b.r2, total: !!s.total, band: s.band !== false }); }
    });
    return out;
  }

  /* ---------- 2. Structured references ----------
     token(text) reads one at the start of text: { len, node } or null. node: { type: "sref", table (as typed, or ""), item ("", "all", "data", "headers",
     "totals" or "row"), a, z (the first and last column heading, or "") }. A wrong one throws a sentence. */
  var ITEMS = { "#ALL": "all", "#DATA": "data", "#HEADERS": "headers", "#TOTALS": "totals", "#THIS ROW": "row" };
  function token(text) {
    var m = /^([A-Za-z_\\][A-Za-z0-9_.]*)?\[/.exec(text), i, depth = 0, ch;
    if (!m) { return null; }
    for (i = m[0].length - 1; i < text.length; i++) {
      ch = text.charAt(i);
      if (ch === "'") { i++; continue; }   // ' in front of a bracket in a heading
      if (ch === "[") { depth++; }
      if (ch === "]" && !--depth) { break; }
    }
    if (depth) { throw "A square bracket is not closed. Every [ needs a ]."; }
    return { len: i + 1, node: inside(m[1] || "", text.slice(m[0].length, i)) };
  }
  function inside(table, s) {
    var n = { type: "sref", table: table, item: "", a: "", z: "" }, m, un = function (t) { return t.replace(/'([\s\S])/g, "$1"); };
    s = s.trim();
    if (s.charAt(0) === "@") {
      n.item = "row"; s = s.slice(1).trim();
      if (s === "") { return n; }
      if (s.charAt(0) !== "[") { n.a = n.z = un(s); return n; }
    }
    if (s === "") { return n; }
    if (s.charAt(0) !== "[") {
      if (s.charAt(0) === "#") { n.item = ITEMS[up(s)] || ""; if (!n.item) { throw s + " is not a part of a table. Use #All, #Data, #Headers or #Totals."; } return n; }
      n.a = n.z = un(s);
      return n;
    }
    var P = "\\[((?:'[\\s\\S]|[^'\\[\\]])*)\\]";
    if ((m = new RegExp("^" + P + "\\s*,\\s*(?=\\[)").exec(s)) && ITEMS[up(m[1].trim())]) { n.item = ITEMS[up(m[1].trim())]; s = s.slice(m[0].length); }
    m = new RegExp("^" + P + "(?:\\s*:\\s*" + P + ")?$").exec(s);
    if (!m) { throw "The square brackets are not right. Use Orders[Total] for a column or [@Total] for this row."; }
    if (!n.item && m[2] === undefined && ITEMS[up(m[1].trim())]) { n.item = ITEMS[up(m[1].trim())]; return n; }
    n.a = un(m[1]); n.z = m[2] === undefined ? n.a : un(m[2]);
    return n;
  }
  // How Excel writes it: [@Price], [@[Unit price]], Orders[Total], Orders[[#Totals],[Total]]
  function print(n) {
    var es = function (t) { return t.replace(/(['#\[\]@])/g, "'$1"); }, br = function (t) { return "[" + es(t) + "]"; };
    var cols = n.a === "" ? "" : n.a === n.z ? br(n.a) : br(n.a) + ":" + br(n.z), it = { all: "[#All]", data: "[#Data]", headers: "[#Headers]", totals: "[#Totals]" }[n.item];
    if (n.item === "row") { return n.table + "[@" + (n.a !== "" && n.a === n.z && /^[A-Za-z0-9_\u00c0-\uffff]+$/.test(n.a) ? n.a : cols) + "]"; }
    if (it) { return n.table + (cols ? "[" + it + "," + cols + "]" : it); }
    if (!cols) { return n.table + "[]"; }
    return n.table + (n.a === n.z && /^[A-Za-z0-9_ \u00c0-\uffff]+$/.test(n.a) ? cols : "[" + cols + "]");
  }
  // Changes each structured reference in a formula. fn(node) gives the new text, or null to keep it
  function each(raw, fn) {
    if (!X.isFormula(raw)) { return raw; }
    var out = "", i = 0, q, k;
    while (i < raw.length) {
      if (raw.charAt(i) === '"') { q = /^"(?:[^"]|"")*"?/.exec(raw.slice(i))[0]; out += q; i += q.length; continue; }
      k = null;
      if (!/[A-Za-z0-9_.\]]/.test(raw.charAt(i - 1))) { try { k = token(raw.slice(i)); } catch (e) { k = null; } }
      if (k) { q = fn(k.node); out += q === null || q === undefined ? raw.slice(i, i + k.len) : q; i += k.len; continue; }
      out += raw.charAt(i++);
    }
    return out;
  }
  /* The cells a reference means. at: { cells, key } is the cell with the formula. Gives a "ref", "range" or "err" node for js/excel-course.js,
     or { why } when Excel would not take the formula. */
  function resolve(n, names, here) {
    var t = n.table ? named(names, n.table) : here.key ? at(names, here.key) : null, c1, c2, r1, r2, me = here.key && X.parseRef(here.key);
    if (!t) { return { type: "err", v: "#NAME?", why: n.table ? "There is no table called " + n.table + "." : "Outside a table, write the table name first, such as Orders[Total]." }; }
    c1 = n.a === "" ? t.c1 : colOf(here.cells, t, n.a); c2 = n.z === "" ? t.c2 : colOf(here.cells, t, n.z);
    if (!c1 || !c2) { return { type: "err", v: "#REF!", why: "The table " + t.name + " has no column called " + (c1 ? n.z : n.a) + ". Its columns are " + heads(here.cells, t).join(", ") + "." }; }
    if (n.item === "totals" && !t.total) { return { type: "err", v: "#REF!" }; }
    r1 = { all: t.head, headers: t.head, totals: t.r2 + 1 }[n.item] || t.r1;
    r2 = { all: end(t), headers: t.head, totals: t.r2 + 1 }[n.item] || t.r2;
    if (n.item === "row") {
      if (!me || me.row < t.r1 || me.row > t.r2) { return { type: "err", v: "#VALUE!" }; }
      r1 = r2 = me.row;
    }
    return c1 === c2 && r1 === r2 ? { type: "ref", ref: { col: c1, row: r1 }, sheet: "" } : { type: "range", from: { col: c1, row: r1 }, to: { col: c2, row: r2 }, sheet: "" };
  }
  /* A formula that was just typed in key: { raw } with every reference written as Excel writes it, or { why }: a sentence that says what is wrong. */
  function tidy(names, cells, key, raw) {
    if (!X.isFormula(raw) || raw.indexOf("[") === -1) { return { raw: raw }; }
    var why = "", here = { cells: cells, key: key }, inT = at(names, key);
    var out = each(raw, function (n) {
      var r = resolve(n, names, here), t = n.table ? named(names, n.table) : inT;
      if (r.why) { why = why || r.why; return null; }
      if (n.item === "row" && r.v === "#VALUE!") { why = why || "@ means this row, but " + key + " is not on a data row of the table."; return null; }
      n.table = n.table && t && !(inT && inT.name === t.name && n.item !== "all" && n.a !== "") ? t.name : "";
      if (n.a !== "") { var z = n.z; n.a = headText(cells, colOf(cells, t, n.a), t.head); n.z = headText(cells, colOf(cells, t, z), t.head); }
      return print(n);
    });
    if (!why && (inT || !(typeof window !== "undefined" ? window.ExcelArrays : globalThis.ExcelArrays))) {   // outside a table, a whole column spills (js/excel-arrays.js)
      var bad = null, look = function (n, inCall) {
        if (!n || bad) { return; }
        if (n.type === "sref" && !inCall && resolve(n, names, here).type === "range") { bad = n; }
        if (n.type === "bin") { look(n.l, false); look(n.r, false); }
        if (n.type === "neg" || n.type === "pct") { look(n.a, false); }
        if (n.type === "call") { n.args.forEach(function (x) { look(x, true); }); }
      };
      try { look(X.parseFormula(out.slice(1)), false); } catch (e) { /* the sheet itself says what is wrong */ }
      if (bad) { why = print(bad) + " is the whole column" + (bad.a === "" || bad.a !== bad.z || bad.item ? " or more" : "") + ". For this row only, type " + print({ table: "", item: "row", a: bad.a, z: bad.z }) + ". For the whole column, use a function such as SUM."; }
    }
    return why ? { why: why } : { raw: out };
  }

  /* ---------- 3. Changes ----------
     s: { cells, fmts, flt }, names, size: { cols, rows }. Each returns "" or a sentence that says why Excel would not do it. said() has the message. */
  var said = "";
  function setFlt(s, t) { if (s.flt && X.boxOf(s.flt.box)) { var b = X.boxOf(s.flt.box); if (b.r1 === t.head && b.c1 === t.c1) { s.flt = { box: full(t), crit: copy(s.flt.crit || {}) }; } } }
  function insRow(s, names, r, size) {   // a new sheet row; the tables and names under it move too
    var last = 0;
    Object.keys(s.cells).forEach(function (k) { if (s.cells[k] !== "") { last = Math.max(last, X.parseRef(k).row); } });
    if (last >= size.rows) { return "There is no room for one more row on this small sheet."; }
    X.insDelCells(s, "row", r, "ins", size.cols, size.rows);
    list(names).forEach(function (t) { if (t.head >= r) { t.head++; t.r1++; t.r2++; write(names, t); } });
    return "";
  }
  function free(s, t, r) { for (var c = t.c1; c <= t.c2; c++) { if ((s.cells[X.refKey(c, r)] || "") !== "") { return false; } } return true; }
  function clash(names, b, me) { return list(names).some(function (t) { var w = whole(t); return t.name !== me && w.c1 <= b.c2 && w.c2 >= b.c1 && w.r1 <= b.r2 && w.r2 >= b.r1; }); }
  // The formula of a calculated column (as it is in the first data row), or ""
  function calc(s, t, c, skip) {
    var first = "", ok = true, r, raw, base = 0;
    for (r = t.r1; r <= t.r2 && ok; r++) {
      if (r === skip) { continue; }
      raw = s.cells[X.refKey(c, r)] || "";
      if (!X.isFormula(raw)) { ok = false; } else if (!base) { base = r; first = raw; } else { ok = X.shiftFormula(first, 0, r - base) === raw; }
    }
    return ok && base ? { raw: first, row: base } : null;
  }
  function grow(s, names, t, skip) {   // one more data row under the last one: formats, calculated columns, and ranges that covered the whole column
    var r = t.r2 + 1, c, k, old = { r1: t.r1, r2: t.r2 }, sums = [];
    for (c = t.c1; c <= t.c2; c++) { sums[c] = calc(s, t, c, 0); }
    t.r2 = r; write(names, t); setFlt(s, t);
    for (c = t.c1; c <= t.c2; c++) {
      k = X.refKey(c, r);
      if (s.fmts[X.refKey(c, r - 1)] && !s.fmts[k]) { s.fmts[k] = copy(s.fmts[X.refKey(c, r - 1)]); }
      if (sums[c] && c !== skip) { s.cells[k] = X.shiftFormula(sums[c].raw, 0, r - sums[c].row); }
    }
    Object.keys(s.cells).forEach(function (q) {   // =SUM(D2:D6) for the whole column becomes =SUM(D2:D7), as in Excel
      if (!X.isFormula(s.cells[q])) { return; }
      s.cells[q] = s.cells[q].split(/("(?:[^"]|"")*"|\[[^\[\]]*\])/).map(function (p, i) {
        return i % 2 ? p : p.replace(/(^|[^A-Za-z0-9_$.!])(\$?)([A-Za-z]{1,3})(\$?)(\d+):(\$?)([A-Za-z]{1,3})(\$?)(\d+)(?![A-Za-z0-9_(])/g, function (all, pre, d1, l1, e1, n1, d2, l2, e2, n2) {
          var a = X.parseRef(l1 + n1), z = X.parseRef(l2 + n2);
          return a && z && a.row === old.r1 && z.row === old.r2 && a.col >= t.c1 && z.col <= t.c2 ? pre + d1 + l1 + e1 + n1 + ":" + d2 + l2 + e2 + r : all;
        });
      }).join("");
    });
  }
  function uniqueHead(cells, t, c, text) {
    var others = [], n = 2, out = text;
    for (var i = t.c1; i <= t.c2; i++) { if (i !== c) { others.push(up(headText(cells, i, t.head))); } }
    if (text === "") { n = 1; out = "Column" + n; while (others.indexOf(up(out)) !== -1) { out = "Column" + (++n); } return out; }
    while (others.indexOf(up(out)) !== -1) { out = text + n++; }
    return out;
  }
  function renameCol(s, names, t, from, to) {
    Object.keys(s.cells).forEach(function (k) {
      s.cells[k] = each(s.cells[k], function (n) {
        var own = n.table ? up(n.table) === up(t.name) : X.inBox(whole(t), k);
        if (!own || (up(n.a) !== up(from) && up(n.z) !== up(from))) { return null; }
        if (up(n.a) === up(from)) { n.a = to; }
        if (up(n.z) === up(from)) { n.z = to; }
        return print(n);
      });
    });
  }
  /* After something was typed in key (it is in s.cells already; before is what the cell held). Does what Excel does by itself: a table grows, a
     formula fills its column, a new heading changes the formulas. Returns a message, or "" when nothing more changed. */
  function typed(s, names, key, raw, before, size) {
    var p = X.parseRef(key), t = at(names, key), c = p.col, r, k, hit;
    if (raw === before) { return ""; }
    if (t && p.row === t.head) {
      var was = before === "" ? "" : X.display(X.typedValue(before)), now = uniqueHead(s.cells, t, c, raw === "" ? "" : X.display(X.typedValue(raw)));
      s.cells[key] = now;
      if (was === "" || was === now) { return now === raw ? "" : "Every column of a table needs its own heading, so Excel used " + now + "."; }
      renameCol(s, names, t, was, now);
      return "The heading is now " + now + ". Formulas that used " + was + " have changed too.";
    }
    if (t && p.row <= t.r2) {
      if (!X.isFormula(raw)) { return ""; }
      var empty = true, old = calc(s, t, c, p.row);
      for (r = t.r1; r <= t.r2; r++) { if (r !== p.row && (s.cells[X.refKey(c, r)] || "") !== "") { empty = false; } }
      if (t.r2 === t.r1 || !(empty || old && X.isFormula(before) && X.shiftFormula(old.raw, 0, p.row - old.row) === before)) { return ""; }
      for (r = t.r1; r <= t.r2; r++) { k = X.refKey(c, r); s.cells[k] = X.shiftFormula(raw, 0, r - p.row); if (s.fmts[key] && !s.fmts[k]) { s.fmts[k] = copy(s.fmts[key]); } }
      return "Calculated column: Excel copied your formula to every row of the table.";
    }
    if (t || raw === "" || before !== "") { return ""; }
    list(names).some(function (x) {
      var b = whole(x);
      if (!x.total && p.row === x.r2 + 1 && c >= x.c1 && c <= x.c2) {   // right under the table
        for (var i = x.c1; i <= x.c2; i++) { if (i !== c && (s.cells[X.refKey(i, p.row)] || "") !== "") { return false; } }
        if (clash(names, { c1: x.c1, c2: x.c2, r1: p.row, r2: p.row }, x.name)) { return false; }
        grow(s, names, x, c);
        hit = "The table grew: row " + p.row + " is part of " + x.name + " now.";
        return true;
      }
      if (c === x.c2 + 1 && p.row >= b.r1 && p.row <= x.r2) {   // right beside the table
        for (var q = b.r1; q <= b.r2; q++) { if (q !== p.row && (s.cells[X.refKey(c, q)] || "") !== "") { return false; } }
        if (clash(names, { c1: c, c2: c, r1: b.r1, r2: b.r2 }, x.name)) { return false; }
        x.c2 = c; write(names, x); setFlt(s, x);
        var h = X.refKey(c, x.head);
        s.cells[h] = uniqueHead(s.cells, x, c, p.row === x.head ? X.display(X.typedValue(raw)) : "");
        hit = "The table grew: column " + X.numToCol(c) + " is part of " + x.name + " now, with the heading " + s.cells[h] + ".";
        if (p.row >= x.r1 && X.isFormula(raw) && x.r2 > x.r1) { typed(s, names, key, raw, "", size); hit += " Excel copied your formula to every row."; }
        return true;
      }
      return false;
    });
    return hit || "";
  }

  function apply(s, op, names, size, key) {
    var t = op.name ? named(names, op.name) : key && at(names, key) || list(names)[0] || null, c, r, k, why, b;
    said = "";
    if (op.typed) { said = typed(s, names, op.typed.key, op.typed.raw, op.typed.before, size); return ""; }
    if (op.make) {
      b = X.boxOf(op.make.box);
      if (!b) { return "Type a range of cells, such as A1:D6."; }
      if (clash(names, b)) { return "A table can't overlap another table."; }
      if (op.make.head === false) {
        if ((why = insRow(s, names, b.r1, size))) { return why; }
        b.r2++;
      }
      if (b.r2 === b.r1) { b.r2++; if (b.r2 > size.rows) { return "There is no room for a data row on this small sheet."; } }
      var nm = op.make.name || "", i = 1;
      if (nm) { why = X.nameProblem(nm, names); if (why) { return why; } } else { while (named(names, "Table" + i) || X.nameProblem("Table" + i, names)) { i++; } nm = "Table" + i; }
      t = { name: nm, c1: b.c1, c2: b.c2, head: b.r1, r1: b.r1 + 1, r2: b.r2, total: false, band: true };
      for (c = t.c1; c <= t.c2; c++) { k = X.refKey(c, t.head); var h0 = headText(s.cells, c, t.head), h1 = uniqueHead(s.cells, { c1: t.c1, c2: h0 === "" ? t.c2 : c, head: t.head }, c, h0); if (h1 !== h0) { s.cells[k] = h1; } }
      write(names, t);
      s.flt = { box: full(t), crit: {} };
      said = "Your list is a table now, called " + nm + ". It has filter arrows and banded rows.";
      return "";
    }
    if (!t) { return op.name ? "There is no table called " + op.name + "." : "Click a cell inside a table first."; }
    if (op.rename !== undefined) {
      if (op.rename === t.name) { return ""; }
      var rest = copy(names); delete rest[t.name];
      if ((why = X.nameProblem(op.rename, rest))) { return why; }
      delete names[t.name];
      var old = t.name; t.name = op.rename; write(names, t);
      Object.keys(s.cells).forEach(function (q) {
        s.cells[q] = each(s.cells[q], function (n) { if (up(n.table) !== up(old)) { return null; } n.table = t.name; return print(n); });
        if (X.isFormula(s.cells[q])) { s.cells[q] = s.cells[q].split(/("(?:[^"]|"")*"|\[[^\[\]]*\])/).map(function (p, j) { return j % 2 ? p : p.replace(/[A-Za-z_][A-Za-z0-9_.]*(?![A-Za-z0-9_.(!])/g, function (w) { return up(w) === up(old) ? t.name : w; }); }).join(""); }
      });
      said = "The table is called " + t.name + " now. Formulas that used " + old + " have changed too.";
      return "";
    }
    if (op.total !== undefined) {
      if (op.total === t.total) { said = t.total ? "The table already has a Total Row." : "The table has no Total Row."; return ""; }
      r = t.r2 + 1;
      if (op.total) {
        if (r > size.rows) { return "There is no room for a Total Row on this small sheet."; }
        if (!free(s, t, r) && (why = insRow(s, names, r, size))) { return why; }
        t.total = true; write(names, t);
        s.cells[X.refKey(t.c1, r)] = "Total";
        if (t.c2 > t.c1) { putTotal(s, t, t.c2, numeric(s, names, t, t.c2) ? "109" : "103"); }
        said = "The Total Row is on, in row " + r + ". It leaves out rows that the filter hides.";
      } else {
        for (c = t.c1; c <= t.c2; c++) { delete s.cells[X.refKey(c, r)]; delete s.fmts[X.refKey(c, r)]; }
        t.total = false; write(names, t);
        said = "The Total Row is off.";
      }
      return "";
    }
    if (op.fn !== undefined) {
      if (!t.total) { return "Turn the Total Row on first."; }
      c = X.parseRef(op.col + "1").col;
      if (c < t.c1 || c > t.c2) { return "Click a cell in the Total Row first."; }
      putTotal(s, t, c, op.fn);
      said = X.refKey(c, t.r2 + 1) + (op.fn ? " holds " + s.cells[X.refKey(c, t.r2 + 1)] + "." : " is empty now.");
      return "";
    }
    if (op.band !== undefined) { t.band = op.band; write(names, t); said = "Banded rows are " + (op.band ? "on." : "off."); return ""; }
    if (op.row) {
      r = t.r2 + 1;
      if (r + (t.total ? 1 : 0) > size.rows) { return "There is no room for one more row on this small sheet."; }
      if ((t.total || !free(s, t, r)) && (why = insRow(s, names, r, size))) { return why; }
      grow(s, names, t, 0);
      said = "Row " + r + " is a new, empty row of the table.";
      return "";
    }
    if (op.range) {
      Object.keys(s.cells).forEach(function (q) {
        s.cells[q] = each(s.cells[q], function (n) {
          if (n.table ? up(n.table) !== up(t.name) : !X.inBox(whole(t), q)) { return null; }
          var x = resolve(n, names, { cells: s.cells, key: q }), $ = function (v) { return "$" + X.numToCol(v.col) + "$" + v.row; };
          return x.type === "err" ? x.v : x.type === "ref" ? $(x.ref) : $(x.from) + ":" + $(x.to);
        });
        if (X.isFormula(s.cells[q])) { s.cells[q] = s.cells[q].split(/("(?:[^"]|"")*"|\[[^\[\]]*\])/).map(function (p, j) { return j % 2 ? p : p.replace(/[A-Za-z_][A-Za-z0-9_.]*(?![A-Za-z0-9_.(!\[])/g, function (w) { return up(w) === up(t.name) ? boxOfT(t).replace(/([A-Z]+)(\d+)/g, "$$$1$$$2") : w; }); }).join(""); }
      });
      for (r = t.head; r <= end(t); r++) {   // the colours stay, as ordinary cell formats
        for (c = t.c1; c <= t.c2; c++) {
          k = X.refKey(c, r); var f = Object.assign({}, s.fmts[k] || {});
          if (r === t.head) { f.b = true; f.bg = f.bg || LOOK.head; f.fc = f.fc || "#ffffff"; }
          else if (r > t.r2) { f.b = true; }
          else if (t.band && (r - t.r1) % 2 === 0) { f.bg = f.bg || LOOK.band; f.fc = f.fc || "#1f1f1f"; }
          if (Object.keys(f).length) { s.fmts[k] = f; }
        }
      }
      if (s.flt && s.flt.box === full(t)) { s.flt = null; }
      delete names[t.name];
      said = "The table is an ordinary range now. The colours stay, but the name and the filter arrows are gone.";
      return "";
    }
    return "";
  }
  function numeric(s, names, t, c) {
    var sh = X.makeSheet(s.cells, names), n = 0;
    for (var r = t.r1; r <= t.r2; r++) { var v = sh.value(X.refKey(c, r)); if (typeof v === "string") { return false; } if (typeof v === "number") { n++; } }
    return n > 0;
  }
  function putTotal(s, t, c, code) {
    var k = X.refKey(c, t.r2 + 1), f = s.fmts[X.refKey(c, t.r2)];
    if (!code) { delete s.cells[k]; return; }
    s.cells[k] = "=SUBTOTAL(" + code + "," + print({ table: "", item: "", a: headText(s.cells, c, t.head), z: headText(s.cells, c, t.head) }) + ")";
    if (f && code !== "103" && code !== "102") { s.fmts[k] = copy(f); }
  }

  /* ---------- 4. Solution lines and checks ---------- */
  function parseLine(line) {   // an op, null (a line of this kind with a mistake in it) or undefined (not one of these lines)
    var m, o, t = String(line).trim(), nm = "";
    if ((m = /^Table ([A-Za-z]{1,3}\d+:[A-Za-z]{1,3}\d+)(?: as (\S+))?$/i.exec(t))) { return { make: { box: m[1].toUpperCase(), name: m[2] || "" } }; }
    if ((m = /^Rename table (\S+) to (\S+)$/i.exec(t))) { return { name: m[1], rename: m[2] }; }
    if ((m = /^(.*) in (\S+)$/.exec(t)) && /^(Total row|Banded rows|Add table row|Convert table)/i.test(t)) { t = m[1]; nm = m[2]; }
    if ((m = /^Total row (on|off)$/i.exec(t))) { o = { total: /on/i.test(m[1]) }; }
    else if ((m = /^Total row ([A-Za-z]{1,2}): (.+)$/i.exec(t))) { o = FNS.filter(function (x) { return up(x[1]) === up(m[2]); })[0]; o = o ? { col: up(m[1]), fn: o[0] } : null; }
    else if ((m = /^Banded rows (on|off)$/i.exec(t))) { o = { band: /on/i.test(m[1]) }; }
    else if (/^Add table row$/i.test(t)) { o = { row: true }; }
    else if (/^Convert table to range$/i.test(t)) { o = { range: true }; }
    else { return /^(Table|Rename table|Total row|Banded rows|Convert table) /i.test(t) && !/^[A-Z]+\d+:/i.test(t) ? null : undefined; }
    if (o && nm) { o.name = nm; }
    return o;
  }
  var CHECKS = ["table", "uses_table"];
  function check(c, s, names) {
    var all = list(names), t, got = "";
    if (c.type === "uses_table") {
      X.boxKeys(X.boxOf(c.cell)).some(function (k) {
        var raw = s.cells[k] || "", have = [], inT = at(names, k);
        each(raw, function (n) { have.push(up(print(n))); if (inT && up(n.table) === up(inT.name)) { n.table = ""; have.push(up(print(n))); } return null; });
        if (!X.isFormula(raw)) { got = k + (raw === "" ? " is empty" : " is typed, not a formula"); }
        else { c.refs.some(function (r) { if (have.indexOf(up(r)) === -1) { got = k + " should use " + r + ". It has " + raw; } return !!got; }); }
        return !!got;
      });
      return { ok: !got, got: got };
    }
    if (c.none) { return { ok: !all.length, got: all.length ? "There is still a table called " + all[0].name : "" }; }
    if (!all.length) { return { ok: false, got: "There is no table yet" }; }
    t = c.name ? named(names, c.name) : c.box ? all.filter(function (x) { return full(x) === c.box; })[0] || all[0] : all[0];
    if (!t) { return { ok: false, got: "The table is called " + all[0].name + ", not " + c.name }; }
    if (c.box && full(t) !== c.box) { got = "The table covers " + full(t) + ", but it should cover " + c.box; }
    else if (c.total !== undefined && t.total !== c.total) { got = "The Total Row is " + (t.total ? "on" : "off"); }
    else if (c.band !== undefined && t.band !== c.band) { got = "Banded rows are " + (t.band ? "on" : "off"); }
    return { ok: !got, got: got };
  }

  /* ---------- 5. On the page ----------
     c: what js/excel-course.js lets the advanced file use. h: { sheet(), names(), run(op, said, what) } from js/excel-advanced.js. */
  function attach(c, h) {
    var ctl = {}, elx = c.elx;
    function key() { var a = c.sel(); return X.refKey(a.col, a.row); }
    function here() { return at(h.names(), key()); }
    function go(op, what) { if (c.editing() && !c.commit()) { return false; } return h.run(op, "", what); }
    function openMake() {
      if (c.editing() && !c.commit()) { return; }
      var s = h.sheet(), b = c.box(), P, inp = elx("input", "xl-dv-in"), lab = elx("label", "xl-panel-field"), hl = elx("label", "xl-panel-choice"), hb = elx("input");
      if (at(h.names(), key())) { c.say("This cell is in a table already. Look at the Table Design buttons.", true); return; }
      if (b.c1 === b.c2 && b.r1 === b.r2) { b = X.currentRegion(s.cells, b.c1, b.r1, c.cfg.cols, c.cfg.rows); }
      c.panelOpen("Create Table", "xl-tablebox"); P = c.panel();
      inp.type = "text"; inp.value = "=" + X.boxText(b).replace(/([A-Z]+)(\d+)/g, "$$$1$$$2"); inp.maxLength = 24; inp.spellcheck = false; inp.setAttribute("autocomplete", "off");
      lab.appendChild(elx("span", null, "Where is the data for your table?")); lab.appendChild(inp);
      hb.type = "checkbox"; hb.checked = true;
      hl.appendChild(hb); hl.appendChild(elx("span", null, "My table has headers"));
      P.appendChild(lab); P.appendChild(hl);
      function ok() {
        var box = X.boxOf(inp.value.trim().replace(/^=/, "").replace(/\$/g, "").toUpperCase());
        if (!box) { c.say("Type a range of cells, such as A1:D6.", true); inp.focus(); return; }
        if (h.run({ make: { box: X.boxText(box), head: hb.checked } }, "", "the list is an ordinary range again")) { c.closePanel(false); c.select(box.c1, box.r1, true); c.focusGrid(); }
      }
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } });
      c.panelButtons("OK", ok);
      var btn = P.querySelector(".xl-panel-ok"); (btn || inp).focus();
      c.say("Check the range, then click OK.");
    }
    function rename() {
      var t = here() || list(h.names())[0], to = ctl.name.value.trim();
      if (!t || to === t.name) { return; }
      if (!go({ name: t.name, rename: to }, "the table has its old name again")) { ctl.name.value = t.name; }
      refresh();
    }
    function addRow(t) {
      if (!h.run({ name: t.name, row: true }, "", "the new row is gone")) { return false; }
      c.select(t.c1, t.r2 + 1, true); c.focusGrid();
      return true;
    }
    function ribbon(group, btn, pick) {
      var g = group("Insert > Tables");
      ctl.make = btn(g, "xl-rb-adv", "Table", "Insert > Table: turn the list round the selected cell into an Excel table (Ctrl + T in Excel)", openMake);
      g = group("Table Design");
      var lab = elx("label", "xl-tb-name"), inp = elx("input", "xl-dv-in");
      inp.type = "text"; inp.maxLength = 40; inp.spellcheck = false; inp.setAttribute("autocomplete", "off"); inp.setAttribute("autocapitalize", "none");
      inp.title = "Table Name: type a new name, then press Enter";
      lab.appendChild(elx("span", null, "Table Name:")); lab.appendChild(inp); g.appendChild(lab);
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); rename(); } if (e.key === "Escape") { refresh(true); } });
      inp.addEventListener("change", rename);
      ctl.name = inp;
      ctl.total = btn(g, "xl-rb-adv", "Total Row", "Total Row: show or hide a row with totals at the bottom of the table", function () { var t = here(); if (t) { go({ name: t.name, total: !t.total }, "the Total Row is as it was"); } }, true);
      ctl.band = btn(g, "xl-rb-adv", "Banded Rows", "Banded Rows: light and dark rows in turn", function () { var t = here(); if (t) { go({ name: t.name, band: !t.band }, "the rows look as they did"); } }, true);
      ctl.fn = pick(g, "xl-rs-tbfn", "Total Row function", [["-", "Total Row cell\u2026"]].concat(FNS.map(function (x) { return [x[0] || "0", x[1]]; })), function (v) { var t = here(); if (v !== "-" && t) { go({ name: t.name, col: X.numToCol(c.sel().col), fn: v === "0" ? "" : v }, "the Total Row cell is as it was"); } });
      ctl.fn.title = "Click a cell in the Total Row, then choose a function. In Excel, an arrow beside the cell opens this list";
      ctl.range = btn(g, "xl-rb-adv", "Convert to Range", "Convert to Range: turn the table back into ordinary cells", function () { var t = here(); if (t) { ask(t); } });
      g = group("Home > Insert");
      ctl.row = btn(g, "xl-rb-adv", "Table Row Below", "Insert > Insert Table Row Below: add an empty row at the bottom of the table (or press Tab in the last cell)", function () { var t = here(); if (t && (!c.editing() || c.commit())) { addRow(t); } });
    }
    function ask(t) {
      if (c.editing() && !c.commit()) { return; }
      c.panelOpen("Microsoft Excel", "xl-panel--warn");
      c.panel().appendChild(elx("p", null, "Do you want to convert the table to a normal range?"));
      c.panelButtons("Yes", function () { c.closePanel(false); h.run({ name: t.name, range: true }, "", "the range is a table again"); c.focusGrid(); });
      var ok = c.panel().querySelector(".xl-panel-ok"); if (ok) { ok.focus(); }
    }
    function refresh(force) {
      if (!ctl.name) { return; }
      var t = here(), p = X.parseRef(key());
      [ctl.name, ctl.total, ctl.band, ctl.range, ctl.row].forEach(function (x) { x.disabled = !t; });
      ctl.fn.disabled = !t || !t.total || p.row !== t.r2 + 1;
      if (force || document.activeElement !== ctl.name) { ctl.name.value = t ? t.name : ""; }
      ctl.total.setAttribute("aria-pressed", t && t.total ? "true" : "false");
      ctl.band.setAttribute("aria-pressed", t && t.band ? "true" : "false");
      var m = ctl.fn.disabled ? null : /^=SUBTOTAL\((\d+),/i.exec(h.sheet().cells[key()] || "");
      ctl.fn.value = m && FNS.some(function (x) { return x[0] === m[1]; }) ? m[1] : "-";
    }
    function paint() {
      var ts = list(h.names());
      Object.keys(c.tds).forEach(function (k) {
        var t = ts.filter(function (x) { return X.inBox(whole(x), k); })[0], r = X.parseRef(k).row, td = c.tds[k];
        td.classList.toggle("is-tbhead", !!t && r === t.head);
        td.classList.toggle("is-tbband", !!t && t.band && r >= t.r1 && r <= t.r2 && (r - t.r1) % 2 === 0);
        td.classList.toggle("is-tbtotal", !!t && r > t.r2);
        td.classList.toggle("is-tbrow", !!t && r >= t.r1);
      });
    }
    // Tab in the last cell of a table adds a row, as in Excel. When there is no more room, Tab works as usual
    var escaped = false;   // Esc, then Tab leaves the grid, as on every other sheet
    function onTab(e) {
      if (e.key !== "Tab" || escaped) { escaped = e.key === "Escape" && !c.editing(); return; }
      if (e.key !== "Tab" || e.shiftKey || c.cfg.lockAll) { return; }
      var t = here(), a = c.sel();
      if (!t || a.col !== t.c2 || a.row !== t.r2 || t.r2 + (t.total ? 2 : 1) > c.cfg.rows) { return; }
      if (c.editing() && !c.commit()) { e.preventDefault(); e.stopImmediatePropagation(); return; }
      t = here();
      if (t && a.row === t.r2 && addRow(t)) { e.preventDefault(); e.stopImmediatePropagation(); }
    }
    if (!c.cfg.lockAll) { c.scroll.addEventListener("keydown", onTab, true); }
    return {
      ribbon: ribbon, refresh: refresh, paint: paint,
      // A click or a drag on table cells while a formula is typed: the text Excel puts in, or "" for an ordinary cell reference
      word: function (b, editKey) {
        var ts = h.names(), t = at(ts, X.refKey(b.c1, b.r1)), me = X.parseRef(editKey), inT = at(ts, editKey), cells = h.sheet().cells, n;
        if (!t || b.c2 > t.c2 || b.r2 > end(t)) { return ""; }
        n = { table: inT && inT.name === t.name ? "" : t.name, item: "", a: headText(cells, b.c1, t.head), z: headText(cells, b.c2, t.head) };
        if (b.r1 === b.r2 && b.r1 === me.row && b.r1 >= t.r1 && b.r1 <= t.r2) { n.item = "row"; }
        else if (b.r1 === b.r2 && b.r1 === t.head) { n.item = "headers"; }
        else if (b.r1 === b.r2 && b.r1 > t.r2) { n.item = "totals"; }
        else if (b.r1 !== t.r1 || b.r2 !== t.r2 || t.r1 === t.r2) { return ""; }
        return print(n);
      },
      help: function () {
        var t = c.coarse ? "tap" : "click";
        return " Tables: " + t + " a cell in the list, then Table. The Table Design buttons work when a cell in a table is selected. While you type a formula, " + t + " a cell in the same row to use its column name.";
      }
    };
  }

  var api = { use: function (lib) { X = lib; }, start: start, token: token, resolve: resolve, tidy: tidy, typed: typed, apply: apply, said: function () { return said; }, parseLine: parseLine, checks: CHECKS, check: check, attach: attach, list: list, print: print, at: at };
  if (typeof window !== "undefined") { window.ExcelTables = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
