/* Flowchart courses: the marking (js/flowchart-course.js, mark) and every draw task in content/flowchart-course. Run: node scripts/test_flowchart_course.js */
"use strict";
const fs = require("fs"), path = require("path"), F = require("../js/flowchart-core.js"), C = require("../js/flowchart-course.js"), S = require("../js/flowchart-scenes.js");
let n = 0, bad = 0;
function ok(good, label, extra) { n++; if (!good) { bad++; console.log("FAIL", label, extra === undefined ? "" : extra); } }
const draw = (code) => F.fromPseudocode(code), all = (...t) => t.map((type) => ({ type }));
const passes = (r) => r.every((x) => x.ok), why = (r) => (r.find((x) => x.ok === false) || {}).message || "";

// Gap 1: everyday flowcharts are marked on the path
const school = "IF Is it raining? THEN\nTake an umbrella\nELSE\nWear a cap\nENDIF\nWalk to school";
const rain = { answer: school, cases: [{ name: "When it is raining", ask: { "Is it raining?": ["yes"] } }, { name: "When it is dry", ask: { "Is it raining?": ["no"] } }] }, E = all("complete", "symbols", "path");
ok(passes(C.mark(draw(school), rain, E)), "the right flowchart passes");
ok(passes(C.mark(draw(school.toUpperCase().replace("IS IT RAINING?", "is it raining")), rain, E)), "capitals do not matter");
let r = C.mark(draw(school.replace("Take an umbrella", "x").replace("Wear a cap", "Take an umbrella").replace("x", "Wear a cap")), rain, E);
ok(/When it is raining: after .*raining.* should be .*umbrella.*Yours goes to .*cap/.test(why(r)), "swapped paths fail", why(r));
ok(!passes(C.mark(draw(school.replace("\nWalk to school", "")), rain, E)), "a missing step fails");
ok(!passes(C.mark(draw(school + "\nWalk to school"), rain, E)), "a step done twice fails");
let c = draw(school); c.shapes.find((s) => s.text === "Wear a cap").type = "decision";
ok(/something to do/.test(why(C.mark(c, rain, all("symbols")))), "a step in a diamond fails");
ok(!passes(C.mark({ words: ["Yes", "No"], shapes: [], lines: [] }, rain, E)), "an empty board fails");
const wash = "REPEAT\nWash the clothes\nUNTIL Are the clothes clean?\nHang them up", loop = { answer: wash, cases: [{ name: "Clean first time", ask: { "Are the clothes clean?": ["yes"] } }, { name: "Clean after three washes", ask: { "Are the clothes clean?": ["no", "no", "yes"] } }] };
ok(passes(C.mark(draw(wash), loop, all("complete", "symbols", "path", "loop", "decision"))), "a loop passes");
c = draw(wash); c.lines.forEach((l) => { if (l.label) { l.label = l.label === "yes" ? "no" : "yes"; } });
ok(!passes(C.mark(c, loop, E)), "a loop with Yes and No swapped fails");
ok(!passes(C.mark(draw("Wash the clothes\nHang them up"), loop, all("loop"))), "no loop is found when there is none");

// Gaps 2, 3 and 4: programs
const twice = { answer: "INPUT Number\nAnswer <- Number * 2\nOUTPUT Answer", cases: [[7, 14], [0, 0], [-3, -6]].map((x) => ({ in: [x[0]], out: [String(x[1])] })) }, P = all("complete", "symbols", "output");
ok(passes(C.mark(draw(twice.answer), twice, P)), "a program passes");
ok(passes(C.mark(draw('OUTPUT "Type a number"\n' + twice.answer), twice, P)), "a prompt before the input passes", why(C.mark(draw('OUTPUT "Type a number"\n' + twice.answer), twice, P)));
ok(!passes(C.mark(draw(twice.answer + '\nOUTPUT "Bye"'), twice, P)), "extra words after the answer fail");
ok(!passes(C.mark(draw('OUTPUT 99\n' + twice.answer), twice, P)), "a number before the input is not a prompt");
c = draw(twice.answer); c.shapes.find((s) => /INPUT/.test(s.text)).type = "process";
ok(/parallelogram/.test(why(C.mark(c, twice, P))), "INPUT in a process box fails", why(C.mark(c, twice, P)));
r = C.mark(draw("INPUT Number\nOUTPUT 14"), twice, P);
ok(/^For 0: it should show 0\. Yours shows 14/.test(why(r)), "always 14 fails", why(r));

