/* Access Expert: tests of the SQL reader (js/access-sql.js) and, further down, of the other engine files. Run: node scripts/test_access_expert_engine.js */
"use strict";
const S = require("../js/access-sql.js");
let n = 0, bad = 0;
function ok(good, label, extra) { n++; if (!good) { bad++; console.log("FAIL", label, extra === undefined ? "" : JSON.stringify(extra)); } }
const db = () => ({ today: "2027-03-01", T: [
  { n: "Customers", k: "CustomerID", f: [["CustomerID", "text"], ["Last_Name", "text"], ["Town", "text"], ["Phone", "text"]].map((f) => ({ n: f[0], t: f[1] })), r: [["C1", "Bell", "Fenwick", "01"], ["C2", "O'Neil", "Ottery", null], ["C3", "Lin", "Fenwick", "03"], ["C4", "Said", "Marshgate", "04"]] },
  { n: "Jobs", k: "JobID", f: [["JobID", "auto"], ["CustomerID", "text"], ["Job_Date", "date"], ["Hours", "number"], ["Cost", "money"], ["Paid", "yesno"]].map((f) => ({ n: f[0], t: f[1] })), r: [[1, "C1", "2027-01-08", 2, 120, true], [2, "C1", "2027-02-03", 1, 60, false], [3, "C3", "2027-02-10", 3, 180, true], [4, "C2", "2027-02-11", 1, 60, false]] },
  { n: "Parts", k: "PartID", f: [["PartID", "text"], ["JobID", "number"], ["Price", "money"]].map((f) => ({ n: f[0], t: f[1] })), r: [["P1", 1, 10], ["P2", 1, 20], ["P3", 3, 5]] }],
  Q: [{ n: "Per customer", sql: "SELECT CustomerID, Sum(Cost) AS Total FROM Jobs GROUP BY CustomerID;" }] });
