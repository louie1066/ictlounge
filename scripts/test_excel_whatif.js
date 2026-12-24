/* Tests js/excel-whatif.js in node: Data Tables, scenarios and summaries. Run: node scripts/test_excel_whatif.js */
"use strict";
const path = require("path"), J = (f) => path.join(__dirname, "..", "js", f);
for (const [n, f] of [["ExcelEntry", "entry"], ["ExcelTables", "tables"], ["ExcelTeam", "team"], ["ExcelArrays", "arrays"], ["ExcelFunctions", "functions"], ["ExcelAudit", "audit"], ["ExcelWhatIf", "whatif"], ["ExcelAdvanced", "advanced"]]) { globalThis[n] = require(J("excel-" + f + ".js")); }
const A = globalThis.ExcelAdvanced, X = require(J("excel-course.js"));
let n = 0, bad = 0;
function is(name, got, want) { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { bad++; console.log("FAIL", name, "\n  got ", JSON.stringify(got), "\n  want", JSON.stringify(want)); } }
function fails(name, sheet, lines, part) { let why = ""; try { A.solve(sheet, lines); } catch (e) { why = e.message; } is(name, why.indexOf(part) !== -1 || why, true); }
const two = (v) => typeof v === "number" ? Number(v.toFixed(2)) : X.display(v);
const PLAN = { B3: "26000", B4: "6000", B5: "=B3-B4", B6: "7.5%", B7: "4", B8: "=PMT(B6/12,B7*12,-B5)", B9: "=B8*B7*12-B5", B11: "45", B12: "40", B13: "1150", B14: "=B11*B12-B13-B8", C1: "x" };
const GRID = { D2: "=B8", E2: "3", F2: "4", G2: "5", D3: "6.5%", D4: "7.5%", D5: "8.5%" };
const sheet = (cells, more) => Object.assign({ cells, cols: 8, rows: 16, adv: ["scen", "dtable"], open: ["B6", "B11", "B12", "E3", "E4", "E5", "F3", "F4", "F5", "G3", "G4", "G5"] }, more || {});
const read = (d, box) => { const s = d.sheets[0], h = X.makeSheet(s.cells, d.names); return keys(box).map((k) => two(h.value(k))); };
function keys(box) { const m = /^([A-Z])(\d+):([A-Z])(\d+)$/.exec(box), out = []; for (let r = +m[2]; r <= +m[4]; r++) { for (let c = m[1].charCodeAt(0); c <= m[3].charCodeAt(0); c++) { out.push(String.fromCharCode(c) + r); } } return out; }

// Data Tables
const DT = "Data Table D2:G5: row input B7, column input B6", ANS = [612.98, 474.30, 391.32, 622.12, 483.58, 400.76, 631.35, 492.97, 410.33];
let d = A.solve(sheet({ ...PLAN, ...GRID }), [DT]);
is("two inputs", read(d, "E3:G5"), ANS);
is("the raw formula", d.sheets[0].cells.F4, "=TABLE(B7,B6)");
is("the sheet did not change", read(d, "B6:B8"), [0.07, 4, 483.58]);
is("other input", read(A.solve(sheet({ ...PLAN, ...GRID }), [DT, "B6: 9%"]), "E3:G5"), ANS);
is("one input, down", read(A.solve(sheet({ ...PLAN, E2: "=B8", F2: "=B9", D3: "6.5%", D4: "9%" }), ["Data Table D2:F4: column input B6"]), "E3:F4"), [474.30, 2766.35, 497.70, 3889.64]);
is("one input, across", read(A.solve(sheet({ ...PLAN, D3: "=B14", E2: "36", F2: "54" }), ["Data Table D2:F3: row input B11"]), "E3:F3"), [-193.58, 526.42]);
is("with names", read(A.solve(sheet({ ...PLAN, B8: "=PMT(Rate/12,B7*12,-B5)", ...GRID }, { names: true, named: { Rate: "B6" } }), [DT]), "E3:G5"), ANS);
is("with LET", read(A.solve(sheet({ ...PLAN, B8: "=LET(monthly,B6/12,PMT(monthly,B7*12,-B5))", ...GRID }), [DT]), "E3:G5"), ANS);
is("an error in one value", read(A.solve(sheet({ ...PLAN, ...GRID, E2: "0" }), [DT]), "E3:F3"), ["#NUM!", 474.30]);
is("swapped", read(A.solve(sheet({ ...PLAN, ...GRID }), ["Data Table D2:G5: row input B6, column input B7"]), "E3:E3")[0] > 1000, true);
is("used in a formula", read(A.solve(sheet({ ...PLAN, ...GRID }), [DT, "H3: =MIN(E3:G5)"]), "H3:H3"), [391.32]);
fails("too small", sheet({ ...PLAN, ...GRID }), ["Data Table D2:D5: column input B6"], "Select the whole table");
fails("input inside", sheet({ ...PLAN, ...GRID }), ["Data Table D2:G5: row input E2"], "not valid");
fails("clear a part", sheet({ ...PLAN, ...GRID }), [DT, "Clear contents F4"], "part of a data table");
is("clear all", read(A.solve(sheet({ ...PLAN, ...GRID }), [DT, "Clear contents E3:G5"]), "E3:G3"), ["", "", ""]);
is("done again", read(A.solve(sheet({ ...PLAN, ...GRID }), ["Data Table D2:G5: row input B6, column input B7", DT]), "E3:G5"), ANS);
fails("a task cell in the way", sheet({ ...PLAN, ...GRID, F4: "5" }, { open: [] }), [DT], "part of the task");
is("no answers without the file", (() => { globalThis.ExcelWhatIf = null; const v = X.display(X.makeSheet({ A1: "=TABLE(B1,)" }).value("A1")); globalThis.ExcelWhatIf = require(J("excel-whatif.js")); return v; })(), "#NAME?");

