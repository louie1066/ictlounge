/* Workbooks for a team, for Excel Expert (Section 2): Workbook Links, Calculation Options, Allow Edit Ranges and Consolidate.
   Only the excel-expert/ pages load it, before js/excel-advanced.js, which calls it for the sheet options, solution lines and checks below.

   A sheet's options, in its "adv" list:
     "links"   Data > Workbook Links, with Close and Open for the source file. The sheet needs "other": {"name": "[Costs.xlsx]June", "tab": "Summary.xlsx", ...} and can have
               "links": {"path": "C:\\Team\\", "open": false (the source starts closed), "new": {"B3": "560"} (what somebody changed in the source: it comes in
               with Refresh, or when the source is opened)}. Formulas in "cells" of a closed source use the full path.
     "calc"    Formulas > Calculation Options, Calculate Now (F9) and Calculate Sheet (Shift + F9). "state": {"calc": "manual", "old": {"B6": "80"}} starts in Manual,
               with old answers in some cells ("other": {..., "edit": true, "state": {"old": {...}}} for the second sheet)
     "ranges"  Review > Allow Edit Ranges, and passwords for Protect Sheet. "words": ["park1", "owner1"] are the only passwords the page takes, so that nobody
               types a real one. "state": {"ranges": [{"title", "box", "pw"}], "spw": "owner1", "prot": true}
     "consol"  Data > Consolidate. "sources": [{"name": "Harbour", "cells": {...}, "bold": [...], "widths": {...}}] are sheets to read only, under the grid
   Solution lines: "Links: close", "Links: open", "Links: refresh", "Links: break", "Calculation manual" (or automatic, partial), "Calculate now", "Calculate sheet",
     "Edit range C2:C5 as Park (park1)" (no brackets: no password), "Delete edit range Park", "Protect sheet (owner1)", "Unprotect sheet (owner1)", "Password C2: park1",
     "Consolidate to A3: Sum of Harbour!A1:C4, Park!A1:C4; top row, left column".
   Checks (each has a "cell"): uses_link ("ref": "[Costs.xlsx]June!B6": the formula reads this cell of the other file; $ signs and the path do not matter), calc_mode ("is": "manual"), calculated ("is": rows of
     answers that must show and be up to date), edit_ranges ("is": [{"title", "box", "pw": true, false or the password}], the whole list), sheet_password ("is": true or the password),
     consolidated ("cell": the top left cell, "cols": [headings], "rows": {"Tea": [12, 30]}: the labels can be in any order).

   Different from Excel:
     There are no Data Tables on the page, so Partial works like Automatic. Saving does not calculate again.
     Allow Edit Ranges has no Permissions, and Excel asks for each password twice.
     Consolidate has Sum, Count, Average, Max and Min. It has no Create links to source data. Its rows are in the order in which it finds the labels; Excel may use another order.
     A closed file is only hidden: its last values stay in the formulas, as in Excel. */
