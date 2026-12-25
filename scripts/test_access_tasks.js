/* Access Basic: every task starts wrong and its solution passes; saved work comes back the same; the finished tables of the notes are right; quiz answers are spread out.
   Run: node scripts/test_access_tasks.js content/access-course/section-1.json content/access-course/notes-1.json */
"use strict";
const fs = require("fs"), path = require("path"), A = require("../js/access-course.js");
let n = 0, bad = 0;
function ok(good, label, extra) { n++; if (!good) { bad++; console.log("FAIL", label, extra === undefined ? "" : JSON.stringify(extra)); } }
const rows = (st) => st.tabs.map((t) => [t.name, t.key, t.fields.map((f) => [f.n, f.t, f.s, f.f, f.d, !!f.q, f.dv, f.vr, f.vt, f.li, !!f.lo]), t.rows.map((r) => r.v)]).concat(st.qs.map((q) => ["query", q.name, q.tb, q.cols]), st.fs.map((f) => ["form", f.name, f.of, f.title, f.lay, f.box]), st.rs.map((r) => ["report", r.name, r.of, r.title, r.box, r.grp, r.sort, r.tot, r.land])).concat(st.rel.map((r) => ["relationship", r.a, r.af, r.b, r.bf, r.e]));
process.argv.slice(2).forEach((file) => {
  const data = JSON.parse(fs.readFileSync(file, "utf8")), here = path.basename(file);
  (data.lessons || []).forEach((les) => {
    let run = [];
    les.steps.forEach((s, i) => {
      const id = here + " " + les.id + " step " + (i + 1);
      if (s.type === "quiz") {
        const place = s.options.length === 2 ? "tf" + s.answer : s.pos;
        ok(s.pos !== undefined || s.options.length === 2, id + ": pos is missing");
        run.push(place); ok(!(run.length > 2 && run.slice(-3).every((x) => x === place)), id + ": three answers in a row at the same letter");
        ok(!/\b(above|below|first option|last option|all of these|none of these)\b/i.test(s.options.join(" ")), id + ": position words");
        const lens = s.options.map((o) => o.length); ok(s.options.length === 2 || lens[s.answer] <= 1.9 * Math.max(...lens.filter((_, k) => k !== s.answer)), id + ": the right answer is much longer", lens);
      }
      if (s.type !== "code") { return; }
      const res = (st) => A.runChecks(s.checks, st, s.base), start = A.startState(s.base);
      ok(res(start).some((r) => !r.ok), id + ": the start should fail");
      res(start).forEach((r) => ok(!/\{got\}|undefined|null/.test(r.message), id + ": message", r.message));
      const end = A.parseSolution(s.solution.join("\n"), s.base), left = res(end).filter((r) => !r.ok);
      ok(!left.length, id + ": the solution should pass", left);
      const code = A.writeEdits(end, s.base), again = A.readEdits(code, s.base);
      ok(again && A.writeEdits(again, s.base) === code && !res(again).some((r) => !r.ok), id + ": saved work comes back");
      ok(A.writeEdits(start, s.base) === "" && A.readEdits(code, { ...s.base, tables: [{ ...(s.base.tables[0] || { name: "X", fields: [["A", "text"]] }), rows: [["other"]] }, ...s.base.tables.slice(1)] }) === null, id + ": nothing to save, and old work of a changed task");
      s.solution.forEach((_, k) => ok(res(A.parseSolution(s.solution.slice(0, k).join("\n"), s.base)).some((r) => !r.ok), id + ": passes before step " + (k + 1)));
    });
  });
  (data.concepts || []).forEach((c) => c.practice.forEach((t) => {
    ok(!t.do === !t.solution, here + " " + t.title + ": do and solution go together");
    if (!t.do) { return; }
    const got = rows(A.parseSolution(t.do.join("\n"), t.starter)), want = rows(A.startState(t.solution));
    want.forEach((w) => ok(got.some((g) => JSON.stringify(g) === JSON.stringify(w)), here + " " + t.title + ": the finished table", { got, want }));
    ok(JSON.stringify(rows(A.startState(t.starter))) !== JSON.stringify(want), here + " " + t.title + ": starts unfinished");
  }));
});
console.log(n - bad, "of", n, "passed");
process.exit(bad ? 1 : 0);
