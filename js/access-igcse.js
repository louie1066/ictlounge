/* Access Intermediate (for IGCSE ICT): the extra pages of the course, on top of js/access-course.js (window.AccessCourse).
   Load order: this file, js/access-course.js, js/py-course.js. It gives window.AccessMore.

   1. Import Text Wizard, Field Options page ("importMore": true in a step's "base"): a name, a data type and Do Not Import
      for each column of the file, and Advanced > Date Order. access-course.js does the import itself (importFile).
   2. Formats ("formats": true): Percent, Euro, custom formats such as \u00a3#,##0.00, dd-mmm-yy and hh:nn:ss, Decimal Places, times ("14:30:00" in a
      date field), and Yes/No fields as a text box. In a field: "format", "decimals": 1, "control": "text".
   3. Calculated fields in a query ("calc": true): ["Total_Cost", {"calc": "[Days]*[Daily_Price]", "format": "Currency", "decimals": 2}] in "grid".
   4. Report Design View ("reportMore": true). A report then has "layout": "tabular" or "columnar", "header", "pageHeader", "pageFooter" and "footer":
      lists of {"text": "Words", "align": "left"} and {"label": "Average price", "source": "=Avg([Daily_Price])", "format": "Currency", "decimals": 2},
      and in a column "align", "format" and "decimals".
   5. Labels ("labels": true): a report with "labels": {"across": 2, "lines": ["{First_Name} {Last_Name}", ...], "bold": [1], "sizes": [14, 11, 11]}.
   6. Form controls ("formMore": true): in a box "control": "combo", "radio" or "check" and "list"; "style" of the form: {"font", "title", "labels", "boxes", "gap"}.
   The checks and the steps of a solution for all this are in moreCheck and moreStep. link() gets the helpers of access-course.js. */
