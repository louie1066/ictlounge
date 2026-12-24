/* Logic Gates courses: tests js/logic-course.js without a browser. Values are worked out a second way, and every wire on the board is
   followed as a drawing, to make sure that no two signals lie on top of each other or cross a part. Run: node scripts/test_logic_engine.js */
"use strict";
global.window = {};
require("../js/logic-expression.js");
const L = require("../js/logic-course.js"), SC = require("../js/logic-scenes.js").scenes;
let bad = 0, n = 0;
function ok(good, label) { n++; if (!good) { bad++; console.log("FAIL", label); } }

// --- 1. Every circuit in the plan, against a second way of working it out (JavaScript's own operators on true and false)
const PLAN = [["NOT A", "10"], ["A AND B", "0001"], ["A OR B", "0111"], ["NOT (A AND B)", "1110"], ["(NOT A) AND B", "0100"], ["NOT (A OR B)", "1000"], ["A OR (NOT B)", "1011"],
  ["(A AND B) AND C", "00000001"], ["(A AND B) OR C", "01010111"], ["A AND (B OR C)", "00000111"], ["(A OR B) AND (NOT C)", "00101010"], ["(A AND B) OR (NOT C)", "10101011"],
  ["(NOT A) AND (NOT B)", "1000"], ["(A OR B) AND (NOT (A AND B))", "0110"], ["((A OR B) AND C) OR (NOT A)", "11110101"], ["((A AND B) OR (B AND C)) OR (A AND C)", "00010111"],
  ["((A XOR B) NAND C) XOR (NOT B)", "00100111"], ["(A NAND (A NAND B)) NAND (B NAND (A NAND B))", "0110"], ["(A NOR B) NAND (A XOR C)", "10111111"],
  ["((A XOR B) OR C) NAND (NOT A)", "10001111"], ["(C XOR W) AND ((NOT R) OR W)", "01011000"], ["(D AND F) NOR ((NOT F) AND S)", "10111000"], ["A NAND A", "10"], ["(A NAND B) NAND (A NAND B)", "0001"], ["(A NAND A) NAND (B NAND B)", "0111"],
  ["(NOT (A XOR B)) AND C", "01000001"], ["(NOT (C OR S)) OR B", "10001111"], ["(A XOR B) AND (B OR C)", "00110100"], ["(A NAND C) AND H", "01010100"], ["(A NAND (NOT B)) XOR (B OR C)", "10000100"], ["((NOT A) NOR B) OR C", "01011101"],
  ["((A AND B) NOR C) XOR (NOT B)", "01100100"], ["(A NOR (NOT C)) OR (A XOR B)", "01111100"], ["(((NOT A) AND B) AND (NOT C)) OR ((A AND (NOT B)) AND C)", "00100100"], ["L AND (G OR S)", "00010011"]];
const inputsOf = t => [...new Set(t.match(/\b[A-Z]\b/g))].sort();
function second(tree, v) {
  if (tree.input) { return !!v[tree.input]; }
  const a = second(tree.a, v), b = tree.b ? second(tree.b, v) : null;
  return { NOT: () => !a, AND: () => a && b, OR: () => a || b, XOR: () => a !== b, NAND: () => !(a && b), NOR: () => !(a || b) }[tree.op]();
}
const parse = t => window.LogicExpression.parse(window.LogicExpression.tokenise(t));

