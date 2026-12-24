/* Excel Advanced, Section 7: pivot tables and pivot charts. Only the excel-advanced/ pages load this file, before js/excel-advanced.js, which calls it
   (window.ExcelPivot) when a sheet has "pivot" in its "adv" list, or "pivot" in its "state".

   In Excel the pivot table goes on a new worksheet. Here that new sheet opens under the list, so the learner sees both, with the PivotTable Fields
   pane beside it (under it on a phone). Fields are ticked, dragged, or moved with the small menu on each field.

   A sheet can start with a pivot table: "state": {"pivot": {"from": "A1:D9", "rows": ["Camp"], "cols": ["Week"], "filters": ["Age"],
     "values": ["Sum of Fee"], "only": {"Age": ["5 to 7"]} (the items that a filter shows), "chart": {"type": "column", "title": "Fees"},
     "old": {"D5": "40"} (what cells held when the pivot table was last refreshed, so that it starts out of date)}}.
   Inside: { src: "A1:D9", data (the list as it was at the last refresh, headings first), rows, cols, flt (field names), vals: [{f, fn, nf}],
     hide: {Age: ["8 to 10"]} (the items a filter hides), ch: the pivot chart or null }.

   Solution lines: "Pivot table from A1:D9", "Pivot rows: Camp, Age", "Pivot columns: Week", "Pivot values: Sum of Fee, Average of Fee",
     "Pivot filters: Age" ("none" empties an area), "Show only Age: 5 to 7" ("all" clears the filter), "Refresh the pivot table", "Pivot source A1:D10",
     "Pivot number format: 2 decimals" (or General, Currency), "Pivot chart: Column" (Bar, Line, Pie, none), "Pivot chart title: Fees by camp",
     "Pivot chart horizontal axis title: Camp", "Pivot chart vertical axis title: Fees".
   Checks (the "cell" is not used): pivot_fields ("is": {"rows": ["Camp"], "cols": [], "flt": ["Age"]}; an area left out is not checked), pivot_values
     ("is": ["Average of Fee"], in any order), pivot_shows ("field", "is": the items that show, or "all"), pivot_cell ("at": {"Camp": "Art", "Week":
     "Week 1"}, {} for the grand total, "val": "Sum of Fee", "is": a number), pivot_source ("is": "A1:D10"), pivot_format ("is": "number"), pivot_fresh (the pivot table matches the
     list now), pivot_chart ("kind", "title", "x", "y", "legend", "labels" as in the chart check).

   Excel Expert, Section 7: js/excel-pivot-plus.js adds groups, Show Values As, custom names and calculated fields. PP() is that file, or null in Excel Advanced.

   js/excel-pivot-dash.js adds slicers, a second pivot table, chart styles, expand and collapse, and Show Details. DD() is that file, or null in Excel Advanced.

   Parts: 1. The numbers   2. Changes   3. Solution lines and checks   4. The pivot table on the page */