(function () {
  "use strict";
  var X = null, said = "";
  var MODES = [["automatic", "Automatic"], ["partial", "Partial"], ["manual", "Manual"]], FNS = ["Sum", "Count", "Average", "Max", "Min"];
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  function abs(b) { return "$" + X.numToCol(b.c1) + "$" + b.r1 + (b.c1 === b.c2 && b.r1 === b.r2 ? "" : ":$" + X.numToCol(b.c2) + "$" + b.r2); }

  /* ---------- 1. State ----------
     On doc: calc ("manual", "partial" or "" for automatic), lk (the source file: { name, path, fresh, open, neu, first }) and src (the sheets to consolidate).
     On each sheet: old (Manual: { key: { r: the formula, v: its last answer } }), er (the ranges: { title, box, pw }), spw (the sheet password) and
     keys (the ranges that a password has opened: { title: true }). */
  function start(doc, sheet) {
    var st = sheet.state || {}, L = sheet.links || {};
    doc.calc = ""; doc.lk = null;
    doc.src = (sheet.sources || []).map(function (s) { return { name: s.name, n: X.normSheet(Object.assign({ cols: 1, rows: 1 }, s)) }; });
    doc.sheets.forEach(function (s, i) {
      var t = i ? (sheet.other && sheet.other.state) || {} : st;
      s.er = copy(t.ranges || []); s.spw = t.spw || ""; s.keys = {}; s.old = null;
    });
    if (doc.fixed && doc.fixed.book) { doc.lk = { name: doc.fixed.name, path: L.path || "C:\\Team\\", open: L.open !== false, fresh: false, neu: L["new"] || {}, first: copy(doc.fixed.cells) }; }
    if (st.calc && st.calc !== "automatic") {
      setMode(doc, st.calc);
      doc.sheets.forEach(function (s, i) { var o = (i ? sheet.other.state : st) || {}; Object.keys(o.old || {}).forEach(function (k) { if (s.old && s.old[k]) { s.old[k].v = String(o.old[k]); } }); });
    }
  }
  function meta(doc) {   // what a saved sheet keeps, or undefined when nothing here is in use
    var m = { calc: doc.calc || "", lk: doc.lk ? { open: doc.lk.open, fresh: doc.lk.fresh, broken: !!doc.lk.broken } : null, s: doc.sheets.map(function (s) { return { er: s.er || [], spw: s.spw || "", keys: s.keys || {}, old: s.old || null }; }) };
    return m.calc || m.lk || m.s.some(function (s) { return s.er.length || s.spw; }) ? copy(m) : undefined;
  }
  function setMeta(doc, m) {
    doc.calc = m ? m.calc : "";
    doc.sheets.forEach(function (s, i) { var x = m && m.s[i] || {}; s.er = copy(x.er || []); s.spw = x.spw || ""; s.keys = copy(x.keys || {}); s.old = copy(x.old || null); });
    if (doc.lk && m && m.lk) { doc.lk.open = m.lk.open; doc.lk.fresh = m.lk.fresh; doc.lk.broken = !!m.lk.broken; fill(doc); }
  }

  /* ---------- 2. Calculation ----------
     In Manual, each formula keeps its last answer. shown() gives the cells with those answers in place of the formulas, so everything that reads them sees the old
     answers. A new or changed formula is worked out once, with what its cells show at that moment, as in Excel. */
  function literal(v) { return typeof v === "number" ? String(v) : typeof v === "string" ? "'" + v : typeof v === "boolean" ? (v ? "TRUE" : "FALSE") : null; }   // null: an error, which stays a formula
  function applied(s) { var out = copy(s.cells); Object.keys(s.old || {}).forEach(function (k) { if (s.old[k].r === s.cells[k] && s.old[k].v !== null) { out[k] = s.old[k].v; } }); return out; }
  function other(doc, i, live) {
    var o = doc.sheets[1 - i];
    if (!o) { return doc.fixed; }
    return { key: doc.tabs[1 - i].toUpperCase(), name: doc.tabs[1 - i], tab: doc.tabs[i], file: false, live: true, cells: live ? o.cells : applied(o), fmts: o.fmts };
  }
  function shown(doc, i) {
    var s = doc.sheets[i], out, sh;
    if (doc.calc !== "manual") { return s.cells; }
    s.old = s.old || {};
    Object.keys(s.old).forEach(function (k) { if (s.old[k].r !== s.cells[k]) { delete s.old[k]; } });
    out = applied(s); sh = X.makeSheet(out, doc.names, other(doc, i));
    Object.keys(s.cells).forEach(function (k) {
      if (!X.isFormula(s.cells[k]) || s.old[k]) { return; }
      s.old[k] = { r: s.cells[k], v: literal(sh.value(k)) };
      if (s.old[k].v !== null) { out[k] = s.old[k].v; }
    });
    return out;
  }
  function settle(doc) { if (doc.calc === "manual") { doc.sheets.forEach(function (s, i) { shown(doc, i); }); } }
  function calculate(doc, only) {   // only: the number of one sheet (Shift + F9), or null for all of them (F9)
    var next = doc.sheets.map(function (s, i) {
      if (only !== null && only !== i) { return s.old; }
      var sh = X.makeSheet(s.cells, doc.names, other(doc, i, only === null)), o = {};
      Object.keys(s.cells).forEach(function (k) { if (X.isFormula(s.cells[k])) { o[k] = { r: s.cells[k], v: literal(sh.value(k)) }; } });
      return o;
    });
    doc.sheets.forEach(function (s, i) { s.old = next[i]; });
  }
  function late(doc) {   // the cells with an old answer: ["B6"], on all the sheets
    var out = [];
    if (doc.calc !== "manual") { return out; }
    settle(doc);
    doc.sheets.forEach(function (s, i) {
      var sh = X.makeSheet(s.cells, doc.names, other(doc, i, true));
      Object.keys(s.old).forEach(function (k) { if (s.old[k].v !== literal(sh.value(k))) { out.push((doc.sheets.length > 1 ? doc.tabs[i] + "!" : "") + k); } });
    });
    return out;
  }
  function setMode(doc, m) {
    if (m === "manual") { if (doc.calc !== "manual") { calculate(doc, null); } doc.calc = m; return; }
    doc.calc = m === "partial" ? m : "";
    doc.sheets.forEach(function (s) { s.old = null; });
  }

  /* ---------- 3. Workbook links ---------- */
  function parts(name) { var m = /^\[([^\]]+)\](.*)$/.exec(name); return { file: m[1], sheet: m[2] }; }
  function longName(lk) { return "'" + lk.path + lk.name + "'!"; }
  function shortName(lk) { return X.quoteSheet(lk.name) + "!"; }
  function swap(raw, from, to) { return !X.isFormula(raw) ? raw : raw.split(/("(?:[^"]|"")*")/).map(function (p, i) { return i % 2 ? p : p.split(from).join(to); }).join(""); }
  function isLink(doc, raw) { return X.isFormula(raw || "") && raw.replace(/"(?:[^"]|"")*"/g, "").toUpperCase().indexOf(doc.lk.name.toUpperCase()) !== -1; }
  function linked(doc) { var s = doc.sheets[0]; return Object.keys(s.cells).filter(function (k) { return isLink(doc, s.cells[k]); }); }
  function fill(doc) { doc.fixed.cells = Object.assign(copy(doc.lk.first), doc.lk.fresh ? doc.lk.neu : {}); }
  function linkOp(doc, s, what) {
    var lk = doc.lk, f = lk && parts(lk.name).file, list;
    if (!lk) { return "There is no other workbook here."; }
    if (what === "close" || what === "open") {
      if (lk.open === (what === "open")) { return f + " is " + (lk.open ? "open" : "closed") + " already."; }
      lk.open = !lk.open;
      Object.keys(s.cells).forEach(function (k) { s.cells[k] = lk.open ? swap(s.cells[k], longName(lk), shortName(lk)) : swap(swap(s.cells[k], "'" + lk.name + "'!", longName(lk)), lk.name + "!", longName(lk)); });
      if (lk.open) { lk.fresh = true; fill(doc); }   // as in Excel, a link to an open file is always up to date
      said = f + (lk.open ? " is open. The links use its newest values." : " is closed. Click a cell with a link: the formula has the full path now.");
      return "";
    }
    list = linked(doc);
    if (!list.length) { return "This workbook has no links."; }
    if (what === "refresh") {
      var was = JSON.stringify(doc.fixed.cells);
      lk.fresh = true; fill(doc);
      said = was === JSON.stringify(doc.fixed.cells) ? "The links are up to date. Nothing has changed in " + f + "." : "The links have the newest values from " + f + " now.";
      return "";
    }
    var sh = X.makeSheet(s.cells, doc.names, doc.fixed), vals = list.map(function (k) { return literal(sh.value(k)); });
    list.forEach(function (k, i) { if (vals[i] === null) { delete s.cells[k]; } else { s.cells[k] = vals[i].replace(/^'(?=\D)/, ""); } });
    lk.broken = true;   // so that a saved sheet keeps the values
    said = (list.length > 1 ? list.length + " links are" : "The link in " + list[0] + " is") + " broken. The value stays, but the formula is gone. You cannot undo this.";
    return "";
  }

  /* ---------- 4. Ranges that people can edit ---------- */
  function rangeAt(s, k) { return (s.er || []).filter(function (r) { return X.inBox(X.boxOf(r.box), k); }); }
  function canEdit(s, k) { return rangeAt(s, k).some(function (r) { return !r.pw || s.keys[r.title]; }); }   // on a protected sheet
  function rangeOp(s, op) {
    var i = -1;
    if (s.prot) { return "Unprotect the sheet first. Allow Edit Ranges works only while the sheet is not protected."; }
    s.er.forEach(function (r, n) { if (r.title.toUpperCase() === op.title.toUpperCase()) { i = n; } });
    if (op.del) { if (i < 0) { return "There is no range called " + op.title + "."; } s.er.splice(i, 1); said = "The range " + op.title + " is deleted."; return ""; }
    if (!op.title) { return "Type a title for the range, such as Team A."; }
    if (i >= 0) { return "There is a range called " + op.title + " already. Give each range its own title."; }
    s.er.push({ title: op.title, box: op.box, pw: op.pw || "" });
    said = op.title + " can edit " + op.box + (op.pw ? " with a password" : "") + ". This starts to work when you protect the sheet.";
    return "";
  }

  /* ---------- 5. Consolidate ----------
     op: { at: "A3", fn: "Sum", refs: [{ sheet, box }], top, left } */
  function source(doc, name) { return doc.src.filter(function (x) { return x.name.toUpperCase() === String(name).replace(/^'|'$/g, "").toUpperCase(); })[0]; }
  function same(t) { return String(t).trim().toUpperCase(); }
  function combine(fn, list) {
    var sum = list.reduce(function (a, b) { return a + b; }, 0);
    return Number((fn === "Sum" ? sum : fn === "Count" ? list.length : fn === "Average" ? sum / list.length : fn === "Max" ? Math.max.apply(null, list) : Math.min.apply(null, list)).toPrecision(15));
  }
  function consolidate(doc, s, op) {
    var at = X.parseRef(op.at), rows = [], cols = [], acc = {}, bad = "", put = [];
    if (!op.refs.length) { return "Add at least one range to All references first."; }
    function slot(list, id, text) { var n = -1; list.forEach(function (x, i) { if (x.id === id) { n = i; } }); if (n < 0) { list.push({ id: id, text: text }); n = list.length - 1; } return n; }
    op.refs.forEach(function (ref) {
      var from = source(doc, ref.sheet), b = X.boxOf(ref.box), sh;
      if (!from) { bad = "There is no sheet called " + ref.sheet + "."; return; }
      sh = X.makeSheet(from.n.cells);
      var val = function (c, r) { return sh.value(X.refKey(c, r)); }, text = function (c, r) { return X.display(val(c, r)); };
      for (var r = b.r1 + (op.top ? 1 : 0); r <= b.r2; r++) {
        var rt = op.left ? text(b.c1, r) : "";
        if (op.left && rt === "") { continue; }
        var ri = slot(rows, op.left ? same(rt) : r - b.r1, rt);
        for (var c = b.c1 + (op.left ? 1 : 0); c <= b.c2; c++) {
          var ct = op.top ? text(c, b.r1) : "", ci = slot(cols, op.top ? same(ct) : c - b.c1, ct), v = val(c, r);
          if (op.fn === "Count" ? v !== null && v !== "" : typeof v === "number") { (acc[ri + ":" + ci] = acc[ri + ":" + ci] || []).push(typeof v === "number" ? v : 0); }
        }
      }
    });
    if (bad) { return bad; }
    if (!Object.keys(acc).length) { return "Excel found no numbers to combine. Check the ranges and the two boxes under Use labels in."; }
    var r0 = at.row + (op.top ? 1 : 0), c0 = at.col + (op.left ? 1 : 0);
    if (r0 + rows.length - 1 > s.start.rows || c0 + cols.length - 1 > s.start.cols) { return "The summary has " + rows.length + " rows and " + cols.length + " columns of numbers. It does not fit below and to the right of " + op.at + ". Choose another cell first."; }
    if (op.top) { if (op.left) { put.push([X.refKey(at.col, at.row), ""]); } cols.forEach(function (x, i) { put.push([X.refKey(c0 + i, at.row), x.text]); }); }
    rows.forEach(function (y, i) {
      if (op.left) { put.push([X.refKey(at.col, r0 + i), y.text]); }
      cols.forEach(function (x, j) { var l = acc[i + ":" + j]; if (l) { put.push([X.refKey(c0 + j, r0 + i), String(combine(op.fn, l))]); } else if (op.left || op.top) { put.push([X.refKey(c0 + j, r0 + i), ""]); } });
    });
    put.forEach(function (x) { if (x[1] === "") { delete s.cells[x[0]]; } else { s.cells[x[0]] = x[1]; } });
    said = "The " + op.fn.toLowerCase() + " of " + op.refs.length + " range" + (op.refs.length > 1 ? "s" : "") + " starts at " + op.at + ". These are values, not formulas.";
    return "";
  }

  /* ---------- 6. Solution lines, changes and checks ---------- */
  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    var m, R = "([A-Za-z]{1,3}\\d+(?::[A-Za-z]{1,3}\\d+)?)", box = function (r) { var b = X.boxOf(r.toUpperCase()); return b ? X.boxText(b) : ""; };
    if ((m = /^Links: (close|open|refresh|break)$/i.exec(t))) { return { link: m[1].toLowerCase() }; }
    if ((m = /^Calculation (automatic|partial|manual)$/i.exec(t))) { return { mode: m[1].toLowerCase() }; }
    if ((m = /^Calculate (now|sheet)$/i.exec(t))) { return { now: m[1].toLowerCase() }; }
    if ((m = new RegExp("^Edit range " + R + " as ([^()]+?)(?: \\((\\S+)\\))?$", "i").exec(t))) { return box(m[1]) ? { range: { box: box(m[1]), title: m[2], pw: m[3] || "" } } : null; }
    if ((m = /^Delete edit range (.+)$/i.exec(t))) { return { range: { title: m[1], del: true } }; }
    if ((m = /^(Protect|Unprotect) sheet \((\S+)\)$/i.exec(t))) { return { prot: /^p/i.test(m[1]), pw: m[2] }; }
    if ((m = /^Password ([A-Za-z]{1,3}\d+): (\S+)$/i.exec(t))) { return { key: m[1].toUpperCase(), pw: m[2] }; }
    if (/^Consolidate /i.test(t)) {
      m = /^Consolidate to ([A-Za-z]{1,3}\d+): (Sum|Count|Average|Max|Min) of ([^;]+)(?:; ?(.+))?$/i.exec(t);
      if (!m) { return null; }
      var refs = m[3].split(/, ?/).map(function (x) { var i = x.lastIndexOf("!"); return { sheet: x.slice(0, i), box: box(x.slice(i + 1)) }; });
      return refs.every(function (x) { return x.sheet && x.box; }) ? { cons: { at: m[1].toUpperCase(), fn: m[2].charAt(0).toUpperCase() + m[2].slice(1).toLowerCase(), refs: refs, top: /top row/i.test(m[4] || ""), left: /left column/i.test(m[4] || "") } } : null;
    }
    return undefined;
  }
  var WRONG = "The password you supplied is not correct. Check that the Caps Lock key is off, and use the same capital letters.";
  function apply(doc, s, op) {
    said = "";
    if (op.link) { return linkOp(doc, s, op.link); }
    if (op.mode) { setMode(doc, op.mode); return ""; }
    if (op.now) {
      if (doc.calc === "manual") { calculate(doc, op.now === "sheet" ? doc.active : null); }
      var n = late(doc).length, AY = typeof window !== "undefined" ? window.ExcelArrays : globalThis.ExcelArrays, FX = typeof window !== "undefined" ? window.ExcelFunctions : globalThis.ExcelFunctions;
      var time = FX ? FX.tick(doc.sheets.map(function (x) { return x.cells; })) : "";
      if (time) { said = "Excel has calculated again. NOW shows the new time, " + time + "."; return ""; }
      said = doc.calc !== "manual" && AY && AY.redraw(doc.sheets.map(function (x) { return x.cells; })) ? "Excel has calculated again, so there are new random numbers." : doc.calc !== "manual" ? "Excel is in Automatic, so every answer is up to date already." : op.now === "sheet" && n ? "This sheet is calculated. Another sheet still has old answers." : "Every answer is up to date.";
      return "";
    }
    if (op.range) { return rangeOp(s, op.range); }
    if (has(op, "prot")) {
      if (op.prot) { s.prot = true; s.spw = op.pw || ""; s.keys = {}; return ""; }
      if (s.spw && op.pw !== s.spw) { return WRONG; }
      s.prot = false; s.spw = ""; s.keys = {};
      return "";
    }
    if (op.key) {
      var hit = rangeAt(s, op.key).filter(function (r) { return r.pw === op.pw; })[0];
      if (!hit) { return WRONG; }
      s.keys[hit.title] = true;
      said = "You can change " + hit.box + " now.";
      return "";
    }
    if (op.cons) { return s.prot ? "Unprotect the sheet first." : consolidate(doc, s, op.cons); }
    return "";
  }
  var CHECKS = ["uses_link", "calc_mode", "calculated", "edit_ranges", "sheet_password", "consolidated"];
  function check(c, s, doc, i) {
    var got = "", raw = s.cells[c.cell] || "", list = s.er || [];
    if (c.type === "uses_link") {
      if (!X.isFormula(raw)) { return { ok: false, got: c.cell + (raw === "" ? " is empty" : " holds " + raw + ", not a formula") }; }
      var i1 = c.ref.lastIndexOf("!"), want = X.sheetKey(c.ref.slice(0, i1)), cell = c.ref.slice(i1 + 1), toks = [];
      try { toks = X.tokenize(raw.slice(1)); } catch (e) { return { ok: false, got: raw }; }
      return { ok: toks.some(function (t, n) { var a = toks[n + 1], z = toks[n + 3]; return t.t === "sheet" && t.v === want && a && a.t === "ref" && a.v.replace(/\$/g, "") + (/:/.test(cell) && z ? ":" + String(z.v).replace(/\$/g, "") : "") === cell; }), got: c.cell + " holds " + raw };
    }
    if (c.type === "calc_mode") { var now = doc.calc || "automatic"; return { ok: now === c.is, got: "The setting is " + now.charAt(0).toUpperCase() + now.slice(1) + " now" }; }
    if (c.type === "calculated") {
      var sh = X.makeSheet(copy(shown(doc, i)), doc.names, other(doc, i)), b = X.boxOf(c.cell);
      X.boxKeys(b).some(function (k, n) {
        var w = c.is[Math.floor(n / c.is[0].length)][n % c.is[0].length], v = sh.value(k);
        if (!X.sameValue(v, w, 1e-9)) { got = k + " shows " + (X.display(v) || "nothing") + " but should show " + X.display(w); }
        return !!got;
      });
      return { ok: !got, got: got };
    }
    if (c.type === "edit_ranges") {
      c.is.some(function (w) {
        var r = list.filter(function (x) { return X.loose(x.title) === X.loose(w.title); })[0];
        if (!r) { got = "There is no range called " + w.title + " yet"; }
        else if (r.box !== w.box) { got = r.title + " is for " + r.box + ", not " + w.box; }
        else if (w.pw === false && r.pw) { got = r.title + " has a password, but it should not have one"; }
        else if (w.pw && !r.pw) { got = r.title + " has no password"; }
        else if (typeof w.pw === "string" && r.pw !== w.pw) { got = r.title + " has a different password"; }
        return !!got;
      });
      if (!got && list.length > c.is.length) { got = "There is a range that should not be there: " + list.filter(function (x) { return !c.is.some(function (w) { return X.loose(w.title) === X.loose(x.title); }); })[0].title; }
      return { ok: !got, got: got };
    }
    if (c.type === "sheet_password") { return { ok: s.prot && (c.is === true ? !!s.spw : s.spw === c.is), got: !s.prot ? "The sheet is not protected yet" : s.spw ? "The sheet has a different password" : "The sheet has no password" }; }
    var a = X.parseRef(c.cell), sh2 = X.makeSheet(s.cells, doc.names, other(doc, i)), at = function (col, r) { return sh2.value(X.refKey(col, r)); }, seen = {}, names = Object.keys(c.rows), cols = [];
    for (var j = 1; j <= c.cols.length; j++) { cols.push(X.loose(X.display(at(a.col + j, a.row)))); }
    c.cols.some(function (h) { if (cols.indexOf(X.loose(h)) === -1) { got = "The heading " + h + " is not in the row that starts at " + c.cell; } return !!got; });
    for (var r = 1; r <= names.length + 1 && !got; r++) {
      var t = X.display(at(a.col, a.row + r)), name = names.filter(function (q) { return X.loose(q) === X.loose(t); })[0];
      if (r > names.length) { if (t) { got = "There is one row too many: " + t; } break; }
      if (!name) { got = t ? "The label " + t + " should not be there" : "The summary has too few rows"; break; }
      if (seen[name]) { got = name + " is there twice"; break; }
      seen[name] = true;
      c.cols.forEach(function (h, q) {
        var v = at(a.col + 1 + cols.indexOf(X.loose(h)), a.row + r), w = c.rows[name][q];
        if (!got && !X.sameValue(v, w, 1e-9)) { got = name + " has " + (X.display(v) || "nothing") + " under " + h + ", but it should have " + (w === null ? "nothing" : X.display(w)); }
      });
    }
    return { ok: !got, got: got };
  }

  /* ---------- 7. On the page ----------
     c: what js/excel-course.js lets the advanced file use. h: { on, doc(), sheet(), run(op, said, what) } from js/excel-advanced.js */
  var count = 0;
  function attach(c, h) {
    var on = h.on, elx = c.elx, ctl = {}, words = c.sheet.words || [], calcBar = null, book = null, seenLate = 0, lay = "";
    function key() { var a = c.sel(); return X.refKey(a.col, a.row); }
    function field(text, el, cls) { var l = elx("label", "xl-panel-field" + (cls ? " " + cls : "")); l.appendChild(elx("span", null, text)); l.appendChild(el); return l; }
    function input(value, max) {
      var i = elx("input", "xl-dv-in"); i.type = "text"; i.value = value; i.maxLength = max; i.spellcheck = false;
      ["autocomplete", "autocorrect", "autocapitalize"].forEach(function (a) { i.setAttribute(a, "off"); });
      return i;
    }
    function onEnter(el, fn) { el.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); fn(); } }); }
    function note(t) { return elx("p", "xl-ce-note", t); }
    function ready() { return !c.editing() || c.commit(); }

    // --- Passwords: only the practice ones ---
    function badWord(t) { return t === "" || words.indexOf(t) !== -1 ? "" : "Use a practice password from the task" + (words.length ? ", such as " + words[0] : "") + ". Never type a real password here."; }
    function ask(title, text, fn) {
      c.panelOpen(title, "xl-pwbox");
      var P = c.panel(), pw = input("", 30);
      P.appendChild(elx("p", null, text)); P.appendChild(field("Password", pw));
      function ok() { var t = pw.value.trim(); if (t === "") { c.say("Type the password, then click OK.", true); pw.focus(); return; } if (fn(t)) { c.closePanel(false); c.focusGrid(); } else { pw.focus(); pw.select(); } }
      onEnter(pw, ok); c.panelButtons("OK", ok); pw.focus();
    }
    function askRange() {   // a click or typing on a locked cell that a password can open
      var k = key(), r = rangeAt(h.sheet(), k).filter(function (x) { return x.pw; })[0];
      if (!r) { return false; }
      ask("Unlock Range", "A cell you are trying to change is password protected. Enter the password to change this cell.", function (t) { return h.run({ key: k, pw: t }); });
      c.say(k + " needs the password for " + r.title + ".");
      return true;
    }
    function protect() {
      if (!ready()) { return; }
      var s = h.sheet();
      if (s.prot) {
        if (!s.spw) { h.run({ prot: false }, "The sheet is not protected now. Every cell can be changed."); return; }
        ask("Unprotect Sheet", "This sheet has a password.", function (t) { return h.run({ prot: false, pw: t }, "The sheet is not protected now. Every cell can be changed."); });
        return;
      }
      c.panelOpen("Protect Sheet", "xl-protbox");
      var P = c.panel(), pw = input("", 30);
      P.appendChild(field("Password to unprotect sheet (you can leave it empty)", pw));
      P.appendChild(note("People can change unlocked cells and the ranges in Allow Edit Ranges. Use only a practice password from the task. Never type a real password here."));
      function ok() {
        var t = pw.value.trim(), why = badWord(t);
        if (why) { c.say(why, true); pw.focus(); return; }
        c.closePanel(false);
        h.run({ prot: true, pw: t }, "The sheet is protected" + (t ? " with a password" : ". It has no password, so anyone can unprotect it") + ". Try to change a cell.");
        c.focusGrid();
      }
      onEnter(pw, ok); c.panelButtons("OK", ok); pw.focus();
    }
    function openRanges() {
      if (!ready()) { return; }
      if (h.sheet().prot) { c.say("Unprotect the sheet first. Allow Edit Ranges works only while the sheet is not protected.", true); return; }
      c.panelOpen("Allow Users to Edit Ranges", "xl-rangebox");
      var P = c.panel(), list = elx("ul", "xl-er-list"), row = elx("div", "xl-panel-row"), er = h.sheet().er;
      P.appendChild(elx("p", null, "Ranges unlocked by a password when sheet is protected:"));
      if (!er.length) { list.appendChild(elx("li", "xl-er-none", "No ranges yet. Select the cells, then add a range.")); }
      er.forEach(function (r) {
        var li = elx("li"), del = elx("button", "xl-rb xl-rb-adv", "Delete");
        li.appendChild(elx("strong", null, r.title)); li.appendChild(elx("span", null, "=" + abs(X.boxOf(r.box)))); li.appendChild(elx("span", null, r.pw ? "has a password" : "no password"));
        del.type = "button"; del.setAttribute("aria-label", "Delete the range " + r.title);
        del.addEventListener("click", function () { if (h.run({ range: { title: r.title, del: true } }, "", "the range is back")) { openRanges(); } });
        li.appendChild(del); list.appendChild(li);
      });
      P.appendChild(list);
      var set = elx("fieldset", "xl-panel-set"), title = input("", 30), refers = input("=" + abs(c.box()), 24), pw = input("", 30);
      set.appendChild(elx("legend", null, "New range"));
      row.appendChild(field("Title", title)); row.appendChild(field("Refers to cells", refers)); row.appendChild(field("Range password", pw)); set.appendChild(row);
      set.appendChild(note("Use only a practice password from the task. Never type a real password here."));
      P.appendChild(set);
      function ok() {
        var b = X.boxOf(refers.value.trim().replace(/^=/, "").replace(/\$/g, "").toUpperCase()), t = pw.value.trim(), why = badWord(t);
        if (!title.value.trim()) { c.say("Type a title for the range, such as Team A.", true); title.focus(); return; }
        if (!b || b.c2 > c.cfg.cols || b.r2 > c.cfg.rows) { c.say("Type the cells as a range, such as =$C$2:$C$5.", true); refers.focus(); return; }
        if (why) { c.say(why, true); pw.focus(); return; }
        if (h.run({ range: { title: title.value.trim(), box: X.boxText(b), pw: t } }, "", "the new range is gone")) { openRanges(); }
      }
      [title, refers, pw].forEach(function (x) { onEnter(x, ok); });
      var bar = c.panelButtons("Add range", ok), go = elx("button", "quiz-button pdf-secondary", "Protect Sheet\u2026");
      bar.lastChild.textContent = "Close";
      go.type = "button"; go.addEventListener("click", protect); bar.appendChild(go);
      title.focus({ preventScroll: true });
    }

    // --- Calculation Options ---
    function mode(m) {
      if (!ready()) { return; }
      h.run({ mode: m }, { automatic: "Automatic: every answer changes at once again.", partial: "Partial: like Automatic, but Data Tables wait. This sheet has no Data Tables.", manual: "Manual: the answers stay as they are until you press F9 or click Calculate Now." }[m]);
    }
    function now(what) { if (ready()) { h.run({ now: what }); } }
    if (on.calc) {
      c.root.addEventListener("keydown", function (e) { if (e.key === "F9" && !e.ctrlKey && !e.altKey && !e.metaKey) { e.preventDefault(); e.stopPropagation(); now(e.shiftKey ? "sheet" : "now"); } }, true);
    }

    // --- Workbook Links ---
    function link(what) {
      if (!ready()) { return; }
      if (what !== "break") { h.run({ link: what }); return; }
      if (!linked(h.doc()).length) { c.say("This workbook has no links.", true); return; }
      c.panelOpen("Break Links", "xl-panel--warn");
      c.panel().appendChild(elx("p", null, "Breaking links permanently converts formulas and external references to their existing values. You cannot undo this."));
      c.panelButtons("Break Links", function () { c.closePanel(false); h.run({ link: "break" }); c.focusGrid(); });
    }
    function paintLinks() {   // hides the tab of a closed file, and brings the newest values into its grid
      var d = h.doc(), lk = d.lk, f = parts(lk.name).file, tabs = c.root.querySelector(".xl-tabs");
      if (tabs) { tabs.hidden = !lk.open; }
      if (!c.cfg.lockAll) { ctl.shut.textContent = (lk.open ? "Close " : "Open ") + f; }
      if (JSON.stringify(c.cfg.other.cells) !== JSON.stringify(d.fixed.cells)) { c.cfg.other.cells = copy(d.fixed.cells); }
      c.root.querySelectorAll("[data-key2]").forEach(function (td) { td.firstChild.textContent = X.display(X.typedValue(d.fixed.cells[td.getAttribute("data-key2")])); });
    }

    /* --- Consolidate ---
       The sheets to combine are under the grid. While the box is open, a second copy of them is in the box, where a drag puts the range in Reference. */
    function viewer(pick) {
      var d = h.doc(), at = 0, el = elx("div", "xl-src"), tabs = elx("div", "xl-tabs"), wrap = elx("div", "xl-scroll xl-src-grid"), cells = {}, from = null, b = null, id = "xlsrc" + (++count);
      wrap.tabIndex = 0; wrap.setAttribute("role", "region");
      el.appendChild(wrap); el.appendChild(tabs);
      tabs.setAttribute("role", "group"); tabs.setAttribute("aria-label", "Sheets to combine");
      var btns = d.src.map(function (s, i) { var t = elx("button", "xl-tab", s.name); t.type = "button"; t.addEventListener("click", function () { show(i); }); tabs.appendChild(t); return t; });
      function mark() { Object.keys(cells).forEach(function (k) { cells[k].classList.toggle("is-refsel", !!b && X.inBox(b, k)); }); }
      function show(i) {
        var n = d.src[i].n, t = elx("table", "xl-grid"), cg = elx("colgroup"), hr = elx("tr"), hd = elx("thead"), bd = elx("tbody"), w = 44, sh = X.makeSheet(n.cells), cl, th, r, col;
        at = i; b = from = null; cells = {}; wrap.textContent = "";
        btns.forEach(function (x, q) { x.classList.toggle("is-on", q === i); x.setAttribute("aria-pressed", q === i ? "true" : "false"); });
        wrap.setAttribute("aria-label", "The " + d.src[i].name + " sheet. It cannot be changed here.");
        cg.appendChild(elx("col", "xl-col-head")); th = elx("th", "xl-corner"); th.setAttribute("aria-hidden", "true"); hr.appendChild(th);
        for (col = 1; col <= n.cols; col++) { cl = elx("col"); r = Number(n.widths[X.numToCol(col)]) || 84; w += r; cl.style.width = r + "px"; cg.appendChild(cl); th = elx("th", "xl-colhead", X.numToCol(col)); th.scope = "col"; hr.appendChild(th); }
        hd.appendChild(hr); t.style.width = w + "px";
        for (r = 1; r <= n.rows; r++) {
          var tr = elx("tr"), rh = elx("th", "xl-rowhead", String(r)); rh.scope = "row"; tr.appendChild(rh);
          for (col = 1; col <= n.cols; col++) {
            var k = X.refKey(col, r), v = n.cells[k] ? sh.value(k) : null, td = elx("td", "xl-cell is-given xl-k-" + (typeof v === "number" ? "number" : v === null ? "empty" : "text"));
            td.setAttribute("data-src", k); td.id = id + "-" + k; if ((n.fmt[k] || {}).b) { td.classList.add("is-bold"); }
            td.appendChild(elx("span", "xl-v", X.fmtValue(v, n.fmt[k], n.cells[k] || ""))); cells[k] = td; tr.appendChild(td);
          }
          bd.appendChild(tr);
        }
        t.appendChild(cg); t.appendChild(hd); t.appendChild(bd); wrap.appendChild(t);
      }
      function cellAt(x, y) { var e = document.elementFromPoint(x, y), td = e && e.closest && e.closest("td[data-src]"), k = td && td.getAttribute("data-src"); return k && cells[k] === td ? X.parseRef(k) : null; }
      function take(p, q) { b = { c1: Math.min(p.col, q.col), c2: Math.max(p.col, q.col), r1: Math.min(p.row, q.row), r2: Math.max(p.row, q.row) }; mark(); pick(X.quoteSheet(d.src[at].name) + "!" + abs(b)); }
      if (pick) {
        wrap.classList.add("is-pick");
        wrap.addEventListener("pointerdown", function (e) {
          var p = e.button === 0 && e.isPrimary !== false ? cellAt(e.clientX, e.clientY) : null, moved = false;
          if (!p) { return; }
          e.preventDefault();
          var again = from && b && b.c1 === b.c2 && b.r1 === b.r2 && (from.col !== p.col || from.row !== p.row), start = again ? from : p;   // a tap on the first cell and a tap on the last one also make a range
          from = p; take(start, p);
          function mv(ev) { var q = ev.pointerId === e.pointerId && cellAt(ev.clientX, ev.clientY); if (q && (moved || q.col !== p.col || q.row !== p.row)) { moved = true; take(p, q); } }
          function up(ev) { if (ev.pointerId !== e.pointerId) { return; } ["pointermove", "pointerup", "pointercancel"].forEach(function (n, i) { document.removeEventListener(n, i ? up : mv); }); }
          document.addEventListener("pointermove", mv); document.addEventListener("pointerup", up); document.addEventListener("pointercancel", up);
        });
      }
      show(0);
      return { el: el, clear: function () { b = from = null; mark(); } };
    }
    function openCons() {
      if (!ready()) { return; }
      var at = key(), refs = [], P, list = elx("ul", "xl-er-list xl-cons-list"), fn = elx("select", "xl-rsel"), ref = input("", 40), add = elx("button", "quiz-button pdf-secondary", "Add"), row = elx("div", "xl-panel-row"), row2 = elx("div", "xl-panel-row"), set = elx("fieldset", "xl-panel-set"), row3 = elx("div", "xl-panel-row");
      if (h.sheet().prot) { c.say("Unprotect the sheet first.", true); return; }
      c.panelOpen("Consolidate (the summary starts at " + at + ")", "xl-consbox"); P = c.panel();
      FNS.forEach(function (x) { var o = elx("option", null, x); o.value = x; fn.appendChild(o); });
      var view = viewer(function (t) { ref.value = t; });
      add.type = "button";
      row.appendChild(field("Function", fn)); P.appendChild(row);
      P.appendChild(note("Choose a sheet and drag over its cells, or " + (c.coarse ? "tap" : "click") + " the first cell and then the last cell. Then click Add."));
      P.appendChild(view.el);
      row2.appendChild(field("Reference", ref, "xl-cons-ref")); row2.appendChild(add); P.appendChild(row2);
      P.appendChild(elx("p", "xl-cons-head", "All references")); P.appendChild(list);
      set.appendChild(elx("legend", null, "Use labels in"));
      var ticks = ["Top row", "Left column"].map(function (t) { var l = elx("label", "xl-panel-choice"), i = elx("input"); i.type = "checkbox"; l.appendChild(i); l.appendChild(elx("span", null, t)); row3.appendChild(l); return i; });
      set.appendChild(row3); P.appendChild(set);
      function draw() {
        list.textContent = "";
        if (!refs.length) { list.appendChild(elx("li", "xl-er-none", "No ranges yet.")); }
        refs.forEach(function (r, i) {
          var li = elx("li"), del = elx("button", "xl-rb xl-rb-adv", "Delete"), t = X.quoteSheet(r.sheet) + "!" + abs(X.boxOf(r.box));
          del.type = "button"; del.setAttribute("aria-label", "Delete " + t); del.addEventListener("click", function () { refs.splice(i, 1); draw(); });
          li.appendChild(elx("span", null, t)); li.appendChild(del); list.appendChild(li);
        });
      }
      function put() {
        var t = ref.value.trim().replace(/^=/, ""), i = t.lastIndexOf("!"), src = i > 0 && source(h.doc(), t.slice(0, i)), b = i > 0 && X.boxOf(t.slice(i + 1).replace(/\$/g, "").toUpperCase());
        if (!src || !b) { c.say("Choose the cells on one of the sheets first, or type a reference such as " + X.quoteSheet(h.doc().src[0].name) + "!$A$1:$C$4.", true); return false; }
        if (refs.some(function (x) { return x.sheet === src.name && x.box === X.boxText(b); })) { c.say("This range is in the list already. Choose another sheet.", true); return false; }
        refs.push({ sheet: src.name, box: X.boxText(b) }); ref.value = ""; view.clear(); draw();
        c.say(src.name + " is in the list. Add the next sheet, or click OK.");
        return true;
      }
      add.addEventListener("click", put); onEnter(ref, put);
      function ok() {
        if (ref.value.trim() && !put()) { return; }
        if (h.run({ cons: { at: at, fn: fn.value, refs: refs, top: ticks[0].checked, left: ticks[1].checked } }, "", "the summary is gone")) { c.closePanel(false); c.focusGrid(); }
      }
      draw(); c.panelButtons("OK", ok); fn.focus({ preventScroll: true });
      c.say("Add the range from each sheet, choose the labels, then click OK.");
    }

    return {
      protect: protect, ask: askRange,
      ribbon: function (group, btn, pick) {
        var g;
        if (on.links) {
          g = group("Data > Workbook Links");
          ctl.shut = btn(g, "xl-rb-adv", "Close", "Close or open the source workbook", function () { link(h.doc().lk.open ? "close" : "open"); });
          btn(g, "xl-rb-adv", "Refresh all", "Workbook Links > Refresh all: get the newest values from the source", function () { link("refresh"); });
          btn(g, "xl-rb-adv", "Break all\u2026", "Workbook Links > Break all: change every link into its value", function () { link("break"); });
        }
        if (on.calc) {
          g = group("Formulas > Calculation");
          ctl.mode = pick(g, "xl-rs-nf", "Calculation Options", MODES, mode);
          btn(g, "xl-rb-adv", "Calculate Now", "Calculate Now (F9): work out every open workbook", function () { now("now"); });
          btn(g, "xl-rb-adv", "Calculate Sheet", "Calculate Sheet (Shift + F9): work out only this sheet", function () { now("sheet"); });
        }
        if (on.ranges) { g = group("Review > Protect"); ctl.er = btn(g, "xl-rb-adv", "Allow Edit Ranges\u2026", "Allow Edit Ranges: choose cells that people can change on a protected sheet", openRanges); ctl.prot = btn(g, "xl-rb-adv", "Protect Sheet\u2026", "Protect Sheet: turn on the locks", protect); }
        if (on.consol) { g = group("Data > Data Tools"); btn(g, "xl-rb-adv", "Consolidate\u2026", "Consolidate: combine ranges from several sheets. Click the cell for the summary first", openCons); }
      },
      refresh: function () {
        if (ctl.mode) { ctl.mode.value = h.doc().calc || "automatic"; }
        if (ctl.er) { ctl.er.disabled = h.sheet().prot; ctl.prot.textContent = h.sheet().prot ? "Unprotect Sheet" : "Protect Sheet\u2026"; }
      },
      place: function () {
        if (on.calc) { calcBar = elx("p", "xl-calcbar"); calcBar.setAttribute("role", "status"); c.root.appendChild(calcBar); }
        if (on.consol) {
          book = elx("div", "xl-src-book"); book.appendChild(elx("p", "xl-src-name", "The sheets to combine")); book.appendChild(viewer(null).el); c.root.appendChild(book);
          if (typeof MutationObserver !== "undefined") { new MutationObserver(function () { var p = c.panel(); book.hidden = !p.hidden && p.classList.contains("xl-consbox"); }).observe(c.panel(), { attributes: true }); }
        }
      },
      paint: function () {
        var d = h.doc();
        if (calcBar) { var n = late(d), man = d.calc === "manual"; calcBar.textContent = "Calculation: " + (man ? "Manual" : d.calc ? "Partial" : "Automatic") + (n.length ? ". Calculate: some answers are old." : ""); calcBar.classList.toggle("is-late", !!n.length); }
        if (d.lk && on.links) { paintLinks(); }
        if (on.ranges) { var s = h.sheet(); Object.keys(c.tds).forEach(function (k) { c.tds[k].classList.toggle("is-er", rangeAt(s, k).length > 0); }); }
      },
      help: function () {
        var t = c.coarse ? "tap" : "click";
        return (on.links ? " Workbook Links: refresh or break the links with the buttons above the sheet. You can also close and open the source file." : "") + (on.calc ? " Calculation: choose Manual, Automatic or Partial from the list. F9 calculates now." : "")
          + (on.ranges ? " Allow Edit Ranges: select the cells, then " + t + " the button. The cells of a range have a green corner here." : "") + (on.consol ? " Consolidate: " + t + " the first cell for the summary, then the button." : "");
      }
    };
  }

  var api = { use: function (lib) { X = lib; }, start: start, meta: meta, setMeta: setMeta, shown: shown, other: other, settle: settle, late: late, canEdit: canEdit, parseLine: parseLine, apply: apply, said: function () { return said; }, checks: CHECKS, check: check, attach: attach, WRONG: WRONG };
  if (typeof window !== "undefined") { window.ExcelTeam = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
