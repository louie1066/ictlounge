/* Flowcharts, part 1: the rules (no page code here, so lessons, tests and Node scripts can all use it).
   Used by the Flowchart Creator tool (js/flowchart-board.js draws and edits; js/flowchart-creator.js is the tool page).
   Symbols follow the Cambridge IGCSE Computer Science (0478) list: terminator, process, input/output, decision, subroutine, flow line.

   A chart is plain data:
     { words: ["Yes", "No"], scene: "password" (optional: the live picture, see flowchart-scenes.js),
       shapes: [{ id, type: "terminator" | "process" | "io" | "decision" | "subroutine", text, x, y }],   x = centre, y = top
       lines:  [{ id, from, fromSide, to, toSide, label: "yes" | "no" | "" }] }                           sides: top, right, bottom, left

   window.Flowchart (or require() in Node):
     fromPseudocode(text)   a finished chart, laid out, from Cambridge-style pseudocode or plain steps
     check(chart)           a list of problems: [{ shape or line, text, tip }]   (tip: true = advice, not a mistake)
     run(chart)             a program that moves one symbol at a time: step(), answer(value), state, vars, rows, log, output
     test(chart, cases)     marks a chart for a lesson: cases = [{ in: [5, 3], ask: ["yes"], out: ["8"], vars: { Total: 8 } }]
     toSvg(chart, options)  the finished picture as SVG text (for downloads and lesson pictures)
     size, pin, routes, bounds, clean   for drawing and opening files */
