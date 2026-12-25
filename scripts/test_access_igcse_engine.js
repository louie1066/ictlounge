/* Access Intermediate: formats, calculated fields, calculated controls, labels and form controls (js/access-igcse.js). Run: node scripts/test_access_igcse_engine.js */
"use strict";
const A = require("../js/access-course.js"), M = require("../js/access-igcse.js");
let n = 0, bad = 0;
function eq(got, want, label) { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { bad++; console.log("FAIL", label, "got", JSON.stringify(got), "want", JSON.stringify(want)); } }
const S = A.showValue;
[["number", 0.15, "Percent", undefined, "15.00%"], ["number", 0.15, "Percent", 0, "15%"], ["number", 0.125, "Percent", 1, "12.5%"], ["number", 3.2, "Fixed", 1, "3.2"], ["number", 3.25, "Fixed", 1, "3.3"], ["number", 3.2, "", 1, "3.2"], ["number", 1234.5, "Standard", 0, "1,235"],
  ["money", 1234.5, "\u00a3#,##0.00", undefined, "\u00a31,234.50"], ["money", 9, "\u20ac#,##0", undefined, "\u20ac9"], ["money", 9.5, "Euro", undefined, "\u20ac9.50"], ["money", 9, "Currency", undefined, "$9.00"], ["money", 9, "Currency", 0, "$9"], ["number", 2.5, "0.0\" kg\"", undefined, "2.5 kg"],
  ["number", 6.75, "Currency", undefined, "$6.75"], ["date", "2027-03-05", "dd-mmm-yy", undefined, "05-Mar-27"], ["date", "2027-03-05", "dd/mm/yyyy", undefined, "05/03/2027"], ["date", "2027-03-05", "dddd d mmmm", undefined, "Friday 5 March"], ["date", "2027-03-05", "", undefined, "5-Mar-2027"],
  ["date", "14:05:09", "", undefined, "14:05:09"], ["date", "14:05:09", "hh:mm", undefined, "14:05"], ["date", "14:05:09", "Medium Time", undefined, "02:05 PM"], ["date", "09:30:00", "hh:nn:ss", undefined, "09:30:00"], ["date", "14:05:09", "Short Time", undefined, "14:05"],
  ["yesno", true, "True/False", undefined, "True"], ["yesno", false, "On/Off", undefined, "Off"], ["yesno", true, "", undefined, "Yes"], ["number", 0.0625, "Short Time", undefined, "01:30"]].forEach((x) => eq(S(x[0], x[1], x[2], x[3]), x[4], x.join(" ")));
[["number", "15%", "Double", 0.15], ["number", "15%", "Long Integer", 0], ["date", "14:30", "", "14:30:00"], ["date", "2:30 pm", "", "14:30:00"], ["date", "5-Mar-2027", "", "2027-03-05"], ["yesno", "True", "", true]].forEach((x) => eq(A.readValue(x[0], x[1], "F", x[2]).v, x[3], "read " + x[1]));
eq(!!A.readValue("date", "25:10", "F").bad, true, "no such time");
eq(!!M.badFormat("number", "abc"), true, "bad number format"); eq(!!M.badFormat("date", "dd-mmm-yy"), false, "good date format"); eq(!!M.badFormat("date", "0.0"), true, "bad date format"); eq(M.canon("number", "percent"), "Percent", "canon");
const base = { query: true, calc: true, report: true, reportMore: true, labels: true, relate: true, relations: [["C", "CID", "H", "CID", true]],
  tables: [{ name: "C", fields: [["CID", "text"], ["First", "text"], ["Off", "number", { size: "Double" }]], key: "CID", rows: [["a", "Ann", 0.1], ["b", "Bo", 0]] },
    { name: "H", fields: [["HID", "auto"], ["CID", "text"], ["Days", "number"], ["Price", "money"], ["Kg", "number", { size: "Double" }], ["From", "date"], ["To", "date"], ["T1", "date"], ["T2", "date"]], rows: [[1, "a", 3, 4.5, 1.5, "2027-03-05", "2027-03-08", "09:00:00", "10:30:00"], [2, "b", 2, 10, 0.25, "2027-02-27", "2027-03-01", "23:00:00", "23:15:00"], [3, "a", null, 6, 2, "2027-04-01", "2027-04-02", "08:00:00", "08:01:00"]] }] };
