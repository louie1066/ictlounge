/* Excel Advanced (for A-Level IT): the extra spreadsheet parts that only the excel-advanced/ pages load, before js/excel-course.js.
   The ordinary sheet stays in js/excel-course.js; it calls this file (window.ExcelAdvanced) when a sheet has an "adv" list.

   A sheet's options (content/excel-advanced/section-N.json):
     "adv": any of  "f4"       the $ button and the F4 key: change A1 to $A$1, A$1, $A1 and back
                    "freeze"   View > Freeze Panes, Freeze Top Row, Freeze First Column, Unfreeze Panes
                    "notes"    Review > New Comment, New Note, Delete
                    "protect"  Format Cells > Protection (locked or unlocked) and Review > Protect Sheet
                    "book"     Review > Protect Workbook, and Rename Sheet
                    "input"    the Input Message part of the Data Validation box (the sheet also needs "valid": true)
                    "dates"    a Number Format list with Short date, Long date, Time and Custom; a cell with =DATE(...), =TIME(...) or a sum with
                               a date in it gets a date or time format when it is typed, as in Excel
                    "rules"    Conditional Formatting > New Rule > Use a formula (the sheet also needs "cond": true; one sheet only)
                    "import"   File > Open on a text file: "txt": {"name": "desk.txt", "lines": ["No;Name", "0041;Ana"]} shows the file above an empty sheet, and
                               the button opens the Text Import Wizard (delimiter, column types, preview) in one box
                    "split"    Data > Text to Columns          "dups"     Data > Remove Duplicates
                    "pvals"    Home > Paste > Values (the sheet also needs "fill": true for Copy; what is copied on one sheet can be pasted on the other)
                    "replace"  Home > Find & Select > Replace
                    With any of these five, every cell of the sheet can be changed.
                    "hide"     Home > Format > Hide & Unhide: Hide Rows and Unhide Rows
                    "outline"  Data > Outline: Group and Ungroup (rows only), with the 1 2 3, + and - buttons beside the row numbers
                    "subt"     Data > Outline > Subtotal, with Remove All (it needs "outline" too, and empty rows under the table for the new rows)
                    "pivot"    Insert > PivotTable and PivotChart (js/excel-pivot.js, which also explains "state": {"pivot": {...}}, its solution lines and checks)
                    "charts"   Insert > Charts with separate ranges, combo charts, axis scales and pie sectors (js/excel-charts.js, which also explains "state": {"chart": {...}}, its solution lines and checks)
                    "expcharts" Insert > Charts with Histogram, Box and Whisker, Waterfall, Funnel and Sunburst (js/excel-expert-charts.js, Excel Expert only)
                    "datacharts" the same file, with only Histogram and Scatter (Data Analysis Basic)
                    "goalseek" Data > Forecast > What-If Analysis > Goal Seek (js/excel-goalseek.js, which also explains its solution line and check)
                    "tables"   Insert > Table and Table Design (js/excel-tables.js, Excel Expert, which also explains "tables": {...}, its solution lines and checks)
                    "series", "flash", "codes", "manage"   Fill Series, Flash Fill, format codes and the Rules Manager (js/excel-entry.js, Excel Expert, which also explains them)
                    "links", "calc", "ranges", "consol"   Workbook Links, Calculation Options, Allow Edit Ranges and Consolidate (js/excel-team.js, Excel Expert, which also explains them)
                    "functions", "clock"   a Define Name box that takes a LAMBDA, and a line about the clock (js/excel-functions.js, Excel Expert, which also explains them)
                    "trace", "steps", "errors", "watch", "loops"   tracer arrows, Evaluate Formula, green triangles, the Watch Window and circular references (js/excel-audit.js, Excel Expert, which also explains them)
                    "scen", "dtable"   Scenario Manager and Data Tables (js/excel-whatif.js, Excel Expert, which also explains them)
                    With "outline", "subt", "pivot", "tables", "series" or "flash", every cell of the sheet can be changed as well.
     "state": {"fz": "B2", "unlocked": ["B4:B8"], "prot": true, "notes": {"B2": {"t": "note", "says": ["Text"]}}, "wprot": true,
              "groups": {"2:9": 1, "2:4": 2} (rows and their outline level), "hidden": [5, 6] (rows hidden by hand), "level": 2 (the level button that was clicked)}: how the sheet starts
     "other": {..., "edit": true}: the second sheet can be changed too. It takes "cells", "open", "target", "bold", "fmt", "dv", "widths" and "state".
              Names keep their sheet: "named": {"Rate": "Prices!B1"}.

   Solution lines: "Go to Prices", "Freeze panes at B2", "Freeze top row", "Freeze first column", "Unfreeze panes", "Unlock B4:B8", "Lock B4:B8",
     "Protect sheet", "Unprotect sheet", "Protect workbook", "Unprotect workbook", "Rename sheet Sheet2 to Prices", "Note on B2: text",
     "Comment on B2: text", "Reply on B2: text", "Delete note B2", "Input message B4:B8: Title | Text", "Format B2:B5: Custom dddd", "Format B2:B5: Time",
     "Highlight A2:D9: formula =$D2="Late" (red)",
     "Import: Semicolon, 1 Text, 3 Date DMY, 4 Skip" (the other columns are General; "one" treats delimiters in a row as one),
     "Split A2:A7 by Comma and Space, one, to B2, 1 Text" or "Split A2:A7 at 3, 5 to B2" (fixed width: break after these characters),
     "Remove duplicates A1:D9 by A, B" or "... by all" (row 1 of the range holds the headings), "Paste values C2:C7 to D2", "Copy Online!A2:C5 to A8",
     "Replace "Yr" with "Year" in D2:D9 (whole cell, match case)" ("in D2:D9" and the brackets can be left out),
     "Hide rows 3:4", "Unhide rows 1:9", "Group rows 2:5", "Ungroup rows 2:5", "Show level 2", "Close group 2:5", "Open group 2:5",
     "Subtotal A1:D9 at each change in B: Sum of C, D" (or Count, Average, Max, Min), "Remove subtotals A1:D13".
   Checks ("on": 2 looks at the second sheet): uses_ref ("refs": ["$A3", "B$2"] all appear, typed exactly so), uses_sheet ("sheet": "Prices"),
     values ("cell": "B4:D8", "is": rows of results, "formula": true, "exact": true if spaces and capitals must match, "show": "dd/mm/yyyy" to write dates and times in messages), shown ("cell": "B2:B5", "is": rows of
     what the cells must look like, such as [["Sunday"]]; the cells must still hold numbers), frozen ("at": "B2", or "" for none), note ("kind": "note" or "comment", "has", "replies"), no_note,
     unlocked ("cell": the only cells that are unlocked, such as "B4:B8"), sheet_protected, workbook_protected, sheet_name ("n": 1 or 2, "is"),
     input_message ("cell": every cell in the range shows a message), no_formulas ("cell": no cell in the range holds a formula),
     groups ("is": ["2:5", "7:9"], the groups at outline level 2, or at "level"; [] for none), rows_shown ("is": [1, 6, 11], the only rows with data that show).

   Pivot tables and pivot charts are in js/excel-pivot.js, exam charts are in js/excel-charts.js and Goal Seek is in js/excel-goalseek.js. All three must load first. Excel tables are in js/excel-tables.js and fast data entry is in js/excel-entry.js and team tools are in js/excel-team.js (all Excel Expert only).

   Parts: 1. State of the sheets   2. Solution lines   3. Checks   4. The sheet on the page
          1b. Data tools (Section 6): text files, Text to Columns, Remove Duplicates, Paste Values and Replace   1c. Hidden rows, groups and subtotals (Section 7) */
