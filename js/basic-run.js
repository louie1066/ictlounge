/* The BASIC course (/basic-course/): our own small BASIC, in the style of the home computers of 1982. window.BasicRun.
   It is written from scratch: no ROM, letters or code from any real computer are used. js/basic-screen.js shows it on a page.
   This file touches no page elements, so the tests can run it in Node (scripts/test_basic.js).

   How it works: load() turns each line into a list of small functions, once. frame() is then called 50 times a second and runs a
   fixed amount of the program each time (SPEED), so a program plays the same on a slow phone and a fast computer, and Stop
   always works, even in an endless GO TO loop.

   Parts of this file:
   1. The letters (made by scripts/make_basic_font.py) and the block shapes
   2. Reading a line: words, numbers, text
   3. Expressions: sums, text, comparing, functions
   4. Commands
   5. The machine: screen, keys, clock, running a program

   WHERE IT DIFFERS from a real 1982 Spectrum (learners are told, see DIFFERENCES):
   - it is much faster; commands are typed as normal text; the screen scrolls by itself
   - INKEY$ can match two keys held at once, so you can move and fire together
   - PAUSE with a number always waits the full time (PAUSE 0 waits for a key)
   - SAVE and LOAD ... DATA keep an array in the browser instead of on tape */
(function (G) {
  "use strict";

  var SPEED = 400;            // commands in one frame. 50 frames a second, so 20,000 commands a second
  var SCROLL_COST = 3;        // frames taken by one scroll, so a PRINT loop can be watched

  var DIFFERENCES = [
    "Our BASIC is much faster than a real Spectrum, so that games run smoothly.",
    "You type commands as normal words. On a real Spectrum, one key typed a whole command.",
    "The screen moves up by itself when it is full. A real Spectrum stops and asks \"scroll?\".",
    "INKEY$ can notice two keys at once, so you can move and fire together. A real Spectrum gives empty text.",
    "PAUSE 50 always waits one second. On a real Spectrum, pressing a key ends the wait early.",
    "SAVE and LOAD keep your best score in this browser. A real Spectrum used a cassette tape.",
    "RUN starts with a clean screen in the starting colours.",
    "There are 22 rows for PRINT, the same as a real Spectrum. The two rows below them are for INPUT."
  ];

  /* ---------- 1. Letters ---------- */

  // FONT-START (made by scripts/make_basic_font.py, do not edit by hand)
  var FONT = "0000000000000000303030300000300078780000000000006cfe6c6c6cfe6c00187ed87c1afc1800c6cc183060cc8c0070d87076dccc76003030600000000000" +
    "18306060603018006030181818306000006c38fe386c0000003030fc303000000000000000303060000000fc000000000000000000303000060c183060c08000" +
    "7ccedefef6e67c00307030303030780078cc0c3860c0fc0078cc0c380ccc7800183878d8fc181800fcc0f80c0ccc780078c0f8cccccc7800fc0c183030303000" +
    "78cccc78cccc780078cccc7c0c0c7800003030003030000000303000303060000c18306030180c000000fc00fc000000c06030183060c00078cc0c3830003000" +
    "7cc6ded6dec07c0078ccccfccccccc00f8ccccf8ccccf80078ccc0c0c0cc7800f8ccccccccccf800fcc0c0f8c0c0fc00fcc0c0f8c0c0c00078ccc0fccccc7c00" +
    "ccccccfccccccc0078303030303078000c0c0c0ccccc7800c6ccd8f0d8ccc600c0c0c0c0c0c0fc00c6eefed6c6c6c600c6e6f6decec6c60078cccccccccc7800" +
    "f8ccccf8c0c0c00078ccccccdccc7600f8ccccf8d8cccc007cc0c0780c0cf800fc30303030303000cccccccccccc7800cccccccccc783000c6c6c6d6feeec600" +
    "cccc783078cccc00cccccc7830303000fc0c183060c0fc007860606060607800c06030180c060200781818181818780010386cc60000000000000000000000ff" +
    "3c6660f86060fe000000780c7ccc7c00c0c0f8ccccccf800000078c0c0c078000c0c7ccccccc7c00000078ccfcc07800386060f06060600000007ccccc7c0c78" +
    "c0c0f8cccccccc0030007030303078001800181818181870c0c0ccd8f0d8cc0070303030303078000000ecfed6d6d6000000f8cccccccc00000078cccccc7800" +
    "0000f8ccccf8c0c000007ccccc7c0c0c0000f8e0c0c0c00000007cc0780cf8006060f060606038000000cccccccc7c000000cccccc7830000000c6d6d6fe6c00" +
    "0000cc783078cc000000cccccc7c0c780000fc183060fc001c30306030301c003030303030303000e03030183030e000000066fecc0000007884b4a4b4847800";
  // FONT-END

  function fontRow(code, row) {                       // one row (8 dots) of a letter or a block shape
    if (code >= 128 && code < 144) {                  // block shapes: each quarter of the square is on or off
      var q = row < 4 ? code & 3 : (code >> 2) & 3;
      return (q & 2 ? 0xF0 : 0) | (q & 1 ? 0x0F : 0);
    }
    if (code < 32 || code > 127) { code = 63; }
    var at = ((code - 32) * 8 + row) * 2;
    return parseInt(FONT.substr(at, 2), 16);
  }

  /* ---------- 2. Reading a line ---------- */

  function BasicError(msg) { this.message = msg; this.basic = true; }
  function fail(msg) { throw new BasicError(msg); }

  var COMMANDS = ["PRINT", "LET", "IF", "FOR", "NEXT", "GO TO", "GO SUB", "RETURN", "INPUT", "REM", "CLS", "RUN", "LIST", "STOP",
    "INK", "PAPER", "BORDER", "BRIGHT", "FLASH", "INVERSE", "OVER", "BEEP", "PAUSE", "DIM", "READ", "DATA", "RESTORE", "POKE",
    "RANDOMIZE", "SAVE", "LOAD", "CLEAR"];
  var FUNCS = ["RND", "INT", "ABS", "SGN", "SQR", "SIN", "COS", "TAN", "PI", "LEN", "CHR$", "CODE", "STR$", "VAL", "BIN", "USR",
    "INKEY$", "ATTR", "SCREEN$", "EXP", "LN"];
  var OTHER = ["THEN", "TO", "STEP", "AND", "OR", "NOT", "AT", "TAB", "SUB", "GO"];
  // Real Spectrum words that this version leaves out
  var NOT_HERE = ["PLOT", "DRAW", "CIRCLE", "POINT", "PEEK", "IN", "OUT", "NEW", "CONTINUE", "COPY", "LLIST", "LPRINT", "MERGE",
    "VERIFY", "CAT", "FORMAT", "MOVE", "ERASE", "OPEN", "CLOSE", "DEF", "FN", "ACS", "ASN", "ATN", "LINE"];
  var WORDS = {};
  COMMANDS.concat(FUNCS, OTHER, NOT_HERE).forEach(function (w) { WORDS[w] = 1; });

  // Phone keyboards type curly quotes and long dashes: read them as the plain ones
  function tidy(s) {
    return s.replace(/[\u201C\u201D\u201E\u2033]/g, "\"").replace(/[\u2018\u2019]/g, "'").replace(/[\u2013\u2014\u2212]/g, "-")
      .replace(/\u00A0/g, " ").replace(/\t/g, " ").replace(/\u00A3/g, "`").replace(/\u00A9/g, "\x7f");
  }

  function lex(src) {                                 // text -> [{k: kind, v: value}]. Kinds: num, str, word, op
    var out = [], i = 0, m;
    while (i < src.length) {
      var rest = src.slice(i), ch = src[i];
      if (ch === " ") { i++; continue; }
      if (ch === "\"") {
        var s = "", j = i + 1, closed = false;
        while (j < src.length) {
          if (src[j] === "\"") {
            if (src[j + 1] === "\"") { s += "\""; j += 2; continue; }   // "" inside text is one quote mark
            closed = true; j++; break;
          }
          s += src.charCodeAt(j) < 128 ? src[j] : "?"; j++;
        }
        if (!closed) { fail("A quote mark is missing. Text needs one \" at the start and one at the end."); }
        out.push({ k: "str", v: s }); i = j; continue;
      }
      if ((m = /^(\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?/.exec(rest))) {
        out.push({ k: "num", v: parseFloat(m[0]), raw: m[0] }); i += m[0].length; continue;
      }
      if ((m = /^[A-Za-z][A-Za-z0-9]*\$?/.exec(rest))) {
        var up = m[0].toUpperCase();
        i += m[0].length;
        if (up === "GOTO") { out.push({ k: "word", v: "GO TO" }); continue; }
        if (up === "GOSUB") { out.push({ k: "word", v: "GO SUB" }); continue; }
        if (up === "GO" && (m = /^ *(TO|SUB)\b/i.exec(src.slice(i)))) { out.push({ k: "word", v: "GO " + m[1].toUpperCase() }); i += m[0].length; continue; }
        if (up === "REM") { out.push({ k: "word", v: "REM" }, { k: "str", v: src.slice(i) }); return out; }
        if (up === "BIN" && (m = /^ *([01]+)(?!\d)/.exec(src.slice(i)))) { out.push({ k: "num", v: parseInt(m[1], 2) }); i += m[0].length; continue; }
        out.push(WORDS[up] ? { k: "word", v: up } : { k: "name", v: up.toLowerCase(), raw: m[0] }); continue;
      }
      if ((m = /^(<=|>=|<>|[-+*\/^=<>():;,'])/.exec(rest))) { out.push({ k: "op", v: m[1] }); i += m[1].length; continue; }
      fail("BASIC does not know the character " + ch + (ch === "!" ? ". For \"not equal\", use <>." : "."));
    }
    return out;
  }

  function distance(a, b) {                           // how many letters are different: for "did you mean"
    var prev = [], cur, i, j;
    for (j = 0; j <= b.length; j++) { prev[j] = j; }
    for (i = 1; i <= a.length; i++) {
      cur = [i];
      for (j = 1; j <= b.length; j++) { cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); }
      prev = cur;
    }
    return prev[b.length];
  }
  function near(word, list) {
    var best = null, score = word.length > 4 ? 3 : 2;
    list.forEach(function (w) { var d = distance(word.toUpperCase(), w); if (d < score) { score = d; best = w; } });
    return best;
  }

  /* ---------- 3. Expressions ---------- */
  // Each one becomes {t: "n" or "s" (number or text), f: function (machine) -> value}

  function Reader(tokens) { this.t = tokens; this.i = 0; }
  Reader.prototype = {
    peek: function () { return this.t[this.i] || { k: "end", v: "" }; },
    next: function () { var x = this.peek(); this.i++; return x; },
    is: function (v) { var x = this.peek(); return (x.k === "op" || x.k === "word") && x.v === v; },
    take: function (v) { if (this.is(v)) { this.i++; return true; } return false; },
    need: function (v, why) { if (!this.take(v)) { fail(why || "Expected " + v + " here" + this.found() + "."); } },
    atEnd: function () { var x = this.peek(); return x.k === "end" || (x.k === "op" && x.v === ":"); },
    found: function () { var x = this.peek(); return x.k === "end" ? ", but the line ends" : ", but found " + show(x); }
  };
  function show(x) { return x.k === "str" ? "\"" + x.v + "\"" : x.raw || String(x.v); }

  function num(e) { if (e.t !== "n") { fail("A number is needed here, not text."); } return e.f; }
  function str(e) { if (e.t !== "s") { fail("Text is needed here, not a number. Put text in quote marks."); } return e.f; }
  function N(f) { return { t: "n", f: f }; }
  function S(f) { return { t: "s", f: f }; }
  function check(x) {
    if (x !== x) { fail("This sum has no answer."); }
    if (Math.abs(x) > 1.7e38) { fail("The number is too big."); }
    return x;
  }
  function round(x) { return Math.floor(x + 0.5); }

  var LEVEL = { "OR": 2, "AND": 3, "=": 5, "<": 5, ">": 5, "<=": 5, ">=": 5, "<>": 5, "+": 6, "-": 6, "*": 8, "/": 8, "^": 10 };

  function expression(r, min) {
    var left = unary(r), x, lv;
    min = min || 0;
    while ((x = r.peek()), (x.k === "op" || x.k === "word") && (lv = LEVEL[x.v]) && lv > min) {
      r.next();
      left = join(x.v, left, expression(r, lv));
    }
    return left;
  }

  function join(op, a, b) {
    var f = a.f, g = b.f;
    if (LEVEL[op] === 5) {
      if (a.t !== b.t) { fail("You cannot compare text with a number."); }
      if ((op === "=" || op === "<>") && (a.key || b.key)) {   // INKEY$="o": true when that key is held, whatever else is held
        var other = a.key ? g : f, yes = op === "=" ? 1 : 0;
        return N(function (m) { return m.held(other(m)) ? yes : 1 - yes; });
      }
      return N(op === "=" ? function (m) { return f(m) === g(m) ? 1 : 0; } : op === "<>" ? function (m) { return f(m) !== g(m) ? 1 : 0; }
        : op === "<" ? function (m) { return f(m) < g(m) ? 1 : 0; } : op === ">" ? function (m) { return f(m) > g(m) ? 1 : 0; }
        : op === "<=" ? function (m) { return f(m) <= g(m) ? 1 : 0; } : function (m) { return f(m) >= g(m) ? 1 : 0; });
    }
    if (op === "AND") {                               // a AND b is a when b is true. With text: a$ AND b
      num(b);
      return a.t === "s" ? S(function (m) { var v = f(m); return g(m) ? v : ""; }) : N(function (m) { var v = f(m); return g(m) ? v : 0; });
    }
    if (op === "+" && a.t === "s" && b.t === "s") { return S(function (m) { return f(m) + g(m); }); }
    if (a.t !== b.t && op === "+") { fail("You cannot add text and a number. STR$ turns a number into text."); }
    num(a); num(b);
    if (op === "OR") { return N(function (m) { var v = f(m); return g(m) ? 1 : v; }); }
    if (op === "+") { return N(function (m) { return check(f(m) + g(m)); }); }
    if (op === "-") { return N(function (m) { return f(m) - g(m); }); }
    if (op === "*") { return N(function (m) { return check(f(m) * g(m)); }); }
    if (op === "/") { return N(function (m) { var v = f(m), d = g(m); if (d === 0) { fail("You cannot divide by 0."); } return check(v / d); }); }
    return N(function (m) { return check(Math.pow(f(m), g(m))); });
  }

  function unary(r) {
    if (r.take("-")) { var a = num(expression(r, 9)); return N(function (m) { return -a(m); }); }
    if (r.take("+")) { return expression(r, 9); }
    if (r.take("NOT")) { var b = num(expression(r, 4)); return N(function (m) { return b(m) ? 0 : 1; }); }
    return primary(r);
  }

  function primary(r) {
    var x = r.next(), e;
    if (x.k === "num") { var v = x.v; return N(function () { return v; }); }
    if (x.k === "str") { var s = x.v; e = S(function () { return s; }); return slices(r, e); }
    if (x.k === "op" && x.v === "(") {
      e = expression(r);
      r.need(")", "A closing bracket ) is missing.");
      return e.t === "s" ? slices(r, S(e.f)) : N(e.f);
    }
    if (x.k === "name") { return variable(r, x); }
    if (x.k === "word" && FUNCS.indexOf(x.v) >= 0) { return func(r, x.v); }
    if (x.k === "end") { fail("The line ends too soon. Something is missing at the end."); }
    if (x.k === "word") { fail(x.v + " is a BASIC word, so it cannot be used here. To show the word itself, put it in quote marks."); }
    fail("Something is missing before " + show(x) + ".");
  }

  // (3), (2 TO 5), (TO 4), (4 TO): the part in brackets after text or an array. Already past the "("
  function parts(r) {
    var list = [];
    do {
      var p = { a: null, b: null, to: false };
      if (!r.is("TO")) { p.a = num(expression(r)); }
      if (r.take("TO")) { p.to = true; if (!r.is(")") && !r.is(",")) { p.b = num(expression(r)); } }
      list.push(p);
    } while (r.take(","));
    r.need(")", "A closing bracket ) is missing.");
    return list;
  }
  function span(m, p, len) {                          // works out a part: [start, end], counting from 1
    var a = p.a ? round(p.a(m)) : 1, b = p.to ? (p.b ? round(p.b(m)) : len) : a;
    if (p.to && a > b) { return [a, b]; }             // an empty part is allowed
    if (a < 1 || b > len) { fail("The text has " + len + (len === 1 ? " character" : " characters") + ", so there is no character " + (a < 1 ? a : b) + "."); }
    return [a, b];
  }
  function cut(m, s, p) { var w = span(m, p, s.length); return s.slice(w[0] - 1, Math.max(w[1], w[0] - 1)); }
  function slices(r, e) {
    while (r.take("(")) {
      e = (function (f, ps) {
        if (ps.length > 1) { fail("Only one part can go in brackets after text."); }
        return S(function (m) { return cut(m, f(m), ps[0]); });
      })(e.f, parts(r));
    }
    return e;
  }

  // Which value of an array is meant: checks each number in brackets against DIM
  function place(m, name, arr, ps, count) {
    var at = 0;
    for (var i = 0; i < count; i++) {
      if (ps[i].to) { fail("TO cannot be used in this place."); }
      var n = round(ps[i].a(m));
      if (n < 1 || n > arr.dims[i]) { fail(name + "(" + n + ") does not exist. DIM made " + name + "(1) to " + name + "(" + arr.dims[i] + ")."); }
      at = at * arr.dims[i] + n - 1;
    }
    return at;
  }
  function noArray(name) { fail("There is no array " + name + "() yet. Make it first with DIM."); }

  function variable(r, x) {
    var name = x.v, ps = null;
    if (name.slice(-1) === "$") {
      if (name.length !== 2) { fail("A text variable is one letter and $, such as n$. " + x.raw + " is too long."); }
      if (r.take("(")) { ps = parts(r); }
      return slices(r, S(function (m) { return m.getText(name, ps); }));
    }
    if (r.is("(")) {
      if (name.length !== 1) { fail(near(x.raw, FUNCS) && name.length > 2 ? "BASIC does not know " + x.raw + ". Did you mean " + near(x.raw, FUNCS) + "?" : "An array name is one letter, such as a(1)."); }
      r.next(); ps = parts(r);
      return N(function (m) {
        var arr = m.arrays[name];
        if (!arr) { noArray(name); }
        if (ps.length !== arr.dims.length) { fail(name + "() needs " + arr.dims.length + " number" + (arr.dims.length > 1 ? "s" : "") + " in its brackets."); }
        return arr.data[place(m, name, arr, ps, ps.length)];
      });
    }
    return N(function (m) {
      var v = m.vars[name];
      if (v === undefined) { fail("There is no variable called " + x.raw + " yet. To show the word, use quote marks: \"" + x.raw + "\". To use a variable, give it a value first: LET " + x.raw + "=0"); }
      return v;
    });
  }

  function func(r, w) {
    var a, b;
    if (w === "RND") { return N(function (m) { return m.random(); }); }
    if (w === "PI") { return N(function () { return Math.PI; }); }
    if (w === "INKEY$") { var k = S(function (m) { return m.lastKey(); }); k.key = true; return k; }
    if (w === "BIN") { fail("BIN needs eight digits after it, each one 0 or 1."); }
    if (w === "ATTR" || w === "SCREEN$") {
      r.need("(", w + " needs a row and a column in brackets, such as " + w + " (10,5).");
      a = num(expression(r)); r.need(",", w + " needs a row, a comma and a column."); b = num(expression(r)); r.need(")", "A closing bracket ) is missing.");
      return w === "ATTR" ? N(function (m) { return m.attr[m.cell(a(m), b(m))]; }) : S(function (m) { return m.readChar(m.cell(a(m), b(m))); });
    }
    var e = expression(r, 11), f = e.f;              // a function takes only the value right after it: INT x+1 is (INT x)+1
    if (w === "LEN") { str(e); return N(function (m) { return f(m).length; }); }
    if (w === "CODE") { str(e); return N(function (m) { var s = f(m); return s ? s.charCodeAt(0) : 0; }); }
    if (w === "VAL") {
      str(e);
      return N(function (m) {
        var s = f(m), rd, v;
        try { rd = new Reader(lex(tidy(s))); v = num(expression(rd)); if (!rd.atEnd()) { throw 0; } } catch (err) { fail("VAL cannot turn \"" + s + "\" into a number."); }
        return v(m);
      });
    }
    if (w === "USR") {
      if (e.t !== "s") { fail("Use USR with a letter in quote marks, such as USR \"a\"."); }
      return N(function (m) {
        var s = f(m).toLowerCase(), n = s.charCodeAt(0) - 97;
        if (s.length !== 1 || n < 0 || n > 20) { fail("USR needs one letter from \"a\" to \"u\"."); }
        return UDG + n * 8;
      });
    }
    num(e);
    if (w === "CHR$") {
      return S(function (m) { var n = round(f(m)); if (n < 0 || n > 255) { fail("CHR$ needs a number from 0 to 255."); } return String.fromCharCode(n); });
    }
    if (w === "STR$") { return S(function (m) { return numText(f(m)); }); }
    return N(w === "INT" ? function (m) { return Math.floor(f(m)); } : w === "ABS" ? function (m) { return Math.abs(f(m)); }
      : w === "SGN" ? function (m) { var v = f(m); return v > 0 ? 1 : v < 0 ? -1 : 0; }
      : w === "SQR" ? function (m) { var v = f(m); if (v < 0) { fail("SQR needs a number that is 0 or more."); } return Math.sqrt(v); }
      : w === "SIN" ? function (m) { return Math.sin(f(m)); } : w === "COS" ? function (m) { return Math.cos(f(m)); }
      : w === "TAN" ? function (m) { return check(Math.tan(f(m))); } : w === "EXP" ? function (m) { return check(Math.exp(f(m))); }
      : function (m) { var v = f(m); if (v <= 0) { fail("LN needs a number above 0."); } return Math.log(v); });
  }

  function numText(x) {                               // numbers show up to 8 digits, as on the real machine
    if (x === 0) { return "0"; }
    var s = String(Number(x.toPrecision(8))), a = Math.abs(x);
    if (a >= 1e8 || a < 1e-5) { s = Number(x.toPrecision(8)).toExponential().replace("e", "E"); }
    return s;
  }

  /* ---------- 4. Commands ---------- */
  // Each command becomes a function (machine). It can move the program on by changing machine.pc.

  var UDG = 65368;                                    // where the 21 picture letters start in memory (the real 48K address)

  function whole(m, f, lo, hi, what) {
    var v = round(f(m));
    if (v < lo || v > hi) { fail(what + " needs a number from " + lo + " to " + hi + ", not " + numText(v) + "."); }
    return v;
  }
  var COLOUR_MAX = { INK: 9, PAPER: 9, BRIGHT: 1, FLASH: 1, INVERSE: 1, OVER: 1 };

  function letter(name, what) { if (name.length !== 1) { fail(what + " needs a variable with a one-letter name, such as n."); } }

  // Something that can be given a value: x, n$, a(3), n$(2), n$(1 TO 4)
  function target(r, what) {
    var x = r.next(), ps = null;
    if (x.k === "word") { fail(x.v + " is a BASIC word, so it cannot be a variable name."); }
    if (x.k !== "name") { fail(what + " needs a variable name."); }
    var name = x.v, text = name.slice(-1) === "$";
    if (text && name.length !== 2) { fail("A text variable is one letter and $, such as n$. " + x.raw + " is too long."); }
    if (r.is("(") && !text && name.length !== 1) { fail("An array name is one letter, such as a(1)."); }
    if (r.take("(")) { ps = parts(r); }
    return { t: text ? "s" : "n", name: name, set: text ? function (m, v) { m.setText(name, ps, v); } : function (m, v) { m.setNumber(name, ps, v); } };
  }

  function printItems(r) {                            // the things after PRINT, as a list of small functions
    var list = [], line = true, x;
    while (!r.atEnd()) {
      line = true;
      if (r.take(";")) { line = false; continue; }
      if (r.take(",")) { list.push(function (m) { m.comma(); }); line = false; continue; }
      if (r.take("'")) { list.push(function (m) { m.newLine(); }); line = false; continue; }
      x = r.peek();
      if (r.take("AT")) {
        list.push((function (a, b) { return function (m) { m.at(a(m), b(m)); }; })(num(expression(r)), (r.need(",", "AT needs a row, a comma and a column, such as AT 10,5."), num(expression(r)))));
      } else if (r.take("TAB")) {
        list.push((function (a) { return function (m) { m.tab(round(a(m))); }; })(num(expression(r))));
      } else if (x.k === "word" && COLOUR_MAX[x.v]) {
        r.next();
        list.push((function (w, a) { return function (m) { m.now[w] = whole(m, a, 0, COLOUR_MAX[w], w); }; })(x.v, num(expression(r))));
      } else {
        list.push((function (e) { return e.t === "s" ? function (m) { m.write(e.f(m)); } : function (m) { m.write(numText(e.f(m))); }; })(expression(r)));
      }
      if (!r.atEnd() && !r.is(";") && !r.is(",") && !r.is("'")) {
        if (r.peek().k === "name") { fail("Text needs quote marks round it, such as PRINT \"Hello there\". To show two things, put ; between them."); }
        fail("Put ; between two things in PRINT" + r.found() + ".");
      }
    }
    if (line) { list.push(function (m) { m.newLine(); }); }
    return list;
  }

  var MAKE = {
    REM: function (r) { r.i = r.t.length; return function () {}; },
    CLS: function () { return function (m) { m.cls(); }; },
    STOP: function () { return function (m) { m.finish("stop"); }; },
    RETURN: function () {
      return function (m) { if (!m.stack.length) { fail("RETURN has nowhere to go back to. It only works after GO SUB."); } m.pc = m.stack.pop(); };
    },
    CLEAR: function () { return function (m) { m.clear(); m.cls(); }; },
    PRINT: function (r) {
      var list = printItems(r);
      return function (m) { m.now = Object.create(m.pen); for (var i = 0; i < list.length; i++) { list[i](m); } };
    },
    LET: function (r) {
      var to = target(r, "LET"), from;
      r.need("=", "LET needs an = sign, such as LET x=5" + r.found() + ".");
      from = expression(r);
      if (from.t !== to.t) { fail(to.t === "s" ? to.name + " holds text, so put the text in quote marks." : to.name + " holds a number. A variable for text ends in $."); }
      return function (m) { to.set(m, from.f(m)); };
    },
    "GO TO": function (r) {
      var n = num(expression(r));
      return function (m) { m.jump(n(m)); };
    },
    "GO SUB": function (r) {
      var n = num(expression(r));
      return function (m) {
        if (m.stack.length > 2000) { fail("Too many GO SUBs without a RETURN."); }
        m.stack.push(m.pc); m.jump(n(m));
      };
    },
    IF: function (r) {
      var c = num(expression(r));
      r.need("THEN", "IF needs THEN after the question" + r.found() + ".");
      if (r.peek().k === "num") { fail("Write THEN GO TO " + show(r.peek()) + ". BASIC needs a command after THEN."); }
      r.again = true;                                 // the next command follows THEN, with no colon
      return function (m) { if (!c(m)) { m.pc = m.code[m.pc - 1].skip; } };
    },
    FOR: function (r) {
      var x = r.next(), a, b, s;
      if (x.k !== "name" || x.v.slice(-1) === "$") { fail("FOR needs a variable with a one-letter name, such as FOR n=1 TO 10."); }
      letter(x.v, "FOR");
      r.need("=", "FOR needs an = sign, such as FOR n=1 TO 10."); a = num(expression(r));
      r.need("TO", "FOR needs TO, such as FOR n=1 TO 10" + r.found() + "."); b = num(expression(r));
      s = r.take("STEP") ? num(expression(r)) : function () { return 1; };
      var op = function (m) {
        var start = a(m), end = b(m), step = s(m);
        m.vars[x.v] = start;
        m.loops[x.v] = { end: end, step: step, pc: m.pc };
        if (step >= 0 ? start > end : start < end) {  // nothing to do: go to the command after NEXT
          for (var i = m.pc; i < m.code.length; i++) { if (m.code[i].next === x.v) { m.pc = i + 1; return; } }
          fail("FOR " + x.v + " has no NEXT " + x.v + ".");
        }
      };
      return op;
    },
    NEXT: function (r, info) {
      var x = r.next();
      if (x.k !== "name") { fail("NEXT needs the letter of its loop, such as NEXT n."); }
      letter(x.v, "NEXT");
      info.next = x.v;
      return function (m) {
        var L = m.loops[x.v];
        if (!L) { fail("NEXT " + x.v + " has no FOR " + x.v + " before it."); }
        var v = m.vars[x.v] += L.step;
        if (L.step >= 0 ? v <= L.end : v >= L.end) { m.pc = L.pc; }
      };
    },
    INPUT: function (r) {
      var list = [], x;
      while (!r.atEnd()) {
        x = r.peek();
        if (r.take(";") || r.take(",")) { continue; }
        if (x.k === "str") { r.next(); list.push({ text: x.v }); } else { list.push({ to: target(r, "INPUT") }); }
      }
      if (!list.some(function (p) { return p.to; })) { fail("INPUT needs a variable to keep the answer in, such as INPUT n$."); }
      return function (m) { m.ask = { list: list, i: 0, prompt: "" }; m.nextAsk(); };
    },
    BEEP: function (r) {
      var d = num(expression(r)); r.need(",", "BEEP needs two numbers: how long, then how high. For example BEEP 0.5,12."); var p = num(expression(r));
      return function (m) {
        var secs = d(m), pitch = p(m);
        if (secs < 0 || secs > 10) { fail("BEEP can last from 0 to 10 seconds."); }
        if (pitch < -60 || pitch > 69) { fail("BEEP needs a note from -60 to 69."); }
        m.beep(secs, 261.63 * Math.pow(2, pitch / 12));
      };
    },
    PAUSE: function (r) {
      var n = num(expression(r));
      return function (m) { var v = whole(m, n, 0, 65535, "PAUSE"); m.units = 0; if (v) { m.wait = v; } else { m.waitKey = true; m.newKey = false; } };
    },
    BORDER: function (r) { var n = num(expression(r)); return function (m) { m.border = whole(m, n, 0, 7, "BORDER"); }; },
    DIM: function (r) {
      var x = r.next(), dims = [];
      if (x.k !== "name") { fail("DIM needs an array name, such as DIM a(5)."); }
      if (x.v.replace("$", "").length !== 1) { fail("An array name is one letter, such as a or a$."); }
      r.need("(", "DIM needs a size in brackets, such as DIM a(5).");
      do { dims.push(num(expression(r))); } while (r.take(","));
      r.need(")", "A closing bracket ) is missing.");
      return function (m) {
        var d = dims.map(function (f) { return whole(m, f, 1, 5000, "DIM"); }), text = x.v.length === 2;
        var len = text ? d.pop() : 0, n = d.reduce(function (a, b) { return a * b; }, 1), blank = text ? pad("", len) : 0, data = [];
        if (n * (len || 1) > 40000) { fail("This array is too big."); }
        while (data.length < n) { data.push(blank); }
        if (text) { delete m.vars[x.v]; }
        m.arrays[x.v] = { dims: d, len: len, data: data };
      };
    },
    READ: function (r) {
      var list = [];
      do { list.push(target(r, "READ")); } while (r.take(","));
      return function (m) {
        list.forEach(function (to) {
          var item = m.data[m.dataAt];
          if (!item) { fail("There is no DATA left to READ."); }
          if (item.e.t !== to.t) { fail("READ " + to.name + " needs " + (to.t === "s" ? "text" : "a number") + ", but the DATA in line " + item.line + " is " + (to.t === "s" ? "a number" : "text") + "."); }
          m.dataAt++;
          to.set(m, item.e.f(m));
        });
      };
    },
    DATA: function (r, info) {
      info.data = [];
      do { info.data.push(expression(r)); } while (r.take(","));
      return function () {};
    },
    RESTORE: function (r) {
      var n = r.atEnd() ? null : num(expression(r));
      return function (m) {
        var line = n ? round(n(m)) : 0;
        m.dataAt = 0;
        while (m.dataAt < m.data.length && m.data[m.dataAt].line < line) { m.dataAt++; }
      };
    },
    POKE: function (r) {
      var a = num(expression(r)); r.need(",", "POKE needs a comma between the address and the number."); var b = num(expression(r));
      return function (m) {
        var at = round(a(m)) - UDG, v = whole(m, b, 0, 255, "POKE");
        if (at < 0 || at >= 168) { fail("In this BASIC, POKE only draws pictures: POKE USR \"a\"+n,number."); }
        m.udg[at] = v;
      };
    },
    RANDOMIZE: function (r) {
      var n = r.atEnd() ? null : num(expression(r));
      return function (m) { var v = n ? whole(m, n, 0, 65535, "RANDOMIZE") : 0; m.seed = v || (m.frames % 65535) + 1; };
    },
    RUN: function (r) {
      var n = r.atEnd() ? null : num(expression(r));
      return function (m) { var to = n ? n(m) : 0; m.clear(); m.cls(); m.dataAt = 0; m.jump(to); };
    },
    LIST: function (r) {
      var n = r.atEnd() ? null : num(expression(r));
      return function (m) {
        var from = n ? round(n(m)) : 0;
        m.now = Object.create(m.pen);
        m.lines.forEach(function (l) { if (l.n >= from) { m.write(("   " + l.n).slice(-4) + " " + l.src); m.newLine(); } });
      };
    },
    SAVE: function (r) { return tape(r, "SAVE", function (m, name, arr) { m.store.set(name, JSON.stringify(arr)); }); },
    LOAD: function (r) {
      return tape(r, "LOAD", function (m, name, arr) {
        var got = null;
        try { got = JSON.parse(m.store.get(name)); } catch (e) { got = null; }
        // Nothing saved yet (or it does not fit): the array stays as DIM made it
        if (got && got.data && got.data.length === arr.data.length && got.data.every(function (v) { return typeof v === typeof arr.data[0]; })) { arr.data = got.data; }
      });
    }
  };
  ["INK", "PAPER", "BRIGHT", "FLASH", "INVERSE", "OVER"].forEach(function (w) {
    MAKE[w] = function (r) { var n = num(expression(r)); return function (m) { m.pen[w] = whole(m, n, 0, COLOUR_MAX[w], w); }; };
  });

  function tape(r, w, act) {                          // SAVE "best" DATA b()
    var how = w + " keeps an array, such as " + w + " \"best\" DATA b().";
    var name = str(expression(r)), x;
    r.need("DATA", how); x = r.next();
    if (x.k !== "name") { fail(how); }
    r.need("(", how); r.need(")", how);
    return function (m) { if (!m.arrays[x.v]) { noArray(x.v); } act(m, name(m), m.arrays[x.v]); };
  }

  function pad(s, len) { while (s.length < len) { s += " "; } return s.slice(0, len); }

  function compile(src, line) {                       // one line of commands -> [{run, line, ...}]
    var r = new Reader(lex(tidy(src))), out = [], x, info;
    while (r.take(":")) { /* extra colons are fine */ }
    while (r.peek().k !== "end") {
      x = r.next();
      if (x.k === "word" && MAKE[x.v]) {
        r.again = false;
        info = { line: line, part: out.length + 1 };
        info.run = MAKE[x.v](r, info);
        out.push(info);
        if (r.again && !r.atEnd()) { continue; }
        if (r.again) { fail("Write a command after THEN."); }
      } else if (x.k === "word" && NOT_HERE.indexOf(x.v) >= 0) {
        fail(x.v + " is a real Spectrum command, but it is not in this version.");
      } else if (x.k === "word") {
        fail("A line cannot start a command with " + x.v + ".");
      } else if (x.k === "name" && (r.is("=") || r.is("("))) {
        fail(near(x.raw, COMMANDS) && r.is("(") ? "BASIC does not know " + x.raw + ". Did you mean " + near(x.raw, COMMANDS) + "?" : "Start with LET to set a variable: LET " + x.raw + "=...");
      } else if (x.k === "name") {
        var guess = near(x.raw, COMMANDS);
        fail("BASIC does not know " + x.raw + "." + (guess ? " Did you mean " + guess + "?" : ""));
      } else {
        fail("A command is needed here, not " + show(x) + ".");
      }
      if (!r.atEnd()) { fail(x.v + " does not need " + show(r.peek()) + " here. Use : between two commands."); }
      while (r.take(":")) { /* next command */ }
    }
    return out;
  }

  /* ---------- 5. The machine ---------- */

  // opts: beep(seconds, frequency), store {get(name), set(name, text)}, seed
  function Machine(opts) {
    opts = opts || {};
    this.onBeep = opts.beep || function () {};
    this.store = opts.store || { d: {}, get: function (k) { return this.d[k] || null; }, set: function (k, v) { this.d[k] = v; } };
    this.seed = opts.seed === undefined ? Math.floor(Math.random() * 65536) : opts.seed;
    this.pix = new Uint8Array(6144);                  // 768 squares, 8 rows each
    this.attr = new Uint8Array(768);                  // colours of each square: flash 128, bright 64, paper x 8, ink
    this.udg = new Uint8Array(168);
    this.frames = 0;
    this.state = "ready";                             // ready, running, asking, done, error
    this.lines = []; this.program = []; this.code = []; this.data = [];
    this.keys = {}; this.order = [];
    this.reset();
  }

  Machine.prototype = {
    // --- the program ---
    // Reads a whole program. Returns a list of mistakes: [{line, message}]. No mistakes: it is ready for start()
    load: function (text) {
      var errors = [], seen = {}, self = this;
      this.lines = []; this.program = [];
      text.split(/\r?\n/).forEach(function (raw, i) {
        var m = /^\s*(\d+)\s*(.*?)\s*$/.exec(raw);
        if (!raw.trim()) { return; }
        if (!m) { errors.push({ line: 0, row: i + 1, message: "Row " + (i + 1) + " needs a line number at the start, such as 10." }); return; }
        var n = parseInt(m[1], 10);
        if (n < 1 || n > 9999) { errors.push({ line: n, row: i + 1, message: "Line numbers go from 1 to 9999." }); return; }
        if (seen[n]) { errors.push({ line: n, row: i + 1, message: "Line " + n + ": there are two lines with this number." }); return; }
        seen[n] = 1;
        try { self.lines.push({ n: n, src: m[2], code: compile(m[2], n) }); } catch (e) {
          if (!e.basic) { throw e; }
          errors.push({ line: n, row: i + 1, message: "Line " + n + ": " + e.message });
        }
      });
      this.lines.sort(function (a, b) { return a.n - b.n; });
      this.link();
      return errors;
    },
    // Types one line, as at the keyboard. With a number: adds, changes or removes that line. Without: does it now
    enter: function (text) {
      var m = /^\s*(\d+)\s*(.*?)\s*$/.exec(text), self = this;
      try {
        if (m) {
          var n = parseInt(m[1], 10), code = m[2] ? compile(m[2], n) : null;
          if (n < 1 || n > 9999) { fail("Line numbers go from 1 to 9999."); }
          this.lines = this.lines.filter(function (l) { return l.n !== n; });
          if (code) { this.lines.push({ n: n, src: m[2], code: code }); }
          this.lines.sort(function (a, b) { return a.n - b.n; });
          this.link();
          return "";
        }
        var now = compile(text, 0);
        this.link();
        this.pc = this.code.length;
        now.forEach(function (c) { self.code.push(c); });
        this.code.push({ end: true, line: 0 });
        now.forEach(function (c) { c.skip = self.code.length - 1; });
        this.stack = []; this.units = 0; this.wait = 0; this.waitKey = false; this.state = "running";
        return "";
      } catch (e) { if (!e.basic) { throw e; } return e.message; }
    },
    link: function () {                               // joins the lines into one list of commands
      var code = [], data = [], starts = [];
      this.lines.forEach(function (l) {
        starts.push({ n: l.n, at: code.length });
        var after = code.length + l.code.length;
        l.code.forEach(function (c) {
          c.skip = after; code.push(c);
          (c.data || []).forEach(function (e) { data.push({ e: e, line: l.n }); });
        });
      });
      code.push({ end: true, line: 0 });
      this.code = code; this.data = data; this.starts = starts; this.programEnd = code.length - 1;
    },
    jump: function (n) {                              // to that line, or the next one after it if it does not exist
      n = round(n);
      if (n < 0 || n > 9999) { fail("Line numbers go from 1 to 9999."); }
      var lo = 0, hi = this.starts.length;
      while (lo < hi) { var mid = (lo + hi) >> 1; if (this.starts[mid].n < n) { lo = mid + 1; } else { hi = mid; } }
      this.pc = lo < this.starts.length ? this.starts[lo].at : this.programEnd;
    },
    reset: function () {                              // as when the computer is switched on
      this.pen = { INK: 0, PAPER: 7, BRIGHT: 0, FLASH: 0, INVERSE: 0, OVER: 0 };
      this.now = Object.create(this.pen);
      this.border = 7;
      for (var i = 0; i < 168; i++) { this.udg[i] = fontRow(65 + (i >> 3), i & 7); }   // the picture letters start as A to U
      this.clear(); this.cls();
      this.dataAt = 0; this.units = 0; this.wait = 0; this.waitKey = false; this.newKey = false; this.ask = null; this.error = null;
    },
    clear: function () { this.vars = {}; this.arrays = {}; this.loops = {}; this.stack = []; },
    start: function () { this.reset(); this.pc = 0; this.lastLine = 0; this.state = "running"; },
    stop: function () { if (this.state === "running" || this.state === "asking") { this.finish("stopped"); } },
    finish: function (why) { this.state = "done"; this.why = why; this.ask = null; this.units = 0; this.wait = 0; this.waitKey = false; },

    // --- the clock: call 50 times a second ---
    frame: function () {
      this.frames++;
      this.letGo();
      if (this.state !== "running") { return; }
      if (this.waitKey) { if (!this.newKey) { return; } this.waitKey = false; }
      if (this.wait > 0 && --this.wait > 0) { return; }
      this.units += SPEED;
      var c;
      try {
        while (this.units > 0 && this.state === "running" && !this.wait && !this.waitKey) {
          c = this.code[this.pc];
          if (c.end) { this.finish("end"); break; }
          this.pc++; this.units--;
          this.lastLine = c.line;
          c.run(this);
        }
      } catch (e) {
        if (!e.basic) { throw e; }
        this.finish("error");
        this.state = "error";
        this.error = { line: this.lastLine, message: (this.lastLine ? "Line " + this.lastLine + ": " : "") + e.message };
      }
      if (this.wait || this.waitKey) { this.units = 0; }
    },
    beep: function (secs, freq) { this.onBeep(secs, freq); this.units -= secs * 50 * SPEED; },
    random: function () { this.seed = (this.seed + 1) * 75 % 65537 - 1; return this.seed / 65536; },

    // --- keys ---
    // A quick tap counts until the program has looked at it once, so no tap is lost between two looks
    keyDown: function (k) {
      if (!this.keys[k] || this.keys[k].up) { this.newKey = true; this.order = this.order.filter(function (o) { return o !== k; }); this.order.push(k); }
      this.keys[k] = { up: 0, seen: false };
    },
    keyUp: function (k) { if (this.keys[k] && !this.keys[k].up) { this.keys[k].up = this.frames + 1; } },
    noKeys: function () { this.keys = {}; this.order = []; },
    letGo: function () {
      var self = this;
      this.order = this.order.filter(function (k) {
        var s = self.keys[k];
        if (s && (!s.up || (!s.seen && self.frames - s.up < 25))) { return true; }
        delete self.keys[k]; return false;
      });
    },
    held: function (k) { if (k === "") { return !this.order.length; } var s = this.keys[k]; if (s) { s.seen = true; } return !!s; },
    lastKey: function () { var k = this.order[this.order.length - 1]; if (k === undefined) { return ""; } this.keys[k].seen = true; return k; },

    // --- INPUT ---
    nextAsk: function () {
      var a = this.ask;
      while (a.i < a.list.length && a.list[a.i].text !== undefined) { a.prompt += a.list[a.i].text; a.i++; }
      this.lower(a.i < a.list.length ? a.prompt : "");
      if (a.i < a.list.length) { this.state = "asking"; a.number = a.list[a.i].to.t === "n"; this.typed(""); } else { this.ask = null; this.state = "running"; }
    },
    typed: function (s) { if (this.ask) { this.lower(this.ask.prompt + s + "\x8f"); } },   // shows the answer while it is typed, with a cursor block
    answer: function (s) {                            // returns a message when the answer cannot be used
      var a = this.ask;
      if (!a) { return ""; }
      if (a.number) {
        if (!/^\s*[-+]?(\d+\.?\d*|\.\d+)\s*$/.test(tidy(s))) { return "Type a number, such as 7."; }
        s = parseFloat(tidy(s));
      } else { s = tidy(s).replace(/[^\x20-\x7f]/g, "?"); }
      try { a.list[a.i].to.set(this, s); } catch (e) {
        if (!e.basic) { throw e; }
        this.finish("error"); this.state = "error"; this.error = { line: this.lastLine, message: "Line " + this.lastLine + ": " + e.message };
        return "";
      }
      a.i++; a.prompt = ""; this.nextAsk();
      return "";
    },
    lower: function (s) {                             // the two rows under the picture
      s = s.slice(-64);
      for (var i = 0; i < 64; i++) { this.glyph(704 + i, i < s.length ? s.charCodeAt(i) : 32, 0, 0); this.attr[704 + i] = this.border * 8 + (this.border < 4 ? 7 : 0); }
    },

    // --- variables ---
    setNumber: function (name, ps, v) {
      if (!ps) { this.vars[name] = v; return; }
      var arr = this.arrays[name];
      if (!arr) { noArray(name); }
      if (ps.length !== arr.dims.length) { fail(name + "() needs " + arr.dims.length + " number" + (arr.dims.length > 1 ? "s" : "") + " in its brackets."); }
      arr.data[place(this, name, arr, ps, ps.length)] = v;
    },
    getText: function (name, ps) {
      var arr = this.arrays[name], v = this.vars[name];
      if (arr) {
        ps = ps || [];
        if (ps.length < arr.dims.length || ps.length > arr.dims.length + 1) { fail(name + "() needs " + arr.dims.length + " number" + (arr.dims.length > 1 ? "s" : "") + " in its brackets."); }
        v = arr.data[place(this, name, arr, ps, arr.dims.length)];
        return ps.length > arr.dims.length ? cut(this, v, ps[ps.length - 1]) : v;
      }
      if (v === undefined) { fail("There is no variable called " + name + " yet. Give it some text first: LET " + name + "=\"\""); }
      if (!ps) { return v; }
      if (ps.length > 1) { noArray(name); }
      return cut(this, v, ps[0]);
    },
    setText: function (name, ps, v) {
      var arr = this.arrays[name], old, at = 0, part = null, w;
      if (arr) {
        ps = ps || [];
        if (ps.length < arr.dims.length || ps.length > arr.dims.length + 1) { fail(name + "() needs " + arr.dims.length + " number" + (arr.dims.length > 1 ? "s" : "") + " in its brackets."); }
        at = place(this, name, arr, ps, arr.dims.length); old = arr.data[at];
        if (ps.length > arr.dims.length) { part = ps[ps.length - 1]; } else { arr.data[at] = pad(v, arr.len); return; }
      } else {
        if (!ps) { this.vars[name] = v; return; }
        old = this.vars[name]; part = ps[0];
        if (old === undefined || ps.length > 1) { noArray(name); }
      }
      w = span(this, part, old.length);               // LET n$(2 TO 3)="ab" changes only that part
      if (w[1] >= w[0]) { old = old.slice(0, w[0] - 1) + pad(v, w[1] - w[0] + 1) + old.slice(w[1]); }
      if (arr) { arr.data[at] = old; } else { this.vars[name] = old; }
    },

    // --- the screen ---
    colour: function () { var p = this.pen; return p.FLASH * 128 + p.BRIGHT * 64 + (p.PAPER > 7 ? 7 : p.PAPER) * 8 + (p.INK > 7 ? 0 : p.INK); },
    cls: function () {
      this.pix.fill(0); this.attr.fill(this.colour());
      this.attr.fill(this.border * 8 + (this.border < 4 ? 7 : 0), 704);
      this.row = 0; this.col = 0;
    },
    cell: function (r, c) {
      r = round(r); c = round(c);
      if (r < 0 || r > 21 || c < 0 || c > 31) { fail("Row " + r + ", column " + c + " is off the screen. Rows go from 0 to 21, columns from 0 to 31."); }
      return r * 32 + c;
    },
    at: function (r, c) { var n = this.cell(r, c); this.row = n >> 5; this.col = n & 31; },
    newLine: function () {
      if (this.row > 21) { this.scroll(); }           // row 22 means "one more line needs a scroll"
      this.col = 0; this.row++;
    },
    comma: function () { if (this.col >= 16) { this.newLine(); } else { this.tab(16); } },
    tab: function (c) {
      c = ((c % 32) + 32) % 32;
      if (this.col === 32 || this.col > c) { this.newLine(); }
      while (this.col < c) { this.put(32); }
    },
    scroll: function () {                             // moves rows 1 to 21 up by one
      this.pix.copyWithin(0, 256, 5632); this.attr.copyWithin(0, 32, 704);
      this.pix.fill(0, 5376, 5632); this.attr.fill(this.colour(), 672, 704);
      this.row = 21; this.units -= SCROLL_COST * SPEED;
    },
    write: function (s) { for (var i = 0; i < s.length; i++) { this.put(s.charCodeAt(i)); } },
    put: function (code) {
      if (code === 13) { this.newLine(); return; }
      if (code === 6) { this.comma(); return; }
      if (code === 8) { if (this.col > 0) { this.col--; } return; }
      if (this.col > 31) { this.newLine(); }
      if (this.row > 21) { this.scroll(); }
      var n = this.row * 32 + this.col, p = this.now, old = this.attr[n];
      var paper = p.PAPER === 8 ? (old >> 3) & 7 : p.PAPER, ink = p.INK === 8 ? old & 7 : p.INK;   // 8 keeps the colour that is there
      if (paper === 9) { paper = ink === 9 || ink < 4 ? 7 : 0; }                                   // 9 picks black or white, whichever stands out
      if (ink === 9) { ink = paper < 4 ? 7 : 0; }
      this.glyph(n, code, p.INVERSE, p.OVER);
      this.attr[n] = p.FLASH * 128 + p.BRIGHT * 64 + paper * 8 + ink;
      this.col++;
    },
    glyph: function (n, code, inverse, over) {
      for (var i = 0; i < 8; i++) {
        var b = code >= 144 && code < 165 ? this.udg[(code - 144) * 8 + i] : fontRow(code, i);
        if (inverse) { b ^= 255; }
        this.pix[n * 8 + i] = over ? this.pix[n * 8 + i] ^ b : b;
      }
    },
    readChar: function (n) {                          // which letter is in a square ("" if it is a picture)
      for (var c = 32; c < 128; c++) {
        for (var i = 0; i < 8 && this.pix[n * 8 + i] === fontRow(c, i); i++) { /* same so far */ }
        if (i === 8) { return String.fromCharCode(c); }
      }
      return "";
    },
    text: function () {                               // the whole screen as text, for screen readers and for marking tasks
      var out = [];
      for (var r = 0; r < 24; r++) { var s = ""; for (var c = 0; c < 32; c++) { s += this.readChar(r * 32 + c) || "?"; } out.push(s.replace(/ +$/, "")); }
      return out.join("\n").replace(/\n+$/, "");
    },
    // Paints the picture into an RGBA array, w dots wide, with the border round it. steady: no FLASH (for people who turn motion off)
    draw: function (rgba, side, steady) {
      var w = 256 + side * 2, h = 192 + side * 2, out = new Uint32Array(rgba.buffer), swap = !steady && (this.frames >> 4) & 1;
      out.fill(COLOURS[this.border]);
      for (var n = 0; n < 768; n++) {
        var a = this.attr[n], up = a & 64 ? 8 : 0, ink = COLOURS[(a & 7) + up], paper = COLOURS[((a >> 3) & 7) + up], t;
        if (swap && a & 128) { t = ink; ink = paper; paper = t; }
        var at = (side + (n >> 5) * 8) * w + side + (n & 31) * 8;
        for (var i = 0; i < 8; i++, at += w) { for (var b = this.pix[n * 8 + i], x = 0; x < 8; x++) { out[at + x] = b & (128 >> x) ? ink : paper; } }
      }
      return h;
    }
  };

  // Black, blue, red, magenta, green, cyan, yellow, white, then the BRIGHT ones. Stored as ABGR numbers for the canvas
  var COLOURS = new Uint32Array(16);
  for (var c = 0; c < 16; c++) {
    var on = c > 7 ? 255 : 205;
    COLOURS[c] = (0xFF000000 | (c & 1 ? on << 16 : 0) | (c & 4 ? on << 8 : 0) | (c & 2 ? on : 0)) >>> 0;
  }

  G.BasicRun = { Machine: Machine, SPEED: SPEED, DIFFERENCES: DIFFERENCES, WORDS: { commands: COMMANDS, functions: FUNCS, other: OTHER } };
  if (typeof module !== "undefined" && module.exports) { module.exports = G.BasicRun; }
})(typeof window !== "undefined" ? window : globalThis);
