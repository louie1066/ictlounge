/* Tests js/excel-functions.js in node: SWITCH, LET, LAMBDA, named functions, TODAY, NOW, WORKDAY and NETWORKDAYS. Run: node scripts/test_excel_functions.js */
"use strict";
const R = require("path").join(__dirname, "..", "js") + "/";
globalThis.ExcelEntry = require(R + "excel-entry.js"); globalThis.ExcelTables = require(R + "excel-tables.js"); globalThis.ExcelTeam = require(R + "excel-team.js"); globalThis.ExcelArrays = require(R + "excel-arrays.js"); globalThis.ExcelFunctions = require(R + "excel-functions.js"); globalThis.ExcelAdvanced = require(R + "excel-advanced.js");
const X = require(R + "excel-course.js"), A = globalThis.ExcelAdvanced;
let bad = 0, n = 0;
const eq = (name, a, b) => { n++; a = JSON.stringify(a); b = JSON.stringify(b); if (a !== b) { bad++; console.log("FAIL", name, "\n  got ", a, "\n  want", b); } };
const D = { A1: "Size", A2: "S", A3: "l", A4: "X", B2: "40", C2: "50", B3: "30", C3: "60", B4: "10", C4: "20", D2: "17/3/2027", D3: "26/3/2027", D4: "29/3/2027" };
const one = (f, names) => { const c = Object.assign({}, D, { H1: f }), s = X.makeSheet(c, names); return s.info("H1").syntax ? "SYNTAX" : X.display(s.value("H1")); };
const down = (f, k, names) => { const s = X.makeSheet(Object.assign({}, D, { H1: f }), names), o = []; for (let r = 1; r <= k; r++) { o.push(X.display(s.value("H" + r))); } return o.join(); };
const all = (list, names) => list.map((f) => one(f, names)).join(" ");
// SWITCH
eq("switch", all(['=SWITCH(A2,"S","Small","L","Large","?")', '=SWITCH(A3,"S","Small","L","Large","?")', '=SWITCH(A4,"S","Small","L","Large","?")', '=SWITCH(A4,"S","Small","L","Large")']), "Small Large ? #N/A");
eq("switch first match", one('=SWITCH(2,1,"a",2,"b",2,"c")'), "b"); eq("text is not a number", one('=SWITCH(1,"1","text",1,"number")'), "number"); eq("switch true", one('=SWITCH(TRUE,B2>50,"big",B2>30,"mid","small")'), "mid");
eq("only the answer counts", all(['=SWITCH(1,1,"ok",2,1/0)', "=SWITCH(2,1,5,2,1/0)", "=SWITCH(1/0,1,5)", "=SWITCH(A2)", '=SWITCH(A9,"","empty",1)']), "ok #DIV/0! #DIV/0! #N/A empty");
eq("switch spills", down('=SWITCH(A2:A4,"S","Small","L","Large","?")', 3), "Small,Large,?");
// LET
eq("let", all(["=LET(area,B2*C2,area*0.02)", "=LET(a,2,b,a*3,a+b)", "=LET(a,2,LET(a,5,a)+a)", "=LET(Area,2,aREA*2)", "=LET(x,B2:B4,SUM(x))", "=LET(a,1/0,5)"]), "40 8 7 4 80 5"); eq("order of work", one("=LET(a,2+3,a*2)"), "10");
eq("let outside", one("=LET(area,2,area)+area"), "#NAME?"); eq("let spills", down("=LET(area,B2:B4*C2:C4,area*2)", 3), "4000,3600,400"); eq("let countif", one('=LET(list,B2:B4,COUNTIF(list,">20"))'), "2");
eq("let refused", all(["=LET(tax1,2,tax1)", "=LET(c,2,c)", "=LET(a,2)", "=LET(a,2,b,3)", "=LET(5,2,3)", "=LET(a,2,a,3,a)", "=LET(a,,a)", "=LET(a.b,2,1)", "=LET(a,1,)", "=LET(TRUE,1,2)", "=LET()"]), Array(11).fill("SYNTAX").join(" "));
eq("let says", X.syntaxProblem("=LET(tax1,2,tax1)"), "TAX1 looks like a cell, so it cannot be a name in LET. Use a word, such as tax or total."); eq("let c", X.syntaxProblem("=LET(c,2,c)"), "C cannot be a name in LET. Use a longer word that starts with a letter.");
eq("doubling", one("=LET(a,1," + "bcdefghijklmnopqstuvwxyz".split("").map((x) => "n" + x).reduce((t, x, i, l) => t + x + "," + (i ? l[i - 1] : "a") + "+" + (i ? l[i - 1] : "a") + ",", "") + "nz)"), "#NUM!");
// LAMBDA
eq("lambda", all(["=LAMBDA(width,height,width*height)(40,50)", "=LAMBDA(width,height,width*height)", "=LAMBDA(x,x*2)(1,2)", "=LAMBDA(x,y,x-y)(2)", "=LAMBDA(x,x*2)(B2)", "=LAMBDA(list,SUM(list))(B2:B4)", "=LAMBDA(5)()"]), "2000 #CALC! #VALUE! #VALUE! 80 80 5");
eq("order of values", one("=LAMBDA(x,y,x-y)(10,3)"), "7"); eq("lambda text", one('=LAMBDA(x,"x is "&x)(3)'), "x is 3"); eq("inside sum", all(["=SUM(LAMBDA(x,x*2)(3),1)", "=SUM(LAMBDA(x,x*2))"]), "7 #CALC!"); eq("lambda spills", down("=LAMBDA(x,x*2)(B2:B4)", 3), "80,60,20");
eq("own names", all(["=LET(x,2,LAMBDA(y,x*y)(5))", "=LET(double,LAMBDA(x,x*2),double(4)+double(1))", "=LET(x,2,LAMBDA(x,x)(9)+x)", "=LAMBDA(x,LAMBDA(y,x-y))(9)(4)", "=LET(y,3,LAMBDA(x,LET(y,1,x+y))(y))"]), "10 10 11 5 4");
eq("not a function", all(["=LET(x,2,x(3))", "=NOPE(3)", "=B2*(3)"]), "#REF! #NAME? 120"); eq("lambda refused", all(["=LAMBDA(a1,2)(1)", "=LAMBDA()", "=LAMBDA(x,x,1)(1,2)"]), "SYNTAX SYNTAX SYNTAX");
eq("empty value", one("=LAMBDA(x,y,x+y)(,4)"), "4"); eq("copied", X.shiftFormula("=LAMBDA(x,x*$B$1)(B2)", 0, 1), "=LAMBDA(x,x*$B$1)(B3)");
// Named functions
const N = { FRAMEPRICE: "=LAMBDA(width,height,width*height*0.02)\nPrice in cm", Tax: "=LAMBDA(x,x*0.2)", WithTax: "=LAMBDA(x,x+tax(x))", Loop: "=LAMBDA(x,loop(x-1))", Rate: "B4", ByRate: "=LAMBDA(x,x*rate)" };
eq("named", all(["=FRAMEPRICE(B2,C2)", "=framePrice(B3,C3)", "=FRAMEPRICE(1)", "=FRAMEPRICE", "=WITHTAX(100)", "=LOOP(3)", "=TAX(TAX(100))", "=BYRATE(3)", "=SUM(FRAMEPRICE(B2,C2),1)"], N), "40 36 #VALUE! #CALC! 120 #NUM! 4 30 41");
eq("named spills", down("=FRAMEPRICE(B2:B4,C2:C4)", 3, N), "40,36,4"); eq("a LET name comes first", one("=LET(tax,LAMBDA(x,x),tax(7))", N), "7");
eq("rows move", X.adjustNames({ F: "=LAMBDA(x,x*$B$4)", R: "B4" }, "row", 2, "ins"), { F: "=LAMBDA(x,x*$B$5)", R: "B5" });
const T = { cells: D, cols: 9, rows: 9, names: true, adv: ["functions", "dates", "arrays", "calc"] }, see = (d, k) => X.display(X.makeSheet(d.sheets[0].cells, d.names).value(k));
let d = A.solve(T, ["Define PRICE: =LAMBDA(width,height,width*height)", "E2: =PRICE(B2,C2)"]); eq("define", see(d, "E2"), "2000"); d = A.solve(T, ["Define PRICE: =LAMBDA(x,x)", "Define price: =LAMBDA(x,x*3)", "E2: =PRICE(B2)"]); eq("define again", see(d, "E2"), "120"); eq("one name", Object.keys(d.names).length, 1);
for (const l of ["Define SUM: =LAMBDA(x,x)", "Define P: =LAMBDA(x,x)(2)", "Define P: =B2*2", "Define A1: =LAMBDA(x,x)", "Define P: =LAMBDA(x,x"]) { let e = ""; try { A.solve(T, [l]); } catch (x) { e = "refused"; } eq(l, e, "refused"); }
eq("start names", A.start({ cells: {}, named: { PRICE: "=LAMBDA(x,x)", Rate: "B4" } }).names, { PRICE: "=LAMBDA(x,x)", Rate: "B4" });
// Dates
eq("today", all(["=TODAY()", "=NOW()-TODAY()", "=TODAY()=D2", "=TODAY(1)", "=TODAY"]), "46463 0.4375 TRUE #N/A #NAME?");
eq("workday", all(["=WORKDAY(D2,1)", "=WORKDAY(D2,3)", "=WORKDAY(D2,7)", "=WORKDAY(D2,7,D3:D4)", "=WORKDAY(D2,-3)", "=WORKDAY(D2,0)", "=WORKDAY(D2,2.9)", "=WORKDAY(D2,7,D3)", '=WORKDAY("x",1)', "=WORKDAY(D2)", "=WORKDAY(D2:D3,1)"]), "46464 46468 46472 46476 46458 46463 46465 46475 #VALUE! #N/A #VALUE!");
eq("networkdays", all(["=NETWORKDAYS(D2,D2)", "=NETWORKDAYS(D2,D3)", "=NETWORKDAYS(D2,D4)", "=NETWORKDAYS(D2,D4,D3:D4)", "=NETWORKDAYS(D4,D2)", "=NETWORKDAYS(D2+3,D2+4)", "=NETWORKDAYS(D2,D4,D3:D9)"]), "1 8 9 7 -9 0 7");
eq("days of the week", [0, 1, 2, 3, 4, 5, 6].map((k) => one("=NETWORKDAYS(D2+" + k + ",D2+" + k + ")")).join(""), "1110011");
d = A.solve(T, ["E1: =TODAY()", "E2: =NOW()", "E3: =TODAY()+7", "E4: =D3-TODAY()", "E5: =WORKDAY(D2,1)"]); eq("formats", ["E1", "E2", "E3", "E4", "E5"].map((k) => { const f = d.sheets[0].fmts[k]; return f ? f.nf : ""; }).join(), "shortdate,custom,shortdate,,");
const F = globalThis.ExcelFunctions; eq("F9 without NOW", F.tick([{ A1: "=TODAY()" }]), ""); eq("F9", F.tick([{ A1: "=NOW()" }]), "10:35"); eq("time moved", one("=ROUND((NOW()-TODAY())*1440,0)"), "635"); eq("same day", one("=TODAY()"), "46463");
// Check
const mark = (lines, c) => { const m = A.mark([Object.assign({ fail: "{got}" }, c)], A.solve(T, lines))[0]; return m.ok ? "" : m.message; }, C = { type: "named_function", cell: "E2", name: "PRICE", tests: [[[2, 3], 6], [[5, 1], 5]] };
eq("check", mark(["Define PRICE: =LAMBDA(x,y,x*y)"], C), ""); eq("check none", mark([], C), "There is no function PRICE yet"); eq("check wrong", mark(["Define PRICE: =LAMBDA(x,y,x+y)"], C), "PRICE(2,3) gives 5, but it should give 6"); eq("check other", mark(["Define COST: =LAMBDA(x,x)"], C), "There is no function PRICE yet. You have COST");
// Money (Section 6). The first three answers of PMT and NPER are the examples on Microsoft's own pages
const near = (name, f, v) => eq(name, one("=ROUND(" + f + ",4)"), String(v));
near("pmt", "PMT(8%/12,10,10000)", -1037.0321); near("pmt start", "PMT(8%/12,10,10000,0,1)", -1030.1643); near("pmt blank", "PMT(8%/12,10,10000,,1)", -1030.1643); near("pmt save", "PMT(6%/12,18*12,0,50000)", -129.0812);
near("nper start", "NPER(12%/12,-100,-1000,10000,1)", 59.6739); near("nper", "NPER(12%/12,-100,-1000,10000)", 60.0821); near("nper 0", "NPER(12%/12,-100,-1000)", -9.5786);
near("pmt van", "PMT(6%/12,5*12,-18000)", 347.9904); near("back again", "NPER(6%/12,-PMT(6%/12,60,-18000),18000)", 60); near("save", "NPER(3%/12,-250,0,4000)", 15.7079);
eq("no interest", all(["=PMT(0,10,-500)", "=NPER(0,-50,500)", "=PMT(0,0,-500)", "=NPER(0,0,500)"]), "50 10 #NUM! #NUM!"); eq("never paid", all(["=NPER(36%/12,-510,20000)", '=IFERROR(NPER(36%/12,-510,20000),"Never")', '=IF(AND(1<2,"Never"<=48),"Yes","No")']), "#NUM! Never No");
eq("roundup", all(["=ROUNDUP(44.7,0)", "=ROUNDUP(45,0)", "=ROUNDUP(-2.1,0)", "=ROUNDUP(1.1*10,0)", "=ROUNDUP(3.14159,2)", "=ROUNDUP(121,-2)", "=ROUNDUP(0,0)", "=ROUNDUP(B2/3,1)"]), "45 45 -3 11 3.15 200 0 13.4");
eq("money parts", all(["=PMT(1,2)", "=NPER(1,2)", "=ROUNDUP(2)", '=PMT("x",1,1)', "=PMT(1/0,1,1)"]), "#N/A #N/A #N/A #VALUE! #DIV/0!"); eq("money spills", down("=ROUNDUP(B2:B4/7,0)", 3), "6,5,2"); eq("pmt in let", one("=LET(pay,PMT(0,10,-500),pay*2)"), "100");
// Without the file, nothing changes
globalThis.ExcelFunctions = null; eq("off", all(['=SWITCH(1,1,2)', "=TODAY()", "=LET(a,1,a)", "=PMT(1,2,3)"]), "#NAME? #NAME? #NAME? #NAME?"); eq("off call", one("=ABS(1)(2)"), "SYNTAX");
console.log(bad ? bad + " bad of " + n : "all ok (" + n + ")");
process.exit(bad ? 1 : 0);
