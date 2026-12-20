/* Excel Basic course (excel-course/ pages, built by generate.py from content/excel-course).
   A small spreadsheet that works like Excel, used by the lesson player in js/py-course.js (window.ExcelCourse).
   It must load before py-course.js.

   Parts of this file:
   1. Cell references: "B3" <-> column 2, row 3
   2. Typed values: what Excel does with what you type (numbers, text, TRUE/FALSE, 'text, 50%, 1,200)
   3. Formula engine: tokens, a parser (Excel's order of operators), functions and Excel error codes
   4. A sheet: works out every cell, finds circular references
   5. Checks for Submit: value, uses_function, uses_refs, text
   6. Colours for formulas in code boxes and the cheat sheet
   7. The spreadsheet on the page: Name Box, formula bar, grid, typing in cells, Show formulas, column widths,
      selecting a range, copy and paste, the fill handle, Fill down and Fill right (references change as in Excel)
   8. Task editor (Submit, Reset, Undo reset) and examples on the page ([data-xl-sheet])

   Content format (content/excel-course/section-N.json), for a code step or an example:
     "sheet": { "cells": {"A1": "Item", "B2": "3"}, "cols": 5, "rows": 8, "open": ["B4"], "target": ["B6"],
                "bold": ["A1", "B1"], "widths": {"A": 120} }
   Cells in "cells" are locked (part of the task) unless listed in "open". Empty cells can always be typed in.
   "target" cells are tinted, to show where to type. "fill": true adds Copy, Paste, Fill down and Fill right buttons (for phones). A task's "solution" is a list like ["B6: =SUM(B2:B5)"]. */
