/* Formulas that are easy to read (Excel Expert, Section 4): SWITCH, LET, LAMBDA, named functions, TODAY, NOW, WORKDAY and NETWORKDAYS.
   Money and forecasts (Section 6): PMT, NPER and ROUNDUP. In PMT and NPER, money that you pay is negative and money that you get is positive, as in Excel.
   Only the excel-expert/ pages load it, before js/excel-advanced.js. js/excel-course.js calls it (see FN() there), so without this file the older
   courses work exactly as before.

   How it works: expand() runs after a formula is read and before it is worked out. It puts the value of each LET name and each LAMBDA parameter in
   the place of the name, so =LET(area,B2*C2,area*2) becomes =(B2*C2)*2. Ranges stay ranges, so =LAMBDA(list,SUM(list))(B2:B6) works too, and the
   rest of the engine never sees LET or LAMBDA. problem() finds what Excel does not accept, such as a name that looks like a cell.
   A named function is a name whose text starts with =: names.FRAMEPRICE = "=LAMBDA(width,height,width*height)". A comment follows after a line break.
     "named": {"FRAMEPRICE": "=LAMBDA(width,height,width*height)"} starts a sheet with one (the sheet needs "names": true for the Name Manager).
     Solution line: "Define FRAMEPRICE: =LAMBDA(width,height,width*height)" (it also changes one that exists).
   The clock of these pages stands still, so that the answers in the lessons stay right: Wednesday 17 March 2027, 10:30. F9 (js/excel-team.js, "calc") moves
   the time, not the date, on by 5 minutes. A sheet's option "adv": ["clock"] adds a line about this to the help text.
   Check: named_function ("name": "FRAMEPRICE", "tests": [[[40, 50], 40], ...]: the function gives these answers for these values; "cell": any cell).

   Different from Excel:
     A named function cannot call itself here (#NUM!). Cells inside a named function are always the same cells, as if they had $ signs.
     The value of a LET name is worked out again each time it is used, so RANDARRAY in a LET name gives new numbers each time.
     The Name Manager here does not accept a LAMBDA with its call at the end. NOW changes only when you press F9, not after each change.
     Too few parts in SWITCH, WORKDAY, NETWORKDAYS, PMT, NPER or ROUNDUP show #N/A; Excel does not accept the formula.
     PMT does not give its cell a currency format by itself. */
