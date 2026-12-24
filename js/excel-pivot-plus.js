/* Expert pivot tools for Excel Expert (Section 7): grouping, Show Values As, custom names and calculated fields. Only the excel-expert/ pages load it, after
   js/excel-pivot.js, which asks for it with PP(). Without this file js/excel-pivot.js works as in Excel Advanced.

   Kept in the pivot table P of js/excel-pivot.js:
     P.dt    the names of the columns that hold dates
     P.grp   {"Date": {units: ["Years", "Quarters", "Months"]}, "Players": {from: 1, to: 12, by: 4}}. The field shows the smallest unit. Each bigger unit is a new
             field, such as "Quarters (Date)", placed before it
     P.calc  [{n: "Profit", x: "Sales-Costs"}]: calculated fields
     P.vals  each value can also have as: {k: a kind from SHOW, base: "Date", item: "(previous)"}, nm: its custom name, dup: 2 (the 2 in "Sum of Sales2")
   Solution lines: "Group Date by Months, Quarters", "Group Players from 1 to 12 by 4", "Ungroup Date", "Calculated field Profit = Sales-Costs" (it also goes in Values),
     "Delete calculated field Profit", "Show Sum of Sales2 as % of Grand Total" (or No Calculation, % of Column Total, % of Row Total, Running Total In Date,
     Difference From Date: (previous), % Difference From Date: Jan), "Pivot value name Sum of Sales2: Share", "Pivot value format Sum of Margin: Percentage" (or General, 2 decimals, Currency).
     "state": {"pivot": {..., "then": [lines]}} does such lines before the sheet starts.
   Checks: pivot_group ("field", "is": ["Months"], {"from": 1, "to": 12, "by": 4} or "none"), pivot_calc ("name", "same": a formula that must give the same answers),
     pivot_as ("val", "is": "% of Grand Total", "base", "item"), pivot_name ("val": "Sum of Sales2", "is": "Share"). pivot_cell reads what the table shows, so 25% is 0.25.

   Different from Excel: dates group by months, quarters and years only, over all the dates. A calculated field can use + - * / ^ and brackets, but no functions.
   Two months without any rows between them do not leave an empty row (Excel does the same until you choose Show items with no data). */
