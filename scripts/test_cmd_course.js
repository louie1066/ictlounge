/* Tests every task and example of the Command Prompt course on the practice PC, without a browser. Expected: 0 problems.
   Run: node scripts/test_cmd_course.js [section number ...]   (CMD_OUT=folder looks there for the three course folders)
   A task: Submit must fail before anything is typed, and pass with the solution. No solution line may give an error (unless the check says "any").
   An example: no line may give an error, unless the step has "error_ok": true. */
const fs = require("fs"), path = require("path"), C = require("../js/cmd-run.js");
const content = process.env.CMD_OUT || path.join(__dirname, "../content"), only = process.argv.slice(2);
let bad = 0, tasks = 0, examples = 0;
const say = (...a) => { bad++; console.log("PROBLEM", ...a); };
["cmd-course", "cmd-course-2", "cmd-course-3"].flatMap((c) => fs.readdirSync(path.join(content, c)).filter((f) => /^section-\d+\.json$/.test(f) && (!only.length || only.includes(f.match(/\d+/)[0]))).map((f) => [c, f])).forEach(([c, f]) => {
  JSON.parse(fs.readFileSync(path.join(content, c, f), "utf8")).lessons.forEach((les) => les.steps.forEach((s, i) => {
    const where = `${f} ${les.id} step ${i + 1} "${s.title || s.ask}":`, words = JSON.stringify(s);
    if (/[\u2013\u2014]/.test(words)) { say(where, "has a long dash"); }
    if (s.terms && s.html.includes("<!--term-->") && (s.html.match(/<!--term-->/g).length !== s.terms.length)) { say(where, "number of cards and term markers differ"); }
    if (s.type === "code") {
      tasks++;
      const t = { checks: s.checks, solution: s.solution, cmd: s.cmd }, empty = C.mark(t, C.machine(s.cmd));
      if (empty.every((m) => m.ok)) { say(where, "passes before anything is typed"); }
      empty.forEach((m, k) => { if (m.ok && s.checks.length > 1 && !s.checks[k].given) { say(where, `check ${k + 1} (${s.checks[k].label}) is already true at the start (add given=True if that is meant)`); } });
      const m = C.solve(t);
      if (m.state !== "ready") { say(where, "the PC still waits for an answer at the end:", m.ask.text); }
      C.mark(t, m).forEach((r, k) => { if (!r.ok) { say(where, `solution fails check ${k + 1}: ${s.checks[k].label}\n` + m.text().slice(-900)); } });
      m.history.forEach((h) => { if (!h.ok && !s.error_ok) { say(where, "error in the solution at:", h.line); } });
      if (s.cmd.edit && !s.cmd.run) { say(where, 'a file task needs "run"'); }
      if (s.cmd.edit) { s.solution.forEach((l) => { if (l.length > 44) { say(where, `file line of ${l.length} characters:`, l); } }); }
    } else if (s.code && s.type !== "fill") {
      examples++;
      const m = C.machine(s.cmd);
      if (s.cmd && s.cmd.edit) { C.solve({ solution: s.code, cmd: s.cmd }, m); } else { s.code.forEach((l) => { while (m.state === "wait") { m.answer(""); } m.type(l); }); }
      while (m.state === "wait") { m.answer(""); }
      if (m.state !== "ready" && !(s.cmd && s.cmd.asks)) { say(where, "example waits for an answer:", m.ask.text); }
      m.history.forEach((h) => { if (!h.ok && !s.error_ok) { say(where, "error in the example at:", h.line); } });
    }
  }));
});
console.log(`${tasks} tasks, ${examples} examples, ${bad} problems`);
process.exit(bad ? 1 : 0);