(function () {
  "use strict";
  var X = null, DAY = 46463, START = 630, minutes = START, MOST = 50000;   // Wednesday 17 March 2027; 630 minutes after midnight is 10:30
  var LIST = ["SWITCH", "LET", "LAMBDA", "TODAY", "NOW", "WORKDAY", "NETWORKDAYS", "PMT", "NPER", "ROUNDUP"];
  function err(code) { return { type: "err", v: code }; }
  function up(s) { return String(s).toUpperCase(); }

  /* ---------- 1. Names: what Excel does not accept ---------- */
  function badName(node, what) {   // "" or a sentence. node: the part of the formula where a name must be
    if (node.type === "ref") { var t = X.refKey(node.ref.col, node.ref.row); return t + " looks like a cell, so it cannot be " + what + ". Use a word, such as tax or total."; }
    if (node.type === "bool") { return "TRUE and FALSE cannot be " + what + "."; }
    if (node.type !== "name") { return "One part should be " + what + ", but it is not a word. Names and values go in turn, and the calculation goes last."; }
    if (node.v.indexOf(".") !== -1) { return "Do not use a full stop in " + what + "."; }
    return X.nameProblem(node.v, {}) && node.v + " cannot be " + what + ". Use a longer word that starts with a letter.";
  }
  // Called when a LET or LAMBDA has been read: a sentence for the learner, or ""
  function problem(node) {
    var a = node.args, i, why = "", seen = {}, let1 = node.name === "LET", what = let1 ? "a name in LET" : "a parameter";
    if (node.name !== "LET" && node.name !== "LAMBDA") { return ""; }
    if (!a.length || a[a.length - 1].type === "blank") { return node.name + " needs a calculation as its last part."; }
    if (let1 && a.length < 3) { return "LET needs a name, its value and a calculation, such as =LET(area,B2*C2,area*2)."; }
    if (let1 && a.length % 2 === 0) { return "LET needs a value after each name, and one calculation at the end. Count the commas."; }
    for (i = 0; i < a.length - 1 && !why; i += let1 ? 2 : 1) {
      why = badName(a[i], what);
      if (!why && seen[a[i].v]) { why = "The name " + a[i].v.toLowerCase() + " is there two times. Every name must be different."; }
      seen[a[i].v] = true;
      if (!why && let1 && a[i + 1].type === "blank") { why = "The name " + a[i].v.toLowerCase() + " has no value."; }
    }
    return why;
  }

  /* ---------- 2. Putting the values in place of the names ---------- */
  function text(ref) { return String(ref).split("\n")[0]; }   // the formula of a named function
  function note(ref) { return String(ref).split("\n").slice(1).join(" "); }   // its comment
  function isFn(ref) { return String(ref).charAt(0) === "="; }
  function find(names, name) { var k = Object.keys(names || {}).filter(function (n) { return up(n) === name; })[0]; return k !== undefined && isFn(names[k]) ? k : null; }
  /* env: { NAME: a finished piece of formula, or a function }. A function is { type: "fn", params, body, env }. busy: the named functions being opened */
  function expand(ast, names) {
    var made = 0, sizes = new Map();
    function size(n) {   // how many pieces the formula has when every name is written out. A long chain of names could be far too big
      if (!n || !n.type) { return 0; }
      if (sizes.has(n)) { return sizes.get(n); }
      var s = 1 + size(n.l) + size(n.r) + size(n.a) + (n.args || []).reduce(function (t, x) { return t + size(x); }, 0);
      sizes.set(n, s);
      return s;
    }
    function val(n) { return n.type === "fn" ? err("#CALC!") : size(n) > MOST ? err("#NUM!") : n; }   // a function where a value must be: it was never called
    function run(f, args, busy) {
      if (args.length !== f.params.length) { return err("#VALUE!"); }
      if (++made > MOST) { return err("#NUM!"); }
      var env = Object.create(f.env);
      f.params.forEach(function (p, i) { env[p] = args[i]; });
      return go(f.body, env, f.name ? busy.concat(f.name) : busy);
    }
    function named(name, busy) {   // the function behind a name of the workbook
      var k = find(names, name), f;
      if (k === null) { return null; }
      if (busy.indexOf(name) !== -1) { return err("#NUM!"); }
      try { f = go(X.parseFormula(text(names[k]).slice(1)), Object.create(null), busy.concat(name)); } catch (e) { return err("#NAME?"); }
      return f.type === "fn" ? Object.assign({}, f, { name: name }) : f;
    }
    function call(f, args, env, busy) {
      if (f.type === "err") { return f; }
      if (f.type !== "fn") { return err("#REF!"); }   // a number cannot be called
      return run(f, args.map(function (a) { return go(a, env, busy); }), busy);
    }
    function go(n, env, busy) {
      var f, i, inner;
      switch (n.type) {
        case "name": return env[n.v] || named(n.v, busy) || n;
        case "bin": return { type: "bin", op: n.op, l: val(go(n.l, env, busy)), r: val(go(n.r, env, busy)) };
        case "neg": case "pct": return { type: n.type, a: val(go(n.a, env, busy)) };
        case "apply": return call(go(n.fn, env, busy), n.args, env, busy);
        case "call":
          if (n.name === "LAMBDA") { return { type: "fn", params: n.args.slice(0, -1).map(function (p) { return p.v; }), body: n.args[n.args.length - 1], env: env }; }
          if (n.name === "LET") {
            inner = Object.create(env);
            for (i = 0; i < n.args.length - 1; i += 2) { f = go(n.args[i + 1], inner, busy); inner = Object.create(inner); inner[n.args[i].v] = f.type === "fn" ? f : val(f); }
            return go(n.args[n.args.length - 1], inner, busy);
          }
          f = env[n.name] || (LIST.indexOf(n.name) === -1 ? named(n.name, busy) : null);
          if (f) { return call(f, n.args, env, busy); }
          return { type: "call", name: n.name, args: n.args.map(function (a) { return val(go(a, env, busy)); }) };
      }
      return n;
    }
    return val(go(ast, Object.create(null), []));
  }

  /* ---------- 3. The functions ---------- */
  function weekend(n) { var d = n % 7; return d === 0 || d === 1; }   // Excel's day 0 is a Saturday
  function work(node, get) {
    var a = node.args, name = node.name, i, v, w;
    function part(k) { v = X.evalNode(a[k], get); if (X.isErr(v)) { throw v; } return v; }
    function whole(k) { return Math.trunc(X.toNum(part(k))); }
    function parts(min, max) { if (a.length < min || a.length > max) { throw new X.XlError("#N/A"); } }
    function date(k) { var n = whole(k); if (n < 0 || n >= 2958466) { throw new X.XlError("#NUM!"); } return n; }
    function holidays(k) {
      var off = {};
      if (a[k] && a[k].type !== "blank") { X.argValues(a[k], get).values.forEach(function (x) { if (X.isErr(x)) { throw x; } if (x !== null) { off[Math.trunc(X.toNum(x))] = true; } }); }
      return off;
    }
    if (name === "TODAY") { parts(0, 0); return DAY; }
    if (name === "NOW") { parts(0, 0); return DAY + minutes / 1440; }
    if (name === "SWITCH") {   // SWITCH(expression, value1, result1, ..., [default])
      parts(3, 254);
      w = part(0);
      for (i = 1; i + 1 < a.length; i += 2) {
        if (X.compare(w, part(i)) === 0) { return a[i + 1].type === "blank" ? 0 : X.evalNode(a[i + 1], get); }
      }
      if (i < a.length) { return a[i].type === "blank" ? 0 : X.evalNode(a[i], get); }
      throw new X.XlError("#N/A");
    }
    if (name === "WORKDAY") {   // WORKDAY(start_date, days, [holidays]): the start date is not counted
      parts(2, 3);
      var d = date(0), left = whole(1), step = left < 0 ? -1 : 1, off = holidays(2);
      while (left) {
        d += step;
        if (d < 0 || d >= 2958466) { throw new X.XlError("#NUM!"); }
        if (!weekend(d) && !off[d]) { left -= step; }
      }
      return d;
    }
    if (name === "NETWORKDAYS") {   // NETWORKDAYS(start_date, end_date, [holidays]): both dates are counted
      parts(2, 3);
      var from = date(0), to = date(1), free = holidays(2), n = 0;
      for (i = Math.min(from, to); i <= Math.max(from, to); i++) { if (!weekend(i) && !free[i]) { n++; } }
      return from > to ? -n : n;
    }
    function num(k) { return a[k] && a[k].type !== "blank" ? X.toNum(part(k)) : 0; }   // a part that is left out is 0
    if (name === "PMT" || name === "NPER") {   // PMT(rate, nper, pv, [fv], [type]) and NPER(rate, pmt, pv, [fv], [type])
      parts(3, 5);
      var rate = num(0), second = num(1), pv = num(2), fv = num(3), start = num(4) ? 1 : 0, ans, z;   // start 1: the payment is at the start of each period
      if (name === "PMT") {
        z = Math.pow(1 + rate, second);
        ans = rate === 0 ? -(pv + fv) / second : -(pv * z + fv) * rate / ((1 + rate * start) * (z - 1));
      } else {
        z = second * (1 + rate * start) / rate;
        ans = rate === 0 ? -(pv + fv) / second : Math.log((z - fv) / (z + pv)) / Math.log(1 + rate);   // no answer when the payment does not cover the interest
      }
      if (!isFinite(ans)) { throw new X.XlError("#NUM!"); }
      return ans;
    }
    if (name === "ROUNDUP") {   // away from 0. toPrecision(15) takes out the tiny errors of the computer, so ROUNDUP(1.1*10,0) is 11
      parts(2, 2);
      var x = num(0), ten = Math.pow(10, Math.trunc(num(1)));
      return (x < 0 ? -1 : 1) * Math.ceil(Number((Math.abs(x) * ten).toPrecision(15))) / ten;
    }
    throw new X.XlError("#NAME?");
  }

  /* ---------- 4. The Name Manager ---------- */
  // Why this text cannot go in Refers to, or "". Only a LAMBDA with no call at the end is accepted
  function refersProblem(raw) {
    var t = String(raw).trim(), n;
    var why = X.syntaxProblem(t);
    if (why) { return "There's a problem with this formula. " + why; }
    n = X.parseFormula(t.slice(1));
    if (n.type === "apply") { return "Leave out the call at the end, the last pair of brackets. You give the values later, in the cells."; }
    if (n.type !== "call" || n.name !== "LAMBDA") { return "Refers to needs cells, or a formula that starts with =LAMBDA(."; }
    return "";
  }
  function nameProblem(t) { return LIST.concat(X.FUNCS).indexOf(up(t)) !== -1 ? up(t) + " is already a function in Excel. Choose another name." : ""; }
  function params(ref) { try { return X.parseFormula(text(ref).slice(1)).args.slice(0, -1).map(function (p) { return p.v.toLowerCase(); }); } catch (e) { return []; } }
  function parseLine(line) {
    var m = /^\s*Define\s+([A-Za-z_][A-Za-z0-9_.]*)\s*:\s*(=.*)$/.exec(line);
    return !m ? undefined : X.nameProblem(m[1], {}) || nameProblem(m[1]) || refersProblem(m[2]) ? null : { name: { name: m[1], box: m[2].trim() } };
  }

  /* ---------- 5. Checks and the page ---------- */
  function check(c, names, sh) {
    var all = Object.keys(names || {}).filter(function (k) { return isFn(names[k]); }), k = find(names, up(c.name)), got = "";
    if (k === null) { return { ok: false, got: all.length ? "There is no function " + c.name + " yet. You have " + all.join(", ") : "There is no function " + c.name + " yet" }; }
    (c.tests || []).some(function (t) {
      var f = k + "(" + t[0].map(function (v) { return typeof v === "string" ? '"' + v + '"' : String(v); }).join(",") + ")", v = sh.calc("=" + f);
      if (typeof t[1] === "number" ? !(typeof v === "number" && Math.abs(v - t[1]) < 1e-6) : up(X.display(v)) !== up(t[1])) { got = f + " gives " + X.display(v) + ", but it should give " + t[1]; }
      return !!got;
    });
    return { ok: !got, got: got };
  }
  function clock() { var p = function (n) { return (n < 10 ? "0" : "") + n; }; return p(Math.floor(minutes / 60)) + ":" + p(minutes % 60); }
  // F9: the time moves on when a sheet uses NOW. Gives the new time, or "" when there is nothing to change
  function tick(list) {
    if (!list.some(function (cells) { return Object.keys(cells).some(function (k) { return X.isFormula(cells[k] || "") && /(^|[^A-Za-z0-9_.])NOW\s*\(/i.test(cells[k]); }); })) { return ""; }
    minutes = minutes + 5 > 1435 ? START : minutes + 5;
    return clock();
  }
  function help() { return " On this page, today is always Wednesday 17 March 2027, and the clock starts at 10:30."; }

  var api = { use: function (lib) { X = lib; }, list: LIST, problem: problem, expand: expand, work: work, isFn: isFn, text: text, note: note, refersProblem: refersProblem, nameProblem: nameProblem, params: params,
    parseLine: parseLine, checks: ["named_function"], check: check, tick: tick, help: help };
  if (typeof window !== "undefined") { window.ExcelFunctions = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
