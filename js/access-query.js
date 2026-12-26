/* Access Expert: queries in SQL View and Design View (Sections 3 and 4). On top of js/access-expert.js. The reader of the SQL is js/access-sql.js.
   A query is {n, sql}. Design View is made from the SQL, and every change in the grid writes the SQL again, so the two always agree.
   Lines: "SQL:" with the text under it, "[Run]", "Column Town: Criteria = "Fenwick"; Sort = Ascending; Show = No; Total = Sum", "[Add Field: Field = Jobs.Cost]",
   "[Join Properties: Join = Customers to Jobs; Include = 2]", "[Save As: Name = Big jobs]", "[New Query in SQL View]", "[Find Unmatched Query Wizard: ...]". */
(function () {
  "use strict";
  var node = typeof window === "undefined", Lab = node ? require("./access-expert.js") : window.AccessLab, S = Lab.S, esc = Lab.esc, same = Lab.same, bad = Lab.bad, cmd = Lab.cmd;
  var Q = Lab.on("Q"), QD = Lab.on("Q", ["design"]), TOT = ["Group By", "Sum", "Avg", "Min", "Max", "Count", "Where"];
  function cur(st) { return Lab.cur(st, "Q"); }
  function where(sql, r) {   // the message with the number of the line
    var n = r.at === undefined ? 0 : String(sql).slice(0, r.at).split("\n").length;
    return (n && /\n/.test(String(sql).trim()) ? "Line " + n + ": " : "") + r.bad;
  }
  function test(st) { var q = cur(st), r = S.run(q.sql, Lab.db(st)); return r.bad ? where(q.sql, r) : ""; }
  Lab.VIEW.Q = [["data", "Datasheet View", function (st) { var r = S.run(cur(st).sql, Lab.db(st)); return r.act ? "This query changes data. Datasheet View would only show it. Click Run to do the change." : test(st); }], ["design", "Design View", function (st) { var q = cur(st), d = S.toDesign(q.sql, Lab.db(st)); return d.bad ? where(q.sql, d) : ""; }], ["sql", "SQL View"]];
  Lab.text = (function (next) { return function (st, kind, v, of) { var q = of ? Lab.get(st, "Q:" + of) : cur(st); if (kind !== "SQL") { return next ? next(st, kind, v, of) : null; } if (!q) { return bad("Open a query first."); } q.sql = v; return "The SQL is changed. Click Run to test it."; }; }(Lab.text));

  function design(st) { return S.toDesign(cur(st).sql, Lab.db(st)); }
  function build(st, d) { var k = d.keep, s = S.toSql(d); if (k) { s = s.replace(/^SELECT /, "SELECT " + (k.distinct ? "DISTINCT " : "") + (k.top !== undefined ? "TOP " + k.top + (k.percent ? " PERCENT" : "") + " " : "")); } cur(st).sql = s; }
  function colName(c) { return c.as || c.f || c.x; }
  function grid(st) {
    var d = design(st), rows;
    if (d.bad) { return '<p class="acc-none">' + esc(d.bad) + "</p>"; }
    function cell(c, prop, v, list) { var a = ' data-set="Column ' + esc(colName(c)) + ": " + prop + '" aria-label="' + prop + " of " + esc(colName(c)) + '"'; return list ? "<select" + a + ">" + list.map(function (x) { return "<option" + (same(x, v) ? " selected" : "") + ">" + x + "</option>"; }).join("") + "</select>" : '<input class="acx-in" size="14"' + a + ' value="' + esc(v) + '" autocomplete="off" autocapitalize="off" spellcheck="false">'; }
    rows = [["Field", function (c) { return esc(c.x ? (c.as || "Expr1") + ": " + c.x : c.f); }], ["Table", function (c) { return esc(c.x ? "" : c.t); }]].concat(d.totals ? [["Total", function (c) { return cell(c, "Total", c.total || "Group By", TOT.concat(c.total === "Expression" ? ["Expression"] : [])); }]] : [], [["Sort", function (c) { return cell(c, "Sort", c.sort || "(not sorted)", ["(not sorted)", "Ascending", "Descending"]); }], ["Show", function (c) { return cell(c, "Show", c.show === false ? "No" : "Yes", ["Yes", "No"]); }], ["Criteria", function (c) { return cell(c, "Criteria", c.c[0]); }], ["or", function (c) { return cell(c, "or", c.c[1]); }]]);
    return '<div class="acx-tables">' + d.tables.map(function (n) { var t = Lab.tab(st, n), q = Lab.get(st, "Q:" + n), f = t ? t.f.map(function (x) { return x.n; }) : q ? (S.run(q.sql, Lab.db(st)).f || []).map(function (x) { return x.n; }) : []; return '<div class="acx-table"><b>' + esc(n) + "</b><span>" + f.map(esc).join("<br>") + "</span></div>"; }).join("") + "</div>"
      + (d.joins.length ? '<ul class="acx-joins">' + d.joins.map(function (j) { return "<li>" + esc(j.a + "." + j.af) + (j.how === "left" ? " \u2192 " : j.how === "right" ? " \u2190 " : " \u2014 ") + esc(j.b + "." + j.bf) + (j.how ? " (" + j.how.toUpperCase() + " JOIN: every record of " + esc(j.how === "left" ? j.a : j.b) + ")" : " (INNER JOIN: only records with a match)") + "</li>"; }).join("") + "</ul>" : d.tables.length > 1 ? '<p class="acx-note is-warn">No line joins the tables. Every record is put beside every record.</p>' : "")
      + (d.note ? '<p class="acx-note">' + esc(d.note) + "</p>" : "")
      + '<div class="acc-scroll"><table class="acc-static acx-sheet acx-grid" aria-label="Design grid"><tbody>' + rows.map(function (r) { return '<tr><th scope="row">' + r[0] + ":</th>" + d.cols.map(function (c) { return "<td>" + r[1](c) + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table></div>";
  }
  Lab.editor = function (kind, words, v) {   // a box for SQL or VBA, with the numbers of the lines
    var n = v.split("\n").length + 1, l = "", i;
    for (i = 1; i <= n; i++) { l += i + "\n"; }
    return '<label class="acx-sqllab" for="acx-' + kind + '">' + esc(words) + '</label><div class="acx-ed"><pre class="acx-nums" aria-hidden="true">' + l + '</pre><textarea id="acx-' + kind + '" class="acx-text" wrap="off" data-text="' + kind + '" rows="' + Math.max(8, n) + '" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off">' + esc(v) + "</textarea></div>";
  };
  Lab.drawn = (function (next) { return function (st, area) { var t = area.querySelector(".acx-text"), p = area.querySelector(".acx-nums"); if (t && p) { t.addEventListener("input", function () { var n = t.value.split("\n").length + 1, l = "", i; for (i = 1; i <= n; i++) { l += i + "\n"; } p.textContent = l; t.rows = Math.max(8, n); }); } if (next) { next(st, area); } }; }(Lab.drawn));
  Lab.draw.Q = function (st) {
    var q = cur(st), r;
    if (st.view === "sql") { return Lab.editor("SQL", "SQL of " + q.n, q.sql); }
    if (st.view === "design") { return grid(st); }
    r = S.run(q.sql, Lab.db(st));
    if (r.bad || r.act) { return '<p class="acc-none">' + esc(r.bad ? where(q.sql, r) : "This query changes data. It has no result to show.") + "</p>"; }
    return Lab.resultHtml(st, r) + '<p class="acx-more">' + Lab.s1(r.r.length, "record") + "</p>";
  };
  Lab.SETTER.push(function (st, who, prop, v) {
    var m = /^Column (.+)$/.exec(who), d, c, was, r;
    if (!m || !cur(st) || st.view !== "design") { return null; }
    d = design(st); if (d.bad) { return bad(d.bad); }
    c = d.cols.filter(function (x) { return same(colName(x), m[1]); })[0]; if (!c) { return bad("There is no column " + m[1] + "."); }
    was = cur(st).sql;
    if (prop === "Criteria" || prop === "or") { r = v ? S.parseExpr("[x] " + (/^\s*(<|>|=|like\b|between\b|in\b|is\b|not\b)/i.test(v) ? v : "=" + v)) : {}; if (r.bad) { return bad(r.bad); } if (/^[A-Za-z][\w ]*$/.test(v) && !/^(true|false|yes|no|is null|is not null|date)$/i.test(v)) { v = '"' + v + '"'; } c.c[prop === "or" ? 1 : 0] = String(v).trim().replace(/^yes$/i, "True").replace(/^no$/i, "False"); }
    else if (prop === "Sort") { c.sort = /^\(/.test(v) ? "" : v; } else if (prop === "Show") { c.show = v !== "No" && v !== false; } else if (prop === "Total") { c.total = v; if (v === "Where") { c.show = false; } } else { return bad("not a row of the grid: " + prop); }
    if (!d.cols.some(function (x) { return x.show !== false; })) { return bad("A query needs one field that shows."); }
    build(st, d); r = S.run(cur(st).sql, Lab.db(st));
    if (r.bad) { cur(st).sql = was; return bad(r.bad); }
    return m[1] + ": " + prop + " is " + (v || "empty") + ". Look at the SQL: it changed too.";
  });

  cmd("run", "Run", "run", { on: Q, tip: "Query Design > Results > Run (!)", ask: function (st) { var r = S.run(cur(st).sql, Lab.db(st)); return r.bad || !r.act ? "" : "You are about to " + { update: "update", insert: "append", "delete": "delete" }[r.act] + " " + r.n + " row(s)" + (r.act === "delete" ? " from the specified table" : "") + ". Once you click Yes, you can't use the Undo command to reverse the changes. Are you sure you want to " + { update: "update these records", insert: "append the selected rows", "delete": "delete the selected records" }[r.act] + "?"; },
    go: function (st) {
      var q = cur(st), r = S.run(q.sql, Lab.db(st)), no;
      if (r.bad) { return { bad: where(q.sql, r), keep: true }; }
      if (r.act) { no = r.go(); if (no) { return bad(no); } Lab.did(st, "action", { n: q.n, act: r.act, rows: r.n }); return Lab.s1(r.n, "row") + " " + { update: "updated", insert: "appended", "delete": "deleted" }[r.act] + " in " + r.t + ". Do not run it twice."; }
      st.view = "data"; Lab.did(st, "run", { n: q.n }); return Lab.s1(r.r.length, "record") + ".";
    } });
  cmd("newq", "New Query in SQL View", "code", { tip: "Create > Query Design, close the box Add Tables, then View > SQL View", go: function (st) { var n = 1; while (Lab.idOf(st, "Query" + n)) { n++; } st.Q.push({ n: "Query" + n, sql: "SELECT ;" }); Lab.open(st, "Q:Query" + n, "sql"); return "Type the SQL, and click Run."; } });
  cmd("saveq", "Save As", "copy", { on: Q, tip: "Ctrl + S", f: function (st) { return [{ k: "Name", t: "text", v: /^Query\d+$/.test(cur(st).n) ? "" : cur(st).n }]; }, go: function (st, v) { var n = v.Name.trim(), no = same(n, cur(st).n) ? "" : Lab.free(st, n); if (no) { return bad(no); } if (/^Query\d+$/.test(cur(st).n)) { Lab.rename(st, st.act, n); } else if (!same(n, cur(st).n)) { st.Q.push({ n: n, sql: cur(st).sql }); Lab.open(st, "Q:" + n, st.view); } return "The query is saved as " + n + "."; } });
  cmd("addcol", "Add Field", "addbox", { on: QD, tip: "Double-click the field in the box of its table", f: function (st) { var d = design(st), l = []; (d.tables || []).forEach(function (n) { var t = Lab.tab(st, n), q = Lab.get(st, "Q:" + n); (t ? t.f : q ? S.run(q.sql, Lab.db(st)).f || [] : []).forEach(function (f) { l.push(n + "." + f.n); }); }); return [{ k: "Field", t: "pick", o: l }]; }, go: function (st, v) { var d = design(st), p = v.Field.split("."); d.cols = d.cols.filter(function (c) { return c.show !== false || c.sort || c.c[0] || c.c[1]; }); d.cols.push({ f: p[1], t: p[0], c: ["", ""], show: true, total: d.totals ? "Group By" : undefined }); build(st, d); return v.Field + " is in the grid."; } });
  cmd("qtot", "Totals", "total", { on: QD, tip: "Query Design > Totals", lit: function (st) { return design(st).totals; }, go: function (st) { var d = design(st); d.totals = !d.totals; d.cols.forEach(function (c) { if (d.totals) { c.total = c.total || "Group By"; } else { delete c.total; } }); build(st, d); return d.totals ? "The grid has the row Total. The SQL has GROUP BY." : "The row Total is gone."; } });
  function joinWords(j) { return j.a + " to " + j.b; }
  function three(j) { return ["1: Only include rows where the joined fields from both tables are equal", "2: Include ALL records from '" + j.a + "' and only those records from '" + j.b + "' where the joined fields are equal", "3: Include ALL records from '" + j.b + "' and only those records from '" + j.a + "' where the joined fields are equal"]; }
  cmd("jprop", "Join Properties", "link", { on: function (st) { return QD(st) && (design(st).joins || []).length > 0; }, tip: "Double-click the line between the tables", f: function (st) { var j = design(st).joins, l = [{ k: "Join", t: "pick", o: j.map(joinWords) }, { k: "Include", t: "pick", o: ["1", "2", "3"], v: { "": "1", left: "2", right: "3" }[j[0].how], note: j.length === 1 ? three(j[0]).join(". ") + "." : "1: only rows with a match. 2: all records of the first table. 3: all records of the second table." }]; return l; }, go: function (st, v) { var d = design(st), j = d.joins.filter(function (x) { return joinWords(x) === v.Join; })[0], r, was = cur(st).sql; j.how = { 1: "", 2: "left", 3: "right" }[v.Include]; build(st, d); r = S.run(cur(st).sql, Lab.db(st)); if (r.bad) { cur(st).sql = was; return bad(r.bad); } return three(j)[v.Include - 1].slice(3) + "."; } });
  cmd("unmatched", "Find Unmatched Query Wizard", "wizard", { tip: "Create > Query Wizard > Find Unmatched Query Wizard", f: function (st) { var n = st.T.map(function (t) { return t.n; }), all = []; st.T.forEach(function (t) { t.f.forEach(function (f) { if (all.indexOf(f.n) < 0) { all.push(f.n); } }); }); return [{ k: "Table with the records you want", t: "pick", o: n }, { k: "Table with the related records", t: "pick", o: n, v: n[1] }, { k: "Matching field", t: "pick", o: all }, { k: "Fields to show", t: "ticks", o: all }, { k: "Name", t: "text" }]; },
    go: function (st, v) { var a = Lab.tab(st, v["Table with the records you want"]), b = Lab.tab(st, v["Table with the related records"]), f = v["Matching field"], no = Lab.free(st, v.Name), l = v["Fields to show"]; if (a === b) { return bad("Choose two different tables."); } if (Lab.fld(a, f) < 0 || Lab.fld(b, f) < 0) { return bad("The field " + f + " must be in both tables."); } if (!l.length || l.some(function (n) { return Lab.fld(a, n) < 0; })) { return bad(l.length ? "Choose only fields of " + a.n + "." : "Choose the fields to show."); } if (no) { return bad(no); } st.Q.push({ n: v.Name.trim(), sql: "SELECT " + l.map(function (n) { return a.n + "." + n; }).join(", ") + "\nFROM " + a.n + " LEFT JOIN " + b.n + " ON " + a.n + "." + f + " = " + b.n + "." + f + "\nWHERE (((" + b.n + "." + f + ") Is Null));" }); Lab.open(st, "Q:" + v.Name.trim()); return "The wizard made the query " + v.Name.trim() + "."; } });
}());
