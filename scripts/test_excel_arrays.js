/* Tests js/excel-arrays.js in node: whole-range formulas, spilling, D2#, FILTER, SORT, SORTBY, UNIQUE, SEQUENCE and RANDARRAY. Run: node scripts/test_excel_arrays.js */
"use strict";
const R = require("path").join(__dirname, "..", "js") + "/";
globalThis.ExcelEntry = require(R + "excel-entry.js"); globalThis.ExcelTables = require(R + "excel-tables.js"); globalThis.ExcelTeam = require(R + "excel-team.js"); globalThis.ExcelArrays = require(R + "excel-arrays.js"); globalThis.ExcelAdvanced = require(R + "excel-advanced.js");
const X = require(R + "excel-course.js"), A = globalThis.ExcelAdvanced;
let bad = 0, n = 0;
const eq = (name, a, b) => { n++; a = JSON.stringify(a); b = JSON.stringify(b); if (a !== b) { bad++; console.log("FAIL", name, "\n  got ", a, "\n  want", b); } };
const see = (cells, box, names, other) => { const s = X.makeSheet(cells, names, other), b = X.boxOf(box), out = []; for (let r = b.r1; r <= b.r2; r++) { const row = []; for (let c = b.c1; c <= b.c2; c++) { const k = X.numToCol(c) + r; row.push((cells[k] || "") === "" && !s.spill(k) ? "" : X.display(s.value(k))); } out.push(row.join("|")); } return out.join(" / "); };
const D = { A1: "Item", B1: "Days", C1: "Rate", A2: "Drill", B2: "3", C2: "12", A3: "Saw", B3: "2", C3: "15", A4: "Drill", B4: "5", C4: "10", A5: "Ladder", B5: "1", C5: "20" };
const w = (o) => Object.assign({}, D, o);
// One formula, many cells
eq("multiply", see(w({ D2: "=B2:B5*C2:C5" }), "D2:D6"), "36 / 30 / 50 / 20 / ");
eq("one value for all", see(w({ D2: "=B2:B5*2", E2: "=-B2:B5", F2: "=B2:B5%" }), "D2:F5"), "6|-3|0.03 / 4|-2|0.02 / 10|-5|0.05 / 2|-1|0.01");
eq("plain range", see(w({ E1: "=A1:C2" }), "E1:G2"), "Item|Days|Rate / Drill|3|12"); eq("join", see(w({ D2: '=A2:A5&"!"' }), "D2:D5"), "Drill! / Saw! / Drill! / Ladder!");
eq("grid", see({ A2: "1", A3: "2", B1: "10", C1: "20", B2: "=A2:A3*B1:C1" }, "B2:C3"), "10|20 / 20|40"); eq("too short", see(w({ D2: "=B2:B5*C2:C4" }), "D2:D5"), "36 / 30 / 50 / #N/A");
eq("text error", see(w({ D1: "=B1:B3*2" }), "D1:D3"), "#VALUE! / 6 / 4"); eq("empty is 0", see({ B1: "5", D1: "=B1:B3" }, "D1:D3"), "5 / 0 / 0");
eq("IF", see(w({ D2: '=IF(B2:B5>2,"Long","Short")' }), "D2:D5"), "Long / Short / Long / Short"); eq("ROUND", see(w({ D2: "=ROUND(C2:C5*1.15,0)" }), "D2:D5"), "14 / 17 / 12 / 23");
eq("IFERROR", see(w({ D1: '=IFERROR(B1:B3*2,"-")' }), "D1:D3"), "- / 6 / 4"); eq("LEFT", see(w({ D2: "=LEFT(A2:A5,2)" }), "D2:D5"), "Dr / Sa / Dr / La");
eq("VLOOKUP", see(w({ E2: "Saw", E3: "Ladder", F2: "=VLOOKUP(E2:E3,A2:C5,3,FALSE)" }), "F2:F3"), "15 / 20"); eq("SUMIFS", see(w({ E2: "Drill", E3: "Saw", F2: "=SUMIFS(B2:B5,A2:A5,E2:E3)" }), "F2:F3"), "8 / 2");
eq("inside SUM", see(w({ E1: "=SUM(B2:B5*C2:C5)", E2: "=MAX(B2:B5*C2:C5)", E3: "=SUM((A2:A5=\"Drill\")*B2:B5)", E4: "=AND(B2:B5>2)" }), "E1:E4"), "136 / 50 / 8 / FALSE");
eq("INDEX of an array", see(w({ E1: '=INDEX(FILTER(A2:A5,B2:B5>1),2)', E2: '=COUNTA(FILTER(A2:A5,B2:B5>1))', E3: '=SUMIF(B2:B5*1,">1")' }), "E1:E3"), "Saw / 3 / #VALUE!");
// The # sign
eq("hash", see(w({ D2: "=B2:B5*C2:C5", E1: "=SUM(D2#)", F2: "=D2#*2", G1: "=B2#", G2: "=SUMIFS(D2#,A2:A5,\"Drill\")", G3: "=SUM($D$2#)", G4: "=D2#+D3" }), "E1:G5"), "136||#REF! / |72|86 / |60|136 / |100|#SPILL! / |40|".replace("|100|#SPILL!", "|100|66").replace("/ |40|", "/ |40|60"));
eq("hash moves", X.shiftFormula("=SUM(D2#)*$E$1", 1, 1), "=SUM(E3#)*$E$1"); eq("chain upwards", see(w({ F1: "=SUM(G2#)", G2: "=H2#+1", H2: "=B2:B5" }), "F1:G5"), "15| / |4 / |3 / |6 / |2");
eq("not a formula", see(w({ E1: "=B2:B5#" }), "E1:E2"), "#NAME? / ");
// #SPILL!
eq("blocked", see(w({ D2: "=B2:B5*2", D4: "x", E1: "=SUM(D2#)" }), "D2:E5"), "#SPILL!| / | / x| / |".replace("/ | / x|", "/ | / x|"));
eq("blocked words", X.makeSheet(w({ D2: "=B2:B5*2", D4: "x" })).block("D2").why, "D4"); eq("two want one", see(w({ E2: "=B2:B4", D3: "=B2:C2" }), "D2:E4"), "|3 / #SPILL!|2 / |5");
eq("typed over", see(w({ D2: "=B2:B5*2", D3: "=1" }), "D2:D5"), "#SPILL! / 1 /  / ");
eq("circular self", see(w({ D2: "=B2:B5*D2:D5" }), "D2:D3"), "0 / "); eq("circular below", see(w({ D2: "=B2:B5*D4" }), "D2:D3"), "0 / "); eq("circular pair", see(w({ D2: "=E2#*1", E2: "=D2#*1" }), "D2:E2").indexOf("NaN"), -1);
eq("circular by a cell", see(w({ D2: "=B2:B5*F1", F1: "=D3" }), "D2:D2"), "0"); eq("reads its row", see(w({ D6: "=SUM(B2:B5*C2:C5)" }), "D6:D6"), "136");
// FILTER
const F = (f, box) => see(w({ E2: f }), box || "E2:G6");
eq("filter", F('=FILTER(A2:C5,A2:A5="drill")'), "Drill|3|12 / Drill|5|10 / || / || / ||"); eq("if empty", F('=FILTER(A2:C5,A2:A5="Axe","None")', "E2:F3"), "None| / |"); eq("calc", F('=FILTER(A2:C5,A2:A5="Axe")', "E2:F2"), "#CALC!|");
eq("and", F('=FILTER(A2:A5,(A2:A5="Drill")*(B2:B5>3))', "E2:E3"), "Drill / "); eq("or", F('=FILTER(A2:A5,(A2:A5="Drill")+(B2:B5=1))', "E2:E5"), "Drill / Drill / Ladder / ");
eq("AND inside", F('=FILTER(A2:C5,AND(A2:A5="Drill",B2:B5>3),"None")', "E2:E2"), "#VALUE!"); eq("wrong size", F("=FILTER(A2:C5,B2:B4>1)", "E2:E2"), "#VALUE!"); eq("text test", F("=FILTER(A2:C5,A2:A5)", "E2:E2"), "#VALUE!");
eq("columns", F("=FILTER(A1:C3,A1:C1<>\"Days\")", "E2:G4"), "Item|Rate| / Drill|12| / Saw|15|"); eq("sum of filter", F('=SUM(FILTER(B2:B5,A2:A5="Drill"))', "E2:E2"), "8"); eq("one part", F("=FILTER(A2:A5)", "E2:E2"), "#N/A");
eq("empty cell shows 0", see({ A1: "a", A2: "b", B1: "5", D1: '=FILTER(A1:B2,A1:A2<>"")' }, "D1:E2"), "a|5 / b|0"); eq("filter of a spill", see(w({ D2: "=B2:B5*C2:C5", F2: "=FILTER(D2#,D2#>30)" }), "F2:F4"), "36 / 50 / ");
eq("transpose", see(w({ E1: "=TRANSPOSE(A1:C2)" }), "E1:F3"), "Item|Drill / Days|3 / Rate|12"); eq("transpose a filter", see(w({ E1: "=TRANSPOSE(FILTER(A2:B5,A2:A5=\"Drill\"))" }), "E1:F2"), "Drill|Drill / 3|5");
eq("unknown", F("=SORTED(A2:A5)", "E2:E2"), "#NAME?");
// SORT and SORTBY
eq("sort", F("=SORT(A2:C5)"), "Drill|3|12 / Drill|5|10 / Ladder|1|20 / Saw|2|15 / ||"); eq("sort by 3 down", F("=SORT(A2:C5,3,-1)", "E2:G5"), "Ladder|1|20 / Saw|2|15 / Drill|3|12 / Drill|5|10");
eq("sort errors", [F("=SORT(A2:C5,4)", "E2:E2"), F("=SORT(A2:C5,1,2)", "E2:E2"), F("=SORT(A2:C5,0)", "E2:E2"), F("=SORT()", "E2:E2")].join(), "#VALUE!,#VALUE!,#VALUE!,#N/A");
eq("sort across", F("=SORT(B2:C3,1,-1,TRUE)", "E2:F3"), "12|3 / 15|2"); eq("sort order", see({ A1: "b", A2: "", A3: "10", A4: "TRUE", A5: "A", A6: "9", C1: "=SORT(A1:A6)", D1: "=SORT(A1:A6,,-1)" }, "C1:D6"), "9|TRUE / 10|b / A|A / b|10 / TRUE|9 / 0|0");
eq("sort left out", F("=SORT(A2:C5,,-1)", "E2:G3"), "Saw|2|15 / Ladder|1|20"); eq("source stays", F("=SORT(A2:C5)", "A2:A5"), "Drill / Saw / Drill / Ladder");
eq("sortby", F("=SORTBY(A2:A5,C2:C5,-1)", "E2:E5"), "Ladder / Saw / Drill / Drill"); eq("sortby two", F("=SORTBY(A2:C5,A2:A5,1,B2:B5,-1)", "E2:G3"), "Drill|5|10 / Drill|3|12"); eq("sortby length", F("=SORTBY(A2:A5,C2:C4,-1)", "E2:E2"), "#VALUE!");
eq("sortby worked out", F("=SORTBY(A2:A5,B2:B5*C2:C5,-1)", "E2:E5"), "Drill / Drill / Saw / Ladder"); eq("sort a filter", F('=SORT(FILTER(A2:B5,B2:B5>1),2)', "E2:F4"), "Saw|2 / Drill|3 / Drill|5");
// UNIQUE
eq("unique", F("=UNIQUE(A2:A5)", "E2:E5"), "Drill / Saw / Ladder / "); eq("once", F("=UNIQUE(A2:A5,,TRUE)", "E2:E4"), "Saw / Ladder / "); eq("nested", F("=SORT(UNIQUE(A2:A5))", "E2:E4"), "Drill / Ladder / Saw");
eq("unique case and space", see({ A1: "Drill", A2: "drill", A3: "Drill ", A4: "5", A5: "'5", C1: "=UNIQUE(A1:A5)" }, "C1:C5"), "Drill / Drill  / 5 / 5 / "); eq("none once", see({ A1: "a", A2: "A", C1: "=UNIQUE(A1:A2,,TRUE)" }, "C1:C1"), "#CALC!");
eq("unique rows", see({ A1: "a", B1: "1", A2: "a", B2: "2", A3: "a", B3: "1", D1: "=UNIQUE(A1:B3)" }, "D1:E3"), "a|1 / a|2 / |"); eq("unique columns", see({ A1: "a", B1: "a", C1: "b", E1: "=UNIQUE(A1:C1,TRUE)" }, "E1:G1"), "a|b|"); eq("count", F("=COUNTA(UNIQUE(A2:A5))", "E2:E2"), "3");
eq("sumifs of unique", see(w({ E2: "=UNIQUE(A2:A5)", F2: "=SUMIFS(B2:B5,A2:A5,E2#)" }), "E2:F4"), "Drill|8 / Saw|2 / Ladder|1");
// SEQUENCE
eq("sequence", see({ A1: "=SEQUENCE(3)", B1: "=SEQUENCE(2,3)", B4: "=SEQUENCE(3,1,10,-5)", E1: "=SEQUENCE(,2,0,0.1)" }, "A1:F6"), "1|1|2|3|0|0.1 / 2|4|5|6|| / 3||||| / |10|||| / |5|||| / |0||||");
eq("sequence sizes", ["=SEQUENCE(0)", "=SEQUENCE(-1)", '=SEQUENCE("x")', "=SEQUENCE(2.9)", "=SUM(SEQUENCE(1000))", "=SEQUENCE(1000000)"].map((f) => see({ A1: f }, "A1:A1")).join(), "#CALC!,#VALUE!,#VALUE!,1,500500,#VALUE!"); eq("sequence of a count", F("=SEQUENCE(COUNTA(A2:A5))", "E2:E6"), "1 / 2 / 3 / 4 / ");
eq("dates", F("=SEQUENCE(2,1,DATE(2027,1,4),7)", "E2:E3"), "46391 / 46398");
// RANDARRAY
const R1 = w({ E2: "=RANDARRAY(4,2,1,6,TRUE)", H2: "=SORT(E2#)", G6: "=SUM(E2#)" }), nums = see(R1, "E2:F5").split(/ \/ |\|/).map(Number);
eq("random limits", nums.length === 8 && nums.every((v) => v >= 1 && v <= 6 && v % 1 === 0), true); eq("random stays", see(R1, "E2:I6"), see(Object.assign({}, R1), "E2:I6")); eq("random feeds a sum", Number(see(R1, "G6:G6")), nums.reduce((a, b) => a + b, 0));
const long = (o) => see(Object.assign({ E2: "=RANDARRAY(12)", F2: "=RANDARRAY(12)" }, o), "E2:F13"), L0 = long();
eq("random changes with an edit", long({ A1: "x" }) !== L0, true); eq("two are different", L0.split(" / ").some((r) => r.split("|")[0] !== r.split("|")[1]), true); eq("empty cells do not count", long({ A1: "" }), L0);
globalThis.ExcelArrays.redraw([{ A1: "=SUM(1)" }]); eq("F9 with none", long(), L0); globalThis.ExcelArrays.redraw([{ A1: "=RANDARRAY(1)" }]); eq("F9", long() !== L0, true);
{ const seen = {}; for (let i = 0; i < 400; i++) { see({ A1: "=RANDARRAY(5,1,1,6,TRUE)", B9: String(i) }, "A1:A5").split(" / ").forEach((v) => { seen[v] = (seen[v] || 0) + 1; }); } eq("fair", Object.keys(seen).length === 6 && Object.values(seen).every((n) => n > 260 && n < 410), true); }
eq("random errors", ["=RANDARRAY(2,1,6,1)", "=RANDARRAY(2,1,1.5,6,TRUE)", "=RANDARRAY(1,1,3,3,TRUE)"].map((f) => see({ A1: f }, "A1:A1")).join(), "#VALUE!,#VALUE!,3");
eq("shuffle", see(w({ E2: "=SORTBY(A2:A5,RANDARRAY(4))" }), "E2:E5").split(" / ").sort().join(), "Drill,Drill,Ladder,Saw");
{ const g = A.solve({ cells: {}, cols: 4, rows: 7, adv: ["pvals", "arrays"], fill: true }, ["A1: =RANDARRAY(4,1,1,6,TRUE)"]).sheets[0].cells, was = see(g, "A1:A4"), p = A.solve({ cells: g, cols: 4, rows: 7, adv: ["pvals", "arrays"], fill: true }, ["Paste values A1:A4 to A1"]).sheets[0].cells;
  eq("paste values keeps them", see(p, "A1:A4"), was); eq("no formula left", Object.values(p).some((x) => /=/.test(x)), false); }