(function () {
  "use strict";
  var X = null;   // the helpers of js/excel-course.js
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  var FNS = ["Sum", "Count", "Average", "Max", "Min"];
  var AREAS = [["flt", "Filters", 2], ["cols", "Columns", 1], ["rows", "Rows", 3], ["vals", "Values", 3]];   // Excel's order in the pane; the number is this page's limit
  var NFS = [["general", "General"], ["number", "Number (2 decimals)"], ["currency", "Currency"]];
  var CHARTS = [["column", "Column"], ["bar", "Bar"], ["line", "Line"], ["pie", "Pie"]];
  var LISTS = ["sun mon tue wed thu fri sat", "sunday monday tuesday wednesday thursday friday saturday", "jan feb mar apr may jun jul aug sep oct nov dec",
    "january february march april may june july august september october november december"].map(function (t) { return t.split(" "); });   // Excel puts days and months in this order

  function PP() { return (typeof window !== "undefined" ? window.ExcelPivotPlus : typeof globalThis !== "undefined" ? globalThis.ExcelPivotPlus : null) || null; }

  function DD() { return (typeof window !== "undefined" ? window.ExcelPivotDash : typeof globalThis !== "undefined" ? globalThis.ExcelPivotDash : null) || null; }
  function isShut(P, f, k) { return !!DD() && DD().isShut(P, f, k); }

  /* ---------- 1. The numbers ---------- */
  function data(P) { return PP() && (P.grp || P.calc) ? PP().derive(P) : P.data; }   // the list, with the groups and calculated fields of Excel Expert
  function lab(P, f, v) { return PP() && typeof v === "number" && PP().isDate(P, f) ? X.fmtDate(v, false) : label(v); }
  function key(P, f, v) { return lab(P, f, v).toLowerCase(); }
  function val(P, recs, v, path) { return v.as && PP() ? PP().show(P, recs, v, path) : work(P, recs, v); }   // what a cell of the pivot table shows
  function label(v) { return v === null || v === undefined || v === "" ? "(blank)" : X.display(v); }
  function low(v) { return label(v).toLowerCase(); }
  function heads(P) {   // the field names: a repeated heading gets a number, as in Excel
    var seen = {};
    return data(P)[0].map(function (h) { var t = label(h), n = (seen[t.toLowerCase()] = (seen[t.toLowerCase()] || 0) + 1); return n > 1 ? t + n : t; });
  }
  function find(P, name) { var hit = null; heads(P).forEach(function (h) { if (h.toLowerCase() === String(name).trim().toLowerCase()) { hit = h; } }); return hit; }
  function column(P, f) { var i = heads(P).indexOf(f); return data(P).slice(1).map(function (r) { return (r.raw && i < r.raw.length ? r.raw : r)[i]; }); }
  function numeric(P, f) { if (PP() && (PP().calcOf(P, f) || PP().isDate(P, f))) { return !!PP().calcOf(P, f); } var c = column(P, f).filter(function (v) { return v !== null; }); return c.length > 0 && c.every(function (v) { return typeof v === "number"; }); }
  function defFn(P, f) { return numeric(P, f) ? "Sum" : "Count"; }
  function valName(v) { return v.nm || v.fn + " of " + v.f + (v.dup || ""); }
  function cmp(a, b) {   // numbers, then text from A to Z, then (blank); days and months in their own order
    if (a === null || b === null) { return a === b ? 0 : a === null ? 1 : -1; }
    var na = typeof a === "number", nb = typeof b === "number";
    if (na || nb) { return na && nb ? a - b : na ? -1 : 1; }
    var x = low(a), y = low(b), order = 0;
    LISTS.some(function (l) { var i = l.indexOf(x), j = l.indexOf(y); if (i !== -1 && j !== -1) { order = i - j; return true; } return false; });
    return order || x.localeCompare(y, "en", { numeric: false });
  }
  function itemsOf(P, f, recs) {   // the different values of a field, in order: [{k: "art", t: "Art"}]
    var i = heads(P).indexOf(f), seen = {}, out = [];
    recs.forEach(function (r) { var k = key(P, f, r[i]); if (!seen[k]) { seen[k] = true; out.push({ k: k, t: lab(P, f, r[i]), v: r[i] === undefined ? null : r[i] }); } });
    return out.sort(PP() && PP().order(P, f) || function (a, b) { return cmp(a.v, b.v); });
  }
  function shownRecs(P) {
    var h = heads(P);
    return data(P).slice(1).filter(function (r) { return Object.keys(P.hide).every(function (f) { return P.hide[f].indexOf(key(P, f, r[h.indexOf(f)])) === -1; }); });
  }
  function only(P, recs, f, k) { var i = heads(P).indexOf(f); return recs.filter(function (r) { return key(P, f, r[i]) === k; }); }
  function work(P, recs, v) {   // one number, or null when there are no records
    if (!recs.length) { return null; }
    if (PP() && PP().calcOf(P, v.f)) { return PP().calculate(P, recs, PP().calcOf(P, v.f)); }
    var i = heads(P).indexOf(v.f), all = recs.map(function (r) { return (r.raw && i < r.raw.length ? r.raw : r)[i]; }), n = all.filter(function (x) { return typeof x === "number"; }), sum = n.reduce(function (a, b) { return a + b; }, 0);
    if (v.fn === "Count") { return all.filter(function (x) { return x !== null; }).length; }
    if (v.fn === "Average") { return n.length ? sum / n.length : "#DIV/0!"; }
    if (v.fn === "Sum") { return sum; }
    return n.length ? Math[v.fn === "Max" ? "max" : "min"].apply(null, n) : 0;
  }
  function look(x, v) {
    if (typeof x === "number" && PP() && (PP().isPct(v) || v.nf === "percent")) { return X.fmtValue(x, { nf: "percent", dp: 2 }, ""); }
    return x === null ? "" : typeof x === "string" ? x : X.fmtValue(x, v.nf && v.nf !== "general" && v.fn !== "Count" ? { nf: v.nf } : {}, "");
  }

  /* The pivot table as rows of cells, laid out as Excel does it (compact form): from A3, with the Filters above it.
     A cell is null or { t: text, k: "head" | "label" | "num" | "total" | "flt", in: indent, btn: "rows" | "cols" | "flt", f: field, say: words for a screen reader } */
  function step(path, f, k) { var o = Object.assign({}, path); o[f] = k; return o; }
  function layout(P) {
    var out = [], recs = shownRecs(P), vals = P.vals, cols = P.cols[0], items = cols ? itemsOf(P, cols, recs) : [], lines = [], cc = [];
    P.flt.forEach(function (f) { out.push([{ t: f, k: "label" }, { t: filterText(P, f), k: "flt", btn: "flt", f: f }]); });
    out.push([]);
    if (!P.flt.length) { out.push([]); }
    (function walk(some, d, path) {   // path: the item of each field that a row belongs to
      if (d >= P.rows.length) { return; }
      itemsOf(P, P.rows[d], some).forEach(function (it) { var r = only(P, some, P.rows[d], it.k), here = step(path, P.rows[d], it.k); var shut = isShut(P, P.rows[d], it.k); lines.push({ t: it.t, d: d, f: P.rows[d], recs: r, path: here, leaf: d === P.rows.length - 1, k: it.k, shut: shut }); if (!shut) { walk(r, d + 1, here); } });
    }(recs, 0, {}));
    if (P.rows.length) { lines.push({ t: "Grand Total", d: 0, recs: recs, total: true }); } else if (vals.length) { lines.push({ t: cols && vals.length === 1 ? valName(vals[0]) : "", d: 0, recs: recs }); }
    items.forEach(function (it) { (vals.length ? vals : [null]).forEach(function (v, i) { cc.push({ t: i ? "" : it.t, v: v, k: it.k, f: cols }); }); });
    if (cols) { (vals.length ? vals : [null]).forEach(function (v) { cc.push({ t: vals.length > 1 ? "Total " + valName(v) : "Grand Total", v: v, total: true }); }); } else { vals.forEach(function (v) { cc.push({ t: valName(v), v: v }); }); }
    var side = P.rows.length ? { t: "Row Labels", k: "head", btn: "rows" } : cols && vals.length === 1 ? { t: "", k: "head" } : null;
    var deep = cols && vals.length > 1;
    if (cols) {
      out.push([{ t: vals.length === 1 && P.rows.length ? valName(vals[0]) : "", k: "head" }, { t: "Column Labels", k: "head", btn: "cols" }].concat(cc.slice(1).map(function () { return { t: "", k: "head" }; })));
      out.push([deep ? { t: "", k: "head" } : side || { t: "", k: "head" }].concat(cc.map(function (c) { return { t: c.t, k: "head", f: c.t && c.f }; })));
      if (deep) { out.push([side || { t: "", k: "head" }].concat(cc.map(function (c) { return { t: c.total ? "" : valName(c.v), k: "head" }; }))); }
    } else { out.push((P.rows.length ? [side] : []).concat(cc.map(function (c) { return { t: c.t, k: "head" }; }))); }
    lines.forEach(function (ln) {
      var row = P.rows.length || cols ? [{ t: ln.t, k: ln.total ? "total" : "label", f: ln.f, in: ln.d, b: !ln.leaf && P.rows.length > 1, key: ln.k, shut: ln.shut }] : [];
      cc.forEach(function (c) {
        var part = c.total || !cols ? ln.recs : only(P, ln.recs, cols, c.k), path = ln.path || {}, n = c.v ? val(P, part, c.v, c.total || !cols ? path : step(path, cols, c.k)) : null;
        row.push({ t: c.v ? look(n, c.v) : "", k: ln.total ? "total" : "num", n: part.length, v: c.v ? valName(c.v) : "", i: P.vals.indexOf(c.v), at: c.total || !cols ? path : step(path, cols, c.k), b: !ln.leaf && P.rows.length > 1 });
      });
      out.push(row);
    });
    return out;
  }
  function filterText(P, f) {
    var hid = P.hide[f] || [], left;
    if (!hid.length) { return "(All)"; }
    left = itemsOf(P, f, data(P).slice(1)).filter(function (it) { return hid.indexOf(it.k) === -1; });
    return left.length === 1 ? left[0].t : "(Multiple Items)";
  }
  // The pivot chart's numbers: Rows along the axis, a colour for each item in Columns. Grand totals are never drawn
  function chartData(P) {
    var recs = shownRecs(P), cats = [], groups = [], cols = P.cols[0], series = [];
    (function walk(some, d, before, path) {
      if (d >= P.rows.length) { return; }
      itemsOf(P, P.rows[d], some).forEach(function (it) { var r = only(P, some, P.rows[d], it.k), t = before ? before + " " + it.t : it.t, here = step(path, P.rows[d], it.k); if (d === P.rows.length - 1 || isShut(P, P.rows[d], it.k)) { cats.push(t); groups.push({ r: r, path: here }); } else { walk(r, d + 1, t, here); } });
    }(recs, 0, "", {}));
    if (!P.rows.length && P.vals.length) { cats.push("Total"); groups.push({ r: recs, path: {} }); }
    (cols ? itemsOf(P, cols, recs) : [null]).forEach(function (it) {
      P.vals.forEach(function (v) {
        series.push({ name: it ? it.t + (P.vals.length > 1 ? " - " + valName(v) : "") : P.vals.length > 1 ? valName(v) : "Total",
                      vals: groups.map(function (g) { var n = val(P, it ? only(P, g.r, cols, it.k) : g.r, v, it ? step(g.path, cols, it.k) : g.path); return typeof n === "number" ? n : null; }) });
      });
    });
    return { cats: cats, series: series, nums: cats.length > 0 && series.some(function (s) { return s.vals.some(function (n) { return n !== null; }); }) };
  }

  /* ---------- 2. Changes ----------
     read(box, old): the values in the list now, a row of headings first (old: cells with the value they had before). */
  function blank(src, list) { return dated({ src: src, data: list, rows: [], cols: [], flt: [], vals: [], hide: {}, ch: null }, list); }
  function dated(P, list) { if (PP()) { delete P.dt; if ((list.dt || []).length) { var h = heads({ data: list }); P.dt = list.dt.map(function (i) { return h[i]; }); } } return P; }   // list.dt: the columns that hold dates (lister in js/excel-advanced.js)
  function start(o, read) {
    if (!o) { return null; }
    if (o.data) { return copy(o); }
    var P = blank(o.from, read(o.from, o.old));
    P.rows = (o.rows || []).slice(); P.cols = (o.cols || []).slice(); P.flt = (o.filters || []).slice();
    P.vals = (o.values || []).map(function (t) { return readVal(P, t); });
    if (PP()) { PP().uniq(P); }
    Object.keys(o.only || {}).forEach(function (f) { P.hide[f] = hideBut(P, f, o.only[f]); });
    if (o.chart) { P.ch = Object.assign(newChart(P, o.chart.type), o.chart, o.chart.title ? { typed: true } : {}); }
    if (o.then) { var s = { pv: P }; o.then.forEach(function (t) { var why = apply(s, parseLine(t).pv, read); if (why) { throw new Error(t + ": " + why); } }); P = s.pv; }
    return P;
  }
  function readVal(P, t) { var old = PP() && PP().findVal(P, t); if (old) { return copy(old); } var m = /^(Sum|Count|Average|Max|Min) of (.+)$/i.exec(t), f = m && find(P, m[2]); return f ? { f: f, fn: m[1].charAt(0).toUpperCase() + m[1].slice(1).toLowerCase(), nf: "general" } : null; }
  function hideBut(P, f, keep) { var k = keep.map(function (t) { return low(t); }); return itemsOf(P, f, data(P).slice(1)).map(function (it) { return it.k; }).filter(function (x) { return k.indexOf(x) === -1; }); }
  function newChart(P, type) { return { type: type, title: P.cols.length || P.vals.length > 1 ? null : "Total", x: null, y: null, legend: true, labels: false }; }
  function badList(read, src) {   // why Excel cannot make a pivot table from these cells, or ""
    var b = X.boxOf(src);
    if (!b) { return "Type the range of the list, such as A1:D9."; }
    if (b.r2 <= b.r1) { return "Select the whole list: the headings and at least one row under them."; }
    var miss = -1;
    read(src)[0].forEach(function (h, i) { if (miss < 0 && (h === null || h === "")) { miss = i; } });
    return miss < 0 ? "" : "The PivotTable field name is not valid. Every column needs a heading, and " + X.refKey(b.c1 + miss, b.r1) + " is empty.";
  }
  function take(P, read) {   // Refresh: the list is read again. A field whose heading has gone leaves the pivot table
    P.data = read(P.src); dated(P, P.data);
    if (P.grp) { Object.keys(P.grp).forEach(function (f) { if (heads({ data: P.data }).indexOf(f) === -1) { delete P.grp[f]; } }); }
    var h = heads(P), has = function (f) { return h.indexOf(f) !== -1; };
    P.rows = P.rows.filter(has); P.cols = P.cols.filter(has); P.flt = P.flt.filter(has); P.vals = P.vals.filter(function (v) { return has(v.f); });
    tidy(P);
  }
  function tidy(P) { Object.keys(P.hide).forEach(function (f) { if (!P.hide[f].length || P.rows.concat(P.cols, P.flt).indexOf(f) === -1 && (P.kp || []).indexOf(f) === -1) { delete P.hide[f]; } }); }
  // One change to the sheet s. Returns "" or why not
  function apply(s, op, read) { return DD() ? DD().applyAll(applyOne, s, op, read) : applyOne(s, op, read); }
  function applyOne(s, op, read) {
    var P = s.pv, why = "", n, bad;
    if (op.ins) {
      if (P) { return "This page has room for one pivot table. Click Clear All to empty it, or Undo to take it away."; }
      why = badList(read, op.ins);
      if (!why) { s.pv = blank(X.boxText(X.boxOf(op.ins)), read(op.ins)); }
      return why;
    }
    if (!P) { return "Make a pivot table first: click a cell in the list, then PivotTable."; }
    n = copy(P);
    if (op.set) {
      Object.keys(op.set).forEach(function (a) {
        var max = AREAS.filter(function (x) { return x[0] === a; })[0];
        n[a] = op.set[a].map(function (x) { var v = a === "vals" ? (typeof x === "string" ? readVal(n, x) : x) : find(n, x); if (!v) { bad = x; } return v; });
        if (a !== "vals" && PP() && n[a].some(function (f) { return PP().calcOf(n, f); })) { why = "A calculated field can only go in Values."; }
        if (n[a].length > max[2]) { why = max[1] + " has room for " + (max[2] === 1 ? "one field" : max[2] + " fields") + " on this page. Take a field out first."; }
        if (a !== "vals") { ["rows", "cols", "flt"].forEach(function (b) { if (b !== a && !(b in op.set)) { n[b] = n[b].filter(function (f) { return n[a].indexOf(f) === -1; }); } }); }   // a field can be in only one of these three
      });
      if (bad) { return "There is no field called " + bad + "."; }
      if (why) { return why; }
      if (PP()) { PP().uniq(n); }
      tidy(n);
      if (n.ch && !n.ch.typed) { n.ch.title = newChart(n, "column").title; }
    }
    if (op.plus) { why = PP() ? PP().apply(n, op.plus) : "This page does not have that tool."; if (why) { return why; } tidy(n); if (n.ch && !n.ch.typed) { n.ch.title = newChart(n, "column").title; } }
    if (op.only) {
      var f = find(n, op.only.f);
      if (!f || n.rows.concat(n.cols, n.flt).indexOf(f) === -1) { return op.only.f + " is not in Rows, Columns or Filters, so there is nothing to filter."; }
      n.hide[f] = op.only.is === "all" ? [] : hideBut(n, f, op.only.is);
      if (n.hide[f].length >= itemsOf(n, f, data(n).slice(1)).length) { return "Leave at least one item ticked."; }
      tidy(n);
    }
    if (op.refresh) { why = badList(read, n.src); if (why) { return why; } take(n, read); }
    if (op.src) { why = badList(read, op.src); if (why) { return why; } n.src = X.boxText(X.boxOf(op.src)); take(n, read); }
    if (op.clear) { n = Object.assign(blank(n.src, n.data), n.dt ? { dt: n.dt } : {}, n.calc ? { calc: n.calc } : {}, n.grp ? { grp: n.grp } : {}); }
    if (op.nf) { if (!n.vals.length) { return "Put a field in Values first."; } n.vals.forEach(function (v) { v.nf = op.nf; }); }
    if ("ch" in op) {
      if (op.ch === null) { n.ch = null; }
      else if (op.ch.type && !n.ch) { if (!n.vals.length) { return "Put a field in Values first, so that there are numbers to draw."; } n.ch = newChart(n, op.ch.type); }
      else if (!n.ch) { return "Make a pivot chart first."; }
      else { Object.assign(n.ch, op.ch); if (op.ch.type === "pie") { n.ch.x = n.ch.y = null; } if ("title" in op.ch) { n.ch.typed = true; } }
    }
    s.pv = n;
    return "";
  }

  /* ---------- 3. Solution lines and checks ---------- */
  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    var m, list = function (x) { return /^none$/i.test(x.trim()) ? [] : x.split(/\s*,\s*/).map(function (y) { return y.trim(); }).filter(Boolean); }, op;
    if ((m = /^Pivot table from ([A-Za-z]{1,3}\d+:[A-Za-z]{1,3}\d+)$/i.exec(t))) { return { pv: { ins: m[1].toUpperCase() } }; }
    if ((m = /^Pivot (rows|columns|filters|values): (.+)$/i.exec(t))) { op = {}; op[{ rows: "rows", columns: "cols", filters: "flt", values: "vals" }[m[1].toLowerCase()]] = list(m[2]); return { pv: { set: op } }; }
    if ((m = /^Show only ([^:]+): (.+)$/i.exec(t))) { return { pv: { only: { f: m[1], is: /^all$/i.test(m[2]) ? "all" : list(m[2]) } } }; }
    if (/^Refresh the pivot table$/i.test(t)) { return { pv: { refresh: true } }; }
    if ((m = /^Pivot source ([A-Za-z]{1,3}\d+:[A-Za-z]{1,3}\d+)$/i.exec(t))) { return { pv: { src: m[1].toUpperCase() } }; }
    if ((m = /^Pivot number format: (General|2 decimals|Currency)$/i.exec(t))) { return { pv: { nf: { general: "general", "2 decimals": "number", currency: "currency" }[m[1].toLowerCase()] } }; }
    if ((m = /^Pivot chart: (Column|Bar|Line|Pie|none)$/i.exec(t))) { return { pv: { ch: /^none$/i.test(m[1]) ? null : { type: m[1].toLowerCase() } } }; }
    if ((m = /^Pivot chart (title|horizontal axis title|vertical axis title): (.+)$/i.exec(t))) { op = {}; op[{ t: "title", h: "x", v: "y" }[m[1].charAt(0).toLowerCase()]] = m[2]; return { pv: { ch: op } }; }
    op = PP() ? PP().parseLine(t) : undefined;
    if (op) { return op; }
    op = DD() ? DD().parseLine(t, parseLine) : undefined;
    if (op !== undefined) { return op; }
    return /^(Pivot |Show only |Refresh )/i.test(t) ? null : undefined;
  }
  var CHECKS = ["pivot_fields", "pivot_values", "pivot_shows", "pivot_cell", "pivot_source", "pivot_fresh", "pivot_format", "pivot_chart", "pivot_group", "pivot_calc", "pivot_as", "pivot_name", "pivot_slicer", "pivot_open", "pivot_details"];   // from pivot_group: js/excel-pivot-plus.js, from pivot_slicer: js/excel-pivot-dash.js
  function check(c, s, read) {
    var P = s.pv, got = "", names = { rows: "Rows", cols: "Columns", flt: "Filters" };
    var list = function (l) { return l.length ? l.join(", ") : "nothing"; };
    if (!P) { return { ok: false, got: "There is no pivot table yet" }; }
    if (/^pivot_(slicer|open|details)$/.test(c.type)) { return c.table === 2 && !P.two ? { ok: false, got: "There is no second pivot table yet" } : DD().check(c, P); }
    if (c.table === 2) { P = P.two; if (!P) { return { ok: false, got: "There is no second pivot table yet" }; } }
    if (/^pivot_(group|calc|as|name)$/.test(c.type)) { return PP().check(c, P); }
    if (c.type === "pivot_fields") {
      Object.keys(names).some(function (a) { if (c.is[a] && c.is[a].join("|").toLowerCase() !== P[a].join("|").toLowerCase()) { got = names[a] + " holds " + list(P[a]) + " but should hold " + list(c.is[a]); } return !!got; });
      return { ok: !got, got: got };
    }
    if (c.type === "pivot_values") {
      var now = P.vals.map(valName);
      return { ok: now.slice().sort().join("|").toLowerCase() === c.is.slice().sort().join("|").toLowerCase(), got: "Values holds " + list(now) };
    }
    if (c.type === "pivot_shows") {
      var f = find(P, c.field), show = f ? itemsOf(P, f, data(P).slice(1)).filter(function (it) { return (P.hide[f] || []).indexOf(it.k) === -1; }).map(function (it) { return it.t; }) : [];
      if (!f || P.rows.concat(P.cols, P.flt).indexOf(f) === -1) { return { ok: false, got: c.field + " is not in Rows, Columns or Filters yet" }; }
      return { ok: c.is === "all" ? !(P.hide[f] || []).length : show.slice().sort().join("|").toLowerCase() === c.is.slice().sort().join("|").toLowerCase(), got: c.field + " shows " + (show.length === itemsOf(P, f, data(P).slice(1)).length ? "every item" : list(show)) };
    }
    if (c.type === "pivot_cell") {
      var v = P.vals.filter(function (x) { return valName(x).toLowerCase() === c.val.toLowerCase(); })[0] || PP() && PP().findVal(P, c.val), recs = shownRecs(P), path = {}, miss = "", where = Object.keys(c.at).map(function (k) { return c.at[k]; }).join(", ") || "Grand Total";
      if (!v) { return { ok: false, got: c.val + " is not in Values yet" }; }
      Object.keys(c.at).forEach(function (k) { var g = find(P, k); if (!g || P.rows.concat(P.cols).indexOf(g) === -1) { miss = miss || k; } else { path[g] = low(c.at[k]); recs = only(P, recs, g, path[g]); } });
      if (miss) { return { ok: false, got: miss + " is not in Rows or Columns yet" }; }
      var n = val(P, recs, v, path);
      return { ok: typeof n === "number" && Math.abs(n - c.is) < (c.tol || 1e-6), got: where + " shows " + (look(n, v) || "nothing") + " but should show " + c.is };
    }
    if (c.type === "pivot_format") { return { ok: P.vals.length > 0 && P.vals.every(function (x) { return (x.nf || "general") === c.is; }), got: "The number format in Value Field Settings is " + (P.vals.length ? (NFS.filter(function (x) { return x[0] === (P.vals[0].nf || "general"); })[0] || ["", "Percentage"])[1] : "not chosen") }; }
    if (c.type === "pivot_source") { return { ok: P.src === c.is, got: "The pivot table uses " + P.src }; }
    if (c.type === "pivot_fresh") { return { ok: JSON.stringify(P.data) === JSON.stringify(read(P.src)), got: "The pivot table still shows the old numbers" }; }
    if (!P.ch) { return { ok: false, got: "There is no pivot chart yet" }; }
    var ck = X.checkChart(c, P.ch);
    if (ck.ok && ("style" in c || "buttons" in c)) { return DD().check(c, s.pv); }
    return { ok: ck.ok, got: ck.got.charAt(0).toUpperCase() + ck.got.slice(1) };
  }

  /* ---------- 4. The pivot table on the page ----------
     c: as in attach() of js/excel-advanced.js. h: { run(op, said, what), sheet() (the sheet the list is on), region() (the list round the selected cell) } */
  function attach(c, h) {
    var elx = c.elx, lock = c.cfg.lockAll, box = null, main, grid, side, chart, panel, was = "", drag = null, plus = null, nth = h.nth || 1, dash = null, mate = null, active = 1, slicers, deta, listBtn, listOpen = null, adv = c.cfg.adv || [], tap = c.coarse ? "tap" : "click", Tap = c.coarse ? "Tap" : "Click";
    function P() { var p = h.sheet().pv; return nth === 2 ? p && p.two || null : p; }   // nth: 2 for the second pivot table (js/excel-pivot-dash.js)
    function who() { return mate && P() && P().two && active === 2 ? mate.tools : tools; }   // the buttons above the sheet work for the pivot table that was used last
    function roomFor2() { return nth === 1 && !!mate && !!P() && !P().two; }
    function say(t, bad) { c.say(t, bad); }
    function ready() { return !(c.editing() && !c.commit()); }
    function button(cls, text, title, go, id) {
      var b = elx("button", cls, text);
      b.type = "button";
      if (title) { b.title = title; b.setAttribute("aria-label", title); }
      if (id) { b.setAttribute("data-pv", id); }
      b.addEventListener("click", function (e) { e.stopPropagation(); go(b); });
      return b;
    }
    function areaName(a) { return AREAS.filter(function (x) { return x[0] === a; })[0][1]; }
    function areaOf(f) { return ["rows", "cols", "flt"].filter(function (a) { return P()[a].indexOf(f) !== -1; })[0] || ""; }
    function used(f) { return !!areaOf(f) || P().vals.some(function (v) { return v.f === f; }); }

    // --- Buttons above the sheet ---
    function ribbon(group, btn) {
      var g = group("Insert");
      btn(g, "xl-rb-adv", "PivotTable", "Insert > PivotTable: summarise the list round the selected cell", function () { openInsert(); });
      btn(g, "xl-rb-adv", "PivotChart", "PivotTable Analyze > PivotChart: draw the pivot table", function () { who().addChart(); });
      if (dash && adv.indexOf("slicer") !== -1) { btn(g, "xl-rb-adv", "Slicer", "Insert > Slicer: add a box of buttons that filters the pivot table", function () { who().dash.insert(); }); }
      g = group("PivotTable Analyze");
      btn(g, "xl-rb-adv", "Refresh", "Refresh: read the list again (Alt + F5)", function () { who().refresh(); });
      btn(g, "xl-rb-adv", "Change Data Source", "Change Data Source: choose the range of the list again", function () { who().openSource(); });
      btn(g, "xl-rb-adv", "Clear All", "Clear > Clear All: take every field out of the pivot table", function () { who().clear(); });
      if (dash && adv.indexOf("slicer") !== -1) { btn(g, "xl-rb-adv", "Clear Filters", "Clear > Clear Filters: show every item of the pivot table again", function () { who().dash.unfilter(); }); }
      if (dash && adv.indexOf("drill") !== -1) {
        btn(g, "xl-rb-adv", "Expand Field", "Expand Field: show the next level of detail", function () { who().dash.field(true); });
        btn(g, "xl-rb-adv", "Collapse Field", "Collapse Field: hide the detail again", function () { who().dash.field(false); });
        btn(g, "xl-rb-adv", "Show Details", "Show Details: list the rows behind the selected number on a new sheet", function () { who().details(); });
      }
      if (plus) { plus.ribbon(btn, g); }
    }
    function clear() { if (ready()) { h.run({ clear: true }, "The pivot table is empty again. Your list has not changed.", "the pivot table is as it was"); } }
    function none() { if (P()) { return false; } say("Make a pivot table first: " + tap + " a cell in the list, then PivotTable.", true); return true; }
    function rangeBox(title, value, ok, note) {
      c.panelOpen(title, "pv-insbox");
      var lab = elx("label", "xl-panel-field"), inp = elx("input", "xl-dv-in");
      inp.type = "text"; inp.value = value; inp.maxLength = 15; inp.spellcheck = false; inp.setAttribute("autocomplete", "off"); inp.setAttribute("autocapitalize", "characters");
      lab.appendChild(elx("span", null, "Table/Range")); lab.appendChild(inp);
      c.panel().appendChild(lab);
      if (note) { c.panel().appendChild(elx("p", "xl-ce-note", note)); }
      function go() { if (ok(inp.value.replace(/[$\s=]/g, "").toUpperCase())) { c.closePanel(false); } else { inp.focus(); } }
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
      c.panelButtons("OK", go);
      inp.focus(); inp.select();
    }
    function openInsert() {
      if (!ready()) { return; }
      if (P() && !roomFor2()) { say(P().two ? "This page has room for two pivot tables." : "This page has room for one pivot table. " + Tap + " Clear All to empty it, or Undo to take it away.", true); return; }
      var r = h.region();
      if (!r) { say(Tap + " a cell inside the list first.", true); return; }
      rangeBox("PivotTable from table or range", r, function (t) {
        if (!h.run({ ins: t }, "The pivot table is empty. Now choose fields in the PivotTable Fields list.", "the pivot table is gone")) { return false; }
        if (P().two) { active = 2; mate.show(); return true; }
        reveal(box, side.querySelector("input"));
        return true;
      }, P() ? "In Excel, choose Existing Worksheet and click an empty cell beside the first pivot table. On this page, the second pivot table goes under the first one." : "Excel puts the pivot table on a new worksheet. On this page, the new sheet opens under your list.");
      say("Check that the range covers the whole list with its headings, then " + tap + " OK.");
    }
    function openSource() {
      if (!ready() || none()) { return; }
      rangeBox("Change PivotTable Data Source", P().src, function (t) { return h.run({ src: t }, "The pivot table uses " + t + " now.", "the data source is as it was"); }, "Type the range with the headings and every row.");
    }
    function refresh() {
      if (!ready() || none()) { return; }
      var old = JSON.stringify(P().data);
      h.run({ refresh: true }, "", "the pivot table shows the old numbers again");
      say(JSON.stringify(P().data) === old ? "Refreshed. Nothing in " + P().src + " has changed." : "Refreshed. The pivot table shows the numbers that are in " + P().src + " now.");
    }
    function addChart() {
      if (!ready() || none()) { return; }
      if (P().ch) { say("There is a pivot chart already. Change its type under the pivot table."); return; }
      if (h.run({ ch: { type: "column" } }, "A column chart of the pivot table. Change the fields and the chart changes too.", "the pivot chart is gone")) { reveal(chart); }
    }
    function reveal(el, focus) {
      if (focus) { focus.focus({ preventScroll: true }); }
      var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (el.scrollIntoView) { el.scrollIntoView({ block: "nearest", behavior: still ? "auto" : "smooth" }); }
    }

    // --- The tools of Excel Expert (js/excel-pivot-plus.js) ---
    if (PP()) {
      plus = PP().attach({ elx: elx, P: P, run: function (op, said, what) { return h.run(op, said, what); }, say: say, ready: ready, none: none, button: button, openBox: openBox, shutBox: shutBox, choice: choice, tick: tick, reveal: reveal,
        get panel() { return panel; }, tap: tap, Tap: Tap, openFilter: openFilter, openValue: openValue, who: function () { return who().plus; }, more: function (td) { return dash ? dash.menu(td) : []; } });
    }
    if (DD()) {
      dash = DD().attach({ elx: elx, P: P, A: function () { return h.sheet().pv; }, nth: nth, lock: lock, run: function (op, said, what) { return h.run(op, said, what); }, say: say, ready: ready, none: none, button: button, openBox: openBox, tick: tick, reveal: reveal,
        get panel() { return panel; }, tap: tap, Tap: Tap, picked: function () { return plus && plus.picked(); }, sheet: function () { return deta; } });
      if (nth === 1 && (adv.indexOf("slicer") !== -1 || P() && P().two)) {
        mate = attach(c, Object.assign({}, h, { nth: 2, run: function (op, said, what) { return h.run(Object.assign({ t: 2 }, op), said, what); }, use: function () { active = 2; } }));
      }
    }
    var tools = { addChart: addChart, refresh: refresh, openSource: openSource, clear: clear, plus: plus, dash: dash, details: function () { dash.details(grid.querySelector("td.is-sel[data-at]")); } };

    // --- Moving fields ---
    function put(f, from, to, at) {   // from: "" (the field list), an area, or "vals" with its place at. to: an area or "" (take it out)
      if (!ready()) { return; }
      var p = P(), set = {};
      if (from === "vals") { set.vals = p.vals.filter(function (v, i) { return i !== at; }); }
      else if (from) { set[from] = p[from].filter(function (x) { return x !== f; }); }
      if (to === "vals") { set.vals = (set.vals || p.vals).concat([{ f: f, fn: defFn(p, f), nf: "general" }]); }
      else if (to) { var o = areaOf(f); if (o && o !== to) { set[o] = p[o].filter(function (x) { return x !== f; }); } set[to] = p[to].filter(function (x) { return x !== f; }).concat([f]); }
      h.run({ set: set }, to === "vals" ? defFn(p, f) + " of " + f + " is in Values." + (defFn(p, f) === "Count" && column(p, f).some(function (v) { return typeof v === "number"; }) ? " Excel chose Count because there is text in this column." : "") : to ? f + " is in " + areaName(to) + "." : f + " is not in the pivot table now. Your list has not changed.", "the fields are as they were");
    }
    function toggle(f, on) {
      if (on) { put(f, "", numeric(P(), f) ? "vals" : "rows"); return; }
      if (!ready()) { return; }
      var p = P(), set = { vals: p.vals.filter(function (v) { return v.f !== f; }) }, a = areaOf(f);
      if (a) { set[a] = p[a].filter(function (x) { return x !== f; }); }
      h.run({ set: set }, f + " is not in the pivot table now. Your list has not changed.", "the fields are as they were");
    }
    function shift(a, i, by) {
      var l = P()[a].slice(), x = l.splice(i, 1)[0], set = {};
      l.splice(i + by, 0, x); set[a] = l;
      h.run({ set: set }, (a === "vals" ? valName(x) : x) + " moved " + (by < 0 ? "up." : "down."), "the fields are as they were");
    }
    // The small menu on a field: under it, so nothing is hidden on a phone
    function menu(b, items) {
      var open = b.getAttribute("aria-expanded") === "true";
      shutMenus();
      if (open) { return; }
      var ul = elx("ul", "pv-menu");
      items.forEach(function (it) { var li = elx("li"); li.appendChild(button("pv-menu-item", it[0], "", function () { shutMenus(); it[1](); })); ul.appendChild(li); });
      b.setAttribute("aria-expanded", "true");
      b.parentNode.appendChild(ul);
      ul.addEventListener("keydown", function (e) {
        var all = Array.prototype.slice.call(ul.querySelectorAll("button")), k = all.indexOf(document.activeElement);
        if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); shutMenus(); b.focus(); }
        if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); all[(k + (e.key === "ArrowDown" ? 1 : all.length - 1)) % all.length].focus(); }
      });
      ul.querySelector("button").focus({ preventScroll: true });
    }
    function shutMenus() { if (!box) { return; } box.querySelectorAll(".pv-menu").forEach(function (x) { x.remove(); }); side.querySelectorAll("[aria-expanded]").forEach(function (x) { x.setAttribute("aria-expanded", "false"); }); }
    function listMenu(b, f) {
      var here = areaOf(f);
      menu(b, AREAS.filter(function (a) { return a[0] !== here; }).map(function (a) { return ["Add to " + a[1], function () { put(f, "", a[0]); }]; }).concat(here ? [["Filter\u2026", function () { openFilter([f]); }]] : []));
    }
    function chipMenu(b, a, i) {
      var p = P(), f = a === "vals" ? p.vals[i].f : p[a][i], it = [];
      if (a === "vals") { it.push(["Value Field Settings\u2026", function () { openValue(i); }]); } else { it.push(["Filter\u2026", function () { openFilter([f]); }]); }
      if (i > 0) { it.push(["Move Up", function () { shift(a, i, -1); }]); }
      if (i < p[a].length - 1) { it.push(["Move Down", function () { shift(a, i, 1); }]); }
      AREAS.forEach(function (x) { if (x[0] !== a) { it.push(["Move to " + x[1], function () { put(f, a, x[0], i); }]); } });
      it.push(["Remove Field", function () { put(f, a, "", i); }]);
      menu(b, it);
    }

    // --- Boxes inside the pivot table's part of the page: a filter, Value Field Settings, Chart Elements ---
    function openBox(title, okText, ok) {
      panel.textContent = ""; panel.hidden = false;
      panel.appendChild(elx("p", "xl-panel-title", title));
      var body = elx("div"), row = elx("div", "xl-panel-buttons"), a = elx("button", "quiz-button xl-panel-ok", okText), b = elx("button", "quiz-button pdf-secondary", "Cancel");
      a.type = b.type = "button";
      a.addEventListener("click", function () { if (ok() !== false) { shutBox(); } });
      b.addEventListener("click", function () { shutBox(); say("Cancelled. Nothing changed."); });
      panel.appendChild(body); row.appendChild(a); row.appendChild(b); panel.appendChild(row);
      return body;
    }
    function shutBox() { panel.hidden = true; panel.textContent = ""; grid.focus({ preventScroll: true }); }
    function tick(text, on) { var l = elx("label", "xl-panel-choice"), i = elx("input"); i.type = "checkbox"; i.checked = on; l.appendChild(i); l.appendChild(elx("span", null, text)); return { el: l, inp: i }; }
    function choice(text, list, value) {
      var l = elx("label", "xl-panel-field"), s = elx("select", "xl-rsel");
      list.forEach(function (x) { var o = elx("option", null, x[1]); o.value = x[0]; s.appendChild(o); });
      s.value = value; l.appendChild(elx("span", null, text)); l.appendChild(s);
      return { el: l, sel: s };
    }
    function openFilter(fields) {
      if (!ready() || lock) { return; }
      var f = fields[0], ticks, body = openBox("Filter", "OK", function () {
        var keep = ticks.filter(function (x) { return x.inp.checked; }).map(function (x) { return x.t; });
        if (!keep.length) { say("Leave at least one item ticked.", true); return false; }
        h.run({ only: { f: f, is: keep.length === ticks.length ? "all" : keep } }, keep.length === ticks.length ? "The filter on " + f + " is off." : f + " shows only " + keep.join(", ") + ".", "the filter is as it was");
      });
      if (fields.length > 1) { var pick = choice("Select field", fields.map(function (x) { return [x, x]; }), f); body.appendChild(pick.el); pick.sel.addEventListener("change", function () { f = pick.sel.value; draw(); }); }
      var hold = elx("div", "pv-items");
      body.appendChild(hold);
      function draw() {
        hold.textContent = "";
        panel.firstChild.textContent = "Filter: " + f;
        var hid = P().hide[f] || [], all = tick("(Select All)", !hid.length);
        hold.appendChild(all.el);
        ticks = itemsOf(P(), f, data(P()).slice(1)).map(function (it) { var t = tick(it.t, hid.indexOf(it.k) === -1); t.t = it.t; hold.appendChild(t.el); t.inp.addEventListener("change", function () { all.inp.checked = ticks.every(function (x) { return x.inp.checked; }); }); return t; });
        all.inp.addEventListener("change", function () { ticks.forEach(function (x) { x.inp.checked = all.inp.checked; }); });
      }
      draw();
      reveal(panel, hold.querySelector("input"));
    }
    function openValue(i) {
      if (plus) { plus.openValue(i, FNS); return; }
      var v = P().vals[i], fn, nf, body = openBox("Value Field Settings: " + v.f, "OK", function () {
        var l = copy(P().vals); l[i].fn = fn.sel.value; l[i].nf = nf.sel.value;
        h.run({ set: { vals: l } }, "Values shows " + valName(l[i]) + " now.", "the values are as they were");
      });
      fn = choice("Summarize value field by", FNS.map(function (x) { return [x, x]; }), v.fn); nf = choice("Number Format", NFS, v.nf || "general");
      var row = elx("div", "xl-panel-row"); row.appendChild(fn.el); row.appendChild(nf.el); body.appendChild(row);
      reveal(panel, fn.sel);
    }
    function openElements() {
      var ch = P().ch, pie = ch.type === "pie", got = {}, body = openBox("Chart Elements", "OK", function () {
        var n = {};
        ["title", "x", "y"].forEach(function (k) { if (got[k]) { n[k] = got[k].t.inp.checked ? got[k].inp.value.trim() || (k === "title" ? "Chart Title" : "Axis Title") : null; } });
        n.legend = got.legend.t.inp.checked; n.labels = got.labels.t.inp.checked;
        h.run({ ch: n }, "The pivot chart is changed.", "the pivot chart is as it was");
      });
      [["title", "Chart Title"], ["x", "Horizontal axis title"], ["y", "Vertical axis title"]].forEach(function (x) {
        if (pie && x[0] !== "title") { return; }
        var row = elx("div", "xl-ce-row"), t = tick(x[1], !!ch[x[0]]), inp = elx("input", "xl-ce-text");
        inp.type = "text"; inp.maxLength = 60; inp.value = ch[x[0]] || ""; inp.setAttribute("aria-label", x[1] + " text"); inp.setAttribute("autocomplete", "off");
        inp.addEventListener("input", function () { t.inp.checked = inp.value.trim() !== ""; });
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); panel.querySelector(".xl-panel-ok").click(); } });
        row.appendChild(t.el); row.appendChild(inp); body.appendChild(row);
        got[x[0]] = { t: t, inp: inp };
      });
      [["legend", "Legend"], ["labels", "Data Labels"]].forEach(function (x) { var t = tick(x[1], !!ch[x[0]]); body.appendChild(t.el); got[x[0]] = { t: t }; });
      reveal(panel, got.title.inp);
    }

    // --- Drawing ---
    function drawGrid() {
      var p = P(), rows = p.rows.length || p.cols.length || p.flt.length || p.vals.length ? layout(p) : null, tb = elx("table", "xl-grid pv-grid"), wide, tr, first = null;
      grid.textContent = "";
      if (!rows) { grid.appendChild(elx("p", "pv-empty", "PivotTable1. To build a report, choose fields from the PivotTable Fields list.")); return; }
      wide = Math.max(2, Math.max.apply(null, rows.map(function (r) { return r.length; })));
      tr = elx("tr"); tr.appendChild(elx("th", "xl-corner"));
      for (var i = 1; i <= wide; i++) { tr.appendChild(elx("th", "xl-colhead", X.numToCol(i))); }
      tb.appendChild(elx("thead")).appendChild(tr);
      var body = tb.appendChild(elx("tbody"));
      rows.forEach(function (r, y) {
        tr = elx("tr"); tr.appendChild(elx("th", "xl-rowhead", String(y + 1)));
        for (var x = 0; x < wide; x++) {
          var q = r[x], td = elx("td", "xl-cell" + (q ? " pv-" + q.k + (q.b ? " pv-b" : "") + (x && q.k !== "flt" ? " pv-r" : "") : ""));
          if (q) {
            var sp = elx("span", "pv-t", q.t);
            if (q.in) { sp.style.paddingLeft = q.in * 16 + "px"; }
            if (dash && q.f && q.b && q.key !== undefined) {   // the - or + in front of a row with rows under it
              td.setAttribute("data-k", q.key); if (q.shut) { td.setAttribute("data-shut", ""); }
              if (!lock) { (function (cell) { td.appendChild(button("pv-fold", cell.shut ? "+" : "\u2212", (cell.shut ? "Expand " : "Collapse ") + cell.t, function () { dash.fold(cell.f, cell.key, !!cell.shut); }, "o-" + cell.f + cell.key)); }(q)); }
            }
            td.appendChild(sp);
            if (q.btn) { td.classList.add("pv-hasbtn"); }
            if (q.btn && !lock) {
              (function (cell) {
                var fs = cell.btn === "flt" ? [cell.f] : p[cell.btn], on = fs.some(function (f) { return p.hide[f]; });
                td.appendChild(button("pv-fbtn" + (on ? " is-on" : ""), "\u25be", "Filter " + fs.join(" and ") + (on ? " (a filter is on)" : ""), function () { openFilter(fs.slice()); }, "f-" + cell.btn + (cell.f || "")));
              }(q));
            }
            if (q.v && q.t !== "") { td.tabIndex = first ? -1 : 0; first = first || td; td.setAttribute("data-say", X.numToCol(x + 1) + (y + 1) + ": " + q.v + ", " + q.t + ", from " + q.n + (q.n === 1 ? " row" : " rows") + " of your list."); if (plus) { td.setAttribute("data-i", q.i); } if (dash) { td.setAttribute("data-at", JSON.stringify(q.at)); } }
            if (plus && q.f && !q.btn && !lock) {   // a date, number or word that can be picked, to group it
              td.tabIndex = -1; td.setAttribute("data-f", q.f); td.setAttribute("data-say", X.numToCol(x + 1) + (y + 1) + ": " + q.t + ", in the field " + q.f + ".");
              if (plus.picked() === q.f && !body.querySelector(".is-sel") && !tr.querySelector(".is-sel")) { td.classList.add("is-sel"); }
            }
          }
          tr.appendChild(td);
        }
        body.appendChild(tr);
      });
      grid.appendChild(tb);
    }
    // The numbers can be selected, but not changed: typing gives Excel's answer
    function onCell(e) {
      var td = e.target.closest && e.target.closest("td[data-say]");
      if (!td) { return; }
      if (plus && td.hasAttribute("data-f") && e.type !== "keydown") { plus.pick(td.getAttribute("data-f")); }
      if (e.type === "contextmenu") { if (plus && !lock && ready() && plus.context(td)) { e.preventDefault(); e.stopPropagation(); } return; }
      if (e.type === "dblclick" && dash && !lock && td.hasAttribute("data-at")) { dash.details(td); return; }
      if (e.type === "dblclick" && td.hasAttribute("data-f")) { if (dash && !lock && td.hasAttribute("data-k") && !e.target.closest("button")) { dash.fold(td.getAttribute("data-f"), td.getAttribute("data-k"), td.hasAttribute("data-shut")); } return; }
      if (e.type === "click") { td.focus({ preventScroll: true }); return; }
      if (e.type === "focusin") { grid.querySelectorAll(".is-sel").forEach(function (x) { x.classList.remove("is-sel"); x.tabIndex = -1; }); td.classList.add("is-sel"); td.tabIndex = 0; say(td.getAttribute("data-say")); return; }
      if (e.type === "dblclick") { say("In Excel, a double-click on a total opens a new sheet with the rows behind it. " + td.getAttribute("data-say")); return; }
      var by = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key], to = td;
      if (by) {
        e.preventDefault();
        var all = Array.prototype.slice.call(grid.querySelectorAll("tbody tr")), y = all.indexOf(td.parentNode), x = td.cellIndex;
        do { x += by[0]; y += by[1]; to = all[y] && all[y].cells[x]; } while (to && !to.hasAttribute("data-say"));
        if (to) { to.focus(); }
        return;
      }
      if (!e.ctrlKey && !e.metaKey && !e.altKey && (e.key.length === 1 || e.key === "Delete" || e.key === "Backspace" || e.key === "F2")) {
        e.preventDefault();
        say("You cannot change this part of a pivot table. Change the list, then " + tap + " Refresh.", true);
      }
    }
    function drawSide() {
      var p = P();
      side.textContent = "";
      side.appendChild(elx("p", "pv-side-title", "PivotTable Fields"));
      if (!lock) { side.appendChild(elx("p", "pv-side-note", c.coarse ? "Tick a field, or tap its arrow to choose an area." : "Tick a field, or drag it to an area.")); }
      var ul = elx("ul", "pv-fields");
      heads(p).forEach(function (f) {
        var li = elx("li"), l = elx("label"), i = elx("input");
        i.type = "checkbox"; i.checked = used(f); i.disabled = lock; i.setAttribute("data-pv", "t-" + f);
        i.addEventListener("change", function () { toggle(f, i.checked); i.checked = used(f); });
        l.appendChild(i); l.appendChild(elx("span", null, f)); li.appendChild(l);
        if (!lock) { var b = button("pv-more", "\u25be", "Choose an area for " + f, function (x) { listMenu(x, f); }, "m-" + f); b.setAttribute("aria-expanded", "false"); li.appendChild(b); dragged(li, f, "", 0); }
        ul.appendChild(li);
      });
      side.appendChild(ul);
      var areas = elx("div", "pv-areas");
      AREAS.forEach(function (a) {
        var d = elx("div", "pv-area"), l = elx("ul");
        d.setAttribute("data-area", a[0]);
        d.appendChild(elx("p", "pv-area-title", a[1]));
        p[a[0]].forEach(function (x, i) {
          var li = elx("li"), name = a[0] === "vals" ? valName(x) : x;
          if (lock) { li.appendChild(elx("span", "pv-chip", name)); } else {
            var b = button("pv-chip", name + " \u25be", "", function (y) { chipMenu(y, a[0], i); }, "c-" + a[0] + i);
            b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-label", name + " in " + a[1] + ": move, change or remove it");
            li.appendChild(b); dragged(li, a[0] === "vals" ? x.f : x, a[0], i);
          }
          l.appendChild(li);
        });
        d.appendChild(l);
        if (!lock) { drop(d, a[0]); }
        areas.appendChild(d);
      });
      side.appendChild(areas);
    }
    function dragged(el, f, from, i) {
      if (c.coarse) { return; }
      el.draggable = true;
      el.addEventListener("dragstart", function (e) { e.stopPropagation(); shutMenus();   // js/main.js stops every other drag on the site (copy protection)
        drag = { f: f, from: from, i: i }; e.dataTransfer.setData("text/plain", f); e.dataTransfer.effectAllowed = "move"; });
      el.addEventListener("dragend", function () { drag = null; box.querySelectorAll(".is-over").forEach(function (x) { x.classList.remove("is-over"); }); });
    }
    function drop(el, to) {   // to: an area, or "" for the rest of the pane (the field is taken out)
      el.addEventListener("dragover", function (e) { if (drag) { e.preventDefault(); e.stopPropagation(); if (to) { el.classList.add("is-over"); } } });
      el.addEventListener("dragleave", function () { el.classList.remove("is-over"); });
      el.addEventListener("drop", function (e) { if (!drag) { return; } e.preventDefault(); e.stopPropagation(); var d = drag; drag = null; el.classList.remove("is-over"); if (to || d.from) { put(d.f, d.from, to, d.i); } });
    }
    function drawChart() {
      var p = P(), ch = p.ch, d;
      chart.textContent = ""; chart.hidden = !ch;
      if (!ch) { return; }
      if (!lock) {
        var bar = elx("div", "pv-chartbar"), pick = choice("Change Chart Type", CHARTS.concat([["scatter", "X Y (Scatter)"]]), ch.type);
        pick.sel.setAttribute("data-pv", "type");
        pick.sel.addEventListener("change", function () {
          if (pick.sel.value === "scatter") { pick.sel.value = P().ch.type; say("A pivot chart cannot be a scatter, stock or bubble chart. Choose another type.", true); return; }
          h.run({ ch: { type: pick.sel.value } }, "The pivot chart is a " + pick.sel.value + " chart now.", "the pivot chart is as it was");
        });
        bar.appendChild(pick.el);
        bar.appendChild(button("xl-rb", "+ Elements", "Chart Elements: add a title, axis titles, a legend or data labels", function () { openElements(); }, "elements"));
        bar.appendChild(button("xl-rb", "Delete", "Delete the pivot chart. The pivot table stays", function () { h.run({ ch: null }, "The pivot chart is deleted. The pivot table is still here.", "the pivot chart is back"); }, "delete"));
        chart.appendChild(bar);
        var fb = elx("div", "pv-chartfields");
        p.flt.concat(p.rows, p.cols).forEach(function (f) { fb.appendChild(button("pv-chip", f + " \u25be", "Filter the chart by " + f, function () { openFilter([f]); }, "cf-" + f)); });
        if (dash) { chart.appendChild(dash.chartTools(bar, ch)); }
        if (fb.firstChild && ch.fb !== false) { fb.insertBefore(elx("span", null, "Field buttons:"), fb.firstChild); chart.appendChild(fb); }
      }
      d = chartData(p);
      var pic = elx("div", "pv-pic"), c2 = Object.assign({}, ch, { range: "the pivot table" });
      pic.innerHTML = dash ? DD().dress(X.chartSvg(c2, d), ch) : X.chartSvg(c2, d);
      if (dash && ch.style > 1) { pic.classList.add("pv-style-" + ch.style); }
      pic.setAttribute("role", "img"); pic.setAttribute("aria-label", "Pivot chart. " + X.chartWords(c2, d));
      chart.appendChild(pic);
    }
    function place() {
      box = elx("div", "pv"); box.hidden = true;
      box.setAttribute("role", "region"); box.setAttribute("aria-label", "The pivot table");
      main = elx("div", "pv-main"); grid = elx("div", "xl-scroll pv-scroll"); side = elx("div", "pv-side"); panel = elx("div", "xl-panel pv-panel"); chart = elx("div", "pv-chart");
      grid.tabIndex = -1; panel.hidden = true;
      panel.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); shutBox(); say("Cancelled. Nothing changed."); } });
      box.appendChild(elx("p", "pv-title", nth === 2 ? "PivotTable2, on the same sheet" : "New sheet: the pivot table"));
      if (dash) {
        if (nth === 1) { slicers = elx("div", "pv-slicers"); main.appendChild(slicers); }
        if (mate || nth === 2 || adv.indexOf("drill") !== -1) {   // PivotTable Analyze > Field List
          listBtn = button("pv-chip pv-listbtn", "Field List", "Field List: show or hide the PivotTable Fields", function () { listOpen = !listOpen; fields(); }, "list"); main.appendChild(listBtn);
        }
        deta = elx("div", "pv-details");
        box.addEventListener("focusin", used2); box.addEventListener("click", used2, true);
      }
      main.insertBefore(panel, main.firstChild); main.appendChild(grid);
      box.appendChild(main); box.appendChild(side); box.appendChild(chart);   // on a phone the fields stay close to the table
      if (deta) { box.appendChild(deta); }
      ["click", "dblclick", "keydown", "focusin", "contextmenu"].forEach(function (t) { grid.addEventListener(t, onCell); });
      if (!lock) { drop(side, ""); }
      c.root.appendChild(box);
      document.addEventListener("click", function (e) { if (!e.target.closest || !e.target.closest(".pv-menu")) { shutMenus(); } });
      if (mate) { mate.place(); }
      if (nth === 1) { c.root.addEventListener("keydown", function (e) { if (!lock && e.altKey && e.key === "F5") { e.preventDefault(); refresh(); } }); }
    }
    function used2() { if (h.use) { h.use(); } else { active = 1; } }
    function fields() { if (!listBtn) { return; } side.hidden = !listOpen; box.classList.toggle("pv--wide", !listOpen); listBtn.setAttribute("aria-expanded", String(!!listOpen)); }
    function paint() {
      if (!box) { return; }
      if (mate) { mate.paint(); }
      var now = JSON.stringify(P() || null), had;
      if (now === was) { return; }
      was = now;
      had = document.activeElement && box.contains(document.activeElement) ? document.activeElement.getAttribute("data-pv") : null;
      box.hidden = !P();
      panel.hidden = true; panel.textContent = "";
      if (!P()) { return; }
      if (listBtn) {   // the field list starts closed on a dashboard, and open where the learner still has to choose fields
        if (listOpen === null) { var top = h.sheet().pv; listOpen = !(P().vals.length && (top.two && top.two.vals.length || top.sl)); }
        fields();
        if (nth === 1) { box.querySelector(".pv-title").textContent = P().two ? "New sheet: PivotTable1" : "New sheet: the pivot table"; }
      }
      if (slicers) { dash.drawSlicers(slicers); }
      drawGrid(); drawSide(); drawChart();
      if (deta) { dash.drawDetails(deta); }
      if (had) { box.querySelectorAll("[data-pv]").forEach(function (x) { if (x.getAttribute("data-pv") === had) { x.focus({ preventScroll: true }); } }); }
    }
    return {
      ribbon: ribbon, place: place, paint: paint, tools: tools, show: function () { listOpen = true; fields(); reveal(box, side.querySelector("input")); },
      help: function () { return " Pivot table: " + tap + " a cell in the list, then PivotTable. Tick the fields, or use the arrow on a field to move it. After you change the list, " + tap + " Refresh."; }
    };
  }

  var api = { use: function (lib) { X = lib; if (DD()) { DD().use(lib, { heads: heads, find: find, itemsOf: itemsOf, only: only, shownRecs: shownRecs, valName: valName, data: data, key: key, lab: lab }); } if (PP()) { PP().use(lib, { heads: heads, find: find, itemsOf: itemsOf, only: only, shownRecs: shownRecs, work: work, valName: valName, data: data }); } }, start: start, apply: apply, parseLine: parseLine, checks: CHECKS, check: check, layout: layout, chartData: chartData, attach: attach };
  if (typeof window !== "undefined") { window.ExcelPivot = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
