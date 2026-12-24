/* Logic Gates courses (logic-course/ pages, built by generate.py from content/logic-course).
   A build board for logic circuits, used by the lesson player in js/py-course.js (window.LogicCourse). It must load before py-course.js
   and after js/logic-expression.js, which reads and writes expressions. The Logic Gate Simulator tool (js/logic-gates.js) is separate:
   its gate shapes, colours, curved wires, 1s and 0s, zoom and reasons are copied here, and that file is not used or changed.

   How it works: a circuit is data, {parts, wires}. Taps, drags and keys change the data and the board is drawn again. Marking reads the
   data, never the drawing. Parts sit in columns (inputs, gates, outputs) and on rows, so there is always room between them for the wires.

   Parts of this file:
   1. The circuit as data: parts, wires, columns, saved work
   2. Working out values, and the circuit as an expression
   3. A circuit from an expression
   4. Marking: joined, output, gates, given
   5. Where the wires go: curved like the simulator, or ("wires": "square") right angles with a dot at each join, as in exam papers
   6. The board: drawing, tapping, dragging, keyboard, Undo
   7. Task editor (Submit, Reset, Full screen), with the same buttons as the other courses
   8. Circuits in the lessons and notes ([data-lb-circuit]): live, predict, plain or only the truth table
   9. The truth table to fill in ([data-lb-table]), the expression to write ([data-lb-write]), and practice tasks on notes pages ([data-lb-practice])
   10. The worksheet on a notes page ([data-lb-sheet]): all its questions, one Check button, a score, and answers kept in the browser

   Content format (content/logic-course/section-N.json), for a code step:
     "logic": { "inputs": ["A", "B"], "outputs": ["X"], "gates": ["AND", "OR", "NOT"], "start": "A OR B", "answer": "A AND B" }
     "gates"   the gates on the buttons
     "start"   the circuit on the board at the beginning, as an expression. Leave it out for switches and a lamp with no gates
     "order"   ["K", "C", "G"]: where the switches sit, from top to bottom, so that wires do not cross. The truth table stays in A to Z order
     "wires"   "square" for right angles. Leave it out for curved wires
     "answer"  what the circuit must do. It is also the solution for the help ladder
     "scene"   a live picture that follows the learner's circuit, from js/logic-scenes.js ("ghost", "door"...). "circuit" can have one too
     Two outputs: "outputs": ["C", "S"], and "answer" is a list with one expression for each output, in the same order. "start" is a list too; "" leaves
               that lamp with no wire. "work" (optional) sets the order of the columns P, Q, R in the table after a right answer
   For any other step: "circuit": { "expr": "A AND B", "mode": "live", "table": true }. The inputs come from the expression.
     "mode"    "live" (switches work, the default), "predict" (fixed at "at": {"A": 1, "B": 0}, the lamp shows ? until the question is
               right, then the switches work), "plain" (letters and symbols only, as in an exam paper) or "table" (only the truth table)
     "unnamed" true hides the names on the gates. "mystery": true hides the gates themselves, so the learner has to
               test them. When the question is right, the gates and the expression are shown.
               "opens": true shows them as soon as the switches give X = 1, and hides them again when X goes back to 0, until the
               question is right. Leave it out when the question asks for the gate
     "work"    ["A AND B"]: working columns in the truth table, named P, Q, R in this order. The same letter is written at the gate's output
     "order"   as above
     "outputs" ["C", "S"], with a list of expressions in "expr". Leave it out for one output, X. A working column never gets the letter of an output
   For a table step: "table": { "expr": "A OR B", "given": 1 }. "given" rows are filled in already. "work" adds working columns to fill in,
   and "workGiven": true fills them in for the learner (["P"] fills in only column P). "outputs" as above.
   For a write step: "write": { "expr": "(A AND B) OR (NOT C)" }. The learner types the expression or taps word tiles. Any expression that gives
   the same output in every row passes. "gates": ["AND", "OR", "NOT"] sets the gate tiles (these three if left out).
   "given": true also asks for the same gates with the same inputs as the circuit on the page. A AND B or B AND A are both fine.
   "output": "C" when the expression is for lamp C, not X.
   Checks: joined (no loose parts), output (every row is right), gates ("max": n), given (the circuit is exactly the answer; A AND B or
   B AND A). Each has "label", as in the other courses. */
