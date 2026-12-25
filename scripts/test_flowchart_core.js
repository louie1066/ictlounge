/* Tests the flowchart rules (js/flowchart-core.js) and every example (js/flowchart-examples.js). Run: node scripts/test_flowchart_core.js
   Add a folder to save each example as an SVG picture: node scripts/test_flowchart_core.js /tmp/pictures */
"use strict";
const path = require("path"), fs = require("fs");
const F = require(path.join(__dirname, "../js/flowchart-core.js")), examples = require(path.join(__dirname, "../js/flowchart-examples.js"));
let n = 0, bad = 0;
function ok(good, label, extra) { n++; if (!good) { bad++; console.log("FAIL", label, extra === undefined ? "" : JSON.stringify(extra)); } }
function same(a, b, label) { ok(JSON.stringify(a) === JSON.stringify(b), label, { got: a, want: b }); }
function problem(f, words, label) { try { f(); ok(false, label + " (no error)"); } catch (e) { ok(e instanceof F.Problem && e.text.includes(words), label, e.text || String(e)); } }

// Expressions
const vars = { x: { name: "X", value: 7 }, name: { name: "Name", value: "Ada" }, "list[2]": { name: "List[2]", value: 9 }, on: { name: "On", value: true } };
[["1 + 2 * 3", 7], ["(1 + 2) * 3", 9], ["2 ^ 3 ^ 2", 512], ["-2 ^ 2", -4], ["10 - 3 - 2", 5], ["17 MOD 5", 2], ["17 DIV 5", 3], ["MOD(17, 5)", 2], ["DIV(-7, 2)", -3], ["x + 1", 8], ["0.1 + 0.2 = 0.3", true],
  ["X >= 7 AND NOT X > 9", true], ["X < 5 OR On", true], ["NOT On", false], ['Name = "Ada"', true], ['"Hi " & Name', "Hi Ada"], ["List[X - 5]", 9], ["ROUND(3.14159, 2)", 3.14], ["INT(7.9)", 7],
  ["LENGTH(Name)", 3], ["UCASE(Name)", "ADA"], ['SUBSTRING("Computer", 1, 4)', "Comp"], ["X ≠ 3", true], ["X ≤ 7", true], ["“Hi”", "Hi"], ["8 / 2 / 2", 2], ["3 - -2", 5], ["X <> 7", false]
].forEach(function (t) { same(F.value(F.parse(t[0]), vars), t[1], t[0]); });
problem(() => F.value(F.parse("X / 0"), vars), "divided by 0", "divide by 0");
problem(() => F.value(F.parse("Name + 1"), vars), "needs a number", "text + number");
problem(() => F.value(F.parse("Name > 1"), vars), "cannot be compared", "text > number");
problem(() => F.value(F.parse("Lives"), vars), "no value yet", "no value");
problem(() => F.parse("(1 + 2"), "bracket", "open bracket");
problem(() => F.parse('"abc'), "speech marks", "open quote");
problem(() => F.parse("1 +"), "missing", "missing end");
problem(() => F.parse("Total Cost"), "does not fit", "two names");