// --- 2. The drawing: lines of one signal may touch, lines of two signals may only cross
function lines(d) {
  let x, y; const out = [];
  d.replace(/([MHV])([\d. ]+)/g, (m, k, r) => {
    const a = r.trim().split(" ").map(Number);
    if (k === "M") { [x, y] = a; } else if (k === "H") { out.push([x, y, a[0], y]); x = a[0]; } else { out.push([x, y, x, a[0]]); y = a[0]; }
  });
  return out.filter(l => l[0] !== l[2] || l[1] !== l[3]);
}
function drawingIsGood(c, label) {
  const m = L.layout(c, 0), all = [];
  m.wires.forEach(w => lines(w.d).forEach(l => all.push({ from: w.from, l })));
  ok(m.wires.length === c.wires.length, label + ": every wire is drawn");
  for (const a of all) {
    const [x1, y1, x2, y2] = a.l, flat = y1 === y2;
    ok([x1, y1, x2, y2].every(v => v >= 0) && Math.max(x1, x2) <= m.w && Math.max(y1, y2) <= m.h, label + ": a wire leaves the board");
    for (const p of c.parts) {
      const px = m.x[p.id], w = p.type === "in" ? 50 : p.type === "out" ? 48 : 74, py = 38 + p.row * 36;
      const hit = Math.max(x1, x2) > px + 1 && Math.min(x1, x2) < px + w - 1 && Math.max(y1, y2) > py - 29 && Math.min(y1, y2) < py + 29;
      ok(!hit, label + ": a wire goes through " + p.type + " " + p.id);
    }
    for (const b of all) {
      if (a.from === b.from) { continue; }
      const [u1, v1, u2, v2] = b.l;
      if (flat !== (v1 === v2)) { continue; }
      const near = flat ? Math.abs(y1 - v1) < 5 : Math.abs(x1 - u1) < 5;
      const over = flat ? Math.min(Math.max(x1, x2), Math.max(u1, u2)) - Math.max(Math.min(x1, x2), Math.min(u1, u2)) : Math.min(Math.max(y1, y2), Math.max(v1, v2)) - Math.max(Math.min(y1, y2), Math.min(v1, v2));
      ok(!(near && over > 0.5), label + ": two signals lie on top of each other, " + a.l + " and " + b.l + " " + L.write(c));
    }
  }
  // Curved wires: walk along each one, and check that it never goes behind a part
  for (const w of m.wires) {
    let x, y;
    const near = (a, b) => { for (const p of c.parts) {
      const px = m.x[p.id], wide = p.type === "in" ? 50 : p.type === "out" ? 48 : 74, py = 38 + p.row * 36;
      if (a > px + 1 && a < px + wide - 1 && Math.abs(b - py) < 29) { return p.id; }
    } return ""; };
    const hits = [];
    w.curve.replace(/([MHC])([-\d. ]+)/g, (q, k, r) => {
      const a = r.trim().split(" ").map(Number);
      if (k === "M") { [x, y] = a; return; }
      for (let t = 0; t <= 1; t += 0.05) {
        const u = 1 - t, X = k === "H" ? x + (a[0] - x) * t : u * u * u * x + 3 * u * u * t * a[0] + 3 * u * t * t * a[2] + t * t * t * a[4], Y = k === "H" ? y : u * u * u * y + 3 * u * u * t * a[1] + 3 * u * t * t * a[3] + t * t * t * a[5];
        const h = near(X, Y); if (h) { hits.push(h); }
      }
      if (k === "H") { x = a[0]; } else { x = a[4]; y = a[5]; }
    });
    const end = c.parts.find(p => p.id === w.to);
    ok(!hits.length && Math.abs(x - m.x[w.to]) < 0.2 && Math.abs(y - (38 + end.row * 36)) <= 12, label + ": a curved wire goes behind " + hits[0]);
  }
  return m;
}

PLAN.forEach(([t, want]) => {
  const ins = inputsOf(t), c = L.fromExpression(t, ins, ["X"]);
  ok(L.rowsOf(ins).map(v => L.valueOf(c, "X", v)).join("") === want, t + ": the engine gives the output in the plan");
  ok(L.rowsOf(ins).map(v => Number(second(parse(t), v))).join("") === want, t + ": the second way gives the output in the plan");
  ok(L.expression(L.treeOf(c, "X"), false) === t, t + ": written back as " + L.expression(L.treeOf(c, "X"), false));
  ok(L.write(L.read(L.write(c), ins, ["X"])) === L.write(c), t + ": saved and read back");
  ok(!L.looseEnd(c), t + ": no loose ends");
  drawingIsGood(c, t);
});