(function () {
  "use strict";

  // The data types in the list of the wizard -> [type, size] of the engine
  var TYPES = [["Short Text", "text", ""], ["Long Integer", "number", "Long Integer"], ["Double", "number", "Double"], ["Currency", "money", ""], ["Date With Time", "date", ""], ["Yes/No", "yesno", ""]];
  function label(c) { return TYPES.filter(function (x) { return x[1] === c.type && (!x[2] || x[2] === (c.size || "Long Integer")); })[0][0]; }

  // o: what the wizard knows so far. h: helpers of access-course.js. back and next: the pages before and after
  function fieldPage(o, h, back, next) {
    var lines = h.splitCsv(o.file.text, o.sep), names = o.head ? lines.shift() : lines[0].map(function (x, i) { return "Field" + (i + 1); });
    var key = o.file.name + o.sep + o.head;
    if (o.colsFor !== key) { o.cols = h.importCols(names, lines, o.order); o.colsFor = key; o.keyName = ""; }
    var at = 0;
    var which = h.picker("Column", names.map(function (n, i) { return [String(i), n]; }), "0");
    var name = h.textField("Field Name", o.cols[0].name);
    var type = h.picker("Data Type", TYPES.map(function (x) { return [x[0], x[0]]; }), label(o.cols[0]));
    var skip = h.option("checkbox", "", "Do not import field (Skip)", false);
    var order = h.picker("Advanced: Date Order", [["MDY", "MDY"], ["DMY", "DMY"]], o.order);
    var look = h.elx("p", "acc-ask"), msg = h.message();
    function keep() { var c = o.cols[at], t = TYPES.filter(function (x) { return x[0] === type[1].value; })[0]; c.name = name[1].value.trim(); c.type = t[1]; c.size = t[2]; c.skip = skip[1].checked; }
    function show() {
      var c = o.cols[at];
      name[1].value = c.name; type[1].value = label(c); skip[1].checked = c.skip;
      look.textContent = "In the file: " + lines.slice(0, 4).map(function (l) { return l[at] || "(empty)"; }).join("  |  ");
    }
    which[1].addEventListener("change", function () { keep(); at = +which[1].value; show(); });
    order[1].addEventListener("change", function () {   // a new date order: Access reads the dates again
      keep();
      o.order = order[1].value;
      h.importCols(names, lines, o.order).forEach(function (x, i) { if (x.type === "date") { o.cols[i].type = "date"; o.cols[i].size = ""; } });
      show();
    });
    function leave(to) { keep(); h.shut(); to(); }
    function forward() {
      keep();
      var empty = o.cols.filter(function (c) { return !c.skip && !c.name; }).length;
      if (empty) { msg.textContent = "Every field needs a name."; return; }
      leave(next);
    }
    show();
    h.ask("Import Text Wizard", [which[0], look, name[0], type[0], skip[0], order[0], msg], h.foot(function () { leave(back); }, forward), h.keys(forward));
    which[1].focus({ preventScroll: true });
  }

  /* ---------- 2. Formats ---------- */

  var NAMED = { number: ["General Number", "Currency", "Euro", "Fixed", "Standard", "Percent"], date: ["General Date", "Long Date", "Medium Date", "Short Date", "Long Time", "Medium Time", "Short Time"], yesno: ["True/False", "Yes/No", "On/Off"] };
  NAMED.money = NAMED.number;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], DAY = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  function two(n) { return ("0" + n).slice(-2); }
  function isTime(v) { return /^\d\d:\d\d:\d\d$/.test(v); }
  function toNum(v) {   // a date is the number of days since 30-Dec-1899, and a time is a part of a day, as Access stores them
    var m;
    if (typeof v !== "string") { return v; }
    m = v.split(":");
    return isTime(v) ? (+m[0] * 3600 + +m[1] * 60 + +m[2]) / 86400 : Date.parse(v + "T00:00:00Z") / 864e5 + 25569;
  }
  function fromNum(n) {
    var s;
    if (Math.abs(n) >= 1) { return new Date(Math.round((Math.floor(n) - 25569) * 864e5)).toISOString().slice(0, 10); }
    s = Math.round(Math.abs(n) * 86400) % 86400;
    return two(Math.floor(s / 3600)) + ":" + two(Math.floor(s / 60) % 60) + ":" + two(s % 60);
  }
  function fixed(n, d) { var k = Math.pow(10, d), a = Math.abs(n); return (Math.round(a * k + 1e-7) / k).toFixed(d); }
  function commas(s) { var p = s.split("."); return p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ",") + (p[1] ? "." + p[1] : ""); }
  function canon(type, s) { s = String(s || "").trim(); return (NAMED[type] || []).filter(function (x) { return x.toLowerCase() === s.toLowerCase(); })[0] || s; }   // "percent" becomes "Percent"
  function dateText(v, f) {   // a custom date or time format: d dd ddd dddd m mm mmm mmmm yy yyyy h hh n nn s ss AM/PM. m or mm after an hour means minutes
    var time = isTime(v), y = time ? 1899 : +v.slice(0, 4), m = time ? 12 : +v.slice(5, 7), d = time ? 30 : +v.slice(8), t = time ? v.split(":").map(Number) : [0, 0, 0], half = /am\/pm/i.test(f), hour = false, w = new Date(Date.UTC(y, m - 1, d)).getUTCDay();
    return f.replace(/"([^"]*)"|\\(.)|am\/pm|d{1,4}|m{1,4}|y{4}|yy|h{1,2}|n{1,2}|s{1,2}/gi, function (x, q, b) {
      var k = x.toLowerCase(), h = half ? t[0] % 12 || 12 : t[0], was = hour;
      if (q !== undefined || b) { return q !== undefined ? q : b; }
      hour = /^h/.test(k);
      if (k === "am/pm") { return t[0] < 12 ? "AM" : "PM"; }
      if (was && /^m{1,2}$/.test(k)) { k = k.replace(/m/g, "n"); }
      return { d: d, dd: two(d), ddd: DAY[w].slice(0, 3), dddd: DAY[w], m: m, mm: two(m), mmm: MON[m - 1].slice(0, 3), mmmm: MON[m - 1], yy: two(y % 100), yyyy: y, h: h, hh: two(h), n: t[1], nn: two(t[1]), s: t[2], ss: two(t[2]) }[k];
    });
  }
  var DATES = { "General Date": "d-mmm-yyyy", "Short Date": "dd/mm/yyyy", "Medium Date": "dd-mmm-yy", "Long Date": "dddd, d mmmm yyyy", "Long Time": "hh:nn:ss", "Medium Time": "hh:nn AM/PM", "Short Time": "hh:nn" };
  function numText(n, f, dec) {   // a number with a format that has a name, or with a custom one such as \u00a3#,##0.00 or 0.0%
    var sign = n < 0 ? "-" : "", auto = dec === undefined || dec === null || dec === "", m, max, min, s;
    if (f === "Percent") { return sign + fixed(n * 100, auto ? 2 : dec) + "%"; }
    if (f === "Fixed") { return sign + fixed(n, auto ? 2 : dec); }
    if (f === "Standard") { return sign + commas(fixed(n, auto ? 2 : dec)); }
    if (f === "Currency" || f === "Euro") { return sign + (f === "Euro" ? "\u20ac" : "$") + commas(fixed(n, auto ? 2 : dec)); }
    m = /^([^0#]*)([0#,]+)(?:\.([0#]+))?(.*)$/.exec(f.replace(/"([^"]*)"/g, "$1").replace(/\\/g, ""));
    if (!m) { return String(n); }
    max = (m[3] || "").length; min = (m[3] || "").replace(/#/g, "").length;
    s = fixed(/%/.test(m[4]) ? n * 100 : n, max);
    while (max > min && /0$/.test(s)) { s = s.slice(0, -1); max--; }
    s = s.replace(/\.$/, "");
    return sign + m[1] + (m[2].indexOf(",") >= 0 ? commas(s) : s) + m[4];
  }
  // The text of a value, or undefined when access-course.js shows it well already
  function show(type, v, format, dec) {
    var auto = dec === undefined || dec === null || dec === "";
    if (type === "yesno") { return !format || format === "Yes/No" ? undefined : format.split("/")[v ? 0 : 1]; }
    if (v === null || v === undefined) { return undefined; }
    if (type === "date") { return isTime(v) ? dateText(v, !format || format === "General Date" ? "hh:nn:ss" : DATES[format] || format) : !format || format === "Long Date" || format === "Medium Date" ? undefined : dateText(v, DATES[format] || format); }
    if (type !== "number" && type !== "money" || !format || format === "General Number") { return type === "money" && format === "General Number" ? String(v) : undefined; }
    if (DATES[format] || !/[0#]/.test(format) && /[dmyhns]{2}/i.test(format) && NAMED.number.indexOf(format) < 0) { return dateText(fromNum(v), DATES[format] || format); }   // a time that was worked out
    return auto && (format === "Fixed" || format === "Standard" || type === "money" && format === "Currency") ? undefined : numText(v, format, dec);
  }
  function badFormat(type, s) {   // why this format does not fit the data type, or ""
    if (!s || NAMED[type] && NAMED[type].indexOf(s) >= 0) { return ""; }
    if (type === "yesno") { return "Choose True/False, Yes/No or On/Off."; }
    if (type === "date") { return /^[dmyhnsap\/:\-., "\\]+$/i.test(s) && /[dmyhn]/i.test(s) ? "" : "Use d, m and y for a date and h, n and s for a time, such as dd-mmm-yy or hh:nn:ss."; }
    return /[0#]/.test(s) ? "" : "A format for numbers needs 0 or #, such as \u00a3#,##0.00 or 0.0%. You can also choose one from the list.";
  }
  function readMore(type, raw, size) {   // typed values that only this course needs -> {v} or {bad}, or null
    var s = String(raw === undefined || raw === null ? "" : raw).trim(), m, n;
    if (type === "yesno") { return typeof raw === "string" && s && !/^(yes|no|true|false|on|off|-1|0|1)$/i.test(s) ? { bad: "This is a Yes/No field, so type Yes or No, or press Esc." } : null; }
    if ((type === "number" || type === "money") && (m = /^(-?\d+\.?\d*|-?\.\d+)\s*%$/.exec(s))) { n = Number((Number(m[1]) / 100).toFixed(8)); return { v: size === "Long Integer" ? Math.round(n) : n }; }
    if (type === "date" && (m = /^(\d{1,2})[:.](\d{2})(?:[:.](\d{2}))?\s*(am|pm)?$/i.exec(s))) {
      n = +m[1];
      if (m[4]) { n = n % 12 + (/pm/i.test(m[4]) ? 12 : 0); }
      return n > 23 || +m[2] > 59 || +(m[3] || 0) > 59 ? { bad: "There is no such time. Type a time like 14:30, or press Esc." } : { v: two(n) + ":" + m[2] + ":" + (m[3] || "00") };
    }
    return null;
  }

  /* ---------- 3. Calculated fields ---------- */

  var A = null;   // the helpers of access-course.js, from link()

  // "Total_Cost: [Days]*[Daily_Price]" -> {name, tree, text: the calculation as Access writes it, fields} or {bad}
  var X = typeof window !== "undefined" ? function () { return window.AccessExtra; } : function () { return require("./access-advanced.js"); };   // Access Advanced: js/access-advanced.js
  function adv() { return !!X() && X().isOn(); }
  function parseCalc(raw) {
    if (adv()) { return X().parseCalc(raw); }
    var s = String(raw || "").trim(), at = s.search(/:/), name = at >= 0 ? s.slice(0, at).trim() : "", x = at >= 0 ? s.slice(at + 1).trim() : s, toks = [], i = 0, m, end = 0, re = /\s*(?:(\d+\.?\d*|\.\d+)|\[([^\]]+)\](?:[!.]\[([^\]]+)\])?|([A-Za-z_]\w*)|([-+*\/()]))/g, fields = [];
    if (!s) { return { bad: "Type a name, a colon and then the calculation, such as Total_Cost: [Days]*[Daily_Price]." }; }
    if (at < 0 && !/[-+*\/]/.test(s)) { return { bad: "Type a name, a colon and then the calculation, such as Total_Cost: [Days]*[Daily_Price]." }; }
    if (/^=/.test(x) || /^=/.test(name)) { return { bad: "In a query, a calculation has no = at the start. Take out the = sign." }; }
    if (/[\u00d7\u00f7]/.test(x) || /\]\s*x\s*[\[\d]/i.test(x)) { return { bad: "Use * to multiply and / to divide." }; }
    if (/%/.test(x)) { return { bad: "Access cannot read % in a calculation. Write 15% as 0.15." }; }
    if (/[$\u00a3\u20ac]/.test(x)) { return { bad: "Leave out the money sign. Type only the number." }; }
    if (/[.!`\[\]]/.test(name)) { return { bad: "A field name cannot have any of these: . ! ` [ ]" }; }
    if ((x.match(/\[/g) || []).length !== (x.match(/\]/g) || []).length) { return { bad: "A square bracket is missing. Each field name needs one at each end, such as [Days]." }; }
    while ((m = re.exec(x)) && m.index === end) { end = re.lastIndex; toks.push(m[1] !== undefined ? ["n", Number(m[1]), m[1]] : m[2] !== undefined ? ["f", m[3] || m[2], m[3] ? m[2] : ""] : m[4] ? ["f", m[4], ""] : ["o", m[5]]); }
    if (x.slice(end).trim()) { return { bad: "Access cannot read this part: " + x.slice(end).trim() + ". Use field names in square brackets, numbers, + - * / and round brackets." }; }
    function no(w) { return new Error(w || "This calculation is not finished. Check it from left to right."); }
    function is(o) { return toks[i] && toks[i][0] === "o" && toks[i][1] === o; }
    function part() {
      var t = toks[i++], a;
      if (!t) { throw no(); }
      if (t[0] === "n") { return t; }
      if (t[0] === "f") { fields.push([t[1], t[2]]); return t; }
      if (t[1] === "-") { return ["neg", part()]; }
      if (t[1] === "(") { a = sum(); if (!is(")")) { throw no("A round bracket is missing. Every ( needs a )."); } i++; return ["(", a]; }
      throw no(t[1] === ")" ? "There is a ) with no ( before it." : "");
    }
    function times() { var a = part(), o; while (is("*") || is("/")) { o = toks[i++][1]; a = [o, a, part()]; } return a; }
    function sum() { var a = times(), o; while (is("+") || is("-")) { o = toks[i++][1]; a = [o, a, times()]; } return a; }
    try {
      var tree = sum();
      if (i < toks.length) { throw no(is(")") ? "There is a ) with no ( before it." : "Two parts have no sign between them. Use + - * or /."); }
      return { name: name, tree: tree, text: words(tree), fields: fields };
    } catch (e) { return { bad: e.message }; }
  }
  function words(t) { return t[0] === "n" ? t[2] : t[0] === "f" ? (t[2] ? "[" + t[2] + "].[" + t[1] + "]" : "[" + t[1] + "]") : t[0] === "neg" ? "-" + words(t[1]) : t[0] === "(" ? "(" + words(t[1]) + ")" : words(t[1]) + t[0] + words(t[2]); }
  function findField(t, tree) {   // the place of [Field] or [Table].[Field] in a table or in joined tables
    var k = t.tabs ? t.tabs.map(function (x) { return A.same(x.name, tree[2]); }).indexOf(true) : -1, i;
    if (tree[2] && k >= 0) { i = A.fieldAt(t.tabs[k], tree[1]); return i < 0 ? -1 : t.off[k] + i; }
    return A.fieldAt(t, tree[1]);
  }
  function kindOf(t, x) {   // int, dbl, money, date or text
    var a, b, f;
    if (x[0] === "n") { return x[2].indexOf(".") >= 0 ? "dbl" : "int"; }
    if (x[0] === "f") { f = t.fields[findField(t, x)]; return f.t === "money" ? "money" : f.t === "date" ? "date" : f.t === "auto" || f.t === "number" && f.s !== "Double" ? "int" : f.t === "number" ? "dbl" : f.t; }
    if (x[0] === "neg" || x[0] === "(") { return kindOf(t, x[1]); }
    a = kindOf(t, x[1]); b = kindOf(t, x[2]);
    if (/text|long|yesno/.test(a + b)) { return "text"; }
    if (a === "date" || b === "date") { return a === b || /[*\/]/.test(x[0]) ? "dbl" : "date"; }
    return x[0] === "/" ? "dbl" : a === "dbl" || b === "dbl" ? "dbl" : a === "money" || b === "money" ? "money" : "int";
  }
  function work(t, x, v) {   // the value for one record. An empty field makes the answer empty
    var a, b;
    if (x[0] === "n") { return x[1]; }
    if (x[0] === "f") { return toNum(v[findField(t, x)]); }
    if (x[0] === "neg") { a = work(t, x[1], v); return a === null ? null : -a; }
    if (x[0] === "(") { return work(t, x[1], v); }
    a = work(t, x[1], v); b = work(t, x[2], v);
    if (a === null || b === null || x[0] === "/" && b === 0) { return null; }
    return x[0] === "+" ? a + b : x[0] === "-" ? a - b : x[0] === "*" ? a * b : a / b;
  }
  function calcOn(t, c) {   // a calculated field on this table -> {f: the field, get: function (values of a record)} or {bad}
    if (adv()) { return X().calcOn(t, c); }
    var p = parseCalc(c.r !== undefined ? c.r : (c.f || "") + ": " + c.x), lost, kind;
    if (p.bad) { return p; }
    if (A.fieldAt(t, p.name || "Expr1") >= 0) { return { bad: "The table already has a field called " + p.name + ". Give the calculation a different name." }; }
    lost = p.fields.filter(function (x) { return findField(t, ["f", x[0], x[1]]) < 0; })[0];
    if (lost) { return { bad: "Access does not know the field " + lost[0] + ", so it would ask you to Enter Parameter Value. Check the spelling." }; }
    kind = kindOf(t, p.tree);
    if (kind === "text") { return { bad: "Data type mismatch: you can only calculate with numbers, money and dates." }; }
    return { p: p, f: A.makeField(p.name || "Expr1", kind === "money" ? "money" : kind === "date" ? "date" : "number", kind === "dbl" ? { size: "Double" } : null, -1),
      get: function (v) { var n = work(t, p.tree, v); return n === null || !isFinite(n) ? null : kind === "date" ? fromNum(n) : Number(n.toFixed(9)); } };
  }
  function withCalc(t, q) {   // the table with the calculated fields of the query at the end of each record
    var cc = q.cols.filter(function (c) { return c.x !== undefined; }), all = [], bad = null;
    cc.forEach(function (c) { var x = calcOn(t, c); if (x.bad && !bad) { bad = { bad: x.bad, col: q.cols.indexOf(c), part: "f" }; } all.push(x); });
    if (bad) { return bad; }
    return Object.assign({}, t, { cc: cc, cn: t.fields.length, lock: true, hid: [], fields: t.fields.concat(all.map(function (x) { return x.f; })),
      rows: A.allRows(t).map(function (r) { return { k: r.k, from: r.from, parts: r.parts, v: r.v.concat(all.map(function (x) { return x.get(r.v); })) }; }) });
  }
  function baseOf(st, q) { return q.tb.length > 1 ? A.joined(st, q) : A.tableOf(st, q.tb[0]) || (adv() ? X().asTable(st, q.tb[0]) : null); }
  function calcField(st, q, c) { var x = q.tb.length ? calcOn(baseOf(st, q), c) : { bad: 1 }; return x.bad ? { n: c.f || "this field", t: "number", s: "Double", f: "" } : x.f; }   // for the criteria
  function calcText(c) { return c.r !== undefined ? c.r : c.f + ": " + c.x; }
  function setCalc(c, raw) {   // what was typed goes in the column -> "" or what to tell the learner
    var p = parseCalc(raw);
    if (p.bad) { c.r = String(raw).trim(); c.x = c.x || ""; return p.bad; }
    c.f = p.name || "Expr1"; c.x = p.text; delete c.r;
    return "";
  }

  /* ---------- 4. Report Design View. r.m: {rh, ph, pf, rf}: the extra items in the report header, page header, page footer and report footer:
     {k: "l", t: text, a: alignment} or {k: "c", l: its label, s: "=Avg([Field])", fm: format, p: decimal places}. r.lay: "tabular" or "columnar". In a column of r.box: a, fm, p ---------- */

  var PARTS = [["rh", "Report Header"], ["ph", "Page Header"], ["de", "Detail"], ["pf", "Page Footer"], ["rf", "Report Footer"]];
  var HOW = { sum: "Sum", avg: "Avg", max: "Max", min: "Min", count: "Count" };
  var GROUP = [["gh", "Group Header"], ["gf", "Group Footer"]];
  function partsOf(r) { return r.grp && adv() ? [PARTS[0], PARTS[1], GROUP[0], PARTS[2], GROUP[1], PARTS[3], PARTS[4]] : PARTS; }
  function partName(s) { return PARTS.concat(GROUP).filter(function (x) { return x[0] === s; })[0][1]; }
  function partKey(name) { return PARTS.filter(function (x) { return x[1] === name; })[0][0]; }
  function itemOf(x) { return x.source ? { k: "c", l: x.label || "", s: x.source, fm: x.format || "", p: x.decimals } : { k: "l", t: x.text, a: x.align || "left" }; }
  function readMoreReport(r, x) {
    r.m = { rh: (x.header || []).map(itemOf), ph: (x.pageHeader || []).map(itemOf), pf: (x.pageFooter || []).map(itemOf), rf: (x.footer || []).map(itemOf) };
    if (x.groupHeader) { r.m.gh = x.groupHeader.map(itemOf); }
    if (x.groupFooter) { r.m.gf = x.groupFooter.map(itemOf); }
    r.lay = x.layout || "tabular";
    if (x.labels) { r.lab = readLabels(x.labels); }
  }
  function parseControl(raw) {   // "=Avg([Daily_Price])" -> {how, field} or {bad}
    if (adv()) { return X().parseControl(raw); }
    var s = String(raw || "").trim(), m;
    if (!s) { return { bad: "Type a formula, such as =Avg([Daily_Price])." }; }
    if (s.charAt(0) !== "=") { return { bad: "A formula on a report starts with =, such as =Avg([Daily_Price])." }; }
    m = /^=\s*([A-Za-z]+)\s*\(\s*(?:\[([^\]]+)\]|(\*)|([A-Za-z_]\w*))\s*\)$/.exec(s);
    if (!m) { return { bad: "Access cannot read this formula. Write it like =Avg([Daily_Price]), with both brackets." }; }
    if (!HOW[m[1].toLowerCase()]) { return { bad: "Access does not know " + m[1] + ". Use Sum, Avg, Max, Min or Count." + (/^(average|mean)$/i.test(m[1]) ? " The word for average is Avg." : "") }; }
    if (m[3] && m[1].toLowerCase() !== "count") { return { bad: "Only Count works with *. " + HOW[m[1].toLowerCase()] + " needs a field name in square brackets." }; }
    return { how: HOW[m[1].toLowerCase()], field: m[2] || m[4] || "", text: "=" + HOW[m[1].toLowerCase()] + "(" + (m[3] ? "*" : "[" + (m[2] || m[4]) + "]") + ")" };
  }
  function control(t, it, where, rows) {   // -> {text: what the report shows, n: the value, type} for a calculated control. rows: the records of a group (Access Advanced)
    if (adv()) { return X().control(t, it, where, rows); }
    var p = parseControl(it.s), i, list, f, n, type;
    if (p.bad) { return { text: "#Error", why: p.bad }; }
    if (where === "ph" || where === "pf") { return { text: "#Error", why: "A total cannot be in the page header or the page footer. Put it in the report footer." }; }
    i = p.field ? A.fieldAt(t, p.field) : -1;
    if (p.field && i < 0) { return { text: "#Error", why: "The report has no field called " + p.field + "." }; }
    f = i >= 0 ? t.fields[i] : null;
    list = A.allRows(t).map(function (r) { return i < 0 ? 1 : r.v[i]; }).filter(function (v) { return v !== null; });
    if (p.how === "Count") { return { text: numShow("number", list.length, it), n: list.length, field: p.field, how: p.how }; }
    if (f.t === "text" || f.t === "long" || f.t === "yesno") { if (p.how === "Sum" || p.how === "Avg") { return { text: "#Error", why: p.how + " needs a field with numbers." }; } return { text: list.sort()[p.how === "Max" ? list.length - 1 : 0] || "", field: p.field, how: p.how }; }
    list = list.map(toNum);
    if (!list.length) { return { text: "", field: p.field, how: p.how }; }
    n = p.how === "Max" ? Math.max.apply(null, list) : p.how === "Min" ? Math.min.apply(null, list) : list.reduce(function (a, b) { return a + b; }, 0) / (p.how === "Avg" ? list.length : 1);
    n = Number(n.toFixed(9));
    type = f.t === "date" && p.how !== "Sum" ? "date" : "number";
    return { text: numShow(type, type === "date" ? fromNum(n) : n, it), n: n, field: p.field, how: p.how };
  }
  function numShow(type, v, it) { return A.showValue(type, v, it.fm || "", it.p); }
  function sideOf(t, b) { var f = t.fields[A.fieldAt(t, b.f)]; return b.a || (f && (A.isNum(f) || f.t === "date") ? "right" : "left"); }   // where the values of a column line up
  function today() { var d = new Date(); return DAY[d.getDay()] + ", " + d.getDate() + " " + MON[d.getMonth()] + " " + d.getFullYear(); }

  function repHtml(st, r, mode) {   // as repHtml in access-course.js: "report", "layout" or "preview"
    if (r.lab) { return labelHtml(st, r, mode); }
    var t = A.srcOf(st, r), lines = A.repLines(st, r, t), esc = A.escHtml, side = r.box.map(function (b) { return sideOf(t, b); }), num = r.box.map(function (b) { var f = t.fields[A.fieldAt(t, b.f)]; return f && (A.isNum(f) || f.t === "date"); }), wide = A.repWide(r), cap = A.PAPER[r.land], room = A.LINES[r.land], col = r.lay === "columnar", out = "", pages = [], page = [], used;
    var left = col ? r.box.reduce(function (m, b) { return Math.max(m, b.l.length); }, 0) + 2 : 0;
    function cell(tag, n, inner) { return "<" + tag + ' class="acc-rc is-' + side[n] + '" data-c="' + n + '"' + (tag === "th" ? ' scope="' + (col ? "row" : "col") + '"' : "") + ">" + inner + "</" + tag + ">"; }
    function value(s, n) { return esc(num[n] && s.length > r.box[n].w ? new Array(r.box[n].w + 1).join("#") : s); }
    function items(key) { return r.m[key].map(function (it) { var c; if (it.k === "l") { return '<p class="acc-rlabel is-' + it.a + '">' + esc(it.t) + "</p>"; } c = control(t, it, key); return '<p class="acc-rlabel">' + (it.l ? esc(it.l) + " " : "") + "<b>" + esc(c.text) + "</b></p>"; }).join(""); }
    function heads() { return "<thead><tr>" + r.box.map(function (b, n) { return cell("th", n, esc(b.l)); }).join("") + "</tr></thead>"; }
    function cols(list) { return "<colgroup>" + list.map(function (w) { return '<col style="width:' + w + 'ch">'; }).join("") + "</colgroup>"; }
    function table(list, foot) {
      if (col) {
        return '<table class="acc-rt" style="width:' + wide + 'ch">' + cols([left, wide - left]) + "<tbody>" + list.filter(function (l) { return l.k === "row"; }).map(function (l) { return l.c.map(function (c, n) { return '<tr class="acc-r-row' + (n === l.c.length - 1 ? " is-last" : "") + '">' + cell("th", n, esc(r.box[n].l)) + cell("td", n, value(c, n)) + "</tr>"; }).join(""); }).join("") + "</tbody></table>" + (foot ? items("rf") : "");
      }
      return '<table class="acc-rt" style="width:' + wide + 'ch">' + cols(r.box.map(function (b) { return b.w + 2; })) + heads() + "<tbody>" + list.map(function (l) { if (l.k === "gf") { return lineRows(r.m.gf, "gf", l.rows); } return '<tr class="acc-r-' + l.k + '">' + l.c.map(function (c, n) { return cell("td", n, typeof c === "string" ? value(c, n) : ""); }).join("") + "</tr>" + (l.k === "group" && r.m.gh ? lineRows(r.m.gh, "gh", l.rows) : ""); }).join("") + (foot ? footRows() : "") + "</tbody></table>";
    }
    function footRows() { return lineRows(r.m.rf, "rf"); }
    function lineRows(list, where, rows) {   // a calculated control stands under the column of its field, with its label on the left
      return list.map(function (it, k) {
        var c, n;
        if (it.k === "l") { return '<tr class="acc-r-foot' + (k ? "" : " is-first") + '"><td class="acc-rc is-' + it.a + '" colspan="' + r.box.length + '">' + esc(it.t) + "</td></tr>"; }
        c = control(t, it, where, rows); n = r.box.map(function (b) { return A.same(b.f, c.field || ""); }).indexOf(true);
        if (where === "gh" || !c.how && adv()) { return '<tr class="acc-r-foot' + (k || where === "gh" ? "" : " is-first") + '"><td class="acc-rc" colspan="' + r.box.length + '">' + (it.l ? esc(it.l) + " " : "") + "<b>" + esc(c.text) + "</b></td></tr>"; }
        if (n < 0) { n = r.box.length - 1; }
        return (n ? "" : '<tr class="acc-r-foot' + (k ? "" : " is-first") + '"><td class="acc-rc" colspan="' + r.box.length + '">' + esc(it.l) + "</td></tr>") + '<tr class="acc-r-foot' + (k || !n ? "" : " is-first") + '">' + (n ? '<td class="acc-rc is-right" colspan="' + n + '">' + esc(it.l) + "</td>" : "") + '<td class="acc-rc is-' + side[n] + '" data-total="' + k + '"><b>' + esc(c.text) + "</b></td>" + (n < r.box.length - 1 ? '<td class="acc-rc" colspan="' + (r.box.length - 1 - n) + '"></td>' : "") + "</tr>";
      }).join("");
    }
    var title = '<p class="acc-rtitle">' + esc(r.title) + "</p>", kind = col ? " is-columnar" : "";
    if (!r.box.length) { return '<div class="acc-rep">' + title + '<p class="acc-none">This report has no columns.</p></div>'; }
    if (mode !== "preview") { return '<div class="acc-rep' + kind + '">' + title + items("rh") + items("ph") + '<div class="acc-rbody">' + table(lines, true) + (mode === "layout" ? '<span class="acc-redge" style="left:' + cap + 'ch"></span>' : "") + "</div>" + items("pf") + "</div>"; }
    var each = r.m.ph.length + r.m.pf.length;
    used = 6 + r.m.rh.length + each;
    lines.forEach(function (l) {
      var size = col ? (l.k === "row" ? r.box.length + 1 : 0) : l.k === "row" ? 1 : l.k === "group" ? 1 + (r.m.gh || []).length : l.k === "gf" ? r.m.gf.length : 0;
      if (page.length && used + size + (l.k === "group" ? 1 : 0) > room) { pages.push(page); page = []; used = 2 + each; }
      page.push(l); used += size;
    });
    if (used + r.m.rf.length + 1 > room) { pages.push(page); page = []; }
    pages.push(page);
    pages.forEach(function (list, p) {
      for (var x = 0, across = A.repAcross(r); x < across; x++) {
        out += '<div class="acc-page' + (r.land ? " is-land" : "") + kind + '" role="group" aria-label="Page ' + (p * across + x + 1) + " of " + pages.length * across + '"><div class="acc-pagein" style="width:' + cap + 'ch"><div style="margin-left:-' + x * cap + 'ch;width:' + Math.max(wide, cap) + 'ch">' + (p ? "" : title + items("rh")) + items("ph") + table(list, p === pages.length - 1) + "</div></div>" + (x ? "" : items("pf")) + '<p class="acc-pageno acc-pagefoot"><span>' + today() + "</span><span>Page " + (p * across + x + 1) + " of " + pages.length * across + "</span></p></div>";
      }
    });
    return '<div class="acc-pages">' + out + "</div>";
  }

  /* ---------- 5. Labels. r.lab: {ac: across, line: ["{First_Name} {Last_Name}"], b: [bold], z: [font size in points]} ---------- */

  var SIZES = [{ d: "99.1 mm x 67.7 mm", ac: 2, dn: 4 }, { d: "99.1 mm x 38.1 mm", ac: 2, dn: 7 }, { d: "63.5 mm x 38.1 mm", ac: 3, dn: 7 }, { d: "199.6 mm x 143.5 mm", ac: 1, dn: 2 }];
  function readLabels(x) { var l = x.lines || []; return { i: x.size !== undefined ? x.size : SIZES.map(function (s) { return s.ac; }).indexOf(x.across || 2), line: l.slice(), b: l.map(function (y, k) { return (x.bold || []).indexOf(k + 1) >= 0 ? 1 : 0; }), z: l.map(function (y, k) { return (x.sizes || [])[k] || 11; }) }; }
  function lineText(t, line, v) { return line.replace(/\{([^}]+)\}/g, function (m, n) { var i = A.fieldAt(t, n); return i < 0 ? "#Name?" : A.shown(t.fields[i], v[i]); }).trim(); }
  function labelRows(st, r) { var t = A.srcOf(st, r); return [t, A.repLines(st, Object.assign({}, r, { box: t.fields.map(function (f) { return { f: f.n }; }) }), t).filter(function (l) { return l.k === "row"; }).length ? sorted(t, r) : []]; }
  function sorted(t, r) { return A.allRows(t).map(function (x, i) { return { v: x.v, i: i }; }).sort(function (a, b) { for (var i = 0, j, c; i < r.sort.length; i++) { j = A.fieldAt(t, r.sort[i][0]); c = A.compare(t.fields[j], a.v[j], b.v[j]) * r.sort[i][1]; if (c) { return c; } } return a.i - b.i; }).map(function (x) { return x.v; }); }
  function labelRoom(r) { return Math.floor(78 / SIZES[r.lab.i].ac) - 4; }   // characters of 11 points on one line
  function tooLong(st, r) {   // the first line that does not fit its label, or null
    var x = labelRows(st, r), room = labelRoom(r), out = null, high = r.lab.z.reduce(function (a, z) { return a + z * 1.35; }, 0);
    x[1].forEach(function (v) { r.lab.line.forEach(function (l, k) { var s = lineText(x[0], l, v); if (!out && s.length * r.lab.z[k] / 11 * (r.lab.b[k] ? 1.06 : 1) > room) { out = s; } }); });
    return out || (high > 640 / SIZES[r.lab.i].dn ? "the last line" : null);
  }
  function labelHtml(st, r, mode) {
    var x = labelRows(st, r), z = SIZES[r.lab.i], per = z.ac * z.dn, out = "", esc = A.escHtml, n = Math.max(1, Math.ceil(x[1].length / per));
    function one(v) { return '<div class="acc-label">' + r.lab.line.map(function (l, k) { return '<p style="font-size:' + (r.lab.z[k] / 11).toFixed(2) + "em" + (r.lab.b[k] ? ";font-weight:700" : "") + '">' + (esc(lineText(x[0], l, v)) || "&nbsp;") + "</p>"; }).join("") + "</div>"; }
    if (mode !== "preview") { return '<div class="acc-labels is-one">' + x[1].map(one).join("") + "</div>"; }   // as in Access: only Print Preview shows the labels side by side
    for (var p = 0; p < n; p++) { out += '<div class="acc-page is-sheet" role="group" aria-label="Page ' + (p + 1) + " of " + n + '"><div class="acc-labels" style="grid-template-columns:repeat(' + z.ac + ",minmax(0,1fr));grid-auto-rows:" + (74 / z.dn).toFixed(1) + 'em">' + x[1].slice(p * per, p * per + per).map(one).join("") + "</div></div>"; }
    return '<div class="acc-pages">' + out + "</div>";
  }
  function trimText(line) {   // the Control Source of a line in Design View: =Trim([First_Name] & " " & [Last_Name])
    var parts = line.split(/(\{[^}]+\})/).filter(Boolean).map(function (x) { return x.charAt(0) === "{" ? "[" + x.slice(1, -1) + "]" : '"' + x + '"'; });
    return parts.length === 1 ? parts[0].replace(/^"|"$|^\[|\]$/g, "") : "=Trim(" + parts.join(" & ") + ")";
  }

  /* ---------- Checks ---------- */

  function moreCheck(c, st) {   // -> [ok, what is there now], or null when access-course.js does this check
    var t, f, q, r, x, y, got, i;
    function named(list) { return c.name ? list.filter(function (o) { return [].concat(c.name).some(function (n) { return A.same(n, o.name); }); })[0] : list.filter(function (o) { return o.name === st.act; })[0] || list[list.length - 1]; }
    function near(a, list) { return [].concat(list).some(function (w) { return plain(a) === plain(w); }); }
    function plain(s) { return String(s).toLowerCase().replace(/[:\s]+/g, " ").trim(); }
    if (c.type === "format") {   // how a value of the field "name" looks: "value" and "is" (or a list). "control": "text" or "check" for a Yes/No field
      t = A.tableOf(st, c.table); f = t && t.fields[A.fieldAt(t, c.name)];
      if (!f) { return [false, "not there"]; }
      if (c.control && (f.dc || "check") !== c.control) { return [false, f.dc === "text" ? "a text box" : "a check box"]; }
      got = "is" in c ? A.shown(f, c.value) : "";
      return [!("is" in c) || [].concat(c.is).indexOf(got) >= 0, got + (t.draft && JSON.stringify(t.draft) !== JSON.stringify(A.draftOf(t)) ? " (the new design is not saved yet)" : "")];
    }
    if (c.type === "query_calc" || c.type === "query_format") {   // query_calc: the field "field" (this exact name) gives the same values as the calculation "same"
      q = named(st.qs);
      if (!q) { return [false, "no query yet"]; }
      x = q.cols.filter(function (o) { return o.f === c.field; })[0];
      if (!x) { y = q.cols.filter(function (o) { return o.x !== undefined; })[0]; return [false, y ? "a field called " + (y.f || "nothing yet") : "no calculated field"]; }
      if (c.type === "query_format") { r = A.runQuery(st, q); if (r.bad) { return [false, "the query cannot run"]; } f = r.fields[A.fieldAt(r, c.field)]; got = f ? A.shown(f, c.value) : "hidden"; return [[].concat(c.is).indexOf(got) >= 0, got]; }
      if (x.x === undefined) { return [false, "a field from the table"]; }
      t = baseOf(st, q); y = calcOn(t, x); f = calcOn(t, { f: "Check_it", x: c.same });
      if (y.bad) { return [false, "a calculation with a mistake"]; }
      got = A.allRows(t).map(function (o) { return o.v; });
      got = got.concat(got.map(function (v, k) { return v.map(function (z, j) { return typeof z === "number" ? z * (1.5 + k * 0.25) + j : z; }); }));   // and with other numbers, so a lucky answer does not pass
      if (adv()) { return [got.every(function (v) { var a = y.get(v), b = f.get(v); return typeof a === "number" && typeof b === "number" ? Math.abs(a - b) < 1e-5 * Math.max(1, Math.abs(b)) : a === b; }), c.field + ": " + x.x]; }
      return [got.every(function (v) { var a = toNum(y.get(v)), b = toNum(f.get(v)); return a === b || a !== null && b !== null && Math.abs(a - b) < 1e-5 * Math.max(1, Math.abs(b)); }), c.field + ": " + x.x];
    }
    if (/^(report_(text|calc|align|decimals|layout|format)|label_)/.test(c.type)) {
      r = named(st.rs);
      if (!r) { return [false, "no report yet"]; }
      if (c.type.slice(0, 6) === "label_") { return labelCheck(c, st, r); }
      if (!r.m || r.lab) { return [false, "a different kind of report"]; }
      t = A.srcOf(st, r);
      if (c.type === "report_layout") { return [r.lay === c.is, r.lay]; }
      if (c.type === "report_text") {   // "has": words that must be in one label in one of the sections "in"
        x = [].concat(c.in).some(function (k) { return r.m[k].some(function (it) { return it.k === "l" && [].concat(c.has).every(function (w) { return plain(it.t).indexOf(plain(w)) >= 0; }) && (!c.align || it.a === c.align); }); });
        y = PARTS.filter(function (p) { return r.m[p[0]] && r.m[p[0]].some(function (it) { return it.k === "l"; }); }).map(function (p) { return "a label in the " + p[1].toLowerCase(); }).join(" and ");
        return [x, y || "no label yet"];
      }
      if (c.type === "report_calc") {   // "how" on "field" in the report footer. "words": the label beside it (or a list that are all right). "shows": the text
        x = r.m.rf.filter(function (it) { var p = it.k === "c" ? parseControl(it.s) : { bad: 1 }; return !p.bad && p.how === c.how && (c.how === "Count" || A.same(p.field, c.field)); })[0];
        if (!x) { y = r.m.rf.concat(r.m.rh, r.m.ph, r.m.pf).filter(function (it) { return it.k === "c"; }); return [false, y.length ? y.map(function (it) { return it.s; }).join(" and ") + (r.m.rf.some(function (it) { return it.k === "c"; }) ? "" : ", in the wrong section") : "no calculated control"]; }
        if (c.words && !near(x.l, c.words)) { return [false, x.l ? "the label \u201c" + x.l + "\u201d" : "no label beside it"]; }
        got = control(t, x, "rf").text;
        return [!c.shows || [].concat(c.shows).indexOf(got) >= 0, got];
      }
      f = [].concat(c.fields || c.field).map(function (n) { return r.box.filter(function (b) { return A.same(b.f, n); })[0] || { gone: n }; });
      if (f.some(function (b) { return b.gone; })) { return [false, f.filter(function (b) { return b.gone; })[0].gone + " is not on the report"]; }
      if (c.type === "report_align") { x = f.filter(function (b) { return sideOf(t, b) !== c.is; })[0]; return [!x, x ? x.f + " is on the " + sideOf(t, x) : ""]; }
      i = r.box.indexOf(f[0]); got = A.repLines(st, r, t).filter(function (l) { return l.k === "row"; }).map(function (l) { return l.c[i]; });
      if (c.type === "report_decimals") { x = got.filter(function (s) { return s && (s.replace(/[^\d.]/g, "").split(".")[1] || "").length !== c.is; })[0]; return [!x, x || ""]; }
      x = got.filter(function (s) { return s && !new RegExp(c.is).test(s); })[0];   // report_format: every value fits the pattern "is"
      return [!x, x || ""];
    }
    if (/^form_(control|font|gap)$/.test(c.type)) {
      f = named(st.fs);
      if (!f) { return [false, "no form yet"]; }
      if (c.type === "form_gap") { got = f.m ? f.m.gap : 0; return [got >= c.min && got <= (c.max || 99), "a gap of " + got]; }
      if (c.type === "form_font") { got = f.m ? f.m[c.part] : 11; return [(!c.min || got >= c.min) && (!c.max || got <= c.max), (f.m ? f.m.font + ", " : "") + "size " + got]; }
      x = f.box.filter(function (b) { return A.same(b.f, c.field); })[0];
      if (!x) { return [false, c.field + " is not on the form"]; }
      t = A.tableOf(st, f.of).fields[A.fieldAt(A.tableOf(st, f.of), x.f)];
      got = x.c || (t.t === "yesno" ? "check" : "text");
      if (got !== c.is) { return [false, { text: "a text box", combo: "a drop-down list", radio: "radio buttons", check: "a check box" }[got]]; }
      if (c.list && !(x.li.length === c.list.length && c.list.every(function (w, k) { return c.is === "radio" ? A.same(x.li[k], w) : x.li.some(function (z) { return A.same(z, w); }); }))) { return [false, "the choices " + x.li.join(", ")]; }
      return [true, ""];
    }
    return null;
  }
  function neatLine(s) { return String(s).toLowerCase().replace(/\s+/g, " ").replace(/ ?([,}{]) ?/g, "$1").trim(); }
  function labelCheck(c, st, r) {
    var l = r.lab, i, bad;
    if (!l) { return [false, "a report that is not made with the Label Wizard"]; }
    if (c.type === "label_size") { return [SIZES[l.i].ac === c.across, SIZES[l.i].ac + " across"]; }
    if (c.type === "label_lines") { bad = c.is.filter(function (w, k) { return ![].concat(w).some(function (x) { return neatLine(x) === neatLine(l.line[k] || ""); }); }); return [!bad.length && l.line.length === c.is.length, bad.length ? "line " + (c.is.indexOf(bad[0]) + 1) + " is " + (l.line[c.is.indexOf(bad[0])] || "empty") : l.line.length + " lines"]; }
    if (c.type === "label_look") {   // line "line" is bold (and "min" points or more), and no other line is
      i = c.line - 1; bad = l.line.map(function (x, k) { return k; }).filter(function (k) { return k !== i && (l.b[k] || c.min && l.z[k] >= l.z[i]); })[0];
      if (!l.b[i] || c.min && l.z[i] < c.min) { return [false, "line " + c.line + " is " + (l.b[i] ? "bold" : "not bold") + ", size " + l.z[i]]; }
      return [bad === undefined, bad === undefined ? "" : "line " + (bad + 1) + " stands out too"];
    }
    bad = tooLong(st, r);   // label_fits
    return [!bad, bad || ""];
  }

  /* ---------- The steps of a solution ---------- */

  function setCol(b, k, v) { if (k === "Align") { b.a = v.toLowerCase(); } else if (k === "Format") { b.fm = v; } else { b.p = +v; } }
  function moreStep(st, l) {   // true when the step is one of this file
    var m, r = A.repOf(st, st.act), f = A.formOf(st, st.act), b, p, t;
    if ((m = /^\[Label Wizard: (.+?); (\d) across; (.+?)(?:; Sort = (.+?))?; ([^;]+)\]$/.exec(l))) {
      A.keepForm(st, newLabels(st, m[1], { i: SIZES.map(function (s) { return s.ac; }).indexOf(+m[2]), lines: m[3].split(" | "), sort: (m[4] ? m[4].split(", ") : []).map(function (x) { return [x, 1]; }), title: m[5] }), m[5]);
      return true;
    }
    if ((m = /^\[Open (.+) in Design View\]$/.exec(l)) && A.repOf(st, m[1])) { r = A.repOf(st, m[1]); A.openIn(st, r.name); r.view = "design"; return true; }
    if (r && r.m) {
      if (l === "[Go to Design View]") { r.view = "design"; return true; }
      if (r.lab && (m = /^Label line (\d): (.+)$/.exec(l))) { m[2].split(", ").forEach(function (x) { var y = x.split(" = "); if (y[0] === "Bold") { r.lab.b[m[1] - 1] = y[1] === "Yes" ? 1 : 0; } else { r.lab.z[m[1] - 1] = +y[1]; } }); return true; }
      if ((m = /^\[Label in (Report Header|Page Header|Page Footer|Report Footer)(?:, (Left|Center|Right))?: (.+)\]$/.exec(l))) { r.m[partKey(m[1])].push({ k: "l", t: m[3], a: (m[2] || "left").toLowerCase() }); return true; }
      if ((m = /^\[Text Box in (Report Header|Page Header|Page Footer|Report Footer): (.*?); (=[^;]+)(?:; ([^;]+?))?(?:; (\d))?\]$/.exec(l))) { p = parseControl(m[3]); if (p.bad) { throw new Error(p.bad); } r.m[partKey(m[1])].push({ k: "c", l: m[2], s: p.text, fm: m[4] || "", p: m[5] === undefined ? undefined : +m[5] }); return true; }
      if ((m = /^\[Delete text box (\d) in (Report Header|Page Header|Page Footer|Report Footer)\]$/.exec(l))) { r.m[partKey(m[2])].splice(m[1] - 1, 1); return true; }
      if ((m = /^\[Total (\w+): (Sum|Average|Count Records|Max|Min)\]$/.exec(l))) { addTotal(st, r, m[1], m[2]); return true; }
      if ((m = /^Column (\w+): (.+)$/.exec(l)) && /(Align|Format|Decimal Places) = /.test(m[2])) {
        b = r.box.filter(function (x) { return A.same(x.f, m[1]); })[0];
        m[2].split(/, (?=(?:Heading|Width|Align|Format|Decimal Places) = )/).forEach(function (x) { var y = x.split(" = "); if (y[0] === "Heading") { b.l = y[1]; } else if (y[0] === "Width") { b.w = +y[1]; } else { setCol(b, y[0], y[1]); } });
        return true;
      }
    }
    if (f && f.m) {
      if ((m = /^\[Form font: (.+)\]$/.exec(l))) { m[1].split(", ").forEach(function (x) { var y = x.split(" = "); if (y[0] === "Font") { f.m.font = y[1]; } else { f.m[y[0].toLowerCase()] = +y[1]; } }); return true; }
      if ((m = /^\[Form spacing: (\d+)\]$/.exec(l))) { f.m.gap = +m[1]; return true; }
      if ((m = /^Box (\w+): Control = (Combo Box|Option Group|Check Box|Text Box)(?:, List = (.+))?$/.exec(l))) {
        b = f.box.filter(function (x) { return A.same(x.f, m[1]); })[0]; t = A.tableOf(st, f.of);
        p = setControl(t, b, { "Combo Box": "combo", "Option Group": "radio", "Check Box": "check", "Text Box": "text" }[m[2]], m[3] ? m[3].split("; ") : []);
        if (p) { throw new Error(p); }
        return true;
      }
    }
    return false;
  }
  function addTotal(st, r, n, how) {   // the button Totals: a text box with no label, in the report footer
    var t = A.srcOf(st, r), f = t.fields[A.fieldAt(t, n)], w = { Sum: "Sum", Average: "Avg", "Count Records": "Count", Max: "Max", Min: "Min" }[how], b = r.box.filter(function (x) { return A.same(x.f, f.n); })[0] || {};
    if (r.grp && adv()) { (r.m.gf = r.m.gf || []).push({ k: "c", l: "", s: w === "Count" ? "=Count(*)" : "=" + w + "([" + f.n + "])", fm: w === "Count" ? "" : b.fm !== undefined ? b.fm : f.f, p: w === "Count" ? undefined : b.p !== undefined ? b.p : f.p }); }   // Access puts a total under each group too
    r.m.rf.push({ k: "c", l: "", s: w === "Count" ? "=Count(*)" : "=" + w + "([" + f.n + "])", fm: w === "Count" ? "" : b.fm !== undefined ? b.fm : f.f, p: w === "Count" ? undefined : b.p !== undefined ? b.p : f.p });
  }
  function newLabels(st, of, o) {   // Create > Labels
    var r = A.newReport(st, of, { columns: [], sort: o.sort.map(function (x) { return [x[0], x[1] < 0 ? "desc" : ""]; }), title: o.title });
    r.lab = { i: o.i, line: o.lines, b: o.lines.map(function () { return o.bold ? 1 : 0; }), z: o.lines.map(function () { return o.pt || 11; }) };
    return r;
  }
  function setControl(t, b, kind, list) {   // "" or what is wrong
    var f = t.fields[A.fieldAt(t, b.f)];
    if (kind === "check" && f.t !== "yesno") { return "A check box is for a Yes/No field. " + f.n + " is " + A.TYPES[f.t] + "."; }
    if (kind === "radio" && f.t !== "number") { return "Radio buttons store a number, 1 for the first choice, so they need a Number field. " + f.n + " is " + A.TYPES[f.t] + "."; }
    if (kind === "combo" && f.t !== "text") { return "On this page, a drop-down list is for a Short Text field. " + f.n + " is " + A.TYPES[f.t] + "."; }
    if ((kind === "combo" || kind === "radio") && list.length < 2) { return "Type at least two choices, each on its own line."; }
    if (kind === "text" || kind === "check") { delete b.c; delete b.li; } else { b.c = kind; b.li = list; if (kind === "combo") { b.w = Math.max(b.w, list.reduce(function (m, x) { return Math.max(m, x.length); }, 0) + 2); } }
    return "";
  }
  /* ---------- The window: boxes, panels and wizards for the parts above. u: the helpers of buildBase in access-course.js ---------- */

  var lists = 0;
  function combo(u, names, value, label) {   // a text box with a list: choose a format, or type your own, as in the Format property of Access
    var w = u.el("span", "acc-combo"), i = u.el("input"), d = u.el("datalist");
    i.type = "text"; i.value = value; i.autocomplete = "off"; i.spellcheck = false; i.setAttribute("autocapitalize", "off"); i.setAttribute("autocorrect", "off"); i.setAttribute("aria-label", label);
    d.id = "acc-dl-" + ++lists;
    i.setAttribute("list", d.id);
    names.forEach(function (n) { var o = u.el("option"); o.value = n; d.appendChild(o); });
    w.appendChild(i); w.appendChild(d);
    return [w, i];
  }
  function places(u, v, label) { return u.choice([["", "Auto"]].concat([0, 1, 2, 3, 4].map(function (n) { return [String(n), String(n)]; })), v === undefined || v === null ? "" : String(v), label || "Decimal Places"); }
  function fieldProps(u, f, line) {   // Design View of a table: Format, Decimal Places and Display Control
    var c;
    if (NAMED[f.t]) { c = combo(u, NAMED[f.t], f.f, "Format"); line("Format", c[0], "", c[1]); c[1].setAttribute("data-p", "f"); c[1].className = "acc-fmt"; }
    if (f.t === "number" || f.t === "money") { line("Decimal Places", places(u, f.p), "p"); }
    if (f.t === "yesno") { line("Display Control (tab Lookup)", u.choice([["", "Check Box"], ["text", "Text Box"]], f.dc || "", "Display Control"), "dc"); }
  }
  function lineOf(u, words, c) { var l = u.el("label", "acc-prop"); l.appendChild(u.el("span", null, words)); l.appendChild(c); return l; }

  function queryProps(u, q, k) {   // Query Design > Property Sheet, for the selected column
    var c = q.cols[k], src, t, a, d, msg = u.message(), no = u.noChange();
    if (!c) { u.say("Click a column of the grid first. Then click Property Sheet.", true); return; }
    if (c.x !== undefined) { t = calcField(u.st(), q, c); } else { src = A.tableOf(u.st(), c.t || q.tb[0]) || X().asTable(u.st(), q.tb[0]); t = src.fields[A.fieldAt(src, c.f)]; }
    a = combo(u, NAMED[t.t] || [], c.fm !== undefined ? c.fm : "", "Format"); d = places(u, c.p);
    function yes() {
      var s = canon(t.t, a[1].value), bad = badFormat(t.t, s);
      if (bad) { msg.textContent = bad; a[1].focus(); return; }
      u.shut();
      u.queryChange(function () { if (s) { c.fm = s; } else { delete c.fm; } if (d.value !== "") { c.p = +d.value; } else { delete c.p; } }, "The format of " + c.f + " is " + (s || "empty") + ". Click Run to see it.");
    }
    u.ask("Property Sheet: " + c.f, [lineOf(u, "Format", a[0])].concat(t.t === "number" || t.t === "money" ? [lineOf(u, "Decimal Places", d)] : [], u.el("p", "acc-propnote acc-wnote", "Choose a format from the list, or type your own."), msg), [u.button("quiz-button acc-ok", "OK", yes), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], u.escTo(no, yes));
    a[1].focus({ preventScroll: true });
  }

  // --- Report Design View: a grey bar for each section, and its items under it. The panel under the window is the Property Sheet
  function drawDesign(u, r) {
    var t = A.srcOf(u.st(), r), wrap = u.el("div", "acc-rdes"), sel = u.sel = u.sel && u.sel.r === r.name ? u.sel : { r: r.name, s: "rf", i: "" }, side = r.box.map(function (b) { return sideOf(t, b); });
    function pick(s, i, words) { u.sel = { r: r.name, s: s, i: i }; marks(); panel(u, r); u.say(words); }
    function item(s, i, cls, inner, name) {
      var b = u.button("acc-ditem " + cls, inner, function () { pick(s, i, name + " is selected."); });
      b.setAttribute("data-item", s + i);
      b.setAttribute("aria-label", name);
      return b;
    }
    function marks() { Array.prototype.forEach.call(wrap.querySelectorAll("[data-item]"), function (b) { var on = b.getAttribute("data-item") === u.sel.s + u.sel.i; b.classList.toggle("is-sel", on); b.setAttribute("aria-pressed", on ? "true" : "false"); }); Array.prototype.forEach.call(wrap.querySelectorAll(".acc-dbar"), function (b) { b.classList.toggle("is-on", b.getAttribute("data-s") === u.sel.s); }); }
    (r.lab ? [["de", "Detail"]] : partsOf(r)).forEach(function (p) {
      var s = p[0], bar = u.button("acc-dbar", p[1], function () { pick(s, "", "The section " + p[1] + " is selected. Click Label or Text Box to put something in it."); }), area = u.el("div", "acc-darea"), row;
      bar.setAttribute("data-s", s);
      wrap.appendChild(bar);
      if (r.lab) { r.lab.line.forEach(function (l, k) { var b = item("de", k, "acc-dline", trimText(l) || "(empty line)", "Line " + (k + 1)); b.style.fontSize = (r.lab.z[k] / 11).toFixed(2) + "em"; b.style.fontWeight = r.lab.b[k] ? "700" : "400"; area.appendChild(b); }); }
      else {
        if (s === "rh") { area.appendChild(item("rh", "t", "acc-dtitle", r.title, "The title")); }
        if (s === "ph" || s === "de") {
          if (s === "ph") { r.m.ph.forEach(function (it, k) { area.appendChild(free(s, it, k)); }); }
          if (!(s === "ph" && r.lay === "columnar")) {
            row = u.el("div", r.lay === "columnar" ? "acc-dcols" : "acc-drow");
            r.box.forEach(function (b, n) { var x = item(s, "c" + n, "is-" + side[n] + (s === "ph" ? " acc-dhead" : " acc-dfield"), (s === "ph" ? "" : r.lay === "columnar" ? b.l + "   " : "") + (s === "ph" ? b.l : b.f), (s === "ph" ? "The heading of " : "The text box ") + b.f); if (r.lay !== "columnar") { x.style.width = b.w + 2 + "ch"; } row.appendChild(x); });
            area.appendChild(row);
          }
        } else { if (s === "gh") { area.appendChild(u.el("p", "acc-dnote", r.grp)); } (r.m[s] || []).forEach(function (it, k) { area.appendChild(free(s, it, k)); }); }
        if (s === "pf") { area.appendChild(u.el("p", "acc-dnote", "=Now()      =\"Page \" & [Page] & \" of \" & [Pages]")); }
        if (!area.children.length) { area.appendChild(u.el("p", "acc-dnote", "Nothing here yet")); }
      }
      wrap.appendChild(area);
    });
    function free(s, it, k) { return item(s, k, it.k === "l" ? "acc-dlabel is-" + it.a : "acc-dcalc", it.k === "l" ? it.t : (it.l ? it.l + "   " : "") + it.s, it.k === "l" ? "The label " + it.t : "The text box " + it.s); }
    u.scroll.appendChild(wrap);
    if (sel.i !== "" && !wrap.querySelector('[data-item="' + sel.s + sel.i + '"]')) { sel.i = ""; }
    marks();
    panel(u, r);
  }
  function panel(u, r) {   // the Property Sheet of the selected item
    var s = u.sel, p = u.panel, col = /^c\d+$/.test(s.i) ? r.box[+s.i.slice(1)] : null, it = !r.lab && typeof s.i === "number" ? r.m[s.s][s.i] : null, t = A.srcOf(u.st(), r), title = partName(s.s), k = s.i, c;
    p.textContent = "";
    p.hidden = false;
    p.appendChild(u.el("p", "acc-propshead", "Property Sheet: " + (r.lab ? (k === "" ? "click a line" : "line " + (k + 1)) : s.i === "" ? "the section " + title : col ? col.f + " in the section " + title : (s.i === "t" ? "the title" : it.k === "l" ? "the label" : "the text box") + " in the section " + title)));
    function line(words, c, key, put, field) {
      var i = field || c;
      i.setAttribute("data-d2", key);
      i.addEventListener("change", function () { var bad = put(i.value); if (bad) { i.setAttribute("aria-invalid", "true"); u.alert(bad); return; } });
      if (i.tagName === "INPUT") { i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); i.blur(); } }); }
      p.appendChild(lineOf(u, words, c));
    }
    function text(v, wide) { var i = u.el("input", wide ? "acc-wide" : ""); i.type = "text"; i.value = v; i.maxLength = 120; i.autocomplete = "off"; i.spellcheck = false; i.setAttribute("autocorrect", "off"); i.setAttribute("autocapitalize", "off"); return i; }
    function set(key, fn, words) { u.repChange(fn, words); var i = u.panel.querySelector('[data-d2="' + key + '"]'); if (i) { i.focus({ preventScroll: true }); } return ""; }
    function look(o, type) {   // Format and Decimal Places
      var a = combo(u, NAMED[type] || [], o.fm || "", "Format");
      line("Format", a[0], "fm", function (v) { var x = canon(type, v), bad = badFormat(type, x); return bad || set("fm", function () { if (x) { o.fm = x; } else { delete o.fm; } }, "The format is " + (x || "empty") + " now."); }, a[1]);
      if (type !== "date") { line("Decimal Places", places(u, o.p), "p", function (v) { return set("p", function () { if (v === "") { delete o.p; } else { o.p = +v; } }, "Decimal Places is " + (v || "Auto") + " now."); }); }
    }
    function align(o, now) { line("Text Align", u.choice([["left", "Left"], ["center", "Center"], ["right", "Right"]], now, "Text Align"), "a", function (v) { return set("a", function () { o.a = v; }, "The text is on the " + v + " now."); }); }
    function gone(words, fn) { p.appendChild(u.button("quiz-button pdf-secondary acc-fb", "Delete", function () { u.repChange(function () { fn(); u.sel.i = ""; }, words + " is deleted."); })); }
    if (r.lab) {
      if (k === "") { p.appendChild(u.el("p", "acc-propnote", "Click a line to change its text, its size or make it bold.")); return; }
      line("Text and {fields}", text(r.lab.line[k], true), "t", function (v) { var bad = lineBad(t, v); return bad || set("t", function () { r.lab.line[k] = v.trim(); }, "Line " + (k + 1) + " is changed."); });
      line("Font Weight", u.choice([["0", "Normal"], ["1", "Bold"]], String(r.lab.b[k]), "Font Weight"), "b", function (v) { return set("b", function () { r.lab.b[k] = +v; }, "Line " + (k + 1) + " is " + (+v ? "bold" : "normal") + " now."); });
      line("Font Size", u.choice([8, 9, 10, 11, 12, 14, 16, 18, 20].map(function (n) { return [String(n), String(n)]; }), String(r.lab.z[k]), "Font Size"), "z", function (v) { return set("z", function () { r.lab.z[k] = +v; }, "Line " + (k + 1) + " has size " + v + " now."); });
      gone("Line " + (k + 1), function () { r.lab.line.splice(k, 1); r.lab.b.splice(k, 1); r.lab.z.splice(k, 1); });
      return;
    }
    if (s.i === "") { p.appendChild(u.el("p", "acc-propnote", s.s === "de" ? "The detail has one line for each record. Click a text box to change it." : "Click Label or Text Box in the ribbon to put something in this section.")); return; }
    if (s.i === "t") { line("Caption", text(r.title, true), "t", function (v) { return set("t", function () { r.title = v.trim(); }, "The title is changed."); }); return; }
    if (col) {
      if (s.s === "ph") { line("Caption", text(col.l, true), "t", function (v) { return set("t", function () { col.l = v.trim(); }, "The heading is changed."); }); }
      c = t.fields[A.fieldAt(t, col.f)];
      if (s.s === "de" && NAMED[c.t] && c.t !== "yesno") { look(col, c.t); }
      align(col, sideOf(t, col));
      p.appendChild(u.el("p", "acc-propnote", "On this page, a heading and its data always line up together."));
      return;
    }
    if (it.k === "l") { line("Caption", text(it.t, true), "t", function (v) { return v.trim() ? set("t", function () { it.t = v.trim(); }, "The label is changed.") : "Type the words of the label."; }); align(it, it.a); gone("The label", function () { r.m[s.s].splice(k, 1); }); return; }
    line("Label", text(it.l, true), "l", function (v) { return set("l", function () { it.l = v.trim(); }, "The label is changed."); });
    line("Control Source", text(it.s, true), "s", function (v) { var x = parseControl(v); return x.bad || set("s", function () { it.s = x.text; }, "The formula is " + x.text + " now."); });
    look(it, adv() && /date|now/i.test(it.s) ? "date" : "number");
    gone("The text box", function () { r.m[s.s].splice(k, 1); });
    c = control(t, it, s.s);
    if (c.why) { p.appendChild(u.el("p", "acc-propnote acc-rwide is-wide", c.why)); }
  }
  function askItem(u, r, kind) {   // Report Design > Controls > Label or Text Box
    var isL = kind === "l", sec = u.choice(partsOf(r).filter(function (x) { return x[0] !== "de"; }).map(function (x) { return [x[0], x[1]]; }), u.sel && u.sel.s !== "de" ? u.sel.s : isL ? "pf" : "rf", "Section"), a = u.textField(isL ? "Words of the label" : "Label (the words beside it)", isL ? "" : "Text1:"), b = u.textField("Control Source (the formula)", ""), msg = u.message(), no = u.noChange();
    a[1].maxLength = b[1].maxLength = 120;
    function yes() {
      var x = isL ? null : parseControl(b[1].value), v = a[1].value.trim(), s = sec.value;
      if (isL && !v) { msg.textContent = "Type the words of the label."; a[1].focus(); return; }
      if (x && x.bad) { msg.textContent = x.bad; b[1].focus(); return; }
      u.shut();
      u.sel = { r: r.name, s: s, i: (r.m[s] || []).length };
      u.repChange(function () { (r.m[s] = r.m[s] || []).push(isL ? { k: "l", t: v, a: "left" } : { k: "c", l: v, s: x.text, fm: "" }); }, (isL ? "The label" : "The text box") + " is in the section " + partName(s) + ".");
    }
    u.ask(isL ? "Label" : "Text Box", [lineOf(u, "Section", sec), a[0]].concat(isL ? [] : [b[0]], msg), [u.button("quiz-button acc-ok", "OK", yes), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], u.escTo(no, yes));
    a[1].focus({ preventScroll: true });
    a[1].select();
  }
  function columnPanel(u, r, b, p) {   // Layout View: the alignment and the format of the selected column
    var t = A.srcOf(u.st(), r), f = t.fields[A.fieldAt(t, b.f)], box = u.el("div", "acc-colprops"), a = u.choice([["left", "Left"], ["center", "Center"], ["right", "Right"]], sideOf(t, b), "Text Align"), m, d;
    a.addEventListener("change", function () { u.repChange(function () { b.a = a.value; }, "The column " + b.f + " lines up on the " + a.value + " now."); });
    box.appendChild(lineOf(u, "Text Align", a));
    if (NAMED[f.t] && f.t !== "yesno") {
      m = combo(u, NAMED[f.t], b.fm !== undefined ? b.fm : f.f, "Format");
      m[1].addEventListener("change", function () { var x = canon(f.t, m[1].value), bad = badFormat(f.t, x); if (bad) { u.alert(bad); return; } u.repChange(function () { b.fm = x; }, "The format of " + b.f + " is " + (x || "empty") + " now."); });
      box.appendChild(lineOf(u, "Format", m[0]));
      if (f.t !== "date") { d = places(u, b.p !== undefined ? b.p : f.p); d.addEventListener("change", function () { u.repChange(function () { if (d.value === "") { delete b.p; } else { b.p = +d.value; if (b.fm === undefined && !f.f) { b.fm = ""; } } }, "Decimal Places of " + b.f + " is " + (d.value || "Auto") + " now." + (b.fm || f.f ? "" : " It works only when Format is not empty.")); }); box.appendChild(lineOf(u, "Decimal Places", d)); }
    }
    p.appendChild(box);
  }

  // --- The Label Wizard: the size, the font, the prototype label, the order, the name
  function lineBad(t, s) {
    var m, re = /\{([^}]*)\}/g;
    if ((s.match(/\{/g) || []).length !== (s.match(/\}/g) || []).length) { return "Each field needs a { and a }, such as {Last_Name}."; }
    while ((m = re.exec(s))) { if (A.fieldAt(t, m[1]) < 0) { return "There is no field called " + m[1] + "."; } }
    return "";
  }
  function labelWizard(u, of) {
    var o = { i: 1, pt: 11, bold: false, text: "", sort: [null, null] }, t = A.srcOf(u.st(), { of: of });
    function no() { u.shut(); u.say("No labels were made."); }
    function page(words, parts, back, next, last) { u.ask("Label Wizard", [u.el("p", "acc-ask", words)].concat(parts), [u.button("quiz-button acc-next", last || "Next", next)].concat(back ? [u.button("quiz-button pdf-secondary acc-back", "Back", back)] : [], u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)), u.escTo(no, next)); }
    function one() {
      var list = SIZES.map(function (s, k) { return u.option("radio", "acc-lsz", s.d + ", number across: " + s.ac, k === o.i); });
      function next() { o.i = list.map(function (x) { return x[1].checked; }).indexOf(true); u.shut(); two(); }
      page("What label size would you like?", list.map(function (x) { return x[0]; }).concat(u.el("p", "acc-propnote acc-wnote", "Access has a longer list, with a product number for each size. Look at the column Number across.")), null, next);
      list[o.i][1].focus({ preventScroll: true });
    }
    function two() {
      var z = u.choice([8, 9, 10, 11, 12, 14].map(function (n) { return [String(n), String(n)]; }), String(o.pt), "Font size"), b = u.choice([["0", "Normal"], ["1", "Bold"]], o.bold ? "1" : "0", "Font weight");
      function take() { o.pt = +z.value; o.bold = b.value === "1"; u.shut(); }
      page("What font size and weight would you like for all the lines?", [lineOf(u, "Font size", z), lineOf(u, "Font weight", b)], function () { take(); one(); }, function () { take(); three(); });
      z.focus({ preventScroll: true });
    }
    function three() {
      var box = u.el("textarea", "acc-values acc-proto"), list = u.el("div", "acc-protofields"), msg = u.message();
      box.rows = 6; box.value = o.text; box.spellcheck = false; box.setAttribute("autocapitalize", "off"); box.setAttribute("autocorrect", "off"); box.setAttribute("aria-label", "Prototype label");
      t.fields.forEach(function (f) { var b = u.button("quiz-button pdf-secondary acc-pf", f.n, function () { var a = box.selectionStart, e = box.selectionEnd, s = "{" + f.n + "}"; box.value = box.value.slice(0, a) + s + box.value.slice(e); box.focus({ preventScroll: true }); box.setSelectionRange(a + s.length, a + s.length); }); b.setAttribute("aria-label", "Put " + f.n + " on the label"); b.addEventListener("pointerdown", function (e) { e.preventDefault(); }); list.appendChild(b); });
      function take() { o.text = box.value; }
      function next() {
        var ls, bad;
        take();
        ls = o.text.replace(/\s+$/, "").split("\n").map(function (x) { return x.trim(); });
        bad = !/\{/.test(o.text) ? "Put at least one field on the label." : ls.map(function (x) { return lineBad(t, x); }).filter(Boolean)[0];
        if (bad) { msg.textContent = bad; box.focus(); return; }
        o.lines = ls;
        u.shut(); four();
      }
      u.ask("Label Wizard", [u.el("p", "acc-ask", "What would you like on your label? Click a field to put it at the cursor. Type spaces, commas and other words yourself, and press Enter for a new line."), u.el("p", "acc-qname", "Available fields"), list, u.el("p", "acc-qname", "Prototype label"), box, msg], [u.button("quiz-button acc-next", "Next", next), u.button("quiz-button pdf-secondary acc-back", "Back", function () { take(); u.shut(); two(); }), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
      box.focus({ preventScroll: true });
    }
    function four() {
      var a = u.sortRow(t, "Sort by", o.sort[0], "(no sort)"), b = u.sortRow(t, "Then by", o.sort[1], "(no sort)");
      function take() { o.sort = [a[1](), b[1]()]; u.shut(); }
      page("Which fields would you like to sort by?", [a[0], b[0]], function () { take(); three(); }, function () { take(); five(); });
      a[0].querySelector("select").focus({ preventScroll: true });
    }
    function five() {
      var x = u.textField("What name would you like for your report?", "Labels " + of), msg = u.message();
      page("", [x[0], msg], function () { u.shut(); four(); }, function () {
        var n = x[1].value.trim(), bad = u.objectProblem(n, "report");
        if (bad) { msg.textContent = bad; x[1].focus(); return; }
        u.shut();
        A.keepForm(u.st(), newLabels(u.st(), of, { i: o.i, lines: o.lines, pt: o.pt, bold: o.bold, sort: o.sort.filter(function (y) { return y && y[0]; }), title: n }), n);
        u.newShown("The labels " + n + " are saved, and they are open in Print Preview.");
      }, "Finish");
      x[1].focus({ preventScroll: true });
      x[1].select();
    }
    one();
  }

  // --- Layout View of a form: the kind of box, the fonts and the space between the boxes
  function askControl(u, f, b) {
    var t = A.tableOf(u.st(), f.of), kind = t.fields[A.fieldAt(t, b.f)], now = b.c || (kind.t === "yesno" ? "check" : "text"), all = [["text", "Text Box"], ["combo", "Combo Box (a drop-down list)"], ["radio", "Option Group (radio buttons)"], ["check", "Check Box"]].filter(function (x) { return x[0] !== (kind.t === "yesno" ? "text" : "check"); });
    var list = all.map(function (x) { return u.option("radio", "acc-kind", x[1], x[0] === now); }), box = u.el("textarea", "acc-values"), msg = u.message(), no = u.noChange(), head = u.el("p", "acc-qname", "The choices, each on its own line");
    box.rows = 4; box.value = (b.li || []).join("\n"); box.setAttribute("aria-label", "The choices, each on its own line");
    function yes() {
      var k = all[list.map(function (x) { return x[1].checked; }).indexOf(true)][0], ch = box.value.split("\n").map(function (x) { return x.trim(); }).filter(Boolean), bad = setControl(t, JSON.parse(JSON.stringify(b)), k, ch);
      if (bad) { msg.textContent = bad; return; }
      u.shut();
      u.formChange(function () { setControl(t, b, k, ch); }, b.f + " is " + { text: "a text box", combo: "a drop-down list", radio: "a group of radio buttons", check: "a check box" }[k] + " now.");
    }
    u.ask("Change the control of " + b.f, list.map(function (x) { return x[0]; }).concat(kind.t === "yesno" ? [] : [head, box], msg), [u.button("quiz-button acc-ok", "OK", yes), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
    list[Math.max(0, all.map(function (x) { return x[0]; }).indexOf(now))][1].focus({ preventScroll: true });
  }
  var FONTS = ["Calibri", "Arial", "Verdana", "Times New Roman", "Comic Sans MS"], PT = [8, 9, 10, 11, 12, 14, 16, 18, 20, 24, 28];
  function askFonts(u, f) {
    var fo = u.choice(FONTS.map(function (x) { return [x, x]; }), f.m.font, "Font"), z = [["title", "Size of the title"], ["labels", "Size of the labels"], ["boxes", "Size of the text in the boxes"]].map(function (x) { return [x[0], u.choice(PT.map(function (n) { return [String(n), String(n)]; }), String(f.m[x[0]]), x[1]), x[1]]; }), no = u.noChange();
    function yes() { u.shut(); u.formChange(function () { f.m.font = fo.value; z.forEach(function (x) { f.m[x[0]] = +x[1].value; }); }, "The fonts of the form are changed."); }
    u.ask("Font", [lineOf(u, "Font", fo)].concat(z.map(function (x) { return lineOf(u, x[2], x[1]); })), [u.button("quiz-button acc-ok", "OK", yes), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], u.escTo(no, yes));
    fo.focus({ preventScroll: true });
  }
  function askGap(u, f) {   // Arrange > Control Padding, or Size/Space
    var g = u.choice([[0, "None"], [4, "Narrow"], [8, "Medium"], [16, "Wide"]].map(function (x) { return [String(x[0]), x[1]]; }), String(f.m.gap), "Space between the fields"), no = u.noChange();
    function yes() { u.shut(); u.formChange(function () { f.m.gap = +g.value; }, "The space between the fields is " + g.options[g.selectedIndex].text.toLowerCase() + " now."); }
    u.ask("Spacing", [lineOf(u, "Space between the fields", g)], [u.button("quiz-button acc-ok", "OK", yes), u.button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], u.escTo(no, yes));
    g.focus({ preventScroll: true });
  }
  function dress(f, holder, title, labels, boxes, rows) {   // puts the style of the form on what is drawn. 11 points is the normal size of the page
    if (!f.m) { return; }
    holder.style.fontFamily = f.m.font + ", Arial, sans-serif";
    title.style.fontSize = (f.m.title / 11).toFixed(2) + "em";
    Array.prototype.forEach.call(labels, function (x) { x.style.fontSize = (f.m.labels / 11).toFixed(2) + "em"; });
    Array.prototype.forEach.call(boxes, function (x) { x.style.fontSize = (f.m.boxes / 11).toFixed(2) + "em"; });
    Array.prototype.forEach.call(rows, function (x) { x.style.marginBottom = f.m.gap + "px"; });
  }
  function boxText(b, v) { return b.c === "radio" ? b.li.map(function (x, k) { return (v === k + 1 ? "\u25c9 " : "\u25cb ") + x; }).join("   ") : v + (b.c === "combo" ? "  \u25be" : ""); }

  function link(kit, more) { A = kit; if (X()) { X().link(Object.assign({}, kit, more), { MON: MON, toNum: toNum, fromNum: fromNum, findField: findField }); } }
  var api = { baseOf: baseOf, fieldPage: fieldPage, link: link, show: show, read: readMore, badFormat: badFormat, canon: canon, NAMED: NAMED, parseCalc: parseCalc, withCalc: withCalc, calcField: calcField, calcText: calcText, setCalc: setCalc,
    readReport: readMoreReport, repHtml: repHtml, check: moreCheck, step: moreStep, control: control, parseControl: parseControl, tooLong: tooLong, combo: combo, fieldProps: fieldProps, queryProps: queryProps, drawDesign: drawDesign, askItem: askItem, columnPanel: columnPanel, labelWizard: labelWizard, addTotal: addTotal,
    askControl: askControl, askFonts: askFonts, askGap: askGap, dress: dress, boxText: boxText };
  if (typeof window !== "undefined") { window.AccessMore = api; }
  if (typeof module !== "undefined") { module.exports = api; }
})();