(function (root, make) {
  "use strict";
  if (typeof module !== "undefined" && module.exports) { module.exports = make(); } else { root.Flowchart = make(); }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  const TYPES = ["terminator", "process", "io", "decision", "subroutine"];
  const NAMES = { terminator: "Terminator", process: "Process", io: "Input / output", decision: "Decision", subroutine: "Subroutine" };
  const SIDES = ["top", "right", "bottom", "left"];
  const MAX_SHAPES = 60, MAX_TEXT = 200, MAX_STEPS = 5000;

  function Problem(text, kind) { this.text = text; this.kind = kind || "syntax"; }

  // ---------- Reading expressions: Total + Number * 2, Score >= 50 AND NOT Late, "Hi " & Name ----------

  const FUNCS = { ROUND: 2, RANDOM: 0, INT: 1, LENGTH: 1, UCASE: 1, LCASE: 1, SUBSTRING: 3, MOD: 2, DIV: 2 };
  const WORDS = ["AND", "OR", "NOT", "TRUE", "FALSE", "MOD", "DIV"];
  const NAME = "[A-Za-z][A-Za-z0-9_]*";

  function tokens(text) {
    const list = [], s = text.replace(/[\u201c\u201d]/g, '"').replace(/[\u2212\u2013]/g, "-").replace(/\u00d7/g, "*").replace(/\u00f7/g, "/");
    const find = /\s*(?:(\d+\.?\d*|\.\d+)|"([^"]*)"|([A-Za-z][A-Za-z0-9_]*)|(<=|>=|<>|!=|==|[+\-*\/^&=<>\u2264\u2265\u2260(),[\]]))/y;
    const same = { "\u2264": "<=", "\u2265": ">=", "\u2260": "<>", "!=": "<>", "==": "=" };
    let at = 0;
    while (s.slice(at).trim() !== "") {
      find.lastIndex = at;
      const m = find.exec(s);
      if (!m) { throw new Problem(s.slice(at).trim()[0] === '"' ? "Close the speech marks around the text." : "This part cannot be read: " + s.slice(at).trim()); }
      at = find.lastIndex;
      if (m[1] !== undefined) { list.push({ k: "num", v: Number(m[1]) }); }
      else if (m[2] !== undefined) { list.push({ k: "text", v: m[2] }); }
      else if (m[3] !== undefined) {
        const up = m[3].toUpperCase();
        list.push(WORDS.indexOf(up) >= 0 ? { k: "op", v: up } : { k: "name", v: m[3] });
      } else { list.push({ k: "op", v: same[m[4]] || m[4] }); }
    }
    return list;
  }

  // Order, weakest first: OR, AND, NOT, comparisons, &, + -, * / MOD DIV, minus sign, ^
  const LEVEL = { OR: 1, AND: 2, "=": 4, "<>": 4, "<": 4, ">": 4, "<=": 4, ">=": 4, "&": 5, "+": 6, "-": 6, "*": 7, "/": 7, MOD: 7, DIV: 7, "^": 9 };

  function parse(text) {
    const list = tokens(text);
    let at = 0;
    function is(v) { return at < list.length && list[at].k === "op" && list[at].v === v; }
    function need(v) { if (!is(v)) { throw new Problem(v === ")" ? "A bracket is not closed." : "Something is missing: " + v); } at++; }
    function items(end) {
      const out = [];
      if (!is(end)) { do { out.push(level(0)); } while (is(",") && ++at); }
      need(end);
      return out;
    }
    function first() {
      const t = list[at++];
      if (!t) { throw new Problem("Something is missing at the end."); }
      if (t.k === "num" || t.k === "text") { return { v: t.v }; }
      if (t.k === "name") {
        const up = t.v.toUpperCase();
        if (is("(")) {
          if (!(up in FUNCS)) { throw new Problem(t.v + "( ) is not a function this tool knows."); }
          at++;
          const args = items(")");
          if (args.length !== FUNCS[up]) { throw new Problem(up + " needs " + FUNCS[up] + (FUNCS[up] === 1 ? " value" : " values") + " in its brackets."); }
          return { call: up, args: args };
        }
        if (is("[")) { at++; return { name: t.v, index: items("]") }; }
        return { name: t.v };
      }
      if (t.v === "TRUE" || t.v === "FALSE") { return { v: t.v === "TRUE" }; }
      if ((t.v === "MOD" || t.v === "DIV") && is("(")) { at++; const args = items(")"); if (args.length !== 2) { throw new Problem(t.v + " needs 2 values in its brackets."); } return { op: t.v, a: args[0], b: args[1] }; }
      if (t.v === "(") { const e = level(0); need(")"); return e; }
      if (t.v === "-") { return { op: "neg", a: level(8) }; }
      if (t.v === "NOT") { return { op: "NOT", a: level(3) }; }
      throw new Problem("Something is missing before " + t.v + ".");
    }
    function level(min) {
      let a = first();
      while (at < list.length) {
        const t = list[at], lv = t.k === "op" ? LEVEL[t.v] : 0;
        if (!lv || lv < min) { break; }
        at++;
        a = { op: t.v, a: a, b: level(t.v === "^" ? lv : lv + 1) };
      }
      return a;
    }
    if (!list.length) { throw new Problem("Something is missing."); }
    const tree = level(0);
    if (at < list.length) { throw new Problem("This part does not fit: " + list.slice(at).map(function (t) { return t.v; }).join(" ")); }
    return tree;
  }

  function namesIn(e, out) {
    out = out || [];
    if (!e) { return out; }
    if (e.name) { out.push(e.name); }
    [e.a, e.b].concat(e.args || [], e.index || []).forEach(function (x) { if (x) { namesIn(x, out); } });
    return out;
  }

  // ---------- Working out a value ----------

  function showValue(v) {
    if (v === true) { return "TRUE"; }
    if (v === false) { return "FALSE"; }
    return typeof v === "number" ? String(Math.round(v * 1e10) / 1e10) : String(v);
  }
  function quoted(v) { return typeof v === "string" ? '"' + v + '"' : showValue(v); }
  function kind(v) { return typeof v === "number" ? "a number" : typeof v === "string" ? "text" : "TRUE or FALSE"; }

  // vars: { "total": { name: "Total", value: 5 } }. Capital and small letters count as the same, as in Cambridge pseudocode.
  function keyOf(target, vars) {
    const at = (target.index || []).map(function (e) { return showValue(value(e, vars)); });
    return target.name + (at.length ? "[" + at.join(", ") + "]" : "");
  }
  function value(e, vars) {
    if ("v" in e) { return e.v; }
    if (e.name) {
      const key = keyOf(e, vars), got = vars[key.toLowerCase()];
      if (!got) { throw new Problem(key + " has no value yet. " + (e.index ? "" : "If it is meant to be text, put it in speech marks. ") + "If it is a variable, give it a value first.", "novalue"); }
      return got.value;
    }
    function num(v, what) { if (typeof v !== "number") { throw new Problem(what + " needs a number, but " + quoted(v) + " is " + kind(v) + ".", "type"); } return v; }
    if (e.call) {
      const a = e.args.map(function (x) { return value(x, vars); });
      switch (e.call) {
        case "ROUND": { const p = Math.pow(10, num(a[1], "ROUND")); return Math.round(num(a[0], "ROUND") * p + 1e-9) / p; }
        case "RANDOM": return Math.random();
        case "INT": return Math.trunc(num(a[0], "INT"));
        case "LENGTH": return showValue(a[0]).length;
        case "UCASE": return showValue(a[0]).toUpperCase();
        case "LCASE": return showValue(a[0]).toLowerCase();
        case "SUBSTRING": return showValue(a[0]).substr(num(a[1], "SUBSTRING") - 1, num(a[2], "SUBSTRING"));   // the first character is number 1
      }
    }
    function truth(v, what) { if (typeof v !== "boolean") { throw new Problem(what + " needs a comparison on each side, such as Score > 50.", "type"); } return v; }
    if (e.op === "NOT") { return !truth(value(e.a, vars), "NOT"); }
    if (e.op === "neg") { return -num(value(e.a, vars), "A minus sign"); }
    const a = value(e.a, vars), b = value(e.b, vars);
    switch (e.op) {
      case "AND": return truth(a, "AND") && truth(b, "AND");
      case "OR": return truth(a, "OR") || truth(b, "OR");
      case "=": return a === b || showValue(a) === showValue(b);
      case "<>": return !(a === b || showValue(a) === showValue(b));
      case "&": return showValue(a) + showValue(b);
      case "<": case ">": case "<=": case ">=":
        if (typeof a !== typeof b || typeof a === "boolean") { throw new Problem(quoted(a) + " and " + quoted(b) + " cannot be compared with " + e.op + ", because one is " + kind(a) + " and the other is " + kind(b) + ".", "type"); }
        return e.op === "<" ? a < b : e.op === ">" ? a > b : e.op === "<=" ? a <= b : a >= b;
      case "+":
        if (typeof a === "string" && typeof b === "string") { return a + b; }
        return num(a, "+") + num(b, "+");
      case "-": return num(a, "-") - num(b, "-");
      case "*": return num(a, "*") * num(b, "*");
      case "^": return Math.pow(num(a, "^"), num(b, "^"));
    }
    num(a, e.op);
    if (num(b, e.op) === 0) { throw new Problem("A number cannot be divided by 0.", "type"); }
    return e.op === "/" ? a / b : e.op === "DIV" ? Math.trunc(a / b) : a - b * Math.trunc(a / b);
  }

  // The same words with each variable changed to its value: Total + 5 becomes 10 + 5
  function withValues(text, vars) {
    return text.replace(/"[^"]*"|[A-Za-z][A-Za-z0-9_]*(?!\w|\s*[[(])/g, function (w) {
      const got = w[0] !== '"' && vars[w.toLowerCase()];
      return got ? quoted(got.value) : w;
    });
  }

  // ---------- What the text in a symbol means ----------

  const SET = new RegExp("^(" + NAME + ")\\s*(\\[[^\\]]*\\])?\\s*(?:\u2190|<-|:=|=(?!=))\\s*([\\s\\S]*)$");
  const START = /^(start|begin)\b/i, STOP = /^(stop|end|finish|return|exit)\b/i;

  function target(text) {
    const e = parse(text);
    if (!e.name) { throw new Problem("Use a variable name, such as Score."); }
    return e;
  }
  function assignment(line) {
    let m = SET.exec(line);
    if (m) { return { to: target(m[1] + (m[2] || "")), e: parse(m[3]), said: m[3].trim() }; }
    m = /^set\s+(.+?)\s+to\s+(.+)$/i.exec(line);
    if (m) { try { return { to: target(m[1]), e: parse(m[2]), said: m[2] }; } catch (err) { return null; } }
    m = /^add\s+(.+?)\s+to\s+(\S+)$/i.exec(line);
    if (m) { try { const said = m[2] + " + " + m[1]; return { to: target(m[2]), e: parse(said), said: said }; } catch (err) { return null; } }
    return null;
  }
  function splitItems(text) {     // commas outside speech marks and brackets
    const out = [""];
    let quote = false, deep = 0;
    text.replace(/[\u201c\u201d]/g, '"').split("").forEach(function (c) {
      if (c === '"') { quote = !quote; }
      if (!quote) { deep += c === "(" || c === "[" ? 1 : c === ")" || c === "]" ? -1 : 0; }
      if (c === "," && !quote && !deep) { out.push(""); } else { out[out.length - 1] += c; }
    });
    return out.map(function (s) { return s.trim(); });
  }

  // One line of a process or input/output symbol: { do: "input" | "output" | "set" | "action", ... }, or a Problem is thrown.
  function readLine(line) {
    let m = /^(input|read)\b\s*:?\s*([\s\S]*)$/i.exec(line);
    if (m) {
      let to;
      try { to = splitItems(m[2]).map(target); } catch (err) { throw new Problem("After INPUT, write a variable name with no spaces, such as INPUT Score."); }
      return { do: "input", to: to };
    }
    m = /^(output|print|display)\b\s*:?\s*([\s\S]*)$/i.exec(line);
    if (m) {
      if (!m[2]) { throw new Problem('After OUTPUT, write what to show, such as OUTPUT "Hello" or OUTPUT Total.'); }
      try { return { do: "output", items: splitItems(m[2]).map(parse) }; }
      catch (err) { if (!/["()&]/.test(m[2])) { return { do: "output", items: [{ v: m[2] }], plain: true }; } throw err; }   // OUTPUT Well done
    }
    const set = assignment(line);
    if (set) { set.do = "set"; return set; }
    return { do: "action", said: line };
  }
  function linesOf(text) { return text.split("\n").map(function (s) { return s.trim(); }).filter(Boolean); }
  function readBox(shape) {
    const lines = linesOf(shape.text), read = lines.map(readLine);
    return read.every(function (r) { return r.do === "action"; }) && lines.length ? [{ do: "action", said: lines.join(" ") }] : read;
  }

  // A decision: { e, said } when it can be worked out, or { ask: true, said } when a person has to answer ("Is it raining?")
  function readQuestion(shape) {
    const said = shape.text.replace(/\s+/g, " ").trim(), bare = said.replace(/\s*\?+$/, "").replace(/^(is|if)\s+/i, "");
    let e;
    try { e = parse(bare); } catch (err) { return { ask: true, said: said, broken: /["=<>\u2264\u2265\u2260]/.test(bare) ? err.text : "" }; }
    return { e: e, said: said, bare: bare };
  }
  function subName(text) { return text.toLowerCase().replace(/^(call|start|begin|sub|subroutine|procedure)\s+/, "").replace(/\(.*\)/, "").replace(/\s+/g, " ").trim(); }

  // ---------- Looking around a chart ----------

  function byId(chart, id) { return chart.shapes.find(function (s) { return s.id === id; }); }
  function outOf(chart, id) { return chart.lines.filter(function (l) { return l.from === id; }); }
  function into(chart, id) { return chart.lines.filter(function (l) { return l.to === id; }); }
  function isStart(s) { return s.type === "terminator" && !STOP.test(s.text.trim()); }
  function isStop(s) { return s.type === "terminator" && STOP.test(s.text.trim()); }
  function definition(chart, call) {   // the terminator that begins a subroutine's own flowchart on the same board
    const want = subName(call.text);
    return chart.shapes.find(function (s) { return isStart(s) && !/^(start|begin)$/i.test(s.text.trim()) && subName(s.text) === want; });
  }
  function isDefinition(chart, s) { return isStart(s) && chart.shapes.some(function (c) { return c.type === "subroutine" && definition(chart, c) === s; }); }
  function mainStarts(chart) { return chart.shapes.filter(function (s) { return isStart(s) && !isDefinition(chart, s); }); }
  function word(chart, label) { const w = chart.words || ["Yes", "No"]; return label === "yes" ? w[0] : label === "no" ? w[1] : ""; }

  function setNames(chart) {   // every variable that is given a value somewhere, in small letters
    const out = {};
    chart.shapes.forEach(function (s) {
      if (s.type !== "process" && s.type !== "io") { return; }
      linesOf(s.text).forEach(function (line) {
        try { const r = readLine(line); [].concat(r.do === "input" ? r.to : r.do === "set" ? r.to : []).forEach(function (t) { out[t.name.toLowerCase()] = true; }); } catch (err) { /* reported by check() */ }
      });
    });
    return out;
  }

  // ---------- Check my flowchart ----------

  function short(s) { const t = s.text.replace(/\s+/g, " ").trim(); return "\u201c" + (t.length > 34 ? t.slice(0, 32) + "\u2026" : t) + "\u201d"; }

  function check(chart) {
    const found = [], set = setNames(chart), said = {};
    function add(s, text, tip) { found.push({ shape: s && s.id, text: text, tip: !!tip }); }
    if (!chart.shapes.length) { add(null, "The board is empty. Add a START symbol first."); return found; }
    const starts = mainStarts(chart);
    if (!starts.length) { add(null, "There is no START symbol. Every flowchart begins with one."); }
    if (starts.length > 1) { add(starts[1], "There is more than one START symbol. Keep one."); }
    if (!chart.shapes.some(isStop)) { add(null, "There is no STOP symbol. Every flowchart ends with one."); }

    chart.shapes.forEach(function (s) {
      const outs = outOf(chart, s.id), ins = into(chart, s.id);
      if (!s.text.trim()) { add(s, "One " + NAMES[s.type].toLowerCase() + " symbol is empty. Write what it does."); return; }
      if (isStart(s)) {
        if (ins.length) { add(s, "An arrow goes into " + short(s) + ". Arrows only leave a START symbol. To repeat steps, point the arrow at the symbol after it."); }
        if (!outs.length) { add(s, short(s) + " has no arrow leaving it."); }
        return;
      }
      if (!ins.length) { add(s, "No arrow goes into " + short(s) + ", so the flowchart never gets there."); }
      if (isStop(s)) { if (outs.length) { add(s, "An arrow leaves " + short(s) + ". Nothing can come after STOP."); } return; }
      if (s.type === "decision") {
        const w = chart.words || ["Yes", "No"];
        if (outs.length !== 2) { add(s, short(s) + " needs two arrows leaving it: one for " + w[0] + " and one for " + w[1] + "."); }
        else if (outs[0].to === outs[1].to) { add(s, "Both arrows from " + short(s) + " go to the same symbol, so the question changes nothing.", true); }
        if (/\u2190|<-/.test(s.text)) { add(s, short(s) + " gives a variable a value. That belongs in a process symbol (rectangle)."); return; }
        const q = readQuestion(s);
        if (q.broken) { add(s, short(s) + " could not be worked out. " + q.broken + " When you run it, you will be asked for the answer.", true); }
        if (q.e) { use(s, q.e, true); }
      } else {
        if (!outs.length) { add(s, "No arrow leaves " + short(s) + ", so the flowchart gets stuck there."); }
        if (s.type === "subroutine") { return; }
        if (/\?\s*$/.test(s.text)) { add(s, short(s) + " is a question. Questions belong in a decision symbol (diamond)."); return; }
        linesOf(s.text).forEach(function (line) {
          let r;
          try { r = readLine(line); } catch (err) { add(s, "In " + short(s) + ": " + err.text); return; }
          const io = r.do === "input" || r.do === "output";
          if (io && s.type === "process") { add(s, short(s) + " is an " + r.do + ". It belongs in an input / output symbol (parallelogram)."); }
          if (r.do === "set" && s.type === "io") { add(s, short(s) + " gives a variable a value. That belongs in a process symbol (rectangle)."); }
          if (r.do === "action" && s.type === "io") { add(s, "Begin " + short(s) + " with INPUT or OUTPUT.", true); }
          if (r.plain) { add(s, "Put the words in " + short(s) + " in speech marks.", true); }
          (r.items || (r.e ? [r.e] : [])).forEach(function (e) { use(s, e); });
          [].concat(r.to || []).forEach(function (t) { (t.index || []).forEach(function (e) { use(s, e); }); });
        });
      }
    });
    function use(s, e, question) {
      const names = namesIn(e).filter(function (n) { return !set[n.toLowerCase()]; });
      if (question && names.length === namesIn(e).length) { return; }   // an everyday question, such as Raining?
      names.forEach(function (n) {
        if (said[n.toLowerCase()]) { return; }
        said[n.toLowerCase()] = true;
        add(s, n + " in " + short(s) + " is never given a value. If it is meant to be text, put it in speech marks.");
      });
    }

    // Can every symbol be reached, and can each one get to STOP?
    if (starts.length && !found.some(function (f) { return !f.tip; })) {
      const seen = {}, todo = starts.concat(chart.shapes.filter(function (s) { return isDefinition(chart, s); })).map(function (s) { return s.id; });
      while (todo.length) { const id = todo.pop(); if (!seen[id]) { seen[id] = true; outOf(chart, id).forEach(function (l) { todo.push(l.to); }); } }
      const lost = chart.shapes.find(function (s) { return !seen[s.id]; });
      if (lost) { add(lost, "There is no way to get from START to " + short(lost) + "."); }
      const ends = {}, back = chart.shapes.filter(isStop).map(function (s) { return s.id; });
      while (back.length) { const id = back.pop(); if (!ends[id]) { ends[id] = true; into(chart, id).forEach(function (l) { back.push(l.from); }); } }
      const stuck = chart.shapes.find(function (s) { return seen[s.id] && !ends[s.id]; });
      if (stuck) { add(stuck, "After " + short(stuck) + " there is no way to reach STOP, so the flowchart repeats for ever."); }
    }
    return found;
  }

  // ---------- Running a flowchart ----------

  /* state: "ready" (call step), "input" (call answer with a value), "ask" (call answer with "yes" or "no"), "done" or "error".
     at = the symbol just carried out, via = the line just followed. rows = the trace table: { set: { Total: 5 }, out: "Hi" }. */
  function run(chart) {
    const set = setNames(chart), stack = [];
    let todo = null;      // what is left to do in the symbol at the moment
    const r = { state: "ready", at: null, via: null, vars: {}, names: [], rows: [], log: [], output: [], error: "", wants: "", steps: 0, step: step, answer: answer };

    function log(text) { r.log.push({ shape: r.at, text: text }); }
    function fail(text) { r.state = "error"; r.error = text; log(text); }
    function put(to, v, row) {
      const key = keyOf(to, r.vars), low = key.toLowerCase(), old = r.vars[low];
      const name = old ? old.name : key;
      if (!old) { r.names.push(name); }
      r.vars[low] = { name: name, value: v };
      row.set[name] = v;
      return name;
    }
    function newRow() { const row = { set: {}, out: null, shape: r.at }; r.rows.push(row); return row; }

    function next(label) {        // choose the arrow to follow; the next step() goes along it
      const s = byId(chart, r.at), outs = outOf(chart, r.at);
      const line = s.type === "decision" ? outs.find(function (l) { return l.label === label; }) : outs[0];
      if (!line) { fail(s.type === "decision" ? "There is no " + word(chart, label) + " arrow leaving this decision." : "No arrow leaves this symbol, so the flowchart is stuck."); return; }
      r.state = "ready";
      r.go = line;
    }

    function step() {
      if (r.state !== "ready") { return r; }
      try {
        if (r.at === null) {
          const starts = mainStarts(chart);
          if (!starts.length) { r.state = "error"; r.error = "Add a START symbol, so the flowchart has a place to begin."; return r; }
          r.at = starts[0].id;
        } else if (r.jump) { r.at = r.jump; r.via = null; }
        else { r.via = r.go.id; r.at = r.go.to; }
        r.jump = null; r.go = null; r.steps++;
        const s = byId(chart, r.at), text = s.text.replace(/\s+/g, " ").trim();
        if (s.type === "terminator") {
          if (isStop(s) || (isStart(s) && !outOf(chart, s.id).length && r.steps > 1)) {
            if (stack.length) {
              r.at = stack.pop();
              log("The subroutine has finished. Go back to " + short(byId(chart, r.at)) + ".");
              next();
            } else { r.state = "done"; log(text + ": the flowchart has finished."); }
          } else { log(text + (stack.length ? ": the subroutine begins." : ": the flowchart begins.")); next(); }
        } else if (s.type === "decision") { decide(s); }
        else if (s.type === "subroutine") {
          const def = definition(chart, s);
          if (def && stack.length < 100) { stack.push(s.id); r.jump = def.id; log(text + ": go to this subroutine's own flowchart."); }
          else if (def) { fail("The subroutine keeps calling itself and never finishes."); }
          else { log(text + ": this subroutine has its own flowchart, which is not on this board. Carry on."); next(); }
        } else { todo = readBox(s); if (!todo.length) { fail("This symbol is empty."); } else { work(); } }
      } catch (err) { if (!(err instanceof Problem)) { throw err; } fail(err.text); }
      return r;
    }

    function work() {     // carry out the lines of one symbol; stops when a value is needed
      while (todo.length) {
        const d = todo[0];
        if (d.do === "input") { r.state = "input"; r.wants = keyOf(d.to[0], r.vars); return; }
        todo.shift();
        if (d.do === "action") { log("Do this: " + d.said); }
        if (d.do === "output") {
          const text = d.items.map(function (e) { return showValue(value(e, r.vars)); }).join("");
          r.output.push(text);
          newRow().out = text;
          log("Show on the screen: " + text);
        }
        if (d.do === "set") {
          const v = value(d.e, r.vars), said = withValues(d.said, r.vars), name = put(d.to, v, newRow());
          log((said === quoted(v) ? "" : d.said + " becomes " + said + ". ") + name + " is now " + quoted(v) + ".");
        }
      }
      next();
    }

    function decide(s) {
      const q = readQuestion(s);
      const strange = q.e && namesIn(q.e).filter(function (n) { return !set[n.toLowerCase()]; });
      if (q.ask || (strange.length && strange.length === namesIn(q.e).length)) { r.state = "ask"; r.wants = q.said; return; }
      const yes = value(q.e, r.vars), said = withValues(q.bare, r.vars);
      if (typeof yes !== "boolean") { fail("A decision needs a question with two answers, such as Score > 50?"); return; }
      log(q.bare + (said === q.bare ? "" : " becomes " + said) + ". That is " + (yes ? "true" : "false") + ", so follow " + word(chart, yes ? "yes" : "no") + ".");
      next(yes ? "yes" : "no");
    }

    function answer(given) {
      try {
        if (r.state === "ask") {
          const yes = given === true || /^(y|t|1$)/i.test(String(given).trim());
          log(r.wants + " Your answer: " + word(chart, yes ? "yes" : "no") + ".");
          next(yes ? "yes" : "no");
        } else if (r.state === "input") {
          const text = String(given).trim(), n = Number(text), d = todo[0];
          const v = typeof given === "number" ? given : text !== "" && isFinite(n) && /^[+-]?[\d.]+$/.test(text) ? n : /^(true|false)$/i.test(text) ? /^t/i.test(text) : text;
          const name = put(d.to[0], v, newRow());
          log("You typed " + quoted(v) + ". " + name + " is now " + quoted(v) + ".");
          d.to = d.to.slice(1);
          if (!d.to.length) { todo.shift(); }
          work();
        }
      } catch (err) { if (!(err instanceof Problem)) { throw err; } fail(err.text); }
      return r;
    }
    return r;
  }

  // Run to the end with the given answers. Used by lessons to mark a flowchart and by the tests.
  function finish(chart, inputs, answers) {
    const r = run(chart), ins = (inputs || []).slice(), asks = (answers || []).slice();
    while (r.steps < MAX_STEPS) {
      if (r.state === "ready") { r.step(); }
      else if (r.state === "input" && ins.length) { r.answer(ins.shift()); }
      else if (r.state === "ask" && asks.length) { r.answer(asks.shift()); }
      else { break; }
    }
    r.unused = ins.length;
    return r;
  }
  function plain(v) { const t = showValue(v).toLowerCase(), n = Number(t); return t.trim() !== "" && isFinite(n) ? String(n) : t.replace(/[^\p{L}\p{N}.-]+/gu, " ").replace(/\.(?=\s|$)/g, "").trim(); }   // capitals, spaces and punctuation do not matter

  function test(chart, cases) {
    const results = cases.map(function (c) {
      const r = finish(chart, c.in, c.ask), res = { case: c, got: r.output.slice(), vars: r.vars, pass: false, why: "" };
      if (r.state === "error") { res.why = r.error; }
      else if (r.state === "input" || r.state === "ask") { res.why = "It asks for more values than it should."; }
      else if (r.state !== "done") { res.why = "It never reaches STOP."; }
      else if (r.unused) { res.why = "It does not ask for every value."; }
      else if (c.out && (c.out.length !== r.output.length || c.out.some(function (o, i) { return plain(o) !== plain(r.output[i]); }))) {
        res.why = "It should show " + c.out.map(showValue).join(", ") + ". Yours shows " + (r.output.join(", ") || "nothing") + ".";
      } else {
        const wrong = Object.keys(c.vars || {}).find(function (n) { const v = r.vars[n.toLowerCase()]; return !v || plain(v.value) !== plain(c.vars[n]); });
        if (wrong) { const v = r.vars[wrong.toLowerCase()]; res.why = wrong + " should be " + showValue(c.vars[wrong]) + " at the end. Yours is " + (v ? showValue(v.value) : "never set") + "."; }
        else { res.pass = true; }
      }
      return res;
    });
    return { pass: results.length > 0 && results.every(function (r) { return r.pass; }), results: results };
  }

  // ---------- Sizes and joining points ----------

  const CH = 7.8, LH = 17, SLANT = 16;       // one letter and one line of the 13px fixed-width font

  function wrap(text, most) {
    const out = [];
    text.split("\n").forEach(function (part) {
      let line = "";
      part.trim().split(/\s+/).forEach(function (w) {
        while (w.length > most) { if (line) { out.push(line); line = ""; } out.push(w.slice(0, most)); w = w.slice(most); }
        if (line && (line + " " + w).length > most) { out.push(line); line = w; } else { line = line ? line + " " + w : w; }
      });
      out.push(line);
    });
    while (out.length > 1 && !out[out.length - 1]) { out.pop(); }
    return out;
  }
  function size(s) {
    const lines = wrap(s.text || "", s.type === "decision" ? 16 : 20);
    const tw = Math.max.apply(null, lines.map(function (l) { return l.length; })) * CH, th = lines.length * LH;
    let w, h;
    if (s.type === "decision") {     // the diamond grows until the text fits inside its sloping edges
      h = Math.max(76, th + 52);
      w = Math.max(132, (tw + 8) / (1 - th / h));
    } else {
      h = Math.max(s.type === "terminator" ? 38 : 46, th + 20);
      w = s.type === "terminator" ? Math.max(112, tw + 40) : Math.max(136, tw + 22) + (s.type === "io" ? 2 * SLANT : s.type === "subroutine" ? 20 : 0);
    }
    return { w: 2 * Math.ceil(w / 2), h: 2 * Math.ceil(h / 2), lines: lines };
  }
  function pin(s, side) {
    const z = size(s), half = z.w / 2 - (s.type === "io" ? SLANT / 2 : 0);
    return side === "top" ? [s.x, s.y] : side === "bottom" ? [s.x, s.y + z.h] : [side === "left" ? s.x - half : s.x + half, s.y + z.h / 2];
  }
  // The outline as a path, measured from the top centre of the symbol. Second part: extra lines (subroutine).
  function outline(s) {
    const z = size(s), a = z.w / 2, h = z.h, r = h / 2;
    switch (s.type) {
      case "terminator": { const c = Math.min(r, 19); return ["M" + (c - a) + " 0H" + (a - c) + "A" + c + " " + c + " 0 0 1 " + a + " " + c + "V" + (h - c) + "A" + c + " " + c + " 0 0 1 " + (a - c) + " " + h + "H" + (c - a) + "A" + c + " " + c + " 0 0 1 " + -a + " " + (h - c) + "V" + c + "A" + c + " " + c + " 0 0 1 " + (c - a) + " 0Z", ""]; }
      case "io": return ["M" + (SLANT - a) + " 0H" + a + "L" + (a - SLANT) + " " + h + "H" + -a + "Z", ""];
      case "decision": return ["M0 0L" + a + " " + r + "L0 " + h + "L" + -a + " " + r + "Z", ""];
      case "subroutine": return ["M" + -a + " 0H" + a + "V" + h + "H" + -a + "Z", "M" + (10 - a) + " 0V" + h + "M" + (a - 10) + " 0V" + h];
    }
    return ["M" + -a + " 0H" + a + "V" + h + "H" + -a + "Z", ""];
  }

  // ---------- Drawing the arrows: right-angled lines that go round the symbols ----------

  const OUT = 16, CLEAR = 9, DIR = { top: [0, -1], right: [1, 0], bottom: [0, 1], left: [-1, 0] };

  /* Finds a path for each line (or only for the ids in "only") and returns { id: [[x, y], ...] }. The search runs on a grid made from the
     edges and centres of the symbols. It prefers short paths with few corners, keeps off symbols and other lines, and lets lines
     that go to the same place join together. */
  function routes(chart, only) {
    const beside = 9 + 8 * Math.max.apply(null, (chart.words || ["Yes", "No"]).map(function (w) { return w.length; }));   // room for Yes or No beside a decision
    const boxes = chart.shapes.map(function (s) { const z = size(s); return { side: s.type === "decision" ? beside : OUT, l: s.x - z.w / 2, r: s.x + z.w / 2, t: s.y, b: s.y + z.h, x: s.x, y: s.y + z.h / 2 }; });
    const xs = [], ys = [], out = {};
    boxes.forEach(function (b) { xs.push(b.l - b.side, b.r + b.side, b.l - b.side - 14, b.r + b.side + 14, b.l - b.side - 28, b.r + b.side + 28, b.x); ys.push(b.t - OUT, b.b + OUT, b.y); });
    function tidy(list, keep) { return Array.from(new Set(list.filter(function (v) { return v >= 4 || keep; }))).sort(function (a, b) { return a - b; }); }
    const X = tidy(xs), Y = tidy(ys), W = X.length, H = Y.length;
    const xi = new Map(X.map(function (v, i) { return [v, i]; })), yi = new Map(Y.map(function (v, i) { return [v, i]; }));
    const wallH = new Uint8Array(W * H), wallV = new Uint8Array(W * H), usedH = new Array(W * H), usedV = new Array(W * H);
    boxes.forEach(function (b) {
      const l = b.l - CLEAR, r = b.r + CLEAR, t = b.t - CLEAR, d = b.b + CLEAR;
      for (let j = 0; j < H; j++) {
        for (let i = 0; i < W; i++) {
          if (Y[j] > t && Y[j] < d && i + 1 < W && X[i] < r && X[i + 1] > l) { wallH[j * W + i] = 1; }
          if (X[i] > l && X[i] < r && j + 1 < H && Y[j] < d && Y[j + 1] > t) { wallV[j * W + i] = 1; }
        }
      }
    });

    chart.lines.forEach(function (line) {
      if (only && only.indexOf(line.id) < 0) { return; }
      const a = byId(chart, line.from), b = byId(chart, line.to);
      if (!a || !b) { return; }
      const p = pin(a, line.fromSide), q = pin(b, line.toSide), d1 = DIR[line.fromSide], d2 = DIR[line.toSide];
      // Two symbols close together that face each other: a straight line
      const gap = (q[0] - p[0]) * d1[0] + (q[1] - p[1]) * d1[1], off = Math.abs((q[0] - p[0]) * d1[1]) + Math.abs((q[1] - p[1]) * d1[0]);
      if (d1[0] === -d2[0] && d1[1] === -d2[1] && off < 1 && gap > 0 && gap <= (d1[0] ? 2 * beside : 2 * OUT)) { out[line.id] = [p, q]; return; }
      const za = boxes[chart.shapes.indexOf(a)], zb = boxes[chart.shapes.indexOf(b)];
      function stub(z, side) { return side === "top" ? [z.x, z.t - OUT] : side === "bottom" ? [z.x, z.b + OUT] : side === "left" ? [z.l - z.side, z.y] : [z.r + z.side, z.y]; }
      const s = stub(za, line.fromSide), e = stub(zb, line.toSide);
      const si = xi.get(s[0]), sj = yi.get(s[1]), ei = xi.get(e[0]), ej = yi.get(e[1]);
      if ([si, sj, ei, ej].indexOf(undefined) >= 0) { out[line.id] = [p, s, [s[0], e[1]], e, q]; return; }   // too close to the edge of the board
      const path = search(si, sj, ei, ej, d1, [-d2[0], -d2[1]], line.to + line.toSide, b.y < a.y ? zb.x : Infinity);
      out[line.id] = simple([p].concat(path, [q]));
    });
    return out;

    function search(si, sj, ei, ej, d1, d2, goal, loopX) {      // loopX: a line that goes back up keeps to the left of this
      const best = new Float64Array(W * H * 2).fill(Infinity), from = new Int32Array(W * H * 2).fill(-1), heap = [];
      const end = ej * W + ei, first = (sj * W + si) * 2 + (d1[0] ? 0 : 1);      // the last bit: 0 = moving sideways, 1 = up or down
      best[first] = 0;
      push([0, first]);
      let last = -1, lastCost = Infinity;
      while (heap.length) {
        const top = pop(), node = top[1], at = node >> 1, dir = node & 1, i = at % W, j = (at - i) / W, cost = best[node];
        if (top[0] >= lastCost) { break; }
        if (top[0] > cost + guess(i, j) + 1e-6) { continue; }
        if (at === end) { const total = cost + (dir === (d2[0] ? 0 : 1) ? 0 : 45); if (total < lastCost) { last = node; lastCost = total; } }
        go(i + 1, j, 0, at, wallH, usedH); go(i - 1, j, 0, at - 1, wallH, usedH);
        go(i, j + 1, 1, at, wallV, usedV); go(i, j - 1, 1, at - W, wallV, usedV);
        function go(ni, nj, nd, seg, wall, used) {
          if (ni < 0 || nj < 0 || ni >= W || nj >= H) { return; }
          if (node === first && nd === dir && (ni - i) * d1[0] + (nj - j) * d1[1] < 0) { return; }     // never straight back over its own start
          if (nj * W + ni === end && nd === (d2[0] ? 0 : 1) && (ni - i) * d2[0] + (nj - j) * d2[1] < 0) { return; }
          const length = Math.abs(X[ni] - X[i]) + Math.abs(Y[nj] - Y[j]), u = used[seg];
          let c = cost + length + (nd === dir ? 0 : 45) + (wall[seg] ? 3000 + 20 * length : 0);
          if (u) { c += u === goal ? -0.4 * length : 260; }                    // joining a line to the same place is cheap; lying on another is not
          if (nd && X[i] > loopX) { c += 0.6 * length; }
          if (nd) {                                                            // keep a clear space between two lines side by side
            for (let k = i - 1; k >= 0 && X[i] - X[k] < 11; k--) { if (used[seg + k - i] && used[seg + k - i] !== goal) { c += 1.5 * length; } }
            for (let k = i + 1; k < W && X[k] - X[i] < 11; k++) { if (used[seg + k - i] && used[seg + k - i] !== goal) { c += 1.5 * length; } }
          }
          const across = (nd ? usedH : usedV)[nj * W + ni];
          if (across && across !== goal) { c += 30; }                          // crossing another line
          const n = (nj * W + ni) * 2 + nd;
          if (c < best[n] - 1e-6) { best[n] = c; from[n] = node; push([c + guess(ni, nj), n]); }
        }
      }
      const path = [];
      for (let n = last; n >= 0; n = from[n]) { const at = n >> 1, i = at % W; path.unshift([X[i], Y[(at - i) / W]]); if (n === first) { break; } }
      for (let k = 1; k < path.length; k++) {
        const i1 = xi.get(path[k - 1][0]), j1 = yi.get(path[k - 1][1]), i2 = xi.get(path[k][0]), j2 = yi.get(path[k][1]);
        if (j1 === j2) { usedH[j1 * W + Math.min(i1, i2)] = goal; } else { usedV[Math.min(j1, j2) * W + i1] = goal; }
      }
      return path;

      function guess(i, j) { return 0.6 * (Math.abs(X[i] - X[ei]) + Math.abs(Y[j] - Y[ej])); }
      function push(v) { let k = heap.push(v) - 1; while (k > 0) { const up = (k - 1) >> 1; if (heap[up][0] <= heap[k][0]) { break; } const t = heap[up]; heap[up] = heap[k]; heap[k] = t; k = up; } }
      function pop() {
        const top = heap[0], end2 = heap.pop();
        if (heap.length) {
          heap[0] = end2;
          for (let k = 0; ;) { let m = k; const l = 2 * k + 1; if (l < heap.length && heap[l][0] < heap[m][0]) { m = l; } if (l + 1 < heap.length && heap[l + 1][0] < heap[m][0]) { m = l + 1; } if (m === k) { break; } const t = heap[m]; heap[m] = heap[k]; heap[k] = t; k = m; }
        }
        return top;
      }
    }
    function simple(path) {     // leave out points in the middle of a straight part
      return path.filter(function (p, k) {
        if (!k || k === path.length - 1) { return true; }
        const a = path[k - 1], b = path[k + 1];
        return !((a[0] === p[0] && p[0] === b[0]) || (a[1] === p[1] && p[1] === b[1]));
      });
    }
  }
  function linePath(points) { return points.map(function (p, i) { return (i ? "L" : "M") + p[0] + " " + p[1]; }).join(""); }
  function arrowHead(points) {
    const b = points[points.length - 1], a = points[points.length - 2], dx = Math.sign(b[0] - a[0]), dy = Math.sign(b[1] - a[1]);
    return "M" + b[0] + " " + b[1] + "L" + (b[0] - 10 * dx - 5 * dy) + " " + (b[1] - 10 * dy + 5 * dx) + "L" + (b[0] - 10 * dx + 5 * dy) + " " + (b[1] - 10 * dy - 5 * dx) + "Z";
  }
  function labelAt(points, side) {     // where Yes or No is written: beside the start of the line
    const p = points[0];
    return side === "bottom" ? [p[0] + 7, p[1] + 14, "start"] : side === "top" ? [p[0] + 7, p[1] - 7, "start"] : side === "right" ? [p[0] + 3, p[1] - 6, "start"] : [p[0] - 3, p[1] - 6, "end"];
  }
  function bounds(chart, paths) {
    let l = Infinity, t = Infinity, r = 0, b = 0;
    function add(x, y) { l = Math.min(l, x); t = Math.min(t, y); r = Math.max(r, x); b = Math.max(b, y); }
    chart.shapes.forEach(function (s) { const z = size(s); add(s.x - z.w / 2, s.y); add(s.x + z.w / 2, s.y + z.h); });
    Object.keys(paths || {}).forEach(function (id) { paths[id].forEach(function (p) { add(p[0], p[1]); }); });
    return chart.shapes.length ? { l: l, t: t, r: r, b: b } : { l: 0, t: 0, r: 0, b: 0 };
  }

  // ---------- The finished picture ----------

  // The same colours as .fc in css/styles.css
  const COLOURS = { terminator: ["#dcfce7", "#15803d"], io: ["#dbeafe", "#1d4ed8"], process: ["#fef9c3", "#a16207"], decision: ["#f3e8ff", "#7e22ce"], subroutine: ["#ccfbf1", "#0f766e"] };
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }

  function toSvg(chart, options) {
    options = options || {};
    const paths = routes(chart), box = bounds(chart, paths), pad = 16, w = box.r - box.l + 2 * pad, h = box.b - box.t + 2 * pad;
    const font = 'font-family="Consolas, Menlo, \'DejaVu Sans Mono\', monospace" font-size="13"';
    let s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + [box.l - pad, box.t - pad, w, h].join(" ") + '" width="' + w + '" height="' + h + '"' + (options.title ? ' role="img" aria-label="' + esc(options.title) + '"' : "") + ">";
    if (options.background !== false) { s += '<rect x="' + (box.l - pad) + '" y="' + (box.t - pad) + '" width="' + w + '" height="' + h + '" fill="#ffffff"/>'; }
    chart.lines.forEach(function (l) {
      const p = paths[l.id];
      if (!p) { return; }
      s += '<path d="' + linePath(p) + '" fill="none" stroke="#1f2937" stroke-width="2" stroke-linejoin="round"/><path d="' + arrowHead(p) + '" fill="#1f2937"/>';
    });
    chart.shapes.forEach(function (sh) {
      const o = outline(sh), z = size(sh), c = options.colour === false ? ["#ffffff", "#1f2937"] : COLOURS[sh.type];
      s += '<g transform="translate(' + sh.x + " " + sh.y + ')"><path d="' + o[0] + '" fill="' + c[0] + '" stroke="' + c[1] + '" stroke-width="2" stroke-linejoin="round"/>' + (o[1] ? '<path d="' + o[1] + '" stroke="' + c[1] + '" stroke-width="2"/>' : "");
      z.lines.forEach(function (t, i) { s += '<text x="0" y="' + textY(z, i) + '" text-anchor="middle" fill="#111827" ' + font + ">" + esc(t) + "</text>"; });
      s += "</g>";
    });
    chart.lines.forEach(function (l) {
      if (!l.label || !paths[l.id]) { return; }
      const at = labelAt(paths[l.id], l.fromSide);
      s += '<text x="' + at[0] + '" y="' + at[1] + '" text-anchor="' + at[2] + '" fill="#111827" font-weight="700" ' + font + ">" + esc(word(chart, l.label)) + "</text>";
    });
    return s + "</svg>";
  }
  function textY(z, i) { return z.h / 2 + (i - (z.lines.length - 1) / 2) * LH + 4.5; }

  // ---------- Drawing a flowchart from pseudocode ----------

  const GAP = 46, BETWEEN = 60, LANE = 48;

  // Pseudocode to a list of statements: { text, type } or { if, yes, no }, { while, body }, { until, body }, { for, ... }, { case, ... }
  function readPseudocode(text) {
    const lines = [];
    text.replace(/\r/g, "").split("\n").forEach(function (raw, k) {
      const t = raw.replace(/\/\/.*$/, function (c, at) { return (raw.slice(0, at).match(/"/g) || []).length % 2 ? c : ""; }).trim();
      if (t) { lines.push({ t: t, n: k + 1 }); }
    });
    let at = 0;
    function bad(n, why) { throw new Problem("Line " + n + ": " + why); }
    function rest(t, n) { if (t && t.trim()) { lines.splice(at, 0, { t: t.trim(), n: n }); } }     // words after THEN or ELSE on the same line
    function block(ends, opener, n) {      // statements up to one of the closing words
      const out = [];
      while (at < lines.length) {
        const l = lines[at], hit = ends.find(function (e) { return e.test(l.t); });
        if (hit) { return { list: out, end: l }; }
        if (/^(ENDIF|ELSE|ENDWHILE|UNTIL|NEXT|ENDCASE|OTHERWISE|THEN|ENDPROCEDURE|ENDFUNCTION)\b/i.test(l.t)) { bad(l.n, l.t.split(/\s/)[0].toUpperCase() + " does not match the lines above it."); }
        const s = statement();
        if (s) { [].concat(s).forEach(function (x) { out.push(x); }); }
      }
      if (ends.length) { bad(n, opener + " has no matching end. Add " + { IF: "ENDIF", WHILE: "ENDWHILE", REPEAT: "UNTIL and a condition", FOR: "NEXT", CASE: "ENDCASE" }[opener] + "."); }
      return { list: out };
    }
    function some(list, n, opener) { if (!list.length) { bad(n, "There are no steps inside this " + opener + "."); } return list; }

    function statement() {
      const l = lines[at++], t = l.t, n = l.n;
      let m;
      if (/^(START|BEGIN|STOP|END)\.?$/i.test(t) || /^DECLARE\b/i.test(t)) { return null; }
      if (/^(PROCEDURE|FUNCTION)\b/i.test(t)) { bad(n, "Procedures and functions need their own flowchart. Use CALL and the name here, and draw the other flowchart separately."); }
      if ((m = /^IF\b\s*(.*)$/i.exec(t))) {
        let cond = m[1];
        const then = /^(.*?)\s*\bTHEN\b(.*)$/i.exec(cond);
        if (then) { cond = then[1]; rest(then[2], n); }
        else if (at < lines.length && /^THEN\b/i.test(lines[at].t)) { const x = lines[at++]; rest(x.t.slice(4), x.n); }
        else { bad(n, "IF needs THEN after the condition."); }
        if (!cond.trim()) { bad(n, "Write a condition between IF and THEN."); }
        const yes = block([/^ELSE\b/i, /^ENDIF\b/i], "IF", n);
        at++;
        let no = [];
        if (/^ELSE/i.test(yes.end.t)) { rest(yes.end.t.slice(4), yes.end.n); no = block([/^ENDIF\b/i], "IF", n).list; at++; }
        if (!yes.list.length && !no.length) { bad(n, "There are no steps inside this IF."); }
        return { if: cond, yes: yes.list, no: no };
      }
      if ((m = /^WHILE\b\s*(.*?)(?:\s+DO)?$/i.exec(t))) {
        if (!m[1]) { bad(n, "Write a condition after WHILE."); }
        const b = block([/^ENDWHILE\b/i], "WHILE", n); at++;
        return { while: m[1], body: some(b.list, n, "WHILE loop") };
      }
      if (/^REPEAT$/i.test(t)) {
        const b = block([/^UNTIL\b/i], "REPEAT", n); at++;
        const cond = b.end.t.slice(5).trim();
        if (!cond) { bad(b.end.n, "Write a condition after UNTIL."); }
        return { until: cond, body: some(b.list, n, "REPEAT loop") };
      }
      if (/^FOR\b/i.test(t) && /\bTO\b/i.test(t) && /\u2190|<-|=/.test(t)) {
        m = new RegExp("^FOR\\s+(" + NAME + ")\\s*(?:\u2190|<-|:=|=)\\s*(.+?)\\s+TO\\s+(.+?)(?:\\s+STEP\\s+(.+?))?(?:\\s+DO)?$", "i").exec(t);
        if (!m) { bad(n, "Write a FOR loop like this: FOR Count \u2190 1 TO 10"); }
        const b = block([/^NEXT\b/i], "FOR", n); at++;
        const by = m[4] || "1", down = /^-/.test(by.trim());
        return [{ type: "process", text: m[1] + " \u2190 " + m[2] },
          { while: m[1] + (down ? " >= " : " <= ") + m[3], body: b.list.concat([{ type: "process", text: m[1] + " \u2190 " + m[1] + (down ? " - " + by.trim().slice(1).trim() : " + " + by) }]) }];
      }
      if ((m = /^CASE\s+(?:OF\s+)?(.+?)(?:\s+OF)?$/i.exec(t))) {
        const parts = [];
        let other = [];
        for (;;) {
          if (at >= lines.length) { bad(n, "CASE has no matching end. Add ENDCASE."); }
          const c = lines[at++];
          if (/^ENDCASE\b/i.test(c.t)) { break; }
          const o = /^OTHERWISE\b\s*:?\s*(.*)$/i.exec(c.t), v = /^("[^"]*"|[^:"]+?)\s*:\s*(.*)$/.exec(c.t);
          if (!o && !v) { bad(c.n, "Inside CASE, write a value, a colon and a step, such as 1 : OUTPUT \"One\""); }
          rest(o ? o[1] : v[2], c.n);
          const steps = [];
          while (at < lines.length && !/^ENDCASE\b|^OTHERWISE\b/i.test(lines[at].t) && !(/^("[^"]*"|[\w.' -]+?)\s*:(?!=)/.test(lines[at].t) && steps.length)) { const s = statement(); if (s) { [].concat(s).forEach(function (x) { steps.push(x); }); } }
          if (!steps.length) { bad(c.n, "Write a step after the colon."); }
          if (o) { other = steps; } else {
            const range = /^(.+?)\s+TO\s+(.+)$/i.exec(v[1]);
            parts.push({ ask: range ? m[1] + " >= " + range[1] + " AND " + m[1] + " <= " + range[2] : m[1] + " = " + v[1].replace(/^'(.*)'$/, '"$1"'), steps: steps });
          }
        }
        if (!parts.length) { bad(n, "There are no values inside this CASE."); }
        return { case: parts, other: other };
      }
      if ((m = /^CALL\s+(.+)$/i.exec(t))) { return { type: "subroutine", text: m[1] }; }
      if ((m = /^CONSTANT\s+(.+)$/i.exec(t))) { return { type: "process", text: arrow(m[1]) }; }
      if (/^(INPUT|OUTPUT|READ|PRINT|DISPLAY)\b/i.test(t)) { return { type: "io", text: t }; }
      return { type: "process", text: arrow(t) };
    }
    return block([], "", 0).list;
  }
  function arrow(t) { return t.replace(new RegExp("^(" + NAME + "\\s*(?:\\[[^\\]]*\\])?)\\s*(?:<-|\u2190|:=|=(?!=))\\s*"), "$1 \u2190 "); }

  function fromPseudocode(text) {
    const list = readPseudocode(text), chart = { words: ["Yes", "No"], shapes: [], lines: [] };
    let id = 1;
    if (!list.length) { throw new Problem("Type some pseudocode first, with one step on each line."); }
    function shape(type, words, x, y) { const s = { id: id++, type: type, text: words, x: x, y: y }; chart.shapes.push(s); return s; }
    function question(t) { t = t.trim().replace(/\?$/, ""); return t[0].toUpperCase() + t.slice(1) + "?"; }
    function join(ins, s, side) { ins.forEach(function (o) { chart.lines.push({ id: id++, from: o.s.id, fromSide: o.side, to: s.id, toSide: side || "top", label: o.label || "" }); }); }
    function wide(b, s) { const z = size(s); b.l = Math.min(b.l, s.x - z.w / 2); b.r = Math.max(b.r, s.x + z.w / 2); }
    function under(s) { return s.y + size(s).h + GAP; }

    // Puts a list of statements in a column with its centre at x. ins = the loose ends to join to the first symbol. Returns the loose ends and the space used.
    function column(items, x, y, ins) {
      const b = { l: x - 68, r: x + 68, y: y, outs: ins };
      items.forEach(function (it) {
        if (it.type) { const s = shape(it.type, it.text, x, b.y); join(b.outs, s); wide(b, s); b.outs = [{ s: s, side: "bottom" }]; b.y = under(s); return; }
        if (it.until) {
          const first = chart.shapes.length, inner = column(it.body, x, b.y, b.outs), d = shape("decision", question(it.until), x, inner.y);
          join(inner.outs, d); wide(inner, d);
          join([{ s: d, side: "left", label: "no" }], chart.shapes[first]);
          grow(b, inner, LANE, 0);
          b.outs = [{ s: d, side: "bottom", label: "yes" }]; b.y = under(d);
          return;
        }
        if (it.case) {
          let y2 = b.y, ins2 = b.outs;
          const ends = [];
          const asks = it.case.map(function (c) { return { type: "decision", text: question(c.ask) }; }), right = x + Math.max.apply(null, asks.map(function (a) { return size(a).w; })) / 2;
          it.case.forEach(function (c, k) {
            const d = shape("decision", asks[k].text, x, y2), from = chart.shapes.length, side = beside(c.steps, right, y2, []);
            const first = chart.shapes[from], dy = Math.max(0, (size(d).h - size(first).h) / 2);
            chart.shapes.slice(from).forEach(function (s) { s.y += dy; });      // level with the question
            side.y += dy;
            join([{ s: d, side: "right", label: "yes" }], first, "left");
            join(ins2, d); wide(b, d);
            grow(b, side, 0, LANE);
            side.outs.forEach(function (o) { ends.push(o.side === "bottom" && !o.label ? { s: o.s, side: "right" } : o); });
            ins2 = [{ s: d, side: "bottom", label: "no" }];
            y2 = Math.max(under(d), side.y);
          });
          const other = column(it.other, x, y2, ins2);
          grow(b, other, 0, 0);
          b.outs = other.outs.concat(ends); b.y = other.y;
          return;
        }
        const d = shape("decision", question(it.if || it.while), x, b.y);
        join(b.outs, d); wide(b, d);
        const inner = column(it.if ? it.yes : it.body, x, under(d), [{ s: d, side: "bottom", label: "yes" }]);
        if (it.while) {
          join(inner.outs, d);
          grow(b, inner, LANE, LANE);
          b.outs = [{ s: d, side: "right", label: "no" }]; b.y = inner.y;
          return;
        }
        grow(b, inner, 0, 0);
        const no = [{ s: d, side: "right", label: "no" }];
        if (it.no.length) {
          const other = beside(it.no, b.r, under(d), no);
          grow(b, other, 0, 0);
          b.outs = inner.outs.concat(other.outs); b.y = Math.max(inner.y, other.y);
        } else { b.r += LANE; b.outs = inner.outs.concat(no); b.y = inner.y; }
      });
      return b;
    }
    function grow(b, inner, left, right) { b.l = Math.min(b.l, inner.l - left); b.r = Math.max(b.r, inner.r + right); b.y = Math.max(b.y, inner.y); }
    function beside(items, right, y, ins) {      // a column to the right of what is already there
      const from = chart.shapes.length, c = column(items, 0, y, ins), dx = 10 * Math.ceil((right + BETWEEN - c.l) / 10);
      chart.shapes.slice(from).forEach(function (s) { s.x += dx; });
      c.l += dx; c.r += dx;
      return c;
    }
    const start = shape("terminator", "START", 0, 0), body = column(list, 0, under(start), [{ s: start, side: "bottom" }]);
    join(body.outs, shape("terminator", "STOP", 0, body.y));
    if (chart.shapes.length > MAX_SHAPES) { throw new Problem("This makes " + chart.shapes.length + " symbols. The most this tool can draw is " + MAX_SHAPES + "."); }
    return place(chart);
  }

  // Moves the whole chart so that it starts near the top left corner of the board.
  function place(chart) {
    chart.shapes.forEach(function (s) { s.x += 2000; s.y += 2000; });      // room on every side for the lines while they are measured
    const b = bounds(chart, routes(chart)), dx = 10 * Math.ceil((36 - b.l) / 10), dy = 10 * Math.ceil((26 - b.t) / 10);
    chart.shapes.forEach(function (s) { s.x += dx; s.y += dy; });
    return chart;
  }

  // ---------- Opening a file: keep only what a chart can hold ----------
  function clean(data) {
    if (!data || !Array.isArray(data.shapes) || !Array.isArray(data.lines)) { throw new Problem("This is not a flowchart file."); }
    const ids = {}, chart = { words: data.words && data.words[0] === "True" ? ["True", "False"] : ["Yes", "No"], shapes: [], lines: [] };
    data.shapes.slice(0, MAX_SHAPES).forEach(function (s) {
      if (!s || TYPES.indexOf(s.type) < 0 || !Number.isInteger(s.id) || ids[s.id]) { return; }
      ids[s.id] = true;
      chart.shapes.push({ id: s.id, type: s.type, text: String(s.text || "").slice(0, MAX_TEXT), x: Math.min(8000, Math.max(40, Number(s.x) || 200)), y: Math.min(12000, Math.max(20, Number(s.y) || 26)) });
    });
    if (typeof data.scene === "string" && /^[a-z]{1,20}$/.test(data.scene)) { chart.scene = data.scene; }
    const used = {};
    data.lines.forEach(function (l) {
      if (!l || !Number.isInteger(l.id) || ids[l.id] || !byId(chart, l.from) || !byId(chart, l.to) || l.from === l.to || SIDES.indexOf(l.fromSide) < 0 || SIDES.indexOf(l.toSide) < 0) { return; }
      const label = byId(chart, l.from).type === "decision" ? (l.label === "no" ? "no" : "yes") : "";
      if (used[l.from + label]) { return; }        // one arrow for each answer, and one from every other symbol
      used[l.from + label] = ids[l.id] = true;
      chart.lines.push({ id: l.id, from: l.from, fromSide: l.fromSide, to: l.to, toSide: l.toSide, label: label });
    });
    return chart;
  }

  return { TYPES: TYPES, NAMES: NAMES, SIDES: SIDES, MAX_SHAPES: MAX_SHAPES, MAX_TEXT: MAX_TEXT, MAX_STEPS: MAX_STEPS, Problem: Problem,
    parse: parse, value: value, showValue: showValue, check: check, run: run, finish: finish, test: test, isStart: isStart, isStop: isStop, word: word, arrow: arrow,
    size: size, pin: pin, outline: outline, textY: textY, routes: routes, linePath: linePath, arrowHead: arrowHead, labelAt: labelAt, bounds: bounds,
    toSvg: toSvg, fromPseudocode: fromPseudocode, place: place, clean: clean };
});