(function () {
  "use strict";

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
    return s;
  }
  function isFormula(raw) { return typeof raw === "string" && raw.charAt(0) === "=" && raw.length > 1; }

  /* ---------- 3. Formula engine ---------- */

  function SyntaxErr(msg) { this.msg = msg; }
  var FUNCS = ["SUM", "AVERAGE", "MIN", "MAX", "COUNT", "COUNTA", "ROUND", "IF", "COUNTIF", "SUMIF"];

  function tokenize(src) {
    var tokens = [], i = 0, m;
    while (i < src.length) {
      var ch = src.charAt(i), rest = src.slice(i);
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
      } else if ((m = /^\$?[A-Za-z]{1,3}\$?\d+(?![A-Za-z_(])/.exec(rest)) && parseRef(m[0])) { tokens.push({ t: "ref", v: m[0].toUpperCase() }); }
      else if ((m = /^[A-Za-z_][A-Za-z0-9_.]*/.exec(rest))) { tokens.push({ t: "id", v: m[0].toUpperCase() }); }
      else if ((m = /^(<>|<=|>=)/.exec(rest))) { tokens.push({ t: m[0] }); }
      else if ("+-*/^&=<>(),:%".indexOf(ch) !== -1) { tokens.push({ t: ch }); m = [ch]; }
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
  function primary(p) {
    var t = p.tokens[p.pos];
    if (!t) { throw new SyntaxErr("The formula ends too soon. Something is missing after the last sign."); }
    if (t.t === "num") { p.pos++; return { type: "num", v: t.v }; }
    if (t.t === "str") { p.pos++; return { type: "str", v: t.v }; }
    if (t.t === "err") { p.pos++; return { type: "err", v: t.v }; }   // a reference that was copied off the sheet
    if (t.t === "(") { p.pos++; var inner = cmp(p); take(p, ")"); return inner; }
    if (t.t === "ref") {
      p.pos++;
      var from = parseRef(t.v);
      if (peek(p, ":")) {
        p.pos++;
        var nt = p.tokens[p.pos];
        if (!nt || nt.t !== "ref") { throw new SyntaxErr("A range needs a cell on both sides of the colon, like B2:B6."); }
        p.pos++;
        return { type: "range", from: from, to: parseRef(nt.v) };
      }
      return { type: "ref", ref: from };
    }
    if (t.t === "id") {
      p.pos++;
      if (peek(p, "(")) {
        p.pos++;
        var args = [];
        if (!peek(p, ")")) {
          args.push(peek(p, ",") ? { type: "blank" } : cmp(p));
          while (peek(p, ",")) { p.pos++; args.push(peek(p, ",") || peek(p, ")") ? { type: "blank" } : cmp(p)); }
        }
        take(p, ")");
        return { type: "call", name: t.v, args: args };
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
    for (var r = r1; r <= r2; r++) { for (var c = c1; c <= c2; c++) { out.push(refKey(c, r)); } }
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
      if (v === null) { return false; }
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
      case "name": throw new XlError("#NAME?");
      case "ref": return get(refKey(node.ref.col, node.ref.row));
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
    if (arg.type === "range") { return { range: true, values: rangeCells(arg).map(get) }; }
    if (arg.type === "ref") { return { range: true, values: [get(refKey(arg.ref.col, arg.ref.row))] }; }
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
  function callFn(node, get) {
    var name = node.name, args = node.args;
    if (FUNCS.indexOf(name) === -1) { throw new XlError("#NAME?"); }
    var nums, total;
    switch (name) {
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
      case "ROUND":
        needArgs(node, 2, 2);
        return roundHalfAway(toNum(evalNode(args[0], get)), Math.trunc(toNum(evalNode(args[1], get))));
      case "IF":
        needArgs(node, 2, 3);
        if (toBool(evalNode(args[0], get))) { return args[1].type === "blank" ? 0 : evalNode(args[1], get); }
        if (args.length < 3) { return false; }
        return args[2].type === "blank" ? 0 : evalNode(args[2], get);
      case "COUNTIF":
      case "SUMIF":
        needArgs(node, 2, name === "COUNTIF" ? 2 : 3);
        if (args[0].type !== "range" && args[0].type !== "ref") { throw new XlError("#VALUE!"); }
        var keys = args[0].type === "range" ? rangeCells(args[0]) : [refKey(args[0].ref.col, args[0].ref.row)];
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
          sumKeys = keys.map(function (k) { var r = parseRef(k); return refKey(start.col + r.col - c0, start.row + r.row - r0); });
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
  function makeSheet(cells) {
    var cache = {}, busy = {}, notes = {};
    function value(key) {
      key = normKey(key) || key;
      if (Object.prototype.hasOwnProperty.call(cache, key)) { return cache[key]; }
      var raw = cells[key];
      var v;
      if (!isFormula(raw)) {
        v = raw === "=" ? new XlError("#NAME?") : typedValue(raw);
      } else if (busy[key]) {
        notes[key] = { circular: true };
        throw { circular: true };
      } else {
        busy[key] = true;
        try {
          v = evalNode(parseFormula(raw.slice(1)), value);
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
    return { value: value, info: function (key) { value(key); return notes[key] || {}; } };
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
    var out = "", parts = raw.split(/("(?:[^"]|"")*")/);   // odd parts are text in quotes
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
     text: the cell holds this text as typed ("is"; "" means empty) or contains it ("has"); capitals and extra spaces do not matter. */
  function runChecks(checks, cells) {
    var sheet = makeSheet(cells);
    return (checks || []).map(function (c) {
      var key = normKey(c.cell) || String(c.cell).toUpperCase();
      var raw = cells[key] == null ? "" : String(cells[key]);
      var v = sheet.value(key), ok = false;
      var got = raw === "" ? "nothing" : display(v);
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
        case "absolute_ref":
          if (isFormula(raw)) {
            try {
              var want = normKey(c.ref), abs = false, loose1 = false;
              tokenize(raw.slice(1)).forEach(function (t) {
                if (t.t !== "ref" || normKey(t.v) !== want) { return; }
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
      var out = "", re = /("(?:[^"]|"")*"?)|(\$?[A-Za-z]{1,3}\$?\d+(?::\$?[A-Za-z]{1,3}\$?\d+)?(?![A-Za-z(]))|([A-Za-z]+(?=\s*\())|(\d+\.?\d*)/g, pos = 0, k;
      var f = m[2];
      while ((k = re.exec(f))) {
        out += escHtml(f.slice(pos, k.index));
        var cls = k[1] ? "ce-str" : k[2] ? "xl-c-ref" : k[3] ? "ce-kw" : "ce-num";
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
             bold: up(sheet.bold), widths: sheet.widths || {}, lockAll: !!sheet.lock_all, fill: !!sheet.fill };
  }

  /* Builds a spreadsheet in mount. o: { sheet, edits (cells the learner changed, {key: raw}), task (true: Submit and Reset come
     from the task editor), onChange(edits), kit }. Returns an object to read and change the sheet. */
  function buildSheet(mount, o) {
    var n = ++count, cfg = normSheet(o.sheet), kit = o.kit || {};
    var cells = {};      // every cell's raw text, as now
    var undo = [];       // [[{key, before}, ...]] for Ctrl+Z: one group per action (a fill changes many cells at once)
    var sel = { col: 1, row: 1 };   // the active cell
    var ext = { col: 1, row: 1 };   // the other corner of the selected range (the same cell when one cell is selected)
    var clip = null;                // what Copy took: { c1, r1, w, h, raws: [[raw]] }
    var showF = false, editing = null;   // editing: { key, mode: "enter" | "edit", from: "cell" | "bar", before }
    var widths = {};
    for (var c = 1; c <= cfg.cols; c++) { var L = numToCol(c); widths[L] = Number(cfg.widths[L]) || COL_W; }
    var coarse = !!kit.COARSE || (typeof window !== "undefined" && window.matchMedia && window.matchMedia("(pointer: coarse)").matches);

    function locked(key) { return Object.prototype.hasOwnProperty.call(cfg.cells, key) && cfg.open.indexOf(key) === -1 || cfg.lockAll; }
    function reset(edits) {
      cells = {};
      Object.keys(cfg.cells).forEach(function (k) { cells[k] = cfg.cells[k]; });
      Object.keys(edits || {}).forEach(function (k) { var nk = normKey(k); if (nk && !locked(nk)) { cells[nk] = String(edits[k]); } });
      undo = [];
    }
    function edits() {   // the cells that differ from the start
      var out = {};
      var keys = {};
      Object.keys(cells).concat(Object.keys(cfg.cells)).forEach(function (k) { keys[k] = 1; });
      Object.keys(keys).forEach(function (k) { var a = cells[k] || "", b = cfg.cells[k] || ""; if (a !== b) { out[k] = a; } });
      return out;
    }

    // --- The parts: Name Box and formula bar, the grid, buttons ---
    var root = elx("div", "xl" + (o.task ? " xl--task" : ""));
    var top = elx("div", "xl-bar");
    var nameBox = elx("input", "xl-namebox");
    nameBox.type = "text";
    nameBox.setAttribute("aria-label", "Name Box: the selected cell. Type a cell reference such as B3 and press Enter to go there.");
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
        if (cfg.bold.indexOf(key) !== -1) { td.classList.add("is-bold"); }
        if (locked(key)) { td.classList.add("is-given"); }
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
      ? "Tap a cell to pick it. Tap it again, or use the formula bar, to type. Press Done or Enter to finish."
      : "Click a cell, type, then press Enter. F2 or a double-click edits a cell. Esc cancels. Delete clears a cell. Ctrl + Z undoes. Ctrl + ` shows formulas. Tab moves right: to leave the sheet, press Esc, then Tab.";
    if (cfg.fill) {
      help.textContent += coarse ? " Use Copy and Paste, or Fill down and Fill right, to copy a formula."
        : " Shift + arrows or a drag selects cells. Ctrl + C copies, Ctrl + V pastes, Ctrl + D fills down, Ctrl + R fills right, or drag the small square at the corner of the selection.";
    }

    root.appendChild(top);
    root.appendChild(scroll);
    if (fillbar) { root.appendChild(fillbar); }
    root.appendChild(tools);
    root.appendChild(status);
    root.appendChild(help);
    help.hidden = !!o.noHelp;   // examples after the first on a page: the hint is already shown once
    mount.appendChild(root);

    function say(text, bad) { status.textContent = text || ""; status.classList.toggle("ce-bad", !!bad); }

    // --- Drawing ---
    function selKey() { return refKey(sel.col, sel.row); }
    function paint() {
      var sh = makeSheet(cells);
      var anyCirc = false;
      Object.keys(tds).forEach(function (key) {
        var td = tds[key], raw = cells[key] || "";
        var v = raw === "" ? null : sh.value(key);
        var info = raw === "" ? {} : sh.info(key);
        if (info.circular) { anyCirc = true; }
        var k = kindOf(v);
        var text = showF ? raw : display(v);
        td.className = td.className.replace(/\s?xl-k-\w+/g, "") + (showF ? " xl-k-raw" : " xl-k-" + k);
        td.firstChild.textContent = text;
        td.title = raw && raw !== text ? raw : "";
        td.setAttribute("aria-label", key + ": " + (raw === "" ? "empty" : (isFormula(raw) ? text + ", formula " + raw : text)) + (locked(key) ? ", locked" : ""));
      });
      for (var L in widths) {
        var w = showF ? Math.max(widths[L], 130) : widths[L];
        cols.forEach(function (col) { if (col.getAttribute("data-col") === L) { col.style.width = w + "px"; } });
      }
      var tw = 44; for (var L2 in widths) { tw += showF ? Math.max(widths[L2], 130) : widths[L2]; }
      table.style.width = tw + "px";
      if (anyCirc && !circSaid) { circSaid = true; say("Circular reference: a formula uses its own cell, so it can never finish. Excel shows a warning and the cell shows 0.", true); }
      if (!anyCirc) { circSaid = false; }
      markSel();
      if (editing) { placeInput(); }
    }
    var circSaid = false;
    function box() { return { c1: Math.min(sel.col, ext.col), c2: Math.max(sel.col, ext.col), r1: Math.min(sel.row, ext.row), r2: Math.max(sel.row, ext.row) }; }
    function inBox(b, key) { var r = parseRef(key); return r.col >= b.c1 && r.col <= b.c2 && r.row >= b.r1 && r.row <= b.r2; }
    function boxName(b) { var a = refKey(b.c1, b.r1), z = refKey(b.c2, b.r2); return a === z ? a : a + ":" + z; }
    function placeHandle() {
      var b = box(), td = tds[refKey(b.c2, b.r2)];
      handle.hidden = !!editing || coarse;
      if (td && !handle.hidden) { handle.style.left = (td.offsetLeft + td.offsetWidth - 4) + "px"; handle.style.top = (td.offsetTop + td.offsetHeight - 4) + "px"; }
    }
    function markSel() {
      var key = selKey(), b = box();
      var cb = clip ? { c1: clip.c1, c2: clip.c1 + clip.w - 1, r1: clip.r1, r2: clip.r1 + clip.h - 1 } : null;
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
      scroll.setAttribute("aria-activedescendant", tds[key].id);
      if (DOC.activeElement !== nameBox) { nameBox.value = key; }
      if (!editing || editing.from !== "bar") { if (!editing) { bar.value = cells[key] || ""; } }
      bar.readOnly = locked(key);
    }
    function keepInView(key) {
      var td = tds[key];
      if (!td) { return; }
      var head = 26, left = 44;
      var t = td.offsetTop, b = t + td.offsetHeight, l = td.offsetLeft, rr = l + td.offsetWidth;
      if (t - head < scroll.scrollTop) { scroll.scrollTop = t - head; }
      else if (b > scroll.scrollTop + scroll.clientHeight) { scroll.scrollTop = b - scroll.clientHeight; }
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
      ext.col = sel.col; ext.row = sel.row;
      markSel();
      keepInView(selKey());
      if (!quiet) { say(""); }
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
    // Changes many cells as one action (one Ctrl+Z undoes it). changes: [[key, raw]]. Returns how many locked cells were skipped.
    function setMany(changes) {
      var group = [], skipped = 0;
      changes.forEach(function (ch) {
        if (locked(ch[0])) { skipped++; return; }
        var before = cells[ch[0]] || "";
        if (before === ch[1]) { return; }
        group.push({ key: ch[0], before: before });
        if (ch[1] === "") { delete cells[ch[0]]; } else { cells[ch[0]] = ch[1]; }
      });
      if (group.length) { undo.push(group); if (undo.length > 100) { undo.shift(); } paint(); if (o.onChange) { o.onChange(edits()); } }
      return skipped;
    }

    // --- Copy, paste and fill: each copied formula is moved by the distance from its old cell, as in Excel ---
    function shiftedNote(list) { return list.length === 1 && isFormula(list[0][1]) ? " " + list[0][0] + " holds " + list[0][1] + "." : ""; }
    function doCopy() {
      if (editing && !commit()) { return; }
      var b = box(), raws = [];
      for (var r = b.r1; r <= b.r2; r++) { var line = []; for (var c = b.c1; c <= b.c2; c++) { line.push(cells[refKey(c, r)] || ""); } raws.push(line); }
      clip = { c1: b.c1, r1: b.r1, w: b.c2 - b.c1 + 1, h: b.r2 - b.r1 + 1, raws: raws };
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
          list.push([refKey(tc, tr), shiftFormula(clip.raws[sr][sc], tc - (clip.c1 + sc), tr - (clip.r1 + sr))]);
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
          list.push([refKey(c, r), shiftFormula(cells[src] || "", c - s0.col, r - s0.row)]);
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
        if (k === "copy") { doCopy(); } else if (k === "paste") { doPaste(); } else { fillCmd(k, true); }
      });
    });
    function lockedMsg(key) { say(key + " is part of the task, so it is locked. Pick another cell.", true); }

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
    function commit() {
      if (!editing) { return true; }
      var raw = current();
      var prob = syntaxProblem(raw);
      if (prob) { say("There's a problem with this formula. " + prob, true); return false; }
      var key = editing.key;
      editing = null;
      cellIn.hidden = true;
      root.classList.remove("is-editing");
      setCell(key, raw);
      bar.value = cells[selKey()] || "";
      var v = makeSheet(cells).value(key);
      if (raw !== "") { say(key + " now shows " + (display(v) || "nothing") + (isFormula(raw) ? " (formula " + raw + ")" : "") + "."); }
      return true;
    }
    function cancel() {
      if (!editing) { return; }
      editing = null;
      cellIn.hidden = true;
      root.classList.remove("is-editing");
      bar.value = cells[selKey()] || "";
      placeHandle();
      say("Cancelled. The cell is as it was.");
    }
    function move(dc, dr) { select(sel.col + dc, sel.row + dr); }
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
    function insertRef(key) {
      var box = editing.from === "bar" ? bar : cellIn;
      var t = box.value, a = box.selectionStart == null ? t.length : box.selectionStart, b = box.selectionEnd == null ? a : box.selectionEnd;
      box.value = t.slice(0, a) + key + t.slice(b);
      var p = a + key.length;
      box.focus({ preventScroll: true });
      try { box.setSelectionRange(p, p); } catch (e) { /* ignore */ }
      if (box === cellIn) { bar.value = box.value; } else if (!cellIn.hidden) { cellIn.value = box.value; }
    }

    // --- Mouse and touch on the grid ---
    var lastTap = { key: "", t: 0 };
    scroll.addEventListener("click", function (e) {
      var td = e.target.closest && e.target.closest("td.xl-cell");
      if (!td || e.target === cellIn) { return; }
      var key = td.getAttribute("data-key");
      if (editing && pointing() && key !== editing.key) { insertRef(key); return; }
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
    // A mouse drag across cells selects a range
    var dragged = false;
    function cellAt(x, y) { var el = DOC.elementFromPoint(x, y); var td = el && el.closest && el.closest("td.xl-cell"); return td && tds[td.getAttribute("data-key")] === td ? parseRef(td.getAttribute("data-key")) : null; }
    scroll.addEventListener("pointerdown", function (e) {
      if (e.pointerType !== "mouse" || e.button !== 0 || editing || e.shiftKey || e.target === handle) { return; }
      var start = cellAt(e.clientX, e.clientY);
      if (!start) { return; }
      dragged = false;
      function mv(ev) {
        var at = cellAt(ev.clientX, ev.clientY);
        if (!at || (at.col === ext.col && at.row === ext.row)) { return; }
        if (!dragged) { dragged = true; select(start.col, start.row, true); }
        extendTo(at.col, at.row);
      }
      function up() { DOC.removeEventListener("pointermove", mv); DOC.removeEventListener("pointerup", up); if (dragged) { focusGrid(); } }
      DOC.addEventListener("pointermove", mv);
      DOC.addEventListener("pointerup", up);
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
          list.push([refKey(c, r), shiftFormula(cells[refKey(sc, sr)] || "", c - sc, r - sr)]);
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
        if (editing && editing.from === "cell" && DOC.activeElement !== cellIn && DOC.activeElement !== bar) { if (!commit()) { cancel(); } }
      }, 150);
    });

    // --- The formula bar ---
    bar.addEventListener("focus", function () {
      if (editing && editing.from === "cell") { editing.from = "bar"; editing.mode = "edit"; cellIn.hidden = true; return; }
      if (!editing) {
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
      setTimeout(function () { if (editing && editing.from === "bar" && DOC.activeElement !== bar) { if (!commit()) { cancel(); } } }, 150);
    });

    // --- The Name Box: type B3 and press Enter to go there ---
    nameBox.addEventListener("focus", function () { nameBox.select(); });
    nameBox.addEventListener("keydown", function (e) {
      if (e.key === "Enter") {
        e.preventDefault();
        var r = parseRef(nameBox.value);
        if (!r) { say("Type a cell reference such as B3, then press Enter.", true); return; }
        if (r.col > cfg.cols || r.row > cfg.rows) { say("This practice sheet only goes up to " + refKey(cfg.cols, cfg.rows) + ".", true); return; }
        if (editing && !commit()) { return; }
        select(r.col, r.row);
        say("Moved to " + selKey() + ".");
        focusGrid();
      } else if (e.key === "Escape") { nameBox.value = selKey(); focusGrid(); }
    });
    nameBox.addEventListener("blur", function () { nameBox.value = selKey(); });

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
        if (text) { w = Math.max(w, textWidth(text, tds[key].classList.contains("is-bold"))); }
      }
      widths[L] = Math.max(MIN_W, Math.min(MAX_W, Math.ceil(w + 18)));
      paint();
      say("Column " + L + " now fits its widest entry.");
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
      showBtn.setAttribute("aria-pressed", showF ? "true" : "false");
      showBtn.textContent = showF ? "Show results" : "Show formulas";
      root.classList.toggle("xl--formulas", showF);
      paint();
      say(showF ? "The cells now show what was typed, including formulas." : "The cells now show results.");
    }
    showBtn.addEventListener("click", toggleShow);
    function doUndo() {
      var u = undo.pop();
      if (!u) { say("Nothing to undo."); return; }
      u.forEach(function (x) { if (x.before === "") { delete cells[x.key]; } else { cells[x.key] = x.before; } });
      paint();
      if (o.onChange) { o.onChange(edits()); }
      var r = parseRef(u[0].key);
      select(r.col, r.row, true);
      say(u.length > 1 ? "Undone: " + u.length + " cells are back as they were." : "Undone: " + u[0].key + " is back as it was.");
    }

    reset(o.edits);
    paint();
    select(1, 1, true);

    return {
      root: root, tools: tools, say: say,
      cells: function () { var out = {}; Object.keys(cells).forEach(function (k) { out[k] = cells[k]; }); return out; },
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
      var marks = runChecks(task.checks || [], sh.cells());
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
        set: function (v) {
          var e = typeof v === "string" ? parseSolution(v) : v;
          if (typeof v === "string") { var cur = sh.edits(); Object.keys(e).forEach(function (k) { cur[k] = e[k]; }); e = cur; }
          sh.setEdits(e);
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

  var api = { colour: colour, editor: makeEditor, runChecks: runChecks, makeSheet: makeSheet, display: display, typedValue: typedValue,
    parseSolution: parseSolution, syntaxProblem: syntaxProblem, shiftFormula: shiftFormula, parseRef: parseRef, numToCol: numToCol, kindOf: kindOf };
  if (typeof window !== "undefined") { window.ExcelCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