(function () {
  "use strict";

  var DOC = typeof document !== "undefined" ? document : null;
  var LE = typeof window !== "undefined" ? window.LogicExpression : null;
  if (!LE) { return; }

  /* ---------- 1. The circuit as data ---------- */

  var GATES = ["AND", "OR", "NOT", "NAND", "NOR", "XOR"], MAX_GATES = 8, MAX_ROW = 14;

  function isGate(p) { return GATES.indexOf(p.type) >= 0; }
  function pinCount(p) { return p.type === "in" ? 0 : p.type === "out" || p.type === "NOT" ? 1 : 2; }
  function find(c, id) { return c.parts.filter(function (p) { return p.id === id; })[0] || null; }
  function wireInto(c, id, pin) { return c.wires.filter(function (w) { return w.to === id && w.pin === pin; })[0] || null; }
  function wiresFrom(c, id) { return c.wires.filter(function (w) { return w.from === id; }); }
  function gatesOf(c) { return c.parts.filter(isGate); }

  // Inputs on the left and outputs on the right, spread evenly around row 2. An id is the letter for these, and g1, g2... for gates.
  function newCircuit(inputs, outputs) {
    var c = { parts: [], wires: [], next: 1 };
    inputs.forEach(function (n, k) { c.parts.push({ id: n, type: "in", col: 0, row: Math.max(0, 3 - inputs.length) + k * 2 }); });
    outputs.forEach(function (n, k) { c.parts.push({ id: n, type: "out", col: 2, row: Math.max(0, 3 - outputs.length) + k * 2 }); });
    return c;
  }

  // Gates need two rows each. This gives the free row nearest to the one asked for.
  function freeRow(c, part, row) {
    var others = c.parts.filter(function (p) { return p !== part && p.type !== "in" && !(p.type === "out" && isGate(part)) && p.col === part.col; });   // outputs move out of the way of a gate
    function free(r) { return r >= 0 && r <= MAX_ROW && others.every(function (p) { return Math.abs(p.row - r) >= 2; }); }
    for (var d = 0; d <= MAX_ROW; d++) { if (free(row + d)) { return row + d; } if (free(row - d)) { return row - d; } }
    return -1;
  }

  // A gate always sits to the right of the parts that feed it, and the outputs are always last and level with what feeds them.
  function settle(c) {
    var moved = true;
    while (moved) {
      moved = false;
      c.wires.forEach(function (w) {
        var a = find(c, w.from), b = find(c, w.to);
        if (isGate(b) && b.col <= a.col) { b.col = a.col + 1; b.row = freeRow(c, b, b.row); moved = true; }
      });
    }
    var used = gatesOf(c).map(function (p) { return p.col; }).filter(function (x, i, l) { return l.indexOf(x) === i; }).sort(function (a, b) { return a - b; });
    gatesOf(c).forEach(function (p) { p.col = used.indexOf(p.col) + 1; });   // no empty columns
    var last = Math.max(1, used.length) + 1;
    var outs = c.parts.filter(function (p) { return p.type === "out"; });
    outs.forEach(function (p) { p.col = -1; });
    outs.forEach(function (p) {
      var w = wireInto(c, p.id, 0), a = w && find(c, w.from);
      p.col = last;
      p.row = freeRow(c, p, a ? a.row : p.row);
    });
    return c;
  }

  function addGate(c, type) {
    var g = { id: "g" + c.next, type: type, col: 1, row: 2 };
    for (var col = 1; col <= MAX_GATES; col++) {
      g.col = col;
      var here = gatesOf(c).filter(function (p) { return p.col === col; });
      var rows = here.length ? [2, 4, 0, 1, 3] : [2];
      var row = rows.filter(function (r) { return here.every(function (p) { return Math.abs(p.row - r) >= 2; }); })[0];
      if (row !== undefined) { g.row = row; break; }
    }
    c.next++;
    c.parts.push(g);
    return g;
  }

  // Would a wire from one part to another make a loop? Yes, if the second part already feeds the first.
  function makesLoop(c, from, to) {
    if (from === to) { return true; }
    return c.wires.some(function (w) { return w.to === from && makesLoop(c, w.from, to); });
  }

  function join(c, from, to, pin) {   // "" if it worked, or why not
    if (makesLoop(c, from, to)) { return from === to ? "A gate cannot be joined to itself." : "That wire would make a loop. A signal must go from left to right."; }
    c.wires = c.wires.filter(function (w) { return !(w.to === to && w.pin === pin); });
    c.wires.push({ from: from, to: to, pin: pin });
    settle(c);
    return "";
  }
  function removePart(c, id) {
    c.parts = c.parts.filter(function (p) { return p.id !== id; });
    c.wires = c.wires.filter(function (w) { return w.from !== id && w.to !== id; });
    settle(c);
  }

  // Saved work: gates as [id, type, column, row], and wires as [from, to, pin]
  function write(c) {
    return JSON.stringify({ g: gatesOf(c).map(function (p) { return [p.id, p.type, p.col, p.row]; }), w: c.wires.map(function (w) { return [w.from, w.to, w.pin]; }) });
  }
  function read(text, inputs, outputs) {   // null if it is not saved work for this board
    var o, c = newCircuit(inputs, outputs), good = true;
    try { o = JSON.parse(text); } catch (e) { return null; }
    if (!o || !Array.isArray(o.g) || !Array.isArray(o.w) || o.g.length > MAX_GATES) { return null; }
    o.g.forEach(function (g) {
      if (!Array.isArray(g) || !/^g\d+$/.test(g[0]) || GATES.indexOf(g[1]) < 0 || find(c, g[0]) || !(g[2] >= 1 && g[2] <= MAX_GATES) || !(g[3] >= 0 && g[3] <= MAX_ROW)) { good = false; return; }
      c.parts.push({ id: g[0], type: g[1], col: Math.round(g[2]), row: Math.round(g[3]) });
      c.next = Math.max(c.next, Number(g[0].slice(1)) + 1);
    });
    o.w.forEach(function (w) {
      var a = good && Array.isArray(w) && find(c, w[0]), b = a && find(c, w[1]);
      if (!b || a.type === "out" || !(w[2] >= 0 && w[2] < pinCount(b)) || makesLoop(c, w[0], w[1])) { good = false; return; }
      c.wires.push({ from: w[0], to: w[1], pin: w[2] });
    });
    return good ? settle(c) : null;
  }

  /* ---------- 2. Values and expressions ---------- */

  function gateValue(type, a, b) {
    switch (type) {
      case "AND": return a & b;
      case "OR": return a | b;
      case "XOR": return a ^ b;
      case "NAND": return 1 - (a & b);
      case "NOR": return 1 - (a | b);
      case "NOT": return 1 - a;
    }
    return null;
  }

  // 0 or 1, or null when a wire is missing: the learner sees "?" instead of a value that only looks right
  function valueOf(c, id, values) {
    var p = find(c, id), ins = [];
    if (p.type === "in") { return values[id]; }
    for (var k = 0; k < pinCount(p); k++) {
      var w = wireInto(c, id, k);
      ins.push(w ? valueOf(c, w.from, values) : null);
    }
    if (ins.indexOf(null) >= 0) { return null; }
    return p.type === "out" ? ins[0] : gateValue(p.type, ins[0], ins[1]);
  }

  // Why a gate gives its output, in the simulator's words. a and b are { name, value }.
  function reason(type, a, b) {
    if (type === "NOT") { return "NOT gives the opposite of its input. The input is " + a.value + ", so the output is " + (1 - a.value) + "."; }
    var ones = a.value + b.value, zero = a.value ? b : a, one = a.value ? a : b;
    var both = ones === 2 ? "Both inputs are 1" : ones === 0 ? "Both inputs are 0" : "";
    switch (type) {
      case "AND": return both ? (ones ? both + ", so the output is 1." : both + ". AND needs both to be 1, so the output is 0.")
        : "Only " + one.name + " is 1. AND needs both inputs to be 1, so the output is 0.";
      case "OR": return ones === 0 ? both + ". OR needs at least one 1, so the output is 0." : (both || one.name + " is 1") + ". OR needs at least one 1, so the output is 1.";
      case "XOR": return both ? both + ". XOR gives 1 only when the inputs are different, so the output is 0." : "The inputs are different, so XOR gives 1.";
      case "NAND": return "NAND is the opposite of AND. " + (ones === 2 ? "Both inputs are 1, so AND would give 1. NAND flips it to 0."
        : (both || zero.name + " is 0") + ", so AND would give 0. NAND flips it to 1.");
      case "NOR": return "NOR is the opposite of OR. " + (ones === 0 ? "Both inputs are 0, so OR would give 0. NOR flips it to 1."
        : (both || one.name + " is 1") + ", so OR would give 1. NOR flips it to 0.");
    }
    return "";
  }
  function shortReason(type, a, b) {   // a few words, for the popup when the mouse is over a gate
    var ones = a + b, zeroMeans = ones < 2 ? "at least one input is 0" : "both inputs are 1", oneMeans = ones ? "at least one input is 1" : "both inputs are 0";
    return gateValue(type, a, b) + ": " + (type === "NOT" ? "the input is " + a : type === "XOR" ? "the inputs are " + (a === b ? "the same" : "different")
      : type === "AND" || type === "NAND" ? zeroMeans : oneMeans) + ".";
  }

  function treeOf(c, id) {   // the tree js/logic-expression.js works with. "?" is a missing wire
    var p = find(c, id);
    if (p.type === "in") { return { input: id }; }
    var kids = [];
    for (var k = 0; k < pinCount(p); k++) { var w = wireInto(c, id, k); kids.push(w ? treeOf(c, w.from) : { input: "?" }); }
    return p.type === "out" ? kids[0] : p.type === "NOT" ? { op: "NOT", a: kids[0] } : { op: p.type, a: kids[0], b: kids[1] };
  }

  // Like describe() in js/logic-expression.js, but NOT gets brackets inside another gate too: brackets are always shown in the courses
  function expression(tree, inside) {
    if (tree.input) { return tree.input; }
    var t = tree.op === "NOT" ? "NOT " + expression(tree.a, true) : expression(tree.a, true) + " " + tree.op + " " + expression(tree.b, true);
    return inside ? "(" + t + ")" : t;
  }
  function parse(text) { return LE.parse(LE.tokenise(text)); }
  function rowsOf(inputs) {   // 00, 01, 10, 11
    var out = [];
    for (var r = 0; r < Math.pow(2, inputs.length); r++) {
      var v = {};
      inputs.forEach(function (n, k) { v[n] = (r >> (inputs.length - 1 - k)) & 1; });
      out.push(v);
    }
    return out;
  }

  // Working columns: the output of each gate in the middle, named P, Q, R. A letter that is an input or an output already is left out.
  function workList(texts, taken) {
    var names = ["P", "Q", "R", "S", "T"].filter(function (n) { return taken.indexOf(n) < 0; });
    return (texts || []).map(function (t, k) { return { name: names[k], tree: parse(t), text: expression(parse(t), false) }; });
  }
  function withWork(tree, work, inside) {   // the expression with P in place of the part that P stands for: X = NOT P
    var w = work.filter(function (x) { return x.text === expression(tree, false); })[0];
    if (w) { return w.name; }
    if (tree.input) { return tree.input; }
    var t = tree.op === "NOT" ? "NOT " + withWork(tree.a, work, true) : withWork(tree.a, work, true) + " " + tree.op + " " + withWork(tree.b, work, true);
    return inside ? "(" + t + ")" : t;
  }
  function workLines(trees, work, outputs) {   // ["P = A AND B", "X = NOT P"]. One tree, or one for each output
    return work.map(function (w, k) { return w.name + " = " + withWork(w.tree, work.slice(0, k)); })
      .concat([].concat(trees).map(function (t, k) { return (outputs || ["X"])[k] + " = " + withWork(t, work); }));
  }

  /* ---------- 3. A circuit from an expression ---------- */

  // texts: one expression, or one for each output ("" for a lamp with no wire). A part that is written twice is one gate with two wires from it.
  function fromExpression(texts, inputs, outputs) {
    var c = newCircuit(inputs, outputs), seen = {};
    function make(t) {
      if (t.input) { return t.input; }
      var key = expression(t, false);
      if (seen[key]) { return seen[key]; }
      var kids = t.op === "NOT" ? [make(t.a)] : [make(t.a), make(t.b)];
      var from = kids.map(function (k) { return find(c, k); });
      var g = { id: "g" + c.next++, type: t.op, col: 1 + Math.max.apply(null, from.map(function (p) { return p.col; })), row: 0 };
      g.row = freeRow(c, g, Math.round(from.reduce(function (s, p) { return s + p.row; }, 0) / from.length));
      c.parts.push(g);
      kids.forEach(function (k, pin) { c.wires.push({ from: k, to: g.id, pin: pin }); });
      seen[key] = g.id;
      return g.id;
    }
    [].concat(texts).forEach(function (t, k) { if (t) { c.wires.push({ from: make(parse(t)), to: outputs[k], pin: 0 }); } });
    return settle(c);
  }

  /* ---------- 4. Marking ---------- */

  function gateName(c, p) {   // "the AND gate", or "AND gate 2" when there are more of the same kind
    var same = gatesOf(c).filter(function (g) { return g.type === p.type; });
    return same.length > 1 ? p.type + " gate " + (same.indexOf(p) + 1) : "the " + p.type + " gate";
  }
  function upper(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function list(words) { return words.length < 2 ? words.join("") : words.slice(0, -1).join(", ") + " and " + words[words.length - 1]; }

  // The first loose part: { message, id }, or null
  function looseEnd(c, noGates) {   // noGates: the task has no gate buttons
    var out = null;
    if (!gatesOf(c).length && !c.wires.length && !noGates) { return { message: "The board has no gates yet. Tap a gate button to add one." }; }
    gatesOf(c).forEach(function (g) {
      if (out) { return; }
      var free = [];
      for (var k = 0; k < pinCount(g); k++) { if (!wireInto(c, g.id, k)) { free.push(k); } }
      if (free.length) { out = { id: g.id, message: upper(gateName(c, g)) + " has " + (free.length === 2 ? "no wires" : pinCount(g) === 1 ? "no wire" : "only one wire") + " on its left side." }; }
      else if (!wiresFrom(c, g.id).length) { out = { id: g.id, message: "The output of " + gateName(c, g) + " goes nowhere. Join it to the next part, or delete the gate." }; }
    });
    c.parts.forEach(function (p) {
      if (out) { return; }
      if (p.type === "out" && !wireInto(c, p.id, 0)) { out = { id: p.id, message: "Lamp " + p.id + " has no wire." }; }
      if (p.type === "in" && !wiresFrom(c, p.id).length) { out = { id: p.id, message: "Switch " + p.id + " is not joined to anything." }; }
    });
    return out;
  }

  // The first row where the circuit is wrong: { values, output, want, got }, or null
  function wrongRow(c, answers, inputs, outputs) {
    var trees = [].concat(answers).map(parse), out = null;
    rowsOf(inputs).forEach(function (v) {
      outputs.forEach(function (o, k) {
        if (out) { return; }
        var want = LE.evaluate(trees[k], v), got = valueOf(c, o, v);
        if (want !== got) { out = { values: v, output: o, want: want, got: got }; }
      });
    });
    return out;
  }

  function sameShape(a, b) {   // the same gates in the same places. The two inputs of a gate can be swapped
    if (a.input || b.input) { return a.input === b.input; }
    if (a.op !== b.op) { return false; }
    if (a.op === "NOT") { return sameShape(a.a, b.a); }
    return (sameShape(a.a, b.a) && sameShape(a.b, b.b)) || (sameShape(a.a, b.b) && sameShape(a.b, b.a));
  }

  // One result for each check: { ok, message, id (a part to mark in red), row (from wrongRow) }
  function runChecks(checks, c, task) {
    var loose = looseEnd(c, task.gates && !task.gates.length), row = loose ? null : wrongRow(c, task.answer, task.inputs, task.outputs), n = gatesOf(c).length;
    return checks.map(function (k) {
      if (k.type === "joined") { return loose ? { ok: false, message: loose.message, id: loose.id } : { ok: true }; }
      if (k.type === "output") {
        if (loose) { return { ok: false, message: "Join every part first. Then each row can be tested." }; }
        return row ? { ok: false, row: row, id: row.output, message: "When " + list(task.inputs.map(function (i) { return i + " = " + row.values[i]; })) + ", " + row.output + " should be " + row.want +
          ". Yours gives " + row.got + ". The switches now show this row." } : { ok: true };
      }
      if (k.type === "gates") { return n <= k.max ? { ok: true } : { ok: false, message: "Use " + k.max + (k.max === 1 ? " gate" : " gates") + " or fewer. You have " + n + "." }; }
      if (k.type === "given") {
        return !loose && task.outputs.every(function (o, i) { return sameShape(treeOf(c, o), parse([].concat(task.answer)[i])); }) ? { ok: true }
          : { ok: false, message: "Draw the circuit exactly as the expression says. Use the same gates in the same order." };
      }
      return { ok: false, message: "Unknown check: " + k.type };
    });
  }

  /* ---------- 5. Where the wires go ---------- */

  // Sizes in pixels. A gate is the simulator's shape made 1.2 times bigger, so its two input dots are 24px apart.
  var W = { in: 50, gate: 74, out: 48 }, ROW = 36, TOP = 38, HALF = 30, EDGE = 8, GAP = 22, TRACK = 9;
  function widthOf(p) { return p.type === "in" ? W.in : p.type === "out" ? W.out : W.gate; }
  function midY(p) { return TOP + p.row * ROW; }
  function pinY(p, pin) { return midY(p) + (pin < 0 || pinCount(p) === 1 ? 0 : pin ? 10 : -10); }

  /* The space between two columns is a channel. Every signal that has to change height in a channel gets its own upright line (a track)
     there, so two signals never lie on top of each other. A signal that goes past a column takes a free height between the parts.
     Returns { w, h, x: {part id: left edge}, wires: [{ to, pin, d, curve }], dots: [{ x, y, from }] }. "d" is the right-angled line and "curve" the
     curved one. A curved wire keeps the same free height past a column, so it never goes behind a gate. */
  function layout(c, room, more) {   // more: extra steps of board size, chosen with "Bigger board"
    var last = Math.max.apply(null, c.parts.map(function (p) { return p.col; }));
    var h = Math.max.apply(null, [TOP + 4 * ROW].concat(c.parts.map(midY))) + TOP;
    var channels = [], past = [], k;
    for (k = 0; k <= last; k++) { channels.push([]); past.push([]); }

    // 1. For each signal: its height on the way into each channel, and the heights it leaves at
    var sources = c.parts.filter(function (p) { return wiresFrom(c, p.id).length; });
    var nets = {};
    sources.forEach(function (s) {
      var to = wiresFrom(c, s.id).map(function (w) { var p = find(c, w.to); return { col: p.col, y: pinY(p, w.pin), wire: w }; });
      var y = midY(s), end = Math.max.apply(null, to.map(function (t) { return t.col; }));
      nets[s.id] = [];
      for (var ch = s.col; ch < end; ch++) {
        var here = to.filter(function (t) { return t.col === ch + 1; }), on = to.filter(function (t) { return t.col > ch + 1; });
        var net = { from: s.id, ch: ch, yl: y, out: here.map(function (t) { return t.y; }), pass: null };
        if (on.length) { net.pass = passHeight(ch + 1, y, on[0].y); net.out.push(net.pass); y = net.pass; }
        net.lo = Math.min.apply(null, [net.yl].concat(net.out));
        net.hi = Math.max.apply(null, [net.yl].concat(net.out));
        nets[s.id].push(net);
        channels[ch].push(net);
      }
    });
    function passHeight(col, from, to) {
      var best = null, cost = Infinity;
      function free(y) {
        return y >= 6 && c.parts.every(function (p) { return p.col !== col || Math.abs(midY(p) - y) >= HALF + 6; }) && past[col].every(function (o) { return Math.abs(o - y) >= TRACK; });
      }
      function look(y) { var v = Math.abs(y - from) + Math.abs(y - to) + (y === from ? 0 : 4); if (free(y) && v < cost) { cost = v; best = y; } }
      look(from);
      look(to);
      for (var y = 6; y < h + 80; y += 2) { look(y); }
      past[col].push(best);
      h = Math.max(h, best + 10);
      return best;
    }

    // 2. The order of the tracks in each channel: first no overlaps, then the fewest crossings
    function meets(a, b) { return a.out.some(function (y) { return Math.abs(y - b.yl) < 7; }); }   // a to the left of b would lie on top of b
    function badness(order) {
      var s = 0;
      order.forEach(function (a, i) {
        order.slice(i + 1).forEach(function (b) {
          if (meets(a, b)) { s += 100; }
          a.out.forEach(function (y) { if (y > b.lo && y < b.hi) { s++; } });
          if (b.yl > a.lo && b.yl < a.hi) { s++; }
        });
      });
      return s;
    }
    function bestOrder(l) {
      if (l.length > 6) { return l.sort(function (a, b) { return b.yl - a.yl; }); }
      var best = l, cost = Infinity;
      (function go(done, rest) {
        if (!rest.length) { var v = badness(done); if (v < cost) { cost = v; best = done; } return; }
        rest.forEach(function (x, i) { go(done.concat([x]), rest.filter(function (y, j) { return j !== i; })); });
      }([], l));
      return best;
    }
    var tracks = channels.slice(0, last).map(function (l) {
      var order = bestOrder(l.filter(function (n) { return n.lo !== n.hi; })), extra = 0;
      order.forEach(function (n, i) {
        n.track = i;
        if (order.slice(i + 1).some(function (b) { return meets(n, b); })) {   // two signals that swap heights: one of them changes track halfway
          n.track2 = order.length + extra++;
          n.mid = n.yl;
          for (var d = 8; d < 200; d += 4) {
            var y = n.yl + (n.out[0] > n.yl ? d : -d);
            if (order.every(function (b) { return Math.abs(b.yl - y) >= 8 && b.out.every(function (o) { return Math.abs(o - y) >= 8; }); })) { n.mid = y; break; }
          }
        }
      });
      return order.length + extra;
    });

    // 3. Left to right: columns and channels. Spare room is shared by the channels, up to a comfortable width
    var gaps = tracks.map(function (n) { return Math.max(GAP, (n + 1) * TRACK); });
    var cols = [W.in];
    for (k = 1; k < last; k++) { cols.push(W.gate); }
    cols.push(W.out);
    function sum(l) { return l.reduce(function (a, b) { return a + b; }, 0); }
    var need = sum(cols) + sum(gaps) + 2 * EDGE, w = Math.max(need, room || 0);
    var share = Math.min(70 + 50 * (more || 0), (w - need) / gaps.length);
    gaps = gaps.map(function (g) { return g + share; });
    var left = (w - sum(cols) - sum(gaps)) / 2, starts = [], x = {};
    for (k = 0; k <= last; k++) { starts.push(left); left += cols[k] + (gaps[k] || 0); }
    c.parts.forEach(function (p) { x[p.id] = starts[p.col]; });

    // 4. The lines
    var dots = [], wires = [];
    function num(n) { return Math.round(n * 10) / 10; }
    sources.forEach(function (s) {
      var d = "M" + num(x[s.id] + widthOf(s)) + " " + midY(s), curve = d;
      nets[s.id].forEach(function (n) {
        var a = starts[n.ch] + cols[n.ch], gap = gaps[n.ch], total = tracks[n.ch], yl = n.yl;
        function bend(y) { var b = gap * 0.55; return "C" + num(a + b) + " " + n.yl + " " + num(a + gap - b) + " " + y + " " + num(a + gap) + " " + y; }
        function at(t) { return num(a + gap * (t + 1) / (total + 1)); }
        if (n.track2 !== undefined) { d += "H" + at(n.track) + "V" + n.mid; yl = n.mid; }
        var tx = n.track === undefined ? null : at(n.track2 === undefined ? n.track : n.track2);
        if (tx !== null) {
          d += "H" + tx;
          n.out.concat([yl]).filter(function (y, i, l) { return l.indexOf(y) === i; }).forEach(function (y) {   // a dot where three or more lines meet
            var ends = (y === yl ? 1 : 0) + n.out.filter(function (o) { return o === y; }).length + (n.lo < y ? 1 : 0) + (n.hi > y ? 1 : 0);
            if (ends > 2 && n.out.length > 1) { dots.push({ x: tx, y: y, from: s.id }); }
          });
        }
        wiresFrom(c, s.id).forEach(function (w) {
          var p = find(c, w.to), y = pinY(p, w.pin);
          if (p.col === n.ch + 1) { wires.push({ from: s.id, to: w.to, pin: w.pin, d: d + (tx === null ? "" : "V" + y) + "H" + num(x[p.id]), curve: curve + bend(y) }); }
        });
        if (n.pass !== null) { curve += bend(n.pass) + "H" + num(starts[n.ch + 1] + cols[n.ch + 1]); }
        if (n.pass !== null) { d += (tx === null ? "" : "V" + n.pass) + "H" + num(starts[n.ch + 1] + cols[n.ch + 1]); }
      });
    });
    var ys = c.parts.map(midY), all = channels.reduce(function (l, ch) { return l.concat(ch); }, []);
    var top = Math.min.apply(null, ys.map(function (y) { return y - TOP; }).concat(all.map(function (n) { return n.lo - 8; })));
    var low = Math.max.apply(null, ys.map(function (y) { return y + TOP; }).concat(all.map(function (n) { return n.hi + 8; })));
    return { w: w, need: need, h: h, top: Math.max(0, top), low: low, x: x, wires: wires, dots: dots, gaps: gaps, starts: starts };
  }

  /* ---------- 6. The board ---------- */

  var NS = "http://www.w3.org/2000/svg";
  // Gate symbols in a 74 x 50 box, drawn at the same size as in the simulator.
  var SHAPES = {
    AND:  { body: "M12 5H40A20 20 0 0 1 40 45H12Z", inX: 12, outX: 60, text: 33 },
    NAND: { body: "M10 5H36A20 20 0 0 1 36 45H10Z", inX: 10, outX: 64, bubble: 60, text: 31 },
    OR:   { body: "M11 5C19 16 19 34 11 45H27C44 45 56 37 62 25C56 13 44 5 27 5Z", inX: 15.5, outX: 62, text: 35 },
    NOR:  { body: "M9 5C17 16 17 34 9 45H24C39 45 50 37 56 25C50 13 39 5 24 5Z", inX: 13.5, outX: 64, bubble: 60, text: 32 },
    XOR:  { body: "M17 5C25 16 25 34 17 45H32C47 45 58 37 64 25C58 13 47 5 32 5Z", extra: "M10 5C18 16 18 34 10 45", inX: 14.5, outX: 64, text: 40 },
    NOT:  { body: "M14 6L52 25L14 44Z", inX: 14, outX: 60, bubble: 56, text: 27 }
  };

  function svg(tag, attrs, parent, text) {
    var e = DOC.createElementNS(NS, tag);
    Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    if (text !== undefined) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function elx(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined && text !== null) { e.textContent = text; }
    return e;
  }
  function button(cls, text, fn) {
    var b = elx("button", cls, text);
    b.type = "button";
    b.addEventListener("click", fn);
    return b;
  }

  // One gate, with its top left corner at 0, 0 and 74 x 60 pixels
  function drawGate(g, type, unnamed) {
    var sh = SHAPES[type], in1 = svg("g", { transform: "translate(0 5)" }, g);
    (type === "NOT" ? [25] : [15, 35]).forEach(function (y) { svg("line", { x1: 0, y1: y, x2: sh.inX, y2: y, "class": "lg-line" }, in1); });
    svg("line", { x1: sh.outX, y1: 25, x2: 74, y2: 25, "class": "lg-line" }, in1);
    if (sh.extra) { svg("path", { d: sh.extra, "class": "lg-gate-extra" }, in1); }
    svg("path", { d: sh.body, "class": "lg-gate" }, in1);
    if (sh.bubble) { svg("circle", { cx: sh.bubble, cy: 25, r: 4, "class": "lg-gate" }, in1); }
    if (!unnamed) { svg("text", { x: sh.text, y: 33, "class": "lb-label" }, g, type); }
  }

  /* o: { inputs, outputs, gates, circuit, onChange(saved text) }. Returns the board and what the editor needs from it.
     With "mode" (live, predict or plain) the circuit is fixed: only the switches of a live one can be changed, and onFlip(values) is called. */
  function buildBoard(mount, o) {
    var c = o.circuit, values = {}, undo = [];
    var picked = null;     // { part: id } or { to, pin } (a wire)
    var pending = null;    // the dot tapped first: { id, pin }. pin -1 is the dot on the right
    var drag = null, rubber = null, red = null, big = false, zoomed = 1, autoFit = true, size = 0, square = o.wires === "square", over = null, mode = o.mode || "", fixed = !!mode;
    o.inputs.forEach(function (n) { values[n] = o.at && o.at[n] ? 1 : 0; });
    function seen(id) { return mode === "plain" || (mode === "predict" && find(c, id).type !== "in") ? null : valueOf(c, id, values); }   // what the learner may see

    var root = elx("div", "lb");
    var bar = elx("div", "lb-bar");
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Add a gate");
    o.gates.forEach(function (type) {
      var b = button("lb-add", null, function () { add(type); });
      var s = svg("svg", { viewBox: "0 0 74 60", "aria-hidden": "true" }, b);
      drawGate(s, type, true);   // the name is beside the symbol
      b.appendChild(elx("span", null, type));
      b.setAttribute("aria-label", "Add " + (/^[AOX]/.test(type) ? "an " : "a ") + type + " gate");
      bar.appendChild(b);
    });
    var edit = elx("div", "lb-bar lb-edit");
    var undoBtn = button("quiz-button pdf-secondary", "Undo", goBack), delBtn = button("quiz-button pdf-secondary", "Delete", removePicked);
    edit.appendChild(undoBtn);
    edit.appendChild(delBtn);
    var tip = elx("p", "lb-tip");
    tip.setAttribute("role", "status");
    tip.setAttribute("aria-live", "polite");
    var frame = elx("div", "lb-frame");
    var board = svg("svg", { "class": "lg-board lb-board", role: "group", "aria-label": "Circuit board" }, frame);
    var swipe = elx("p", "lb-swipe", "\u2194 Swipe the board sideways to see all of it.");
    swipe.hidden = true;
    // Zoom, the 1s and 0s, and the reasons, as in the simulator
    var ZOOMS = [0.33, 0.5, 0.67, 0.8, 1, 1.25, 1.5, 2];
    var zoomBox = elx("div", "lb-zoom");
    zoomBox.setAttribute("role", "group");
    zoomBox.setAttribute("aria-label", "Zoom");
    function stepZoom(up) { var l = ZOOMS.filter(function (z) { return up ? z > zoomed + 0.01 : z < zoomed - 0.01; }); if (l.length) { autoFit = false; zoomed = up ? l[0] : l[l.length - 1]; render(); } }
    var outBtn = button("quiz-button pdf-secondary", "\u2212", function () { stepZoom(false); }), zoomText = elx("span", "lg-zoom-level"), inBtn = button("quiz-button pdf-secondary", "+", function () { stepZoom(true); });
    outBtn.setAttribute("aria-label", "Zoom out");
    inBtn.setAttribute("aria-label", "Zoom in");
    zoomText.setAttribute("aria-live", "polite");
    [outBtn, zoomText, inBtn, button("quiz-button pdf-secondary", "Fit", function () {   // all of the circuit in view
      autoFit = true;
      render();
      frame.scrollLeft = 0;
    })].forEach(function (x) { zoomBox.appendChild(x); });
    edit.appendChild(zoomBox);
    // A bigger board has more room below and between the gates
    var sizeBox = elx("div", "lb-zoom lb-size");
    var smallBtn = button("quiz-button pdf-secondary", "Smaller board", function () { size = Math.max(0, size - 1); render(); });
    var bigBtn = button("quiz-button pdf-secondary", "Bigger board", function () { size = Math.min(3, size + 1); render(); });
    sizeBox.appendChild(bigBtn);
    sizeBox.appendChild(smallBtn);
    edit.appendChild(sizeBox);
    var bits = elx("input"), bitsRow = elx("label", "lg-bits");
    bits.type = "checkbox";
    bits.checked = true;
    bits.autocomplete = "off";
    bits.addEventListener("change", function () { render(); });
    bitsRow.appendChild(bits);
    bitsRow.appendChild(DOC.createTextNode(" Show 1s and 0s"));
    var why = elx("details", "nt-working lg-why lb-why"), whyBody = elx("div", "nt-working-body");
    why.appendChild(elx("summary", null, "Click to see why each gate gives 1\u00a0or\u00a00"));
    why.appendChild(whyBody);
    why.addEventListener("toggle", showWhy);
    var pop = elx("div", "lg-tip");
    pop.hidden = true;
    pop.setAttribute("aria-hidden", "true");   // the drop-down gives the same information to screen readers
    if (fixed) { tip.className = "visually-hidden"; }
    var scene = o.scene && window.LogicScenes ? window.LogicScenes.make(o.scene) : null;   // the picture that follows the circuit
    if (scene) { root.appendChild(scene.root); }
    (fixed ? [tip, frame, swipe] : [bar, tip, frame, swipe, edit, bitsRow, why]).concat([pop]).forEach(function (x) { root.appendChild(x); });
    if (fixed && !o.mystery && o.why) { root.appendChild(why); why.hidden = mode !== "live"; }
    if (!o.gates.length) { bar.hidden = true; if (!fixed) { bitsRow.hidden = why.hidden = true; } }
    mount.appendChild(root);

    function say(text, isBad) { tip.textContent = text; tip.classList.toggle("is-bad", !!isBad); }
    function partName(p) { return p.type === "in" ? "switch " + p.id : p.type === "out" ? "lamp " + p.id : gateName(c, p); }
    function dotName(p, pin) { return pin < 0 ? "output" : pinCount(p) === 1 ? "input" : pin ? "bottom input" : "top input"; }
    function startTip() {
      if (fixed) { return; }
      if (!o.gates.length) { say("Tap the dot beside " + o.inputs[0] + ". Then tap the dot beside " + o.outputs[0] + "."); return; }
      var g = gatesOf(c).length;
      say(!g ? "Tap a gate button to add a gate." : c.wires.length ? "Tap a switch to change it." : "Tap a dot, then tap another dot. A wire will join them.");
    }

    /* --- Changes --- */
    function before() { undo.push(write(c)); if (undo.length > 60) { undo.shift(); } red = null; }
    function changed() { if (scene) { scene.win(false); } render(); if (o.onChange) { o.onChange(write(c)); } }
    function goBack() {
      if (!undo.length) { return; }
      c = read(undo.pop(), o.inputs, o.outputs);
      picked = pending = red = null;
      say("Your last change is undone.");
      changed();
    }
    function add(type) {
      if (gatesOf(c).length >= MAX_GATES) { say("The board is full. It holds " + MAX_GATES + " gates.", true); return; }
      before();
      var g = addGate(c, type);
      settle(c);
      picked = { part: g.id };
      pending = null;
      say(type + " gate added. Now tap a dot, then tap another dot to join them.");
      changed();
      show(g.id);
    }
    function removePicked() {
      if (!picked) { return; }
      before();
      if (picked.part) { var p = find(c, picked.part); say(upper(partName(p)) + " is deleted."); removePart(c, picked.part); }
      else { c.wires = c.wires.filter(function (w) { return !(w.to === picked.to && w.pin === picked.pin); }); settle(c); say("The wire is deleted."); }
      picked = pending = null;
      changed();
    }
    function flip(id) { values[id] = 1 - values[id]; red = null; say("Switch " + id + " is now " + values[id] + "." + (fixed ? o.outputs.map(function (n) { return " Lamp " + n + " is " + valueOf(c, n, values) + "."; }).join("") : "")); render(); if (o.onFlip) { o.onFlip(values); } }

    // Two dots, one on the right of a part and one on the left of a part, make a wire
    function joinDots(a, b) {
      var from = a.pin < 0 ? a : b, to = a.pin < 0 ? b : a, old = write(c), wasThere = wireInto(c, to.id, to.pin);
      var why = join(c, from.id, to.id, to.pin);
      pending = null;
      picked = null;
      if (why) { say(why, true); render(); return; }
      undo.push(old);
      red = null;
      var name = upper(partName(find(c, from.id))) + " is joined to " + partName(find(c, to.id)) + ".";
      say(name + (wasThere ? " The old wire is gone." : looseEnd(c) ? "" : " Every part is joined. Tap the switches to test it."));
      changed();
      show(to.id);
    }
    function tapDot(d) {
      if (pending && pending.id === d.id && pending.pin === d.pin) { pending = picked = null; say("Stopped. No wire was added."); render(); return; }
      if (pending && (pending.pin < 0) !== (d.pin < 0)) { joinDots(pending, d); return; }
      pending = d;
      picked = d.pin >= 0 && wireInto(c, d.id, d.pin) ? { to: d.id, pin: d.pin } : null;
      say(d.pin < 0 ? "Now tap a dot on the left of a gate or lamp." : picked ? "Tap a dot on the right of a switch or gate to change this wire. Or tap Delete." : "Now tap a dot on the right of a switch or gate.");
      render();
    }
    // The dot on this part that could finish the wire: nearest to the finger, or the free one
    function dotFor(p, y) {
      if (!pending) { return null; }
      if (pending.pin >= 0) { return p.type === "out" ? null : { id: p.id, pin: -1 }; }
      if (p.type === "in") { return null; }
      if (pinCount(p) === 1) { return { id: p.id, pin: 0 }; }
      var near = y === undefined || y < midY(p) ? 0 : 1;
      return { id: p.id, pin: wireInto(c, p.id, near) && !wireInto(c, p.id, 1 - near) ? 1 - near : near };
    }
    function tapPart(p, y) {
      if (fixed) { if (p.type === "in" && mode === "live") { flip(p.id); } return; }
      var d = dotFor(p, y);
      if (d) { tapDot(d); return; }
      if (p.type === "in") { flip(p.id); return; }
      pending = null;
      picked = isGate(p) ? { part: p.id } : null;
      say(isGate(p) ? upper(partName(p)) + " is selected. Drag it to move it, or tap Delete." : "Lamp " + p.id + " shows the output. Join its dot to a gate.");
      render();
    }

    /* --- Drawing --- */
    var map = null;
    function render() {
      var box = frame.clientWidth || 320, key = DOC.activeElement && board.contains(DOC.activeElement) ? DOC.activeElement.getAttribute("data-key") : null;
      map = layout(c, 0);
      if (autoFit) { zoomed = big ? 1 : Math.max(0.67, Math.min(1, box / map.need)); }   // the whole circuit is in view until the learner zooms
      var zoom = big ? Math.max(1, Math.min(1.6, box / (map.need + 60), (frame.clientHeight - 4) / map.h)) * zoomed : zoomed;
      if (mode === "plain") { zoom = Math.max(0.7, Math.min(1, box / map.need)); }   // a drawing with nothing to tap can shrink a little to fit
      map = layout(c, Math.floor(box * (1 + 0.35 * size) / zoom) - (big ? 1 : 0), size);
      map.zoom = zoom;
      if (fixed) { map.y0 = map.top; map.h = map.low - map.top; } else { map.y0 = 0; map.h += 108 * size; }   // a fixed circuit has no empty rows around it
      board.setAttribute("viewBox", "0 " + map.y0 + " " + map.w + " " + map.h);
      board.style.width = map.w * zoom + "px";
      board.style.height = map.h * zoom + "px";
      swipe.hidden = map.w * zoom <= box + 1;
      zoomText.textContent = Math.round(zoomed * 100) + "%";
      smallBtn.disabled = !size;
      bigBtn.disabled = size >= 3;
      outBtn.disabled = zoomed <= ZOOMS[0];
      inBtn.disabled = zoomed >= ZOOMS[ZOOMS.length - 1];
      while (board.firstChild) { board.removeChild(board.firstChild); }
      board.classList.toggle("lb-from", !!pending && pending.pin < 0);   // the dots that can finish the wire turn blue
      board.classList.toggle("lb-to", !!pending && pending.pin >= 0);

      var lines = svg("g", {}, board);
      map.wires.slice().sort(function (a, b) { return (seen(a.from) || 0) - (seen(b.from) || 0); }).forEach(function (w) {
        var on = seen(w.from) === 1, me = picked && picked.to === w.to && picked.pin === w.pin;
        svg("path", { d: square ? w.d : w.curve, "class": "lg-wire lb-wire" + (on ? " lg-on" : "") + (me ? " lb-picked" : "") }, lines);
        svg("path", { d: square ? w.d : w.curve, "class": "lg-wire-hit", "data-wire": w.to + "|" + w.pin }, lines);
      });
      (square ? map.dots : []).forEach(function (d) { svg("circle", { cx: d.x, cy: d.y, r: 4.5, "class": "lb-join" + (seen(d.from) === 1 ? " lg-on" : "") }, lines); });
      c.parts.forEach(drawPart);
      if (!fixed) { c.parts.forEach(drawDots); }   // on top of every part, so a dot is never covered
      if (bits.checked && (!fixed || mode === "live")) { gatesOf(c).forEach(drawBits); }
      if (o.work && o.work.length) { gatesOf(c).forEach(drawName); }
      rubber = svg("path", { "class": "lb-rubber", d: "" }, board);
      if (scene) { var outs = {}; o.outputs.forEach(function (n) { outs[n] = seen(n); }); scene.set(values, outs); }
      showWhy();
      showPop();
      undoBtn.disabled = !undo.length;
      delBtn.disabled = !picked;
      if (key) { var again = board.querySelector('[data-key="' + key + '"]'); if (again) { again.focus({ preventScroll: true }); } }
    }

    function drawPart(p) {
      var v = seen(p.id), on = v === 1, mine = picked && picked.part === p.id;
      var g = svg("g", { "data-part": p.id, "data-key": p.id, transform: "translate(" + map.x[p.id] + " " + (midY(p) - HALF) + ")", "class": "lg-part lb-part lb-part--" + (isGate(p) ? "gate" : p.type) }, board);
      var word = v === null ? "not known yet" : v;
      if (red === p.id) { svg("rect", { x: -3, y: isGate(p) ? 0 : 5, width: widthOf(p) + 6, height: isGate(p) ? 60 : 50, rx: 6, "class": "lb-red" }, g); }
      if (mode === "plain" && !isGate(p)) {   // as in an exam paper: a letter and a line
        svg("text", { x: p.type === "in" ? 24 : 24, y: 36, "class": "lg-name" }, g, p.id);
        svg("line", p.type === "in" ? { x1: 36, y1: 30, x2: 50, y2: 30, "class": "lg-line" } : { x1: 0, y1: 30, x2: 12, y2: 30, "class": "lg-line" }, g);
        g.setAttribute("aria-label", (p.type === "in" ? "Input " : "Output ") + p.id);
      } else if (p.type === "in") {
        svg("rect", { x: 1, y: 8, width: 42, height: 44, rx: 7, "class": "lg-switch" + (on ? " lg-on" : "") }, g);
        svg("line", { x1: 43, y1: 30, x2: 50, y2: 30, "class": "lg-line" }, g);
        svg("text", { x: 12, y: 36, "class": "lg-name" }, g, p.id);
        svg("text", { x: 30, y: 36, "class": "lg-switch-value" + (on ? " lg-on" : "") }, g, v);
        if (!fixed || mode === "live") { g.setAttribute("tabindex", "0"); }
        g.setAttribute("role", "switch");
        if (mode === "predict") { g.setAttribute("aria-disabled", "true"); }
        g.setAttribute("aria-checked", on ? "true" : "false");
        g.setAttribute("aria-label", "Switch " + p.id + " is " + v);
      } else if (p.type === "out") {
        svg("line", { x1: 0, y1: 30, x2: 5, y2: 30, "class": "lg-line" }, g);
        svg("circle", { cx: 19, cy: 30, r: 14, "class": "lg-lamp" + (on ? " lg-on" : "") }, g);
        svg("text", { x: 19, y: 35, "class": "lg-lamp-value" + (on ? " lg-on" : "") }, g, v === null ? "?" : v);
        svg("text", { x: 41, y: 35, "class": "lg-name" }, g, p.id);
        g.setAttribute("role", "img");
        g.setAttribute("aria-label", "Lamp " + p.id + " is " + word);
      } else {
        svg("rect", { x: 0, y: 0, width: 74, height: 60, rx: 6, "class": mine ? "lg-select-box" : "lb-body" }, g);
        if (o.mystery) {
          svg("line", { x1: 0, y1: 30, x2: 74, y2: 30, "class": "lg-line" }, g);
          svg("rect", { x: 7, y: 6, width: 60, height: 48, rx: 10, "class": "lg-gate" }, g);
          svg("text", { x: 37, y: 40, "class": "lb-mystery" }, g, "?");
          if (pinCount(p) === 2) { [18, 42].forEach(function (y) { svg("line", { x1: 0, y1: y, x2: 7, y2: y, "class": "lg-line" }, g); }); g.querySelector("line").setAttribute("x1", 67); }
        } else { drawGate(g, p.type, o.unnamed); }
        if (fixed) { g.setAttribute("role", "img"); g.setAttribute("aria-label", o.mystery ? "A hidden gate" : o.unnamed ? "A gate with its name hidden" : gateName(c, p)); return; }
        g.setAttribute("tabindex", "0");
        g.setAttribute("role", "button");
        g.setAttribute("aria-label", upper(gateName(c, p)) + ", output " + word + ". Arrow keys move it. Delete removes it.");
      }
    }
    // The 1 or 0 at each input and at the output of a gate. Nothing where a wire is missing
    function drawBits(p) {
      function bit(x, y, v) {
        if (v === null) { return; }
        var b = svg("g", { "class": "lg-bit" + (v ? " lg-on" : ""), "aria-hidden": "true" }, board);
        svg("circle", { cx: x, cy: y, r: 8 }, b);
        svg("text", { x: x, y: y + 4 }, b, v);
      }
      inputsOf(p).forEach(function (i, pin) { bit(map.x[p.id], pinY(p, pin) + (pin ? 14 : -14), i.value); });
      bit(map.x[p.id] + W.gate - 3, midY(p) - 15, valueOf(c, p.id, values));
    }
    function drawName(p) {   // P, Q or R under the output of a gate that has a working column
      var text = expression(treeOf(c, p.id), false), w = o.work.filter(function (x) { return x.text === text; })[0];
      if (w) { svg("text", { x: map.x[p.id] + W.gate, y: midY(p) + 20, "class": "lb-work-name" }, board, w.name); }
    }
    function inputsOf(p) {   // { name, value } for each input. The value is null when it is not known yet
      var l = [];
      for (var k = 0; k < pinCount(p); k++) {
        var w = wireInto(c, p.id, k);
        l.push({ name: w ? expression(treeOf(c, w.from), true) : "", value: w ? valueOf(c, w.from, values) : null });
      }
      return l;
    }

    // One reason for each gate, in the order the signals reach them. Only worked out while the drop-down is open
    function showWhy() {
      if (!why.open) { return; }
      whyBody.textContent = "";
      var gates = gatesOf(c).sort(function (a, b) { return a.col - b.col || a.row - b.row; });
      if (!gates.length) { whyBody.appendChild(elx("p", "nt-note", "Add a gate to see why its output is 1 or 0.")); return; }
      whyBody.appendChild(elx("p", "nt-note", "Tap a switch and this list changes. Tap a gate on the board to highlight it here."));
      var ol = elx("ol", "lg-why-list");
      gates.forEach(function (g) {
        var li = elx("li", picked && picked.part === g.id ? "lg-why-now" : null), ins = inputsOf(g), v = valueOf(c, g.id, values);
        li.appendChild(elx("strong", null, upper(gateName(c, g))));
        if (v === null) { li.appendChild(elx("p", null, "This gate needs a signal at every input. Join its wires first.")); ol.appendChild(li); return; }
        li.appendChild(DOC.createTextNode(" "));
        li.appendChild(elx("strong", "lg-why-value" + (v ? " lg-on" : ""), "Output " + v));
        li.appendChild(elx("p", "nt-note", (ins.length > 1 ? "Inputs: " : "Input: ") + ins.map(function (i) { return i.name + " = " + i.value; }).join(", ")));
        li.appendChild(elx("p", null, reason(g.type, ins[0], ins[1])));
        ol.appendChild(li);
      });
      whyBody.appendChild(ol);
    }

    // The popup when the mouse is over a gate (never for touch)
    function showPop() {
      var g = over && find(c, over), at = g && board.querySelector('[data-part="' + over + '"] .lg-gate'), ins = g && inputsOf(g);
      pop.hidden = !at || !!drag || valueOf(c, over, values) === null;
      if (pop.hidden) { return; }
      pop.textContent = shortReason(g.type, ins[0].value, ins[1] ? ins[1].value : 0);
      var r = at.getBoundingClientRect(), w = pop.offsetWidth, h = pop.offsetHeight, above = r.top - h - 14;
      pop.style.left = Math.max(8, Math.min(DOC.documentElement.clientWidth - w - 8, r.left + r.width / 2 - w / 2)) + "px";
      pop.style.top = (above > 8 ? above : r.bottom + 14) + "px";
    }
    function hidePop() { over = null; pop.hidden = true; }
    board.addEventListener("pointerover", function (e) {
      if (e.pointerType !== "mouse" || drag) { return; }
      var part = e.target.closest("[data-part]"), p = part && find(c, part.getAttribute("data-part"));
      if (p && isGate(p) && !o.mystery && (!fixed || mode === "live")) { over = p.id; showPop(); } else { hidePop(); }
    });
    board.addEventListener("pointerleave", function () { if (!drag) { hidePop(); } });
    frame.addEventListener("scroll", hidePop);
    window.addEventListener("scroll", hidePop, { passive: true });
    DOC.addEventListener("keydown", function (e) { if (e.key === "Escape") { hidePop(); } });

    // A dot is small, but the area that takes a tap is at least 24 pixels wide and high
    function drawDots(p) {
      for (var pin = p.type === "out" ? 0 : -1; pin < pinCount(p); pin++) {
        var x = map.x[p.id] + (pin < 0 ? widthOf(p) : 0), y = pinY(p, pin), two = pinCount(p) === 2 && pin >= 0;
        var gap = Math.min(22, map.gaps[pin < 0 ? p.col : p.col - 1] / 2), inner = p.type === "in" ? 13 : 20;
        var now = pending && pending.id === p.id && pending.pin === pin, w = pin >= 0 && wireInto(c, p.id, pin), joined = pin < 0 ? wiresFrom(c, p.id).length : w;
        var g = svg("g", { "class": "lb-dot " + (pin < 0 ? "lb-dot--out" : "lb-dot--in") + (now ? " is-now" : "") + (joined ? "" : " is-free"), "data-dot": p.id + "|" + pin, "data-key": p.id + "|" + pin,
          tabindex: "0", role: "button", "aria-pressed": now ? "true" : "false",
          "aria-label": upper(partName(p)) + ", " + dotName(p, pin) + ", " + (w ? "joined to " + partName(find(c, w.from)) : joined ? "joined" : "no wire") }, board);
        svg("rect", { x: pin < 0 ? x - inner : x - gap, y: two && pin ? y - 12 : y - 22, width: inner + gap, height: two ? 34 : 44, "class": "lb-hit" }, g);
        svg("circle", { cx: x, cy: y, r: now ? 6 : 4 }, g);
      }
    }

    function show(id) {   // scrolls a wide board so that a part can be seen
      var p = find(c, id), a = map.x[id] * map.zoom - 24, b = (map.x[id] + widthOf(p)) * map.zoom + 24;
      if (a < frame.scrollLeft) { frame.scrollLeft = a; } else if (b > frame.scrollLeft + frame.clientWidth) { frame.scrollLeft = b - frame.clientWidth; }
    }

    /* --- Mouse and touch --- */
    function place(e) { var r = board.getBoundingClientRect(); return { x: (e.clientX - r.left) / map.zoom, y: (e.clientY - r.top) / map.zoom + map.y0 }; }
    function dotOf(t) { var a = t.getAttribute("data-dot").split("|"); return { id: a[0], pin: Number(a[1]) }; }
    function nearest(at, first) {   // the dot under the finger, or close to it, that can finish a wire from "first"
      var best = null, far = 30;
      c.parts.forEach(function (p) {
        for (var pin = first.pin < 0 ? 0 : -1; pin < (first.pin < 0 ? pinCount(p) : 0); pin++) {
          if (pin < 0 && p.type === "out") { continue; }
          var d = Math.hypot(at.x - map.x[p.id] - (pin < 0 ? widthOf(p) : 0), at.y - pinY(p, pin));
          if (d < far) { far = d; best = { id: p.id, pin: pin }; }
        }
        if (!best && at.x > map.x[p.id] && at.x < map.x[p.id] + widthOf(p) && Math.abs(at.y - midY(p)) < HALF) {
          var was = pending;
          pending = first;
          best = dotFor(p, at.y);
          pending = was;
        }
      });
      return best;
    }
    board.addEventListener("pointerdown", function (e) {
      if (e.button > 0 || drag) { return; }
      var dot = e.target.closest("[data-dot]"), part = e.target.closest("[data-part]"), wire = e.target.closest("[data-wire]"), at = place(e);
      drag = { x: at.x, y: at.y, id: e.pointerId, moved: false };
      if (dot) { drag.dot = dotOf(dot); } else if (part) { drag.part = find(c, part.getAttribute("data-part")); } else if (wire) { drag.wire = wire.getAttribute("data-wire").split("|"); } else { drag.empty = true; }
      pop.hidden = true;
      if (dot || part) { board.setPointerCapture(e.pointerId); }   // elsewhere a finger scrolls the page or the board
    });
    // A finger that starts on a dot or a gate drags it. CSS touch-action is not enough inside an SVG: the browser would scroll and cancel the drag.
    board.addEventListener("touchstart", function (e) {
      if (!fixed && e.touches.length === 1 && e.cancelable && e.target.closest("[data-dot], .lb-part--gate")) { e.preventDefault(); }
    }, { passive: false });
    board.addEventListener("pointermove", function (e) {
      if (!drag || drag.id !== e.pointerId) { return; }
      var at = place(e);
      if (!drag.moved && Math.hypot(at.x - drag.x, at.y - drag.y) < 7) { return; }   // a small wobble is still a tap
      if (drag.dot) {
        if (!drag.moved) { drag.moved = true; pending = drag.dot; picked = null; say("Drop the wire on a blue dot."); render(); }
        var p = find(c, drag.dot.id), x = map.x[p.id] + (drag.dot.pin < 0 ? widthOf(p) : 0), y = pinY(p, drag.dot.pin), end = nearest(at, drag.dot), q = end && find(c, end.id);
        var tx = q ? map.x[q.id] + (end.pin < 0 ? widthOf(q) : 0) : at.x, ty = q ? pinY(q, end.pin) : at.y;
        rubber.setAttribute("d", "M" + x + " " + y + (square ? "H" + (x + tx) / 2 + "V" + ty + "H" + tx : "C" + (x + tx) / 2 + " " + y + " " + (x + tx) / 2 + " " + ty + " " + tx + " " + ty));
      } else if (!fixed && drag.part && isGate(drag.part)) {
        if (!drag.moved) { before(); drag.moved = true; pending = null; picked = { part: drag.part.id }; }
        moveTo(drag.part, at);
      }
    });
    function moveTo(g, at) {   // the nearest free place on the grid
      var row = Math.max(0, Math.min(MAX_ROW, Math.round((at.y - TOP) / ROW))), last = map.starts.length - 1, col = g.col, k;
      for (k = 1; k < last; k++) { if (at.x > map.starts[k] - 14 && at.x < map.starts[k] + W.gate + 14) { col = k; } }
      if (at.x > map.starts[last] - 4) { col = last; }   // dropped on the lamp's side: a new column
      if (at.x < map.starts[0] + W.in) { col = 1; }
      var was = g.col + "," + g.row;
      c.wires.forEach(function (w) { if (w.to === g.id) { col = Math.max(col, find(c, w.from).col + 1); } });
      g.col = col;
      var free = freeRow(c, g, row);
      g.row = free < 0 ? g.row : free;
      settle(c);
      if (g.col + "," + g.row !== was) { render(); }
    }
    board.addEventListener("pointerup", function (e) {
      var d = drag;
      if (!d || d.id !== e.pointerId) { return; }
      drag = null;
      var at = place(e);
      if (d.dot && d.moved) {
        var end = nearest(at, d.dot);
        if (end) { pending = null; joinDots(d.dot, end); } else { pending = null; say("No wire was added. Drop it on a dot."); render(); }
      } else if (d.dot) { tapDot(d.dot); }
      else if (d.part && d.moved) { say(upper(partName(d.part)) + " is moved."); changed(); }
      else if (d.part) { tapPart(d.part, at.y); }
      else if (d.wire || d.empty) {
        if (Math.hypot(at.x - d.x, at.y - d.y) > 7) { return; }
        var close = pending && nearest(at, pending);
        if (close) { tapDot(close); return; }
        picked = d.wire ? { to: d.wire[0], pin: Number(d.wire[1]) } : null;
        say(d.wire ? "This wire is selected. Tap Delete to remove it." : pending ? "Stopped. No wire was added." : "");
        pending = null;
        if (d.empty && !tip.textContent) { startTip(); }
        render();
      }
    });
    board.addEventListener("pointercancel", function () {
      if (drag && drag.part && drag.moved) { changed(); }
      if (drag && drag.dot && drag.moved) { pending = null; render(); }
      drag = null;
    });

    /* --- Keyboard: Tab goes from dot to dot; Enter or Space taps; arrows move a gate; Delete removes; Esc stops a wire --- */
    board.addEventListener("keydown", function (e) {
      var key = e.target.getAttribute && e.target.getAttribute("data-key"), a = key ? key.split("|") : null, p = a && find(c, a[0]);
      if (!p || (fixed && e.key !== "Enter" && e.key !== " ")) { return; }
      var isDot = a.length > 1, move = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[e.key];
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        if (isDot) { tapDot({ id: p.id, pin: Number(a[1]) }); } else if (p.type === "in") { flip(p.id); } else { tapPart(p); }
      } else if (e.key === "Escape" && (pending || picked)) {
        e.preventDefault();
        e.stopPropagation();
        pending = picked = null;
        say("Stopped. No wire was added.");
        render();
      } else if (e.key === "Delete" || e.key === "Backspace") {
        e.preventDefault();
        if (isDot && Number(a[1]) >= 0 && wireInto(c, p.id, Number(a[1]))) { picked = { to: p.id, pin: Number(a[1]) }; removePicked(); }
        else if (!isDot && isGate(p)) { picked = { part: p.id }; removePicked(); undoBtn.focus({ preventScroll: true }); }
      } else if (move && !isDot && isGate(p)) {
        e.preventDefault();
        before();
        var col = Math.max(1, p.col + move[0]), row = p.row;
        c.wires.forEach(function (w) { if (w.to === p.id) { col = Math.max(col, find(c, w.from).col + 1); } });
        p.col = col;
        for (var r = row + move[1]; move[1] && r >= 0 && r <= MAX_ROW; r += move[1]) { if (freeRow(c, p, r) === r) { row = r; break; } }
        p.row = freeRow(c, p, row);
        settle(c);
        picked = { part: p.id };
        say(upper(partName(p)) + " is moved.");
        changed();
      }
    });

    var wide = 0;
    function resized() { if (frame.clientWidth !== wide || big) { wide = frame.clientWidth; render(); } }
    if (window.ResizeObserver) { new ResizeObserver(resized).observe(frame); } else { window.addEventListener("resize", resized); }
    render();
    startTip();

    var answer = null;   // the line with the expression of a solved puzzle
    return {
      root: root, say: say, values: function () { return values; },
      setValues: function (v) { o.inputs.forEach(function (n) { values[n] = v[n]; }); render(); if (o.onFlip) { o.onFlip(values); } },
      reveal: function (text) {   // a puzzle is solved: the real gates replace the blank ones, and the expression is written under the board
        o.mystery = false;
        answer = elx("p", "lb-revealed", "The hidden circuit: ");
        answer.appendChild(elx("code", null, o.outputs[0] + " = " + text));
        root.appendChild(answer);
        if (o.why) { root.appendChild(why); why.hidden = false; }
        render();
      },
      conceal: function () {   // the switches no longer solve the puzzle: the gates, the expression and the reasons are hidden again
        o.mystery = true;
        if (answer) { answer.remove(); answer = null; }
        why.open = false;
        why.remove();
        hidePop();
        render();
      },
      setMode: function (m) { mode = m; why.hidden = m !== "live"; render(); },
      circuit: function () { return c; },
      set: function (next) { c = next; undo = []; picked = pending = red = null; render(); startTip(); },
      replace: function (next) { before(); c = next; picked = pending = null; render(); },   // Undo goes back to the learner's own work
      win: function () {   // the circuit is right: show a row where X is 1, so the picture comes to life. Two outputs: the last row with the most lamps on
        if (!scene) { return; }
        var on = function (v) { return o.outputs.filter(function (n) { return valueOf(c, n, v) === 1; }).length; }, rows = rowsOf(o.inputs), most = Math.max.apply(null, rows.map(on));
        rows = rows.filter(function (v) { return most && on(v) === most; });
        var row = rows[o.outputs.length > 1 ? rows.length - 1 : 0];
        if (row) { o.inputs.forEach(function (n) { values[n] = row[n]; }); render(); }
        scene.win(true);
      },
      mark: function (id, row) { red = id || null; picked = pending = null; if (row) { o.inputs.forEach(function (n) { values[n] = row[n]; }); } render(); if (red) { show(red); } },
      full: function (on) { big = on; root.classList.toggle("lb--full", on); render(); }
    };
  }

  /* ---------- 7. Task editor ---------- */

  function resultTable(c, inputs, outputs, order) {   // order: the working columns of the task, in the order P, Q, R
    var wrap = elx("div", "lb-proof");
    outputs.forEach(function (o, k) {
      var p = elx("p", null, k ? "and " : "Your circuit: ");
      p.appendChild(elx("code", null, o + " = " + expression(treeOf(c, o), false)));
      wrap.appendChild(p);
    });
    var middle = gatesOf(c).sort(function (a, b) { return a.col - b.col || a.row - b.row; });
    middle = outputs.length > 1 ? middle.filter(function (g) { return !wiresFrom(c, g.id).some(function (w) { return outputs.indexOf(w.to) >= 0; }); }) : middle.slice(0, -1);   // a gate that goes to a lamp has that lamp's column
    var texts = middle.map(function (g) { return expression(treeOf(c, g.id), false); }), place = function (t) { var k = (order || []).indexOf(t); return k < 0 ? 99 : k; };
    texts = texts.map(function (t, k) { return [t, k]; }).sort(function (a, b) { return place(a[0]) - place(b[0]) || a[1] - b[1]; }).map(function (x) { return x[0]; });
    var work = workList(texts.slice(0, 3), inputs.concat(outputs));   // P, Q and R are enough: the rest is written out, as in X = (P OR Q) OR R
    if (work.length) { wrap.appendChild(workNote(outputs.map(function (o) { return treeOf(c, o); }), work, outputs)); }
    wrap.appendChild(truthTable(inputs, function (v, k, name) {
      var w = work.filter(function (x) { return x.name === name; })[0], x = w ? LE.evaluate(w.tree, v) : valueOf(c, name, v);
      return elx("td", w ? "lb-work" : "tt-out" + (name === outputs[0] ? " tt-first" : "") + (x ? " tt-one" : ""), x);
    }, "Truth table for your circuit", work, outputs).table);
    return wrap;
  }

  /* The task editor used by js/py-course.js. kit: its helpers (el, progress, saveProgress, reveal, revealFinish).
     opts: { code (the learner's work), task: { logic, checks }, taskId, onPass }. */
  function makeEditor(mount, opts, kit) {
    var task = opts.task, L = { inputs: task.logic.inputs, outputs: task.logic.outputs || ["X"], gates: task.logic.gates || ["AND", "OR", "NOT"], answer: task.logic.answer }, places = task.logic.order || L.inputs;
    var box = mount.closest("[data-pc-task]"), beforeReset = null;
    function start() { return task.logic.start ? fromExpression(task.logic.start, places, L.outputs) : newCircuit(places, L.outputs); }
    function keep(text, now) { kit.progress.code[opts.taskId] = text; kit.saveProgress(!now); }
    var saved = opts.code ? read(opts.code, places, L.outputs) : null;
    var bd = buildBoard(mount, { inputs: places, outputs: L.outputs, gates: L.gates, wires: task.logic.wires, scene: task.logic.scene, circuit: saved || start(), onChange: function (text) {
      keep(text);
      undoReset.hidden = true;
      clear();
    } });
    // Desktop: the live picture sits beside the task text, to save height. Narrower screens: it stays above the board.
    var fullBox = null, pic = bd.root.querySelector(".lbs"), step = box && box.closest(".pc-step"), title = step && step.querySelector(".pc-step-title");
    var WIDE = window.matchMedia ? window.matchMedia("(min-width: 1024px)") : null;
    function placePicture() {
      var full = !!fullBox && fullBox.classList.contains("hc-full"), side = !full && WIDE.matches && !!title;
      pic.classList.toggle("lbs--side", side);
      if (side) { step.insertBefore(pic, step.querySelector("[data-pc-task]")); }   // beside the checks and gate buttons, right above the board
      else if (full && WIDE.matches) { bd.root.insertBefore(pic, bd.root.querySelector(".lb-frame").nextSibling); }   // full screen: beside the board
      else { bd.root.insertBefore(pic, bd.root.firstChild); }
    }
    if (pic && WIDE) { placePicture(); if (WIDE.addEventListener) { WIDE.addEventListener("change", placePicture); } }
    function showPicture() {
      var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      pic.scrollIntoView({ behavior: still ? "auto" : "smooth", block: "start" });   // scroll-margin-top in styles.css keeps it clear of the header
    }
    var tools = kit.el("div", "pc-toolbar lb-tools"), submit = button("quiz-button pc-submit", "\u2713 Submit", check);
    submit.setAttribute("data-pc-action", "");
    var fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "\u26f6 Full screen", function () { setFull(!fullBox.classList.contains("hc-full"), true); });
    fullBtn.setAttribute("aria-pressed", "false");
    tools.appendChild(submit);
    tools.appendChild(fullBtn);
    var result = kit.el("div", "pc-result");
    result.hidden = true;
    result.tabIndex = -1;
    var resetRow = kit.el("p", "pc-reset-row");
    var undoReset = button("py-linkbtn", "Undo reset", function () {
      bd.set(read(beforeReset, places, L.outputs));
      keep(beforeReset, true);
      undoReset.hidden = true;
      bd.say("Your circuit is back.");
    });
    undoReset.hidden = true;
    var resetBtn = button("py-linkbtn", "Reset board", function () {
      beforeReset = write(bd.circuit());
      bd.set(start());
      keep("", true);
      clear();
      undoReset.hidden = false;
      bd.say("The board is back to how it started. Tap Undo reset to get your circuit back.");
    });
    resetRow.appendChild(undoReset);
    resetRow.appendChild(resetBtn);
    var after = bd.root.querySelector(".lg-bits");   // Submit stays close to the board
    bd.root.insertBefore(tools, after);
    bd.root.insertBefore(result, after);
    bd.root.appendChild(resetRow);
    var items = box ? box.querySelectorAll("[data-pc-check]") : [];

    function clear() {   // old marks do not belong to a changed circuit
      result.hidden = true;
      items.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); var m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
    }
    function check() {
      clear();
      var results = runChecks(task.checks || [], bd.circuit(), L), bad = results.filter(function (r) { return !r.ok; });
      items.forEach(function (li, k) {
        var r = results[k];
        if (!r) { return; }
        li.classList.add(r.ok ? "is-pass" : "is-fail");
        if (!r.ok) { li.appendChild(kit.el("span", "pc-check-msg", r.message)); }
      });
      var mark = bad.filter(function (r) { return r.id; })[0];
      bd.mark(mark && mark.id, mark && mark.row && mark.row.values);
      result.hidden = false;
      result.className = "pc-result " + (bad.length ? "is-fail" : "is-pass");
      result.textContent = "";
      var p = kit.el("p");
      p.appendChild(kit.el("strong", null, bad.length ? "Not yet. " : "Great work! "));
      p.appendChild(DOC.createTextNode(bad.length ? bad[0].message : "Every row is right."));
      result.appendChild(p);
      if (!bad.length) { result.appendChild(resultTable(bd.circuit(), L.inputs, L.outputs, task.logic.work)); }
      bd.say(bad.length ? "Look at the message under the board." : "Your circuit passed.", !!bad.length);
      if (!bad.length) { bd.win(); catchGlitch(); }
      if (!bad.length && opts.onPass) { opts.onPass(); }
      if (pic && !fullBox.classList.contains("hc-full")) { setTimeout(showPicture, 60); }   // full screen hides the picture
      else if (!bad.length && kit.revealFinish) { kit.revealFinish(bd.root); } else if (kit.reveal) { kit.reveal(result, false); }
    }

    // Glitch, the gremlin who broke this circuit (glitch() in scripts/make_logic_section1.py), is caught when the circuit is fixed
    function catchGlitch() {
      var g = box && box.parentNode.querySelector("[data-lb-glitch]");
      if (!g || g.classList.contains("is-caught")) { return; }
      var pic = g.querySelector("img"), text = g.querySelector("p");
      g.classList.add("is-caught");
      pic.src = pic.src.replace("glitch-loose", "glitch-caught");
      pic.alt = "Glitch in a glass jar, looking surprised.";
      text.innerHTML = "<strong>You caught Glitch!</strong> The circuit works again.";
    }

    // The help ladder in js/py-course.js copies a solution in with these ("Copy it into my editor" and "Undo copy")
    if (box) {
      box.wdPage = {
        get: function () { return write(bd.circuit()); },
        set: function (v) { bd.set(read(v, places, L.outputs) || start()); keep(write(bd.circuit()), true); },
        solve: function () { bd.replace(fromExpression(L.answer, places, L.outputs)); keep(write(bd.circuit()), true); }
      };
    }

    // Full screen, on phones too, as in the simulator
    fullBox = box || bd.root;
    function setFull(on, ask) {
      fullBox.classList.toggle("hc-full", on);
      DOC.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "\u2715 Exit full screen" : "\u26f6 Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      if (pic && WIDE) { placePicture(); }   // before the board is drawn again, so it measures the room that is left
      bd.full(on);
      if (ask && on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (ask && !on && DOC.fullscreenElement) { DOC.exitFullscreen().catch(function () {}); }
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    DOC.addEventListener("fullscreenchange", function () { if (!DOC.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });
    DOC.addEventListener("keydown", function (e) { if (e.key === "Escape" && !DOC.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    if (saved) { bd.say("Your saved circuit is back from last time."); }
    return { focus: function () { bd.root.querySelector(".lb-add").focus(); }, board: bd };
  }

  /* ---------- 8. Circuits in the lessons and notes ---------- */

  function inputsIn(expr) {   // one expression, or a list
    var seen = {};
    [].concat(expr).forEach(function (t) { LE.collect(parse(t)).inputs.forEach(function (n) { seen[n] = 1; }); });
    return Object.keys(seen).sort();
  }
  // What a circuit, a table or a worksheet question asks for: [{ name: "X", tree }], or one for each letter in "outputs"
  function outsOf(o) { return [].concat(o.expr).map(function (t, k) { return { name: (o.outputs || ["X"])[k], tree: parse(t), text: t }; }); }
  function namesOf(outs) { return outs.map(function (x) { return x.name; }); }
  function treesOf(outs) { return outs.map(function (x) { return x.tree; }); }

  // A truth table: inputs, then working columns, then outputs. cell(values, row number, column name) makes each box after the inputs
  function truthTable(inputs, cell, label, work, outputs) {
    var t = elx("table", "lesson-table tt-table lb-table"), head = elx("tr"), th = elx("thead"), tb = elx("tbody"), rows = [];
    var names = (work || []).map(function (w) { return w.name; }), outs = outputs || ["X"];
    t.setAttribute("aria-label", label);
    function heading(n, cls) { var h = elx("th", cls, n); h.scope = "col"; head.appendChild(h); }
    inputs.forEach(function (n) { heading(n, "tt-in"); });
    names.forEach(function (n) { heading(n, "lb-work"); });
    outs.forEach(function (n, k) { heading(n, "tt-out" + (k ? "" : " tt-first")); });
    th.appendChild(head);
    rowsOf(inputs).forEach(function (v, k) {
      var tr = elx("tr");
      inputs.forEach(function (n) { tr.appendChild(elx("td", "tt-in", v[n])); });
      names.concat(outs).forEach(function (n) { tr.appendChild(cell(v, k, n)); });
      tb.appendChild(tr);
      rows.push({ tr: tr, values: v });
    });
    t.appendChild(th);
    t.appendChild(tb);
    return { table: t, rows: rows };
  }
  function valueIn(outs, work, v, name) {   // the right value for column P, Q, R or an output
    return LE.evaluate(work.concat(outs).filter(function (x) { return x.name === name; })[0].tree, v);
  }
  function cellClass(outs, name) { var k = namesOf(outs).indexOf(name); return k < 0 ? "lb-work" : "tt-out" + (k ? "" : " tt-first"); }
  function outCell(outs, work) {
    return function (v, k, name) { var x = valueIn(outs, work, v, name), cls = cellClass(outs, name); return elx("td", cls + (x && cls !== "lb-work" ? " tt-one" : ""), x); };
  }
  function workNote(trees, work, outputs) {   // what each letter stands for
    var p = elx("p", "lb-work-note");
    workLines(trees, work, outputs).forEach(function (t) { p.appendChild(elx("code", null, t)); p.appendChild(DOC.createTextNode(" ")); });
    return p;
  }
  // The boxes to fill in, one for each row and column. Adds { b, want } to cells
  function askCell(outs, work, inputs, cells, onChange, given) {
    return function (v, k, name) {
      var x = valueIn(outs, work, v, name), td = elx("td", cellClass(outs, name));
      if (given && given(k, name)) { td.textContent = x; return td; }
      var b = bitBox(inputs.map(function (n) { return n + " = " + v[n]; }).join(", ") + ". " + name + " is ", onChange);
      cells.push({ b: b, want: String(x) });
      td.appendChild(b);
      return td;
    };
  }

  function initCircuit(box) {
    var o = JSON.parse(box.getAttribute("data-lb-circuit")), outs = outsOf(o), tree = outs[0].tree, names = namesOf(outs), inputs = inputsIn(o.expr), mode = o.mode || "live", tt = null, bd = null, work = workList(o.work, inputs.concat(names));
    box.textContent = "";
    box.classList.add("is-ready");
    var shown = false, solved = false;   // solved: the question is right, so the gates stay on show
    function showGates() { if (!shown) { shown = true; bd.reveal(expression(tree, false)); } }
    function hideGates() { if (shown && !solved) { shown = false; bd.conceal(); } }
    function mark(v) {   // the row that matches the switches
      if (tt) { tt.rows.forEach(function (r) { var on = mode === "live" && inputs.every(function (n) { return r.values[n] === v[n]; }); r.tr.classList.toggle("lg-now", on); if (on) { r.tr.setAttribute("aria-current", "true"); } else { r.tr.removeAttribute("aria-current"); } }); }
    }
    if (mode !== "table") {
      bd = buildBoard(box, { inputs: o.order || inputs, outputs: names, gates: [], wires: o.wires || (mode === "plain" ? "square" : ""), circuit: fromExpression(o.expr, o.order || inputs, names), mode: mode, at: o.at,
        unnamed: o.unnamed, mystery: o.mystery, scene: o.scene, work: work, why: gatesIn(tree) > 0 && mode !== "plain", onFlip: function (v) {
          mark(v);
          if (o.opens) { if (LE.evaluate(tree, v) === 1) { showGates(); } else { hideGates(); } }
        } });
    }
    if (o.table || mode === "table") {
      tt = truthTable(inputs, outCell(outs, work), "Truth table" + (o.unnamed || o.mystery || mode === "table" ? "" : " for " + (outs.length > 1 ? outs.map(function (x) { return x.name + " = " + expression(x.tree, false); }).join(" and ") : expression(tree, false))), work, names);
      var side = elx("div", "lb-side");
      if (work.length || (outs.length > 1 && mode !== "table")) { side.appendChild(workNote(treesOf(outs), work, names)); }
      side.appendChild(tt.table);
      box.appendChild(side);
      if (bd) { box.classList.add("has-table"); }
      if (bd && mode === "live") { tt.rows.forEach(function (r) { r.tr.addEventListener("click", function () { bd.setValues(r.values); }); }); }
    }
    if (bd) { mark(bd.values()); }
    var step = box.closest("[data-pc-step]");
    if ((mode === "predict" || o.mystery) && step) {   // the question is right: now the learner can switch on, or see the hidden gates
      new MutationObserver(function (m, me) {
        if (!step.classList.contains("is-right")) { return; }
        me.disconnect();
        if (o.mystery) { solved = true; showGates(); return; }
        mode = "live";
        bd.setMode("live");
        mark(bd.values());
        box.classList.add("is-open");
      }).observe(step, { attributes: true, attributeFilter: ["class"] });
    }
  }
  function gatesIn(tree) { return LE.collect(tree).parts.length; }

  /* ---------- 9. The truth table to fill in, and practice on notes pages ---------- */

  // A box to tap: empty, 0, 1, empty. The keys 0 and 1 work too. label: what the box is about
  function bitBox(label, onChange) {
    var b = button("lb-cell", "", function () { set(b.textContent === "" ? "0" : b.textContent === "0" ? "1" : ""); });
    function set(v) { b.textContent = v; b.classList.remove("is-wrong", "is-right"); name(); if (onChange) { onChange(); } }
    function name() { b.setAttribute("aria-label", label + (b.textContent || "empty") + ". Press to change."); }
    b.addEventListener("keydown", function (e) { if (e.key === "0" || e.key === "1") { e.preventDefault(); set(e.key); } });
    name();
    b.setBit = function (v) { b.textContent = v; name(); };
    return b;
  }

  // The truth table. kit: el and reveal (js/py-course.js). feedback: the step's feedback box
  function fillTable(box, feedback, onPass, kit) {
    var o = JSON.parse(box.getAttribute("data-lb-table")), outs = outsOf(o), names = namesOf(outs), inputs = inputsIn(o.expr), cells = [], tries = 0, work = workList(o.work, inputs.concat(names));
    function workGiven(name) { return names.indexOf(name) < 0 && (Array.isArray(o.workGiven) ? o.workGiven.indexOf(name) >= 0 : !!o.workGiven); }   // P can be given when Q is not
    box.textContent = "";
    var tt = truthTable(inputs, askCell(outs, work, inputs, cells, function () { if (!check.hidden) { feedback.hidden = true; } }, function (k, name) {
      return k < (o.given || 0) || workGiven(name);
    }), "Truth table to fill in", work, names);
    var asked = work.map(function (w) { return w.name; }).concat(names).filter(function (n) { return !workGiven(n); });
    if (work.length || names.length > 1) { box.appendChild(workNote(treesOf(outs), work, names)); }
    box.appendChild(elx("p", "lb-table-how", (asked.length > 1 ? "Fill in column " + asked[0] + " first. " : "") + "Tap a box" + (asked.length > 1 ? "" : " in column " + asked[0]) + ". It changes from empty to 0, then to 1."));
    box.appendChild(tt.table);
    var row = elx("p", "quiz-buttons"), check = button("quiz-button", "Check", go), showBtn = button("quiz-button pdf-secondary", "Show the answers", function () {
      cells.forEach(function (c) { c.b.setBit(c.want); });
      done("<strong>Here are the answers.</strong> Compare them with yours, row by row.");
    });
    check.setAttribute("data-pc-action", "");
    showBtn.hidden = true;
    row.appendChild(check);
    row.appendChild(showBtn);
    box.appendChild(row);
    var verdict = feedback.querySelector("[data-pc-verdict]"), explain = verdict.nextElementSibling;
    function done(text) {
      cells.forEach(function (c) { c.b.disabled = true; c.b.classList.remove("is-wrong"); c.b.classList.add("is-right"); });
      check.hidden = showBtn.hidden = true;
      feedback.hidden = false;
      feedback.className = "pc-feedback is-right";
      verdict.innerHTML = text;
      if (explain) { explain.hidden = false; }
      if (kit.reveal) { kit.reveal(feedback); }
      if (onPass) { onPass(); }
    }
    function go() {
      var wrong = cells.filter(function (c) { var bad = c.b.textContent !== c.want; c.b.classList.toggle("is-wrong", bad); return bad; });
      if (!wrong.length) { done("<strong>Correct!</strong> Every row is right."); return; }
      tries++;
      feedback.hidden = false;
      feedback.className = "pc-feedback is-wrong";
      verdict.innerHTML = "<strong>Not quite.</strong> " + (wrong.length === 1 ? "One box is wrong. It has a red edge and a cross." : wrong.length + " boxes are wrong. They have a red edge and a cross.") + " Read the rule again, then fix " + (wrong.length === 1 ? "it." : "them.") +
        (tries > 1 ? " Still stuck? Tap <strong>Show the answers</strong>." : "");
      if (explain) { explain.hidden = true; }
      showBtn.hidden = tries < 2;
      if (kit.reveal) { kit.reveal(feedback); }
    }
  }
  /* The expression to write. */

  // What is wrong with an expression, as { message, row }, or null when it gives the right output in every row. "X =" can be written or left out
  // given: it must match the circuit too, gate by gate. output: the letter of the lamp, when it is not X
  function expressionProblem(text, want, gates, given, output) {
    var ins = inputsIn(want), t, used, seen = {}, odd = null, wrong = null, words = list(gates), body, named, out = output || "X";
    try { named = LE.splitName(text); body = named.expression; } catch (e) { return { message: e.text }; }
    if (output && text.indexOf("=") >= 0 && named.name !== out) { return { message: "This expression is for lamp " + out + ". Start with " + out + " =, or write only the part after it." }; }
    if (!body.trim()) { return { message: "Write the expression first. Type it, or tap the tiles." }; }
    (body.match(/[A-Za-z]{2,}/g) || []).forEach(function (w) { if (!odd && gates.indexOf(w.toUpperCase()) < 0) { odd = w; } });
    if (odd) { return { message: "\u201c" + odd + "\u201d is not one of the gates here. Use " + words + ", with a space on each side." }; }
    odd = (/[^A-Za-z()\s!~\u00ac&.*\u2227\u00b7|+\u2228^\u2295]/.exec(body) || [])[0];
    if (odd) { return { message: "\u201c" + odd + "\u201d does not belong here. Use letters, brackets and " + words + "." }; }
    var open = (body.match(/\(/g) || []).length, shut = (body.match(/\)/g) || []).length;
    if (open !== shut) { return { message: "The brackets do not match. You have " + open + " of ( and " + shut + " of )." }; }
    try { t = parse(body); } catch (e) { return { message: e.text || "Part of the expression is missing. Read it again from left to right." }; }
    used = LE.collect(t);
    used.inputs.forEach(function (i) { seen[i] = 1; if (!odd && ins.indexOf(i) < 0) { odd = i; } });
    if (odd) { return { message: "There is no input " + odd + " here. Use " + list(ins) + "." }; }
    used.parts.forEach(function (p) { if (!odd && gates.indexOf(p.node.op) < 0) { odd = p.node.op; } });
    if (odd) { return { message: "Use only " + words + " here." }; }
    var missing = ins.filter(function (i) { return !seen[i]; });
    if (missing.length) { return { message: "Input " + list(missing) + (missing.length > 1 ? " are" : " is") + " not in your expression yet." }; }
    rowsOf(ins).forEach(function (v) {
      var a = LE.evaluate(parse(want), v), b = LE.evaluate(t, v);
      if (!wrong && a !== b) { wrong = { row: v, message: "When " + list(ins.map(function (i) { return i + " = " + v[i]; })) + ", " + out + " should be " + a + ". Yours gives " + b + "." }; }
    });
    if (!wrong && given && !sameShape(t, parse(want))) { return { message: "Your output is right in every row, but your expression does not match this circuit. Check the name of each gate, and the letters that go into it." }; }
    return wrong;
  }

  // The box to type in. output: the letter in front of it, X if left out. Returns { row, input }
  function expressionBox(id, onChange, output) {
    var row = elx("p", "lb-sum"), label = elx("label", null, (output || "X") + " = "), input = elx("input", "lb-expr");
    label.htmlFor = input.id = id;
    input.type = "text";
    input.maxLength = 60;
    input.autocomplete = "off";
    input.spellcheck = false;
    input.setAttribute("autocapitalize", "characters");
    input.setAttribute("aria-label", (output || "X") + " equals. Write the expression");
    row.appendChild(label);
    row.appendChild(input);
    input.addEventListener("input", onChange);
    return { row: row, input: input };
  }

  function fillWrite(box, feedback, onPass, kit, id) {
    var o = JSON.parse(box.getAttribute("data-lb-write")), gates = o.gates || ["AND", "OR", "NOT"], tries = 0, out = o.output || "X";
    var answer = expression(parse(o.expr), false), said = elx("p", "visually-hidden");
    box.textContent = "";
    box.classList.add("is-ready");
    box.appendChild(elx("p", "lb-table-how", "Tap the tiles in order, or type in the box."));
    var line = expressionBox(id, changed, out), input = line.input;
    box.appendChild(line.row);
    said.setAttribute("role", "status");
    box.appendChild(said);
    function changed() { if (!check.hidden) { feedback.hidden = true; input.classList.remove("is-wrong"); } }
    function put(before, after) {   // the cursor stays where the tile went in, so a learner can work in the middle too
      input.value = before + after;
      input.setSelectionRange(before.length, before.length);
      said.textContent = out + " = " + (input.value || "empty");
      changed();
    }
    var tiles = elx("ul", "pc-tiles lb-tiles");
    function tile(text, label, act, cls) {
      var li = elx("li"), b = button("pc-tile" + (cls ? " " + cls : ""), text, act);
      if (label) { b.setAttribute("aria-label", label); }
      li.appendChild(b);
      tiles.appendChild(li);
    }
    function add(text) {
      return function () {
        var at = input.selectionStart === null ? input.value.length : input.selectionStart, a = input.value.slice(0, at).trimEnd(), b = input.value.slice(input.selectionEnd || at).trimStart();
        var lead = !a || /\($/.test(a) || text === ")" ? "" : " ", tail = !b || /^\)/.test(b) || text === "(" ? "" : " ";
        if ((a + lead + text + tail + b).length <= input.maxLength) { put(a + lead + text, tail + b); }
      };
    }
    inputsIn(o.expr).forEach(function (n) { tile(n, "Input " + n, add(n)); });
    gates.forEach(function (n) { tile(n, "", add(n)); });
    tile("(", "Open bracket", add("("));
    tile(")", "Close bracket", add(")"));
    tile("\u232b Delete", "Delete the last part", function () {
      var at = input.selectionStart === null ? input.value.length : input.selectionStart;
      put(input.value.slice(0, at).replace(/\s*([A-Za-z]+|\S)\s*$/, ""), input.value.slice(at));
    }, "lb-tile-edit");
    tile("Clear", "", function () { put("", ""); }, "lb-tile-edit");
    box.appendChild(tiles);
    var row = elx("p", "quiz-buttons"), check = button("quiz-button", "Check", go), showBtn = button("quiz-button pdf-secondary", "Show the answer", function () {
      input.value = answer;
      done("<strong>Here is one right answer.</strong> Compare it with yours.");
    });
    check.setAttribute("data-pc-action", "");
    showBtn.hidden = true;
    row.appendChild(check);
    row.appendChild(showBtn);
    box.appendChild(row);
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); if (!check.hidden) { go(); } } });
    var verdict = feedback.querySelector("[data-pc-verdict]"), explain = verdict.nextElementSibling;
    function done(text) {
      input.readOnly = true;
      input.classList.remove("is-wrong");
      input.classList.add("is-right");
      tiles.hidden = check.hidden = showBtn.hidden = true;
      feedback.hidden = false;
      feedback.className = "pc-feedback is-right";
      verdict.innerHTML = text;
      if (explain) { explain.hidden = false; }
      if (kit.reveal) { kit.reveal(feedback); }
      if (onPass) { onPass(); }
    }
    function go() {
      var bad = expressionProblem(input.value, o.expr, gates, o.given, o.output);
      if (!bad) {   // the letters are checked by now, so the text is safe to show
        var clear = expression(parse(LE.splitName(input.value).expression), false), same = clear === answer, tidy = clear === LE.splitName(input.value).expression.toUpperCase().replace(/\s+/g, " ").trim();
        done("<strong>Correct!</strong> " + (o.given ? "It matches the circuit, gate by gate." : "It gives the right output in every row.") + (tidy ? "" : " With all its brackets, yours is <strong>" + out + " = " + clear + "</strong>.") +
          (same ? "" : " Another right answer is <strong>" + out + " = " + answer + "</strong>."));
        return;
      }
      tries++;
      input.classList.add("is-wrong");
      feedback.hidden = false;
      feedback.className = "pc-feedback is-wrong";
      verdict.textContent = "";
      verdict.appendChild(elx("strong", null, "Not quite."));
      verdict.appendChild(DOC.createTextNode(" " + bad.message + (tries > 1 ? " Still stuck? Tap Show the answer." : "")));
      if (explain) { explain.hidden = true; }
      showBtn.hidden = tries < 2;
      if (kit.reveal) { kit.reveal(feedback); }
    }
  }
  function initWrite(step, onPass, kit) { fillWrite(step.querySelector("[data-lb-write]"), step.querySelector("[data-pc-feedback]"), onPass, kit, step.id + "-x"); }
  function initTable(step, onPass, kit) { fillTable(step.querySelector("[data-lb-table]"), step.querySelector("[data-pc-feedback]"), onPass, kit); }

  /* ---------- 10. The worksheet ---------- */

  // Every question is an item: { box, get() and set(value) for saved answers, right(): true or false, empty(): true or false, show(): put the answer in }
  function initWorksheet(box) {
    var q = JSON.parse(box.getAttribute("data-lb-sheet")), KEY = box.getAttribute("data-key"), items = [], saved = null, ready = false, n = 0;
    try { saved = JSON.parse(localStorage.getItem(KEY)); } catch (e) { /* private browsing */ }
    box.textContent = "";
    function keep() { if (ready) { try { localStorage.setItem(KEY, JSON.stringify(items.map(function (i) { return i.get(); }))); } catch (e) { /* the answers last until the page closes */ } } }
    function changed(item) { return function () { item.box.classList.remove("is-right", "is-wrong"); item.note.textContent = ""; result.hidden = true; keep(); }; }
    function part(title, cls) {
      box.appendChild(elx("h3", "section-divider", ++n + ". " + title));
      var p = elx("div", "lb-q-list" + (cls ? " " + cls : ""));
      box.appendChild(p);
      return p;
    }
    function add(list, letter) {   // one question, with room for its tick or cross
      var item = { box: elx("div", "lb-q"), note: elx("p", "lb-q-note") };
      item.box.setAttribute("role", "group");
      item.box.id = "q" + n + letter;
      item.name = "question " + n + letter;
      item.box.setAttribute("aria-label", "Question " + n + letter);
      if (letter) { item.box.appendChild(elx("span", "lb-q-letter", letter)); }
      item.body = elx("div", "lb-q-body");
      item.box.appendChild(item.body);
      item.body.appendChild(item.note);
      item.put = function (e) { item.body.insertBefore(e, item.note); return e; };
      item.empty = function () { return !item.get(); };
      list.appendChild(item.box);
      items.push(item);
      return item;
    }
    function choices(item, options, right, long) {   // tap one answer. right: its text
      var set = item.put(elx("div", long ? "lb-pick lb-pick--long" : "lb-pick")), inputs = options.map(function (t) {
        var l = elx("label"), i = elx("input");
        i.type = "radio";
        i.name = item.box.id;
        i.value = t;
        i.addEventListener("change", changed(item));
        l.appendChild(i);
        l.appendChild(elx("span", null, t));
        set.appendChild(l);
        return i;
      });
      item.get = function () { return (inputs.filter(function (i) { return i.checked; })[0] || { value: "" }).value; };
      item.set = function (v) { inputs.forEach(function (i) { i.checked = i.value === v; }); };
      item.right = function () { return item.get() === right; };
      item.show = function () { item.set(right); };
    }
    var ABC = "abcdef", kinds = q.gates || ["AND", "OR", "NOT"];   // "gates": the gates of this course (Advanced has all six)

    var list;
    if (q.names) { list = part("Name each gate", "lb-q-list--symbols"); }
    (q.names || []).forEach(function (gate, k) {
      var item = add(list, ABC[k]), c = item.put(elx("div", "lb-live"));
      c.setAttribute("data-lb-circuit", JSON.stringify({ expr: gate === "NOT" ? "NOT A" : "A " + gate + " B", mode: "plain", unnamed: true }));
      choices(item, kinds, gate);
    });

    if (q.match) { list = part("Which expression matches the circuit?", "lb-q-list--wide"); }
    (q.match || []).forEach(function (m, k) {   // [right expression, two wrong ones]; shown in A to Z order
      var item = add(list, ABC[k]), c = item.put(elx("div", "lb-live"));
      c.setAttribute("data-lb-circuit", JSON.stringify({ expr: m[0], mode: "plain" }));
      choices(item, m.slice().sort(), m[0], true);
    });

    if (q.write) { list = part("Write the expression for each circuit", "lb-q-list--wide" + (q.write.some(function (e) { return e.length > 24; }) ? " lb-q-list--seven" : "")); }   // four gates need a wider box
    (q.write || []).forEach(function (expr, k) {
      var item = add(list, ABC[k]), c = item.put(elx("div", "lb-live")), line = expressionBox(item.box.id + "-x", changed(item));
      c.setAttribute("data-lb-circuit", JSON.stringify({ expr: expr, mode: "plain" }));
      item.put(line.row);
      item.get = function () { return line.input.value; };
      item.set = function (v) { line.input.value = v; };
      item.right = function () { return !expressionProblem(line.input.value, expr, kinds); };
      item.show = function () { line.input.value = expr; };
    });

    list = part("Work out the output", q.outputs[0][0].length > 16 ? "lb-q-list--wide" : "lb-q-list--three");   // long sums need wider boxes
    q.outputs.forEach(function (o, k) {
      var item = add(list, ABC[k]), p = item.put(elx("p", "lb-sum", o[0] + " = ")), b = bitBox(o[0] + " is ", changed(item));
      p.appendChild(b);
      item.get = function () { return b.textContent; };
      item.set = b.setBit;
      item.right = function () { return b.textContent === String(o[1]); };
      item.show = function () { b.setBit(String(o[1])); };
    });

    var working = Math.max.apply(null, q.tables.map(function (t) { return (t.work || []).length; }));   // a table is an expression, or { expr, work } with working columns. "outputs": ["C", "S"] with a list of expressions
    list = part(q.tables.some(function (t) { return t.outputs; }) ? "Fill in the empty columns" : working > 2 ? "Fill in the working columns and column X" : working > 1 ? "Fill in columns P, Q and X" : working ? "Fill in columns P and X" : "Fill in column X", working > 1 ? "lb-q-list--wide lb-q-list--six" + (working > 2 ? " lb-q-list--seven" : "") : working ? "lb-q-list--wide" : "lb-q-list--tables");
    q.tables.forEach(function (t, k) {
      var outs = outsOf(t.expr ? t : { expr: t }), names = namesOf(outs), item = add(list, ABC[k]), ins = inputsIn(t.expr || t), cells = [], work = workList(t.work, ins.concat(names));
      var titles = outs.map(function (x) { return x.name + " = " + x.text; });
      titles.forEach(function (x) { item.put(elx("p", "lb-sum", x)); });
      var wrap = item.put(elx("div", "lb-fill"));
      if (work.length) { wrap.appendChild(workNote(treesOf(outs), work, names)); }
      wrap.appendChild(truthTable(ins, askCell(outs, work, ins, cells, changed(item)), "Truth table for " + titles.join(" and "), work, names).table);
      item.get = function () { return cells.map(function (c) { return c.b.textContent || "-"; }).join(""); };
      item.set = function (v) { cells.forEach(function (c, i) { c.b.setBit(/[01]/.test(String(v)[i]) ? String(v)[i] : ""); }); };
      item.empty = function () { return /^-+$/.test(item.get()); };
      item.right = function () { return cells.filter(function (c) { var good = c.b.textContent === c.want; c.b.classList.toggle("is-wrong", !good); c.b.classList.toggle("is-right", good); return !good; }).length === 0; };
      item.show = function () { cells.forEach(function (c) { c.b.setBit(c.want); }); };
    });

    list = part("Finish the sentences");
    q.words.forEach(function (w, k) {
      var item = add(list, ABC[k]), p = item.put(elx("p", "lb-sum", w[0] + " ")), s = elx("select", "lb-select");
      s.setAttribute("aria-label", "Choose the missing word");
      [""].concat(w[2].slice().sort()).forEach(function (t) { var o = elx("option", null, t || "Choose"); o.value = t; s.appendChild(o); });
      s.addEventListener("change", changed(item));
      p.appendChild(s);
      p.appendChild(DOC.createTextNode((/^\w/.test(w[1]) ? " " : "") + w[1]));
      item.get = function () { return s.value; };
      item.set = function (v) { s.value = w[2].indexOf(v) >= 0 ? v : ""; };
      item.right = function () { return s.value === w[2][0]; };
      item.show = function () { s.value = w[2][0]; };
    });

    list = part("Read the story. Write the expression and build the circuit");
    q.stories.forEach(function (s, k) {
      var ins = inputsIn(s[2]), item = add(list, ABC[k]), id = item.box.id + "-x", means = elx("ul");
      item.put(elx("p", "lb-story", s[0]));
      s[1].forEach(function (m) { means.appendChild(elx("li", null, m)); });
      item.put(means);
      var line = expressionBox(id, changed(item)), input = line.input;
      item.put(line.row);
      item.name += ", the expression";
      item.get = function () { return input.value; };
      item.set = function (v) { input.value = v; };
      item.right = function () { return !expressionProblem(input.value, s[2], kinds); };
      item.show = function () { input.value = s[2]; };
      var two = add(list, "");
      two.box.id = item.box.id + "-circuit";
      two.name = "question " + n + ABC[k] + ", the circuit";
      two.box.setAttribute("aria-label", "Question " + n + ABC[k] + ", the circuit");
      two.box.classList.add("lb-q--more");
      var bd = buildBoard(two.put(elx("div")), { inputs: ins, outputs: ["X"], gates: kinds, circuit: newCircuit(ins, ["X"]), onChange: changed(two) });
      two.get = function () { var t = write(bd.circuit()); return t === write(newCircuit(ins, ["X"])) ? "" : t; };
      two.set = function (v) { bd.set((v && read(v, ins, ["X"])) || newCircuit(ins, ["X"])); };
      two.right = function () { return !looseEnd(bd.circuit()) && !wrongRow(bd.circuit(), s[2], ins, ["X"]); };
      two.show = function () { bd.set(fromExpression(s[2], ins, ["X"])); };
    });

    list = part("Find the mistake");
    var last = add(list, "");
    last.put(elx("p", "lb-story", q.mistake.text));
    choices(last, [1, 0, 2, 3].map(function (k) { return q.mistake.options[k]; }), q.mistake.options[0], true);

    // Check, show the answers, start again
    var bar = elx("p", "quiz-buttons lb-sheet-bar"), result = elx("div", "pc-result");
    result.hidden = true;
    result.setAttribute("role", "status");
    var showBtn = button("quiz-button pdf-secondary", "Show the answers", function () { items.forEach(function (i) { i.show(); i.right(); mark(i, true, "Answer"); }); keep(); say("The answers are filled in. Compare them with your own work.", true); showBtn.hidden = true; });
    var again = button("quiz-button pdf-secondary", "Start again", function () {
      items.forEach(function (i) { i.set(""); i.box.classList.remove("is-right", "is-wrong"); i.note.textContent = ""; });
      box.querySelectorAll(".lb-cell").forEach(function (b) { b.classList.remove("is-right", "is-wrong"); });
      result.hidden = showBtn.hidden = true;
      keep();
      box.scrollIntoView({ block: "start", behavior: SMOOTH });
    });
    showBtn.hidden = true;
    [button("quiz-button", "Check my answers", check), showBtn, again].forEach(function (b) { bar.appendChild(b); });
    box.appendChild(bar);
    box.appendChild(result);
    var SMOOTH = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
    function mark(i, good, word) { i.box.classList.toggle("is-right", good); i.box.classList.toggle("is-wrong", !good); i.note.textContent = (good ? "\u2713 " : "\u2717 ") + word; }
    function say(text, good, first) {
      result.hidden = false;
      result.className = "pc-result " + (good ? "is-pass" : "is-fail");
      result.textContent = "";
      var p = elx("p", null, text + " ");
      if (first) {
        var a = elx("a", null, "Go to " + first.name);
        a.href = "#" + first.box.id;
        a.addEventListener("click", function (e) { e.preventDefault(); first.box.scrollIntoView({ block: "center", behavior: SMOOTH }); });
        p.appendChild(a);
      }
      result.appendChild(p);
      result.scrollIntoView({ block: "nearest", behavior: SMOOTH });
    }
    function check() {
      var bad = items.filter(function (i) { var good = i.right(); mark(i, good, good ? "Right" : i.empty() ? "Not answered yet" : "Not quite. Try again."); return !good; });
      var score = items.length - bad.length;
      showBtn.hidden = !bad.length;
      say("You got " + score + " out of " + items.length + "." + (bad.length ? " Fix the ones with a cross, then check again." : " Every answer is right. Well done!"), !bad.length, bad[0]);
    }
    if (Array.isArray(saved) && saved.length === items.length) { items.forEach(function (i, k) { i.set(typeof saved[k] === "string" ? saved[k] : ""); }); }
    ready = true;
  }

  function initPage() {
    DOC.querySelectorAll("[data-lb-sheet]").forEach(initWorksheet);   // first, because it adds circuits of its own
    // Wide screens: a teaching screen's picture goes under its title, so the text can run beside it. Narrower screens keep it below the text.
    if (window.matchMedia) {
      var WIDE_FIG = window.matchMedia("(min-width: 1200px)"), figs = [];
      DOC.querySelectorAll(".pc-step--learn > .pc-figure").forEach(function (f) { figs.push({ fig: f, step: f.parentNode, next: f.nextSibling }); });
      var placeFigures = function () {
        figs.forEach(function (o) {
          var title = o.step.querySelector(".pc-step-title");
          if (!title) { return; }
          o.step.classList.toggle("pc-step--side", WIDE_FIG.matches);
          o.step.insertBefore(o.fig, WIDE_FIG.matches ? title.nextSibling : o.next);
        });
      };
      placeFigures();
      if (WIDE_FIG.addEventListener) { WIDE_FIG.addEventListener("change", placeFigures); }
    }
    DOC.querySelectorAll("[data-lb-circuit]").forEach(initCircuit);
    var kit = { el: elx, progress: { code: {} }, saveProgress: function () {}, reveal: function (e) { e.scrollIntoView({ block: "nearest" }); } };   // notes pages: nothing is saved
    DOC.querySelectorAll("[data-lb-practice]").forEach(function (box, k) {
      makeEditor(box, { task: JSON.parse(box.getAttribute("data-lb-practice")), taskId: "notes-" + k }, kit);
    });
    DOC.querySelectorAll("[data-pc-notes] [data-lb-table]").forEach(function (box) { fillTable(box, box.parentNode.querySelector("[data-pc-feedback]"), null, kit); });
    DOC.querySelectorAll("[data-pc-notes] [data-lb-write]").forEach(function (box, k) { fillWrite(box, box.parentNode.querySelector("[data-pc-feedback]"), null, kit, "notes-write-" + k); });
  }

  // The certificate on the last lesson ("certificate": true in the section file): type a name, then print only the certificate.
  // Same markup and print rules as the Logo and HTML courses (generate.py pc_certificate, css .lc-cert and body.lc-print-cert).
  function initCertificate() {
    var box = DOC.querySelector("[data-lc-cert-box]");
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]"), name = box.querySelector("[data-lc-cert-name]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    function cleanUp() {
      DOC.body.classList.remove("lc-print-cert");
      var old = DOC.querySelector(".lc-print-copy");
      if (old) { old.remove(); }
    }
    box.querySelector("[data-lc-cert-print]").addEventListener("click", function () {
      var copy = elx("div", "lc-print-copy"), cert = box.querySelector("[data-lc-cert]").cloneNode(true);
      cert.removeAttribute("data-lc-cert");
      copy.appendChild(cert);
      DOC.body.appendChild(copy);
      DOC.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }
  function start() { initPage(); initCertificate(); }
  if (DOC) { if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", start); } else { start(); } }

  var api = { initTable: initTable, initWrite: initWrite, expressionProblem: expressionProblem, inputsIn: inputsIn, colour: function (t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }, editor: makeEditor, buildBoard: buildBoard,
    newCircuit: newCircuit, addGate: addGate, join: join, removePart: removePart, settle: settle, read: read, write: write, valueOf: valueOf, treeOf: treeOf, expression: expression,
    fromExpression: fromExpression, looseEnd: looseEnd, wrongRow: wrongRow, runChecks: runChecks, rowsOf: rowsOf, workList: workList, workLines: workLines, reason: reason, shortReason: shortReason, layout: layout, drawGate: drawGate };
  window.LogicCourse = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
