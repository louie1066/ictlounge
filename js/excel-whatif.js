/* What-if tools for Excel Expert (Section 6): Scenario Manager and Data Tables. Only the excel-expert/ pages load it, before js/excel-advanced.js, which calls it
   for the sheet options, solution lines and checks below. js/excel-course.js calls isTable() and answer() to work out the cells of a Data Table.

   A sheet's options, in its "adv" list:
     "scen"    Data > What-If Analysis > Scenario Manager: Add, Edit, Delete, Show and Summary. A summary shows under the sheet
     "dtable"  Data > What-If Analysis > Data Table, and Home > Clear > Clear Contents
     "state": {"wi": {"scen": [{"n": "Quiet month", "by": "B11:B12", "v": ["36", "38"]}], "sum": ["B14"]}} starts a sheet with scenarios, and with summaries of these result cells
   A Data Table: every answer holds =TABLE(row input cell,column input cell), such as =TABLE(B7,B6) or =TABLE(,B6), as in Excel. A sheet can start with one.
   Solution lines: "Scenario Quiet month: B11:B12 = 36, 38" (adds or edits it; "B3,B7 = 14000, 4" for cells that are not next to each other), "Show scenario Quiet month",
     "Delete scenario Quiet month", "Scenario summary of B14" (or "B8, B14"), "Data Table D2:G5: row input B7, column input B6" (leave one out for a table with one input), "Clear contents E3:G5".
   Checks (each has a "cell"): scenario ("cell": the changing cells, "name", "is": [36, 38]), scenario_shown ("name": the sheet holds its values), scenario_gone ("name"),
     scenario_summary ("cell": the result cells: the newest summary has them and its numbers are not out of date), data_table ("cell": the answers, such as "E3:G5", "row": "B7", "col": "B6"; "" for none).

   Different from Excel:
     The summary is a new sheet in Excel; here it shows under the sheet. The PivotTable report, Merge, comments and Prevent changes are not here. Three summaries are kept.
     Excel lets a changing cell hold a formula (and Show types a number over it); here it must be a typed value. Show can be undone here.
     A Data Table cannot be read from the second sheet when it uses names. */
