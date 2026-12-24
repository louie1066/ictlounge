/* Dashboard tools for pivot tables (Excel Expert, Section 7, lessons 4 to 6): slicers, a second pivot table, chart styles, field buttons, expand and collapse,
   and Show Details. Only the excel-expert/ pages load it, after js/excel-pivot-plus.js. js/excel-pivot.js asks for it with DD(); without this file it works as before.

   Kept in the first pivot table P of js/excel-pivot.js (P.two and P.sl), or in each pivot table:
     P.two   the second pivot table, on the same sheet. Two pivot tables from the same range share the data, the groups and the calculated fields, as in Excel
     P.sl    the slicers: [{f: "Course", h: ["jungle"] (the items that are off), to: [1, 2] (the pivot tables it filters)}]
     T.kp    fields that keep their filter in T without being in Rows, Columns or Filters. A deleted slicer leaves its filter behind, as in Excel
     T.shut  closed items: {"Quarters (Date)": ["qtr2"]}
     T.det   the last Show Details sheet: {v, at, head, rows}. It is a copy, so it does not change with the list
     T.ch    also style (1 to 4) and fb (false: no field buttons)
   Sheet options ("adv"): "slicer" (Insert Slicer, Clear Filters and room for a second pivot table) and "drill" (Expand Field, Collapse Field, Show Details).
   Solution lines: "Pivot table 2 from A1:E25", "Pivot table 2: Pivot rows: Players" (any pivot line for the second table), "Slicer Course", "Slicer Course shows Space, Jungle"
     (or all), "Connect slicer Course to 1, 2", "Delete slicer Course", "Clear the pivot filters", "Pivot chart style 3", "Pivot chart field buttons: off", "Collapse Quarters (Date)",
     "Collapse Quarters (Date): Qtr2", "Expand Quarters (Date): Qtr3", "Show Details of Sum of Takings: Course = Space, Quarters (Date) = Qtr3". They work in "then" too.
   Checks: every pivot check takes "table": 2. pivot_slicer ("field", "is": ["Space"] or "all", "to": [1, 2], or "gone": true), pivot_open ("field", "open": ["Qtr3"],
     "shut": ["Qtr2"]), pivot_details ("val", "at", "rows": 4). pivot_chart also takes "style" (a number, or "new" for any style but the first) and "buttons" (true or false).

   Different from Excel: two pivot tables and three slicers at most, four chart styles, and one Show Details sheet for each pivot table. */