// Every example: no problems found, right answers, no symbols on top of each other, no line through a symbol
const cases = {
  ride: [{ in: [140], out: ["Ride"] }, { in: [139], out: ["Too short"] }],
  pass: [{ in: [50], out: ["Pass"] }, { in: [49], out: ["Try again"] }], tea: [{ ask: ["no", "no", "yes", "yes"], out: [] }, { ask: ["yes", "no"], out: [] }], area: [{ in: [4, 2.5], out: ["Area: 10"] }],
  table: [{ in: [7], out: ["1 x 7 = 7", "2 x 7 = 14", "3 x 7 = 21", "4 x 7 = 28", "5 x 7 = 35"], vars: { Count: 6 } }], total: [{ in: [5, 8, 0], out: ["Total: 13"] }, { in: [0], out: ["Total: 0"] }],
  password: [{ in: ["a", "tiger7"], out: ["Welcome"] }, { in: ["a", "b", "c"], out: ["Locked out"] }], largest: [{ in: [3, 9, 2, 9, 1], out: ["Largest: 9"] }, { in: [-5, -2, -8, -4, -3], out: ["Largest: -2"] }],
  menu: [{ in: [1], out: ["New game"] }, { in: [3], out: ["Settings"] }, { in: [8], out: ["Not on the menu"] }]
};
function neat(chart, label) {
  const z = chart.shapes.map(s => { const q = F.size(s); return { l: s.x - q.w / 2, r: s.x + q.w / 2, t: s.y, b: s.y + q.h, id: s.id }; });
  z.forEach((a, i) => z.slice(i + 1).forEach(b => ok(!(a.l < b.r + 8 && b.l < a.r + 8 && a.t < b.b + 8 && b.t < a.b + 8), label + ": symbols overlap", [a, b])));
  const paths = F.routes(chart);
  chart.lines.forEach(l => {
    const p = paths[l.id];
    ok(p && p.every(q => q[0] >= 4 && q[1] >= 4), label + ": line off the board", p);
    for (let k = 1; k < p.length; k++) {
      ok(p[k][0] === p[k - 1][0] || p[k][1] === p[k - 1][1], label + ": slanted line", p);
      const [x1, x2] = [p[k - 1][0], p[k][0]].sort((a, b) => a - b), [y1, y2] = [p[k - 1][1], p[k][1]].sort((a, b) => a - b);
      z.forEach(b => { if ((b.id === l.from && k === 1) || (b.id === l.to && k === p.length - 1)) { return; } ok(!(x2 > b.l + 1 && x1 < b.r - 1 && y2 > b.t + 1 && y1 < b.b - 1), label + ": line through a symbol", [l, p, b]); });
    }
  });
}
examples.forEach(function (ex) {
  const chart = F.fromPseudocode(ex.code), marks = F.test(chart, cases[ex.id] || []);
  same(F.check(chart), [], ex.id + ": check");
  ok(marks.pass, ex.id + ": runs", marks.results.map(r => r.why));
  neat(chart, ex.id);
  same(F.clean(JSON.parse(JSON.stringify(chart))), chart, ex.id + ": saved and opened again");
  if (process.argv[2]) { fs.mkdirSync(process.argv[2], { recursive: true }); fs.writeFileSync(path.join(process.argv[2], ex.id + ".svg"), F.toSvg(chart, { title: ex.title })); }
});

// Harder layouts
const hard = {
  nested: 'FOR I <- 1 TO 3\nFOR J <- 1 TO 2\nIF I = J THEN\nOUTPUT "same"\nELSE\nIF I > J THEN OUTPUT "more"\nELSE\nOUTPUT "less"\nENDIF\nENDIF\nNEXT J\nNEXT I',
  deep: 'Count = 3\nWHILE Count > 0 DO\nREPEAT\nINPUT N\nUNTIL N > 0\nIF N > 10 THEN\nWHILE N > 10\nN = N - 10\nENDWHILE\nENDIF\nCount = Count - 1\nENDWHILE\nOUTPUT N',
  bubble: 'DECLARE A : ARRAY[1:4] OF INTEGER\nFOR I <- 1 TO 4\nINPUT A[I]\nNEXT I\nREPEAT\nSwapped <- FALSE\nFOR I <- 1 TO 3\nIF A[I] > A[I+1]\nTHEN\nTemp <- A[I]\nA[I] <- A[I+1]\nA[I+1] <- Temp\nSwapped <- TRUE\nENDIF\nNEXT I\nUNTIL NOT Swapped\nFOR I <- 1 TO 4\nOUTPUT A[I]\nNEXT I',
  down: "FOR N <- 6 TO 0 STEP -2\nOUTPUT N\nNEXT N"
};
const want = { nested: [{ out: ["same", "less", "more", "same", "more", "more"] }], deep: [{ in: [-1, 5, 23, 40], out: [10] }], bubble: [{ in: [4, 1, 3, 2], out: [1, 2, 3, 4] }], down: [{ out: [6, 4, 2, 0] }] };
Object.keys(hard).forEach(function (k) {
  const chart = F.fromPseudocode(hard[k]), marks = F.test(chart, want[k]);
  same(F.check(chart).filter(f => !f.tip), [], k + ": check");
  ok(marks.pass, k + ": runs", marks.results.map(r => r.why));
  neat(chart, k);
  if (process.argv[2]) { fs.writeFileSync(path.join(process.argv[2], "x-" + k + ".svg"), F.toSvg(chart, { colour: false })); }
});

