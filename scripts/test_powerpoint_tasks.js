// PowerPoint Basic: every task's starting slides fail its checks and every solution passes. Notes: each finished presentation is different from its start and
// keeps the locked boxes. Also: quiz letters, gap lines that fit a phone, and saved work that comes back the same.
// Usage: node scripts/test_powerpoint_tasks.js content/powerpoint-course/section-1.json [notes-1.json]
require("../js/powerpoint-igcse.js");   // before the editor: PowerPoint for IGCSE ICT (content/powerpoint-igcse) needs it, and PowerPoint Basic does not notice it
if (process.argv[2].includes("powerpoint-advanced")) require("../js/powerpoint-advanced.js");   // PowerPoint Advanced only
if (process.argv[2].includes("powerpoint-expert")) { require("../js/powerpoint-expert.js"); require("../js/powerpoint-vba.js"); }   // PowerPoint Expert only
const P = require("../js/powerpoint-course.js"), fs = require("fs");
let bad = 0, n = 0, letters = "";
const say = (...a) => { bad++; console.log("PROBLEM:", ...a); };
const file = f => JSON.parse(fs.readFileSync(f, "utf8"));
for (const les of file(process.argv[2]).lessons) les.steps.forEach((st, i) => {
  const where = `${les.id} step ${i + 1}`;
  if (st.type === "quiz") letters += "pos" in st ? "ABCD"[st.pos] : st.options[st.answer] === "False" ? "B" : "A";
  if (st.type === "fill") st.code.forEach(c => { if (c.replace(/\[\[|\]\]/g, "").length > 31) say("a gap line is too long for a phone:", where, c); });
  if (st.type !== "code") return;
  n++;
  const start = P.startSlides(st.deck), at = P.startAt(st.deck, start), begin = { slides: start, at, saved: P.startSaved(st.deck), shows: [], setup: st.deck.setup, adv: st.deck.ad };
  const first = P.runChecks(st.checks, begin);
  if (first.every(c => c.ok)) say("the start passes:", where);
  const sol = P.parseSolution(st.solution, start);
  if (sol.lost) say("the solution changes a locked box:", where);
  if (sol.save && !st.deck.save.folders.includes(sol.save.folder)) say("the folder is not in the list:", where);
  const end = { slides: sol.slides, at: sol.at, shows: sol.shows, ignored: sol.ignored, did: sol.did, saved: sol.save ? { ...sol.save, text: P.deckText(sol.slides) } : null, setup: st.deck.setup, adv: st.deck.ad };
  P.runChecks(st.checks, end).forEach((c, k) => { if (!c.ok) say("the solution fails:", where, st.checks[k].label, "->", c.message); });
  first.concat(P.runChecks(st.checks, { ...end, slides: end.slides.slice(0, 1), shows: [[2, 2, 2]], saved: null })).forEach(c => { if (/\{got\}|undefined|NaN/.test(c.message)) say("a message is not filled in:", where, c.message); });
  const code = P.writeEdits(end, start, begin.saved, at), back = P.readEdits(code, start);
  if (!back || !P.sameDeck(back.slides, end.slides) || P.writeEdits(back, start, begin.saved, at) !== code) say("saved work does not come back the same:", where);
  if (P.writeEdits(begin, start, begin.saved, at) !== "") say("the start is saved as a change:", where);
  console.log(`${first.filter(c => !c.ok).length}/${first.length} checks fail at the start - ${where}`);
});
if (/(.)\1\1/.test(letters)) say("three right answers in a row have the same letter:", letters);
console.log("quiz letters:", letters, "A B C D".split(" ").map(l => l + letters.split(l).length).map(x => x[0] + (x.slice(1) - 1)).join(" "));
if (process.argv[3]) for (const c of file(process.argv[3]).concepts) for (const p of c.practice) {
  n++;
  const s = P.startSlides(p.starter), e = P.startSlides(p.solution);
  if (P.sameDeck(s, e) && !p.starter.save && JSON.stringify(p.starter.ad) === JSON.stringify(p.solution.ad)) say("the notes solution is the same as the start:", c.id, p.title);
}
console.log(n, "tasks,", bad ? bad + " problems" : "all good");
process.exit(bad ? 1 : 0);