const rows = (sql, d) => { const r = S.run(sql, d || db()); return r.bad || r.r.map((x) => x.join("|")).join("; "); };
const is = (sql, want) => ok(rows(sql) === want, sql, rows(sql));
const no = (sql, re) => { const r = S.run(sql, db()); ok(r.bad && re.test(r.bad), sql, r.bad || r.r); };
is("SELECT Last_Name FROM Customers WHERE Town='Fenwick' ORDER BY Last_Name DESC;", "Lin; Bell");
is("SELECT [Last_Name] FROM Customers WHERE Last_Name Like \"*l*\"", "Bell; O'Neil; Lin");
is("SELECT JobID FROM Jobs WHERE Job_Date Between #1-Feb-2027# And #28-Feb-2027# AND Not Paid", "2; 4");
is("SELECT JobID FROM Jobs WHERE Job_Date > #2/5/2027#", "3; 4");
is("SELECT Town, Count(*) AS N FROM Customers GROUP BY Town HAVING Count(*)>1", "Fenwick|2");
is("SELECT TOP 3 JobID, Cost FROM Jobs ORDER BY Cost DESC", "3|180; 1|120; 2|60; 4|60");
is("SELECT DISTINCT Town FROM Customers", "Fenwick; Marshgate; Ottery");
is("SELECT c.Last_Name, Sum(j.Cost) AS T FROM Customers AS c INNER JOIN Jobs AS j ON c.CustomerID=j.CustomerID GROUP BY c.Last_Name ORDER BY Sum(j.Cost) DESC", "Bell|180; Lin|180; O'Neil|60");
is("SELECT Customers.Last_Name, Jobs.JobID, Parts.PartID FROM (Customers INNER JOIN Jobs ON Customers.CustomerID = Jobs.CustomerID) INNER JOIN Parts ON Jobs.JobID = Parts.JobID;", "Bell|1|P1; Bell|1|P2; Lin|3|P3");
is("SELECT Last_Name, JobID FROM Customers LEFT JOIN Jobs ON Customers.CustomerID=Jobs.CustomerID WHERE JobID Is Null", "Said|");
is("SELECT Last_Name, Nz(Sum(Cost),0) AS T FROM Customers LEFT JOIN Jobs ON Customers.CustomerID=Jobs.CustomerID GROUP BY Last_Name", "Bell|180; Lin|180; O'Neil|60; Said|0");
is("SELECT Town FROM Customers UNION SELECT Last_Name FROM Customers ORDER BY Town DESC", "Said; Ottery; O'Neil; Marshgate; Lin; Fenwick; Bell");
is("SELECT JobID FROM Jobs WHERE Cost > (SELECT Avg(Cost) FROM Jobs)", "1; 3");
is("SELECT Last_Name FROM Customers WHERE CustomerID Not In (SELECT CustomerID FROM Jobs)", "Said");
is("SELECT Last_Name FROM Customers WHERE EXISTS (SELECT * FROM Jobs WHERE Jobs.CustomerID=Customers.CustomerID AND Paid)", "Bell; Lin");
is("SELECT CustomerID, Total FROM [Per customer] WHERE Total>100", "C1|180; C3|180");
is("SELECT Last_Name & \", \" & Town AS X, Date()-#1-Jan-2027# AS D FROM Customers WHERE CustomerID=\"C1\"", "Bell, Fenwick|59");
is("SELECT DLookup(\"Last_Name\",\"Customers\",\"CustomerID='C4'\") AS X, DCount(\"*\",\"Jobs\",\"Paid\") AS N", "Said|2");
no("SELECT Last_Name FROM Customers WHERE Town=Fenwick", /Enter Parameter Value Fenwick/);
no("SELECT CustomerID FROM Customers INNER JOIN Jobs ON Customers.CustomerID=Jobs.CustomerID", /more than one table/);
no("SELECT a FROM Customers INNER JOIN Jobs ON 1=1 INNER JOIN Parts ON 1=1", /round brackets/);
no("SELECT Town, Last_Name, Count(*) FROM Customers GROUP BY Town", /Last_Name.*aggregate/);
no("SELECT Town, FROM Customers", /comma too many/); no("SELECT * FROM Customer", /cannot find/); no("SELECT Town Last_Name FROM Customers", /comma is missing/);
no("SELECT * FROM Jobs WHERE Cost=\"60\"", /Data type mismatch/); no("SELECT * FROM Jobs WHERE Sum(Cost)>3", /HAVING/); no("SELECT Cost*2 AS C FROM Jobs ORDER BY C", /ORDER BY cannot/); no("SELECT * FROM Jobs WHERE Cost != 3", /<>/);
no("SELECT * FROM A FULL OUTER JOIN B ON 1=1", /FULL OUTER/); no("SELECT Town FROM Customers GROUP BY Town WHERE Town='x'", /before GROUP BY/);
let d = db(), r = S.run("UPDATE Jobs SET Paid=True, Cost=Cost*1.1 WHERE CustomerID='C1'", d); ok(r.act === "update" && r.n === 2 && !r.go() && d.T[1].r[1][5] === true && d.T[1].r[1][4] === 66, "update", d.T[1].r);
r = S.run("INSERT INTO Customers (CustomerID, Last_Name) VALUES ('C5','Hart')", d); r.go(); ok(d.T[0].r.length === 5 && d.T[0].r[4][2] === null, "insert");
r = S.run("DELETE * FROM Jobs WHERE Not Paid", d); r.go(); ok(d.T[1].r.length === 3, "delete");
["SELECT Customers.Last_Name, Customers.Town\nFROM Customers\nWHERE (((Customers.Town)=\"Fenwick\"))\nORDER BY Customers.Last_Name;", "SELECT Customers.Last_Name, Sum(Jobs.Cost) AS SumOfCost\nFROM Customers LEFT JOIN Jobs ON Customers.CustomerID = Jobs.CustomerID\nGROUP BY Customers.Last_Name\nHAVING (((Sum(Jobs.Cost))>100));"].forEach((q) => { const x = S.toDesign(q, db()); ok(!x.bad && S.toSql(x) === q, "design and back", x.bad || S.toSql(x)); });