ok(!passes(C.mark(draw("INPUT Number\nOUTPUT Number * -2"), twice, P)), "-14 is not 14");
// Trace tables: a new row begins when a value goes back to the left, and a sum that changes nothing stays empty
const till = draw("Total <- 0\nREPEAT\nINPUT Price\nTotal <- Total + Price\nUNTIL Price = 0\nOUTPUT Total"), rowsOf = (i, cols) => JSON.stringify(C.traceRows(C.frames(till, { in: i }), cols).rows);
ok(rowsOf([5, 2, 0], ["Price", "Total", "OUTPUT"]) === '[[null,"0",null],["5","5",null],["2","7",null],["0",null,"7"]]', "the trace table of the till", rowsOf([5, 2, 0], ["Price", "Total", "OUTPUT"]));
ok(rowsOf([5, 5, 0], ["Price", "Total"]) === '[[null,"0"],["5","5"],["5","10"],["0",null]]', "an input is always written, even when it is the same");

// Every draw task: the start fails, the answer passes, the scene exists and the help lists every symbol
let tasks = 0;
// Arrays: the element in use is marked, and the sum shows its value (Flowcharts Advanced, Section 3)
{
  const l = C.frames(draw("A[1] <- 4\nA[2] <- 8\nI <- 1\nTotal <- A[I] + A[I + 1]\nIF A[I] > 5? THEN\nOUTPUT 1\nENDIF\nOUTPUT A[I + 1]"), { in: [] }), at = (t) => l.find((f) => f.sum[0] === t);
  ok(at("Total \u2190 A[I] + A[I + 1]").sum.slice(1).join("|") === "A[1] + A[1 + 1]|4 + 8|12", "an array in a sum", at("Total \u2190 A[I] + A[I + 1]"));
  ok(at("Total \u2190 A[I] + A[I + 1]").reads.slice().sort().join() === "A[1],A[2],I", "the elements in use", at("Total \u2190 A[I] + A[I + 1]").reads);
  ok(at("A[I] > 5?").sum.join("|") === "A[I] > 5?|A[1] > 5?|4 > 5?|No", "an array in a question", at("A[I] > 5?").sum);
  ok(at("OUTPUT A[I + 1]").sum.join("|") === "OUTPUT A[I + 1]|A[2]|8", "an array in an output", at("OUTPUT A[I + 1]").sum);
}
// Phones: a wide subroutine goes under the main flowchart, and the program still does the same
{
  const st = JSON.parse(fs.readFileSync(path.join(__dirname, "../content/flowchart-course-2/section-3.json"))).lessons.find((l) => l.id === "bubble-sort-passes").steps.find((x) => x.watch).watch;
  const wide = (c) => { const b = F.bounds(c, F.routes(c)); return b.r - b.l; }, side = C.chartOf(st), low = C.under(C.chartOf(st)), end = (c) => JSON.stringify(F.finish(c, [5, 2, 8, 4]).vars);
  ok(wide(side) > 480 && wide(low) < 330, "Swap goes under the main flowchart on a phone", [wide(side), wide(low)]);
  ok(end(side) === end(low), "the sort is the same in both drawings");
}
// Structure diagrams and parts to sort: every empty box has its own words, no wrong word is also a right one, and every group is used
function parts(st, at) {
  if (st.tree) {
    const all = (p) => [p].concat(...(p.kids || []).map(all)), boxes = all(st.tree.root), t = boxes.map((b) => b.t);
    ok(new Set(t).size === t.length, at + ": every box is different", t);
    ok((st.tree.extra || []).every((x) => !t.includes(x)), at + ": the extra words are wrong");
    ok(st.tree.root.kids.length <= 3, at + ": three branches fit a phone");
    if (st.type === "tree") { ok(boxes.some((b) => b.gap), at + ": there is a box to fill in"); }
    if (st.tree.why) { ok(st.tree.why.length === 3, at + ": one reason for each level"); }
  }
  if (st.sort) { ok(st.sort.groups.every((g) => st.sort.items.some((i) => i[1] === g)), at + ": every group is used"); ok(st.sort.items.every((i, k) => !k || i[0] !== st.sort.items[k - 1][0]), at + ": the parts are different"); }
}
["flowchart-course", "flowchart-course-2"].forEach((course) => {
const dir = path.join(__dirname, "..", "content", course);
fs.readdirSync(dir).filter((f) => /^section-\d+\.json$/.test(f)).forEach((f) => JSON.parse(fs.readFileSync(path.join(dir, f))).lessons.forEach((les) => les.steps.forEach((st, i) => {
  const at = les.id + " step " + (i + 1);
  ["watch", "grow", "chart"].forEach((k) => {
    if (!st[k]) { return; }
    const chart = C.chartOf(st[k]);
    ok(F.check(chart).some((x) => !x.tip) === !!st[k].broken, at + ": the " + k + " flowchart has " + (st[k].broken ? "a mistake on purpose" : "no mistakes"));
    if (k === "grow") { ok(st.grow.why.length === chart.shapes.length, at + ": one reason for each symbol", chart.shapes.map((s) => s.text)); }
    if (k === "watch") { if (st.watch.scene) { ok(S.SCENES[st.watch.scene], at + ": scene"); } st.watch.tries.forEach((t) => { const l = C.frames(chart, t); ok(l.length && (st.watch.forever ? l.length === 400 && st.watch.forever <= 14 : st.watch.stuck ? l.some((x) => x.error) : !l.some((x) => x.error) && /finished/.test(l[l.length - 1].text)), at + ": try " + t.label, l[l.length - 1].text); }); }
  });
  if (st.type === "trace") {      // the table holds what the flowchart does. "ins" is not in the content, so look for the inputs in the first column that is an input
    const chart = C.chartOf(st.chart), ios = chart.shapes.filter((s) => /^INPUT/.test(s.text)).map((s) => st.columns.indexOf(s.text.slice(6))), ins = [];
    st.rows.forEach((x) => x.forEach((v, c) => { if (v && ios.includes(c) && ins.length < (/(REPEAT|WHILE|FOR)[^]*INPUT/.test(st.chart.code) ? 99 : ios.length)) { ins.push(isFinite(v) ? Number(v) : v); } }));      // values typed, from left to right
    ok(JSON.stringify(C.traceRows(C.frames(chart, { in: ins }), st.columns).rows.map((x) => x.map((v) => v || ""))) === JSON.stringify(st.rows.map((x) => x.map((v) => v || ""))), at + ": the trace table");
  }
  parts(st, at);
  if (!st.flow) { return; }
  tasks++;
  const flow = st.flow, right = C.chartOf({ code: flow.answer, sub: flow.sub }), start = flow.start ? (typeof flow.start === "string" ? C.chartOf({ code: flow.start, sub: flow.sub }) : F.clean(flow.start)) : { words: ["Yes", "No"], shapes: [], lines: [] };
  if (flow.without) { const gone = start.shapes.filter((s) => flow.without.includes(s.text)).map((s) => s.id); start.shapes = start.shapes.filter((s) => !gone.includes(s.id)); start.lines = start.lines.filter((l) => !gone.includes(l.from) && !gone.includes(l.to)); }
  ok(passes(C.mark(right, flow, st.checks)), at + ": the answer passes", why(C.mark(right, flow, st.checks)));
  ok(!passes(C.mark(start, flow, st.checks)), at + ": the start fails");
  ok(!flow.scene || S.SCENES[flow.scene], at + ": scene " + flow.scene);
  ok(st.solution.length === draw(flow.answer).shapes.length, at + ": the help has one line for each symbol");
})));

// Notes: every practice task starts wrong and has a solution that passes. Worksheets: every answer is possible and right
fs.readdirSync(dir).filter((f) => /^notes-\d+\.json$/.test(f)).forEach((f) => JSON.parse(fs.readFileSync(path.join(dir, f))).concepts.forEach((k) => k.practice.forEach((t) => {
  const at = f + " " + t.title, { flow, checks } = t.starter;
  if (!flow) { parts(t.starter, at); return; }
  tasks++;
  const start = !flow.start ? { words: ["Yes", "No"], shapes: [], lines: [] } : typeof flow.start === "string" ? C.chartOf({ code: flow.start, sub: flow.sub }) : F.clean(flow.start);
  if (flow.without) { const gone = start.shapes.filter((s) => flow.without.includes(s.text)).map((s) => s.id); start.shapes = start.shapes.filter((s) => !gone.includes(s.id)); start.lines = start.lines.filter((l) => !gone.includes(l.from) && !gone.includes(l.to)); }
  ok(passes(C.mark(C.chartOf(t.solution), flow, checks)), at + ": the solution passes", why(C.mark(C.chartOf(t.solution), flow, checks)));
  ok(!passes(C.mark(start, flow, checks)), at + ": the start fails");
  ok(!flow.scene || S.SCENES[flow.scene], at + ": scene");
})));
fs.readdirSync(dir).filter((f) => /^worksheet-\d+\.json$/.test(f)).forEach((f) => {
  const q = JSON.parse(fs.readFileSync(path.join(dir, f)));
  (q.draw || []).forEach((d) => { tasks++; const t = d.checks.map((type) => ({ type })); ok(passes(C.mark(draw(d.flow.answer), d.flow, t)), f + ": " + d.text); ok(!passes(C.mark(draw("Sit down"), d.flow, t)), f + ": a wrong flowchart fails"); });
  ok(q.order.steps.slice().sort().join() === q.order.shown.slice().sort().join() && q.order.steps.join() !== q.order.shown.join(), f + ": the same steps in another order");
  if (!q.gaps) {      // Section 6 of Flowcharts Advanced: stages to write, no flowcharts
    q.stages.forEach((d) => { tasks++; const right = C.stageRows(d.stages), want = d.stages.method === "binary" ? right[0] : right.slice(1).map((r) => [].concat(...r)); ok(!C.stageFault(d.stages, want.map((r) => r.map(String))), f + ": " + d.text); ok(C.stageFault(d.stages, want.map((r) => r.map(() => ""))), f + ": empty boxes fail"); });
    return;
  }
  ok((q.gaps.chart || draw(q.gaps.code)).shapes.length - 2 === q.gaps.right.length, f + ": one gap for each symbol");
  ok(!F.check(draw(q.follow.code)).some((x) => !x.tip), f + ": the flowchart to follow has no mistakes");
});
});
// The stages of a search and of a sort (part 5c): the approved examples of Section 6, then every small list against a plain sort and a plain search
const written = (o) => C.stageRows(o).map((r) => r.map((g) => g.join(" ")).join(" | ")).join(" > "), LOCKERS = [12, 19, 25, 34, 41, 56, 63], EIGHT = [38, 12, 50, 7, 21, 44, 3, 16];
[[{ method: "binary", list: LOCKERS, find: 41 }, "34 56 41"], [{ method: "binary", list: LOCKERS, find: 12 }, "34 19 12"], [{ method: "binary", list: LOCKERS, find: 34 }, "34"], [{ method: "binary", list: LOCKERS, find: 30 }, "34 19 25"],
  [{ method: "binary", list: [90, 77, 64, 50, 38, 21, 9], find: 38, down: true }, "50 21 38"], [{ method: "binary", list: [3, 7, 11, 18, 24, 30, 42, 55], find: 42 }, "18 30 42"],
  [{ method: "insertion", list: [6, 3, 8, 2, 5] }, "6 3 8 2 5 > 3 6 8 2 5 > 3 6 8 2 5 > 2 3 6 8 5 > 2 3 5 6 8"], [{ method: "insertion", list: [4, 9, 1, 7], down: true }, "4 9 1 7 > 9 4 1 7 > 9 4 1 7 > 9 7 4 1"],
  [{ method: "merge", list: [5, 2, 8, 1] }, "5 | 2 | 8 | 1 > 2 5 | 1 8 > 1 2 5 8"], [{ method: "merge", list: EIGHT }, "38 | 12 | 50 | 7 | 21 | 44 | 3 | 16 > 12 38 | 7 50 | 21 44 | 3 16 > 7 12 38 50 | 3 16 21 44 > 3 7 12 16 21 38 44 50"],
  [{ method: "merge", list: EIGHT, down: true, quick: true }, "38 | 12 | 50 | 7 | 21 | 44 | 3 | 16 > 38 12 | 50 7 | 44 21 | 16 3 > 50 38 12 7 | 44 21 16 3 > 50 44 38 21 16 12 7 3"]].forEach(([o, want]) => ok(written(o) === want, "stages: " + want, written(o)));
