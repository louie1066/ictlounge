/* Tests the AI course content with the practice AI, without a browser. Expected: 0 problems.
   Run: node scripts/test_ai_course.js [section number ...]   (AI_OUT=folder looks there for the section files)
   A task: fails before anything is done, passes with the solution, and fails for a poor attempt (a lazy message, and the step's "poor" list).
   A Try it example: Nibble knows every line (unless the step has "unknown_ok": true). A section: the lesson pattern of the design spec. */
const fs = require("fs"), path = require("path"), cp = require("child_process"), os = require("os");
const A = require("../js/ai-run.js");
const root = path.join(__dirname, ".."), dir = process.env.AI_OUT || path.join(root, "content/ai-course"), only = process.argv.slice(2);
let bad = 0, tasks = 0, examples = 0;
const say = (...a) => { bad++; console.log("PROBLEM", ...a); };
const passes = (t, m) => A.mark(t, m).every((r) => r.ok);

/* Python tasks: the screen uses Skulpt, here the same code runs in real python3 */
function python(code) {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), "aipy-")), f = path.join(d, "main.py");
  fs.writeFileSync(f, code);
  const r = cp.spawnSync("python3", ["-I", f], { encoding: "utf8", input: "bye\n".repeat(20), timeout: 5000 });
  fs.rmSync(d, { recursive: true, force: true });
  return { code, output: r.stdout || "", error: r.status === 0 ? "" : (r.stderr || "stopped").trim().split("\n").pop() };
}
function play(ai, list) {
  const m = A.machine(ai);
  [].concat(list || []).forEach((x) => {
    if (typeof x === "string") { if (ai.mode === "python") { m.act("ran", python(x)); } else { m.send(x); } return; }
    if (x.act === "ran" && x.data.output === undefined) { m.act("ran", python([].concat(x.data.code).join("\n"))); return; }
    const res = m.act(x.act, x.data);
    if (!res.ok && x.act !== "ran") { say(`action ${x.act} ${JSON.stringify(x.data)} was refused: ${res.say}`); }
  });
  return m;
}

const files = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => /^section-\d+\.json$/.test(f) && (!only.length || only.includes(f.match(/\d+/)[0]))) : [];
if (!files.length) { say("no section files found in", dir); }
files.forEach((f) => {
  const lessons = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")).lessons, n = f.match(/\d+/)[0];
  const all = lessons.flatMap((l) => l.steps), count = (t) => all.filter((s) => s.type === t).length;
  if (count("fill") < 1 || count("quiz") < 6 || count("code") < 4) { say(f, `needs 1 fill, 6 quizzes and 4 tasks; has ${count("fill")}, ${count("quiz")}, ${count("code")}`); }
  const last = lessons[lessons.length - 1], lq = last.steps.filter((s) => s.type === "quiz").length;
  if (last.title !== `Section ${n} Quiz and Project` || lq < 5 || lq > 6 || last.steps.filter((s) => s.type === "code").length !== 1) { say(f, "the last lesson needs the title, 5 or 6 quizzes and 1 project task"); }
  lessons.forEach((les) => {
    if (les.steps.length < 5 || les.steps.length > 9) { say(f, les.id, `has ${les.steps.length} steps (5 to 9)`); }
    les.steps.forEach((s, i) => {
      const where = `${f} ${les.id} step ${i + 1} "${s.title || s.ask}":`, words = JSON.stringify(s);
      if (/[\u2013\u2014]/.test(words)) { say(where, "has a long dash"); }
      if (/\b(12|13|twelve|thirteen) topics\b/i.test(words)) { say(where, "states the number of topics"); }
      if (s.terms && (s.html.match(/<!--term-->/g) || []).length && s.html.match(/<!--term-->/g).length !== s.terms.length) { say(where, "number of cards and term markers differ"); }
      [].concat(s.code || [], (s.cheat || []).map((c) => c.code)).forEach((l) => { if (l.length > 30) { say(where, `code line of ${l.length} characters:`, l); } });
      if (s.image && !(fs.existsSync(path.join(root, "images", s.image.src)) && s.image.alt)) { say(where, "picture or alt text missing:", s.image.src); }
      if (s.type === "code") {
        tasks++;
        const t = { checks: s.checks, solution: s.solution, ai: s.ai }, start = A.mark(t, A.machine(s.ai));
        start.forEach((r, k) => { if (r.ok && !s.checks[k].given) { say(where, `check ${k + 1} (${s.checks[k].label}) is already true at the start`); } });
        const m = play(s.ai, s.solution);
        A.mark(t, m).forEach((r, k) => { if (!r.ok) { say(where, `solution fails check ${k + 1}: ${s.checks[k].label}\n` + m.log.map((x) => x.who + ": " + x.text).join("\n").slice(-900)); } });
        const lazy = s.ai.mode === "sort" ? [(s.ai.cards || []).map((c, k) => ({ act: "put", data: { card: c.id === undefined ? k : c.id, box: s.ai.boxes[0] } }))] : s.ai.mode && s.ai.mode !== "chat" ? [] : [["hello"], ["asdf"]];
        lazy.concat(s.poor || []).forEach((p) => { if (passes(t, play(s.ai, p))) { say(where, "a poor attempt passes:", JSON.stringify(p)); } });
      } else if (s.code && s.type !== "fill") {
        examples++;
        const m = A.machine(s.ai || {});
        if ((s.ai || {}).mode === "python") { const r = python(s.code.join("\n")); if (r.error) { say(where, "the example has an error:", r.error); } }
        else { s.code.forEach((l) => { const r = m.send(l); if (r && r.picked === "unknown" && !s.unknown_ok) { say(where, "Nibble does not know:", l); } }); }
      }
    });
  });
});
console.log(`${files.length} sections, ${tasks} tasks, ${examples} examples, ${bad} problems`);
process.exit(bad ? 1 : 0);