/* ---------- VBA ---------- */
const L = require("../js/access-expert.js");
const base = (code, form) => ({ file: "t", tables: [{ name: "Jobs", key: "JobID", fields: [["JobID", "auto"], ["Kind", "text", { size: 10 }], ["Hours", "number"], ["Cost", "money"], ["Paid", "yesno"]], rows: [[1, "Repair", 2, 100, true], [2, "Service", 1, 85, false], [3, "Repair", 5, 300, false]] }], modules: [{ name: "M", code: code || "" }], forms: [{ name: "Job form", of: "Jobs", controls: ["Kind", "Hours", "Cost", ["Paid", { kind: "check" }], ["txtFind", { source: "" }], ["cmdGo", { kind: "button", label: "Go", events: { "On Click": { v: 1 } } }]], events: { "Before Update": { v: 1 } }, code: form || "" }], open: "Job form", lab: { tools: [], today: "2027-03-01" } });
const run = (code, fn, args) => { const st = L.start(base(code)), x = L.vbaRun(st, "C:M", fn || "T", args || []); return x.bad || (x.v !== undefined ? x.v : st.say.map((m) => m.m).join("|")); };
const vb = (label, code, want, fn, args) => { const g = run(code, fn, args); ok(want instanceof RegExp ? want.test(g) : g === want, "VBA " + label, g); };
const click = (form, lines) => { const b = base("", form), st = L.solve(lines.join("\n"), b); return st; };
vb("message", 'Sub T()\nDim n As String\nn = "Ana"\nMsgBox "Hi " & n & "!"\nEnd Sub', "Hi Ana!");
vb("if", 'Function T(x)\nIf x > 10 Then\nT = "big"\nElseIf x > 5 Then\nT = "mid"\nElse\nT = "small"\nEnd If\nEnd Function', "mid", "T", [7]);
vb("if in if", 'Function T(x)\nIf x > 1 Then\nIf x > 5 Then\nT = "a"\nElse\nT = "b"\nEnd If\nT = T & "!"\nEnd If\nEnd Function', "b!", "T", [3]);
vb("one line if", 'Function T(x)\nIf x = 1 Then T = "one" Else T = "other"\nEnd Function', "other", "T", [2]);
vb("select", 'Function T(x)\nSelect Case x\nCase 1, 2\nT = "a"\nCase 3 To 5\nT = "b"\nCase Is > 100\nT = "c"\nCase Else\nT = "d"\nEnd Select\nEnd Function', "b", "T", [4]);
vb("for", "Function T()\nDim i As Long\nFor i = 1 To 10 Step 3\nT = T + i\nNext i\nEnd Function", 22);
vb("do until", "Function T()\nDim i As Long\nDo Until i >= 4\ni = i + 1\nLoop\nT = i\nEnd Function", 4);
vb("exit for", "Function T()\nDim i As Long\nFor i = 1 To 9\nIf i = 3 Then Exit For\nNext\nT = i\nEnd Function", 3);
vb("call", "Function Dbl(x As Currency) As Currency\nDbl = x * 2\nEnd Function\nFunction T()\nT = Dbl(4) + Dbl(1)\nEnd Function", 10);
vb("errors", 'Sub T()\nOn Error GoTo Oops\nDim x As Long\nx = 1 / 0\nMsgBox "no"\nExit Sub\nOops:\nMsgBox Err.Number & " " & Err.Description\nEnd Sub', "11 Division by zero");
vb("resume next", 'Sub T()\nOn Error Resume Next\nDim x As Long\nx = 1 / 0\nMsgBox "yes"\nEnd Sub', "yes");
vb("null", "Sub T()\nDim s As String\ns = Null\nEnd Sub", /94/); vb("type", 'Sub T()\nDim n As Integer\nn = "abc"\nEnd Sub', /'13'.*Type mismatch/);
vb("option explicit", "Option Explicit\nSub T()\nx = 1\nEnd Sub", /line 3: Variable not defined: x/); vb("end if", "Sub T()\nIf 1 = 1 Then\nMsgBox 1\nEnd Sub", /End If/); vb("then", "Sub T()\nIf 1 = 1\nEnd If\nEnd Sub", /Expected: Then/);
vb("endless", "Sub T()\nDo While True\nLoop\nEnd Sub", /loop does not end/); vb("domain", 'Function T()\nT = DLookup("Cost", "Jobs", "JobID=" & 3) + DCount("*", "Jobs", "Paid=False")\nEnd Function', 302);
vb("recordset", 'Function T()\nDim db As DAO.Database, rs As DAO.Recordset\nSet db = CurrentDb\nSet rs = db.OpenRecordset("SELECT * FROM Jobs WHERE Not Paid")\nDo Until rs.EOF\nT = T + rs!Cost\nrs.MoveNext\nLoop\nrs.Close\nEnd Function', 385);
vb("execute", 'Function T()\nDim db As DAO.Database\nSet db = CurrentDb\ndb.Execute "UPDATE Jobs SET Paid = True WHERE Paid = False", dbFailOnError\nT = db.RecordsAffected & " " & DCount("*", "Jobs", "Paid")\nEnd Function', "2 3");
vb("dates", 'Function T()\nT = Format(DateAdd("d", 7, #1-Mar-2027#), "d mmm yyyy")\nEnd Function', "8 Mar 2027"); vb("yes and no text", 'Sub T()\nMsgBox "x " & True & " " & Null & 2.5\nEnd Sub', "x True 2.5");
vb("querydef", 'Function T()\nDim qd As DAO.QueryDef, rs As DAO.Recordset\nSet qd = CurrentDb.CreateQueryDef("", "PARAMETERS pKind Text ( 255 ); SELECT * FROM Jobs WHERE Kind = pKind;")\nqd.Parameters("pKind") = "Repair"\nSet rs = qd.OpenRecordset()\nT = rs.RecordCount\nEnd Function', 2);
let st = click('Private Sub cmdGo_Click()\nMe.Filter = "Kind=\'" & Me.txtFind & "\'"\nMe.FilterOn = True\nEnd Sub', ["Box txtFind: Value = Repair", "[Click cmdGo]"]); ok(st.fr["Job form"].flt === "Kind='Repair'", "VBA filter", st.fr);
try { click('Private Sub Form_BeforeUpdate(Cancel As Integer)\nIf Me.Hours > 8 Then\nMsgBox "Too many"\nCancel = True\nEnd If\nEnd Sub', ["Box Hours: Value = 9", "[Save Record]"]); ok(false, "VBA cancel"); } catch (e) { ok(/not saved/.test(e.message), "VBA cancel", e.message); }
st = click('Private Sub Form_BeforeUpdate(Cancel As Integer)\nIf Me.Hours > 8 Then Cancel = True\nEnd Sub', ["Box Hours: Value = 7", "[Save Record]"]); ok(st.T[0].r[0][2] === 7, "VBA saves");
st = click('Private Sub cmdGo_Click()\nIf MsgBox("Delete?", vbYesNo) = vbYes Then\nDoCmd.RunCommand acCmdDeleteRecord\nEnd If\nEnd Sub', ["[Click cmdGo] and answer: Yes"]); ok(st.T[0].r.length === 2, "VBA asks");
{ const b = base("Public Function Tax(x As Variant) As Currency\nTax = Nz(x, 0) * 0.1\nEnd Function"), s2 = L.start(b), q = require("../js/access-sql.js").run("SELECT JobID, Tax(Cost) AS T FROM Jobs ORDER BY Tax(Cost) DESC", L.db(s2)); ok(!q.bad && q.r[0][1] === 30 && q.f[1].t === "money", "own function in a query", q.bad || q.r); }
if (typeof module !== "undefined") { module.exports = { ok, done() { console.log(n - bad, "of", n, "engine tests passed"); process.exit(bad ? 1 : 0); } }; }
if (require.main === module) { module.exports.done(); }
