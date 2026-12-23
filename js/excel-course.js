/* Excel Basic course (excel-course/ pages, built by generate.py from content/excel-course).
   A small spreadsheet that works like Excel, used by the lesson player in js/py-course.js (window.ExcelCourse).
   It must load before py-course.js.

   Parts of this file:
   1. Cell references: "B3" <-> column 2, row 3
   2. Typed values: what Excel does with what you type (numbers, text, TRUE/FALSE, 'text, 50%, 1,200)
   3. Formula engine: tokens, a parser (Excel's order of operators), functions and Excel error codes
   4. A sheet: works out every cell, finds circular references
   4b. Cell formats: number formats (Currency, Percentage, dates), fonts, colours, borders, alignment, merged cells
   4c. Sorting and filtering: Excel's sort order, whole rows move with their formats, filter arrows and hidden rows
   5. Checks for Submit: value, uses_function, uses_refs, absolute_ref, text, format, sorted, filtered
   6. Colours for formulas in code boxes and the cheat sheet
   4f. Data validation rules and Custom Filters (Excel for IGCSE ICT, Section 7): a sheet with "custom": true (and "sort": true) has Text
   Filters, And / Or and Add Level; "valid": true adds the Data Tools group; "dv" gives starting rules. Check: validation.
   Excel Advanced (js/excel-advanced.js, only on /excel-advanced/ pages) adds freeze panes, comments and notes, protection, input messages, F4 and a
   second sheet that can be changed. This file calls it through ADV(); without it, or on a sheet with no "adv" list, nothing here changes.
   7. The spreadsheet on the page: Name Box, formula bar, grid, typing in cells, Show formulas, column widths,
      selecting a range, copy and paste, the fill handle, Fill down and Fill right (references change as in Excel)
   8. Task editor (Submit, Reset, Undo reset) and examples on the page ([data-xl-sheet])

   Content format (content/excel-course/section-N.json), for a code step or an example:
     "sheet": { "cells": {"A1": "Item", "B2": "3"}, "cols": 5, "rows": 8, "open": ["B4"], "target": ["B6"],
                "bold": ["A1", "B1"], "widths": {"A": 120} }
   Cells in "cells" are locked (part of the task) unless listed in "open". Empty cells can always be typed in.
   "target" cells are tinted, to show where to type. "fill": true adds Copy, Paste, Fill down and Fill right buttons (for phones).
   "ribbon": true adds the mini ribbon (Font, Alignment and Number buttons), and "fmt": {"A1": {"b": true, "bg": "#FFF2CC"}} gives
   starting formats (see 4b). Solution lines like "Format A1:D1: Bold, Fill colour Light yellow" apply formats.
   "insdel": true adds the Cells group (Insert Row, Insert Column, Delete Row, Delete Column) and an Undo button; every cell can then be
   changed, and formulas follow their cells. Solution lines like "Insert row 3" or "Delete column B" are applied in order with the cell lines.
   "csv": "SALES.CSV" shows the sheet as a CSV file just opened, with a Save As .xlsx button (check file_type "xlsx"; solution line "Save as xlsx").
   "names": true adds the Formulas group (Define Name, Name Manager) and an Undo button, and lets the Name Box name the selected cells: type
   Sold and press Enter. "named": {"Sold": "B2:B9"} starts with names (see 3b). Names work in formulas, such as =SUM(Sold). Solution lines like
   "Name B2:B9 as Sold" and "Delete name Sold" are applied in order with the cell lines (check named_range, uses_name).
   "other": {"name": "Prices", "tab": "Orders", "cells": {...}, "cols": 3, "rows": 6} adds a second sheet to look things up in (read only), with
   sheet tabs under the grid ("tab" names the first one). A name that ends in .csv, such as "prices.csv", is another open file. Formulas
   use it as Prices!$A$2:$C$6 or prices.csv!$A$2:$C$6, and a click or drag on it while typing a formula puts the reference in.
   "page": true (Excel for IGCSE ICT, Section 8) adds the Page Layout, Rows & Columns and Print Preview buttons, a MOP$ currency format and
   ##### for numbers that do not fit (see 4g); "setup" holds the starting page setup. Solution lines like "Page orientation: Landscape",
   "Column A width 20" and "Print values". Checks: page, layout, readable, printed.
   "sort": true adds the Sort & Filter group (A to Z, Z to A, Sort, Filter, Clear) and an Undo button, and "filter": {"box": "A1:D9",
   "crit": {}} starts with filter arrows (see 4c). Solution lines like "Sort A2:D9 by C: Smallest to Largest" sort and filter. A task's "solution" is a list like ["B6: =SUM(B2:B5)"]. */
(function () {
  "use strict";

  // Excel Advanced's extra parts (js/excel-advanced.js, loaded before this file), or null
  function TBL() { return (typeof window !== "undefined" ? window.ExcelTables : typeof globalThis !== "undefined" ? globalThis.ExcelTables : null) || null; }   // Excel tables (js/excel-tables.js, Excel Expert only)
  function ENT() { return (typeof window !== "undefined" ? window.ExcelEntry : typeof globalThis !== "undefined" ? globalThis.ExcelEntry : null) || null; }   // number format codes and the Rules Manager (js/excel-entry.js, Excel Expert only)
  // Dynamic arrays (js/excel-arrays.js, Excel Expert only): null on the pages of the other courses
  function ARR() { return (typeof window !== "undefined" ? window.ExcelArrays : typeof globalThis !== "undefined" ? globalThis.ExcelArrays : null) || null; }
  // LET, LAMBDA, named functions, SWITCH and working days (js/excel-functions.js, Excel Expert only): null on the pages of the other courses
  function FN() { return (typeof window !== "undefined" ? window.ExcelFunctions : typeof globalThis !== "undefined" ? globalThis.ExcelFunctions : null) || null; }
  // Tracing, Evaluate Formula, green triangles and the Watch Window (js/excel-audit.js, Excel Expert only): null on the pages of the other courses
  function AUD() { return (typeof window !== "undefined" ? window.ExcelAudit : typeof globalThis !== "undefined" ? globalThis.ExcelAudit : null) || null; }
  function ADV() { return (typeof window !== "undefined" ? window.ExcelAdvanced : typeof globalThis !== "undefined" ? globalThis.ExcelAdvanced : null) || null; }

  var MAX_COL = 16384, MAX_ROW = 1048576;   // XFD1048576, the last cell of an Excel sheet

  /* ---------- 1. Cell references ---------- */

  function colToNum(letters) {
    var n = 0;
    for (var i = 0; i < letters.length; i++) { n = n * 26 + (letters.charCodeAt(i) - 64); }
    return n;
  }
  function numToCol(n) {
    var s = "";
    while (n > 0) { s = String.fromCharCode(65 + ((n - 1) % 26)) + s; n = Math.floor((n - 1) / 26); }
    return s;
  }
  // "b3", "$B$3" -> {col: 2, row: 3}; null if it is not a cell reference inside the sheet's limits
  function parseRef(text) {
    var m = /^\$?([A-Za-z]{1,3})\$?(\d{1,7})$/.exec(String(text).trim());
    if (!m) { return null; }
    var col = colToNum(m[1].toUpperCase()), row = parseInt(m[2], 10);
    if (col < 1 || col > MAX_COL || row < 1 || row > MAX_ROW) { return null; }
    return { col: col, row: row };
  }
  function refKey(col, row) { return numToCol(col) + row; }
  function normKey(text) { var r = parseRef(text); return r ? refKey(r.col, r.row) : null; }

  /* ---------- 2. Typed values ---------- */

  function XlError(code) { this.code = code; }   // a value such as #DIV/0! shown in a cell
  function isErr(v) { return v instanceof XlError; }
  var NUMBER = /^[+-]?[$£€]?(\d{1,3}(,\d{3})+|\d+)?(\.\d+)?%?$/;

  /* What Excel stores when you type text into a cell (not a formula): a number, TRUE or FALSE, or text.
     "1,200" and "$5" become numbers, "50%" becomes 0.5, and a ' at the start keeps the rest as text. */
  function typedValue(raw) {
    var s = String(raw == null ? "" : raw);
    if (s === "") { return null; }
    if (s.charAt(0) === "'") { return s.slice(1); }
    var t = s.trim();
    if (/^(true|false)$/i.test(t)) { return t.toUpperCase() === "TRUE"; }
    if (NUMBER.test(t) && /\d/.test(t)) {
      var pct = /%$/.test(t);
      var n = parseFloat(t.replace(/[$£€,%]/g, ""));
      if (!isNaN(n)) { return pct ? n / 100 : n; }
    }
    var ds = parseDate(t);
    if (ds !== null) { return ds; }
    var tm = parseTime(t);
    if (tm) { return tm.v; }
    return s;
  }

  /* Dates: Excel stores a date as a whole number, the days since the start of 1900 (25/12/2026 is 46381). This page reads dates
     day first (25/12/2026, 25-12-26, 25 Dec 2026) or as 2026-12-25, as Excel does with UK region settings. Returns null if t is not a date. */
  var MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"];
  var DAY0 = Date.UTC(1899, 11, 30), DAYMS = 864e5;
  function dateSerial(y, m, d) {
    if (y < 100) { y += y < 30 ? 2000 : 1900; }
    if (m < 1 || m > 12 || d < 1 || y > 9999) { return null; }
    var t = Date.UTC(y, m - 1, d), dt = new Date(t);
    if (dt.getUTCDate() !== d || dt.getUTCMonth() !== m - 1) { return null; }
    var n = Math.round((t - DAY0) / DAYMS);
    return n >= 61 ? n : null;   // before 1 March 1900 Excel's numbering is a day out, so those stay as text here
  }
  function parseDate(t) {
    var m;
    if ((m = /^(\d{1,2})[/.-](\d{1,2})[/.-](\d{2}|\d{4})$/.exec(t))) { return dateSerial(+m[3], +m[2], +m[1]); }
    if ((m = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(t))) { return dateSerial(+m[1], +m[2], +m[3]); }
    if ((m = /^(\d{1,2})[ -]([A-Za-z]{3,9})\.?,?[ -](\d{2}|\d{4})$/.exec(t))) {
      var name = m[2].toLowerCase(), mo = -1;
      MONTHS.forEach(function (full, k) { if (full === name || (name.length === 3 && full.slice(0, 3) === name) || (name === "sept" && k === 8)) { mo = k; } });
      return mo < 0 ? null : dateSerial(+m[3], mo + 1, +m[1]);
    }
    return null;
  }
  /* Times: Excel stores a time as a part of one day (12:00 is 0.5). Reads 9:30, 09:30:15, 9:30 PM, 37:30 (a length of time) and a date with
     a time (14/03/2027 22:00). Returns { v: the number, code: the format Excel gives the cell } or null if t is not a time. */
  function parseTime(t) {
    var m = /^(?:(\S+(?:[ ][A-Za-z]{3,9}[ ]\d{2,4})?)[ ]+)?(\d{1,4}):([0-5]?\d)(?::([0-5]?\d))?(?:[ ]([AaPp])[Mm]?)?$/.exec(t);
    if (!m) { return null; }
    var day = m[1] ? parseDate(m[1]) : 0, h = +m[2], pm = m[5] ? m[5].toUpperCase() : "";
    if (day === null || (pm && h > 12) || (m[1] && h > 23)) { return null; }
    if (pm) { h = h % 12 + (pm === "P" ? 12 : 0); }
    var code = pm ? "h:mm" + (m[4] ? ":ss" : "") + " AM/PM" : h > 23 ? "[h]:mm:ss" : "hh:mm" + (m[4] ? ":ss" : "");
    return { v: day + (h * 3600 + m[3] * 60 + (+m[4] || 0)) / 86400, code: (m[1] ? "dd/mm/yyyy " : "") + code };
  }
  // The day, month and year of a serial number. Excel starts with day 0 of January 1900 and has a 29 February 1900 that never happened (60).
  function ymd(serial) {
    var n = Math.floor(serial);
    if (n === 0) { return { d: 0, m: 1, y: 1900, w: 6 }; }
    if (n === 60) { return { d: 29, m: 2, y: 1900, w: 3 }; }
    var dt = new Date(DAY0 + n * DAYMS + (n < 60 ? DAYMS : 0));
    return { d: dt.getUTCDate(), m: dt.getUTCMonth() + 1, y: dt.getUTCFullYear(), w: (n - 1) % 7 };   // w: 0 is Sunday
  }
  function isFormula(raw) { return typeof raw === "string" && raw.charAt(0) === "=" && raw.length > 1; }

  /* ---------- 3. Formula engine ---------- */

  function SyntaxErr(msg) { this.msg = msg; }
  var FUNCS = ["SUM", "AVERAGE", "MIN", "MAX", "COUNT", "COUNTA", "ROUND", "INT", "IF", "COUNTIF", "SUMIF", "SUMIFS", "COUNTIFS", "AVERAGEIF", "AVERAGEIFS", "COUNTBLANK", "AND", "OR", "NOT", "VLOOKUP", "HLOOKUP", "XLOOKUP",
    "LEFT", "RIGHT", "MID", "FIND", "LEN", "TRIM", "VALUE",   // this line: Excel Advanced, Section 2
    "DATE", "DAY", "MONTH", "YEAR", "WEEKDAY", "TIME",   // Excel Advanced, Section 3
    "IFS", "MAXIFS", "MINIFS", "MAXA", "IFERROR", "ISERROR",   // Excel Advanced, Section 4
    "MATCH", "INDEX", "LOOKUP", "TRANSPOSE",   // Excel Advanced, Section 5
    "SUBTOTAL"];   // Excel Advanced, Section 7

  /* A reference to another sheet or file: Prices!A2, 'Price list'!A2, prices.csv!A2 or [prices.csv]prices!A2. The key of such a cell is
     the sheet's name in capitals, ! and the cell: PRICES!A2. */
  var SHEET_NAME = /^(?:'(?:[^']|'')+'|\[[^\]]+\][A-Za-z0-9_.]*|[A-Za-z_][A-Za-z0-9_.]*)!/;
  function sheetKey(text) {
    var t = String(text).replace(/!$/, "").replace(/^'|'$/g, "").replace(/''/g, "'"), file = /^(?:.*\\)?(\[([^\]]+)\].*)$/.exec(t);   // a closed file has its folder in front: 'C:\Team\[Costs.xlsx]June'!A2
    return (!file ? t : /\.xlsx$/i.test(file[2]) ? file[1] : file[2]).toUpperCase();   // a workbook keeps its sheet name: [COSTS.XLSX]JUNE
  }
  function keyRef(key) { return parseRef(key.slice(key.lastIndexOf("!") + 1)); }   // "PRICES!A2" or "A2" -> {col: 1, row: 2}
  function nodeKey(node, col, row) { return (node.sheet ? node.sheet + "!" : "") + refKey(col, row); }

  function tokenize(src) {
    var tokens = [], i = 0, m, tb = src.indexOf("[") === -1 ? null : TBL(), sr;
    while (i < src.length) {
      var ch = src.charAt(i), rest = src.slice(i);
      sr = null;
      if (tb && !(ch === "[" && SHEET_NAME.test(rest))) { try { sr = tb.token(rest); } catch (e) { throw new SyntaxErr(e); } }   // Orders[Total] or [@Price]
      if (sr) { tokens.push({ t: "sref", v: rest.slice(0, sr.len), node: sr.node }); i += sr.len; continue; }
      if (/\s/.test(ch)) { i++; continue; }
      if (/^#REF!/i.test(rest)) { tokens.push({ t: "err", v: "#REF!" }); m = ["#REF!"]; }
      else if ((m = /^(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?/.exec(rest))) { tokens.push({ t: "num", v: parseFloat(m[0]), s: m[0] }); }
      else if (ch === '"') {
        var j = i + 1, str = "";
        for (;;) {
          if (j >= src.length) { throw new SyntaxErr("A piece of text in quotes has no closing quote mark."); }
          if (src.charAt(j) === '"') {
            if (src.charAt(j + 1) === '"') { str += '"'; j += 2; continue; }
            break;
          }
          str += src.charAt(j++);
        }
        tokens.push({ t: "str", v: str });
        i = j + 1;
        continue;
      } else if ((m = SHEET_NAME.exec(rest))) { tokens.push({ t: "sheet", v: sheetKey(m[0]) }); }
      else if ((m = /^\$?[A-Za-z]{1,3}\$?\d+(?![A-Za-z_(])/.exec(rest)) && parseRef(m[0])) { tokens.push({ t: "ref", v: m[0].toUpperCase() }); }
      else if ((m = /^[A-Za-z_][A-Za-z0-9_.]*/.exec(rest))) { tokens.push({ t: "id", v: m[0].toUpperCase() }); }
      else if ((m = /^(<>|<=|>=)/.exec(rest))) { tokens.push({ t: m[0] }); }
      else if ("+-*/^&=<>(),:%".indexOf(ch) !== -1 || ch === "#" && ARR()) { tokens.push({ t: ch }); m = [ch]; }
      else { throw new SyntaxErr("The character " + ch + " cannot be used in a formula."); }
      i += m[0].length;
    }
    return tokens;
  }

  // Excel's order: brackets, ranges (:), minus sign, %, ^, * and /, + and -, & (join), then comparisons (= <> < > <= >=)
  function parseFormula(src) {
    var p = { tokens: tokenize(src), pos: 0 };
    if (!p.tokens.length) { throw new SyntaxErr("There is nothing after the = sign."); }
    var ast = cmp(p);
    if (p.pos !== p.tokens.length) { throw new SyntaxErr("Part of this formula is not understood. Check for a missing sign or an extra bracket."); }
    return ast;
  }
  function peek(p, t) { var k = p.tokens[p.pos]; return !!k && k.t === t; }
  function take(p, t) { if (!peek(p, t)) { throw new SyntaxErr(t === ")" ? "A bracket is not closed. Every ( needs a )." : "Something is missing in this formula."); } p.pos++; }
  function cmp(p) {
    var n = cat(p);
    while (["=", "<>", "<", ">", "<=", ">="].some(function (o) { return peek(p, o); })) {
      var op = p.tokens[p.pos++].t;
      n = { type: "bin", op: op, l: n, r: cat(p) };
    }
    return n;
  }
  function cat(p) { var n = add(p); while (peek(p, "&")) { p.pos++; n = { type: "bin", op: "&", l: n, r: add(p) }; } return n; }
  function add(p) { var n = mul(p); while (peek(p, "+") || peek(p, "-")) { var op = p.tokens[p.pos++].t; n = { type: "bin", op: op, l: n, r: mul(p) }; } return n; }
  function mul(p) { var n = pow(p); while (peek(p, "*") || peek(p, "/")) { var op = p.tokens[p.pos++].t; n = { type: "bin", op: op, l: n, r: pow(p) }; } return n; }
  function pow(p) { var n = pct(p); while (peek(p, "^")) { p.pos++; n = { type: "bin", op: "^", l: n, r: pct(p) }; } return n; }
  function pct(p) { var n = unary(p); while (peek(p, "%")) { p.pos++; n = { type: "pct", a: n }; } return n; }
  function unary(p) {
    if (peek(p, "-")) { p.pos++; return { type: "neg", a: unary(p) }; }
    if (peek(p, "+")) { p.pos++; return unary(p); }
    return primary(p);
  }
  function argList(p) {   // the parts of a function, from ( to )
    var args = [];
    p.pos++;
    if (!peek(p, ")")) {
      args.push(peek(p, ",") ? { type: "blank" } : cmp(p));
      while (peek(p, ",")) { p.pos++; args.push(peek(p, ",") || peek(p, ")") ? { type: "blank" } : cmp(p)); }
    }
    take(p, ")");
    return args;
  }
  function primary(p) {
    var t = p.tokens[p.pos];
    if (!t) { throw new SyntaxErr("The formula ends too soon. Something is missing after the last sign."); }
    if (t.t === "num") { p.pos++; return { type: "num", v: t.v }; }
    if (t.t === "str") { p.pos++; return { type: "str", v: t.v }; }
    if (t.t === "sref") { p.pos++; return t.node; }   // a structured reference: resolveNames turns it into cells
    if (t.t === "err") { p.pos++; return { type: "err", v: t.v }; }   // a reference that was copied off the sheet
    if (t.t === "(") { p.pos++; var inner = cmp(p); take(p, ")"); return AUD() ? Object.assign({}, inner, { par: true }) : inner; }   // par and src: how it was typed, for Evaluate Formula
    var sheet = "";
    if (t.t === "sheet") {
      sheet = t.v;
      t = p.tokens[++p.pos];
      if (!t || t.t !== "ref") { throw new SyntaxErr("A cell or range must come after the ! sign, like Prices!A2:B6."); }
    }
    if (t.t === "ref") {
      p.pos++;
      var from = parseRef(t.v);
      if (peek(p, ":")) {
        p.pos++;
        var nt = p.tokens[p.pos];
        if (!nt || nt.t !== "ref") { throw new SyntaxErr("A range needs a cell on both sides of the colon, like B2:B6."); }
        p.pos++;
        return Object.assign({ type: "range", from: from, to: parseRef(nt.v), sheet: sheet }, AUD() ? { src: t.v + ":" + nt.v } : null);
      }
      if (peek(p, "#")) { p.pos++; return { type: "spill", ref: from, sheet: sheet }; }   // D2#: the cells that the formula in D2 fills
      return Object.assign({ type: "ref", ref: from, sheet: sheet }, AUD() ? { src: t.v } : null);
    }
    if (t.t === "id") {
      p.pos++;
      if (peek(p, "(")) {
        var call = { type: "call", name: t.v, args: argList(p) }, why = FN() ? FN().problem(call) : "";
        if (why) { throw new SyntaxErr(why); }
        while (FN() && peek(p, "(")) { call = { type: "apply", fn: call, args: argList(p) }; }   // =LAMBDA(a,b,a*b)(2,3): the last brackets call it
        return call;
      }
      if (t.v === "TRUE" || t.v === "FALSE") { return { type: "bool", v: t.v === "TRUE" }; }
      return { type: "name", v: t.v };   // a word Excel does not know: #NAME?
    }
    throw new SyntaxErr("Part of this formula is not understood. Check for a missing sign or an extra bracket.");
  }

  // Changing values from one kind to another, as Excel does
  function toNum(v) {
    if (isErr(v)) { throw v; }
    if (v === null) { return 0; }
    if (typeof v === "number") { return v; }
    if (typeof v === "boolean") { return v ? 1 : 0; }
    var t = typedValue(v);
    if (typeof t === "number") { return t; }
    throw new XlError("#VALUE!");
  }
  function toText(v) {
    if (isErr(v)) { throw v; }
    if (v === null) { return ""; }
    if (typeof v === "boolean") { return v ? "TRUE" : "FALSE"; }
    if (typeof v === "number") { return fmtNumber(v); }
    return String(v);
  }
  function toBool(v) {
    if (isErr(v)) { throw v; }
    if (v === null) { return false; }
    if (typeof v === "boolean") { return v; }
    if (typeof v === "number") { return v !== 0; }
    var u = String(v).toUpperCase();
    if (u === "TRUE") { return true; }
    if (u === "FALSE") { return false; }
    throw new XlError("#VALUE!");
  }
  // Excel compares numbers < text < TRUE/FALSE, and text without caring about capitals
  function compare(a, b) {
    if (a === null) { a = typeof b === "string" ? "" : typeof b === "boolean" ? false : 0; }
    if (b === null) { b = typeof a === "string" ? "" : typeof a === "boolean" ? false : 0; }
    var rank = function (v) { return typeof v === "number" ? 0 : typeof v === "string" ? 1 : 2; };
    if (rank(a) !== rank(b)) { return rank(a) - rank(b); }
    if (typeof a === "string") { a = a.toLowerCase(); b = b.toLowerCase(); }
    if (typeof a === "boolean") { a = a ? 1 : 0; b = b ? 1 : 0; }
    return a < b ? -1 : a > b ? 1 : 0;
  }
  function roundHalfAway(x, d) {
    var f = Math.pow(10, d);
    var y = Math.abs(x) * f;
    y = Math.round(y + 1e-9 * Math.max(1, y));   // 2.675 is stored as 2.67499..., Excel still rounds it to 2.68
    return (x < 0 ? -y : y) / f;
  }

  function rangeCells(node) {
    var out = [];
    var c1 = Math.min(node.from.col, node.to.col), c2 = Math.max(node.from.col, node.to.col);
    var r1 = Math.min(node.from.row, node.to.row), r2 = Math.max(node.from.row, node.to.row);
    if ((c2 - c1 + 1) * (r2 - r1 + 1) > 20000) { throw new XlError("#VALUE!"); }   // far bigger than any practice sheet
    for (var r = r1; r <= r2; r++) { for (var c = c1; c <= c2; c++) { out.push(nodeKey(node, c, r)); } }
    return out;
  }

  // COUNTIF and SUMIF: ">5", "<>0", "=apple", "app*", 10
  function matcher(crit) {
    if (typeof crit === "number" || typeof crit === "boolean") { return function (v) { return v !== null && compare(v, crit) === 0; }; }
    var s = crit === null ? "" : String(crit);
    var m = /^(<=|>=|<>|<|>|=)?([\s\S]*)$/.exec(s);
    var op = m[1] || "=", rhs = m[2];
    var target = typedValue(rhs);
    if (target === null) { target = ""; }
    if (typeof target === "string" && (op === "=" || op === "<>") && /[*?]/.test(target)) {
      var re = new RegExp("^" + target.replace(/[.+^${}()|[\]\\]/g, "\\$&").replace(/\*/g, "[\\s\\S]*").replace(/\?/g, "[\\s\\S]") + "$", "i");
      return function (v) { var ok = typeof v === "string" && re.test(v); return op === "=" ? ok : !ok; };
    }
    return function (v) {
      if (rhs === "" && op === "=") { return v === null || v === ""; }
      if (rhs === "" && op === "<>") { return v !== null && v !== ""; }
      if (v === null) { return op === "<>"; }   // an empty cell is not equal to anything, so "<>No" counts it, as in Excel
      if (op !== "=" && op !== "<>" && (typeof v === "number") !== (typeof target === "number")) { return false; }
      var c = compare(v, target);
      return op === "=" ? c === 0 : op === "<>" ? c !== 0 : op === "<" ? c < 0 : op === ">" ? c > 0 : op === "<=" ? c <= 0 : c >= 0;
    };
  }

  function evalNode(node, get) {
    switch (node.type) {
      case "num": case "str": case "bool": return node.v;
      case "blank": return null;
      case "err": throw new XlError(node.v);
      case "name": case "sref": throw new XlError("#NAME?");
      case "ref": return get(nodeKey(node, node.ref.col, node.ref.row));
      case "range": throw new XlError("#VALUE!");   // a range on its own, outside a function
      case "neg": return -toNum(evalNode(node.a, get));
      case "pct": return toNum(evalNode(node.a, get)) / 100;
      case "call": return callFn(node, get);
      case "bin":
        var a = evalNode(node.l, get), b = evalNode(node.r, get);
        if (isErr(a)) { throw a; }
        if (isErr(b)) { throw b; }
        switch (node.op) {
          case "+": return toNum(a) + toNum(b);
          case "-": return toNum(a) - toNum(b);
          case "*": return toNum(a) * toNum(b);
          case "/": var d = toNum(b), n = toNum(a); if (d === 0) { throw new XlError("#DIV/0!"); } return n / d;
          case "^": var r = Math.pow(toNum(a), toNum(b)); if (!isFinite(r) || isNaN(r)) { throw new XlError("#NUM!"); } return r;
          case "&": return toText(a) + toText(b);
          case "=": return compare(a, b) === 0;
          case "<>": return compare(a, b) !== 0;
          case "<": return compare(a, b) < 0;
          case ">": return compare(a, b) > 0;
          case "<=": return compare(a, b) <= 0;
          case ">=": return compare(a, b) >= 0;
        }
    }
    throw new XlError("#VALUE!");
  }

  // The values of one function argument: a range gives every cell in it; anything else gives one value
  function argValues(arg, get) {
    if (arg.type === "call" && arg.name === "INDEX") { arg = indexNode(arg, get); }   // =SUM(INDEX(B2:D5,0,2)) adds up a whole column
    if (arg.type === "range") { return { range: true, values: rangeCells(arg).map(get) }; }
    if (arg.type === "ref") { return { range: true, values: [get(nodeKey(arg, arg.ref.col, arg.ref.row))] }; }
    return { range: false, values: [evalNode(arg, get)] };
  }
  function numbersOf(args, get) {
    var nums = [];
    args.forEach(function (arg) {
      var a = argValues(arg, get);
      a.values.forEach(function (v) {
        if (isErr(v)) { throw v; }
        if (a.range) { if (typeof v === "number") { nums.push(v); } }   // text and empty cells in a range are left out
        else if (v !== null) { nums.push(toNum(v)); }                    // typed straight into the function: "5" and TRUE count
      });
    });
    return nums;
  }
  function needArgs(node, min, max) {
    if (node.args.length < min || node.args.length > max) { throw new XlError("#N/A"); }
  }
  // Ranges for the *IF and *IFS functions: the cell keys of a range or single cell, and its top-left corner
  function rangeKeysOf(arg) {
    if (arg.type === "range") { return rangeCells(arg); }
    if (arg.type === "ref") { return [nodeKey(arg, arg.ref.col, arg.ref.row)]; }
    throw new XlError("#VALUE!");
  }
  function cornerOf(arg) {
    return arg.type === "range" ? { col: Math.min(arg.from.col, arg.to.col), row: Math.min(arg.from.row, arg.to.row) } : arg.ref;
  }
  // The cells of `other` that sit at the same place as each of `keys`, which start at the corner of `base`
  function alignedKeys(keys, base, other) {
    var b = cornerOf(base), o = cornerOf(other);
    return keys.map(function (k) { var r = keyRef(k); return nodeKey(other, o.col + r.col - b.col, o.row + r.row - b.row); });
  }
  // SUMIFS, COUNTIFS, AVERAGEIFS: every pair of range and criteria must be true. Each range is the same size as the first.
  function ifsRows(first, pairArgs, get) {
    var base = rangeKeysOf(first), tests = [];
    if (!pairArgs.length || pairArgs.length % 2) { throw new XlError("#N/A"); }
    for (var i = 0; i < pairArgs.length; i += 2) {
      var ks = rangeKeysOf(pairArgs[i]);
      if (ks.length !== base.length) { throw new XlError("#VALUE!"); }
      var crit = evalNode(pairArgs[i + 1], get);
      if (isErr(crit)) { throw crit; }
      tests.push({ keys: ks, test: matcher(crit) });
    }
    var rows = [];
    base.forEach(function (k, idx) {
      var ok = tests.every(function (t) { var v = get(t.keys[idx]); return !isErr(v) && t.test(v); });
      if (ok) { rows.push(idx); }
    });
    return { base: base, rows: rows };
  }
  /* Lookups. exactAt: the first place in vals that equals want (numbers only match numbers, text only text, capitals do not matter; with
     wild, * and ? in the text stand for other letters). nearAt: Excel's approximate match, a binary search for the last value that is not
     bigger than want, so it is only right when vals is sorted from smallest to largest. Both give -1 when nothing fits. */
  function exactAt(vals, want, wild) {
    var re = wild && typeof want === "string" && /[*?]/.test(want) ? matcher(want) : null;
    for (var i = 0; i < vals.length; i++) {
      if (vals[i] === null || isErr(vals[i]) || typeof vals[i] !== typeof want) { continue; }
      if (re ? re(vals[i]) : compare(vals[i], want) === 0) { return i; }
    }
    return -1;
  }
  function nearAt(vals, want) {
    var list = vals.map(function (v, i) { return { v: v, i: i }; }).filter(function (x) { return x.v !== null && !isErr(x.v) && typeof x.v === typeof want; });
    var lo = 0, hi = list.length - 1, best = -1;
    while (lo <= hi) {
      var mid = Math.floor((lo + hi) / 2);
      if (compare(list[mid].v, want) <= 0) { best = list[mid].i; lo = mid + 1; } else { hi = mid - 1; }
    }
    return best;
  }
  function wantOf(arg, get) { var v = evalNode(arg, get); if (isErr(v)) { throw v; } return v === null ? 0 : v; }   // an empty cell is looked up as 0, as in Excel
  // VLOOKUP (down the first column) and HLOOKUP (across the top row)
  function tableLookup(node, get, down) {
    needArgs(node, 3, 4);
    var a = node.args, want = wantOf(a[0], get), keys = rangeKeysOf(a[1]), at = cornerOf(a[1]);
    var last = keyRef(keys[keys.length - 1]), wide = last.col - at.col + 1, tall = last.row - at.row + 1;
    var index = Math.trunc(toNum(evalNode(a[2], get)));
    if (index < 1) { throw new XlError("#VALUE!"); }
    if (index > (down ? wide : tall)) { throw new XlError("#REF!"); }
    var near = a.length < 4 ? true : toBool(evalNode(a[3], get)), vals = [], n = down ? tall : wide;
    for (var i = 0; i < n; i++) { vals.push(get(nodeKey(a[1], at.col + (down ? 0 : i), at.row + (down ? i : 0)))); }
    var hit = near ? nearAt(vals, want) : exactAt(vals, want, true);
    if (hit < 0) { throw new XlError("#N/A"); }
    return get(nodeKey(a[1], at.col + (down ? index - 1 : hit), at.row + (down ? hit : index - 1)));
  }
  // XLOOKUP(lookup value, lookup array, return array, [if not found], [match mode], [search mode]); it gives one cell here
  function xlookup(node, get) {
    needArgs(node, 3, 6);
    var a = node.args, want = wantOf(a[0], get), from = rangeKeysOf(a[1]), to = rangeKeysOf(a[2]);
    if (from.length !== to.length) { throw new XlError("#VALUE!"); }
    var mode = a[4] ? toNum(evalNode(a[4], get)) : 0, back = a[5] && toNum(evalNode(a[5], get)) === -1;
    if ([0, -1, 1, 2].indexOf(mode) === -1) { throw new XlError("#VALUE!"); }
    if (back) { from.reverse(); to.reverse(); }
    var vals = from.map(get), hit = exactAt(vals, want, mode === 2);
    if (hit < 0 && (mode === 1 || mode === -1)) {   // the next smaller (-1) or next larger (1) value
      vals.forEach(function (v, i) {
        if (v === null || isErr(v) || typeof v !== typeof want || compare(v, want) * mode < 0) { return; }
        if (hit < 0 || compare(v, vals[hit]) * mode < 0) { hit = i; }
      });
    }
    if (hit >= 0) { return get(to[hit]); }
    if (a[3] && a[3].type !== "blank") { return evalNode(a[3], get); }
    throw new XlError("#N/A");
  }
  /* Advanced lookups (Excel Advanced, Section 5). lineOf: the cells of a range that is one row or one column.
     MATCH gives a place in the list: type 0 is exact; 1 (or left out) is the nearest value that is not bigger, in a list sorted up; -1 is the
     nearest that is not smaller, in a list sorted down. LOOKUP is always the nearest match, as MATCH type 1. */
  function sizeOf(arg) {
    var keys = rangeKeysOf(arg), a = cornerOf(arg), z = keyRef(keys[keys.length - 1]);
    return { keys: keys, at: a, wide: z.col - a.col + 1, tall: z.row - a.row + 1 };
  }
  function lineOf(arg) {
    var b = sizeOf(arg);
    if (b.wide > 1 && b.tall > 1) { throw new XlError("#N/A"); }
    return b.keys;
  }
  function matchFn(node, get) {
    needArgs(node, 2, 3);
    var a = node.args, want = wantOf(a[0], get), vals = lineOf(a[1]).map(get), type = a.length < 3 ? 1 : toNum(evalNode(a[2], get)), hit = -1;
    if (type === 0) { hit = exactAt(vals, want, true); }
    else if (type > 0) { hit = nearAt(vals, want); }
    else {
      vals.some(function (v, i) {
        if (v === null || isErr(v) || typeof v !== typeof want) { return false; }
        if (compare(v, want) < 0) { return true; }
        hit = i;
        return compare(v, want) === 0;
      });
    }
    if (hit < 0) { throw new XlError("#N/A"); }
    return hit + 1;
  }
  // INDEX(range, row, [column]): the cell, or with 0 the whole row or column, as a node (so SUM can add it up)
  function indexNode(node, get) {
    needArgs(node, 2, 3);
    var a = node.args, b = sizeOf(a[0]), one = Math.trunc(toNum(evalNode(a[1], get))), two = a[2] ? Math.trunc(toNum(evalNode(a[2], get))) : null;
    var r = two === null && b.tall === 1 ? 1 : one, c = two !== null ? two : b.tall === 1 ? one : b.wide === 1 ? 1 : 0;   // one row: the only number is the column
    if (r < 0 || c < 0) { throw new XlError("#VALUE!"); }
    if (r > b.tall || c > b.wide) { throw new XlError("#REF!"); }
    var from = { col: b.at.col + (c ? c - 1 : 0), row: b.at.row + (r ? r - 1 : 0) }, to = { col: b.at.col + (c || b.wide) - 1, row: b.at.row + (r || b.tall) - 1 };
    if (from.col === to.col && from.row === to.row) { return { type: "ref", ref: from, sheet: a[0].sheet }; }
    return { type: "range", from: from, to: to, sheet: a[0].sheet };
  }
  function lookupFn(node, get) {
    needArgs(node, 2, 3);
    var a = node.args, want = wantOf(a[0], get), from, to;
    if (a.length === 3) { from = lineOf(a[1]); to = lineOf(a[2]); }
    else {   // one table: search its first row or column (whichever is longer) and answer from the last
      var b = sizeOf(a[1]), across = b.wide > b.tall;
      from = b.keys.filter(function (k) { return across ? keyRef(k).row === b.at.row : keyRef(k).col === b.at.col; });
      to = b.keys.filter(function (k) { return across ? keyRef(k).row === b.at.row + b.tall - 1 : keyRef(k).col === b.at.col + b.wide - 1; });
    }
    var hit = nearAt(from.map(get), want);
    if (hit < 0 || hit >= to.length) { throw new XlError("#N/A"); }
    return get(to[hit]);
  }
  /* Text functions (Excel Advanced, Section 2). Each takes single cells, not ranges. LEFT, RIGHT, MID and TRIM always give text, even
     when it is all digits; FIND and LEN give a number; VALUE turns text that looks like a number (450, $5, 50%, a date) into one. */
  function textFn(node, get) {
    var name = node.name, a = node.args;
    var str = function (i) { return toText(evalNode(a[i], get)); };
    var whole = function (i, none, least) {   // a whole number, cut down as Excel does; "none" when that part is left out
      if (a.length <= i) { return none; }
      var n = Math.trunc(toNum(evalNode(a[i], get)));
      if (n < least) { throw new XlError("#VALUE!"); }
      return n;
    };
    var s, n, at;
    switch (name) {
      case "LEFT": needArgs(node, 1, 2); s = str(0); return s.slice(0, whole(1, 1, 0));
      case "RIGHT": needArgs(node, 1, 2); s = str(0); n = whole(1, 1, 0); return n ? s.slice(-n) : "";
      case "MID": needArgs(node, 3, 3); s = str(0); at = whole(1, 1, 1); n = whole(2, 0, 0); return s.slice(at - 1, at - 1 + n);
      case "FIND":   // capitals matter, and there are no wildcards
        needArgs(node, 2, 3);
        var want = str(0);
        s = str(1); at = whole(2, 1, 1);
        n = at > s.length + 1 ? -1 : s.indexOf(want, at - 1);
        if (n < 0) { throw new XlError("#VALUE!"); }
        return n + 1;
      case "LEN": needArgs(node, 1, 1); return str(0).length;
      case "TRIM": needArgs(node, 1, 1); return str(0).replace(/ +/g, " ").replace(/^ | $/g, "");
      default:   // VALUE
        needArgs(node, 1, 1);
        var v = evalNode(a[0], get);
        if (isErr(v)) { throw v; }
        if (typeof v === "boolean" || (typeof v === "string" && v.charAt(0) === "'")) { throw new XlError("#VALUE!"); }
        return toNum(v);
    }
  }
  /* Date and time functions (Excel Advanced, Section 3). DATE and TIME make a number; DAY, MONTH, YEAR and WEEKDAY read one. Months, days,
     hours and minutes that are too big or too small move on to the next (or back to the last) year, month, day or hour, as in Excel. */
  function dateFn(node, get) {
    var name = node.name, a = node.args, n;
    var whole = function (i) { return Math.trunc(toNum(evalNode(a[i], get))); };
    var bad = function () { return new XlError("#NUM!"); };
    if (name === "DATE") {
      needArgs(node, 3, 3);
      var y = whole(0), mo = whole(1), d = whole(2);
      if (y >= 0 && y < 1900) { y += 1900; }
      if (y < 0 || y > 9999) { throw bad(); }
      n = Math.round((Date.UTC(y, mo - 1, d) - DAY0) / DAYMS);
      if (n < 61) { n--; }
      if (!(n >= 0 && n < 2958466)) { throw bad(); }
      return n;
    }
    if (name === "TIME") {
      needArgs(node, 3, 3);
      var part = [whole(0), whole(1), whole(2)];
      n = part[0] * 3600 + part[1] * 60 + part[2];
      if (n < 0 || part.some(function (x) { return x > 32767; })) { throw bad(); }
      return n % 86400 / 86400;
    }
    needArgs(node, 1, name === "WEEKDAY" ? 2 : 1);
    n = toNum(evalNode(a[0], get));
    if (n < 0 || n >= 2958466) { throw bad(); }
    var p = ymd(n);
    if (name !== "WEEKDAY") { return name === "DAY" ? p.d : name === "MONTH" ? p.m : p.y; }
    var type = a.length > 1 ? whole(1) : 1;
    if (type === 3) { return (p.w + 6) % 7; }   // Monday is 0
    var first = type === 1 ? 0 : type === 2 ? 1 : type >= 11 && type <= 17 ? (type - 10) % 7 : -1;   // the day that is number 1 (0: Sunday)
    if (first < 0) { throw bad(); }
    return (p.w - first + 7) % 7 + 1;
  }
  /* Decisions and errors (Excel Advanced, Section 4). IFS gives the answer of the first true test, or #N/A. MAXIFS and MINIFS start with the
     cells to search for the biggest or smallest number, and give 0 when no row fits. MAXA counts TRUE as 1, and FALSE and text as 0.
     IFERROR and ISERROR look at the result of any formula, so they catch an error that is thrown as well as one that a cell holds. */
  function decideFn(node, get) {
    var name = node.name, a = node.args, i, v;
    if (name === "IFS") {
      if (a.length < 2 || a.length % 2) { throw new XlError("#N/A"); }
      for (i = 0; i < a.length; i += 2) {
        if (toBool(evalNode(a[i], get))) { return a[i + 1].type === "blank" ? 0 : evalNode(a[i + 1], get); }
      }
      throw new XlError("#N/A");
    }
    if (name === "MAXIFS" || name === "MINIFS") {
      needArgs(node, 3, 253);
      var hit = ifsRows(a[0], a.slice(1), get), nums = [];
      hit.rows.forEach(function (r) { v = get(hit.base[r]); if (isErr(v)) { throw v; } if (typeof v === "number") { nums.push(v); } });
      return nums.length ? Math[name === "MAXIFS" ? "max" : "min"].apply(null, nums) : 0;
    }
    if (name === "MAXA") {
      needArgs(node, 1, 255);
      var all = [];
      a.forEach(function (arg) {
        var got = argValues(arg, get);
        got.values.forEach(function (x) { if (isErr(x)) { throw x; } if (x !== null) { all.push(typeof x === "string" && got.range ? 0 : toNum(x)); } });
      });
      return all.length ? Math.max.apply(null, all) : 0;
    }
    needArgs(node, name === "IFERROR" ? 2 : 1, name === "IFERROR" ? 2 : 1);
    try { v = evalNode(a[0], get); } catch (e) { if (!(e instanceof XlError)) { throw e; } v = e; }
    if (name === "ISERROR") { return isErr(v); }
    if (isErr(v)) { v = a[1].type === "blank" ? null : evalNode(a[1], get); }
    return v === null ? 0 : v;
  }
  /* SUBTOTAL (Excel Advanced, Section 7). get.off says which rows are hidden: "f" by a filter (always left out), "h" by hand or in a closed group
     (left out by 101 to 111 only). Cells that hold a SUBTOTAL formula themselves are left out too, so nothing is counted twice. */
  function subtotalFn(node, get) {
    needArgs(node, 2, 255);
    var n = Math.trunc(toNum(evalNode(node.args[0], get))), byHand = n > 100, k = byHand ? n - 100 : n, vals = [], nums, m, sq;
    if (!(k >= 1 && k <= 11)) { throw new XlError("#VALUE!"); }
    node.args.slice(1).forEach(function (arg) {
      rangeKeysOf(arg).forEach(function (key) {
        var off = get.off && key.indexOf("!") === -1 ? get.off[parseRef(key).row] : "";
        if (off === "f" || off && byHand || get.raw && /(^|[^A-Za-z0-9_.])SUBTOTAL\s*\(/i.test(get.raw(key))) { return; }
        var v = get(key);
        if (v !== null) { vals.push(v); }
      });
    });
    if (k === 3) { return vals.length; }
    if (k !== 2) { vals.forEach(function (v) { if (isErr(v)) { throw v; } }); }
    nums = vals.filter(function (v) { return typeof v === "number"; });
    var sum = nums.reduce(function (t, x) { return t + x; }, 0), c = nums.length;
    if (k === 2) { return c; }
    if (k === 9) { return sum; }
    if (k === 4 || k === 5) { return c ? Math[k === 4 ? "max" : "min"].apply(null, nums) : 0; }
    if (k === 6) { return c ? nums.reduce(function (t, x) { return t * x; }, 1) : 0; }
    if (c < (k === 7 || k === 10 ? 2 : 1)) { throw new XlError("#DIV/0!"); }
    m = sum / c;
    if (k === 1) { return m; }
    sq = nums.reduce(function (t, x) { return t + (x - m) * (x - m); }, 0) / (k === 7 || k === 10 ? c - 1 : c);
    return k === 7 || k === 8 ? Math.sqrt(sq) : sq;
  }
  function callFn(node, get) {
    var name = node.name, args = node.args;
    if (FN() && FN().list.indexOf(name) !== -1) { return FN().work(node, get); }
    if (FUNCS.indexOf(name) === -1) { throw new XlError("#NAME?"); }
    var nums, total;
    switch (name) {
      case "LEFT": case "RIGHT": case "MID": case "FIND": case "LEN": case "TRIM": case "VALUE": return textFn(node, get);
      case "DATE": case "DAY": case "MONTH": case "YEAR": case "WEEKDAY": case "TIME": return dateFn(node, get);
      case "IFS": case "MAXIFS": case "MINIFS": case "MAXA": case "IFERROR": case "ISERROR": return decideFn(node, get);
      case "SUBTOTAL": return subtotalFn(node, get);
      case "SUM": needArgs(node, 1, 255); return numbersOf(args, get).reduce(function (s, x) { return s + x; }, 0);
      case "AVERAGE":
        needArgs(node, 1, 255);
        nums = numbersOf(args, get);
        if (!nums.length) { throw new XlError("#DIV/0!"); }
        return nums.reduce(function (s, x) { return s + x; }, 0) / nums.length;
      case "MIN": needArgs(node, 1, 255); nums = numbersOf(args, get); return nums.length ? Math.min.apply(null, nums) : 0;
      case "MAX": needArgs(node, 1, 255); nums = numbersOf(args, get); return nums.length ? Math.max.apply(null, nums) : 0;
      case "COUNT":
        needArgs(node, 1, 255);
        total = 0;
        args.forEach(function (arg) {
          var a = argValues(arg, get);
          a.values.forEach(function (v) {
            if (typeof v === "number") { total++; }
            else if (!a.range && v !== null && !isErr(v) && typeof typedValue(String(v)) === "number") { total++; }
          });
        });
        return total;
      case "COUNTA":
        needArgs(node, 1, 255);
        total = 0;
        args.forEach(function (arg) { argValues(arg, get).values.forEach(function (v) { if (v !== null) { total++; } }); });
        return total;
      case "INT":   // rounds down, so INT(-8.9) is -9
        needArgs(node, 1, 1);
        return Math.floor(toNum(evalNode(args[0], get)));
      case "ROUND":
        needArgs(node, 2, 2);
        return roundHalfAway(toNum(evalNode(args[0], get)), Math.trunc(toNum(evalNode(args[1], get))));
      case "IF":
        needArgs(node, 2, 3);
        if (toBool(evalNode(args[0], get))) { return args[1].type === "blank" ? 0 : evalNode(args[1], get); }
        if (args.length < 3) { return false; }
        return args[2].type === "blank" ? 0 : evalNode(args[2], get);
      case "AND":
      case "OR":
        needArgs(node, 1, 255);
        var tests = [];   // in a range or cell, text and empty cells are left out; typed straight in, they count
        args.forEach(function (arg) {
          var a = argValues(arg, get);
          a.values.forEach(function (v) {
            if (isErr(v)) { throw v; }
            if (!a.range || typeof v === "boolean" || typeof v === "number") { tests.push(toBool(v)); }
          });
        });
        if (!tests.length) { throw new XlError("#VALUE!"); }
        return name === "AND" ? tests.every(Boolean) : tests.some(Boolean);
      case "VLOOKUP": return tableLookup(node, get, true);
      case "HLOOKUP": return tableLookup(node, get, false);
      case "XLOOKUP": return xlookup(node, get);
      case "MATCH": return matchFn(node, get);
      case "INDEX": return evalNode(indexNode(node, get), get);
      case "LOOKUP": return lookupFn(node, get);
      case "TRANSPOSE":   // on its own in a cell it spills (see spillOf); inside another formula only one cell can be turned round here
        needArgs(node, 1, 1);
        return evalNode(args[0], get);
      case "NOT":
        needArgs(node, 1, 1);
        return !toBool(evalNode(args[0], get));
      case "COUNTBLANK":
        needArgs(node, 1, 1);
        return rangeKeysOf(args[0]).filter(function (k) { var v = get(k); return v === null || v === ""; }).length;
      case "COUNTIFS":
        needArgs(node, 2, 254);
        return ifsRows(args[0], args, get).rows.length;
      case "SUMIFS":
      case "AVERAGEIFS":
        needArgs(node, 3, 255);
        var ifs = ifsRows(args[0], args.slice(1), get);
        var vals = ifs.rows.map(function (i) { var v = get(ifs.base[i]); if (isErr(v)) { throw v; } return v; })
          .filter(function (v) { return typeof v === "number"; });
        total = vals.reduce(function (s, x) { return s + x; }, 0);
        if (name === "SUMIFS") { return total; }
        if (!vals.length) { throw new XlError("#DIV/0!"); }
        return total / vals.length;
      case "AVERAGEIF":
        needArgs(node, 2, 3);
        var akeys = rangeKeysOf(args[0]);
        var acrit = evalNode(args[1], get);
        if (isErr(acrit)) { throw acrit; }
        var atest = matcher(acrit);
        var avgKeys = args[2] ? alignedKeys(akeys, args[0], args[2]) : akeys;
        if (args[2]) { rangeKeysOf(args[2]); }
        var avals = [];
        akeys.forEach(function (k, i) {
          var v = get(k);
          if (isErr(v) || !atest(v)) { return; }
          var a = get(avgKeys[i]);
          if (isErr(a)) { throw a; }
          if (typeof a === "number") { avals.push(a); }
        });
        if (!avals.length) { throw new XlError("#DIV/0!"); }
        return avals.reduce(function (s, x) { return s + x; }, 0) / avals.length;
      case "COUNTIF":
      case "SUMIF":
        needArgs(node, 2, name === "COUNTIF" ? 2 : 3);
        if (args[0].type !== "range" && args[0].type !== "ref") { throw new XlError("#VALUE!"); }
        var keys = args[0].type === "range" ? rangeCells(args[0]) : [nodeKey(args[0], args[0].ref.col, args[0].ref.row)];
        var crit = evalNode(args[1], get);
        if (isErr(crit)) { throw crit; }
        var test = matcher(crit);
        if (name === "COUNTIF") { return keys.filter(function (k) { var v = get(k); return !isErr(v) && test(v); }).length; }
        var sumKeys = keys;
        if (args[2]) {   // sum_range starts at its top-left cell and is the same shape as range, as in Excel
          if (args[2].type !== "range" && args[2].type !== "ref") { throw new XlError("#VALUE!"); }
          var start = args[2].type === "range" ? { col: Math.min(args[2].from.col, args[2].to.col), row: Math.min(args[2].from.row, args[2].to.row) } : args[2].ref;
          var c0 = Math.min(args[0].type === "range" ? Math.min(args[0].from.col, args[0].to.col) : args[0].ref.col);
          var r0 = Math.min(args[0].type === "range" ? Math.min(args[0].from.row, args[0].to.row) : args[0].ref.row);
          sumKeys = keys.map(function (k) { var r = keyRef(k); return nodeKey(args[2], start.col + r.col - c0, start.row + r.row - r0); });
        }
        total = 0;
        keys.forEach(function (k, i) {
          var v = get(k);
          if (isErr(v) || !test(v)) { return; }
          var s = get(sumKeys[i]);
          if (isErr(s)) { throw s; }
          if (typeof s === "number") { total += s; }
        });
        return total;
    }
    throw new XlError("#NAME?");
  }

  /* ---------- 4. A sheet ---------- */

  /* cells: { "B2": "raw text as typed" }. Returns { value(key), info(key) }: value is null, a number, text, true/false or an
     XlError; info(key).syntax holds a message when a formula cannot be read; info(key).circular is true for a loop. */
  function makeSheet(cells, names, other, off) {   // other: the second sheet, { key: "PRICES", cells } (only typed values, no formulas); off: the hidden rows, for SUBTOTAL (see rowsOff)
    var cache = {}, busy = {}, notes = {};
    var hasNames = !!names && Object.keys(names).length > 0, spills = {}, AR = ARR(), seen = null;   // AR: null once the formulas with arrays are worked out
    // A formula with its names worked out: first LET, LAMBDA and named functions, then the names of cells
    function named(ast, here) { if (FN()) { ast = FN().expand(ast, names); } return hasNames ? resolveNames(ast, names, here) : ast; }
    /* Spilling: =TRANSPOSE(A1:B4) in one cell fills a block of cells. at: each filled cell, with the cell its value comes from and the cell
       that holds the formula. bad: a formula that shows #SPILL!, because one of those cells is not empty. loop: the block covers its own data. */
    function spillOf(far) {
      var id = far ? other.key : "", src = far ? other.cells : cells;
      if (spills[id]) { return spills[id]; }
      var m = spills[id] = { at: {}, bad: {}, loop: {} };
      Object.keys(src).forEach(function (k) {
        if (!isFormula(src[k]) || !/^=\s*TRANSPOSE\s*\(/i.test(src[k])) { return; }
        var ast, home = parseRef(k), b;
        try {
          ast = parseFormula(src[k].slice(1));
          ast = named(ast, { cells: src, key: k });
          if (ast.type !== "call" || ast.args.length !== 1 || ast.args[0].type !== "range") { return; }
          b = sizeOf(ast.args[0]);
        } catch (e) { return; }   // the cell itself shows what is wrong
        var on = ast.args[0].sheet, list = b.keys.map(function (from) {
          var r = keyRef(from), c2 = home.col + r.row - b.at.row, r2 = home.row + r.col - b.at.col;
          return { to: refKey(c2, r2), from: far && !on ? other.key + "!" + from : from, off: c2 > MAX_COL || r2 > MAX_ROW };
        });
        var own = !on || on === (far ? other.key : other ? other.tab.toUpperCase() : "SHEET1"), froms = {};
        b.keys.forEach(function (f) { froms[f.slice(f.lastIndexOf("!") + 1)] = true; });
        if (own && list.some(function (x) { return froms[x.to]; })) { m.loop[k] = true; return; }
        if (list.some(function (x) { return x.off || x.to !== k && (src[x.to] != null && src[x.to] !== "" || m.at[x.to]); })) { m.bad[k] = true; return; }
        list.forEach(function (x) { m.at[x.to] = { from: x.from, home: k }; });
      });
      return m;
    }
    // Formulas with arrays (js/excel-arrays.js): all of them are worked out before the first value is read, and their answers go in the same maps
    function arrays() {
      var lib = AR, list = [], ids = [""], far = !!other && !!other.live;
      AR = null;
      if (far) { ids.push(other.key); }
      ids.forEach(function (id) {
        var src = id ? other.cells : cells;
        Object.keys(src).forEach(function (k) {
          if (!isFormula(src[k]) || !/[:#[]|FILTER|TRANSPOSE|SORT|UNIQUE|SEQUENCE|RANDARRAY/i.test(src[k]) && !hasNames) { return; }
          var ast;
          try { ast = named(parseFormula(src[k].slice(1)), { cells: src, key: k }); } catch (e) { return; }   // the cell itself shows what is wrong
          if (id) { ast = onSheet(ast, id); }
          if (lib.needs(ast)) { list.push({ id: id, key: k, ast: ast, home: parseRef(k), table: !id && !!TBL() && !!TBL().at(names, k) }); }
        });
      });
      if (!list.length) { return; }
      list.sort(function (a, b) { return a.id === b.id ? a.home.row - b.home.row || a.home.col - b.home.col : a.id ? 1 : -1; });
      var plain = {}, get = function (k, s) { var was = seen; seen = s; try { return value(k); } finally { seen = was; } };
      ids.forEach(function (id) { plain[id] = spillOf(!!id); });
      get.off = value.off; get.raw = value.raw;
      lib.settle({ near: "", ids: ids, list: list, get: get, cells: function (id) { return id ? other.cells : cells; },
        base: function (id) { var p = plain[id]; return { at: Object.assign({}, p.at), bad: Object.assign({}, p.bad), loop: Object.assign({}, p.loop), size: {}, why: {} }; },
        map: function (id, m) { if (m) { spills[id] = m; } return spills[id].size ? spills[id] : (spills[id] = this.base(id)); },
        sheetId: function (on, here) { return !on ? here : far && on === other.key ? other.key : on === (other ? other.tab.toUpperCase() : "SHEET1") ? "" : null; },
        clear: function () { cache = {}; notes = {}; busy = {}; } });
    }
    function value(key) {
      if (AR) { arrays(); }
      var far = false;
      key = normKey(key) || key;
      if (key.indexOf("!") !== -1) {   // a cell on another sheet
        var bang = key.lastIndexOf("!"), on = key.slice(0, bang), cell = key.slice(bang + 1);
        if (other && on === other.key && !other.live) { return typedValue(other.cells[cell]); }
        if (other && on === other.key) { far = true; key = on + "!" + (normKey(cell) || cell); }   // Excel Advanced: a second sheet with formulas of its own
        else if (on === (other ? other.tab.toUpperCase() : "SHEET1")) { return value(cell); }   // this sheet's own name
        else { throw new XlError("#REF!"); }
      }
      if (seen) { seen[key] = true; }
      if (Object.prototype.hasOwnProperty.call(cache, key)) { return cache[key]; }
      var here = far ? key.slice(key.lastIndexOf("!") + 1) : key, raw = far ? other.cells[here] : cells[key], sp = spillOf(far);
      var v;
      if (sp.bad[here]) {
        v = new XlError("#SPILL!");
      } else if (sp.loop[here]) {
        v = 0; notes[key] = { circular: true };
      } else if (!isFormula(raw) && !sp.at[here]) {
        v = raw === "=" ? new XlError("#NAME?") : typedValue(raw);
      } else if (busy[key]) {
        notes[key] = { circular: true };
        throw { circular: true };
      } else {
        busy[key] = true;
        try {
          if (sp.at[here]) { v = sp.at[here].arr ? sp.at[here].v : value(sp.at[here].from); }   // filled by TRANSPOSE; an empty cell gives 0 below
          else {
          var ast = named(parseFormula(raw.slice(1)), { cells: far ? other.cells : cells, key: here });
          v = evalNode(far ? onSheet(ast, other.key) : ast, value);
          }
          if (v === null) { v = 0; }   // =B5 where B5 is empty shows 0, as in Excel
        } catch (e) {
          if (e instanceof XlError) { v = e; }
          else if (e instanceof SyntaxErr) { v = new XlError("#NAME?"); notes[key] = { syntax: e.msg }; }
          else if (e && e.circular) { v = 0; notes[key] = { circular: true }; }
          else { throw e; }
        } finally { delete busy[key]; }
      }
      cache[key] = v;
      return v;
    }
    value.off = off || null;
    value.raw = function (key) { var i = key.lastIndexOf("!"); return String((i === -1 || !other || key.slice(0, i) !== other.key ? cells[key.slice(i + 1)] : other.cells[key.slice(i + 1)]) || ""); };
    function calc(raw) {   // a formula that is not in a cell (a conditional formatting rule): its result, or an XlError
      try { return evalNode(named(parseFormula(raw.slice(1)), { cells: cells, key: "" }), value); }
      catch (e) { if (e instanceof XlError) { return e; } return new XlError("#NAME?"); }
    }
    function known(ast) { return named(ast, { cells: cells, key: "" }); }   // a formula with its names worked out (js/excel-audit.js)
    // The cell whose TRANSPOSE fills this cell of the sheet itself, or "" (the cell with the formula is not counted)
    function spill(key) { if (AR) { arrays(); } var x = spillOf(false).at[key]; return x && x.home !== key ? x.home : ""; }
    // The cells that a formula with an array fills: { box, why }, for any one of them, or null. why: the cell in the way of a #SPILL! formula
    function block(key) {
      if (AR) { arrays(); }
      var m = spillOf(false), home = m.at[key] ? m.at[key].home : key, z = m.size && m.size[home], r = parseRef(home);
      return !z || m.loop[home] ? null : { home: home, why: m.why[home] || "", box: { c1: r.col, c2: r.col + z.w - 1, r1: r.row, r2: r.row + z.h - 1 } };
    }
    return { value: value, calc: calc, names: known, spill: spill, block: block, info: function (key) { value(key); return notes[key] || {}; } };
  }

  // A parsed formula from the second sheet: B2 there means the second sheet's B2, so every reference with no sheet name gets that sheet's name
  function onSheet(node, sheet) {
    if (!node) { return node; }
    switch (node.type) {
      case "ref": case "range": case "spill": return node.sheet ? node : Object.assign({}, node, { sheet: sheet });
      case "bin": return { type: "bin", op: node.op, l: onSheet(node.l, sheet), r: onSheet(node.r, sheet) };
      case "neg": case "pct": return { type: node.type, a: onSheet(node.a, sheet) };
      case "call": return { type: "call", name: node.name, args: node.args.map(function (a) { return onSheet(a, sheet); }) };
    }
    return node;
  }

  // A formula's problem, before it is put in a cell (Excel will not accept a formula it cannot read)
  function syntaxProblem(raw) {
    if (!isFormula(raw)) { return raw === "=" ? "There is nothing after the = sign." : ""; }
    try { parseFormula(raw.slice(1)); return ""; } catch (e) { if (e instanceof SyntaxErr) { return e.msg; } throw e; }
  }

  /* A formula copied dc columns right and dr rows down, as Excel does: relative parts of each reference move, parts after a $ stay.
     A reference pushed off the sheet (above row 1 or left of column A) becomes #REF!. Text in quotes is never changed.
     Anything that is not a formula is copied as it is. Example: shiftFormula("=B2*$E$1", 0, 1) is "=B3*$E$1". */
  function shiftFormula(raw, dc, dr) {
    if (!isFormula(raw)) { return raw; }
    var out = "", parts = raw.split(/("(?:[^"]|"")*"|\[[^\[\]]*\])/);   // odd parts are text in quotes, or a column name such as [Q1]
    parts.forEach(function (part, i) {
      if (i % 2) { out += part; return; }
      out += part.replace(/(^|[^A-Za-z0-9_$.])(\$?)([A-Za-z]{1,3})(\$?)(\d{1,7})(?![A-Za-z0-9_(])/g, function (all, pre, dC, letters, dR, digits) {
        var col = colToNum(letters.toUpperCase()), row = parseInt(digits, 10);
        if (col > MAX_COL) { return all; }   // not a cell reference
        var nc = dC ? col : col + dc, nr = dR ? row : row + dr;
        if (nc < 1 || nr < 1 || nc > MAX_COL || nr > MAX_ROW) { return pre + "#REF!"; }
        return pre + dC + numToCol(nc) + dR + nr;
      });
    });
    return out.replace(/#REF!:#REF!|#REF!:\$?[A-Z]{1,3}\$?\d+|\$?[A-Z]{1,3}\$?\d+:#REF!/g, "#REF!");
  }

  /* Insert or delete a whole row or column (Home > Cells > Insert / Delete). axis is "row" or "col", at is that row number or column
     number, kind is "ins" or "del". adjustRefs changes the references in one formula as Excel does: references to cells after the new
     line move over, a range grows or shrinks, and a reference to a deleted line becomes #REF!. Quoted text is never changed.
     Example: adjustRefs("=SUM(B2:B5)", "row", 3, "ins") is "=SUM(B2:B6)". */
  function adjustRefs(raw, axis, at, kind) {
    if (!isFormula(raw)) { return raw; }
    var R = "(\\$?)([A-Za-z]{1,3})(\\$?)(\\d{1,7})";
    var re = new RegExp("(^|[^A-Za-z0-9_$.])" + R + "(?::" + R + ")?(?![A-Za-z0-9_(])", "g");
    var out = "", parts = raw.split(/("(?:[^"]|"")*"|\[[^\[\]]*\])/);
    parts.forEach(function (part, i) {
      if (i % 2) { out += part; return; }
      out += part.replace(re, function (all, pre, d1, l1, e1, n1, d2, l2, e2, n2) {
        var c1 = colToNum(l1.toUpperCase()), r1 = parseInt(n1, 10), range = l2 !== undefined;
        var c2 = range ? colToNum(l2.toUpperCase()) : c1, r2 = range ? parseInt(n2, 10) : r1;
        if (c1 > MAX_COL || c2 > MAX_COL) { return all; }   // not a cell reference
        var a = axis === "row" ? r1 : c1, b = axis === "row" ? r2 : c2, lo = Math.min(a, b), hi = Math.max(a, b);
        if (kind === "ins") { lo = lo >= at ? lo + 1 : lo; hi = hi >= at ? hi + 1 : hi; }
        else {
          if (lo === at && hi === at) { return pre + "#REF!"; }
          lo = lo > at ? lo - 1 : lo; hi = hi >= at ? hi - 1 : hi;
        }
        if (hi > (axis === "row" ? MAX_ROW : MAX_COL)) { return pre + "#REF!"; }
        var na = a <= b ? lo : hi, nb = a <= b ? hi : lo;
        var f1 = axis === "row" ? d1 + l1 + e1 + na : d1 + numToCol(na) + e1 + n1;
        if (!range) { return pre + f1; }
        return pre + f1 + ":" + (axis === "row" ? d2 + l2 + e2 + nb : d2 + numToCol(nb) + e2 + n2);
      });
    });
    return out;
  }
  /* Moves the cells and their formats of st = {cells, fmts} (changed in place) for an inserted or deleted row or column. Cells pushed past the
     last row or column (maxR, maxC) drop off the sheet. Formulas are adjusted with adjustRefs; formats just move with their cells. */
  function insDelCells(st, axis, at, kind, maxC, maxR) {
    var move = function (map, fix) {
      var out = {};
      Object.keys(map).forEach(function (k) {
        var r = parseRef(k), line = axis === "row" ? r.row : r.col, nl = line;
        if (kind === "ins") { if (line >= at) { nl = line + 1; } }
        else { if (line === at) { return; } if (line > at) { nl = line - 1; } }
        if (nl > (axis === "row" ? maxR : maxC)) { return; }
        out[axis === "row" ? refKey(r.col, nl) : refKey(nl, r.row)] = fix ? adjustRefs(map[k], axis, at, kind) : map[k];
      });
      return out;
    };
    var nc = move(st.cells, true), nf = move(st.fmts, false);
    Object.keys(st.cells).forEach(function (k) { delete st.cells[k]; });
    Object.keys(st.fmts).forEach(function (k) { delete st.fmts[k]; });
    Object.keys(nc).forEach(function (k) { st.cells[k] = nc[k]; });
    Object.keys(nf).forEach(function (k) { st.fmts[k] = nf[k]; });
    return st;
  }

  /* ---------- 3b. Named cells and ranges (Excel for IGCSE ICT, Section 2) ---------- */

  /* names: { "Sold": "B2:B9", "Rate": "B1" } (the name as typed, and what it refers to; "#REF!" when its cells were deleted).
     Excel ignores capitals in a name, so Sold, SOLD and sold are the same name. Names always point at the same cells, like $B$2:$B$9. */
  function findName(names, text) {
    var u = String(text == null ? "" : text).toUpperCase();
    var keys = Object.keys(names || {});
    for (var i = 0; i < keys.length; i++) { if (keys[i].toUpperCase() === u) { return keys[i]; } }
    return null;
  }
  // "" if text can be used as a new name, or a sentence that says why not (Excel's rules)
  function nameProblem(text, names) {
    var t = String(text == null ? "" : text);
    if (t === "") { return "Type a name first, such as Sold or Tax_rate."; }
    if (/\s/.test(t)) { return "A name cannot have a space in it. Use an underscore instead, such as Tax_rate."; }
    if (!/^[A-Za-z_]/.test(t)) { return "A name must start with a letter or an underscore, not a number or a sign."; }
    if (/[^A-Za-z0-9_.]/.test(t)) { return "A name can only use letters, numbers, underscores and full stops."; }
    if (t.length > 255) { return "A name can be at most 255 characters long."; }
    if (/^(true|false)$/i.test(t)) { return "TRUE and FALSE are words Excel already uses, so they cannot be names."; }
    if (parseRef(t) || /^[rc]$/i.test(t) || /^r\d*c\d*$/i.test(t)) { return t.toUpperCase() + " cannot be a name because it looks like a cell reference. Add a word to it, such as " + t + "_total."; }
    if (findName(names, t)) { return "The name " + findName(names, t) + " is already used. Every name must be different."; }
    return "";
  }
  // What a name refers to: "B2:B9", or with two sheets that can be changed "Prices!B2:B9" -> { sheet: "Prices", box: "B2:B9" }
  function nameParts(ref) { if (isFormula(ref)) { return { sheet: "", box: "" }; } var t = String(ref), i = t === "#REF!" ? -1 : t.lastIndexOf("!"); return { sheet: i < 0 ? "" : t.slice(0, i), box: t.slice(i + 1).replace(/\|.*$/, "") }; }   // what follows a | belongs to js/excel-tables.js
  function quoteSheet(name) { return /^(\[[A-Za-z0-9_.]+\])?[A-Za-z_][A-Za-z0-9_.]*$/.test(name) ? name : "'" + String(name).replace(/'/g, "''") + "'"; }
  // Puts the cells a name refers to in place of the name in a parsed formula (a name for one cell becomes a reference, for more a range)
  // (here: { cells, key }, the sheet and the cell with the formula, for structured references)
  function resolveNames(node, names, here) {
    if (!node) { return node; }
    switch (node.type) {
      case "name":
        var k = findName(names, node.v);
        if (k === null) { return node; }
        var np = nameParts(names[k]), b = boxOf(np.box), on = np.sheet.toUpperCase();
        if (!b) { return { type: "err", v: "#REF!" }; }
        return b.c1 === b.c2 && b.r1 === b.r2 ? { type: "ref", ref: { col: b.c1, row: b.r1 }, sheet: on }
          : { type: "range", from: { col: b.c1, row: b.r1 }, to: { col: b.c2, row: b.r2 }, sheet: on };
      case "sref": return TBL() ? TBL().resolve(node, names, here || { cells: {}, key: "" }) : node;
      case "bin": return { type: "bin", op: node.op, l: resolveNames(node.l, names, here), r: resolveNames(node.r, names, here) };
      case "neg": case "pct": return { type: node.type, a: resolveNames(node.a, names, here) };
      case "call": return { type: "call", name: node.name, args: node.args.map(function (a) { return resolveNames(a, names, here); }) };
    }
    return node;
  }
  // The names after a row or column is inserted or deleted: what they refer to moves with the cells (a deleted cell leaves #REF!)
  function adjustNames(names, axis, at, kind) {
    var out = {};
    Object.keys(names || {}).forEach(function (k) {
      var b = names[k];
      out[k] = b === "#REF!" ? b : isFormula(b) ? adjustRefs(b, axis, at, kind) : adjustRefs("=" + b, axis, at, kind).slice(1).replace(/^#REF!.*$/, "#REF!");
    });
    return out;
  }
  // What the Name Manager shows in "Refers to": B2:B9 as =Sheet1!$B$2:$B$9 (the sheet is always Sheet1 here)
  function referText(ref) { if (isFormula(ref)) { return FN() ? FN().text(ref) : ref; } var np = nameParts(ref), box = np.box; return box === "#REF!" ? "=Sheet1!#REF!" : "=" + quoteSheet(np.sheet || "Sheet1") + "!" + String(box).split(":").map(function (r) { var p = parseRef(r); return "$" + numToCol(p.col) + "$" + p.row; }).join(":"); }

  // How Excel's General format shows a number: up to about 10 significant figures, no noise from binary maths (0.1 + 0.2)
  function fmtNumber(n) {
    if (!isFinite(n)) { return "#NUM!"; }
    if (n === 0) { return "0"; }
    var a = Math.abs(n);
    if (a >= 1e11 || a < 1e-9) {
      var e = n.toExponential(5).replace(/\.?0+e/, "e").replace("e+", "E+").replace("e-", "E-");
      return e.replace(/E([+-])(\d)$/, "E$10$2");
    }
    var s = String(parseFloat(n.toPrecision(10)));
    return s;
  }
  function display(v) {
    if (v === null) { return ""; }
    if (isErr(v)) { return v.code; }
    if (typeof v === "boolean") { return v ? "TRUE" : "FALSE"; }
    if (typeof v === "number") { return fmtNumber(v); }
    return String(v);
  }
  function kindOf(v) { return v === null ? "empty" : isErr(v) ? "error" : typeof v === "boolean" ? "bool" : typeof v === "number" ? "number" : "text"; }

  /* ---------- 4b. Cell formats (Section 5) ----------
     A sheet's formats: { "A1": { b: true, i: true, sz: 14, fc: "#C00000", bg: "#FFF2CC", bd: "tblr", al: "left"|"center"|"right",
     wr: true, mg: "A1:D1" (on the top-left cell of merged cells), nf: "general"|"number"|"currency"|"percent"|"shortdate"|"longdate"|"time"|"custom" (with code: "dddd"),
     dp: 2 } }. A cell with no entry looks like a new Excel cell. Formats change how a cell looks, never its value. */
  var COLOURS = [   // [name, hex, for font colour, for fill colour]
    ["Automatic", "", 1, 0], ["No fill", "", 0, 1], ["Black", "#000000", 1, 0], ["White", "#FFFFFF", 1, 0], ["Dark red", "#C00000", 1, 0],
    ["Red", "#FF0000", 1, 1], ["Orange", "#ED7D31", 1, 0], ["Yellow", "#FFFF00", 0, 1], ["Green", "#00B050", 1, 1], ["Blue", "#0070C0", 1, 1],
    ["Dark blue", "#1F3864", 1, 1], ["Purple", "#7030A0", 1, 0], ["Light yellow", "#FFF2CC", 0, 1], ["Light green", "#E2EFDA", 0, 1],
    ["Light blue", "#DDEBF7", 0, 1], ["Light orange", "#FCE4D6", 0, 1], ["Light grey", "#EDEDED", 0, 1]];
  var SIZES = [8, 9, 10, 11, 12, 14, 16, 18, 20, 24];
  // The three alignment buttons of the mini ribbon
  var ICON = {
    left: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 4h14M3 8h9M3 12h14M3 16h9"/></svg>',
    center: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 4h14M5.5 8h9M3 12h14M5.5 16h9"/></svg>',
    right: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 4h14M8 8h9M3 12h14M8 16h9"/></svg>'
  };
  var CHART_ICONS = {   // small drawings on the chart buttons
    column: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 17h14M5 16V9M10 16V4M15 16v-5"/></svg>',
    bar: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 3v14M4 6h7M4 10h12M4 14h5"/></svg>',
    line: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 17h14M3 14l4-5 4 3 6-7"/></svg>',
    pie: '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M10 3v7h7"/></svg>'
  };
  var FUNNEL = '<svg class="xl-funnel" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 4h14l-5.5 6.5V16l-3 1.5v-7z"/></svg>';
  var NUMFMTS = [["general", "General"], ["number", "Number"], ["currency", "Currency"], ["percent", "Percentage"], ["shortdate", "Short date"], ["longdate", "Long date"]];
  var DEFAULT_DP = { number: 2, currency: 2, percent: 0 };
  function colourHex(name) {
    var low = String(name).toLowerCase().replace(/gray/g, "grey").trim(), out = null;
    COLOURS.forEach(function (c) { if (c[0].toLowerCase() === low) { out = c[1]; } });
    return out;
  }
  function colourName(hex) {
    var out = hex || "";
    COLOURS.forEach(function (c) { if (c[1] && hex && c[1].toLowerCase() === hex.toLowerCase()) { out = c[0]; } });
    return out;
  }
  function decimalsOf(text) { var m = /\.(\d+)/.exec(text); return m ? m[1].length : 0; }
  // The format Excel picks by itself from what was typed: 15% (Percentage), $4.50 (Currency), 1,200 (Number with commas), a date (Short date)
  function autoFmt(raw) {
    if (typeof raw !== "string" || raw === "" || isFormula(raw) || raw.charAt(0) === "'") { return null; }
    var t = raw.trim();
    if (NUMBER.test(t) && /\d/.test(t)) {
      if (/%$/.test(t)) { return { nf: "percent", dp: decimalsOf(t) }; }
      var sym = /[$£€]/.exec(t);
      if (sym) { return { nf: "currency", dp: decimalsOf(t), sym: sym[0] }; }
      if (/,/.test(t)) { return { nf: "number", dp: decimalsOf(t), sep: true }; }
      return null;
    }
    if (parseDate(t) !== null) { return { nf: "shortdate" }; }
    var tm = parseTime(t);
    return tm ? { nf: "custom", code: tm.code } : null;
  }
  // The number format a cell really has: { nf, dp, sym, sep }
  function effFmt(f, raw) {
    f = f || {};
    if (f.nf === "custom") { return { nf: "custom", code: f.code || "" }; }
    if (f.nf && f.nf !== "general") { return { nf: f.nf, dp: f.dp != null ? f.dp : DEFAULT_DP[f.nf], sym: f.sym || "$", sep: f.nf === "currency" || !!f.sep }; }
    if (f.nf === "general") { return { nf: "general" }; }
    var a = autoFmt(raw);
    if (!a) { return { nf: "general" }; }
    if (a.nf === "custom") { return a; }
    return { nf: a.nf, dp: f.dp != null ? f.dp : a.dp, sym: a.sym || "$", sep: a.nf === "currency" || !!a.sep };
  }
  function grouped(s) { var p = s.split("."); p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ","); return p.join("."); }
  function fixed(n, dp) { var r = roundHalfAway(n, dp); return (Object.is(r, -0) ? 0 : r).toFixed(dp); }
  function fmtDate(serial, long) {
    if (serial < 0 || serial >= 2958466) { return "#######"; }   // Excel fills the cell with # when a number is not a date it can show
    var p = ymd(serial), name = MONTHS[p.m - 1];
    if (long) { return p.d + " " + name.charAt(0).toUpperCase() + name.slice(1) + " " + p.y; }
    return two(p.d) + "/" + two(p.m) + "/" + p.y;
  }
  function two(n) { return (n < 10 ? "0" : "") + n; }
  /* Custom formats (Excel Advanced, Section 3): d dd ddd dddd, m mm mmm mmmm, yy yyyy, h hh, mm (minutes when it is beside h or s), s ss,
     [h] and [mm] (not cut off at 24 hours or 60 minutes), AM/PM, "words" and signs. A code with only 0 # , . is a number format. */
  var DAYNAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  function codeParts(code) {   // -> [{k: "d"|"m"|"y"|"h"|"n" (minutes)|"s"|"H"|"N" ([h], [mm])|"a" (AM/PM)|"t" (text)|"0" (number) , n: letters, t}] or null
    var out = [], re = /"([^"]*)"|\[(h+|m+)\]|(AM\/PM)|(d+|m+|y+|h+|s+)|([#0][#0,.]*)|([\s/:.,()\-])|([\s\S])/gi, m, ok = true;
    var src = String(code).split(";")[0], mine = ENT() ? ENT().read(code) : undefined;
    if (mine !== undefined) { return mine && [{ k: "0", t: "0" }]; }   // Excel Expert: a number code with sections, such as 0;-0;"None"
    while ((m = re.exec(src))) {
      if (m[1] !== undefined) { out.push({ k: "t", t: m[1] }); }
      else if (m[2]) { out.push({ k: m[2].charAt(0).toLowerCase() === "h" ? "H" : "N", n: m[2].length }); }
      else if (m[3]) { out.push({ k: "a" }); }
      else if (m[4]) { out.push({ k: m[4].charAt(0).toLowerCase(), n: m[4].length }); }
      else if (m[5]) { out.push({ k: "0", t: m[5] }); }
      else if (m[6]) { out.push({ k: "t", t: m[6] }); }
      else { ok = false; }
    }
    var real = out.filter(function (x) { return x.k !== "t"; });
    real.forEach(function (x, i) { if (x.k === "m" && x.n < 3 && (i && /[hH]/.test(real[i - 1].k) || real[i + 1] && real[i + 1].k === "s")) { x.k = "n"; } });
    var nums = real.filter(function (x) { return x.k === "0"; }).length;
    return ok && real.length && (!nums || nums === real.length && nums === 1) ? out : null;
  }
  function fmtCustom(v, code) {
    var parts = codeParts(code);
    if (!parts) { return fmtNumber(v); }
    if (ENT() && ENT().read(code)) { return ENT().show(v, code); }
    if (parts.some(function (x) { return x.k === "0"; })) {
      return parts.map(function (x) { if (x.k !== "0") { return x.t; } var t = fixed(v, (x.t.split(".")[1] || "").length); return x.t.indexOf(",") === -1 ? t : grouped(t); }).join("");
    }
    if (v < 0 || v >= 2958466) { return "#######"; }   // no date or time is below 0
    var secs = Math.round(v * 86400), p = ymd(Math.floor(secs / 86400)), left = secs % 86400, h = Math.floor(left / 3600), mi = Math.floor(left % 3600 / 60);
    var half = parts.some(function (x) { return x.k === "a"; }), h12 = half ? h % 12 || 12 : h, pad = function (x, n) { return x.n > 1 ? two(n) : String(n); };
    var name = MONTHS[p.m - 1].charAt(0).toUpperCase() + MONTHS[p.m - 1].slice(1);
    return parts.map(function (x) {
      switch (x.k) {
        case "d": return x.n > 3 ? DAYNAMES[p.w] : x.n === 3 ? DAYNAMES[p.w].slice(0, 3) : pad(x, p.d);
        case "m": return x.n === 5 ? name.charAt(0) : x.n > 3 ? name : x.n === 3 ? name.slice(0, 3) : pad(x, p.m);
        case "y": return x.n > 2 ? String(p.y) : two(p.y % 100);
        case "h": return pad(x, h12);
        case "n": return pad(x, mi);
        case "s": return pad(x, left % 60);
        case "H": return pad(x, Math.floor(secs / 3600));
        case "N": return pad(x, Math.floor(secs / 60));
        case "a": return h < 12 ? "AM" : "PM";
        default: return x.t;
      }
    }).join("");
  }
  // "date", "time" or "": what kind of value the format e (from effFmt) shows
  function dateKind(e) {
    if (/date$/.test(e.nf)) { return "date"; }
    if (e.nf === "time") { return "time"; }
    var ps = e.nf === "custom" ? codeParts(e.code) || [] : [];
    return ps.some(function (x) { return /[dmy]/.test(x.k); }) ? "date" : ps.some(function (x) { return /[hnsHN]/.test(x.k); }) ? "time" : "";
  }
  // What a cell shows: its value in its number format (f: the cell's formats, raw: what was typed)
  function fmtValue(v, f, raw) {
    if (typeof v !== "number") { return typeof v === "string" && f && f.nf === "custom" && ENT() && ENT().read(f.code) ? ENT().show(v, f.code) : display(v); }
    var e = effFmt(f, raw);
    switch (e.nf) {
      case "number": var s = fixed(v, e.dp); return e.sep ? grouped(s) : s;
      case "currency": return (v < 0 && fixed(-v, e.dp) !== fixed(0, e.dp) ? "-" : "") + e.sym + grouped(fixed(Math.abs(v), e.dp));
      case "percent": return fixed(v * 100, e.dp) + "%";
      case "shortdate": return fmtDate(v, false);
      case "longdate": return fmtDate(v, true);
      case "time": return fmtCustom(v, "hh:mm:ss");
      case "custom": return fmtCustom(v, e.code);
      default: return fmtNumber(v);
    }
  }
  // How many decimal places a number shows now (for Increase and Decrease Decimal)
  function shownDecimals(v, f, raw) {
    var e = effFmt(f, raw);
    if (e.dp != null) { return e.dp; }
    return typeof v === "number" ? decimalsOf(fmtNumber(v).replace(/E.*/, "")) : 0;
  }
  function boxOf(text) {   // "A1:D1" or "B2" -> {c1, c2, r1, r2}
    var parts = String(text).split(":"), a = parseRef(parts[0]), z = parts[1] ? parseRef(parts[1]) : a;
    if (!a || !z) { return null; }
    return { c1: Math.min(a.col, z.col), c2: Math.max(a.col, z.col), r1: Math.min(a.row, z.row), r2: Math.max(a.row, z.row) };
  }
  function boxKeys(b) { var out = []; for (var r = b.r1; r <= b.r2; r++) { for (var c = b.c1; c <= b.c2; c++) { out.push(refKey(c, r)); } } return out; }
  function boxText(b) { var a = refKey(b.c1, b.r1), z = refKey(b.c2, b.r2); return a === z ? a : a + ":" + z; }
  function fmtPatch(fmts, key, patch) {
    var f = Object.assign({}, fmts[key] || {}, patch);
    Object.keys(f).forEach(function (k) { if (f[k] === null || f[k] === undefined || f[k] === false || f[k] === "") { delete f[k]; } });
    if (Object.keys(f).length) { fmts[key] = f; } else { delete fmts[key]; }
  }
  function mergeAt(fmts, key) {   // the merged area a cell belongs to: {anchor, box} or null
    var out = null;
    Object.keys(fmts).forEach(function (a) {
      var mg = fmts[a].mg, b = mg && boxOf(mg), r = parseRef(key);
      if (b && r.col >= b.c1 && r.col <= b.c2 && r.row >= b.r1 && r.row <= b.r2) { out = { anchor: a, box: b }; }
    });
    return out;
  }
  // Whether one side of a cell has a border line: its own, or the cell next to it on that side
  function edgeOn(fmts, key, side) {
    var r = parseRef(key), own = (fmts[key] || {}).bd || "";
    if (own.indexOf(side) !== -1) { return true; }
    var nb = side === "t" ? [r.col, r.row - 1, "b"] : side === "b" ? [r.col, r.row + 1, "t"] : side === "l" ? [r.col - 1, r.row, "r"] : [r.col + 1, r.row, "l"];
    if (nb[0] < 1 || nb[1] < 1) { return false; }
    return ((fmts[refKey(nb[0], nb[1])] || {}).bd || "").indexOf(nb[2]) !== -1;
  }
  /* Applies one formatting action to the cells in box b. op: {set: "b", value: true} (any format above), {border: "all" | "outside" |
     "bottom" | "none"}, {merge: true}, {unmerge: true}, {dp: 1 or -1, from: the active cell's decimals, cells: raw text}. Changes fmts.
     Returns the cells that a merge covers (Excel keeps only the top-left cell's value). */
  function applyOp(fmts, b, op) {
    var keys = boxKeys(b), covered = [];
    if (op.set === "mop") {
      keys.forEach(function (k) { fmtPatch(fmts, k, { nf: "currency", sym: "MOP$", dp: null, sep: null }); });
    } else if (op.custom) {
      keys.forEach(function (k) { fmtPatch(fmts, k, { nf: "custom", code: op.custom, dp: null, sep: null, sym: null }); });
    } else if (op.set) {
      var patch = {};
      patch[op.set] = op.value;
      if (op.set === "nf") { patch.dp = null; patch.sep = null; patch.sym = null; patch.code = null; }
      keys.forEach(function (k) { fmtPatch(fmts, k, patch); });
    } else if (op.border) {
      keys.forEach(function (k) {
        var r = parseRef(k), bd = op.border === "none" ? "" : (fmts[k] || {}).bd || "";
        var add = op.border === "all" ? "tblr" : op.border === "bottom" ? (r.row === b.r2 ? "b" : "")
          : op.border === "outside" ? (r.row === b.r1 ? "t" : "") + (r.row === b.r2 ? "b" : "") + (r.col === b.c1 ? "l" : "") + (r.col === b.c2 ? "r" : "") : "";
        add.split("").forEach(function (s) { if (bd.indexOf(s) === -1) { bd += s; } });
        fmtPatch(fmts, k, { bd: "tblr".split("").filter(function (s) { return bd.indexOf(s) !== -1; }).join("") });
        if (op.border === "none") {   // the cells round the edge lose the lines they draw on this box too
          [["t", 0, -1, "b"], ["b", 0, 1, "t"], ["l", -1, 0, "r"], ["r", 1, 0, "l"]].forEach(function (s) {
            var nc = r.col + s[1], nr = r.row + s[2];
            if (nc < 1 || nr < 1) { return; }
            var nk = refKey(nc, nr), nbd = (fmts[nk] || {}).bd || "";
            if (nbd.indexOf(s[3]) !== -1) { fmtPatch(fmts, nk, { bd: nbd.replace(s[3], "") }); }
          });
        }
      });
    } else if (op.merge || op.unmerge) {
      keys.forEach(function (k) { var m = mergeAt(fmts, k); if (m) { fmtPatch(fmts, m.anchor, { mg: null }); } });
      if (op.merge && keys.length > 1) {
        fmtPatch(fmts, keys[0], { mg: boxText(b), al: "center" });
        covered = keys.slice(1);
      }
    } else if (op.dp) {
      var n = Math.max(0, Math.min(10, (op.from || 0) + op.dp));
      keys.forEach(function (k) {
        var f = fmts[k] || {}, e = effFmt(f, (op.cells || {})[k] || "");
        if (dateKind(e) && !/date$/.test(e.nf)) { return; }   // a time has no decimal places
        fmtPatch(fmts, k, { dp: n, nf: e.nf !== "general" ? e.nf : "number", sym: e.nf === "currency" ? e.sym : null, sep: e.nf === "number" ? e.sep : null });
      });
    }
    return covered;
  }
  // Solution lines such as "Format A1:D1: Bold, Fill colour Light yellow, Centre" (the words are the ribbon's own names)
  function phraseOp(phrase) {
    var p = String(phrase).toLowerCase().replace(/\s+/g, " ").trim(), m;
    var plain = { "bold": { set: "b", value: true }, "not bold": { set: "b", value: false }, "italic": { set: "i", value: true }, "not italic": { set: "i", value: false },
      "all borders": { border: "all" }, "outside borders": { border: "outside" }, "bottom border": { border: "bottom" }, "no border": { border: "none" },
      "align left": { set: "al", value: "left" }, "centre": { set: "al", value: "center" }, "align centre": { set: "al", value: "center" },
      "align right": { set: "al", value: "right" }, "wrap text": { set: "wr", value: true }, "merge and centre": { merge: true }, "merge & centre": { merge: true },
      "unmerge": { unmerge: true }, "no fill": { set: "bg", value: null } };
    if (plain[p]) { return plain[p]; }
    if (p === "currency mop$") { return { set: "mop" }; }
    if (p === "time") { return { set: "nf", value: "time" }; }
    if ((m = /^\s*custom (.+?)\s*$/i.exec(phrase))) { return codeParts(m[1]) ? { custom: m[1] } : null; }   // "Custom dddd"
    for (var k = 0; k < NUMFMTS.length; k++) { if (NUMFMTS[k][1].toLowerCase() === p) { return { set: "nf", value: NUMFMTS[k][0] }; } }
    if ((m = /^size (\d+)$/.exec(p))) { return { set: "sz", value: +m[1] }; }
    if ((m = /^(\d+) decimal places?$/.exec(p))) { return { set: "dp", value: +m[1] }; }
    if ((m = /^(font|fill) colou?r (.+)$/.exec(p))) {
      var hex = colourHex(m[2]);
      if (hex === null) { return null; }
      return { set: m[1] === "font" ? "fc" : "bg", value: hex || null };
    }
    return null;
  }
  function parseFormatOps(lines) {   // -> [{range, ops: [op]}] (an op is null if its words are not known)
    var out = [];
    String(lines || "").split("\n").forEach(function (line) {
      var m = /^\s*Format\s+([A-Za-z]{1,3}\d+(?::[A-Za-z]{1,3}\d+)?)\s*:\s*(.+)$/i.exec(line);
      if (m) { out.push({ range: m[1].toUpperCase(), ops: ENT() && /^custom /i.test(m[2]) ? [phraseOp(m[2])] : m[2].split(/\s*,\s*/).map(phraseOp) }); }
    });
    return out;
  }
  function applyFormatOps(fmts, list) {
    (list || []).forEach(function (x) { var b = boxOf(x.range); if (b) { x.ops.forEach(function (op) { if (op) { applyOp(fmts, b, op); } }); } });
    return fmts;
  }
  // The starting formats of a sheet: "fmt" ({"A1": {"b": true}}) and the older "bold" list
  function startFmts(sheet) {
    var out = {};
    Object.keys((sheet && sheet.fmt) || {}).forEach(function (k) { var n = normKey(k); if (n) { out[n] = Object.assign({}, sheet.fmt[k]); } });
    ((sheet && sheet.bold) || []).forEach(function (k) { var n = normKey(k); if (n) { out[n] = Object.assign(out[n] || {}, { b: true }); } });
    return out;
  }
  /* The format check. is: { bold, italic, size (or {min}), font_colour, fill ("any", "none" or a colour name), align ("left",
     "center", "right"), wrap, merge (true: the box is one merged cell), number ("general", "number", "currency", "percent",
     "shortdate", "longdate", or "date" for either date), decimals, border ("all", "outside", "bottom", "any") }. Every cell in
     the box must match. Returns {ok, got}: got describes the first cell that does not match. */
  var NF_WORD = { general: "General", number: "Number", currency: "Currency", percent: "Percentage", shortdate: "Short date", longdate: "Long date", time: "Time", custom: "Custom" };
  function checkFormat(fmts, cells, b, is) {
    var keys = boxKeys(b), bad = null;
    var colourOk = function (have, want) { return want === "any" ? !!have : want === "none" ? !have : !!have && have.toLowerCase() === String(colourHex(want) || want).toLowerCase(); };
    if ("merge" in is) {
      var m = mergeAt(fmts, keys[0]);
      var whole = !!m && m.anchor === keys[0] && boxText(m.box) === boxText(b);
      if (whole !== !!is.merge) { return { ok: false, got: whole ? "the cells are merged" : m ? "the merged cell is " + boxText(m.box) : "the cells are not merged" }; }
    }
    if (is.border) {
      var side = function (k, s) { return edgeOn(fmts, k, s); };
      var ok = is.border === "any" ? keys.some(function (k) { return "tblr".split("").some(function (s) { return side(k, s); }); })
        : keys.every(function (k) {
          var r = parseRef(k);
          if (is.border === "all") { return "tblr".split("").every(function (s) { return side(k, s); }); }
          if (is.border === "bottom") { return r.row !== b.r2 || side(k, "b"); }
          return (r.row !== b.r1 || side(k, "t")) && (r.row !== b.r2 || side(k, "b")) && (r.col !== b.c1 || side(k, "l")) && (r.col !== b.c2 || side(k, "r"));
        });
      if (!ok) { return { ok: false, got: keys.some(function (k) { return (fmts[k] || {}).bd; }) ? "some of the lines are missing" : "there is no border" }; }
    }
    keys.some(function (k) {
      var f = fmts[k] || {}, e = effFmt(f, cells[k] || ""), why = [];
      if ("bold" in is && !!f.b !== !!is.bold) { why.push(f.b ? "is bold" : "is not bold"); }
      if ("italic" in is && !!f.i !== !!is.italic) { why.push(f.i ? "is italic" : "is not italic"); }
      if ("size" in is) { var sz = f.sz || 11; if (typeof is.size === "object" ? sz < is.size.min : sz !== is.size) { why.push("is size " + sz); } }
      if ("font_colour" in is && !colourOk(f.fc, is.font_colour)) { why.push(f.fc ? "has the font colour " + colourName(f.fc) : "has the Automatic font colour"); }
      if ("fill" in is && !colourOk(f.bg, is.fill)) { why.push(f.bg ? "has the fill colour " + colourName(f.bg) : "has no fill colour"); }
      if ("align" in is && (f.al || "") !== is.align) { why.push(f.al ? "is aligned " + (f.al === "center" ? "centre" : f.al) : "uses the normal alignment"); }
      if ("wrap" in is && !!f.wr !== !!is.wrap) { why.push(f.wr ? "has Wrap text on" : "has Wrap text off"); }
      if ("number" in is && !(is.number === "date" ? /date$/.test(e.nf) : e.nf === is.number)) { why.push("has the " + NF_WORD[e.nf] + " format"); }
      if ("symbol" in is && !(e.nf === "currency" && e.sym === is.symbol)) { why.push(e.nf === "currency" ? "uses the " + e.sym + " symbol" : "is not in the Currency format"); }
      if ("decimals" in is && (e.dp == null ? -1 : e.dp) !== is.decimals) { why.push(e.dp == null ? "has no set number of decimal places" : "shows " + e.dp + " decimal place" + (e.dp === 1 ? "" : "s")); }
      if (why.length) { bad = k + " " + why.join(" and "); return true; }
      return false;
    });
    return bad ? { ok: false, got: bad } : { ok: true, got: "" };
  }

  /* ---------- 4c. Sorting and filtering (Section 6) ----------
     Sorting moves whole rows (what is typed, formulas and formats) inside a box, as Excel does. A filter is
     { box: "A1:D9" (its first row is the header row with the filter arrows), crit: { "B": {vals: ["comedy"]}, "D": {op: ">", v: 7} } }:
     "vals" are the values to show, as the cells show them, in lower case ("" is (Blanks)); "op" and "v" are a Number Filter. */
  // Excel's order: numbers, text (capitals do not matter), FALSE then TRUE, errors. Empty cells always go last, even Z to A.
  function sortRank(v) { return v === null || v === "" ? 9 : isErr(v) ? 3 : typeof v === "number" ? 0 : typeof v === "string" ? 1 : 2; }
  function sortCmp(a, b, desc) {
    var ra = sortRank(a), rb = sortRank(b), c = 0;
    if (ra === 9 || rb === 9) { return ra === rb ? 0 : ra === 9 ? 1 : -1; }
    if (ra !== rb) { c = ra - rb; }
    else if (ra === 0) { c = a - b; }
    else if (ra === 1) { var x = a.toLowerCase(), y = b.toLowerCase(); c = x < y ? -1 : x > y ? 1 : 0; }
    else if (ra === 2) { c = (a ? 1 : 0) - (b ? 1 : 0); }
    return desc ? -c : c;
  }
  function rowsOf(b) { var out = []; for (var r = b.r1; r <= b.r2; r++) { out.push(r); } return out; }
  /* The changes that sort the rows of box b (data only, no header) by column col: [[key, raw, formats]]. rows: the rows that take part
     (the rows a filter shows; all of b if left out). Equal values keep their order. Formulas move as if copied to their new row. */
  function sortChanges(cells, fmts, b, col, desc, rows, more, names) {   // more: the levels under the first one, [{col, desc}] ("Then by" in the Sort box)
    var sh = makeSheet(cells, names);
    rows = rows || rowsOf(b);
    var levels = [{ col: col, desc: desc }].concat(more || []);
    var items = rows.map(function (r, i) { return { r: r, i: i, v: levels.map(function (lv) { var k = refKey(lv.col, r); return (cells[k] || "") === "" ? null : sh.value(k); }) }; });
    items.sort(function (x, y) {   // a level only decides when every level above it is equal
      for (var q = 0; q < levels.length; q++) { var c = sortCmp(x.v[q], y.v[q], levels[q].desc); if (c) { return c; } }
      return x.i - y.i;
    });
    var out = [];
    items.forEach(function (it, n) {
      var to = rows[n];
      for (var c = b.c1; c <= b.c2; c++) {
        var from = refKey(c, it.r);
        out.push([refKey(c, to), shiftFormula(cells[from] || "", 0, to - it.r), Object.assign({}, fmts[from] || {})]);
      }
    });
    return out;
  }
  // The merged cells inside a box (Excel will not sort a range with merged cells of different sizes)
  function mergesIn(fmts, b) {
    return Object.keys(fmts).filter(function (a) { var m = fmts[a].mg && boxOf(fmts[a].mg); return m && m.c1 <= b.c2 && m.c2 >= b.c1 && m.r1 <= b.r2 && m.r2 >= b.r1; });
  }
  // The table round a cell: every filled cell joined to it, across, down or corner to corner (Excel's "current region")
  function currentRegion(cells, col, row, maxC, maxR) {
    var b = { c1: col, c2: col, r1: row, r2: row };
    var filled = function (c, r) { return c >= 1 && r >= 1 && c <= maxC && r <= maxR && (cells[refKey(c, r)] || "") !== ""; };
    var any = function (c1, c2, r1, r2) { for (var r = r1; r <= r2; r++) { for (var c = c1; c <= c2; c++) { if (filled(c, r)) { return true; } } } return false; };
    for (var grew = true; grew;) {
      grew = false;
      if (b.r1 > 1 && any(b.c1 - 1, b.c2 + 1, b.r1 - 1, b.r1 - 1)) { b.r1--; grew = true; }
      if (b.r2 < maxR && any(b.c1 - 1, b.c2 + 1, b.r2 + 1, b.r2 + 1)) { b.r2++; grew = true; }
      if (b.c1 > 1 && any(b.c1 - 1, b.c1 - 1, b.r1 - 1, b.r2 + 1)) { b.c1--; grew = true; }
      if (b.c2 < maxC && any(b.c2 + 1, b.c2 + 1, b.r1 - 1, b.r2 + 1)) { b.c2++; grew = true; }
    }
    return b;
  }
  /* Whether the top row of box b is a header row, as Excel guesses it: every cell holds text, and the row is bold or has a fill colour,
     or the column being sorted holds a number (or date) under it. Every table in the course has a bold header row. */
  function guessHeader(cells, fmts, b, col) {
    if (b.r2 <= b.r1) { return false; }
    var sh = makeSheet(cells), styled = false;
    for (var c = b.c1; c <= b.c2; c++) {
      var k = refKey(c, b.r1);
      if ((cells[k] || "") === "" || typeof sh.value(k) !== "string") { return false; }
      if (fmts[k] && (fmts[k].b || fmts[k].bg)) { styled = true; }
    }
    return styled || typeof sh.value(refKey(col, b.r1 + 1)) === "number";
  }
  var NUM_OPS = [["=", "equals"], ["<>", "does not equal"], [">", "greater than"], [">=", "greater than or equal to"], ["<", "less than"], ["<=", "less than or equal to"]];
  var TEXT_OPS = [["=", "equals"], ["<>", "does not equal"], ["begins", "begins with"], ["ends", "ends with"], ["has", "contains"], ["hasnot", "does not contain"]];
  function opWords(op) { var w = ""; NUM_OPS.concat(TEXT_OPS).forEach(function (x) { if (x[0] === op) { w = x[1]; } }); return w; }
  /* One test of a filter on a cell value v. want is a number, or text that may hold the wildcards * (any number of characters) and
     ? (exactly one). Text tests never match a number, as in Excel, and "does not" tests also pass for numbers and empty cells. */
  function opPass(op, want, v) {
    if (typeof want === "number") {
      if (typeof v !== "number") { return op === "<>"; }
      return op === "=" ? v === want : op === "<>" ? v !== want : op === ">" ? v > want : op === ">=" ? v >= want : op === "<" ? v < want : op === "<=" ? v <= want : false;
    }
    var pat = String(want), not = op === "<>" || op === "hasnot";
    if (op === "begins" || op === "has" || op === "hasnot") { pat += "*"; }
    if (op === "ends" || op === "has" || op === "hasnot") { pat = "*" + pat; }
    var hit = typeof v === "string" && new RegExp("^" + pat.replace(/[.+^${}()|[\]\\]/g, "\\$&").replace(/\*/g, "[\\s\\S]*").replace(/\?/g, "[\\s\\S]") + "$", "i").test(v);
    return not ? !hit : hit;
  }
  function critPass(crit, v, shown) {
    if (!crit) { return true; }
    if (crit.vals) { return crit.vals.indexOf(loose(shown)) !== -1; }
    if (crit.op) {   // a Custom Filter: one test, or two joined with "and" or "or"
      var one = opPass(crit.op, crit.v, v);
      if (!crit.op2) { return one; }
      var two = opPass(crit.op2, crit.v2, v);
      return crit.join === "or" ? one || two : one && two;
    }
    return true;
  }
  // The rows a filter hides: {row: true}
  function hiddenRows(cells, fmts, flt, names) {
    var out = {}, b = flt && boxOf(flt.box);
    if (!b) { return out; }
    var sh = makeSheet(cells, names);
    Object.keys(flt.crit || {}).forEach(function (L) {
      for (var r = b.r1 + 1; r <= b.r2; r++) {
        var k = L + r, raw = cells[k] || "", v = raw === "" ? null : sh.value(k);
        if (!critPass(flt.crit[L], v, fmtValue(v, (fmts || {})[k], raw))) { out[r] = true; }
      }
    });
    return out;
  }
  // Every row that does not show: {row: "f"} for a filter, {row: "h"} for rows hidden by hand or in a closed group (byHand: {row: true})
  function rowsOff(cells, fmts, flt, byHand, names) {
    var out = {}, f = hiddenRows(cells, fmts, flt, names);
    Object.keys(byHand || {}).forEach(function (r) { out[r] = "h"; });
    Object.keys(f).forEach(function (r) { out[r] = "f"; });
    return out;
  }
  /* Solution lines for sorting and filtering (the words are Excel's own):
       "Sort A2:D9 by C: Smallest to Largest" (the rows below the header; A to Z, Z to A, Largest to Smallest, Oldest to Newest, Newest to Oldest)
       "Filter A1:D9" (filter arrows on the header row A1:D1), "Filter A1:D9 by B: Comedy, Drama" (show only these values),
       "Filter A1:D9 by D: greater than 7" (a Number Filter), "Clear filter" (every row shows, the arrows stay), "No filter" (arrows off).
     Returns [{sort: {box, col, desc}} | {filter: {box, col, crit}} | {nofilter: true} | null (words not known)]. */
  /* What a filter line asks for: "greater than 7", "between 10 and 20", "begins with K", "equals S*", "less than 3 or greater than 9".
     Returns the crit, null (a test with a bad value), or false when the words are not a test (so they are values to tick). */
  function parseCrit(what) {
    var bt = /^between\s+(\S+)\s+and\s+(\S+)$/i.exec(what);
    if (bt) { var lo = typedValue(bt[1]), hi = typedValue(bt[2]); return typeof lo === "number" && typeof hi === "number" ? { op: ">=", v: lo, join: "and", op2: "<=", v2: hi } : null; }
    var ops = NUM_OPS.concat(TEXT_OPS.slice(2)).sort(function (a, b) { return b[1].length - a[1].length; });
    var one = function (t) {
      var got = false;
      ops.forEach(function (x) {
        if (got !== false || t.toLowerCase().indexOf(x[1] + " ") !== 0) { return; }
        var n = typedValue(t.slice(x[1].length + 1).trim());
        got = typeof n !== "number" && /^[<>]=?$/.test(x[0]) ? null : { op: x[0], v: typeof n === "number" && /^[<>=]/.test(x[0]) ? n : String(n) };
      });
      return got;
    };
    var cut = new RegExp("^(.+?)\\s+(and|or)\\s+((?:" + ops.map(function (x) { return x[1]; }).join("|") + ")\\s.+)$", "i").exec(what);
    if (!cut) { return one(what); }
    var a = one(cut[1]), z = one(cut[3]);
    return a && z ? { op: a.op, v: a.v, join: cut[2].toLowerCase(), op2: z.op, v2: z.v } : null;
  }
  var ORDER_WORDS = { "a to z": false, "smallest to largest": false, "oldest to newest": false, "z to a": true, "largest to smallest": true, "newest to oldest": true };
  function parseDataOps(lines) {
    var out = [];
    String(lines || "").split("\n").forEach(function (line) {
      var m, R = "([A-Za-z]{1,3}\\d+:[A-Za-z]{1,3}\\d+)";
      var al = ADV() ? ADV().parseLine(line) : undefined;   // Excel Advanced: "Freeze panes at B2", "Unlock B4:B8", "Protect sheet" and so on
      if (al !== undefined) { out.push(al && { adv: al }); return; }
      if (/^\s*No filter\s*$/i.test(line)) { out.push({ nofilter: true }); return; }
      // Section 1 (Excel for IGCSE ICT): "Insert row 3", "Delete column B" and "Save as xlsx"
      if ((m = /^\s*(Insert|Delete)\s+(row|column)\s+(\d{1,3}|[A-Za-z]{1,2})\s*$/i.exec(line))) {
        var ax = m[2].toLowerCase() === "row" ? "row" : "col", pos = ax === "row" ? parseInt(m[3], 10) : colToNum(m[3].toUpperCase());
        out.push(pos >= 1 && !isNaN(pos) && (ax === "row" || /^[A-Za-z]+$/.test(m[3])) ? { insdel: { axis: ax, at: pos, kind: m[1].toLowerCase() === "insert" ? "ins" : "del" } } : null);
        return;
      }
      if (/^\s*Save as\s+xlsx\s*$/i.test(line)) { out.push({ file: "xlsx" }); return; }
      // Section 2 (Excel for IGCSE ICT): "Name B2:B9 as Sold" (a name for those cells) and "Delete name Sold"
      if ((m = /^\s*Name\s+([A-Za-z]{1,3}\d+(?::[A-Za-z]{1,3}\d+)?)\s+as\s+(\S+)\s*$/i.exec(line))) {
        out.push(boxOf(m[1]) && !nameProblem(m[2], {}) ? { name: { box: boxText(boxOf(m[1])), name: m[2] } } : null);
        return;
      }
      var fl = FN() ? FN().parseLine(line) : undefined;   // Excel Expert, Section 4: "Define FRAMEPRICE: =LAMBDA(width,height,width*height)"
      if (fl !== undefined) { out.push(fl); return; }
      if ((m = /^\s*Delete\s+name\s+(\S+)\s*$/i.exec(line))) { out.push({ delname: m[1] }); return; }
      if (/^\s*Clear filter\s*$/i.test(line)) { out.push({ clear: true }); return; }
      // Page setup and printing (Excel for IGCSE ICT, Section 8): see parsePageLine
      if (/^\s*(Page\s+\w+\s*:|(Hide|Unhide)\s+(column|row)\s|Column\s+[A-Za-z]{1,2}\s+width\s|Row\s+\d+\s+height\s|Print\s)/i.test(line)) { out.push(parsePageLine(line)); return; }
      // Charts (Section 7): "Chart A1:B8: Line", "Change chart type: Column", "Chart title: Rain this week" ("none" removes it),
      // "Horizontal axis title: Day", "Vertical axis title: Rain (mm)", "Legend: off", "Data labels: on", "No chart"
      if (/^\s*No chart\s*$/i.test(line)) { out.push({ nochart: true }); return; }
      // Data validation (Excel for IGCSE ICT, Section 7): "Validate B2:B7: list Kayak, Canoe", "Validate C2:C7: whole number between 1 and 8",
      // "Error alert C2:C7 (stop): Enter a whole number from 1 to 8" and "Clear validation C2:C7"
      if (/^\s*(Validate|Error alert|Clear validation)\s/i.test(line)) { out.push(parseDvLine(line)); return; }
      // Conditional formatting (Section 8): "Highlight C2:C7: less than 5 (red)" (greater than, less than, equal to; red, yellow or
      // green, red if left out), "Clear rules C2:C7" (the rules on those cells), "Clear rules" (every rule on the sheet)
      if ((m = /^\s*Clear rules(?:\s+([A-Za-z]{1,3}\d+(?::[A-Za-z]{1,3}\d+)?))?\s*$/i.exec(line))) { out.push({ cfclear: m[1] ? boxText(boxOf(m[1].toUpperCase())) : null }); return; }
      // Excel Advanced, Section 4: "Highlight A2:D9: formula =$D2="Late" (red)" (New Rule > Use a formula)
      if ((m = /^\s*Highlight\s+([A-Za-z]{1,3}\d+(?::[A-Za-z]{1,3}\d+)?)\s*:\s*formula\s+(=.+?)\s*(?:\((red|yellow|green)\))?\s*$/i.exec(line))) {
        out.push(boxOf(m[1].toUpperCase()) && !syntaxProblem(m[2]) ? { cf: { range: boxText(boxOf(m[1].toUpperCase())), op: "formula", v: m[2], style: (m[3] || "red").toLowerCase() } } : null);
        return;
      }
      if ((m = /^\s*Highlight\s+([A-Za-z]{1,3}\d+(?::[A-Za-z]{1,3}\d+)?)\s*:\s*(greater than|less than|equal to)\s+(.+?)\s*(?:\((\w+)\))?\s*$/i.exec(line))) {
        var cop = { "greater than": "gt", "less than": "lt", "equal to": "eq" }[m[2].toLowerCase().replace(/\s+/g, " ")];
        var sty = (m[4] || "red").toLowerCase(), cb = boxOf(m[1].toUpperCase());
        out.push(cb && CF_STYLES[sty] ? { cf: { range: boxText(cb), op: cop, v: cfCrit(m[3]), style: sty } } : null);
        return;
      }
      if (/^\s*Highlight\s/i.test(line)) { out.push(null); return; }   // Highlight words that are not known
      if ((m = new RegExp("^\\s*Chart\\s+" + R + "\\s*:\\s*(\\w+)\\s*$", "i").exec(line))) {
        var ct = m[2].toLowerCase();
        out.push(CHART_TYPES.indexOf(ct) !== -1 ? { chart: { range: m[1].toUpperCase(), type: ct } } : null);
        return;
      }
      if ((m = /^\s*Change chart type\s*:\s*(\w+)\s*$/i.exec(line))) { var ct2 = m[1].toLowerCase(); out.push(CHART_TYPES.indexOf(ct2) !== -1 ? { ctype: ct2 } : null); return; }
      if ((m = /^\s*(Chart title|Horizontal axis title|Vertical axis title)\s*:\s*(.*?)\s*$/i.exec(line))) {
        var prop = { "chart title": "title", "horizontal axis title": "x", "vertical axis title": "y" }[m[1].toLowerCase()], cs = {};
        cs[prop] = /^none$/i.test(m[2]) || m[2] === "" ? null : m[2];
        out.push({ cset: cs });
        return;
      }
      if ((m = /^\s*(Legend|Data labels)\s*:\s*(\w+)\s*$/i.exec(line))) {
        var on = m[2].toLowerCase(), cs2 = {};
        if (on !== "on" && on !== "off") { out.push(null); return; }
        cs2[m[1].toLowerCase() === "legend" ? "legend" : "labels"] = on === "on";
        out.push({ cset: cs2 });
        return;
      }
      if ((m = new RegExp("^\\s*Sort\\s+" + R + "\\s+by\\s+([A-Za-z]{1,3})\\s*:\\s*(.+?)\\s*$", "i").exec(line))) {
        var lv = (m[2] + ": " + m[3]).split(/\s*,\s*then by\s+/i).map(function (t) {   // "B: A to Z, then by D: Largest to Smallest"
          var q = /^([A-Za-z]{1,3})\s*:\s*(.+)$/.exec(t), o = q && q[2].toLowerCase().replace(/\s+/g, " ");
          return q && o in ORDER_WORDS ? { col: colToNum(q[1].toUpperCase()), desc: ORDER_WORDS[o] } : null;
        });
        out.push(lv.every(Boolean) ? { sort: { box: m[1].toUpperCase(), col: lv[0].col, desc: lv[0].desc, more: lv.slice(1) } } : null);
        return;
      }
      if ((m = new RegExp("^\\s*Filter\\s+" + R + "(?:\\s+by\\s+([A-Za-z]{1,3})\\s*:\\s*(.+?))?\\s*$", "i").exec(line))) {
        var f = { box: m[1].toUpperCase() };
        if (m[2]) {
          var what = m[3].trim(), test = parseCrit(what);
          if (test === null) { out.push(null); return; }
          f.col = m[2].toUpperCase();
          f.crit = test || { vals: what.split(/\s*,\s*/).map(loose) };
        }
        out.push({ filter: f });
      }
    });
    return out;
  }
  function isDataLine(line) { return !!ADV() && ADV().parseLine(line) !== undefined || /^\s*(Page\s+\w+\s*:|(Hide|Unhide)\s+(column|row)\s|Column\s+[A-Za-z]{1,2}\s+width\s|Row\s+\d+\s+height\s|Print\s|Insert\s+(row|column)\s|Delete\s+(row|column)\s|Delete\s+name\s|Name\s+[A-Za-z]{1,3}\d+(:[A-Za-z]{1,3}\d+)?\s+as\s|Save as\s|Sort\s|Filter\s|Highlight\s+[A-Za-z]{1,3}\d+|Clear rules\b|(Validate|Error alert|Clear validation)\s+[A-Za-z]{1,3}\d+|(No|Clear) filter\s*$|No chart\s*$|Chart\s+[A-Za-z]{1,3}\d+:|Change chart type\s*:|Chart title\s*:|(Horizontal|Vertical) axis title\s*:|Legend\s*:|Data labels\s*:)/i.test(line); }
  /* Applies data ops to st = {cells, fmts, flt, chart, names} (changed in place). A sort takes part only in the rows the filter shows, as in Excel. */
  function applyDataOps(st, list) {
    (list || []).forEach(function (op) {
      if (!op) { return; }
      if (op.nofilter) { st.flt = null; return; }
      if (op.pg || op.hide || op.colw || op.rowh || op.print) { applyPageOp(st, op); return; }
      if (op.insdel) {
        insDelCells(st, op.insdel.axis, op.insdel.at, op.insdel.kind, st.maxC || 26, st.maxR || 60);
        if (st.names) { st.names = adjustNames(st.names, op.insdel.axis, op.insdel.at, op.insdel.kind); }
        return;
      }
      if (op.name) { st.names = st.names || {}; var old = findName(st.names, op.name.name); if (old !== null) { delete st.names[old]; } st.names[op.name.name] = (st.tab && !isFormula(op.name.box) ? st.tab + "!" : "") + op.name.box; return; }
      if (op.delname) { var gone = findName(st.names, op.delname); if (gone !== null) { delete st.names[gone]; } return; }
      if (op.file) { st.file = op.file; return; }
      if (op.nochart) { st.chart = null; return; }
      if (op.cf) { st.cf = [Object.assign({}, op.cf)].concat(st.cf || []); return; }
      if ("cfclear" in op) { var clb = op.cfclear && boxOf(op.cfclear); st.cf = clb ? (st.cf || []).filter(function (r) { return !boxesMeet(boxOf(r.range), clb); }) : []; return; }
      if (op.dv) { st.dv = dvPut(st.dv || [], op.dv); return; }
      if (op.dvalert) { st.dv = (st.dv || []).map(function (r) { return r.range === op.dvalert.range ? Object.assign({}, r, { style: op.dvalert.style, msg: op.dvalert.msg }) : r; }); return; }
      if (op.chart) { st.chart = chartFrom(st.cells, st.fmts, op.chart.range, op.chart.type); return; }
      if (op.ctype) { if (st.chart) { st.chart = chartRetype(st.chart, op.ctype, st.cells, st.fmts); } return; }
      if (op.cset) {
        if (!st.chart) { return; }
        var nc = Object.assign({}, st.chart, op.cset);
        if (nc.type === "pie") { nc.x = null; nc.y = null; }
        st.chart = nc;
        return;
      }
      if (op.clear) { if (st.flt) { st.flt.crit = {}; } return; }
      if (op.filter) {
        var fb = boxOf(op.filter.box);
        if (!st.flt || st.flt.box !== op.filter.box) { st.flt = { box: boxText(fb), crit: {} }; }
        if (op.filter.col) { st.flt.crit[op.filter.col] = JSON.parse(JSON.stringify(op.filter.crit)); }
        return;
      }
      var b = boxOf(op.sort.box), hid = hiddenRows(st.cells, st.fmts, st.flt, st.names);
      sortChanges(st.cells, st.fmts, b, op.sort.col, op.sort.desc, rowsOf(b).filter(function (r) { return !hid[r]; }), op.sort.more, st.names).forEach(function (ch) {
        if (ch[1] === "") { delete st.cells[ch[0]]; } else { st.cells[ch[0]] = ch[1]; }
        if (Object.keys(ch[2]).length) { st.fmts[ch[0]] = ch[2]; } else { delete st.fmts[ch[0]]; }
      });
    });
    return st;
  }
  function startChart(sheet) { return normChart(sheet && sheet.chart); }   // the starting chart of a sheet: "chart": {type, range, ...}
  // The starting filter of a sheet: "filter": {"box": "A1:D9", "crit": {...}}
  function startFilter(sheet) {
    var f = sheet && sheet.filter, b = f && boxOf(f.box);
    return b ? { box: boxText(b), crit: JSON.parse(JSON.stringify(f.crit || {})) } : null;
  }

  /* The sorted check: the rows of "cell" (the data rows, such as A2:D9, without the header) are in order by column "by" ("order": "asc"
     or "desc"), and every row is still a whole row of the starting table ("formats": true: with its formats too; "numbers": true:
     every filled cell in that column holds a number, not a number stored as text). Rows a filter hides
     are left out of the order, as Excel leaves them where they are. */
  function checkSorted(c, cells, fmts, ex) {
    var b = boxOf(c.cell), col = colToNum(String(c.by).toUpperCase()), sh = makeSheet(cells, ex.names);
    var st = ex.start || { cells: cells, fmts: {} }, sh0 = makeSheet(st.cells, ex.names);
    var sig = function (shx, cl, fm, r, withF) {
      var parts = [];
      for (var cc = b.c1; cc <= b.c2; cc++) {
        var k = refKey(cc, r), raw = cl[k] || "";
        parts.push(raw === "" ? "" : display(shx.value(k)));
        if (withF) { var f = Object.assign({}, fm[k] || {}); delete f.mg; parts.push(JSON.stringify(f)); }
      }
      return parts.join("\u0001");
    };
    var pool = {}, poolV = {};
    rowsOf(b).forEach(function (r) {
      var s = sig(sh0, st.cells, st.fmts || {}, r, true), v = sig(sh0, st.cells, {}, r, false);
      pool[s] = (pool[s] || 0) + 1; poolV[v] = (poolV[v] || 0) + 1;
    });
    var bad = null;
    rowsOf(b).some(function (r) {
      var v = sig(sh, cells, {}, r, false);
      if (!poolV[v]) { bad = "row " + r + " has cells from different rows, so the rows are mixed up"; return true; }
      poolV[v]--;
      if (c.formats) {
        var s = sig(sh, cells, fmts, r, true);
        if (!pool[s]) { bad = "the formats in row " + r + " did not move with the rest of their row"; return true; }
        pool[s]--;
      }
      return false;
    });
    if (bad) { return { ok: false, got: bad }; }
    if (c.numbers) {
      rowsOf(b).some(function (r) { var k = refKey(col, r); if ((cells[k] || "") !== "" && typeof sh.value(k) !== "number") { bad = k + " (" + display(sh.value(k)) + ") is text, not a number"; return true; } return false; });
      if (bad) { return { ok: false, got: bad }; }
    }
    var hid = hiddenRows(cells, fmts, ex.filter, ex.names), desc = c.order === "desc", prev = null;
    var shown = function (v) { return v === null ? "empty" : display(v); };
    var levels = [{ col: col, desc: desc }].concat((c.then || []).map(function (t) { return { col: colToNum(String(t.by).toUpperCase()), desc: t.order === "desc" }; }));
    rowsOf(b).filter(function (r) { return !hid[r]; }).some(function (r) {   // "then": the lower sort levels, which only count when the levels above are equal
      var now = levels.map(function (lv) { var k = refKey(lv.col, r); return { k: k, v: (cells[k] || "") === "" ? null : sh.value(k) }; });
      if (prev) {
        for (var q = 0; q < levels.length; q++) {
          var d = sortCmp(prev[q].v, now[q].v, levels[q].desc);
          if (d > 0) { bad = prev[q].k + " (" + shown(prev[q].v) + ") is above " + now[q].k + " (" + shown(now[q].v) + ")"; return true; }
          if (d < 0) { break; }
        }
      }
      prev = now;
      return false;
    });
    return bad ? { ok: false, got: bad } : { ok: true, got: "" };
  }
  /* The filtered check: the filter arrows are on the top row of "cell" (such as A1:D9), and, with "where", the rows that show are
     exactly the rows that match it: {"col": "B", "in": ["Comedy"]}, {"col": "D", "op": ">", "value": 7}, or "all" (every row shows).
     A test can have a second part, "join": "or", "op2": "<", "value2": 3, and "where" can be a list of tests that must all pass. */
  function checkFiltered(c, cells, fmts, ex) {
    var b = boxOf(c.cell), f = ex.filter, fb = f && boxOf(f.box);
    if (!fb && c.where === "all") { return { ok: true, got: "" }; }   // no filter at all: every row shows too
    if (!fb) { return { ok: false, got: "there are no filter arrows" }; }
    if (fb.r1 !== b.r1 || fb.c1 > b.c1 || fb.c2 < b.c2 || fb.r2 < b.r2) { return { ok: false, got: "the filter arrows are on " + boxText({ c1: fb.c1, c2: fb.c2, r1: fb.r1, r2: fb.r1 }) }; }
    var w = c.where;
    if (!w) { return { ok: true, got: "" }; }
    var hid = hiddenRows(cells, fmts, f, ex.names), sh = makeSheet(cells, ex.names), bad = null;
    var label = function (r) { var t = display(sh.value(refKey(b.c1, r))); return "row " + r + (t ? " (" + t + ")" : ""); };
    rowsOf({ r1: b.r1 + 1, r2: b.r2 }).some(function (r) {
      var want = true;
      if (w !== "all") {
        want = [].concat(w).every(function (one) {   // a list of tests on different columns: a row must pass them all
          var k = String(one.col).toUpperCase() + r, raw = cells[k] || "", v = raw === "" ? null : sh.value(k);
          return one.in ? one.in.map(loose).indexOf(loose(fmtValue(v, fmts[k], raw))) !== -1 : critPass({ op: one.op, v: one.value, join: one.join, op2: one.op2, v2: one.value2 }, v, "");
        });
      }
      if (want && hid[r]) { bad = label(r) + " is hidden but should show"; return true; }
      if (!want && !hid[r]) { bad = label(r) + " shows but should be hidden"; return true; }
      return false;
    });
    return bad ? { ok: false, got: bad } : { ok: true, got: "" };
  }

  /* ---------- 4d. Charts (Section 7): column, bar, line and pie charts drawn in SVG from a range ----------
     A chart is { type: "column" | "bar" | "line" | "pie", range: "A1:B8", title, x, y (text, or null when off; x is the horizontal
     axis title and y the vertical one), legend, labels (data labels) }. It is drawn again from the cells every time they change. */
  var CHART_TYPES = ["column", "bar", "line", "pie"];
  var CHART_COLOURS = ["#4472C4", "#ED7D31", "#A5A5A5", "#FFC000", "#5B9BD5", "#70AD47", "#264478", "#9E480E"];
  var CHART_W = 400, CHART_H = 280;
  /* What a range holds, read the way Excel reads it: the top row is a header row when it holds no numbers, and the first column holds
     the category labels when it holds no numbers (and is not the only column). Every other column is one series. */
  function chartData(cells, fmts, range) {
    var b = boxOf(range);
    if (!b) { return null; }
    var sh = makeSheet(cells), c, r;
    var val = function (cc, rr) { var k = refKey(cc, rr); return (cells[k] || "") === "" ? null : sh.value(k); };
    var shown = function (cc, rr) { var k = refKey(cc, rr), raw = cells[k] || ""; return raw === "" ? "" : fmtValue(val(cc, rr), (fmts || {})[k], raw); };
    var head = b.r2 > b.r1;
    for (c = b.c1; c <= b.c2; c++) { if (typeof val(c, b.r1) === "number") { head = false; } }
    var r0 = b.r1 + (head ? 1 : 0), cats = b.c2 > b.c1;
    for (r = r0; r <= b.r2; r++) { if (typeof val(b.c1, r) === "number") { cats = false; } }
    var c0 = b.c1 + (cats ? 1 : 0), labels = [], series = [];
    for (r = r0; r <= b.r2; r++) { labels.push(cats ? shown(b.c1, r) : String(r - r0 + 1)); }
    for (c = c0; c <= b.c2; c++) {
      var vals = [];
      for (r = r0; r <= b.r2; r++) { var v = val(c, r); vals.push(typeof v === "number" ? v : null); }
      series.push({ name: head && shown(c, b.r1) ? shown(c, b.r1) : "Series" + (series.length + 1), vals: vals });
    }
    var nums = series.some(function (s) { return s.vals.some(function (v) { return v !== null; }); });
    return { box: b, head: head, catCol: cats, cats: labels, series: series, nums: nums };
  }
  /* A new chart of a range, with Excel's starting elements: the title is the series name when there is one named series
     ("Chart Title" otherwise), no axis titles, and a legend only for a pie or for more than one series. */
  function chartFrom(cells, fmts, range, type) {
    var d = chartData(cells, fmts, range);
    if (!d || CHART_TYPES.indexOf(type) === -1) { return null; }
    var one = d.series.length === 1 || type === "pie";
    return { type: type, range: boxText(d.box), title: one && d.head ? d.series[0].name : "Chart Title", x: null, y: null,
             legend: type === "pie" || d.series.length > 1, labels: false };
  }
  // Change Chart Type keeps the data and titles. A pie has no axes, so its axis titles go, and it always has a legend.
  function chartRetype(ch, type, cells, fmts) {
    var d = chartData(cells, fmts, ch.range), nc = Object.assign({}, ch, { type: type });
    if (type === "pie") { nc.x = null; nc.y = null; nc.legend = true; } else if (ch.type === "pie") { nc.legend = !!d && d.series.length > 1; }
    return nc;
  }
  function normChart(ch) {
    if (!ch || CHART_TYPES.indexOf(ch.type) === -1 || !boxOf(ch.range)) { return null; }
    var t = function (v) { return v == null || v === false ? null : String(v); };
    return { type: ch.type, range: boxText(boxOf(ch.range)), title: t(ch.title), x: ch.type === "pie" ? null : t(ch.x), y: ch.type === "pie" ? null : t(ch.y),
             legend: !!ch.legend, labels: !!ch.labels };
  }
  function lightColour(hex) {   // a slice light enough to need dark text on it (WCAG relative luminance above 0.2)
    var lum = [1, 3, 5].map(function (i) { var c = parseInt(hex.substr(i, 2), 16) / 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); });
    return 0.2126 * lum[0] + 0.7152 * lum[1] + 0.0722 * lum[2] > 0.2;
  }
  function niceScale(lo, hi) {   // axis from 0 (or below) to a round number, in about 5 steps
    lo = Math.min(lo, 0); hi = Math.max(hi, 0);
    if (hi === lo) { hi = lo + 1; }
    var raw = (hi - lo) / 5, p = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10)), f = raw / p;
    var step = (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
    var a = Math.floor(lo / step + 1e-9) * step, z = Math.ceil(hi / step - 1e-9) * step;
    return { lo: a, hi: z, step: step };
  }
  function tickText(v) { return fmtNumber(Math.round(v * 1e9) / 1e9); }
  function fitText(s, px) { s = String(s); var n = Math.max(1, Math.floor(px / 7)); return s.length > n ? s.slice(0, Math.max(1, n - 1)) + "\u2026" : s; }
  function svgText(x, y, s, extra) { return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '"' + (extra || "") + ">" + escHtml(s) + "</text>"; }
  /* The chart as SVG text (a viewBox of 400 by 280; the page scales it). White, like a chart in Excel, in both themes. */
  function chartSvg(ch, d) {
    var W = CHART_W, H = CHART_H, out = [], top = 12, bottom = H - 8, left = 14, right = W - 14;
    out.push('<rect class="xl-ch-bg" x="0.5" y="0.5" width="' + (W - 1) + '" height="' + (H - 1) + '" rx="3"/>');
    if (ch.title) { out.push(svgText(W / 2, 30, fitText(ch.title, W - 30), ' class="xl-ch-title" text-anchor="middle"')); top = 44; }
    if (!d || !d.nums) { out.push(svgText(W / 2, (top + bottom) / 2, "No numbers to draw in " + ch.range, ' class="xl-ch-text" text-anchor="middle"')); return wrapSvg(out); }
    var pie = ch.type === "pie", ser = pie ? d.series.slice(0, 1) : d.series;
    var names = pie ? d.cats : ser.map(function (s) { return s.name; });
    if (ch.legend) {   // the legend sits under the chart (Excel's place for it), on one or more lines
      var items = names.map(function (s, i) { var t = fitText(s, 120); return { t: t, w: 20 + t.length * 7 + 12, c: CHART_COLOURS[i % CHART_COLOURS.length] }; });
      var lines = [[]], lw = [0];
      items.forEach(function (it) { var k = lines.length - 1; if (lw[k] + it.w > W - 20 && lines[k].length) { lines.push([]); lw.push(0); k++; } lines[k].push(it); lw[k] += it.w; });
      bottom -= lines.length * 18 + 4;
      lines.forEach(function (line, li) {
        var x = (W - lw[li]) / 2, y = bottom + 18 + li * 18;
        line.forEach(function (it) {
          out.push('<rect x="' + x.toFixed(1) + '" y="' + (y - 10) + '" width="11" height="11" fill="' + it.c + '"/>');
          out.push(svgText(x + 16, y, it.t, ' class="xl-ch-text"'));
          x += it.w;
        });
      });
    }
    var n = d.cats.length;
    if (pie) {
      var vals = ser[0].vals.map(function (v) { return v !== null && v > 0 ? v : 0; }), sum = vals.reduce(function (a, b) { return a + b; }, 0);
      var cx = W / 2, cy = (top + bottom) / 2, rad = Math.max(20, Math.min(right - left, bottom - top) / 2 - 4), ang = -Math.PI / 2;
      if (!sum) { out.push(svgText(cx, cy, "Every value is 0 or less", ' class="xl-ch-text" text-anchor="middle"')); return wrapSvg(out); }
      var pt = function (a, rr) { return (cx + rr * Math.cos(a)).toFixed(1) + " " + (cy + rr * Math.sin(a)).toFixed(1); };
      vals.forEach(function (v, i) {
        if (!v) { return; }
        var a2 = ang + v / sum * 2 * Math.PI, col = CHART_COLOURS[i % CHART_COLOURS.length];
        out.push(v === sum ? '<circle cx="' + cx + '" cy="' + cy.toFixed(1) + '" r="' + rad.toFixed(1) + '" fill="' + col + '" class="xl-ch-slice"/>'
          : '<path class="xl-ch-slice" fill="' + col + '" d="M' + cx + " " + cy.toFixed(1) + " L" + pt(ang, rad) + " A" + rad.toFixed(1) + " " + rad.toFixed(1) + " 0 " + (a2 - ang > Math.PI ? 1 : 0) + " 1 " + pt(a2, rad) + 'Z"/>');
        if (ch.labels) {
          var mid = (ang + a2) / 2, big = v / sum >= 0.07, rr = big ? rad * 0.62 : rad + 14;
          out.push(svgText(cx + rr * Math.cos(mid), cy + rr * Math.sin(mid) + 4, tickText(v), ' class="' + (!big ? "xl-ch-text" : lightColour(col) ? "xl-ch-in xl-ch-in--dark" : "xl-ch-in") + '" text-anchor="middle"'));
        }
        ang = a2;
      });
      return wrapSvg(out);
    }
    var lo = 0, hi = 0;
    ser.forEach(function (s) { s.vals.forEach(function (v) { if (v !== null) { lo = Math.min(lo, v); hi = Math.max(hi, v); } }); });
    var sc = niceScale(lo, hi), ticks = [];
    for (var t = sc.lo; t <= sc.hi + sc.step / 1e6; t += sc.step) { ticks.push(t); }
    if (ch.x) { out.push(svgText(W / 2, bottom - 4, fitText(ch.x, W - 40), ' class="xl-ch-axt" text-anchor="middle"')); bottom -= 22; }
    if (ch.y) { var ym = (top + bottom) / 2; out.push(svgText(18, ym, fitText(ch.y, bottom - top), ' class="xl-ch-axt" text-anchor="middle" transform="rotate(-90 18 ' + ym.toFixed(1) + ')"')); left += 22; }
    var bar = ch.type === "bar", tickW = Math.max.apply(null, ticks.map(function (v) { return tickText(v).length; })) * 7 + 6;
    var catW = bar ? Math.min(110, Math.max.apply(null, d.cats.map(function (s) { return String(s).length; })) * 7 + 8) : 0;
    var pl = left + (bar ? catW : tickW), pr = right, pt2 = top, pb = bottom - 20;
    var span = sc.hi - sc.lo;
    if (!bar) {
      var yOf = function (v) { return pb - (v - sc.lo) / span * (pb - pt2); }, band = (pr - pl) / n;
      ticks.forEach(function (v) {
        var y = yOf(v);
        out.push('<line class="xl-ch-grid" x1="' + pl + '" x2="' + pr + '" y1="' + y.toFixed(1) + '" y2="' + y.toFixed(1) + '"/>');
        out.push(svgText(pl - 5, y + 4, tickText(v), ' class="xl-ch-text" text-anchor="end"'));
      });
      out.push('<line class="xl-ch-axis" x1="' + pl + '" x2="' + pr + '" y1="' + yOf(0).toFixed(1) + '" y2="' + yOf(0).toFixed(1) + '"/>');
      d.cats.forEach(function (s, i) { out.push(svgText(pl + band * (i + 0.5), pb + 16, fitText(s, band - 2), ' class="xl-ch-text" text-anchor="middle"')); });
      if (ch.type === "column") {
        var gw = band * 0.64, bw = gw / ser.length;
        ser.forEach(function (s, si) {
          s.vals.forEach(function (v, i) {
            if (v === null) { return; }
            var x = pl + band * i + (band - gw) / 2 + bw * si, y1 = yOf(Math.max(v, 0)), y2 = yOf(Math.min(v, 0));
            out.push('<rect class="xl-ch-bar" x="' + x.toFixed(1) + '" y="' + y1.toFixed(1) + '" width="' + Math.max(1, bw - 1).toFixed(1) + '" height="' + Math.max(0.5, y2 - y1).toFixed(1) + '" fill="' + CHART_COLOURS[si % CHART_COLOURS.length] + '"/>');
            if (ch.labels) { out.push(svgText(x + bw / 2, (v >= 0 ? y1 - 4 : y2 + 13), tickText(v), ' class="xl-ch-text xl-ch-lab" text-anchor="middle"')); }
          });
        });
      } else {   // line: the points sit in the middle of each category, joined by a line, with a dot on each point
        ser.forEach(function (s, si) {
          var col = CHART_COLOURS[si % CHART_COLOURS.length], path = "", pen = false;
          s.vals.forEach(function (v, i) {
            if (v === null) { pen = false; return; }
            path += (pen ? " L" : " M") + (pl + band * (i + 0.5)).toFixed(1) + " " + yOf(v).toFixed(1);
            pen = true;
          });
          out.push('<path class="xl-ch-line" stroke="' + col + '" d="' + path.trim() + '"/>');
          s.vals.forEach(function (v, i) {
            if (v === null) { return; }
            var x = pl + band * (i + 0.5), y = yOf(v);
            out.push('<circle class="xl-ch-dot" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.5" fill="' + col + '"/>');
            if (ch.labels) { out.push(svgText(x, y - 8, tickText(v), ' class="xl-ch-text xl-ch-lab" text-anchor="middle"')); }
          });
        });
      }
    } else {   // bar: sideways bars, and Excel puts the first category at the bottom
      var xOf = function (v) { return pl + (v - sc.lo) / span * (pr - pl); }, bandH = (pb - pt2) / n;
      ticks.forEach(function (v) {
        var x = xOf(v);
        out.push('<line class="xl-ch-grid" x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + pt2 + '" y2="' + pb + '"/>');
        out.push(svgText(x, pb + 16, tickText(v), ' class="xl-ch-text" text-anchor="middle"'));
      });
      out.push('<line class="xl-ch-axis" x1="' + xOf(0).toFixed(1) + '" x2="' + xOf(0).toFixed(1) + '" y1="' + pt2 + '" y2="' + pb + '"/>');
      var gh = bandH * 0.64, bh = gh / ser.length;
      d.cats.forEach(function (s, i) { out.push(svgText(pl - 6, pb - bandH * (i + 0.5) + 4, fitText(s, catW - 8), ' class="xl-ch-text" text-anchor="end"')); });
      ser.forEach(function (s, si) {
        s.vals.forEach(function (v, i) {
          if (v === null) { return; }
          var y = pb - bandH * (i + 1) + (bandH - gh) / 2 + bh * (ser.length - 1 - si), x1 = xOf(Math.min(v, 0)), x2 = xOf(Math.max(v, 0));
          out.push('<rect class="xl-ch-bar" x="' + x1.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + Math.max(0.5, x2 - x1).toFixed(1) + '" height="' + Math.max(1, bh - 1).toFixed(1) + '" fill="' + CHART_COLOURS[si % CHART_COLOURS.length] + '"/>');
          if (ch.labels) { out.push(svgText(v >= 0 ? x2 + 4 : x1 - 4, y + bh / 2 + 4, tickText(v), ' class="xl-ch-text xl-ch-lab"' + (v >= 0 ? "" : ' text-anchor="end"'))); }
        });
      });
    }
    return wrapSvg(out);
  }
  function wrapSvg(parts) { return '<svg class="xl-ch-svg" viewBox="0 0 ' + CHART_W + " " + CHART_H + '" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">' + parts.join("") + "</svg>"; }
  // Words for screen readers: what the chart shows, point by point
  function chartWords(ch, d) {
    var kind = { column: "Column", bar: "Bar", line: "Line", pie: "Pie" }[ch.type] + " chart of " + ch.range;
    var parts = [kind + (ch.title ? ", title \u201c" + ch.title + "\u201d" : ", no title")];
    if (ch.x) { parts.push("horizontal axis title \u201c" + ch.x + "\u201d"); }
    if (ch.y) { parts.push("vertical axis title \u201c" + ch.y + "\u201d"); }
    parts.push(ch.legend ? "legend on" : "no legend");
    if (d && d.nums) {
      (ch.type === "pie" ? d.series.slice(0, 1) : d.series).forEach(function (s) {
        parts.push(s.name + ": " + d.cats.map(function (c, i) { return c + " " + (s.vals[i] === null ? "no value" : tickText(s.vals[i])); }).join(", "));
      });
    }
    return parts.join(". ") + ".";
  }
  var CHART_NAMES = { column: "column", bar: "bar", line: "line", pie: "pie" };
  /* The chart check: the sheet has a chart; "kind" is its type (or a list of types it may be); "range" is the range it is drawn from;
     "title", "x" and "y" are true (any title but Excel's "Chart Title" or "Axis Title") or text the title must contain; "legend" and
     "labels" are true or false. */
  function checkChart(c, ch) {
    if (!ch) { return { ok: false, got: "there is no chart yet" }; }
    var kinds = c.kind ? [].concat(c.kind) : null;
    if (kinds && kinds.indexOf(ch.type) === -1) { return { ok: false, got: "it is a " + CHART_NAMES[ch.type] + " chart" }; }
    if (c.range && boxText(boxOf(c.range)) !== ch.range) { return { ok: false, got: "it is drawn from " + ch.range };
    }
    var words = { title: ["chart title", "Chart Title"], x: ["horizontal axis title", "Axis Title"], y: ["vertical axis title", "Axis Title"] };
    var bad = null;
    ["title", "x", "y"].some(function (p) {
      if (!(p in c) || c[p] === false) { return false; }
      var have = ch[p];
      if (!have) { bad = "it has no " + words[p][0]; return true; }
      if (c[p] === true && loose(have) === loose(words[p][1])) { bad = "its " + words[p][0] + " still says \u201c" + words[p][1] + "\u201d"; return true; }
      if (typeof c[p] === "string" && loose(have).indexOf(loose(c[p])) === -1) { bad = "its " + words[p][0] + " is \u201c" + have + "\u201d"; return true; }
      return false;
    });
    if (bad) { return { ok: false, got: bad }; }
    if ("legend" in c && !!c.legend !== !!ch.legend) { return { ok: false, got: "the legend is " + (ch.legend ? "on" : "off") }; }
    if ("labels" in c && !!c.labels !== !!ch.labels) { return { ok: false, got: "the data labels are " + (ch.labels ? "on" : "off") }; }
    return { ok: true, got: "" };
  }

  /* ---------- 4e. Conditional formatting (Section 8): Home > Conditional Formatting > Highlight Cells Rules ----------
     A rule is { range: "C2:C7", op: "gt" | "lt" | "eq", v: 5 or "Reorder", style: "red" | "yellow" | "green" }. A sheet keeps its
     rules newest first, as Excel lists them: when two rules colour the same cell, the newest one wins. An empty cell counts as 0
     (or as empty text when the value is text), and text counts as greater than any number, as in Excel.
     Excel Advanced, Section 4: op "formula" has a formula in v, written for the top-left cell of the range. It moves with each cell, as a
     copied formula does ($ keeps a column or row), and colours the cell when the result is TRUE or a number other than 0. */
  var CF_OPS = { gt: ["Greater Than", "greater than"], lt: ["Less Than", "less than"], eq: ["Equal To", "equal to"], formula: ["Formula", "where this formula is true"] };
  var CF_STYLES = { red: ["Light Red Fill with Dark Red Text", "#FFC7CE", "#9C0006", "light red fill"],
                    yellow: ["Yellow Fill with Dark Yellow Text", "#FFEB9C", "#9C5700", "yellow fill"],
                    green: ["Green Fill with Dark Green Text", "#C6EFCE", "#006100", "green fill"] };
  if (ENT()) { CF_STYLES.none = ["No Format Set", "", "", "no format"]; }   // a rule that only stops the rules below it ("stop": Stop If True)
  function cfCrit(text) {   // what is typed in the rule's value box: 5, 50%, "Reorder" or Reorder
    var t = String(text == null ? "" : text).trim();
    if (/^".*"$/.test(t)) { return t.slice(1, -1); }
    var v = typedValue(t);
    return typeof v === "boolean" ? t : v;
  }
  function normCf(list) {
    return (Array.isArray(list) ? list : []).filter(function (r) { return r && CF_OPS[r.op] && boxOf(r.range) && r.v != null && r.v !== ""; })
      .map(function (r) { return Object.assign({ range: boxText(boxOf(r.range)), op: r.op, v: typeof r.v === "number" ? r.v : String(r.v), style: CF_STYLES[r.style] ? r.style : "red" }, r.stop ? { stop: true } : {}); });
  }
  function startCf(sheet) { return normCf(sheet && sheet.cf); }   // the starting rules of a sheet: "cf": [{range, op, v, style}]
  function cfPass(rule, v) {
    if (isErr(v)) { return false; }
    var c = compare(v === "" ? null : v, rule.v);
    return rule.op === "gt" ? c > 0 : rule.op === "lt" ? c < 0 : c === 0;
  }
  function cfMeets(rule, sh, cells, key) {   // does the rule colour this cell now?
    if (rule.op !== "formula") { return cfPass(rule, (cells[key] || "") === "" && !sh.spill(key) ? null : sh.value(key)); }
    var b = boxOf(rule.range), r = parseRef(key), v = sh.calc(shiftFormula(rule.v, r.col - b.c1, r.row - b.r1));
    return v === true || typeof v === "number" && v !== 0;
  }
  function boxesMeet(a, b) { return a.c1 <= b.c2 && b.c1 <= a.c2 && a.r1 <= b.r2 && b.r1 <= a.r2; }
  function inBox(b, key) { var r = parseRef(key); return !!r && r.col >= b.c1 && r.col <= b.c2 && r.row >= b.r1 && r.row <= b.r2; }
  // The style that colours a cell now ("red", "yellow", "green"), or "" (sh: makeSheet(cells))
  function cfStyleAt(rules, sh, cells, key) {
    var hit = "";
    (rules || []).some(function (r) {
      if (!inBox(boxOf(r.range), key)) { return false; }
      if (cfMeets(r, sh, cells, key)) { if (r.style === "none") { return !!r.stop; } hit = r.style; return true; }
      return false;
    });
    return hit;
  }
  function cfShow(v) { return typeof v === "number" ? fmtNumber(v) : v; }
  function cfWords(r) { return CF_OPS[r.op][0] + " " + cfShow(r.v) + " (" + CF_STYLES[r.style][3] + ")"; }
  function sameCrit(a, b) { return typeof b === "number" ? typeof a === "number" && Math.abs(a - b) < 1e-9 : typeof a !== "number" && loose(a) === loose(b); }
  /* The cond_format check: the range "cell" (such as C2:C7) has a rule "rule" (gt, lt or eq) with the value "value"; "style" (red, yellow
     or green) if it matters; "only": true when that range must have no other rule (an old wrong rule left behind).
     "rule": "formula": the learner's formula does not have to match "value" (the model formula), but it must colour the same cells, now and
     after each change in "try", such as [{"D3": "Late"}]. st: { cells, names, other }. */
  function formulaMiss(rule, c, st) {   // "" or what is wrong
    var model = { range: rule.range, op: "formula", v: c.value }, bad = "";
    [{}].concat(c.try || []).some(function (change) {
      var cells = Object.assign({}, st.cells, change), sh = makeSheet(cells, st.names, st.other), now = !Object.keys(change).length;
      return boxKeys(boxOf(rule.range)).some(function (k) {
        var is = cfMeets(rule, sh, cells, k), want = cfMeets(model, sh, cells, k);
        if (is === want) { return false; }
        bad = "the rule " + rule.v + (is ? " colours " : " does not colour ") + k + (now ? "" : " when " + Object.keys(change).map(function (x) { return x + " changes to " + (change[x] || "nothing"); }).join(" and "));
        return true;
      });
    });
    return bad;
  }
  function checkCond(c, rules, st) {
    rules = rules || [];
    var want = boxText(boxOf(c.cell)), on = rules.filter(function (r) { return r.range === want; });
    if (!rules.length) { return { ok: false, got: "there is no conditional formatting rule yet" }; }
    if (on.length && c.rule === "formula") {
      var byF = on.filter(function (r) { return r.op === "formula"; });
      if (!byF.length) { return { ok: false, got: "the rule on " + want + " does not use a formula" }; }
      var miss = formulaMiss(byF[0], c, st);
      if (miss) { return { ok: false, got: miss }; }
      if (c.style && byF[0].style !== c.style) { return { ok: false, got: "the rule uses " + CF_STYLES[byF[0].style][3] }; }
      return c.only && on.length > 1 ? { ok: false, got: want + " still has another rule: " + cfWords(on.filter(function (r) { return r !== byF[0]; })[0]) } : { ok: true, got: "" };
    }
    if (!on.length) { return { ok: false, got: (rules.length > 1 ? "the rules are on " : "the rule is on ") + rules.map(function (r) { return r.range; }).join(", ") }; }
    var hit = on.filter(function (r) { return r.op === c.rule && sameCrit(r.v, cfCrit(c.value)); });
    if (!hit.length) { return { ok: false, got: "the rule on " + want + " is " + cfWords(on[0]) }; }
    if (c.style && !hit.some(function (r) { return r.style === c.style; })) { return { ok: false, got: "the rule uses " + CF_STYLES[hit[0].style][3] }; }
    if (c.only && on.length > 1) {
      var other = on.filter(function (r) { return hit.indexOf(r) === -1; })[0] || on[1];
      return { ok: false, got: want + " still has another rule: " + cfWords(other) };
    }
    return { ok: true, got: "" };
  }

  /* ---------- 4f. Data validation (Excel for IGCSE ICT, Section 7): Data > Data Validation ----------
     A rule is { range: "C2:C7", type: "whole" | "decimal" | "list", op: "between", a: 1, b: 8 (numbers), source: "Kayak, Canoe" or
     "=F2:F4" (a list), style: "stop" | "warning" | "information", title: "", msg: "" }. Newest first; type "any" takes a rule off.
     Rules are only used when something is typed, as in Excel: a paste, a fill or data already in the cell is not checked. */
  var DV_OPS = [["between", "between"], ["notbetween", "not between"], ["=", "equal to"], ["<>", "not equal to"], [">", "greater than"], ["<", "less than"],
                [">=", "greater than or equal to"], ["<=", "less than or equal to"]];
  var DV_TYPES = { whole: "whole number", decimal: "decimal", list: "list" };
  var DV_STYLES = { stop: "Stop", warning: "Warning", information: "Information" };
  var DV_MSG = "This value doesn't match the data validation restrictions defined for this cell.";   // Excel's own words when no message is typed
  function dvTwo(op) { return op === "between" || op === "notbetween"; }
  function normDv(list) {
    return (Array.isArray(list) ? list : []).filter(function (r) { return r && boxOf(r.range) && (DV_TYPES[r.type] || r.type === "any"); }).map(function (r) {
      var o = { range: boxText(boxOf(r.range)), type: r.type };
      if (r.type === "list") { o.source = String(r.source || ""); }
      else if (r.type !== "any") { o.op = r.op || "between"; o.a = Number(r.a); if (dvTwo(o.op)) { o.b = Number(r.b); } }
      if (r.type !== "any") { o.style = DV_STYLES[r.style] ? r.style : "stop"; o.title = String(r.title || ""); o.msg = String(r.msg || ""); }
      if (r.imsg) { o.ititle = String(r.ititle || ""); o.imsg = String(r.imsg); }   // Excel Advanced: the Input Message tab
      return o;
    });
  }
  function startDv(sheet) { return normDv(sheet && sheet.dv); }   // the starting rules of a sheet: "dv": [{range, type, ...}]
  function dvPut(rules, rule) {   // a new rule takes the place of any rule inside its range
    var b = boxOf(rule.range);
    return normDv([rule]).concat(rules.filter(function (r) { var x = boxOf(r.range); return !(x.c1 >= b.c1 && x.c2 <= b.c2 && x.r1 >= b.r1 && x.r2 <= b.r2); }));
  }
  function dvAt(rules, key) {
    var hit = null;
    (rules || []).some(function (r) { if (inBox(boxOf(r.range), key)) { hit = r; return true; } return false; });
    return hit && hit.type !== "any" ? hit : null;
  }
  function dvItems(rule, sh) {   // the choices of a list rule: typed with commas, or read from a range such as =F2:F4
    if (rule.source.charAt(0) === "=") {
      var b = boxOf(rule.source.slice(1).replace(/\$/g, ""));
      return b ? boxKeys(b).map(function (k) { return display(sh.value(k)); }).filter(function (t) { return t !== ""; }) : [];
    }
    return rule.source.split(",").map(function (t) { return t.trim(); }).filter(Boolean);
  }
  function dvPass(rule, v, sh) {
    if (!rule || v === null || v === "") { return true; }   // an empty cell is allowed (Excel's "Ignore blank")
    if (rule.type === "list") { return dvItems(rule, sh).indexOf(display(v)) !== -1; }
    if (typeof v !== "number" || rule.type === "whole" && v !== Math.floor(v)) { return false; }
    var a = rule.a, b = rule.b;
    return rule.op === "between" ? v >= a && v <= b : rule.op === "notbetween" ? v < a || v > b : opPass(rule.op, a, v);
  }
  function dvWords(r) {
    if (r.type === "list") { return "a list (" + r.source + ")"; }
    var w = ""; DV_OPS.forEach(function (x) { if (x[0] === r.op) { w = x[1]; } });
    return "a " + DV_TYPES[r.type] + " " + w + " " + r.a + (dvTwo(r.op) ? " and " + r.b : "");
  }
  function parseDvLine(line) {
    var m, R = "([A-Za-z]{1,3}\\d+(?::[A-Za-z]{1,3}\\d+)?)";
    if ((m = new RegExp("^\\s*Clear validation\\s+" + R + "\\s*$", "i").exec(line))) { return { dv: { range: boxText(boxOf(m[1].toUpperCase())), type: "any" } }; }
    if ((m = new RegExp("^\\s*Error alert\\s+" + R + "\\s*\\((stop|warning|information)\\)\\s*:\\s*(.*?)\\s*$", "i").exec(line))) { return { dvalert: { range: boxText(boxOf(m[1].toUpperCase())), style: m[2].toLowerCase(), msg: m[3] } }; }
    if (!(m = new RegExp("^\\s*Validate\\s+" + R + "\\s*:\\s*(list|whole number|decimal)\\s+(.+?)\\s*$", "i").exec(line))) { return null; }
    var rule = { range: boxText(boxOf(m[1].toUpperCase())), type: { list: "list", "whole number": "whole", decimal: "decimal" }[m[2].toLowerCase()] };
    if (rule.type === "list") { rule.source = m[3]; return { dv: rule }; }
    DV_OPS.slice().sort(function (x, y) { return y[1].length - x[1].length; }).forEach(function (x) { if (!rule.op && m[3].toLowerCase().indexOf(x[1] + " ") === 0) { rule.op = x[0]; rule.rest = m[3].slice(x[1].length + 1).split(/\s+and\s+/i).map(Number); } });
    if (!rule.op || rule.rest.length !== (dvTwo(rule.op) ? 2 : 1) || rule.rest.some(isNaN)) { return null; }
    rule.a = rule.rest[0]; rule.b = rule.rest[1]; delete rule.rest;
    return { dv: rule };
  }
  /* The validation check: every cell in "cell" (such as C2:C7) has the rule "is": {type: "list", items: [...]} (in any order) or
     {type: "whole", op: "between", a: 1, b: 8}; "style" (stop, warning or information) and "msg": true (an error message is typed) if they matter. */
  function checkDv(c, rules, sh) {
    var want = c.is || {}, bad = null;
    if (!(rules || []).length) { return { ok: false, got: "there is no validation rule yet" }; }
    boxKeys(boxOf(c.cell)).some(function (k) {
      var r = dvAt(rules, k);
      if (!r) { bad = k + " has no rule"; return true; }
      var same = r.type === want.type && (want.type === "list" ? dvItems(r, sh).map(loose).sort().join("\u0001") === want.items.map(loose).sort().join("\u0001")
        : r.op === want.op && r.a === want.a && (!dvTwo(want.op) || r.b === want.b));
      if (!same) { bad = "the rule on " + k + " is " + dvWords(r); return true; }
      if (want.style && r.style !== want.style) { bad = "the error alert style is " + DV_STYLES[r.style]; return true; }
      if (want.msg && !r.msg.trim()) { bad = "the error message is empty"; return true; }
      return false;
    });
    return bad ? { ok: false, got: bad } : { ok: true, got: "" };
  }

  // The named_range check: what the names are now, in words, for {got}
  function checkNamed(c, names) {
    var keys = Object.keys(names), k = findName(names, c.name), wp = nameParts(c.refers), want = boxOf(wp.box);
    if (!keys.length) { return { ok: false, got: "no cells have a name yet" }; }
    if (k === null) { return { ok: false, got: "there is no name " + c.name + " yet. The names so far: " + keys.join(", ") }; }
    var hp = nameParts(names[k]), have = boxOf(hp.box);
    if (!want || !have || boxText(have) !== boxText(want) || wp.sheet && wp.sheet.toUpperCase() !== hp.sheet.toUpperCase()) { return { ok: false, got: k + " refers to " + (have ? (hp.sheet ? hp.sheet + "!" : "") + boxText(have) : "cells that were deleted") }; }
    return { ok: true, got: "" };
  }

  /* ---------- 4g. Page setup, row and column sizes, printing (Excel for IGCSE ICT, Section 8) ----------
     A sheet's page setup ("setup" in the content, saved as "_pg"): { o: "portrait" | "landscape", wide: 0 (Automatic) or 1 page, tall: 0 or 1,
     grid, head (print gridlines, print row and column headings), hdr, ftr (the centre header and footer), area: "A1:D9" or "",
     hc: ["C"] (hidden columns), hr: [3] (hidden rows), w: {"A": 140} (column widths in pixels), h: {"1": 30} (row heights in points),
     pr: {values: {...}, formulas: {...}, selection: {...}} (the last practice print of each kind) }. */
  var PAPER = { portrait: [794, 1123], landscape: [1123, 794] }, PAGE_SIDE = 67, PAGE_TOP = 76, ROW_PX = 28, HEAD_W = 36;
  function startPage(sheet) {
    var x = (sheet && sheet.setup) || {};
    return { o: x.o === "landscape" ? "landscape" : "portrait", wide: x.wide ? 1 : 0, tall: x.tall ? 1 : 0, grid: !!x.grid, head: !!x.head,
             hdr: String(x.hdr || ""), ftr: String(x.ftr || ""), area: String(x.area || ""), hc: (x.hc || []).slice(), hr: (x.hr || []).slice(),
             w: Object.assign({}, x.w || {}), h: Object.assign({}, x.h || {}), pr: JSON.parse(JSON.stringify(x.pr || {})) };
  }
  function copyPage(pg) { return startPage({ setup: pg }); }
  function charsToPx(n) { return Math.round(n * 8 + 8); }
  function pxToChars(px) { return Math.round((px - 8) / 8 * 10) / 10; }
  // How wide a cell's text is. An estimate, so that the page, the preview and the checks always agree.
  function textPx(text, f) { return Math.ceil(String(text).length * 8.2 * ((f && f.b) ? 1.07 : 1) * ((f && f.sz) ? f.sz / 11 : 1)) + 10; }
  // The sheet as it would print: { cols: [{L, w}], rows: [{r, h}], get(key) -> {text, f, kind, w} }
  function pageModel(o) {   // o: {cells, fmts, pg, names, other, widths (start widths), flt, formulas, area}
    var sh = makeSheet(o.cells, o.names, o.other), fmts = o.fmts || {}, pg = o.pg;
    var b = o.area ? boxOf(o.area) : pg.area ? boxOf(pg.area) : null;
    if (!b) {
      var mc = 0, mr = 0;
      Object.keys(o.cells).concat(Object.keys(fmts)).forEach(function (k) {
        var f = fmts[k] || {};
        if ((o.cells[k] || "") === "" && !f.bg && !f.bd) { return; }
        var mg = f.mg && boxOf(f.mg), r = parseRef(k);
        mc = Math.max(mc, mg ? mg.c2 : r.col); mr = Math.max(mr, mg ? mg.r2 : r.row);
      });
      b = mc ? { c1: 1, r1: 1, c2: mc, r2: mr } : null;
    }
    var out = { cols: [], rows: [], cells: {}, sheet: sh };
    if (!b) { return out; }
    var filtered = o.flt ? hiddenRows(o.cells, fmts, o.flt) : {};
    for (var c = b.c1; c <= b.c2; c++) {
      var L = numToCol(c);
      if (pg.hc.indexOf(L) !== -1) { continue; }
      var w = pg.w[L] || Number((o.widths || {})[L]) || 84;
      out.cols.push({ L: L, c: c, w: o.formulas ? w * 2 : w });   // Show formulas doubles the column widths, as in Excel
    }
    for (var r = b.r1; r <= b.r2; r++) {
      if (pg.hr.indexOf(r) !== -1 || filtered[r]) { continue; }
      out.rows.push({ r: r, h: pg.h[r] ? Math.round(pg.h[r] * ROW_PX / 15) : ROW_PX });
    }
    out.rows.forEach(function (row) {
      out.cols.forEach(function (col, i) {
        var key = col.L + row.r, f = fmts[key] || {}, raw = o.cells[key] || "", m = mergeAt(fmts, key);
        if (m && m.anchor !== key) { return; }
        var v = raw === "" ? null : sh.value(key), width = col.w, span = 1;
        if (m) { for (var j = i + 1; j < out.cols.length && out.cols[j].c <= m.box.c2; j++) { width += out.cols[j].w; span++; } }
        var kind = kindOf(v), text = o.formulas ? raw : kind === "number" ? fitNumber(v, f, raw, width) : fmtValue(v, f, raw), lines = [text], own = width;
        // Text that is not wrapped runs on over empty cells to its right, as in Excel
        if (text && !m && !f.wr && !f.al && (o.formulas ? text.charAt(0) !== "=" : kind === "text")) {
          for (var n2 = i + 1; n2 < out.cols.length && textPx(text, f) > width && (o.cells[out.cols[n2].L + row.r] || "") === ""; n2++) { width += out.cols[n2].w; }
        }
        if (f.wr && !(kind === "number" && !o.formulas)) { lines = wrapLines(text, width, f); }
        var cut = text === "#####" || lines.some(function (t) { return t !== "" && textPx(t, f) > width; });
        if (lines.length > 1) { row.h = Math.max(row.h, lines.length * 19 + 8); }
        out.cells[key] = { lines: lines, f: f, kind: o.formulas ? "raw" : kind, w: width, bw: own, span: span, cut: cut, raw: raw };
      });
    });
    return out;
  }
  // A number too wide for its column: a General number is rounded to fit, as Excel does; anything else shows #####
  function fitNumber(v, f, raw, width) {
    var text = fmtValue(v, f, raw);
    if (textPx(text, f) <= width) { return text; }
    if (typeof v === "number" && effFmt(f, raw).nf === "general" && !Number.isInteger(v)) {
      for (var dp = 9; dp >= 0; dp--) { var t = String(roundHalfAway(v, dp)); if (textPx(t, f) <= width) { return t; } }
    }
    return "#####";
  }
  function wrapLines(text, width, f) {
    var lines = [""];
    String(text).split(" ").forEach(function (word) {
      var i = lines.length - 1, next = lines[i] ? lines[i] + " " + word : word;
      if (lines[i] && textPx(next, f) > width) { lines.push(word); } else { lines[i] = next; }
    });
    return lines;
  }
  function cutCells(model) { return Object.keys(model.cells).filter(function (k) { return model.cells[k].cut; }); }
  // Splits the model into pages (down, then across, as Excel does) and gives the scale that Fit to sets
  function paginate(model, pg) {
    var paper = PAPER[pg.o], W = paper[0] - 2 * PAGE_SIDE, H = paper[1] - 2 * PAGE_TOP, hw = pg.head ? HEAD_W : 0, hh = pg.head ? ROW_PX : 0;
    var tw = model.cols.reduce(function (a, c) { return a + c.w; }, hw), th = model.rows.reduce(function (a, r) { return a + r.h; }, hh);
    var scale = Math.min(1, pg.wide ? W / tw : 1, pg.tall ? H / th : 1);
    function split(list, size, room) {
      var out = [], cur = [], used = 0;
      list.forEach(function (x) {
        if (cur.length && used + x[size] > room + 0.5) { out.push(cur); cur = []; used = 0; }
        cur.push(x); used += x[size];
      });
      if (cur.length) { out.push(cur); }
      return out;
    }
    var across = split(model.cols, "w", W / scale - hw), down = split(model.rows, "h", H / scale - hh), pages = [];
    across.forEach(function (cs) { down.forEach(function (rs) { pages.push({ cols: cs, rows: rs }); }); });
    return { pages: pages, scale: scale };
  }
  function svgSafe(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function pageSvg(model, pg, page, scale, styleOf) {
    var paper = PAPER[pg.o], W = paper[0], H = paper[1], hw = pg.head ? HEAD_W : 0, hh = pg.head ? ROW_PX : 0;
    var out = ['<svg class="xl-page" viewBox="0 0 ' + W + " " + H + '" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><rect width="' + W + '" height="' + H + '" fill="#fff"/>'];
    var say = function (x, y, t, more) { return '<text x="' + x + '" y="' + y + '" font-family="Calibri, Carlito, Arial, sans-serif" fill="#000"' + more + ">" + svgSafe(t) + "</text>"; };
    if (pg.hdr) { out.push(say(W / 2, 46, pg.hdr, ' font-size="17" text-anchor="middle"')); }
    if (pg.ftr) { out.push(say(W / 2, H - 34, pg.ftr, ' font-size="17" text-anchor="middle"')); }
    out.push('<g transform="translate(' + PAGE_SIDE + " " + PAGE_TOP + ") scale(" + scale.toFixed(4) + ')">');
    var rect = function (x, y, w, h, fill, line) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '"' + (line ? ' stroke="' + line + '" stroke-width="1"' : "") + "/>"; };
    var x = hw, y = hh, lines = [];
    if (pg.head) {
      page.cols.forEach(function (c) { out.push(rect(x, 0, c.w, hh, "#eee", "#999"), say(x + c.w / 2, hh - 9, c.L, ' font-size="14" text-anchor="middle"')); x += c.w; });
      page.rows.forEach(function (r) { out.push(rect(0, y, hw, r.h, "#eee", "#999"), say(hw / 2, y + r.h / 2 + 5, r.r, ' font-size="14" text-anchor="middle"')); y += r.h; });
      y = hh;
    }
    page.rows.forEach(function (row) {
      x = hw;
      page.cols.forEach(function (col) {
        var key = col.L + row.r, cell = model.cells[key];
        if (cell) {
          var f = cell.f, st = styleOf ? styleOf(key) : null, bg = st ? st[1] : f.bg, fc = st ? st[2] : f.fc, w = cell.w, size = Math.round(15 * (f.sz || 11) / 11);
          out.push(rect(x, y, cell.bw, row.h, bg || (cell.span > 1 ? "#fff" : "none"), pg.grid ? "#999" : ""));
          var al = f.al || (cell.kind === "number" ? "right" : cell.kind === "boolean" || cell.kind === "error" ? "center" : "left");
          var tx = al === "right" ? w - 5 : al === "center" ? w / 2 : 5, anchor = al === "right" ? "end" : al === "center" ? "middle" : "start";
          if (cell.lines[0] !== "") {
            out.push('<svg x="' + x + '" y="' + y + '" width="' + w + '" height="' + row.h + '">' + cell.lines.map(function (t, i) {
              return say(tx, row.h - 8 - (cell.lines.length - 1 - i) * 19, t, ' font-size="' + size + '" text-anchor="' + anchor + '"' + (f.b ? ' font-weight="700"' : "") + (f.i ? ' font-style="italic"' : "") + (fc ? ' style="fill:' + fc + '"' : ""));
            }).join("") + "</svg>");
          }
          if (f.bd) {
            if (f.bd.indexOf("t") !== -1) { lines.push("M" + x + " " + y + "h" + cell.bw); }
            if (f.bd.indexOf("b") !== -1) { lines.push("M" + x + " " + (y + row.h) + "h" + cell.bw); }
            if (f.bd.indexOf("l") !== -1) { lines.push("M" + x + " " + y + "v" + row.h); }
            if (f.bd.indexOf("r") !== -1) { lines.push("M" + (x + cell.bw) + " " + y + "v" + row.h); }
          }
        }
        x += col.w;
      });
      y += row.h;
    });
    if (lines.length) { out.push('<path d="' + lines.join("") + '" stroke="#000" stroke-width="1.5" fill="none"/>'); }
    out.push("</g></svg>");
    return out.join("");
  }
  // What a practice print records, for the "printed" check. mode: "values", "formulas" or "selection" (area)
  function printRecord(st, mode, area) {
    var formulas = st.formulas || mode === "formulas";
    var model = pageModel({ cells: st.cells, fmts: st.fmts, pg: st.pg, names: st.names, other: st.other, widths: st.widths, flt: st.flt, formulas: formulas, area: area || "" });
    var made = paginate(model, st.pg);
    return { pages: made.pages.length, o: st.pg.o, grid: st.pg.grid, head: st.pg.head, cut: cutCells(model), area: area || st.pg.area || "" };
  }
  function parsePageLine(line) {
    var m;
    if ((m = /^\s*Page\s+(orientation|fit|gridlines|headings|header|footer|area)\s*:\s*(.*?)\s*$/i.exec(line))) {
      var what = m[1].toLowerCase(), v = m[2], low = v.toLowerCase();
      if (what === "orientation") { return /^(portrait|landscape)$/.test(low) ? { pg: { o: low } } : null; }
      if (what === "fit") { var f = /^1 page wide(?:\s+by\s+1\s+tall)?$/.exec(low); return f ? { pg: { wide: 1, tall: /tall/.test(low) ? 1 : 0 } } : low === "automatic" ? { pg: { wide: 0, tall: 0 } } : null; }
      if (what === "gridlines") { return /^(on|off)$/.test(low) ? { pg: { grid: low === "on" } } : null; }
      if (what === "headings") { return /^(on|off)$/.test(low) ? { pg: { head: low === "on" } } : null; }
      if (what === "header") { return { pg: { hdr: v } }; }
      if (what === "footer") { return { pg: { ftr: v } }; }
      return low === "none" ? { pg: { area: "" } } : boxOf(v.toUpperCase()) ? { pg: { area: boxText(boxOf(v.toUpperCase())) } } : null;
    }
    if ((m = /^\s*(Hide|Unhide)\s+(column|row)\s+([A-Za-z]{1,2}|\d{1,2})\s*$/i.exec(line))) {
      return { hide: { axis: m[2].toLowerCase(), at: m[2].toLowerCase() === "row" ? parseInt(m[3], 10) : m[3].toUpperCase(), off: m[1].toLowerCase() === "unhide" } };
    }
    if ((m = /^\s*Column\s+([A-Za-z]{1,2})\s+width\s+(\d+(?:\.\d+)?)\s*$/i.exec(line))) { return { colw: { col: m[1].toUpperCase(), px: charsToPx(Number(m[2])) } }; }
    if ((m = /^\s*Row\s+(\d{1,2})\s+height\s+(\d+)\s*$/i.exec(line))) { return { rowh: { row: Number(m[1]), pt: Number(m[2]) } }; }
    if ((m = /^\s*Print\s+(values|formulas)\s*$/i.exec(line))) { return { print: { mode: m[1].toLowerCase() } }; }
    if ((m = /^\s*Print\s+selection\s+([A-Za-z]{1,2}\d+(?::[A-Za-z]{1,2}\d+)?)\s*$/i.exec(line))) { return { print: { mode: "selection", area: boxText(boxOf(m[1].toUpperCase())) } }; }
    return null;
  }
  function applyPageOp(st, op) {
    var pg = st.pg = st.pg || startPage();
    if (op.pg) { Object.assign(pg, op.pg); }
    else if (op.hide) {
      var list = op.hide.axis === "row" ? pg.hr : pg.hc, i = list.indexOf(op.hide.at);
      if (op.hide.off) { if (i !== -1) { list.splice(i, 1); } } else if (i === -1) { list.push(op.hide.at); list.sort(function (a, b) { return a > b ? 1 : -1; }); }
    } else if (op.colw) { pg.w[op.colw.col] = op.colw.px; }
    else if (op.rowh) { pg.h[op.rowh.row] = op.rowh.pt; }
    else if (op.print) { pg.pr[op.print.mode] = printRecord(st, op.print.mode, op.print.area); }
  }
  /* The page, layout, readable and printed checks.
     page: "is": {orientation, pages_wide: 1, pages_tall: 1, gridlines, headings, header_has: [words], footer_has: [words], area}
     layout: "is": {hidden_cols: ["C"], shown_cols: [...], hidden_rows: [], shown_rows: [], min_width: {"A": 17}, min_height: {"1": 30}}
     readable: every entry fits its column (no ##### and nothing cut off)
     printed: "mode": "values" | "formulas" | "selection", "is": {pages, orientation, gridlines, headings, readable, area} */
  function checkPage(c, cells, fmts, ex) {
    var pg = ex.pg || startPage(), is = c.is || {}, why = "";
    var onoff = function (v) { return v ? "on" : "off"; };
    var has = function (text, words, where) { words.forEach(function (w) { if (!why && loose(text).indexOf(loose(w)) === -1) { why = text ? "the " + where + " says \u201c" + text + "\u201d, without " + w : "the " + where + " is empty"; } }); };
    if (c.type === "page") {
      if (is.orientation && pg.o !== is.orientation) { why = "the orientation is " + pg.o; }
      else if (is.pages_wide && pg.wide !== 1) { why = "Width is set to Automatic"; }
      else if (is.pages_tall && pg.tall !== 1) { why = "Height is set to Automatic"; }
      else if ("gridlines" in is && pg.grid !== is.gridlines) { why = "printing gridlines is " + onoff(pg.grid); }
      else if ("headings" in is && pg.head !== is.headings) { why = "printing headings is " + onoff(pg.head); }
      else if ("area" in is && pg.area !== is.area) { why = pg.area ? "the print area is " + pg.area : "no print area is set"; }
      if (is.header_has) { has(pg.hdr, is.header_has, "header"); }
      if (is.footer_has) { has(pg.ftr, is.footer_has, "footer"); }
    } else if (c.type === "layout") {
      (is.hidden_cols || []).forEach(function (L) { if (!why && pg.hc.indexOf(L) === -1) { why = "column " + L + " is still showing"; } });
      (is.shown_cols || []).forEach(function (L) { if (!why && pg.hc.indexOf(L) !== -1) { why = "column " + L + " is hidden"; } });
      (is.hidden_rows || []).forEach(function (r) { if (!why && pg.hr.indexOf(r) === -1) { why = "row " + r + " is still showing"; } });
      (is.shown_rows || []).forEach(function (r) { if (!why && pg.hr.indexOf(r) !== -1) { why = "row " + r + " is hidden"; } });
      Object.keys(is.min_width || {}).forEach(function (L) { var w = pg.w[L] || Number((ex.widths || {})[L]) || 84; if (!why && w < charsToPx(is.min_width[L])) { why = "column " + L + " is " + pxToChars(w) + " wide"; } });
      Object.keys(is.min_height || {}).forEach(function (r) { var h = pg.h[r] || 15; if (!why && h < is.min_height[r]) { why = "row " + r + " is " + h + " high"; } });
    } else if (c.type === "readable") {
      var bad = cutCells(pageModel({ cells: cells, fmts: fmts, pg: pg, names: ex.names, other: ex.other, widths: ex.widths, area: c.cell || "" }));
      if (bad.length) { why = bad.join(", ") + (bad.length > 1 ? " do" : " does") + " not fit"; }
    } else {
      var p = pg.pr[c.mode];
      if (!p) { why = "there is no " + (c.mode === "selection" ? "selection" : c.mode) + " printout yet"; }
      else if (is.orientation && p.o !== is.orientation) { why = "it was printed in " + p.o; }
      else if (is.pages && p.pages !== is.pages) { why = "it printed on " + p.pages + " page" + (p.pages === 1 ? "" : "s"); }
      else if ("gridlines" in is && p.grid !== is.gridlines) { why = "it was printed with gridlines " + onoff(p.grid); }
      else if ("headings" in is && p.head !== is.headings) { why = "it was printed with headings " + onoff(p.head); }
      else if (is.readable && p.cut.length) { why = "cells " + p.cut.join(", ") + " were cut off in the printout"; }
      else if (is.area && p.area !== is.area) { why = "the printed cells were " + (p.area || "the whole sheet"); }
    }
    return { ok: !why, got: why };
  }

  /* ---------- 5. Checks for Submit ---------- */

  function loose(s) { return String(s == null ? "" : s).toLowerCase().replace(/\s+/g, " ").trim(); }
  function sameValue(got, want, tol) {
    if (typeof want === "number") { return typeof got === "number" && Math.abs(got - want) <= (tol == null ? 1e-9 : tol); }
    if (typeof want === "boolean") { return got === want; }
    if (want === null || want === "") { return got === null || got === ""; }
    return !isErr(got) && typeof got === "string" && loose(got) === loose(want);
  }

  /* checks: [{type, cell, label, fail, ...}]. cells: every cell's raw text. Returns [{ok, message}].
     value: the cell's result is "is" (a number, text or true/false; "tol" for numbers), with "formula": true if it must be a formula.
     uses_function: the cell's formula uses the function "name" (such as SUM).
     uses_refs: the cell holds a formula with at least "min" (1) cell references and no typed numbers ("allow": numbers that may be typed).
     absolute_ref: the cell's formula uses the reference "ref" with both $ signs, such as $E$1 (and never the same cell without them).
       With "sheet": "Prices" the reference is on the second sheet: Prices!$A$2.
     text: the cell holds this text as typed ("is"; "" means empty) or contains it ("has"); capitals and extra spaces do not matter.
     format: every cell in "cell" (B2 or A1:D1) has the formats in "is" (see checkFormat); fmts are the sheet's formats.
     sorted and filtered (Section 6): see checkSorted and checkFiltered. chart (Section 7): see checkChart.
     cond_format (Section 8): see checkCond. validation (Excel for IGCSE ICT, Section 7): see checkDv.
     named_range (Excel for IGCSE ICT): the name "name" refers to exactly "refers" (such as B2:B9). uses_name: the cell's formula uses the name "name".
     ex: { start: {cells, fmts} (the starting sheet), filter, chart, cf (the conditional formatting rules) }. */
  function runChecks(checks, cells, fmts, ex) {
    ex = ex || {};
    fmts = fmts || {};
    var sheet = makeSheet(cells, ex.names, ex.other, ex.off || rowsOff(cells, fmts, ex.filter, null, ex.names));
    return (checks || []).map(function (c) {
      if (c.on === 2 && ex.second) { return runChecks([Object.assign({}, c, { on: 0 })], ex.second.cells, ex.second.fmts, ex.second)[0]; }   // Excel Advanced: a check on the second sheet
      if (ADV() && ADV().checks.indexOf(c.type) !== -1) {
        var ac = ADV().check(c, cells, ex, sheet);
        return { ok: ac.ok, message: ac.ok ? "" : String(c.fail || "Not yet.").replace("{got}", ac.got) };
      }
      if (c.type === "named_range") {   // the name "name" exists and refers to exactly the cells in "refers" (B2:B9, or B1 for one cell)
        var nr = checkNamed(c, ex.names || {});
        return { ok: nr.ok, message: nr.ok ? "" : String(c.fail || "Not yet.").replace("{got}", nr.got) };
      }
      if (c.type === "file_type") {   // the sheet was saved as this kind of file ("xlsx"): the Save As .xlsx button on a "csv" sheet
        var okf = (ex.file || "csv") === String(c.is || "xlsx");
        return { ok: okf, message: okf ? "" : String(c.fail || "Not yet.").replace("{got}", ex.file === "xlsx" ? ".xlsx" : ".csv") };
      }
      if (c.type === "page" || c.type === "layout" || c.type === "readable" || c.type === "printed") {
        var pc = checkPage(c, cells, fmts, ex);
        return { ok: pc.ok, message: pc.ok ? "" : String(c.fail || "Not yet.").replace("{got}", pc.got) };
      }
      if (c.type === "validation") {
        var dc = boxOf(c.cell) ? checkDv(c, ex.dv, sheet) : { ok: false, got: "" };
        return { ok: dc.ok, message: dc.ok ? "" : String(c.fail || "Not yet.").replace("{got}", dc.got) };
      }
      if (c.type === "cond_format") {
        var cc = boxOf(c.cell) ? checkCond(c, ex.cf, { cells: cells, names: ex.names, other: ex.other }) : { ok: false, got: "" };
        return { ok: cc.ok, message: cc.ok ? "" : String(c.fail || "Not yet.").replace("{got}", cc.got) };
      }
      if (c.type === "chart") {
        var cr = checkChart(c, ex.chart || null);
        return { ok: cr.ok, message: cr.ok ? "" : String(c.fail || "Not yet.").replace("{got}", cr.got) };
      }
      if (c.type === "format" || c.type === "sorted" || c.type === "filtered") {
        var fb = boxOf(c.cell), res = !fb ? { ok: false, got: "" } : c.type === "format" ? checkFormat(fmts, cells, fb, c.is || {})
          : c.type === "sorted" ? checkSorted(c, cells, fmts, ex) : checkFiltered(c, cells, fmts, ex);
        return { ok: res.ok, message: res.ok ? "" : String(c.fail || "Not yet.").replace("{got}", res.got) };
      }
      var key = normKey(c.cell) || String(c.cell).toUpperCase();
      var raw = cells[key] == null ? "" : String(cells[key]);
      var v = sheet.value(key), ok = false;
      var got = raw === "" && !sheet.spill(key) ? "nothing" : display(v);
      switch (c.type) {
        case "value":
          ok = sameValue(v, c.is, c.tol) && (!c.formula || isFormula(raw));
          break;
        case "uses_function":
          ok = isFormula(raw) && new RegExp("(^|[^A-Za-z0-9_.])" + String(c.name).toUpperCase() + "\\s*\\(", "i").test(raw.slice(1).replace(/"[^"]*"/g, '""'));
          break;
        case "uses_refs":
          if (isFormula(raw)) {
            try {
              var toks = tokenize(raw.slice(1));
              var refs = toks.filter(function (t) { return t.t === "ref"; }).length;
              var allow = c.allow || [];
              var typed = toks.filter(function (t) { return t.t === "num" && allow.indexOf(t.v) === -1; }).length;
              ok = refs >= (c.min || 1) && typed === 0;
            } catch (e) { ok = false; }
          }
          break;
        case "uses_name":   // the cell's formula uses the name "name" (such as Sold) instead of cell references
          if (isFormula(raw)) {
            try {
              var nt = tokenize(raw.slice(1)), want2 = String(c.name).toUpperCase();
              ok = nt.some(function (t, i) { return t.t === "id" && t.v === want2 && !(nt[i + 1] && nt[i + 1].t === "("); });
            } catch (e) { ok = false; }
          }
          break;
        case "absolute_ref":
          if (isFormula(raw)) {
            try {
              var want = normKey(c.ref), abs = false, loose1 = false, on = c.sheet ? sheetKey(c.sheet) : "", at = "";
              tokenize(raw.slice(1)).forEach(function (t, i, all) {
                if (t.t === "sheet") { at = t.v; return; }
                if (t.t !== "ref") { if (t.t !== ":") { at = ""; } return; }
                var here = at;   // the sheet this reference is on ("" for the sheet itself): Prices!$A$2:$C$6 covers both ends
                if (!(all[i + 1] && all[i + 1].t === ":")) { at = ""; }
                if (here !== on || normKey(t.v) !== want) { return; }
                if (/^\$[A-Z]+\$\d+$/.test(t.v)) { abs = true; } else { loose1 = true; }
              });
              ok = abs && !loose1;
            } catch (e) { ok = false; }
          }
          break;
        case "text":
          if (!isFormula(raw)) {
            var shown = raw.charAt(0) === "'" ? raw.slice(1) : raw;
            ok = "has" in c ? loose(shown).indexOf(loose(c.has)) !== -1 && shown !== "" : loose(shown) === loose(c.is);
          }
          break;
      }
      return { ok: ok, message: ok ? "" : String(c.fail || "Not yet.").replace("{got}", got) };
    });
  }

  /* ---------- 6. Colours for formulas ---------- */

  function escHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  /* Colours the formulas in a code box: function names, cell references, numbers and text in quotes. A line like "B6: =SUM(B2:B5)"
     (a solution) is coloured after the colon. Lines that are not formulas are left plain. */
  function colour(text) {
    return String(text).split("\n").map(function (line) {
      var m = /^(\s*[A-Z]{1,3}\d+:\s*)?(=.*)$/.exec(line);
      if (!m) { return escHtml(line); }
      var head = m[1] ? '<span class="xl-c-cell">' + escHtml(m[1]) + "</span>" : "";
      var out = "", re = /("(?:[^"]|"")*"?)|(\$?[A-Za-z]{1,3}\$?\d+(?::\$?[A-Za-z]{1,3}\$?\d+)?(?![A-Za-z(]))|([A-Za-z]+(?=\s*\())|([A-Za-z_][A-Za-z0-9_.]*)|(\d+\.?\d*)/g, pos = 0, k;
      var f = m[2];
      while ((k = re.exec(f))) {
        out += escHtml(f.slice(pos, k.index));
        if (k[4] && /^(true|false)$/i.test(k[4])) { out += escHtml(k[0]); pos = re.lastIndex; continue; }   // TRUE and FALSE stay plain; any other word is a name (Section 2 of Excel for IGCSE ICT)
        var cls = k[1] ? "ce-str" : k[2] ? "xl-c-ref" : k[3] ? "ce-kw" : k[4] ? "xl-c-ref" : "ce-num";
        out += '<span class="' + cls + '">' + escHtml(k[0]) + "</span>";
        pos = re.lastIndex;
      }
      return head + out + escHtml(f.slice(pos));
    }).join("\n");
  }

  /* ---------- 7. The spreadsheet on the page ---------- */

  var DOC = typeof document !== "undefined" ? document : null;
  var count = 0;
  var COL_W = 84, MIN_W = 36, MAX_W = 420;

  function elx(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    return e;
  }
  function parseSolution(lines) {   // ["B6: =SUM(B2:B5)", "A2: Milk"] -> {B6: "=SUM(B2:B5)", A2: "Milk"}
    var out = {};
    String(lines || "").split("\n").forEach(function (line) {
      var m = /^\s*([A-Za-z]{1,3}\d+)\s*:\s?(.*)$/.exec(line);
      if (m && normKey(m[1])) { out[normKey(m[1])] = m[2]; }
    });
    return out;
  }
  function normSheet(sheet) {
    sheet = sheet || {};
    var cells = {};
    Object.keys(sheet.cells || {}).forEach(function (k) { var n = normKey(k); if (n) { cells[n] = String(sheet.cells[k]); } });
    var maxC = sheet.cols || 5, maxR = sheet.rows || 8;
    Object.keys(cells).concat(sheet.target || []).forEach(function (k) { var r = parseRef(k); if (r) { maxC = Math.max(maxC, r.col); maxR = Math.max(maxR, r.row); } });
    var up = function (list) { return (list || []).map(normKey).filter(Boolean); };
    return { cells: cells, cols: Math.min(maxC, 26), rows: Math.min(maxR, 60), open: up(sheet.open), target: up(sheet.target),
             bold: up(sheet.bold), widths: sheet.widths || {}, lockAll: !!sheet.lock_all, fill: !!sheet.fill,
             fmt: startFmts(sheet), ribbon: !!sheet.ribbon, sort: !!sheet.sort, flt: startFilter(sheet),
             charts: !!sheet.charts, chart: startChart(sheet), cond: !!sheet.cond, cf: startCf(sheet),
             custom: !!sheet.custom, valid: !!sheet.valid, dv: startDv(sheet), page: !!sheet.page, pg: startPage(sheet),
             insdel: !!sheet.insdel, csv: sheet.csv ? String(sheet.csv) : "", names: !!sheet.names, named: startNames(sheet), other: startOther(sheet), adv: ADV() && Array.isArray(sheet.adv) ? sheet.adv : [] };
  }
  // The second sheet: "other": {name, tab, cells, cols, rows, bold, widths} -> { key, name, tab, file, cells, cols, rows, bold, widths }, or null
  function startOther(sheet) {
    var x = sheet && sheet.other;
    if (!x || !x.name) { return null; }
    var cells = {}, maxC = x.cols || 1, maxR = x.rows || 1;
    Object.keys(x.cells || {}).forEach(function (k) { var ref = parseRef(k); if (ref) { cells[refKey(ref.col, ref.row)] = String(x.cells[k]); maxC = Math.max(maxC, ref.col); maxR = Math.max(maxR, ref.row); } });
    return { key: String(x.name).toUpperCase(), name: String(x.name), tab: String(x.tab || "Sheet1"), file: /\.csv$|^\[/i.test(x.name), book: /^\[/.test(x.name), live: !!x.edit && !!ADV(), cells: cells,
             cols: Math.min(maxC, 26), rows: Math.min(maxR, 60), bold: x.bold || [], widths: x.widths || {} };
  }
  // The starting names of a sheet: "named": {"Sold": "B2:B9"} -> {Sold: "B2:B9"}
  function startNames(sheet) {
    var out = {}, two = sheet && sheet.other && sheet.other.edit && ADV() ? String(sheet.other.tab || "Sheet1") : "";   // two sheets: a name keeps its sheet, Prices!B2
    Object.keys((sheet && sheet.named) || {}).forEach(function (k) { if (FN() && isFormula(sheet.named[k])) { if (!nameProblem(k, out)) { out[k] = String(sheet.named[k]); } return; } var np = nameParts(String(sheet.named[k]).replace(/\$/g, "")), b = boxOf(np.box); if (b && !nameProblem(k, out)) { out[k] = (two ? (np.sheet || two) + "!" : "") + boxText(b); } });
    if (TBL() && sheet && sheet.tables) { TBL().start(sheet, out); }
    return out;
  }

  /* Builds a spreadsheet in mount. o: { sheet, edits (cells the learner changed, {key: raw}), task (true: Submit and Reset come
     from the task editor), onChange(edits), kit }. Returns an object to read and change the sheet. */
  function buildSheet(mount, o) {
    var n = ++count, cfg = normSheet(o.sheet), kit = o.kit || {};
    var cells = {};      // every cell's raw text, as now
    var fmts = {};       // every cell's formats, as now (see 4b); cfg.fmt holds the starting formats
    var flt = null;      // the filter, as now (see 4c), or null when there are no filter arrows; cfg.flt holds the starting filter
    var hidden = {}, off = {};     // the rows that do not show now (the same list twice): {row: "f" for the filter, "h" by hand or in a closed group}
    var chart = null;    // the chart, as now (see 4d), or null; cfg.chart holds the starting chart
    var cf = [];         // the conditional formatting rules, newest first (see 4e); cfg.cf holds the starting rules
    var dv = [];         // the data validation rules, newest first (see 4f); cfg.dv holds the starting rules
    var circled = false; // Circle Invalid Data is on
    var alerting = false;   // an error alert is open: the typing waits for its answer
    var pg = startPage(); // the page setup (see 4g); cfg.pg holds the starting setup
    var names = {};      // the names of cells and ranges, {Sold: "B2:B9"} (see 3b); cfg.named holds the starting names
    var undo = [];       // [[{key, before}, ...]] for Ctrl+Z: one group per action (a fill changes many cells at once)
    var sel = { col: 1, row: 1 };   // the active cell
    var ext = { col: 1, row: 1 };   // the other corner of the selected range (the same cell when one cell is selected)
    var clip = null;                // what Copy took: { c1, r1, w, h, raws: [[raw]] }
    var showF = false, editing = null;   // editing: { key, mode: "enter" | "edit", from: "cell" | "bar", before }
    var widths = {};
    function setWidths() { for (var c = 1; c <= cfg.cols; c++) { var L = numToCol(c); widths[L] = pg.w[L] || Number(cfg.widths[L]) || COL_W; } }
    setWidths();
    var coarse = !!kit.COARSE || (typeof window !== "undefined" && window.matchMedia && window.matchMedia("(pointer: coarse)").matches);

    var fileType = "csv";   // a "csv" sheet: "csv" until Save As .xlsx is clicked, then "xlsx"
    var adv = null;   // Excel Advanced: freeze panes, notes, protection and the second sheet (made just before the ribbon)
    function locked(key) { return given(key) || !!adv && adv.blocks(key); }
    function given(key) { if (cfg.insdel && !cfg.lockAll) { return false; } return Object.prototype.hasOwnProperty.call(cfg.cells, key) && cfg.open.indexOf(key) === -1 || cfg.lockAll; }
    function newUndo() { var u = []; if (adv) { u.push = function (g) { g.sheet = adv.active(); return Array.prototype.push.call(u, g); }; } return u; }   // each step knows its sheet
    // Excel Advanced: the grid shows another sheet. part: how that sheet started; s: how it is now
    function useSheet(part, s) {
      cfg.cells = part.cells; cfg.open = part.open; cfg.target = part.target; cfg.fmt = part.fmt; cfg.dv = part.dv; cfg.widths = part.widths;
      cells = s.cells; fmts = s.fmts; dv = s.dv;
      if (s.w) { widths = s.w; } else { widths = {}; setWidths(); }
    }
    function reset(edits) {
      if (adv) { adv.first(); }
      cells = {};
      Object.keys(cfg.cells).forEach(function (k) { cells[k] = cfg.cells[k]; });
      // On a sheet that can be sorted, a sort moves locked cells too, so their saved places come back (they still cannot be typed in). A new sheet name changes them too
      Object.keys(edits || {}).forEach(function (k) { var nk = normKey(k); if (nk && (!given(nk) || cfg.sort && !cfg.lockAll || adv && edits._adv)) { if (edits[k] === "") { delete cells[nk]; } else { cells[nk] = String(edits[k]); } } });
      fileType = edits && edits._file === "xlsx" ? "xlsx" : "csv";
      flt = edits && Object.prototype.hasOwnProperty.call(edits, "_flt") ? (edits._flt ? JSON.parse(JSON.stringify(edits._flt)) : null) : (cfg.flt ? JSON.parse(JSON.stringify(cfg.flt)) : null);
      chart = edits && Object.prototype.hasOwnProperty.call(edits, "_chart") ? normChart(edits._chart) : (cfg.chart ? Object.assign({}, cfg.chart) : null);
      cf = edits && Object.prototype.hasOwnProperty.call(edits, "_cf") ? normCf(edits._cf) : JSON.parse(JSON.stringify(cfg.cf));
      dv = edits && Object.prototype.hasOwnProperty.call(edits, "_dv") ? normDv(edits._dv) : JSON.parse(JSON.stringify(cfg.dv));
      circled = false;
      pg = copyPage(edits && edits._pg ? edits._pg : cfg.pg);
      setWidths();
      names = JSON.parse(JSON.stringify(edits && edits._names && typeof edits._names === "object" ? edits._names : cfg.named));
      fmts = JSON.parse(JSON.stringify(cfg.fmt));
      var ef = (edits && edits._fmt) || {};
      Object.keys(ef).forEach(function (k) { var nk = normKey(k); if (!nk) { return; } if (ef[k] && Object.keys(ef[k]).length) { fmts[nk] = Object.assign({}, ef[k]); } else { delete fmts[nk]; } });
      undo = newUndo();
      if (adv) { adv.load(edits || {}); }
    }
    function edits() { return adv ? adv.edits(edits1) : edits1(); }
    function edits1() {   // the cells that differ from the start
      var out = {};
      var keys = {};
      Object.keys(cells).concat(Object.keys(cfg.cells)).forEach(function (k) { keys[k] = 1; });
      Object.keys(keys).forEach(function (k) { var a = cells[k] || "", b = cfg.cells[k] || ""; if (a !== b) { out[k] = a; } });
      var fk = {}, fd = {}, any = false;   // formats that differ from the start are saved as "_fmt" (a whole cell's formats, {} for none)
      Object.keys(fmts).concat(Object.keys(cfg.fmt)).forEach(function (k) { fk[k] = 1; });
      Object.keys(fk).forEach(function (k) { if (JSON.stringify(fmts[k] || {}) !== JSON.stringify(cfg.fmt[k] || {})) { fd[k] = fmts[k] || {}; any = true; } });
      if (any) { out._fmt = fd; }
      if (JSON.stringify(cf) !== JSON.stringify(cfg.cf)) { out._cf = JSON.parse(JSON.stringify(cf)); }   // saved conditional formatting rules
      if (JSON.stringify(pg) !== JSON.stringify(cfg.pg)) { out._pg = copyPage(pg); }   // saved page setup, sizes and prints
      if (JSON.stringify(dv) !== JSON.stringify(cfg.dv)) { out._dv = JSON.parse(JSON.stringify(dv)); }   // saved data validation rules
      if (JSON.stringify(names) !== JSON.stringify(cfg.named)) { out._names = JSON.parse(JSON.stringify(names)); }   // saved names
      if (JSON.stringify(chart) !== JSON.stringify(cfg.chart)) { out._chart = chart ? Object.assign({}, chart) : null; }   // saved chart
      if (cfg.csv && fileType === "xlsx") { out._file = "xlsx"; }   // saved as an .xlsx workbook
      if (JSON.stringify(flt) !== JSON.stringify(cfg.flt)) { out._flt = flt ? JSON.parse(JSON.stringify(flt)) : null; }   // saved filter arrows and choices
      return out;
    }

    // --- The parts: Name Box and formula bar, the grid, buttons ---
    var root = elx("div", "xl" + (o.task ? " xl--task" : "") + (cfg.ribbon || cfg.sort || cfg.flt || cfg.charts || cfg.chart || cfg.cond || cfg.cf.length || cfg.valid || cfg.dv.length || cfg.insdel || cfg.names || cfg.csv || cfg.page || cfg.adv.length || Object.keys(cfg.fmt).length ? " xl--paper" : ""));
    var top = elx("div", "xl-bar");
    var nameBox = elx("input", "xl-namebox");
    nameBox.type = "text";
    nameBox.setAttribute("enterkeyhint", "go");
    nameBox.setAttribute("aria-label", "Name Box: the selected cell. Type a cell reference such as B3, or a range such as A1:D1, and press Enter to select it.");
    ["spellcheck", "autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { nameBox.setAttribute(a, a === "spellcheck" ? "false" : "off"); });
    var fx = elx("span", "xl-fx", "fx");
    fx.setAttribute("aria-hidden", "true");
    var bar = elx("input", "xl-formulabar");
    bar.type = "text";
    bar.id = "xl-bar-" + n;
    bar.setAttribute("aria-label", "Formula bar: what is in the selected cell. You can type here too.");
    ["spellcheck", "autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { bar.setAttribute(a, a === "spellcheck" ? "false" : "off"); });
    bar.setAttribute("enterkeyhint", "done");
    top.appendChild(nameBox);
    var nameList = null;   // the small arrow beside the Name Box that lists the names (Excel has one too), on a sheet that can name cells
    if (cfg.names) {
      nameBox.setAttribute("aria-label", "Name Box: the selected cell. Type a cell reference such as B3 or a range such as A1:D1 and press Enter to select it. Select cells and type a name such as Sold, then press Enter, to give them that name. Type a name that exists to select its cells.");
      nameList = elx("button", "xl-namelist", "\u25be");
      nameList.type = "button";
      nameList.title = "Names: choose a name to select its cells";
      nameList.setAttribute("aria-label", "Names: choose a name to select its cells");
      top.appendChild(nameList);
    }
    top.appendChild(fx);
    top.appendChild(bar);

    var scroll = elx("div", "xl-scroll");
    scroll.tabIndex = 0;
    scroll.setAttribute("role", "grid");
    scroll.setAttribute("aria-label", "Practice spreadsheet. Use the arrow keys to move. Type to fill a cell, then press Enter.");
    scroll.setAttribute("aria-describedby", "xl-help-" + n);
    var table = elx("table", "xl-grid");
    var colgroup = elx("colgroup");
    var cols = [elx("col", "xl-col-head")];
    colgroup.appendChild(cols[0]);
    var thead = elx("thead"), hr = elx("tr");
    hr.setAttribute("role", "row");
    var corner = elx("th", "xl-corner");
    corner.setAttribute("aria-hidden", "true");
    hr.appendChild(corner);
    var colHeads = {}, rowHeads = {}, tds = {};
    for (var ci = 1; ci <= cfg.cols; ci++) {
      var letter = numToCol(ci);
      var col = elx("col");
      col.setAttribute("data-col", letter);
      cols.push(col);
      colgroup.appendChild(col);
      var th = elx("th", "xl-colhead");
      th.setAttribute("role", "columnheader");
      th.appendChild(elx("span", null, letter));
      var grip = elx("span", "xl-grip");
      grip.setAttribute("data-col", letter);
      grip.setAttribute("aria-hidden", "true");
      grip.title = "Drag to change the width of column " + letter + ". Double-click to fit the widest entry.";
      th.appendChild(grip);
      colHeads[letter] = th;
      hr.appendChild(th);
    }
    thead.appendChild(hr);
    table.appendChild(colgroup);
    table.appendChild(thead);
    var tbody = elx("tbody");
    for (var r = 1; r <= cfg.rows; r++) {
      var tr = elx("tr");
      tr.setAttribute("role", "row");
      var rh = elx("th", "xl-rowhead", String(r));
      rh.setAttribute("role", "rowheader");
      rowHeads[r] = rh;
      tr.appendChild(rh);
      for (var cc = 1; cc <= cfg.cols; cc++) {
        var key = refKey(cc, r);
        var td = elx("td", "xl-cell");
        td.id = "xl-" + n + "-" + key;
        td.setAttribute("role", "gridcell");
        td.setAttribute("data-key", key);
        if (cfg.target.indexOf(key) !== -1) { td.classList.add("is-target"); }
        if (given(key)) { td.classList.add("is-given"); }
        td.appendChild(elx("span", "xl-v"));
        tds[key] = td;
        tr.appendChild(td);
      }
      tbody.appendChild(tr);
    }
    table.appendChild(tbody);
    scroll.appendChild(table);
    var cellIn = elx("input", "xl-cellinput");   // typing box laid over a cell while it is edited
    cellIn.type = "text";
    cellIn.hidden = true;
    ["spellcheck", "autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { cellIn.setAttribute(a, a === "spellcheck" ? "false" : "off"); });
    cellIn.setAttribute("enterkeyhint", "next");
    scroll.appendChild(cellIn);

    var tools = elx("div", "pc-toolbar xl-tools");
    var showBtn = elx("button", "quiz-button pdf-secondary xl-showf", "Show formulas");
    showBtn.type = "button";
    showBtn.setAttribute("aria-pressed", "false");
    showBtn.title = "Switch between results and formulas (Ctrl + ` in Excel)";
    tools.appendChild(showBtn);
    if (cfg.sort || cfg.charts || cfg.cond || cfg.valid || cfg.insdel || cfg.names || cfg.page || cfg.adv.length) {   // phones have no Ctrl + Z, and a wrong sort, chart, rule, insert, delete or name needs undoing
      var undoAll = elx("button", "quiz-button pdf-secondary xl-undo", "\u21b6 Undo");
      undoAll.type = "button";
      undoAll.title = "Undo the last change (Ctrl + Z)";
      undoAll.addEventListener("click", function () { doUndo(); });
      tools.appendChild(undoAll);
    }
    var fillBtns = {};
    if (cfg.fill) {   // buttons for copy and fill, for touch screens (a mouse can use the fill handle and shortcuts too)
      var fillbar = elx("div", "pc-toolbar xl-fillbar");
      [["copy", "Copy", "Copy the selected cells (Ctrl + C)"], ["paste", "Paste", "Paste into the selected cell (Ctrl + V)"],
       ["down", "Fill down ↓", "Copy the top cell down (Ctrl + D)"], ["right", "Fill right →", "Copy the left cell to the right (Ctrl + R)"]].forEach(function (b) {
        var btn = elx("button", "quiz-button pdf-secondary xl-fb-" + b[0], b[1]);
        btn.type = "button";
        btn.title = b[2];
        fillbar.appendChild(btn);
        fillBtns[b[0]] = btn;
      });
    }
    var spillLine = ARR() ? ARR().attach(scroll, tds, function () { paint(); }) : null, spillSh = null;   // the blue line around the answers of one formula
    var handle = elx("span", "xl-fill");   // the fill handle: the small square at the bottom-right corner of the selection
    handle.setAttribute("aria-hidden", "true");
    handle.title = "Fill handle: drag down or across to copy. Double-click to fill down to the end of the table.";
    scroll.appendChild(handle);
    var status = elx("p", "pc-status xl-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");
    var help = elx("p", "ce-keynote pc-keynote xl-keynote");
    help.id = "xl-help-" + n;
    help.textContent = coarse
      ? "Tap a cell to pick it. Tap it again, or use the formula bar, to type. Press Done or Enter to finish. In a formula, after ( or a sign such as +, tap a cell or drag across cells to put them in."
      : "Click a cell, type, then press Enter. F2 or a double-click edits a cell. Esc cancels. Delete clears a cell. Ctrl + Z undoes. Ctrl + ` shows formulas. Tab moves right: to leave the sheet, press Esc, then Tab. In a formula, after ( or a sign such as +, click a cell or drag across cells to put them in.";
    if (cfg.ribbon) {
      help.textContent += coarse ? " The buttons above the sheet format the selected cells. To select several cells, type a range such as A1:D1 in the Name Box and press Enter."
        : " The buttons above the sheet format the selected cells. Shift + arrows or a drag selects several cells. Ctrl + B is bold and Ctrl + I is italic.";
    }
    if (cfg.sort) {
      help.textContent += coarse ? " Sort & Filter: tap a cell in the table, then a button above the sheet. Tap a filter arrow (\u25be) in the header row to sort or filter by that column."
        : " Sort & Filter: click a cell in the table, then a button above the sheet. Ctrl + Shift + L adds or removes filter arrows, and Alt + \u2193 on a header opens its filter menu.";
    }
    if (cfg.charts) {
      help.textContent += coarse ? " Charts: select the data (type a range such as A1:B8 in the Name Box), then tap Column, Bar, Line or Pie above the sheet. Tap + on the chart to add titles and the legend."
        : " Charts: select the data (drag, or type a range such as A1:B8 in the Name Box), then click Column, Bar, Line or Pie above the sheet. Alt + F1 makes a quick column chart. Click + on the chart to add titles and the legend.";
    }
    if (cfg.cond) {
      help.textContent += (coarse ? " Conditional Formatting: select the cells (type a range such as C2:C7 in the Name Box), then tap Greater Than, Less Than or Equal To above the sheet."
        : " Conditional Formatting: select the cells (drag, or type a range such as C2:C7 in the Name Box), then click Greater Than, Less Than or Equal To above the sheet.")
        + " Type the value, pick the colours and click OK.";
    }
    if (cfg.valid) {
      help.textContent += " Data Validation: select the cells (" + (coarse ? "type a range such as C2:C7 in the Name Box" : "drag, or type a range such as C2:C7 in the Name Box") + "), then "
        + (coarse ? "tap" : "click") + " Data Validation above the sheet.";
    }
    if (cfg.dv.length || cfg.valid) {
      help.textContent += coarse ? " A cell with a list shows an arrow when you pick it. Tap the arrow to choose." : " A cell with a list shows an arrow when you pick it. Click the arrow, or press Alt + \u2193, to choose.";
    }
    if (cfg.insdel) {
      help.textContent += coarse ? " Cells: tap a cell, then Insert Row, Insert Column, Delete Row or Delete Column above the sheet. Undo brings the sheet back."
        : " Cells: click a cell, then Insert Row, Insert Column, Delete Row or Delete Column above the sheet. A new row goes above the selected cell and a new column to its left. Ctrl + Z undoes.";
    }
    if (cfg.names) {
      help.textContent += coarse ? " Names: select the cells, type a name in the Name Box and press Enter. Define Name, Name Manager and Undo are above the sheet."
        : " Names: select the cells, type a name with no spaces in the Name Box and press Enter. Typing a name that exists selects its cells. Define Name and Name Manager are above the sheet. Ctrl + Z undoes.";
    }
    if (cfg.page) {
      help.textContent += " Page setup: the buttons above the sheet set the column width and row height, hide rows and columns, and set up the page. Print Preview shows the pages. Nothing is sent to a real printer.";
    }
    if (cfg.csv) {
      help.textContent += " This sheet is a CSV file that has just been opened. Click Save As .xlsx above the sheet to save it as an Excel workbook.";
    }
    if (cfg.other && !cfg.other.live) {
      help.textContent += " " + cfg.other.name + " is " + (cfg.other.file ? "another open file" : "a second sheet") + ": use the tabs under the sheet to look at it. To use it in a formula, type up to the table part, "
        + (coarse ? "tap" : "click") + " its tab, then drag across the table.";
    }
    if (cfg.fill) {
      help.textContent += coarse ? " Use Copy and Paste, or Fill down and Fill right, to copy a formula."
        : " Shift + arrows or a drag selects cells. Ctrl + C copies, Ctrl + V pastes, Ctrl + D fills down, Ctrl + R fills right, or drag the small square at the corner of the selection.";
    }

    if (cfg.adv.length) {   // what js/excel-advanced.js may read and change here
      adv = ADV().attach({
        cfg: cfg, sheet: o.sheet, n: n, coarse: coarse, root: root, scroll: scroll, tds: tds, colHeads: colHeads, rowHeads: rowHeads, cellIn: cellIn, bar: bar, elx: elx,
        get: function () { return { cells: cells, fmts: fmts, dv: dv, cf: cf, names: names, w: widths, flt: flt }; }, hidden: function () { return hidden; },
        setNames: function (v) { names = v; }, setDv: function (v) { dv = v; }, setFlt: function (v) { flt = v; }, use: useSheet, given: given,
        sel: function () { return { col: sel.col, row: sel.row }; }, box: box, select: select, commit: commit, format: format, editing: function () { return editing; },
        pushUndo: function (g) { undo.push(g); if (undo.length > 100) { undo.shift(); } }, clearUndo: function () { undo = newUndo(); }, clearClip: function () { clip = null; }, clip: function () { return clip; },
        changed: function () { paint(); if (o.onChange) { o.onChange(edits()); } }, second: function () { return second; },
        paint: paint, markSel: markSel, say: say, setCf: setCf, styles: CF_STYLES, panel: function () { return panel; }, panelOpen: panelOpen, panelButtons: panelButtons, closePanel: closePanel, focusGrid: focusGrid
      });
      help.textContent += adv.help();
    }
    var ribbon = cfg.adv.length || cfg.ribbon || cfg.sort || cfg.charts || cfg.cond || cfg.valid || cfg.insdel || cfg.names || cfg.page ? makeRibbon() : null;
    // A "csv" sheet starts as a CSV file that has just been opened. Save As .xlsx makes it a workbook (File > Save As in Excel).
    var fileBar = null, fileName = null, fileNote = null, fileBtn = null;
    if (cfg.csv) {
      fileBar = elx("div", "xl-filebar");
      fileName = elx("span", "xl-filename");
      fileBtn = elx("button", "quiz-button pdf-secondary xl-saveas", "Save As .xlsx");
      fileBtn.type = "button";
      fileBtn.title = "File > Save As: choose Excel Workbook (*.xlsx) as the file type";
      fileNote = elx("span", "xl-filenote");
      fileNote.setAttribute("role", "status");
      fileBar.appendChild(fileName);
      fileBar.appendChild(fileBtn);
      fileBar.appendChild(fileNote);
      fileBtn.addEventListener("click", function () {
        if (fileType === "xlsx") { say("This file is already saved as " + xlsxName() + "."); return; }
        fileType = "xlsx";
        paintFile();
        if (o.onChange) { o.onChange(edits()); }
        say("Saved as " + xlsxName() + ". An .xlsx file keeps formulas and formatting.");
      });
      root.appendChild(fileBar);
    }
    function xlsxName() { return cfg.csv.replace(/\.csv$/i, "") + ".xlsx"; }
    function paintFile() {
      if (!fileBar) { return; }
      var x = fileType === "xlsx";
      fileName.textContent = x ? xlsxName() : cfg.csv;
      fileNote.textContent = x ? "Excel Workbook (.xlsx): formulas and formatting are kept when you save." : "CSV file: it keeps only the values. Formulas and formatting are lost when you save it as a CSV.";
      fileBar.classList.toggle("is-xlsx", x);
      fileBtn.disabled = x;
    }
    if (ribbon) { root.appendChild(ribbon.el); }
    var panel = elx("div", "xl-panel");   // the Sort box, the Sort Warning and a filter menu open here, between the formula bar and the grid
    panel.hidden = true;
    panel.setAttribute("role", "dialog");
    var preview = elx("div", "xl-preview");
    preview.hidden = true;
    preview.setAttribute("role", "region");
    preview.setAttribute("aria-label", "Print Preview");
    root.appendChild(top);
    root.appendChild(panel);
    root.appendChild(preview);
    root.appendChild(scroll);
    var second = cfg.other ? makeSecond() : null;
    if (adv) { adv.place(); }
    // The chart sits under the grid (in Excel it floats over the sheet). Its + button is Excel's Chart Elements button.
    var chartBox = null, chartEl = null, chartPlus = null;
    if (cfg.charts || cfg.chart) {
      chartBox = elx("div", "xl-chartbox");
      chartEl = elx("div", "xl-chart");
      chartEl.setAttribute("role", "img");
      chartBox.appendChild(chartEl);
      if (cfg.charts && !cfg.lockAll) {
        chartPlus = elx("button", "xl-chart-plus", "+");
        chartPlus.type = "button";
        chartPlus.title = "Chart Elements: add or remove the chart title, axis titles, legend and data labels";
        chartPlus.setAttribute("aria-label", chartPlus.title);
        chartPlus.addEventListener("click", function () { openChartElements(); });
        chartBox.appendChild(chartPlus);
      }
      root.appendChild(chartBox);
    }
    if (fillbar) { root.appendChild(fillbar); }
    root.appendChild(tools);
    root.appendChild(status);
    root.appendChild(help);
    help.hidden = !!o.noHelp;   // examples after the first on a page: the hint is already shown once
    mount.appendChild(root);

    function say(text, bad) { status.textContent = text || ""; status.classList.toggle("ce-bad", !!bad); }

    // --- Formatting: the mini ribbon (Home tab) and its shortcuts ---
    /* Applies op (see applyOp) to the selected cells as one action that Ctrl + Z can undo. what: words for the status line. */
    function format(op, what) {
      if (editing && !commit()) { return; }
      if (adv && adv.stops("format")) { return; }
      var b = box(), before = JSON.parse(JSON.stringify(fmts)), cleared = [];
      if (op.merge) {
        var m0 = mergeAt(fmts, selKey());
        if (b.c1 === b.c2 && b.r1 === b.r2) {
          if (!m0) { say("Select two or more cells next to each other first, such as A1:D1, then click Merge & Centre.", true); return; }
          op = { unmerge: true }; what = "unmerged";
          b = m0.box;
        } else {
          var rest = boxKeys(b).slice(1);
          var given = rest.filter(function (k) { return locked(k) && (cells[k] || "") !== ""; });
          if (given.length) { say("Merging keeps only the top-left cell's value, and " + given[0] + " is part of the task, so these cells cannot be merged.", true); return; }
          cleared = rest.filter(function (k) { return (cells[k] || "") !== ""; });
        }
      }
      if (op.dp) { op.from = shownDecimals(makeSheet(cells, names, cfg.other, off).value(selKey()), fmts[selKey()], cells[selKey()] || ""); op.cells = cells; }
      applyOp(fmts, b, op);
      var group = [], all = {};
      Object.keys(before).concat(Object.keys(fmts)).forEach(function (k) { all[k] = 1; });
      Object.keys(all).forEach(function (k) { if (JSON.stringify(before[k] || null) !== JSON.stringify(fmts[k] || null)) { group.push({ fkey: k, fbefore: before[k] || null }); } });
      cleared.forEach(function (k) { group.push({ key: k, before: cells[k] }); delete cells[k]; });
      if (op.merge || op.unmerge) { select(b.c1, b.r1, true); if (op.merge) { ext.col = b.c1; ext.row = b.r1; } }
      if (!group.length) { markSel(); say(boxText(b) + ": already " + what + "."); return; }
      undo.push(group);
      if (undo.length > 100) { undo.shift(); }
      paint();
      if (o.onChange) { o.onChange(edits()); }
      say(boxText(b) + ": " + what + "." + (cleared.length ? " Merging keeps only the top-left value, so " + cleared.join(", ") + (cleared.length > 1 ? " were" : " was") + " cleared." : ""));
    }
    function toggle(prop, word) { var on = !(fmts[selKey()] || {})[prop]; format({ set: prop, value: on }, word + (on ? " on" : " off")); }
    function makeRibbon() {
      var el = elx("div", "xl-ribbon"), ctl = {};
      el.setAttribute("role", "toolbar");
      el.setAttribute("aria-label", cfg.adv.length ? "Excel buttons for this sheet." : cfg.ribbon ? "Home tab. These buttons format the selected cells." : cfg.cond ? "Home tab, Conditional Formatting. These buttons colour the cells that meet a rule." : cfg.charts ? "Insert tab and Chart Design tab. These buttons make and change a chart." : cfg.insdel ? "Home tab, Cells group. These buttons insert and delete a row or column." : cfg.names ? "Formulas tab, Defined Names group. These buttons name cells and list the names." : "Data tab. These buttons sort and filter the table.");
      function group(name) {
        var g = elx("div", "xl-rgroup"), row = elx("div", "xl-rrow");
        g.setAttribute("role", "group");
        g.setAttribute("aria-label", name);
        g.appendChild(row);
        g.appendChild(elx("span", "xl-rlabel", name));
        el.appendChild(g);
        return row;
      }
      function btn(row, cls, html, title, fn, pressed) {
        var b = elx("button", "xl-rb " + cls);
        b.type = "button";
        b.innerHTML = html;
        b.title = title;
        if (!/[a-z]{3}/i.test(b.textContent)) { b.setAttribute("aria-label", title); }
        if (pressed) { b.setAttribute("aria-pressed", "false"); }
        b.addEventListener("click", function () { fn(); });
        row.appendChild(b);
        return b;
      }
      function pick(row, cls, label, options, fn, swatch) {
        var wrap = elx("label", "xl-rselwrap " + cls), s = elx("select", "xl-rsel");
        wrap.appendChild(elx("span", "visually-hidden", label));
        if (swatch) { wrap.appendChild(swatch); }
        options.forEach(function (o2) { var op = elx("option", null, o2[1]); op.value = o2[0]; s.appendChild(op); });
        s.title = label;
        s.addEventListener("change", function () { fn(s.value); (cfg.ribbon ? refresh : refreshData)(); });
        wrap.appendChild(s);
        row.appendChild(wrap);
        return s;
      }
      if (cfg.insdel) {   // Excel's Home tab > Cells group: Insert and Delete (the whole row or column of the selected cell)
        var cg = group("Cells");
        ctl.insrow = btn(cg, "xl-rb-ins", "Insert Row", "Insert Row: add a blank row above the selected cell. The rows below move down.", function () { doInsDel("row", "ins"); });
        ctl.inscol = btn(cg, "xl-rb-ins", "Insert Column", "Insert Column: add a blank column to the left of the selected cell. The columns on the right move over.", function () { doInsDel("col", "ins"); });
        ctl.delrow = btn(cg, "xl-rb-del", "Delete Row", "Delete Row: remove the whole row of the selected cell. The rows below move up.", function () { doInsDel("row", "del"); });
        ctl.delcol = btn(cg, "xl-rb-del", "Delete Column", "Delete Column: remove the whole column of the selected cell. The columns on the right move left.", function () { doInsDel("col", "del"); });
      }
      if (cfg.names) {   // Excel's Formulas tab > Defined Names group: Define Name and Name Manager
        var dn = group("Defined Names");
        ctl.defname = btn(dn, "xl-rb-defname", "Define Name", "Define Name: give the selected cells a name, such as Sold", function () { openDefineName(); });
        ctl.nameman = btn(dn, "xl-rb-nameman", "Name Manager", "Name Manager: see every name and what it refers to, and delete a name", function () { openNameManager(); });
      }
      if (cfg.sort) {   // Excel's Data tab > Sort & Filter group
        var sf = group("Sort & Filter");
        ctl.az = btn(sf, "xl-rb-az", '<span aria-hidden="true">A\u2192Z</span>', "Sort A to Z (numbers smallest to largest, dates oldest to newest)", function () { doSort(false); });
        ctl.za = btn(sf, "xl-rb-za", '<span aria-hidden="true">Z\u2192A</span>', "Sort Z to A (numbers largest to smallest, dates newest to oldest)", function () { doSort(true); });
        ctl.sortbox = btn(sf, "xl-rb-sort", "Sort", "Sort: open the Sort box to choose the column, the order and whether there is a header row", function () { openSortBox(); });
        ctl.filter = btn(sf, "xl-rb-filter", FUNNEL + "Filter", "Filter: add or remove the filter arrows on the header row (Ctrl + Shift + L)", function () { toggleFilter(); }, true);
        ctl.clear = btn(sf, "xl-rb-clear", "Clear", "Clear: show every row again (the filter arrows stay)", function () { clearFilter(null); });
      }
      if (cfg.valid) {   // Excel's Data tab > Data Tools group > Data Validation
        var dt = group("Data Tools");
        ctl.dv = btn(dt, "xl-rb-dv", "Data Validation", "Data Validation: set a rule for what can be typed in the selected cells", function () { openDvBox(); });
        ctl.circle = btn(dt, "xl-rb-circle", "Circle Invalid Data", "Circle Invalid Data: put a red ring round data that breaks a rule. Click again to clear the rings.", function () { toggleCircles(); }, true);
      }
      if (cfg.charts) {   // Excel's Insert tab > Charts group, and the Chart Design tab
        var chg = group("Charts");
        CHART_TYPES.forEach(function (t) {
          var word = t.charAt(0).toUpperCase() + t.slice(1);
          ctl["ch-" + t] = btn(chg, "xl-rb-ch xl-rb-" + t, CHART_ICONS[t] + '<span>' + word + "</span>", "Insert a " + t + " chart of the selected data" + (t === "column" ? " (Alt + F1)" : ""), function () { insertChart(t); });
        });
        var cd = group("Chart Design");
        ctl.cel = btn(cd, "xl-rb-cel", "+ Elements", "Add Chart Element: the chart title, axis titles, legend and data labels", function () { openChartElements(); });
        ctl.ctype = pick(cd, "xl-rs-ctype", "Change Chart Type", [["", "Chart type…"]].concat(CHART_TYPES.map(function (t) { return [t, t.charAt(0).toUpperCase() + t.slice(1)]; })), function (v) { if (v) { retypeChart(v); } });
        ctl.cdel = btn(cd, "xl-rb-cdel", "Delete", "Delete the chart", function () { deleteChart(); });
      }
      if (cfg.page) {
        var rc = group("Rows & Columns");
        ctl.cwidth = btn(rc, "xl-rb-pg", "Column Width", "Column Width: type a width for the selected columns", function () { openSizeBox("col"); });
        ctl.rheight = btn(rc, "xl-rb-pg", "Row Height", "Row Height: type a height for the selected rows", function () { openSizeBox("row"); });
        btn(rc, "xl-rb-pg", "Hide Column", "Hide the selected columns", function () { hide("col"); });
        btn(rc, "xl-rb-pg", "Hide Row", "Hide the selected rows", function () { hide("row"); });
        ctl.unhide = btn(rc, "xl-rb-pg", "Unhide All", "Unhide every hidden row and column", function () { pageChange(function () { pg.hc = []; pg.hr = []; }, "Every row and column is showing again."); });
        var pl = group("Page Layout");
        ctl.orient = pick(pl, "xl-rs-pg", "Orientation", [["portrait", "Portrait"], ["landscape", "Landscape"]], function (v) { pageChange(function () { pg.o = v; }, "Orientation: " + v + "."); });
        ctl.wide = pick(pl, "xl-rs-pg", "Width (Scale to Fit)", [["0", "Width: Automatic"], ["1", "Width: 1 page"]], function (v) { pageChange(function () { pg.wide = Number(v); }, v === "1" ? "Fit to 1 page wide." : "Width: Automatic."); });
        ctl.tall = pick(pl, "xl-rs-pg", "Height (Scale to Fit)", [["0", "Height: Automatic"], ["1", "Height: 1 page"]], function (v) { pageChange(function () { pg.tall = Number(v); }, v === "1" ? "Fit to 1 page tall." : "Height: Automatic."); });
        ctl.pgrid = btn(pl, "xl-rb-pg", "Print Gridlines", "Sheet Options > Gridlines > Print", function () { pageChange(function () { pg.grid = !pg.grid; }, "Print gridlines " + (pg.grid ? "off." : "on.")); }, true);
        ctl.phead = btn(pl, "xl-rb-pg", "Print Headings", "Sheet Options > Headings > Print", function () { pageChange(function () { pg.head = !pg.head; }, "Print headings " + (pg.head ? "off." : "on.")); }, true);
        btn(pl, "xl-rb-pg", "Header &amp; Footer", "Type a header and a footer", function () { openHeaderBox(); });
        btn(pl, "xl-rb-pg", "Set Print Area", "Print only the selected cells", function () { var a = boxText(box()); pageChange(function () { pg.area = a; }, "Print area set to " + a + "."); });
        ctl.noarea = btn(pl, "xl-rb-pg", "Clear Print Area", "Print the whole sheet again", function () { pageChange(function () { pg.area = ""; }, "Print area cleared."); });
        var pr = group("Print");
        btn(pr, "xl-rb-pg xl-rb-preview", "Print Preview", "Print Preview (Ctrl + P)", function () { openPreview(); });
      }
      if (cfg.cond) {   // Excel's Home tab > Styles group > Conditional Formatting > Highlight Cells Rules, and Clear Rules
        var cfg2 = group("Conditional Formatting");
        ["gt", "lt", "eq"].forEach(function (op) {
          ctl["cf-" + op] = btn(cfg2, "xl-rb-cf xl-rb-cf-" + op, '<span class="xl-cf-sym" aria-hidden="true">' + { gt: "&gt;", lt: "&lt;", eq: "=" }[op] + "</span><span>" + CF_OPS[op][0] + "\u2026</span>",
            "Highlight Cells Rules > " + CF_OPS[op][0] + ": colour the selected cells that are " + CF_OPS[op][1] + " a value", function () { openCfBox(op); });
        });
        if (cfg.adv.indexOf("rules") !== -1) {   // Excel Advanced, Section 4
          btn(cfg2, "xl-rb-cf xl-rb-cf-new", "New Rule\u2026", "New Rule > Use a formula to determine which cells to format", function () { openRuleBox(); });
        }
        ctl.cfclear = pick(cfg2, "xl-rs-cfclear", "Clear Rules", [["", "Clear Rules\u2026"], ["sel", "From Selected Cells"], ["all", "From Entire Sheet"]], function (v) { if (v) { clearCf(v === "all"); } });
      }
      if (adv) { adv.ribbon(group, btn, pick); }
      function refreshData() {
        if (adv) { adv.refresh(); }
        if (ctl.orient) {
          ctl.orient.value = pg.o; ctl.wide.value = String(pg.wide); ctl.tall.value = String(pg.tall);
          ctl.pgrid.setAttribute("aria-pressed", pg.grid ? "true" : "false"); ctl.phead.setAttribute("aria-pressed", pg.head ? "true" : "false");
          ctl.noarea.disabled = !pg.area; ctl.unhide.disabled = !pg.hc.length && !pg.hr.length;
        }
        if (ctl.circle) { ctl.circle.setAttribute("aria-pressed", circled ? "true" : "false"); }
        if (ctl.cfclear) { ctl.cfclear.value = ""; ctl.cfclear.disabled = !cf.length; }
        if (ctl.filter) { ctl.filter.setAttribute("aria-pressed", flt ? "true" : "false"); ctl.clear.disabled = !flt || !Object.keys(flt.crit).length; }
        if (ctl.ctype) { ctl.ctype.value = chart ? chart.type : ""; ctl.ctype.disabled = ctl.cel.disabled = ctl.cdel.disabled = !chart; }
      }
      if (!cfg.ribbon) {
        return { el: el, refresh: refreshData };
      }
      var font = group("Font");
      ctl.b = btn(font, "xl-rb-b", "<b>B</b>", "Bold (Ctrl + B)", function () { toggle("b", "bold"); }, true);
      ctl.i = btn(font, "xl-rb-i", "<i>I</i>", "Italic (Ctrl + I)", function () { toggle("i", "italic"); }, true);
      ctl.sz = pick(font, "xl-rs-size", "Font size", SIZES.map(function (z) { return [String(z), String(z)]; }), function (v) {
        format({ set: "sz", value: Number(v) === 11 ? null : Number(v) }, "font size " + v);
      });
      ctl.fcSw = elx("span", "xl-swatch xl-swatch-fc", "A");
      ctl.fc = pick(font, "xl-rs-fc", "Font colour", COLOURS.filter(function (c) { return c[2]; }).map(function (c) { return [c[1], c[0]]; }), function (v) {
        format({ set: "fc", value: v || null }, "font colour " + (colourName(v) || "Automatic"));
      }, ctl.fcSw);
      ctl.bgSw = elx("span", "xl-swatch xl-swatch-bg");
      ctl.bg = pick(font, "xl-rs-bg", "Fill colour", COLOURS.filter(function (c) { return c[3]; }).map(function (c) { return [c[1], c[0]]; }), function (v) {
        format({ set: "bg", value: v || null }, v ? "fill colour " + colourName(v) : "no fill");
      }, ctl.bgSw);
      ctl.bd = pick(font, "xl-rs-bd", "Borders", [["", "Borders"], ["all", "All borders"], ["outside", "Outside borders"], ["bottom", "Bottom border"], ["none", "No border"]], function (v) {
        if (v) { format({ border: v }, { all: "all borders", outside: "outside borders", bottom: "bottom border", none: "no border" }[v]); }
      });
      var al = group("Alignment");
      ["left", "center", "right"].forEach(function (a) {
        var word = a === "center" ? "Centre" : "Align " + a;
        ctl["al-" + a] = btn(al, "xl-rb-al", ICON[a], word, function () {
          var on = (fmts[selKey()] || {}).al !== a;
          format({ set: "al", value: on ? a : null }, on ? (a === "center" ? "centred" : "aligned " + a) : "alignment back to normal");
        }, true);
      });
      ctl.wr = btn(al, "xl-rb-wrap", "Wrap text", "Wrap text: show long text on more than one line in the cell", function () { toggle("wr", "wrap text"); }, true);
      ctl.mg = btn(al, "xl-rb-merge", "Merge &amp; Centre", "Merge & Centre: join the selected cells into one and centre what is in it", function () { format({ merge: true }, "merged and centred"); }, true);
      var num = group("Number");
      var nfList = cfg.page ? NUMFMTS.concat([["mop", "Currency (MOP$)"]]) : NUMFMTS;
      ctl.nf = pick(num, "xl-rs-nf", "Number format", nfList, function (v) { format(v === "mop" ? { set: "mop" } : { set: "nf", value: v }, nfList.filter(function (x) { return x[0] === v; })[0][1] + " format"); });
      btn(num, "xl-rb-pct", "%", "Percent Style (Ctrl + Shift + %)", function () { format({ set: "nf", value: "percent" }, "Percentage format"); });
      btn(num, "xl-rb-dec", '<span aria-hidden="true">.0</span><span class="xl-rb-arrow" aria-hidden="true">+</span>', "Increase Decimal: show one more decimal place", function () { format({ dp: 1 }, "one more decimal place"); });
      btn(num, "xl-rb-dec", '<span aria-hidden="true">.0</span><span class="xl-rb-arrow" aria-hidden="true">−</span>', "Decrease Decimal: show one fewer decimal place", function () { format({ dp: -1 }, "one fewer decimal place"); });
      function refresh() {
        var k = selKey(), f = fmts[k] || {};
        var press = function (b, on) { b.setAttribute("aria-pressed", on ? "true" : "false"); };
        press(ctl.b, f.b); press(ctl.i, f.i); press(ctl.wr, f.wr);
        ["left", "center", "right"].forEach(function (a) { press(ctl["al-" + a], f.al === a); });
        var m = mergeAt(fmts, k);
        press(ctl.mg, !!m);
        ctl.sz.value = String(f.sz || 11);
        ctl.fc.value = f.fc || "";
        ctl.bg.value = f.bg || "";
        ctl.bd.value = "";
        if (effFmt(f, cells[k] || "").nf === "custom" && !ctl.nf.querySelector('[value="custom"]')) { var cu = elx("option", null, "Custom"); cu.value = "custom"; cu.disabled = true; ctl.nf.appendChild(cu); }   // a typed time
        ctl.nf.value = effFmt(f, cells[k] || "").sym === "MOP$" ? "mop" : effFmt(f, cells[k] || "").nf;
        ctl.fcSw.style.borderBottomColor = f.fc || "#000";
        ctl.bgSw.style.backgroundColor = f.bg || "transparent";
        refreshData();
      }
      return { el: el, refresh: refresh };
    }
    function todayText() { var d = new Date(), dd = d.getDate(), mm = d.getMonth() + 1; return (dd < 10 ? "0" : "") + dd + "/" + (mm < 10 ? "0" : "") + mm + "/" + d.getFullYear(); }
    // Ctrl + B, Ctrl + I, Ctrl + Shift + $ % # ! ~ & _ (as in Excel). Returns true if the key was used.
    function formatKey(e) {
      var k = e.key, code = e.code, sh = e.shiftKey;
      if (!sh && (k === "b" || k === "B")) { toggle("b", "bold"); return true; }
      if (!sh && (k === "i" || k === "I")) { toggle("i", "italic"); return true; }
      if (!sh) { return false; }
      var by = function (ch, c2) { return k === ch || code === c2; };
      if (by("$", "Digit4")) { format({ set: "nf", value: "currency" }, "Currency format"); return true; }
      if (by("%", "Digit5")) { format({ set: "nf", value: "percent" }, "Percentage format"); return true; }
      if (by("#", "Digit3")) { format({ set: "nf", value: "shortdate" }, "Short date format"); return true; }
      if (by("!", "Digit1")) { format({ set: "nf", value: "number" }, "Number format"); return true; }
      if (by("~", "Backquote")) { format({ set: "nf", value: "general" }, "General format"); return true; }
      if (by("&", "Digit7")) { format({ border: "outside" }, "outside borders"); return true; }
      if (by("_", "Minus")) { format({ border: "none" }, "no border"); return true; }
      return false;
    }

    // --- Charts (Insert tab > Charts, Chart Design > Add Chart Element and Change Chart Type; see 4d) ---
    function setChart(nc, msg) {
      if (JSON.stringify(nc) === JSON.stringify(chart)) { say("Nothing changed."); return; }
      undo.push([{ chart: true, before: chart ? Object.assign({}, chart) : null }]);
      if (undo.length > 100) { undo.shift(); }
      chart = nc;
      paint();
      if (o.onChange) { o.onChange(edits()); }
      say(msg);
    }
    function chartLocked() { if (cfg.lockAll) { say("This sheet is a solution to look at. Try the chart in the practice sheet."); return true; } return false; }
    function insertChart(type) {
      if (chartLocked() || editing && !commit()) { return; }
      closePanel(false);
      var b = box(), reg = b.c1 === b.c2 && b.r1 === b.r2 ? regionHere() : b;
      if (reg.c1 === reg.c2 && reg.r1 === reg.r2) { say("Select the data for the chart first, such as A1:B8, or click one cell inside a table.", true); return; }
      var d = chartData(cells, fmts, boxText(reg));
      if (!d.nums) { say(boxText(reg) + " has no numbers to draw. A chart needs numbers.", true); return; }
      var nc = chartFrom(cells, fmts, boxText(reg), type);
      var words = "Inserted a " + type + " chart of " + nc.range + "."
        + (type === "pie" && d.series.length > 1 ? " A pie chart shows one series only, so it shows “" + d.series[0].name + "”." : "")
        + (b.c1 === b.c2 && b.r1 === b.r2 ? " Excel used the whole table round " + selKey() + "." : "")
        + (chart ? " It took the place of the old chart (this sheet holds one chart)." : "");
      setChart(nc, words);
    }
    function retypeChart(type) {
      if (chartLocked() || !chart) { return; }
      if (type === chart.type) { say("It is already a " + type + " chart."); return; }
      var had = chart.x || chart.y;
      setChart(chartRetype(chart, type, cells, fmts), "Changed to a " + type + " chart. The data stayed the same." + (type === "pie" && had ? " A pie chart has no axes, so the axis titles were removed." : ""));
    }
    function deleteChart() {
      if (chartLocked() || !chart) { return; }
      closePanel(false);
      setChart(null, "Chart deleted. " + (coarse ? "Undo" : "Ctrl + Z") + " brings it back.");
    }
    // Chart Elements (the + button): a tick box for each element, and a box to type each title
    function openChartElements() {
      if (chartLocked()) { return; }
      if (!chart) { say("Insert a chart first: select the data, then click Column, Bar, Line or Pie.", true); return; }
      if (editing && !commit()) { return; }
      panelOpen("Chart Elements");
      var pie = chart.type === "pie", rows = {};
      function item(key, label, text, on, off) {
        var lab = elx("label", "xl-panel-choice"), cb = elx("input");
        cb.type = "checkbox"; cb.checked = on; cb.disabled = !!off; cb.className = "xl-ce-" + key;
        lab.appendChild(cb); lab.appendChild(DOC.createTextNode(" " + label));
        var line = elx("div", "xl-ce-row");
        line.appendChild(lab);
        var inp = null;
        if (text !== undefined) {
          inp = elx("input", "xl-ce-text xl-ce-text-" + key);
          inp.type = "text"; inp.value = text || ""; inp.disabled = !!off;
          inp.setAttribute("aria-label", label + " text");
          inp.addEventListener("input", function () { cb.checked = inp.value.trim() !== ""; });
          inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } });
          line.appendChild(inp);
        }
        panel.appendChild(line);
        rows[key] = { cb: cb, inp: inp };
      }
      item("title", "Chart Title", chart.title, !!chart.title);
      item("x", "Horizontal axis title", chart.x, !!chart.x, pie);
      item("y", "Vertical axis title", chart.y, !!chart.y, pie);
      if (pie) { panel.appendChild(elx("p", "xl-ce-note", "A pie chart has no axes, so it has no axis titles.")); }
      item("legend", "Legend", undefined, chart.legend);
      item("labels", "Data Labels", undefined, chart.labels);
      function ok() {
        var nc = Object.assign({}, chart), place = { title: "Chart Title", x: "Axis Title", y: "Axis Title" };
        ["title", "x", "y"].forEach(function (k) { nc[k] = rows[k].cb.checked && !rows[k].cb.disabled ? (rows[k].inp.value.trim() || place[k]) : null; });
        nc.legend = rows.legend.cb.checked;
        nc.labels = rows.labels.cb.checked;
        closePanel();
        var parts = [];
        parts.push(nc.title ? "title “" + nc.title + "”" : "no title");
        if (!pie) { parts.push(nc.x ? "horizontal axis title “" + nc.x + "”" : "no horizontal axis title"); parts.push(nc.y ? "vertical axis title “" + nc.y + "”" : "no vertical axis title"); }
        parts.push(nc.legend ? "legend on" : "legend off");
        if (nc.labels) { parts.push("data labels on"); }
        setChart(nc, "Chart updated: " + parts.join(", ") + ".");
      }
      panelButtons("OK", ok);
      (rows.title.inp).focus();
      say("Chart Elements: tick an element to add it, untick it to remove it, and type the titles. Then click OK.");
    }
    function paintChart() {
      if (!chartBox) { return; }
      chartBox.classList.toggle("is-empty", !chart);
      if (chartPlus) { chartPlus.hidden = !chart; }
      if (!chart) {
        chartEl.innerHTML = '<p class="xl-chart-empty">No chart yet. Select the data, then choose <strong>Column</strong>, <strong>Bar</strong>, <strong>Line</strong> or <strong>Pie</strong> above the sheet.</p>';
        chartEl.setAttribute("aria-label", "No chart yet");
        return;
      }
      var d = chartData(cells, fmts, chart.range);
      chartEl.innerHTML = chartSvg(chart, d);
      chartEl.setAttribute("aria-label", chartWords(chart, d));
    }
    if (chartEl && cfg.charts) { chartEl.addEventListener("click", function () { if (chart) { openChartElements(); } }); }

    // --- Conditional formatting (Home > Conditional Formatting > Highlight Cells Rules, and Clear Rules; see 4e) ---
    function setCf(list, msg) {
      undo.push([{ cf: true, before: JSON.parse(JSON.stringify(cf)) }]);
      if (undo.length > 100) { undo.shift(); }
      cf = list;
      paint();
      if (o.onChange) { o.onChange(edits()); }
      say(msg);
    }
    function cfLocked() { if (cfg.lockAll) { say("This sheet is a solution to look at. Try the rule in the practice sheet."); return true; } return false; }
    // The Greater Than, Less Than or Equal To box: "Format cells that are GREATER THAN: [value] with [colours]"
    function openCfBox(op) {
      if (cfLocked() || editing && !commit()) { return; }
      var b = box(), where = boxText(b);
      panelOpen(CF_OPS[op][0], "xl-cfbox");
      var lead = elx("label", "xl-cf-lead", "Format cells that are " + CF_OPS[op][1].toUpperCase() + ":");
      var inp = elx("input", "xl-cf-value");
      inp.type = "text";
      inp.id = "xl-cfv-" + n;
      lead.setAttribute("for", inp.id);
      inp.setAttribute("autocomplete", "off");
      inp.setAttribute("enterkeyhint", "done");
      panel.appendChild(lead);
      var row = elx("div", "xl-cf-row");
      row.appendChild(inp);
      var wl = elx("label", "xl-cf-with"), s = elx("select", "xl-rsel xl-cf-style");
      wl.appendChild(DOC.createTextNode("with "));
      Object.keys(CF_STYLES).forEach(function (k) { var opt = elx("option", null, CF_STYLES[k][0]); opt.value = k; s.appendChild(opt); });
      wl.appendChild(s);
      row.appendChild(wl);
      panel.appendChild(row);
      panel.appendChild(elx("p", "xl-ce-note", "Applies to " + where + ". Type a number, such as 5, or a word, such as Reorder."));
      function ok() {
        var t = inp.value.trim();
        if (t === "") { say("Type a value in the box first, such as 5.", true); inp.focus(); return; }
        if (t.charAt(0) === "=") { say("Type a number or a word in the box. This page does not take a formula or a cell reference there.", true); inp.focus(); return; }
        var rule = { range: where, op: op, v: cfCrit(t), style: s.value }, sh = makeSheet(cells, names, cfg.other, off), hits = 0;
        boxKeys(b).forEach(function (k) { if (cfMeets(rule, sh, cells, k)) { hits++; } });
        closePanel();
        setCf([rule].concat(cf), "New rule on " + where + ": " + cfWords(rule) + ". " + (hits === 1 ? "1 cell meets" : hits + " cells meet") + " the rule now.");
      }
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } });
      panelButtons("OK", ok);
      inp.focus();
      say(CF_OPS[op][0] + ": type the value, pick the colours, then click OK. The rule colours " + where + ".");
    }
    // New Rule > Use a formula to determine which cells to format (Excel Advanced, Section 4)
    function openRuleBox() {
      if (cfLocked() || editing && !commit()) { return; }
      var b = box(), where = boxText(b), top = refKey(b.c1, b.r1);
      panelOpen("New Formatting Rule: use a formula", "xl-cfbox xl-rulebox");
      var lead = elx("label", "xl-cf-lead", "Format values where this formula is true:"), inp = elx("input", "xl-cf-value xl-rule-f");
      inp.type = "text"; inp.id = "xl-cfr-" + n; lead.setAttribute("for", inp.id);
      ["autocomplete", "autocorrect", "autocapitalize"].forEach(function (x) { inp.setAttribute(x, "off"); });
      inp.setAttribute("spellcheck", "false"); inp.setAttribute("enterkeyhint", "done");
      panel.appendChild(lead);
      panel.appendChild(inp);
      var row = elx("div", "xl-cf-row"), wl = elx("label", "xl-cf-with"), s = elx("select", "xl-rsel xl-cf-style");
      wl.appendChild(DOC.createTextNode("Format: "));
      Object.keys(CF_STYLES).forEach(function (k) { var opt = elx("option", null, CF_STYLES[k][0]); opt.value = k; s.appendChild(opt); });
      wl.appendChild(s);
      row.appendChild(wl);
      panel.appendChild(row);
      panel.appendChild(elx("p", "xl-ce-note", "Applies to " + where + ". Write the formula for the top-left cell, " + top + "."));
      function ok() {
        var t = inp.value.trim().replace(/[\u201c\u201d]/g, '"');   // some phones type curly quotes
        if (t.charAt(0) !== "=" || t.length < 2) { say("Start the rule with =, such as =" + top + ">10.", true); inp.focus(); return; }
        var bad = syntaxProblem(t);
        if (bad) { say(bad, true); inp.focus(); return; }
        var rule = { range: where, op: "formula", v: t, style: s.value }, sh = makeSheet(cells, names, cfg.other, off), hits = 0;
        boxKeys(b).forEach(function (k) { if (cfMeets(rule, sh, cells, k)) { hits++; } });
        closePanel();
        setCf([rule].concat(cf), "New rule on " + where + ": " + cfWords(rule) + ". It colours " + (hits === 1 ? "1 cell" : hits + " cells") + " now.");
      }
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } });
      panelButtons("OK", ok);
      inp.focus();
      say("New rule for " + where + ": type a formula for " + top + ", pick the colours, then click OK.");
    }
    function clearCf(all) {
      if (cfLocked()) { return; }
      closePanel(false);
      if (!cf.length) { say("There are no rules on this sheet."); return; }
      var b = box(), left = all ? [] : cf.filter(function (r) { return !boxesMeet(boxOf(r.range), b); });
      if (left.length === cf.length) { say("There are no rules on the selected cells, " + boxText(b) + ". Select the cells the rule is on, or clear the entire sheet.", true); return; }
      var gone = cf.length - left.length;
      setCf(left, "Cleared " + (gone === 1 ? "1 rule" : gone + " rules") + (all ? " from the entire sheet." : " from " + boxText(b) + ".") + " " + (coarse ? "Undo" : "Ctrl + Z") + " brings " + (gone === 1 ? "it" : "them") + " back.");
    }

    // --- Named cells and ranges: the Name Box, Formulas > Define Name and the Name Manager (see 3b) ---
    function namesLocked() { if (cfg.lockAll) { say("This sheet is a solution to look at. Try the names in the practice sheet."); return true; } return false; }
    function setNames(next, msg, bad) {
      undo.push([{ names: true, before: JSON.parse(JSON.stringify(names)) }]);
      if (undo.length > 100) { undo.shift(); }
      names = next;
      paint();
      markSel();
      if (o.onChange) { o.onChange(edits()); }
      say(msg, bad);
    }
    // Names text (typed in the Name Box or in the Define Name box) for the cells in b. Returns true when the name was made.
    function defineName(text, b, on) {   // on: "Prices!" when the cells are on the other sheet (Excel Advanced)
      if (namesLocked()) { return false; }
      var problem = nameProblem(text, names);
      if (problem) { say(problem, true); return false; }
      var next = JSON.parse(JSON.stringify(names));
      next[text] = (on || (adv ? adv.prefix() : "")) + boxText(b);
      setNames(next, "Named " + boxText(b) + " as " + text + ". You can now type " + text + " in a formula instead of " + boxText(b) + ". " + (coarse ? "Undo" : "Ctrl + Z") + " takes the name away again.");
      return true;
    }
    function goBox(nb) {
      select(nb.c1, nb.r1);
      if (nb.c2 > nb.c1 || nb.r2 > nb.r1) { extendTo(nb.c2, nb.r2); }
    }
    function goName(k) {
      if (isFormula(names[k])) { say(k + " is a function: " + FN().text(names[k]) + ". Use it in a cell, such as =" + k + "(" + FN().params(names[k]).join(",") + ")."); return; }
      var np = nameParts(names[k]), nb = boxOf(np.box);
      if (nb && adv && np.sheet) { adv.goTab(np.sheet); }
      if (!nb) { say("The name " + k + " refers to cells that were deleted, so it shows #REF!. Delete the name in the Name Manager.", true); return; }
      if (nb.c2 > cfg.cols || nb.r2 > cfg.rows) { say("This practice sheet only goes up to " + refKey(cfg.cols, cfg.rows) + ".", true); return; }
      goBox(nb);
      say(k + " is " + boxText(nb) + ".");
    }
    function sortedNames() { return Object.keys(names).sort(function (a, b) { return a.toUpperCase() < b.toUpperCase() ? -1 : 1; }); }
    function openNameList() {   // the arrow beside the Name Box
      if (editing && !commit()) { return; }
      var keys = sortedNames();
      panelOpen("Names in this workbook", "xl-namelistbox");
      if (!keys.length) { panel.appendChild(elx("p", "xl-ce-note", "There are no names yet. Select cells, type a name in the Name Box and press Enter.")); }
      var list = elx("div", "xl-nl-list");
      keys.forEach(function (k) {
        var bt = elx("button", "quiz-button pdf-secondary xl-nl-item");
        bt.type = "button";
        bt.appendChild(elx("strong", null, k));
        bt.appendChild(elx("span", null, " " + (names[k] === "#REF!" ? "#REF!" : isFormula(names[k]) ? "function" : names[k])));
        bt.addEventListener("click", function () { closePanel(false); goName(k); focusGrid(); });
        list.appendChild(bt);
      });
      panel.appendChild(list);
      var row = elx("div", "xl-panel-buttons"), cl = elx("button", "quiz-button pdf-secondary xl-panel-cancel", "Close");
      cl.type = "button";
      cl.addEventListener("click", function () { closePanel(); });
      row.appendChild(cl);
      panel.appendChild(row);
      (list.firstChild || cl).focus();
    }
    function openDefineName(old) {   // Formulas > Define Name. old: the named function to change (Name Manager > Edit)
      if (namesLocked() || editing && !commit()) { return; }
      var b = box(), fns = FN() && cfg.adv.indexOf("functions") !== -1, i3 = null;
      panelOpen(old ? "Edit Name" : "New Name", "xl-defname");
      var l1 = elx("label", "xl-cf-lead", "Name:"), i1 = elx("input", "xl-cf-value xl-dn-name");
      i1.type = "text"; i1.id = "xl-dnn-" + n; l1.setAttribute("for", i1.id);
      var l2 = elx("label", "xl-cf-lead", "Refers to:"), i2 = elx("input", "xl-cf-value xl-dn-refers");
      i2.type = "text"; i2.id = "xl-dnr-" + n; l2.setAttribute("for", i2.id);
      i2.value = old ? referText(names[old]) : referText((adv ? adv.prefix() : "") + boxText(b));
      if (old) { i1.value = old; }
      [i1, i2].forEach(function (i) { i.setAttribute("autocomplete", "off"); i.setAttribute("autocapitalize", "off"); i.setAttribute("spellcheck", "false"); });
      panel.appendChild(l1); panel.appendChild(i1);
      if (fns) {
        var l3 = elx("label", "xl-cf-lead", "Comment:");
        i3 = elx("input", "xl-cf-value xl-dn-comment");
        i3.type = "text"; i3.maxLength = 255; i3.id = "xl-dnc-" + n; l3.setAttribute("for", i3.id); i3.setAttribute("autocomplete", "off");
        if (old) { i3.value = FN().note(names[old]); }
        panel.appendChild(l3); panel.appendChild(i3);
      }
      panel.appendChild(l2); panel.appendChild(i2);
      panel.appendChild(elx("p", "xl-ce-note", fns ? "A name starts with a letter or an underscore and has no spaces, such as FRAMEPRICE. For your own function, type or paste the LAMBDA in Refers to, without the call at the end." : "A name starts with a letter or an underscore and has no spaces, such as Sold or Tax_rate. Refers to shows the selected cells and can be changed."));
      function ok() {
        if (fns && /^=?\s*[A-Za-z]+\s*\(/.test(i2.value.trim())) { okFunction(); return; }
        var typed2 = i2.value.trim().replace(/^=/, ""), on2 = adv ? adv.readTab(typed2) : "";
        var nb = boxOf(typed2.replace(on2 ? /^.*!/ : /^'?Sheet1'?!/i, "").replace(/\$/g, ""));
        if (!nb) { say("Refers to needs cells such as =Sheet1!$B$2:$B$9.", true); i2.focus(); return; }
        if (nb.c2 > cfg.cols || nb.r2 > cfg.rows) { say("This practice sheet only goes up to " + refKey(cfg.cols, cfg.rows) + ".", true); i2.focus(); return; }
        var nm = i1.value.trim();
        var problem = nameProblem(nm, names);
        if (problem) { say(problem, true); i1.focus(); return; }
        closePanel();
        defineName(nm, nb, on2);
      }
      function okFunction() {   // Refers to holds a LAMBDA (js/excel-functions.js)
        var f = i2.value.trim().replace(/^=?\s*/, "="), name2 = i1.value.trim(), next = JSON.parse(JSON.stringify(names)), said = FN().refersProblem(f);
        if (old) { delete next[old]; }
        var why2 = nameProblem(name2, next) || FN().nameProblem(name2);
        if (why2) { say(why2, true); i1.focus(); return; }
        if (said) { say(said, true); i2.focus(); return; }
        next[name2] = f + (i3.value.trim() ? "\n" + i3.value.trim() : "");
        closePanel();
        setNames(next, old ? "Changed " + name2 + ". Every cell that uses it is calculated again." : "You made the function " + name2 + ". Use it in a cell, such as =" + name2 + "(" + FN().params(f).join(",") + "), with your own cells or values.");
      }
      [i1, i2, i3].forEach(function (i) { if (i) { i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); ok(); } }); } });
      panelButtons("OK", ok);
      (old ? i2 : i1).focus();
      say("Define Name: type the name, check Refers to, then click OK.");
    }
    function openNameManager() {   // Formulas > Name Manager
      if (editing && !commit()) { return; }
      var keys = sortedNames();
      panelOpen("Name Manager", "xl-namemgr");
      if (!keys.length) { panel.appendChild(elx("p", "xl-ce-note", "There are no names yet. Select cells, type a name in the Name Box and press Enter.")); }
      else {
        var wrap = elx("div", "xl-nm-wrap"), tb = elx("table", "xl-nm-table"), hd = elx("tr");
        ["Name", "Refers to", ""].forEach(function (h) { var th = elx("th", null, h); th.scope = "col"; hd.appendChild(th); });
        var thead = elx("thead"); thead.appendChild(hd); tb.appendChild(thead);
        var tbody = elx("tbody");
        keys.forEach(function (k) {
          var tr = elx("tr"), tdn = elx("td", "xl-nm-name", k), tdr = elx("td", "xl-nm-refers", referText(names[k])), tdb = elx("td");
          var del = elx("button", "quiz-button pdf-secondary xl-nm-del", "Delete");
          del.type = "button";
          del.setAttribute("aria-label", "Delete the name " + k);
          del.addEventListener("click", function () {
            var next = JSON.parse(JSON.stringify(names));
            delete next[k];
            setNames(next, "Deleted the name " + k + ". A formula that used it now shows #NAME?. " + (coarse ? "Undo" : "Ctrl + Z") + " brings it back.");
            openNameManager();
          });
          if (isFormula(names[k])) {
            tdr.classList.add("is-fn");
            var ed = elx("button", "quiz-button pdf-secondary xl-nm-del", "Edit");
            ed.type = "button";
            ed.setAttribute("aria-label", "Edit the function " + k);
            ed.addEventListener("click", function () { openDefineName(k); });
            tdb.appendChild(ed);
            if (FN().note(names[k])) { tdr.appendChild(elx("span", "xl-nm-note", FN().note(names[k]))); }
          }
          tdb.appendChild(del);
          tr.appendChild(tdn); tr.appendChild(tdr); tr.appendChild(tdb);
          tbody.appendChild(tr);
        });
        tb.appendChild(tbody);
        wrap.appendChild(tb);
        panel.appendChild(wrap);
      }
      var row = elx("div", "xl-panel-buttons"), cl = elx("button", "quiz-button xl-panel-ok", "Close");
      cl.type = "button";
      cl.addEventListener("click", function () { closePanel(); });
      row.appendChild(cl);
      panel.appendChild(row);
      cl.focus();
    }
    if (nameList) { nameList.addEventListener("click", function () { openNameList(); }); }

    // --- Sort & Filter (Data tab): sort buttons, the Sort box, the Sort Warning, filter arrows and their menus (see 4c) ---
    function closePanel(back) { panel.hidden = true; panel.textContent = ""; if (back !== false) { focusGrid(); } }
    function panelOpen(title, cls) {
      panel.textContent = "";
      panel.className = "xl-panel " + (cls || "");
      var h = elx("p", "xl-panel-title", title);
      h.id = "xl-ptitle-" + n;
      panel.setAttribute("aria-labelledby", h.id);
      panel.appendChild(h);
      panel.hidden = false;
      return panel;
    }
    function panelButtons(okText, onOk) {
      var row = elx("div", "xl-panel-buttons"), ok = elx("button", "quiz-button xl-panel-ok", okText), no = elx("button", "quiz-button pdf-secondary xl-panel-cancel", "Cancel");
      ok.type = no.type = "button";
      ok.addEventListener("click", onOk);
      no.addEventListener("click", function () { closePanel(); say("Cancelled. Nothing changed."); });
      row.appendChild(ok); row.appendChild(no);
      panel.appendChild(row);
      return row;
    }
    panel.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); if (alerting) { cancel(); focusGrid(); return; } closePanel(); say("Cancelled. Nothing changed."); } });
    function colType(col, r1, r2) {   // "date", "number" or "text": what most of the column holds (for the words on the sort buttons)
      var sh = makeSheet(cells, names, cfg.other, off), nums = 0, dates = 0, texts = 0;
      for (var r = r1; r <= r2; r++) {
        var k = refKey(col, r), raw = cells[k] || "";
        if (raw === "") { continue; }
        var v = sh.value(k);
        if (typeof v === "number") { nums++; if (dateKind(effFmt(fmts[k], raw))) { dates++; } } else { texts++; }
      }
      return nums > texts ? (dates > nums / 2 ? "date" : "number") : "text";
    }
    var ORDER = { text: ["A to Z", "Z to A"], number: ["Smallest to Largest", "Largest to Smallest"], date: ["Oldest to Newest", "Newest to Oldest"] };
    function headName(col, row) { var t = display(makeSheet(cells, names, cfg.other, off).value(refKey(col, row))); return t ? "\u201c" + t + "\u201d" : "column " + numToCol(col); }
    function visibleRows(b) { return rowsOf(b).filter(function (r) { return !hidden[r]; }); }
    /* Sorts box b by column col. header: the top row stays where it is. Every row moves as a whole, with its formats. */
    function sortIn(b, col, desc, header, more) {   // more: the levels under the first, [{col, desc}]
      closePanel(false);
      if (adv && adv.stopSort(b)) { return; }
      var data = { c1: b.c1, c2: b.c2, r1: b.r1 + (header ? 1 : 0), r2: b.r2 };
      if (data.r2 <= data.r1) { say("There is only one row to sort. Select a cell in a table with more rows.", true); return; }
      if (mergesIn(fmts, data).length) { say("Excel cannot sort these rows because some of the cells are merged. Unmerge them first.", true); return; }
      var words = ORDER[colType(col, data.r1, data.r2)][desc ? 1 : 0];
      var changes = sortChanges(cells, fmts, data, col, desc, visibleRows(data), more, names);
      (more || []).forEach(function (lv) { words += ", then by column " + numToCol(lv.col) + ", " + ORDER[colType(lv.col, data.r1, data.r2)][lv.desc ? 1 : 0]; });
      var u0 = undo.length;
      setMany(changes, true);
      var head = header ? " Row " + b.r1 + " is the header row, so it stayed at the top." : "";
      if (undo.length === u0) { say(boxText(data) + " is already in order by column " + numToCol(col) + ", " + words + "." + head); return; }
      say("Sorted " + boxText(data) + " by column " + numToCol(col) + ", " + words + ". Each row moved as a whole." + head
        + (Object.keys(hidden).length ? " Rows the filter hides did not move." : ""));
    }
    function regionHere() { return currentRegion(cells, sel.col, sel.row, cfg.cols, cfg.rows); }
    function inFilter() { var fb = flt && boxOf(flt.box); return fb && inBox(fb, selKey()) ? fb : null; }
    // The A to Z and Z to A buttons: one cell picked sorts its whole table; one column of a table picked asks first, as Excel does
    function doSort(desc) {
      if (editing && !commit()) { return; }
      var b = box(), fb = inFilter();
      if (fb) { sortIn(fb, sel.col, desc, true); return; }
      if (b.c1 === b.c2 && b.r1 === b.r2) {
        var reg = regionHere();
        if (reg.r1 === reg.r2) { say("Click a cell inside a table first. Excel sorts the table round that cell.", true); return; }
        sortIn(reg, sel.col, desc, guessHeader(cells, fmts, reg, sel.col));
        return;
      }
      if (b.c1 === b.c2) {
        var near = currentRegion(cells, b.c1, b.r1, cfg.cols, cfg.rows);
        if (near.c1 < b.c1 || near.c2 > b.c2) { openWarning(b, near, desc); return; }
      }
      sortIn(b, sel.col, desc, guessHeader(cells, fmts, b, sel.col));
    }
    function openWarning(b, near, desc) {
      panelOpen("Sort Warning", "xl-panel--warn");
      panel.appendChild(elx("p", null, "Excel found data next to your selection. Because you have not selected this data, it will not be sorted. What do you want to do?"));
      var pick = elx("div", "xl-panel-choices"), first = null;
      [["expand", "Expand the selection"], ["keep", "Continue with the current selection"]].forEach(function (x, i) {
        var lab = elx("label", "xl-panel-choice"), rb = elx("input");
        rb.type = "radio"; rb.name = "xl-warn-" + n; rb.value = x[0]; rb.checked = i === 0;
        lab.appendChild(rb); lab.appendChild(DOC.createTextNode(" " + x[1]));
        pick.appendChild(lab);
        if (!first) { first = rb; }
      });
      panel.appendChild(pick);
      panelButtons("Sort", function () {
        var keep = panel.querySelector("input[value=keep]").checked;
        var target = keep ? b : near;
        sortIn(target, sel.col, desc, guessHeader(cells, fmts, target, sel.col));
        if (keep && /^Sorted/.test(status.textContent)) { say("Only column " + numToCol(b.c1) + " was sorted, so the rows are now mixed up. " + (coarse ? "Click Undo under the sheet" : "Press Ctrl + Z or click Undo") + " to put them back.", true); }
        focusGrid();
      });
      first.focus();
      say("Sort Warning: choose Expand the selection to keep each row together.");
    }
    // The Sort box (Data > Sort): the column, the order, and My data has headers
    function openSortBox() {
      if (editing && !commit()) { return; }
      var b = box(), fb = inFilter();
      var reg = fb || (b.c1 === b.c2 && b.r1 === b.r2 ? regionHere() : b);
      if (reg.r1 === reg.r2) { say("Click a cell inside a table first, then click Sort.", true); return; }
      panelOpen("Sort");
      var hasHead = elx("label", "xl-panel-choice"), hb = elx("input");
      hb.type = "checkbox"; hb.checked = fb ? true : guessHeader(cells, fmts, reg, sel.col); hb.disabled = !!fb;
      hasHead.appendChild(hb); hasHead.appendChild(DOC.createTextNode(" My data has headers"));
      var row = elx("div", "xl-panel-row");
      var l1 = elx("label", "xl-panel-field"), by = elx("select", "xl-rsel"), l2 = elx("label", "xl-panel-field"), ord = elx("select", "xl-rsel");
      l1.appendChild(elx("span", null, "Sort by")); l1.appendChild(by);
      l2.appendChild(elx("span", null, "Order")); l2.appendChild(ord);
      row.appendChild(l1); row.appendChild(l2);
      function fill() {
        var keepCol = by.value || String(Math.min(Math.max(sel.col, reg.c1), reg.c2)), keepOrd = ord.selectedIndex < 0 ? 0 : ord.selectedIndex;
        by.textContent = "";
        for (var c = reg.c1; c <= reg.c2; c++) {
          var op = elx("option", null, hb.checked ? headName(c, reg.r1).replace(/[\u201c\u201d]/g, "") + " (column " + numToCol(c) + ")" : "Column " + numToCol(c));
          op.value = String(c); by.appendChild(op);
        }
        by.value = keepCol;
        ord.textContent = "";
        ORDER[colType(Number(by.value), reg.r1 + (hb.checked ? 1 : 0), reg.r2)].forEach(function (w) { ord.appendChild(elx("option", null, w)); });
        ord.selectedIndex = keepOrd;
        if (by2) { fillThen(); }
      }
      // Add Level (Excel for IGCSE ICT, Section 7): a second column that decides the order when the first one is equal
      var by2 = null, ord2 = null, row2 = null, addBtn = null;
      function fillThen() {
        var keep2 = by2.value, keepO = ord2.selectedIndex < 0 ? 0 : ord2.selectedIndex;
        by2.textContent = "";
        by2.appendChild(elx("option", null, "(choose a column)")).value = "";
        Array.prototype.forEach.call(by.options, function (x) { var c2 = elx("option", null, x.textContent); c2.value = x.value; by2.appendChild(c2); });
        by2.value = keep2 || "";
        ord2.textContent = "";
        ORDER[by2.value ? colType(Number(by2.value), reg.r1 + (hb.checked ? 1 : 0), reg.r2) : "text"].forEach(function (w) { ord2.appendChild(elx("option", null, w)); });
        ord2.selectedIndex = keepO;
      }
      function addLevel() {
        if (row2) { row2.remove(); row2 = by2 = ord2 = null; addBtn.textContent = "+ Add Level"; say("The second level is deleted."); return; }
        row2 = elx("div", "xl-panel-row xl-sort-then");
        var t1 = elx("label", "xl-panel-field"), t2 = elx("label", "xl-panel-field");
        by2 = elx("select", "xl-rsel"); ord2 = elx("select", "xl-rsel");
        t1.appendChild(elx("span", null, "Then by")); t1.appendChild(by2);
        t2.appendChild(elx("span", null, "Order")); t2.appendChild(ord2);
        row2.appendChild(t1); row2.appendChild(t2);
        row.parentNode.insertBefore(row2, row.nextSibling);
        by2.addEventListener("change", fillThen);
        fillThen();
        addBtn.textContent = "Delete Level";
        by2.focus();
        say("Then by: pick the second column. It decides the order of rows that are equal in the first column.");
      }
      hb.addEventListener("change", fill);
      by.addEventListener("change", fill);
      fill();
      panel.appendChild(hasHead);
      panel.appendChild(row);
      if (cfg.custom) {
        addBtn = elx("button", "quiz-button pdf-secondary xl-addlevel", "+ Add Level");
        addBtn.type = "button";
        addBtn.addEventListener("click", addLevel);
        panel.appendChild(addBtn);
      }
      panelButtons("OK", function () {
        if (by2 && !by2.value) { say("Pick a column for Then by, or click Delete Level.", true); by2.focus(); return; }
        sortIn(reg, Number(by.value), ord.selectedIndex === 1, hb.checked, by2 ? [{ col: Number(by2.value), desc: ord2.selectedIndex === 1 }] : []);
        focusGrid();
      });
      by.focus();
      say("The Sort box sorts " + boxText(reg) + ". Pick the column and the order, then click OK.");
    }
    function setFilter(nf) {
      var before = flt ? JSON.parse(JSON.stringify(flt)) : null;
      if (JSON.stringify(before) === JSON.stringify(nf)) { return false; }
      undo.push([{ flt: true, before: before }]);
      if (undo.length > 100) { undo.shift(); }
      flt = nf;
      paint();
      if (hidden[sel.row] && flt) { select(sel.col, boxOf(flt.box).r1, true); }
      if (o.onChange) { o.onChange(edits()); }
      return true;
    }
    function records() {
      var fb = boxOf(flt.box), all = fb.r2 - fb.r1, shown = all - Object.keys(hidden).filter(function (r) { return hidden[r] === "f"; }).length;
      return shown + " of " + all + " records found.";
    }
    function toggleFilter() {
      if (editing && !commit()) { return; }
      closePanel(false);
      if (flt) { setFilter(null); say("Filter arrows removed. Every row shows again."); return; }
      var b = box(), reg = b.r2 > b.r1 ? b : regionHere();
      if (reg.r2 <= reg.r1) { say("Click a cell inside a table with a header row first, then click Filter.", true); return; }
      setFilter({ box: boxText(reg), crit: {} });
      say("Filter arrows added to the header row, " + boxText({ c1: reg.c1, c2: reg.c2, r1: reg.r1, r2: reg.r1 }) + ". Click an arrow to sort or filter by that column.");
    }
    function clearFilter(L) {
      if (!flt || !Object.keys(flt.crit).length) { say("No filter is on, so every row already shows."); return; }
      var nf = JSON.parse(JSON.stringify(flt));
      if (L) { delete nf.crit[L]; } else { nf.crit = {}; }
      closePanel(false);
      setFilter(nf);
      say((L ? "The filter on column " + L + " is cleared. " : "Every filter is cleared. ") + records());
    }
    /* Number Filters or Text Filters with two tests joined by And or Or, as in Excel's Custom AutoFilter box (sheets with "custom": true).
       read() gives the crit, null when no test is picked, or {problem, at}. */
    function customFilter(type, crit) {
      var textual = type === "text", set = elx("fieldset", "xl-panel-set xl-cu"), ops = textual ? TEXT_OPS : NUM_OPS, rows = [];
      set.appendChild(elx("legend", null, textual ? "Text Filters" : "Number Filters"));
      var joins = elx("div", "xl-cu-join"), radios = ["and", "or"].map(function (j) {
        var lab = elx("label", "xl-panel-choice"), rb = elx("input");
        rb.type = "radio"; rb.name = "xl-join-" + n; rb.value = j; rb.checked = j === ((crit && crit.join) || "and");
        lab.appendChild(rb); lab.appendChild(DOC.createTextNode(j === "and" ? " And" : " Or"));
        joins.appendChild(lab);
        return rb;
      });
      [0, 1].forEach(function (i) {
        var line = elx("div", "xl-panel-row"), sel1 = elx("select", "xl-rsel xl-cu-op" + (i + 1)), inp = elx("input", "xl-fm-num xl-cu-val" + (i + 1)), what = i ? "Second test" : "First test";
        [["", "(none)"]].concat(ops.map(function (x) { return [x[0], x[1]]; }), !textual && i === 0 ? [["between", "between"]] : []).forEach(function (x) { var op = elx("option", null, x[1]); op.value = x[0]; sel1.appendChild(op); });
        sel1.setAttribute("aria-label", what);
        inp.type = "text"; inp.setAttribute("autocomplete", "off"); inp.setAttribute("aria-label", what + ": value");
        if (!textual) { inp.setAttribute("inputmode", "decimal"); }
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); panel.querySelector(".xl-panel-ok").click(); } });
        var op0 = crit && crit[i ? "op2" : "op"];
        if (op0) { sel1.value = op0; inp.value = String(crit[i ? "v2" : "v"]); }
        line.appendChild(sel1); line.appendChild(inp);
        if (i) { set.appendChild(joins); }
        set.appendChild(line);
        rows.push([sel1, inp]);
      });
      rows[0][0].addEventListener("change", function () {   // Between is short for >= And <=, as in Excel
        if (rows[0][0].value !== "between") { return; }
        rows[0][0].value = ">="; rows[1][0].value = "<="; radios[0].checked = true;
        rows[0][1].focus();
        say("Between: type the smallest number in the first box and the biggest in the second. Both ends are included.");
      });
      if (textual) { set.appendChild(elx("p", "xl-ce-note", "Use ? for one character and * for any number of characters.")); }
      return { el: set, read: function () {
        var out = [], bad = null;
        rows.forEach(function (x) {
          if (bad || !x[0].value) { return; }
          var t = x[1].value.trim(), v = typedValue(t);
          if (t === "") { bad = { problem: "Type a value beside the test.", at: x[1] }; }
          else if (!textual && typeof v !== "number") { bad = { problem: "Type a number, such as 7.", at: x[1] }; }
          else { out.push([x[0].value, textual ? t : v]); }
        });
        if (bad || !out.length) { return bad; }
        var c = { op: out[0][0], v: out[0][1] };
        if (out[1]) { c.join = radios[1].checked ? "or" : "and"; c.op2 = out[1][0]; c.v2 = out[1][1]; }
        return c;
      } };
    }

    // --- Data validation (Data > Data Validation; see 4f) ---
    function setDv(list, msg) {
      undo.push([{ dv: true, before: JSON.parse(JSON.stringify(dv)) }]);
      if (undo.length > 100) { undo.shift(); }
      dv = list;
      paint();
      if (o.onChange) { o.onChange(edits()); }
      say(msg);
    }
    function labelled(words, el, cls) { var l = elx("label", "xl-panel-field" + (cls ? " " + cls : "")); l.appendChild(elx("span", null, words)); l.appendChild(el); return l; }
    function options(sel1, list) { list.forEach(function (x) { var op = elx("option", null, x[1]); op.value = x[0]; sel1.appendChild(op); }); return sel1; }
    function textBox(cls, value) {
      var i = elx("input", "xl-dv-in " + cls);
      i.type = "text"; i.value = value; i.setAttribute("autocomplete", "off");
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); panel.querySelector(".xl-panel-ok").click(); } });
      return i;
    }
    // The Data Validation box: Excel's Settings and Error Alert tabs, one under the other
    function openDvBox() {
      if (cfg.lockAll) { say("This sheet is a solution to look at. Try the rule in the practice sheet."); return; }
      if (editing && !commit()) { return; }
      if (adv && adv.stops("validate")) { return; }
      var b = box(), where = boxText(b), old = dvAt(dv, selKey()) || {}, tip = adv ? adv.inputFields(selKey(), labelled, textBox) : null;
      panelOpen("Data Validation: " + where, "xl-dvbox");
      var s1 = elx("fieldset", "xl-panel-set"), s2 = elx("fieldset", "xl-panel-set");
      s1.appendChild(elx("legend", null, "Settings"));
      s2.appendChild(elx("legend", null, "Error Alert"));
      var allow = options(elx("select", "xl-rsel xl-dv-allow"), [["any", "Any value"], ["whole", "Whole number"], ["decimal", "Decimal"], ["list", "List"]]);
      var data = options(elx("select", "xl-rsel xl-dv-data"), DV_OPS);
      var lo = textBox("xl-dv-a", old.a == null ? "" : String(old.a)), hi = textBox("xl-dv-b", old.b == null ? "" : String(old.b)), src = textBox("xl-dv-src", old.source || "");
      lo.setAttribute("inputmode", "decimal"); hi.setAttribute("inputmode", "decimal");
      allow.value = old.type || "any"; data.value = old.op || "between";
      var r1 = elx("div", "xl-panel-row"), r2 = elx("div", "xl-panel-row"), fData = labelled("Data", data), fLo = labelled("Minimum", lo), fHi = labelled("Maximum", hi), fSrc = labelled("Source (commas between the choices)", src, "xl-dv-wide");
      r1.appendChild(labelled("Allow", allow)); r1.appendChild(fData);
      r2.appendChild(fLo); r2.appendChild(fHi); r2.appendChild(fSrc);
      s1.appendChild(r1); s1.appendChild(r2);
      var style = options(elx("select", "xl-rsel xl-dv-style"), Object.keys(DV_STYLES).map(function (k) { return [k, DV_STYLES[k]]; }));
      style.value = old.style || "stop";
      var title = textBox("xl-dv-title", old.title || ""), note = textBox("xl-dv-msg", old.msg || ""), r3 = elx("div", "xl-panel-row");
      r3.appendChild(labelled("Style", style)); r3.appendChild(labelled("Title", title)); r3.appendChild(labelled("Error message", note, "xl-dv-wide"));
      s2.appendChild(r3);
      function show() {
        var t = allow.value, num = t === "whole" || t === "decimal";
        fData.hidden = fLo.hidden = !num;
        fHi.hidden = !num || !dvTwo(data.value);
        fSrc.hidden = t !== "list";
        s2.hidden = t === "any";
        fLo.firstChild.textContent = dvTwo(data.value) || data.value.charAt(0) === ">" ? "Minimum" : data.value.charAt(0) === "<" && data.value !== "<>" ? "Maximum" : "Value";
      }
      allow.addEventListener("change", show);
      data.addEventListener("change", show);
      show();
      panel.appendChild(s1); if (tip) { panel.appendChild(tip.el); } panel.appendChild(s2);
      var msg = elx("p", "xl-panel-msg");
      msg.setAttribute("role", "alert");
      panel.appendChild(msg);
      function stop(words, at) { msg.textContent = words; at.focus(); }
      panelButtons("OK", function () {
        var t = allow.value, rule = { range: where, type: t, style: style.value, title: title.value.trim(), msg: note.value.trim() };
        if (t === "list") {
          rule.source = src.value.trim();
          if (!rule.source) { stop("Type the choices in the Source box, with commas between them.", src); return; }
          if (rule.source.charAt(0) === "=" && !boxOf(rule.source.slice(1).replace(/\$/g, ""))) { stop("After = type a range on this sheet, such as =F2:F4.", src); return; }
        } else if (t !== "any") {
          rule.op = data.value;
          var a = typedValue(lo.value.trim()), z = typedValue(hi.value.trim());
          if (typeof a !== "number") { stop("Type a number in this box.", lo); return; }
          if (dvTwo(rule.op) && typeof z !== "number") { stop("Type a number in the Maximum box.", hi); return; }
          if (dvTwo(rule.op) && z < a) { stop("The Maximum must be greater than or equal to the Minimum.", hi); return; }
          rule.a = a; rule.b = z;
        }
        if (tip) { tip.read(rule); }
        closePanel(false);
        setDv(dvPut(dv, rule), t === "any" ? where + (rule.imsg ? " takes any value and shows your input message." : " takes any value again.") : "New rule on " + where + ": " + dvWords(normDv([rule])[0]) + ". Data that is already in the cells is not checked.");
        focusGrid();
      });
      allow.focus();
      say("Data Validation: choose what to allow in " + where + ", then click OK.");
    }
    function toggleCircles() {
      if (editing && !commit()) { return; }
      circled = !circled;
      paint();
      var hits = Object.keys(tds).filter(function (k) { return tds[k].classList.contains("is-circled"); });
      say(!circled ? "The rings are cleared." : hits.length ? "Circled " + hits.join(", ") + ": " + (hits.length === 1 ? "this cell breaks" : "these cells break") + " the rule." : "No cell breaks a rule, so nothing is circled.");
    }
    // The error alert. Stop: Retry or Cancel. Warning: Yes, No or Cancel. Information: OK or Cancel. These are Excel's own buttons.
    function openAlert(rule, key, raw) {
      alerting = true;
      panelOpen(rule.title || "Microsoft Excel", "xl-panel--warn xl-alert xl-alert--" + rule.style);
      panel.appendChild(elx("p", null, rule.msg || DV_MSG));
      if (rule.style === "warning") { panel.appendChild(elx("p", null, "Continue?")); }
      var row = elx("div", "xl-panel-buttons");
      function retry() { alerting = false; closePanel(false); var inp = editing.from === "bar" ? bar : cellIn; inp.focus({ preventScroll: true }); inp.select(); say("Type " + key + " again, or press Esc to leave it as it was."); }
      function keep() { alerting = false; closePanel(false); commit(true); focusGrid(); }
      function drop() { cancel(); focusGrid(); }
      ({ stop: [["Retry", retry], ["Cancel", drop]], warning: [["Yes", keep], ["No", retry], ["Cancel", drop]], information: [["OK", keep], ["Cancel", drop]] })[rule.style].forEach(function (x, i) {
        var bt = elx("button", "quiz-button" + (i ? " pdf-secondary" : ""), x[0]);
        bt.type = "button";
        bt.setAttribute("data-alert", x[0].toLowerCase());
        bt.addEventListener("click", x[1]);
        row.appendChild(bt);
      });
      panel.appendChild(row);
      row.firstChild.focus();
      say(key + ": " + raw + " breaks the rule for this cell. Answer the message above the sheet.", true);
      if (panel.scrollIntoView) { panel.scrollIntoView({ block: "nearest" }); }
    }
    // A drop-down list: the arrow shows on the active cell only, as in Excel
    function listHere() { var r = dvAt(dv, selKey()); return r && r.type === "list" ? r : null; }
    function placeDvArrow() {
      var on = listHere() && !cfg.lockAll, td = tds[selKey()];
      if (!on) { if (dvArrow) { dvArrow.remove(); } return; }
      if (!dvArrow) { dvArrow = elx("span", "xl-dvarrow", "\u25be"); dvArrow.setAttribute("aria-hidden", "true"); dvArrow.title = "Choose from the list (Alt + Down Arrow)"; }
      if (dvArrow.parentNode !== td) { td.appendChild(dvArrow); }
    }
    function openDropList() {
      if (editing && !commit()) { return; }
      var key = selKey(), rule = listHere();
      if (!rule) { return; }
      if (locked(key)) { lockedMsg(key); return; }
      panelOpen("Choose for " + key, "xl-droplist");
      var list = elx("div", "xl-nl-list");
      dvItems(rule, makeSheet(cells, names, cfg.other, off)).forEach(function (t) {
        var bt = elx("button", "quiz-button pdf-secondary xl-nl-item", t);
        bt.type = "button";
        bt.addEventListener("click", function () { closePanel(false); setCell(key, t); bar.value = cells[key] || ""; focusGrid(); say(key + " now shows " + t + "."); });
        list.appendChild(bt);
      });
      panel.appendChild(list);
      if (list.firstChild) { list.firstChild.focus(); }
      say("Choose from the list, or press Esc.");
    }
    // The menu under a filter arrow: sort by this column, Clear Filter From, Number Filters, and a tick box for every value
    function openFilterMenu(col) {
      if (!flt) { return; }
      if (cfg.lockAll) { say("This sheet is a solution to look at. Try the filter in the practice sheet."); return; }
      var fb = boxOf(flt.box), L = numToCol(col), name = headName(col, fb.r1), crit = flt.crit[L] || null;
      var type = colType(col, fb.r1 + 1, fb.r2), sh = makeSheet(cells, names, cfg.other, off);
      panelOpen("Filter arrow: column " + L + " (" + name + ")", "xl-panel--filter");
      var sorts = elx("div", "xl-panel-row");
      ORDER[type].forEach(function (w, i) {
        var sbtn = elx("button", "quiz-button pdf-secondary xl-fm-sort", "Sort " + w);
        sbtn.type = "button";
        sbtn.addEventListener("click", function () { sel.col = col; sortIn(fb, col, i === 1, true); focusGrid(); });
        sorts.appendChild(sbtn);
      });
      panel.appendChild(sorts);
      var clr = elx("button", "py-linkbtn xl-fm-clear", "Clear Filter From " + name);
      clr.type = "button"; clr.disabled = !crit;
      clr.addEventListener("click", function () { clearFilter(L); focusGrid(); });
      panel.appendChild(clr);
      var opSel = null, opIn = null;
      var cu = cfg.custom ? customFilter(type, crit) : null;
      if (cu) { panel.appendChild(cu.el); }
      if (type !== "text" && !cu) {
        var nfBox = elx("fieldset", "xl-panel-set"), lg = elx("legend", null, "Number Filters");
        nfBox.appendChild(lg);
        var nrow = elx("div", "xl-panel-row");
        var la = elx("label", "xl-panel-field"), lb = elx("label", "xl-panel-field");
        opSel = elx("select", "xl-rsel xl-fm-op"); opIn = elx("input", "xl-fm-num");
        opIn.type = "text"; opIn.setAttribute("inputmode", "decimal"); opIn.setAttribute("autocomplete", "off");
        [["", "(none)"]].concat(NUM_OPS.map(function (x) { return [x[0], x[1].replace(/(^|\s)\w/g, function (s) { return s.toUpperCase(); })]; })).forEach(function (x) {
          var op = elx("option", null, x[1]); op.value = x[0]; opSel.appendChild(op);
        });
        la.appendChild(elx("span", null, "Show rows where the value")); la.appendChild(opSel);
        lb.appendChild(elx("span", null, "Number")); lb.appendChild(opIn);
        nrow.appendChild(la); nrow.appendChild(lb);
        nfBox.appendChild(nrow);
        if (crit && crit.op) { opSel.value = crit.op; opIn.value = String(crit.v); }
        opIn.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); okBtn.click(); } });
        panel.appendChild(nfBox);
      }
      var vals = {}, order = [];
      for (var r = fb.r1 + 1; r <= fb.r2; r++) {
        var k = refKey(col, r), raw = cells[k] || "", v = raw === "" ? null : sh.value(k), shown = raw === "" ? "" : fmtValue(v, fmts[k], raw), key = loose(shown);
        if (!(key in vals)) { vals[key] = shown; order.push({ key: key, v: v }); }
      }
      order.sort(function (a, b) { return sortCmp(a.v, b.v, false); });
      var set = elx("fieldset", "xl-panel-set xl-fm-vals"), lg2 = elx("legend", null, "Show only the rows with these values");
      set.appendChild(lg2);
      var all = elx("label", "xl-panel-choice"), allBox = elx("input");
      allBox.type = "checkbox";
      all.appendChild(allBox); all.appendChild(DOC.createTextNode(" (Select All)"));
      set.appendChild(all);
      var boxes = order.map(function (x) {
        var lab = elx("label", "xl-panel-choice"), cb = elx("input");
        cb.type = "checkbox"; cb.value = x.key;
        cb.checked = !crit || !crit.vals || crit.vals.indexOf(x.key) !== -1;
        lab.appendChild(cb); lab.appendChild(DOC.createTextNode(" " + (x.key === "" ? "(Blanks)" : vals[x.key])));
        set.appendChild(lab);
        cb.addEventListener("change", function () { allBox.checked = boxes.every(function (b2) { return b2.checked; }); });
        return cb;
      });
      allBox.checked = boxes.every(function (b2) { return b2.checked; });
      allBox.addEventListener("change", function () { boxes.forEach(function (b2) { b2.checked = allBox.checked; }); });
      panel.appendChild(set);
      var msg = elx("p", "xl-panel-msg");
      msg.setAttribute("role", "alert");
      panel.appendChild(msg);
      var okBtn = panelButtons("OK", function () {
        var nf = JSON.parse(JSON.stringify(flt));
        var made = cu ? cu.read() : null;
        if (made && made.problem) { msg.textContent = made.problem; made.at.focus(); return; }
        if (made) {
          nf.crit[L] = made;
        } else if (opSel && opSel.value) {
          var num = typedValue(opIn.value.trim());
          if (typeof num !== "number") { msg.textContent = "Type a number in the Number box, such as 7."; opIn.focus(); return; }
          nf.crit[L] = { op: opSel.value, v: num };
        } else {
          var picked = boxes.filter(function (b2) { return b2.checked; }).map(function (b2) { return b2.value; });
          if (!picked.length) { msg.textContent = "Tick at least one value, or click Cancel."; return; }
          if (picked.length === boxes.length) { delete nf.crit[L]; } else { nf.crit[L] = { vals: picked }; }
        }
        closePanel(false);
        setFilter(nf);
        focusGrid();
        say(records() + (Object.keys(hidden).length ? " The other rows are hidden, not deleted." : ""));
      }).querySelector(".xl-panel-ok");
      (sorts.firstChild).focus();
      say("Filter menu for column " + L + ". Sort, or pick the rows to show, then click OK.");
    }

    // --- Page setup, sizes and printing (cfg.page, see 4g) ---
    function pageChange(fn, words) {
      if (editing && !commit()) { return; }
      var before = copyPage(pg);
      fn();
      if (JSON.stringify(before) !== JSON.stringify(pg)) {
        undo.push([{ pg0: true, before: before }]);
        if (undo.length > 100) { undo.shift(); }
      }
      setWidths();
      paint();
      if (o.onChange) { o.onChange(edits()); }
      say(words);
    }
    function hide(axis) {
      var b = box(), list = [];
      for (var i = axis === "col" ? b.c1 : b.r1; i <= (axis === "col" ? b.c2 : b.r2); i++) { list.push(axis === "col" ? numToCol(i) : i); }
      pageChange(function () {
        var have = axis === "col" ? pg.hc : pg.hr;
        list.forEach(function (x) { if (have.indexOf(x) === -1) { have.push(x); } });
        have.sort(function (a, z) { return a > z ? 1 : -1; });
      }, "Hidden: " + (axis === "col" ? "column " : "row ") + list.join(", ") + ". Nothing is deleted.");
    }
    function pageField(labelText, value, type) {
      var lab = elx("label", "xl-panel-field"), input = elx("input", "xl-rsel");
      lab.appendChild(elx("span", null, labelText));
      input.type = type || "text";
      input.value = value;
      lab.appendChild(input);
      return { lab: lab, input: input };
    }
    function showPanel(title, fields, ok) {
      panel.textContent = "";
      panel.hidden = false;
      panel.classList.remove("xl-panel--warn");
      panel.setAttribute("aria-label", title);
      panel.appendChild(elx("p", "xl-panel-title", title));
      var row = elx("div", "xl-panel-row");
      fields.forEach(function (f) { row.appendChild(f.lab); });
      panel.appendChild(row);
      var go = function () { if (ok() !== false) { closePanel(false); focusGrid(); } };
      var buttons = panelButtons("OK", go);
      fields.forEach(function (f) { f.input.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } }); });
      fields[0].input.focus();
      return buttons;
    }
    function openSizeBox(axis) {
      var b = box(), col = axis === "col";
      var now = col ? pxToChars(widths[numToCol(b.c1)]) : pg.h[b.r1] || 15;
      var f = pageField(col ? "Column width" : "Row height", now, "number");
      showPanel(col ? "Column Width" : "Row Height", [f], function () {
        var n = Number(f.input.value);
        if (!(n >= (col ? 2 : 10) && n <= (col ? 50 : 100))) { say(col ? "Type a width from 2 to 50." : "Type a height from 10 to 100.", true); return false; }
        var at = [];
        for (var i = col ? b.c1 : b.r1; i <= (col ? b.c2 : b.r2); i++) { at.push(col ? numToCol(i) : i); }
        pageChange(function () { at.forEach(function (x) { if (col) { pg.w[x] = charsToPx(n); } else { pg.h[x] = n; } }); }, (col ? "Column " : "Row ") + at.join(", ") + ": " + (col ? "width " : "height ") + n + ".");
      });
    }
    function openHeaderBox() {
      var h = pageField("Header (centre)", pg.hdr), f = pageField("Footer (centre)", pg.ftr);
      showPanel("Header & Footer", [h, f], function () { pageChange(function () { pg.hdr = h.input.value.trim().slice(0, 80); pg.ftr = f.input.value.trim().slice(0, 80); }, "Header and footer set. Open Print Preview to see them."); });
    }
    function openPreview() {
      if (editing && !commit()) { return; }
      closePanel(false);
      var sheetSel = boxText(box()), mode = "sheet", zoom = false;
      preview.textContent = "";
      preview.hidden = false;
      var bar2 = elx("div", "xl-preview-bar");
      var what = elx("select", "xl-rsel");
      what.setAttribute("aria-label", "Settings: what to print");
      [["sheet", "Print Active Sheet"], ["selection", "Print Selection (" + sheetSel + ")"]].forEach(function (x) { var op = elx("option", null, x[1]); op.value = x[0]; what.appendChild(op); });
      var pb = elx("button", "quiz-button", "\ud83d\udda8 Print"), zb = elx("button", "quiz-button pdf-secondary", "Zoom"), cb = elx("button", "quiz-button pdf-secondary", "Close");
      pb.type = zb.type = cb.type = "button";
      zb.setAttribute("aria-pressed", "false");
      var info = elx("p", "xl-preview-info"), pages = elx("div", "xl-preview-pages");
      info.setAttribute("role", "status");
      [what, pb, zb, cb].forEach(function (x) { bar2.appendChild(x); });
      preview.appendChild(elx("p", "xl-panel-title", "Print Preview"));
      preview.appendChild(bar2);
      preview.appendChild(info);
      preview.appendChild(pages);
      function draw() {
        var area = mode === "selection" ? sheetSel : "";
        var model = pageModel({ cells: cells, fmts: fmts, pg: pg, names: names, other: cfg.other, widths: widths, flt: flt, formulas: showF, area: area });
        var made = paginate(model, pg), cut = cutCells(model);
        pages.textContent = "";
        pages.className = "xl-preview-pages is-" + pg.o + (zoom ? " is-zoomed" : "");
        made.pages.forEach(function (page, i) {
          var fig = elx("figure", "xl-preview-page");
          fig.innerHTML = pageSvg(model, pg, page, made.scale, function (key) { var st = cf.length ? cfStyleAt(cf, model.sheet, cells, key) : ""; return st ? CF_STYLES[st] : null; });
          fig.appendChild(elx("figcaption", null, "Page " + (i + 1) + " of " + made.pages.length));
          fig.setAttribute("role", "img");
          fig.setAttribute("aria-label", "Page " + (i + 1) + ": columns " + page.cols.map(function (c) { return c.L; }).join(", "));
          pages.appendChild(fig);
        });
        info.textContent = made.pages.length + (made.pages.length === 1 ? " page, " : " pages, ") + pg.o + ", showing " + (showF ? "formulas" : "values") + "."
          + (made.scale < 1 ? " Shrunk to " + Math.round(made.scale * 100) + "%." : "") + (cut.length ? " Cut off: " + cut.join(", ") + "." : " Everything fits its cell.");
        info.classList.toggle("ce-bad", !!cut.length);
      }
      what.addEventListener("change", function () { mode = what.value; draw(); });
      zb.addEventListener("click", function () { zoom = !zoom; zb.setAttribute("aria-pressed", zoom ? "true" : "false"); draw(); });
      cb.addEventListener("click", function () { preview.hidden = true; focusGrid(); });
      pb.addEventListener("click", function () {
        var key = mode === "selection" ? "selection" : showF ? "formulas" : "values";
        pg.pr[key] = printRecord({ cells: cells, fmts: fmts, pg: pg, names: names, other: cfg.other, widths: widths, flt: flt, formulas: showF }, key, mode === "selection" ? sheetSel : "");
        if (o.onChange) { o.onChange(edits()); }
        var n = pg.pr[key].pages;
        preview.hidden = true;
        focusGrid();
        say("Practice printout made: " + (key === "selection" ? "the selection " + sheetSel : key) + ", " + n + (n === 1 ? " page" : " pages") + ". Nothing is sent to a real printer.");
      });
      draw();
      pb.focus();
    }
    // Hidden rows and columns, and row heights. A hidden column is taken out of the colgroup so the other columns keep their widths.
    function paintSizes() {
      if (!cfg.page) { return; }
      while (colgroup.childNodes.length > 1) { colgroup.removeChild(colgroup.lastChild); }
      cols.slice(1).forEach(function (col) { if (pg.hc.indexOf(col.getAttribute("data-col")) === -1) { colgroup.appendChild(col); } });
      Object.keys(colHeads).forEach(function (L) { colHeads[L].style.display = pg.hc.indexOf(L) !== -1 ? "none" : ""; });
      for (var r = 1; r <= cfg.rows; r++) {
        var tr = rowHeads[r].parentNode;
        if (pg.hr.indexOf(r) !== -1) { tr.style.display = "none"; }
        tr.style.height = pg.h[r] ? Math.round(pg.h[r] * ROW_PX / 15) + "px" : "";
      }
      Object.keys(tds).forEach(function (key) {
        var td = tds[key], ref = parseRef(key), L = numToCol(ref.col);
        if (pg.hc.indexOf(L) !== -1) { td.style.display = "none"; return; }
        if (td.colSpan > 1) { td.colSpan -= pg.hc.filter(function (h) { var n = colToNum(h); return n > ref.col && n < ref.col + td.colSpan; }).length; }
        var f = fmts[key] || {};
        if (!showF && td.colSpan === 1 && td.classList.contains("xl-k-number") && textPx(td.firstChild.textContent, f) > widths[L]) {
          td.firstChild.textContent = fitNumber(seenSheet().value(key), f, cells[key] || "", widths[L]);
        }
      });
    }

    // --- Drawing ---
    function seenSheet() { var w = adv && adv.view ? adv.view() : null; return makeSheet(w ? w.cells : cells, names, w ? w.other : cfg.other, off); }   // with Manual calculation, the old answers (js/excel-team.js)
    function selKey() { return refKey(sel.col, sel.row); }
    // What the Name Box shows: the name of the selected cells if they have one, as in Excel, otherwise the active cell
    function boxLabel() {
      if (!cfg.names) { return selKey(); }
      var here = (adv ? adv.prefix() : "") + boxText(box()), hit = sortedNames().filter(function (k) { return names[k] === here; })[0];
      return hit !== undefined ? hit : selKey();
    }
    function paint() {
      paintFile();
      off = rowsOff(cells, fmts, flt, adv ? adv.handRows() : null, names);
      var sh = seenSheet();
      spillSh = sh;
      var anyCirc = false;
      Object.keys(tds).forEach(function (key) {
        var td = tds[key], raw = cells[key] || "";
        var home = raw === "" ? sh.spill(key) : "";   // filled by a TRANSPOSE in another cell
        var v = raw === "" && !home ? null : sh.value(key);
        homes[key] = home;
        var info = raw === "" ? {} : sh.info(key);
        if (info.circular) { anyCirc = true; }
        var k = kindOf(v), f = fmts[key] || {};
        var text = showF ? raw : fmtValue(v, f, raw);
        td.className = td.className.replace(/\s?xl-k-\w+/g, "") + (showF ? " xl-k-raw" : " xl-k-" + k);
        td.firstChild.textContent = text;
        td.classList.toggle("xl-sp", /^ |  | $/.test(text) && !f.wr);   // extra spaces show, as in Excel
        td.classList.toggle("is-bold", !!f.b);
        td.classList.toggle("is-italic", !!f.i);
        td.classList.toggle("is-wrap", !!f.wr);
        var cs = cf.length ? cfStyleAt(cf, sh, cells, key) : "";   // conditional formatting comes on top of the cell's own formats
        td.classList.toggle("has-bg", !!(f.bg || cs));
        td.classList.toggle("is-cf", !!cs);
        var wrong = circled && !dvPass(dvAt(dv, key), v, sh);
        td.classList.toggle("is-circled", wrong);
        td.style.backgroundColor = cs ? CF_STYLES[cs][1] : f.bg || "";
        td.style.color = cs ? CF_STYLES[cs][2] : f.fc || "";
        td.style.fontSize = f.sz && f.sz !== 11 ? (0.95 * f.sz / 11).toFixed(3) + "rem" : "";
        td.firstChild.style.textAlign = f.al && !showF ? f.al : "";
        td.style.display = ""; td.colSpan = 1; td.rowSpan = 1;
        td.style.borderBottomColor = ""; td.style.borderRightColor = "";
        td.title = raw && raw !== text ? raw : "";
        td.setAttribute("aria-label", key + ": " + (home ? text + ", filled by the formula in " + home : raw === "" ? "empty" : (isFormula(raw) ? text + ", formula " + raw : text)) + (cs ? ", highlighted" : "") + (wrong ? ", circled: not valid" : "") + (locked(key) ? ", locked" : ""));
      });
      paintFilter();
      paintMergesAndBorders();
      paintSizes();
      paintChart();
      if (adv) { adv.paint(); }
      for (var L in widths) {
        var w = !showF ? widths[L] : cfg.page ? widths[L] * 2 : Math.max(widths[L], 130);
        cols.forEach(function (col) { if (col.getAttribute("data-col") === L) { col.style.width = w + "px"; } });
      }
      var tw = 44 + (adv ? adv.gutter() : 0); for (var L2 in widths) { if (!cfg.page || pg.hc.indexOf(L2) === -1) { tw += !showF ? widths[L2] : cfg.page ? widths[L2] * 2 : Math.max(widths[L2], 130); } }
      table.style.width = tw + "px";
      if (adv) { adv.freeze(); }
      if (anyCirc && !circSaid) { circSaid = true; say("Circular reference: a formula uses its own cell, so it can never finish. Excel shows a warning and the cell shows 0.", true); }
      if (!anyCirc) { circSaid = false; }
      markSel();
      if (editing) { placeInput(); }
    }
    var circSaid = false, dvArrow = null, homes = {};   // homes: for a cell filled by TRANSPOSE, the cell with the formula

    /* --- The second sheet (cfg.other): a read-only grid and the tabs under it. While a formula is typed, a tab click keeps the typing in the
       formula bar, and a click or drag on the second sheet puts in a reference such as Prices!A2:C6. Another file gets $ signs, as in Excel. */
    function makeSecond() {
      var ot = cfg.other, wrap = elx("div", "xl-scroll xl-second"), tb = elx("table", "xl-grid"), cells2 = {}, cols2 = {}, width = 44;
      var side = function () { return adv && ot.live ? 1 - adv.active() : 1; };   // the tab this second grid stands for
      wrap.tabIndex = 0;
      wrap.hidden = true;
      wrap.setAttribute("role", "region");
      wrap.setAttribute("aria-label", ot.name + ": the table to look things up in. It cannot be changed here.");
      var cg = elx("colgroup"), h = elx("tr"), th0 = elx("th", "xl-corner");
      cg.appendChild(elx("col", "xl-col-head"));
      th0.setAttribute("aria-hidden", "true");
      h.appendChild(th0);
      for (var c = 1; c <= ot.cols; c++) {
        var L = numToCol(c), cl = elx("col"), w = Number(ot.widths[L]) || COL_W, hc = elx("th", "xl-colhead", L);
        cl.style.width = w + "px";
        cols2[L] = cl;
        width += w;
        hc.scope = "col";
        cg.appendChild(cl);
        h.appendChild(hc);
      }
      tb.style.width = width + "px";
      var hd = elx("thead"), bd = elx("tbody");
      hd.appendChild(h);
      for (var r = 1; r <= ot.rows; r++) {
        var tr = elx("tr"), rh2 = elx("th", "xl-rowhead", String(r));
        rh2.scope = "row";
        tr.appendChild(rh2);
        for (var c2 = 1; c2 <= ot.cols; c2++) {
          var k = refKey(c2, r), v = typedValue(ot.cells[k]), td = elx("td", "xl-cell is-given xl-k-" + kindOf(v));
          td.setAttribute("data-key2", k);
          td.classList.toggle("is-bold", ot.bold.indexOf(k) !== -1);
          td.appendChild(elx("span", "xl-v", display(v)));
          cells2[k] = td;
          tr.appendChild(td);
        }
        bd.appendChild(tr);
      }
      tb.appendChild(cg); tb.appendChild(hd); tb.appendChild(bd);
      wrap.appendChild(tb);
      root.appendChild(wrap);
      var tabs = elx("div", "xl-tabs"), btns = [ot.tab, ot.name].map(function (name, i) {
        var bt = elx("button", "xl-tab", name);
        bt.type = "button";
        bt.addEventListener("mousedown", function (e) { if (editing) { e.preventDefault(); } });   // keep the typing going
        bt.addEventListener("click", function () {
          if (!ot.live || editing) { show(i === side()); return; }
          adv.go(i);   // a sheet that can be changed takes the place of the other one
          focusGrid();
        });
        if (ot.live) { bt.addEventListener("dblclick", function () { adv.rename(); }); }
        tabs.appendChild(bt);
        return bt;
      });
      tabs.setAttribute("role", "group");
      tabs.setAttribute("aria-label", ot.file ? "Open files" : "Sheet tabs");
      root.appendChild(tabs);
      function show(on) {
        if (on === !wrap.hidden) { return; }
        if (editing && on) {
          var p = refSpot(), from = editing.from === "bar" ? bar : cellIn, caret = from.selectionStart;
          if (!p && !commit()) { return; }   // not at a place for a reference: the entry is finished first
          if (editing) {
            bar.value = current();
            if (editing.from === "cell") { bar.focus({ preventScroll: true }); editing.from = "bar"; editing.mode = "edit"; cellIn.hidden = true; }
            try { bar.setSelectionRange(caret, caret); } catch (e) { /* ignore */ }
          }
        }
        if (on && ot.live && !editing) { adv.go(side()); return; }   // the entry was finished, so this is an ordinary change of sheet
        if (on && ot.live) { fill2(); }
        wrap.hidden = !on;
        scroll.hidden = on;
        marks(on);
        if (on) { say(editing ? "Now " + (coarse ? "tap a cell or drag" : "click a cell or drag") + " across the table on " + ot.name + ". Then finish the formula in the formula bar." : ot.name + " is the table to look things up in. Go back to " + ot.tab + " to type."); }
        else { markSel(); if (editing) { bar.focus({ preventScroll: true }); } }
        syncRef();
        if (on && editing) { liftAboveKeyboard(); }   // phones: the two sheets differ in height, so bring the formula bar and the table back into view
      }
      function marks(on) { btns.forEach(function (bt, i) { bt.classList.toggle("is-on", (i === side()) === on); bt.setAttribute("aria-pressed", (i === side()) === on ? "true" : "false"); }); }
      function fill2() {   // a second sheet that can be changed: its results as they are now
        var sh2 = makeSheet(cells, names, ot);
        Object.keys(cells2).forEach(function (k) {
          var raw = ot.cells[k] || "", v = raw === "" ? null : sh2.value(ot.key + "!" + k), f = ot.fmts[k] || {};
          cells2[k].className = "xl-cell xl-k-" + kindOf(v) + (f.b ? " is-bold" : "");
          cells2[k].firstChild.textContent = fmtValue(v, f, raw);
          cells2[k].style.backgroundColor = f.bg || "";
        });
        var w2 = 44;
        Object.keys(cols2).forEach(function (L) { var w = Number(ot.widths[L]) || COL_W; cols2[L].style.width = w + "px"; w2 += w; });
        tb.style.width = w2 + "px";
        wrap.setAttribute("aria-label", ot.name + ": click or drag cells here to put them in the formula.");
      }
      function sync() { if (adv) { adv.tabs().forEach(function (t, i) { btns[i].textContent = t; }); } marks(false); }   // after a change of sheet or a new sheet name
      function at2(x, y) { var el = DOC.elementFromPoint(x, y), td = el && el.closest && el.closest("td.xl-cell"), k = td && td.getAttribute("data-key2"); return k && cells2[k] === td ? parseRef(k) : null; }
      function name2() { return quoteSheet(ot.name) + "!"; }
      function put(b) {
        var t = ot.file ? boxText(b).replace(/([A-Z]+)(\d+)/g, "$$$1$$$2") : boxText(b);
        putRef(name2() + t, refSpot(), null);
        mark(b);
        say(name2() + t + " is in the formula.");
      }
      function mark(b) { Object.keys(cells2).forEach(function (k) { cells2[k].classList.toggle("is-refsel", !!b && inBox(b, k)); }); }
      wrap.addEventListener("mousedown", function (e) { if (editing && e.target.closest("td.xl-cell")) { e.preventDefault(); } });
      wrap.addEventListener("contextmenu", function (e) { if (coarse && refSpot()) { e.preventDefault(); } });
      wrap.addEventListener("pointerdown", function (e) {
        var start = e.button === 0 && e.isPrimary !== false ? at2(e.clientX, e.clientY) : null;
        if (!start) { return; }
        if (!refSpot()) { say(ot.name + " cannot be changed here. " + (editing ? "Finish the formula in the formula bar." : "Go back to " + ot.tab + " to type."), !editing); return; }
        var last = start;
        put({ c1: start.col, c2: start.col, r1: start.row, r2: start.row });
        function mv(ev) {
          if (ev.pointerId !== e.pointerId) { return; }
          var a = editing && refSpot() ? at2(ev.clientX, ev.clientY) : null;
          if (!a || (a.col === last.col && a.row === last.row)) { return; }
          last = a;
          put({ c1: Math.min(start.col, a.col), c2: Math.max(start.col, a.col), r1: Math.min(start.row, a.row), r2: Math.max(start.row, a.row) });
        }
        function up(ev) {
          if (ev.pointerId !== e.pointerId) { return; }
          DOC.removeEventListener("pointermove", mv);
          DOC.removeEventListener("pointerup", up);
          DOC.removeEventListener("pointercancel", up);
        }
        DOC.addEventListener("pointermove", mv);
        DOC.addEventListener("pointerup", up);
        DOC.addEventListener("pointercancel", up);
      });
      btns[0].classList.add("is-on");
      btns[0].setAttribute("aria-pressed", "true");
      btns[1].setAttribute("aria-pressed", "false");
      return { show: show, mark: mark, sync: sync };
    }
    // Rows the filter hides are taken out of the grid (their row numbers are skipped); the other row numbers in the table turn blue
    // while a filter is on, and each header cell gets a filter arrow (a funnel when that column is filtered), as in Excel
    function paintFilter() {
      hidden = off;
      var fb = flt && boxOf(flt.box), active = !!fb && Object.keys(flt.crit).length > 0;
      for (var r = 1; r <= cfg.rows; r++) {
        rowHeads[r].parentNode.style.display = hidden[r] ? "none" : "";
        rowHeads[r].classList.toggle("is-filtered", active && r > fb.r1 && r <= fb.r2);
      }
      Object.keys(tds).forEach(function (key) {
        var td = tds[key], rr = parseRef(key), arrow = td.querySelector(".xl-farrow");
        var on = !!fb && rr.row === fb.r1 && rr.col >= fb.c1 && rr.col <= fb.c2;
        td.classList.toggle("has-farrow", on);
        if (!on) { if (arrow) { arrow.remove(); } return; }
        if (!arrow) { arrow = elx("span", "xl-farrow"); arrow.setAttribute("aria-hidden", "true"); td.appendChild(arrow); }
        var L = numToCol(rr.col), used = !!flt.crit[L];
        arrow.innerHTML = (used ? FUNNEL : "") + '<span class="xl-farrow-v">\u25be</span>';
        arrow.classList.toggle("is-used", used);
        arrow.title = "Filter arrow for column " + L + (used ? ": a filter is on" : "") + ". Click to sort or filter.";
        td.setAttribute("aria-label", td.getAttribute("aria-label") + ", filter arrow" + (used ? " (filtered)" : "") + ": press Alt + Down Arrow");
      });
    }
    // Merged cells span the columns and rows they cover; border lines are drawn on the grid line they sit on
    function paintMergesAndBorders() {
      Object.keys(fmts).forEach(function (a) {
        var b = fmts[a].mg && boxOf(fmts[a].mg);
        if (!b || !tds[a]) { return; }
        var c2 = Math.min(b.c2, cfg.cols), r2 = Math.min(b.r2, cfg.rows);
        tds[a].colSpan = c2 - b.c1 + 1;
        tds[a].rowSpan = r2 - b.r1 + 1;
        boxKeys({ c1: b.c1, c2: c2, r1: b.r1, r2: r2 }).forEach(function (k) { if (k !== a && tds[k]) { tds[k].style.display = "none"; } });
      });
      Object.keys(colHeads).forEach(function (L) { colHeads[L].style.borderBottomColor = ""; });
      Object.keys(rowHeads).forEach(function (r) { rowHeads[r].style.borderRightColor = ""; });
      Object.keys(fmts).forEach(function (key) {
        var bd = fmts[key].bd, r = parseRef(key);
        if (!bd || !tds[key]) { return; }
        bd.split("").forEach(function (side) {
          var el = side === "t" ? (r.row > 1 ? tds[refKey(r.col, r.row - 1)] : colHeads[numToCol(r.col)])
            : side === "l" ? (r.col > 1 ? tds[refKey(r.col - 1, r.row)] : rowHeads[r.row]) : tds[key];
          if (!el) { return; }
          if (side === "t" || side === "b") { el.style.borderBottomColor = "#000"; } else { el.style.borderRightColor = "#000"; }
        });
      });
    }
    function box() { return { c1: Math.min(sel.col, ext.col), c2: Math.max(sel.col, ext.col), r1: Math.min(sel.row, ext.row), r2: Math.max(sel.row, ext.row) }; }
    function inBox(b, key) { var r = parseRef(key); return r.col >= b.c1 && r.col <= b.c2 && r.row >= b.r1 && r.row <= b.r2; }
    function boxName(b) { var a = refKey(b.c1, b.r1), z = refKey(b.c2, b.r2); return a === z ? a : a + ":" + z; }
    function placeHandle() {
      var b = box(), td = tds[refKey(b.c2, b.r2)];
      handle.hidden = !!editing || coarse;
      if (td && !handle.hidden) { handle.style.left = (td.offsetLeft + td.offsetWidth - 4) + "px"; handle.style.top = (td.offsetTop + td.offsetHeight - 4) + "px"; }
    }
    function markSel() {
      placeDvArrow();
      if (adv) { adv.onSel(); }
      var key = selKey(), b = box();
      var cb = clip && (!adv || clip.s === adv.active()) ? { c1: clip.c1, c2: clip.c1 + clip.w - 1, r1: clip.r1, r2: clip.r1 + clip.h - 1 } : null;
      Object.keys(tds).forEach(function (k) {
        var on = inBox(b, k);
        tds[k].classList.toggle("is-sel", k === key);
        tds[k].classList.toggle("is-inrange", on && k !== key);
        tds[k].classList.toggle("is-copied", !!cb && inBox(cb, k));
        tds[k].setAttribute("aria-selected", on ? "true" : "false");
      });
      Object.keys(colHeads).forEach(function (L) { var c = colToNum(L); colHeads[L].classList.toggle("is-sel", c >= b.c1 && c <= b.c2); });
      Object.keys(rowHeads).forEach(function (rr) { rowHeads[rr].classList.toggle("is-sel", Number(rr) >= b.r1 && Number(rr) <= b.r2); });
      placeHandle();
      if (spillLine && spillSh) { spillLine(spillSh.block(key), cfg.cols, cfg.rows); }
      scroll.setAttribute("aria-activedescendant", tds[key].id);
      if (DOC.activeElement !== nameBox) { nameBox.value = boxLabel(); }
      if (!editing || editing.from !== "bar") { if (!editing) { bar.value = cells[key] || ""; } }
      bar.placeholder = homes[key] ? cells[homes[key]] || "" : "";   // a cell filled by TRANSPOSE shows that formula in grey, as in Excel
      bar.readOnly = locked(key);
      if (ribbon) { ribbon.refresh(); }
    }
    function keepInView(key) {
      var td = tds[key];
      if (!td) { return; }
      var fz = adv ? adv.frozen(key) : { h: 0, w: 0, row: false, col: false }, head = 26 + fz.h, left = 44 + fz.w + (adv ? adv.gutter() : 0);   // frozen rows and columns cover part of the view
      var t = td.offsetTop, b = t + td.offsetHeight, l = td.offsetLeft, rr = l + td.offsetWidth;
      if (fz.row) { /* a frozen row is always in view */ }
      else if (t - head < scroll.scrollTop) { scroll.scrollTop = t - head; }
      else if (b > scroll.scrollTop + scroll.clientHeight) { scroll.scrollTop = b - scroll.clientHeight; }
      if (fz.col) { return; }
      if (l - left < scroll.scrollLeft) { scroll.scrollLeft = l - left; }
      else if (rr > scroll.scrollLeft + scroll.clientWidth) { scroll.scrollLeft = rr - scroll.clientWidth; }
    }
    function extendTo(col, row) {
      ext.col = Math.max(1, Math.min(cfg.cols, col));
      ext.row = Math.max(1, Math.min(cfg.rows, row));
      markSel();
      keepInView(refKey(ext.col, ext.row));
      var b = box();
      say(boxName(b) + " selected (" + (b.r2 - b.r1 + 1) + " rows, " + (b.c2 - b.c1 + 1) + " columns).");
    }
    function select(col, row, quiet) {
      sel.col = Math.max(1, Math.min(cfg.cols, col));
      sel.row = Math.max(1, Math.min(cfg.rows, row));
      var mg = mergeAt(fmts, selKey());
      if (mg) { var a = parseRef(mg.anchor); sel.col = a.col; sel.row = a.row; }
      ext.col = sel.col; ext.row = sel.row;
      markSel();
      keepInView(selKey());
      var sp = !quiet && spillSh && ARR() ? spillSh.block(selKey()) : null;
      if (!quiet) { say(sp && sp.why ? sp.home + " shows #SPILL!." + ARR().words(sp.home, sp) : ""); }   // what is in the way
    }

    // --- Changing cells ---
    function setCell(key, raw, noUndo) {
      if (locked(key)) { return false; }
      var before = cells[key] || "";
      if (before === raw) { return true; }
      if (!noUndo) { undo.push([{ key: key, before: before }]); if (undo.length > 100) { undo.shift(); } }
      if (raw === "") { delete cells[key]; } else { cells[key] = raw; }
      paint();
      if (o.onChange) { o.onChange(edits()); }
      return true;
    }
    // Changes many cells as one action (one Ctrl+Z undoes it). changes: [[key, raw]] or [[key, raw, formats]] (paste and fill copy
    // formats too, as in Excel). Returns how many locked cells were skipped.
    function setMany(changes, force) {   // force: a sort, which moves locked cells too
      var group = [], skipped = 0;
      changes.forEach(function (ch) {
        if (locked(ch[0]) && !force) { skipped++; return; }
        var before = cells[ch[0]] || "";
        if (before !== ch[1]) {
          group.push({ key: ch[0], before: before });
          if (ch[1] === "") { delete cells[ch[0]]; } else { cells[ch[0]] = ch[1]; }
        }
        if (ch.length > 2 && JSON.stringify(fmts[ch[0]] || {}) !== JSON.stringify(ch[2] || {})) {
          group.push({ fkey: ch[0], fbefore: fmts[ch[0]] || null });
          if (ch[2] && Object.keys(ch[2]).length) { fmts[ch[0]] = Object.assign({}, ch[2]); } else { delete fmts[ch[0]]; }
        }
      });
      if (group.length) { undo.push(group); if (undo.length > 100) { undo.shift(); } paint(); if (o.onChange) { o.onChange(edits()); } }
      return skipped;
    }

    // --- Copy, paste and fill: each copied formula is moved by the distance from its old cell, as in Excel ---
    function fmtCopy(k) { var f = Object.assign({}, fmts[k] || {}); delete f.mg; return f; }   // a cell's formats, without a merge
    function shiftedNote(list) { return list.length === 1 && isFormula(list[0][1]) ? " " + list[0][0] + " holds " + list[0][1] + "." : ""; }
    function doCopy() {
      if (editing && !commit()) { return; }
      var b = box(), raws = [], fms = [];
      for (var r = b.r1; r <= b.r2; r++) {
        var line = [], fl = [];
        for (var c = b.c1; c <= b.c2; c++) { line.push(cells[refKey(c, r)] || ""); fl.push(fmtCopy(refKey(c, r))); }
        raws.push(line); fms.push(fl);
      }
      clip = { c1: b.c1, r1: b.r1, w: b.c2 - b.c1 + 1, h: b.r2 - b.r1 + 1, raws: raws, fmts: fms, s: adv ? adv.active() : 0 };
      markSel();
      say("Copied " + boxName(b) + ". Pick where it goes, then press " + (coarse ? "Paste" : "Ctrl + V") + ".");
    }
    function doPaste() {
      if (!clip) { say("Copy a cell first" + (coarse ? " with the Copy button." : " with Ctrl + C."), true); return; }
      if (editing && !commit()) { return; }
      var b = box(), list = [];
      var w = clip.w, h = clip.h;
      if (w === 1 && h === 1) { w = b.c2 - b.c1 + 1; h = b.r2 - b.r1 + 1; }   // one cell pasted into every selected cell
      for (var r = 0; r < h; r++) {
        for (var c = 0; c < w; c++) {
          var tc = b.c1 + c, tr = b.r1 + r;
          if (tc > cfg.cols || tr > cfg.rows) { continue; }
          var sr = r % clip.h, sc = c % clip.w;
          list.push([refKey(tc, tr), shiftFormula(clip.raws[sr][sc], tc - (clip.c1 + sc), tr - (clip.r1 + sr)), clip.fmts[sr][sc]]);
        }
      }
      var skipped = setMany(list);
      var last = list.length ? parseRef(list[list.length - 1][0]) : sel;
      ext.col = last.col; ext.row = last.row;
      markSel();
      var where = boxName(box());
      say(skipped ? "Pasted, but " + skipped + " locked cell" + (skipped > 1 ? "s were" : " was") + " skipped." : "Pasted into " + where + "." + shiftedNote(list), !!skipped);
    }
    /* Copies the first row (dir "down") or first column (dir "right") of the range c1..c2, r1..r2 into the rest of it.
       Formulas move by the distance copied. */
    function fillBox(b, dir) {
      var list = [];
      for (var r = b.r1; r <= b.r2; r++) {
        for (var c = b.c1; c <= b.c2; c++) {
          var src = dir === "down" ? refKey(c, b.r1) : dir === "up" ? refKey(c, b.r2) : dir === "right" ? refKey(b.c1, r) : refKey(b.c2, r);
          var s0 = parseRef(src);
          if (s0.col === c && s0.row === r) { continue; }
          list.push([refKey(c, r), shiftFormula(cells[src] || "", c - s0.col, r - s0.row), fmtCopy(src)]);
        }
      }
      if (!list.length) { return false; }
      var skipped = setMany(list);
      sel.col = b.c1; sel.row = b.r1; ext.col = b.c2; ext.row = b.r2;
      if (dir === "up") { sel.row = b.r2; ext.row = b.r1; }
      if (dir === "left") { sel.col = b.c2; ext.col = b.c1; }
      markSel();
      var from = dir === "down" ? refKey(b.c1, b.r1) : dir === "right" ? refKey(b.c1, b.r1) : dir === "up" ? refKey(b.c1, b.r2) : refKey(b.c2, b.r1);
      var newCells = list.map(function (x) { return x[0]; });
      say(skipped ? "Filled, but " + skipped + " locked cell" + (skipped > 1 ? "s were" : " was") + " skipped."
        : "Filled " + newCells[0] + (newCells.length > 1 ? " to " + newCells[newCells.length - 1] : "") + " from " + from + "." + shiftedNote(list.slice(-1)), !!skipped);
      return true;
    }
    function hasValue(c, r) { return c >= 1 && c <= cfg.cols && r >= 1 && r <= cfg.rows && (cells[refKey(c, r)] || "") !== ""; }
    // How far a fill goes on its own: down to the last row of data in the next column, or right to the last heading in the row above
    function autoEnd(dir) {
      var c = sel.col, r = sel.row, n = 0;
      if (dir === "down") {
        var side = hasValue(c - 1, r + 1) ? c - 1 : c + 1;
        while (r + n + 1 <= cfg.rows && hasValue(side, r + n + 1) && !locked(refKey(c, r + n + 1))) { n++; }
      } else {
        while (c + n + 1 <= cfg.cols && hasValue(c + n + 1, r - 1) && !locked(refKey(c + n + 1, r))) { n++; }
      }
      return n;
    }
    // Ctrl + D, Ctrl + R and the Fill buttons. One cell picked: Ctrl + D copies the cell above (as in Excel); the buttons fill to the end of the table.
    function fillCmd(dir, fromButton) {
      if (editing && !commit()) { return; }
      var b = box();
      var many = dir === "down" ? b.r2 > b.r1 : b.c2 > b.c1;
      if (many) { fillBox(b, dir); return; }
      if (fromButton) {
        var n = autoEnd(dir);
        if (!n) {
          say(dir === "down" ? "There is nothing to fill below. Fill down copies to the last row of the table next to it." : "There is nothing to fill to the right. Fill right copies along to the last heading above.", true);
          return;
        }
        fillBox(dir === "down" ? { c1: b.c1, c2: b.c2, r1: b.r1, r2: b.r1 + n } : { c1: b.c1, c2: b.c1 + n, r1: b.r1, r2: b.r2 }, dir);
        return;
      }
      if (dir === "down" ? b.r1 === 1 : b.c1 === 1) { say("There is no cell " + (dir === "down" ? "above" : "to the left") + " to copy.", true); return; }
      var big = dir === "down" ? { c1: b.c1, c2: b.c2, r1: b.r1 - 1, r2: b.r2 } : { c1: b.c1 - 1, c2: b.c2, r1: b.r1, r2: b.r2 };
      fillBox(big, dir);
      sel.col = b.c1; sel.row = b.r1; ext.col = b.c2; ext.row = b.r2;
      markSel();
    }
    Object.keys(fillBtns).forEach(function (k) {
      fillBtns[k].addEventListener("click", function () {
        if (editing && !commit()) { return; }
        if (k === "copy") { doCopy(); } else if (k === "paste") { doPaste(); } else { fillCmd(k, true); }
      });
    });
    function lockedMsg(key) { if (adv && adv.blocks(key)) { adv.blockedMsg(); return; } say(key + " is part of the task, so it is locked. Pick another cell.", true); }

    function placeInput() {
      var td = tds[editing.key];
      cellIn.style.left = td.offsetLeft + "px";
      cellIn.style.top = td.offsetTop + "px";
      cellIn.style.minWidth = td.offsetWidth + "px";
      cellIn.style.height = td.offsetHeight + "px";
    }
    function startEdit(mode, first, from) {
      var key = selKey();
      if (locked(key)) { lockedMsg(key); return false; }
      if (clip) { clip = null; }
      ext.col = sel.col; ext.row = sel.row;
      editing = { key: key, mode: mode, from: from || "cell", before: cells[key] || "" };
      var text = first != null ? first : (cells[key] || "");
      bar.value = text;
      if (editing.from === "cell") {
        cellIn.hidden = false;
        cellIn.value = text;
        placeInput();
        cellIn.focus({ preventScroll: true });
        liftAboveKeyboard();
        var end = cellIn.value.length;
        try { cellIn.setSelectionRange(end, end); } catch (e) { /* some inputs do not allow it */ }
      }
      root.classList.add("is-editing");
      placeHandle();
      say(mode === "edit" ? "Editing " + key + ". Press Enter to keep the change or Esc to cancel." : "");
      return true;
    }
    function current() { return editing.from === "bar" ? bar.value : cellIn.value; }
    // Finishes typing. Returns false if Excel would refuse the formula (the typing box stays open with a message).
    function commit(force) {   // force: the answer to a Warning or Information alert was to keep the entry
      if (!editing) { return true; }
      if (alerting && !force) { return false; }   // an error alert is waiting for an answer
      var raw = current();
      var prob = syntaxProblem(raw);
      if (prob) { say("There's a problem with this formula. " + prob, true); return false; }
      if (adv && adv.tidy) {   // Excel tables: checks and tidies references such as [@Price]
        var td0 = adv.tidy(editing.key, raw);
        if (td0.why) { say("There's a problem with this formula. " + td0.why, true); return false; }
        raw = td0.raw;
      }
      var key = editing.key, rule = force || raw === "" ? null : dvAt(dv, key);
      if (rule && raw !== editing.before) {   // data validation checks what was typed, before it goes into the cell
        var tryCells = Object.assign({}, cells);
        tryCells[key] = raw;
        var trySh = makeSheet(tryCells, names, cfg.other, off);
        if (!dvPass(rule, trySh.value(key), trySh)) { openAlert(rule, key, raw); return false; }
      }
      var editing0 = editing.before;
      editing = null;
      cellIn.hidden = true;
      root.classList.remove("is-editing");
      if (second) { second.show(false); }   // as in Excel: Enter goes back to the sheet with the formula
      syncRef();
      var auto = adv && raw !== editing0 ? adv.entryFmt(key, raw) : null;   // =DATE(...) makes the cell a date, as in Excel
      if (auto) { setMany([[key, raw, auto]]); } else { setCell(key, raw); }
      bar.value = cells[selKey()] || "";
      var v = seenSheet().value(key);
      if (raw !== "") { say(key + " now shows " + ((dateKind(effFmt(fmts[key], raw)) ? fmtValue(v, fmts[key], raw) : display(v)) || "nothing") + (isFormula(raw) ? " (formula " + raw + ")" : "") + "." + (ARR() && isFormula(raw) ? ARR().words(key, seenSheet().block(key)) : "")); }
      if (adv && adv.typed) { adv.typed(key, raw, editing0); }   // Excel tables grow and fill their columns by themselves
      return true;
    }
    function cancel() {
      if (!editing) { return; }
      if (alerting) { alerting = false; closePanel(false); }
      editing = null;
      cellIn.hidden = true;
      root.classList.remove("is-editing");
      if (second) { second.show(false); }
      syncRef();
      bar.value = cells[selKey()] || "";
      placeHandle();
      say("Cancelled. The cell is as it was.");
    }
    function move(dc, dr) {
      var mg = mergeAt(fmts, selKey()), c = sel.col + dc, r = sel.row + dr;
      if (mg) { if (dc > 0) { c = mg.box.c2 + 1; } if (dc < 0) { c = mg.box.c1 - 1; } if (dr > 0) { r = mg.box.r2 + 1; } if (dr < 0) { r = mg.box.r1 - 1; } }
      while (dr && hidden[r]) { r += dr > 0 ? 1 : -1; }   // arrow keys and Enter jump over rows a filter hides
      if (r < 1 || r > cfg.rows) { r = sel.row; }
      select(c, r);
    }
    function focusGrid() { scroll.focus({ preventScroll: true }); }

    // A cell reference is put into a formula when you click a cell while typing it, as in Excel
    function pointing() {
      if (!editing) { return false; }
      var t = current();
      if (t.charAt(0) !== "=") { return false; }
      var box = editing.from === "bar" ? bar : cellIn;
      var at = box.selectionStart == null ? t.length : box.selectionStart;
      return /[=+\-*/^&(,:<>]\s*$/.test(t.slice(0, at));
    }
    /* Where the next reference goes: at the caret after ( , + and so on, or over the reference that was just put in (so a wrong drag can
       be done again). null means the caret is not at a place for a reference. */
    var lastRef = null;   // the reference just put in: { a, p } is its place in the text and value is the whole text
    function refSpot() {
      if (!editing) { return null; }
      var box = editing.from === "bar" ? bar : cellIn, t = box.value;
      var a = box.selectionStart == null ? t.length : box.selectionStart, b = box.selectionEnd == null ? a : box.selectionEnd;
      if (lastRef && lastRef.value === t && a === lastRef.p && b === a) { return { a: lastRef.a, b: lastRef.p }; }
      return pointing() ? { a: a, b: b } : null;
    }
    // Puts text (B2 or B2:B7) at the spot in the box being typed in, and marks the cells of range b
    function putRef(text, spot, b) {
      var box = editing.from === "bar" ? bar : cellIn, t = box.value, p = spot.a + text.length;
      box.value = t.slice(0, spot.a) + text + t.slice(spot.b);
      box.focus({ preventScroll: true });
      try { box.setSelectionRange(p, p); } catch (e) { /* ignore */ }
      if (box === cellIn) { bar.value = box.value; } else if (!cellIn.hidden) { cellIn.value = box.value; }
      lastRef = { a: spot.a, p: p, value: box.value };
      Object.keys(tds).forEach(function (k) { tds[k].classList.toggle("is-refsel", !!b && inBox(b, k)); });
      if (second) { second.mark(null); }
      syncRef();
    }
    // Keeps the marked cells and the "is-pointing" class (a finger drags a range instead of scrolling) in step with the typing
    function syncRef() {
      var spot = refSpot();
      if (lastRef && (!editing || current() !== lastRef.value)) {
        lastRef = null;
        Object.keys(tds).forEach(function (k) { tds[k].classList.remove("is-refsel"); });
        if (second) { second.mark(null); }
      }
      root.classList.toggle("is-pointing", !!spot);
    }
    function refWord(b) {
      var sp = spillSh && ARR() ? spillSh.block(refKey(b.c1, b.r1)) : null;   // all the answers of one formula: D2#, as in Excel
      if (sp && !sp.why && boxText(sp.box) === boxName(b) && b.r2 - b.r1 + b.c2 - b.c1 > 0) { return sp.home + "#"; }
      return adv && adv.word && adv.word(b, editing.key) || boxName(b);
    }   // B2, or [@Price] in an Excel table
    function insertRef(key) {
      var at = parseRef(key), b = { c1: at.col, c2: at.col, r1: at.row, r2: at.row };
      putRef(refWord(b), refSpot(), b);
    }
    if (adv) { [cellIn, bar].forEach(function (x) { x.addEventListener("keydown", function (e) { if (e.key === "F4") { e.preventDefault(); adv.f4(); } }); }); }
    [cellIn, bar].forEach(function (box) {
      ["input", "keyup", "click", "focus"].forEach(function (ev) { box.addEventListener(ev, syncRef); });
    });

    /* Phones and tablets: once the keyboard is up, the page scrolls smoothly so the formula bar sits under the header. A cell low in a
       tall sheet scrolls further, until it has two rows of space between it and the keyboard. */
    function liftAboveKeyboard() {
      if (!coarse || !kit.waitForSettle) { return; }
      kit.waitForSettle(function () {
        var box = DOC.activeElement;
        if (box !== cellIn && box !== bar) { return; }
        var vv = window.visualViewport, head = DOC.querySelector(".site-header");
        var top = Math.max(vv ? vv.offsetTop : 0, head ? head.getBoundingClientRect().bottom : 0) + 12;
        var bottom = vv ? vv.offsetTop + vv.height : window.innerHeight;
        if (head && bar.getBoundingClientRect().top < top - 8) { top = Math.max(top, head.offsetHeight + 12); }   // scrolling up brings the hidden header back, so leave room for it
        var move = bar.getBoundingClientRect().top - top;
        if (box === cellIn) {
          var c = cellIn.getBoundingClientRect();
          move = Math.max(move, c.bottom + 2 * c.height - bottom);
          move = Math.min(move, c.top - top);   // never so far that the cell goes under the header
        }
        if (Math.abs(move) > 8) { window.scrollBy({ top: move, behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
      });
    }
    [cellIn, bar].forEach(function (box) {
      box.addEventListener("pointerup", liftAboveKeyboard);   // a tap in the box, also when the keyboard was closed with the box still picked
    });

    // --- Mouse and touch on the grid ---
    var lastTap = { key: "", t: 0 };
    scroll.addEventListener("click", function (e) {
      var td = e.target.closest && e.target.closest("td.xl-cell");
      if (refDragged) { refDragged = false; return; }   // the end of a drag that put a range in a formula
      if (!td || e.target === cellIn) { return; }
      var key = td.getAttribute("data-key");
      if (editing && pointing() && key !== editing.key) { insertRef(key); return; }
      if (e.target.closest(".xl-dvarrow")) {   // the arrow of a drop-down list
        if (editing && !commit()) { return; }
        dragged = false;
        openDropList();
        return;
      }
      if (e.target.closest(".xl-farrow")) {   // a filter arrow opens its menu
        if (editing && !commit()) { return; }
        var fr = parseRef(key);
        dragged = false;
        select(fr.col, fr.row, true);
        openFilterMenu(fr.col);
        return;
      }
      if (editing && !commit()) { return; }
      var r = parseRef(key);
      if (dragged) { dragged = false; focusGrid(); return; }
      if (e.shiftKey && !coarse) { extendTo(r.col, r.row); focusGrid(); return; }
      var again = key === selKey();
      select(r.col, r.row);
      var now = Date.now();
      if (coarse && again && now - lastTap.t > 350) { startEdit("edit"); }   // phones and tablets: tap the picked cell again to type
      else if (!coarse) { focusGrid(); }
      lastTap = { key: key, t: now };
    });
    // While a formula is typed, pressing on a cell must not take the focus away: losing it would finish the entry in the middle of a drag
    scroll.addEventListener("mousedown", function (e) {
      if (e.button === 0 && e.target !== cellIn && refSpot() && e.target.closest("td.xl-cell")) { e.preventDefault(); }
    });
    scroll.addEventListener("contextmenu", function (e) {   // phones: a press and hold before a drag must not open a menu
      if (coarse && refSpot() && e.target.closest("td.xl-cell")) { e.preventDefault(); }
    });
    // Dragging across cells while a formula is typed puts the range in, as in Excel: =SUM( then a drag from B2 to B7 gives =SUM(B2:B7
    var refDragged = false;
    scroll.addEventListener("pointerdown", function (e) {
      refDragged = false;
      var spot = e.button === 0 && e.isPrimary !== false && e.target !== cellIn ? refSpot() : null;
      var start = spot ? cellAt(e.clientX, e.clientY) : null;
      if (!start || refKey(start.col, start.row) === editing.key || current().charAt(spot.a - 1) === ":") { return; }
      var last = start;
      function mv(ev) {
        if (ev.pointerId !== e.pointerId) { return; }
        var at = editing ? cellAt(ev.clientX, ev.clientY) : null;
        if (!at || (at.col === last.col && at.row === last.row)) { return; }
        last = at;
        refDragged = true;
        var b = { c1: Math.min(start.col, at.col), c2: Math.max(start.col, at.col), r1: Math.min(start.row, at.row), r2: Math.max(start.row, at.row) };
        putRef(refWord(b), spot, b);
        spot = { a: lastRef.a, b: lastRef.p };   // the next move replaces this range
        keepInView(refKey(at.col, at.row));
        var h = b.r2 - b.r1 + 1, w = b.c2 - b.c1 + 1;
        say(boxName(b) + " is in the formula (" + h + (h === 1 ? " row, " : " rows, ") + w + (w === 1 ? " column)." : " columns)."));
      }
      function up(ev) {
        if (ev.pointerId !== e.pointerId) { return; }
        DOC.removeEventListener("pointermove", mv);
        DOC.removeEventListener("pointerup", up);
        DOC.removeEventListener("pointercancel", up);
      }
      DOC.addEventListener("pointermove", mv);
      DOC.addEventListener("pointerup", up);
      DOC.addEventListener("pointercancel", up);
    });
    // A mouse drag across cells selects a range. On a touch screen, press and hold a cell (about 0.4 seconds), then drag to select;
    // a quick swipe still scrolls the sheet, because the hold must come before any movement
    var dragged = false, holding = false;   // holding: a finger has been held on a cell and is now selecting
    // The browser decides to scroll from touchmove, so it is stopped here, only while selecting (passive: false lets it be stopped)
    scroll.addEventListener("touchmove", function (e) { if (holding && e.cancelable) { e.preventDefault(); } }, { passive: false });
    scroll.addEventListener("contextmenu", function (e) { if (holding) { e.preventDefault(); } });   // no press-and-hold menu
    function cellAt(x, y) { var el = DOC.elementFromPoint(x, y); var td = el && el.closest && el.closest("td.xl-cell"); return td && tds[td.getAttribute("data-key")] === td ? parseRef(td.getAttribute("data-key")) : null; }
    scroll.addEventListener("pointerdown", function (e) {
      if (e.button !== 0 || editing || e.shiftKey || e.target === handle) { return; }
      var touch = e.pointerType !== "mouse";
      if (touch && !coarse) { return; }
      var start = cellAt(e.clientX, e.clientY);
      if (!start) { return; }
      dragged = false;
      var pid = e.pointerId, x0 = e.clientX, y0 = e.clientY, timer = null;
      function begin() { dragged = true; holding = touch; select(start.col, start.row, true); }
      function done() {
        clearTimeout(timer); holding = false;
        DOC.removeEventListener("pointermove", mv); DOC.removeEventListener("pointerup", up); DOC.removeEventListener("pointercancel", up);
      }
      function mv(ev) {
        if (ev.pointerId !== pid) { return; }
        if (touch && !dragged) { if (Math.hypot(ev.clientX - x0, ev.clientY - y0) > 8) { done(); } return; }   // moved before the hold: a scroll
        var at = cellAt(ev.clientX, ev.clientY);
        if (!at || (at.col === ext.col && at.row === ext.row)) { return; }
        if (!dragged) { begin(); }
        extendTo(at.col, at.row);
      }
      function up(ev) { if (ev.pointerId !== pid) { return; } done(); if (dragged) { focusGrid(); } }
      if (touch) { timer = setTimeout(begin, 400); }
      DOC.addEventListener("pointermove", mv);
      DOC.addEventListener("pointerup", up);
      DOC.addEventListener("pointercancel", up);
    });
    // Dragging the fill handle copies the selection down, up, left or right; a double-click fills down to the end of the table
    handle.addEventListener("pointerdown", function (e) {
      e.preventDefault();
      e.stopPropagation();
      var b0 = box(), plan = null;
      handle.setPointerCapture(e.pointerId);
      function preview() { Object.keys(tds).forEach(function (k) { tds[k].classList.toggle("is-fillprev", !!plan && inBox(plan.b, k) && !inBox(b0, k)); }); }
      function mv(ev) {
        var at = cellAt(ev.clientX, ev.clientY);
        if (!at) { return; }
        var down = at.row - b0.r2, up2 = b0.r1 - at.row, right = at.col - b0.c2, left = b0.c1 - at.col;
        var best = Math.max(down, up2, right, left);
        plan = null;
        if (best > 0) {
          if (best === down) { plan = { dir: "down", b: { c1: b0.c1, c2: b0.c2, r1: b0.r1, r2: at.row } }; }
          else if (best === right) { plan = { dir: "right", b: { c1: b0.c1, c2: at.col, r1: b0.r1, r2: b0.r2 } }; }
          else if (best === up2) { plan = { dir: "up", b: { c1: b0.c1, c2: b0.c2, r1: at.row, r2: b0.r2 } }; }
          else { plan = { dir: "left", b: { c1: at.col, c2: b0.c2, r1: b0.r1, r2: b0.r2 } }; }
        }
        preview();
        keepInView(refKey(at.col, at.row));
      }
      function up() {
        handle.removeEventListener("pointermove", mv);
        handle.removeEventListener("pointerup", up);
        handle.removeEventListener("pointercancel", up);
        var p = plan; plan = null; preview();
        if (p) { fillMulti(b0, p); }
        focusGrid();
      }
      handle.addEventListener("pointermove", mv);
      handle.addEventListener("pointerup", up);
      handle.addEventListener("pointercancel", up);
    });
    // A selection of several rows filled down repeats them as a block (the top row is not the only source)
    function fillMulti(b0, p) {
      var h = b0.r2 - b0.r1 + 1, w = b0.c2 - b0.c1 + 1;
      if ((p.dir === "down" || p.dir === "up") && h === 1 || (p.dir === "right" || p.dir === "left") && w === 1) { fillBox(p.b, p.dir); return; }
      var list = [];
      for (var r = p.b.r1; r <= p.b.r2; r++) {
        for (var c = p.b.c1; c <= p.b.c2; c++) {
          if (inBox(b0, refKey(c, r))) { continue; }
          var sr = b0.r1 + ((r - b0.r1) % h + h) % h, sc = b0.c1 + ((c - b0.c1) % w + w) % w;
          list.push([refKey(c, r), shiftFormula(cells[refKey(sc, sr)] || "", c - sc, r - sr), fmtCopy(refKey(sc, sr))]);
        }
      }
      var skipped = setMany(list);
      sel.col = p.b.c1; sel.row = p.b.r1; ext.col = p.b.c2; ext.row = p.b.r2;
      markSel();
      say(skipped ? "Filled, but " + skipped + " locked cell" + (skipped > 1 ? "s were" : " was") + " skipped." : "Filled " + boxName(p.b) + ".", !!skipped);
    }
    handle.addEventListener("dblclick", function (e) { e.stopPropagation(); fillCmd("down", true); });
    scroll.addEventListener("dblclick", function (e) {
      var td = e.target.closest && e.target.closest("td.xl-cell");
      if (!td || coarse) { return; }
      var r = parseRef(td.getAttribute("data-key"));
      select(r.col, r.row);
      startEdit("edit");
    });

    // --- Keys on the grid ---
    var escaped = false;   // Esc, then Tab, leaves the sheet
    scroll.addEventListener("keydown", function (e) {
      if (e.target !== scroll) { return; }
      var k = e.key, ctrl = e.ctrlKey || e.metaKey;
      if (editing) {   // an unfinished entry is still open: Esc cancels it, any other key goes back to its box
        if (k === "Escape") { e.preventDefault(); cancel(); }
        else if (k !== "Tab") { (editing.from === "bar" ? bar : cellIn).focus({ preventScroll: true }); }
        return;
      }
      if (ctrl && !e.shiftKey && (k === "p" || k === "P") && cfg.page) { e.preventDefault(); openPreview(); return; }
      if (ctrl && e.shiftKey && (k === "L" || k === "l") && cfg.sort) { e.preventDefault(); toggleFilter(); return; }
      if (e.altKey && k === "F1" && cfg.charts) { e.preventDefault(); insertChart("column"); return; }
      if (e.altKey && k === "ArrowDown" && tds[selKey()].classList.contains("has-farrow")) { e.preventDefault(); openFilterMenu(sel.col); return; }
      if (e.altKey && k === "ArrowDown" && listHere()) { e.preventDefault(); openDropList(); return; }
      if (ctrl && !e.altKey && cfg.ribbon && formatKey(e)) { e.preventDefault(); return; }
      if (ctrl && !e.shiftKey && k === ";") {   // Ctrl + ; types today's date
        e.preventDefault();
        if (locked(selKey())) { lockedMsg(selKey()); } else { setCell(selKey(), todayText()); say(selKey() + " now holds today's date."); }
        return;
      }
      if (ctrl && (k === "`" || e.code === "Backquote")) { e.preventDefault(); toggleShow(); return; }
      if (ctrl && (k === "z" || k === "Z")) { e.preventDefault(); doUndo(); return; }
      if (ctrl && !e.altKey && /^[cvdr]$/i.test(k)) {
        e.preventDefault();
        var low = k.toLowerCase();
        if (low === "c") { doCopy(); } else if (low === "v") { doPaste(); } else { fillCmd(low === "d" ? "down" : "right", false); }
        return;
      }
      if (e.shiftKey && /^Arrow/.test(k)) {
        e.preventDefault();
        extendTo(ext.col + (k === "ArrowLeft" ? -1 : k === "ArrowRight" ? 1 : 0), ext.row + (k === "ArrowUp" ? -1 : k === "ArrowDown" ? 1 : 0));
        return;
      }
      if (k === "Escape") {
        escaped = true;
        if (clip) { clip = null; markSel(); say("Copy cancelled. Press Tab to move to the buttons under the sheet."); return; }
        say("Press Tab to move to the buttons under the sheet."); return;
      }
      if (k === "Tab") {
        if (escaped) { escaped = false; return; }
        e.preventDefault(); move(e.shiftKey ? -1 : 1, 0); return;
      }
      escaped = false;
      if (k === "ArrowUp") { e.preventDefault(); move(0, -1); }
      else if (k === "ArrowDown") { e.preventDefault(); move(0, 1); }
      else if (k === "ArrowLeft") { e.preventDefault(); move(-1, 0); }
      else if (k === "ArrowRight") { e.preventDefault(); move(1, 0); }
      else if (k === "Enter") { e.preventDefault(); move(0, e.shiftKey ? -1 : 1); }
      else if (k === "Home") { e.preventDefault(); select(1, ctrl ? 1 : sel.row); }
      else if (k === "F2" || (e.ctrlKey && (k === "u" || k === "U"))) { e.preventDefault(); startEdit("edit"); }
      else if (k === "Delete") {
        e.preventDefault();
        if (locked(selKey())) { lockedMsg(selKey()); } else if (cells[selKey()]) { setCell(selKey(), ""); say(selKey() + " is now empty."); }
      } else if (k === "Backspace") {
        e.preventDefault();
        if (startEdit("enter", "")) { bar.value = ""; }
      } else if (k.length === 1 && !ctrl && !e.altKey) {
        e.preventDefault();
        startEdit("enter", k);
      }
    });

    // --- Keys in the typing box over a cell ---
    cellIn.addEventListener("input", function () { bar.value = cellIn.value; });
    cellIn.addEventListener("keydown", function (e) {
      var k = e.key;
      if (k === "Enter") { e.preventDefault(); if (commit()) { move(0, e.shiftKey ? -1 : 1); if (!coarse) { focusGrid(); } } }
      else if (k === "Tab") { e.preventDefault(); if (commit()) { move(e.shiftKey ? -1 : 1, 0); focusGrid(); } }
      else if (k === "Escape") { e.preventDefault(); cancel(); focusGrid(); }
      else if (editing && editing.mode === "enter" && /^Arrow/.test(k) && !pointing()) {   // Enter mode: an arrow finishes the entry and moves, as in Excel
        e.preventDefault();
        if (commit()) { move(k === "ArrowLeft" ? -1 : k === "ArrowRight" ? 1 : 0, k === "ArrowUp" ? -1 : k === "ArrowDown" ? 1 : 0); focusGrid(); }
      } else if (k === "F2" && editing) { e.preventDefault(); editing.mode = editing.mode === "edit" ? "enter" : "edit"; }
    });
    cellIn.addEventListener("blur", function () {
      setTimeout(function () {   // tapping elsewhere finishes the entry (but not a click on a cell while pointing, handled above)
        if (editing && editing.from === "cell" && DOC.activeElement !== cellIn && DOC.activeElement !== bar) { commit(); }   // an unfinished formula stays in the box, with the reason why
      }, 150);
    });

    // --- The formula bar ---
    bar.addEventListener("focus", function () {
      if (editing && editing.from === "cell") { editing.from = "bar"; editing.mode = "edit"; cellIn.hidden = true; return; }
      if (!editing) {
        if (second) { second.show(false); }
        if (locked(selKey())) { lockedMsg(selKey()); return; }
        editing = { key: selKey(), mode: "edit", from: "bar", before: cells[selKey()] || "" };
        root.classList.add("is-editing");
      }
    });
    bar.addEventListener("input", function () {
      if (!editing && !locked(selKey())) { editing = { key: selKey(), mode: "edit", from: "bar", before: cells[selKey()] || "" }; root.classList.add("is-editing"); }
    });
    bar.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); if (commit()) { if (kit.closeKeyboard && coarse) { kit.closeKeyboard(); } else { move(0, 1); focusGrid(); } } }
      else if (e.key === "Escape") { e.preventDefault(); cancel(); focusGrid(); }
      else if (e.key === "Tab" && editing) { e.preventDefault(); if (commit()) { move(e.shiftKey ? -1 : 1, 0); focusGrid(); } }
    });
    bar.addEventListener("blur", function () {
      setTimeout(function () { if (editing && editing.from === "bar" && DOC.activeElement !== bar) { commit(); } }, 150);
    });

    // --- The Name Box: type B3 and press Enter to go there ---
    nameBox.addEventListener("focus", function () { nameBox.select(); });
    // The Name Box is read on Enter (keydown) and on change, because some phone keyboards do not send an Enter key press
    function goNameBox() {
        var typed = nameBox.value.trim(), nb = boxOf(typed);
        if (!nb && cfg.names) {   // not a cell reference: a name that exists goes to its cells, a new name names the selected cells
          if (editing && !commit()) { return; }
          var known = findName(names, typed);
          if (known !== null) { goName(known); focusGrid(); }
          else if (defineName(typed, box())) { focusGrid(); }
          return;
        }
        if (!nb) { say("Type a cell reference such as B3, or a range such as A1:D1, then press Enter.", true); return; }
        if (nb.c2 > cfg.cols || nb.r2 > cfg.rows) { say("This practice sheet only goes up to " + refKey(cfg.cols, cfg.rows) + ".", true); return; }
        if (editing && !commit()) { return; }
        if (second) { second.show(false); }
        select(nb.c1, nb.r1);
        if (nb.c2 > nb.c1 || nb.r2 > nb.r1) { extendTo(nb.c2, nb.r2); nameBox.value = boxText(nb); } else { say("Moved to " + selKey() + "."); }
        focusGrid();
    }
    nameBox.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.keyCode === 13) { e.preventDefault(); goNameBox(); }
      else if (e.key === "Escape") { nameBox.value = boxLabel(); focusGrid(); }
    });
    nameBox.addEventListener("change", function () { if (DOC.activeElement === nameBox) { goNameBox(); } });
    nameBox.addEventListener("blur", function () { nameBox.value = boxLabel(); });

    // --- Column widths: drag the line at the right of a column letter, or double-click it to fit ---
    var measure = null;
    function textWidth(t, bold) {
      measure = measure || DOC.createElement("canvas").getContext("2d");
      var st = window.getComputedStyle(tds.A1);
      measure.font = (bold ? "700 " : "400 ") + st.fontSize + " " + st.fontFamily;
      return measure.measureText(t).width;
    }
    function autofit(L) {
      var w = 0;
      for (var rr = 1; rr <= cfg.rows; rr++) {
        var key = L + rr;
        var text = tds[key].firstChild.textContent;
        if (text) { w = Math.max(w, textWidth(text, !!(fmts[key] || {}).b)); }
      }
      widths[L] = Math.max(MIN_W, Math.min(MAX_W, Math.ceil(w + 18)));
      if (cfg.page) { keepWidth(L); }
      paint();
      say("Column " + L + " now fits its widest entry.");
    }
    function keepWidth(L) {   // on a page sheet the width is part of the task, so it is saved
      pg.w[L] = Math.round(widths[L]);
      if (o.onChange) { o.onChange(edits()); }
    }
    table.addEventListener("dblclick", function (e) { var g = e.target.closest && e.target.closest(".xl-grip"); if (g) { e.stopPropagation(); autofit(g.getAttribute("data-col")); } });
    table.addEventListener("pointerdown", function (e) {
      var g = e.target.closest && e.target.closest(".xl-grip");
      if (!g) { return; }
      e.preventDefault();
      var L = g.getAttribute("data-col"), x0 = e.clientX, w0 = widths[L], moved = false;
      var taps = g._taps || 0;
      g.setPointerCapture(e.pointerId);
      function mv(ev) { var w = Math.max(MIN_W, Math.min(MAX_W, w0 + ev.clientX - x0)); if (Math.abs(ev.clientX - x0) > 3) { moved = true; } if (w !== widths[L]) { widths[L] = w; paint(); } }
      function up() {
        g.removeEventListener("pointermove", mv);
        g.removeEventListener("pointerup", up);
        g.removeEventListener("pointercancel", up);
        if (moved && cfg.page) { keepWidth(L); }
        if (moved) { say("Column " + L + " is now " + Math.round(widths[L]) + " pixels wide."); g._taps = 0; return; }
        if (coarse) {   // a double tap fits the column on a touch screen
          g._taps = taps + 1;
          clearTimeout(g._tt);
          if (g._taps >= 2) { g._taps = 0; autofit(L); } else { g._tt = setTimeout(function () { g._taps = 0; }, 400); }
        }
      }
      g.addEventListener("pointermove", mv);
      g.addEventListener("pointerup", up);
      g.addEventListener("pointercancel", up);
    });

    // --- Show formulas and undo ---
    function toggleShow() {
      showF = !showF;
      preview.hidden = true;
      showBtn.setAttribute("aria-pressed", showF ? "true" : "false");
      showBtn.textContent = showF ? "Show results" : "Show formulas";
      root.classList.toggle("xl--formulas", showF);
      paint();
      say(showF ? "The cells now show what was typed, including formulas." : "The cells now show results.");
    }
    showBtn.addEventListener("click", toggleShow);
    // Insert Row / Insert Column / Delete Row / Delete Column for the selected cell (cfg.insdel). One snapshot makes it one Ctrl + Z.
    function doInsDel(axis, kind) {
      if (editing) { cancel(); }
      var at = axis === "row" ? sel.row : sel.col;
      undo.push([{ snap: true, cells: JSON.parse(JSON.stringify(cells)), fmts: JSON.parse(JSON.stringify(fmts)), names0: JSON.parse(JSON.stringify(names)) }]);
      if (undo.length > 100) { undo.shift(); }
      insDelCells({ cells: cells, fmts: fmts }, axis, at, kind, cfg.cols, cfg.rows);
      names = adjustNames(names, axis, at, kind);
      paint();
      if (o.onChange) { o.onChange(edits()); }
      var nm = axis === "row" ? "row " + at : "column " + numToCol(at), dir = axis === "row" ? (kind === "ins" ? "down" : "up") : (kind === "ins" ? "right" : "left");
      var broken = Object.keys(cells).some(function (k) { return /#REF!/.test(cells[k]); });
      say((kind === "ins" ? "Inserted a new blank " + nm + ". The cells that were there moved " + dir + "." : "Deleted " + nm + ". The cells after it moved " + dir + ".")
        + (broken ? " A formula needed a cell that is gone, so it now shows #REF!." : ""), broken);
    }
    function doUndo() {
      var u = undo.pop();
      if (!u) { say("Nothing to undo."); return; }
      if (adv) { adv.go(u.sheet, true); }
      if (u[0].snap) {
        Object.keys(cells).forEach(function (k) { delete cells[k]; });
        Object.keys(fmts).forEach(function (k) { delete fmts[k]; });
        Object.keys(u[0].cells).forEach(function (k) { cells[k] = u[0].cells[k]; });
        Object.keys(u[0].fmts).forEach(function (k) { fmts[k] = u[0].fmts[k]; });
        names = JSON.parse(JSON.stringify(u[0].names0 || {}));
        if ("flt0" in u[0]) { flt = JSON.parse(JSON.stringify(u[0].flt0)); }
        if (u[0].adv0) { adv.restore(u[0].adv0); }
        paint();
        if (o.onChange) { o.onChange(edits()); }
        say(u[0].what ? "Undone: " + u[0].what + "." : "Undone: the rows and columns are back as they were.");
        return;
      }
      u.slice().reverse().forEach(function (x) {
        if (x.adv0) { adv.restore(x.adv0); return; }
        if (x.pg0) { var keep = pg.pr; pg = copyPage(x.before); pg.pr = keep; setWidths(); return; }
        if (x.flt) { flt = x.before ? JSON.parse(JSON.stringify(x.before)) : null; return; }
        if (x.chart) { chart = x.before ? Object.assign({}, x.before) : null; return; }
        if (x.cf) { cf = JSON.parse(JSON.stringify(x.before)); return; }
        if (x.dv) { dv = JSON.parse(JSON.stringify(x.before)); return; }
        if (x.names) { names = JSON.parse(JSON.stringify(x.before)); return; }
        if (x.fkey) { if (x.fbefore) { fmts[x.fkey] = Object.assign({}, x.fbefore); } else { delete fmts[x.fkey]; } return; }
        if (x.before === "") { delete cells[x.key]; } else { cells[x.key] = x.before; }
      });
      paint();
      if (o.onChange) { o.onChange(edits()); }
      if (u[0].adv0) { markSel(); say("Undone: " + u[0].what + "."); return; }
      if (u[0].chart) { markSel(); say("Undone: the chart is back as it was."); return; }
      if (u[0].cf) { markSel(); say("Undone: the conditional formatting is back as it was."); return; }
      if (u[0].dv) { markSel(); say("Undone: the data validation is back as it was."); return; }
      if (u[0].names) { markSel(); say("Undone: the names are back as they were."); return; }
      if (u[0].flt) { if (hidden[sel.row] && flt) { select(sel.col, boxOf(flt.box).r1, true); } markSel(); say("Undone: the filter is back as it was."); return; }
      var first = u[0].key || u[0].fkey, n = {}, ub = null;
      u.forEach(function (x) {   // select the cells that changed back, as Excel does
        var k = x.key || x.fkey, rr = parseRef(k);
        n[k] = 1;
        ub = ub ? { c1: Math.min(ub.c1, rr.col), c2: Math.max(ub.c2, rr.col), r1: Math.min(ub.r1, rr.row), r2: Math.max(ub.r2, rr.row) } : { c1: rr.col, c2: rr.col, r1: rr.row, r2: rr.row };
      });
      select(ub.c1, ub.r1, true);
      if (ub.c2 > ub.c1 || ub.r2 > ub.r1) { ext.col = Math.min(ub.c2, cfg.cols); ext.row = Math.min(ub.r2, cfg.rows); markSel(); }
      var cnt = Object.keys(n).length;
      say(cnt > 1 ? "Undone: " + cnt + " cells are back as they were." : "Undone: " + first + " is back as it was.");
    }

    reset(o.edits);
    paint();
    select(1, 1, true);

    return {
      root: root, tools: tools, say: say,
      cells: function () { var out = {}; Object.keys(cells).forEach(function (k) { out[k] = cells[k]; }); return out; },
      fmts: function () { return JSON.parse(JSON.stringify(fmts)); },
      applyOps: function (list) { applyFormatOps(fmts, list); paint(); markSel(); },
      filter: function () { return flt ? JSON.parse(JSON.stringify(flt)) : null; },
      names: function () { return JSON.parse(JSON.stringify(names)); },
      doc: function () { return adv ? adv.doc() : null; },
      advOp: function (op) { adv.run(op); },
      first: function () { if (adv) { adv.go(0, true); } },
      applyData: function (list) { if (adv && list.length && list.every(function (x) { return x && x.adv; })) { list.forEach(function (x) { adv.run(x.adv); }); return; } var st = { tab: adv ? adv.prefix().replace(/^'|'?!$/g, "") : "",  cells: cells, fmts: fmts, pg: copyPage(pg), widths: widths, other: cfg.other, flt: flt, chart: chart, cf: cf, dv: dv, names: names, maxC: cfg.cols, maxR: cfg.rows, file: fileType }; applyDataOps(st, list); flt = st.flt; chart = st.chart; cf = st.cf; dv = st.dv; names = st.names; pg = st.pg; setWidths(); if (cfg.csv && st.file) { fileType = st.file; } paint(); markSel(); },
      setCell: function (key, raw) { var nk = normKey(key); if (!nk) { return; } if (raw === "" || raw == null) { delete cells[nk]; } else { cells[nk] = String(raw); } paint(); },
      file: function () { return cfg.csv ? fileType : ""; },
      chart: function () { return chart ? Object.assign({}, chart) : null; },
      cf: function () { return JSON.parse(JSON.stringify(cf)); },
      dv: function () { return JSON.parse(JSON.stringify(dv)); },
      pg: function () { return copyPage(pg); },
      widths: function () { return Object.assign({}, widths); },
      edits: edits,
      setEdits: function (e) { if (editing) { cancel(); } clip = null; reset(e); paint(); markSel(); },
      finish: function () { return commit(); },
      select: function (key) { var r = parseRef(key); if (r) { select(r.col, r.row, true); } },
      focus: function (quiet) { scroll.focus(quiet ? { preventScroll: true } : undefined); }
    };
  }

  /* ---------- 8. Task editor and examples ---------- */

  function readEdits(code) {
    if (!code) { return {}; }
    try { var e = JSON.parse(code); return e && typeof e === "object" ? e : {}; } catch (err) { return {}; }
  }

  /* The task editor used by js/py-course.js. kit: its helpers (el, progress, saveProgress, reveal, revealFinish, closeKeyboard,
     waitForSettle, keyboardOpen, PHONE, COARSE, REDUCE). opts: { code (the learner's changes as JSON text), task, taskId, onPass }. */
  function makeEditor(mount, opts, kit) {
    var task = opts.task || {};
    var isTask = !!opts.task;
    var box = mount.closest ? mount.closest("[data-pc-task]") : null;
    var sh = buildSheet(mount, {
      sheet: task.sheet, edits: readEdits(opts.code), task: isTask, kit: kit,
      onChange: function (e) {
        if (!isTask) { return; }
        kit.progress.code[opts.taskId] = Object.keys(e).length ? JSON.stringify(e) : "";
        kit.saveProgress(true);
        if (!undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; }
      }
    });
    if (!isTask) { return { focus: sh.focus }; }
    var submit = kit.el("button", "quiz-button pc-submit", "✓ Submit");
    submit.type = "button";
    submit.setAttribute("data-pc-action", "");
    sh.tools.insertBefore(submit, sh.tools.firstChild);
    var fullBtn = kit.el("button", "quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen");
    fullBtn.type = "button";
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = "Make the spreadsheet bigger";
    sh.tools.appendChild(fullBtn);
    var result = kit.el("div", "pc-result");
    result.hidden = true;
    result.tabIndex = -1;
    sh.root.appendChild(result);
    var resetRow = kit.el("p", "pc-reset-row");
    var resetBtn = kit.el("button", "py-linkbtn", "Reset sheet");
    resetBtn.type = "button";
    var undoBtn = kit.el("button", "py-linkbtn", "Undo reset");
    undoBtn.type = "button";
    undoBtn.hidden = true;
    resetRow.appendChild(undoBtn);
    resetRow.appendChild(resetBtn);
    sh.root.appendChild(resetRow);
    var beforeReset = null;
    var checkItems = box ? box.querySelectorAll("[data-pc-check]") : [];

    submit.addEventListener("click", function () {
      var typing = kit.keyboardOpen ? kit.keyboardOpen() : false;
      typing = (kit.closeKeyboard ? kit.closeKeyboard() : false) || typing;
      if (!sh.finish()) { return; }
      var marks = sh.doc() ? ADV().mark(task.checks || [], sh.doc()) : runChecks(task.checks || [], sh.cells(), sh.fmts(), { start: { cells: normSheet(task.sheet).cells, fmts: startFmts(task.sheet) }, filter: sh.filter(), chart: sh.chart(), cf: sh.cf(), dv: sh.dv(), pg: sh.pg(), widths: sh.widths(), file: sh.file(), names: sh.names(), other: normSheet(task.sheet).other });
      var passed = marks.every(function (m) { return m.ok; });
      checkItems.forEach(function (li, k) {
        li.classList.remove("is-pass", "is-fail");
        var old = li.querySelector(".pc-check-msg");
        if (old) { old.remove(); }
        var m = marks[k];
        if (!m) { return; }
        li.classList.add(m.ok ? "is-pass" : "is-fail");
        if (!m.ok) { li.appendChild(kit.el("span", "pc-check-msg", m.message)); }
      });
      result.hidden = false;
      result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
      result.innerHTML = passed
        ? "<p><strong>Great work!</strong> Your sheet passed every check.</p>"
        : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your cells, then click Submit again.</p>";
      sh.say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
      if (passed && opts.onPass) { opts.onPass(); }
      var go = function () { if (passed && kit.revealFinish) { kit.revealFinish(sh.root); } else if (kit.reveal) { kit.reveal(result, false); } };
      if (typing && kit.waitForSettle) { kit.waitForSettle(go); } else { go(); }
    });
    resetBtn.addEventListener("click", function () {
      beforeReset = sh.edits();
      sh.setEdits({});
      kit.progress.code[opts.taskId] = "";
      kit.saveProgress();
      undoBtn.hidden = false;
      sh.say("The sheet is back to how it started. Click Undo reset to get your own cells back.");
    });
    undoBtn.addEventListener("click", function () {
      if (!beforeReset) { return; }
      sh.setEdits(beforeReset);
      kit.progress.code[opts.taskId] = Object.keys(beforeReset).length ? JSON.stringify(beforeReset) : "";
      kit.saveProgress();
      beforeReset = null;
      undoBtn.hidden = true;
      sh.say("Your cells are back.");
    });
    // The help ladder in js/py-course.js copies a solution in with these ("Copy it into my editor" and "Undo copy")
    if (box) {
      box.xlSheet = {
        get: function () { return sh.edits(); },
        set: function (v) {   // v: solution text (cell lines and "Format A1:D1: Bold" lines) or saved edits
          if (typeof v === "string" && (sh.doc() || /^\s*((Insert|Delete)\s+(row|column)\s|Delete\s+name\s|Name\s+[A-Za-z]{1,3}\d+(:[A-Za-z]{1,3}\d+)?\s+as\s)/im.test(v))) {   // insert, delete and names: the lines are applied in order
            sh.setEdits({});
            v.split("\n").forEach(function (line) {
              var ops = parseDataOps(line), m, fo = parseFormatOps(line);
              if (ops.length) { sh.applyData(ops); }
              else if (fo.length) { sh.applyOps(fo); }
              else if ((m = /^\s*([A-Za-z]{1,3}\d+)\s*:\s?(.*)$/.exec(line))) { sh.setCell(m[1], m[2]); }
            });
            sh.first();
            var ie = sh.edits();
            kit.progress.code[opts.taskId] = Object.keys(ie).length ? JSON.stringify(ie) : "";
            kit.saveProgress();
            return;
          }
          var e = typeof v === "string" ? parseSolution(v) : v;
          var dops = typeof v === "string" ? parseDataOps(v) : [];
          // a sort or filter solution starts from the starting sheet (a mixed-up sort cannot be sorted back)
          if (typeof v === "string" && !dops.length) { var cur = sh.edits(); Object.keys(e).forEach(function (k) { cur[k] = e[k]; }); e = cur; }
          sh.setEdits(e);
          if (typeof v === "string" && parseFormatOps(v).length) { sh.applyOps(parseFormatOps(v)); e = sh.edits(); }
          if (dops.length) { sh.applyData(dops); e = sh.edits(); }
          kit.progress.code[opts.taskId] = Object.keys(e).length ? JSON.stringify(e) : "";
          kit.saveProgress();
        }
      };
    }

    // Full screen (tablets and larger), as in the other course editors
    var fullBox = box || sh.root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      fullBox.classList.toggle("xl-full", on);
      DOC.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && DOC.fullscreenElement && DOC.exitFullscreen) { DOC.exitFullscreen().catch(function () {}); }
    });
    DOC.addEventListener("fullscreenchange", function () { if (!DOC.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    if (opts.code) { sh.say("Your saved cells are back from last time."); }
    return { focus: sh.focus };
  }

  /* "Check what you know" on the Excel Intermediate and Advanced start pages ([data-xl-selfcheck], made by generate.py pc_before_you_start).
     One click marks every question like the unit tests: the right option goes green, a wrong choice goes red, and each wrong answer links to
     the lesson that teaches the skill. The score line links to the first wrong answer, and the button becomes Try again. Answers are not
     saved, and the quiz starts closed on every page load. The options are shuffled on every page load and every Try again. */
  function mixed(list) {   // a shuffled copy (Fisher-Yates)
    var a = list.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  // The place (0 = A) of the right answer in each of n questions: every letter is used about equally, and never twice in a row
  function answerPlaces(n) {
    var out;
    do {
      out = [];
      while (out.length < n) { out = out.concat(mixed([0, 1, 2, 3])); }
      out = out.slice(0, n);
    } while (out.some(function (v, i) { return i && v === out[i - 1]; }));
    return out;
  }
  function shuffleOptions(qs) {   // moves the options and letters them A to D again; each option keeps its value, so marking does not change
    var places = answerPlaces(qs.length);
    qs.forEach(function (q, n) {
      var ul = q.querySelector(".quiz-options"), answer = q.getAttribute("data-answer"), right = null, rest = [];
      Array.prototype.forEach.call(ul.children, function (li) { if (li.querySelector("input").value === answer) { right = li; } else { rest.push(li); } });
      rest = mixed(rest);
      rest.splice(Math.min(places[n], rest.length), 0, right);
      rest.forEach(function (li, k) { li.querySelector(".quiz-letter").textContent = "ABCD".charAt(k); ul.appendChild(li); });
    });
  }
  function initSelfCheck() {
    Array.prototype.forEach.call(DOC.querySelectorAll("[data-xl-selfcheck]"), function (box) {
      var btn = box.querySelector("[data-xl-sc-check]"), out = box.querySelector(".xl-sc-result"), qs = Array.prototype.slice.call(box.querySelectorAll(".xl-sc-q"));
      var done = false;
      shuffleOptions(qs);
      box.querySelector("[data-xl-sc-hide]").addEventListener("click", function () {   // the Hide link under the quiz
        var head = box.querySelector("summary");
        box.open = false;
        head.scrollIntoView({ block: "center" });   // the closed title stays on screen, clear of the sticky header
        head.focus({ preventScroll: true });
      });
      function goTo(q) {
        q.setAttribute("tabindex", "-1");
        q.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
        q.focus({ preventScroll: true });
      }
      function clear(q) {
        q.classList.remove("is-right", "is-wrong", "is-unanswered");
        q.querySelectorAll(".quiz-option").forEach(function (l) { l.classList.remove("is-answer", "is-picked-wrong"); });
        q.querySelectorAll("input").forEach(function (i) { i.disabled = false; });
        var fb = q.querySelector(".xl-sc-fb");
        fb.hidden = true;
        fb.textContent = "";
      }
      function markOne(q) {   // true when the answer is right
        var picked = q.querySelector("input:checked"), fb = q.querySelector(".xl-sc-fb"), answer = q.getAttribute("data-answer"), ok = picked.value === answer;
        q.classList.add(ok ? "is-right" : "is-wrong");
        q.querySelectorAll("input").forEach(function (i) {
          i.disabled = true;
          if (i.value === answer) { i.closest(".quiz-option").classList.add("is-answer"); } else if (i.checked) { i.closest(".quiz-option").classList.add("is-picked-wrong"); }
        });
        fb.hidden = false;
        fb.appendChild(elx("strong", "", ok ? "Correct." : "Incorrect."));
        if (!ok) {
          var a = elx("a", "", q.getAttribute("data-skill"));
          a.href = q.getAttribute("data-href");
          fb.appendChild(DOC.createTextNode(" Review: "));
          fb.appendChild(a);
          fb.appendChild(DOC.createTextNode(/excel-igcse/.test(a.getAttribute("href") || "") ? " in Excel Intermediate." : " in Excel Basic."));
        }
        return ok;
      }
      box.addEventListener("change", function (e) { var q = e.target.closest(".xl-sc-q"); if (q) { q.classList.remove("is-unanswered"); } });
      btn.addEventListener("click", function () {
        out.textContent = "";
        if (done) {   // Try again
          done = false;
          btn.textContent = "Check my answers";
          qs.forEach(function (q) { clear(q); q.querySelectorAll("input").forEach(function (i) { i.checked = false; }); });
          shuffleOptions(qs);
          goTo(qs[0]);
          return;
        }
        var blank = qs.filter(function (q) { return !q.querySelector("input:checked"); }), total = qs.length;
        qs.forEach(clear);
        if (blank.length) {
          blank.forEach(function (q) { q.classList.add("is-unanswered"); });
          out.textContent = "Answer every question first. " + blank.length + (blank.length === 1 ? " question is" : " questions are") + " still empty.";
          return;
        }
        var wrong = qs.filter(function (q) { return !markOne(q); }), right = total - wrong.length;
        done = true;
        btn.textContent = "Try again";
        out.textContent = "You got " + right + " out of " + total + ". " + (right >= total - 1 ? "You are ready for this course." : right >= total - 3
          ? "Nearly there. Use the links above to review the ones you missed, then start the course." : "Do the lessons linked above first. This course builds on them.");
        if (wrong.length) {
          var go = elx("a", "", wrong.length === 1 ? "Go to your wrong answer" : "Go to your first wrong answer");
          if (!wrong[0].id) { wrong[0].id = "check-question-" + (qs.indexOf(wrong[0]) + 1); }
          go.href = "#" + wrong[0].id;
          go.addEventListener("click", function (e) { e.preventDefault(); goTo(wrong[0]); });
          out.appendChild(DOC.createTextNode(" "));
          out.appendChild(go);
        }
        out.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });   // bring the score into view
      });
    });
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initSelfCheck); } else { initSelfCheck(); }
  }

  if (ADV()) {
    if (ARR()) { ARR().use({ XlError: XlError, isErr: isErr, evalNode: evalNode, toBool: toBool, sizeOf: sizeOf, parseRef: parseRef, refKey: refKey, boxOf: boxOf, boxKeys: boxKeys, boxText: boxText, isFormula: isFormula, parseFormula: parseFormula, MAX_COL: MAX_COL, MAX_ROW: MAX_ROW, sortCmp: sortCmp, display: display, loose: loose,
      formulaText: function (raw) { return raw.replace(/"[^"]*"/g, '""').replace(/[$\s]/g, "").toUpperCase(); } }); }
    if (FN()) { FN().use({ XlError: XlError, isErr: isErr, evalNode: evalNode, argValues: argValues, compare: compare, toNum: toNum, refKey: refKey, isFormula: isFormula, parseFormula: parseFormula, syntaxProblem: syntaxProblem, nameProblem: nameProblem, display: display, FUNCS: FUNCS }); }
    if (AUD()) { AUD().use({ XlError: XlError, isErr: isErr, evalNode: evalNode, isFormula: isFormula, parseFormula: parseFormula, parseRef: parseRef, refKey: refKey, numToCol: numToCol, boxOf: boxOf, boxKeys: boxKeys, boxText: boxText, inBox: inBox,
      makeSheet: makeSheet, display: display, fmtValue: fmtValue, shiftFormula: shiftFormula, findName: findName, nameParts: nameParts, quoteSheet: quoteSheet, sheetKey: sheetKey }); }
    ADV().use({ startCf: startCf, parseRef: parseRef, numToCol: numToCol, refKey: refKey, normKey: normKey, boxOf: boxOf, boxKeys: boxKeys, boxText: boxText, normSheet: normSheet, startFmts: startFmts,
      startDv: startDv, normDv: normDv, dvPut: dvPut, startPage: startPage, makeSheet: makeSheet, runChecks: runChecks, tokenize: tokenize, parseFormula: parseFormula, effFmt: effFmt, fmtValue: fmtValue, codeParts: codeParts, dateKind: dateKind, isFormula: isFormula, sheetKey: sheetKey, nameProblem: nameProblem,
      quoteSheet: quoteSheet, nameParts: nameParts, inBox: inBox, display: display, sameValue: sameValue, loose: loose, isErr: isErr, typedValue: typedValue, currentRegion: currentRegion, shiftFormula: shiftFormula, insDelCells: insDelCells, startFilter: startFilter, rowsOff: rowsOff,
      parseDataOps: parseDataOps, applyDataOps: applyDataOps, parseFormatOps: parseFormatOps, applyFormatOps: applyFormatOps,
      chartSvg: chartSvg, chartWords: chartWords, checkChart: checkChart,
      fixed: fixed, fmtDate: fmtDate, ymd: ymd, dateSerial: dateSerial, cfStyleAt: cfStyleAt, cfCrit: cfCrit, syntaxProblem: syntaxProblem,   // js/excel-entry.js
      chartKit: { fit: fitText, text: svgText, tick: tickText, colours: CHART_COLOURS, light: lightColour } });
  }

  // Examples on lesson and notes pages: <div data-xl-sheet='{"cells": ...}'> with a plain table inside for when scripts are off.
  // They become a spreadsheet to try out, with a Reset button. Nothing is saved.
  function initExamples() {
    DOC.querySelectorAll("[data-xl-sheet]").forEach(function (holder, k) {
      var sheet;
      try { sheet = JSON.parse(holder.getAttribute("data-xl-sheet")); } catch (e) { return; }
      holder.textContent = "";
      var sh = buildSheet(holder, { sheet: sheet, noHelp: k > 0 });
      var rb = elx("button", "quiz-button pdf-secondary", "Reset");
      rb.type = "button";
      rb.title = "Put the example back as it was";
      rb.addEventListener("click", function () { sh.setEdits({}); sh.say("The example is back as it was."); });
      sh.tools.appendChild(rb);
      holder.classList.add("is-live");
    });
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); }
  }

  // The certificate on the last lesson ("certificate": true in the section file): type a name, then print only the certificate.
  // Same markup and print rules as the Logo and HTML courses (generate.py pc_certificate, css .lc-cert and body.lc-print-cert).
  function initCertificate() {
    var box = DOC.querySelector("[data-lc-cert-box]");
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]");
    var name = box.querySelector("[data-lc-cert-name]");
    var print = box.querySelector("[data-lc-cert-print]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    function cleanUp() {
      DOC.body.classList.remove("lc-print-cert");
      var old = DOC.querySelector(".lc-print-copy");
      if (old) { old.parentNode.removeChild(old); }
    }
    print.addEventListener("click", function () {
      var copy = DOC.createElement("div");
      copy.className = "lc-print-copy";
      copy.appendChild(box.querySelector("[data-lc-cert]").cloneNode(true));
      copy.querySelector("[data-lc-cert]").removeAttribute("data-lc-cert");
      DOC.body.appendChild(copy);
      DOC.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initCertificate); } else { initCertificate(); }
  }

  var api = { adjustRefs: adjustRefs, insDelCells: insDelCells, colour: colour, editor: makeEditor, runChecks: runChecks, makeSheet: makeSheet, display: display, typedValue: typedValue,
    parseSolution: parseSolution, parseFormatOps: parseFormatOps,
    startPage: startPage, pageModel: pageModel, paginate: paginate, pageSvg: pageSvg, cutCells: cutCells, parseDataOps: parseDataOps, applyDataOps: applyDataOps, isDataLine: isDataLine, startFilter: startFilter, hiddenRows: hiddenRows, sortChanges: sortChanges,
    currentRegion: currentRegion, guessHeader: guessHeader, chartData: chartData, chartFrom: chartFrom, chartRetype: chartRetype, chartSvg: chartSvg, chartWords: chartWords, startChart: startChart, startCf: startCf, startDv: startDv, dvAt: dvAt, dvPass: dvPass, checkCond: checkCond, cfStyleAt: cfStyleAt, cfCrit: cfCrit, niceScale: niceScale, checkChart: checkChart,  sortCmp: sortCmp, normSheet: normSheet, applyFormatOps: applyFormatOps, applyOp: applyOp, boxOf: boxOf, fmtValue: fmtValue, startFmts: startFmts, mergeAt: mergeAt, syntaxProblem: syntaxProblem, nameProblem: nameProblem, findName: findName, adjustNames: adjustNames, shiftFormula: shiftFormula, parseRef: parseRef, numToCol: numToCol, kindOf: kindOf };
  if (typeof window !== "undefined") { window.ExcelCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
