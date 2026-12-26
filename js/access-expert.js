/* Access Expert (for Professionals): the database window of this course. Only the access-expert/ pages load it.
   Load order: js/access-sql.js, this file, js/access-layout.js, js/access-macro.js, js/access-vba.js, js/access-share.js, js/access-course.js, js/py-course.js. It gives window.AccessLab, with the same functions as window.AccessDesign.

   A step has "lab": {...} in its "base". The window is data (st, below). Everything that a person can do is one of three kinds of line, and the page and the solutions use the same lines:
     "[Replace: Find What = Fenwik; Replace With = Fenwick; Look In = Town]"   a button of the ribbon with its box (see cmd()). "[Open Customers]" and "[Run]" have no box
     "Field Town: Caption = Home town; Required = Yes"                          a setting in the Property Sheet (see sheets), a cell of a datasheet ("Record C1: Town = Ottery") or an answer ("Answer: links = 3")
     "SQL:" or "Code:" with the lines of text under it                           the text of the open query or module. The text ends at the next line that starts with [
   The other files add their own buttons, views, settings and checks with the functions in Lab.

   Content format, in "base":
     "tables": as in js/access-course.js. The third part of a field can have size, format, desc, caption, mask, default, rule, message, required, hidden, index. A table can have "desc", "hidden": true, "link": "excel" and "file"
     "queries": [{"name", "sql", "hidden"}], "relations": as in js/access-course.js, "forms", "reports" (js/access-layout.js), "macros" (js/access-macro.js), "modules" (js/access-vba.js)
     "lab": {"tools": ["replace", ...] the buttons, "files": [{"name": "donations.xlsx", "kind": "excel", "table": {...}, "later": [rows that a colleague adds]}, {"name": "old.accdb", "kind": "access", "tables", "queries", "forms", "reports"}],
             "ask": [["links", "How many links do you see?"]], "today": "2027-03-01", "show": true (hidden objects can be seen at the start), "view": "sql", and the settings of the other files}
     "open": "Customers" the object that is open at the start ("" for none)
   State: {T: tables, Q: queries, F: forms, R: reports, M: macros, C: modules, L: relationships, act: "T:Customers", view, tabs: [ids], nav: {show}, log: [what was done], ans: {}, x: {} (the other files)}.
     A table: {n, k: key, f: [{n, t, s, fm, d, c: caption, im, dv, vr, vt, q, h: hidden, ix}], r: [[values]], d: description, hid, link, file, tot: {field: how}, flt: [[field, value]]}
   Checks (generate.py knows their names):
     x_at    {"at": "T:Customers.link", "is": value or a list of right values}   any part of an object. "at": "T:Jobs.f.Hours.c": a field (or a control) by its name. "gone": true: the object must not be there
     x_data  {"sql": "SELECT ...", "is": "Bell|3; Lin|2"}    the answer of a query on the data as it is now
     x_same  {"name": "Big jobs", "sql": "SELECT ...", "order": true, "names": true}    the saved query gives the same result
     x_text  {"at": "Q:Big jobs", "has": ["left\\s+join"], "not": [...]}    words in the SQL or the code
     x_did   {"what": "print", "is": {"range": "Pages"}}     something that was done ("before": "action": and it was done before this)
     x_ans   {"id": "links", "is": ["3", "three"]}          an answer in a box under the window
     x_try   {"do": [lines], "then": [checks]}               does the lines on a copy, and then checks the copy */
