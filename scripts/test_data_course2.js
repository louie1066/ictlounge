/* Runs every SQL task of Data Analysis Intermediate in the site's own engine (sql.js) with the real marking code (js/sql-run.js). Run: node scripts/test_data_course2.js
   Each solution must pass every check, each starter must fail at least one, and every example and notes solution must run. Slow queries are listed. */
const fs = require("fs"), path = require("path"), zlib = require("zlib"), vm = require("vm");
const ROOT = path.resolve(__dirname, ".."), J = f => JSON.parse(fs.readFileSync(path.join(ROOT, "content/data-course-2", f), "utf8"));
const box = { console }; box.self = box; vm.createContext(box);
vm.runInContext(fs.readFileSync(path.join(ROOT, "js/sql-run.js"), "utf8"), box);
const SR = box.SqlRun, dir = path.join(ROOT, "js/vendor/sqljs");
const file = n => n === "bikes" ? zlib.gunzipSync(fs.readFileSync(path.join(ROOT, "files/data-course-2/bikes.db.gz"))) : fs.readFileSync(path.join(ROOT, "files/sql-course", n + ".db"));
console.warn = () => {};
require(path.join(dir, "sql-wasm.js"))({ locateFile: f => path.join(dir, f), print: () => {}, printErr: () => {} }).then(SQL => {
  const big = new SQL.Database(file("bikes")), raw = {};
  big.run("PRAGMA query_only = 1");
  let bad = 0, runs = 0;
  const say = (...a) => { bad++; console.log("BAD", ...a); };
  function run(name, code) {
    const db = name === "bikes" ? big : new SQL.Database(Uint8Array.from(raw[name] = raw[name] || file(name))), sets = [], out = { error: null, last: null, after: {}, tries: {}, saidNo: {}, works: {}, triggers: 0, tables: {}, views: {}, indexes: [] };
    const t = Date.now(); runs++;
    if (SR.blocked(code)) { out.error = { message: "blocked " + SR.blocked(code) }; return out; }
    try {
      for (const st of db.iterateStatements(code)) { const c = st.getColumnNames(), rows = []; while (st.step()) { rows.push(st.get()); } if (c.length) { sets.push({ columns: c, rows }); } }
      out.last = sets[sets.length - 1] || null;
      const v = db.exec("SELECT name FROM sqlite_master WHERE type = 'view'");
      (v[0] ? v[0].values : []).forEach(r => { out.views[r[0].toLowerCase()] = db.exec("SELECT name FROM pragma_table_info('" + r[0] + "')")[0].values.map(x => x[0].toLowerCase()); });
    } catch (e) { out.error = { message: String(e.message || e) }; }
    if (Date.now() - t > 1500) { console.log("slow", Date.now() - t, "ms", code.slice(0, 60).replace(/\n/g, " ")); }
    if (db !== big) { db.close(); }
    return out;
  }
  for (let n = 1; n <= 10; n++) {
    if (!fs.existsSync(path.join(ROOT, `content/data-course-2/section-${n}.json`))) { continue; }
    for (const l of J(`section-${n}.json`).lessons) for (const s of l.steps) {
      const db = s.db || l.db || "bikes", at = `${n} ${l.id} | ${s.title || s.ask}`;
      if (s.type === "code") {
        const sol = s.solution.join("\n"), goal = run(db, sol), start = s.starter.join("\n");
        SR.mark(s.checks, sol, goal, goal).forEach(r => { if (!r.ok) { say(at, "solution:", r.message, goal.error); } });
        if (SR.mark(s.checks, start, run(db, start), goal).every(r => r.ok)) { say(at, "the starter passes"); }
      } else if (s.code) {
        const r = run(db, s.code.join("\n").replace(/\[\[|\]\]/g, ""));
        if (r.error) { console.log("stops (must be a planned error):", at, "|", r.error.message); }
      }
    }
    for (const c of J(`notes-${n}.json`).concepts) {
      for (const code of [c.example.code, ...c.practice.map(p => p.solution)]) { const r = run(c.db || "bikes", code.join("\n")); if (r.error) { say(n, c.id, r.error.message, code[0]); } }
    }
  }
  console.log(runs, "runs,", bad, "problems");
  process.exit(bad ? 1 : 0);
});