function run(expr, tb, more) { const st = A.startState(base), q = A.readQuery({ name: "Q", of: tb || "H", grid: [["Z", Object.assign({ calc: expr }, more)]] }), r = A.runQuery(st, q); return r.bad ? "BAD " + r.bad : r.rows.map((x) => A.showValue(r.fields[0].t, x.v[0], r.fields[0].f, r.fields[0].p)); }
eq(run("[Days]*[Price]"), ["$13.50", "$20.00", ""], "money times whole number");
eq(run("[Price]*0.85"), ["3.825", "8.5", "5.1"], "money times decimal has no format");
eq(run("[Price]*0.85", "H", { format: "Currency" }), ["$3.83", "$8.50", "$5.10"], "with a format");
eq(run("([Days]+1)*2-Days/2"), ["6.5", "5", ""], "brackets and order");
eq(run("[To]-[From]"), ["3", "2", "1"], "days between dates");
eq(run("[From]+[Days]"), ["8-Mar-2027", "1-Mar-2027", ""], "date plus days");
eq(run("[T2]-[T1]", "H", { format: "Short Time" }), ["01:30", "00:15", "00:01"], "time between");
eq(run("[Price]*(1-[Off])", ["C", "H"], { format: "Currency" }), ["$4.05", "$5.40", "$10.00"], "two tables");
eq(run("-[Days]+-1"), ["-4", "-3", ""], "minus");
["=[Days]*2", "[Days]*15%", "[Days]*$2", "[Days", "([Days]*2", "[Days] 2", "[Dayz]*2", "[Days] x 2", "[CID]*2", "[Days]*"].forEach((x) => eq(/^BAD /.test(run(x)), true, x));
eq(M.parseCalc("Total_Cost: Days * [Daily_Price]").text, "[Days]*[Daily_Price]", "brackets are added");
eq(M.parseCalc("[Days]*2").name, "", "no name");
const st = A.startState(base), H = A.tableOf(st, "H");
const C = (s, more, w) => M.control(H, Object.assign({ s: s }, more), w || "rf").text;
eq([C("=Sum([Price])"), C("=Avg([Price])", { fm: "Currency" }), C("=Max([Days])"), C("=Min([Kg])", { fm: "Fixed", p: 1 }), C("=Count(*)"), C("=Count([Days])"), C("=Max([From])"), C("=Average([Price])"), C("=Avg([CID])"), C("=Sum([Price])", {}, "pf"), C("=Min([CID])")],
  ["20.5", "$6.83", "3", "0.3", "3", "2", "1-Apr-2027", "#Error", "#Error", "#Error", "a"], "calculated controls");
const sol = (t, b) => A.parseSolution(t.join("\n"), b || base), chk = (c, s) => A.runChecks([Object.assign({ fail: "{got}" }, c)], s, base)[0];
let s = sol(["[Create a query in Design View]", "[Add table H]", "[Add field Days]", "[Add field Price]", "[Add calculated field Total: [Days]*[Price]]", "Column Total: Criteria = >15, Format = Currency", "[Run]", "[Save Query1 as Q]"]);
eq(chk({ type: "query_calc", field: "Total", same: "[Price]*[Days]" }, s), { ok: true, message: "" }, "query_calc"); eq(chk({ type: "query_calc", field: "Total", same: "[Price]+[Days]" }, s).ok, false, "query_calc wrong"); eq(chk({ type: "query_calc", field: "total", same: "[Price]*[Days]" }, s).ok, false, "the exact name");
eq(st && A.runQuery(s, s.qs[0]).rows.length, 1, "criteria on a calculated field");
s = sol(["[Report Wizard: H; HID, Days, Price; Sort = Price (desc); Portrait; My list]", "[Go to Design View]", "[Label in Page Footer: Ann Lee 12345]", "[Text Box in Report Footer: Average price; =avg(price); Currency; 2]", "Column Price: Align = Center, Decimal Places = 0", "[Save My list]", "[Go to Print Preview]", "[Publish PDF: my-list]"]);
eq([chk({ type: "report_text", has: ["Ann Lee", "12345"], in: ["ph", "pf"] }, s).ok, chk({ type: "report_calc", how: "Avg", field: "Price", words: ["Average price"], shows: "$6.83" }, s), chk({ type: "report_align", field: "Price", is: "center" }, s).ok, chk({ type: "report_decimals", field: "Price", is: 0 }, s).ok, chk({ type: "report_pdf", name: "my-list" }, s).ok, chk({ type: "report_saved", name: "My list" }, s).ok], [true, { ok: true, message: "" }, true, true, true, true], "report checks");
const back = A.readEdits(A.writeEdits(s, base), base); eq(A.repHtml(back, back.rs[0], "preview"), A.repHtml(s, s.rs[0], "preview"), "saved report comes back");
eq((A.repHtml(s, s.rs[0], "preview").match(/Ann Lee 12345/g) || []).length, 1, "one page, one footer");
s = sol(["[Report Wizard: C; CID, First; Layout = Columnar; Portrait; Cards]"]); eq([s.rs[0].lay, /is-columnar/.test(A.repHtml(s, s.rs[0], "preview")), chk({ type: "report_layout", is: "columnar" }, s).ok], ["columnar", true, true], "columnar");
s = sol(["[Label Wizard: C; 2 across; To: {First} | {CID}; Sort = First; Lab]", "[Go to Design View]", "Label line 1: Bold = Yes, Font Size = 14", "[Save Lab]"]);
eq([chk({ type: "label_size", across: 2 }, s).ok, chk({ type: "label_lines", is: ["To: {First}", "{CID}"] }, s).ok, chk({ type: "label_look", line: 1, min: 14 }, s).ok, chk({ type: "label_fits" }, s).ok, chk({ type: "report_sorted", by: [["First"]] }, s).ok, /To: Ann/.test(A.repHtml(s, s.rs[0], "preview"))], [true, true, true, true, true, true], "labels");
console.log(n - bad, "of", n, "passed");
process.exit(bad ? 1 : 0);
