/* Runs every Excel course task in node: the starting sheet must fail its checks and the solution must pass them.
   Run: node scripts/test_excel_tasks.js [excel-course excel-igcse excel-advanced excel-expert] [--dump file.json]
   --dump writes each task's check results and every worked-out cell of every example sheet, so two versions of the engine can be compared
   (run it before and after a change to js/excel-course.js, then compare the two files). */
"use strict";
const fs = require("fs"), path = require("path"), ROOT = path.join(__dirname, "..");
const tabFile = path.join(ROOT, "js", "excel-tables.js");
if (fs.existsSync(tabFile)) { globalThis.ExcelTables = require(tabFile); }   // Excel tables (Excel Expert)
const entFile = path.join(ROOT, "js", "excel-entry.js");
if (fs.existsSync(entFile)) { globalThis.ExcelEntry = require(entFile); }   // fast data entry (Excel Expert)
const teamFile = path.join(ROOT, "js", "excel-team.js");
if (fs.existsSync(teamFile)) { globalThis.ExcelTeam = require(teamFile); }   // workbooks for a team (Excel Expert)
const arrFile = path.join(ROOT, "js", "excel-arrays.js"), arrays = fs.existsSync(arrFile) ? require(arrFile) : null;
if (arrays) { globalThis.ExcelArrays = arrays; }   // dynamic arrays (Excel Expert)
const fnFile = path.join(ROOT, "js", "excel-functions.js"), functions = fs.existsSync(fnFile) ? require(fnFile) : null;
if (functions) { globalThis.ExcelFunctions = functions; }   // LET, LAMBDA and working days (Excel Expert)
const auFile = path.join(ROOT, "js", "excel-audit.js"), audit = fs.existsSync(auFile) ? require(auFile) : null;
if (audit) { globalThis.ExcelAudit = audit; }   // find and fix errors (Excel Expert)
const wiFile = path.join(ROOT, "js", "excel-whatif.js"), whatif = fs.existsSync(wiFile) ? require(wiFile) : null;
if (whatif) { globalThis.ExcelWhatIf = whatif; }   // scenarios and Data Tables (Excel Expert)
const ppFile = path.join(ROOT, "js", "excel-pivot-plus.js"), pivotPlus = fs.existsSync(ppFile) ? require(ppFile) : null;
if (pivotPlus) { globalThis.ExcelPivotPlus = pivotPlus; }   // groups, Show Values As and calculated fields (Excel Expert)
const ddFile = path.join(ROOT, "js", "excel-pivot-dash.js"), pivotDash = fs.existsSync(ddFile) ? require(ddFile) : null;
if (pivotDash) { globalThis.ExcelPivotDash = pivotDash; }   // slicers, a second pivot table, chart styles and Show Details (Excel Expert)
const ecFile = path.join(ROOT, "js", "excel-expert-charts.js"), expertCharts = fs.existsSync(ecFile) ? require(ecFile) : null;
if (expertCharts) { globalThis.ExcelExpertCharts = expertCharts; }   // histogram, box and whisker and waterfall charts (Excel Expert)
const dsFile = path.join(ROOT, "js", "data-sheet.js"), dataFns = fs.existsSync(dsFile) ? require(dsFile) : null;
if (dataFns) { globalThis.ExcelDataFns = dataFns; }   // MEDIAN, PROPER, TEXT and others (Data Analysis Basic)
const advFile = path.join(ROOT, "js", "excel-advanced.js");
if (fs.existsSync(advFile)) { globalThis.ExcelAdvanced = require(advFile); }
const X = require(path.join(ROOT, "js", "excel-course.js"));
const VBA = require(path.join(ROOT, "js", "excel-vba.js"));
const args = process.argv.slice(2), at = args.indexOf("--dump"), dump = at >= 0 ? args.splice(at, 2)[1] : null;
const courses = args.length ? args : ["excel-course", "excel-igcse", "excel-advanced", "excel-expert", "data-course"].filter((c) => fs.existsSync(path.join(ROOT, "content", c)));