(function () {
  "use strict";
  var X = null, said = "", KEEP = 3, MOST = 32;
  var RAW = /^=TABLE\((\$?[A-Z]{1,3}\$?\d+)?,(\$?[A-Z]{1,3}\$?\d+)?\)$/i;
  var PART = "Can't change part of a data table. Select all the answers together first.";
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  function same(a, b) { return String(a).trim().toUpperCase() === String(b).trim().toUpperCase(); }
  function clean(t) { return String(t || "").replace(/\$/g, "").toUpperCase(); }

  /* ---------- 1. Data Tables ---------- */
  function isTable(raw) { return RAW.test(raw || ""); }
  function tableAt(cells, key) {   // the answers that belong together with this cell: a box, or null
    var raw = cells[key], r = X.parseRef(key), b;
    if (!isTable(raw)) { return null; }
    b = { c1: r.col, c2: r.col, r1: r.row, r2: r.row };
    while (b.c1 > 1 && cells[X.refKey(b.c1 - 1, r.row)] === raw) { b.c1--; }
    while (cells[X.refKey(b.c2 + 1, r.row)] === raw) { b.c2++; }
    while (b.r1 > 1 && cells[X.refKey(r.col, b.r1 - 1)] === raw) { b.r1--; }
    while (cells[X.refKey(r.col, b.r2 + 1)] === raw) { b.r2++; }
    return b;
  }
  // One answer: put the value from the top and the value from the left in the input cells, and read the formula. get: the value of a cell of the sheet as it is now
  function answer(key, cells, names, other, get) {
    var m = RAW.exec(cells[key]), b = tableAt(cells, key), r = X.parseRef(key), rowIn = clean(m[1]), colIn = clean(m[2]), sub = {}, left = b.c1 - 1, top = b.r1 - 1, from;
    if (left < 1 || top < 1 || !rowIn && !colIn) { throw new X.XlError("#REF!"); }
    from = rowIn && colIn ? X.refKey(left, top) : colIn ? X.refKey(r.col, top) : X.refKey(left, r.row);
    Object.keys(cells).forEach(function (k) { if (!isTable(cells[k])) { sub[k] = cells[k]; } });
    function put(k, v) { if (X.isErr(v)) { throw v; } if (v === null || v === undefined) { delete sub[k]; } else { sub[k] = typeof v === "boolean" ? String(v).toUpperCase() : String(v); } }
    var a = rowIn ? get(X.refKey(r.col, top)) : null, z = colIn ? get(X.refKey(left, r.row)) : null;
    if (rowIn) { put(rowIn, a); }
    if (colIn) { put(colIn, z); }
    var v = X.makeSheet(sub, names, other).value(from);
    return v === undefined ? null : v;
  }
  function tablesIn(cells, box) {   // the Data Tables that touch a box: { boxes, part: one of them is only partly inside }
    var seen = {}, out = { boxes: [], part: false };
    X.boxKeys(box).forEach(function (k) {
      var b = tableAt(cells, k), t = b && X.boxText(b);
      if (!b || seen[t]) { return; }
      seen[t] = true; out.boxes.push(b);
      if (b.c1 < box.c1 || b.c2 > box.c2 || b.r1 < box.r1 || b.r2 > box.r2) { out.part = true; }
    });
    return out;
  }
  function fixed(s, k) { return !!s.start && Object.prototype.hasOwnProperty.call(s.start.cells, k) && s.start.open.indexOf(k) === -1; }   // part of the task
  function makeTable(s, op) {
    var b = X.boxOf(op.box), inner, keys, bad = "";
    if (!b || b.c1 === b.c2 || b.r1 === b.r2) { return "Select the whole table first: the formula, the values and the empty cells for the answers."; }
    if (!op.row && !op.col) { return "Type one input cell or two input cells."; }
    [op.row, op.col].forEach(function (k) { if (k && X.inBox(b, k)) { bad = "Input cell reference is not valid. " + k + " is inside the table."; } });
    if (bad) { return bad; }
    inner = { c1: b.c1 + 1, c2: b.c2, r1: b.r1 + 1, r2: b.r2 };
    if (tablesIn(s.cells, inner).part) { return PART; }
    keys = X.boxKeys(inner);
    if (keys.some(function (k) { return fixed(s, k); })) { return "Some of the cells for the answers are part of the task. Select the table again."; }
    keys.forEach(function (k) { s.cells[k] = "=TABLE(" + (op.row || "") + "," + (op.col || "") + ")"; });
    said = "The Data Table is ready. " + X.boxText(inner) + " holds " + keys.length + " answers.";
    return "";
  }
  function clear(s, box) {
    var b = X.boxOf(box), n = 0;
    if (tablesIn(s.cells, b).part) { return PART; }
    X.boxKeys(b).forEach(function (k) { if ((s.cells[k] || "") !== "" && !fixed(s, k)) { delete s.cells[k]; n++; } });
    if (!n) { return "There is nothing to clear in " + box + "."; }
    said = box + (b.c1 === b.c2 && b.r1 === b.r2 ? " is" : " are") + " empty now.";
    return "";
  }

  /* ---------- 2. Scenarios ----------
     On each sheet, in s.wi: scen ([{ n: name, by: ["B11", "B12"], v: ["36", "38"] }]) and sum (the summaries, the newest first: { t: its sheet name, res: ["B14"], heads, rows: [{ lab, out, now, vals, nums }] }). */
  function start(doc, sheet) {
    doc.sheets.forEach(function (s, i) {
      var st = (i ? sheet.other && sheet.other.state : sheet.state) || {}, w = st.wi || {};
      s.wi = { scen: (w.scen || []).map(function (x) { return { n: x.n, by: cellsOf(x.by), v: x.v.map(String) }; }), sum: [] };
      (w.sum || []).forEach(function (t) { if (typeof t === "string") { summary(doc, s, cellsOf(t)); } else { s.wi.sum.push(copy(t)); } });
    });
  }
  function used(s) { return !!s.wi && (s.wi.scen.length > 0 || s.wi.sum.length > 0); }
  function meta(doc) { return doc.sheets.some(used) ? copy(doc.sheets.map(function (s) { return s.wi; })) : undefined; }
  function setMeta(doc, m) { doc.sheets.forEach(function (s, i) { s.wi = m && m[i] ? copy(m[i]) : { scen: [], sum: [] }; }); }
  function cellsOf(text) {   // "B11:B12" or "B3,B7" -> ["B3", "B7"], or null
    var out = [], ok = clean(text).split(/[,;]/).every(function (t) {
      var b = X.boxOf(t.trim());
      if (!b || (b.c2 - b.c1 + 1) * (b.r2 - b.r1 + 1) > 200) { return false; }
      X.boxKeys(b).forEach(function (k) { if (out.indexOf(k) === -1) { out.push(k); } });
      return true;
    });
    return ok && out.length ? out : null;
  }
  function textOf(keys) {   // ["B11", "B12"] -> "B11:B12"
    var a = X.parseRef(keys[0]), z = X.parseRef(keys[keys.length - 1]), box = X.boxText({ c1: Math.min(a.col, z.col), c2: Math.max(a.col, z.col), r1: Math.min(a.row, z.row), r2: Math.max(a.row, z.row) });
    return X.boxKeys(X.boxOf(box)).join() === keys.join() ? box : keys.join(",");
  }
  function label(doc, s, k) {   // the cell's name, or $B$11
    var pre = doc.sheets.length > 1 ? doc.tabs[doc.sheets.indexOf(s)] + "!" : "", r = X.parseRef(k);
    return Object.keys(doc.names || {}).filter(function (n) { var t = String(doc.names[n]); return t === pre + k || t === k; })[0] || "$" + X.numToCol(r.col) + "$" + r.row;
  }
  function find(s, name) { return s.wi.scen.filter(function (x) { return same(x.n, name); })[0] || null; }
  function other(doc, s) {
    var i = doc.sheets.indexOf(s), o = doc.sheets[1 - i];
    return doc.sheets.length < 2 ? doc.fixed : { key: doc.tabs[1 - i].toUpperCase(), name: doc.tabs[1 - i], tab: doc.tabs[i], file: false, live: true, cells: o.cells, fmts: o.fmts };
  }
  function report(doc, s, res) {   // the numbers of a summary, as they are now
    var ins = [], runs = [null].concat(s.wi.scen), sh, rows;
    s.wi.scen.forEach(function (x) { x.by.forEach(function (k) { if (ins.indexOf(k) === -1) { ins.push(k); } }); });
    rows = ins.map(function (k) { return { k: k, lab: label(doc, s, k), out: false, now: "", vals: [], nums: [] }; }).concat(res.map(function (k) { return { k: k, lab: label(doc, s, k), out: true, now: "", vals: [], nums: [] }; }));
    runs.forEach(function (x, n) {
      var c = Object.assign({}, s.cells);
      if (x) { x.by.forEach(function (k, i) { if (x.v[i] === "") { delete c[k]; } else { c[k] = x.v[i]; } }); }
      sh = X.makeSheet(c, doc.names, other(doc, s));
      rows.forEach(function (r) {
        var v = (c[r.k] || "") === "" ? null : sh.value(r.k), t = X.fmtValue(v, s.fmts[r.k], c[r.k] || "");
        if (n) { r.vals.push(t); r.nums.push(X.isErr(v) ? v.code : v); } else { r.now = t; }
      });
    });
    return { res: res, heads: s.wi.scen.map(function (x) { return x.n; }), rows: rows };
  }
  function summary(doc, s, res) {
    var had = {}, n = 1, r = report(doc, s, res);
    s.wi.sum.forEach(function (x) { had[x.t] = true; });
    while (had["Scenario Summary" + (n > 1 ? " " + n : "")]) { n++; }
    r.t = "Scenario Summary" + (n > 1 ? " " + n : "");
    s.wi.sum = [r].concat(s.wi.sum).slice(0, KEEP);
    return r;
  }
  function problem(s, op) {   // why a scenario cannot be saved, or ""
    if (!op.n || !op.n.trim()) { return "Type a name for the scenario."; }
    if (!op.by) { return "Type the changing cells, such as B11:B12."; }
    if (op.by.length > MOST) { return "A scenario can change at most " + MOST + " cells."; }
    var f = op.by.filter(function (k) { return X.isFormula(s.cells[k] || ""); })[0];
    if (f) { return f + " holds a formula. Choose input cells: the cells with typed numbers."; }
    if (find(s, op.n) && !(op.old && same(op.old, op.n))) { return "There is already a scenario called " + op.n.trim() + ". Choose a different name."; }
    return "";
  }
  function apply(doc, s, op) {
    said = "";
    var x, why;
    if (op.gone !== undefined) { x = s.wi.sum[op.gone]; s.wi.sum.splice(op.gone, 1); said = x.t + " is deleted."; return ""; }
    if (op.res) {
      if (!s.wi.scen.length) { return "There are no scenarios on this sheet yet. Add one first."; }
      if (op.res.some(function (k) { return !X.isFormula(s.cells[k] || ""); })) { return "A result cell must hold a formula that uses the changing cells."; }
      said = summary(doc, s, op.res).t + " is ready under the sheet."; return "";
    }
    if (s.prot) { return "The sheet is protected. Unprotect it first."; }
    if (op.dt) { return makeTable(s, op.dt); }
    if (op.clear) { return clear(s, op.clear); }
    if (op.del) { if (!find(s, op.del)) { return "There is no scenario called " + op.del + "."; } s.wi.scen = s.wi.scen.filter(function (y) { return !same(y.n, op.del); }); said = "The scenario " + op.del + " is deleted. The numbers in the sheet did not change."; return ""; }
    if (op.show) {
      x = find(s, op.show);
      if (!x) { return "There is no scenario called " + op.show + "."; }
      why = x.by.filter(function (k) { return fixed(s, k); })[0];
      if (why) { return why + " is part of the task, so it stays as it is."; }
      x.by.forEach(function (k, i) { if (x.v[i] === "") { delete s.cells[k]; } else { s.cells[k] = x.v[i]; } });
      said = "The sheet shows " + x.n + " now. " + textOf(x.by) + " changed.";
      return "";
    }
    if (op.add) {
      why = problem(s, op.add);
      if (why) { return why; }
      if (op.add.v.length !== op.add.by.length) { return "Type one value for each changing cell."; }
      x = { n: op.add.n.trim(), by: op.add.by, v: op.add.v };
      if (op.add.old) { s.wi.scen = s.wi.scen.map(function (y) { return same(y.n, op.add.old) ? x : y; }); } else { s.wi.scen.push(x); }
      said = "The scenario " + x.n + " is saved. The sheet did not change.";
      return "";
    }
    return "";
  }

  /* ---------- 3. Solution lines and checks ---------- */
  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    var m, a, by, b;
    if ((m = /^Scenario summary of (.+)$/i.exec(t))) { a = cellsOf(m[1].replace(/\s/g, "")); return a && { res: a }; }
    if ((m = /^Scenario ([^:]+): ([A-Za-z0-9:, ]+?) = (.*)$/i.exec(t))) { by = cellsOf(m[2].replace(/\s/g, "")); a = m[3].split(/\s*,\s*/); return by && by.length === a.length ? { add: { n: m[1], by: by, v: a, set: true } } : null; }
    if ((m = /^Show scenario (.+)$/i.exec(t))) { return { show: m[1] }; }
    if ((m = /^Delete scenario (.+)$/i.exec(t))) { return { del: m[1] }; }
    if ((m = /^Clear contents ([A-Za-z]{1,3}\d+(?::[A-Za-z]{1,3}\d+)?)$/i.exec(t))) { b = X.boxOf(m[1].toUpperCase()); return b && { clear: X.boxText(b) }; }
    if (/^Data Table /i.test(t)) {
      m = /^Data Table ([A-Za-z]{1,3}\d+:[A-Za-z]{1,3}\d+): (?:row input ([A-Za-z]{1,3}\d+))?(?:, )?(?:column input ([A-Za-z]{1,3}\d+))?$/i.exec(t);
      return m && (m[2] || m[3]) ? { dt: { box: m[1].toUpperCase(), row: clean(m[2]), col: clean(m[3]) } } : null;
    }
    return undefined;
  }
  function applyLine(doc, s, op) {   // a solution line that names a scenario again edits it
    if (op.add && op.add.set && find(s, op.add.n)) { op = { add: Object.assign({}, op.add, { old: op.add.n }) }; }
    return apply(doc, s, op);
  }
  function numbers(list) { return list.map(function (v) { return X.typedValue(v); }); }
  function alike(a, b) { return typeof a === "number" && typeof b === "number" ? Math.abs(a - b) < 1e-6 : a === b; }
  var CHECKS = ["scenario", "scenario_shown", "scenario_gone", "scenario_summary", "data_table"];
  function check(c, s, doc) {
    var x, i, got = "", now, top, b, t, m;
    if (c.type === "data_table") {
      b = X.boxOf(c.cell); t = tableAt(s.cells, X.refKey(b.c1, b.r1));
      if (!t) { x = X.boxKeys(b).filter(function (k) { return isTable(s.cells[k]); })[0]; return { ok: false, got: x ? "The Data Table is not in the right place" : "There is no Data Table in " + c.cell + " yet" }; }
      if (X.boxText(t) !== X.boxText(b)) { return { ok: false, got: "The answers are in " + X.boxText(t) + ", not in " + c.cell }; }
      m = RAW.exec(s.cells[X.refKey(b.c1, b.r1)]);
      if (clean(m[1]) !== c.row) { return { ok: false, got: c.row ? "The row input cell is " + (clean(m[1]) || "empty") + ". Which input is along the top" : "The row input cell must be empty, because the top row has no input values" }; }
      if (clean(m[2]) !== c.col) { return { ok: false, got: c.col ? "The column input cell is " + (clean(m[2]) || "empty") + ". Which input is down the left side" : "The column input cell must be empty" }; }
      return { ok: true, got: "" };
    }
    if (c.type === "scenario_summary") {
      top = s.wi.sum[0]; t = cellsOf(c.cell);
      if (!top) { return { ok: false, got: "There is no summary yet" }; }
      if (top.res.slice().sort().join() !== t.slice().sort().join()) { return { ok: false, got: "The newest summary shows " + top.res.join(", ") + " as the result" }; }
      now = report(doc, s, top.res);
      i = now.heads.join("|") === top.heads.join("|") && now.rows.length === top.rows.length && now.rows.every(function (r, n) { return r.nums.every(function (v, q) { return alike(v, top.rows[n].nums[q]); }); });
      return { ok: i, got: "The newest summary is out of date. Make a new one" };
    }
    x = find(s, c.name);
    if (c.type === "scenario_gone") { return { ok: !x, got: c.name + " is still in the list" }; }
    if (!x) { return { ok: false, got: s.wi.scen.length ? "The Scenario Manager has " + s.wi.scen.map(function (y) { return y.n; }).join(", ") : "The Scenario Manager is empty" }; }
    if (c.type === "scenario_shown") {
      i = x.by.filter(function (k, n) { return !alike(X.typedValue(s.cells[k] || ""), X.typedValue(x.v[n])); })[0];
      return { ok: !i, got: i ? i + " does not show the value of " + x.n + " yet" : "" };
    }
    if (x.by.slice().sort().join() !== cellsOf(c.cell).sort().join()) { return { ok: false, got: x.n + " changes " + textOf(x.by) + ", not " + c.cell }; }
    now = numbers(x.v);
    cellsOf(c.cell).some(function (k, n) { if (!alike(now[x.by.indexOf(k)], c.is[n])) { got = x.n + " has " + (x.v[x.by.indexOf(k)] || "nothing") + " for " + k; } return !!got; });
    return { ok: !got, got: got };
  }

  /* ---------- 4. On the page ----------
     c: what js/excel-course.js lets the advanced file use. h: { on, doc(), sheet(), run(op, said, what) } from js/excel-advanced.js */
  function attach(c, h) {
    var on = h.on, elx = c.elx, tap = c.coarse ? "tap" : "click", out = null, field = null, last = "", picked = "";
    function key() { var a = c.sel(); return X.refKey(a.col, a.row); }
    function ready() { return !c.editing() || c.commit(); }
    function boxNow() { return X.boxText(c.box()); }
    function button(cls, t, fn, lab) { var b = elx("button", cls, t); b.type = "button"; if (lab) { b.setAttribute("aria-label", lab); } b.addEventListener("click", fn); return b; }
    function input(where, lab, value, go, pick) {   // a box with a label. pick: a click on the sheet fills it in
      var l = elx("label", "xl-panel-field"), i = elx("input", "xl-dv-in");
      i.type = "text"; i.maxLength = 60; i.value = value; i.spellcheck = false; i.setAttribute("autocomplete", "off"); i.setAttribute("autocapitalize", pick ? "characters" : "off"); i.setAttribute("autocorrect", "off");
      i.addEventListener("focus", function () { field = pick ? i : null; last = boxNow(); });
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
      l.appendChild(elx("span", null, lab)); l.appendChild(i); where.appendChild(l);
      return i;
    }
    function row() { var r = elx("div", "xl-panel-row"); c.panel().appendChild(r); return r; }
    function note(t) { c.panel().appendChild(elx("p", "xl-ce-note", t)); }
    function wrong(t, i) { c.say(t, true); if (i) { i.focus(); } }
    function live(i) { return !!i && !c.panel().hidden && c.panel().contains(i); }

    // --- Scenario Manager ---
    function manager(quiet) {
      if (!ready()) { return; }
      var s = h.sheet(), list = s.wi.scen, P, set, buttons, info;
      field = null;
      if (!find(s, picked)) { picked = list.length ? list[0].n : ""; }
      c.panelOpen("Scenario Manager", "xl-scbox"); P = c.panel();
      if (list.length) {
        set = elx("fieldset", "xl-panel-set"); set.appendChild(elx("legend", null, "Scenarios"));
        info = elx("p", "xl-ce-note xl-sc-info");
        var tell = function () { info.textContent = "Changing cells: " + textOf(find(s, picked).by); };
        list.forEach(function (x) {
          var l = elx("label", "xl-panel-choice"), i = elx("input"); i.type = "radio"; i.name = "xl-sc-" + (c.root.id || "s"); i.checked = same(x.n, picked);
          i.addEventListener("change", function () { picked = x.n; tell(); });
          l.appendChild(i); l.appendChild(elx("span", null, x.n)); set.appendChild(l);
        });
        P.appendChild(set); P.appendChild(info); tell();
      } else { P.appendChild(elx("p", null, "No scenarios defined. Choose Add to add scenarios.")); }
      buttons = elx("div", "xl-panel-buttons");
      buttons.appendChild(button("quiz-button" + (list.length ? " pdf-secondary" : ""), "Add\u2026", function () { edit(null); }));
      if (list.length) {
        buttons.appendChild(button("quiz-button", "Show", function () { if (h.run({ show: picked }, "", "the numbers are back as they were")) { manager(true); } }));
        buttons.appendChild(button("quiz-button pdf-secondary", "Edit\u2026", function () { edit(find(h.sheet(), picked)); }));
        buttons.appendChild(button("quiz-button pdf-secondary", "Delete", function () { if (h.run({ del: picked }, "", "the scenario is back")) { manager(true); } }));
        buttons.appendChild(button("quiz-button pdf-secondary", "Summary\u2026", ask));
      }
      buttons.appendChild(button("quiz-button pdf-secondary", "Close", function () { c.closePanel(); }));
      P.appendChild(buttons);
      buttons.firstChild.focus({ preventScroll: true });
      if (!quiet) { c.say(list.length ? "Scenario Manager: " + list.length + (list.length === 1 ? " scenario." : " scenarios.") : "There are no scenarios on this sheet yet."); }
    }
    function edit(x) {   // Add Scenario or Edit Scenario
      var s = h.sheet(), had = s.wi.scen[s.wi.scen.length - 1], sel = c.box(), one = sel.c1 === sel.c2 && sel.r1 === sel.r2, r, name, by;
      c.panelOpen(x ? "Edit Scenario" : "Add Scenario", "xl-scbox"); r = row();
      name = input(r, "Scenario name", x ? x.n : "", go, false);
      by = input(r, "Changing cells", x ? textOf(x.by) : had && one ? textOf(had.by) : boxNow(), go, true);
      note("Type the cells, or put the cursor in the box and select them on the sheet. For cells that are not next to each other, type a comma: B3,B7.");
      c.panelButtons("OK", go);
      name.focus({ preventScroll: true });
      c.say("Type a name for the scenario and check the changing cells.");
      function go() {
        var op = { n: name.value, by: cellsOf(by.value), old: x ? x.n : "" }, why = problem(h.sheet(), op);
        if (why) { wrong(why, !op.n.trim() || op.by && !/formula|at most/.test(why) ? name : by); return; }
        values(op, x);
      }
    }
    function values(op, x) {   // Scenario Values: one box for each changing cell
      var s = h.sheet(), d = h.doc(), P, r, list;
      field = null;
      c.panelOpen("Scenario Values: " + op.n.trim(), "xl-scbox"); P = c.panel(); note("Enter values for each of the changing cells."); r = row();
      list = op.by.map(function (k) { var i = x ? x.by.indexOf(k) : -1; return input(r, label(d, s, k), i >= 0 ? x.v[i] : s.cells[k] || "", go, false); });
      c.panelButtons("OK", go);
      list[0].focus({ preventScroll: true }); list[0].select();
      c.say(x ? "The boxes hold the numbers of this scenario. Change them, or keep them." : "The boxes hold the numbers that are in the sheet now. Change them, or keep them.");
      function go() {
        var add = { n: op.n, by: op.by, v: list.map(function (i) { return i.value.trim(); }), old: op.old }, f = list.filter(function (i) { return X.isFormula(i.value.trim()); })[0];
        if (f) { wrong("Type a number here, not a formula.", f); return; }
        if (h.run({ add: add }, "", x ? "the scenario is as it was" : "the scenario is gone")) { picked = add.n.trim(); manager(true); }
      }
    }
    function ask() {   // Scenario Summary
      var s = h.sheet(), d = s.wi.sum[0], r, res;
      c.panelOpen("Scenario Summary", "xl-scbox"); r = row();
      res = input(r, "Result cells", d ? textOf(d.res) : X.isFormula(s.cells[key()] || "") ? key() : "", go, true);
      note("Which formula do you want to compare? Type its cell, or put the cursor in the box and " + tap + " the cell. Excel also has a PivotTable report here.");
      c.panelButtons("OK", go);
      res.focus({ preventScroll: true });
      c.say("Choose the result cells, then " + tap + " OK.");
      function go() {
        var k = cellsOf(res.value);
        if (!k) { wrong("Type the result cells, such as B14.", res); return; }
        if (h.run({ res: k })) { c.closePanel(false); c.focusGrid(); }
      }
    }
    function paintSum() {
      var s = h.sheet();
      out.textContent = ""; out.hidden = !s.wi.sum.length;
      s.wi.sum.forEach(function (x, n) {
        var card = elx("div", "xl-watch xl-sum"), head = elx("div", "xl-watch-head"), wrap = elx("div", "xl-sum-scroll"), t = elx("table", "xl-sum-table"), b = elx("tbody"), tr = elx("tr"), hd = elx("thead"), part = null;
        card.setAttribute("role", "region"); card.setAttribute("aria-label", x.t);
        head.appendChild(elx("strong", null, "New sheet: " + x.t));
        if (!c.cfg.lockAll) { head.appendChild(button("xl-rb xl-rb-adv", "Delete Sheet", function () { h.run({ gone: n }, "", "the summary is back"); }, "Delete Sheet: " + x.t)); }
        ["", "Current Values"].concat(x.heads).forEach(function (w) { var th = elx(w ? "th" : "td", null, w); if (w) { th.scope = "col"; } tr.appendChild(th); });
        hd.appendChild(tr); t.appendChild(hd);
        x.rows.forEach(function (r) {
          if (part !== r.out) { part = r.out; tr = elx("tr", "xl-sum-part"); var p = elx("th", null, r.out ? "Result Cells:" : "Changing Cells:"); p.colSpan = x.heads.length + 2; p.scope = "colgroup"; tr.appendChild(p); b.appendChild(tr); }
          tr = elx("tr", r.out ? "is-out" : ""); var th = elx("th", null, r.lab); th.scope = "row"; tr.appendChild(th);
          [r.now].concat(r.vals).forEach(function (v) { tr.appendChild(elx("td", null, v)); });
          b.appendChild(tr);
        });
        t.appendChild(b); wrap.appendChild(t); wrap.tabIndex = 0; wrap.setAttribute("role", "group"); wrap.setAttribute("aria-label", x.t + ", table"); card.appendChild(head); card.appendChild(wrap); out.appendChild(card);
      });
    }

    // --- Data Table ---
    function openTable() {
      if (!ready()) { return; }
      var b = boxNow(), r, a, z;
      if (c.box().c1 === c.box().c2 || c.box().r1 === c.box().r2) { c.say("Select the whole table first: the formula, the values and the empty cells for the answers.", true); return; }
      c.panelOpen("Data Table for " + b, "xl-gsbox"); r = row();
      a = input(r, "Row input cell", "", go, true); z = input(r, "Column input cell", "", go, true);
      note("Put the cursor in a box and " + tap + " the input cell on the sheet. Leave a box empty if you do not need it.");
      c.panelButtons("OK", go);
      a.focus({ preventScroll: true });
      c.say("Which input cells do the values replace?");
      function one(i) { var t = clean(i.value).trim(), p = X.parseRef(t); return !t ? "" : p && p.col <= c.cfg.cols && p.row <= c.cfg.rows ? t : null; }
      function go() {
        var op = { box: b, row: one(a), col: one(z) };
        if (op.row === null || op.col === null) { wrong("Input cell reference is not valid. Type one cell on this sheet, such as B6.", op.row === null ? a : z); return; }
        if (h.run({ dt: op }, "", "the Data Table is gone")) { c.closePanel(false); var q = X.boxOf(b); c.select(q.c1, q.r1, true); c.focusGrid(); }
      }
    }
    function erase() { if (ready()) { h.run({ clear: boxNow() }, "", "the cells are back as they were"); c.focusGrid(); } }
    function braces() {   // a Data Table shows its formula in curly brackets
      var raw = h.sheet().cells[key()];
      if (!c.editing() && isTable(raw)) { c.bar.value = "{" + raw + "}"; }
    }

    return {
      ribbon: function (group, btn) {
        var g = group("Data > What-If Analysis");
        if (on.scen) { btn(g, "xl-rb-adv", "Scenario Manager\u2026", "What-If Analysis > Scenario Manager: save sets of input values, show them and compare them", function () { manager(); }); }
        if (on.dtable) {
          btn(g, "xl-rb-adv", "Data Table\u2026", "What-If Analysis > Data Table: try many values in one formula", openTable);
          btn(group("Home > Clear"), "xl-rb-adv", "Clear Contents", "Clear Contents: empty the selected cells", erase);
        }
      },
      place: function () { if (on.scen || h.doc().sheets.some(used)) { out = elx("div", "xl-sums"); out.hidden = true; c.root.appendChild(out); } },
      blocks: function (k) { return isTable(h.sheet().cells[k]); }, part: function () { return PART; },
      del: function () { if (!on.dtable || !tablesIn(h.sheet().cells, c.box()).boxes.length) { return false; } erase(); return true; },
      typed: function (raw) { return /^=\s*TABLE\s*\(/i.test(raw) ? "You cannot type TABLE yourself. Use Data > What-If Analysis > Data Table." : ""; },
      refresh: braces,
      onSel: function () { if (!live(field)) { return; } var t = boxNow(); if (t !== last) { last = t; field.value = t; } },
      paint: function () { braces(); if (out) { paintSum(); } },
      help: function () { return (on.scen ? " Scenario Manager: select the input cells, then " + tap + " the button. A summary opens under the sheet." : "") + (on.dtable ? " Data Table: select the formula, the values and the empty cells, then " + tap + " the button." : ""); }
    };
  }

  var api = { use: function (lib) { X = lib; }, start: start, meta: meta, setMeta: setMeta, parseLine: parseLine, apply: applyLine, said: function () { return said; }, checks: CHECKS, check: check, attach: attach,
    options: ["scen", "dtable"], isTable: isTable, answer: answer };
  if (typeof window !== "undefined") { window.ExcelWhatIf = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
