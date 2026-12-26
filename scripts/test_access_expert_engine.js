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
if (typeof module !== "undefined") { module.exports = { ok, done() { console.log(n - bad, "of", n, "engine tests passed"); process.exit(bad ? 1 : 0); } }; }
if (require.main === module) { module.exports.done(); }