(function () {
  "use strict";
  var X = null;   // the helpers of js/excel-course.js
  var PV = typeof window !== "undefined" ? window.ExcelPivot : require("./excel-pivot.js");   // pivot tables and pivot charts (Section 7)
  var CX = typeof window !== "undefined" ? window.ExcelExamCharts : require("./excel-charts.js");   // exam charts (Section 8)
  var GS = typeof window !== "undefined" ? window.ExcelGoalSeek : require("./excel-goalseek.js");   // Goal Seek (Section 9)
  var TB = typeof window !== "undefined" ? window.ExcelTables : require("./excel-tables.js");   // Excel tables (Excel Expert only, so it can be missing)
  var EN = typeof window !== "undefined" ? window.ExcelEntry : require("./excel-entry.js");   // fast data entry (Excel Expert only, so it can be missing)
  var TM = typeof window !== "undefined" ? window.ExcelTeam : require("./excel-team.js");   // workbooks for a team (Excel Expert only, so it can be missing)
  var FX = typeof window !== "undefined" ? window.ExcelFunctions : globalThis.ExcelFunctions;   // LET, LAMBDA and working days (Excel Expert only, so it can be missing)
  var AY = typeof window !== "undefined" ? window.ExcelArrays : globalThis.ExcelArrays;   // dynamic arrays (Excel Expert only, so it can be missing)
  var AU = typeof window !== "undefined" ? window.ExcelAudit : globalThis.ExcelAudit;   // find and fix errors (Excel Expert only, so it can be missing)
  var WI = typeof window !== "undefined" ? window.ExcelWhatIf : globalThis.ExcelWhatIf;   // scenarios and Data Tables (Excel Expert only, so it can be missing)
  var EC = typeof window !== "undefined" ? window.ExcelExpertCharts : globalThis.ExcelExpertCharts;   // histogram, box and whisker, waterfall, funnel and sunburst charts (Excel Expert only, so it can be missing)
  function copy(v) { return JSON.parse(JSON.stringify(v)); }

  /* ---------- 1. State ----------
     doc: { tabs: ["Bookings", "Prices"], wprot, names, active (0 or 1), sheets: [{ cells, fmts, dv, fz, open (unlocked cells), prot, notes, w }] }
     fz is the cell below and to the right of the frozen part ("B2" freezes row 1 and column A), or "". */

  function startState(st) {
    st = st || {};
    var un = {}, notes = {};
    (st.unlocked || []).forEach(function (r) { X.boxKeys(X.boxOf(r)).forEach(function (k) { un[k] = true; }); });
    Object.keys(st.notes || {}).forEach(function (k) { notes[k] = { t: st.notes[k].t === "comment" ? "comment" : "note", says: (st.notes[k].says || []).slice() }; });
    var s = { fz: st.fz || "", un: un, prot: !!st.prot, notes: notes, lev: {}, hid: {}, shut: {} };
    Object.keys(st.groups || {}).forEach(function (k) { eachRow(k, function (r) { s.lev[r] = Math.max(s.lev[r] || 0, st.groups[k]); }); });
    (st.hidden || []).forEach(function (r) { s.hid[r] = true; });
    if (st.level) { showLevel(s, st.level); }
    if (st.shut) { s.shut = copy(st.shut); }   // the closed groups, as the notes scripts save them
    return s;
  }
  // How each sheet starts, in the form js/excel-course.js uses
  function parts(sheet) {
    var out = [X.normSheet(sheet)];
    if (sheet.other && sheet.other.edit) { out.push(X.normSheet(Object.assign({ cols: 1, rows: 1 }, sheet.other))); }
    var cols = Math.max.apply(null, out.map(function (p) { return p.cols; })), rows = Math.max.apply(null, out.map(function (p) { return p.rows; }));
    out.forEach(function (p) { p.cols = cols; p.rows = rows; if (hasData(p.adv.length ? p.adv : out[0].adv) && !p.lockAll) { p.open = Object.keys(p.cells); } });
    return out;
  }
  function start(sheet) {
    var ps = parts(sheet), ot = sheet.other, doc = {
      tabs: ps.length > 1 ? [String(ot.tab || "Sheet1"), String(ot.name)] : [String((ot && ot.tab) || "Sheet1")], wprot: !!(sheet.state && sheet.state.wprot), cf: X.startCf(sheet), names: copy(ps[0].named), active: 0,
      sheets: ps.map(function (p, i) { return Object.assign({ cells: copy(p.cells), fmts: copy(p.fmt), dv: copy(p.dv), start: p, flt: i ? null : X.startFilter(sheet) }, startState(i ? ot.state : sheet.state)); }),
      fixed: ps.length > 1 ? null : ps[0].other, txt: sheet.txt || null
    };
    doc.sheets[0].pv = PV.start(sheet.state && sheet.state.pivot, lister(doc, doc.sheets[0]));
    doc.sheets[0].cx = CX.start(sheet.state && sheet.state.chart);
    if (EC) { doc.sheets[0].ec = EC.start(sheet.state && sheet.state.expchart, lister(doc, doc.sheets[0])); }
    if (TM) { TM.start(doc, sheet); }
    if (AU) { AU.start(doc, sheet); }
    if (WI) { WI.start(doc, sheet); }
    return doc;
  }
  // Reads a list for a pivot table: lister(doc, s)("A1:D9") gives its rows of values. old: cells with the value they had before
  function lister(doc, s) {
    return function (box, old) {
      var b = X.boxOf(box), sh = X.makeSheet(Object.assign({}, s.cells, old || {}), doc.names, otherOf(doc, doc.sheets.indexOf(s))), out = [];
      for (var r = b.r1; r <= b.r2; r++) { var row = []; for (var c = b.c1; c <= b.c2; c++) { var v = sh.value(X.refKey(c, r)); row.push(v === null || v === undefined || typeof v === "number" || typeof v === "string" ? (v === undefined ? null : v) : X.display(v)); } out.push(row); }
      out.dt = [];   // the columns that hold dates (js/excel-pivot-plus.js groups them)
      out[0].forEach(function (h, i) { if (out.some(function (row, y) { var k = X.refKey(b.c1 + i, b.r1 + y); return y && typeof row[i] === "number" && X.dateKind(X.effFmt(s.fmts[k] || {}, s.cells[k])) === "date"; })) { out.dt.push(i); } });
      return out;
    };
  }
  // The other sheet, as makeSheet wants it (seen from sheet i)
  function otherOf(doc, i) {
    if (doc.sheets.length < 2) { return doc.fixed; }
    var o = doc.sheets[1 - i];
    return { key: doc.tabs[1 - i].toUpperCase(), name: doc.tabs[1 - i], tab: doc.tabs[i], file: false, live: true, cells: o.cells, fmts: o.fmts };
  }
  function prefix(doc, i) { return doc.sheets.length > 1 ? doc.tabs[i] + "!" : ""; }
  function tabNamed(doc, text) { var u = String(text).replace(/^'|'$/g, "").replace(/''/g, "'").toUpperCase(), hit = -1; doc.tabs.forEach(function (t, i) { if (t.toUpperCase() === u) { hit = i; } }); return hit; }

  // A sheet name in every formula and name changes with the sheet, as in Excel
  function renameIn(raw, from, to) {
    if (!X.isFormula(raw)) { return raw; }
    return raw.split(/("(?:[^"]|"")*")/).map(function (part, i) {
      return i % 2 ? part : part.replace(/('(?:[^']|'')+'|[A-Za-z_][A-Za-z0-9_.]*)!/g, function (all) { return X.sheetKey(all) === from.toUpperCase() ? X.quoteSheet(to) + "!" : all; });
    }).join("");
  }
  function sheetNameProblem(doc, i, text) {
    if (!text) { return "Type a name for the sheet."; }
    if (text.length > 31) { return "A sheet name can be at most 31 characters long."; }
    if (/[\\/?*[\]:]/.test(text)) { return "A sheet name cannot use any of these: \\ / ? * [ ] :"; }
    if (/^'|'$/.test(text)) { return "A sheet name cannot start or end with an apostrophe."; }
    if (doc.tabs.some(function (t, k) { return k !== i && t.toUpperCase() === text.toUpperCase(); })) { return "That name is already used. Each sheet needs a different name."; }
    return "";
  }

  /* ---------- 1b. Data tools ---------- */
  var DATA = ["import", "split", "dups", "pvals", "replace", "outline", "subt", "pivot", "tables", "series", "flash", "consol"];
  function hasData(adv) { return (adv || []).some(function (k) { return DATA.indexOf(k) !== -1; }); }
  var DELIMS = [["tab", "Tab", "\t"], ["semicolon", "Semicolon", ";"], ["comma", "Comma", ","], ["space", "Space", " "]];
  var COLTYPES = [["general", "General"], ["text", "Text"], ["date dmy", "Date: DMY"], ["date mdy", "Date: MDY"], ["date ymd", "Date: YMD"], ["skip", "Do not import (skip)"]];

  /* One line of text in fields. how: { delims: [";"], one: true if delimiters in a row count as one } or { at: [3, 5] } (break after these characters).
     Text in double quotes stays together, even with a delimiter in it (the wizard's text qualifier). */
  function fields(line, how) {
    var out = [], i = 0, cur = "", n;
    if (how.at) {
      how.at.concat([line.length]).forEach(function (to) { if (to > i || !out.length) { out.push(line.slice(i, to).trim()); i = Math.max(i, to); } });
      return out;
    }
    var is = function (c) { return c !== "" && how.delims.indexOf(c) !== -1; };
    for (;;) {
      if (cur === "" && line.charAt(i) === '"' && (n = /^"((?:[^"]|"")*)"/.exec(line.slice(i)))) { cur = n[1].replace(/""/g, '"'); i += n[0].length; }
      while (i < line.length && !is(line.charAt(i))) { cur += line.charAt(i); i++; }
      out.push(cur); cur = "";
      if (i >= line.length) { return out; }
      i++;
      while (how.one && is(line.charAt(i))) { i++; }
      if (how.one && i >= line.length) { return out; }
    }
  }
  function asText(t) { return t === "" || typeof X.typedValue(t) === "string" && !/^['=]/.test(t) ? t : "'" + t; }   // what is typed to keep t as text
  function toCell(t, type) {   // what goes in the cell for a field of this type
    var m, k = String(type || "general"), y, mo, d;
    if (k === "text") { return asText(t); }
    if (k.slice(0, 4) === "date" && (m = /^\s*(\d{1,4})[/.\- ](\d{1,2})[/.\- ](\d{1,4})\s*$/.exec(t))) {
      y = m[k === "date ymd" ? 1 : 3]; mo = m[k === "date mdy" ? 1 : 2]; d = m[k === "date dmy" ? 1 : k === "date mdy" ? 2 : 3];
      var raw = ("0" + d).slice(-2) + "/" + ("0" + mo).slice(-2) + "/" + y;
      return typeof X.typedValue(raw) === "number" ? raw : asText(t);   // a month 25 is no date, so it stays as text
    }
    return /^\s*0\d+\s*$/.test(t) ? String(+t) : t;   // General: 0041 becomes the number 41
  }
  function shownAt(s, sh, k) { return X.fmtValue(sh.value(k), s.fmts[k], s.cells[k] || ""); }
  function put(s, k, raw, fmt) {
    if (raw === "" || raw == null) { delete s.cells[k]; } else { s.cells[k] = raw; }
    if (fmt !== undefined) { if (fmt && Object.keys(fmt).length) { s.fmts[k] = copy(fmt); } else { delete s.fmts[k]; } }
  }
  // The cells that a split fills: { list: [[key, raw]], clash: [cells with other data in them], why }
  function splitPlan(doc, op) {
    var s = doc.sheets[doc.active], b = X.boxOf(op.box), to = X.parseRef(op.to || X.refKey(b.c1, b.r1)), list = [], clash = [];
    if (b.c1 !== b.c2) { return { why: "Text to Columns works on one column at a time. Select cells in one column only." }; }
    var sh = X.makeSheet(s.cells, doc.names, otherOf(doc, doc.active)), any = false;
    for (var r = b.r1; r <= b.r2; r++) {
      var t = shownAt(s, sh, X.refKey(b.c1, r)), at = to.col;
      if (t === "") { continue; }
      any = true;
      fields(t, op.how).forEach(function (f, i) {
        var ty = op.types[i + 1];
        if (ty === "skip") { return; }
        var k = X.refKey(at, to.row + r - b.r1), src = at === b.c1 && to.row === b.r1;
        if (!src && (s.cells[k] || "") !== "") { clash.push(k); }
        list.push([k, toCell(f, ty), at, to.row + r - b.r1]);
        at++;
      });
    }
    if (!any) { return { why: "The selected cells are empty. Select the cells with the text to split." }; }
    if (list.some(function (x) { return x[2] > s.start.cols || x[3] > s.start.rows; })) { return { why: "The split data does not fit on this small sheet. Choose another Destination." }; }
    return { list: list, clash: clash };
  }
  function regionAt(s, key) { var r = X.parseRef(key); return X.currentRegion(s.cells, r.col, r.row, s.start.cols, s.start.rows); }
  function finder(rep) {   // what Replace looks for: * and ? are wildcards, ~ in front makes them ordinary
    var src = rep.find.replace(/~[*?~]|[.+^${}()|[\]\\*?]/g, function (c) { return c === "*" ? "[\\s\\S]*" : c === "?" ? "[\\s\\S]" : "\\" + c.slice(-1); });
    return new RegExp(rep.whole ? "^(?:" + src + ")$" : src, rep.whole ? (rep.cased ? "" : "i") : (rep.cased ? "g" : "gi"));
  }
  function dataOp(doc, op) {
    var s = doc.sheets[doc.active], sh, b;
    doc.said = "";
    if (op.imp) {
      if (!doc.txt) { return "There is no text file to open here."; }
      Object.keys(s.cells).forEach(function (k) { delete s.cells[k]; });
      doc.txt.lines.forEach(function (line, r) {
        var c = 1;
        fields(line, op.imp.how).forEach(function (f, i) {
          var ty = op.imp.types[i + 1];
          if (ty === "skip") { return; }
          if (c <= s.start.cols && r < s.start.rows) { put(s, X.refKey(c, r + 1), toCell(f, ty)); }
          c++;
        });
      });
      return "";
    }
    if (op.split) {
      var plan = splitPlan(doc, op.split);
      if (plan.why) { return plan.why; }
      plan.list.forEach(function (x) { put(s, x[0], x[1]); });
      return "";
    }
    if (op.dup) {
      b = X.boxOf(op.dup.box); sh = X.makeSheet(s.cells, doc.names, otherOf(doc, doc.active));
      var seen = {}, keep = [], gone = 0, r, c;
      for (r = b.r1 + (op.dup.head ? 1 : 0); r <= b.r2; r++) {
        var sig = [];
        for (c = b.c1; c <= b.c2; c++) { if (!op.dup.cols || op.dup.cols.indexOf(X.numToCol(c)) !== -1) { sig.push(shownAt(s, sh, X.refKey(c, r)).toLowerCase()); } }
        sig = sig.join("\u0001");
        if (seen[sig]) { gone++; } else { seen[sig] = true; keep.push(r); }
      }
      if (!gone) { doc.said = "No duplicate values found."; return ""; }
      var was = { cells: copy(s.cells), fmts: copy(s.fmts) };
      for (r = b.r1 + (op.dup.head ? 1 : 0); r <= b.r2; r++) {
        var from = keep[r - b.r1 - (op.dup.head ? 1 : 0)];
        for (c = b.c1; c <= b.c2; c++) {
          var raw = from ? was.cells[X.refKey(c, from)] || "" : "";
          put(s, X.refKey(c, r), X.isFormula(raw) ? X.shiftFormula(raw, 0, r - from) : raw, from ? was.fmts[X.refKey(c, from)] || null : null);
        }
      }
      doc.said = gone + " duplicate value" + (gone > 1 ? "s" : "") + " found and removed. " + keep.length + " unique value" + (keep.length > 1 ? "s remain." : " remains.");
      return "";
    }
    if (op.cp) {
      var i = op.cp.sheet == null ? doc.active : typeof op.cp.sheet === "number" ? op.cp.sheet : tabNamed(doc, op.cp.sheet), o = doc.sheets[i], to = X.parseRef(op.cp.to), list = [];
      if (!o) { return "There is no sheet called " + op.cp.sheet + "."; }
      b = X.boxOf(op.cp.box); sh = X.makeSheet(o.cells, doc.names, otherOf(doc, i));
      X.boxKeys(b).forEach(function (k) {
        var p = X.parseRef(k), at = X.refKey(to.col + p.col - b.c1, to.row + p.row - b.r1), raw2 = o.cells[k] || "", v = sh.value(k);
        if (op.cp.vals) { list.push([at, v === null ? "" : typeof v === "string" ? asText(v) : typeof v === "number" ? (X.dateKind(X.effFmt(o.fmts[k], raw2)) && !X.isFormula(raw2) ? raw2 : String(v)) : X.display(v)]); }
        else { list.push([at, X.shiftFormula(raw2, to.col - b.c1, to.row - b.r1), o.fmts[k] || null]); }
      });
      list.forEach(function (x) { put(s, x[0], x[1], x[2]); });
      return "";
    }
    var re = finder(op.rep), n = 0;
    (op.rep.box ? X.boxKeys(X.boxOf(op.rep.box)) : Object.keys(s.cells)).forEach(function (k) {
      var raw3 = s.cells[k] || "", q = raw3.charAt(0) === "'" ? "'" : "", t = raw3.slice(q.length), now;
      if (raw3 === "") { return; }
      re.lastIndex = 0;
      now = t.replace(re, function (all) { return all === "" ? "" : op.rep.by; });
      if (now !== t) { put(s, k, now === "" ? "" : q ? asText(now) : now); n++; }
    });
    if (!n) { return "We couldn't find \u201c" + op.rep.find + "\u201d" + (op.rep.box ? " in " + op.rep.box : "") + ". Check the spelling and the two boxes."; }
    doc.said = "All done. " + n + (n > 1 ? " cells" : " cell") + " changed.";
    return "";
  }

  /* ---------- 1c. Hidden rows, groups and subtotals ----------
     As in Excel, each row has an outline level: lev {row: 1 to 7} (no entry: not in a group). A group is a run of rows with the same level or a
     deeper one. shut {"1:9": true} holds the closed groups (level : last row), and hid {row: true} the rows hidden by hand. */
  var MAXLEV = 7, SUBFNS = [["Sum", 9, "Total"], ["Count", 3, "Count"], ["Average", 1, "Average"], ["Max", 4, "Max"], ["Min", 5, "Min"]];
  function eachRow(text, fn) { var p = String(text).split(":").map(Number); for (var r = Math.min(p[0], p[p.length - 1]); r <= Math.max(p[0], p[p.length - 1]); r++) { fn(r); } }
  function deepest(s) { return Math.max.apply(null, [0].concat(Object.keys(s.lev).map(function (r) { return s.lev[r]; }))); }
  function groupsAt(s, L) {   // [{a: first row, b: last row}]
    var out = [], g = null;
    Object.keys(s.lev).map(Number).sort(function (a, b) { return a - b; }).forEach(function (r) {
      if (s.lev[r] < L) { return; }
      if (g && g.b === r - 1) { g.b = r; } else { g = { a: r, b: r }; out.push(g); }
    });
    return out;
  }
  function handRows(s) {   // the rows that groups and Hide Rows keep out of sight
    var out = copy(s.hid), L;
    for (L = deepest(s); L; L--) { groupsAt(s, L).forEach(function (g) { if (s.shut[L + ":" + g.b]) { for (var r = g.a; r <= g.b; r++) { out[r] = true; } } }); }
    return out;
  }
  function showLevel(s, n) {   // the 1, 2 and 3 buttons
    s.shut = {};
    Object.keys(s.lev).forEach(function (r) { delete s.hid[r]; });
    for (var L = Math.max(1, n); L <= deepest(s); L++) { groupsAt(s, L).forEach(function (g) { s.shut[L + ":" + g.b] = true; }); }
  }
  function tidy(s) {   // a closed group that is no longer there is forgotten
    var keep = {};
    for (var L = 1; L <= deepest(s); L++) { groupsAt(s, L).forEach(function (g) { var k = L + ":" + g.b; if (s.shut[k]) { keep[k] = true; } }); }
    s.shut = keep;
  }
  function isSub(raw) { return X.isFormula(raw || "") && /(^|[^A-Za-z0-9_.])SUBTOTAL\s*\(/i.test(raw); }
  function subRows(s, b) {   // the rows of box b that the Subtotal box made: a label in bold and a SUBTOTAL formula
    var out = [], r, c, f, lab;
    for (r = b.r1 + 1; r <= b.r2; r++) {
      f = lab = false;
      for (c = b.c1; c <= b.c2; c++) { var k = X.refKey(c, r); if (isSub(s.cells[k])) { f = true; } else if (/ (Total|Count|Average|Max|Min)$/.test(s.cells[k] || "")) { lab = true; } }
      if (f && lab) { out.push(r); }
    }
    return out;
  }
  function dropSubs(s, b) {
    var rows = subRows(s, b);
    rows.slice().reverse().forEach(function (r) { X.insDelCells(s, "row", r, "del", s.start.cols, s.start.rows); });
    s.lev = {}; s.shut = {}; s.hid = {};
    return { c1: b.c1, c2: b.c2, r1: b.r1, r2: b.r2 - rows.length, gone: rows.length };
  }
  function lineOp(doc, op) {
    var s = doc.sheets[doc.active], r, L, hit, was;
    doc.said = "";
    if (op.hide) { eachRow(op.hide.rows, function (q) { if (op.hide.on) { s.hid[q] = true; } else { delete s.hid[q]; } }); if (!op.hide.on) { eachRow(op.hide.rows, function (q) { for (L = 1; L <= deepest(s); L++) { groupsAt(s, L).forEach(function (g) { if (q >= g.a && q <= g.b) { delete s.shut[L + ":" + g.b]; } }); } }); } return ""; }
    if (op.group) {
      hit = false; was = "";
      eachRow(op.group.rows, function (q) {
        if (op.group.on) { if ((s.lev[q] || 0) >= MAXLEV) { was = "Excel can only make eight outline levels."; } if (q >= s.start.rows) { was = "Leave at least one row under the group for its \u2212 button."; } }
        else if (s.lev[q]) { hit = true; }
      });
      if (was) { return was; }
      if (!op.group.on && !hit) { return "These rows are not in a group."; }
      eachRow(op.group.rows, function (q) { var n = (s.lev[q] || 0) + (op.group.on ? 1 : -1); if (n > 0) { s.lev[q] = n; } else { delete s.lev[q]; } });
      tidy(s);
      return "";
    }
    if (op.level) { if (op.level > deepest(s) + 1) { return "There is no level " + op.level + " here."; } showLevel(s, op.level); return ""; }
    if (op.tog) {   // {rows: "2:5", open} or {at: "1:9"} from a + or - button
      if (op.tog.at) { if (s.shut[op.tog.at]) { delete s.shut[op.tog.at]; } else { s.shut[op.tog.at] = true; } return ""; }
      for (L = deepest(s); L; L--) { hit = groupsAt(s, L).filter(function (g) { return g.a + ":" + g.b === op.tog.rows; })[0]; if (hit) { break; } }
      if (!hit) { return "There is no group " + op.tog.rows + "."; }
      if (op.tog.open) { delete s.shut[L + ":" + hit.b]; } else { s.shut[L + ":" + hit.b] = true; }
      return "";
    }
    if (s.flt) { return "Turn the filter off first. Excel adds the subtotals to every row of the list."; }
    var b = X.boxOf(op.sub.box);
    if (op.sub.off) {
      b = dropSubs(s, b);
      if (!b.gone) { return "There are no subtotals here to remove."; }
      doc.said = "The subtotals and the groups are gone. Your data is still here.";
      return "";
    }
    // Everything is tried on a copy first, so a problem leaves the sheet as it was
    var t = { cells: copy(s.cells), fmts: copy(s.fmts), start: s.start, lev: {}, hid: {}, shut: {} }, by = X.parseRef(op.sub.by + "1").col, fn = SUBFNS.filter(function (x) { return x[0] === op.sub.fn; })[0];
    b = dropSubs(t, b);
    var sh = X.makeSheet(t.cells, doc.names, otherOf(doc, doc.active)), groups = [], c;
    for (c = b.c1; c <= b.c2; c++) { if (!shownAt(t, sh, X.refKey(c, b.r1))) { return "Every column needs a heading in the first row of the list."; } }
    if (b.r2 <= b.r1) { return "Click a cell inside the list first."; }
    if (op.sub.cols.indexOf(op.sub.by) !== -1) { return "On this page, the names of the subtotals go in column " + op.sub.by + ". Tick a different column to add the subtotals to."; }
    for (r = b.r1 + 1; r <= b.r2; r++) {
      var v = shownAt(t, sh, X.refKey(by, r)), g = groups[groups.length - 1];
      if (g && g.v.toLowerCase() === v.toLowerCase()) { g.b = r; } else { groups.push({ v: v, a: r, b: r }); }
    }
    var need = groups.length + 1, last = Math.max.apply(null, Object.keys(t.cells).map(function (k) { return X.parseRef(k).row; }));
    if (last + need > s.start.rows) { return "There is not enough room for " + need + " more rows on this small sheet."; }
    var put1 = function (row, label, a, z) {
      X.insDelCells(t, "row", row, "ins", s.start.cols, s.start.rows);
      t.cells[X.refKey(by, row)] = label; t.fmts[X.refKey(by, row)] = { b: true };
      op.sub.cols.forEach(function (C) {
        t.cells[C + row] = "=SUBTOTAL(" + fn[1] + "," + C + a + ":" + C + z + ")";
        if (t.fmts[C + z] && fn[0] !== "Count") { t.fmts[C + row] = copy(t.fmts[C + z]); }
      });
    };
    groups.forEach(function (x, i) {
      put1(x.b + i + 1, x.v + " " + fn[2], x.a + i, x.b + i);
      for (r = x.a + i; r <= x.b + i; r++) { t.lev[r] = 2; }
      t.lev[x.b + i + 1] = 1;
    });
    put1(b.r2 + groups.length + 1, "Grand " + fn[2], b.r1 + 1, b.r2 + groups.length - 1);
    [["cells", t.cells], ["fmts", t.fmts]].forEach(function (x) { Object.keys(s[x[0]]).forEach(function (k) { delete s[x[0]][k]; }); Object.assign(s[x[0]], x[1]); });
    s.lev = t.lev; s.hid = {}; s.shut = {};
    doc.said = groups.length + " subtotal" + (groups.length > 1 ? "s" : "") + " and a grand total added. Click 1, 2 or 3 beside the column letters to choose how much shows.";
    return "";
  }

  /* Applies one change to doc. Returns "" or a sentence that says why Excel would not do it. */
  function applyOp(doc, op) {
    var s = doc.sheets[doc.active], i;
    if ("go" in op) { i = tabNamed(doc, op.go); if (i < 0) { return "There is no sheet called " + op.go + "."; } doc.active = i; return ""; }
    if ("fz" in op) { s.fz = op.fz; return ""; }
    if ("wprot" in op) { doc.wprot = op.wprot; return ""; }
    if (op.rename) {
      if (doc.wprot) { return "Workbook is protected and cannot be changed."; }
      i = tabNamed(doc, op.rename.from);
      var why = i < 0 ? "There is no sheet called " + op.rename.from + "." : sheetNameProblem(doc, i, op.rename.to);
      if (why) { return why; }
      var old = doc.tabs[i];
      doc.sheets.forEach(function (sh) { Object.keys(sh.cells).forEach(function (k) { sh.cells[k] = renameIn(sh.cells[k], old, op.rename.to); }); });
      Object.keys(doc.names).forEach(function (k) { var p = X.nameParts(doc.names[k]); if (p.sheet && p.sheet.toUpperCase() === old.toUpperCase()) { doc.names[k] = op.rename.to + "!" + p.box; } });
      doc.tabs[i] = op.rename.to;
      return "";
    }
    if (op.tm) { return TM.apply(doc, s, op.tm); }
    if (op.au) { return AU.apply(doc, s, op.au); }
    if (op.wi) { return WI.apply(doc, s, op.wi); }
    if ("prot" in op) { if (!op.prot && s.spw) { return TM.WRONG; } s.prot = op.prot; return ""; }
    if (s.prot) { return PROTECTED; }
    if (op.pv) { return PV.apply(s, op.pv, lister(doc, s)); }
    if (op.cx) { return CX.apply(s, op.cx, lister(doc, s)); }
    if (op.ec) { return EC.apply(s, op.ec, lister(doc, s)); }
    if (op.gs) { return GS.apply(s, op.gs, doc.names, otherOf(doc, doc.active)); }
    if (op.tb) { return TB.apply(s, op.tb, doc.names, { cols: s.start.cols, rows: s.start.rows }, op.at); }
    if (op.en) { return EN.apply(s, op.en, doc, { cols: s.start.cols, rows: s.start.rows }); }
    if (op.imp || op.split || op.dup || op.cp || op.rep) { return dataOp(doc, op); }
    if (op.hide || op.group || op.sub || op.level || op.tog) { return lineOp(doc, op); }
    if (op.lock) { X.boxKeys(X.boxOf(op.lock.box)).forEach(function (k) { if (op.lock.on) { delete s.un[k]; } else { s.un[k] = true; } }); return ""; }
    if (op.note) {
      if (op.note.reply) {
        if (!s.notes[op.note.at] || s.notes[op.note.at].t !== "comment") { return "Only a comment can have a reply."; }
        s.notes[op.note.at].says.push(op.note.text);
      } else { s.notes[op.note.at] = { t: op.note.t, says: [op.note.text] }; }
      return "";
    }
    if (op.unnote) { delete s.notes[op.unnote]; return ""; }
    if (op.input) {
      var have = null;
      s.dv.forEach(function (r) { if (r.range === op.input.range) { have = r; } });
      s.dv = X.dvPut(s.dv, Object.assign({}, have || { range: op.input.range, type: "any" }, { ititle: op.input.title, imsg: op.input.text }));
      return "";
    }
    return "";
  }
  var DATE_FMTS = [["general", "General"], ["number", "Number"], ["currency", "Currency"], ["percent", "Percentage"], ["shortdate", "Short date"], ["longdate", "Long date"], ["time", "Time"], ["custom", "Custom"]];
  var PROTECTED = "The cell you're trying to change is on a protected sheet. To make a change, unprotect the sheet.";

  /* ---------- 2. Solution lines ---------- */

  // An op, null (a line of this kind with a mistake in it) or undefined (not one of these lines)
  function parseLine(line) {
    var m, t = String(line).trim(), R = "([A-Za-z]{1,3}\\d+(?::[A-Za-z]{1,3}\\d+)?)";
    var box = function (r) { var b = X.boxOf(r.toUpperCase()); return b ? X.boxText(b) : ""; };
    var pl = EC ? EC.parseLine(t) : undefined;
    if (pl !== undefined) { return pl; }
    pl = PV.parseLine(t);
    if (pl !== undefined) { return pl; }
    pl = CX.parseLine(t);
    if (pl !== undefined) { return pl; }
    pl = GS.parseLine(t);
    if (pl !== undefined) { return pl && { gs: pl }; }
    pl = TB ? TB.parseLine(t) : undefined;
    if (pl !== undefined) { return pl && { tb: pl }; }
    pl = EN ? EN.parseLine(t) : undefined;
    if (pl !== undefined) { return pl && { en: pl }; }
    pl = TM ? TM.parseLine(t) : undefined;
    if (pl !== undefined) { return pl && { tm: pl }; }
    pl = AU ? AU.parseLine(t) : undefined;
    if (pl !== undefined) { return pl && { au: pl }; }
    pl = WI ? WI.parseLine(t) : undefined;
    if (pl !== undefined) { return pl && { wi: pl }; }
    if ((m = /^Go to (.+)$/i.exec(t))) { return { go: m[1] }; }
    if ((m = /^Freeze panes at ([A-Za-z]{1,3}\d+)$/i.exec(t))) { return X.parseRef(m[1]) && m[1].toUpperCase() !== "A1" ? { fz: m[1].toUpperCase() } : null; }
    if (/^Freeze top row$/i.test(t)) { return { fz: "A2" }; }
    if (/^Freeze first column$/i.test(t)) { return { fz: "B1" }; }
    if (/^Unfreeze panes$/i.test(t)) { return { fz: "" }; }
    if (/^Freeze\s/i.test(t)) { return null; }
    if ((m = new RegExp("^(Lock|Unlock) " + R + "$", "i").exec(t))) { return box(m[2]) ? { lock: { box: box(m[2]), on: /^l/i.test(m[1]) } } : null; }
    if ((m = /^(Protect|Unprotect) (sheet|workbook)$/i.exec(t))) { var on = /^p/i.test(m[1]); return /^s/i.test(m[2]) ? { prot: on } : { wprot: on }; }
    if ((m = /^Rename sheet (.+?) to (.+)$/i.exec(t))) { return { rename: { from: m[1], to: m[2] } }; }
    if ((m = /^(Note|Comment|Reply) on ([A-Za-z]{1,3}\d+): (.+)$/i.exec(t))) { return { note: { at: m[2].toUpperCase(), t: m[1].toLowerCase() === "note" ? "note" : "comment", reply: /^r/i.test(m[1]), text: m[3] } }; }
    if ((m = /^Delete (?:note|comment) ([A-Za-z]{1,3}\d+)$/i.exec(t))) { return { unnote: m[1].toUpperCase() }; }
    if ((m = new RegExp("^Input message " + R + ": (?:(.*?) \\| )?(.+)$", "i").exec(t))) { return box(m[1]) ? { input: { range: box(m[1]), title: m[2] || "", text: m[3] } } : null; }
    if ((m = /^(Hide|Unhide) rows (\d+:\d+)$/i.exec(t))) { return { hide: { rows: m[2], on: /^h/i.test(m[1]) } }; }
    if ((m = /^(Group|Ungroup) rows (\d+:\d+)$/i.exec(t))) { return { group: { rows: m[2], on: /^g/i.test(m[1]) } }; }
    if ((m = /^Show level (\d)$/i.exec(t))) { return { level: Number(m[1]) }; }
    if ((m = /^(Close|Open) group (\d+:\d+)$/i.exec(t))) { return { tog: { rows: m[2], open: /^o/i.test(m[1]) } }; }
    if ((m = new RegExp("^Remove subtotals " + R + "$", "i").exec(t))) { return box(m[1]) ? { sub: { box: box(m[1]), off: true } } : null; }
    if ((m = new RegExp("^Subtotal " + R + " at each change in ([A-Za-z]{1,3}): (Sum|Count|Average|Max|Min) of ([A-Za-z]{1,3}(?:, ?[A-Za-z]{1,3})*)$", "i").exec(t))) {
      return box(m[1]) ? { sub: { box: box(m[1]), by: m[2].toUpperCase(), fn: m[3].charAt(0).toUpperCase() + m[3].slice(1).toLowerCase(), cols: m[4].toUpperCase().split(/, ?/) } } : null;
    }
    if (/^(Hide rows|Unhide rows|Group rows|Ungroup rows|Show level|Remove subtotals|Subtotal) /i.test(t)) { return null; }
    if (/^(Import:|Split |Remove duplicates |Paste values |Copy |Replace ")/i.test(t)) { return parseDataLine(t, R, box); }
    return undefined;
  }
  // "1 Text, 3 Date DMY" -> { types: {1: "text", 3: "date dmy"}, rest: [the other parts] }, or null
  function readTypes(parts) {
    var out = { types: {}, rest: [] }, bad = false;
    parts.forEach(function (p) {
      var m = /^(\d+) (.+)$/.exec(p), ty = m && m[2].toLowerCase();
      if (!m) { out.rest.push(p.toLowerCase()); } else if (COLTYPES.some(function (x) { return x[0] === ty; })) { out.types[m[1]] = ty; } else { bad = true; }
    });
    return bad ? null : out;
  }
  function readDelims(words, one) {   // "comma and space", "other |"
    var out = [];
    words.split(/\s+and\s+/i).forEach(function (w) { DELIMS.forEach(function (d) { if (d[0] === w.trim().toLowerCase()) { out.push(d[2]); } }); var o = /^other (\S)$/i.exec(w.trim()); if (o) { out.push(o[1]); } });
    return out.length === words.split(/\s+and\s+/i).length ? { delims: out, one: one } : null;
  }
  function parseDataLine(t, R, box) {
    var m, ty, how;
    if ((m = /^Import:\s*(.+)$/i.exec(t))) {
      ty = readTypes(m[1].split(/\s*,\s*/)); how = ty && ty.rest.length && readDelims(ty.rest[0], ty.rest.indexOf("one") > 0);
      return how ? { imp: { how: how, types: ty.types } } : null;
    }
    if ((m = new RegExp("^Split " + R + " at ([\\d, ]+?)(?: to ([A-Za-z]{1,3}\\d+))?((?:, \\d+ [A-Za-z ]+)*)$", "i").exec(t)) && box(m[1])) {
      ty = readTypes(m[4].split(/\s*,\s*/).filter(Boolean));
      return ty ? { split: { box: box(m[1]), how: { at: m[2].split(/\s*,\s*/).map(Number) }, to: m[3] ? m[3].toUpperCase() : "", types: ty.types } } : null;
    }
    if ((m = new RegExp("^Split " + R + " by (.+)$", "i").exec(t)) && box(m[1])) {
      ty = readTypes(m[2].split(/\s*,\s*/)); how = ty && ty.rest.length && readDelims(ty.rest[0].replace(/ to [a-z]{1,3}\d+$/, ""), ty.rest.some(function (x) { return /^one\b/.test(x); }));
      var to = ty && / ?\bto ([a-z]{1,3}\d+)$/.exec(ty.rest.join(" "));
      return how ? { split: { box: box(m[1]), how: how, to: to ? to[1].toUpperCase() : "", types: ty.types } } : null;
    }
    if ((m = new RegExp("^Remove duplicates " + R + " by (all|[A-Za-z]{1,3}(?:, ?[A-Za-z]{1,3})*)$", "i").exec(t)) && box(m[1])) {
      return { dup: { box: box(m[1]), cols: /^all$/i.test(m[2]) ? null : m[2].toUpperCase().split(/, ?/), head: true } };
    }
    if ((m = new RegExp("^(Paste values|Copy) (?:(.+)!)?" + R + " to ([A-Za-z]{1,3}\\d+)$", "i").exec(t)) && box(m[3])) { return { cp: { sheet: m[2] || null, box: box(m[3]), to: m[4].toUpperCase(), vals: /^p/i.test(m[1]) } }; }
    if ((m = new RegExp('^Replace "([^"]+)" with "([^"]*)"(?: in ' + R + ")?(?: \\(([a-z, ]+)\\))?$", "i").exec(t))) {
      return { rep: { find: m[1], by: m[2], box: m[3] ? box(m[3]) : "", whole: /whole/i.test(m[4] || ""), cased: /case/i.test(m[4] || "") } };
    }
    return null;
  }
  // The sheets after a task's solution lines, in order (used by scripts/test_excel_tasks.js and the notes scripts)
  function solve(sheet, lines) {
    var doc = start(sheet);
    lines.forEach(function (line) {
      var s = doc.sheets[doc.active], ops = X.parseDataOps(line), f = X.parseFormatOps(line), m = /^\s*([A-Za-z]{1,3}\d+)\s*:\s?(.*)$/.exec(line);
      if (ops.length) {
        ops.forEach(function (op) {
          if (!op) { throw new Error("Not read: " + line); }
          if (op.adv) { var why = applyOp(doc, op.adv); if (why) { throw new Error(line + ": " + why); } return; }
          var st = { cells: s.cells, fmts: s.fmts, dv: s.dv, flt: s.flt, cf: doc.cf, names: doc.names, tab: prefix(doc, doc.active).slice(0, -1), pg: X.startPage() };
          X.applyDataOps(st, [op]);
          s.dv = st.dv; s.flt = st.flt; doc.cf = st.cf; doc.names = st.names;
        });
      } else if (f.length) { X.applyFormatOps(s.fmts, f); }
      else if (m) {
        if (s.prot && !s.un[m[1].toUpperCase()] && !(TM && TM.canEdit(s, m[1].toUpperCase()))) { throw new Error(line + ": " + PROTECTED); }
        var tbs = s.start.adv.indexOf("tables") !== -1, K = m[1].toUpperCase(), was = s.cells[K] || "";
        if (tbs) { var ty = TB.tidy(doc.names, s.cells, K, m[2]); if (ty.why) { throw new Error(line + ": " + ty.why); } m[2] = ty.raw; }
        var auto = s.start.adv.indexOf("dates") === -1 ? null : entryFmt(m[1].toUpperCase(), m[2], s.cells, s.fmts);
        if (auto) { s.fmts[m[1].toUpperCase()] = auto; }
        if (m[2] === "") { delete s.cells[m[1].toUpperCase()]; } else { s.cells[m[1].toUpperCase()] = m[2]; }
        if (tbs) { TB.typed(s, doc.names, K, m[2], was, { cols: s.start.cols, rows: s.start.rows }); }
      } else { throw new Error("Not read: " + line); }
      if (TM) { TM.settle(doc); }
    });
    return doc;
  }

  /* ---------- 3. Checks ---------- */

  var CHECKS = ["uses_ref", "uses_sheet", "values", "shown", "frozen", "note", "no_note", "unlocked", "sheet_protected", "workbook_protected", "sheet_name", "input_message", "no_formulas", "groups", "rows_shown"].concat(PV.checks, CX.checks, GS.checks, TB ? TB.checks : [], EN ? EN.checks : [], TM ? TM.checks : [], AY ? AY.checks : [], FX ? FX.checks : [], AU ? AU.checks : [], WI ? WI.checks : [], EC ? EC.checks : []);
  // Marks a task: runs the checks on the first sheet ("on": 2 runs one on the second)
  function mark(checks, doc) {
    var ex = doc.sheets.map(function (s, i) {
      return { start: { cells: s.start.cells, fmts: s.start.fmt }, dv: s.dv, cf: i ? [] : doc.cf, pg: X.startPage(), widths: {}, names: doc.names, other: otherOf(doc, i), doc: doc, at: i, cells: s.cells, fmts: s.fmts, filter: s.flt, off: X.rowsOff(s.cells, s.fmts, s.flt, handRows(s), doc.names) };
    });
    if (ex[1]) { ex[0].second = ex[1]; }
    return X.runChecks(checks, ex[0].cells, ex[0].fmts, ex[0]);
  }
  function words(list) { return list.length > 4 ? list.slice(0, 4).join(", ") + " and " + (list.length - 4) + " more" : list.join(", "); }
  function check(c, cells, ex, sh) {
    var doc = ex.doc, s = doc && doc.sheets[ex.at], got = "";
    if (AY && AY.checks.indexOf(c.type) !== -1) { return AY.check(c, cells, sh); }
    if (FX && FX.checks.indexOf(c.type) !== -1) { return FX.check(c, ex.names, sh); }
    if (!doc) { return { ok: false, got: "" }; }
    if (PV.checks.indexOf(c.type) !== -1) { return PV.check(c, s, lister(doc, s)); }
    if (CX.checks.indexOf(c.type) !== -1) { return CX.check(c, s, lister(doc, s)); }
    if (EC && EC.checks.indexOf(c.type) !== -1) { return EC.check(c, s, lister(doc, s)); }
    if (GS.checks.indexOf(c.type) !== -1) { return GS.check(c, s, doc.names, otherOf(doc, ex.at)); }
    if (TB && TB.checks.indexOf(c.type) !== -1) { return TB.check(c, s, doc.names); }
    if (EN && EN.checks.indexOf(c.type) !== -1) { return EN.check(c, s, doc, otherOf(doc, ex.at)); }
    if (TM && TM.checks.indexOf(c.type) !== -1) { return TM.check(c, s, doc, ex.at); }
    if (AU && AU.checks.indexOf(c.type) !== -1) { return AU.check(c, s, doc, ex.at); }
    if (WI && WI.checks.indexOf(c.type) !== -1) { return WI.check(c, s, doc); }
    if (c.type === "uses_ref" || c.type === "uses_sheet") {
      var raw = cells[c.cell] || "", toks = [];
      if (!X.isFormula(raw)) { return { ok: false, got: raw === "" ? "nothing" : raw }; }
      try { toks = X.tokenize(raw.slice(1)); } catch (e) { return { ok: false, got: raw }; }
      if (c.type === "uses_sheet") { return { ok: toks.some(function (t) { return t.t === "sheet" && t.v === X.sheetKey(c.sheet); }), got: raw }; }
      return { ok: c.refs.every(function (r) { return toks.some(function (t) { return t.t === "ref" && t.v === r; }); }), got: raw };
    }
    if (c.type === "values") {   // the first cell that is wrong is named in {got}
      var b = X.boxOf(c.cell);
      for (var r = b.r1; r <= b.r2 && !got; r++) {
        for (var col = b.c1; col <= b.c2 && !got; col++) {
          var k = X.refKey(col, r), v = sh.value(k), want = c.is[r - b.r1][col - b.c1];
          var as = function (x) { return c.show && typeof x === "number" ? X.fmtValue(x, { nf: "custom", code: c.show }, "") : X.display(x); };
          if (!X.sameValue(v, want, 1e-9)) {
            got = k + (as(v) === as(want) ? " holds text, not a " + (c.show ? "date or time" : "number") : " shows " + (as(v) || "nothing") + " but should show " + as(want));
            if (typeof v === "number" && as(v) === as(want)) { got = k + " is not exactly " + as(want); }
          }
          else if (c.exact && typeof want === "string" && want !== "" && v !== want) {   // the letters match, so it is a space or a capital letter
            got = k + (v.toLowerCase() === want.toLowerCase() ? " has different capital letters from \"" : " has an extra space. It should be \"") + want + "\"";
          }
          else if (c.formula && !X.isFormula(cells[k] || "") && !sh.spill(k)) { got = k + " is typed, not a formula"; }
        }
      }
      return { ok: !got, got: got };
    }
    if (c.type === "shown") {   // how the cells look; words typed over the dates do not count
      X.boxKeys(X.boxOf(c.cell)).some(function (k4, i4) {
        var v4 = sh.value(k4), look = X.fmtValue(v4, s.fmts[k4], cells[k4] || ""), want4 = c.is[Math.floor(i4 / c.is[0].length)][i4 % c.is[0].length];
        if (typeof v4 !== "number") { got = k4 + (v4 === null ? " is empty" : " does not hold a number now"); }
        else if (look !== want4) { got = k4 + " shows " + look + " but should show " + want4; }
        return !!got;
      });
      return { ok: !got, got: got };
    }
    if (c.type === "frozen") { return { ok: s.fz === (c.at || ""), got: s.fz ? frozenWords(s.fz) + " frozen now" : "Nothing is frozen now" }; }
    if (c.type === "note") {
      var nt = s.notes[c.cell];
      if (!nt) { return { ok: false, got: c.cell + " has no " + (c.kind || "note") + " yet" }; }
      if (c.kind && nt.t !== c.kind) { return { ok: false, got: c.cell + " has a " + nt.t + ", not a " + c.kind }; }
      if (c.has && !nt.says.some(function (t) { return X.loose(t).indexOf(X.loose(c.has)) !== -1; })) { return { ok: false, got: c.cell + " says: " + nt.says[0] }; }
      return { ok: nt.says.length > (c.replies || 0), got: c.cell + " has no reply yet" };
    }
    if (c.type === "no_note") { return { ok: !s.notes[c.cell], got: c.cell + " still has a note" }; }
    if (c.type === "unlocked") {
      var keep = {}, still = [], extra = [];
      String(c.cell).split(",").forEach(function (t) { X.boxKeys(X.boxOf(t.trim())).forEach(function (k2) { keep[k2] = true; if (!s.un[k2]) { still.push(k2); } }); });
      Object.keys(s.un).forEach(function (k2) { if (!keep[k2]) { extra.push(k2); } });
      return { ok: !still.length && !extra.length, got: still.length ? words(still) + (still.length > 1 ? " are" : " is") + " still locked" : words(extra) + " should stay locked" };
    }
    if (c.type === "sheet_protected") { return { ok: s.prot === (c.is !== false), got: s.prot ? "The sheet is protected" : "The sheet is not protected yet" }; }
    if (c.type === "workbook_protected") { return { ok: doc.wprot === (c.is !== false), got: doc.wprot ? "The workbook is protected" : "The workbook is not protected yet" }; }
    if (c.type === "sheet_name") { return { ok: X.loose(doc.tabs[c.n - 1]) === X.loose(c.is), got: "The sheet is called " + doc.tabs[c.n - 1] }; }
    if (c.type === "no_formulas") {
      var fs = X.boxKeys(X.boxOf(c.cell)).filter(function (k5) { return X.isFormula(cells[k5] || ""); });
      return { ok: !fs.length, got: words(fs) + (fs.length > 1 ? " still hold formulas" : " still holds a formula") };
    }
    if (c.type === "groups") {
      var now = groupsAt(s, c.level || 1).map(function (g) { return g.a + ":" + g.b; }), miss = c.is.filter(function (g) { return now.indexOf(g) === -1; }), more = now.filter(function (g) { return c.is.indexOf(g) === -1; });
      var say = function (list) { return !list.length ? "" : "row" + (/^(\d+):\1$/.test(list[0]) ? " " + list[0].split(":")[0] : "s " + list[0].replace(":", " to ")); };
      return { ok: !miss.length && !more.length, got: !now.length ? "There are no groups yet" : more.length ? "There is a group on " + say(more) : "There is no group on " + say(miss) + " yet" };
    }
    if (c.type === "rows_shown") {
      var full = {};
      Object.keys(cells).forEach(function (k6) { if (cells[k6] !== "") { full[X.parseRef(k6).row] = true; } });
      Object.keys(full).map(Number).sort(function (p, q) { return p - q; }).some(function (n6) {
        var vis = !(ex.off || {})[n6], want6 = c.is.indexOf(n6) !== -1;
        if (vis !== want6) { got = "Row " + n6 + (vis ? " shows but should be hidden" : " is hidden but should show"); }
        return !!got;
      });
      return { ok: !got, got: got };
    }
    if (c.type === "input_message") {
      var none = X.boxKeys(X.boxOf(c.cell)).filter(function (k3) { return !inputAt(s.dv, k3); });
      return { ok: !none.length, got: words(none) + (none.length > 1 ? " have" : " has") + " no input message" };
    }
    return { ok: false, got: "" };
  }
  function inputAt(dv, key) { var hit = null; (dv || []).some(function (r) { if (X.inBox(X.boxOf(r.range), key)) { hit = r; return true; } return false; }); return hit && hit.imsg ? hit : null; }
  function frozenWords(fz) {   // "B2" -> "Row 1 and column A are"
    var r = X.parseRef(fz), rows = r.row > 1 ? (r.row === 2 ? "row 1" : "rows 1 to " + (r.row - 1)) : "", cols = r.col > 1 ? (r.col === 2 ? "column A" : "columns A to " + X.numToCol(r.col - 1)) : "";
    var t = rows && cols ? rows + " and " + cols : rows || cols;
    return t.charAt(0).toUpperCase() + t.slice(1) + (rows && cols || r.row > 2 || r.col > 2 ? " are" : " is");
  }

  /* The format Excel gives a cell with no format of its own when a formula is typed: =DATE(...) a short date, =TIME(...) h:mm AM/PM, and a sum
     takes the format of the date or time in it (a date minus a date is an ordinary number). Returns the cell's new formats, or null. */
  function entryFmt(key, raw, cells, fmts) {
    var f = fmts[key] || {}, node;
    if (!X.isFormula(raw) || f.nf) { return null; }
    var of = function (r) { var k = X.refKey(r.col, r.row), e = X.effFmt(fmts[k], cells[k] || ""); return X.dateKind(e) ? e : null; };
    var look = function (n) {
      if (!n) { return null; }
      if (n.type === "ref") { return n.sheet ? null : of(n.ref); }
      if (n.type === "range") { return n.sheet ? null : of(n.from); }
      if (n.type === "bin" && (n.op === "+" || n.op === "-")) {
        var a = look(n.l), b = look(n.r);
        return n.op === "-" && a && b && X.dateKind(a) === "date" && X.dateKind(b) === "date" ? null : a || b;
      }
      if (n.type !== "call") { return null; }
      if (n.name === "DATE" || FX && n.name === "TODAY") { return { nf: "shortdate" }; }
      if (FX && n.name === "NOW") { return { nf: "custom", code: "dd/mm/yyyy hh:mm" }; }
      if (n.name === "TIME") { return { nf: "custom", code: "h:mm AM/PM" }; }
      if (n.name === "IF") { return look(n.args[1]) || look(n.args[2]); }
      return /^(SUM|MIN|MAX|AVERAGE)$/.test(n.name) ? look(n.args[0]) : null;
    };
    try { node = look(X.parseFormula(raw.slice(1))); } catch (e) { return null; }
    return node ? Object.assign({}, f, node.code ? { nf: node.nf, code: node.code } : { nf: node.nf }) : null;
  }

  // F4: the reference at the caret goes A1 -> $A$1 -> A$1 -> $A1 -> A1, as in Excel. Returns { text, at } or null when there is no reference there
  function cycle(text, caret) {
    if (text.charAt(0) !== "=") { return null; }
    var re = /"(?:[^"]|"")*"|(\$?)([A-Za-z]{1,3})(\$?)(\d{1,7})(?![A-Za-z0-9_(!.])/g, m;
    while ((m = re.exec(text))) {
      var end = m.index + m[0].length;
      if (m[2] === undefined || caret < m.index || caret > end) { continue; }
      if (/[A-Za-z0-9_.]/.test(text.charAt(m.index - 1)) || !X.parseRef(m[0])) { continue; }
      var now = (m[1] ? 2 : 0) + (m[3] ? 1 : 0);   // 0 none, 3 both, 1 row, 2 column
      var next = { 0: ["$", "$"], 3: ["", "$"], 1: ["$", ""], 2: ["", ""] }[now], ref = next[0] + m[2].toUpperCase() + next[1] + m[4];
      return { text: text.slice(0, m.index) + ref + text.slice(end), at: m.index + ref.length, ref: ref };
    }
    return null;
  }

  /* ---------- 4. The sheet on the page ----------
     c: what js/excel-course.js lets this file read and change (see ADV().attach there). While a sheet is on show its cells live in
     js/excel-course.js; pull() copies them into doc, and use() puts another sheet's cells in their place. */
  function attach(c) {
    var on = {}, first = start(c.sheet), ps = first.sheets.map(function (s) { return s.start; }), doc = start(c.sheet), ctl = {}, elx = c.elx, callout = null, tip = null, sizes = { h: 0, w: 0 };
    c.cfg.adv.forEach(function (k) { on[k] = true; });
    var two = ps.length > 1, ot = two ? c.cfg.other : null, pv = null, cx = null, gs = null, tb = null, en = null, tm = null, au = null, wi = null, ec = null;
    c.cfg.cols = ps[0].cols; c.cfg.rows = ps[0].rows;
    if (ot) { ot.cols = ps[0].cols; ot.rows = ps[0].rows; }
    c.cfg.open = ps[0].open;

    function cur() { return doc.sheets[doc.active]; }
    function pull() { var g = c.get(), s = cur(); s.cells = g.cells; s.fmts = g.fmts; s.dv = g.dv; s.w = g.w; s.flt = g.flt; doc.cf = g.cf; doc.names = g.names; }
    function aim() { if (two) { Object.assign(ot, otherOf(doc, doc.active), { widths: doc.sheets[1 - doc.active].w || ps[1 - doc.active].widths }); } }   // the other sheet, for formulas and the second grid
    function show(i) { pull(); doc.active = i; c.use(ps[i], cur()); aim(); }
    function tint() {   // which cells are part of the task and where to type
      Object.keys(c.tds).forEach(function (k) {
        c.tds[k].classList.toggle("is-given", c.given(k));
        c.tds[k].classList.toggle("is-target", c.cfg.target.indexOf(k) !== -1);
      });
    }
    function go(i, quiet) {
      if (!two || i === doc.active || i == null) { return; }
      cur().at = c.sel();
      show(i);
      if (!on.pvals) { c.clearClip(); }   // with Paste Values on the sheet, a copy can go to the other sheet, as in Excel
      tint();
      if (c.second()) { c.second().sync(); }
      c.panel().hidden = true;
      c.paint();
      var at = cur().at || { col: 1, row: 1 };
      c.select(at.col, at.row, true);
      if (!quiet) { c.say("You are now on the " + doc.tabs[i] + " sheet."); }
    }
    function meta(d) { return { tm: TM ? TM.meta(d) : undefined, au: AU ? AU.meta(d) : undefined, wi: WI ? WI.meta(d) : undefined, tabs: d.tabs, wprot: d.wprot, s: d.sheets.map(function (s) { return { fz: s.fz, un: Object.keys(s.un).sort(), prot: s.prot, notes: s.notes, lev: s.lev, hid: s.hid, shut: s.shut, pv: s.pv || null, cx: s.cx || null, ec: s.ec || null, gs: s.gs || null }; }) }; }
    function setMeta(m) {
      doc.tabs = m.tabs.slice(); doc.wprot = !!m.wprot;
      m.s.forEach(function (x, i) { var s = doc.sheets[i]; if (!s) { return; } s.fz = x.fz; s.un = {}; x.un.forEach(function (k) { s.un[k] = true; }); s.prot = x.prot; s.notes = copy(x.notes); s.lev = copy(x.lev || {}); s.hid = copy(x.hid || {}); s.shut = copy(x.shut || {}); s.pv = copy(x.pv || null); s.cx = copy(x.cx || null); s.ec = copy(x.ec || null); s.gs = copy(x.gs || null); });
      if (TM) { TM.setMeta(doc, m.tm); }
      if (AU) { AU.setMeta(doc, m.au); }
      if (WI) { WI.setMeta(doc, m.wi); }
    }

    // One change from a button or a solution line. what: words for Undo (only locks, notes and messages can be undone, as in Excel)
    function run(op, said, what) {
      pull();
      if ("go" in op) { var t = tabNamed(doc, op.go); if (t >= 0) { go(t, true); } return true; }
      if (op.en && op.en.rule) {   // the rules have their own Undo step
        var rl = EN.changeRule(doc.cf || [], op.en.rule);
        if (typeof rl === "string") { c.say(rl, true); return false; }
        c.setCf(rl, "The rules have changed.");
        return true;
      }
      var before = copy(meta(doc)), dv0 = copy(cur().dv), data = op.imp || op.split || op.dup || op.cp || op.rep || op.sub || op.gs || op.tb || op.en || op.tm && op.tm.cons || op.au && (op.au.num || op.au.set) || op.wi && (op.wi.dt || op.wi.clear || op.wi.show);
      var snap = data ? { snap: true, cells: copy(cur().cells), fmts: copy(cur().fmts), names0: copy(doc.names), adv0: before, what: what || "the cells are back as they were" } : null, flt0 = copy(cur().flt || null), why = applyOp(doc, op);
      if (why) { c.say(why, true); return false; }
      if (op.tb) { snap.flt0 = flt0; c.setNames(doc.names); c.setFlt(cur().flt || null); doc.said = TB.said(); }
      if (op.en) { doc.said = EN.said(); }
      if (op.tm) { doc.said = TM.said(); said = said || doc.said; if (op.tm.link) { c.clearUndo(); } }   // an old Undo step could bring back a link that is broken
      if (op.au) { doc.said = AU.said(); said = said || doc.said; }
      if (op.wi) { doc.said = WI.said(); said = said || doc.said; }
      if (data) { c.pushUndo([snap]); said = said || doc.said; }
      else if (op.input) { c.pushUndo([{ dv: true, before: dv0 }]); c.setDv(cur().dv); }
      else if (what) { var u = [{ adv0: before, what: what }]; c.pushUndo(u); }
      if (op.rename) { c.setNames(doc.names); c.clearUndo(); aim(); if (c.second()) { c.second().sync(); } }   // Excel cannot undo a new sheet name either
      c.changed();
      if (op.hide || op.group || op.level || op.tog || op.sub) { intoView(); }
      if (said) { c.say(said); }
      return true;
    }

    // --- Buttons ---
    function ribbon(group, btn, pick) {
      var g;
      if (on.dates) {
        g = group("Home > Number");
        ctl.nf = pick(g, "xl-rs-nf", "Number format", DATE_FMTS, function (v) { if (v === "custom") { openCustom(); } else { c.format({ set: "nf", value: v }, DATE_FMTS.filter(function (x) { return x[0] === v; })[0][1] + " format"); } });
        btn(g, "xl-rb-adv", "Custom\u2026", "Format Cells > Number > Custom: build your own date or time format", function () { openCustom(); });
      }
      if (on.f4) {
        g = group("Formula");
        ctl.f4 = btn(g, "xl-rb-f4", "$ (F4)", "While you type a formula: change the cell reference at the cursor from A1 to $A$1, A$1, $A1 and back (F4)", function () { f4(); });
        ["pointerdown", "mousedown"].forEach(function (ev) { ctl.f4.addEventListener(ev, function (e) { e.preventDefault(); }); });   // keep the typing going
      }
      if (on.freeze) {
        g = group("View > Freeze Panes");
        ctl.fz = btn(g, "xl-rb-adv", "Freeze Panes", "Freeze the rows above and the columns to the left of the selected cell", function () { freezePanes(); });
        btn(g, "xl-rb-adv", "Freeze Top Row", "Keep row 1 on the screen while you scroll down", function () { setFreeze("A2"); });
        btn(g, "xl-rb-adv", "Freeze First Column", "Keep column A on the screen while you scroll across", function () { setFreeze("B1"); });
      }
      if (on.notes) {
        g = group("Review > Comments and Notes");
        ctl.com = btn(g, "xl-rb-adv", "New Comment", "New Comment: start a message that other people can reply to", function () { openNote("comment"); });
        ctl.note = btn(g, "xl-rb-adv", "New Note", "Notes > New Note: add a short reminder to the selected cell", function () { openNote("note"); });
        ctl.del = btn(g, "xl-rb-adv", "Delete", "Delete the comment or note on the selected cell", function () { var k = key(); run({ unnote: k }, "The " + cur().notes[k].t + " on " + k + " is deleted.", "the comment or note is back"); });
      }
      if (on.protect) {
        g = group("Home > Format Cells");
        ctl.lock = btn(g, "xl-rb-adv", "Protection\u2026", "Format Cells > Protection: choose if the selected cells are locked", function () { openLock(); });
      }
      if (on.protect || on.book) {
        g = group("Review > Protect");
        if (on.protect && !(tm && on.ranges)) { ctl.prot = btn(g, "xl-rb-adv", "Protect Sheet", "Protect Sheet: turn on the locks", function () { protect("sheet"); }); }
        if (on.book) { ctl.wprot = btn(g, "xl-rb-adv", "Protect Workbook", "Protect Workbook: stop people adding, deleting, moving or renaming sheets", function () { protect("workbook"); }, true); }
      }
      if (!c.cfg.lockAll) { dataButtons(group, btn, pick); }
      if (gs && !c.cfg.lockAll) { gs.ribbon(group, btn); }
      if (en && !c.cfg.lockAll) { en.ribbon(group, btn, pick); }
      if (tm && !c.cfg.lockAll) { tm.ribbon(group, btn, pick); }
      if (au && !c.cfg.lockAll) { au.ribbon(group, btn); }
      if (wi && !c.cfg.lockAll) { wi.ribbon(group, btn); }
      if (on.book) {
        g = group("Sheet tab");
        ctl.ren = btn(g, "xl-rb-adv", "Rename Sheet", "Rename the sheet you are on (in Excel, double-click its tab)", function () { rename(); });
      }
    }
    function refresh() {
      if (tb) { tb.refresh(); }
      if (en) { en.refresh(); }
      if (tm) { tm.refresh(); }
      if (wi) { wi.refresh(); }
      var s = cur(), k = key();
      if (ctl.nf) { ctl.nf.value = X.effFmt(s.fmts[k], c.get().cells[k] || "").nf; }
      if (ctl.fz) { ctl.fz.textContent = s.fz ? "Unfreeze Panes" : "Freeze Panes"; ctl.fz.title = s.fz ? "Let every row and column scroll again" : "Freeze the rows above and the columns to the left of the selected cell"; }
      if (ctl.prot) { ctl.prot.textContent = s.prot ? "Unprotect Sheet" : "Protect Sheet"; }
      if (ctl.wprot) { ctl.wprot.setAttribute("aria-pressed", doc.wprot ? "true" : "false"); }
      if (ctl.del) { ctl.del.disabled = !s.notes[k] || s.prot; ctl.com.disabled = ctl.note.disabled = s.prot; }
      if (ctl.lock) { ctl.lock.disabled = s.prot; }
      if (ctl.ren) { ctl.ren.disabled = doc.wprot; }
    }
    function key() { var a = c.sel(); return X.refKey(a.col, a.row); }

    // --- Hidden rows, groups and subtotals (Section 7) ---
    function gutter() { var d = on.outline ? deepest(cur()) : 0; return d ? d * 24 + 4 : 0; }   // the space for the group lines, beside the row numbers
    function intoView() {   // the selected cell went out of sight with its row: go to the next row that shows
      var off = c.hidden(), a = c.sel(), r = a.row;
      if (!off[r]) { return; }
      while (r < c.cfg.rows && off[r]) { r++; }
      while (r > 1 && off[r]) { r--; }
      c.select(a.col, r, true);
    }
    function rowsPicked() { var b = c.box(); return b.r1 + ":" + b.r2; }
    function rowWords(t) { var p = t.split(":"); return p[0] === p[1] ? "Row " + p[0] : "Rows " + p[0] + " to " + p[1]; }
    function hideRows(hide) {
      if (c.editing() && !c.commit()) { return; }
      var b = c.box(), t = rowsPicked(), one = b.r1 === b.r2, off = handRows(cur()), all = !hide && one;
      if (all) { t = "1:" + c.cfg.rows; }
      if (!hide && !Object.keys(off).length) { c.say("No rows are hidden by hand."); return; }
      if (hide && b.r2 - b.r1 + 1 >= c.cfg.rows) { c.say("Leave at least one row on the screen.", true); return; }
      run({ hide: { rows: t, on: hide } }, hide ? rowWords(t) + (one ? " is" : " are") + " hidden. The row numbers jump over " + (one ? "it." : "them.") : all ? "Every row shows again." : rowWords(t) + " show again.", "the rows are as they were");
    }
    function groupRows(make) {
      if (c.editing() && !c.commit()) { return; }
      var t = rowsPicked();
      run({ group: { rows: t, on: make } }, make ? rowWords(t) + (/^(\d+):\1$/.test(t) ? " is" : " are") + " in a group now. Click \u2212 to close it." : rowWords(t) + " moved out of the group.", "the groups are as they were");
    }
    function openSub() {
      if (c.editing() && !c.commit()) { return; }
      pull();
      var s = cur(), b = c.box(), P, cols = [], sh;
      if (b.c1 === b.c2 && b.r1 === b.r2) { b = regionAt(s, key()); }
      if (b.r2 <= b.r1) { c.say("Click a cell inside the list first.", true); return; }
      if (s.flt) { c.say("Turn the filter off first. Excel adds the subtotals to every row of the list.", true); return; }
      sh = X.makeSheet(s.cells, doc.names, otherOf(doc, doc.active));
      var head = function (i) { return shownAt(s, sh, X.refKey(i, b.r1)) || "Column " + X.numToCol(i); };
      c.panelOpen("Subtotal (" + X.boxText(b) + ")", "xl-dupbox"); P = c.panel();
      var pickOf = function (label, items) {
        var lab = elx("label", "xl-panel-field"), sel = elx("select", "xl-rsel");
        items.forEach(function (x) { var o = elx("option", null, x[1]); o.value = x[0]; sel.appendChild(o); });
        lab.appendChild(elx("span", null, label)); lab.appendChild(sel);
        return { el: lab, sel: sel };
      };
      var row = elx("div", "xl-panel-row"), heads = [], i;
      for (i = b.c1; i <= b.c2; i++) { heads.push([X.numToCol(i), head(i)]); }
      var by = pickOf("At each change in", heads), fn = pickOf("Use function", SUBFNS.map(function (x) { return [x[0], x[0]]; })), list = set("Add subtotal to");
      row.appendChild(by.el); row.appendChild(fn.el); P.appendChild(row); P.appendChild(list.el);
      heads.forEach(function (h, n) { var t = tick(h[1], n === heads.length - 1); list.row.appendChild(t.el); cols.push({ inp: t.inp, L: h[0] }); });
      c.panelButtons("OK", function () {
        var got = cols.filter(function (x) { return x.inp.checked; }).map(function (x) { return x.L; });
        if (!got.length) { c.say("Tick at least one column to add the subtotals to.", true); return; }
        if (!run({ sub: { box: X.boxText(b), by: by.sel.value, fn: fn.sel.value, cols: got } }, "", "the subtotals are gone and the list is as it was")) { return; }
        c.closePanel(false);
        c.focusGrid();
      });
      var rm = elx("button", "quiz-button pdf-secondary", "Remove All");
      rm.type = "button";
      rm.addEventListener("click", function () { if (run({ sub: { box: X.boxText(b), off: true } }, "", "the subtotals are back")) { c.closePanel(false); c.focusGrid(); } });
      P.querySelector(".xl-panel-cancel").parentNode.appendChild(rm);
      by.sel.focus();
      c.say("Choose the group column, the function and the columns to total, then click OK.");
    }
    // The 1 2 3 buttons in the corner, and a line with a + or - button for each group. The button is on the row under the group, as in Excel
    function outline() {
      if (!on.outline) { return; }
      var s = cur(), max = deepest(s), corner = c.root.querySelector(".xl-corner"), had = document.activeElement && document.activeElement.getAttribute("data-ol"), again = null, L;
      c.root.style.setProperty("--xl-gut", gutter() + "px");
      c.root.querySelectorAll(".xl-ol").forEach(function (x) { x.remove(); });
      function button(cls, text, label, id, go2) {
        var x = elx("button", cls, text);
        x.type = "button"; x.title = label; x.setAttribute("aria-label", label); x.setAttribute("data-ol", id);
        ["pointerdown", "mousedown", "touchstart", "dblclick"].forEach(function (ev) { x.addEventListener(ev, function (e) { e.stopPropagation(); }, { passive: true }); });
        x.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.stopPropagation(); } });
        x.addEventListener("click", function (e) { e.stopPropagation(); if (c.editing() && !c.commit()) { return; } go2(); });
        if (id === had) { again = x; }
        return x;
      }
      if (!max) { corner.setAttribute("aria-hidden", "true"); return; }
      corner.removeAttribute("aria-hidden");
      var nums = elx("span", "xl-ol xl-ol-levels");
      for (L = 1; L <= max + 1; L++) {
        (function (n) { nums.appendChild(button("xl-ol-num", String(n), "Show outline level " + n, "n" + n, function () { run({ level: n }, n === 1 ? "Level 1: only the least detail shows." : n > max ? "Level " + n + ": every row shows." : "Level " + n + " shows."); })); }(L));
      }
      corner.appendChild(nums);
      var lanes = {};
      Object.keys(c.rowHeads).forEach(function (r) {
        var box = elx("span", "xl-ol xl-ol-lanes"); lanes[r] = [];
        for (var q = 1; q <= max; q++) { var x = elx("span", "xl-ol-lane"); lanes[r][q] = x; box.appendChild(x); }
        c.rowHeads[r].appendChild(box);
      });
      for (L = 1; L <= max; L++) {
        groupsAt(s, L).forEach(function (g) {
          var id = L + ":" + g.b, shut = !!s.shut[id], name = rowWords(g.a + ":" + g.b).toLowerCase();
          for (var r = g.a; r <= g.b; r++) { lanes[r][L].classList.add("is-line"); if (r === g.a) { lanes[r][L].classList.add("is-top"); } }
          var under = lanes[g.b + 1] && lanes[g.b + 1][L];
          if (!under) { return; }
          if (!shut) { under.classList.add("is-end"); }
          var b2 = button("xl-ol-btn", shut ? "+" : "\u2212", (shut ? "Open the group: " : "Close the group: ") + name, "g" + id, function () { run({ tog: { at: id } }, (shut ? "Opened the group: " : "Closed the group: ") + name + "."); });
          b2.setAttribute("aria-expanded", shut ? "false" : "true");
          under.appendChild(b2);
        });
      }
      if (again) { again.focus({ preventScroll: true }); }
    }

    // --- Data tools (Section 6) ---
    function dataButtons(group, btn, pick) {
      var g;
      if (tb) { tb.ribbon(group, btn, pick); }
      if (on.pivot) { pv.ribbon(group, btn); }
      if (on.charts) { cx.ribbon(group, btn); }
      if (on.expcharts || on.datacharts) { ec.ribbon(group, btn, on.datacharts); }
      if (on.hide) {
        g = group("Home > Format");
        btn(g, "xl-rb-adv", "Hide Rows", "Hide & Unhide > Hide Rows: hide the selected rows", function () { hideRows(true); });
        btn(g, "xl-rb-adv", "Unhide Rows", "Hide & Unhide > Unhide Rows: show the hidden rows in the selection, or every hidden row when one cell is selected", function () { hideRows(false); });
      }
      if (on.outline) {
        g = group("Data > Outline");
        btn(g, "xl-rb-adv", "Group", "Group the selected rows, so that you can close and open them (Shift + Alt + Right Arrow)", function () { groupRows(true); });
        btn(g, "xl-rb-adv", "Ungroup", "Take the selected rows out of their group (Shift + Alt + Left Arrow)", function () { groupRows(false); });
        if (on.subt) { btn(g, "xl-rb-adv", "Subtotal", "Add a total for each group in a sorted list", function () { openSub(); }); }
      }
      if (on.import) { g = group("File > Open"); btn(g, "xl-rb-adv", "Open " + doc.txt.name, "Open the text file. Excel starts the Text Import Wizard", function () { openWizard(null); }); }
      if (on.pvals || on.replace) {
        g = group("Home");
        if (on.pvals) { btn(g, "xl-rb-adv", "Paste Values", "Paste > Values: paste the answers without the formulas (Ctrl + Shift + V)", function () { pasteValues(); }); }
        if (on.replace) { btn(g, "xl-rb-adv", "Replace\u2026", "Find & Select > Replace: change a word everywhere (Ctrl + H)", function () { openReplace(); }); }
      }
      if (on.split || on.dups) {
        g = group("Data > Data Tools");
        if (on.split) { btn(g, "xl-rb-adv", "Text to Columns", "Split the text in the selected column into several columns", function () { openSplit(); }); }
        if (on.dups) { btn(g, "xl-rb-adv", "Remove Duplicates", "Delete repeated rows from the table", function () { openDups(null); }); }
      }
    }
    function tick(label, checked, type, name) {
      var lab = elx("label", "xl-panel-choice"), inp = elx("input");
      inp.type = type || "checkbox"; inp.checked = !!checked; if (name) { inp.name = name; }
      lab.appendChild(inp); lab.appendChild(elx("span", null, label));
      return { el: lab, inp: inp };
    }
    function field(label, value, max) {
      var lab = elx("label", "xl-panel-field"), inp = elx("input", "xl-dv-in");
      inp.type = "text"; inp.value = value || ""; inp.maxLength = max || 60; inp.spellcheck = false;
      inp.setAttribute("autocomplete", "off"); inp.setAttribute("autocapitalize", "none"); inp.setAttribute("autocorrect", "off");
      lab.appendChild(elx("span", null, label)); lab.appendChild(inp);
      return { el: lab, inp: inp };
    }
    function set(title) { var f = elx("fieldset", "xl-panel-set"), row = elx("div", "xl-panel-row"); f.appendChild(elx("legend", null, title)); f.appendChild(row); return { el: f, row: row }; }
    function seen(t) { return t.replace(/\t/g, " \u2192 "); }   // a tab shows as an arrow

    /* The Text Import Wizard (split: null) and Text to Columns (split: the selected cells). Excel shows three steps; here they are in one box, and the
       preview changes at once. */
    function openWizard(box) {
      if (c.editing() && !c.commit()) { return; }
      pull();
      var s = cur(), sh = X.makeSheet(s.cells, doc.names, otherOf(doc, doc.active)), b = box && X.boxOf(box), types = {}, marks = [];
      var lines = box ? X.boxKeys(b).map(function (k) { return shownAt(s, sh, k); }).filter(Boolean) : doc.txt.lines;
      if (box && !lines.length) { c.say("The selected cells are empty. Select the cells with the text to split.", true); return; }
      c.panelOpen(box ? "Convert Text to Columns Wizard (" + box + ")" : "Text Import Wizard: " + doc.txt.name, "xl-wizard");
      var P = c.panel(), del = set("Delimiters"), boxes = DELIMS.map(function (d) { var t = tick(d[1], d[0] === "tab"); del.row.appendChild(t.el); return t.inp; });
      var other = field("Other", "", 1), one = tick("Treat consecutive delimiters as one", false), fixed = null, at = null, dest = null, kind = null;
      other.el.classList.add("xl-wz-other");
      del.row.appendChild(other.el); del.el.appendChild(one.el);
      if (box) {
        var ks = set("Original data type"), kd = tick("Delimited", true, "radio", "xl-wz-" + c.n), kf = tick("Fixed width", false, "radio", "xl-wz-" + c.n);
        ks.row.appendChild(kd.el); ks.row.appendChild(kf.el); P.appendChild(ks.el);
        fixed = set("Break lines"); at = field("Split after character number (such as 3, 5)", "", 20); at.inp.setAttribute("inputmode", "text");
        fixed.row.appendChild(at.el); fixed.el.appendChild(elx("p", "xl-ce-note", "In Excel, you click in the preview to add a line. Here, type how many characters come before each line. Count from the start of the text."));
        fixed.el.hidden = true;
        kind = kf.inp;
        [kd.inp, kf.inp].forEach(function (x) { x.addEventListener("change", function () { fixed.el.hidden = !kf.inp.checked; del.el.hidden = kf.inp.checked; types = {}; draw(); }); });
      }
      P.appendChild(del.el);
      if (fixed) { P.appendChild(fixed.el); }
      var pv = elx("div", "xl-wz-preview"), cap = elx("p", "xl-ce-note");
      P.appendChild(elx("p", "xl-wz-head", "Data preview and column data format")); P.appendChild(pv); P.appendChild(cap);
      cap.setAttribute("role", "status");
      if (box) { dest = field("Destination (the first cell for the split data)", X.refKey(b.c1, b.r1), 8); dest.el.classList.add("xl-wz-dest"); P.appendChild(dest.el); }
      function how() {
        if (kind && kind.checked) { marks = at.inp.value.split(/[^\d]+/).filter(Boolean).map(Number).filter(function (n) { return n > 0; }).sort(function (x, y) { return x - y; }); return { at: marks }; }
        var d = []; boxes.forEach(function (x, i) { if (x.checked) { d.push(DELIMS[i][2]); } }); if (other.inp.value) { d.push(other.inp.value); }
        return { delims: d, one: one.inp.checked };
      }
      function draw() {
        var h = how(), rows = lines.map(function (l) { return fields(l, h); }), n = Math.max.apply(null, rows.map(function (r) { return r.length; })), tb = elx("table", "xl-wz-table"), tr = elx("tr"), th;
        pv.textContent = "";
        for (var i = 1; i <= n; i++) {
          th = elx("th"); th.scope = "col";
          var sel = elx("select", "xl-rsel"); sel.setAttribute("aria-label", "Column " + i + " data format");
          COLTYPES.forEach(function (x) { var op = elx("option", null, x[1]); op.value = x[0]; sel.appendChild(op); });
          sel.value = types[i] || "general";
          (function (i2, sel2) { sel2.addEventListener("change", function () { types[i2] = sel2.value; Array.prototype.forEach.call(tb.querySelectorAll("[data-c='" + i2 + "']"), function (td) { td.classList.toggle("is-skip", sel2.value === "skip"); }); }); }(i, sel));
          th.appendChild(sel); tr.appendChild(th);
        }
        tb.appendChild(elx("thead")).appendChild(tr);
        var body = tb.appendChild(elx("tbody"));
        rows.slice(0, 6).forEach(function (r) { var l = elx("tr"); for (var j = 0; j < n; j++) { var td = elx("td", types[j + 1] === "skip" ? "is-skip" : null, seen(r[j] || "")); td.setAttribute("data-c", j + 1); l.appendChild(td); } body.appendChild(l); });
        pv.appendChild(tb);
        cap.textContent = (n === 1 ? "Everything is in one column. " : n + " columns. ") + (rows.length > 6 ? "The first 6 of " + rows.length + " rows are shown." : "");
      }
      boxes.concat([one.inp, other.inp].concat(at ? [at.inp] : [])).forEach(function (x) { x.addEventListener(x.type === "text" ? "input" : "change", function () { types = {}; draw(); }); });
      function finish() {
        if (!box) {
          c.closePanel(false);
          run({ imp: { how: how(), types: types } }, doc.txt.name + " is imported. Check the columns, the codes and the dates.", "the sheet is as it was before the import");
          c.select(1, 1, true); c.focusGrid();
          return;
        }
        var to = X.parseRef(dest.inp.value.trim().replace(/^=/, ""));
        if (!to) { c.say("Type a cell in the Destination box, such as B2.", true); dest.inp.focus(); return; }
        if (kind.checked && !how().at.length) { c.say("Type where to split, such as 3.", true); at.inp.focus(); return; }
        var op = { box: box, how: how(), types: types, to: X.refKey(to.col, to.row) }, plan = splitPlan(doc, op);
        if (plan.why) { c.say(plan.why, true); return; }
        var go2 = function () { c.closePanel(false); run({ split: op }, "The text is split into columns.", "the text is in one column again"); c.focusGrid(); };
        if (!plan.clash.length) { go2(); return; }
        c.panelOpen("Microsoft Excel", "xl-panel--warn");
        c.panel().appendChild(elx("p", null, "There's already data here. Do you want to replace it?"));
        c.panel().appendChild(elx("p", "xl-ce-note", "Cells with data: " + words(plan.clash) + "."));
        c.panelButtons("OK", go2);
        c.say("The split data would replace what is in " + words(plan.clash) + ". Click Cancel to keep it.", true);
      }
      c.panelButtons("Finish", finish);
      draw(); boxes[0].focus();
      c.say(box ? "Choose how to split, check the preview, then click Finish." : "Choose the delimiter, check the preview, set the column types, then click Finish.");
    }
    function openSplit() {
      if (c.editing() && !c.commit()) { return; }
      var b = c.box();
      if (b.c1 !== b.c2) { c.say("Text to Columns works on one column at a time. Select cells in one column only.", true); return; }
      openWizard(X.boxText(b));
    }
    // The box with a tick for each column. asIs: use the selected cells and do not ask about the columns beside them
    function openDups(asIs) {
      if (c.editing() && !c.commit()) { return; }
      pull();
      var b = c.box(), s = cur(), whole = regionAt(s, key()), cut;
      if (b.c1 === b.c2 && b.r1 === b.r2) { b = whole; }
      if (!b || b.r2 - b.r1 < 1) { c.say("Click a cell inside the table first.", true); return; }
      cut = !asIs && (b.c1 > whole.c1 || b.c2 < whole.c2);
      if (cut) {   // only some columns of the table are selected
        c.panelOpen("Remove Duplicates Warning", "xl-panel--warn");
        c.panel().appendChild(elx("p", null, "There is data next to your selection. It will not be removed with the duplicates."));
        var ex = tick("Expand the selection to " + X.boxText(whole), true, "radio", "xl-rdw-" + c.n), st = tick("Continue with the current selection", false, "radio", "xl-rdw-" + c.n);
        c.panel().appendChild(ex.el); c.panel().appendChild(st.el);
        c.panelButtons("Remove Duplicates\u2026", function () { dupBox(ex.inp.checked ? whole : b); });
        ex.inp.focus();
        return;
      }
      dupBox(b);
    }
    function dupBox(b) {
      var s = cur(), sh = X.makeSheet(s.cells, doc.names, otherOf(doc, doc.active)), P, cols = [];
      c.panelOpen("Remove Duplicates (" + X.boxText(b) + ")", "xl-dupbox"); P = c.panel();
      var hd = tick("My data has headers", true), list = set("Columns to compare");
      P.appendChild(hd.el); P.appendChild(list.el);
      for (var i = b.c1; i <= b.c2; i++) { var t = tick("", true); list.row.appendChild(t.el); cols.push({ inp: t.inp, el: t.el, L: X.numToCol(i) }); }
      function label() { cols.forEach(function (x) { x.el.lastChild.textContent = hd.inp.checked && shownAt(s, sh, x.L + b.r1) || "Column " + x.L; }); }
      hd.inp.addEventListener("change", label); label();
      var row = elx("p", "xl-ce-row"), all = elx("button", "py-linkbtn", "Select All"), none = elx("button", "py-linkbtn", "Unselect All");
      [[all, true], [none, false]].forEach(function (x) { x[0].type = "button"; x[0].addEventListener("click", function () { cols.forEach(function (y) { y.inp.checked = x[1]; }); }); row.appendChild(x[0]); });
      P.appendChild(row);
      c.panelButtons("OK", function () {
        var on2 = cols.filter(function (x) { return x.inp.checked; }).map(function (x) { return x.L; });
        if (!on2.length) { c.say("Tick at least one column.", true); return; }
        c.closePanel(false);
        run({ dup: { box: X.boxText(b), cols: on2, head: hd.inp.checked } }, "", "the removed rows are back");
        c.focusGrid();
      });
      cols[0].inp.focus();
      c.say("Tick the columns that Excel must compare, then click OK.");
    }
    function pasteValues() {
      if (c.editing() && !c.commit()) { return; }
      var cl = c.clip(), b = c.box();
      if (!cl) { c.say("Copy the cells first" + (c.coarse ? " with the Copy button." : " with Ctrl + C."), true); return; }
      var from = X.boxText({ c1: cl.c1, r1: cl.r1, c2: cl.c1 + cl.w - 1, r2: cl.r1 + cl.h - 1 }), to = X.refKey(b.c1, b.r1), end = { c1: b.c1, r1: b.r1, c2: b.c1 + cl.w - 1, r2: b.r1 + cl.h - 1 };
      if (end.c2 > c.cfg.cols || end.r2 > c.cfg.rows) { c.say("The copied cells do not fit there. Pick a cell with more space.", true); return; }
      run({ cp: { sheet: cl.s || 0, box: from, to: to, vals: true } }, "Pasted the values into " + X.boxText(end) + ". These cells hold no formulas now.", "the cells are as they were before Paste Values");
    }
    function openReplace() {
      if (c.editing() && !c.commit()) { return; }
      var b = c.box(), many = b.c1 !== b.c2 || b.r1 !== b.r2, where = many ? X.boxText(b) : "";
      c.panelOpen("Find and Replace: Replace" + (many ? " (in " + where + ")" : ""), "xl-repbox");
      var P = c.panel(), row = elx("div", "xl-panel-row"), f = field("Find what", ""), w = field("Replace with", ""), cs = tick("Match case", false), wh = tick("Match entire cell contents", false);
      row.appendChild(f.el); row.appendChild(w.el); P.appendChild(row); P.appendChild(cs.el); P.appendChild(wh.el);
      P.appendChild(elx("p", "xl-ce-note", many ? "Only the selected cells can change." : "Every cell on the sheet can change. To change one column only, select its cells first."));
      function ok() {
        if (!f.inp.value) { c.say("Type what to find first.", true); f.inp.focus(); return; }
        if (run({ rep: { find: f.inp.value, by: w.inp.value, box: where, whole: wh.inp.checked, cased: cs.inp.checked } }, "", "the words are back as they were")) { f.inp.value = ""; w.inp.value = ""; }
        f.inp.focus();
      }
      [f.inp, w.inp].forEach(function (x) { x.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } }); });
      c.panelButtons("Replace All", ok);
      P.querySelector(".xl-panel-cancel").textContent = "Close";
      f.inp.focus();
      c.say("Type both words, then click Replace All.");
    }
    if (hasData(c.cfg.adv) && !c.cfg.lockAll) {
      c.scroll.addEventListener("keydown", function (e) {
        if (on.outline && e.shiftKey && e.altKey && !c.editing() && (e.key === "ArrowRight" || e.key === "ArrowLeft")) { e.preventDefault(); e.stopImmediatePropagation(); groupRows(e.key === "ArrowRight"); return; }
        if (!(e.ctrlKey || e.metaKey) || c.editing()) { return; }
        if (on.replace && !e.shiftKey && /^h$/i.test(e.key)) { e.preventDefault(); e.stopImmediatePropagation(); openReplace(); }
        if (on.pvals && e.shiftKey && /^v$/i.test(e.key)) { e.preventDefault(); e.stopImmediatePropagation(); pasteValues(); }
      }, true);
    }
    function fileBox() {   // the text file as Notepad shows it, above the sheet
      var d = elx("div", "xl-txtfile"), pre = elx("pre", null, doc.txt.lines.map(seen).join("\n"));
      d.appendChild(elx("p", "xl-filename", doc.txt.name)); pre.tabIndex = 0; pre.setAttribute("aria-label", "The text file " + doc.txt.name);
      d.appendChild(pre);
      if (/\t/.test(doc.txt.lines.join(""))) { d.appendChild(elx("p", "xl-ce-note", "Each arrow \u2192 is a tab.")); }
      c.root.insertBefore(d, c.root.firstChild);
    }

    // --- Custom formats: a code such as dddd, with a sample of the selected cell ---
    function openCustom() {
      if (c.editing() && !c.commit()) { return; }
      if (stops("format")) { return; }
      var k = key(), g = c.get(), b = X.boxText(c.box()), v = X.makeSheet(g.cells, g.names, c.cfg.other).value(k), e = X.effFmt(g.fmts[k], g.cells[k] || "");
      c.panelOpen("Format Cells: Custom (" + b + ")", "xl-custombox");
      var lab = elx("label", "xl-panel-field"), inp = elx("input", "xl-dv-in"), sample = elx("p", "xl-ce-note");
      inp.type = "text"; inp.maxLength = 40; inp.setAttribute("autocomplete", "off"); inp.setAttribute("autocapitalize", "none"); inp.spellcheck = false;
      inp.value = { custom: e.code, shortdate: "dd/mm/yyyy", longdate: "d mmmm yyyy", time: "hh:mm:ss" }[e.nf] || "";
      sample.setAttribute("role", "status");
      lab.appendChild(elx("span", null, "Type (the code)")); lab.appendChild(inp);
      c.panel().appendChild(lab); c.panel().appendChild(sample);
      function show() {
        var code = inp.value.trim();
        sample.textContent = !code ? "Type a code, such as dddd or dd/mm/yyyy." : !X.codeParts(code) ? "This page can use d, m, y, h, s, [h] and AM/PM. Put other words in quotes." : typeof v !== "number" ? k + " does not hold a number, so its look will not change." : "Sample: " + X.fmtValue(v, { nf: "custom", code: code }, "");
      }
      function ok() {
        var code = inp.value.trim();
        if (!code || !X.codeParts(code)) { show(); inp.focus(); return; }
        c.closePanel(false);
        c.format({ custom: code }, "format " + code);
        c.focusGrid();
      }
      inp.addEventListener("input", show);
      inp.addEventListener("keydown", function (ev) { if (ev.key === "Enter") { ev.preventDefault(); ok(); } });
      c.panelButtons("OK", ok);
      show(); inp.focus(); inp.select();
    }

    // --- F4 ---
    function f4() {
      var ed = c.editing(), field = ed && (ed.from === "bar" ? c.bar : c.cellIn);
      var hit = field ? cycle(field.value, field.selectionStart == null ? field.value.length : field.selectionStart) : null;
      if (!hit) { c.say(ed ? "Put the cursor beside a cell reference in the formula, such as B2, then press F4." : "Edit a formula first, put the cursor beside a cell reference, then press F4.", !ed); return; }
      field.value = hit.text;
      field.focus({ preventScroll: true });
      try { field.setSelectionRange(hit.at, hit.at); } catch (e) { /* ignore */ }
      if (field === c.cellIn) { c.bar.value = hit.text; }
      c.say("The reference is now " + hit.ref + ".");
    }

    // --- Freeze panes ---
    function setFreeze(fz) { if (c.editing() && !c.commit()) { return; } run({ fz: fz }, fz ? frozenWords(fz) + " frozen. Scroll the sheet to see it stay in place." : "Nothing is frozen now."); c.scroll.scrollTop = 0; c.scroll.scrollLeft = 0; }
    function freezePanes() {
      if (cur().fz) { setFreeze(""); return; }
      var k = key(), r = X.parseRef(k);
      if (k === "A1") { c.say("Click the cell below the rows and to the right of the columns you want to keep, such as B2. There is nothing above or to the left of A1.", true); return; }
      var td = c.tds[k], h = td.offsetTop, w = td.offsetLeft;
      if (r.row > 1 && h > c.scroll.clientHeight * 0.7 || r.col > 1 && w > c.scroll.clientWidth * 0.8) { c.say("That would freeze most of the screen, so there would be no room to scroll. Click a cell nearer the top left.", true); return; }
      setFreeze(k);
    }
    // Frozen cells use position: sticky. Their places are measured, so this runs after each paint and when the sheet comes into view
    function freeze() {
      if (!on.freeze) { return; }
      var r = X.parseRef(cur().fz || "A1"), top = {}, left = {}, y = 0, x = 0, i;
      var hd = c.colHeads.A.offsetHeight, side = c.rowHeads[1].offsetWidth;
      for (i = 1; i < r.row; i++) { top[i] = hd + y; y += c.rowHeads[i].offsetHeight; }
      for (i = 1; i < r.col; i++) { left[i] = side + x; x += c.colHeads[X.numToCol(i)].offsetWidth; }
      sizes = { h: y, w: x };
      Object.keys(c.tds).forEach(function (k) {
        var p = X.parseRef(k), td = c.tds[k], fr = p.row < r.row, fc = p.col < r.col;
        td.classList.toggle("is-frozen", fr || fc);
        td.classList.toggle("is-frozen2", fr && fc);
        td.classList.toggle("is-fzrow", p.row === r.row - 1);
        td.classList.toggle("is-fzcol", p.col === r.col - 1);
        td.style.top = fr ? top[p.row] + "px" : "";
        td.style.left = fc ? left[p.col] + "px" : "";
      });
      Object.keys(c.rowHeads).forEach(function (n) { c.rowHeads[n].classList.toggle("is-frozen2", n < r.row); c.rowHeads[n].style.top = n < r.row ? top[n] + "px" : ""; });
      Object.keys(c.colHeads).forEach(function (L) { var n = X.parseRef(L + "1").col; c.colHeads[L].classList.toggle("is-frozen3", n < r.col); c.colHeads[L].style.left = n < r.col ? left[n] + "px" : ""; });
    }
    // A sheet in a later step is made while it is hidden, so its places are measured again when it shows
    if (typeof ResizeObserver !== "undefined") { new ResizeObserver(function () { freeze(); if (!c.editing()) { c.markSel(); } }).observe(c.scroll); }

    // --- Comments and notes: a corner mark on the cell, and the text in a box under the sheet when the cell is selected ---
    function openNote(kind) {
      if (c.editing() && !c.commit()) { return; }
      var k = key(), have = cur().notes[k];
      if (have) { c.say(k + " already has a " + have.t + ". Delete it first.", true); return; }
      c.panelOpen((kind === "note" ? "New note on " : "New comment on ") + k, "xl-notebox");
      var area = elx("textarea", "xl-dv-in xl-note-text"), lab = elx("label", "xl-panel-field");
      area.rows = 2; area.maxLength = 300;
      lab.appendChild(elx("span", null, kind === "note" ? "Note (a reminder, with no replies)" : "Comment (other people can reply)"));
      lab.appendChild(area);
      c.panel().appendChild(lab);
      c.panelButtons(kind === "note" ? "Add note" : "Post comment", function () {
        var t = area.value.trim().replace(/\s+/g, " ");
        if (!t) { c.say("Type some words first.", true); area.focus(); return; }
        c.closePanel(false);
        run({ note: { at: k, t: kind, text: t } }, "Added a " + kind + " to " + k + ". The value in the cell has not changed.", "the " + kind + " is taken away");
        c.focusGrid();
      });
      area.focus();
    }
    function paintCallout() {
      if (!callout) { return; }
      var k = key(), nt = cur().notes[k];
      callout.hidden = !nt;
      if (!nt) { return; }
      callout.textContent = "";
      callout.className = "xl-callout xl-callout--" + nt.t;
      callout.appendChild(elx("p", "xl-callout-title", (nt.t === "note" ? "Note on " : "Comment on ") + k));
      nt.says.forEach(function (t, i) { callout.appendChild(elx("p", i ? "xl-callout-reply" : null, (i ? "Reply: " : "") + t)); });
      if (nt.t === "comment" && on.notes && !cur().prot && !c.cfg.lockAll) {
        var row = elx("div", "xl-callout-row"), inp = elx("input", "xl-dv-in"), bt = elx("button", "quiz-button pdf-secondary", "Reply");
        inp.type = "text"; inp.maxLength = 300; inp.setAttribute("aria-label", "Reply to the comment on " + k); inp.setAttribute("autocomplete", "off");
        bt.type = "button";
        var send = function () { var t = inp.value.trim(); if (!t) { inp.focus(); return; } run({ note: { at: k, reply: true, text: t } }, "Your reply is under the comment.", "the reply is taken away"); };
        bt.addEventListener("click", send);
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); send(); } });
        row.appendChild(inp); row.appendChild(bt);
        callout.appendChild(row);
      }
    }

    // --- Input messages: a yellow box beside the selected cell ---
    function paintTip() {
      var r = inputAt(c.get().dv, key()), td = c.tds[key()];
      if (!r) { if (tip) { tip.hidden = true; } return; }
      if (!tip) { tip = elx("div", "xl-intip"); tip.setAttribute("role", "note"); c.scroll.appendChild(tip); }
      tip.textContent = "";
      if (r.ititle) { tip.appendChild(elx("strong", null, r.ititle)); }
      tip.appendChild(elx("span", null, r.imsg));
      tip.hidden = false;
      var y = td.offsetTop + td.offsetHeight + 4, x = td.offsetLeft + 12, room = c.scroll.scrollLeft + c.scroll.clientWidth - tip.offsetWidth - 6;
      if (y + tip.offsetHeight > c.scroll.scrollTop + c.scroll.clientHeight && td.offsetTop - tip.offsetHeight - 4 > 0) { y = td.offsetTop - tip.offsetHeight - 4; }
      tip.style.left = Math.max(c.scroll.scrollLeft + 46, Math.min(x, room)) + "px";
      tip.style.top = y + "px";
    }
    function inputFields(k, labelled, textBox) {   // the Input Message part of the Data Validation box
      if (!on.input) { return null; }
      var old = inputAt(c.get().dv, k) || {}, set = elx("fieldset", "xl-panel-set"), row = elx("div", "xl-panel-row");
      var a = textBox("xl-in-title", old.ititle || ""), b = textBox("xl-in-msg", old.imsg || "");
      set.appendChild(elx("legend", null, "Input Message (shows when the cell is selected)"));
      row.appendChild(labelled("Title", a)); row.appendChild(labelled("Input message", b, "xl-dv-wide"));
      set.appendChild(row);
      return { el: set, read: function (rule) { if (b.value.trim()) { rule.ititle = a.value.trim(); rule.imsg = b.value.trim(); } } };
    }

    // --- Protection ---
    function blocks(k) { var s = cur(); return !!wi && wi.blocks(k) || !!s && s.prot && !s.un[k] && !(tm && TM.canEdit(s, k)); }
    function stops(what) {   // formats and validation rules cannot change on a protected sheet
      if (!cur().prot) { return false; }
      c.say("This sheet is protected, so " + (what === "validate" ? "its rules" : "its formats") + " cannot be changed. Unprotect the sheet first.", true);
      return true;
    }
    function openLock() {
      if (c.editing() && !c.commit()) { return; }
      var b = X.boxText(c.box()), k = key();
      c.panelOpen("Format Cells: Protection (" + b + ")", "xl-lockbox");
      var lab = elx("label", "xl-panel-choice"), inp = elx("input");
      inp.type = "checkbox"; inp.checked = !cur().un[k];
      lab.appendChild(inp); lab.appendChild(elx("span", null, "Locked"));
      c.panel().appendChild(lab);
      c.panel().appendChild(elx("p", "xl-ce-note", "Locking cells has no effect until you protect the sheet (Review > Protect Sheet)."));
      c.panelButtons("OK", function () {
        var lock = inp.checked;
        c.closePanel(false);
        run({ lock: { box: b, on: lock } }, b + (b.indexOf(":") === -1 ? " is" : " are") + " now " + (lock ? "locked" : "unlocked") + ". This starts to work when you protect the sheet.", "the Locked setting is back as it was");
        c.focusGrid();
      });
      inp.focus();
    }
    function protect(what) {
      if (c.editing() && !c.commit()) { return; }
      var sheet = what === "sheet", is = sheet ? cur().prot : doc.wprot;
      if (is) { run(sheet ? { prot: false } : { wprot: false }, sheet ? "The sheet is not protected now. Every cell can be changed." : "The workbook is not protected now. Sheets can be renamed again."); return; }
      c.panelOpen(sheet ? "Protect Sheet" : "Protect Workbook: Structure", "xl-protbox");
      c.panel().appendChild(elx("p", null, sheet ? "People can select every cell, but they can change only the unlocked cells." : "People cannot add, delete, move, hide or rename sheets. They can still change cells."));
      c.panel().appendChild(elx("p", "xl-ce-note", "In Excel you can type a password here. This practice sheet does not use one, so anyone can take the protection off."));
      c.panelButtons("OK", function () {
        c.closePanel(false);
        run(sheet ? { prot: true } : { wprot: true }, sheet ? "The sheet is protected. Try to change a locked cell, then an unlocked one." : "The workbook is protected. Rename Sheet does not work now.");
        c.focusGrid();
      });
      var ok = c.panel().querySelector(".xl-panel-ok");
      if (ok) { ok.focus(); }
    }

    // --- Sheet names ---
    function rename() {
      if (!on.book) { return; }
      if (c.editing() && !c.commit()) { return; }
      if (doc.wprot) { c.say("Workbook is protected and cannot be changed.", true); return; }
      var from = doc.tabs[doc.active];
      c.panelOpen("Rename the sheet " + from, "xl-renbox");
      var lab = elx("label", "xl-panel-field"), inp = elx("input", "xl-dv-in");
      inp.type = "text"; inp.value = from; inp.maxLength = 31; inp.setAttribute("autocomplete", "off");
      lab.appendChild(elx("span", null, "New name")); lab.appendChild(inp);
      c.panel().appendChild(lab);
      function ok() {
        var to = inp.value.trim();
        if (to === from) { c.closePanel(); return; }
        if (run({ rename: { from: from, to: to } }, "The sheet is now called " + to + ". Formulas that used the old name have changed too.")) { c.closePanel(); } else { inp.focus(); }
      }
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } });
      c.panelButtons("OK", ok);
      inp.focus(); inp.select();
    }

    aim();
    function region() {   // the selected cells, or the whole list round one cell
      pull();
      var b = c.box();
      if (b.c1 === b.c2 && b.r1 === b.r2) { b = regionAt(cur(), key()); }
      return b && b.r2 > b.r1 ? X.boxText(b) : "";
    }
    if (on.pivot || doc.sheets[0].pv) { pv = PV.attach(c, { sheet: function () { return doc.sheets[0]; }, run: function (op, said, what) { return run({ pv: op }, said, what); }, region: region }); }
    if (on.charts || doc.sheets[0].cx) {
      cx = CX.attach(c, { sheet: function () { return doc.sheets[0]; }, run: function (op, said, what) { return run({ cx: op }, said, what); }, region: region,
        read: function (box) { pull(); return lister(doc, doc.sheets[0])(box); } });
    }
    if (EC && (on.expcharts || on.datacharts || doc.sheets[0].ec)) {
      ec = EC.attach(c, { sheet: function () { return doc.sheets[0]; }, run: function (op, said, what) { return run({ ec: op }, said, what); }, region: region,
        read: function (box) { pull(); return lister(doc, doc.sheets[0])(box); } });
    }
    if (on.goalseek) { gs = GS.attach(c, { sheet: function () { pull(); return cur(); }, names: function () { return doc.names; }, other: function () { return otherOf(doc, doc.active); }, run: function (op, said, what) { return run({ gs: op }, said, what); } }); }
    if (on.tables && TB) { tb = TB.attach(c, { sheet: function () { pull(); return cur(); }, names: function () { return c.get().names; }, run: function (op, said, what) { return run({ tb: op, at: key() }, said, what); } }); }
    if (EN && (on.series || on.flash || on.codes || on.manage)) { en = EN.attach(c, { on: on, sheet: function () { pull(); return cur(); }, names: function () { return c.get().names; }, run: function (op, said, what) { return run({ en: op }, said, what); } }); }
    if (TM && (on.links || on.calc || on.ranges || on.consol)) { tm = TM.attach(c, { on: on, doc: function () { pull(); return doc; }, sheet: function () { pull(); return cur(); }, run: function (op, said, what) { return run({ tm: op }, said, what); } }); }
    if (AU && AU.options.some(function (k) { return on[k]; })) { au = AU.attach(c, { on: on, doc: function () { pull(); return doc; }, sheet: function () { pull(); return cur(); }, go: function (i) { go(i, true); }, run: function (op, said, what) { return run({ au: op }, said, what); } }); }
    if (WI && WI.options.some(function (k) { return on[k]; })) { wi = WI.attach(c, { on: on, doc: function () { pull(); return doc; }, sheet: function () { pull(); return cur(); }, run: function (op, said, what) { return run({ wi: op }, said, what); } }); }
    return {
      del: wi && wi.del,
      tidy: (tb || wi) && function (k, raw) { var no = wi ? wi.typed(raw) : ""; if (no || !tb) { return { why: no, raw: raw }; } var g = c.get(); return TB.tidy(g.names, g.cells, k, raw); },
      word: tb && tb.word,
      typed: tb && function (k, raw, before) {   // tried on a copy first, so that nothing goes on the Undo list when nothing changes
        var g = c.get(), t = { cells: copy(g.cells), fmts: copy(g.fmts), flt: copy(g.flt || null) }, size = { cols: c.cfg.cols, rows: c.cfg.rows };
        if (TB.typed(t, copy(g.names), k, raw, before, size)) { run({ tb: { typed: { key: k, raw: raw, before: before } } }, "", "your typing stays, but the table did not change"); }
      },
      active: function () { return doc.active; }, tabs: function () { return doc.tabs; }, go: go, run: run, rename: rename,
      entryFmt: function (k, raw) { var g = c.get(); return on.dates ? entryFmt(k, raw, g.cells, g.fmts) : null; }, f4: f4, blocks: blocks, stops: stops,
      goTab: function (t) { go(tabNamed(doc, t), true); },
      prefix: function () { return prefix(doc, doc.active); },
      readTab: function (t) { var i = t.indexOf("!") === -1 ? -1 : tabNamed(doc, t.slice(0, t.lastIndexOf("!"))); return two && i >= 0 ? doc.tabs[i] + "!" : ""; },
      handRows: function () { return handRows(cur()); }, gutter: gutter,
      stopSort: function (b) {   // Excel offers to remove the subtotals first; here the learner does it with Remove All
        if (!on.subt || !subRows(cur(), b).length) { return false; }
        c.say("This list has subtotals. Click Subtotal, then Remove All, before you sort it again.", true);
        return true;
      },
      blockedMsg: function () { if (wi && wi.blocks(key())) { c.say(wi.part(), true); return; } if (tm && tm.ask()) { return; } c.say(PROTECTED, true); },
      view: function () { if (!doc.calc && !doc.lk) { return null; } pull(); return { cells: TM.shown(doc, doc.active), other: TM.other(doc, doc.active) }; },   // Manual calculation: the answers that show now. A linked file: its values as last read
      first: function () { if (doc.active) { show(0); tint(); } },   // before a reset
      // After a reset: the first sheet's cells are in place already. Saved work has "_adv" (locks, notes and so on) and "_s2" (the second sheet)
      load: function (e) {
        doc = start(c.sheet);
        if (cx) { cx.reset(); }
        if (ec) { ec.reset(); }
        if (e._adv && e._adv.s && e._adv.s.length === doc.sheets.length) { setMeta(e._adv); }
        if (two && e._s2) {
          var s = doc.sheets[1];
          Object.keys(e._s2.cells || {}).forEach(function (k) { if (e._s2.cells[k] === "") { delete s.cells[k]; } else { s.cells[k] = String(e._s2.cells[k]); } });
          if (e._s2.fmts) { s.fmts = copy(e._s2.fmts); }
          if (e._s2.dv) { s.dv = X.normDv(e._s2.dv); }
        }
        pull();
        aim();
        if (au) { au.load(); }
        if (c.second()) { c.second().sync(); }
      },
      edits: function (first1) {
        pull();
        var i = doc.active, out;
        if (i) { show(0); }
        out = first1();
        if (i) { show(i); }
        if (JSON.stringify(meta(doc)) !== JSON.stringify(meta(first))) { out._adv = copy(meta(doc)); }
        if (two) {
          var s = doc.sheets[1], p = ps[1], d = {}, x = {};
          Object.keys(Object.assign({}, s.cells, p.cells)).forEach(function (k) { if ((s.cells[k] || "") !== (p.cells[k] || "")) { d[k] = s.cells[k] || ""; } });
          if (Object.keys(d).length) { x.cells = d; }
          if (JSON.stringify(s.fmts) !== JSON.stringify(p.fmt)) { x.fmts = copy(s.fmts); }
          if (JSON.stringify(s.dv) !== JSON.stringify(p.dv)) { x.dv = copy(s.dv); }
          if (Object.keys(x).length) { out._s2 = x; }
        }
        return out;
      },
      restore: function (m) { setMeta(m); },
      doc: function () { pull(); return doc; },
      ribbon: ribbon, refresh: refresh, inputFields: inputFields, freeze: freeze,
      frozen: function (k) { var r = X.parseRef(cur().fz || "A1"), p = X.parseRef(k); return { h: sizes.h, w: sizes.w, row: p.row < r.row, col: p.col < r.col }; },
      place: function () { callout = elx("div", "xl-callout"); callout.hidden = true; callout.setAttribute("role", "note"); c.root.appendChild(callout); if (on.import && doc.txt && !c.cfg.lockAll) { fileBox(); } if (pv) { pv.place(); } if (cx) { cx.place(); } if (ec) { ec.place(); } if (tm) { tm.place(); } if (au) { au.place(); } if (wi) { wi.place(); } },
      onSel: function () { paintCallout(); paintTip(); if (gs) { gs.onSel(); } if (au) { au.onSel(); } if (wi) { wi.onSel(); } },
      paint: function () {
        var s = cur();
        Object.keys(c.tds).forEach(function (k) {
          var nt = s.notes[k], td = c.tds[k];
          td.classList.toggle("has-note", !!nt && nt.t === "note");
          td.classList.toggle("has-comment", !!nt && nt.t === "comment");
          if (nt || s.un[k]) { td.setAttribute("aria-label", td.getAttribute("aria-label") + (nt ? ", has a " + nt.t : "") + (s.un[k] ? ", unlocked" : "")); }
        });
        c.root.classList.toggle("is-protected", s.prot);
        outline();
        if (pv) { pv.paint(); }
        if (cx) { cx.paint(); }
        if (ec) { ec.paint(); }
        if (gs) { gs.paint(); }
        if (tb) { tb.paint(); }
        if (tm) { tm.paint(); }
        if (au) { au.paint(); }
        if (wi) { wi.paint(); }
      },
      help: function () {
        var t = c.coarse ? "tap" : "click", h = "";
        if (on.f4) { h += c.coarse ? " While you type a formula, the $ (F4) button changes the reference at the cursor." : " While you type a formula, F4 or the $ (F4) button changes the reference at the cursor."; }
        if (two) { h += " There are two sheets: use the tabs under the grid. While you type a formula, " + t + " the other tab, then a cell, to use it."; }
        if (on.dates) { h += " Date and time formats: pick the cells, then choose from the Number format list or click the Custom button."; }
        if (on.rules) { h += " New Rule colours cells with your own formula. Write it for the top-left cell of the cells you select."; }
        if (on.freeze) { h += " Freeze Panes: " + t + " the cell below and to the right of what you want to keep, then " + t + " the button."; }
        if (on.notes) { h += " Comments and notes: pick a cell, then a button above the sheet. A small mark shows in the corner of the cell."; }
        if (on.import) { h += " " + t.charAt(0).toUpperCase() + t.slice(1) + " Open to import the text file. A ' in front of digits in the formula bar means that Excel keeps them as text."; }
        if (on.split) { h += " Text to Columns: pick the cells in one column, then " + t + " the button."; }
        if (on.dups) { h += " Remove Duplicates: " + t + " a cell in the table, then the button."; }
        if (on.pvals) { h += " Paste Values: copy the cells, pick where they go, then " + t + " Paste Values."; }
        if (on.replace) { h += " Replace changes a word in the selected cells, or on the whole sheet when one cell is selected."; }
        if (on.hide) { h += " Hide Rows hides the rows of the selected cells. Unhide Rows brings them back."; }
        if (on.outline) { h += " Group: pick cells in the rows, then " + t + " Group. The +, \u2212 and number buttons beside the row numbers open and close the groups."; }
        if (on.subt) { h += " Subtotal: " + t + " a cell in the list, then the button."; }
        if (on.pivot) { h += pv.help(); }
        if (on.charts) { h += cx.help(); }
        if (on.expcharts || on.datacharts) { h += ec.help(); }
        if (gs) { h += gs.help(); }
        if (tb) { h += tb.help(); }
        if (en) { h += en.help(); }
        if (tm) { h += tm.help(); }
        if (au) { h += au.help(); }
        if (wi) { h += wi.help(); }
        if (on.arrays && AY) { h += AY.help(c.coarse); }
        if (on.clock && FX) { h += FX.help(); }
        if (on.protect) { h += " Protection: pick the cells, open Protection\u2026 and untick Locked, then " + t + " Protect Sheet."; }
        return h;
      }
    };
  }

  var api = { use: function (lib) { X = lib; PV.use(lib); CX.use(lib); GS.use(lib); if (TB) { TB.use(lib); } if (EN) { EN.use(lib); } if (TM) { TM.use(lib); } if (WI) { WI.use(lib); } if (EC) { EC.use(lib, CX); } }, parseLine: parseLine, applyOp: applyOp, start: start, solve: solve, mark: mark, check: check, checks: CHECKS, cycle: cycle, attach: attach, otherOf: otherOf };
  if (typeof window !== "undefined") { window.ExcelAdvanced = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
