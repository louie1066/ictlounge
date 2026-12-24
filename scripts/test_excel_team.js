/* Tests js/excel-team.js in node: Workbook Links, Calculation Options, Allow Edit Ranges and Consolidate. Run: node scripts/test_excel_team.js */
"use strict";
const R = require("path").join(__dirname, "..", "js") + "/";
globalThis.ExcelEntry = require(R + "excel-entry.js"); globalThis.ExcelTables = require(R + "excel-tables.js"); globalThis.ExcelTeam = require(R + "excel-team.js"); globalThis.ExcelAdvanced = require(R + "excel-advanced.js");
const X = require(R + "excel-course.js"), A = globalThis.ExcelAdvanced, T = globalThis.ExcelTeam;
let bad = 0;
const eq = (n, a, b) => { a = JSON.stringify(a); b = JSON.stringify(b); if (a !== b) { bad++; console.log("FAIL", n, "\n  got ", a, "\n  want", b); } };
const err = (sh, l) => { try { A.solve(sh, l); return ""; } catch (e) { return e.message; } };
const live = (d, k, i = 0) => X.display(X.makeSheet(d.sheets[i].cells, d.names, A.otherOf(d, i)).value(k));
const now = (d, k, i = 0) => X.display(X.makeSheet(T.shown(d, i), d.names, T.other(d, i)).value(k));
const mark = (d, c) => { const m = A.mark([Object.assign({ fail: "{got}" }, c)], d)[0]; return m.ok ? "" : m.message; };
// Links
const L = { cells: { A1: "Costs", B1: "=[Costs.xlsx]June!$B$4", B2: "=100-[Costs.xlsx]June!B4", B3: '="[Costs.xlsx]June!"' }, adv: ["links"], links: { new: { B3: "50" } }, other: { name: "[Costs.xlsx]June", tab: "Summary.xlsx", cells: { B2: "10", B3: "20", B4: "30" }, cols: 2, rows: 4 } };
let d = A.start(L);
eq("link", [live(d, "B1"), live(d, "B2")], ["30", "70"]);
eq("wrong sheet", live(A.start(Object.assign({}, L, { cells: { B1: "=[Costs.xlsx]July!B4" } })), "B1"), "#REF!");
d = A.solve(L, ["Links: close"]); eq("closed", [d.sheets[0].cells.B1, d.sheets[0].cells.B3, live(d, "B1")], ["='C:\\Team\\[Costs.xlsx]June'!$B$4", '="[Costs.xlsx]June!"', "30"]);
eq("still old", live(A.solve(L, ["Links: close"]), "B1"), "30"); eq("open again", A.solve(L, ["Links: close", "Links: open"]).sheets[0].cells.B2, "=100-[Costs.xlsx]June!B4");
const F = Object.assign({}, L, { links: { open: false, new: { B4: "60" } } }); d = A.solve(F, ["Links: refresh"]); eq("refresh", live(d, "B1"), "60");
d = A.solve(F, ["Links: refresh", "Links: break"]); eq("break", [d.sheets[0].cells.B1, d.sheets[0].cells.B2, d.sheets[0].cells.B3], ["60", "40", '="[Costs.xlsx]June!"']); eq("no links", /no links/.test(err(F, ["Links: break", "Links: break"])), true);
d = A.start(L); eq("uses", mark(d, { type: "uses_link", cell: "B1", ref: "[Costs.xlsx]June!B4" }), ""); eq("uses not", mark(d, { type: "uses_link", cell: "B1", ref: "[Costs.xlsx]June!B2" }), "B1 holds =[Costs.xlsx]June!$B$4");
eq("uses closed", mark(A.solve(L, ["Links: close"]), { type: "uses_link", cell: "B1", ref: "[Costs.xlsx]June!B4" }), "");
// Calculation
const C = { cells: { A1: "2", A2: "=A1*10", A3: "=A2+1" }, adv: ["calc"], open: ["A1", "A4", "A5"] };
d = A.solve(C, ["Calculation manual", "A1: 5"]); eq("manual", [now(d, "A2"), now(d, "A3"), T.late(d)], ["20", "21", ["A2", "A3"]]);
d = A.solve(C, ["Calculation manual", "A1: 5", "A4: =A1+A2"]); eq("new formula", now(d, "A4"), "25");   // the new 5 and the old 20
d = A.solve(C, ["Calculation manual", "A1: 5", "Calculate now"]); eq("F9", [now(d, "A3"), T.late(d)], ["51", []]);
d = A.solve(C, ["Calculation manual", "A1: 5", "Calculation automatic"]); eq("auto", [now(d, "A3"), d.calc], ["51", ""]);
d = A.start(Object.assign({}, C, { state: { calc: "manual", old: { A2: "7" } } })); eq("start old", [now(d, "A2"), T.late(d)], ["7", ["A2"]]);
eq("calculated", mark(d, { type: "calculated", cell: "A2", is: [[20]] }), "A2 shows 7 but should show 20"); eq("mode", mark(d, { type: "calc_mode", cell: "A1", is: "automatic" }), "The setting is Manual now");
const two = { cells: { A1: "1", A2: "=B!A2*2" }, adv: ["calc"], other: { name: "B", tab: "A", edit: true, cells: { A1: "3", A2: "=A1*2" }, open: ["A1"] } };
d = A.solve(two, ["Calculation manual", "Go to B", "A1: 5", "Go to A", "Calculate sheet"]); eq("one sheet", [now(d, "A2"), now(d, "A2", 1), T.late(d)], ["12", "6", ["A!A2", "B!A2"]]);
d = A.solve(two, ["Calculation manual", "Go to B", "A1: 5", "Calculate now"]); eq("both", [now(d, "A2"), now(d, "A2", 1)], ["20", "10"]);
const m0 = JSON.stringify(T.meta(d)); T.setMeta(d, JSON.parse(m0)); eq("saved", JSON.stringify(T.meta(d)), m0);
// Ranges
const E = { cells: { A1: "x", B1: "1", C1: "2" }, adv: ["ranges"], words: ["red1", "boss1"] };
const lock = ["Edit range B1:B3 as Red (red1)", "Edit range C1:C3 as Open", "Protect sheet (boss1)"];
eq("locked", /protected sheet/.test(err(E, lock.concat("B1: 5"))), true); eq("no password", A.solve(E, lock.concat("C1: 5")).sheets[0].cells.C1, "5"); eq("with password", A.solve(E, lock.concat("Password B1: red1", "B2: 5")).sheets[0].cells.B2, "5");
eq("wrong password", /not correct/.test(err(E, lock.concat("Password B1: Red1"))), true); eq("unprotect", /not correct/.test(err(E, lock.concat("Unprotect sheet"))), true); eq("unprotect ok", A.solve(E, lock.concat("Unprotect sheet (boss1)", "A1: y")).sheets[0].cells.A1, "y");
eq("too late", /Unprotect the sheet first/.test(err(E, ["Protect sheet", "Edit range B1 as Red"])), true); eq("again", /already/.test(err(E, ["Edit range B1 as Red", "Edit range C1 as red"])), true);
d = A.solve(E, lock); eq("ranges", mark(d, { type: "edit_ranges", cell: "A1", is: [{ title: "red", box: "B1:B3", pw: "red1" }, { title: "Open", box: "C1:C3", pw: false }] }), ""); eq("ranges short", mark(d, { type: "edit_ranges", cell: "A1", is: [{ title: "Red", box: "B1:B3", pw: true }] }), "There is a range that should not be there: Open");
eq("spw", mark(d, { type: "sheet_password", cell: "A1", is: "boss1" }), "");
// Consolidate
const S = { cells: {}, cols: 4, rows: 8, adv: ["consol"], sources: [{ name: "East", cells: { A1: "Item", B1: "Sold", C1: "Cash", A2: "Tea", B2: "3", C2: "6", A3: "Cake", B3: "1", C3: "4" } }, { name: "West", cells: { A1: "Item", B1: "Cash", C1: "Sold", A2: "Cake", B2: "8", C2: "2", A3: "Milk", B3: "5", C3: "5" } }] };
const cat = "Consolidate to A1: Sum of East!A1:C3, West!A1:C3; top row, left column", want = { type: "consolidated", cell: "A1", cols: ["Sold", "Cash"], rows: { Tea: [3, 6], Cake: [3, 12], Milk: [5, 5] } };
d = A.solve(S, [cat]); eq("category", [d.sheets[0].cells, mark(d, want)], [{ B1: "Sold", C1: "Cash", A2: "Tea", B2: "3", C2: "6", A3: "Cake", B3: "3", C3: "12", A4: "Milk", B4: "5", C4: "5" }, ""]);
eq("not done", mark(A.start(S), want), "The heading Sold is not in the row that starts at A1");
d = A.solve(S, ["Consolidate to B2: Sum of East!B2:C3, West!B2:C3"]); eq("position", d.sheets[0].cells, { B2: "11", C2: "8", B3: "6", C3: "9" });
d = A.solve(S, ["Consolidate to A1: Average of East!A1:C3, West!A1:C3; top row, left column"]); eq("average", [d.sheets[0].cells.B3, d.sheets[0].cells.C3], ["1.5", "6"]);
eq("no room", /does not fit/.test(err(S, [cat.replace("A1:", "C1:")])), true); eq("text only", /no numbers/.test(err(S, ["Consolidate to A1: Sum of East!A2:A3"])), true);
eq("bad line", A.parseLine("Consolidate to A1: Sum East!A1"), null); eq("not mine", T.parseLine("Protect sheet"), undefined);
console.log(bad ? bad + " bad" : "all ok");
process.exit(bad ? 1 : 0);