ok(/Not here\. But 19 is in place 6!/.test(C.stageFrames({ method: "binary", list: [34, 12, 63, 25, 56, 19, 41], find: 19 }).pop().text), "stages: a list that is not sorted");
for (let size = 2; size <= 6; size++) {
  for (let code = 0; code < 4 ** size; code += size < 6 ? 1 : 7) {
    const list = Array.from({ length: size }, (_, i) => Math.floor(code / 4 ** i) % 4);
    [false, true].forEach((down) => {
      const end = list.slice().sort((a, b) => down ? b - a : a - b);
      ["insertion", "merge"].forEach((method) => {
        const o = { method, list, down }, rows = C.stageRows(o).map((r) => r.flat()), mine = rows.slice(1).map((r) => r.map(String)), last = C.stageFrames(o).pop().cards;
        ok(rows[rows.length - 1].join() === end.join() && list.map((v, i) => [last[i].x, v]).sort((a, b) => a[0] - b[0]).map((x) => x[1]).join() === end.join(), "stages: " + method + " sorts " + list);
        ok(C.stageFault(o, mine) === null, "stages: the right stages of " + method + " pass " + list);
        mine[mine.length - 1][0] = "9";
        ok(C.stageFault(o, mine).row === mine.length - 1, "stages: the wrong stage is named " + list);
      });
      for (let find = 0; find < 4; find++) { ok(/^This is the value/.test(C.stageFrames({ method: "binary", list: end, find, down }).pop().text) === end.includes(find), "stages: binary search for " + find + " in " + end); }
    });
  }
}
console.log(n + " checks, " + tasks + " draw tasks, " + bad + " failed");
process.exit(bad ? 1 : 0);