function start(sheet) {   // the state a sheet starts in, as buildSheet makes it
  const n = X.normSheet(sheet);
  const w = {}; for (let c = 1; c <= n.cols; c++) { const L = X.numToCol(c); w[L] = Number(n.widths[L]) || 84; }
  return { cells: Object.assign({}, n.cells), fmts: X.startFmts(sheet), flt: X.startFilter(sheet), chart: X.startChart(sheet), cf: n.cf, dv: n.dv, names: n.named, pg: X.startPage(sheet),
           widths: w, other: n.other, maxC: n.cols, maxR: n.rows, file: n.csv ? "csv" : "" };
}
function solve(sheet, lines) {
  const s = start(sheet);
  for (const line of lines) {
    const d = X.parseDataOps(line), f = X.parseFormatOps(line), m = /^\s*([A-Za-z]{1,3}\d+)\s*:\s?(.*)$/.exec(line);
    if (d.length) { if (d.some((x) => !x)) { throw new Error("not read: " + line); } X.applyDataOps(s, d); }
    else if (f.length) { X.applyFormatOps(s.fmts, f); }
    else if (m) { if (m[2] === "") { delete s.cells[m[1].toUpperCase()]; } else { s.cells[m[1].toUpperCase()] = m[2]; } }
    else { throw new Error("not read: " + line); }
  }
  return s;
}
const ex = (sheet, s) => ({ start: { cells: X.normSheet(sheet).cells, fmts: X.startFmts(sheet) }, filter: s.flt, chart: s.chart, cf: s.cf, dv: s.dv, pg: s.pg, widths: s.widths, file: s.file, names: s.names, other: s.other });
const values = (sheet) => { const n = X.normSheet(sheet), sh = X.makeSheet(n.cells, n.named, n.other), o = {}; Object.keys(n.cells).forEach((k) => { o[k] = X.display(sh.value(k)); }); return o; };

let tasks = 0, bad = 0; const out = {};
for (const course of courses) {
  globalThis.ExcelArrays = course === "excel-expert" ? arrays : null; globalThis.ExcelFunctions = course === "excel-expert" ? functions : null; globalThis.ExcelAudit = course === "excel-expert" ? audit : null; globalThis.ExcelWhatIf = course === "excel-expert" ? whatif : null; globalThis.ExcelPivotPlus = course === "excel-expert" || course === "data-course" ? pivotPlus : null; globalThis.ExcelPivotDash = course === "excel-expert" || course === "data-course" ? pivotDash : null; globalThis.ExcelDataFns = course === "data-course" ? dataFns : null;   // only the Excel Expert pages load it
  const dir = path.join(ROOT, "content", course);
  for (const file of fs.readdirSync(dir).filter((f) => /^section-\d+\.json$/.test(f))) {
    for (const les of JSON.parse(fs.readFileSync(path.join(dir, file), "utf8")).lessons) {
      les.steps.forEach((st, i) => {
        const id = `${course} ${file} ${les.id} step ${i + 1}`;
        if (st.sheet) { out[id + " values"] = values(st.sheet); }
        if (st.type !== "code") { return; }
        tasks++;
        let a, z;
        if (st.vba) {   // a box for VBA code (Excel Expert, Section 9)
          a = VBA.mark(st.checks, (st.vba.start || []).join("\n")); z = VBA.mark(st.checks, st.solution.join("\n"));
        } else if (st.sheet.adv) {
          const A = globalThis.ExcelAdvanced;
          a = A.mark(st.checks, A.start(st.sheet)); z = A.mark(st.checks, A.solve(st.sheet, st.solution));
        } else {
          const s0 = start(st.sheet), s1 = solve(st.sheet, st.solution);
          a = X.runChecks(st.checks, s0.cells, s0.fmts, ex(st.sheet, s0)); z = X.runChecks(st.checks, s1.cells, s1.fmts, ex(st.sheet, s1));
        }
        out[id] = [a, z];
        if (a.every((m) => m.ok)) { bad++; console.log("STARTER PASSES", id); }
        if (!z.every((m) => m.ok)) { bad++; console.log("SOLUTION FAILS", id, z.filter((m) => !m.ok)); }
      });
    }
  }
}
if (dump) { fs.writeFileSync(dump, JSON.stringify(out, null, 1)); }
console.log(tasks + " tasks, " + bad + " problems");
process.exit(bad ? 1 : 0);
