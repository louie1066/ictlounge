/* Logo Course "Draw with Logo" (logo-course/ pages, built by generate.py from content/logo-course).
   The lesson player is js/py-course.js, the same as the Python and HTML courses. This file gives it what is different for Logo,
   as window.LogoCourse. It must load before py-course.js.

   Parts of this file:
   1. Words: every Logo command this course knows, its short name, what it needs after it, and the colours
   2. Reading the code: splits it into words, then builds the program, with a clear message (and line number) for each mistake
   3. Running the program: moves an invisible turtle and records every move, turn, fill and label as a list of events.
      Nothing is drawn yet, so Submit can check a program at once and the drawing can then be played at any speed.
   4. Checks for Submit: lines, shape (compared with a target drawing), ends_at, closed, colours, pen_size, fills, label, proc, bg,
      code_has / code_lacks and valid
   5. Drawing: plays the events on a canvas with a moving turtle (speed setting, grid, trace outline, Save picture)
   6. The editor: code box with colours and line numbers, the drawing, the yellow "Fix this" box;
      Try it editors have Run only, task editors have Run, Submit, Save and Upload */
(function () {
  "use strict";

  /* ---------- 1. Words ---------- */

  // kinds of input: n = a number, c = a colour, a = anything (a number, a word or a list), b = commands in [ ]
  var SPECS = [
    [["FORWARD", "FD"], "n", "FD 50"],
    [["BACK", "BK"], "n", "BK 50"],
    [["RIGHT", "RT"], "n", "RT 90"],
    [["LEFT", "LT"], "n", "LT 90"],
    [["PENUP", "PU"], "", ""],
    [["PENDOWN", "PD"], "", ""],
    [["SETPENCOLOR", "SETPC", "SETPENCOLOUR", "SETCOLOR", "SETCOLOUR"], "c", "SETPC red"],
    [["SETPENSIZE", "SETWIDTH", "SETPW"], "n", "SETPENSIZE 3"],
    [["SETFILLCOLOR", "SETFC", "SETFILLCOLOUR"], "c", "SETFC yellow"],
    [["FILL"], "", ""],
    [["CLEARSCREEN", "CS"], "", ""],
    [["CLEAN"], "", ""],
    [["HOME"], "", ""],
    [["HIDETURTLE", "HT"], "", ""],
    [["SHOWTURTLE", "ST"], "", ""],
    [["SETXY"], "nn", "SETXY 50 100"],
    [["SETX"], "n", "SETX 50"],
    [["SETY"], "n", "SETY 50"],
    [["SETHEADING", "SETH"], "n", "SETH 90"],
    [["SETBACKGROUND", "SETBG", "SETSCREENCOLOR", "SETSC"], "c", "SETBG black"],
    [["LABEL"], "a", "LABEL [Hello]"],
    [["ARC"], "nn", "ARC 360 50"],
    [["WAIT"], "n", "WAIT 30"],
    [["REPEAT"], "nb", "REPEAT 4 [FD 50 RT 90]"],
    [["IF"], "nb", "IF :size > 5 [FD :size]"],
    [["IFELSE"], "nbb", "IFELSE :n > 5 [FD 50] [BK 50]"],
    [["MAKE"], "qa", "MAKE \"size 50"],
    [["STOP"], "", ""]
  ];
  // Reporters give a number back, so they go where a number goes: FD RANDOM 100
  var REPORTERS = {
    RANDOM: { args: 1, eg: "FD RANDOM 100" }, REPCOUNT: { args: 0, eg: "FD REPCOUNT * 10" }, SQRT: { args: 1, eg: "FD SQRT 100" },
    XCOR: { args: 0, eg: "LABEL XCOR" }, YCOR: { args: 0, eg: "LABEL YCOR" }, HEADING: { args: 0, eg: "LABEL HEADING" },
    SIN: { args: 1, eg: "FD 100 * SIN 30" }, COS: { args: 1, eg: "FD 100 * COS 60" }, ROUND: { args: 1, eg: "FD ROUND 12.6" },
    INT: { args: 1, eg: "FD INT 12.6" }
  };
  var CMD = {};   // any name (long or short) -> { name: the long name, args, eg }
  SPECS.forEach(function (s) {
    s[0].forEach(function (n) { CMD[n] = { name: s[0][0], short: s[0][1] || "", args: s[1], eg: s[2] }; });
  });
  var ALL_NAMES = Object.keys(CMD).concat(Object.keys(REPORTERS), ["TO", "END"]);

  // The 16 standard Logo colour numbers (as in UCBLogo), then colour names
  var PALETTE = ["#000000", "#0000ff", "#00ff00", "#00ffff", "#ff0000", "#ff00ff", "#ffff00", "#ffffff",
    "#9b603b", "#c58812", "#64a240", "#78bbbb", "#ff9577", "#9071d0", "#ffa300", "#b7b7b7"];
  var NAMED = {
    black: "#000000", white: "#ffffff", red: "#ff0000", green: "#008000", blue: "#0000ff", yellow: "#ffff00", orange: "#ffa500",
    purple: "#800080", pink: "#ffc0cb", brown: "#a52a2a", grey: "#808080", gray: "#808080", cyan: "#00ffff", magenta: "#ff00ff",
    lime: "#00ff00", navy: "#000080", teal: "#008080", maroon: "#800000", olive: "#808000", silver: "#c0c0c0", gold: "#ffd700",
    violet: "#ee82ee", indigo: "#4b0082", turquoise: "#40e0d0", skyblue: "#87ceeb", lightblue: "#add8e6", darkblue: "#00008b",
    darkgreen: "#006400", darkred: "#8b0000", lightgreen: "#90ee90", lightgrey: "#d3d3d3", lightgray: "#d3d3d3", beige: "#f5f5dc",
    coral: "#ff7f50", salmon: "#fa8072", tan: "#d2b48c", aqua: "#00ffff", crimson: "#dc143c", hotpink: "#ff69b4",
    chocolate: "#d2691e", khaki: "#f0e68c", lavender: "#e6e6fa", plum: "#dda0dd", forestgreen: "#228b22", royalblue: "#4169e1",
    orchid: "#da70d6", peach: "#ffcba4", mint: "#98ff98", sand: "#c2b280"
  };

  function esc(text) { return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function code(text) { return "<code>" + esc(text) + "</code>"; }

  function distance(a, b) {   // how many letters must change to turn a into b
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) { d[0][j] = j; }
    for (i = 1; i <= a.length; i++) {
      for (j = 1; j <= b.length; j++) {
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      }
    }
    return d[a.length][b.length];
  }
  function closest(word, names) {
    var best = "", bestD = 99;
    names.forEach(function (n) {
      var d = distance(word, n);
      if (d < bestD) { best = n; bestD = d; }
    });
    var limit = word.length <= 3 ? 1 : 2;
    return bestD <= limit ? best : "";
  }

  /* ---------- 2. Reading the code ---------- */

  function LogoError(html, line) { this.html = html; this.line = line; }

  var RE_NUM = /\d+(?:\.\d+)?|\.\d+/y;
  var RE_WORD = /[A-Za-z_][A-Za-z0-9_.?]*/y;
  var RE_QUOTE = /["“”][^\s\[\]()]*/y;
  var RE_VAR = /:([A-Za-z_][A-Za-z0-9_.?]*)/y;
  var RE_OP = /<=|>=|<>|[+\-*\/=<>]/y;

  function sticky(re, text, i) { re.lastIndex = i; return re.exec(text); }

  function tokenize(text) {
    var toks = [], i = 0, line = 1, n = text.length, m;
    while (i < n) {
      var c = text[i];
      if (c === "\n") { line++; i++; continue; }
      if (/\s/.test(c)) { i++; continue; }
      if (c === ";") { while (i < n && text[i] !== "\n") { i++; } continue; }
      if (c === "[" || c === "]" || c === "(" || c === ")") { toks.push({ t: c, v: c, line: line }); i++; continue; }
      if ((m = sticky(RE_NUM, text, i))) { toks.push({ t: "num", v: parseFloat(m[0]), raw: m[0], line: line }); i += m[0].length; continue; }
      if ((m = sticky(RE_WORD, text, i))) { toks.push({ t: "word", v: m[0], u: m[0].toUpperCase(), line: line }); i += m[0].length; continue; }
      if ((m = sticky(RE_QUOTE, text, i))) { toks.push({ t: "quote", v: m[0].slice(1).replace(/[“”"]+$/, ""), line: line }); i += m[0].length; continue; }
      if ((m = sticky(RE_VAR, text, i))) { toks.push({ t: "var", v: m[1], line: line }); i += m[0].length; continue; }
      if (c === ":") { throw new LogoError("Put the name of the variable straight after the colon, with no space, like " + code(":size") + ".", line); }
      if ((m = sticky(RE_OP, text, i))) {
        // A minus with a space before it and none after it is a negative number (SETXY 60 -60), not a take-away sum (60 - 60 or 60-60)
        var neg = m[0] === "-" && (i === 0 || /[\s\[(]/.test(text[i - 1])) && i + 1 < n && !/\s/.test(text[i + 1]);
        toks.push({ t: "op", v: m[0], line: line, neg: neg }); i += m[0].length; continue;
      }
      if (c === ",") { throw new LogoError("Logo does not use commas. Put a space between the numbers instead, like " + code("SETXY 50 100") + ".", line); }
      if (c === "{" || c === "}") { throw new LogoError("Logo uses square brackets " + code("[ ]") + ", not curly ones " + code(c) + ".", line); }
      throw new LogoError("Logo does not know the " + code(c) + " sign. Take it out, or check what you meant to type.", line);
    }
    return toks;
  }

  // Finds every TO ... END first, so a procedure can be used above the place where it is written.
  function splitProcedures(toks) {
    var main = [], procs = {}, i = 0;
    while (i < toks.length) {
      var t = toks[i];
      if (t.t === "word" && t.u === "END") { throw new LogoError("This " + code("END") + " has no " + code("TO") + " before it. Each procedure starts with TO and finishes with END.", t.line); }
      if (!(t.t === "word" && t.u === "TO")) { main.push(t); i++; continue; }
      var nameTok = toks[i + 1];
      if (!nameTok || nameTok.t !== "word" || nameTok.line !== t.line) {
        throw new LogoError(code("TO") + " needs a name after it on the same line, like " + code("TO SQUARE") + ".", t.line);
      }
      var name = nameTok.u;
      if (CMD[name] || REPORTERS[name] || name === "TO" || name === "END") {
        throw new LogoError(code(name) + " is already a Logo word, so it cannot be the name of your procedure. Choose another name, like " + code("TO MY" + name) + ".", t.line);
      }
      if (procs[name]) { throw new LogoError("There are two procedures called " + code(name) + ". Give one of them another name.", t.line); }
      var params = [], j = i + 2;
      while (j < toks.length && toks[j].line === t.line && toks[j].t === "var") { params.push(toks[j].v.toLowerCase()); j++; }
      if (j < toks.length && toks[j].line === t.line) {
        throw new LogoError("On the TO line, only the name and inputs go after " + code("TO") + ", like " + code("TO SQUARE :size") + ". Put the commands on the next lines.", t.line);
      }
      var body = [];
      while (j < toks.length && !(toks[j].t === "word" && toks[j].u === "END")) {
        if (toks[j].t === "word" && toks[j].u === "TO") {
          throw new LogoError("The procedure " + code(name) + " has no " + code("END") + ". Put END on its own line before the next TO.", t.line);
        }
        body.push(toks[j]);
        j++;
      }
      if (j >= toks.length) { throw new LogoError("The procedure " + code(name) + " has no " + code("END") + ". Put END on its own line at the end of it.", t.line); }
      procs[name] = { name: name, params: params, tokens: body, line: t.line };
      i = j + 1;
    }
    return { main: main, procs: procs };
  }

  function isColourName(w) { return Object.prototype.hasOwnProperty.call(NAMED, String(w).toLowerCase()); }

  function Parser(toks, procs, inProc) {
    this.toks = toks; this.p = 0; this.procs = procs; this.inProc = inProc;
  }
  Parser.prototype.peek = function () { return this.toks[this.p]; };
  Parser.prototype.next = function () { return this.toks[this.p++]; };
  Parser.prototype.lastLine = function () { var t = this.toks[this.p - 1] || this.toks[0]; return t ? t.line : 1; };
  Parser.prototype.isStatementWord = function (t) {
    return t && t.t === "word" && (!!CMD[t.u] || !!this.procs[t.u] || t.u === "TO" || t.u === "END");
  };

  Parser.prototype.statements = function (inBrackets) {
    var list = [];
    while (this.p < this.toks.length) {
      if (inBrackets && this.peek().t === "]") { break; }
      list.push(this.statement());
    }
    return list;
  };

  function gluedNumber(word) {   // FD50 -> ["FD", "50"]
    var m = /^([A-Za-z]+?)(\d+(?:\.\d+)?)$/.exec(word);
    return m && CMD[m[1].toUpperCase()] ? [m[1], m[2]] : null;
  }

  Parser.prototype.unknownWord = function (t) {
    var glued = gluedNumber(t.v);
    if (glued) { return new LogoError("Put a space between " + code(glued[0]) + " and " + code(glued[1]) + ", like " + code(glued[0] + " " + glued[1]) + ".", t.line); }
    if (isColourName(t.v)) { return new LogoError(code(t.v) + " is a colour. To draw in it, write " + code("SETPC " + t.v.toLowerCase()) + ".", t.line); }
    var guess = closest(t.u, ALL_NAMES.concat(Object.keys(this.procs)));
    if (guess) {
      var full = CMD[guess] && CMD[guess].name !== guess ? " (short for " + code(CMD[guess].name) + ")" : "";
      return new LogoError("I don't know how to " + code(t.v) + ". Did you mean " + code(guess) + full + "?", t.line);
    }
    return new LogoError("I don't know how to " + code(t.v) + ". Check the spelling. If it is your own procedure, write it first with " +
      code("TO " + t.u) + " and " + code("END") + ".", t.line);
  };

  Parser.prototype.missing = function (name, line, more) {
    var spec = CMD[name] || {}, rep = REPORTERS[name];
    var eg = spec.eg || (rep && rep.eg) || "";
    var what = spec.args === "nn" ? "two numbers" : (spec.args && spec.args[0] === "c") ? "a colour" : spec.args === "a" ? "something to write" :
      this.procs[name] ? (this.procs[name].params.length === 1 ? "an input" : this.procs[name].params.length + " inputs") : "a number";
    if (more) { what = "another number"; }
    var tail = eg ? ", like " + code(eg) : "";
    if (this.procs[name]) { tail = ", like " + code(name + " " + this.procs[name].params.map(function () { return "50"; }).join(" ")); }
    return new LogoError(code(name) + " needs " + what + " after it" + tail + ".", line);
  };

  Parser.prototype.statement = function () {
    var t = this.next();
    if (t.t === "num") {
      return this.fail("I found the number " + code(t.raw) + ", but no command to use it. Each number needs a command just before it, like " + code("FD " + t.raw) + ".", t.line);
    }
    if (t.t === "]") { return this.fail("This " + code("]") + " has no " + code("[") + " before it. Take it out, or add the missing [.", t.line); }
    if (t.t === "[") { return this.fail("This " + code("[") + " starts a list, but there is no command before it. Did you forget " + code("REPEAT 4") + " in front of it?", t.line); }
    if (t.t === "(" || t.t === ")") { return this.fail("Round brackets " + code("( )") + " can only go round a sum, like " + code("FD (20 + 30)") + ".", t.line); }
    if (t.t === "op") { return this.fail("The " + code(t.v) + " sign needs a number on each side, like " + code("FD 20 " + t.v + " 5") + ".", t.line); }
    if (t.t === "quote") { return this.fail(code("\"" + t.v) + " is a word, but there is no command to use it, like " + code("MAKE \"" + t.v + " 50") + ".", t.line); }
    if (t.t === "var") { return this.fail(code(":" + t.v) + " is a variable, but there is no command to use it. Did you mean " + code("FD :" + t.v) + "?", t.line); }
    var u = t.u;
    if (u === "TO") { return this.fail("A procedure cannot start inside another one or inside [ ]. Finish the one above with " + code("END") + " first.", t.line); }
    if (u === "END") { return this.fail("This " + code("END") + " has no " + code("TO") + " before it.", t.line); }
    if (REPORTERS[u]) { return this.fail(code(u) + " gives a number, but there is no command to use it. Try " + code(REPORTERS[u].eg) + ".", t.line); }
    if (this.procs[u]) {
      var proc = this.procs[u], args = [];
      for (var k = 0; k < proc.params.length; k++) { args.push(this.arg(u, "a", t.line, k > 0)); }
      return { t: "proc", name: u, args: args, line: t.line };
    }
    var spec = CMD[u];
    if (!spec) { throw this.unknownWord(t); }
    var name = spec.name;
    if (name === "STOP") { return { t: "stop", line: t.line }; }
    if (name === "MAKE") {
      var q = this.peek();
      if (q && q.t === "var") { return this.fail(code("MAKE") + " needs the name with a quote mark, not a colon: " + code("MAKE \"" + q.v + " 50") + ".", t.line); }
      if (!q || q.t !== "quote" || !q.v) { return this.fail(code("MAKE") + " needs a name with a quote mark, then a value, like " + code("MAKE \"size 50") + ".", t.line); }
      this.next();
      return { t: "make", name: q.v.toLowerCase(), value: this.arg("MAKE", "a", t.line, true), line: t.line };
    }
    if (name === "REPEAT") { return { t: "repeat", count: this.arg(u, "n", t.line), body: this.block(u, t.line), line: t.line }; }
    if (name === "IF") { return { t: "if", cond: this.arg(u, "n", t.line), then: this.block(u, t.line), line: t.line }; }
    if (name === "IFELSE") {
      return { t: "if", cond: this.arg(u, "n", t.line), then: this.block(u, t.line), otherwise: this.block(u, t.line, true), line: t.line };
    }
    var argsOut = [];
    for (var i = 0; i < spec.args.length; i++) { argsOut.push(this.arg(u, spec.args[i], t.line, i > 0)); }
    return { t: "cmd", name: name, said: u, args: argsOut, line: t.line };
  };
  Parser.prototype.fail = function (html, line) { throw new LogoError(html, line); };

  Parser.prototype.arg = function (name, kind, line, more) {
    var t = this.peek();
    if (!t || t.t === "]" || t.t === ")" || this.isStatementWord(t)) { throw this.missing(name, line, more && (CMD[name] || {}).args === "nn"); }
    if ((kind === "c" || kind === "a") && t.t === "word" && isColourName(t.v) && !REPORTERS[t.u] && !this.procs[t.u]) {
      this.next();
      return { t: "word", v: t.v.toLowerCase() };
    }
    if (kind === "c" && t.t === "word" && !REPORTERS[t.u] && !CMD[t.u] && !this.procs[t.u]) {
      var guess = closest(t.v.toLowerCase(), Object.keys(NAMED));
      throw new LogoError("Logo does not know the colour " + code(t.v) + "." + (guess ? " Did you mean " + code(guess) + "?" : " Try a colour name like " + code("red") + " or a number from 0 to 15."), t.line);
    }
    if (kind === "n" && t.t === "word" && isColourName(t.v)) {
      throw new LogoError(code(name) + " needs a number, not a colour, like " + code((CMD[name] || {}).eg || name + " 50") + ".", t.line);
    }
    return this.expr();
  };

  Parser.prototype.block = function (name, line, second) {
    var t = this.peek();
    if (!t || t.t !== "[") {
      var eg = (CMD[name] || {}).eg;
      throw new LogoError(code(name) + " needs " + (second ? "a second list of commands" : "commands") + " inside square brackets " + code("[ ]") + (eg ? ", like " + code(eg) : "") + ".", t ? t.line : line);
    }
    this.next();
    var body = this.statements(true);
    if (!this.peek()) { throw new LogoError("This " + code("[") + " has no " + code("]") + " to close it. Add ] at the end of the commands.", t.line); }
    this.next();
    return body;
  };

  Parser.prototype.dataList = function () {
    var open = this.next(), items = [];
    for (;;) {
      var t = this.next();
      if (!t) { throw new LogoError("This " + code("[") + " has no " + code("]") + " to close it.", open.line); }
      if (t.t === "]") { break; }
      if (t.t === "[") { this.p--; items.push(this.dataList()); continue; }
      if (t.t === "num") { items.push(t.v); continue; }
      if (t.t === "op" && t.v === "-" && this.peek() && this.peek().t === "num") { items.push(-this.next().v); continue; }
      items.push(t.t === "var" ? ":" + t.v : t.t === "quote" ? t.v : String(t.v));
    }
    return { t: "list", v: items };
  };

  Parser.prototype.expr = function () {
    var a = this.sum();
    var t = this.peek();
    if (t && t.t === "op" && /^(=|<|>|<=|>=|<>)$/.test(t.v)) {
      this.next();
      a = { t: "bin", op: t.v, a: a, b: this.sum(), line: t.line };
    }
    return a;
  };
  Parser.prototype.sum = function () {
    var a = this.product();
    for (;;) {
      var t = this.peek();
      if (!(t && t.t === "op" && (t.v === "+" || t.v === "-"))) { return a; }
      if (t.neg) { return a; }   // "60 -60" is two numbers, so the next number starts here
      this.next();
      a = { t: "bin", op: t.v, a: a, b: this.product(), line: t.line };
    }
  };
  Parser.prototype.product = function () {
    var a = this.unary();
    for (;;) {
      var t = this.peek();
      if (!(t && t.t === "op" && (t.v === "*" || t.v === "/"))) { return a; }
      this.next();
      a = { t: "bin", op: t.v, a: a, b: this.unary(), line: t.line };
    }
  };
  Parser.prototype.unary = function () {
    var t = this.peek();
    if (t && t.t === "op" && t.v === "-") { this.next(); return { t: "neg", a: this.unary(), line: t.line }; }
    return this.primary();
  };
  Parser.prototype.primary = function () {
    var t = this.peek();
    var prev = this.toks[this.p - 1];
    if (!t || t.t === "]" || t.t === ")" || this.isStatementWord(t)) {
      throw new LogoError("A number is missing after " + code(prev ? (prev.raw || prev.v) : "this") + ".", prev ? prev.line : 1);
    }
    this.next();
    if (t.t === "num") { return { t: "num", v: t.v }; }
    if (t.t === "var") { return { t: "var", name: t.v.toLowerCase(), said: t.v, line: t.line }; }
    if (t.t === "quote") { return { t: "word", v: t.v }; }
    if (t.t === "[") { this.p--; return this.dataList(); }
    if (t.t === "(") {
      var e = this.expr();
      var close = this.next();
      if (!close || close.t !== ")") { throw new LogoError("This " + code("(") + " has no " + code(")") + " to close it.", t.line); }
      return e;
    }
    if (t.t === "op") { throw new LogoError("The " + code(t.v) + " sign needs a number before it and after it.", t.line); }
    if (t.t === "word" && REPORTERS[t.u]) {
      var args = [];
      for (var i = 0; i < REPORTERS[t.u].args; i++) {
        var nx = this.peek();
        if (!nx || nx.t === "]" || nx.t === ")" || this.isStatementWord(nx)) { throw this.missing(t.u, t.line); }
        args.push(this.unary());
      }
      return { t: "rep", name: t.u, args: args, line: t.line };
    }
    throw this.unknownWord(t);
  };

  function parse(text) {
    var toks = tokenize(text);
    var split = splitProcedures(toks);
    Object.keys(split.procs).forEach(function (k) {
      var pr = split.procs[k];
      var parser = new Parser(pr.tokens, split.procs, true);
      pr.body = parser.statements(false);
    });
    var main = new Parser(split.main, split.procs, false).statements(false);
    return { main: main, procs: split.procs };
  }

  /* ---------- 3. Running the program ---------- */

  var LIMIT_STEPS = 200000, LIMIT_EVENTS = 60000, LIMIT_DEPTH = 400;
  var STOP_SIGNAL = { stop: true };

  function colourOf(v, name, line) {
    if (typeof v === "number") {
      var n = Math.round(v);
      if (n >= 0 && n <= 15) { return PALETTE[n]; }
      throw new LogoError("Colour numbers go from 0 to 15, so " + code(name + " " + v) + " does not work. Try a colour name instead, like " + code(name + " red") + ".", line);
    }
    if (Array.isArray(v)) {
      var ok = v.length === 3 && v.every(function (x) { return typeof x === "number" && x >= 0 && x <= 255; });
      if (!ok) { throw new LogoError("A colour list needs three numbers from 0 to 255 (red, green and blue), like " + code(name + " [255 128 0]") + ".", line); }
      return "#" + v.map(function (x) { var h = Math.round(x).toString(16); return h.length < 2 ? "0" + h : h; }).join("");
    }
    var w = String(v).toLowerCase();
    if (/^\d+$/.test(w)) { return colourOf(Number(w), name, line); }
    if (isColourName(w)) { return NAMED[w]; }
    var guess = closest(w, Object.keys(NAMED));
    throw new LogoError("Logo does not know the colour " + code(v) + "." + (guess ? " Did you mean " + code(guess) + "?" : ""), line);
  }

  function run(text, opts) {
    opts = opts || {};
    var random = opts.random || Math.random;
    var events = [], steps = 0, depth = 0, repcounts = [], calls = {};
    var T = { x: 0, y: 0, h: 0, pd: true, pc: "#000000", pw: 1, fc: null, vis: true, bg: "#ffffff" };
    var globals = {};
    var used = { bg: false };
    function pose() { return { x: T.x, y: T.y, h: T.h, vis: T.vis, pd: T.pd, pc: T.pc }; }
    function push(ev) {
      if (events.length >= LIMIT_EVENTS) {
        throw new LogoError("Your program made the turtle do more than " + LIMIT_EVENTS.toLocaleString("en") + " things, so it was stopped. Is a REPEAT number too big?", ev.line);
      }
      events.push(ev);
    }
    function moveTo(nx, ny, line) {
      var a = pose();
      T.x = nx; T.y = ny;
      push({ k: T.pd ? "line" : "move", x1: a.x, y1: a.y, x2: nx, y2: ny, c: T.pc, w: T.pw, a: a, b: pose(), line: line });
    }
    function turnTo(nh, line) {
      var a = pose();
      T.h = ((nh % 360) + 360) % 360;
      push({ k: "turn", d: nh - a.h, a: a, b: pose(), line: line });
    }
    function simple(k, extra, line) {
      var a = pose(), ev = { k: k, a: a, line: line };
      for (var key in extra) { if (Object.prototype.hasOwnProperty.call(extra, key)) { ev[key] = extra[key]; } }
      ev.b = pose();
      push(ev);
    }
    function lookup(name, env, line, said) {
      for (var e = env; e; e = e.parent) {
        if (Object.prototype.hasOwnProperty.call(e.vars, name)) { return e.vars[name]; }
      }
      if (Object.prototype.hasOwnProperty.call(globals, name)) { return globals[name]; }
      throw new LogoError("There is no variable called " + code(":" + said) + ". Make it first with " + code("MAKE \"" + said + " 50") +
        ", or give your procedure an input called :" + esc(said) + ".", line);
    }
    function num(v, name, line) {
      if (typeof v === "number") { return v; }
      if (typeof v === "string" && /^-?\d+(\.\d+)?$/.test(v)) { return Number(v); }
      throw new LogoError(code(name) + " needs a number, but got " + code(Array.isArray(v) ? "[" + v.join(" ") + "]" : v) + ".", line);
    }
    function evalExpr(e, env, name, line) {
      switch (e.t) {
        case "num": case "word": case "list": return e.v;
        case "var": return lookup(e.name, env, e.line, e.said);
        case "neg": return -num(evalExpr(e.a, env, name, line), name, line);
        case "bin": {
          var a = evalExpr(e.a, env, name, line), b = evalExpr(e.b, env, name, line);
          if (e.op === "=" || e.op === "<>") {
            var same = (typeof a === "number" || typeof b === "number") ? Number(a) === Number(b) : String(a).toLowerCase() === String(b).toLowerCase();
            return e.op === "=" ? same : !same;
          }
          a = num(a, e.op, e.line); b = num(b, e.op, e.line);
          switch (e.op) {
            case "+": return a + b;
            case "-": return a - b;
            case "*": return a * b;
            case "/": if (b === 0) { throw new LogoError("You cannot divide by 0.", e.line); } return a / b;
            case "<": return a < b;
            case ">": return a > b;
            case "<=": return a <= b;
            case ">=": return a >= b;
          }
          return 0;
        }
        case "rep": {
          var args = e.args.map(function (x) { return num(evalExpr(x, env, e.name, e.line), e.name, e.line); });
          switch (e.name) {
            case "RANDOM":
              if (args[0] < 1) { throw new LogoError(code("RANDOM") + " needs a number bigger than 0, like " + code("RANDOM 100") + ".", e.line); }
              return Math.floor(random() * Math.floor(args[0]));
            case "REPCOUNT":
              if (!repcounts.length) { throw new LogoError(code("REPCOUNT") + " only works inside the [ ] of a REPEAT.", e.line); }
              return repcounts[repcounts.length - 1];
            case "SQRT":
              if (args[0] < 0) { throw new LogoError(code("SQRT") + " needs a number that is 0 or more.", e.line); }
              return Math.sqrt(args[0]);
            case "XCOR": return round6(T.x);
            case "YCOR": return round6(T.y);
            case "HEADING": return round6(T.h);
            case "SIN": return round6(Math.sin(args[0] * Math.PI / 180));
            case "COS": return round6(Math.cos(args[0] * Math.PI / 180));
            case "ROUND": return Math.round(args[0]);
            case "INT": return Math.trunc(args[0]);
          }
        }
      }
      return 0;
    }
    function truthy(v, line) {
      if (v === true || v === false) { return v; }
      if (typeof v === "string" && /^(true|false)$/i.test(v)) { return v.toLowerCase() === "true"; }
      throw new LogoError(code("IF") + " needs a question to test, like " + code("IF :size > 10 [ ... ]") + ".", line);
    }
    function exec(list, env) {
      for (var i = 0; i < list.length; i++) { execOne(list[i], env); }
    }
    function execOne(s, env) {
      if (++steps > LIMIT_STEPS) {
        throw new LogoError("Your program was still going after " + LIMIT_STEPS.toLocaleString("en") + " steps, so it was stopped. Is a REPEAT number too big, or does a procedure keep using itself?", s.line);
      }
      switch (s.t) {
        case "repeat": {
          var n = num(evalExpr(s.count, env, "REPEAT", s.line), "REPEAT", s.line);
          if (n < 0) { throw new LogoError(code("REPEAT") + " needs a number that is 0 or more.", s.line); }
          n = Math.round(n);
          for (var k = 1; k <= n; k++) {
            repcounts.push(k);
            try { exec(s.body, env); } finally { repcounts.pop(); }
          }
          return;
        }
        case "if": {
          var yes = truthy(evalExpr(s.cond, env, "IF", s.line), s.line);
          if (yes) { exec(s.then, env); } else if (s.otherwise) { exec(s.otherwise, env); }
          return;
        }
        case "make": {
          var v = evalExpr(s.value, env, "MAKE", s.line);
          for (var e = env; e; e = e.parent) {
            if (Object.prototype.hasOwnProperty.call(e.vars, s.name)) { e.vars[s.name] = v; return; }
          }
          globals[s.name] = v;
          return;
        }
        case "stop": throw STOP_SIGNAL;
        case "proc": {
          var proc = parsed.procs[s.name];
          var vars = {};
          proc.params.forEach(function (p, idx) { vars[p] = evalExpr(s.args[idx], env, s.name, s.line); });
          calls[s.name] = (calls[s.name] || 0) + 1;
          if (++depth > LIMIT_DEPTH) {
            throw new LogoError("The procedure " + code(s.name) + " used itself too many times, so the program was stopped. Does it have an " + code("IF ... [STOP]") + " line to tell it when to finish?", s.line);
          }
          try { exec(proc.body, { vars: vars, parent: env }); }
          catch (err) { if (err !== STOP_SIGNAL) { throw err; } }
          finally { depth--; }
          return;
        }
        case "cmd": return command(s, env);
      }
    }
    function command(s, env) {
      var said = s.said, line = s.line;
      var a = s.args.map(function (x) { return evalExpr(x, env, said, line); });
      var rad;
      switch (s.name) {
        case "FORWARD": case "BACK": {
          var d = num(a[0], said, line) * (s.name === "BACK" ? -1 : 1);
          rad = T.h * Math.PI / 180;
          moveTo(round6(T.x + d * Math.sin(rad)), round6(T.y + d * Math.cos(rad)), line);
          return;
        }
        case "RIGHT": turnTo(T.h + num(a[0], said, line), line); return;
        case "LEFT": turnTo(T.h - num(a[0], said, line), line); return;
        case "PENUP": T.pd = false; simple("pen", {}, line); return;
        case "PENDOWN": T.pd = true; simple("pen", {}, line); return;
        case "SETPENCOLOR": T.pc = colourOf(a[0], said, line); simple("pen", {}, line); return;
        case "SETPENSIZE": {
          var w = num(a[0], said, line);
          if (w < 1 || w > 50) { throw new LogoError("The pen size can be from 1 to 50, like " + code("SETPENSIZE 5") + ".", line); }
          T.pw = w; simple("pen", {}, line); return;
        }
        case "SETFILLCOLOR": T.fc = colourOf(a[0], said, line); simple("pen", {}, line); return;
        case "FILL": simple("fill", { x: T.x, y: T.y, c: T.fc || T.pc }, line); return;
        case "CLEARSCREEN":
          T.x = 0; T.y = 0; T.h = 0;
          simple("clear", {}, line); return;
        case "CLEAN": simple("clear", {}, line); return;
        case "HOME": {
          var h0 = T.h;
          moveTo(0, 0, line);
          if (h0 !== 0) { turnTo(0, line); }
          return;
        }
        case "HIDETURTLE": T.vis = false; simple("pen", {}, line); return;
        case "SHOWTURTLE": T.vis = true; simple("pen", {}, line); return;
        case "SETXY": moveTo(num(a[0], said, line), num(a[1], said, line), line); return;
        case "SETX": moveTo(num(a[0], said, line), T.y, line); return;
        case "SETY": moveTo(T.x, num(a[0], said, line), line); return;
        case "SETHEADING": turnTo(num(a[0], said, line), line); return;
        case "SETBACKGROUND": T.bg = colourOf(a[0], said, line); used.bg = true; simple("bg", { c: T.bg }, line); return;
        case "LABEL": {
          var text = Array.isArray(a[0]) ? flat(a[0]) : typeof a[0] === "number" ? String(round6(a[0])) : String(a[0]);
          simple("label", { x: T.x, y: T.y, text: text, c: T.pc }, line); return;
        }
        case "ARC": {
          var angle = num(a[0], said, line), r = num(a[1], said, line);
          if (Math.abs(angle) > 3600) { angle = 3600 * Math.sign(angle); }
          var parts = Math.max(1, Math.ceil(Math.abs(angle) / 4)), pts = [];
          for (var i = 0; i <= parts; i++) {
            var deg = T.h + angle * i / parts;
            pts.push([round6(T.x + r * Math.sin(deg * Math.PI / 180)), round6(T.y + r * Math.cos(deg * Math.PI / 180))]);
          }
          simple("arc", { pts: pts, c: T.pc, w: T.pw, pd: T.pd }, line);
          return;
        }
        case "WAIT": simple("wait", { s: Math.min(10, Math.max(0, num(a[0], said, line)) / 60) }, line); return;
      }
    }
    var parsed, error = null;
    try {
      parsed = parse(text);
      exec(parsed.main, null);
    } catch (err) {
      if (err === STOP_SIGNAL) { error = null; }
      else if (err instanceof LogoError) { error = err; }
      else if (err instanceof RangeError) { error = new LogoError("Your program used procedures inside procedures too many times, so it was stopped.", 1); }
      else { throw err; }
    }
    return { events: events, error: error, procs: parsed ? parsed.procs : {}, calls: calls, turtle: T, usedBg: used.bg };
  }
  function round6(v) { return Math.round(v * 1e6) / 1e6; }
  function flat(list) { return list.map(function (x) { return Array.isArray(x) ? "[" + flat(x) + "]" : String(x); }).join(" "); }

  /* ---------- 4. Checks for Submit ---------- */

  function segments(events) {   // every drawn line, arcs too, after the last clear screen
    var segs = [];
    events.forEach(function (ev) {
      if (ev.k === "clear") { segs = []; }
      else if (ev.k === "line") { segs.push({ x1: ev.x1, y1: ev.y1, x2: ev.x2, y2: ev.y2, c: ev.c, w: ev.w }); }
      else if (ev.k === "arc" && ev.pd) {
        for (var i = 1; i < ev.pts.length; i++) { segs.push({ x1: ev.pts[i - 1][0], y1: ev.pts[i - 1][1], x2: ev.pts[i][0], y2: ev.pts[i][1], c: ev.c, w: ev.w }); }
      }
    });
    return segs.filter(function (s) { return Math.hypot(s.x2 - s.x1, s.y2 - s.y1) > 0.01; });
  }

  // Joins pieces that lie on one straight line (two FD 50s make one line of 100) and counts the straight lines
  function straightLines(segs) {
    var groups = [];
    segs.forEach(function (s) {
      var ang = Math.atan2(s.y2 - s.y1, s.x2 - s.x1);
      if (ang < 0) { ang += Math.PI; }
      if (ang >= Math.PI - 1e-6) { ang -= Math.PI; }
      var g = null;
      for (var i = 0; i < groups.length && !g; i++) {
        var diff = Math.abs(groups[i].ang - ang);
        if (Math.min(diff, Math.PI - diff) > 0.008) { continue; }
        var a = groups[i].ang, ux = Math.cos(a), uy = Math.sin(a);
        if (Math.abs((-s.x1 * uy + s.y1 * ux) - groups[i].off) < 1.5) { g = groups[i]; }
      }
      if (!g) {
        var gx = Math.cos(ang), gy = Math.sin(ang);
        g = { ang: ang, off: -s.x1 * gy + s.y1 * gx, parts: [] };
        groups.push(g);
      }
      var ux2 = Math.cos(g.ang), uy2 = Math.sin(g.ang);
      var t1 = s.x1 * ux2 + s.y1 * uy2, t2 = s.x2 * ux2 + s.y2 * uy2;
      g.parts.push([Math.min(t1, t2), Math.max(t1, t2)]);
    });
    var lines = [];
    groups.forEach(function (g) {
      g.parts.sort(function (p, q) { return p[0] - q[0]; });
      var cur = null;
      g.parts.forEach(function (p) {
        if (cur && p[0] <= cur[1] + 1.5) { cur[1] = Math.max(cur[1], p[1]); }
        else { cur = [p[0], p[1]]; lines.push({ len: 0, part: cur }); }
      });
    });
    lines.forEach(function (l) { l.len = l.part[1] - l.part[0]; });
    return lines.filter(function (l) { return l.len > 0.5; });
  }

  function distToSeg(px, py, s) {
    var dx = s.x2 - s.x1, dy = s.y2 - s.y1, L = dx * dx + dy * dy;
    var t = L ? Math.max(0, Math.min(1, ((px - s.x1) * dx + (py - s.y1) * dy) / L)) : 0;
    return Math.hypot(px - (s.x1 + t * dx), py - (s.y1 + t * dy));
  }
  function samplePoints(segs) {
    var pts = [];
    segs.forEach(function (s) {
      var len = Math.hypot(s.x2 - s.x1, s.y2 - s.y1), n = Math.max(1, Math.ceil(len / 4));
      for (var i = 0; i <= n; i++) { pts.push([s.x1 + (s.x2 - s.x1) * i / n, s.y1 + (s.y2 - s.y1) * i / n]); }
    });
    return pts;
  }
  function shift(segs) {   // moves a drawing so its bottom-left corner is at 0 0 (for shapes that may be drawn anywhere)
    if (!segs.length) { return segs; }
    var mx = Infinity, my = Infinity;
    segs.forEach(function (s) { mx = Math.min(mx, s.x1, s.x2); my = Math.min(my, s.y1, s.y2); });
    return segs.map(function (s) { return { x1: s.x1 - mx, y1: s.y1 - my, x2: s.x2 - mx, y2: s.y2 - my }; });
  }
  function covers(points, segs, tol) {
    if (!segs.length) { return !points.length; }
    var cap = Math.min(points.length, 4000), step = points.length / cap;
    for (var i = 0; i < cap; i++) {
      var p = points[Math.floor(i * step)], ok = false;
      for (var j = 0; j < segs.length && !ok; j++) { if (distToSeg(p[0], p[1], segs[j]) <= tol) { ok = true; } }
      if (!ok) { return false; }
    }
    return true;
  }
  function sameShape(mine, target, c) {
    var tol = c.tol || 3;
    if (c.move) { mine = shift(mine); target = shift(target); }
    if (!mine.length) { return false; }
    if (!covers(samplePoints(target), mine, tol)) { return false; }
    return !!c.extra || covers(samplePoints(mine), target, tol);
  }

  function stripComments(text) { return text.replace(/;[^\n]*/g, ""); }

  // res = run(code). target = run of the task's trace code (for a shape check with no code of its own).
  function markAll(checks, text, res, traceSegs) {
    var segs = segments(res.events);
    var lines = null;
    function getLines() { return lines || (lines = straightLines(segs)); }
    var T = res.turtle;
    return checks.map(function (c) {
      var ok = false;
      switch (c.type) {
        case "valid": ok = !res.error; break;
        case "code_has": case "code_lacks": {
          var found = (stripComments(text).match(new RegExp(c.pattern, (c.flags || "i").replace("g", "") + "g")) || []).length;
          ok = c.type === "code_has" ? found >= (c.min || 1) : found === 0;
          break;
        }
        case "lines": {
          var ls = getLines();
          if (c.len != null) { ls = ls.filter(function (l) { return Math.abs(l.len - c.len) <= (c.tol || 2); }); }
          ok = ls.length >= (c.min != null ? c.min : 1) && (c.max == null || ls.length <= c.max);
          break;
        }
        case "shape": {
          var target = c.code ? segments(run(c.code.join ? c.code.join("\n") : c.code, { random: function () { return 0; } }).events) : (traceSegs || []);
          ok = !res.error && sameShape(segs, target, c);
          break;
        }
        case "ends_at": {
          var tol = c.tol || 2;
          ok = (c.x == null || Math.abs(T.x - c.x) <= tol) && (c.y == null || Math.abs(T.y - c.y) <= tol) &&
            (c.heading == null || Math.min(Math.abs(T.h - c.heading), 360 - Math.abs(T.h - c.heading)) <= tol);
          break;
        }
        case "closed": ok = segs.length > 0 && Math.hypot(T.x - segs[0].x1, T.y - segs[0].y1) <= (c.tol || 2); break;
        case "colours": {
          var set = {};
          segs.forEach(function (s) { set[s.c] = true; });
          if (c.fills) { res.events.forEach(function (ev) { if (ev.k === "fill") { set[ev.c] = true; } }); }
          if (c.colour) { ok = !!set[NAMED[c.colour] || c.colour]; }
          else { ok = Object.keys(set).length >= (c.min || 2); }
          break;
        }
        case "pen_size": ok = segs.some(function (s) { return s.w >= (c.min || 2); }); break;
        case "fills": ok = res.events.filter(function (ev) {
          // c.inside = [x1, y1, x2, y2]: the fill must start inside this box, so a fill that floods the whole screen does not count
          return ev.k === "fill" && (!c.inside || (ev.x >= c.inside[0] && ev.x <= c.inside[2] && ev.y >= c.inside[1] && ev.y <= c.inside[3]));
        }).length >= (c.min || 1); break;
        case "label": ok = res.events.some(function (ev) { return ev.k === "label" && (!c.text || ev.text.toLowerCase().indexOf(c.text.toLowerCase()) !== -1); }); break;
        case "bg": ok = res.usedBg; break;
        case "proc": {
          var p = res.procs[String(c.name).toUpperCase()];
          ok = !!p && (c.inputs == null || p.params.length === c.inputs) && (!c.used || (res.calls[p.name] || 0) >= (c.used === true ? 1 : c.used));
          break;
        }
      }
      return { ok: ok, message: ok ? "" : c.fail };
    });
  }

  function runChecks(checks, text, callback, task) {
    var res = run(text);
    var trace = task && task.trace ? segments(run(task.trace).events) : null;
    callback(markAll(checks, text, res, trace), res);
  }

  /* ---------- Colours for code ---------- */

  var COLOUR_RE = /(;[^\n]*)|(["“][^\s\[\]()]*)|(:[A-Za-z_][\w.?]*)|(\b\d+(?:\.\d+)?\b)|([A-Za-z_][\w.?]*)/g;
  function colourLogo(text) {
    var out = "", last = 0, m, afterTo = false;
    COLOUR_RE.lastIndex = 0;
    while ((m = COLOUR_RE.exec(text)) !== null) {
      out += escText(text.slice(last, m.index));
      var cls = "";
      if (m[1]) { cls = "com"; }
      else if (m[2]) { cls = "str"; }
      else if (m[3]) { cls = "fn"; }
      else if (m[4]) { cls = "num"; }
      else if (m[5]) {
        var u = m[5].toUpperCase();
        if (afterTo) { cls = "fn"; afterTo = false; }
        else if (CMD[u] || REPORTERS[u] || u === "TO" || u === "END") { cls = "kw"; afterTo = u === "TO"; }
      }
      out += cls ? "<span class=\"ce-" + cls + "\">" + escText(m[0]) + "</span>" : escText(m[0]);
      last = m.index + m[0].length;
    }
    return out + escText(text.slice(last));
  }
  function escText(t) { return t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }

  /* ---------- 5. Drawing ---------- */

  var WORLD = 440;   // the drawing always shows at least 220 steps each way from the centre
  var SPEEDS = { slow: { u: 70, deg: 180, cap: 40 }, normal: { u: 240, deg: 540, cap: 12 }, fast: { u: 1000, deg: 2000, cap: 5 }, instant: null };
  var SPEED_KEY = "computelounge-logo-speed";
  function savedSpeed() {
    try { var s = localStorage.getItem(SPEED_KEY); if (s && Object.prototype.hasOwnProperty.call(SPEEDS, s)) { return s; } } catch (e) { /* no storage */ }
    return "normal";
  }
  function eventTime(ev, sp) {
    if (!sp) { return 0; }
    if (ev.k === "line" || ev.k === "move") { return Math.hypot(ev.x2 - ev.x1, ev.y2 - ev.y1) / sp.u; }
    if (ev.k === "turn") { return Math.abs(ev.d) / sp.deg; }
    if (ev.k === "arc") {
      var r = Math.hypot(ev.pts[0][0] - ev.a.x, ev.pts[0][1] - ev.a.y), ang = Math.abs(ev.pts.length > 1 ? (ev.pts.length - 1) * 4 : 0);
      return Math.max(0.15, (2 * Math.PI * r * ang / 360) / sp.u);
    }
    if (ev.k === "fill" || ev.k === "label") { return 0.15; }
    if (ev.k === "wait") { return ev.s; }
    return 0;
  }

  function Stage(box) {
    var self = this;
    this.canvas = document.createElement("canvas");
    this.canvas.className = "lc-canvas";
    this.canvas.setAttribute("role", "img");
    this.canvas.setAttribute("aria-label", "The turtle's drawing");
    box.appendChild(this.canvas);
    this.ink = document.createElement("canvas");
    this.events = [];
    this.done = 0;        // events drawn on the ink so far
    this.current = null;  // { ev, frac } being drawn now
    this.grid = false;
    this.outline = null;  // segments of the trace outline
    this.showOutline = false;
    this.w = 0; this.h = 0; this.dpr = 1;
    this.raf = 0;
    if (window.ResizeObserver) { new ResizeObserver(function () { self.layout(); }).observe(box); }
    else { window.addEventListener("resize", function () { self.layout(); }); }
    this.layout();
  }
  Stage.prototype.layout = function () {
    var w = this.canvas.clientWidth, h = this.canvas.clientHeight;
    if (!w || !h) { return; }
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    if (w === this.w && h === this.h && dpr === this.dpr) { return; }
    this.w = w; this.h = h; this.dpr = dpr;
    this.canvas.width = Math.round(w * dpr); this.canvas.height = Math.round(h * dpr);
    this.ink.width = this.canvas.width; this.ink.height = this.canvas.height;
    this.scale = Math.min(w, h) / WORLD;
    this.repaintInk();
    this.frame();
  };
  Stage.prototype.px = function (x, y) { return [this.w / 2 + x * this.scale, this.h / 2 - y * this.scale]; };
  Stage.prototype.reset = function () {
    this.stopPlay();
    this.events = []; this.done = 0; this.current = null;
    this.repaintInk();
    this.frame();
  };
  Stage.prototype.repaintInk = function () {
    var ctx = this.ink.getContext("2d");
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, this.ink.width, this.ink.height);
    for (var i = 0; i < this.done; i++) { this.inkEvent(this.events[i], 1); }
  };
  Stage.prototype.lineWidth = function (w) { return Math.max(1.6, w * this.scale * 1.2); };
  Stage.prototype.strokeLine = function (ctx, x1, y1, x2, y2, c, w) {
    var a = this.px(x1, y1), b = this.px(x2, y2);
    ctx.strokeStyle = c; ctx.lineWidth = this.lineWidth(w); ctx.lineCap = "round"; ctx.lineJoin = "round";
    ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
  };
  Stage.prototype.drawPart = function (ctx, ev, frac) {   // the part of a line or arc drawn so far
    if (ev.k === "line") {
      this.strokeLine(ctx, ev.x1, ev.y1, ev.x1 + (ev.x2 - ev.x1) * frac, ev.y1 + (ev.y2 - ev.y1) * frac, ev.c, ev.w);
    } else if (ev.k === "arc" && ev.pd) {
      var n = (ev.pts.length - 1) * frac, whole = Math.floor(n);
      ctx.strokeStyle = ev.c; ctx.lineWidth = this.lineWidth(ev.w); ctx.lineCap = "round"; ctx.lineJoin = "round";
      ctx.beginPath();
      var p0 = this.px(ev.pts[0][0], ev.pts[0][1]);
      ctx.moveTo(p0[0], p0[1]);
      for (var i = 1; i <= whole; i++) { var p = this.px(ev.pts[i][0], ev.pts[i][1]); ctx.lineTo(p[0], p[1]); }
      if (whole < ev.pts.length - 1) {
        var f = n - whole, A = ev.pts[whole], B = ev.pts[whole + 1];
        var q = this.px(A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f);
        ctx.lineTo(q[0], q[1]);
      }
      ctx.stroke();
    }
  };
  Stage.prototype.inkEvent = function (ev, frac) {
    var ctx = this.ink.getContext("2d");
    ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
    if (ev.k === "line" || ev.k === "arc") { this.drawPart(ctx, ev, frac); }
    else if (ev.k === "clear") { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, this.ink.width, this.ink.height); }
    else if (ev.k === "label") {
      var p = this.px(ev.x, ev.y);
      ctx.fillStyle = ev.c;
      ctx.font = "600 " + Math.max(12, Math.round(14 * this.scale)) + "px system-ui, sans-serif";
      ctx.textBaseline = "alphabetic";
      ctx.fillText(ev.text, p[0], p[1]);
    } else if (ev.k === "fill") { this.flood(ev); }
  };
  // FILL: paints the space round the turtle up to the lines around it. The soft edges of lines count as space, and the new colour
  // goes under them, so the fill meets the line with no gap.
  Stage.prototype.flood = function (ev) {
    var W = this.ink.width, H = this.ink.height;
    var p = this.px(ev.x, ev.y), sx = Math.round(p[0] * this.dpr), sy = Math.round(p[1] * this.dpr);
    if (sx < 0 || sy < 0 || sx >= W || sy >= H) { return; }
    var ctx = this.ink.getContext("2d");
    var img = ctx.getImageData(0, 0, W, H), d = img.data;
    var rgb = hexRgb(ev.c);
    var si = (sy * W + sx) * 4, empty = d[si + 3] < 128;
    var sr = d[si], sg = d[si + 1], sb = d[si + 2];
    function match(i) {
      if (empty) { return d[i + 3] < 128; }
      return d[i + 3] >= 128 && Math.abs(d[i] - sr) + Math.abs(d[i + 1] - sg) + Math.abs(d[i + 2] - sb) < 60;
    }
    if (!empty && Math.abs(sr - rgb[0]) + Math.abs(sg - rgb[1]) + Math.abs(sb - rgb[2]) < 10) { return; }   // already this colour
    var seen = new Uint8Array(W * H), stack = [sx, sy];
    while (stack.length) {
      var y = stack.pop(), x = stack.pop();
      var x0 = x;
      while (x0 > 0 && !seen[y * W + x0 - 1] && match((y * W + x0 - 1) * 4)) { x0--; }
      var up = false, down = false;
      for (var xx = x0; xx < W; xx++) {
        var k = y * W + xx;
        if (seen[k] || !match(k * 4)) { break; }
        seen[k] = 1;
        var i = k * 4, al = d[i + 3] / 255;
        d[i] = Math.round(d[i] * al + rgb[0] * (1 - al));
        d[i + 1] = Math.round(d[i + 1] * al + rgb[1] * (1 - al));
        d[i + 2] = Math.round(d[i + 2] * al + rgb[2] * (1 - al));
        d[i + 3] = 255;
        if (empty) { d[i + 3] = 255; }
        if (y > 0) {
          var u = (y - 1) * W + xx;
          if (!seen[u] && match(u * 4)) { if (!up) { stack.push(xx, y - 1); up = true; } } else { up = false; }
        }
        if (y < H - 1) {
          var dn = (y + 1) * W + xx;
          if (!seen[dn] && match(dn * 4)) { if (!down) { stack.push(xx, y + 1); down = true; } } else { down = false; }
        }
      }
    }
    ctx.putImageData(img, 0, 0);
  };
  function hexRgb(h) { return [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]; }

  Stage.prototype.pose = function () {   // where the turtle is now, and how it looks
    var cur = this.current;
    if (cur) {
      var ev = cur.ev, f = cur.frac, a = ev.a, b = ev.b;
      if (ev.k === "line" || ev.k === "move") { return { x: a.x + (b.x - a.x) * f, y: a.y + (b.y - a.y) * f, h: a.h, vis: a.vis, pd: a.pd, pc: a.pc }; }
      if (ev.k === "turn") { return { x: a.x, y: a.y, h: a.h + ev.d * f, vis: a.vis, pd: a.pd, pc: a.pc }; }
      return a;
    }
    if (this.done > 0) { return this.events[this.done - 1].b; }
    return { x: 0, y: 0, h: 0, vis: true, pd: true, pc: "#000000" };
  };
  Stage.prototype.background = function () {
    var c = "#ffffff";
    var upto = this.current ? this.done + 1 : this.done;
    for (var i = 0; i < upto && i < this.events.length; i++) { if (this.events[i].k === "bg") { c = this.events[i].c; } }
    return c;
  };
  Stage.prototype.frame = function () {
    if (!this.w) { return; }
    var ctx = this.canvas.getContext("2d");
    ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
    var bg = this.background();
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, this.w, this.h);
    var darkBg = isDark(bg);
    if (this.grid) { this.drawGrid(ctx, darkBg); }
    if (this.outline && this.showOutline) {
      ctx.save();
      ctx.setLineDash([6, 6]);
      var self = this;
      this.outline.forEach(function (s) { self.strokeLine(ctx, s.x1, s.y1, s.x2, s.y2, darkBg ? "rgba(255,255,255,0.45)" : "rgba(29,95,166,0.4)", 2.2); });
      ctx.restore();
    }
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.drawImage(this.ink, 0, 0);
    ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
    if (this.current) { this.drawPart(ctx, this.current.ev, this.current.frac); }
    var pose = this.pose();
    if (pose.vis) { this.drawTurtle(ctx, pose); }
  };
  function isDark(hex) { var c = hexRgb(hex); return (c[0] * 299 + c[1] * 587 + c[2] * 114) / 1000 < 110; }
  Stage.prototype.drawGrid = function (ctx, dark) {
    var half = Math.max(this.w, this.h) / this.scale / 2;
    ctx.lineWidth = 1;
    ctx.font = "11px system-ui, sans-serif";
    ctx.fillStyle = dark ? "#cbd5e1" : "#64748b";
    for (var v = -Math.floor(half / 50) * 50; v <= half; v += 50) {
      ctx.strokeStyle = v === 0 ? (dark ? "#94a3b8" : "#94a3b8") : (dark ? "rgba(255,255,255,0.14)" : "#e2e8f0");
      var a = this.px(v, -half), b = this.px(v, half), c = this.px(-half, v), d = this.px(half, v);
      ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(c[0], c[1]); ctx.lineTo(d[0], d[1]); ctx.stroke();
      if (v !== 0 && v % 100 === 0) {
        var o = this.px(0, 0);
        ctx.fillText(String(v), this.px(v, 0)[0] + 3, o[1] + 13);
        ctx.fillText(String(v), o[0] + 4, this.px(0, v)[1] - 3);
      }
    }
  };
  Stage.prototype.drawTurtle = function (ctx, pose) {
    var p = this.px(pose.x, pose.y);
    var s = Math.max(1.15, Math.min(1.7, this.scale * 1.6));   // big enough to see which way the head points on a phone
    ctx.save();
    ctx.translate(p[0], p[1]);
    ctx.rotate(pose.h * Math.PI / 180);
    ctx.scale(s, s);
    ctx.lineWidth = 1.4;
    ctx.strokeStyle = "#14532d";
    ctx.fillStyle = "#4d9a4f";
    [[-7, -5], [7, -5], [-7, 6], [7, 6]].forEach(function (q) { ctx.beginPath(); ctx.ellipse(q[0], q[1], 3, 2.2, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); });
    ctx.beginPath(); ctx.moveTo(-1.4, 9); ctx.lineTo(0, 11.2); ctx.lineTo(1.4, 9); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, -12.5, 4.4, 0, Math.PI * 2); ctx.fill(); ctx.stroke();   // the head shows which way the turtle faces
    ctx.fillStyle = "#14532d";
    ctx.beginPath(); ctx.arc(-1.6, -13.6, 0.9, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(1.6, -13.6, 0.9, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#2f7d32";
    ctx.beginPath(); ctx.ellipse(0, 0, 7.5, 9.5, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    // The dot in the shell shows the pen: filled with the pen colour when the pen is down, an empty ring when it is up
    ctx.beginPath(); ctx.arc(0, 0, 3.4, 0, Math.PI * 2);
    if (pose.pd) { ctx.fillStyle = pose.pc; ctx.fill(); ctx.strokeStyle = "#ffffff"; ctx.stroke(); }
    else { ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 1.6; ctx.stroke(); }
    ctx.restore();
  };
  Stage.prototype.stopPlay = function () {
    if (this.raf) { cancelAnimationFrame(this.raf); this.raf = 0; }
    if (this.playing) { this.playing = false; }
  };
  // Plays the events. speed: slow, normal, fast or instant. onEnd(stopped) runs at the end, or when Stop is pressed.
  Stage.prototype.play = function (events, speed, onEnd) {
    var self = this;
    this.stopPlay();
    this.events = events; this.done = 0; this.current = null;
    this.repaintInk();
    var sp = SPEEDS[speed] || null;
    var times = events.map(function (ev) { return eventTime(ev, sp); });
    var total = times.reduce(function (a, b) { return a + b; }, 0);
    if (!sp || total === 0) {
      for (var i = 0; i < events.length; i++) { this.inkEvent(events[i], 1); }
      this.done = events.length;
      this.frame();
      onEnd(false);
      return;
    }
    var rate = total > sp.cap ? total / sp.cap : 1;   // big drawings speed up, so no drawing takes too long
    var start = null, t = 0, idx = 0;
    this.playing = true;
    this.onEnd = onEnd;
    function tick(now) {
      if (!self.playing) { return; }
      if (start === null) { start = now; }
      var target = (now - start) / 1000 * rate;
      while (idx < events.length && t + times[idx] <= target) {   // finish every event that fits in the time so far
        t += times[idx];
        self.inkEvent(events[idx], 1);
        idx++;
        self.done = idx;
      }
      if (idx >= events.length) {
        self.current = null;
        self.frame();
        self.playing = false;
        self.raf = 0;
        onEnd(false);
        return;
      }
      var f = times[idx] ? Math.max(0, Math.min(1, (target - t) / times[idx])) : 1;
      self.current = { ev: events[idx], frac: f };
      self.frame();
      self.raf = requestAnimationFrame(tick);
    }
    this.raf = requestAnimationFrame(tick);
  };
  Stage.prototype.halt = function () {   // Stop: the turtle stays where it is
    if (!this.playing) { return; }
    this.stopPlay();
    if (this.current) {   // keep the part of the line drawn so far, so a later redraw (window resize) shows the same picture
      var ev = this.current.ev, f = this.current.frac, pose = this.pose(), kept = [];
      if (ev.k === "line") {
        kept.push({ k: "line", x1: ev.x1, y1: ev.y1, x2: ev.x1 + (ev.x2 - ev.x1) * f, y2: ev.y1 + (ev.y2 - ev.y1) * f, c: ev.c, w: ev.w, a: ev.a, b: pose });
      } else if (ev.k === "arc") {
        kept.push({ k: "arc", pts: ev.pts.slice(0, Math.max(2, Math.floor((ev.pts.length - 1) * f) + 1)), c: ev.c, w: ev.w, pd: ev.pd, a: ev.a, b: ev.a });
      }
      kept.push({ k: "pen", a: pose, b: pose });
      this.current = null;
      this.events = this.events.slice(0, this.done).concat(kept);
      for (var i = this.done; i < this.events.length; i++) { this.inkEvent(this.events[i], 1); }
      this.done = this.events.length;
    }
    this.frame();
    if (this.onEnd) { this.onEnd(true); }
  };
  Stage.prototype.picture = function () {   // a clean copy of the drawing (no grid, outline or turtle), as a PNG data URL
    var c = document.createElement("canvas");
    c.width = this.canvas.width; c.height = this.canvas.height;
    var ctx = c.getContext("2d");
    ctx.fillStyle = this.background();
    ctx.fillRect(0, 0, c.width, c.height);
    ctx.drawImage(this.ink, 0, 0);
    return c;
  };

  /* ---------- 6. The editor ---------- */

  var editorCount = 0;

  // kit: helpers from js/py-course.js (el, progress, saveProgress, reveal, revealFinish, closeKeyboard, waitForSettle,
  // scrollFor, keyboardOpen, PHONE, COARSE, REDUCE, refreshNext). opts: { code, task, taskId, fileName, onPass }.
  function makeEditor(mount, opts, kit) {
    var el = kit.el, n = ++editorCount, isTask = !!opts.task;
    var task = opts.task || {};
    var root = el("div", "ce py pc-editor pc-editor--html pc-editor--logo" + (isTask ? " pc-editor--task" : ""));

    // Buttons
    var bar = el("div", "pc-toolbar");
    var runBtn = el("button", "quiz-button py-run", "▶ Run");
    runBtn.type = "button";
    runBtn.title = "Make the turtle draw your code";
    bar.appendChild(runBtn);
    var stopBtn = el("button", "quiz-button pdf-secondary lc-stop", "■ Stop");
    stopBtn.type = "button";
    stopBtn.hidden = true;
    bar.appendChild(stopBtn);
    var submitBtn, saveBtn, fileInput;
    if (isTask) {
      submitBtn = el("button", "quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");   // the next button to press (orange)
      submitBtn.type = "button";
      saveBtn = el("button", "quiz-button pdf-secondary", "Save");
      saveBtn.type = "button";
      saveBtn.title = "Save your code as a .txt file on this device";
      fileInput = el("input", "visually-hidden py-fileinput");
      fileInput.type = "file";
      fileInput.id = "lc-file-" + n;
      fileInput.accept = ".txt,.logo,.lgo,text/plain";
      var upLabel = el("label", "quiz-button pdf-secondary py-open", "Upload");
      upLabel.htmlFor = fileInput.id;
      upLabel.title = "Open a Logo code file from this device";
      bar.appendChild(submitBtn);
      bar.appendChild(saveBtn);
      bar.appendChild(fileInput);
      bar.appendChild(upLabel);
    }
    var fullBtn = el("button", "quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen");
    fullBtn.type = "button";
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = "Make the code box and the drawing bigger";
    bar.appendChild(fullBtn);
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");

    var codeHead = el("div", "hc-colhead hc-codehead");
    codeHead.appendChild(el("h3", "pc-label", "Your code"));
    root.appendChild(codeHead);

    // Code box: a transparent textarea over a coloured <pre>, with line numbers
    var panel = el("div", "ce-panel py-panel pc-panel");
    var gutter = el("pre", "ce-gutter");
    gutter.setAttribute("aria-hidden", "true");
    var wrap = el("div", "ce-codewrap");
    var pre = el("pre", "ce-highlight");
    pre.setAttribute("aria-hidden", "true");
    var area = el("textarea", "ce-area");
    area.setAttribute("aria-label", isTask ? "Your Logo code" : "Example Logo code");
    ["spellcheck", "autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, a === "spellcheck" ? "false" : "off"); });
    area.setAttribute("wrap", "off");
    wrap.appendChild(pre);
    wrap.appendChild(area);
    panel.appendChild(gutter);
    panel.appendChild(wrap);
    root.appendChild(panel);
    root.appendChild(bar);
    root.appendChild(status);
    if (!kit.COARSE) { root.appendChild(el("p", "ce-keynote pc-keynote", "Tab adds two spaces. To move to the next button instead, press Esc, then Tab. Ctrl+Enter runs your code.")); }
    var resetBtn = null, undoBtn = null, beforeReset = null;
    if (isTask) {
      var resetRow = el("p", "pc-reset-row");
      resetBtn = el("button", "py-linkbtn", "Reset code");
      resetBtn.type = "button";
      undoBtn = el("button", "py-linkbtn", "Undo reset");
      undoBtn.type = "button";
      undoBtn.hidden = true;
      resetRow.appendChild(resetBtn);
      resetRow.appendChild(undoBtn);
      root.appendChild(resetRow);
    }

    // Phones: while typing, the button bar floats just above the keyboard (as in the other courses)
    var floatSpacer = null;
    function placeBar() {
      var vv = window.visualViewport;
      if (!vv || !floatSpacer) { return; }
      bar.style.top = Math.max(0, vv.offsetTop + vv.height - bar.offsetHeight) + "px";
    }
    function floatBar() {
      if (floatSpacer || !kit.PHONE.matches || !window.visualViewport || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      floatSpacer = el("div", "pc-toolbar-spacer");
      floatSpacer.style.height = (bar.offsetHeight + 8) + "px";
      bar.parentNode.insertBefore(floatSpacer, bar);
      bar.classList.add("pc-toolbar--float");
      placeBar();
    }
    function unfloatBar() {
      if (!floatSpacer) { return; }
      floatSpacer.remove();
      floatSpacer = null;
      bar.classList.remove("pc-toolbar--float");
      bar.style.top = "";
    }
    function keepCaretVisible(smooth) {
      if (!kit.PHONE.matches || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      var cs = getComputedStyle(area);
      var lh = parseFloat(cs.lineHeight) || 20;
      var row = area.value.slice(0, area.selectionStart).split("\n").length - 1;
      var box = area.getBoundingClientRect();
      var lineTop = box.top + (parseFloat(cs.paddingTop) || 0) + row * lh - area.scrollTop;
      var y = kit.scrollFor({ top: lineTop - lh, bottom: lineTop + 2 * lh, height: 3 * lh }, floatSpacer ? bar.offsetHeight + 8 : 0);
      if (y !== null) { window.scrollTo({ top: y, behavior: smooth && !kit.REDUCE ? "smooth" : "auto" }); }
    }
    area.addEventListener("focus", function () {
      setTimeout(floatBar, 400);
      kit.waitForSettle(function () { floatBar(); keepCaretVisible(true); });
    });
    area.addEventListener("input", function () { requestAnimationFrame(function () { keepCaretVisible(false); }); });
    area.addEventListener("blur", unfloatBar);
    bar.addEventListener("mousedown", function (e) { if (floatSpacer) { e.preventDefault(); } });
    if (window.visualViewport) {
      window.visualViewport.addEventListener("resize", function () {
        if (floatSpacer && (document.activeElement !== area || !kit.keyboardOpen())) { unfloatBar(); }
        else if (floatSpacer) { placeBar(); }
        else if (document.activeElement === area) { floatBar(); }
      });
      window.visualViewport.addEventListener("scroll", placeBar);
    }

    // The yellow "Fix this" box and the drawing
    var outWrap = el("div", "pc-outputs");
    var help = el("div", "py-help pc-help hc-help");
    help.hidden = true;
    help.setAttribute("role", "status");
    help.appendChild(el("h3", "py-help-title", "Fix this"));
    var helpText = el("p", "lc-help-text");
    help.appendChild(helpText);
    var gotoBtn = el("button", "quiz-button pdf-secondary py-goto");
    gotoBtn.type = "button";
    gotoBtn.hidden = true;
    help.appendChild(gotoBtn);
    outWrap.appendChild(help);
    var drawBox = el("div", "hc-previewbox lc-drawbox");
    var drawHead = el("div", "hc-colhead");
    drawHead.appendChild(el("h3", "pc-label", "Drawing"));
    drawBox.appendChild(drawHead);
    var stageWrap = el("div", "hc-framewrap lc-stage");
    drawBox.appendChild(stageWrap);
    var stage = new Stage(stageWrap);
    var cover = el("p", "hc-cover lc-cover");
    stageWrap.appendChild(cover);
    // Under the drawing: speed, grid, outline (tasks with a trace) and Save picture
    var tools = el("div", "lc-tools");
    var speedLabel = el("label", "lc-speed");
    speedLabel.appendChild(el("span", null, "Speed "));
    var speedSel = el("select", "lc-select");
    [["slow", "Slow"], ["normal", "Normal"], ["fast", "Fast"], ["instant", "Instant"]].forEach(function (o) {
      var opt = el("option", null, o[1]);
      opt.value = o[0];
      speedSel.appendChild(opt);
    });
    speedSel.value = savedSpeed();
    speedSel.addEventListener("change", function () {
      try { localStorage.setItem(SPEED_KEY, speedSel.value); } catch (e) { /* no storage */ }
      document.querySelectorAll(".lc-select").forEach(function (s) { s.value = speedSel.value; });
    });
    speedLabel.appendChild(speedSel);
    tools.appendChild(speedLabel);
    var gridBtn = el("button", "py-linkbtn lc-toggle", "Show grid");
    gridBtn.type = "button";
    gridBtn.setAttribute("aria-pressed", "false");
    tools.appendChild(gridBtn);
    var outlineBtn = null;
    if (task.trace) {
      stage.outline = segments(run(task.trace).events);
      stage.showOutline = task.outline !== "off";
      outlineBtn = el("button", "py-linkbtn lc-toggle", stage.showOutline ? "Hide outline" : "Show outline");
      outlineBtn.type = "button";
      outlineBtn.setAttribute("aria-pressed", stage.showOutline ? "true" : "false");
      tools.appendChild(outlineBtn);
    }
    var picBtn = el("button", "py-linkbtn lc-toggle", "Save picture");
    picBtn.type = "button";
    tools.appendChild(picBtn);
    drawBox.appendChild(tools);
    var outlineNote = null;   // says what the dotted lines are, or how to see them when the outline starts hidden (Section 5 on)
    function outlineNoteText() { return stage.showOutline ? "The dotted lines show the drawing to make. Draw over them." : "Press Show outline to see the drawing to make as dotted lines."; }
    if (task.trace) { outlineNote = el("p", "hc-preview-note", outlineNoteText()); drawBox.appendChild(outlineNote); }
    outWrap.appendChild(drawBox);
    root.appendChild(outWrap);

    var result = null;
    if (isTask) {
      result = el("div", "pc-result");
      result.hidden = true;
      result.tabIndex = -1;
      root.appendChild(result);
    }
    mount.appendChild(root);
    stage.layout();

    gridBtn.addEventListener("click", function () {
      stage.grid = !stage.grid;
      gridBtn.textContent = stage.grid ? "Hide grid" : "Show grid";
      gridBtn.setAttribute("aria-pressed", stage.grid ? "true" : "false");
      stage.frame();
    });
    if (outlineBtn) {
      outlineBtn.addEventListener("click", function () {
        stage.showOutline = !stage.showOutline;
        outlineBtn.textContent = stage.showOutline ? "Hide outline" : "Show outline";
        outlineBtn.setAttribute("aria-pressed", stage.showOutline ? "true" : "false");
        outlineNote.textContent = outlineNoteText();
        stage.frame();
      });
    }
    picBtn.addEventListener("click", function () {
      var c = stage.picture();
      c.toBlob(function (blob) {
        if (!blob) { say("The picture could not be saved.", true); return; }
        var url = URL.createObjectURL(blob);
        var a = document.createElement("a");
        a.href = url;
        a.download = (opts.fileName ? opts.fileName.replace(/\.txt$/, "") : "my-logo-drawing") + ".png";
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
        say("Your drawing was saved as a picture in your downloads.");
      }, "image/png");
    });

    var errorLines = [];
    function paint() {
      pre.innerHTML = colourLogo(area.value) + "\n";
      var count = area.value.split("\n").length, nums = [];
      for (var i = 1; i <= count; i++) { nums.push(errorLines.indexOf(i) !== -1 ? "<span class=\"py-errline\">" + i + "</span>" : String(i)); }
      gutter.innerHTML = nums.join("\n");
      root.style.setProperty("--pc-lines", Math.max(6, Math.min(18, count + 1)));
      sync();
    }
    function sync() {
      pre.scrollTop = area.scrollTop;
      pre.scrollLeft = area.scrollLeft;
      gutter.scrollTop = area.scrollTop;
    }
    function typeText(text) {
      var done = false;
      try { done = document.execCommand("insertText", false, text); } catch (e) { done = false; }
      if (!done) {
        area.setRangeText(text, area.selectionStart, area.selectionEnd, "end");
        area.dispatchEvent(new Event("input", { bubbles: true }));
      }
    }
    var escapeArmed = false;
    area.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); runCode(); return; }
      if (e.key === "Escape") { escapeArmed = true; return; }
      if (e.key === "Tab" && !e.ctrlKey && !e.altKey && !e.metaKey) {
        if (escapeArmed) { escapeArmed = false; return; }
        e.preventDefault();
        if (e.shiftKey) {
          var start = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1;
          var spaces = /^ {0,2}/.exec(area.value.slice(start))[0].length;
          if (spaces) {
            var keep = area.selectionStart;
            area.setSelectionRange(start, start + spaces);
            typeText("");
            area.setSelectionRange(Math.max(start, keep - spaces), Math.max(start, keep - spaces));
          }
        } else { typeText("  "); }
        return;
      }
      // Enter keeps the indent, and adds two spaces after a line that starts a procedure (TO) or leaves a [ open
      if (e.key === "Enter" && !e.shiftKey && !e.altKey && !e.ctrlKey && !e.metaKey && !e.isComposing) {
        var lineStart = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1;
        var before = area.value.slice(lineStart, area.selectionStart);
        var indent = /^[ \t]*/.exec(before)[0];
        var opens = (before.match(/\[/g) || []).length - (before.match(/\]/g) || []).length;
        if (/^\s*TO\b/i.test(before) || opens > 0) { indent += "  "; }
        e.preventDefault();
        typeText("\n" + indent);
        return;
      }
      escapeArmed = false;
    });
    area.addEventListener("blur", function () { escapeArmed = false; });
    area.addEventListener("scroll", sync);

    var hasRun = false, runTimer = null, busy = false;
    area.addEventListener("input", function () {
      if (errorLines.length) { errorLines = []; }
      paint();
      runNext(true);
      if (isTask) { kit.progress.code[opts.taskId] = area.value; kit.saveProgress(true); }
    });
    function runNext(on) {   // orange marks Run as the next button while the code has changed since the last run
      if (on === runBtn.hasAttribute("data-runfirst")) { return; }
      if (on) { runBtn.setAttribute("data-runfirst", ""); } else { runBtn.removeAttribute("data-runfirst"); }
      if (kit.refreshNext) { kit.refreshNext(); }
    }
    function setCode(text) {
      area.value = text;
      errorLines = [];
      area.scrollTop = 0;
      paint();
      if (!hasRun) { cover.textContent = "Press ▶ Run to see the turtle draw."; cover.hidden = false; }
      runNext(true);
      if (isTask) { kit.progress.code[opts.taskId] = text; kit.saveProgress(); }
    }
    function goToLine(line) {
      var lines = area.value.split("\n");
      line = Math.max(1, Math.min(line, lines.length));
      var start = 0;
      for (var i = 0; i < line - 1; i++) { start += lines[i].length + 1; }
      area.focus();
      area.setSelectionRange(start, start + lines[line - 1].length);
      var lh = parseFloat(getComputedStyle(area).lineHeight) || 20;
      area.scrollTop = Math.max(0, (line - 3) * lh);
      sync();
    }
    gotoBtn.addEventListener("click", function () { goToLine(Number(gotoBtn.getAttribute("data-line")) || 1); });

    function say(text, bad) {
      status.textContent = text;
      status.classList.toggle("ce-bad", !!bad);
      status.classList.remove("is-loading");
    }
    function showHelp(error) {
      errorLines = error ? [error.line] : [];
      paint();
      if (!error) { help.hidden = true; gotoBtn.hidden = true; return; }
      helpText.innerHTML = "<strong>Line " + error.line + ":</strong> " + error.html;
      gotoBtn.textContent = "Show me line " + error.line;
      gotoBtn.setAttribute("data-line", error.line);
      gotoBtn.hidden = false;
      help.hidden = false;
    }
    function setBusy(on) {
      busy = on;
      stopBtn.hidden = !on;
      runBtn.disabled = on;
      if (submitBtn) { submitBtn.disabled = on; }
    }
    stopBtn.addEventListener("click", function () { stage.halt(); });

    // Draws a finished run. after(stopped) runs when the turtle has finished (or Stop was pressed).
    function draw(res, speed, after) {
      cover.hidden = true;
      hasRun = true;
      runNext(false);
      setBusy(true);
      stage.play(res.events, kit.REDUCE ? "instant" : speed, function (stopped) {
        setBusy(false);
        after(stopped);
      });
    }

    var RUN_WAIT = 500;   // ms of "Loading..." before the drawing starts
    function runCode() {   // the Run button (not called run: that name is the Logo interpreter)
      if (busy) { return; }
      var typing = kit.keyboardOpen();
      typing = kit.closeKeyboard() || typing;
      clearTimeout(runTimer);
      showHelp(null);
      cover.textContent = "";
      cover.appendChild(el("span", "hc-dots", "Loading"));
      cover.classList.add("is-loading");
      cover.hidden = false;
      say("");   // "Loading..." shows in the preview only, not in the line under the buttons
      var res = run(area.value);
      runTimer = setTimeout(function () {
        cover.classList.remove("is-loading");
        Promise.resolve(kit.reveal(drawBox, typing)).then(function () {
          draw(res, speedSel.value, function (stopped) {
            if (stopped) { say("Stopped. Press ▶ Run to start again."); return; }
            if (res.error) {
              showHelp(res.error);
              say("The turtle stopped at line " + res.error.line + ". Read the yellow box to fix it.", true);
              kit.reveal(help, false);
            } else {
              say(res.events.length ? "Done! Change your code and press ▶ Run again to try something new." : "Your code ran, but it did not tell the turtle to do anything.");
            }
          });
        });
      }, RUN_WAIT);
    }
    runBtn.addEventListener("click", runCode);

    if (isTask) {
      var checkItems = mount.parentNode.querySelectorAll("[data-pc-check]");
      submitBtn.addEventListener("click", function () {
        if (busy) { return; }
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        checkItems.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); var m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
        showHelp(null);
        say("");
        runChecks(task.checks || [], area.value, function (marks, res) {
          // Submit only checks: the finished drawing appears at once (no replay of the turtle) and the screen then makes one smooth scroll.
          draw(res, "instant", function () {
            var passed = marks.every(function (m) { return m.ok; });
            marks.forEach(function (m, k) {
              var li = checkItems[k];
              if (!li) { return; }
              li.classList.add(m.ok ? "is-pass" : "is-fail");
              if (!m.ok) { li.appendChild(el("span", "pc-check-msg", m.message)); }
            });
            if (res.error) { showHelp(res.error); }
            result.hidden = false;
            result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
            result.innerHTML = passed
              ? "<p><strong>Great work!</strong> Your drawing passed every check.</p>"
              : "<p><strong>Not yet.</strong> Read the red notes in the list above" + (res.error ? " and the yellow box" : "") + ", change your code, then click Submit again.</p>";
            say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
            if (passed && opts.onPass) { opts.onPass(); }
            var scroll = function () {   // passed: glide to the Continue button (keeping the drawing in view if it fits); not passed: glide to the result
              if (passed) { kit.revealFinish(drawBox); } else { kit.reveal(result, false); }
            };
            if (typing) { kit.waitForSettle(scroll); } else { scroll(); }   // wait until the keyboard has finished closing, so the page does not jump
          });
        }, task);
      });
      resetBtn.addEventListener("click", function () {
        beforeReset = area.value;
        setCode(task.starter);
        showHelp(null);
        undoBtn.hidden = false;
        say("The starter code is back. Click Undo reset to get your own code back.");
      });
      undoBtn.addEventListener("click", function () {
        if (beforeReset === null) { return; }
        setCode(beforeReset);
        beforeReset = null;
        undoBtn.hidden = true;
        say("Your code is back.");
        area.focus();
      });
      area.addEventListener("input", function () { if (!undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; } });
      saveBtn.addEventListener("click", function () {
        var url = URL.createObjectURL(new Blob([area.value], { type: "text/plain" }));
        var a = document.createElement("a");
        a.href = url;
        a.download = opts.fileName;
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
        say("Saved as " + opts.fileName + " in your downloads. Click Upload to open it again.");
      });
      fileInput.addEventListener("change", function () {
        var file = fileInput.files && fileInput.files[0];
        fileInput.value = "";
        if (!file) { return; }
        if (file.size > 200 * 1024) { say("That file is too big. Choose a code file smaller than 200 KB.", true); return; }
        var reader = new FileReader();
        reader.onload = function () {
          setCode(String(reader.result).replace(/\r\n?/g, "\n"));
          say("Opened “" + file.name + "”.");
        };
        reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
        reader.readAsText(file);
      });
    }

    // Full screen (tablets and larger), as in the HTML course
    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      paint();
      if (on) { area.focus({ preventScroll: true }); } else { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && document.fullscreenElement && document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
    });
    document.addEventListener("fullscreenchange", function () {
      if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && fullBox.classList.contains("hc-full") && !document.fullscreenElement && document.activeElement !== area) { setFull(false); }
    });

    setCode(opts.code);
    if (isTask && task.starter !== opts.code) { say("Your saved code is back from last time."); }
    return { focus: function () { area.focus(); } };
  }

  // The certificate on the last lesson of a section: type a name, then print only the certificate.
  function initCertificate() {
    var box = document.querySelector("[data-lc-cert-box]");
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]");
    var name = box.querySelector("[data-lc-cert-name]");
    var print = box.querySelector("[data-lc-cert-print]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    print.addEventListener("click", function () {
      var copy = document.createElement("div");
      copy.className = "lc-print-copy";
      copy.appendChild(box.querySelector("[data-lc-cert]").cloneNode(true));
      copy.querySelector("[data-lc-cert]").removeAttribute("data-lc-cert");
      document.body.appendChild(copy);
      document.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    function cleanUp() {
      document.body.classList.remove("lc-print-cert");
      var old = document.querySelector(".lc-print-copy");
      if (old) { old.parentNode.removeChild(old); }
    }
    window.addEventListener("afterprint", cleanUp);
  }
  if (typeof document !== "undefined") {
    if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", initCertificate); } else { initCertificate(); }
  }

  var api = { colour: colourLogo, editor: makeEditor, run: run, runChecks: runChecks, parse: parse, segments: segments,
    straightLines: straightLines, markAll: markAll };
  if (typeof window !== "undefined") { window.LogoCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