(function () {
  "use strict";
  var X = null, K = null, MAXSL = 3;
  var STYLES = [null, null,   // Style 1 is the look of js/excel-course.js. The others give new colours for the eight chart colours; css/styles.css has the background
    ["#6fa8dc", "#f4a460", "#c9c9c9", "#ffd54f", "#8ecae6", "#95d475", "#a9bfe6", "#e8b088"],
    ["#1f3864", "#a64b0c", "#595959", "#7f6000", "#1f5f8b", "#38571a", "#5b2c83", "#7b241c"],
    ["#2e7d32", "#1565c0", "#a84300", "#6a1b9a", "#00695c", "#5d4037", "#37474f", "#ad1457"]];
  var COLOURS = ["#4472C4", "#ED7D31", "#A5A5A5", "#FFC000", "#5B9BD5", "#70AD47", "#264478", "#9E480E"];
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  function low(t) { return String(t).trim().toLowerCase(); }
  function has(P, f) { return K.heads(P).indexOf(f) !== -1; }
  function tableOf(A, n) { return n === 2 ? A.two || null : A; }
  function numOf(A, P) { return P === A.two ? 2 : 1; }
  function slicer(A, f) { return (A.sl || []).filter(function (s) { return low(s.f) === low(f); })[0] || null; }
  function items(P, f) { return K.itemsOf(P, f, K.data(P).slice(1)); }
  function text(P, f, k) { var hit = items(P, f).filter(function (i) { return i.k === k; })[0]; return hit ? hit.t : k; }

  /* ---------- 1. Changes ---------- */
  // Gives the pivot table T the data, groups and calculated fields of S. Fields that are gone leave T
  function share(S, T) {
    T.data = S.data;
    ["dt", "grp", "calc"].forEach(function (k) { if (S[k]) { T[k] = copy(S[k]); } else { delete T[k]; } });
    ["rows", "cols", "flt"].forEach(function (a) { T[a] = T[a].filter(function (f) { return has(T, f); }); });
    T.vals = T.vals.filter(function (v) { return has(T, v.f); });
    Object.keys(T.hide).forEach(function (f) { if (!has(T, f)) { delete T.hide[f]; } });
  }
  // Every slicer filters the pivot tables that it is connected to
  function sync(A) {
    var fields = { 1: [], 2: [] };
    A.sl = (A.sl || []).filter(function (s) { return has(A, s.f) || A.two && has(A.two, s.f); });
    A.sl.forEach(function (s) {
      s.to = s.to.filter(function (n) { var T = tableOf(A, n); return T && T.src === A.src && has(T, s.f); });
      s.to.forEach(function (n) { var T = tableOf(A, n); fields[n].push(s.f); if (s.h.length) { T.hide[s.f] = s.h.slice(); } else { delete T.hide[s.f]; } });
    });
    [1, 2].forEach(function (n) {
      var T = tableOf(A, n);
      if (!T) { return; }
      T.kp = fields[n].concat((T.kp || []).filter(function (f) { return fields[n].indexOf(f) === -1 && T.hide[f] && T.hide[f].length; }));
      if (!T.kp.length) { delete T.kp; }
      Object.keys(T.shut || {}).forEach(function (f) { if (T.rows.indexOf(f) === -1 || T.rows.indexOf(f) === T.rows.length - 1 || !T.shut[f].length) { delete T.shut[f]; } });
      if (T.shut && !Object.keys(T.shut).length) { delete T.shut; }
    });
    if (!A.sl.length) { delete A.sl; }
  }
  function shutAll(P, f, on) { P.shut = P.shut || {}; P.shut[f] = on ? items(P, f).map(function (i) { return i.k; }) : []; }
  function own(A, P, op) {   // the changes that only this file knows. Returns "", why not, or undefined
    var s, f, keep, all, recs, bad = "";
    if (op.slicer) {
      op.slicer.some(function (t) {
        f = K.find(P, t);
        if (!f) { bad = "There is no field called " + t + "."; }
        else if ((P.calc || []).some(function (c) { return c.n === f; })) { bad = "Excel cannot make a slicer for a calculated field."; }
        else if (slicer(A, f)) { bad = "There is a slicer for " + f + " already."; }
        else if ((A.sl || []).length >= MAXSL) { bad = "This page has room for " + MAXSL + " slicers. Delete one first."; }
        else { A.sl = (A.sl || []).concat([{ f: f, h: (P.hide[f] || []).slice(), to: [numOf(A, P)] }]); }
        return !!bad;
      });
      return bad;
    }
    if (op.slice || op.link || op.unslicer) {
      s = slicer(A, op.slice ? op.slice.f : op.link ? op.link.f : op.unslicer);
      if (!s) { return "There is no slicer for " + (op.slice ? op.slice.f : op.link ? op.link.f : op.unslicer) + " yet."; }
      if (op.unslicer) { A.sl.splice(A.sl.indexOf(s), 1); return ""; }   // the filter stays: see kp
      if (op.link) {
        if (op.link.to.some(function (n) { return !tableOf(A, n); })) { return "There is no second pivot table yet."; }
        if (op.link.to.some(function (n) { return tableOf(A, n).src !== A.src; })) { return "These pivot tables use different lists, so one slicer cannot control both."; }
        s.to = op.link.to.slice().sort();
        return "";
      }
      all = items(has(A, s.f) ? A : A.two, s.f);
      if (op.slice.is === "all") { s.h = []; return ""; }
      keep = op.slice.is.map(low);
      if ((bad = op.slice.is.filter(function (t) { return !all.some(function (i) { return i.k === low(t); }); })[0])) { return "The slicer has no button called " + bad + "."; }
      s.h = all.map(function (i) { return i.k; }).filter(function (k) { return keep.indexOf(k) === -1; });
      if (s.h.length === all.length) { s.h = []; }   // Excel never leaves a slicer with nothing chosen
      return "";
    }
    if (op.unfilter) { P.hide = {}; (A.sl || []).forEach(function (x) { if (x.to.indexOf(numOf(A, P)) !== -1) { x.h = []; } }); return ""; }
    if (op.open) {
      f = K.find(P, op.open.f);
      if (!f || P.rows.indexOf(f) === -1) { return op.open.f + " is not in Rows."; }
      if (P.rows.indexOf(f) === P.rows.length - 1) { return "There is no field under " + f + ", so there is nothing to expand or collapse. Put two fields in Rows."; }
      if (!op.open.k) { shutAll(P, f, !op.open.on); return ""; }
      P.shut = P.shut || {}; keep = low(op.open.k);
      if (!items(P, f).some(function (i) { return i.k === keep; })) { return "There is no " + op.open.k + " in " + f + "."; }
      P.shut[f] = (P.shut[f] || []).filter(function (k) { return k !== keep; }).concat(op.open.on ? [] : [keep]);
      return "";
    }
    if (op.det) {
      recs = K.shownRecs(P); keep = {};
      if (!P.vals.some(function (v) { return low(K.valName(v)) === low(op.det.v); })) { return op.det.v + " is not in Values yet."; }
      Object.keys(op.det.at).forEach(function (t) {
        f = K.find(P, t);
        if (!f || P.rows.concat(P.cols).indexOf(f) === -1) { bad = t + " is not in Rows or Columns."; return; }
        keep[f] = low(op.det.at[t]); recs = K.only(P, recs, f, keep[f]);
      });
      if (bad) { return bad; }
      if (!recs.length) { return "There are no rows behind this cell."; }
      all = K.heads({ data: P.data });
      P.det = { v: op.det.v, at: keep, t: Object.keys(keep).map(function (k) { return text(P, k, keep[k]); }).join(", ") || "Grand Total", head: all, rows: recs.map(function (r) { return all.map(function (h, i) { return K.lab(P, h, (r.raw || r)[i]); }); }) };
      return "";
    }
    if (op.undet) { delete P.det; return ""; }
    return undefined;
  }
  function room(s) { return !s.start || (s.start.adv || []).indexOf("slicer") !== -1; }
  // Every change to the pivot tables of the sheet s goes through here. one: apply for one pivot table, in js/excel-pivot.js. op.t: 2 for the second one
  function applyAll(one, s, op, read) {
    var A = s.pv, two = op.t === 2, P, box, why, other, was;
    if (!A) { return two ? "Make the first pivot table first." : one(s, op, read); }
    if (op.ins && (two || room(s))) {
      if (A.two) { return "This page has room for two pivot tables."; }
      box = { pv: null }; why = one(box, { ins: op.ins }, read);
      if (why) { return why; }
      A = copy(A); A.two = box.pv;
      if (A.two.src === A.src) { share(A, A.two); }
      s.pv = A;
      return "";
    }
    if (op.ins) { return one(s, op, read); }
    A = copy(A); P = two ? A.two : A;
    if (!P) { return "There is no second pivot table yet."; }
    why = own(A, P, op);
    if (why === undefined) {
      box = { pv: P }; was = P.src; why = one(box, op, read);
      if (why) { return why; }
      if (two) { A.two = P = box.pv; } else { box.pv.two = A.two; if (A.sl) { box.pv.sl = A.sl; } if (!box.pv.two) { delete box.pv.two; } A = P = box.pv; }
      other = two ? A : A.two;
      if (other && other.src === P.src && was === P.src && (op.refresh || op.plus)) { share(P, other); }
      (A.sl || []).forEach(function (x) {
        if (op.plus && (op.plus.group || op.plus.ungroup)) { var g = items(has(P, x.f) ? P : A, has(P, x.f) ? x.f : K.heads(A)[0]).map(function (i) { return i.k; }); if (x.h.some(function (k) { return g.indexOf(k) === -1; })) { x.h = []; } }   // new groups have new buttons
        if (x.to.indexOf(two ? 2 : 1) !== -1 && (op.clear || op.only && low(x.f) === low(op.only.f))) { x.h = op.clear ? [] : (P.hide[x.f] || []).slice(); }
      });
    }
    if (why) { return why; }
    sync(A);
    s.pv = A;
    return "";
  }

  /* ---------- 2. Solution lines and checks ---------- */
  function pairs(t) { var at = {}; t.split(/\s*,\s*(?=[^,=]+ = )/).forEach(function (p) { var m = /^(.+?) = (.+)$/.exec(p); if (m) { at[m[1].trim()] = m[2].trim(); } }); return at; }
  function parseLine(t, all) {   // all: parseLine of js/excel-pivot.js, for lines about the second pivot table
    var m, op;
    if ((m = /^Pivot table 2 from ([A-Za-z]{1,3}\d+:[A-Za-z]{1,3}\d+)$/i.exec(t))) { return { pv: { t: 2, ins: m[1].toUpperCase() } }; }
    if ((m = /^Pivot table 2: (.+)$/i.exec(t))) { op = all(m[1]); if (op) { op.pv.t = 2; } return op || null; }
    if ((m = /^Slicer (.+) shows (.+)$/i.exec(t))) { return { pv: { slice: { f: m[1], is: low(m[2]) === "all" ? "all" : m[2].split(/\s*,\s*/) } } }; }
    if ((m = /^Slicer (.+)$/i.exec(t))) { return { pv: { slicer: [m[1]] } }; }
    if ((m = /^Connect slicer (.+) to ([12](?:, [12])*|none)$/i.exec(t))) { return { pv: { link: { f: m[1], to: m[2] === "none" ? [] : m[2].split(", ").map(Number) } } }; }
    if ((m = /^Delete slicer (.+)$/i.exec(t))) { return { pv: { unslicer: m[1] } }; }
    if (/^Clear the pivot filters$/i.test(t)) { return { pv: { unfilter: true } }; }
    if ((m = /^Pivot chart style ([1-4])$/i.exec(t))) { return { pv: { ch: { style: +m[1] } } }; }
    if ((m = /^Pivot chart field buttons: (on|off)$/i.exec(t))) { return { pv: { ch: { fb: low(m[1]) === "on" } } }; }
    if ((m = /^(Expand|Collapse) ([^:]+)(?:: (.+))?$/i.exec(t))) { return { pv: { open: { f: m[2], k: m[3] || null, on: low(m[1]) === "expand" } } }; }
    if ((m = /^Show Details of ([^:]+): (.+)$/i.exec(t))) { return { pv: { det: { v: m[1], at: low(m[2]) === "grand total" ? {} : pairs(m[2]) } } }; }
    return undefined;
  }
  function names(l) { return l.length ? l.join(", ") : "nothing"; }
  function check(c, A) {
    var P = tableOf(A, c.table || 1), s, got = [], f, shut, on, d, ok = true;
    if (c.type === "pivot_slicer") {
      s = slicer(A, c.field);
      if (c.gone) { return { ok: !s, got: s ? "The slicer for " + s.f + " is still there" : "" }; }
      if (!s) { return { ok: false, got: "There is no slicer for " + c.field + " yet" }; }
      if (c.to && c.to.join() !== s.to.join()) { return { ok: false, got: "The slicer controls " + (s.to.length ? s.to.map(function (n) { return "PivotTable" + n; }).join(" and ") : "no pivot table") }; }
      on = items(has(A, s.f) ? A : A.two, s.f).filter(function (i) { return s.h.indexOf(i.k) === -1; }).map(function (i) { return i.t; });
      if (c.is === "all") { return { ok: !s.h.length, got: "The slicer shows only " + names(on) }; }
      return { ok: !c.is || on.map(low).sort().join("|") === c.is.map(low).sort().join("|"), got: s.h.length ? "The slicer shows " + names(on) : "The slicer shows everything" };
    }
    if (c.type === "pivot_open") {
      f = K.find(P, c.field); shut = (P.shut || {})[f] || [];
      if (!f || P.rows.indexOf(f) === -1 || P.rows.indexOf(f) === P.rows.length - 1) { return { ok: false, got: c.field + " needs another field under it in Rows" }; }
      (c.open || []).forEach(function (t) { if (shut.indexOf(low(t)) !== -1) { got.push(t + " is closed"); } });
      (c.shut || []).forEach(function (t) { if (shut.indexOf(low(t)) === -1) { got.push(t + " is still open"); } });
      return { ok: !got.length, got: got.join(" and ") };
    }
    if (c.type === "pivot_details") {
      d = P.det;
      if (!d) { return { ok: false, got: "There is no Show Details sheet yet" }; }
      Object.keys(c.at).forEach(function (t) { f = K.find(P, t) || t; if (d.at[f] !== low(c.at[t])) { ok = false; } });
      return { ok: ok && Object.keys(d.at).length === Object.keys(c.at).length && (!c.val || low(c.val) === low(d.v)) && (!c.rows || d.rows.length === c.rows), got: "The new sheet lists " + d.rows.length + (d.rows.length === 1 ? " row" : " rows") + " for " + d.t };
    }
    // the style and the field buttons of a pivot chart
    if ("style" in c && (c.style === "new" ? (P.ch.style || 1) === 1 : (P.ch.style || 1) !== c.style)) { return { ok: false, got: "The chart has Style " + (P.ch.style || 1) }; }
    if ("buttons" in c && (P.ch.fb !== false) !== c.buttons) { return { ok: false, got: c.buttons ? "The field buttons are hidden" : "The field buttons are still on the chart" }; }
    return { ok: true, got: "" };
  }

  /* ---------- 3. On the page ----------
     k: the tools of attach() in js/excel-pivot.js, with k.A() (the first pivot table, which keeps the slicers), k.P() (this one) and k.nth (1 or 2) */
  function dress(svg, ch) {   // new colours for a chart
    var to = STYLES[ch.style || 1];
    return to ? svg.replace(/#[0-9A-F]{6}/g, function (c) { var i = COLOURS.indexOf(c); return i === -1 ? c : to[i]; }) : svg;
  }
  var ICON = { multi: '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path d="M2 5l2 2 3-4M2 14l2 2 3-4M10 5h8M10 14h8" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    clear: '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path d="M2 3h13l-5 6v7l-3-2V9z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 12l6 6M18 12l-6 6" stroke="#c00000" stroke-width="2.4"/></svg>' };
  function attach(k) {
    var elx = k.elx, multi = {};
    function icon(what, title, go, id) { var b = k.button("pv-sl-icon", "", title, go, id); b.innerHTML = ICON[what]; return b; }
    function insert() {
      if (!k.ready() || k.none()) { return; }
      var P = k.P(), list = K.heads(P).filter(function (h) { return !(P.calc || []).some(function (c) { return c.n === h; }); }), ticks;
      var body = k.openBox("Insert Slicers", "OK", function () {
        var f = ticks.filter(function (t) { return t.inp.checked; }).map(function (t) { return t.f; });
        if (!f.length) { k.say("Tick at least one field.", true); return false; }
        return k.run({ slicer: f }, "The slicer for " + f.join(" and ") + " is above the pivot table. " + k.Tap + " a button in it.", "the slicer is gone");
      });
      ticks = list.map(function (h) { var t = k.tick(h, false); t.f = h; body.appendChild(t.el); return t; });
      k.reveal(k.panel, ticks[0].inp);
    }
    function connect(s) {
      var ticks, body = k.openBox("Report Connections (" + s.f + ")", "OK", function () {
        var to = ticks.filter(function (t) { return t.inp.checked; }).map(function (t) { return t.n; });
        return k.run({ link: { f: s.f, to: to } }, to.length ? "The slicer controls " + to.map(function (n) { return "PivotTable" + n; }).join(" and ") + " now." : "The slicer controls no pivot table now.", "the connections are as they were");
      });
      body.appendChild(elx("p", "xl-ce-note", "Choose the pivot tables for this slicer:"));
      ticks = [1, 2].filter(function (n) { return tableOf(k.A(), n); }).map(function (n) { var t = k.tick("PivotTable" + n, s.to.indexOf(n) !== -1); t.n = n; body.appendChild(t.el); return t; });
      k.reveal(k.panel, ticks[0].inp);
    }
    function press(s, it, all, more) {
      var on = all.filter(function (i) { return s.h.indexOf(i.k) === -1; }), next;
      if (!k.ready()) { return; }
      if (more) { next = all.filter(function (i) { return (on.indexOf(i) !== -1) !== (i === it); }); } else { next = [it]; }
      if (!next.length) { next = all; }
      k.run({ slice: { f: s.f, is: next.length === all.length ? "all" : next.map(function (i) { return i.t; }) } }, next.length === all.length ? "The slicer shows everything." : s.f + ": only " + next.map(function (i) { return i.t; }).join(", ") + ".", "the slicer is as it was");
    }
    function drawSlicers(hold) {
      var A = k.A();
      hold.textContent = ""; hold.hidden = !(A.sl || []).length;
      (A.sl || []).forEach(function (s) {
        var T = tableOf(A, s.to[0] || 1), all = items(has(T, s.f) ? T : A, s.f), d = elx("div", "pv-slicer"), top = elx("div", "pv-sl-top"), ul = elx("ul"), i = K.heads(T).indexOf(s.f);
        var rest = K.data(T).slice(1).filter(function (r) { return Object.keys(T.hide).every(function (f) { return f === s.f || T.hide[f].indexOf(K.key(T, f, r[K.heads(T).indexOf(f)])) === -1; }); }), live = {};
        rest.forEach(function (r) { live[K.key(T, s.f, r[i])] = true; });
        d.setAttribute("role", "group"); d.setAttribute("aria-label", "Slicer: " + s.f);
        top.appendChild(elx("span", "pv-sl-name", s.f));
        if (!k.lock) {
          var m = icon("multi", "Multi-Select", function () { multi[s.f] = !multi[s.f]; m.setAttribute("aria-pressed", String(!!multi[s.f])); k.say(multi[s.f] ? "Multi-Select is on. " + k.Tap + " the buttons one by one to turn them on or off." : "Multi-Select is off."); }, "sm-" + s.f), x = icon("clear", "Clear Filter", function () { if (k.ready()) { k.run({ slice: { f: s.f, is: "all" } }, "The filter is clear. The slicer shows everything.", "the slicer is as it was"); } }, "sx-" + s.f);
          m.setAttribute("aria-pressed", String(!!multi[s.f])); x.disabled = !s.h.length;
          top.appendChild(m); top.appendChild(x);
        }
        d.appendChild(top);
        all.forEach(function (it) {
          var li = elx("li"), off = s.h.indexOf(it.k) !== -1, b = elx("button", "pv-sl-btn" + (live[it.k] ? "" : " is-empty"), it.t);
          b.type = "button"; b.disabled = !!k.lock; b.setAttribute("aria-pressed", String(!off)); b.setAttribute("data-pv", "sb-" + s.f + "-" + it.k);
          b.addEventListener("click", function (e) { e.stopPropagation(); press(s, it, all, multi[s.f] || e.ctrlKey || e.metaKey); });
          li.appendChild(b); ul.appendChild(li);
        });
        d.appendChild(ul);
        if (!k.lock) {
          var foot = elx("div", "pv-sl-foot");
          foot.appendChild(k.button("pv-chip", "Report Connections\u2026", "", function () { if (k.ready()) { connect(s); } }, "sc-" + s.f));
          foot.appendChild(k.button("pv-chip", "Delete slicer", "", function () { if (k.ready()) { k.run({ unslicer: s.f }, "The slicer is deleted." + (s.h.length ? " Look at the numbers: the filter is still on!" : ""), "the slicer is back"); } }, "sd-" + s.f));
          d.appendChild(foot);
        }
        hold.appendChild(d);
      });
    }
    function fold(f, key, on) { if (k.ready()) { k.run({ open: { f: f, k: key, on: on } }, (key ? text(k.P(), f, key) : f) + (on ? " is open: you see the next level." : " is closed: the detail is hidden."), "the rows are as they were"); } }
    function details(td) {
      if (!td || !td.hasAttribute("data-at")) { k.say(k.Tap + " a number in the pivot table first.", true); return; }
      if (!k.ready()) { return; }
      var v = k.P().vals[+td.getAttribute("data-i")];
      if (k.run({ det: { v: K.valName(v), at: JSON.parse(td.getAttribute("data-at")) } }, "", "the Show Details sheet is gone")) {
        k.say("A new sheet lists the " + k.P().det.rows.length + " rows behind this number."); k.reveal(k.sheet());
      }
    }
    function drawDetails(hold) {
      var d = k.P().det, tb, tr;
      hold.textContent = ""; hold.hidden = !d;
      if (!d) { return; }
      hold.appendChild(elx("p", "pv-title", "New sheet: the rows behind " + d.v + ", " + d.t));
      var wrap = elx("div", "xl-scroll pv-scroll"); tb = elx("table", "xl-grid pv-grid pv-detgrid");
      tr = elx("tr"); d.head.forEach(function (h) { var th = elx("th", "xl-cell pv-head", h); th.scope = "col"; tr.appendChild(th); });
      tb.appendChild(elx("thead")).appendChild(tr);
      var body = tb.appendChild(elx("tbody"));
      d.rows.forEach(function (r) { tr = elx("tr"); r.forEach(function (t) { tr.appendChild(elx("td", "xl-cell" + (/^[\d\-]/.test(t) ? " pv-r" : ""), t)); }); body.appendChild(tr); });
      wrap.appendChild(tb); hold.appendChild(wrap);
      if (!k.lock) { hold.appendChild(k.button("pv-chip", "Delete this sheet", "", function () { if (k.ready()) { k.run({ undet: true }, "The sheet is deleted. The pivot table and your list have not changed.", "the sheet is back"); } }, "undet")); }
    }
    function chartTools(bar, ch) {
      var on = ch.fb !== false, row = elx("div", "pv-styles"), b = k.button("xl-rb", "Field Buttons", "Field Buttons: show or hide the grey buttons on the chart", function () { k.run({ ch: { fb: !on } }, on ? "The field buttons are hidden." : "The field buttons are on the chart.", "the field buttons are as they were"); }, "fb");
      b.setAttribute("aria-pressed", String(on)); bar.appendChild(b);
      row.setAttribute("role", "group"); row.setAttribute("aria-label", "Chart Styles"); row.appendChild(elx("span", null, "Chart Styles:"));
      [1, 2, 3, 4].forEach(function (n) {
        var s = k.button("pv-style pv-style-" + n, "", "Style " + n, function () { k.run({ ch: { style: n } }, "The chart has Style " + n + ".", "the chart has its old style"); }, "st-" + n), c = STYLES[n] || COLOURS;
        s.innerHTML = '<svg viewBox="0 0 44 30" width="44" height="30" aria-hidden="true"><rect class="xl-ch-bg" x="0.5" y="0.5" width="43" height="29"/><path d="M4 25h36" class="xl-ch-axis"/><rect x="8" y="14" width="7" height="11" fill="' + c[0] + '"/><rect x="19" y="7" width="7" height="18" fill="' + c[0] + '"/><rect x="30" y="11" width="7" height="14" fill="' + c[0] + '"/></svg><span>' + n + "</span>";
        s.setAttribute("aria-pressed", String((ch.style || 1) === n)); row.appendChild(s);
      });
      return row;
    }
    // More lines for the right-click menu
    function menu(td) {
      var f = td.getAttribute("data-f"), key = td.getAttribute("data-k"), out = [];
      if (key) { out.push(td.hasAttribute("data-shut") ? ["Expand", function () { fold(f, key, true); }] : ["Collapse", function () { fold(f, key, false); }], ["Expand Entire Field", function () { fold(f, null, true); }], ["Collapse Entire Field", function () { fold(f, null, false); }]); }
      if (td.hasAttribute("data-at")) { out.push(["Show Details", function () { details(td); }]); }
      return out;
    }
    function field(on) {   // Expand Field and Collapse Field: the biggest field in Rows, or the one that is picked
      if (!k.ready() || k.none()) { return; }
      var P = k.P(), f = k.picked();
      if (P.rows.indexOf(f) === -1 || P.rows.indexOf(f) === P.rows.length - 1) { f = P.rows[0]; }
      if (!f) { k.say("Put two fields in Rows first.", true); return; }
      fold(f, null, on);
    }
    return { insert: insert, unfilter: function () { if (k.ready() && !k.none()) { k.run({ unfilter: true }, "Every filter of this pivot table is off.", "the filters are back"); } }, field: field, details: details, fold: fold, menu: menu, drawSlicers: drawSlicers, drawDetails: drawDetails, chartTools: chartTools };
  }

  var api = { use: function (lib, core) { X = lib; K = core; }, applyAll: applyAll, parseLine: parseLine, checks: ["pivot_slicer", "pivot_open", "pivot_details"], check: check, dress: dress, attach: attach,
    isShut: function (P, f, key) { return !!P.shut && (P.shut[f] || []).indexOf(key) !== -1; }, tableOf: tableOf };
  if (typeof window !== "undefined") { window.ExcelPivotDash = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