(function () {
  "use strict";
  var X = null, K = null, last = null;
  var UNITS = ["Years", "Quarters", "Months"];   // from big to small
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var SHOW = [["none", "No Calculation"], ["gt", "% of Grand Total"], ["col", "% of Column Total"], ["row", "% of Row Total"], ["run", "Running Total In"], ["diff", "Difference From"], ["pdiff", "% Difference From"]];
  var NFS = [["general", "General"], ["number", "Number (2 decimals)"], ["currency", "Currency"], ["percent", "Percentage"]];
  var CANNOT = "Cannot group that selection. ";
  function same(a, b) { return String(a).trim().toLowerCase() === String(b).trim().toLowerCase(); }
  function word(list, k) { return list.filter(function (x) { return x[0] === k; })[0][1]; }
  function extra(u, f) { return u + " (" + f + ")"; }
  function isDate(P, f) { return (P.dt || []).indexOf(f) !== -1; }
  function calcOf(P, f) { return (P.calc || []).filter(function (c) { return c.n === f; })[0] || null; }
  function rawHeads(P) { return K.heads({ data: P.data }); }

  /* ---------- 1. Grouping ---------- */
  function unitLabel(u, v) { var d = X.ymd(v); return u === "Years" ? String(d.y) : u === "Quarters" ? "Qtr" + (Math.floor((d.m - 1) / 3) + 1) : MON[d.m - 1]; }
  function tidyNum(n) { return Math.round(n * 1e9) / 1e9; }
  function rangeLabel(g, v, whole) {
    if (v < g.from) { return "<" + g.from; }
    var top = tidyNum(g.from + (Math.floor((g.to - g.from) / g.by) + 1) * g.by);
    if (v >= top) { return ">" + top; }
    var a = tidyNum(g.from + Math.floor((v - g.from) / g.by + 1e-9) * g.by);
    return a + "-" + tidyNum(a + g.by - (whole ? 1 : 0));   // whole numbers: 1-5, 6-10. Others: 0-2.5, 2.5-5
  }
  // The list with its groups and calculated fields: each row keeps the values of the list in .raw
  function derive(P) {
    var key = JSON.stringify([P.grp || 0, P.calc || 0]);
    if (last && last.data === P.data && last.key === key) { return last.out; }
    var h = rawHeads(P), more = [], out;
    Object.keys(P.grp || {}).forEach(function (f) { var g = P.grp[f], i = h.indexOf(f); if (g.units) { g.units.slice(0, -1).forEach(function (u) { more.push({ name: extra(u, f), i: i, u: u }); }); } });
    out = P.data.map(function (r, y) {
      if (!y) { return h.concat(more.map(function (m) { return m.name; }), (P.calc || []).map(function (c) { return c.n; })); }
      var n = r.map(function (v, i) {
        var g = (P.grp || {})[h[i]];
        if (!g || typeof v !== "number") { return v; }
        return g.units ? unitLabel(g.units[g.units.length - 1], v) : rangeLabel(g, v, g.whole);
      }).concat(more.map(function (m) { return typeof r[m.i] === "number" ? unitLabel(m.u, r[m.i]) : r[m.i]; }), (P.calc || []).map(function () { return null; }));
      n.raw = r;
      return n;
    });
    last = { data: P.data, key: key, out: out };
    return out;
  }
  // How the items of a grouped number field are sorted, or null
  function order(P, f) {
    var g = (P.grp || {})[f];
    if (!g || g.units) { return null; }
    function rank(t) { return typeof t !== "string" ? Infinity : t.charAt(0) === "<" ? -Infinity : t.charAt(0) === ">" ? 1e300 : parseFloat(t); }
    return function (a, b) { var x = rank(a.v), y = rank(b.v); return x === y ? 0 : x - y; };
  }
  function dropGroup(P, f) {   // the bigger units leave the pivot table too
    var g = (P.grp || {})[f];
    if (!g) { return; }
    var gone = (g.units || []).slice(0, -1).map(function (u) { return extra(u, f); });
    ["rows", "cols", "flt"].forEach(function (a) { P[a] = P[a].filter(function (x) { return gone.indexOf(x) === -1; }); });
    P.vals = P.vals.filter(function (v) { return gone.indexOf(v.f) === -1; });
    gone.concat([f]).forEach(function (x) { delete P.hide[x]; });
    delete P.grp[f];
    if (!Object.keys(P.grp).length) { delete P.grp; }
  }
  function owner(P, f) {   // the field of the list that a group field comes from: "Quarters (Date)" -> "Date"
    var hit = null;
    Object.keys(P.grp || {}).forEach(function (b) { if (b === f || (P.grp[b].units || []).some(function (u) { return extra(u, b) === f; })) { hit = b; } });
    return hit || f;
  }
  function kindOf(P, f) {   // "date", "number" or why the field cannot be grouped
    var i = rawHeads(P).indexOf(f), col = P.data.slice(1).map(function (r) { return r[i]; }), date = isDate(P, f);
    if (i < 0 || calcOf(P, f)) { return CANNOT + "Pick a date or a number in the pivot table."; }
    if (col.some(function (v) { return typeof v === "string" && v !== ""; })) { return CANNOT + (col.some(function (v) { return typeof v === "number"; }) ? "One of the " + (date ? "dates" : "numbers") + " in the " + f + " column is text. Fix it in the list, then refresh." : f + " holds text, not dates or numbers."); }
    return col.some(function (v) { return typeof v === "number"; }) ? (date ? "date" : "number") : CANNOT + "The " + f + " column is empty.";
  }
  function group(P, op) {
    var f = owner(P, K.find(P, op.f) || op.f), kind = kindOf(P, f), area, i;
    if (kind !== "date" && kind !== "number") { return kind; }
    area = ["rows", "cols"].filter(function (a) { return P[a].indexOf(f) !== -1; })[0];
    if (!area) { return "Put " + f + " in Rows or Columns first."; }
    if (kind === "date") {
      var units = UNITS.filter(function (u) { return (op.units || []).some(function (x) { return same(x, u); }); });
      if (!units.length) { return "Choose at least one of Months, Quarters and Years."; }
      dropGroup(P, f);
      if (P[area].length + units.length - 1 > (area === "rows" ? 3 : 1)) { return area === "rows" ? "Rows has room for 3 fields on this page." : "Columns has room for one field on this page. Choose one unit, or move " + f + " to Rows."; }
      P.grp = P.grp || {}; P.grp[f] = { units: units };
      i = P[area].indexOf(f);
      Array.prototype.splice.apply(P[area], [i, 0].concat(units.slice(0, -1).map(function (u) { return extra(u, f); })));
      return "";
    }
    if (op.units) { return f + " holds numbers, so type the size of the groups."; }
    var from = +op.from, to = +op.to, by = +op.by, col = rawHeads(P).indexOf(f), whole;
    if ([op.from, op.to, op.by].some(function (x) { return x === "" || x === null || x === undefined; }) || isNaN(from) || isNaN(to) || isNaN(by)) { return "Type a number in each box."; }
    if (by <= 0) { return "By must be bigger than 0."; }
    if (to < from) { return "Ending at must not be smaller than Starting at."; }
    if ((to - from) / by > 200) { return "That makes too many groups. Use a bigger number for By."; }
    whole = [from, by].concat(P.data.slice(1).map(function (r) { return r[col]; })).every(function (n) { return typeof n !== "number" || Math.floor(n) === n; });
    dropGroup(P, f);
    P.grp = P.grp || {}; P.grp[f] = { from: from, to: to, by: by, whole: whole };
    return "";
  }

  /* ---------- 2. Calculated fields ---------- */
  // Reads a field formula. Gives { run(sumOf) } or { bad: why }
  function read(P, text, self) {
    var names = K.heads(P).filter(function (n) { return n !== self; }), t = String(text).trim().replace(/^=/, ""), at = 0, uses = [];
    function fail(why) { throw { why: why }; }
    function skip() { while (/\s/.test(t.charAt(at))) { at++; } }
    function peek() { skip(); return t.charAt(at); }
    function atom() {
      var c = peek(), m, rest = t.slice(at), name;
      if (c === "") { fail("The formula is not finished."); }
      if (c === "(") { at++; var v = sum(); if (peek() !== ")") { fail("A closing bracket is missing."); } at++; return v; }
      if (c === "-") { at++; var n = power(); return function (s) { return -n(s); }; }
      if (c === "+") { at++; return power(); }
      if ((m = /^\d+(\.\d+)?%?|^\.\d+%?/.exec(rest))) { at += m[0].length; var num = parseFloat(m[0]) / (/%$/.test(m[0]) ? 100 : 1); return function () { return num; }; }
      if (c === "'") { m = /^'([^']+)'/.exec(rest); if (!m) { fail("A single quote is missing after the field name."); } at += m[0].length; name = m[1]; }
      else {
        m = /^[A-Za-z_][A-Za-z0-9_.]*/.exec(rest);
        if (!m) { fail("Excel cannot read \u201c" + c + "\u201d here."); }
        name = m[0]; at += name.length;
        if (peek() === "(") { fail("On this page, a field formula can use + - * / and brackets, but no functions."); }
      }
      var hit = names.filter(function (x) { return same(x, name); })[0];
      if (!hit) {
        if (/^\$?[A-Za-z]{1,3}\$?\d+$/.test(name)) { fail("You cannot use cell references such as " + name.toUpperCase() + " in a calculated field. Use field names."); }
        var long = names.filter(function (x) { return / /.test(x) && x.toLowerCase().indexOf(name.toLowerCase() + " ") === 0; })[0];
        fail(long ? "Put single quotes around a field name that has a space: '" + long + "'." : "There is no field called " + name + ".");
      }
      if (/[^A-Za-z0-9_.]/.test(hit) && c !== "'") { fail("Put single quotes around this field name: '" + hit + "'."); }
      uses.push(hit);
      return function (s) { return s(hit); };
    }
    function chain(next, ops) {
      var a = next();
      while (ops[peek()]) { (function (l, op, r) { a = function (s) { return op(l(s), r(s)); }; }(a, ops[t.charAt(at++)], next())); }
      return a;
    }
    function power() { return chain(atom, { "^": Math.pow }); }
    function times() { return chain(power, { "*": function (a, b) { return a * b; }, "/": function (a, b) { if (b === 0) { throw { div: true }; } return a / b; } }); }
    function sum() { return chain(times, { "+": function (a, b) { return a + b; }, "-": function (a, b) { return a - b; } }); }
    try { var f = sum(); if (peek() !== "") { fail("Excel cannot read \u201c" + t.slice(at) + "\u201d at the end of the formula."); } return { run: f, uses: uses }; }
    catch (e) { if (e.why) { return { bad: e.why }; } throw e; }
  }
  // The answer for some rows: every field is added up first, and then the formula works with the totals
  function calculate(P, recs, c) {
    var h = K.heads(P);
    function total(f) {
      var other = calcOf(P, f), i = h.indexOf(f);
      if (other) { return read(P, other.x, other.n).run(total); }
      return recs.reduce(function (a, r) { var v = (r.raw || r)[i]; return a + (typeof v === "number" ? v : 0); }, 0);
    }
    try { return read(P, c.x, c.n).run(total); } catch (e) { if (e.div) { return "#DIV/0!"; } throw e; }
  }
  function loops(P, name, x) {   // a field that uses itself, also through another calculated field
    return read(P, x, name).uses.some(function (u) { var c = calcOf(P, u); return !!c && (c.n === name || new RegExp("(^|[^A-Za-z0-9_.])'?" + name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "'?([^A-Za-z0-9_.]|$)", "i").test(c.x) || loops(P, name, c.x)); });
  }
  function setCalc(P, name, text) {
    name = String(name).trim();
    var old = (P.calc || []).filter(function (c) { return same(c.n, name); })[0], r;
    if (!name) { return "Type a name for the field."; }
    if (!/^[A-Za-z][A-Za-z0-9 _]*$/.test(name)) { return "Use letters, numbers and spaces in the name, and start with a letter."; }
    if (!old && K.find(P, name)) { return "There is a field called " + K.find(P, name) + " already. Choose another name."; }
    if (!String(text).replace(/[=\s]/g, "")) { return "Type a formula."; }
    r = read(P, text, old ? old.n : name);
    if (r.bad) { return r.bad; }
    if (old && loops(P, old.n, text)) { return "A calculated field cannot use itself."; }
    text = String(text).trim().replace(/^=\s*/, "");
    if (old) { old.x = text; } else { P.calc = (P.calc || []).concat([{ n: name, x: text }]); }
    name = old ? old.n : name;
    if (!P.vals.some(function (v) { return v.f === name; })) {
      if (P.vals.length >= 3) { P.calc = P.calc.filter(function (c) { return c.n !== name; }); return "Values has room for 3 fields on this page. Take a field out first."; }
      P.vals.push({ f: name, fn: "Sum", nf: "general" });
    }
    return "";
  }

  /* ---------- 3. Show Values As ---------- */
  function onPath(P, recs, path, use) { return Object.keys(path).filter(use).reduce(function (r, f) { return K.only(P, r, f, path[f]); }, recs); }
  // recs: the rows behind this cell. path: the item of each field that the cell belongs to, such as {Date: "jan", Item: "ankle"}
  function show(P, recs, v, path) {
    var a = v.as, x = K.work(P, recs, v), all = K.shownRecs(P), col = P.cols[0], d, items, at, rest;
    if (typeof x !== "number") { return x; }
    if (a.k === "gt" || a.k === "col" || a.k === "row") {
      d = K.work(P, onPath(P, all, path, function (f) { return a.k === "col" ? f === col : a.k === "row" ? f !== col : false; }), v);
      return typeof d !== "number" ? d : d ? x / d : "#DIV/0!";
    }
    if (P.rows.concat(P.cols).indexOf(a.base) === -1) { return "#N/A"; }   // the base field has left the pivot table
    if (!(a.base in path)) { return null; }   // Excel leaves the totals empty
    items = K.itemsOf(P, a.base, all).map(function (i) { return i.k; });
    at = items.indexOf(path[a.base]);
    rest = onPath(P, all, path, function (f) { return f !== a.base; });
    function of(k) { var n = K.work(P, K.only(P, rest, a.base, k), v); return n === null ? 0 : n; }
    if (a.k === "run") { return items.slice(0, at + 1).reduce(function (s, k) { var n = of(k); return typeof s !== "number" ? s : typeof n !== "number" ? n : s + n; }, 0); }
    var i = a.item === "(previous)" ? at - 1 : a.item === "(next)" ? at + 1 : items.indexOf(String(a.item).toLowerCase());
    if (i === at || a.item === "(previous)" && i < 0 || a.item === "(next)" && i >= items.length) { return null; }
    if (i < 0) { return "#N/A"; }
    d = of(items[i]);
    if (typeof d !== "number") { return d; }
    return a.k === "diff" ? x - d : d ? (x - d) / d : "#NULL!";
  }
  function isPct(v) { return !!v.as && ["gt", "col", "row", "pdiff"].indexOf(v.as.k) !== -1; }
  function findVal(P, t) { return P.vals.filter(function (v) { return same(K.valName(v), t); })[0] || P.vals.filter(function (v) { return same(plain(v), t); })[0] || null; }
  function plain(v) { return v.fn + " of " + v.f + (v.dup || ""); }   // the name that Excel gives
  function uniq(P) {   // the same field twice: Sum of Sales and Sum of Sales2
    var seen = {};
    P.vals.forEach(function (v) { while (seen[plain(v).toLowerCase()]) { v.dup = (v.dup || 1) + 1; } seen[plain(v).toLowerCase()] = true; });
  }
  function rename(P, v, t) {
    t = String(t).trim();
    if (!t || t === plain(v)) { delete v.nm; return ""; }
    if (K.find(P, t)) { return "PivotTable field name already exists. Choose a name that is not a field name."; }
    if (P.vals.some(function (o) { return o !== v && same(K.valName(o), t); })) { return "Another value is called " + t + " already."; }
    v.nm = t;
    return "";
  }
  function setAs(P, v, as) {
    if (!as || as.k === "none") { delete v.as; return ""; }
    var a = { k: as.k }, f;
    if (/^(run|diff|pdiff)$/.test(as.k)) {
      f = K.find(P, as.base);
      if (!f || P.rows.concat(P.cols).indexOf(f) === -1) { return "The base field must be in Rows or Columns."; }
      a.base = f;
      if (as.k !== "run") {
        a.item = as.item || "(previous)";
        if (!/^\((previous|next)\)$/.test(a.item) && !K.itemsOf(P, f, K.data(P).slice(1)).some(function (i) { return same(i.t, a.item); })) { return "There is no item called " + a.item + " in " + f + "."; }
      }
    }
    v.as = a;
    return "";
  }

  /* ---------- 4. Changes, solution lines and checks ---------- */
  function apply(P, op) {   // P is a copy, so a change with a mistake leaves nothing behind
    var v, f, why;
    if (op.group) { return group(P, op.group); }
    if (op.ungroup) { f = owner(P, K.find(P, op.ungroup) || op.ungroup); if (!(P.grp || {})[f]) { return f + " is not grouped."; } dropGroup(P, f); return ""; }
    if (op.calc) { return setCalc(P, op.calc.n, op.calc.x); }
    if (op.uncalc) {
      f = K.find(P, op.uncalc);
      if (!f || !calcOf(P, f)) { return "There is no calculated field called " + op.uncalc + "."; }
      if (P.calc.some(function (c) { return c.n !== f && read(P, c.x, c.n).uses.indexOf(f) !== -1; })) { return "Another calculated field uses " + f + ". Delete that one first."; }
      P.calc = P.calc.filter(function (c) { return c.n !== f; }); P.vals = P.vals.filter(function (x) { return x.f !== f; });
      if (!P.calc.length) { delete P.calc; }
      return "";
    }
    v = "i" in op ? P.vals[op.i] : findVal(P, op.val);
    if (!v) { return op.val + " is not in Values yet."; }
    if (op.fn && op.fn !== v.fn) { v.fn = op.fn; delete v.dup; uniq(P); }
    if ("as" in op) { why = setAs(P, v, op.as); if (why) { return why; } }
    if (op.nf) { v.nf = op.nf; }
    return "nm" in op ? rename(P, v, op.nm) : "";
  }
  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    var m, k;
    if ((m = /^Group (.+) from (-?[\d.]+) to (-?[\d.]+) by ([\d.]+)$/i.exec(t))) { return { pv: { plus: { group: { f: m[1], from: +m[2], to: +m[3], by: +m[4] } } } }; }
    if ((m = /^Group (.+) by ((?:Months|Quarters|Years)(?:, (?:Months|Quarters|Years))*)$/i.exec(t))) { return { pv: { plus: { group: { f: m[1], units: m[2].split(", ") } } } }; }
    if ((m = /^Ungroup (?!rows)([^:]+)$/i.exec(t)) && !/^\d/.test(m[1])) { return { pv: { plus: { ungroup: m[1] } } }; }
    if ((m = /^Calculated field ([^=]+?) = (.+)$/i.exec(t))) { return { pv: { plus: { calc: { n: m[1], x: m[2] } } } }; }
    if ((m = /^Delete calculated field (.+)$/i.exec(t))) { return { pv: { plus: { uncalc: m[1] } } }; }
    if ((m = /^Pivot value name ([^:]+): (.+)$/i.exec(t))) { return { pv: { plus: { val: m[1], nm: m[2] } } }; }
    if ((m = /^Pivot value format ([^:]+): (General|2 decimals|Currency|Percentage)$/i.exec(t))) { return { pv: { plus: { val: m[1], nf: { general: "general", "2 decimals": "number", currency: "currency", percentage: "percent" }[m[2].toLowerCase()] } } }; }
    if ((m = /^Show (.+) as (No Calculation|% of Grand Total|% of Column Total|% of Row Total)$/i.exec(t))) { k = SHOW.filter(function (s) { return same(s[1], m[2]); })[0][0]; return { pv: { plus: { val: m[1], as: { k: k } } } }; }
    if ((m = /^Show (.+) as Running Total In (.+)$/i.exec(t))) { return { pv: { plus: { val: m[1], as: { k: "run", base: m[2] } } } }; }
    if ((m = /^Show (.+) as (% )?Difference From ([^:]+): (.+)$/i.exec(t))) { return { pv: { plus: { val: m[1], as: { k: m[2] ? "pdiff" : "diff", base: m[3], item: m[4] } } } }; }
    return undefined;
  }
  function check(c, P) {
    var f, g, v, a, got, ok;
    if (c.type === "pivot_group") {
      f = K.find(P, c.field); g = (P.grp || {})[f];
      got = !g ? c.field + " is not grouped" : g.units ? c.field + " is grouped by " + g.units.slice().reverse().join(" and ") : c.field + " is grouped from " + g.from + " to " + g.to + " by " + g.by;
      if (c.is === "none") { return { ok: !g, got: got }; }
      if (!g) { return { ok: false, got: got + " yet" }; }
      return { ok: Array.isArray(c.is) ? !!g.units && g.units.slice().sort().join() === c.is.slice().sort().join() : !g.units && g.from === c.is.from && g.to === c.is.to && g.by === c.is.by, got: got };
    }
    if (c.type === "pivot_calc") {
      v = (P.calc || []).filter(function (x) { return same(x.n, c.name); })[0];
      if (!v) { return { ok: false, got: "There is no calculated field called " + c.name + " yet" }; }
      g = K.data(P).slice(1); f = { n: v.n, x: c.same };
      ok = [g].concat(g.map(function (r) { return [r]; }), g.map(function (r, i) { return g.slice(0, i + 1); })).every(function (r) { var x = calculate(P, r, v), y = calculate(P, r, f); return x === y || Math.abs(x - y) < 1e-9; });
      return { ok: ok, got: v.n + " is =" + v.x };
    }
    v = findVal(P, c.val);
    if (!v) { return { ok: false, got: c.val + " is not in Values yet" }; }
    if (c.type === "pivot_name") { return { ok: same(K.valName(v), c.is), got: "The name is " + K.valName(v) }; }
    a = v.as || { k: "none" };
    got = K.valName(v) + " shows " + (a.k === "none" ? "the numbers with no calculation" : word(SHOW, a.k) + (a.base ? " " + a.base + (a.item ? ", " + a.item : "") : ""));
    return { ok: word(SHOW, a.k) === c.is && (!c.base || same(a.base, c.base)) && (!c.item || same(a.item, c.item)), got: got };
  }

  /* ---------- 5. On the page. k: the tools of attach() in js/excel-pivot.js ---------- */
  function attach(k) {
    var elx = k.elx, picked = null;
    function run(op, said, what) { return k.run({ plus: op }, said, what); }
    function input(text, value, max) {
      var l = elx("label", "xl-panel-field"), i = elx("input", "xl-dv-in");
      i.type = "text"; i.value = value; i.maxLength = max || 20; i.spellcheck = false; i.setAttribute("autocomplete", "off"); i.setAttribute("autocapitalize", "off");
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); k.panel.querySelector(".xl-panel-ok").click(); } });
      l.appendChild(elx("span", null, text)); l.appendChild(i);
      return { el: l, inp: i };
    }
    function row() { var r = elx("div", "xl-panel-row"); Array.prototype.forEach.call(arguments, function (x) { r.appendChild(x.el); }); return r; }
    function ribbon(btn, g) {
      btn(g, "xl-rb-adv", "Group Selection", "Group Selection: put dates or numbers into bigger groups", function () { who().openGroup(); });
      btn(g, "xl-rb-adv", "Ungroup", "Ungroup: show the separate dates or numbers again", function () { who().ungroup(); });
      btn(g, "xl-rb-adv", "Calculated Field\u2026", "Fields, Items, & Sets > Calculated Field: make a new field with a formula", function () { who().openCalc(); });
    }
    function who() { return k.who && k.who() || me; }   // with two pivot tables: the one that was used last
    function field() {   // the field of the date or number that was clicked last
      var P = k.P();
      if (picked && P.rows.concat(P.cols).indexOf(picked) !== -1) { return picked; }
      k.say(k.Tap + " a date or a number in the pivot table first.", true);
      return null;
    }
    function openGroup() {
      if (!k.ready() || k.none()) { return; }
      var P = k.P(), f = field(), kind, g, body, got;
      if (!f) { return; }
      f = owner(P, f); kind = kindOf(P, f); g = (P.grp || {})[f];
      if (kind !== "date" && kind !== "number") { k.say(kind, true); return; }
      if (kind === "date") {
        body = k.openBox("Grouping: " + f, "OK", function () {
          var units = got.filter(function (x) { return x.inp.checked; }).map(function (x) { return x.u; });
          return run({ group: { f: f, units: units } }, f + " is grouped by " + units.join(" and ").toLowerCase() + ".", "the dates are as they were");
        });
        body.appendChild(elx("p", "xl-ce-note", "By (you can choose more than one):"));
        got = UNITS.slice().reverse().map(function (u) { var t = k.tick(u, g ? g.units.indexOf(u) !== -1 : u === "Months"); t.u = u; body.appendChild(t.el); return t; });
        k.reveal(k.panel, got[0].inp);
        return;
      }
      var i = rawHeads(P).indexOf(f), nums = P.data.slice(1).map(function (r) { return r[i]; }).filter(function (n) { return typeof n === "number"; });
      body = k.openBox("Grouping: " + f, "OK", function () {
        var n = got.map(function (x) { return x.inp.value.trim().replace(",", "."); });
        return run({ group: { f: f, from: n[0], to: n[1], by: n[2] } }, f + " is grouped by " + n[2] + ".", "the numbers are as they were");
      });
      got = [input("Starting at", String(g ? g.from : Math.min.apply(null, nums)), 10), input("Ending at", String(g ? g.to : Math.max.apply(null, nums)), 10), input("By", String(g ? g.by : 10), 10)];
      got.forEach(function (x) { x.inp.inputMode = "decimal"; });
      body.appendChild(row.apply(null, got));
      k.reveal(k.panel, got[0].inp); got[0].inp.select();
    }
    function ungroup() {
      if (!k.ready() || k.none()) { return; }
      var f = field();
      if (f) { f = owner(k.P(), f); run({ ungroup: f }, f + " shows every item again.", "the groups are back"); }
    }
    function openCalc(name) {
      if (!k.ready() || k.none()) { return; }
      var P = k.P(), mine = P.calc || [], now = mine.filter(function (c) { return c.n === name; })[0] || null, pick, nm, fx;
      var body = k.openBox("Insert Calculated Field", "OK", function () {
        var n = nm.inp.value.trim();
        return run({ calc: { n: n, x: fx.inp.value } }, n + " is in Values now. It works with the totals of each field.", "the calculated field is as it was");
      });
      if (mine.length) {
        pick = k.choice("Field", [["", "(new field)"]].concat(mine.map(function (c) { return [c.n, c.n]; })), now ? now.n : "");
        pick.sel.addEventListener("change", function () { openCalc(pick.sel.value); });
        body.appendChild(pick.el);
      }
      nm = input("Name", now ? now.n : "Field1", 30); fx = input("Formula", now ? "=" + now.x : "= ", 80);
      nm.inp.readOnly = !!now; fx.inp.classList.add("pv-formula");
      body.appendChild(nm.el); body.appendChild(fx.el);
      body.appendChild(elx("p", "xl-ce-note", "Fields (" + k.tap + " one to put it in the formula):"));
      var l = elx("div", "pv-insert");
      K.heads(P).filter(function (h) { return h !== name; }).forEach(function (h) {
        l.appendChild(k.button("pv-chip", h, "Insert the field " + h, function () {
          var t = /[^A-Za-z0-9_.]/.test(h) ? "'" + h + "'" : h, i = fx.inp, a = i.selectionStart, z = i.selectionEnd;
          i.value = i.value.slice(0, a) + t + i.value.slice(z); i.focus({ preventScroll: true }); i.setSelectionRange(a + t.length, a + t.length);
        }));
      });
      body.appendChild(l);
      if (now) { body.appendChild(k.button("quiz-button pdf-secondary pv-del", "Delete " + now.n, "", function () { if (run({ uncalc: now.n }, now.n + " is deleted.", "the calculated field is back")) { k.shutBox(); } })); }
      k.reveal(k.panel, now ? fx.inp : nm.inp);
      if (now) { fx.inp.setSelectionRange(99, 99); } else { fx.inp.setSelectionRange(2, 2); nm.inp.select(); }
    }
    function openValue(i, fns) {
      var P = k.P(), v = P.vals[i], a = v.as || { k: "none" }, dims = P.rows.concat(P.cols), nm, fn, as, base, item, nf;
      var body = k.openBox("Value Field Settings: " + v.f, "OK", function () {
        var s = { k: as.sel.value };
        if (!base.el.hidden) { s.base = base.sel.value; }
        if (!item.el.hidden) { s.item = item.sel.value; }
        var named = nm.inp.value.trim() !== K.valName(v);
        return run({ i: i, fn: fn.sel.value, as: s, nf: nf.sel.value, nm: named ? nm.inp.value : v.nm || "" }, "The values are changed.", "the values are as they were");
      });
      nm = input("Custom Name", K.valName(v), 30);
      fn = k.choice("Summarize value field by", fns.map(function (x) { return [x, x]; }), v.fn);
      as = k.choice("Show values as", SHOW, a.k);
      base = k.choice("Base field", dims.map(function (f) { return [f, f]; }), a.base && dims.indexOf(a.base) !== -1 ? a.base : dims[0] || "");
      item = { el: elx("div") };
      nf = k.choice("Number Format", NFS, v.nf || "general");
      function items() {
        var n = k.choice("Base item", [["(previous)", "(previous)"], ["(next)", "(next)"]].concat(dims.length ? K.itemsOf(P, base.sel.value, K.data(P).slice(1)).map(function (x) { return [x.t, x.t]; }) : []), "(previous)");
        if (a.item) { n.sel.value = a.item; if (!n.sel.value) { n.sel.value = "(previous)"; } }
        item.el.replaceWith(n.el); item = n; fit();
      }
      function fit() { base.el.hidden = !/^(run|diff|pdiff)$/.test(as.sel.value); item.el.hidden = !/^(diff|pdiff)$/.test(as.sel.value); }
      as.sel.addEventListener("change", fit); base.sel.addEventListener("change", items);
      body.appendChild(nm.el); body.appendChild(row(fn, nf)); body.appendChild(as.el); body.appendChild(row(base, item));
      items();
      k.reveal(k.panel, as.sel);
    }
    // The right-click menu of a cell in the pivot table (a long press on a phone)
    function context(td) {
      var P = k.P(), f = td.getAttribute("data-f"), i = td.getAttribute("data-i"), list = [];
      if (f) { picked = f; list = [["Group\u2026", openGroup], ["Ungroup", ungroup], ["Filter\u2026", function () { k.openFilter([f]); }]]; }
      else if (i !== null) { list = [["Summarize Values By\u2026", function () { k.openValue(+i); }], ["Show Values As\u2026", function () { k.openValue(+i); }], ["Value Field Settings\u2026", function () { k.openValue(+i); }]]; }
      if (k.more) { list = list.concat(k.more(td)); }
      if (!list.length || !P) { return false; }
      k.panel.textContent = ""; k.panel.hidden = false;
      k.panel.appendChild(elx("p", "xl-panel-title", f ? "Menu for " + f : "Menu for " + K.valName(P.vals[+i])));
      var ul = elx("ul", "pv-menu");
      list.push(["Close", function () {}]);
      list.forEach(function (x) { var li = elx("li"); li.appendChild(k.button("pv-menu-item", x[0], "", function () { k.shutBox(); x[1](); })); ul.appendChild(li); });
      k.panel.appendChild(ul);
      k.reveal(k.panel, ul.querySelector("button"));
      return true;
    }
    var me = { ribbon: ribbon, openGroup: openGroup, ungroup: ungroup, openCalc: openCalc, openValue: openValue, context: context, pick: function (f) { picked = f; }, picked: function () { return picked; } };
    return me;
  }

  var api = { use: function (lib, core) { X = lib; K = core; }, derive: derive, isDate: isDate, calcOf: calcOf, calculate: calculate, order: order, show: show, isPct: isPct, uniq: uniq, plain: plain, findVal: findVal, apply: apply, parseLine: parseLine,
    checks: ["pivot_group", "pivot_calc", "pivot_as", "pivot_name"], check: check, attach: attach };
  if (typeof window !== "undefined") { window.ExcelPivotPlus = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