// Mistakes in pseudocode
problem(() => F.fromPseudocode("IF X > 1 THEN\nOUTPUT X"), "ENDIF", "no ENDIF");
problem(() => F.fromPseudocode("ENDWHILE"), "does not match", "loose ENDWHILE");
problem(() => F.fromPseudocode("IF X > 1\nOUTPUT X\nENDIF"), "THEN", "no THEN");
problem(() => F.fromPseudocode(""), "Type some", "empty");
problem(() => F.fromPseudocode("REPEAT\nX <- 1"), "UNTIL", "no UNTIL");

// Check finds the usual mistakes
function chart(shapes, lines) { return { words: ["Yes", "No"], shapes: shapes.map((s, i) => ({ id: i + 1, type: s[0], text: s[1], x: 200, y: 26 + 90 * i })), lines: lines.map((l, i) => ({ id: 100 + i, from: l[0], fromSide: "bottom", to: l[1], toSide: "top", label: l[2] || "" })) }; }
function finds(c, words, label) { ok(F.check(c).some(f => f.text.includes(words)), label, F.check(c)); }
const T = "terminator", P = "process", D = "decision", IO = "io", S = "subroutine";
finds(chart([[P, "X ← 1"]], []), "no START", "no START");
finds(chart([[T, "START"], [P, "X ← 1"]], [[1, 2]]), "no STOP", "no STOP");
finds(chart([[T, "START"], [P, "INPUT X"], [T, "STOP"]], [[1, 2], [2, 3]]), "parallelogram", "INPUT in a process");
finds(chart([[T, "START"], [IO, "X ← 1"], [T, "STOP"]], [[1, 2], [2, 3]]), "rectangle", "process in an input");
finds(chart([[T, "START"], [P, "Is it hot?"], [T, "STOP"]], [[1, 2], [2, 3]]), "diamond", "question in a process");
finds(chart([[T, "START"], [D, "Hot?"], [T, "STOP"]], [[1, 2], [2, 3, "yes"]]), "two arrows", "one arrow from a decision");
finds(chart([[T, "START"], [IO, "OUTPUT Hello"], [T, "STOP"]], [[1, 2], [2, 3]]), "never given a value", "no speech marks");
finds(chart([[T, "START"], [IO, "INPUT my age"], [T, "STOP"]], [[1, 2], [2, 3]]), "no spaces", "name with a space");
finds(chart([[T, "START"], [P, "A"], [P, "B"], [T, "STOP"]], [[1, 2], [2, 3], [3, 2]]), "No arrow goes into", "loose STOP");
finds(chart([[T, "START"], [P, "A"], [D, "Hot?"], [T, "STOP"], [P, "B"], [D, "Cold?"]], [[1, 2], [2, 3], [3, 4, "yes"], [3, 5, "no"], [5, 6], [6, 5, "yes"], [6, 5, "no"]]), "repeats for ever", "endless loop");

// Running: errors, endless loops, subroutines, answers
same(F.finish(chart([[T, "START"], [P, "X ← Y + 1"], [P, "Y ← 2"], [T, "STOP"]], [[1, 2], [2, 3], [3, 4]])).state, "error", "used before it has a value");
same(F.test(chart([[T, "START"], [P, "X ← 1"], [T, "STOP"]], [[1, 2], [2, 2]]), [{ out: [] }]).results[0].why, "It never reaches STOP.", "never ends");
const sub = chart([[T, "START"], [P, "X ← 2"], [S, "Double"], [S, "CALL Double()"], [IO, "OUTPUT X"], [T, "STOP"], [T, "Double"], [P, "X ← X * 2"], [T, "RETURN"]], [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [7, 8], [8, 9]]);
same(F.check(sub), [], "subroutine: check");
ok(F.test(sub, [{ out: [8] }]).pass, "subroutine runs twice", F.test(sub, [{ out: [8] }]).results);
const two = F.fromPseudocode("INPUT A, B\nAdd 1 to A\nOUTPUT A * B");
ok(F.test(two, [{ in: [2, 5], out: [15] }]).pass, "two inputs, add 1 to A", F.test(two, [{ in: [2, 5], out: [15] }]).results);
ok(!F.test(two, [{ in: [2, 5], out: [10] }]).pass, "a wrong answer fails");
ok(!F.test(two, [{ in: [2, 5, 6], out: [15] }]).pass, "an unused input fails");
ok(F.test(F.fromPseudocode("OUTPUT Well done"), [{ out: ["well done!"] }]).pass, "plain words, tolerant marking");
problem(() => F.clean({ a: 1 }), "not a flowchart", "wrong file");