// Two outputs: C before S, one shared gate, and every row is the right sum. The numbers are added here, not read from the expressions
const CS = ["C", "S"], HALF = ["A AND B", "A XOR B"], FULL = ["(A AND B) OR (E AND (A XOR B))", "(A XOR B) XOR E"];
[[HALF, ["A", "B"], 2], [FULL, ["A", "B", "E"], 5]].forEach(([t, ins, gates]) => {
  const c = L.fromExpression(t, ins, CS);
  L.rowsOf(ins).forEach(v => ok(2 * L.valueOf(c, "C", v) + L.valueOf(c, "S", v) === ins.reduce((s, n) => s + v[n], 0), "adder " + JSON.stringify(v)));
  ok(c.parts.filter(p => /^g/.test(p.id)).length === gates, "the adder has " + gates + " gates: a shared gate is built once");
  ok(L.write(L.read(L.write(c), ins, CS)) === L.write(c) && !L.looseEnd(c), "the adder is saved and read back");
  drawingIsGood(c, "adder " + ins);
});
ok(L.inputsIn(FULL).join() === "A,B,E", "the inputs of a list of expressions");
ok(L.workList(["A XOR B", "A AND B", "E AND (A XOR B)", "A OR B"], ["A", "B", "E", "C", "S"]).map(w => w.name).join("") === "PQRT", "a working column never gets the letter of an output");
ok(L.workLines(FULL.map(parse), L.workList(["A XOR B", "A AND B", "E AND (A XOR B)"], ["A", "B", "E", "C", "S"]), CS).join("; ") === "P = A XOR B; Q = A AND B; R = E AND P; C = Q OR R; S = P XOR E", "the lines of the full adder");
{
  const T2 = { inputs: ["A", "B", "E"], outputs: CS, answer: FULL }, K2 = [{ type: "joined" }, { type: "output" }, { type: "gates", max: 8 }], mark = t => L.runChecks(K2, L.fromExpression(t, T2.inputs, CS), T2);
  const passes = r => r.map(x => Number(x.ok)).join("");
  ok(passes(mark(FULL)) === "111", "the full adder passes");
  ok(passes(mark(["((A AND B) OR (E AND A)) OR (E AND B)", FULL[1]])) === "111", "another right carry circuit passes too");
  ok(passes(mark([FULL[1], FULL[0]])) === "101", "the lamps cannot change places");
  const none = mark(["", FULL[1]]), one = mark(["(A AND B) OR (E AND A)", FULL[1]]), sum = mark([FULL[0], "(A OR B) XOR E"]);
  ok(passes(none) === "001" && none[0].message === "Lamp C has no wire.", "an empty expression leaves the lamp with no wire: " + none[0].message);
  ok(one[1].message.startsWith("When A = 0, B = 1 and E = 1, C should be 1. Yours gives 0."), "the wrong lamp is named: " + one[1].message);
  ok(sum[1].message.startsWith("When A = 1, B = 1 and E = 0, S should be 0. Yours gives 1.") && sum[1].id === "S", "a wrong sum: " + sum[1].message);
}

// --- 3. Marking
const T = { inputs: ["A", "B"], outputs: ["X"], answer: "A AND B" }, K = [{ type: "joined" }, { type: "output" }, { type: "gates", max: 1 }, { type: "given" }];
const res = (c, t) => L.runChecks(K, c, t || T), oks = r => r.map(x => Number(x.ok)).join("");
ok(oks(res(L.newCircuit(["A", "B"], ["X"]))) === "0010", "an empty board fails");
ok(oks(res(L.fromExpression("A AND B", ["A", "B"], ["X"]))) === "1111", "the answer passes");
ok(oks(res(L.fromExpression("B AND A", ["A", "B"], ["X"]))) === "1111", "swapped inputs pass");
const orr = res(L.fromExpression("A OR B", ["A", "B"], ["X"]));
ok(oks(orr) === "1010" && orr[1].message.startsWith("When A = 0 and B = 1, X should be 0. Yours gives 1."), "OR fails, and the first wrong row is named: " + orr[1].message);
ok(oks(res(L.fromExpression("NOT ((NOT A) OR (NOT B))", ["A", "B"], ["X"]))) === "1100", "a different circuit with the same output passes output, but not given");
const loose = L.fromExpression("A AND B", ["A", "B"], ["X"]);
L.addGate(loose, "OR"); L.settle(loose);
ok(oks(res(loose)) === "0000" && /OR gate has no wires/.test(res(loose)[0].message), "a loose gate is found: " + res(loose)[0].message);
ok(L.join(L.fromExpression("(A AND B) OR C", ["A", "B", "C"], ["X"]), "g2", "g1", 0) !== "", "a loop is refused");
["", "{}", "[]", '{"g":[["g1","AND",1,2]],"w":[["g1","g1",0]]}', '{"g":[["x","AND",1,2]],"w":[]}', '{"g":[],"w":[["A","Z",0]]}', '{"g":[],"w":[["X","X",0]]}'].forEach(s => ok(L.read(s, ["A", "B"], ["X"]) === null, "bad saved work is refused: " + s));

// Working columns: P is left out when it is an input, and X is written with P
const work = (t, w, ins) => L.workLines(parse(t), L.workList(w, ins)).join("; ");
ok(work("NOT (A AND B)", ["A AND B"], ["A", "B"]) === "P = A AND B; X = NOT P", "working column P");
ok(work("(A OR B) AND (NOT C)", ["A OR B", "NOT C"], ["A", "B", "C"]) === "P = A OR B; Q = NOT C; X = P AND Q", "working columns P and Q");
ok(work("(P AND W) AND (NOT L)", ["P AND W"], ["L", "P", "W"]) === "Q = P AND W; X = Q AND (NOT L)", "P is an input, so the column is Q");