(function () {
  "use strict";
  var node = typeof window === "undefined", S = node ? require("./access-sql.js") : window.AccessSQL, A = null, DOC = node ? null : document;
  var CMD = {}, ORDER = [], VIEW = {}, SHEET = [], READ = [], DOER = [], SETTER = [], PANEL = [], CHECK = {}, KIND = { T: "Tables", Q: "Queries", F: "Forms", R: "Reports", M: "Macros", C: "Modules" }, ONE = { T: "table", Q: "query", F: "form", R: "report", M: "macro", C: "module" };
  var TYPES = { text: "Short Text", long: "Long Text", number: "Number", money: "Currency", date: "Date/Time", yesno: "Yes/No", auto: "AutoNumber" }, SPEC = {};   // SPEC: the "lab" part of the base that is open now
  function low(s) { return String(s === null || s === undefined ? "" : s).trim().toLowerCase(); }
  function same(a, b) { return low(a) === low(b); }
  function esc(s) { return String(s === null || s === undefined ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function copy(x) { return x === undefined ? undefined : JSON.parse(JSON.stringify(x)); }
  function bad(t) { return { bad: t }; }
  function s1(n, one, many) { return n + " " + (n === 1 ? one : many || one + "s"); }

  /* ---------- The database as data ---------- */
  function field(f) { var x = f[2] || {}, y = { n: f[0], t: f[1] }; [["s", "size"], ["fm", "format"], ["d", "desc"], ["c", "caption"], ["im", "mask"], ["dv", "default"], ["vr", "rule"], ["vt", "message"], ["q", "required"], ["h", "hidden"], ["ix", "index"]].forEach(function (p) { if (x[p[1]] !== undefined) { y[p[0]] = x[p[1]]; } }); if (f[1] === "text" && !y.s) { y.s = 255; } return y; }
  function table(t) { var a = (t.fields.filter(function (f) { return f[1] === "auto"; })[0] || [""])[0]; return { n: t.name, k: t.key !== undefined ? [].concat(t.key || "").join(";") : a, f: t.fields.map(field), r: copy(t.rows || []), d: t.desc || "", hid: t.hidden || undefined, link: t.link, file: t.file, lock: t.link === "excel" || undefined }; }
  function query(q) { return { n: q.name, sql: q.sql, hid: q.hidden || undefined }; }
  function use(base) { SPEC = base && base.lab || {}; }
  function start(base) {
    var st = { T: base.tables.map(table), Q: (base.queries || []).map(query), F: [], R: [], M: [], C: [], L: copy(base.relations || []), act: "", view: "", tabs: [], nav: { show: !!SPEC.show }, log: [], ans: {}, x: {} }, o;
    use(base);
    st.nav.show = !!SPEC.show;
    READ.forEach(function (f) { f(st, base); });
    o = base.open === undefined ? (base.tables[0] || { name: "" }).name : base.open;
    if (o) { open(st, idOf(st, o), SPEC.view); }
    return st;
  }
  function list(st, k) { return st[k] || []; }
  function get(st, id) { return id ? list(st, id.charAt(0)).filter(function (x) { return same(x.n, id.slice(2)); })[0] || null : null; }
  function idOf(st, n) { var k = Object.keys(KIND).filter(function (x) { return get(st, x + ":" + n); })[0]; return k ? k + ":" + get(st, k + ":" + n).n : ""; }
  function tab(st, n) { return get(st, "T:" + n); }
  function fld(t, n) { for (var i = 0; t && i < t.f.length; i++) { if (same(t.f[i].n, n)) { return i; } } return -1; }
  function cur(st, k) { return st.act.charAt(0) === k ? get(st, st.act) : null; }
  function did(st, what, x) { var e = Object.assign({ e: what }, x); st.log.push(e); if (st.log.length > 80) { st.log.shift(); } return e; }
  function first(id) { return (VIEW[id.charAt(0)] || [["data"]])[0][0]; }
  function open(st, id, view) { if (st.tabs.indexOf(id) < 0) { st.tabs.push(id); } st.act = id; st.view = view && (VIEW[id.charAt(0)] || []).some(function (v) { return v[0] === view; }) ? view : first(id); }
  function close(st, id) { st.tabs = st.tabs.filter(function (x) { return x !== id; }); if (st.act === id) { st.act = ""; if (st.tabs.length) { open(st, st.tabs[st.tabs.length - 1]); } } }
  function free(st, n) { n = String(n || "").trim(); return !n ? "Type a name." : /[.!`\[\]]/.test(n) ? "A name cannot have any of these: . ! ` [ ]" : idOf(st, n) && /^[TQ]/.test(idOf(st, n)) ? "There is already a " + ONE[idOf(st, n).charAt(0)] + " with the name " + n + "." : ""; }
  function rename(st, id, n) { var o = get(st, id), k = id.charAt(0), was = o.n; o.n = n; st.tabs = st.tabs.map(function (x) { return x === id ? k + ":" + n : x; }); if (st.act === id) { st.act = k + ":" + n; } if (k === "T") { st.L.forEach(function (l) { [0, 2].forEach(function (i) { if (same(l[i], was)) { l[i] = n; } }); }); } }
  function gone(st, id) { var k = id.charAt(0); close(st, id); st[k] = st[k].filter(function (x) { return !same(x.n, id.slice(2)); }); if (k === "T") { st.L = st.L.filter(function (l) { return !same(l[0], id.slice(2)) && !same(l[2], id.slice(2)); }); } }
  function db(st) { return { T: st.T, Q: st.Q, today: SPEC.today, par: function (n, t) { return /^\[?forms\]?!/i.test(t || "") && Lab.look ? Lab.look(st, { c: [], n: "" })(n, t) : undefined; }, fn: Lab.fns ? Lab.fns(st) : {}, guard: function (act, t, rows, idx) { return guard(st, act, t, rows, idx); }, after: function (act, t, row, was) { if (Lab.after) { Lab.after(st, act, t, row, was); } } }; }

  function ruleBad(t, f, v) {   // the message of a validation rule that the value breaks
    if (!f.vr || v === null) { return ""; }
    var x = S.expr(/^\s*(<|>|=|like\b|between\b|in\b|is\b|not\b)/i.test(f.vr) ? "[" + f.n + "] " + f.vr.replace(/^\s*not\s+like/i, "Not Like") : f.vr, function (n) { return same(n, f.n) ? S.inn(f.t, v) : undefined; });
    return x.bad || x.v === null || x.v ? "" : f.vt || "One or more values are prohibited by the validation rule '" + f.vr + "' set for '" + t.n + "." + f.n + "'.";
  }
  function guard(st, act, t, rows, idx) {   // what Access checks when records are saved. idx: the places of the records that change
    var no = "", keys = t.k ? t.k.split(";").map(function (k) { return fld(t, k); }) : [];
    if (act !== "delete") {
      rows.forEach(function (r, n) {
        if (no) { return; }
        t.f.forEach(function (f, i) { if (no) { return; } if (f.q && (r[i] === null || r[i] === "")) { no = "You must enter a value in the '" + t.n + "." + f.n + "' field."; } else if (f.t === "text" && r[i] !== null && String(r[i]).length > (f.s || 255)) { no = "The field " + f.n + " is too small for this text. It holds up to " + f.s + " characters."; } else { no = ruleBad(t, f, r[i]); } });
        if (no || !keys.length) { return; }
        if (keys.some(function (i) { return r[i] === null || r[i] === ""; })) { no = "Index or primary key cannot contain a Null value."; return; }
        if (t.r.some(function (y, i) { return !(idx && idx.indexOf(i) >= 0) && y !== r && keys.every(function (k) { return same(y[k], r[k]); }) || idx && idx.indexOf(i) > n && false; })) { no = "The changes were not successful because they would create duplicate values in the index, primary key, or relationship."; }
        st.L.forEach(function (l) { var one, v; if (no || !l[4] || !same(l[2], t.n)) { return; } one = tab(st, l[0]); v = r[fld(t, l[3])]; if (one && v !== null && v !== undefined && !one.r.some(function (y) { return same(y[fld(one, l[1])], v); })) { no = "You cannot add or change a record because a related record is required in table '" + one.n + "'."; } });
      });
    } else { st.L.forEach(function (l) { var many, v; if (no || !l[4] || !same(l[0], t.n)) { return; } many = tab(st, l[2]); if (many && rows.some(function (r) { v = r[fld(t, l[1])]; return many.r.some(function (y) { return same(y[fld(many, l[3])], v); }); })) { no = "The record cannot be deleted or changed because table '" + many.n + "' includes related records."; } }); }
    return no || Lab.before && Lab.before(st, act, t, rows, idx) || "";
  }
  function put(st, t, i, vals) {   // changes a record (i) or adds one (i = -1). vals: {field: what was typed}. "" or a message
    var r = i < 0 ? t.f.map(function (f) { var d = f.dv === undefined || f.dv === "" ? null : S.expr(f.dv, {}, db(st)); return f.t === "auto" ? t.r.reduce(function (m, y) { return Math.max(m, y[fld(t, f.n)] || 0); }, 0) + 1 : d && !d.bad ? S.out(d.v) : f.t === "yesno" ? false : null; }) : t.r[i].slice(), no = "", was = i < 0 ? null : t.r[i];
    if (t.lock) { return t.link === "excel" ? "This recordset is not updateable. " + t.n + " is a linked Excel table, so change the data in Excel." : "The database is read-only."; }
    Object.keys(vals).forEach(function (n) { var k = fld(t, n), x; if (no || k < 0) { return; } if (t.f[k].t === "auto") { no = "You cannot type in " + n + ". Access gives the number."; return; } x = S.fit(t.f[k], vals[n]); if (x.bad) { no = "The value you entered isn't valid for this field. " + n + " is " + TYPES[t.f[k].t] + "."; return; } r[k] = x.v; });
    no = no || guard(st, i < 0 ? "insert" : "update", t, [r], i < 0 ? null : [i]);
    if (no) { return no; }
    if (i < 0) { t.r.push(r); } else { t.r[i] = r; }
    if (Lab.after) { Lab.after(st, i < 0 ? "insert" : "update", t, r, was); }
    return "";
  }
  function del(st, t, i) { var r = t.r[i], no = t.lock ? "You cannot delete records in a read-only table." : guard(st, "delete", t, [r]); if (no) { return no; } t.r.splice(i, 1); if (Lab.after) { Lab.after(st, "delete", t, r, r); } return ""; }
  function seen(t) { return t.r.map(function (_, i) { return i; }).filter(function (i) { return (t.flt || []).every(function (x) { return same(S.show(t.f[fld(t, x[0])].t, t.r[i][fld(t, x[0])]), x[1]); }); }); }
  function total(t, n, rows) { var how = (t.tot || {})[n], i = fld(t, n), v, f = t.f[i]; if (!how) { return ""; } v = rows.map(function (k) { return S.inn(f.t, t.r[k][i]); }); v = S.val({ k: "fn", f: { Average: "avg", Maximum: "max", Minimum: "min" }[how] || low(how), a: [{ k: "f", n: "v" }] }, { db: {}, cols: [{ t: "", f: { n: "v" } }], rows: v.map(function (z) { return [z]; }) }); return how === "Count" ? String(v) : S.show(f.t, S.out(v), f.fm); }
  function totals(f) { return f.t === "yesno" ? ["Count"] : /^(number|money|auto)$/.test(f.t) ? ["Sum", "Average", "Count", "Maximum", "Minimum"] : f.t === "date" ? ["Average", "Count", "Maximum", "Minimum"] : ["Count"]; }

  /* ---------- Lines: what a person does ---------- */
  function cmd(key, label, icon, o) { o.key = key; o.label = label; o.icon = icon; CMD[key] = o; ORDER.push(key); }
  function has(key) { var c = CMD[key]; return !!c && (c.always || (SPEC.tools || []).indexOf(key) >= 0); }
  function fieldsOf(c, st) { return c.f ? c.f(st) : []; }   // [{k: label, t: "pick" | "text" | "yes" | "ticks" | "order" | "area", o: options, v: value at the start, note}]
  function sheets(st) { var out = []; SHEET.forEach(function (f) { (f(st) || []).forEach(function (x) { out.push(x); }); }); return out; }   // [{id: "Field Town", p: [{k, t, o, v, set: function (value) -> "" or a message}]}]
  function answer(p, v) { return p.t === "yes" ? /^(yes|true|on|-1)$/i.test(String(v)) || v === true : p.t === "ticks" || p.t === "order" ? Array.isArray(v) ? v : String(v).split(", ").filter(Boolean) : v; }
  function setOne(st, who, prop, v) {
    var m, t, i, sh, p, o, no;
    for (i = 0; i < SETTER.length; i++) { m = SETTER[i](st, who, prop, v); if (m) { return m; } }
    if ((m = /^Record (.+)$/.exec(who)) && cur(st, "T")) {
      t = cur(st, "T"); i = same(m[1], "new") ? -1 : t.r.map(function (r) { return low(r[t.k ? fld(t, t.k.split(";")[0]) : 0]); }).indexOf(low(m[1]));
      if (i < 0 && !same(m[1], "new")) { return bad("There is no record " + m[1] + "."); }
      o = {}; o[prop] = v; no = put(st, t, i, o);
      return no ? bad(no) : prop + " is " + (v === "" ? "empty" : v) + " now.";
    }
    if (who === "Answer") { st.ans[prop] = String(v).trim(); return "Your answer is noted."; }
    if ((m = /^Total (.+)$/.exec(who))) { t = cur(st, "T"); i = fld(t, m[1]); if (!t || !t.to || i < 0) { return bad("Turn on Totals first."); } t.tot = t.tot || {}; if (v) { t.tot[t.f[i].n] = v; } else { delete t.tot[t.f[i].n]; } return v ? v + " of " + t.f[i].n + ": " + total(t, t.f[i].n, seen(t)) + "." : "No total for " + t.f[i].n + "."; }
    sh = sheets(st).filter(function (x) { return same(x.id, who); })[0];
    p = sh && sh.p.filter(function (x) { return same(x.k, prop); })[0];
    if (!p) { return bad("not a setting here: " + who + ": " + prop); }
    if (p.t === "pick" && p.o.map(low).indexOf(low(v)) < 0) { return bad("not in the list of " + prop + ": " + v); }
    no = p.set(answer(p, v));
    return no && no.bad ? no : no && typeof no === "string" ? bad(no) : no && no.ok || who + ": " + prop + " is " + (v === "" ? "empty" : v === true ? "Yes" : v === false ? "No" : String(v).replace(/\.$/, "")) + ".";
  }
  function runCmd(st, key, vals) {   // vals: {label: value}
    var c = CMD[key], v = {}, f = fieldsOf(c, st), r;
    f.forEach(function (p) { v[p.k] = vals && vals[p.k] !== undefined ? answer(p, vals[p.k]) : p.v !== undefined ? p.v : p.t === "pick" ? [].concat((p.o || [])[0])[0] : p.t === "yes" ? false : p.t === "ticks" || p.t === "order" ? [] : ""; if (p.t === "pick" && (p.o || []).map(low).indexOf(low(v[p.k])) < 0) { r = r || bad("not in the list of " + p.k + ": " + v[p.k]); } });
    Object.keys(vals || {}).forEach(function (k) { if (!f.some(function (p) { return p.k === k; })) { r = bad("not in the box " + c.label + ": " + k); } });
    return r || c.go(st, v) || c.label + ": done.";
  }
  function pairs(s) { var o = {}; s.split("; ").forEach(function (x) { var i = x.indexOf(" = "); if (i < 0 && / =$/.test(x)) { i = x.length - 2; } if (i < 0) { throw new Error("no = in: " + x); } o[x.slice(0, i).trim()] = x.slice(i + 3).trim(); }); return o; }
  function doLine(st, l) {   // one line -> a message or {bad}
    var m, key, r = null, o;
    if ((m = /^([\s\S]*\]) and answer: (.+)$/.exec(l))) { Lab.answers = m[2].split(" | "); l = m[1]; } else if (!Lab.asking) { Lab.answers = []; }
    for (var k = 0; k < DOER.length; k++) { r = DOER[k](st, l); if (r) { return r; } }
    if ((m = /^\[Open (?!File:|Exclusive|with Shift)(.+)\]$/.exec(l))) { o = idOf(st, m[1]); if (!o) { return bad("There is no object with the name " + m[1] + "."); } r = get(st, o); if (r.of && tab(st, r.of) && tab(st, r.of).miss) { r = tab(st, r.of); } if (r.miss) { return bad(r.miss); } did(st, "open", { n: get(st, o).n }); open(st, o); return get(st, o).n + " is open."; }
    if ((m = /^\[Close (.+)\]$/.exec(l)) && Lab.idOf(st, m[1])) { close(st, idOf(st, m[1])); return m[1] + " is closed."; }
    if ((m = /^\[(.+ View|Print Preview)\]$/.exec(l)) && st.act) { o = VIEW[st.act.charAt(0)].filter(function (v) { return v[1] === m[1]; })[0]; if (o) { r = o[2] && o[2](st); if (r) { return bad(r); } st.view = o[0]; did(st, "view", { v: o[0], n: st.act.slice(2) }); return m[1] + "."; } }
    if ((m = /^\[([^:\]]+?)(?:: ([\s\S]*))?\]$/.exec(l))) { key = ORDER.filter(function (x) { return CMD[x].label === m[1] && has(x); }).sort(function (a, b) { return (CMD[b].on && CMD[b].on(st) ? 1 : 0) - (CMD[a].on && CMD[a].on(st) ? 1 : 0); })[0]; if (key) { return runCmd(st, key, m[2] ? pairs(m[2]) : {}); } }
    if ((m = /^((?:Record|Total|Field|Table|Control|Form|Report|Column|Action|Answer|Event|Window|Button|Type|Box)\b[^:]*): ([\s\S]+)$/.exec(l))) { o = pairs(m[2]); Object.keys(o).forEach(function (k) { if (!r || !r.bad) { r = setOne(st, m[1], k, o[k]); } }); return r; }
    throw new Error("not a line for this window: " + l);
  }
  function lines(text) {   // the text of a solution -> [line or {text: kind, v: text}]
    var out = [], b = null;
    String(text).split("\n").forEach(function (l) {
      var t = l.trim(), m = /^(SQL|Code)(?: of (.+))?:$/.exec(t);
      if (b && !/^\[/.test(t)) { b.v.push(l); return; }
      b = null;
      if (m) { b = { text: m[1], of: m[2], v: [] }; out.push(b); } else if (t) { out.push(t); }
    });
    return out;
  }
  function setText(st, x) { var v = Array.isArray(x.v) ? x.v.join("\n").replace(/\s+$/, "") : x.v, r = Lab.text && Lab.text(st, x.text, v, x.of); return r || bad("There is no window for " + x.text + " here."); }
  function ask(kind, prompt) { if (Lab.answers && Lab.answers.length) { return Lab.answers.shift(); } var e = new Error("This needs an answer: " + prompt); e.need = { k: kind, p: prompt }; throw e; }   // a box of a macro or of code that waits for an answer: "yesno" or "input"
  function solve(text, base) { use(base); var st = start(base); lines(text).forEach(function (l) { var r = typeof l === "string" ? doLine(st, l) : setText(st, l); if (r && r.bad) { throw new Error((typeof l === "string" ? l : l.text) + " \u2192 " + r.bad); } }); return st; }

  /* ---------- Saved work ---------- */
  var ALL = ["T", "Q", "F", "R", "M", "C"];
  function stamp(base) { var s = JSON.stringify([base.tables, base.queries, base.forms, base.reports, base.macros, base.modules, base.lab]), h = 7, i; for (i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) >>> 0; } return h.toString(36); }
  function write(st, base) { use(base); var a = start(base), o = {}; Object.keys(st).forEach(function (k) { o[k] = ALL.indexOf(k) < 0 ? st[k] : st[k].map(function (x) { var i = a[k].map(function (y) { return JSON.stringify(y); }).indexOf(JSON.stringify(x)); return i < 0 ? x : i; }); }); return JSON.stringify(a) === JSON.stringify(st) ? "" : JSON.stringify({ b: stamp(base), d: o }); }
  function load(code, base) { var e, a; use(base); try { e = code ? JSON.parse(code) : null; } catch (x) { return null; } if (!e || !e.d || e.b !== stamp(base)) { return null; } a = start(base); ALL.forEach(function (k) { e.d[k] = e.d[k].map(function (x) { return typeof x === "number" ? copy(a[k][x]) : x; }); }); return e.d; }

  /* ---------- Checks ---------- */
  function part(o, path) { path.forEach(function (p) { if (o === null || o === undefined) { return; } if (Array.isArray(o) && !/^\d+$/.test(p) && p !== "length") { o = o.filter(function (x) { return same(x.n, p); })[0]; } else { o = o[p]; } }); return o; }
  function words(v) { return v === undefined || v === null || v === "" ? "nothing" : v === true ? "Yes" : v === false ? "No" : Array.isArray(v) ? v.map(function (x) { return x && x.n || x; }).join(", ") || "nothing" : typeof v === "object" ? v.n || JSON.stringify(v) : String(v); }
  function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b) || typeof a !== "object" && typeof b !== "object" && (low(a).replace(/\s+/g, " ") === low(b).replace(/\s+/g, " ")) && (a !== undefined || b === ""); }
  CHECK.x_at = function (c, st) {
    var m = /^([TQFRMC]:[^.]+)\.?(.*)$/.exec(c.at), o = m ? get(st, m[1]) : st, v;
    if (m && !o) { return [!!c.gone, "nothing with the name " + m[1].slice(2)]; }
    if (c.gone && !m[2]) { return [false, "still there"]; }
    v = part(o, (m ? m[2] : c.at).split(".").filter(Boolean));
    if (c.is === undefined && !c.gone) { return [m && !m[2] ? !!o : v !== undefined && v !== "" && v !== false && v !== null, words(v)]; }
    if (c.gone) { return [v === undefined || v === false || v === "", words(v)]; }
    return [(c.any ? c.is : [c.is]).some(function (w) { return eq(v, w) || w === false && !v; }), words(v)];
  };
  CHECK.x_data = function (c, st) { var r = S.run(c.sql, db(st)), g; if (r.bad) { return [false, r.bad]; } g = r.r.map(function (x) { return x.map(function (v, i) { return S.show(r.f[i].t, v); }).join("|"); }).join("; "); return [g === c.is || c.alt !== undefined && g === c.alt, g || "nothing"]; };
  CHECK.x_same = function (c, st) {
    var q = get(st, "Q:" + c.name), a, b, f = function (r) { var l = r.r.map(function (x) { return JSON.stringify(x.map(function (v) { return typeof v === "number" ? Number(v.toFixed(2)) : v; })); }); return c.order ? l : l.sort(); };
    if (!q) { return [false, "no query with the name " + c.name]; }
    a = S.run(q.sql, db(st)); b = S.run(c.sql, db(st));
    if (b.bad) { throw new Error("the model SQL of a check does not work: " + b.bad); }
    if (a.bad) { return [false, "a query that Access cannot run"]; }
    if (a.act) { return [false, "a query that changes data"]; }
    if (a.f.length !== b.f.length) { return [false, s1(a.f.length, "column") + ", and not " + b.f.length]; }
    if (c.names && !a.f.every(function (x, i) { return same(x.n.replace(/^.*\./, ""), b.f[i].n.replace(/^.*\./, "")); })) { return [false, "the columns " + a.f.map(function (x) { return x.n; }).join(", ")]; }
    if (a.r.length !== b.r.length) { return [false, s1(a.r.length, "record") + ", and not " + b.r.length]; }
    return [f(a).join() === f(b).join(), c.order && JSON.stringify(a.r.map(String).sort()) === JSON.stringify(b.r.map(String).sort()) ? "the right records in the wrong order" : "the right number of records, but other values"];
  };
  CHECK.x_text = function (c, st) { var o = get(st, c.at), t = o ? (o.sql || o.v || o.code || "").replace(/^\s*'.*$/gm, "") : "", no = (c.has || []).filter(function (r) { return !new RegExp(r, "i").test(t); }), yes = (c.not || []).filter(function (r) { return new RegExp(r, "i").test(t); }); return [!!o && !no.length && !yes.length, o ? "not the right words" : "nothing with the name " + c.at.slice(2)]; };
  CHECK.x_did = function (c, st) { var l = st.log.filter(function (e) { return e.e === c.what; }), ok = l.filter(function (e) { return Object.keys(c.is || {}).every(function (k) { return [].concat(c.is[k]).some(function (w) { return eq(e[k], w); }); }); }), x = l[l.length - 1], k; if (c.none) { return [!ok.length, ok.length ? "a message: " + words(ok[0].m) : ""]; } if (!x) { return [false, "not yet"]; } if (c.before && ok.length) { k = st.log.filter(function (e) { return e.e === c.before; })[0]; return [!k || st.log.indexOf(ok[0]) < st.log.indexOf(k), "too late"]; } k = Object.keys(c.is || {}).filter(function (y) { return ![].concat(c.is[y]).some(function (w) { return eq(x[y], w); }); })[0]; return [c.last ? ok.indexOf(x) >= 0 : ok.length > 0, k ? words(x[k]) : "not yet"]; };
  CHECK.x_ans = function (c, st) { var a = low(st.ans[c.id]).replace(/[$,]/g, ""); return [[].concat(c.is).some(function (w) { return low(w) === a; }), a || "nothing yet"]; };
  CHECK.x_try = function (c, st) {
    var x = copy(st), r = null, no = "";
    try { (c.do || []).forEach(function (l) { if (!no) { r = doLine(x, l); if (r && r.bad && !c.stop) { no = r.bad; } } }); } catch (e) { return [false, e.need ? "a box that asks: " + e.need.p : "nothing that can be tested yet"]; }
    if (no) { return [false, no]; }
    c.then.forEach(function (k) { if (!no) { r = check(k, x); if (!r[0]) { no = r[1]; } } });
    return [!no, no];
  };
  function check(c, st) { if (!CHECK[c.type]) { throw new Error("no check with the name " + c.type); } return CHECK[c.type](c, st); }

  /* ---------- Buttons of Section 1 ---------- */
  function ext(n) { return (SPEC.files || []).filter(function (f) { return same(f.name, n); })[0]; }
  function files(kind) { return (SPEC.files || []).filter(function (f) { return f.kind === kind; }).map(function (f) { return f.name; }); }
  function onView(k, v) { return function (st) { return st.act.charAt(0) === k && (!v || v.indexOf(st.view) >= 0); }; }
  function names(t) { return t ? t.f.map(function (f) { return f.n; }) : []; }
  var HOWX = ["Import the source data into a new table", "Link to the data source by creating a linked table"], HOWA = ["Import tables, queries, forms, reports, macros, and modules", "Link to the data source by creating a linked table"];
  cmd("excel", "From Excel", "sheet", { tip: "External Data > New Data Source > From File > Excel", f: function () { return [{ k: "File", t: "pick", o: files("excel") }, { k: "How", t: "pick", o: HOWX }, { k: "First Row Contains Column Headings", t: "yes", v: true }, { k: "Table name", t: "text" }]; },
    go: function (st, v) {
      var f = ext(v.File), no = free(st, v["Table name"]), t;
      if (no) { return bad(no); }
      if (!v["First Row Contains Column Headings"]) { return bad("The first row of this sheet has the names of the columns. Tick First Row Contains Column Headings."); }
      t = table(Object.assign({}, f.table, { name: v["Table name"].trim(), key: "" })); t.file = f.name;
      if ((st.x.later || []).indexOf(f.name) >= 0) { t.r = t.r.concat(copy(f.later || [])); }
      if (v.How === HOWX[1]) { t.link = "excel"; t.lock = true; }
      st.T.push(t); open(st, "T:" + t.n); did(st, "excel", { how: v.How, n: t.n });
      return (t.link ? "Finished linking table " + t.n + " to " : "All objects were imported successfully: " + t.n + " is a copy of ") + f.name + ".";
    } });
  cmd("access", "From Access", "table", { tip: "External Data > New Data Source > From Database > Access", f: function (st) { var f = files("access"), o = ext(f[0]) || {}, l = []; [["tables", "table"], ["queries", "query"], ["forms", "form"], ["reports", "report"]].forEach(function (k) { (o[k[0]] || []).forEach(function (x) { l.push([x.name, x.name + " (" + k[1] + ")"]); }); }); return [{ k: "File", t: "pick", o: f }, { k: "How", t: "pick", o: HOWA }, { k: "Objects", t: "ticks", o: l }, { k: "Import Tables", t: "pick", o: ["Definition and Data", "Definition Only"] }, { k: "Relationships", t: "yes", v: true }]; },
    go: function (st, v) {
      var f = ext(v.File), out = [], no = "", link = v.How === HOWA[1], only = v["Import Tables"] === "Definition Only";
      if (!v.Objects.length) { return bad("Choose one object or more."); }
      v.Objects.forEach(function (n) {
        var k = [["tables", "T"], ["queries", "Q"], ["forms", "F"], ["reports", "R"]].filter(function (y) { return (f[y[0]] || []).some(function (x) { return same(x.name, n); }); })[0], x = k && f[k[0]].filter(function (y) { return same(y.name, n); })[0], t, m, i = 1;
        if (!x) { no = no || "There is no object with the name " + n + " in " + f.name + "."; return; }
        if (link && k[1] !== "T") { no = no || "You can link only to tables. " + n + " is not a table."; return; }
        m = x.name; while (get(st, k[1] + ":" + m)) { m = x.name + i++; }
        if (k[1] === "T") { t = table(Object.assign({}, x, { name: m })); t.file = f.name; if (only && !link) { t.r = []; } if (link) { t.link = "access"; } } else { t = k[1] === "Q" ? query(Object.assign({}, x, { name: m })) : Lab.make[k[1]](Object.assign({}, x, { name: m })); }
        out.push([k[1], t]);
      });
      if (no) { return bad(no); }
      out.forEach(function (x) { st[x[0]].push(x[1]); });
      if (v.Relationships && !link) { (f.relations || []).forEach(function (l) { if (tab(st, l[0]) && tab(st, l[2]) && v.Objects.some(function (n) { return same(n, l[0]); }) && v.Objects.some(function (n) { return same(n, l[2]); })) { st.L.push(l.slice()); } }); }
      did(st, "access", { how: v.How, n: v.Objects.join(", ") });
      return (link ? "Linked: " : "All objects were imported successfully: ") + out.map(function (x) { return x[1].n; }).join(", ") + ".";
    } });
  cmd("later", "A colleague edits the Excel file", "form", { on: function (st) { return (SPEC.files || []).some(function (f) { return f.later && (st.x.later || []).indexOf(f.name) < 0; }); }, go: function (st) { var n = 0; st.x.later = st.x.later || []; (SPEC.files || []).forEach(function (f) { if (!f.later || st.x.later.indexOf(f.name) >= 0) { return; } st.x.later.push(f.name); n += f.later.length; st.T.forEach(function (t) { if (t.link && same(t.file, f.name)) { t.r = t.r.concat(copy(f.later)); } }); }); return "In Excel, a colleague added " + s1(n, "row") + ". Look at your tables: the linked table shows the new data. An imported copy does not."; } });
  function objects(st, f) { var o = []; Object.keys(KIND).forEach(function (k) { list(st, k).forEach(function (x) { if (!f || f(x)) { o.push(x.n); } }); }); return o; }
  cmd("hide", "Hide or Unhide", "unfilter", { tip: "Right-click the object > Hide in this Group", f: function (st) { return [{ k: "Object", t: "pick", o: objects(st, function (x) { return !x.hid || st.nav.show; }), v: st.pick || undefined }, { k: "Do", t: "pick", o: ["Hide in this Group", "Unhide in this Group"] }]; }, go: function (st, v) { var o = get(st, idOf(st, v.Object)), h = v.Do === "Hide in this Group"; delete st.pick; if (h === !!o.hid) { return bad(o.n + (h ? " is hidden already." : " is not hidden.")); } if (h) { o.hid = true; } else { delete o.hid; } return o.n + (h ? " is hidden. It is still in the database." : " is not hidden any more."); } });
  cmd("navopt", "Navigation Options", "filter", { tip: "Right-click the top of the Navigation Pane > Navigation Options", f: function (st) { return [{ k: "Show Hidden Objects", t: "yes", v: st.nav.show }]; }, go: function (st, v) { st.nav.show = v["Show Hidden Objects"]; return st.nav.show ? "Hidden objects show in grey now." : "Hidden objects do not show now."; } });
  cmd("rename", "Rename", "design", { f: function (st) { return [{ k: "Object", t: "pick", o: objects(st, function (x) { return !x.hid || st.nav.show; }) }, { k: "New name", t: "text" }]; }, go: function (st, v) { var id = idOf(st, v.Object), n = v["New name"].trim(), no = free(st, n); if (no) { return bad(no); } rename(st, id, n); return "The name is " + n + " now."; } });
  cmd("delobj", "Delete Object", "del", { f: function (st) { return [{ k: "Object", t: "pick", o: objects(st, function (x) { return !x.hid || st.nav.show; }) }]; }, ask: function (st, v) { var t = tab(st, v.Object); return t && t.link ? "Do you want to remove the link to the table '" + t.n + "'? This deletes only the link. The data stays in its own file." : "Do you want to permanently delete " + v.Object + "?"; }, go: function (st, v) { gone(st, idOf(st, v.Object)); return v.Object + " is deleted."; } });
  var MASKS = [["Phone Number", '!\\(999") "000\\-0000;;_', "(206) 555-0199"], ["Password", "Password", "*******"], ["Long Time", "99:00:00\\ >LL;0;_", "1:12:00 PM"], ["Short Date", "99/99/0000;0;_", "27/09/2027"], ["Short Time", "00:00;0;_", "13:12"], ["Medium Date", "99\\->L<LL\\-00;0;_", "27-Sep-27"]];
  cmd("mask", "Input Mask Wizard", "wizard", { on: onView("T", ["design"]), f: function (st) { return [{ k: "Field", t: "pick", o: cur(st, "T").f.filter(function (f) { return f.t === "text" || f.t === "date"; }).map(function (f) { return f.n; }) }, { k: "Mask", t: "pick", o: MASKS.map(function (m) { return m[0]; }), note: MASKS.map(function (m) { return m[0] + ": " + m[2]; }).join(" \u00b7 ") }]; }, go: function (st, v) { var t = cur(st, "T"), f = t.f[fld(t, v.Field)]; if (/Date|Time/.test(v.Mask) && f.t !== "date") { return bad(v.Mask + " is for a Date/Time field. " + f.n + " is " + TYPES[f.t] + "."); } if (!/Date|Time/.test(v.Mask) && f.t === "date") { return bad(v.Mask + " is for text. " + f.n + " is Date/Time."); } if (f.fm) { return bad(f.n + " has a Format. A format can hide what the mask does, so clear the Format first."); } f.im = MASKS.filter(function (m) { return m[0] === v.Mask; })[0][1]; return "The Input Mask of " + f.n + " is " + f.im + " now."; } });
  cmd("hidef", "Hide Fields", "delcol", { on: onView("T", ["data"]), tip: "Right-click the column header > Hide Fields", f: function (st) { return [{ k: "Field", t: "pick", o: cur(st, "T").f.filter(function (f) { return !f.h; }).map(function (f) { return f.n; }) }]; }, go: function (st, v) { var t = cur(st, "T"); t.f[fld(t, v.Field)].h = true; return v.Field + " is hidden. Its data is still in the table."; } });
  cmd("unhidef", "Unhide Fields", "addbox", { on: onView("T", ["data"]), tip: "Right-click any column header > Unhide Fields", f: function (st) { return [{ k: "Show", t: "ticks", o: names(cur(st, "T")), v: cur(st, "T").f.filter(function (f) { return !f.h; }).map(function (f) { return f.n; }), note: "A tick means: this column shows." }]; }, go: function (st, v) { cur(st, "T").f.forEach(function (f) { if (v.Show.some(function (n) { return same(n, f.n); })) { delete f.h; } else { f.h = true; } }); return "The columns with a tick show now."; } });
  cmd("totals", "Totals", "total", { on: onView("T", ["data"]), tip: "Home > Records > Totals", go: function (st) { var t = cur(st, "T"); t.to = !t.to || undefined; return t.to ? "The Total Row is at the end. Choose what to work out in each column." : "The Total Row is hidden. Access keeps your choices."; } });
  cmd("filter", "Filter", "filter", { on: onView("T", ["data"]), f: function (st) { return [{ k: "Field", t: "pick", o: names(cur(st, "T")) }, { k: "Equals", t: "text" }]; }, go: function (st, v) { var t = cur(st, "T"); t.flt = (t.flt || []).filter(function (x) { return !same(x[0], v.Field); }).concat([[v.Field, v.Equals]]); return s1(seen(t).length, "record") + " of " + t.r.length + " " + (seen(t).length === 1 ? "shows" : "show") + "."; } });
  cmd("nofilter", "Clear Filter", "unfilter", { on: function (st) { var t = cur(st, "T"); return !!t && st.view === "data" && !!(t.flt || []).length; }, go: function (st) { delete cur(st, "T").flt; return "All records show again."; } });
  cmd("backup", "Back Up Database", "copy", { tip: "File > Save As > Save Database As > Back Up Database", go: function (st) { did(st, "backup", {}); return "Access made a copy with the date of today in its name. Keep it on another disk."; } });
  function repl(st, v) {   // -> [[record, field, new value]]
    var t = cur(st, "T"), out = [], w = v["Find What"], re = w.replace(/[.*+?^${}()|\[\]\\]/g, "\\$&").replace(/\\\*/g, ".*").replace(/\\\?/g, ".");
    re = new RegExp(v.Match === "Whole Field" ? "^" + re + "$" : v.Match === "Start of Field" ? "^" + re : re, v["Match Case"] ? "g" : "gi");
    seen(t).forEach(function (i) { t.f.forEach(function (f, k) { var x = t.r[i][k], y; if (v["Look In"] !== "Current document" && !same(v["Look In"], f.n) || x === null || f.t === "yesno" || f.t === "auto") { return; } y = S.show(f.t, x, f.fm); re.lastIndex = 0; if (re.test(y)) { re.lastIndex = 0; out.push([i, k, y.replace(re, v["Replace With"].replace(/\$/g, "$$$$"))]); } }); });
    return out;
  }
  cmd("replace", "Replace", "find", { on: onView("T", ["data"]), tip: "Home > Find > Replace (Ctrl + H)", ok: "Replace All", f: function (st) { return [{ k: "Find What", t: "text" }, { k: "Replace With", t: "text" }, { k: "Look In", t: "pick", o: ["Current document"].concat(names(cur(st, "T"))) }, { k: "Match", t: "pick", o: ["Whole Field", "Any Part of Field", "Start of Field"] }, { k: "Match Case", t: "yes" }]; },
    ask: function (st, v) { var n = v["Find What"] ? repl(st, v).length : 0; return n ? "You won't be able to undo this Replace operation. Do you want to continue? (On this page: " + s1(n, "value") + " will change.)" : ""; },
    go: function (st, v) { var t = cur(st, "T"), l, no = ""; if (!v["Find What"]) { return bad("Type what to find."); } if (t.lock) { return bad("You cannot replace data in a linked Excel table."); } l = repl(st, v); if (!l.length) { return bad("Microsoft Access can't find the text you specified in the Find What box. Check Look In and Match."); } l.forEach(function (x) { var o = {}; if (no) { return; } o[t.f[x[1]].n] = x[2]; no = put(st, t, x[0], o); }); did(st, "replace", { n: l.length, look: v["Look In"], match: v.Match }); return no ? bad(no) : s1(l.length, "value") + " replaced."; } });
  cmd("newrec", "New Record", "add", { on: onView("T", ["data"]), f: function (st) { return cur(st, "T").f.filter(function (f) { return f.t !== "auto" && !f.h; }).map(function (f) { return f.t === "yesno" ? { k: f.n, t: "yes" } : { k: f.n, t: "text", v: f.dv && !/\(/.test(f.dv) ? String(f.dv) : undefined }; }); }, go: function (st, v) { var t = cur(st, "T"), no; Object.keys(v).forEach(function (k) { if (v[k] === "") { delete v[k]; } }); no = put(st, t, -1, v); return no ? bad(no) : "The new record is saved."; } });

  VIEW.T = [["data", "Datasheet View"], ["design", "Design View"]];
  SHEET.push(function (st) {
    var t = cur(st, "T"), ro = function () { return t.link ? "The table " + t.n + " is a linked table. Change its design in the file that it comes from." : ""; };
    if (!t || st.view !== "design") { return null; }
    function p(o, k, key, type, opt) { return { k: k, t: type || "text", o: opt, v: o[key] === undefined ? "" : o[key], set: function (v) { var no = key === "c" || key === "d" ? "" : ro(); if (no) { return no; } if (v === "" || v === false) { delete o[key]; } else { o[key] = key === "s" && /^\d+$/.test(v) ? +v : v; } return ""; } }; }
    return t.f.map(function (f) {
      var l = [p(f, "Caption", "c"), p(f, "Description", "d")];
      if (f.t === "text") { l.unshift(p(f, "Field Size", "s")); }
      if (f.t === "date" || f.t === "text") { l.push(p(f, "Input Mask", "im")); }
      if (f.t === "date") { l.push(p(f, "Format", "fm", "pick", ["", "Long Date", "Medium Date", "Short Date"])); }
      if (f.t !== "auto") { l.push(p(f, "Default Value", "dv"), p(f, "Validation Rule", "vr"), p(f, "Validation Text", "vt"), p(f, "Required", "q", "yes")); }
      if (SPEC.index) { l.push({ k: "Indexed", t: "pick", o: ["No", "Yes (Duplicates OK)", "Yes (No Duplicates)"], v: same(t.k, f.n) ? "Yes (No Duplicates)" : f.ix || "No", set: function (v) { var x = {}; if (ro()) { return ro(); } if (same(t.k, f.n)) { return "The primary key always has an index."; } if (/No Dup/.test(v) && t.r.some(function (r) { var z = low(r[fld(t, f.n)]); if (x[z]) { return true; } x[z] = 1; return false; })) { return f.n + " has the same value in more than one record, so its index must be Yes (Duplicates OK)."; } if (v === "No") { delete f.ix; } else { f.ix = v; } return ""; } }); }
      return { id: "Field " + f.n, p: l };
    }).concat([{ id: "Table", p: [{ k: "Description", t: "text", v: t.d || "", set: function (v) { t.d = v; return ""; } }] }]);
  });
  function cellValue(f, v) { return S.show(f.t, v, f.fm); }
  function sheetHtml(st, t, o) {   // a table or a result as a datasheet. o: {edit, max, sel}
    var rows = o.rows || seen(t), key = t.k ? fld(t, t.k.split(";")[0]) : 0, max = o.max || 60, cols = t.f.map(function (f, i) { return i; }).filter(function (i) { return !t.f[i].h; });
    return '<div class="acc-scroll" tabindex="-1"><table class="acc-static acx-sheet" aria-label="' + esc(t.n || "Result") + '"><thead><tr>' + cols.map(function (i) { return '<th scope="col">' + esc(t.f[i].c || t.f[i].n) + "</th>"; }).join("") + "</tr></thead><tbody>"
      + rows.slice(0, max).map(function (r) { var v = t.r[r], who = "Record " + v[key]; return "<tr>" + cols.map(function (i) { var f = t.f[i]; return '<td class="acc-' + f.t + '">' + (o.edit && f.t !== "auto" ? f.t === "yesno" ? '<input type="checkbox" class="acc-tick" aria-label="' + esc(f.n + ", " + who) + '" data-set="' + esc(who + ": " + f.n) + '"' + (v[i] ? " checked" : "") + ">" : '<input class="acx-in" aria-label="' + esc(f.n + ", " + who) + '" data-set="' + esc(who + ": " + f.n) + '" value="' + esc(cellValue(f, v[i])) + '" size="' + Math.max(4, Math.min(28, colWide(t, i))) + '">' : esc(cellValue(f, v[i]))) + "</td>"; }).join("") + "</tr>"; }).join("")
      + (t.to ? '<tr class="acx-total">' + cols.map(function (i) { var f = t.f[i], h = (t.tot || {})[f.n] || ""; return "<td><select aria-label=\"Total of " + esc(f.n) + '" data-set="Total ' + esc(f.n) + ': How"><option value="">' + (i === cols[0] && !h ? "Total" : "None") + "</option>" + totals(f).map(function (z) { return "<option" + (z === h ? " selected" : "") + ">" + z + "</option>"; }).join("") + "</select>" + (h ? "<b>" + esc(total(t, f.n, rows)) + "</b>" : "") + "</td>"; }).join("") + "</tr>" : "")
      + "</tbody></table></div>" + (rows.length > max ? '<p class="acx-more">The first ' + max + " of " + rows.length + " records.</p>" : "");
  }
  function colWide(t, i) { return t.r.slice(0, 60).reduce(function (m, r) { return Math.max(m, cellValue(t.f[i], r[i]).length); }, 3) + 1; }
  function tableView(st) {
    var t = cur(st, "T"), n;
    if (st.view === "design") {
      return '<div class="acc-scroll"><table class="acc-static acx-sheet" aria-label="Design of ' + esc(t.n) + '"><thead><tr><th scope="col">Field Name</th><th scope="col">Data Type</th><th scope="col">Description</th></tr></thead><tbody>' + t.f.map(function (f) { return '<tr><td><button type="button" class="acx-pick" data-who="Field ' + esc(f.n) + '">' + (t.k.split(";").some(function (k) { return same(k, f.n); }) ? "\ud83d\udd11 " : "") + esc(f.n) + "</button></td><td>" + TYPES[f.t] + "</td><td>" + esc(f.d || "") + "</td></tr>"; }).join("") + "</tbody></table></div>";
    }
    n = seen(t).length;
    return (t.link ? '<p class="acx-note">Linked table. Its data is in <strong>' + esc(t.file) + "</strong>" + (t.lock ? ", and you cannot change it here." : ".") + "</p>" : "") + (t.d ? '<p class="acx-note">' + esc(t.d) + "</p>" : "") + sheetHtml(st, t, { edit: !t.lock && !SPEC.noedit }) + '<p class="acx-more">' + ((t.flt || []).length ? n + " of " + t.r.length + " records (filtered)" : s1(n, "record")) + "</p>";
  }

  function queryView(st) {   // the result of a query. js/access-query.js adds SQL View and Design View
    var r = S.run(cur(st, "Q").sql, db(st));
    if (r.bad || r.act) { return '<p class="acc-none">' + esc(r.bad || "This query changes data. It has no result to show.") + "</p>"; }
    return resultHtml(st, r) + '<p class="acx-more">' + s1(r.r.length, "record") + "</p>";
  }
  function resultHtml(st, r, max) { return sheetHtml(st, { n: "Result", k: "", f: r.f.map(function (f) { return { n: f.n, t: f.t, fm: f.fm }; }), r: r.r }, { rows: r.r.map(function (_, i) { return i; }), max: max }); }
  VIEW.Q = [["data", "Datasheet View"]];

  /* ---------- The window ---------- */
  var ICON = { T: "M3 5h18v14H3zM3 10h18M3 14.5h18M9.5 5v14", Q: "M3 5h12v6M3 9h12M8 5v11h2M3 5v11h5M16 12a3.5 3.5 0 1 0 .1 0M18.6 18l2.4 3", F: "M4 4h16v16H4zM7 8.5h3M12 7h5v3h-5zM7 14.5h3M12 13h5v3h-5z", R: "M6 3h9l4 4v14H6zM15 3v4h4M9 11h7M9 14.5h7M9 18h4", M: "M4 5h16v5H4zM4 14h9v5H4zM17 14l3 2.5-3 2.5z", C: "M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 5l-3 14",
    undo: "M9 7L4 12l5 5M4 12h10a6 6 0 0 1 6 6", run: "M7 4l12 8-12 8z", sheet: "M3 5h18v14H3zM3 10h18M9.5 5v14", table: "M3 5h18v14H3zM3 10h18M3 14.5h18M9.5 5v14", form: "M4 4h16v16H4zM7 8.5h3M12 7h5v3h-5zM7 14.5h3M12 13h5v3h-5z", design: "M4 20l2-5L16 5l3 3L9 18zM13 8l3 3", find: "M10 4a6 6 0 1 0 .1 0M14.5 14.5L21 21", filter: "M3 5h18l-7 8v7l-4-2v-5z", unfilter: "M3 5h14l-5.5 6v7l-3-1.5v-5.5zM15 14l6 6M21 14l-6 6", total: "M17 7V4H6l6 8-6 8h11v-3", del: "M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13", add: "M3 5h18v14H3zM3 10h18M12 12.5v4M10 14.5h4",
    delcol: "M4 4h5v16H4zM13 9l7 7M20 9l-7 7", addbox: "M3 5h11v14H3zM6 9h5M6 13h5M19 9v6M16 12h6", wizard: "M4 4h12v7M4 4v16h7M7 8h6M7 12h3M13 21l7-7M18 9v3M22 13h-3", report: "M6 3h9l4 4v14H6zM15 3v4h4M9 11h7M9 14.5h7M9 18h4", print: "M7 9V3h10v6M7 17H4V9h16v8h-3M7 14h10v7H7z", order: "M4 6h2v3M4 9h4M10 7h10M4 14h3l-3 4h3M10 16h10", pic: "M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 5M15.5 8.5h.1", colour: "M5 4h14v7H5zM12 11v4M10 15h4v6h-4z", cols: "M4 4h7v16H4zM13 4h7v16h-7z", link: "M3 6h5v12H3zM16 6h5v12h-5zM8 12h8", code: "M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 5l-3 14", lock: "M6 11h12v9H6zM8 11V8a4 4 0 0 1 8 0v3", bolt: "M13 3L5 14h6l-1 7 8-11h-6z", copy: "M4 4h11v11H4zM9 15v5h11V9h-5", clock: "M12 3a9 9 0 1 0 .1 0M12 7v5l4 2" };
  function build(mount, o) {   // the same interface as buildBase in js/access-course.js
    var base = o.base, el = A.elx, st = null, back = [], card = null, who = "", small = false, shutPane = false, dirty = null, busy = false;
    use(base);
    var root = el("div", "acc acx"), app = el("div", "wd-app acc-app"), title = el("div", "wd-title"), ribbon = el("div", "wd-ribbon"), work = el("div", "acc-work"), side = el("div", "acc-side"), sideHead = el("button", "acc-sidehead"), sideList = el("div", "acc-sidelist"), main = el("div", "acc-main"), tabs = el("div", "acc-tabs"), area = el("div", "acc-sheet"), panel = el("div", "acx-panel"), alertBox = el("p", "acc-alert"), dialog = el("div", "acc-dialog"), foot = el("div", "wd-statusbar"), asks = el("div", "acx-asks"), tools = el("div", "pc-toolbar wd-tools"), status = el("p", "pc-status wd-status");
    app.setAttribute("role", "group"); app.setAttribute("aria-label", "Practice database");
    ribbon.setAttribute("role", "group"); ribbon.setAttribute("aria-label", "Ribbon");
    status.setAttribute("role", "status"); alertBox.hidden = true; dialog.hidden = true; panel.setAttribute("role", "group"); panel.setAttribute("aria-label", "Property Sheet");
    sideHead.type = "button"; sideHead.innerHTML = '<span class="acc-sidename">Objects</span><span class="acc-shutter" aria-hidden="true"></span>'; sideHead.setAttribute("aria-label", "Navigation Pane");
    title.appendChild(el("span", "wd-file", (base.file || "database") + ".accdb"));
    side.appendChild(sideHead); side.appendChild(sideList);
    [tabs, area, panel].forEach(function (x) { main.appendChild(x); });
    [side, main, dialog].forEach(function (x) { work.appendChild(x); });
    [title, ribbon, work, alertBox, foot].forEach(function (x) { app.appendChild(x); });
    [app, asks, tools, status].forEach(function (x) { root.appendChild(x); });
    function say(t, no) { status.textContent = t || ""; status.classList.toggle("ce-bad", !!no); }
    function no(t) { alertBox.textContent = t; alertBox.hidden = !t; if (t) { say(t, true); } }
    function tell() { if (o.onChange) { o.onChange(write(st, base)); } }
    function act(fn, keepCard, got) {   // does something to the database, and draws it again. fn -> a message or {bad}
      use(base);
      var was = JSON.stringify(st), r;
      try { Lab.asking = !!got; Lab.answers = (got || []).slice(); r = fn(); Lab.asking = false; } catch (e) { Lab.asking = false; if (e.need) { st = JSON.parse(was); shut(); askCard(e.need, function (v) { act(fn, false, (got || []).concat([v])); }); return false; } if (window.console) { window.console.error(e); } r = bad("This page cannot do that here."); }
      if (r && r.bad) { if (!r.keep) { st = JSON.parse(was); } if (keepCard && card) { cardNo(r.bad); } else { no(r.bad); draw(); } if (r.keep) { tell(); } return false; }
      if (JSON.stringify(st) !== was) { back.push(was); if (back.length > 40) { back.shift(); } }
      no(""); shut(); draw(); tell(); say(typeof r === "string" ? r : "");
      return true;
    }
    function shut() { if (card) { var f = card.from; card = null; dialog.hidden = true; dialog.textContent = ""; if (f && f.isConnected) { f.focus({ preventScroll: true }); } } }
    function cardNo(t) { var p = dialog.querySelector(".acx-cardno"); p.textContent = t; p.hidden = false; say(t, true); }
    function read(box, f) {
      var v = {};
      f.forEach(function (p, i) { var e = box.querySelector('[data-i="' + i + '"]'); v[p.k] = p.t === "yes" ? e.checked : p.t === "ticks" ? Array.prototype.filter.call(e.querySelectorAll("input"), function (x) { return x.checked; }).map(function (x) { return x.value; }) : p.t === "order" ? Array.prototype.map.call(e.querySelectorAll("li"), function (x) { return x.getAttribute("data-v"); }) : e.value; });
      return v;
    }
    function control(p, i) {
      var id = "acx-" + (control.n = (control.n || 0) + 1), h, v = p.v;
      if (p.t === "yes") { return '<label class="acc-option"><input type="checkbox" data-i="' + i + '" data-k="' + esc(p.k) + '"' + (v ? " checked" : "") + "><span>" + esc(p.k) + "</span></label>" + note(p); }
      if (p.t === "ticks") { return '<p class="acx-lab" id="' + id + '">' + esc(p.k) + '</p><div class="acc-ticks" role="group" aria-labelledby="' + id + '" data-i="' + i + '" data-k="' + esc(p.k) + '">' + p.o.map(function (x) { x = [].concat(x); return '<label class="acc-option"><input type="checkbox" value="' + esc(x[0]) + '"' + ((v || []).indexOf(x[0]) >= 0 ? " checked" : "") + "><span>" + esc(x[1] || x[0]) + "</span></label>"; }).join("") + "</div>" + note(p); }
      if (p.t === "order") { return '<p class="acx-lab" id="' + id + '">' + esc(p.k) + '</p><ol class="acx-order" aria-labelledby="' + id + '" data-i="' + i + '" data-k="' + esc(p.k) + '">' + v.map(function (x) { return '<li data-v="' + esc(x) + '"><span>' + esc(x) + '</span><button type="button" class="acc-rec" data-up aria-label="Move ' + esc(x) + ' up">\u2191</button><button type="button" class="acc-rec" data-down aria-label="Move ' + esc(x) + ' down">\u2193</button></li>'; }).join("") + "</ol>" + note(p); }
      h = p.t === "pick" ? '<select id="' + id + '" data-i="' + i + '" data-k="' + esc(p.k) + '">' + p.o.map(function (x) { return '<option value="' + esc(x) + '"' + (v !== undefined && same(x, v) ? " selected" : "") + ">" + esc(x || "(none)") + "</option>"; }).join("") + "</select>" : p.t === "area" ? '<textarea class="acc-values" rows="' + (p.rows || 3) + '" id="' + id + '" data-i="' + i + '" data-k="' + esc(p.k) + '" spellcheck="false">' + esc(v || "") + "</textarea>" : '<input type="' + (p.t === "secret" ? "password" : "text") + '" id="' + id + '" data-i="' + i + '" data-k="' + esc(p.k) + '" value="' + esc(v || "") + '" autocomplete="off" autocapitalize="off" spellcheck="false">';
      return '<div class="wd-field"><label for="' + id + '">' + esc(p.k) + "</label>" + h + "</div>" + note(p);
    }
    function note(p) { return p.note ? '<p class="acx-hint">' + esc(p.note) + "</p>" : ""; }
    function openCard(key, from) {
      use(base);
      var c = CMD[key], f = fieldsOf(c, st), box = el("div", "acc-card");
      if (!f.length && !(c.ask && c.ask(st, {}))) { act(function () { return runCmd(st, key, {}); }); return; }
      no("");
      box.setAttribute("role", "dialog"); box.setAttribute("aria-label", c.label);
      function head(words) { return '<p class="acc-ask"><strong>' + esc(c.label) + "</strong>" + (c.tip ? '<br><span class="acx-tip">' + esc(c.tip) + "</span>" : "") + "</p>" + words; }
      function form(v) { f.forEach(function (p) { if (v && v[p.k] !== undefined) { p.v = v[p.k]; } }); box.innerHTML = head(f.map(control).join("")) + '<p class="acx-cardno" role="alert" hidden></p><p class="wd-savebox-buttons"><button type="button" class="quiz-button" data-ok>' + esc(c.ok || "OK") + '</button><button type="button" class="quiz-button pdf-secondary" data-cancel>Cancel</button></p>'; }
      function sure(v, q) { box.innerHTML = head('<p class="acx-q">' + esc(q) + '</p><p class="acx-cardno" role="alert" hidden></p>') + '<p class="wd-savebox-buttons"><button type="button" class="quiz-button" data-yes>Yes</button><button type="button" class="quiz-button pdf-secondary" data-cancel>No</button></p>'; card.v = v; box.querySelector("[data-yes]").focus({ preventScroll: true }); say(q); }
      card = { from: from };
      box.addEventListener("click", function (e) {
        var b = e.target.closest ? e.target.closest("button") : null, li, v, q;
        if (!b) { return; }
        if (b.hasAttribute("data-cancel")) { shut(); say("Nothing changed."); return; }
        if (b.hasAttribute("data-up") || b.hasAttribute("data-down")) { li = b.closest("li"); if (b.hasAttribute("data-up") && li.previousElementSibling) { li.parentNode.insertBefore(li, li.previousElementSibling); } else if (b.hasAttribute("data-down") && li.nextElementSibling) { li.parentNode.insertBefore(li.nextElementSibling, li); } b.focus({ preventScroll: true }); return; }
        if (b.hasAttribute("data-ok")) { v = read(box, f); use(base); q = c.ask && c.ask(st, v); if (q) { sure(v, q); return; } act(function () { return runCmd(st, key, v); }, true); return; }
        if (b.hasAttribute("data-yes")) { v = card.v; act(function () { return runCmd(st, key, v); }, true); }
      });
      box.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); shut(); } else if (e.key === "Enter" && /^(INPUT|SELECT)$/.test(e.target.tagName) && e.target.type !== "checkbox") { e.preventDefault(); (box.querySelector("[data-ok]") || box.querySelector("[data-yes]")).click(); } });
      dialog.textContent = ""; dialog.appendChild(box); dialog.hidden = false;
      if (f.length) { form(); } else { sure({}, c.ask(st, {})); }
      var one = box.querySelector("input,select,textarea,button"); if (one) { one.focus({ preventScroll: true }); }
    }
    function askCard(need, then) {   // MsgBox with Yes and No, or InputBox
      var box = el("div", "acc-card"), i;
      box.setAttribute("role", "dialog"); box.setAttribute("aria-label", need.p);
      box.innerHTML = '<p class="acc-ask"><strong>Microsoft Access</strong></p><p class="acx-q">' + esc(need.p) + "</p>" + (need.k === "input" ? '<div class="wd-field"><input type="text" data-answer aria-label="' + esc(need.p) + '" autocomplete="off"></div>' : "") + '<p class="wd-savebox-buttons">' + (need.k === "input" ? '<button type="button" class="quiz-button" data-a="ok">OK</button><button type="button" class="quiz-button pdf-secondary" data-a="">Cancel</button>' : Array.isArray(need.k) ? need.k.map(function (x, n) { return '<button type="button" class="quiz-button' + (n ? " pdf-secondary" : "") + '" data-a="' + esc(x) + '">' + esc(x) + "</button>"; }).join("") : '<button type="button" class="quiz-button" data-a="Yes">Yes</button><button type="button" class="quiz-button pdf-secondary" data-a="No">No</button>') + "</p>";
      i = box.querySelector("input");
      box.addEventListener("click", function (e) { var b = e.target.closest ? e.target.closest("button") : null, a; if (!b) { return; } a = b.getAttribute("data-a"); a = a === "ok" ? i.value : a; shut(); then(a); });
      box.addEventListener("keydown", function (e) { if (e.key === "Enter" && e.target === i) { e.preventDefault(); box.querySelector("button").click(); } });
      card = { from: DOC.activeElement }; dialog.textContent = ""; dialog.appendChild(box); dialog.hidden = false;
      (i || box.querySelector("button")).focus({ preventScroll: true }); say(need.p);
    }
    function rb(label, icon, on, attrs) { return '<button type="button" class="wd-rb"' + (on ? ' aria-pressed="true"' : "") + attrs + ">" + A.icon(ICON[icon] || ICON.table) + "<span>" + esc(label) + "</span></button>"; }
    function draw() {
      use(base);
      var h = "", v = st.act ? VIEW[st.act.charAt(0)] || [] : [], obj = get(st, st.act), sh, y = area.querySelector(".acc-scroll"), top = y ? [y.scrollTop, y.scrollLeft] : null, f = DOC.activeElement, hold = f && root.contains(f) ? f.getAttribute("data-set") || f.getAttribute("data-do") : null, gridTop = panel.scrollTop;
      busy = true;
      if (st.act && !obj) { st.act = ""; }
      if (v.length > 1) { v.forEach(function (x) { if (!SPEC.views || SPEC.views.indexOf(x[0]) >= 0) { h += rb(x[1], { data: "sheet", design: "design", sql: "code", form: "form", layout: "design", preview: "report" }[x[0]] || "sheet", st.view === x[0] && !(st.cod && st.cod === st.act), ' data-do="[' + x[1] + ']"'); } }); }
      ORDER.forEach(function (k) { var c = CMD[k]; if (has(k) && (!c.on || c.on(st))) { h += rb(typeof c.say === "function" ? c.say(st) : c.label, c.icon, c.lit && c.lit(st), ' data-cmd="' + k + '" title="' + esc(c.tip || c.label) + '"'); } });
      h += rb("Undo", "undo", false, ' data-undo title="Undo the last change on this page"');
      ribbon.innerHTML = h;
      sideList.innerHTML = Object.keys(KIND).map(function (k) { var l = list(st, k).filter(function (x) { return !x.hid || st.nav.show; }); return l.length ? '<p class="acc-sidegroup">' + KIND[k] + "</p><ul>" + l.map(function (x) { return '<li><button type="button" class="acc-obj' + (st.act === k + ":" + x.n ? " is-act" : "") + (x.hid ? " is-hid" : "") + '" data-do="[Open ' + esc(x.n) + ']" title="' + esc(x.d || x.n) + '">' + A.icon(ICON[k]) + "<span>" + (x.link ? '<b class="acx-arrow" aria-label="linked">\u27a4' + (x.link === "excel" ? "X" : "") + "</b> " : "") + esc(x.n) + (x.hid ? " (hidden)" : "") + "</span></button></li>"; }).join("") + "</ul>" : ""; }).join("");
      tabs.innerHTML = st.tabs.map(function (id) { return '<span class="acc-tab' + (id === st.act ? " is-on" : "") + '"><button type="button" class="acc-tabname" data-tab="' + esc(id) + '">' + esc(id.slice(2)) + '</button><button type="button" class="acc-tabclose" data-do="[Close ' + esc(id.slice(2)) + ']" aria-label="Close ' + esc(id.slice(2)) + '">\u00d7</button></span>'; }).join("");
      tabs.hidden = !st.tabs.length;
      obj = get(st, st.act);
      area.innerHTML = (obj ? (Lab.draw[st.act.charAt(0)] || (st.act.charAt(0) === "Q" ? queryView : tableView))(st) : Lab.home && Lab.home(st) || '<p class="acc-none">Click an object in the list to open it.</p>') + (Lab.under ? Lab.under(st) : "");
      y = area.querySelector(".acc-scroll"); if (y && top) { y.scrollTop = top[0]; y.scrollLeft = top[1]; }
      sh = st.cod && st.cod === st.act ? [] : sheets(st);   // no Property Sheet next to the code of a form
      if (Lab.pickWho) { who = Lab.pickWho; Lab.pickWho = ""; }
      if (sh.length) {
        if (!sh.some(function (x) { return x.id === who; })) { who = (sh.filter(function (x) { return x.first; })[0] || sh[0]).id; }
        y = sh.filter(function (x) { return x.id === who; })[0];
        panel.innerHTML = '<p class="acc-propshead">' + (y.name || "Property Sheet") + '</p><label class="adz-set"><span>Selection</span><select data-pickwho>' + sh.map(function (x) { return "<option" + (x.id === who ? " selected" : "") + ">" + esc(x.id) + "</option>"; }).join("") + "</select></label>"
          + y.p.map(function (p) { var a = ' data-set="' + esc(who + ": " + p.k) + '"'; return p.t === "yes" ? '<label class="adz-set"><span>' + esc(p.k) + "</span><select" + a + "><option" + (p.v ? "" : " selected") + ">No</option><option" + (p.v ? " selected" : "") + ">Yes</option></select></label>" : p.t === "pick" ? '<label class="adz-set"><span>' + esc(p.k) + "</span><select" + a + ">" + p.o.map(function (x) { return '<option value="' + esc(x) + '"' + (same(x, p.v) ? " selected" : "") + ">" + esc(x || "(none)") + "</option>"; }).join("") + "</select></label>" : '<label class="adz-set' + (p.wide ? " is-wide" : "") + '"><span>' + esc(p.k) + "</span><input" + a + ' value="' + esc(p.v) + '" autocomplete="off" autocapitalize="off" spellcheck="false"></label>'; }).join("") + (y.note ? '<p class="acx-hint">' + esc(y.note) + "</p>" : "");
        panel.scrollTop = gridTop;
      }
      panel.hidden = !sh.length;
      Array.prototype.forEach.call(area.querySelectorAll("[data-who]"), function (x) { if (x.getAttribute("data-who") === who) { x.classList.add("is-sel"); x.setAttribute("aria-pressed", "true"); } });
      asks.innerHTML = (SPEC.ask || []).map(function (a) { return '<label class="adz-set"><span>' + esc(a[1]) + '</span><input data-set="Answer: ' + esc(a[0]) + '" value="' + esc(st.ans[a[0]] || "") + '" autocomplete="off"></label>'; }).join("");
      asks.hidden = !(SPEC.ask || []).length;
      foot.innerHTML = "<span>" + (st.cod && st.cod === st.act ? "Code" : obj ? esc((v.filter(function (x) { return x[0] === st.view; })[0] || ["", ""])[1]) : "Ready") + "</span><span>Your work on this page is saved by itself. In Access, press Ctrl + S.</span>";
      side.hidden = !!(st.K && st.K.on["Display Navigation Pane"] === false); title.firstChild.textContent = st.K ? st.K.on["Application Title"] || st.K.me : (base.file || "database") + ".accdb"; app.classList.toggle("is-shut", shutPane); sideHead.setAttribute("aria-expanded", String(!shutPane));
      if (hold) { y = Array.prototype.filter.call(root.querySelectorAll("[data-set],[data-do]"), function (x) { return (x.getAttribute("data-set") || x.getAttribute("data-do")) === hold; })[0]; if (y && !card) { y.focus({ preventScroll: true }); } }
      dirty = null; busy = false;
      if (Lab.drawn) { Lab.drawn(st, area); }
    }
    function line(l) { return act(function () { return doLine(st, l); }); }
    function setFrom(e) { var s = e.getAttribute("data-set"), i = s.indexOf(": "), v = e.type === "checkbox" ? e.checked : e.value; dirty = null; return act(function () { return setOne(st, s.slice(0, i), s.slice(i + 2), v); }); }
    app.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("button") : null, x;
      if (!b || dialog.contains(b)) { return; }
      if (b === sideHead) { shutPane = !shutPane; draw(); return; }
      if (dirty && dirty.isConnected && b !== dirty) { x = dirty; if (!flush()) { return; } }
      if (b.hasAttribute("data-undo")) { if (!back.length) { say("There is nothing to undo."); return; } st = JSON.parse(back.pop()); no(""); draw(); tell(); say("The last change is undone."); return; }
      if (b.hasAttribute("data-cmd")) { openCard(b.getAttribute("data-cmd"), b); return; }
      if (b.hasAttribute("data-do")) { x = b.getAttribute("data-do"); if (line(x) && small && /^\[Open /.test(x)) { shutPane = true; draw(); } return; }
      if (b.hasAttribute("data-tab")) { x = b.getAttribute("data-tab"); act(function () { open(st, x); return x.slice(2) + "."; }); return; }
      if (b.hasAttribute("data-who")) { who = b.getAttribute("data-who"); draw(); say(who + " is selected. Change it under the list."); }
    });
    root.addEventListener("change", function (e) {
      var t = e.target;
      if (busy || dialog.contains(t)) { return; }
      if (t.hasAttribute("data-pickwho")) { who = t.value; draw(); return; }
      if (t.hasAttribute("data-set")) { setFrom(t); }
      if (t.hasAttribute("data-text")) { flush(); }
    });
    root.addEventListener("input", function (e) { if (e.target.hasAttribute("data-text") || e.target.hasAttribute("data-set")) { dirty = e.target; } });
    app.addEventListener("contextmenu", function (e) { var b = e.target.closest ? e.target.closest(".acc-obj") : null; if (b && has("hide")) { e.preventDefault(); st.pick = b.getAttribute("data-do").slice(6, -1); openCard("hide", b); delete st.pick; } });
    root.addEventListener("keydown", function (e) {
      var t = e.target;
      if (e.key === "Enter" && t.hasAttribute("data-set") && t.tagName === "INPUT" && t.type !== "checkbox") { e.preventDefault(); if (t === dirty) { setFrom(t); } }
      else if (e.key === "Escape" && t.hasAttribute("data-set") && dirty === t) { dirty = null; draw(); say("Your typing is gone."); }
      else if ((e.ctrlKey || e.metaKey) && low(e.key) === "h" && has("replace") && cur(st, "T")) { e.preventDefault(); openCard("replace", t); }
    });
    function flush() {   // what was typed goes into the database: before a click on a button, and before Submit
      var d = dirty, k;
      if (!d || !d.isConnected) { dirty = null; return true; }
      if (d.hasAttribute("data-text")) { k = d.getAttribute("data-text"); dirty = null; use(base); var was = JSON.stringify(st), r = setText(st, { text: k, v: d.value }); if (r && r.bad) { no(r.bad); return false; } if (JSON.stringify(st) !== was) { back.push(was); tell(); } return true; }
      return setFrom(d);
    }
    function resize() { var s = app.clientWidth > 0 && app.clientWidth < 600; if (!app.clientWidth || s === small) { return; } small = s; app.classList.toggle("is-small", s); shutPane = s && !!st.act; draw(); }
    function setAll(code) { var e = load(code, base); st = e || start(base); back = []; card = null; dialog.hidden = true; no(""); draw(); return !!e; }
    mount.appendChild(root);
    setAll(o.edits || "");
    resize();
    if (window.ResizeObserver) { new ResizeObserver(resize).observe(app); } else { window.addEventListener("resize", resize); }
    return { root: root, tools: tools, say: say, back: function () { }, state: function () { return st; }, finish: flush, edits: function () { return write(st, base); }, setEdits: setAll,
      apply: function (s) { st = solve([].concat(s).join("\n"), base); back = []; card = null; dialog.hidden = true; no(""); draw(); }, focus: function () { area.scrollIntoView({ block: "nearest" }); sideHead.focus({ preventScroll: true }); } };
  }

  var Lab = { link: function (kit) { A = kit; }, start: function (base) { use(base); return start(base); }, write: write, load: load, solve: solve, check: function (c, st, base) { if (base) { use(base); } return check(c, st); }, build: build,
    act: null, fire: null, events: null, fns: null, before: null, after: null, text: null, home: null, under: null, drawn: null, pickWho: "", lastPlace: "", lastSaid: "", code: null, 
    /* for the other files of this course */
    S: S, cmd: cmd, CMD: CMD, VIEW: VIEW, SHEET: SHEET, READ: READ, DOER: DOER, SETTER: SETTER, setText: setText, ask: ask, answers: [], asking: false, CHECK: CHECK, ICON: ICON, KIND: KIND, make: {}, draw: {}, spec: function () { return SPEC; }, on: onView, get: get, tab: tab, fld: fld, cur: cur, did: did, open: open, close: close, idOf: idOf, free: free, rename: rename, gone: gone, db: db, put: put, del: del, bad: bad, same: same, low: low, esc: esc, copy: copy, s1: s1, names: names, sheetHtml: sheetHtml, resultHtml: resultHtml, tableView: tableView, doLine: doLine, setOne: setOne, TYPES: TYPES, table: table, words: words, list: list, seen: seen, has: has };
  if (!node) { window.AccessLab = Lab; } else { module.exports = Lab; }
}());
if (typeof window === "undefined") { ["layout", "query", "macro", "vba", "share"].forEach(function (n) { if (require("fs").existsSync(__dirname + "/access-" + n + ".js")) { require("./access-" + n + ".js"); } }); }   // Node (the tests) loads the other files of this course here
