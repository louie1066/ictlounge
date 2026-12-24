/* Access Basic course (access-course/ pages, built by generate.py from content/access-course).
   A database to work in that behaves like Microsoft Access, used by the lesson player in js/py-course.js (window.AccessCourse).
   Load order: this file, js/py-course.js.

   How it works: the database is data (tables with fields and records). Keys and buttons change the data and the window is drawn again.
   Checks read the data, never the HTML. Each cell of a datasheet is a real text box (or tick box), so typing, phone keyboards and screen
   readers work as they do in any form. Text boxes are never drawn again while someone types.

   Parts of this file:
   1. Values: the data types, reading what was typed, showing a value
   2. The database as data: starting state, saved work
   3. Checks for Submit: records, record, unchanged, complete, current, open, saved, object_saved, enabled
   4. Solutions as text
   5. The window: ribbon, Navigation Pane, tabs, datasheet, record buttons, status bar, boxes that ask something
   6. Task editor (Submit, Full screen, Reset, Undo reset) and examples on the page ([data-acc-base])

   Content format (content/access-course/section-N.json), for a code step or an example:
     "base": {
       "file": "willow-lane",                 the file name in the title bar (.accdb is added)
       "tables": [{"name": "Animals", "fields": [["AnimalID", "auto"], ["AnimalName", "text"], ["Age", "number"], ["Adopted", "yesno"]],
                   "rows": [[1, "Biscuit", 4, false]]}]
     }
   Field types: text, long, number, money, date ("2026-03-05"), yesno (true or false) and auto. null is an empty field.
   More options in a table: "key": "AnimalID" (the primary key; left out, it is the auto field), "lock": true (nothing can be changed) or ["Species"]
   (these fields), "next": 12 (the next AutoNumber), "unsaved": true (a new table that has no name yet, such as Table1).
   More options in "base":
     "open": "Animals"        the object that is open at the start, or a list ("" for none). Left out: the first table
     "at": 3                  the current record at the start
     "tools": []              leaves out New and Delete. "tools": ["new"] or ["delete"] keeps one of them. Left out: both
     "save": {"folders": ["Documents", "Rescue"], "folder": "Documents"}   gives the button Save Database As
     "bar": true              the yellow message bar with Enable Content
     "queries": [{"name": "Dogs", "of": "Animals", "fields": ["AnimalName", "Age"], "where": {"Species": "Dog"}}]
     "forms": [{"name": "Animal form", "of": "Animals"}]
     "reports": [{"name": "Animal list", "of": "Animals", "title": "All our animals", "fields": ["AnimalName", "Species"]}]   these three can be opened and read, not changed
   A task's "solution" is a list of steps, done in order:
     "[Open Animals]", "[Close Animals]", "[Go to record 3]", "Record 3: Age = 5, Adopted = Yes", "New record: AnimalName = Poppy, Age = 2", "Delete record 4",
     "[Save Table1 as Visits]", "[Save the database as willow-lane in Rescue]", "[Enable Content]". A name in brackets can follow a record number: "Record 3 (Biscuit): Age = 5".
     Steps with records work on the table that is open. */