// Expressions that a learner writes: any equal one passes, and each mistake gets a message that names it
const says = (t, want) => { const r = L.expressionProblem(t, want || "(A AND B) OR (NOT C)", ["AND", "OR", "NOT"]); return r ? r.message : "ok"; };
["(A AND B) OR (NOT C)", "X = (A AND B) OR (NOT C)", "x=(b and a)or(not c)", "(NOT C) OR (A AND B)", "A AND B OR NOT C", "NOT (C AND (NOT (A AND B)))", "((A AND B)) OR (NOT (C))"].forEach(t => ok(says(t) === "ok", t + " should pass: " + says(t)));
ok(says("NOT (A OR B)", "(NOT A) AND (NOT B)") === "ok", "two different expressions with the same output");
[["", /^Write the expression first/], ["X =", /^Write the expression first/], ["(A ANDD B) OR (NOT C)", /ANDD/], ["(A AND B OR (NOT C)", /You have 2 of \( and 1 of \)/], ["(A AND D) OR (NOT C)", /no input D/], ["(A AND B) OR C", /^When A = 0, B = 0 and C = 0, X should be 1. Yours gives 0/],
  ["A AND B", /Input C is not/], ["(A XOR B) OR (NOT C)", /XOR/], ["(A ^ B) OR (NOT C)", /Use only AND, OR and NOT/], ["(A AND B) OR", /./], ["A B OR C", /./], [")A AND B( OR C", /./], ["A AND B = X OR C", /./], ["(A AND B) OR NOT 5 C", /./]].forEach(([t, r]) => {
  ok(says(t) !== "ok" && r.test(says(t)), JSON.stringify(t) + " says: " + says(t)); if (process.argv[2]) { console.log(t, "->", says(t)); } });

// "given": the expression must match the circuit too, not only its output (Advanced Section 3)
const SIX = ["AND", "OR", "NOT", "NAND", "NOR", "XOR"], asGiven = (t, want, g) => { const r = L.expressionProblem(t, want, SIX, g); return r ? r.message : "ok"; };
[["(A NOR B) NAND (A XOR C)", "(A NOR B) NAND (B XOR C)"], ["(A XOR B) NAND (NOT C)", "NOT ((A XOR B) AND (NOT C))"]].forEach(([want, other]) => {
  ok(asGiven(other, want) === "ok" && /does not match this circuit/.test(asGiven(other, want, true)), other + " has the same output as " + want + ", but is not as given");
  ok(asGiven(want, want, true) === "ok", want + " is as given");
});
ok(asGiven("(c xor a) nand (b nor a)", "(A NOR B) NAND (A XOR C)", true) === "ok", "swapped inputs are as given");
const forLamp = (t, want, out) => { const r = L.expressionProblem(t, want, SIX, true, out); return r ? r.message : "ok"; };
["A AND B", "C = A AND B", "c=b and a"].forEach(t => ok(forLamp(t, "A AND B", "C") === "ok", t + " is right for lamp C"));
ok(/for lamp C/.test(forLamp("S = A AND B", "A AND B", "C")) && /^When A = 0 and B = 1, S should be 1/.test(forLamp("A AND B", "A XOR B", "S")), "the messages name the lamp");
ok(/^When A = /.test(asGiven("(A OR B) NAND (A XOR C)", "(A NOR B) NAND (A XOR C)", true)), "a wrong row is named first");