// Another sheet, names and tables
const O = { key: "TOOLS", name: "Tools", tab: "Report", live: true, fmts: {}, cells: Object.assign({}, D, { D2: "=B2:B5*C2:C5" }) };
eq("other sheet", see({ A1: "=SUM(Tools!D2#)", A2: '=FILTER(Tools!A2:B5,Tools!A2:A5="Drill")', C1: "=Tools!D3" }, "A1:C3", {}, O), "136||30 / Drill|3| / Drill|5|"); eq("same sheet by name", see({ A1: "1", A2: "2", C1: "=Sheet1!A1:A2" }, "C1:C2"), "1 / 2");
eq("names", see(w({ D2: "=Days*2" }), "D2:D5", { Days: "B2:B5" }), "6 / 4 / 10 / 2");
const T = { cells: D, cols: 9, rows: 9, adv: ["tables", "arrays"], tables: { Hire: { box: "A1:C5" } }, filter: { box: "A1:C5" } };
const on = (d, box) => see(d.sheets[0].cells, box, d.names);
let d = A.solve(T, ["E2: =Hire[Days]*Hire[Rate]", "G2: =FILTER(Hire[[Item]:[Days]],Hire[Days]>2)", "F1: =SUM(E2#)"]);
eq("table outside", on(d, "E1:H5"), "|136|| / 36||Drill|3 / 30||Drill|5 / 50||| / 20|||");
d = A.solve(T, ["E2: =Hire[Days]*Hire[Rate]", "F1: =SUM(E2#)", "A6: Saw", "B6: 4", "C6: 15"]); eq("table grows", on(d, "E2:F6"), "36| / 30| / 50| / 20| / 60|"); eq("sum grows", on(d, "F1:F1"), "196");
d = A.solve(T, ["C2: =B2:B5*2"]); eq("inside a table", on(d, "C2:C2"), "#SPILL!");
// Checks
const mark = (cells, c) => { const m = A.mark([Object.assign({ fail: "{got}" }, c)], A.start({ cells: cells }))[0]; return m.ok ? "" : m.message; }, S = { type: "spills", cell: "D2:D5" };
eq("spills", mark(w({ D2: "=B2:B5*2" }), S), ""); eq("too long", mark(w({ D2: "=B2:B6*2" }), S), "D2 fills D2:D6, but it should fill D2:D5"); eq("copied", mark(w({ D2: "=B2*2", D3: "=B3*2" }), S), "D3 has a formula of its own. Only D2 should have one");
eq("one cell", mark(w({ D2: "=B2*2" }), S), "D2 fills only one cell"); eq("in the way", mark(w({ D2: "=B2:B5*2", D4: "x" }), S), "D2 shows #SPILL!. It needs D2:D5, but D4 is in the way"); eq("empty", mark(D, S), "D2 is empty");
eq("uses", mark(w({ D2: "=B2:B5*2", E1: "=SUM($d$2#)" }), { type: "uses_spill", cell: "E1", refs: ["D2#"] }), ""); eq("uses not", mark(w({ E1: "=SUM(D2:D5)" }), { type: "uses_spill", cell: "E1", refs: ["D2#"] }), "E1 should use D2#. It has =SUM(D2:D5)");
eq("if empty part", mark(w({ E1: '=SUM(FILTER(B2:B5,B2:B5>1,0))' }), { type: "if_empty", cell: "E1" }), ""); eq("no if empty", mark(w({ E1: "=FILTER(B2:B5,B2:B5>1)" }), { type: "if_empty", cell: "E1" }), "FILTER in E1 has no If empty part yet");
const RN = { type: "random", cell: "D2", lo: 1, hi: 6, whole: true };
eq("random check", mark(w({ D2: "=RANDARRAY(5,1,1,6,TRUE)" }), RN), ""); eq("wrong top", mark(w({ D2: "=RANDARRAY(5,1,1,5,TRUE)" }), RN), "The biggest number is 5, but it should be 6"); eq("decimals", mark(w({ D2: "=RANDARRAY(5,1,1,6)" }), RN), "The numbers should be whole. Add TRUE at the end"); eq("no random", mark(w({ D2: "=SEQUENCE(5)" }), RN), "D2 has no RANDARRAY yet");
const TY = Object.assign({}, RN, { cell: "D2:D3", typed: true }); eq("typed", mark(w({ D2: "4", D3: "6" }), TY), ""); eq("typed formula", mark(w({ D2: "=RANDARRAY(2,1,1,6,TRUE)" }), TY), "D2 still holds a formula"); eq("typed too big", mark(w({ D2: "4", D3: "7" }), TY), "D3 holds 7"); eq("typed empty", mark(w({ D2: "4" }), TY), "D3 is empty");
const EO = { type: "each_once", cell: "D2:D4", is: ["Ana", "Ben", "Cy"] }; eq("each once", mark(w({ D2: "Cy", D3: "Ana", D4: "Ben" }), EO), ""); eq("twice", mark(w({ D2: "Cy", D3: "Cy", D4: "Ben" }), EO), "D3 shows Cy again"); eq("missing", mark(w({ D2: "Cy", D3: "Ana" }), EO), "D4 is empty");
// Without the file, nothing changes
globalThis.ExcelArrays = null; eq("off", see(w({ D2: "=B2:B5*2", E1: "=FILTER(A2:A5,B2:B5>1)", E2: "=SUM(D2#)" }), "D1:E3"), "|#NAME? / #VALUE!|#NAME? / |");
console.log(bad ? bad + " bad of " + n : "all ok (" + n + ")");
process.exit(bad ? 1 : 0);
