/* Tests js/excel-entry.js in node: number format codes, Fill Series, Flash Fill and the Rules Manager. Run: node scripts/test_excel_entry.js */
"use strict";
const R = require("path").join(__dirname, "..", "js") + "/";
globalThis.ExcelEntry = require(R + "excel-entry.js"); globalThis.ExcelTables = require(R + "excel-tables.js"); globalThis.ExcelAdvanced = require(R + "excel-advanced.js");
const X = require(R + "excel-course.js"), A = globalThis.ExcelAdvanced, E = globalThis.ExcelEntry;
let bad = 0;
const eq = (n, a, b) => { a = JSON.stringify(a); b = JSON.stringify(b); if (a !== b) { bad++; console.log("FAIL", n, "\n  got ", a, "\n  want", b); } };
const f = (v, code) => X.fmtValue(v, { nf: "custom", code }, "");
// Codes. The expected texts are what Excel's TEXT function gives
[[7, "000", "007"], [101, "000", "101"], [1500, "#,##0", "1,500"], [1234567.891, "#,##0.00", "1,234,567.89"], [0, "#,##0", "0"], [0, "#,###", ""], [5, '0 "kg"', "5 kg"], [101, '"Job "000', "Job 101"], [7, '"Job "000', "Job 007"],
 [0, '0;-0;"None"', "None"], [-4, '0;-0;"None"', "-4"], [4, '0;-0;"None"', "4"], [-4, "0;(0)", "(4)"], [-4, "#,##0", "-4"], [8.9, "#.000", "8.900"], [0.5, "#.00", ".50"], [8.9, "#.##", "8.9"], [8, "#.##", "8."], [0.256, "0.0%", "25.6%"],
 [12000, "0,", "12"], [2.675, "0.00", "2.68"], [5551234, "000-0000", "555-1234"], [1234, "00000", "01234"], [1234, "0,000", "1,234"], [12, "0,000", "0,012"], [-1500, '#,##0;"-"#,##0', "-1,500"], ["Closed", '0;-0;"None"', "Closed"], ["Ana", '0;-0;0;"Name: "@', "Name: Ana"],
 [3, '"Room "0', "Room 3"], [250, "$#,##0", "$250"], [-0.2, "0", "0"], [46381, "dd/mm/yyyy", "25/12/2026"], [46381, 'd "of" mmmm', "25 of December"], [0.5, "hh:mm", "12:00"], [3, "", "3"]].forEach(([v, c, w]) => eq(`code ${v} ${c}`, c ? f(v, c) : X.fmtValue(v, {}, ""), w));
["0 kg", "[Red]0", "0;0;0;@;0", '0 "kg', "# ?/?", "0.0.0", "0@"].forEach((c) => eq("bad code " + c, X.parseFormatOps("Format A1: Custom " + c)[0].ops[0], null));
eq("no split at commas", X.parseFormatOps("Format A2:A6: Custom #,##0")[0].ops, [{ custom: "#,##0" }]);
// Fill Series
const S = (cells, o = {}) => Object.assign({ cols: 6, rows: 12, adv: ["series", "flash"], bold: ["A1", "B1", "C1", "D1"], cells }, o);
const run = (sh, l) => { const d = A.solve(sh, l), s = d.sheets[0]; return { d, s, c: s.cells, col: (L, a = 1, z = 12) => Array.from({ length: z - a + 1 }, (_, i) => s.cells[L + (a + i)] || "").join("|").replace(/\|+$/, "") }; };
const err = (sh, l) => { try { run(sh, l); return ""; } catch (e) { return e.message; } };
eq("linear", run(S({ A1: "5" }), ["Fill series A1: Columns, Linear, step 5, stop 30"]).col("A"), "5|10|15|20|25|30");
eq("stop between", run(S({ A1: "5" }), ["Fill series A1: Columns, Linear, step 5, stop 22"]).col("A"), "5|10|15|20");
eq("down", run(S({ A1: "10" }), ["Fill series A1: Columns, Linear, step -2, stop 0"]).col("A"), "10|8|6|4|2|0");
eq("growth", run(S({ A1: "2" }), ["Fill series A1:A5: Columns, Growth, step 2"]).col("A"), "2|4|8|16|32");
eq("half", run(S({ A1: "80" }), ["Fill series A1: Columns, Growth, step 0.5, stop 10"]).col("A"), "80|40|20|10");
eq("decimals", run(S({ A1: "0.1" }), ["Fill series A1:A4: Columns, Linear, step 0.1"]).col("A"), "0.1|0.2|0.3|0.4");
const row = run(S({ A1: "1" }), ["Fill series A1: Rows, Linear, step 2, stop 7"]).c; eq("rows", [row.A1, row.B1, row.C1, row.D1, row.E1], ["1", "3", "5", "7", undefined]);
eq("weekday", run(S({ A1: "07/01/2027" }), ["Fill series A1:A4: Columns, Weekday, step 1"]).col("A"), "07/01/2027|08/01/2027|11/01/2027|12/01/2027");
eq("month", run(S({ A1: "31/01/2027" }), ["Fill series A1:A4: Columns, Month, step 1"]).col("A"), "31/01/2027|28/02/2027|31/03/2027|30/04/2027");
eq("day stop", run(S({ A1: "01/02/2027" }), ["Fill series A1: Columns, Day, step 7, stop 16/02/2027"]).col("A"), "01/02/2027|08/02/2027|15/02/2027");
[["empty", {}, "Fill series A1:A4: Columns, Linear, step 1", /empty/], ["text", { A1: "x" }, "Fill series A1:A4: Columns, Linear, step 1", /text/], ["no stop", { A1: "1" }, "Fill series A1: Columns, Linear, step 1", /stop value/], ["wrong way", { A1: "10" }, "Fill series A1: Columns, Linear, step 1, stop 2", /below 0/],
 ["no room", { A1: "1" }, "Fill series A1: Columns, Linear, step 1, stop 100", /no room/], ["zero", { A1: "1" }, "Fill series A1:A3: Columns, Linear, step 0", /same/]].forEach(([n, c, l, re]) => eq("series " + n, re.test(err(S(c), [l])), true));