(function () {
  "use strict";

  var DOC = typeof document !== "undefined" ? document : null;

  /* ---------- 1. Values ---------- */

  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function tidy(s) { return String(s == null ? "" : s).replace(/[\u00a0\s]+/g, " ").trim(); }
  function same(a, b) { return tidy(a).toLowerCase() === tidy(b).toLowerCase(); }

  // What was typed -> {v: the value (null for an empty field)} or {bad: what to tell the learner}
  function readValue(type, raw, field) {
    var s = tidy(raw), m, n;
    if (type === "yesno") { return { v: raw === true || /^(yes|true|on)$/i.test(s) }; }
    if (s === "") { return { v: null }; }
    if (type === "number" || type === "money" || type === "auto") {
      m = s.replace(type === "money" ? /^[$\u00a3\u20ac]\s*/ : /^$/, "").replace(/,(?=\d{3}\b)/g, "");
      if (!/^-?(\d+\.?\d*|\.\d+)$/.test(m)) { return { bad: field + " holds numbers. \u201c" + s + "\u201d is not a number, so type it in digits, or press Esc." }; }
      return { v: Number(m) };
    }
    if (type === "date") {
      m = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(s);
      if (m) { m = [0, m[3], MONTHS[m[2] - 1] || "", m[1]]; } else { m = /^(\d{1,2})[\s\-\/.]+([a-z]{3})[a-z]*[\s\-\/.,]+(\d{4}|\d{2})$/i.exec(s); }
      n = m ? MONTHS.map(function (x) { return x.toLowerCase(); }).indexOf(m[2].toLowerCase()) : -1;
      if (n >= 0) {
        var y = +m[3] < 100 ? 2000 + +m[3] : +m[3], d = new Date(Date.UTC(y, n, +m[1]));
        if (d.getUTCDate() === +m[1] && d.getUTCMonth() === n) { return { v: d.toISOString().slice(0, 10) }; }
      }
      return { bad: field + " holds dates. Type a date like 5-Mar-2026, or press Esc." };
    }
    return s.length > 255 && type === "text" ? { bad: "A Short Text field holds up to 255 characters." } : { v: s };
  }
  function showValue(type, v) {
    if (type === "yesno") { return v ? "Yes" : "No"; }
    if (v === null || v === undefined) { return ""; }
    if (type === "money") { return (v < 0 ? "-$" : "$") + Math.abs(v).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
    if (type === "date") { return +v.slice(8) + "-" + MONTHS[+v.slice(5, 7) - 1] + "-" + v.slice(0, 4); }
    return String(v);
  }

  /* ---------- 2. The database as data ---------- */

  // A table: {name, fields: [{n, t}], key, rows: [{k: a number that never changes, from: its place at the start (-1: new), v: [values]}], next, unsaved, lock}
  function readTable(x) {
    var fields = x.fields.map(function (f) { return { n: f[0], t: f[1] || "text" }; }), k = 0;
    var auto = fields.map(function (f) { return f.t; }).indexOf("auto");
    var rows = (x.rows || []).map(function (r, i) { return { k: ++k, from: i, v: fields.map(function (f, j) { return r[j] === undefined ? (f.t === "yesno" ? false : null) : r[j]; }) }; });
    return { name: x.name, first: x.name, fields: fields, key: x.key || (auto >= 0 ? fields[auto].n : ""), rows: rows, count: k, lock: x.lock || false, unsaved: !!x.unsaved,
      next: x.next || rows.reduce(function (m, r) { return auto >= 0 ? Math.max(m, r.v[auto] + 1) : m; }, 1) };
  }
  function startState(base) {
    var tabs = ((base && base.tables) || []).map(readTable), open = !base || base.open === undefined ? [tabs[0] && tabs[0].name] : [].concat(base.open || []);
    var st = { tabs: tabs, open: open.filter(Boolean), act: open[0] || "", cur: {}, on: !(base && base.bar), file: { name: (base && base.file) || "Database1", folder: (base && base.save && base.save.folder) || (base && base.save && base.save.folders || [])[0] || "", again: false } };
    if (st.act && base && base.at) { st.cur[st.act] = base.at - 1; }
    return st;
  }
  function tableOf(st, name) { return st.tabs.filter(function (t) { return same(t.name, name); })[0] || null; }
  function fieldAt(t, name) { for (var i = 0; i < t.fields.length; i++) { if (same(t.fields[i].n, name)) { return i; } } return -1; }
  function emptyRow(t) { return t.fields.map(function (f) { return f.t === "yesno" ? false : null; }); }
  function locked(t, f) { return t.lock === true || t.fields[f].t === "auto" || Array.isArray(t.lock) && t.lock.indexOf(t.fields[f].n) >= 0; }
  function newRecord(t) {   // the next AutoNumber is used up at once, as in Access
    var v = emptyRow(t), a = t.fields.map(function (f) { return f.t; }).indexOf("auto");
    if (a >= 0) { v[a] = t.next++; }
    return { k: ++t.count, from: -1, v: v };
  }
  function keyProblem(t, row) {   // a primary key that is empty or there already
    var f = t.key ? fieldAt(t, t.key) : -1;
    if (f < 0 || t.fields[f].t === "auto") { return ""; }
    if (row.v[f] === null) { return t.key + " is the primary key, so it cannot be empty."; }
    return t.rows.some(function (r) { return r !== row && same(r.v[f], row.v[f]); }) ? "Another record has the same " + t.key + ". Each one must be different." : "";
  }

  function stamp(base) { var s = JSON.stringify([(base && base.tables) || [], (base && base.file) || ""]), h = 7; for (var i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) >>> 0; } return h.toString(36); }
  function pack(st, base) {
    return JSON.stringify({ b: stamp(base), t: st.tabs.map(function (t) { return { n: t.name, u: t.unsaved ? 1 : 0, x: t.next, r: t.rows.map(function (r) { return [r.from].concat(r.v); }) }; }), o: st.open, a: st.act, c: st.cur, e: st.on ? 1 : 0, f: st.file });
  }
  function writeEdits(st, base) { var s = pack(st, base); return s === pack(startState(base), base) ? "" : s; }
  function readEdits(code, base) {   // saved work -> a state, or null when there is none (or when the task has changed since)
    var e, st = startState(base);
    try { e = code ? JSON.parse(code) : null; } catch (x) { return null; }
    if (!e || e.b !== stamp(base) || !Array.isArray(e.t) || e.t.length !== st.tabs.length) { return null; }
    st.tabs.forEach(function (t, i) {
      var x = e.t[i];
      t.name = x.n; t.unsaved = !!x.u; t.next = x.x; t.count = 0;
      t.rows = x.r.map(function (r) { return { k: ++t.count, from: r[0], v: r.slice(1) }; });
    });
    st.open = e.o || []; st.act = e.a || ""; st.cur = e.c || {}; st.on = !!e.e; st.file = e.f || st.file;
    return st;
  }

  /* ---------- 3. Checks for Submit ---------- */

  // find: {field: value}. A value can be a list of values that are all right. Capital letters and extra spaces do not matter
  function fits(t, v, find) {
    return Object.keys(find || {}).every(function (n) {
      var f = fieldAt(t, n);
      return f >= 0 && [].concat(find[n]).some(function (w) { return equal(t.fields[f].t, v[f], w); });
    });
  }
  function equal(type, got, want) {
    if (type === "yesno") { return !!got === (want === true || same(want, "yes")); }
    if (want === null || want === "") { return got === null; }
    return type === "text" || type === "long" ? same(got, want) : got !== null && got === readValue(type, want, "").v;
  }
  /* The checks. {got} in "fail" is what is there now.
     records: how many records ("is", "min", "max"), of those that fit "find" if it is given
     record: the record that fits "find" has the values in "is"
     unchanged: the starting records are as they were, apart from those that fit one of "except"
     complete: no field of "fields" (left out: all) is empty in any record
     current: record "n" (or the one that fits "find") is the current record of "table"
     open: the object "name" is the one you see
     saved: the database file has the name "name" (or one of a list) and is in "folder"
     object_saved: the new table was saved with the name "name"
     enabled: Enable Content was clicked ("not": true for not clicked) */
  function runCheck(c, st, base) {
    var t = c.table ? tableOf(st, c.table) : st.tabs[0], start = startState(base), got = "", ok = false, rows;
    if (/^(records|record|unchanged|complete|current)$/.test(c.type) && !t) { return [false, "not there"]; }
    if (c.type === "records") {
      rows = t.rows.filter(function (r) { return fits(t, r.v, c.find); });
      got = rows.length;
      ok = (c.is === undefined || got === c.is) && (c.min === undefined || got >= c.min) && (c.max === undefined || got <= c.max);
    } else if (c.type === "record") {
      rows = t.rows.filter(function (r) { return fits(t, r.v, c.find); });
      ok = rows.some(function (r) { return fits(t, r.v, c.is); });
      if (!ok && rows.length) {
        var bad = Object.keys(c.is).filter(function (n) { var one = {}; one[n] = c.is[n]; return !fits(t, rows[0].v, one); })[0], f = fieldAt(t, bad);
        got = f < 0 ? "not there" : showValue(t.fields[f].t, rows[0].v[f]) || "empty";
      } else if (!ok) { got = "not in the table"; }
    } else if (c.type === "unchanged") {
      var was = start.tabs[st.tabs.indexOf(t)];
      rows = was.rows.filter(function (r) {
        if ((c.except || []).some(function (x) { return fits(was, r.v, x); })) { return false; }
        var now = t.rows.filter(function (x) { return x.from === r.from; })[0];
        return !now || JSON.stringify(now.v) !== JSON.stringify(r.v);
      });
      ok = !rows.length;
      if (!ok) { got = nameOf(was, rows[0]); }
    } else if (c.type === "complete") {
      ok = true;
      t.rows.forEach(function (r, i) {
        t.fields.forEach(function (f, j) { if (ok && r.v[j] === null && (!c.fields || c.fields.indexOf(f.n) >= 0)) { ok = false; got = "Record " + (i + 1) + " has no " + f.n; } });
      });
    } else if (c.type === "current") {
      var at = curOf(st, t);
      ok = same(st.act, t.name) && (c.n ? at === c.n - 1 : !!t.rows[at] && fits(t, t.rows[at].v, c.find));
      got = !same(st.act, t.name) ? "not open" : at >= t.rows.length ? "the new record row" : "record " + (at + 1);
    } else if (c.type === "open") {
      ok = same(st.act, c.name);
      got = st.act || "nothing";
    } else if (c.type === "saved") {
      var folderOk = !c.folder || same(st.file.folder, c.folder);
      ok = folderOk && [].concat(c.name).some(function (n) { return same(n, st.file.name); });
      got = st.file.name + ".accdb in " + (st.file.folder || "Documents");
    } else if (c.type === "object_saved") {
      ok = st.tabs.some(function (x, i) { return start.tabs[i].unsaved && !x.unsaved && [].concat(c.name).some(function (n) { return same(n, x.name); }); });
      var u = st.tabs.filter(function (x, i) { return start.tabs[i].unsaved; })[0];
      got = !u ? "not there" : u.unsaved ? "not saved yet" : "called " + u.name;
    } else if (c.type === "enabled") { ok = st.on !== !!c.not; got = st.on ? "on" : "off"; }
    return [ok, got];
  }
  function runChecks(checks, st, base) {
    return checks.map(function (c) { var r = runCheck(c, st, base); return { ok: r[0], message: r[0] ? "" : String(c.fail || "This is not right yet.").replace(/\{got\}/g, r[1]) }; });
  }
  function nameOf(t, r) {   // how to name a record in a message: its first text field, or its number
    for (var i = 0; i < t.fields.length; i++) { if (t.fields[i].t === "text" && r.v[i]) { return r.v[i]; } }
    return "record " + (r.from + 1);
  }
  function curOf(st, t) { return Math.max(0, Math.min(st.cur[t.name] || 0, t.rows.length)); }

  /* ---------- 4. Solutions as text ---------- */

  function parseSolution(text, base) {   // does every step on a fresh copy of the starting database
    var st = startState(base);
    String(text).split("\n").forEach(function (line) {
      var l = line.trim(), m, t = tableOf(st, st.act);
      function put(row, list) { list.split(/,\s+(?=[A-Za-z]\w*\s*=)/).forEach(function (x) { var i = x.indexOf("="), f = fieldAt(t, x.slice(0, i)); if (f < 0) { throw new Error("no field: " + x); } row.v[f] = readValue(t.fields[f].t, x.slice(i + 1), "").v; }); }
      if (!l) { return; }
      if ((m = /^\[Open (.+)\]$/.exec(l))) { openIn(st, m[1]); }
      else if ((m = /^\[Close (.+)\]$/.exec(l))) { closeIn(st, m[1]); }
      else if ((m = /^\[Go to record (\d+)(?: \(.+\))?\]$/.exec(l)) && t) { st.cur[t.name] = m[1] - 1; }
      else if ((m = /^Record (\d+)(?: \(.+?\))?: (.+)$/.exec(l)) && t && t.rows[m[1] - 1]) { put(t.rows[m[1] - 1], m[2]); st.cur[t.name] = m[1] - 1; }
      else if ((m = /^New record: (.+)$/.exec(l)) && t) { var r = newRecord(t); put(r, m[1]); t.rows.push(r); st.cur[t.name] = t.rows.length - 1; }
      else if ((m = /^Delete record (\d+)(?: \(.+\))?$/.exec(l)) && t && t.rows[m[1] - 1]) { t.rows.splice(m[1] - 1, 1); st.cur[t.name] = Math.min(m[1] - 1, t.rows.length); }
      else if ((m = /^\[Save the database as (.+) in (.+)\]$/.exec(l))) { st.file = { name: m[1], folder: m[2], again: true }; }
      else if ((m = /^\[Save (.+) as (.+)\]$/.exec(l)) && tableOf(st, m[1])) { renameIn(st, tableOf(st, m[1]), m[2]); }
      else if (l === "[Enable Content]") { st.on = true; }
      else { throw new Error("cannot read this solution line: " + l); }
    });
    return st;
  }
  function openIn(st, name) { if (!st.open.some(function (x) { return same(x, name); })) { st.open.push(name); } st.act = st.open.filter(function (x) { return same(x, name); })[0]; }
  function closeIn(st, name) { var i = st.open.indexOf(name); if (i >= 0) { st.open.splice(i, 1); if (st.act === name) { st.act = st.open[Math.max(0, i - 1)] || ""; } } }
  function renameIn(st, t, name) {
    st.open = st.open.map(function (x) { return x === t.name ? name : x; });
    if (st.act === t.name) { st.act = name; }
    if (t.name in st.cur) { st.cur[name] = st.cur[t.name]; if (name !== t.name) { delete st.cur[t.name]; } }
    t.name = name;
    t.unsaved = false;
  }
  function badName(n, isFile) {
    if (!n) { return "Type a name first."; }
    if (isFile && /[\\\/:*?"<>|]/.test(n)) { return "A file name cannot have any of these: \\ / : * ? \" < > |"; }
    return !isFile && /[.!`\[\]]/.test(n) ? "A table name cannot have any of these: . ! ` [ ]" : "";
  }

  /* ---------- 5. The window ---------- */

  function escHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function elx(tag, cls, text) { var e = DOC.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined && text !== null) { e.textContent = text; } return e; }
  function button(cls, text, fn) { var b = elx("button", cls, text); b.type = "button"; b.addEventListener("click", fn); return b; }
  function icon(d) { return '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="' + d + '"/></svg>'; }
  var ICON = {
    undo: "M9 7L4 12l5 5M4 12h10a6 6 0 0 1 6 6", add: "M3 5h18v14H3zM3 10h18M12 12.5v4M10 14.5h4", del: "M3 5h18v14H3zM3 10h18M9.5 12.5l5 4M14.5 12.5l-5 4",
    save: "M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6", saveas: "M12 3c4 0 7 1 7 2.6S16 8.2 12 8.2 5 7.2 5 5.6 8 3 12 3zM5 5.6v12C5 19.6 8 21 12 21s7-1.4 7-3.400v-12M5 11.600c0 1.6 3 2.6 7 2.600s7-1 7-2.6",
    table: "M3 5h18v14H3zM3 10h18M3 14.500h18M9.5 5v14", query: "M3 5h12v6M3 9h12M8 5v11h2M3 5v11h5M16 12a3.5 3.5 0 1 0 .1 0M18.6 18l2.4 3",
    form: "M4 4h16v16H4zM7 8.500h3M12 7h5v3h-5zM7 14.500h3M12 13h5v3h-5z", report: "M6 3h9l4 4v14H6zM15 3v4h4M9 11h7M9 14.500h7M9 18h4", pencil: "M5 19l1-4L16.5 4.500l3 3L9 18z"
  };
  var KINDS = [["tables", "Tables", "table"], ["queries", "Queries", "query"], ["forms", "Forms", "form"], ["reports", "Reports", "report"]];

  /* Builds one database window in mount. o: { base, edits (saved work), task, onChange(code), noHelp }. */
  function buildBase(mount, o) {
    var base = o.base || {}, st = null, edit = null, hold = null, moved = false, last = null, picked = "";
    // edit: the record that is being changed: {t, row, was (its values before, null for a new record)}. hold: a cell whose value Access cannot store
    // moved: the cursor came to the cell with the keys, so its whole value is selected. last: the last saved change, for Undo
    function has(tool) { return !base.tools || base.tools.indexOf(tool) >= 0; }
    var others = [].concat((base.queries || []).map(function (x) { return ["query", x]; }), (base.forms || []).map(function (x) { return ["form", x]; }), (base.reports || []).map(function (x) { return ["report", x]; }));
    function otherOf(name) { return others.filter(function (x) { return same(x[1].name, name); })[0] || null; }

    var root = elx("div", "acc"), app = elx("div", "wd-app acc-app"), titleBar = elx("div", "wd-title"), fileEl = elx("span", "wd-file"), folderEl = elx("span", "wd-savestate");
    app.setAttribute("role", "group");
    app.setAttribute("aria-label", "Access window");
    titleBar.appendChild(fileEl);
    titleBar.appendChild(folderEl);
    var ribbon = elx("div", "wd-ribbon"), btn = {};
    ribbon.setAttribute("role", "group");
    ribbon.setAttribute("aria-label", "Ribbon");
    function ribbonButton(name, label, tip, fn) {
      var b = button("wd-rb acc-rb-" + name, null, fn);
      b.innerHTML = icon(ICON[name]) + "<span>" + escHtml(label) + "</span>";
      b.title = tip;
      ribbon.appendChild(b);
      btn[name] = b;
    }
    ribbonButton("undo", "Undo", "Undo the last change (Esc)", function () { undo(true); });
    if (has("new")) { ribbonButton("add", "New", "Go to the new record row (Ctrl + +)", toNew); }
    if (has("delete")) { ribbonButton("del", "Delete", "Delete the current record (Ctrl + -)", askDelete); }
    ribbonButton("save", "Save", "Save (Ctrl + S)", doSave);
    if (base.save) { ribbonButton("saveas", "Save Database As", "Save the whole database with a new name", saveFile); }
    var msgBar = elx("div", "acc-msgbar"), work = elx("div", "acc-work"), side = elx("div", "acc-side"), main = elx("div", "acc-main");
    var sideHead = button("acc-sidehead", null, togglePane), sideList = elx("div", "acc-sidelist");
    sideHead.innerHTML = '<span class="acc-sidename">All Access Objects</span><span class="acc-shutter" aria-hidden="true"></span>';
    sideHead.title = "Show or hide the Navigation Pane (F11)";
    side.appendChild(sideHead);
    side.appendChild(sideList);
    var tabs = elx("div", "acc-tabs"), sheet = elx("div", "acc-sheet"), scroll = elx("div", "acc-scroll"), recBar = elx("div", "acc-recbar"), dialog = elx("div", "acc-dialog");
    tabs.setAttribute("role", "group");
    tabs.setAttribute("aria-label", "Open objects");
    recBar.setAttribute("role", "group");
    recBar.setAttribute("aria-label", "Record buttons");
    dialog.hidden = true;
    sheet.appendChild(scroll);
    [tabs, sheet, recBar].forEach(function (x) { main.appendChild(x); });
    [side, main, dialog].forEach(function (x) { work.appendChild(x); });
    var bar = elx("div", "wd-statusbar"), viewEl = elx("span"), stateEl = elx("span", "acc-state");
    bar.appendChild(viewEl);
    bar.appendChild(stateEl);
    [titleBar, ribbon, msgBar, work, bar].forEach(function (x) { app.appendChild(x); });
    root.appendChild(app);
    if (!o.noHelp) { root.appendChild(elx("p", "wd-keynote acc-keynote", "Keys: Tab next field, Shift + Tab field before, Esc undo, F6 leave the table.")); }
    var status = elx("p", "pc-status wd-status"), tools = elx("div", "pc-toolbar wd-tools");
    status.setAttribute("role", "status");
    root.appendChild(tools);
    root.appendChild(status);
    mount.appendChild(root);
    function say(t, bad) { status.textContent = t || ""; status.classList.toggle("ce-bad", !!bad); }
    function tell() { if (o.onChange) { o.onChange(writeEdits(st, base)); } }

    // --- The record buttons at the bottom of a table
    var recBox = elx("input", "acc-recbox"), recOf = elx("span", "acc-recof"), rec = {};
    recBox.type = "text";
    recBox.inputMode = "numeric";
    recBox.autocomplete = "off";
    recBox.setAttribute("aria-label", "Current record");
    function recButton(name, d, label, fn) { var b = button("acc-rec acc-rec-" + name, null, fn); b.innerHTML = icon(d); b.setAttribute("aria-label", label); b.title = label; rec[name] = b; return b; }
    [elx("span", "acc-recname", "Record:"), recButton("first", "M7 5v14M18 5v14l-9-7z", "First record", function () { goTo(0); }), recButton("prev", "M16.5 5v14l-9-7z", "Previous record", function () { goTo(at() - 1); }), recBox, recOf,
      recButton("next", "M7.5 5v14l9-7z", "Next record", function () { goTo(at() + 1); }), recButton("last", "M17 5v14M6 5v14l9-7z", "Last record", function () { goTo(tab().rows.length - 1); }),
      recButton("new", "M3.5 6v12l8-6zM18 7v10M13.7 9.500l8.6 5M22.3 9.500l-8.6 5", "New (blank) record", toNew)].forEach(function (x) { recBar.appendChild(x); });
    recBox.addEventListener("focus", function () { recBox.select(); });
    recBox.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); var n = parseInt(recBox.value, 10); if (n >= 1 && n <= tab().rows.length) { goTo(n - 1, true); } else { marks(); recBox.select(); say("Type a record number from 1 to " + tab().rows.length + ".", true); } }
      else if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); marks(); recBox.select(); }
    });
    recBox.addEventListener("blur", function () { if (tab()) { marks(); } });

    // --- Where we are
    function tab() { return tableOf(st, st.act); }
    function at() { return curOf(st, tab()); }
    function rowOf(t, k) { return t.rows.filter(function (r) { return r.k === k; })[0] || null; }
    function trOf(k) { return scroll.querySelector('tr[data-k="' + k + '"]'); }
    function cellIn(tr, f) { return tr ? tr.querySelector('[data-f="' + f + '"]') : null; }
    function cellAt(i, f) { var t = tab(); return cellIn(trOf(i >= t.rows.length ? 0 : t.rows[i].k), f); }
    function field() { var a = DOC.activeElement; return a && scroll.contains(a) && a.hasAttribute("data-f") ? +a.getAttribute("data-f") : -1; }
    function focusCell(c, keys) {   // keys: came with the keyboard or a button, so the whole value is selected
      if (!c) { return; }
      moved = !!keys;
      c.focus({ preventScroll: true });
      if (keys && c.type === "text") { c.select(); }
      show(c);
    }
    function show(c) {   // scrolls the table (and the page when needed) so that the cell is not under the fields that stay in place
      var s = scroll.getBoundingClientRect(), r = c.closest("td").getBoundingClientRect(), pin = scroll.querySelector("th.is-pin"), left = pin ? pin.getBoundingClientRect().right : s.left;
      if (!c.closest(".is-pin")) { if (r.left < left) { scroll.scrollLeft -= left - r.left + 4; } else if (r.right > s.right) { scroll.scrollLeft += Math.min(r.right - s.right + 4, r.left - left - 2); } }
      var head = scroll.querySelector("thead").getBoundingClientRect();
      if (r.top < head.bottom) { scroll.scrollTop -= head.bottom - r.top; } else if (r.bottom > s.top + scroll.clientHeight) { scroll.scrollTop += r.bottom - s.top - scroll.clientHeight + 2; }
      if (r.top < 0 || r.bottom > (window.visualViewport ? window.visualViewport.height : window.innerHeight)) { c.closest("tr").scrollIntoView({ block: "nearest" }); }
    }

    // --- Changing a record. Nothing is stored in the table until the cell (its type) and then the record are fine
    function begin(c) {   // the first change in a record: the pencil shows
      var t = tab(), tr = c.closest("tr"), row = rowOf(t, +tr.getAttribute("data-k"));
      if (edit && edit.row === row) { return; }
      if (row) { edit = { t: t, row: row, was: row.v.slice() }; }
      else {   // typing in the new record row makes a record, and a fresh empty row comes under it
        row = newRecord(t);
        t.rows.push(row);
        edit = { t: t, row: row, was: null };
        tr.setAttribute("data-k", row.k);
        tr.classList.remove("is-new");
        t.fields.forEach(function (f, i) { var x = cellIn(tr, i); if (f.t === "auto") { x.value = showValue("auto", row.v[i]); } name(x, t, i, t.rows.length); });
        tr.parentNode.appendChild(drawRow(t, null, t.rows.length));
      }
      marks();
    }
    function raw(c) { return c.type === "checkbox" ? c.checked : c.value; }
    function changedCell(c) { var t = tab(), row = rowOf(t, +c.closest("tr").getAttribute("data-k")), f = +c.getAttribute("data-f"); return c.type === "text" && c.value !== (row ? showValue(t.fields[f].t, row.v[f]) : t.fields[f].t === "auto" ? "(New)" : ""); }
    function leave(c) {   // the cursor goes to another field: is the value one that this field can hold?
      var t = tab(), row = rowOf(t, +c.closest("tr").getAttribute("data-k")), f = +c.getAttribute("data-f");
      if (!row || !edit || edit.row !== row || c.readOnly) { return true; }
      var r = readValue(t.fields[f].t, raw(c), t.fields[f].n);
      if (r.bad) { hold = c; c.setAttribute("aria-invalid", "true"); say(r.bad, true); return false; }
      row.v[f] = r.v;
      if (c.type === "text") { c.value = showValue(t.fields[f].t, r.v); }
      free();
      return true;
    }
    function free() { if (hold) { hold.removeAttribute("aria-invalid"); hold = null; } }
    function openCell() { return edit ? Array.prototype.filter.call(trOf(edit.row.k).querySelectorAll("[data-f]"), changedCell)[0] || null : null; }
    function commit(quiet) {   // saves the record that is being changed. false: something is wrong, and the record stays open
      if (!edit) { return true; }
      var c = openCell(), t = edit.t, row = edit.row, bad;
      if (c && !leave(c)) { return false; }
      bad = keyProblem(t, row);
      if (bad) { say(bad, true); hold = cellIn(trOf(row.k), fieldAt(t, t.key)); hold.setAttribute("aria-invalid", "true"); return false; }
      if (edit.was && JSON.stringify(edit.was) === JSON.stringify(row.v)) { edit = null; marks(); return true; }
      last = { t: t, k: row.k, was: edit.was };
      edit = null;
      marks();
      tell();
      if (!quiet) { say("Record " + (t.rows.indexOf(row) + 1) + " is saved."); }
      return true;
    }
    function back() { focusCell(hold); }   // to the cell that needs a different value
    function undo(all) {   // Esc: first the field, then the record. The button can also take back the last saved change, as Undo does in Access
      var c = DOC.activeElement, t, row, i;
      c = hold || (edit && scroll.contains(c) && c.hasAttribute("data-f") && changedCell(c) ? c : openCell());
      if (c && edit) {
        i = +c.getAttribute("data-f");
        c.value = showValue(edit.t.fields[i].t, edit.row.v[i]);
        free();
        if (edit.was && JSON.stringify(edit.was) === JSON.stringify(edit.row.v)) { edit = null; }
        marks();
        focusCell(c, true);
        say("This field is back as it was.");
        return true;
      }
      if (edit) {
        t = edit.t; row = edit.row; i = Math.max(0, field());
        if (edit.was) { row.v = edit.was; edit = null; refill(t, row); say("The whole record is back as it was."); }
        else { t.rows.splice(t.rows.indexOf(row), 1); edit = null; dropRow(row.k); st.cur[t.name] = t.rows.length; say("The new record is gone. Nothing was saved."); }
        marks();
        focusCell(cellAt(at(), i), true);
        return true;
      }
      if (all && last && last.t === tab() && rowOf(last.t, last.k)) {
        t = last.t; row = rowOf(t, last.k); i = t.rows.indexOf(row);
        if (last.was) { row.v = last.was; refill(t, row); } else { t.rows.splice(i, 1); dropRow(row.k); }
        st.cur[t.name] = i;
        say(last.was ? "The saved change to record " + (i + 1) + " is undone." : "The record you added is gone.");
        last = null;
        marks();
        tell();
        return true;
      }
      if (all) { say("There is nothing to undo."); }
      return false;
    }
    function refill(t, row) { var tr = trOf(row.k); t.fields.forEach(function (f, i) { var c = cellIn(tr, i); if (c.type === "checkbox") { c.checked = !!row.v[i]; } else { c.value = showValue(f.t, row.v[i]); } }); }
    function dropRow(k) { var tr = trOf(k); if (tr) { tr.parentNode.removeChild(tr); } var t = tab(); Array.prototype.forEach.call(scroll.querySelectorAll("tbody tr"), function (x, i) { t.fields.forEach(function (f, j) { name(cellIn(x, j), t, j, i + 1); }); }); }

    // --- Moving
    function goTo(i, toCell) {   // the record buttons
      var t = tab(), f = Math.max(0, field());
      if (!commit(true)) { back(); return; }
      i = Math.max(0, Math.min(i, canAdd(t) ? t.rows.length : t.rows.length - 1));
      st.cur[t.name] = i;
      marks();
      tell();
      var c = cellAt(i, f);
      if (c) { if (toCell) { focusCell(c, true); } else { show(c); } }
      say(i >= t.rows.length ? "This is the new record row." : "Record " + (i + 1) + " of " + t.rows.length + ": " + nameOf(t, t.rows[i]) + ".");
    }
    function canAdd(t) { return has("new") && t.lock !== true; }
    function toNew() {
      var t = tab();
      if (!t) { say("Open a table first.", true); return; }
      if (!canAdd(t)) { say("You cannot add records to this table.", true); return; }
      if (!commit(true)) { back(); return; }
      st.cur[t.name] = t.rows.length;
      marks();
      for (var f = 0; f < t.fields.length - 1 && locked(t, f); f++) { /* the first field that you can type in */ }
      focusCell(cellAt(t.rows.length, f), true);
      say("Type in the new record row.");
    }
    function step(c, d) {   // Tab and Shift + Tab. false: the browser moves on, out of the table
      var t = tab(), n = t.fields.length, tr = c.closest("tr"), i = Array.prototype.indexOf.call(tr.parentNode.children, tr), f = +c.getAttribute("data-f") + d;
      if (f < 0) { f = n - 1; i--; } else if (f >= n) { f = 0; i++; }
      var row = tr.parentNode.children[i];
      if (!row) { return false; }
      focusCell(cellIn(row, f), true);
      return true;
    }

    // --- Drawing the datasheet
    function widths(t) { return t.fields.map(function (f, i) { return f.t === "yesno" ? Math.max(6, f.n.length + 2) : Math.min(30, Math.max(f.n.length + 2, f.t === "auto" ? 7 : 6, t.rows.reduce(function (m, r) { return Math.max(m, showValue(f.t, r.v[i]).length + 2); }, 0))); }); }
    function name(c, t, f, n) { c.setAttribute("aria-label", t.fields[f].n + ", " + (n > t.rows.length ? "new record" : "record " + n)); }
    function drawRow(t, row, i) {   // row null: the new record row
      var tr = elx("tr", row ? "" : "is-new"), mark = elx("td", "acc-mark");
      tr.setAttribute("data-k", row ? row.k : 0);
      var pick = button("acc-pick", null, function () { choose(tr); });
      pick.tabIndex = -1;
      pick.setAttribute("aria-label", row ? "Select record " + (i + 1) : "New record");
      mark.appendChild(pick);
      tr.appendChild(mark);
      t.fields.forEach(function (f, j) {
        var td = elx("td", "acc-" + f.t + (j === 0 ? " is-pin" : "")), c = elx("input", f.t === "yesno" ? "acc-tick" : "acc-cell");
        c.type = f.t === "yesno" ? "checkbox" : "text";
        c.setAttribute("data-f", j);
        name(c, t, j, i + 1);
        if (f.t === "yesno") { c.checked = !!(row && row.v[j]); if (locked(t, j)) { c.setAttribute("aria-readonly", "true"); } }
        else {
          c.value = row ? showValue(f.t, row.v[j]) : f.t === "auto" ? "(New)" : "";
          c.readOnly = locked(t, j);
          c.autocomplete = "off";
          c.spellcheck = false;
          c.setAttribute("autocapitalize", f.t === "text" ? "sentences" : "off");
          c.setAttribute("autocorrect", "off");
          c.enterKeyHint = "next";
          if (f.t === "number" || f.t === "money") { c.inputMode = "decimal"; }
        }
        if (locked(t, j)) { td.classList.add("is-locked"); }
        td.appendChild(c);
        tr.appendChild(td);
      });
      return tr;
    }
    function drawTable(t) {
      var table = elx("table", "acc-grid"), head = elx("tr"), body = elx("tbody"), thead = elx("thead"), w = widths(t), cols = elx("colgroup");
      table.setAttribute("aria-label", t.name + " table");
      cols.appendChild(elx("col", "acc-col-mark"));
      head.appendChild(elx("th", "acc-corner"));
      t.fields.forEach(function (f, j) { var th = elx("th", j === 0 ? "is-pin" : "", f.n), col = elx("col"); th.scope = "col"; col.style.width = w[j] + "ch"; cols.appendChild(col); head.appendChild(th); });
      head.firstChild.innerHTML = '<span class="visually-hidden">Record mark</span>';
      thead.appendChild(head);
      t.rows.forEach(function (r, i) { body.appendChild(drawRow(t, r, i)); });
      if (canAdd(t)) { body.appendChild(drawRow(t, null, t.rows.length)); }
      [cols, thead, body].forEach(function (x) { table.appendChild(x); });
      table.style.width = "calc(" + w.reduce(function (a, b) { return a + b; }, 0) + "ch + 2.4rem)";
      scroll.appendChild(table);
    }
    function marks() {   // the current record, the pencil and the star, the record buttons and the status bar
      var t = tab(), i, n, rows;
      btn.undo.disabled = !t;
      if (btn.add) { btn.add.disabled = !t || !canAdd(t); }
      if (btn.del) { btn.del.disabled = !t || t.lock === true || at() >= t.rows.length; }
      if (!t) { return; }
      i = at();
      n = t.rows.length;
      rows = scroll.querySelectorAll("tbody tr");
      Array.prototype.forEach.call(rows, function (tr, k) {
        var e = !!edit && +tr.getAttribute("data-k") === edit.row.k, isNew = tr.classList.contains("is-new"), b = tr.querySelector(".acc-pick"), was = b.getAttribute("data-m"), m = e ? "e" : isNew ? "n" : "";
        tr.classList.toggle("is-cur", k === i);
        tr.classList.toggle("is-sel", k === i && DOC.activeElement === b);
        if (was !== m) { b.setAttribute("data-m", m); b.innerHTML = e ? icon(ICON.pencil) : isNew ? "*" : ""; }
        b.setAttribute("aria-label", isNew ? "New record" : "Select record " + (k + 1) + (e ? ", not saved yet" : ""));
      });
      recBox.value = i >= n && !canAdd(t) ? 0 : i + 1;
      recOf.textContent = "of " + (i >= n ? n + 1 : n);
      rec.first.disabled = rec.prev.disabled = i === 0;
      rec.next.disabled = i >= n || i === n - 1 && !canAdd(t);
      rec.last.disabled = !n || i === n - 1;
      rec.new.disabled = !canAdd(t) || i >= n;
      stateEl.textContent = edit ? "\u270e\ufe0e Record not saved yet" : t.unsaved ? "Table not saved yet" : "All records saved";
      stateEl.classList.toggle("is-off", !!edit || t.unsaved);
    }
    function drawPane() {
      sideList.textContent = "";
      KINDS.forEach(function (kind) {
        var names = kind[0] === "tables" ? st.tabs.map(function (t) { return t.name; }) : (base[kind[0]] || []).map(function (x) { return x.name; });
        if (!names.length) { return; }
        var ul = elx("ul");
        sideList.appendChild(elx("p", "acc-sidegroup", kind[1]));
        names.forEach(function (n) {
          var li = elx("li"), b = elx("button", "acc-obj"), touch = false;
          b.type = "button";
          b.innerHTML = icon(ICON[kind[2]]) + "<span>" + escHtml(n) + "</span>";
          b.classList.toggle("is-act", n === st.act);
          b.classList.toggle("is-picked", n === picked);
          b.setAttribute("aria-label", n + " (" + kind[2] + ")" + (n === st.act ? ", open" : ""));
          b.title = "Double-click to open";
          b.addEventListener("pointerdown", function (e) { touch = e.pointerType === "touch" || e.pointerType === "pen"; });
          b.addEventListener("click", function (e) {   // one click selects, as in Access. A tap, or Enter, opens
            if (touch || e.detail === 0 || e.detail === 2) { openObject(n); return; }
            picked = n;
            Array.prototype.forEach.call(sideList.querySelectorAll(".acc-obj"), function (x) { x.classList.toggle("is-picked", x === b); });
            say(n + " is selected. Double-click it to open it.");
          });
          li.appendChild(b);
          ul.appendChild(li);
        });
        sideList.appendChild(ul);
      });
    }
    function openObject(n) {
      if (!commit(true)) { back(); return; }
      openIn(st, n);
      picked = "";
      if (app.classList.contains("is-small")) { setPane(false); }
      draw();
      tell();
      say(n + " is open.");
      if (tab() && !app.classList.contains("is-small")) { focusCell(cellAt(at(), 0), true); } else { toTab(); }
    }
    function toTab() { var b = tabs.querySelector(".is-on .acc-tabname"); if (b) { b.focus({ preventScroll: true }); } }   // the tabs are drawn again, so the focus needs a new home
    function closeObject(n) {
      if (!commit(true)) { back(); return; }
      var t = tableOf(st, n);
      if (t && t.unsaved) { nameTable(t, true); return; }
      closeIn(st, n);
      draw();
      tell();
      say(n + " is closed.");
      sideHead.focus({ preventScroll: true });
    }
    function drawTabs() {
      tabs.textContent = "";
      st.open.forEach(function (n) {
        var one = elx("span", "acc-tab" + (n === st.act ? " is-on" : "")), b = button("acc-tabname", n, function () { if (n !== st.act) { if (!commit(true)) { back(); return; } st.act = n; draw(); tell(); toTab(); } }), x = button("acc-tabclose", "\u00d7", function () { closeObject(n); });
        if (n === st.act) { b.setAttribute("aria-current", "true"); }
        x.setAttribute("aria-label", "Close " + n);
        x.title = "Close " + n;
        one.appendChild(b);
        one.appendChild(x);
        tabs.appendChild(one);
      });
      tabs.hidden = !st.open.length;
    }
    function draw() {
      var t = tab(), other = otherOf(st.act);
      edit = hold = null;
      fileEl.textContent = st.file.name + ".accdb";
      folderEl.textContent = base.save ? "In " + st.file.folder : "Access";
      msgBar.hidden = st.on;
      drawPane();
      drawTabs();
      scroll.textContent = "";
      recBar.hidden = !t;
      scroll.classList.toggle("is-view", !t);
      viewEl.textContent = t || other && other[0] === "query" ? "Datasheet View" : other ? (other[0] === "form" ? "Form View" : "Report View") : "Ready";
      stateEl.textContent = other ? "You can look at this " + other[0] + ", not change it" : "";
      stateEl.classList.remove("is-off");
      if (t) { drawTable(t); } else if (other) { scroll.innerHTML = viewHtml(st, other[0], other[1]); }
      else { scroll.appendChild(elx("p", "acc-none", app.classList.contains("is-small") ? "Nothing is open. Tap an object in the Navigation Pane to open it." : "Nothing is open. Double-click an object in the Navigation Pane to open it.")); }
      marks();
      if (t && at() > 5) { var c = cellAt(at(), 0); if (c) { scroll.scrollTop = Math.max(0, c.closest("tr").offsetTop - 80); } }
    }
    function setPane(on) { app.classList.toggle("is-shut", !on); sideHead.setAttribute("aria-expanded", on ? "true" : "false"); sideHead.setAttribute("aria-label", "Navigation Pane"); }
    function togglePane() { setPane(app.classList.contains("is-shut")); }

    // --- Boxes that ask something. They lie over the table
    function ask(title, parts, buttons, onKey) {
      var card = elx("div", "acc-card"), row = elx("p", "wd-savebox-buttons");
      dialog.textContent = "";
      dialog.hidden = false;
      card.setAttribute("role", "dialog");
      card.setAttribute("aria-label", title);
      card.appendChild(elx("p", "wd-savebox-title", title));
      parts.forEach(function (x) { card.appendChild(x); });
      buttons.forEach(function (b) { row.appendChild(b); });
      card.appendChild(row);
      dialog.appendChild(card);
      dialog.onkeydown = function (e) {
        if (e.key === "Tab") {   // Tab stays in the box
          var list = card.querySelectorAll("input,select,button"), i = Array.prototype.indexOf.call(list, DOC.activeElement);
          e.preventDefault();
          list[(i + (e.shiftKey ? list.length - 1 : 1)) % list.length].focus();
        }
        e.stopPropagation();
        onKey(e);
      };
      side.inert = main.inert = ribbon.inert = true;
      card.scrollIntoView({ block: "nearest" });
    }
    function shut() { dialog.hidden = true; dialog.textContent = ""; side.inert = main.inert = ribbon.inert = false; }
    function toCell(f) { var t = tab(), c = t ? cellAt(at(), Math.max(0, f || 0)) : null; if (c && !(COARSE && app.classList.contains("is-small"))) { focusCell(c, true); } else if (c) { show(c); } }

    function askDelete() {
      var t = tab(), f = Math.max(0, field());
      if (!t || !has("delete") || t.lock === true) { say("You cannot delete records in this table.", true); return; }
      if (edit && !edit.was) { while (edit) { undo(); } return; }   // a new record that was never saved just goes away
      if (edit) { while (edit) { undo(); } }
      var i = at(), row = t.rows[i];
      if (!row) { say("This is the new record row. There is nothing to delete.", true); return; }
      function no() { shut(); toCell(f); say("Nothing was deleted."); }
      function yes() {
        shut();
        t.rows.splice(i, 1);
        dropRow(row.k);
        last = null;
        st.cur[t.name] = Math.min(i, canAdd(t) ? t.rows.length : Math.max(0, t.rows.length - 1));
        marks();
        tell();
        toCell(f);
        say("The record " + nameOf(t, row) + " is deleted.");
      }
      var b = button("quiz-button acc-yes", "Yes", yes);
      ask("Delete this record?", [elx("p", "acc-ask", "You are about to delete 1 record: " + nameOf(t, row) + ". If you click Yes, you cannot undo it.")], [b, button("quiz-button pdf-secondary acc-no", "No", no)],
        function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
      b.focus({ preventScroll: true });
    }
    function textField(label, value, ext) {
      var l = elx("label", "wd-field"), i = elx("input"), w = elx("span", "wd-namewrap");
      i.type = "text"; i.maxLength = 64; i.autocomplete = "off"; i.spellcheck = false; i.value = value;
      w.appendChild(i);
      if (ext) { w.appendChild(elx("span", "wd-ext", ext)); }
      l.appendChild(elx("span", null, label));
      l.appendChild(w);
      return [l, i];
    }
    function doSave() {   // Ctrl + S: the record, and the design of a new table
      var t = tab();
      if (!commit(true)) { back(); return; }
      if (t && t.unsaved) { nameTable(t); return; }
      say(t ? "Everything in " + t.name + " is saved." : "There is nothing to save.");
    }
    function nameTable(t, closing) {
      var f = field(), x = textField("Table name", t.name), msg = elx("p", "wd-savebox-msg");
      msg.setAttribute("role", "alert");
      function no() { shut(); toCell(f); say("The table is not saved."); }
      function yes() {
        var n = tidy(x[1].value), bad = badName(n) || (st.tabs.some(function (y) { return y !== t && same(y.name, n); }) || otherOf(n) ? "There is already an object with this name." : "");
        if (bad) { msg.textContent = bad; x[1].focus(); return; }
        shut();
        renameIn(st, t, n);
        if (closing) { closeIn(st, n); }
        draw();
        tell();
        toCell(f);
        say("The table is saved as " + n + ".");
      }
      ask("Save As", [x[0], msg], [button("quiz-button acc-ok", "OK", yes), button("quiz-button pdf-secondary", "Cancel", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target === x[1]) { e.preventDefault(); yes(); } });
      x[1].focus({ preventScroll: true });
      x[1].select();
    }
    function saveFile() {   // nothing is written to the learner's computer
      if (!commit(true)) { back(); return; }
      var f = field(), x = textField("File name", st.file.name, ".accdb"), l = elx("label", "wd-field"), folder = elx("select"), msg = elx("p", "wd-savebox-msg");
      (base.save.folders || ["Documents"]).forEach(function (n) { var op = elx("option", null, n); op.value = n; folder.appendChild(op); });
      folder.value = st.file.folder;
      l.appendChild(elx("span", null, "Folder"));
      l.appendChild(folder);
      msg.setAttribute("role", "alert");
      function no() { shut(); toCell(f); say("Not saved with a new name."); }
      function yes() {
        var n = tidy(x[1].value).replace(/\.accdb$/i, ""), bad = badName(n, true);
        if (bad) { msg.textContent = bad; x[1].focus(); return; }
        shut();
        st.file = { name: n, folder: folder.value, again: true };
        draw();
        tell();
        toCell(f);
        say("Saved as " + n + ".accdb in " + folder.value + ".");
      }
      ask("Save Database As", [x[0], l, msg], [button("quiz-button acc-ok", "Save", yes), button("quiz-button pdf-secondary", "Cancel", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target === x[1]) { e.preventDefault(); yes(); } });
      x[1].focus({ preventScroll: true });
      x[1].select();
    }

    // --- The message bar
    var shield = elx("span", "acc-msgtext");
    shield.innerHTML = "<strong>Security warning</strong> Some active content has been disabled.";
    msgBar.appendChild(shield);
    msgBar.appendChild(button("acc-enable", "Enable Content", function () { st.on = true; msgBar.hidden = true; tell(); say("All parts of this database are turned on."); sideHead.focus({ preventScroll: true }); }));

    // --- Mouse, touch and typing in the datasheet
    function choose(tr) {   // a click on the box at the start of a row selects the whole record
      if (!commit(true)) { back(); return; }
      st.cur[tab().name] = Array.prototype.indexOf.call(tr.parentNode.children, tr);
      tr.querySelector(".acc-pick").focus({ preventScroll: true });
      marks();
      tell();
      say(tr.classList.contains("is-new") ? "This is the new record row." : "Record " + (at() + 1) + " is selected.");
    }
    scroll.addEventListener("focusin", function (e) {
      var c = e.target, t = tab();
      if (!t || !c.hasAttribute("data-f")) { return; }
      if (hold && c !== hold) { var h = hold; setTimeout(function () { focusCell(h); }, 0); return; }
      var k = +c.closest("tr").getAttribute("data-k");
      if (edit) {
        var o1 = openCell();
        if (o1 && o1 !== c && !leave(o1) || edit.row.k !== k && !commit()) { h = hold; setTimeout(function () { focusCell(h); }, 0); return; }
      }
      var i = Array.prototype.indexOf.call(c.closest("tbody").children, c.closest("tr"));
      if (i !== at() || !(t.name in st.cur)) { st.cur[t.name] = i; tell(); }
      marks();
    });
    scroll.addEventListener("pointerdown", function () { moved = false; });
    scroll.addEventListener("click", function (e) {
      var c = e.target, td = c.closest ? c.closest("td") : null;
      if (c.type === "checkbox" && c.getAttribute("aria-readonly")) { e.preventDefault(); lockedSay(c); return; }
      if (td && td === c && td.querySelector("[data-f]")) { focusCell(td.querySelector("[data-f]")); return; }   // the space beside a tick box
      if (c.readOnly && c.hasAttribute("data-f")) { show(c); if (c.closest(".is-locked") && tab().lock !== true && tab().fields[+c.getAttribute("data-f")].t !== "auto") { lockedSay(c); } }
    });
    function lockedSay(c) { var t = tab(), f = +c.getAttribute("data-f"); say(t.fields[f].t === "auto" ? "Access fills in " + t.fields[f].n + " for you. You cannot type here." : "This part is locked in this task.", true); }
    scroll.addEventListener("input", function (e) {
      var c = e.target;
      if (!c.hasAttribute("data-f") || c.type === "checkbox") { return; }
      moved = false;
      begin(c);
      if (c === hold) { c.removeAttribute("aria-invalid"); hold = null; say(""); }
    });
    scroll.addEventListener("change", function (e) { var c = e.target; if (c.type === "checkbox") { begin(c); leave(c); marks(); say(c.checked ? "Ticked: yes." : "Not ticked: no."); } });
    scroll.addEventListener("keydown", function (e) {
      var c = e.target, k = e.key, t = tab(), ctrl = e.ctrlKey || e.metaKey;
      if (!t || e.isComposing) { return; }
      if (c.classList.contains("acc-pick")) {
        if (k === "Delete" || k === "Backspace") { e.preventDefault(); askDelete(); }
        else if (k === "ArrowDown" || k === "ArrowUp") { var tr = c.closest("tr")[k === "ArrowDown" ? "nextSibling" : "previousSibling"]; e.preventDefault(); if (tr) { choose(tr); } }
        else if (k === "Tab" && !e.shiftKey) { e.preventDefault(); focusCell(cellIn(c.closest("tr"), 0), true); }
        return;
      }
      if (!c.hasAttribute("data-f")) { return; }
      var i = at(), f = +c.getAttribute("data-f"), text = c.type === "text", keys = moved || !text || c.readOnly, to = null;
      if (k === "Enter" && e.shiftKey) { e.preventDefault(); if (!edit) { say("This record is saved already."); } else if (!commit()) { back(); } return; }
      if (k === "Tab" || k === "Enter") {
        if (ctrl || e.altKey) { return; }
        if (hold || openCell() && !leave(openCell())) { e.preventDefault(); back(); return; }
        if (step(c, e.shiftKey ? -1 : 1) || k === "Enter") { e.preventDefault(); }
        return;
      }
      if (k === "Escape") { if (undo(false)) { e.preventDefault(); e.stopPropagation(); } return; }
      if (k === "F2") { e.preventDefault(); moved = !moved; if (text) { if (moved) { c.select(); } else { c.setSelectionRange(c.value.length, c.value.length); } } return; }
      if (ctrl && (k === "ArrowUp" || k === "ArrowDown")) { to = [k === "ArrowUp" ? 0 : t.rows.length - 1, f]; }
      else if (ctrl && (k === "Home" || k === "End")) { to = k === "Home" ? [0, 0] : [t.rows.length - 1, t.fields.length - 1]; }
      else if (ctrl && k === ";" && !locked(t, f) && text) { e.preventDefault(); begin(c); var d = new Date(); c.value = showValue("date", d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2)); return; }
      else if (ctrl || e.altKey) { return; }
      else if (k === "ArrowUp" || k === "ArrowDown") { to = [i + (k === "ArrowUp" ? -1 : 1), f]; }
      else if (k === "PageUp" || k === "PageDown") { to = [Math.max(0, Math.min(t.rows.length - 1, i + (k === "PageUp" ? -8 : 8))), f]; }
      else if (keys && !e.shiftKey && (k === "ArrowLeft" || k === "ArrowRight")) { e.preventDefault(); if (f + (k === "ArrowLeft" ? -1 : 1) >= 0 || i > 0) { step(c, k === "ArrowLeft" ? -1 : 1); } return; }
      else if (keys && !e.shiftKey && (k === "Home" || k === "End")) { to = [i, k === "Home" ? 0 : t.fields.length - 1]; }
      else { if (c.readOnly && k.length === 1) { lockedSay(c); } return; }
      e.preventDefault();
      if (to[0] >= 0 && to[0] < scroll.querySelectorAll("tbody tr").length) { focusCell(cellAt(to[0], to[1]), true); }
    });
    app.addEventListener("keydown", function (e) {   // the keys that work anywhere in the window
      var k = e.key, ctrl = e.ctrlKey || e.metaKey;
      if (k === "F6") { e.preventDefault(); if (scroll.contains(DOC.activeElement)) { if (commit(true)) { (rec.next.disabled ? rec.prev : rec.next).focus(); } else { back(); } } else if (recBar.contains(DOC.activeElement)) { sideHead.focus(); } else { toCell(0); } return; }
      if (k === "F11") { e.preventDefault(); togglePane(); return; }
      if (!ctrl || e.altKey) { return; }
      if (k === "s" || k === "S") { e.preventDefault(); e.stopPropagation(); doSave(); }
      else if ((k === "z" || k === "Z") && !e.shiftKey && e.target !== recBox) { e.preventDefault(); undo(true); }
      else if ((k === "+" || k === "=") && tab() && canAdd(tab())) { e.preventDefault(); toNew(); }
      else if (k === "-" && tab() && has("delete")) { e.preventDefault(); askDelete(); }
    });
    var COARSE = !!(window.matchMedia && window.matchMedia("(pointer: coarse)").matches), small = null;
    function resize() {
      var s = app.clientWidth < 600;
      if (!app.clientWidth || s === small) { return; }
      small = s;
      app.classList.toggle("is-small", s);
      setPane(!s || !st.act);
      if (!st.act) { draw(); }
    }
    function setAll(code) {   // code: saved work, or "" for the starting database
      var e = readEdits(code, base);
      st = e || startState(base);
      last = null;
      picked = "";
      shut();
      draw();
      return !!e;
    }
    setAll(o.edits || "");
    setPane(true);
    resize();
    if (window.ResizeObserver) { new ResizeObserver(resize).observe(app); } else { window.addEventListener("resize", resize); }

    return {
      root: root, tools: tools, say: say, back: back, state: function () { return st; },
      finish: function () { return commit(true); },
      edits: function () { return writeEdits(st, base); }, setEdits: setAll,
      apply: function (solution) { st = parseSolution(solution, base); last = null; shut(); draw(); if (small) { setPane(!st.act); } },
      focus: function () { toCell(0); }
    };
  }

  // A query, form or report to look at. generate.py has the same table for questions and solutions (acc_static)
  function viewHtml(st, kind, x) {
    var t = tableOf(st, x.of), names = x.fields || t.fields.map(function (f) { return f.n; }), at = names.map(function (n) { return fieldAt(t, n); });
    var rows = t.rows.filter(function (r) { return fits(t, r.v, x.where); });
    function val(r, f) { return escHtml(showValue(t.fields[f].t, r.v[f])); }
    if (kind === "form") {
      return '<div class="acc-form"><p class="acc-viewtitle">' + escHtml(x.title || x.name) + "</p><dl>" + at.map(function (f) { return "<div><dt>" + escHtml(t.fields[f].n) + "</dt><dd>" + (rows[0] ? val(rows[0], f) : "") + "</dd></div>"; }).join("") + '</dl><p class="acc-viewnote">Record 1 of ' + rows.length + "</p></div>";
    }
    return (kind === "report" ? '<div class="acc-report"><p class="acc-viewtitle">' + escHtml(x.title || x.name) + "</p>" : "") + '<table class="acc-static"><thead><tr>' + at.map(function (f) { return "<th scope=\"col\">" + escHtml(t.fields[f].n) + "</th>"; }).join("") + "</tr></thead><tbody>"
      + rows.map(function (r) { return "<tr>" + at.map(function (f) { return '<td class="acc-' + t.fields[f].t + '">' + val(r, f) + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table>" + (kind === "report" ? '<p class="acc-viewnote">Page 1 of 1</p></div>' : "");
  }

  /* ---------- 6. Task editor and examples ---------- */

  /* The task editor used by js/py-course.js, with the same buttons as makeEditor in js/word-course.js. kit: the lesson player's helpers.
     opts: { code (the learner's work), task, taskId, onPass }. */
  function makeEditor(mount, opts, kit) {
    var task = opts.task || {}, isTask = !!opts.task, box = mount.closest("[data-pc-task]"), beforeReset = null, undoBtn = null;
    function keep(code, now) { kit.progress.code[opts.taskId] = code; kit.saveProgress(!now); }
    var pg = buildBase(mount, {
      base: task.base, edits: opts.code, task: isTask,
      onChange: function (code) {
        if (!isTask) { return; }
        keep(code);
        if (undoBtn && !undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; }
      }
    });
    if (!isTask) { return { focus: pg.focus }; }
    var submit = button("quiz-button pc-submit", "\u2713 Submit", mark), fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "\u26f6 Full screen", function () { setFull(!fullBox.classList.contains("hc-full")); });
    submit.setAttribute("data-pc-action", "");
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = "Make the database bigger";
    pg.tools.appendChild(submit);
    pg.tools.appendChild(fullBtn);
    var result = elx("div", "pc-result"), resetRow = elx("p", "pc-reset-row");
    result.hidden = true;
    result.tabIndex = -1;
    pg.root.appendChild(result);
    undoBtn = button("py-linkbtn", "Undo reset", function () {
      if (beforeReset === null) { return; }
      pg.setEdits(beforeReset);
      keep(beforeReset, true);
      beforeReset = null;
      undoBtn.hidden = true;
      pg.say("Your work is back.");
    });
    undoBtn.hidden = true;
    resetRow.appendChild(undoBtn);
    resetRow.appendChild(button("py-linkbtn", "Reset database", function () {
      beforeReset = pg.edits();
      pg.setEdits("");
      keep("", true);
      undoBtn.hidden = false;
      pg.say("The database is back to how it started. Click Undo reset to get your own work back.");
    }));
    pg.root.appendChild(resetRow);
    var items = box ? box.querySelectorAll("[data-pc-check]") : [];

    function mark() {
      var typing = kit.keyboardOpen ? kit.keyboardOpen() : false;
      if (!pg.finish()) { pg.back(); return; }   // a value that the field cannot hold: the message under the window says what to do
      typing = (kit.closeKeyboard ? kit.closeKeyboard() : false) || typing;
      var results = runChecks(task.checks || [], pg.state(), task.base), passed = results.every(function (m) { return m.ok; });
      items.forEach(function (li, k) {
        var old = li.querySelector(".pc-check-msg"), m = results[k];
        li.classList.remove("is-pass", "is-fail");
        if (old) { old.remove(); }
        if (!m) { return; }
        li.classList.add(m.ok ? "is-pass" : "is-fail");
        if (!m.ok) { li.appendChild(elx("span", "pc-check-msg", m.message)); }
      });
      result.hidden = false;
      result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
      result.innerHTML = passed
        ? "<p><strong>Great work!</strong> Your database passed every check.</p>"
        : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your database, then click Submit again.</p>";
      pg.say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
      if (passed && opts.onPass) { opts.onPass(); }
      var go = function () { if (passed && kit.revealFinish) { kit.revealFinish(pg.root); } else if (kit.reveal) { kit.reveal(result, false); } };
      if (typing && kit.waitForSettle) { kit.waitForSettle(go); } else { go(); }
    }
    if (box) {   // the help ladder in js/py-course.js uses the same three functions as for a Word Basic page
      box.wdPage = {
        get: pg.edits,
        set: function (v) { pg.setEdits(v); keep(pg.edits(), true); },
        solve: function (solution) { pg.apply(solution); keep(pg.edits(), true); }
      };
    }

    // Full screen (tablets and larger) covers the page. The browser's own full screen is not used, because it takes the Esc key, which Access needs
    var fullBox = box || pg.root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      fullBox.classList.toggle("acc-full", on);
      DOC.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "\u2715 Exit full screen" : "\u26f6 Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }

    if (opts.code) { pg.say("Your saved work is back from last time."); }
    return { focus: pg.focus };
  }

  function initExamples() {
    DOC.querySelectorAll("[data-acc-base]").forEach(function (holder, k) {
      var base;
      try { base = JSON.parse(holder.getAttribute("data-acc-base")); } catch (e) { return; }
      holder.textContent = "";
      var pg = buildBase(holder, { base: base, noHelp: k > 0 });
      var rb = button("quiz-button pdf-secondary", "Reset", function () { pg.setEdits(""); pg.say("The database is back as it was."); });
      rb.title = "Put the database back as it was";
      pg.tools.appendChild(rb);
      holder.classList.add("is-live");
    });
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); }
  }

  var api = { colour: escHtml, editor: makeEditor, buildBase: buildBase, runChecks: runChecks, parseSolution: parseSolution, startState: startState, readEdits: readEdits, writeEdits: writeEdits,
    readValue: readValue, showValue: showValue, tableOf: tableOf };
  if (typeof window !== "undefined") { window.AccessCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
