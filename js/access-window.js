/* Access Advanced (for A-Level IT): the window of js/access-advanced.js: extra rows in the design grid, Query Type, Totals, the box Enter Parameter Value, the warnings of queries that
   change data, the Query Wizards, Export, subforms, calculated controls, buttons, switchboards and Navigation Forms. It gives window.AccessWindow.
   Load order: js/access-advanced.js, this file, js/access-design.js, js/access-course.js. Each function gets u: the helpers of buildBase in access-course.js. X is window.AccessExtra. */
(function () {
  "use strict";
  var X = window.AccessExtra, A = null;

  function buttons(u, yes, words, no) { return [u.button("quiz-button acc-ok", words || "OK", yes), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no || u.noChange())]; }
  function line(u, words, c) { var l = u.el("label", "acc-prop"); l.appendChild(u.el("span", null, words)); l.appendChild(c); return l; }
  function names(list) { return list.map(function (x) { return [x, x]; }); }
  function tables(u) { return u.st().tabs.filter(function (t) { return !t.unsaved; }).map(function (t) { return t.name; }); }
  function plainQueries(u) { return u.st().qs.filter(function (q) { return !q.unsaved && (!q.k || q.k === "crosstab"); }).map(function (q) { return q.name; }); }
  function note(u, words) { return u.el("p", "acc-propnote acc-wnote", words); }

  // Enter Parameter Value: one box after another. then() runs when every question has an answer (an answer can be empty)
  function askAll(u, list, then, stop) {
    var st = u.st(), got = {};
    function one(i) {
      if (i === list.length) { st.pv = got; X.now(st); then(); return; }
      var x = u.textField(list[i], st.pv && st.pv[list[i]] || "");
      function no() { u.shut(); u.say("You clicked Cancel, so it does not run."); if (stop) { stop(); } }
      function yes() { got[list[i]] = x[1].value.trim(); u.shut(); one(i + 1); }
      u.ask("Enter Parameter Value", [x[0]], buttons(u, yes, "OK", no), u.escTo(no, yes));
      x[1].setAttribute("data-prompt", String(i));
      x[1].focus({ preventScroll: true }); x[1].select();
    }
    one(0);
  }
  function needs(u, name) {   // the questions of an object before it opens: a query, or a report that uses one
    var st = u.st(), q = u.kit.queryOf(st, name), r = u.kit.repOf(st, name);
    if (r) { q = u.kit.queryOf(st, r.of); }
    return q ? X.prompts(st, q) : [];
  }

  // --- The design grid
  function rows(q) {   // the rows of the grid under Table
    if (q.k === "crosstab") { return [["g", "Total:"], ["x", "Crosstab:"], ["s", "Sort:"], ["0", "Criteria:"], ["1", "or:"]]; }
    var out = q.g ? [["g", "Total:"]] : [];
    if (q.k === "update") { return [["u", "Update To:"], ["0", "Criteria:"], ["1", "or:"]]; }
    if (q.k === "delete") { return [["d", "Delete:"], ["0", "Criteria:"], ["1", "or:"]]; }
    out.push(["s", "Sort:"]);
    out.push(q.k === "append" ? ["a", "Append To:"] : ["o", "Show:"]);
    return out.concat([["0", "Criteria:"], ["1", "or:"]]);
  }
  function cell(u, q, k, part) {   // a box of the rows Total, Crosstab, Append To, Update To and Delete. null: access-course.js draws it
    var c = q.cols[k], e, t;
    if ("gxaud".indexOf(part) < 0) { return null; }
    if (!c) { e = u.el("input", "acc-cell"); e.disabled = true; e.setAttribute("aria-label", "Empty column"); return e; }
    function pick(list, now, words, put) { var s = u.choice(list, now, words + ", " + c.f); s.addEventListener("change", function () { u.queryChange(function () { put(s.value); }, words + " of " + c.f + ": " + (s.options[s.selectedIndex].text || "empty") + ".", [k, part]); }); return s; }
    if (part === "g") { return pick(names(X.HOW), c.g || "Group By", "Total", function (v) { c.g = v; c.on = v !== "Where"; }); }
    if (part === "x") { return pick([["", "(not shown)"], ["row", "Row Heading"], ["col", "Column Heading"], ["value", "Value"]], c.cr || "", "Crosstab", function (v) { if (v) { c.cr = v; } else { delete c.cr; } }); }
    if (part === "a") { t = u.kit.tableOf(u.st(), q.to); return pick([["", ""]].concat(t ? names(t.fields.map(function (f) { return f.n; })) : []), c.to || "", "Append To", function (v) { c.to = v; }); }
    if (part === "d") { e = u.el("input", "acc-cell"); e.value = "Where"; e.readOnly = true; e.setAttribute("aria-label", "Delete, " + c.f); return e; }
    e = u.el("input", "acc-cell"); e.type = "text"; e.maxLength = 200; e.value = c.up || ""; e.autocomplete = "off"; e.spellcheck = false; e.enterKeyHint = "done"; e.setAttribute("autocapitalize", "off"); e.setAttribute("autocorrect", "off"); e.setAttribute("aria-label", "Update To, " + c.f);
    e.addEventListener("change", function () {
      var v = e.value.trim(), t1 = u.kit.tableOf(u.st(), c.t || q.tb[0]), p = v && t1 ? X.updateOf(t1, t1.fields[u.kit.fieldAt(t1, c.f)], v) : { text: "" };
      if (p.bad) { u.queryChange(function () { c.up = v; }, p.bad, null, true); u.alert(p.bad); e.setAttribute("aria-invalid", "true"); return; }
      u.queryChange(function () { c.up = p.text; }, p.text ? "The new value of " + c.f + ": " + p.text + "." : c.f + " does not change.", null, true);
      e.value = p.text; e.removeAttribute("aria-invalid");
    });
    e.addEventListener("keydown", function (x) { if (x.key === "Enter" && !x.isComposing) { x.preventDefault(); e.dispatchEvent(new Event("change")); } });
    return e;
  }
  function askType(u, q) {   // Query Design > Query Type
    var list = Object.keys(X.KIND).map(function (k) { return u.option("radio", "acc-qkind", X.KIND[k], (q.k || "") === k); }), keys = Object.keys(X.KIND), no = u.noChange();
    function yes() {
      var k = keys[list.map(function (x) { return x[1].checked; }).indexOf(true)];
      u.shut();
      if (k !== "make" && k !== "append") { put(k); return; }
      var x = k === "make" ? u.textField("Table Name", q.to || "") : null, s = k === "append" ? u.choice(names(tables(u)), q.to || tables(u)[0], "Table Name") : null, msg = u.message();
      function done() {
        var n = x ? x[1].value.trim() : s.value, bad = x ? !n ? "Type a name first." : /[.!`\[\]]/.test(n) ? "A table name cannot have any of these: . ! ` [ ]" : u.kit.queryOf(u.st(), n) || u.kit.formOf(u.st(), n) || u.kit.repOf(u.st(), n) ? "There is already an object with this name." : "" : "";
        if (bad) { msg.textContent = bad; x[1].focus(); return; }
        u.shut(); put(k, n);
      }
      u.ask(X.KIND[k], [x ? x[0] : line(u, "Append to: Table Name", s), msg], buttons(u, done, "OK", no), u.escTo(no, done));
      (x ? x[1] : s).focus({ preventScroll: true });
    }
    function put(k, to) { u.queryChange(function () { X.setKind(q, k, to, u.st()); }, "This is " + (/^[AU]/.test(X.KIND[k]) ? "an " : "a ") + X.KIND[k].toLowerCase() + " query now.", [0, "f"]); }
    u.ask("Query Type", list.map(function (x) { return x[0]; }).concat(note(u, "In Access, each type has its own button in the group Query Type.")), buttons(u, yes, "OK", no), u.escTo(no, yes));
    list[Math.max(0, keys.indexOf(q.k || ""))][1].focus({ preventScroll: true });
  }
  function runAction(u, q) {   // the warnings of Access, and then the change
    var r, no = function () { u.shut(); u.say("Nothing was changed."); };
    function go() {
      r = X.action(u.st(), q);
      if (r.bad) { u.cannot(r); return; }
      if (q.k === "make" && r.old) { ask("The existing table \u2018" + q.to + "\u2019 will be deleted before you run the query. Do you want to continue anyway?", second); return; }
      second();
    }
    function ask(words, then, more) {
      function yes() { u.shut(); then(); }
      var b = u.button("quiz-button acc-yes", "Yes", yes);
      u.ask("Microsoft Access", [u.el("p", "acc-ask", words)].concat(more || []), [b, u.button("quiz-button pdf-secondary acc-no", "No", no)], u.escTo(no, null));
      b.focus({ preventScroll: true });
    }
    function second() { ask(r.ask + " Once you click Yes, you cannot use the Undo command to go back.", third); }
    function third() {
      if (r.lost) { ask("Access cannot change " + X.rowsText(r.lost) + " " + X.lostText(r.why) + ". Do you want to run the query anyway?", done); return; }
      done();
    }
    function done() { u.remember(); r.go(); u.redraw((r.n - r.lost) + (r.n - r.lost === 1 ? " record" : " records") + { make: " in the new table " + q.to, append: " added to " + q.to, update: " changed", "delete": " deleted" }[q.k] + ". Open the table to check. (Undo works on this page only.)"); }
    var list = X.prompts(u.st(), q);
    if (list.length) { askAll(u, list, go); } else { go(); }
  }
  function askWizard(u) {   // Create > Query Wizard
    var a = u.option("radio", "acc-qwiz", "Crosstab Query Wizard", true), b = u.option("radio", "acc-qwiz", "Find Duplicates Query Wizard", false), no = u.noChange();
    function yes() { var c = a[1].checked; u.shut(); if (c) { crossWizard(u); } else { doubleWizard(u); } }
    u.ask("New Query", [a[0], b[0], note(u, "Access also has a Simple Query Wizard and a Find Unmatched Query Wizard here.")], buttons(u, yes, "OK", no), u.escTo(no, yes));
    a[1].focus({ preventScroll: true });
  }
  function nameOf(u, words, first, before, done) {   // the last page of a wizard
    var x = u.textField("What do you want to name your query?", first), msg = u.message(), no = u.noChange();
    function yes() { var n = x[1].value.trim(), bad = u.objectProblem(n, "query"); if (bad) { msg.textContent = bad; x[1].focus(); return; } u.shut(); done(n); }
    u.ask(words, [x[0], msg], [u.button("quiz-button acc-next", "Finish", yes), u.button("quiz-button pdf-secondary acc-back", "Back", function () { u.shut(); before(); }), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], u.escTo(no, yes));
    x[1].focus({ preventScroll: true }); x[1].select();
  }
  function crossWizard(u) {
    var W = "Crosstab Query Wizard", of = "", row = ["", ""], col = "", val = "", how = "Sum", no = u.noChange();
    function page(words, parts, back, next) { u.ask(W, [u.el("p", "acc-ask", words)].concat(parts), [u.button("quiz-button acc-next", "Next", next)].concat(back ? [u.button("quiz-button pdf-secondary acc-back", "Back", back)] : [], u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)), u.escTo(no, next)); var c = parts[0].querySelector("select"); if (c) { c.focus({ preventScroll: true }); } }
    function fields(no1) { return u.kit.asTable(u.st(), of).fields.map(function (f) { return f.n; }).filter(function (n) { return no1.indexOf(n) < 0; }); }
    function one() { var s = u.choice(names(tables(u).concat(plainQueries(u))), of || (tables(u).concat(plainQueries(u)))[0], "Table or query"); page("Which table or query has the fields for the crosstab query?", [line(u, "Table or query", s)], null, function () { of = s.value; u.shut(); two(); }); }
    function two() { var a = u.choice(names(fields([])), row[0] || fields([])[0], "Row heading"), b = u.choice([["", "(none)"]].concat(names(fields([]))), row[1], "Second row heading"); function take() { row = [a.value, b.value === a.value ? "" : b.value]; u.shut(); } page("Which fields do you want as row headings?", [line(u, "Row heading", a), line(u, "Second row heading", b)], function () { take(); one(); }, function () { take(); three(); }); }
    function three() { var f = fields(row), s = u.choice(names(f), f.indexOf(col) >= 0 ? col : f[0], "Column heading"); function take() { col = s.value; u.shut(); } page("Which field do you want as column headings?", [line(u, "Column heading", s)], function () { take(); two(); }, function () { take(); four(); }); }
    function four() { var f = fields(row.concat(col)), s = u.choice(names(f), f.indexOf(val) >= 0 ? val : f[0], "Field"), h = u.choice(names(["Sum", "Avg", "Count", "Max", "Min"]), how, "Function"); function take() { val = s.value; how = h.value; u.shut(); } page("What number do you want for each place where a column and a row meet?", [line(u, "Field", s), line(u, "Function", h)], function () { take(); three(); }, function () { take(); nameOf(u, W, of + "_Crosstab", four, function (n) { finish(u, X.crossDesign(of, row.filter(Boolean), col, val, how), n); }); }); }
    one();
  }
  function doubleWizard(u) {
    var W = "Find Duplicates Query Wizard", of = "", dup = [], more = [], no = u.noChange();
    function page(words, parts, back, next) { u.ask(W, [u.el("p", "acc-ask", words)].concat(parts), [u.button("quiz-button acc-next", "Next", next)].concat(back ? [u.button("quiz-button pdf-secondary acc-back", "Back", back)] : [], u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)), u.escTo(no, next)); }
    function ticks(list, on) { return list.map(function (n) { return u.option("checkbox", "", n, on.indexOf(n) >= 0); }); }
    function took(list, b) { return list.filter(function (n, i) { return b[i][1].checked; }); }
    function one() { var s = u.choice(names(tables(u)), of || tables(u)[0], "Table"); page("Which table do you want to search for duplicate values?", [line(u, "Table", s)], null, function () { if (s.value !== of) { dup = []; more = []; } of = s.value; u.shut(); two(); }); s.focus({ preventScroll: true }); }
    function two() { var f = u.kit.tableOf(u.st(), of).fields.map(function (x) { return x.n; }), b = ticks(f, dup), msg = u.message(); page("Which fields might have the same values in two records?", b.map(function (x) { return x[0]; }).concat(msg), function () { dup = took(f, b); u.shut(); one(); }, function () { dup = took(f, b); if (!dup.length) { msg.textContent = "Tick at least one field."; return; } u.shut(); three(); }); b[0][1].focus({ preventScroll: true }); }
    function three() { var f = u.kit.tableOf(u.st(), of).fields.map(function (x) { return x.n; }).filter(function (n) { return dup.indexOf(n) < 0; }), b = ticks(f, more); page("Which other fields do you want to see?", b.map(function (x) { return x[0]; }), function () { more = took(f, b); u.shut(); two(); }, function () { more = took(f, b); u.shut(); nameOf(u, W, "Find duplicates for " + of, three, function (n) { finish(u, { of: of, dup: dup, grid: dup.concat(more).map(function (x) { return [x]; }) }, n); }); }); b[0][1].focus({ preventScroll: true }); }
    one();
  }
  function finish(u, design, n) { X.makeQuery(u.st(), design, n); u.newQueryShown("The query " + n + " is saved, and this is its result."); }

  // --- External Data > Export
  function askExport(u) {
    var st = u.st(), all = tables(u).concat(plainQueries(u), st.rs.filter(function (r) { return !r.unsaved; }).map(function (r) { return r.name; })), s = u.choice(names(all), all.indexOf(st.act) >= 0 ? st.act : all[0], "Object"), f = u.choice([[".csv", "Text File, with commas (.csv)"], [".txt", "Text File, with tabs (.txt)"], [".rtf", "Word RTF File (.rtf)"]], ".csv", "File type"), x = u.textField("File name", ""), msg = u.message(), no = u.noChange();
    function yes() {
      var n = x[1].value.trim().replace(/\.(csv|txt|rtf)$/i, ""), list;
      if (!n || /[\\\/:*?"<>|]/.test(n)) { msg.textContent = n ? "A file name cannot have any of these: \\ / : * ? \" < > |" : "Type a file name first."; x[1].focus(); return; }
      if (u.kit.repOf(st, s.value) && f.value === ".csv") { msg.textContent = "A report goes to a .txt or .rtf file. For a .csv file, choose the query of the report."; return; }
      list = needs(u, s.value); u.shut();
      if (list.length) { askAll(u, list, done); } else { done(); }
      function done() { st.exp.push({ n: n + f.value, of: s.value }); u.redraw(n + f.value + " is ready. (This page makes no real file. Access does.)"); see(u, s.value, f.value, n + f.value); }
    }
    u.ask("Export", [line(u, "What to export", s), line(u, "File type", f), x[0], msg], buttons(u, yes, "OK", no), u.escTo(no, yes));
    s.focus({ preventScroll: true });
  }
  function see(u, name, kind, file) {   // the first lines of the file
    var st = u.st(), r = u.kit.repOf(st, name), t = r ? u.kit.srcOf(st, r) : u.kit.asTable(st, name), sep = kind === ".csv" ? "," : "\t", box = u.el("pre", "acc-filebox"), fine = function () { u.shut(); };
    box.textContent = [t.fields.map(function (f) { return f.n; }).join(sep)].concat(t.rows.slice(0, 6).map(function (x) { return x.v.map(function (v, i) { var w = u.kit.shown(t.fields[i], v); return kind === ".csv" && /,/.test(w) ? '"' + w + '"' : w; }).join(sep); })).join("\n");
    box.tabIndex = 0;
    u.ask(file, [u.el("p", "acc-ask", "The first lines of the file:"), box], [u.button("quiz-button acc-ok acc-seen", "Close", fine)], u.escTo(fine, fine));
    u.dialog().querySelector(".acc-seen").focus({ preventScroll: true });
  }

  // --- Forms: what comes under the boxes in Form View and Layout View
  function formMore(u, f, v, live) {   // v: the values of the current record, or null. live: Form View
    var m = f.m, box = u.el("div", "acc-fmore"), st = u.st(), c, d, line1;
    (m.cb || []).forEach(function (b, k) { d = u.el("p", "acc-fcalc"); d.appendChild(u.el("span", "acc-flabel", b.l)); d.appendChild(u.el("output", null, X.formCalc(st, f, b, v).text || "\u00a0")); if (!live) { d.appendChild(gone(u, b.l, function () { m.cb.splice(k, 1); })); } box.appendChild(d); });
    if (m.sub) { box.appendChild(subform(u, f, v, live)); }
    if (m.btn && m.btn.length) {
      line1 = u.el("p", "acc-fbtns");
      m.btn.forEach(function (n, k) { var b = u.button("quiz-button pdf-secondary acc-cmd", n, function () { if (live) { u.command(n); } }); b.setAttribute("data-cmd", n); line1.appendChild(b); if (!live) { line1.appendChild(gone(u, n, function () { m.btn.splice(k, 1); })); } });
      box.appendChild(line1);
    }
    c = box.childNodes.length;
    return c ? box : null;
  }
  function gone(u, words, fn) { var b = u.button("acc-tabclose acc-fgone", "\u00d7", function () { u.formChange(fn, words + " is deleted."); }); b.setAttribute("aria-label", "Delete " + words); return b; }
  function subform(u, f, v, live) {
    var m = f.m.sub, st = u.st(), t = u.kit.tableOf(st, m.of), list = X.subRows(st, f, v), box = u.el("div", "acc-sub"), g = u.el("table", "acc-static"), h = u.el("tr"), th = u.el("thead"), b = u.el("tbody"), at = m.fields.map(function (n) { return u.kit.fieldAt(t, n); }), scroll = u.el("div", "acc-staticbox"), row, inputs = {}, add;
    box.appendChild(u.el("p", "acc-qname", m.of + " (subform)"));
    if (!live) { box.lastChild.appendChild(gone(u, "the subform", function () { delete f.m.sub; })); }
    at.forEach(function (i) { var x = u.el("th", null, t.fields[i].n); x.scope = "col"; h.appendChild(x); });
    th.appendChild(h); g.appendChild(th);
    list.forEach(function (r) { var tr = u.el("tr"); at.forEach(function (i) { tr.appendChild(u.el("td", null, u.kit.shown(t.fields[i], r.v[i]))); }); b.appendChild(tr); });
    if (!list.length) { row = u.el("tr"); row.appendChild(u.el("td", null, "No records yet")); row.firstChild.colSpan = at.length; b.appendChild(row); }
    if (live && v) {
      row = u.el("tr", "acc-subnew");
      at.forEach(function (i) {
        var td = u.el("td"), e, fd = t.fields[i];
        if (u.kit.same(fd.n, m.link)) { td.textContent = v[u.kit.fieldAt(u.kit.tableOf(st, f.of), m.link)]; } else if (fd.t === "auto") { td.textContent = "(New)"; }
        else { e = fd.t === "yesno" ? u.choice([["No", "No"], ["Yes", "Yes"]], "No", fd.n) : u.el("input"); if (fd.t !== "yesno") { e.type = "text"; e.size = Math.max(6, fd.n.length); e.autocomplete = "off"; e.spellcheck = false; e.setAttribute("autocapitalize", "off"); } e.setAttribute("aria-label", "New record in " + m.of + ", " + fd.n); e.setAttribute("data-sub", fd.n); inputs[fd.n] = e; td.appendChild(e); }
        row.appendChild(td);
      });
      b.appendChild(row);
    }
    g.appendChild(b); scroll.appendChild(g); box.appendChild(scroll);
    if (live && v) {
      add = u.button("quiz-button pdf-secondary acc-subadd", "Save this record", function () { var text = {}, bad; if (!u.ready()) { return; } Object.keys(inputs).forEach(function (n) { text[n] = inputs[n].value; }); bad = X.addSub(st, f, text); if (bad) { u.alert(bad); return; } u.redraw("A new record is in " + m.of + ". Access filled in " + m.link + " for you."); });
      box.appendChild(add); box.appendChild(note(u, "In Access you type in the last row, and the record saves itself when you leave it."));
    }
    return box;
  }
  function askSub(u, f) {   // Form Design > Controls > Subform/Subreport
    var st = u.st(), t = u.kit.tableOf(st, f.of), list = tables(u).filter(function (n) { return !u.kit.same(n, f.of); }), s, l, box = u.el("div"), msg = u.message(), no = u.noChange(), ticks;
    if (!list.length) { u.say("A subform needs a second table.", true); return; }
    s = u.choice(names(list), list[0], "Table for the subform");
    function fields() {
      var c = u.kit.tableOf(st, s.value), both = c.fields.filter(function (x) { return u.kit.fieldAt(t, x.n) >= 0; }).map(function (x) { return x.n; }), r = st.rel.filter(function (x) { return u.kit.same(x.a, f.of) && u.kit.same(x.b, c.name); })[0];
      box.textContent = "";
      l = both.length ? u.choice(names(both), r ? r.bf : both[0], "Link the two by this field") : null;
      ticks = c.fields.map(function (x) { return u.option("checkbox", "", x.n, true); });
      box.appendChild(u.el("p", "acc-qname", "Fields of the subform")); ticks.forEach(function (x) { box.appendChild(x[0]); });
      if (l) { box.appendChild(line(u, "Link the two by this field", l)); } else { box.appendChild(note(u, "These two tables have no field that is the same.")); }
    }
    s.addEventListener("change", fields); fields();
    function yes() { var c = u.kit.tableOf(st, s.value), on = c.fields.filter(function (x, i) { return ticks[i][1].checked; }).map(function (x) { return x.n; }); if (!l) { msg.textContent = "Choose a table that has a field of " + f.of + "."; return; } if (!on.length) { msg.textContent = "Tick at least one field."; return; } var v = l.value; u.shut(); u.formChange(function () { f.m.sub = { of: c.name, link: v, fields: on }; }, "The form has a subform with the records of " + c.name + "."); }
    u.ask("Subform Wizard", [line(u, "Table for the subform", s), box, msg], buttons(u, yes, "Finish", no), function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
    s.focus({ preventScroll: true });
  }
  function askCalc(u, f) {   // a text box with a formula
    var a = u.textField("Label", ""), b = u.textField("Control Source (the formula)", "="), c = u.choice([["", "(none)"], ["Currency", "Currency"], ["\u00a3#,##0.00", "\u00a3#,##0.00"], ["Fixed", "Fixed"], ["Percent", "Percent"]], "", "Format"), msg = u.message(), no = u.noChange();
    b[1].maxLength = 120;
    function yes() { var p = X.parseControl(b[1].value), r; if (!a[1].value.trim()) { msg.textContent = "Type the words of the label."; a[1].focus(); return; } if (!p.bad) { r = X.formCalc(u.st(), f, { s: p.text, fm: "" }, (u.kit.tableOf(u.st(), f.of).rows[0] || {}).v); if (r.why) { p = { bad: r.why }; } } if (p.bad) { msg.textContent = p.bad; b[1].focus(); return; } var l = a[1].value.trim(), fm = c.value; u.shut(); u.formChange(function () { (f.m.cb = f.m.cb || []).push({ l: l, s: p.text, fm: fm }); }, "The calculated control " + l + " is on the form."); }
    u.ask("Text Box with a formula", [a[0], b[0], line(u, "Format", c), msg], buttons(u, yes, "OK", no), u.escTo(no, yes));
    a[1].focus({ preventScroll: true });
  }
  function askButton(u, f) {   // the Command Button Wizard
    var s = u.choice([["First Record", "Go To First Record"], ["Previous Record", "Go To Previous Record"], ["Next Record", "Go To Next Record"], ["Last Record", "Go To Last Record"], ["Add Record", "Add New Record"], ["Save Record", "Save Record"], ["Close Form", "Close Form"]], "Add Record", "When you click it"), no = u.noChange();
    function yes() { var v = s.value; u.shut(); u.formChange(function () { f.m.btn = f.m.btn || []; if (f.m.btn.indexOf(v) < 0) { f.m.btn.push(v); } }, "The button " + v + " is on the form."); }
    u.ask("Command Button Wizard", [line(u, "When you click it", s)], buttons(u, yes, "Finish", no), u.escTo(no, yes));
    s.focus({ preventScroll: true });
  }
  function askNote(u, f) {   // instructions on the form, and the field that stands out
    var a = u.el("textarea", "acc-values"), s = u.choice([["", "(none)"]].concat(names(f.box.map(function (b) { return b.f; }))), f.m.hl || "", "Highlight this box"), no = u.noChange();
    a.rows = 3; a.value = f.m.note || ""; a.maxLength = 200; a.setAttribute("aria-label", "Instructions for the user");
    function yes() { var n = a.value.replace(/\s+/g, " ").trim(), h = s.value; u.shut(); u.formChange(function () { if (n) { f.m.note = n; } else { delete f.m.note; } if (h) { f.m.hl = h; } else { delete f.m.hl; } }, "The instructions and the highlight are changed."); }
    u.ask("Instructions and highlight", [u.el("p", "acc-qname", "Instructions for the user"), a, line(u, "Highlight this box", s)], buttons(u, yes, "OK", no), function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
    a.focus({ preventScroll: true });
  }

  // --- Menus
  var ACTS = [["Open Form", "Open Form"], ["Open Report", "Open Report"], ["Open Query", "Open Query"], ["Exit", "Exit Application"]];
  function askMenu(u, kind) {   // Switchboard Manager, or Create > Navigation
    var st = u.st(), x = u.textField(kind === "nav" ? "Name of the Navigation Form" : "Name of the switchboard", kind === "nav" ? "Navigation Form" : "Main Switchboard"), msg = u.message(), no = u.noChange();
    function yes() { var n = x[1].value.trim(), bad = u.objectProblem(n, kind === "nav" ? "form" : "switchboard"); if (bad) { msg.textContent = bad; x[1].focus(); return; } u.shut(); u.remember(); st.mn.push({ name: n, kind: kind, items: [] }); u.openObject(n); u.say(n + " is made. Now add what it opens."); }
    u.ask(kind === "nav" ? "Navigation Form" : "Switchboard Manager", [x[0], msg], buttons(u, yes, "OK", no), u.escTo(no, yes));
    x[1].focus({ preventScroll: true }); x[1].select();
  }
  function askItem(u, m) {
    var st = u.st(), a = u.textField("Text (the words on the menu)", ""), s = u.choice(ACTS.slice(0, m.kind === "nav" ? 3 : 4), "Open Form", "Command"), o = u.el("span"), pick = null, msg = u.message(), no = u.noChange();
    function objects() { var list = s.value === "Open Form" ? st.fs : s.value === "Open Report" ? st.rs : s.value === "Open Query" ? st.qs : []; o.textContent = ""; pick = list.length ? u.choice(names(list.filter(function (z) { return !z.unsaved; }).map(function (z) { return z.name; })), list[0].name, "Object") : null; if (pick) { o.appendChild(line(u, "Object", pick)); } else if (s.value !== "Exit") { o.appendChild(note(u, "There is no object of this kind yet.")); } }
    s.addEventListener("change", objects); objects();
    function yes() { var w = a[1].value.trim() || (m.kind === "nav" && pick ? pick.value : ""), it = [w, s.value, pick ? pick.value : ""], bad = m.items.length >= 8 && m.kind === "switch" ? "A switchboard page has room for eight lines." : X.menuBad(st, [it]); if (bad) { msg.textContent = bad; a[1].focus(); return; } u.shut(); u.remember(); m.items.push(it); u.redraw("\u201c" + w + "\u201d is on the menu."); }
    u.ask(m.kind === "nav" ? "Add a tab" : "Edit Switchboard Item", (m.kind === "nav" ? [line(u, "Command", s), o] : [a[0], line(u, "Command", s), o]).concat(msg), buttons(u, yes, "OK", no), u.escTo(no, yes));
    (m.kind === "nav" ? s : a[1]).focus({ preventScroll: true });
  }
  function drawMenu(u, m, holder) {
    var box = u.el("div", "acc-menu is-" + m.kind), list = u.el("div", "acc-menulist"), st = u.st();
    box.appendChild(u.el("p", "acc-viewtitle", m.name));
    m.items.forEach(function (it, k) {
      var r = u.el("p", "acc-menurow"), b = u.button("acc-menubtn", it[0], function () { if (it[1] === "Exit") { u.say("Exit closes the database. On this page it stays open."); return; } u.openObject(it[2]); });
      r.appendChild(b); var d = u.button("acc-tabclose acc-fgone", "\u00d7", function () { u.remember(); m.items.splice(k, 1); u.redraw(it[0] + " is off the menu."); }); d.setAttribute("aria-label", "Delete " + it[0]); r.appendChild(d); list.appendChild(r);
    });
    if (!m.items.length) { list.appendChild(u.el("p", "acc-none", m.kind === "nav" ? "[Add New]" : "There are no lines on this switchboard yet.")); }
    box.appendChild(list);
    box.appendChild(u.button("quiz-button pdf-secondary acc-menuadd", m.kind === "nav" ? "Add a tab" : "Add a line", function () { askItem(u, m); }));
    box.appendChild(note(u, m.kind === "nav" ? "In Access you drag a form or report from the Navigation Pane to [Add New]." : "In Access you do this in Switchboard Manager > Edit > New."));
    holder.appendChild(box);
    return st;
  }

  window.AccessWindow = { link: function (kit) { A = kit; return A; }, askAll: askAll, needs: needs, rows: rows, cell: cell, askType: askType, runAction: runAction, askWizard: askWizard, askExport: askExport, formMore: formMore, askSub: askSub, askCalc: askCalc, askButton: askButton, askNote: askNote, askMenu: askMenu, drawMenu: drawMenu };
})();