// Live pictures (js/flowchart-scenes.js): every example has one, each run ends with the right words, the words never show "undefined",
// and the lesson animation (js/flowchart-course.js) gives the same picture as the tool
const Pics = require(path.join(__dirname, "../js/flowchart-scenes.js")), C = require(path.join(__dirname, "../js/flowchart-course.js"));
const ends = { ride: [[[140], "wheel turns"], [[139], "stays shut"]], password: [[["tiger7"], "logged in"], [["a", "b", "tiger7"], "logged in"], [["a", "b", "c"], "locked out"]], pass: [[[50], "trophy"], [[49], "Not a pass"]],
  tea: [[[], "lovely cup", ["no", "yes", "yes"]], [[], "lovely cup", ["yes", "no"]]], area: [[[8, 5], "40"]], table: [[[4], "5 x 4 = 20"], [[-2.5], "-12.5"]], total: [[[5, 12, 0], "17"], [[0], "Total: 0"]],
  largest: [[[3, 9, 2, 9, -4], "stays on 9"], [[-5, -2, -8, -4, -3], "stays on -2"]], menu: [[[1], "Lift off"], [[2], "loading"], [[3], "settings open"], [["<b>"], "Buzz"]] };
examples.forEach(function (ex) {
  ok(!!Pics.SCENES[ex.scene] && !!ends[ex.id], ex.id + ": has a live picture");
  ends[ex.id].forEach(function (t) {
    const c = F.fromPseudocode(ex.code), r = F.run(c), ins = t[0].slice(), asks = (t[2] || []).slice(), see = Pics.SCENES[ex.scene].see;
    let g = see(Pics.read(c, null)), before = JSON.stringify(g);
    ok(!g.on && !Object.keys(g.flags).some(k => g.flags[k]), ex.id + ": nothing happens before it runs", g);
    for (let i = 0; i < 300 && r.state !== "done" && r.state !== "error"; i++) {
      if (r.state === "input") { r.answer(ins.shift()); } else if (r.state === "ask") { r.answer(asks.shift()); } else { r.step(); }
      g = see(Pics.read(c, r));
      ok(!/undefined|NaN|null|<b>/.test(JSON.stringify(g)) && g.end, ex.id + ": words", g);
    }
    ok(r.state === "done" && g.end.includes(t[1]), ex.id + ": ends with " + t[1], g.end);
    ok(JSON.stringify(g) !== before, ex.id + ": the picture changes");
    const list = C.frames(c, { in: t[0], ask: t[2] });
    same(see(Pics.fromFrames(c, list, list.length - 1)), g, ex.id + ": the same picture in a lesson");
  });
});
// Two pictures with one name: the second would replace the first in every lesson, so each name is used once
const code = require("fs").readFileSync(path.join(__dirname, "../js/flowchart-scenes.js"), "utf8"), top = code.indexOf("const SCENES = {"), list = code.slice(top, code.indexOf("\n  };", top));
const names = Array.from(list.matchAll(/^    (\w+): /gm)).concat(Array.from(code.matchAll(/^\s*SCENES\.(\w+) = /gm))).map(m => m[1]);
same(names.filter((x, i) => names.indexOf(x) !== i), [], "each picture name is used once");
same(names.length, Object.keys(Pics.SCENES).length, "the name check finds every picture");
const odd = F.fromPseudocode(examples[0].code); odd.scene = "ride";
same(F.clean(JSON.parse(JSON.stringify(odd))).scene, "ride", "the picture is saved in the file");
ok(!("scene" in F.clean(Object.assign({}, odd, { scene: "<img>" }))), "a strange picture name is dropped");

console.log(n + " checks, " + bad + " failed");
process.exit(bad ? 1 : 0);
