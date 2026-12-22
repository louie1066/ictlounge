// Word Basic: every task's starting page fails its checks and every solution passes. Notes: each finished page can be reached (locked text kept)
// and differs from the start. Usage: node scripts/test_word_tasks.js content/word-course/section-1.json [notes-1.json]
const W = require("../js/word-course.js"), fs = require("fs");
let bad = 0, n = 0;
const say = (...a) => { bad++; console.log("PROBLEM:", ...a); };
const file = f => JSON.parse(fs.readFileSync(f, "utf8"));
for (const les of file(process.argv[2]).lessons) les.steps.forEach((st, i) => {
  if (st.type !== "code") return;
  n++;
  const where = `${les.id} step ${i + 1}`, start = W.startParas(st.doc);
  const first = W.runChecks(st.checks, start, { saved: W.startSaved(st.doc) });
  if (first.every(c => c.ok)) say("the start passes:", where);
  const sol = W.parseSolution(st.solution, start);
  if (sol.missing.length) say("the solution loses locked text", sol.missing, where);
  if (sol.save && !st.doc.save.folders.includes(sol.save.folder)) say("the folder is not in the list", where);
  const saved = sol.save ? { name: sol.save.name, folder: sol.save.folder, text: W.textOf(sol.paras) } : null;
  if (sol.select && !W.textOf(sol.paras).includes(sol.select)) say("the words to select are not on the page", where);
  W.runChecks(st.checks, sol.paras, { saved, selected: sol.select || "", jobs: sol.jobs }).forEach((c, k) => { if (!c.ok) say("the solution fails:", where, st.checks[k].label, "->", c.message); });
  if (st.doc.history && !st.doc.history.some(h => h.join("\n") !== W.textOf(start))) say("history has no other version", where);
  first.forEach((c, k) => { if (!c.ok && /\{got\}/.test(c.message)) say("{got} not filled", where, k); });
  console.log(`${first.filter(c => !c.ok).length}/${first.length} checks fail at the start - ${where}`);
});
if (process.argv[3]) for (const c of file(process.argv[3]).concepts) for (const p of c.practice) {
  n++;
  const s = W.startParas(p.starter), e = W.parseSolution(p.solution.paras.map(x => x.t || x), s);
  if (e.missing.length) say("notes solution loses locked text", c.id, p.title);
  if (W.textOf(s) === W.textOf(e.paras) && W.looksOf(s) === W.looksOf(W.startParas(p.solution)) && !p.starter.save) say("notes solution is the same as the start", c.id, p.title);
}
console.log(n, "tasks,", bad ? bad + " problems" : "all good");
process.exit(bad ? 1 : 0);