// Scenarios
const S3 = ["Scenario Quiet month: B11:B12 = 36, 38", "Scenario Normal month: B11:B12 = 45, 40", "Scenario Busy month: B11:B12 = 54, 42"];
d = A.solve(sheet({ ...PLAN }), S3);
is("Add does not change the sheet", read(d, "B11:B12"), [45, 40]);
is("Show", read(A.solve(sheet({ ...PLAN }), S3.concat("Show scenario quiet month")), "B11:B14"), [36, 38, 1150, -265.58]);
d = A.solve(sheet({ ...PLAN }, { named: { Sessions: "B11", Money_left: "B14" }, names: true, fmt: { B14: { nf: "number", dp: 2, sep: true } } }), S3.concat("Scenario summary of B14"));
let r = d.sheets[0].wi.sum[0];
is("summary", r.rows.map((x) => [x.lab, x.now, x.vals.length]), [["Sessions", "45", 3], ["$B$12", "40", 3], ["Money_left", "166.42", 3]]);
is("summary numbers", r.rows[2].nums.map(two), [-265.58, 166.42, 634.42]);
const mark = (lines, checks, more) => A.mark(checks, A.solve(sheet({ ...PLAN, ...GRID }, more), lines)).map((x) => x.ok);
const SUM = { type: "scenario_summary", cell: "B14", label: "", fail: "{got}" };
is("fresh", mark(S3.concat("Scenario summary of B14"), [SUM]), [true]);
is("out of date after a new rate", mark(S3.concat("Scenario summary of B14", "B6: 9%"), [SUM]), [false]);
is("a new summary", mark(S3.concat("Scenario summary of B14", "B6: 9%", "Scenario summary of B14"), [SUM]), [true]);
is("Show does not make it old", mark(S3.concat("Scenario summary of B14", "Show scenario Busy month"), [SUM]), [true]);
const Q = { type: "scenario", cell: "B11:B12", name: "Quiet month", is: [36, 38], label: "", fail: "{got}" };
is("scenario checks", [mark(S3, [Q]), mark(["Scenario Quiet month: B11:B12 = 36, 39"], [Q]), mark(["Scenario Quiet month: B11 = 36"], [Q]), mark([], [Q])], [[true], [false], [false], [false]]);
is("edit with a line", mark(["Scenario Quiet month: B11:B12 = 1, 1", S3[0]], [Q]), [true]);
is("shown and gone", mark(S3.concat("Show scenario Busy month", "Delete scenario Quiet month"), [{ type: "scenario_shown", cell: "B11", name: "Busy month", label: "", fail: "" }, { type: "scenario_gone", cell: "B11", name: "Quiet month", label: "", fail: "" }]), [true, true]);
is("table checks", [["B7", "B6"], ["B6", "B7"], ["", "B6"]].map(([row, col]) => mark([DT], [{ type: "data_table", cell: "E3:G5", row, col, label: "", fail: "" }])[0]), [true, false, false]);
fails("a formula as a changing cell", sheet({ ...PLAN }), ["Scenario A: B14 = 5"], "holds a formula");
fails("33 cells", sheet({ ...PLAN }), ["Scenario A: H1:H33 = " + Array(33).fill(1).join(", ")], "at most 32");
is("32 cells", A.solve(sheet({ ...PLAN }), ["Scenario A: H1:H32 = " + Array(32).fill(1).join(", ")]).sheets[0].wi.scen.length, 1);
fails("a result that is not a formula", sheet({ ...PLAN }), S3.concat("Scenario summary of B11"), "must hold a formula");
fails("nothing to compare", sheet({ ...PLAN }), ["Scenario summary of B14"], "no scenarios");
is("two separate cells", read(A.solve(sheet({ ...PLAN }, { open: ["B3", "B7"] }), ["Scenario Small: B3,B7 = 18000, 3", "Show scenario Small"]), "B5:B7"), [12000, 0.07, 3]);
is("starts with a state", A.start(sheet({ ...PLAN }, { state: { wi: { scen: [{ n: "A", by: "B11:B12", v: ["1", "2"] }], sum: ["B14"] } } })).sheets[0].wi.sum[0].rows.length, 3);
console.log(bad ? bad + " of " + n + " failed" : "all ok (" + n + ")");
process.exit(bad ? 1 : 0);
