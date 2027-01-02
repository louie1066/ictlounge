/* Tests every task and example of the Linux courses on the practice computer, without a browser. Expected: 0 problems.
   Run: node scripts/test_linux_course.js [section number ...]   (LINUX_OUT=folder looks there for the three course folders)
   A task: Submit must fail before anything is typed, and pass with the solution. No solution line may give an error (unless the step has "error_ok": true).
   An example: no line may give an error, unless the step has "error_ok": true.
   Scope: a command or an option may only be used in examples and solutions after the lesson that teaches it (its name is in the text or the cheat sheet of this or an earlier lesson). */
const fs = require("fs"), path = require("path"), L = require("../js/linux-run.js");
const content = process.env.LINUX_OUT || path.join(__dirname, "../content"), only = process.argv.slice(2).map(Number);
let bad = 0, tasks = 0, examples = 0, known = ""; const ids = new Set();
const say = (...a) => { bad++; console.log("PROBLEM", ...a); };
const files = ["linux-course", "linux-course-2", "linux-course-3"].flatMap((c) => (fs.existsSync(path.join(content, c)) ? fs.readdirSync(path.join(content, c)) : []).filter((f) => /^section-\d+\.json$/.test(f)).map((f) => [c, f, Number(f.match(/\d+/)[0])])).sort((a, b) => a[2] - b[2]);
const text = (s) => String(s || "").replace(/<[^>]+>/g, " ").replace(/&gt;/g, ">").replace(/&lt;/g, "<").replace(/&amp;/g, "&");
// While a section is not written yet: LINUX_SPEC=the lesson plan (.md) tells what the missing sections before it teach
const spec = process.env.LINUX_SPEC ? fs.readFileSync(process.env.LINUX_SPEC, "utf8").split(/^## Section /m).slice(1) : [];
files.forEach(([c, f, number]) => {
  spec.forEach((t) => { const k = parseInt(t, 10); if (k < number && !files.some((x) => x[2] === k)) { known += " " + t.replace(/`/g, " "); } });
  const on = !only.length || only.includes(number);
  JSON.parse(fs.readFileSync(path.join(content, c, f), "utf8")).lessons.forEach((les) => {
    if (ids.has(c + les.id)) { say(f, les.id, "is used twice"); } ids.add(c + les.id);
    les.steps.forEach((s) => { known += " " + text(s.html) + " " + text(s.after) + " " + (s.cheat || []).map((x) => x.code).join(" ") + " " + (s.terms || []).map((x) => x.eg || "").join(" ") + " " + (s.type === "learn" && s.code ? s.code.join(" ") : ""); });
    if (!on) { return; }
    les.steps.forEach((s, i) => {
      const where = `${f} ${les.id} step ${i + 1} "${s.title || s.ask}":`, words = JSON.stringify(s);
      if (/[\u2013\u2014]/.test(words)) { say(where, "has a long dash"); }
      if (s.terms && ((s.html + (s.after || "")).match(/<!--term-->/g) || []).length !== s.terms.length) { say(where, "number of cards and term markers differ"); }
      if (s.type === "fill") { s.code.forEach((l) => { if (!/\[\[/.test(l) && s.code.every((x) => !/\[\[/.test(x))) { say(where, "has no blank"); } }); const t = s.code.flatMap((l) => [...l.matchAll(/\[\[(.+?)\]\]/g)].map((k) => k[1])); (s.extra || []).forEach((x) => { if (t.includes(x)) { say(where, "the extra word is also an answer:", x); } }); }
      if (s.type === "quiz" && new Set(s.options).size !== s.options.length) { say(where, "has the same option twice"); }
      if (s.image && !fs.existsSync(path.join(__dirname, "../images", s.image.src))) { say(where, "picture is missing:", s.image.src); }
      const lines = s.type === "code" ? s.solution : s.type === "learn" && s.code ? s.code : [];
      lines.filter((l) => !/^[»^]|^q$|^#/.test(l)).forEach((l) => {   // is every command and option taught?
        l.replace(/'[^']*'|"[^"]*"/g, " ").split(/\s+|[|;&()]+/).filter(Boolean).forEach((w) => { if ((L.COMMANDS[w] && !(" " + known + " ").includes(w)) || (/^-{1,2}[A-Za-z][\w-]*$/.test(w) && !known.includes(w) && !(/^-[A-Za-z]{2,}$/.test(w) && Array.from(w.slice(1)).every((o) => known.includes("-" + o))))) { say(where, "uses something that was not taught:", w, "in", l); } });
      });
      if (s.type === "code") {
        tasks++;
        const t = { checks: s.checks, solution: s.solution, cmd: s.cmd }, empty = L.mark(t, L.machine(s.cmd));
        if (empty.every((m) => m.ok)) { say(where, "passes before anything is typed"); }
        empty.forEach((m, k) => { if (m.ok && !s.checks[k].given) { say(where, `check ${k + 1} (${s.checks[k].label}) is already true at the start (add given=True if that is meant)`); } });
        const m = L.solve(t);
        if (m.state !== "ready") { say(where, "the computer still waits at the end:", m.state, JSON.stringify(m.ask)); }
        L.mark(t, m).forEach((r, k) => { if (!r.ok) { say(where, `solution fails check ${k + 1}: ${s.checks[k].label}\n` + m.text().slice(-900)); } });
        m.history.forEach((h) => { if (!h.ok && !s.error_ok) { say(where, "error in the solution at:", h.line, "\n" + m.text().slice(-400)); } });
        const again = L.machine(s.cmd); again.load(m.save()); L.mark(t, again).forEach((r, k) => { if (!r.ok) { say(where, `check ${k + 1} fails after saving and loading`); } });
        if (s.cmd.edit && !s.cmd.run) { say(where, 'a script task needs "run"'); }
        if (s.cmd.edit) { s.solution.forEach((l) => { if (l.length > 60) { say(where, `script line of ${l.length} characters:`, l); } }); }
      } else if (s.code && s.type !== "fill") {
        examples++;
        const m = L.machine(s.cmd && s.cmd.edit ? Object.assign({}, s.cmd, { file: s.code }) : s.cmd);
        if (s.cmd && s.cmd.edit) { L.solve({ solution: s.code, cmd: s.cmd }, m); } else { L.drive(m, s.code); }
        if (m.state !== "ready") { say(where, "example waits for an answer:", JSON.stringify(m.ask)); }
        m.history.forEach((h) => { if (!h.ok && !s.error_ok) { say(where, "error in the example at:", h.line, "\n" + m.text().slice(-400)); } });
      }
    });
  });
});
console.log(`${tasks} tasks, ${examples} examples, ${bad} problems`);
process.exit(bad ? 1 : 0);
