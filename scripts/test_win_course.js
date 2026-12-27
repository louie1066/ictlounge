/* Tests every task and practice desktop of the Windows 11 course on the practice PC, without a browser. Expected: 0 problems.
   Run: node scripts/test_win_course.js [section number ...]   (WIN_OUT=folder looks there for the section files)
   A task: every check set must fail before anything is done, and pass after win.do. No action in win.do or win.before may
   fail. No single check may be true at the start, unless the check has "given": true.
   A practice desktop (a learn step with "win") must start without errors. Every lesson needs a quiz, a desktop or a task,
   and a Remember box on its last learn step. */
const fs = require("fs"), path = require("path"), W = require(process.env.WIN_OUT ? "../js/pc-lab.js" : "../js/win-run.js");   // WIN_OUT=content/computer-course: Computer Basics, with its activities
const dir = process.env.WIN_OUT || path.join(__dirname, "../content/windows-course"), only = process.argv.slice(2);
let bad = 0, tasks = 0, examples = 0, lessons = 0;
const say = (...a) => { bad++; console.log("PROBLEM", ...a); };
const starts = (where, pc) => pc.startBad.forEach((b) => say(where, `the start fails at ${b.name} ${JSON.stringify(b.args)}: ${b.message}`));
const files = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => /^section-\d+\.json$/.test(f) && (!only.length || only.includes(f.match(/\d+/)[0]))) : [];
if (!files.length) { say("no section files found in", dir); }
files.forEach((f) => {
  JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")).lessons.forEach((les) => {
    lessons++;
    const at = `${f} ${les.id}`;
    if (/[\u2013\u2014]/.test(JSON.stringify([les.title, les.summary]))) { say(at, "title or summary has a long dash"); }
    if (!les.steps.some((s) => s.type === "quiz")) { say(at, "has no quiz"); }
    if (!les.steps.some((s) => s.type === "code" || (s.type === "learn" && s.win))) { say(at, "has no practice desktop or task"); }
    const last = les.steps.filter((s) => s.type === "learn").pop();
    if (!last || !last.remember || !last.remember.length) { say(at, "the last learn step has no Remember box"); }
    les.steps.forEach((s, i) => {
      const where = `${at} step ${i + 1} "${s.title || s.ask}":`;
      if (/[\u2013\u2014]/.test(JSON.stringify(s))) { say(where, "has a long dash"); }
      const marks = ((s.html || "").match(/<!--term-->/g) || []).length, terms = (s.terms || []).length;
      if (marks !== terms) { say(where, `${terms} cards but ${marks} term markers`); }
      try {
        if (s.type === "code") {
          tasks++;
          if (!Array.isArray(s.solution) || !s.solution.length || !s.solution.every((l) => typeof l === "string" && l.trim())) { say(where, '"solution" must be a list of steps'); }
          if (!s.win || !s.checks || !s.checks.length) { say(where, 'a task needs "win" and "checks"'); return; }
          const fresh = W.machine(s.win);
          starts(where, fresh);
          const before = W.mark(s, fresh);
          if (before.every((m) => m.ok)) { say(where, "passes before anything is done"); }
          before.forEach((m, k) => { if (m.ok && !s.checks[k].given) { say(where, `check ${k + 1} (${s.checks[k].label}) is already true at the start (add "given": true if that is meant)`); } });
          s.checks.forEach((c, k) => { if (!c.label || !c.fail) { say(where, `check ${k + 1} needs "label" and "fail"`); } });
          const pc = W.solve(s);
          pc.bad.forEach((b) => say(where, `win.do action ${b.i + 1} ${b.name} ${JSON.stringify(b.args)} fails: ${b.message}`));
          W.mark(s, pc).forEach((r, k) => { if (!r.ok) { say(where, `after win.do, check ${k + 1} still fails: ${s.checks[k].label}`); } });
        } else if (s.type === "learn" && s.win) {
          examples++;
          starts(where, W.machine(s.win));
        }
      } catch (e) { say(where, "crashed:", e.message); }
    });
  });
});
console.log(`${lessons} lessons, ${tasks} tasks, ${examples} practice desktops, ${bad} problems`);
process.exit(bad ? 1 : 0);
