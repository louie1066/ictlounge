// Word Expert: every task's starting page fails its checks, and its finished page passes them. The saved work of a finished page opens again as the same page.
// Notes: the solution is different from the start. Usage: node scripts/test_word_expert_tasks.js [section numbers]
const M = require("../js/word-igcse.js"), A = require("../js/word-advanced.js"), E = require("../js/word-expert.js"), V = require("../js/word-vba.js"), W = require("../js/word-course.js"), fs = require("fs"), path = require("path"), dir = path.join(__dirname, "../content/word-expert/");
let bad = 0, n = 0;
const say = (...a) => { bad++; console.log("PROBLEM:", ...a); };
const read = f => fs.existsSync(dir + f) ? JSON.parse(fs.readFileSync(dir + f, "utf8")) : null;
const nums = process.argv.slice(2).length ? process.argv.slice(2) : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
for (const s of nums) {
  const sec = read(`section-${s}.json`), notes = read(`notes-${s}.json`);
  if (!sec) continue;
  for (const les of sec.lessons) les.steps.forEach((st, i) => {
    if (st.type !== "code") return;
    n++;
    const where = `${les.id} step ${i + 1}`, start = W.startParas(st.doc), first = W.runChecks(st.checks, start, { saved: W.startSaved(st.doc), jobs: WordMore.startJobs(st.doc) });
    if (first.every(c => c.ok)) say("the start passes:", where);
    const f = WordMore.finished(st.finish), saved = f.save ? { ...f.save, text: WordMore.stamp(f.paras) } : W.startSaved(st.doc) ;
    W.runChecks(st.checks, f.paras, { saved, jobs: f.jobs }).forEach((c, k) => { if (!c.ok) say("the solution fails:", where, "|", st.checks[k].label, "->", c.message); });
    first.forEach((c, k) => { if (!c.ok && /\{got\}/.test(c.message)) say("{got} not filled", where, k); });
    if (f.save && !st.doc.save) say("saved, but the page has no save", where);
    if (f.save && !st.doc.save.folders.includes(f.save.folder)) say("the folder is not in the list", where);
    const back = W.readEdits(W.writeEdits(f.paras, f.save, [], null, f.jobs), []);
    if (!back || W.textOf(back.paras) !== W.textOf(f.paras) || W.looksOf(back.paras) !== W.looksOf(f.paras)) say("saved work changes", where);
    if (st.solution.some(l => !l)) say("an empty line in the solution", where);
  });
  if (notes) for (const c of notes.concepts) for (const p of c.practice) {
    n++;
    const a = W.startParas(p.starter), b = W.startParas(p.solution);
    if (W.textOf(a) === W.textOf(b) && W.looksOf(a) === W.looksOf(b) && !p.solution.saved && !p.solution.jobs) say("notes solution is the same as the start", c.id, p.title);
  }
}
console.log(n, "tasks,", bad ? bad + " problems" : "all good");
process.exit(bad ? 1 : 0);
