/* Access Basic: the criteria of a query (js/access-course.js, parseCriteria and runQuery). Run: node scripts/test_access_criteria.js */
"use strict";
const A = require("../js/access-course.js");
let n = 0, bad = 0;
function ok(good, label, extra) { n++; if (!good) { bad++; console.log("FAIL", label, extra === undefined ? "" : JSON.stringify(extra)); } }
const F = [["ID", "auto"], ["Name", "text"], ["Kind", "text"], ["Age", "number"], ["Fee", "money"], ["Came", "date"], ["Home", "yesno"]];
const R = [[1, "Biscuit", "Dog", 4, 80, "2026-03-05", false], [2, "Misty", "Cat", 2, 60, "2026-01-19", true], [3, "Pepper", "Rabbit", 1, 25, null, false], [4, "Rolo", "Dog", 7, null, "2025-11-02", false],
  [5, "Hazel", "Guinea pig", null, 20, "2026-06-08", true], [6, "Bruno", null, 5, 80.5, "2026-02-14", false]];
const base = { query: true, tables: [{ name: "T", fields: F, rows: R }] };
// criteria for one field -> the IDs of the records, and how Access writes the criteria
function ask(grid) { const st = A.startState(base), r = A.runQuery(st, A.readQuery({ name: "Q", of: "T", grid: [["ID"], ...grid] })); return r.bad ? "bad: " + r.bad : r.rows.map((x) => x.v[0]).join(""); }
[["Kind", "Dog", "14", '"Dog"'], ["Kind", '"dog"', "14", '"dog"'], ["Kind", "'Dog'", "14", '"Dog"'], ["Kind", "\u201cDog\u201d", "14", '"Dog"'], ["Kind", "guinea pig", "5", '"guinea pig"'], ["Kind", '="Dog"', "14", '="Dog"'],
  ["Kind", "<>Dog", "235", '<>"Dog"'], ["Kind", "not Dog", "235", 'Not "Dog"'], ["Kind", "Dog or Cat", "124", '"Dog" Or "Cat"'], ["Kind", "In (Dog, Cat)", "124", 'In ("Dog","Cat")'], ["Kind", "not (Dog or Cat)", "35", 'Not ("Dog" Or "Cat")'],
  ["Kind", "is null", "6", "Is Null"], ["Kind", "null", "6", "Is Null"], ["Kind", "Is Not Null", "12345", "Is Not Null"], ["Kind", "not null", "12345", "Is Not Null"], ["Kind", "Dog or is null", "146", '"Dog" Or Is Null'],
  ["Name", "B*", "16", 'Like "B*"'], ["Name", 'like "*o"', "46", 'Like "*o"'], ["Name", '"*e*"', "35", 'Like "*e*"'], ["Name", "R?lo", "4", 'Like "R?lo"'], ["Name", "not B*", "2345", 'Not Like "B*"'], ["Name", "Like [m-p]*", "23", 'Like "[m-p]*"'], ["Name", "Like [!b]*", "2345", 'Like "[!b]*"'],
  ["Name", ">=\"M\"", "234", '>="M"'], ["Age", "4", "1", "4"], ["Age", "> 4", "46", ">4"], ["Age", ">=4", "146", ">=4"], ["Age", "<2", "3", "<2"], ["Age", "<=2", "23", "<=2"], ["Age", "<>4", "2346", "<>4"], ["Age", "not 4", "2346", "Not 4"],
  ["Age", "between 2 and 5", "126", "Between 2 And 5"], ["Age", "between 5 and 2", "126", "Between 5 And 2"], ["Age", ">1 and <5", "12", ">1 And <5"], ["Age", "<2 or >5", "34", "<2 Or >5"], ["Age", "1 or 2 or 7", "234", "1 Or 2 Or 7"], ["Age", "is null", "5", "Is Null"],
  ["Fee", "<=60", "235", "<=60"], ["Fee", "80.5", "6", "80.5"], ["ID", ">4", "56", ">4"], ["Came", "5-Mar-2026", "1", "#5-Mar-2026#"], ["Came", ">=#1-Feb-2026#", "156", ">=#1-Feb-2026#"], ["Came", "between 1 Jan 2026 and 28-Feb-2026", "26", "Between #1-Jan-2026# And #28-Feb-2026#"], ["Came", "is null", "3", "Is Null"],
  ["Home", "yes", "25", "Yes"], ["Home", "No", "1346", "No"], ["Home", "true", "25", "Yes"], ["Home", "=0", "1346", "=No"]
].forEach(([f, c, want, text]) => { const got = ask([[f, { criteria: c }]]), type = F.find((x) => x[0] === f)[1], p = A.parseCriteria(c, type, f); ok(got === want, f + ": " + c, [got, want]); ok(p.text === text, "written as " + text, p); ok(A.parseCriteria(p.text, type, f).text === p.text, "stays the same: " + p.text); });
// mistakes, with a message that helps
[["Age", "=>4", "wrong way round"], ["Age", "\u22654", "two signs"], ["Age", '"4"', "mismatch"], ["Age", "four", "mismatch"], ["Fee", "$50", "money sign"], ["Kind", '"Dog', "quotation mark"], ["Kind", "Dog, Cat", "Or between"], ["Kind", "Dog or", "cannot read"], ["Age", "between 2", "cannot read"], ["Age", ">", "cannot read"], ["Age", "2 5", "cannot read"],
  ["Came", "5/3/2026", "month as a word"], ["Home", '"Yes"', "Yes or No"], ["Age", "like 4*", "Like with text"], ["Kind", "(Dog", "cannot read"]
].forEach(([f, c, word]) => { const p = A.parseCriteria(c, F.find((x) => x[0] === f)[1], f); ok(p.bad && p.bad.includes(word), "mistake: " + c, p); });
// the grid: one row is AND, the next row is OR, sorting from the left, hidden fields
ok(ask([["Kind", { criteria: '"Dog"' }], ["Age", { criteria: ">5" }]]) === "4", "one row: both"); ok(ask([["Kind", { criteria: '"Dog"' }], ["Age", { or: "<3" }]]) === "1234", "two rows: one is enough"); ok(ask([["Kind", { criteria: '"Dog"', or: '"Cat"' }], ["Age", { criteria: ">5", or: "<5" }]]) === "24", "two rows of two");
ok(ask([["Age", { sort: "Ascending", show: false }]]) === "532164", "an empty field comes first, and a hidden field can sort", ask([["Age", { sort: "Ascending", show: false }]])); ok(ask([["Kind", { sort: "Ascending" }], ["Age", { sort: "Descending" }]]) === "624153", "the left field is the main one", ask([["Kind", { sort: "Ascending" }], ["Age", { sort: "Descending" }]]));
ok(ask([]) === "123456", "no criteria: all the records"); ok(ask([["Age", { criteria: "x" }]]).startsWith("bad"), "a mistake stops the query");
console.log(n - bad, "of", n, "passed");
process.exit(bad ? 1 : 0);
