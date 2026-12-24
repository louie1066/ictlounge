/* Tests js/excel-audit.js in node: arrows, Evaluate Formula, green triangles, watches and circular references. Run: node scripts/test_excel_audit.js */
"use strict";
const R = require("path").join(__dirname, "..", "js") + "/";
for (const [n, f] of [["ExcelEntry", "entry"], ["ExcelTables", "tables"], ["ExcelTeam", "team"], ["ExcelArrays", "arrays"], ["ExcelFunctions", "functions"], ["ExcelAudit", "audit"], ["ExcelAdvanced", "advanced"]]) { globalThis[n] = require(R + "excel-" + f + ".js"); }
const X = require(R + "excel-course.js"), A = globalThis.ExcelAdvanced, U = globalThis.ExcelAudit;
let bad = 0, n = 0;
const eq = (name, a, b) => { n++; a = JSON.stringify(a); b = JSON.stringify(b); if (a !== b) { bad++; console.log("FAIL", name, "\n  got ", a, "\n  want", b); } };
const ALL = ["trace", "steps", "errors", "watch", "loops"], book = (cells, kw) => Object.assign({ cells, cols: 11, rows: 14, adv: ALL }, kw);
const steps = (cells, k, kw) => U.steps(A.start(book(cells, kw)), k);
// Evaluate Formula
const V = { B2: "40", C2: "10", D2: "2", E2: "", F2: "Oak" };
eq("brackets first", steps({ ...V, A1: "=(B2+C2)*D2" }, "A1"), ["([B2]+C2)*D2", "(40+[C2])*D2", "[(40+10)]*D2", "50*[D2]", "[50*2]", "100"]);
eq("no brackets", steps({ ...V, A1: "=B2+C2*D2" }, "A1").slice(-3), ["40+[10*2]", "[40+20]", "60"]);
eq("sum", steps({ ...V, A1: "=SUM(B2:D2)*2" }, "A1"), ["[SUM(B2:D2)]*2", "[52*2]", "104"]);
eq("sum of cells", steps({ ...V, A1: "=SUM(B2,C2)" }, "A1"), ["[SUM(B2,C2)]", "50"]);
eq("if", steps({ ...V, A1: '=IF(B2>30,C2*2,D2/0)' }, "A1"), ["IF([B2]>30,C2*2,D2/0)", "IF([40>30],C2*2,D2/0)", "IF(TRUE,[C2]*2,D2/0)", "IF(TRUE,[10*2],D2/0)", "[IF(TRUE,20,D2/0)]", "20"]);
eq("if false", steps({ ...V, A1: '=IF(B2>90,"Big","Small")' }, "A1").slice(-2), ['[IF(FALSE,"Big","Small")]', '"Small"']);
eq("empty cell", steps({ ...V, A1: "=B2/E2" }, "A1"), ["[B2]/E2", "40/[E2]", "[40/0]", "#DIV/0!"]);
eq("error goes on", steps({ ...V, A1: "=B2/0", A2: "=A1+1" }, "A2"), ["[A1]+1", "[#DIV/0!+1]", "#DIV/0!"]);
eq("text", steps({ ...V, A1: "=F2*2" }, "A1"), ["[F2]*2", '["Oak"*2]', "#VALUE!"]); eq("minus, percent, $", steps({ ...V, A1: "=-$B$2*5%" }, "A1").slice(0, 3), ["-[$B$2]*5%", "[-40]*5%", "-40*[5%]"]);
eq("round", steps({ ...V, A1: "=ROUND(B2/3,1)" }, "A1"), ["ROUND([B2]/3,1)", "ROUND([40/3],1)", "[ROUND(13.33333333,1)]", "13.3"]);
eq("name", steps({ ...V, A1: "=B2*Rate" }, "A1", { named: { Rate: "D2" }, names: true }), ["[B2]*Rate", "40*[Rate]", "[40*2]", "80"]); eq("whole", steps({ ...V, A1: '=SWITCH(D2,2,"two","?")' }, "A1"), ['[SWITCH(D2,2,"two","?")]', '"two"']);
for (const f of ["=(B2+C2)*D2-B2/C2", "=IF(AND(B2>C2,C2>D2),ROUND(B2/3,2),0)", "=SUM(B2:D2)-MAX(B2:D2)*10%", "=(B2-C2)^2&F2", "=IFERROR(B2/E2,-1)", '=IF(E2="",7,8)', "=VLOOKUP(10,C2:D2,2,FALSE)"]) { const c = { ...V, A1: f }; eq("same answer " + f, steps(c, "A1").pop().replace(/^"|"$/g, ""), X.display(X.makeSheet(c).value("A1"))); }
// The project
const P = { K2: "25%", K3: "310", K4: "4", C10: "=SUM(C2:C9)", F10: "=SUM(F2:F8)", G10: "=SUM(G2:G9)", H10: "=SUM(H2:H10)", K6: "=F10", K7: "=C10", K8: "=K6/K5", K9: "=K6-K3/K4" };
[[3, 24, 0], [5, 30, 12], [6, 24, 8], [2, 30, 0], [7, 24, 15], [4, 36, 10], [8, 30, 0], [5, 24, 7]].forEach((r, i) => { const q = i + 2; P["C" + q] = String(r[0]); P["D" + q] = String(r[1]); P["E" + q] = String(r[2]); P["F" + q] = `=C${q}*D${q}+E${q}`; P["G" + q] = `=F${q}*$K$2`; P["H" + q] = `=F${q}-G${q}`; });
Object.assign(P, { C4: "'6", F6: "=C6*D6", G5: "20" });
const flags = (d) => { const f = U.flags(d, 0); return Object.keys(f).sort().map((k) => k + " " + f[k].title + (f[k].fix ? " -> " + f[k].fix.raw : "")); };
let d = A.start(book(P));
eq("project flags", flags(d), ["C4 Number Stored as Text -> 6", "F10 Formula Omits Adjacent Cells -> =SUM(F2:F9)", "F6 Inconsistent Formula -> =C6*D6+E6", "K8 Divide by Zero Error"]); eq("project loop", U.loops(d, 0), ["H10"]);
eq("project K9", U.steps(d, "K9"), ["[K6]-K3/K4", "1008-[K3]/K4", "1008-310/[K4]", "1008-[310/4]", "[1008-77.5]", "930.5"]);
d = A.solve(book(P), ["Convert C2:C9 to number", "F6: =C6*D6+E6", "F10: =SUM(F2:F9)", "G5: =F5*$K$2", "H10: =SUM(H2:H9)", "K8: =K6/K7", "K9: =(K6-K3)/K4"]); eq("project fixed", [flags(d), U.loops(d, 0)], [[], []]);
const see = (k) => X.display(X.makeSheet(d.sheets[0].cells, d.names).value(k)); eq("project values", ["C10", "F10", "G10", "H10", "K8", "K9"].map(see), ["40", "1150", "287.5", "862.5", "28.75", "210"]);
// More triangles
const fl = (cells, lines) => flags(A.solve(book(cells), lines || []));
eq("no pattern", fl({ A1: "1", A2: "2", A3: "3", B1: "=A1*2", B2: "=A2*3", B3: "=A3*4" }), []); eq("across", fl({ A1: "1", B1: "2", C1: "3", A2: "=A1*2", B2: "=B1+2", C2: "=C1*2" }), ["B2 Inconsistent Formula -> =B1*2"]);
eq("typed number", fl({ A1: "1", A2: "2", A3: "3", B1: "=A1*2", B2: "9", B3: "=A3*2" }), []); eq("omits above", fl({ A1: "5", A2: "6", A3: "7", A5: "=SUM(A2:A3)" }), ["A5 Formula Omits Adjacent Cells -> =SUM(A1:A3)"]); eq("another column", fl({ A1: "5", A2: "6", A3: "7", B5: "=SUM(A2:A3)" }), []);
eq("$ total", fl({ A1: "5", A2: "6", A3: "7", A5: "=AVERAGE($A$1:$A$2)*2" }), ["A5 Formula Omits Adjacent Cells -> =AVERAGE(A1:A3)*2"]);
eq("empty rule off", fl({ A1: "5", B1: "=A1*A2" }), []); eq("empty rule on", fl({ A1: "5", B1: "=A1*A2" }, ["Rule empty on"]), ["B1 Formula Refers to Empty Cells"]); eq("text off", fl({ A1: "'5" }, ["Rule text off"]), []);
eq("codes", fl({ A1: "'007", A2: "'Oak", A3: "'12a", A4: "'1,200" }), ["A1 Number Stored as Text -> 007", "A4 Number Stored as Text -> 1200"]);
d = A.solve(book({ A1: "'007" }), ["Ignore error A1"]); eq("ignored", flags(d), []); d = A.solve(book({ A1: "'007" }), ["Ignore error A1", "A1: '008"]); eq("ignored, then changed", flags(d).length, 1);
// Loops
eq("loops", U.loops(A.start(book({ A1: "=B1", B1: "=C1+1", C1: "=A1", D1: "=A1", E1: "=E1+1", F1: "=SUM(G1:G3)", G2: "=F1" })), 0), ["A1", "B1", "C1", "E1", "F1", "G2"]);
// Arrows
const edges = (cells, lines) => A.solve(book(cells), lines).sheets[0].au.edges.map((e) => e.from + ">" + e.to).sort().join(" "), W = { A1: "2", A2: "3", B1: "=A1*2", B2: "=A2*2", C1: "=SUM(B1:B2)", D1: "=C1+A1" };
eq("precedents", edges(W, ["Trace precedents D1"]), "A1>D1 C1>D1"); eq("two levels", edges(W, ["Trace precedents D1 x2"]), "A1>D1 B1:B2>C1 C1>D1"); eq("three levels", edges(W, ["Trace precedents D1 x3"]), "A1>B1 A1>D1 A2>B2 B1:B2>C1 C1>D1");
eq("dependents", edges(W, ["Trace dependents A1"]), "A1>B1 A1>D1"); eq("dependents 2", edges(W, ["Trace dependents A1 x2"]), "A1>B1 A1>D1 B1>C1"); eq("remove", edges(W, ["Trace dependents A1", "Remove arrows"]), "");
for (const l of ["Trace precedents A1", "Trace precedents D1 x4", "Trace dependents D1", "Ignore error A1", "Evaluate A1", "Delete watch A1", "Convert A1:A2 to number"]) { let e = ""; try { A.solve(book(W), [l]); } catch (x) { e = "refused"; } eq(l, e, "refused"); }
// Two sheets and watches
const two = book({ A1: "5", B1: "=A1*Rates!B2", C1: "=Orders!A1" }, { names: true, named: { Rate: "Rates!B2" }, other: { name: "Rates", tab: "Orders", edit: true, cells: { B2: "3" } }, state: { watch: ["B1", "Rates!B2"] } });
eq("watch start", A.start(two).watch, [{ s: 0, k: "B1" }, { s: 1, k: "B2" }]); eq("other sheet", A.solve(two, ["Trace precedents B1"]).sheets[0].au.edges.map((e) => e.from), ["A1", "Rates!B2"]); eq("own name", A.solve(two, ["Trace dependents A1"]).sheets[0].au.edges.map((e) => e.to), ["B1", "C1"]);
eq("evaluate over sheets", U.steps(A.start(two), "B1"), ["[A1]*Rates!B2", "5*[Rates!B2]", "[5*3]", "15"]);
const mark = (sheet, lines, c) => { const m = A.mark([Object.assign({ cell: "A1", fail: "{got}" }, c)], A.solve(sheet, lines))[0]; return m.ok ? "" : m.message; };
eq("watching", mark(two, ["Delete watch B1", "Add watch A1"], { type: "watching", is: ["A1", "Rates!B2"] }), ""); eq("watching too many", mark(two, [], { type: "watching", is: ["B1"] }), "B2 should not be in the Watch Window");
eq("traced", mark(book(W), ["Trace precedents D1"], { type: "traced", cell: "D1", dir: "precedents", levels: 2 }), "Level 2 of the arrows for D1 does not show yet"); eq("traced ok", mark(book(W), ["Trace precedents D1 x2"], { type: "traced", cell: "D1", dir: "precedents", levels: 2 }), "");
eq("arrows go", mark(book(W), ["Trace precedents B1", "B1: =A2*2"], { type: "traced", cell: "B1", dir: "precedents" }), "There are no arrows for the precedents of B1 yet");
eq("evaluated", [mark(book(W), ["Evaluate D1"], { type: "evaluated", cell: "D1" }), mark(book(W), [], { type: "evaluated", cell: "D1" })], ["", "You have not gone through all the steps of D1 yet"]);
eq("no triangle", mark(book(P), [], { type: "no_triangle", cell: "F2:F10" }), "F6 has a problem: Inconsistent Formula"); eq("no loop", mark(book(P), [], { type: "no_loop" }), "Circular References: H10");
console.log(bad ? bad + " bad of " + n : "all ok (" + n + ")");
process.exit(bad ? 1 : 0);