// --- 4. 4000 circuits built at random, as a learner might: gates added, joined, moved and deleted in any order
let seed = 7;
const rnd = k => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % k; };
for (let t = 0; t < 4000; t++) {
  const ins = ["A", "B", "C"].slice(0, 1 + rnd(3)), c = L.newCircuit(ins, ["X"]), size = 1 + rnd(5);
  for (let k = 0; k < size; k++) { L.addGate(c, ["AND", "OR", "NOT", "XOR"][rnd(4)]); L.settle(c); }
  for (let k = 0; k < 14; k++) {
    const from = c.parts.filter(p => p.type !== "out"), to = c.parts.filter(p => p.type !== "in"), a = from[rnd(from.length)], b = to[rnd(to.length)];
    L.join(c, a.id, b.id, b.type === "out" || b.type === "NOT" ? 0 : rnd(2));
    if (rnd(12) === 0) { const g = c.parts.filter(p => /^g/.test(p.id)); if (g.length > 1) { L.removePart(c, g[rnd(g.length)].id); } }
  }
  const cells = c.parts.filter(p => p.type !== "in").map(p => [p.col, p.row]);
  ok(cells.every((a, i) => cells.every((b, j) => i === j || a[0] !== b[0] || Math.abs(a[1] - b[1]) >= 2)), "two parts overlap " + L.write(c));
  ok(c.wires.every(w => c.parts.find(p => p.id === w.from).col < c.parts.find(p => p.id === w.to).col), "a wire goes backwards " + L.write(c));
  drawingIsGood(c, "random " + t);
}
// --- 5. The course content: every starter fails, every answer passes, and no correct answer is given away by a table or a circuit
const fs = require("fs"), path = require("path");
["logic-course", "logic-course-2"].forEach(course => { const dir = path.join(__dirname, "../content", course);
fs.readdirSync(dir).filter(f => /^(section|notes)-\d+\.json$/.test(f)).forEach(f => {
  const d = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")), tasks = [];
  (d.lessons || []).forEach(l => l.steps.forEach((s, k) => { if (s.logic) { tasks.push([l.id + " step " + (k + 1), s]); } }));
  (d.concepts || []).forEach(c => c.practice.forEach(t => { if (t.starter.logic) { tasks.push([c.id + ", " + t.title, t.starter]); } }));
  tasks.forEach(([name, s]) => {
    const g = s.logic, t = { inputs: g.inputs, outputs: g.outputs, gates: g.gates, answer: g.answer };
    const run = c => L.runChecks(s.checks, c, t).every(r => r.ok);
    ok(!run(g.start ? L.fromExpression(g.start, g.inputs, g.outputs) : L.newCircuit(g.inputs, g.outputs)), f + " " + name + ": the starter must fail");
    ok(run(L.fromExpression(g.answer, g.inputs, g.outputs)), f + " " + name + ": the answer must pass");
    ok(L.inputsIn(g.answer).join() === g.inputs.join(), f + " " + name + ": the inputs are the ones in the answer");
  });
  JSON.stringify(d, (k, v) => {   // every live picture exists, and its letters are the inputs of the circuit
    if (v && v.scene) {
      const s = SC[v.scene], ins = L.inputsIn(v.answer || v.expr).join(), outs = v.outputs || ["X"];
      ok(s && (outs.length > 1 ? !!s.tell && !s.say.X : !!s.say.X), f + ": " + v.scene + " has words for its outputs");
      if (s && s.tell) { L.rowsOf(outs).forEach(o => ok(outs.every(n => s.tell(o).includes(n + " is " + o[n])), v.scene + " names every output: " + s.tell(o))); }
      ok(s && Object.keys(s.say).filter(x => x !== "X").sort().join() === ins, f + ": the picture " + v.scene + " does not match the inputs " + ins);
      ok(s && Object.values(s.say).every(w => w.length === 2 && w[0] !== w[1]) && (s.art.match(/<g/g) || []).length === (s.art.match(/<\/g>/g) || []).length, f + ": " + v.scene + " has words for 0 and 1, and closed groups");
      (s ? s.art.match(/data-when="[^"]+"/g) || [] : []).forEach(w => w.slice(11, -1).split(" ").forEach(x => ok(s.say[x.replace(/[!?]/, "")] || outs.includes(x.replace(/[!?]/, "")), v.scene + ": unknown letter " + x)));
    }
    return v;
  });
  JSON.stringify(d, (k, v) => {   // every expression to write can be written
    if (k === "write") { ok(!L.expressionProblem(v.expr, v.expr, v.gates || ["AND", "OR", "NOT"]) && L.expression(parse(v.expr), false) === v.expr, f + ": " + v.expr + " is not a clear answer"); }
    return v;
  });
  JSON.stringify(d, (k, v) => {   // two outputs: one letter for each expression, and no letter is an input too
    if (v && v.outputs && (v.expr || v.answer)) { const e = v.expr || v.answer; ok([].concat(e).length === v.outputs.length && !v.outputs.some(o => L.inputsIn(e).includes(o)), f + ": the outputs " + v.outputs + " of " + e); }
    return v;
  });
  JSON.stringify(d, (k, v) => {   // every working column is a gate inside its circuit
    if (v && v.work) { const all = [].concat(v.expr || v.answer), gates = [].concat(...all.map(e => window.LogicExpression.collect(parse(e)).parts.slice(0, -1).map(p => L.expression(p.node, false)))); v.work.forEach(w => ok(gates.includes(w) && !all.includes(w), f + ": " + w + " is not a gate in the middle of " + all)); ok(!Array.isArray(v.workGiven) || v.workGiven.every(n => "PQR".slice(0, v.work.length).includes(n)), f + ": the column that is filled in exists"); }
    return v;
  });
  console.log(course + " " + f + ": " + tasks.length + " circuit tasks");
}); });
console.log(n + " tests, " + bad + " failed");
process.exit(bad ? 1 : 0);