// Flash Fill
const N = { A1: "Name", A2: "Ana Reyes", A3: "Ben Okoro", A4: "Cara Lind", B1: "Out" };
const ff = (more, l) => run(S(Object.assign({}, N, more)), l || ["Flash fill B2"]).col("B", 2, 6);
eq("first", ff({ B2: "Ana" }), "Ana|Ben|Cara"); eq("last", ff({ B2: "Reyes" }), "Reyes|Okoro|Lind"); eq("swap", ff({ B2: "Reyes, Ana" }), "Reyes, Ana|Okoro, Ben|Lind, Cara");
eq("initials", ff({ B2: "AR" }), "AR|BO|CL"); eq("initial dot", ff({ B2: "A. Reyes" }), "A. Reyes|B. Okoro|C. Lind"); eq("upper", ff({ B2: "REYES" }), "REYES|OKORO|LIND");
eq("mail", ff({ B2: "ana.reyes@club.org" }), "ana.reyes@club.org|ben.okoro@club.org|cara.lind@club.org");
const three = { A5: "Dev Raj Patel" };
eq("wrong guess", ff(Object.assign({ B2: "Reyes" }, three)), "Reyes|Okoro|Lind|Raj"); eq("second example", ff(Object.assign({ B2: "Reyes", B5: "Patel" }, three)), "Reyes|Okoro|Lind|Patel");
eq("digits", run(S({ A1: "Code", A2: "HNY-250", A3: "WAX-90", B1: "g", B2: "250" }), ["Flash fill B2"]).col("B", 2, 4), "250|90");
eq("join", run(S({ A1: "First", B1: "Last", C1: "Full", A2: "Ana", B2: "Reyes", A3: "Ben", B3: "Okoro", C2: "Ana Reyes" }), ["Flash fill C2"]).col("C", 2, 4), "Ana Reyes|Ben Okoro");
eq("none", /pattern/.test(err(S(Object.assign({}, N, { B2: "zzz" })), ["Flash fill B3"])), true); eq("no example", /first answer/.test(err(S(N), ["Flash fill B2"])), true);
eq("preview", E.guess({ cells: Object.assign({}, N, { B2: "Ana", B3: "" }), fmts: { A1: { b: true } } }, {}, "B3", { cols: 6, rows: 12 }), { B3: "Ben", B4: "Cara" });
eq("in a table", run(S(Object.assign({}, N, { B2: "Ana" }), { bold: [], adv: ["tables", "flash"], tables: { People: { box: "A1:B4" } }, filter: { box: "A1:B4" } }), ["Flash fill B2"]).col("B", 1, 6), "Out|Ana|Ben|Cara");
// Rules
const C = S({ A1: "T", A2: "120", A3: "60", A4: "20", B2: "Yes" }, { cond: true, adv: ["manage"], cf: [{ range: "A2:A4", op: "gt", v: 50, style: "yellow" }, { range: "A2:A4", op: "gt", v: 100, style: "green" }] });
const look = (l, is, more = {}) => A.mark([Object.assign({ type: "coloured", cell: "A2:A4", is, fail: "{got}" }, more)], A.solve(C, l))[0].message;
eq("order wrong", look([], ["yellow", "yellow", ""]), ""); eq("order right", look(["Rule 2: move up"], ["green", "yellow", ""]), ""); eq("deleted", look(["Rule 1: delete"], ["green", "", ""]), "");
eq("edited", look(["Rule 1: greater than 10 (red)", "Rule 1: applies to A3:A4"], ["green", "red", "red"]), ""); eq("try", look(["Rule 2: move up"], ["green", "yellow", ""], { try: [{ set: { A4: "101" }, is: ["green", "yellow", "green"] }] }), "");
eq("stop", look(["Highlight A2:A4: formula =$B2=\"Yes\" (red)", "Rule 1: formula =$B2=\"Yes\" (none)"], ["yellow", "yellow", ""]), ""); eq("stop on", look(["Highlight A2:A4: formula =$B2=\"Yes\" (red)", "Rule 1: formula =$B2=\"Yes\" (none)", "Rule 1: stop on"], ["", "yellow", ""]), "");
eq("kept", X.startCf({ cf: [{ range: "A2:A4", op: "gt", v: 1, style: "none", stop: true }] }), [{ range: "A2:A4", op: "gt", v: 1, style: "none", stop: true }]);
eq("top", /top already/.test(err(C, ["Rule 1: move up"])), true);
console.log(bad ? bad + " bad" : "all ok");
process.exit(bad ? 1 : 0);
