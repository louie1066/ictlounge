/* Access Basic course (access-course/ pages, built by generate.py from content/access-course).
   A database to work in that behaves like Microsoft Access, used by the lesson player in js/py-course.js (window.AccessCourse).
   Load order: this file, js/py-course.js.

   How it works: the database is data (tables with fields and records). Keys and buttons change the data and the window is drawn again.
   Checks read the data, never the HTML. Each cell of a datasheet is a real text box (or tick box), so typing, phone keyboards and screen
   readers work as they do in any form. Text boxes are never drawn again while someone types.

   Parts of this file:
   1. Values: the data types, reading what was typed, showing a value, validation rules
   2. The database as data: starting state, sort, filter and find, saved work
   3. Checks for Submit: records, record, unchanged, complete, current, sorted, filtered, open, saved, object_saved, enabled, field, fields, primary_key,
      query_fields, query_records, query_sorted, query_saved, query_view, form_fields, form_saved, form_title, form_labels, form_layout, form_size, form_view,
      report_of, report_fields, report_saved, report_title, report_labels, report_group, report_sorted, report_total, report_size, report_fits, report_page, report_view, report_pdf,
      relationship, query_tables
   4. Solutions as text
   5. The window: ribbon, Navigation Pane, tabs, datasheet, Design View, record buttons, status bar, boxes that ask something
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
     "design": true           the button that changes between Datasheet View and Design View
     "create": true           the button Table Design, which starts a new table in Design View ("tables" can then be an empty list)
   A field can have a third part with its design: ["ItemName", "text", {"size": 30, "format": "", "desc": "The name on the bag"}]. "size" is a number of
   characters for text, and "Long Integer" (the default) or "Double" for a number. "format": see FORMATS. "view": "design" in a table opens it in Design View.
     "rules": true            Design View also shows Default Value, Validation Rule, Validation Text and Required, and the Lookup Wizard is in the list of types
     "import": [{"name": "new-animals.csv", "text": "AnimalName,Age\nPoppy,2"}]   gives the button Text File, which imports one of these files
   Good data, in the third part of a field: "required": true, "default": "Dog" (or "Date()" for today), "rule": ">=0", "message": "Type 0 or more.", "list": ["Dog", "Cat"], "only": true (Limit to List).
     "sort": true             the buttons Ascending, Descending and Remove Sort, and an arrow beside each field name
     "find": true             the button Find (Ctrl + F)
     "filter": true           the buttons Filter, Selection, Toggle Filter and Clear All Filters, and an arrow beside each field name
   A table can start sorted ("sort": [["Species"], ["Age", "desc"]], the main field first) or filtered ("filter": {"Species": ["Dog"]}).
     "queries": [{"name": "Dogs", "of": "Animals", "fields": ["AnimalName", "Age"], "where": {"Species": "Dog"}}]
     "forms": [{"name": "Animal form", "of": "Animals"}]
     "reports": [{"name": "Animal list", "of": "Animals", "title": "All our animals", "fields": ["AnimalName", "Species"]}]   these three can be opened and read, not changed
     "query": true            the button Query Design, and queries that can be changed. Then "queries" are written like this:
       {"name": "Dogs", "of": "Animals", "grid": [["AnimalName", {"sort": "Ascending"}], ["Species", {"criteria": "\"Dog\"", "or": "\"Cat\"", "show": false}]], "view": "design"}      ("unsaved": true for a new query that has no name yet)
     "form": true             the buttons Form and Form Wizard, a Search box, and forms that can be used and changed. Then "forms" are written like this:
       {"name": "Animal form", "of": "Animals", "title": "Our animals", "layout": "columnar" or "tabular", "boxes": ["AnimalName", ["Species", {"label": "Kind", "width": 12}]], "view": "layout"}      ("unsaved": true for a new form that has no name yet)
       "boxes" left out: every field. "width" is a number of characters
     "report": true           the buttons Report and Report Wizard, and reports that can be changed. Then "reports" are written like this ("of" is a table, or a query with "query": true):
       {"name": "Animal list", "of": "Animals", "title": "Our animals", "columns": ["Species", ["AnimalName", {"label": "Name", "width": 12}]], "group": "Species", "sort": [["AnimalName"], ["Age", "desc"]],
        "totals": [["Fee", "Sum"], ["AnimalName", "Count Records"]], "landscape": true, "view": "report", "layout" or "preview"}      ("unsaved": true for a new report that has no name yet)
     "relate": true           the button Relationships, with Add Tables and Edit Relationships. A query can then have two or more tables:
       {"name": "Visit list", "of": ["Animals", "Visits"], "grid": [["AnimalName"], ["Reason", {"table": "Visits"}]]}      ("table" left out: the first one)
     "relations": [["Animals", "AnimalID", "Visits", "AnimalID", true]]      the relationships at the start: the table and field on the one side, those on the many side, and true for referential integrity
     The Relationships window has the name "Relationships" in "open". "relate": ["Animals", "Visits"] also puts these tables in the window at the start
   A task's "solution" is a list of steps, done in order:
     "[Open Animals]", "[Close Animals]", "[Go to record 3]", "Record 3: Age = 5, Adopted = Yes", "New record: AnimalName = Poppy, Age = 2", "Delete record 4",
     Design View: "[Create a table in Design View]", "[Open Animals in Design View]", "[Go to Datasheet View]", "New field: Field Name = Fee, Data Type = Currency",
     "Field Fee: Field Name = Price, Field Size = 30, Format = Medium Date, Description = What it costs", "Delete field Fee", "[Primary Key: ItemID]", "[Save Animals]".
     and in a field: Default Value = Dog, Validation Rule = Between 0 And 30, Validation Text = Type 0 to 30., Required = Yes, List = Dog; Cat, Limit to List = Yes. "[Import new-animals.csv into Animals]", "[Import new-animals.csv as Arrivals]".
     "[Sort Age: Smallest to Largest]" (see sortWords), "[Remove Sort]", "[Find Rolo in AnimalName]", "[Find ro in AnimalName, Any Part of Field]", "[Filter Species: Dog; Cat]" ((Blanks) for empty),
     "[Selection Species: Does Not Equal Dog]" (see SELECT), "[Toggle Filter]", "[Clear filter from Species]", "[Clear All Filters]". A record number is the place in the table as you see it then.
     Queries: "[Create a query in Design View]", "[Add table Animals]", "[Add field AnimalName]", "Column Age: Criteria = >5, or = <2, Sort = Descending, Show = No", "[Delete column Age]", "[Move column Age to 1]", "[Run]",
     "[Open Dogs in Design View]", "[Save Query1 as Dogs]", "[Save Dogs]".
     Forms: "[Create a form for Animals]" (the Form tool, opens in Layout View), "[Form Wizard: Animals; AnimalName, Age; Columnar; Animal form]" (saved, opens in Form View), "[Go to Form View]", "[Go to Layout View]",
     "Form title: Our animals", "Box Age: Label = How old?, Width = 12", "[Move box Age to 1]", "[Delete box Age]", "[Add box Age]", "[Save Form1 as Animal form]", "[Search for Rolo]". The steps for records work in Form View too.
     Reports: "[Create a report for Animals]" (the Report tool, opens in Layout View), "[Report Wizard: Animals; Species, AnimalName; Group = Species; Sort = AnimalName, Age (desc); Portrait; Animal list]" (Group and Sort can be left out; saved, opens in Print Preview),
     "[Go to Report View]", "[Go to Layout View]", "[Go to Print Preview]", "Report title: Our animals", "Column Age: Heading = How old?, Width = 12", "[Move column Age to 1]", "[Delete column Age]", "[Add column Age]", "[Group On Species]", "[Take away the group]",
     "[Sort by AnimalName]", "[Sort by Age (desc), AnimalName]", "[Total Fee: Sum]", "[Take away total Fee: Sum]" (or Count Records), "[Landscape]", "[Portrait]", "[Publish PDF: animals]", "[Save Report1 as Animal list]".
     Two tables: "[Open Relationships]", "[Add table Visits]", "[Link Animals.AnimalID to Visits.AnimalID]", "[Link Animals.AnimalID to Visits.AnimalID, Enforce Referential Integrity]", "[Edit the link Animals to Visits: Enforce Referential Integrity]",
     "[Delete the link Animals to Visits]". In a query: "[Add field Reason from Visits]" ("from" left out: the first table that has the field).
     "[Save Table1 as Visits]", "[Save the database as willow-lane in Rescue]", "[Enable Content]". A name in brackets can follow a record number: "Record 3 (Biscuit): Age = 5".
     Steps with records work on the table that is open. */
(function () {
  "use strict";

  var DOC = typeof document !== "undefined" ? document : null;
  var MORE = typeof window !== "undefined" ? window.AccessMore : typeof require === "function" ? require("./access-igcse.js") : null;   // Access Intermediate: the extra parts. Access Basic pages do not load them
  var ADV = typeof window !== "undefined" ? window.AccessExtra : typeof require === "function" ? require("./access-advanced.js") : null, WIN = typeof window !== "undefined" ? window.AccessWindow : null;   // Access Advanced: works only with "adv": true in the base
  var DESIGN = typeof window !== "undefined" ? window.AccessDesign : typeof require === "function" ? require("./access-design.js") : null;   // Access Advanced: the design board, for a base with a "board"
  var LAB = typeof window !== "undefined" ? window.AccessLab : typeof require === "function" ? require("./access-expert.js") : null;   // Access Expert: its own window, for a base with a "lab"
  function other(base) { return base && base.board ? DESIGN : base && base.lab ? LAB : null; }   // the file that does the work for this base, or null: this file
  function adv() { return !!ADV && ADV.isOn(); }

  /* ---------- 1. Values ---------- */

  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function tidy(s) { return String(s == null ? "" : s).replace(/[\u00a0\s]+/g, " ").trim(); }
  function same(a, b) { return tidy(a).toLowerCase() === tidy(b).toLowerCase(); }

  var TYPES = { text: "Short Text", long: "Long Text", number: "Number", date: "Date/Time", money: "Currency", auto: "AutoNumber", yesno: "Yes/No" };   // in the order of the list in Access
  var FORMATS = { number: ["Fixed", "Standard"], money: ["Currency", "Fixed", "Standard"], date: ["Long Date", "Medium Date"] }, SIZES = ["Long Integer", "Double"];
  var WEEK = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var LONG = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function commas(n) { return Math.abs(n).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function whole(n) { var r = Math.round(n); return Math.abs(n % 1) === 0.5 && r % 2 ? r - 1 : r; }   // Long Integer: Access rounds a half to the even number

  // What was typed -> {v: the value (null for an empty field)} or {bad: what to tell the learner}
  function readValue(type, raw, field, size) {
    var s = tidy(raw), m, n, x = MORE && MORE.read(type, raw, size);
    if (x) { return x.bad ? { bad: x.bad } : x; }
    if (type === "yesno") { return { v: raw === true || /^(yes|true|on)$/i.test(s) }; }
    if (s === "") { return { v: null }; }
    if (type === "number" || type === "money" || type === "auto") {
      m = s.replace(type === "money" ? /^[$\u00a3\u20ac]\s*/ : /^$/, "").replace(/,(?=\d{3}\b)/g, "");
      if (!/^-?(\d+\.?\d*|\.\d+)$/.test(m)) { return { bad: field + " holds numbers. \u201c" + s + "\u201d is not a number, so type it in digits, or press Esc." }; }
      return { v: size === "Long Integer" ? whole(Number(m)) : Number(m) };
    }
    if (type === "date") {
      s = s.replace(/^[a-z]+day,?\s+/i, "");   // the name of the day in a Long Date
      m = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(s);
      if (m) { m = [0, m[3], MONTHS[m[2] - 1] || "", m[1]]; } else { m = /^(\d{1,2})[\s\-\/.]+([a-z]{3})[a-z]*[\s\-\/.,]+(\d{4}|\d{2})$/i.exec(s); }
      n = m ? MONTHS.map(function (x) { return x.toLowerCase(); }).indexOf(m[2].toLowerCase()) : -1;
      if (n >= 0) {
        var y = +m[3] < 100 ? 2000 + +m[3] : +m[3], d = new Date(Date.UTC(y, n, +m[1]));
        if (d.getUTCDate() === +m[1] && d.getUTCMonth() === n) { return { v: d.toISOString().slice(0, 10) }; }
      }
      return { bad: field + " holds dates. Type a date like 5-Mar-2026, or press Esc." };
    }
    return type === "text" && s.length > (size || 255) ? { bad: field + " holds up to " + (size || 255) + " characters." } : { v: s };
  }
  function showValue(type, v, format, dec) {   // dec: Decimal Places (Access Intermediate)
    var more = MORE ? MORE.show(type, v, format, dec) : undefined;
    if (more !== undefined) { return more; }
    if (type === "yesno") { return v ? "Yes" : "No"; }
    if (v === null || v === undefined) { return ""; }
    if (format === "Fixed") { return v.toFixed(2); }
    if (format === "Standard") { return (v < 0 ? "-" : "") + commas(v); }
    if (type === "date" && format === "Long Date") { return WEEK[new Date(v + "T00:00:00Z").getUTCDay()] + ", " + +v.slice(8) + " " + LONG[+v.slice(5, 7) - 1] + " " + v.slice(0, 4); }
    if (type === "date" && format === "Medium Date") { return v.slice(8) + "-" + MONTHS[+v.slice(5, 7) - 1] + "-" + v.slice(2, 4); }
    if (type === "money") { return (v < 0 ? "-$" : "$") + commas(v); }
    if (type === "date") { return +v.slice(8) + "-" + MONTHS[+v.slice(5, 7) - 1] + "-" + v.slice(0, 4); }
    return String(v);
  }

  function shown(f, v) { return showValue(f.t, v, f.f, f.p); }
  function read(f, raw) { var x = readValue(f.t, raw, f.n, f.s); return f.im && !x.bad ? ADV.masked(f, x.v) : x; }

  // Good data. A field also has q: required, dv: default value, vr: validation rule, vt: validation text, li: the choices of a drop-down list (or null), lo: Limit to List
  var GOOD = ["q", "dv", "vr", "vt", "li", "lo", "p", "dc", "im"];   // p: decimal places, dc: "text" for a Yes/No field in a text box (both Access Intermediate)
  function withGood(from, to) { GOOD.forEach(function (k) { to[k] = from[k]; }); return to; }
  function today() { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function plainQuotes(s) { return tidy(s).replace(/[\u201c\u201d]/g, '"'); }

  /* A validation rule as Access writes it: >=0   Between 0 And 30   "Dog" Or "Cat"   In ("Dog", "Cat")   >=#1-Jan-2026#   <=Date()   Is Not Null   Not 5
     -> {test: function (value) -> true or false, text: the rule in neat form}, or {bad: what to tell the learner} */
  function parseRule(rule, type, field) {
    var s = plainQuotes(rule), toks = [], re = /\s*(?:"([^"]*)"|#([^#]*)#|(<=|>=|<>|[<>=(),;])|(-?(?:\d+\.?\d*|\.\d+))|([A-Za-z]\w*(?:\(\))?))/g, m, i = 0, end = 0;
    if (type === "date") { s = s.replace(/#[^#]*#|\b\d{1,2}[- \/][A-Za-z]{3,9}[- \/]\d{4}\b/g, function (x) { return x.charAt(0) === "#" ? x : "#" + x + "#"; }); }
    while ((m = re.exec(s)) && m.index === end) {
      end = re.lastIndex;
      toks.push(m[1] !== undefined ? ["s", m[1]] : m[2] !== undefined ? ["d", m[2]] : m[3] ? ["o", m[3]] : m[4] !== undefined ? ["n", m[4]] : ["w", m[5]]);
    }
    function no(why) { return new Error(why || "Access cannot read this rule. Write it like >=0 or Between 0 And 30."); }
    function word(w) { return !!toks[i] && toks[i][0] === "w" && same(toks[i][1], w); }
    function sign(o) { return !!toks[i] && toks[i][0] === "o" && toks[i][1] === o; }
    function take(ok) { if (!ok) { throw no(); } i++; }
    function value() {   // -> [function that gives the value, its text]
      var t = toks[i++], v;
      if (!t || t[0] === "o" || t[0] === "w" && /^(and|or|not|between|in|is|null)$/i.test(t[1])) { throw no(); }
      if (type === "number" || type === "money") { if (t[0] !== "n") { throw no(field + " holds numbers, so its rule needs numbers, such as >=0."); } v = Number(t[1]); return [function () { return v; }, String(v)]; }
      if (type === "date") {
        if (t[0] === "w" && /^date\(\)$/i.test(t[1])) { return [today, "Date()"]; }
        v = t[0] === "d" ? readValue("date", t[1], field) : { bad: 1 };
        if (v.bad || !v.v) { throw no(field + " holds dates, so its rule needs a date, such as >=#1-Jan-2026#."); }
        return [function () { return v.v; }, "#" + showValue("date", v.v) + "#"];
      }
      return [function () { return t[1].toLowerCase(); }, '"' + t[1] + '"'];
    }
    function prim() {
      var a, b, o, list;
      if (sign("(")) { i++; a = either(); take(sign(")")); return [a[0], "(" + a[1] + ")"]; }
      if (word("between")) {
        i++; a = value(); take(word("and")); b = value();
        return [function (v) { var x = a[0](), y = b[0](); return v >= (x < y ? x : y) && v <= (x < y ? y : x); }, "Between " + a[1] + " And " + b[1]];
      }
      if (word("in")) {
        i++; take(sign("(")); list = [value()];
        while (sign(",") || sign(";")) { i++; list.push(value()); }
        take(sign(")"));
        return [function (v) { return list.some(function (x) { return x[0]() === v; }); }, "In (" + list.map(function (x) { return x[1]; }).join(",") + ")"];
      }
      if (word("is")) { i++; o = word("not"); if (o) { i++; } take(word("null")); return [function (v) { return (v === null) !== o; }, "Is " + (o ? "Not " : "") + "Null", true]; }
      if (toks[i] && toks[i][0] === "o" && /[<>=]/.test(toks[i][1])) {
        o = toks[i++][1]; a = value();
        return [function (v) { var x = a[0](); return o === ">=" ? v >= x : o === "<=" ? v <= x : o === ">" ? v > x : o === "<" ? v < x : o === "=" ? v === x : v !== x; }, o + a[1]];
      }
      a = value();
      return [function (v) { return v === a[0](); }, a[1]];
    }
    function not() { var a; if (!word("not")) { return prim(); } i++; a = not(); return [function (v) { return !a[0](v); }, "Not " + a[1], a[2]]; }
    function join(next, w, all) {
      var list = [next()];
      while (word(w)) { i++; list.push(next()); }
      return list.length === 1 ? list[0] : [function (v) { return list[all ? "every" : "some"](function (x) { return v === null && !x[2] || x[0](v); }); }, list.map(function (x) { return x[1]; }).join(all ? " And " : " Or "), list.some(function (x) { return x[2]; })];
    }
    function both() { return join(not, "and", true); }
    function either() { return join(both, "or", false); }
    try {
      if (/=\s*[<>]/.test(s)) { throw no("The signs are the wrong way round. Type >= or <= with the = at the end."); }
      if (/[\u2264\u2265]/.test(s)) { throw no("Type two signs: >= for \u201cthis or more\u201d and <= for \u201cthis or less\u201d."); }
      if (!toks.length || tidy(s.slice(end))) { throw no(); }
      var all = either();
      if (i < toks.length) { throw no(); }
      return { test: function (v) { return v === null && !all[2] || all[0](typeof v === "string" && type !== "date" ? v.toLowerCase() : v); }, text: all[1] };   // an empty field breaks a rule only when the rule is about Null
    } catch (e) { return { bad: e.message }; }
  }
  /* Query criteria as Access reads them: "Dog"   Dog   >=5   <>"Cat"   Between 2 And 5   "Dog" Or "Cat"   Not "Dog"   Like "B*"   B*   In ("Dog","Cat")   #5-Mar-2026#   >=Date()   Is Null   Yes
     -> {test: function (value) -> true, false or null (not known, because the field is empty), text: the criteria as Access writes them, empty: true when there are none}, or {bad: what to tell the learner} */
  function parseCriteria(raw, type, field) {
    var s = plainQuotes(raw), toks = [], i = 0, end = 0, m, kind = type === "auto" || type === "money" ? "number" : type === "long" ? "text" : type;
    var re = /\s*(?:"([^"]*)"|#([^#]*)#|(<=|>=|<>|[<>=(),;])|([^\s"#<>=(),;]+(?:\(\))?))/g;
    if (!s) { return { empty: true, text: "", test: function () { return true; } }; }
    s = s.replace(/(^|[\s(=<>,])'([^']*)'(?=$|[\s),])/g, '$1"$2"');
    if (kind === "date") { s = s.replace(/#[^#]*#|\b\d{1,2}[- \/][A-Za-z]{3,9}[- \/]\d{4}\b|\b\d{1,2}:\d{2}(?::\d{2})?\b/g, function (x) { return x.charAt(0) === "#" ? x : "#" + x + "#"; }); }
    while ((m = re.exec(s)) && m.index === end) {
      end = re.lastIndex;
      toks.push([m[1] !== undefined ? "s" : m[2] !== undefined ? "d" : m[3] ? "o" : "w", m[1] !== undefined ? m[1] : m[2] !== undefined ? m[2] : m[3] || m[4], m.index + /^\s*/.exec(m[0])[0].length, end]);
    }
    function no(why) { return new Error(why || "Access cannot read these criteria. Write them like " + { text: '"Dog"', number: ">=5 or Between 2 And 5", date: "#5-Mar-2026# or >=#5-Mar-2026#", yesno: "Yes or No" }[kind] + "."); }
    function isKey(t) { return t[0] === "w" && /^(and|or|not|between|in|is|null|like)$/i.test(t[1]); }
    function word(w) { return !!toks[i] && toks[i][0] === "w" && same(toks[i][1], w); }
    function sign(o) { return !!toks[i] && toks[i][0] === "o" && toks[i][1] === o; }
    function take(ok) { if (!ok) { throw no(); } i++; }
    function known(f) { return function (v) { return v === null ? null : f(v); }; }   // an empty field is not equal, not different, not more and not less
    function value() {   // -> [function that gives the value, its text, the value as it was typed]
      var t = toks[i], v, from;
      if (!t || t[0] === "o" || isKey(t)) { throw no(); }
      i++;
      v = t[1];
      if (kind === "text") {
        if (t[0] === "d") { throw no(); }
        if (t[0] === "w") { from = t[2]; while (toks[i] && toks[i][0] === "w" && !isKey(toks[i])) { t = toks[i++]; } v = s.slice(from, t[3]); }   // two words with no quotation marks belong together
        return [function () { return v.toLowerCase(); }, '"' + v + '"', v];
      }
      if (kind === "number") {
        if (t[0] === "w" && /^[$\u00a3\u20ac]/.test(v)) { throw no("Type only the number, with no money sign, such as >50."); }
        if (t[0] !== "w" || !/^-?(\d+\.?\d*|\.\d+)$/.test(v)) { throw no("Data type mismatch: " + field + " holds numbers, so type digits with no quotation marks, such as 5 or >=5."); }
        return [function () { return Number(v); }, String(Number(v)), v];
      }
      if (kind === "yesno") {
        if (t[0] !== "w" || !/^(yes|no|true|false|on|off|-1|0)$/i.test(v)) { throw no("Data type mismatch: " + field + " is a Yes/No field, so type Yes or No with no quotation marks."); }
        from = /^(yes|true|on|-1)$/i.test(v);
        return [function () { return from; }, from ? "Yes" : "No", v];
      }
      if (t[0] === "w" && /^date\(\)$/i.test(v)) { return [today, "Date()", v]; }
      from = t[0] === "d" ? readValue("date", v, field) : { bad: 1 };
      if (from.bad || !from.v) { throw no(field + " holds dates. Type the month as a word, such as #5-Mar-2026#."); }
      return [function () { return from.v; }, "#" + showValue("date", from.v) + "#", v];
    }
    function like(v) {   // * any number of characters, ? one character, # one digit, [a-c] one of these
      if (kind !== "text") { throw no("Use Like with text fields. " + field + " needs a sign, such as >= or Between."); }
      var x = new RegExp("^" + v.replace(/\[!([^\]]*)\]|\[([^\]]+)\]|[\s\S]/g, function (c, not, set) { return not !== undefined ? "[^" + not.replace(/[\\\]^]/g, "\\$&") + "]" : set !== undefined ? "[" + set.replace(/[\\\]^]/g, "\\$&") + "]" : c === "*" ? "[\\s\\S]*" : c === "?" ? "[\\s\\S]" : c === "#" ? "\\d" : c.replace(/[.+^${}()|\\\/\[\]]/g, "\\$&"); }) + "$", "i");
      return [known(function (y) { return x.test(y); }), 'Like "' + v + '"'];
    }
    function prim() {
      var a, b, o, list;
      if (sign("(")) { i++; a = either(); take(sign(")")); return [a[0], "(" + a[1] + ")"]; }
      if (word("between")) {
        i++; a = value(); take(word("and")); b = value();
        return [known(function (v) { var x = a[0](), y = b[0](); return v >= (x < y ? x : y) && v <= (x < y ? y : x); }), "Between " + a[1] + " And " + b[1]];
      }
      if (word("in")) {
        i++; take(sign("(")); list = [value()];
        while (sign(",") || sign(";")) { i++; list.push(value()); }
        take(sign(")"));
        return [known(function (v) { return list.some(function (x) { return x[0]() === v; }); }), "In (" + list.map(function (x) { return x[1]; }).join(",") + ")"];
      }
      if (word("is") || word("null")) { o = false; if (word("is")) { i++; if (word("not")) { o = true; i++; } } take(word("null")); return empty(o); }
      if (word("like")) { i++; return kind === "text" ? like(value()[2]) : like(""); }
      if (toks[i] && toks[i][0] === "o" && /[<>=]/.test(toks[i][1])) {
        o = toks[i++][1]; a = value();
        return [known(function (v) { var x = a[0](); return o === ">=" ? v >= x : o === "<=" ? v <= x : o === ">" ? v > x : o === "<" ? v < x : o === "=" ? v === x : v !== x; }), o + a[1]];
      }
      a = value();
      return kind === "text" && /[*?]/.test(a[2]) ? like(a[2]) : [known(function (v) { return v === a[0](); }), a[1]];
    }
    function empty(not) { return [function (v) { return (v === null) !== not; }, "Is " + (not ? "Not " : "") + "Null"]; }
    function not() {
      var a;
      if (!word("not")) { return prim(); }
      i++;
      if (word("null")) { i++; return empty(true); }
      a = not();
      return [function (v) { var x = a[0](v); return x === null ? null : !x; }, "Not " + a[1]];
    }
    function join(next, w, all) {   // And: false when one is false. Or: true when one is true
      var list = [next()];
      while (word(w)) { i++; list.push(next()); }
      return list.length === 1 ? list[0] : [function (v) { var r = list.map(function (x) { return x[0](v); }); return r.indexOf(!all) >= 0 ? !all : r.indexOf(null) >= 0 ? null : all; }, list.map(function (x) { return x[1]; }).join(all ? " And " : " Or ")];
    }
    function both() { return join(not, "and", true); }
    function either() { return join(both, "or", false); }
    try {
      if (/=\s*[<>]/.test(s)) { throw no("The signs are the wrong way round. Type >= or <= with the = at the end."); }
      if (/[\u2264\u2265\u2260]/.test(s)) { throw no("Type two signs: >= for \u201cthis or more\u201d, <= for \u201cthis or less\u201d and <> for \u201cnot equal to\u201d."); }
      if ((s.match(/"/g) || []).length % 2) { throw no("One quotation mark is missing. Text needs one at each end, such as \"Dog\"."); }
      if (!toks.length || tidy(s.slice(end))) { throw no(); }
      var got = either();
      if (sign(",") || sign(";")) { throw no("For two values, type Or between them, not a comma."); }
      if (i < toks.length) { throw no(); }
      return { test: function (v) { return got[0](typeof v === "string" && kind === "text" ? v.toLowerCase() : v); }, text: got[1] };
    } catch (e) { return { bad: e.message }; }
  }
  function defaultValue(f) {   // the default value of a field -> {v: the value for a new record, text: as Design View shows it} or {bad}
    var s = plainQuotes(f.dv).replace(/^=\s*/, ""), r;
    if (!s || f.t === "auto") { return { v: f.t === "yesno" ? false : null, text: "", raw: "" }; }
    if (f.t === "date" && /^date\(\)$/i.test(s)) { return { v: today(), text: "Date()", raw: "Date()" }; }
    if (f.t === "text" || f.t === "long") { s = s.replace(/^"(.*)"$/, "$1"); }
    if (f.t === "date") { s = s.replace(/^#(.*)#$/, "$1"); }
    if (f.t === "yesno" && !/^(yes|no|true|false|on|off)$/i.test(s)) { return { bad: f.n + " is a Yes/No field, so its default value is Yes or No." }; }
    r = read(f, s);
    if (r.bad) { return { bad: "The default value does not fit this field. " + r.bad.replace(/, (so type it in digits, )?or press Esc\./, ".") }; }
    s = f.t === "yesno" ? (r.v ? "Yes" : "No") : f.t === "date" ? showValue("date", r.v) : String(r.v);
    return { v: r.v, text: f.t === "text" || f.t === "long" ? '"' + s + '"' : f.t === "date" ? "#" + s + "#" : s, raw: s };
  }
  function inList(f, v) { return (f.li || []).filter(function (x) { return same(x, v); })[0]; }
  function ruleProblem(f, v) {   // a value that breaks the validation rule: the validation text, or the message of Access when there is none
    var p = f.vr ? parseRule(f.vr, f.t, f.n) : null;
    return p && !p.bad && !p.test(v) ? f.vt || "This value breaks the validation rule of " + f.n + ": " + f.vr : "";
  }
  function valueProblem(f, v) {
    if (f.li && f.lo && v !== null && !inList(f, v)) { return "\u201c" + v + "\u201d is not in the list. Choose a value from the list of " + f.n + "."; }
    return ruleProblem(f, v);
  }
  function missing(t, row) { for (var i = 0; i < t.fields.length; i++) { if (t.fields[i].q && row.v[i] === null) { return i; } } return -1; }   // the first required field that is empty

  /* ---------- 2. The database as data ---------- */

  // A table: {name, fields: [{n: name, t: type, s: size, f: format, d: description, from: its place at the start (-1: new)}], key, rows: [{k: a number that never changes, from: its place at the start (-1: new), v: [values]}], next, unsaved, lock,
  // view: "design" in Design View, draft: the design while it is changed (a list of fields; id: its place in fields, pk: the primary key), added: made by the learner}
  function readTable(x) {
    var fields = x.fields.map(function (f, i) { return makeField(f[0], f[1] || "text", f[2], i); }), k = 0;
    var auto = fields.map(function (f) { return f.t; }).indexOf("auto");
    var rows = (x.rows || []).map(function (r, i) { return { k: ++k, from: i, v: fields.map(function (f, j) { return r[j] === undefined ? (f.t === "yesno" ? false : null) : r[j]; }) }; });
    var t = { name: x.name, first: x.name, fields: fields, key: x.key !== undefined ? [].concat(x.key).join(";") : (auto >= 0 ? fields[auto].n : ""), rows: rows, count: k, lock: x.lock || false, unsaved: !!x.unsaved,
      next: x.next || rows.reduce(function (m, r) { return auto >= 0 ? Math.max(m, r.v[auto] + 1) : m; }, 1) };
    if (x.sort) { t.srt = x.sort.map(function (y) { return [y[0], y[1] === "desc" ? -1 : 1]; }); }
    if (x.filter) { t.flt = {}; Object.keys(x.filter).forEach(function (n) { t.flt[n] = { op: "in", v: x.filter[n] }; }); t.fon = true; }
    if (x.sort || x.filter) { arrange(t); }
    if (x.view === "design") { toDesign(t); }
    return t;
  }

  /* Sort and filter. t.rows: the records you see, in the order you see them. t.hid: the records that a filter hides. t.srt: the sorts, the main one first: [[field name, 1 or -1]].
     t.flt: the filters, one for each field at most: {field name: {op, v}}. t.fon: the filters are on */
  function allRows(t) { return t.hid && t.hid.length ? t.rows.concat(t.hid) : t.rows; }
  function filters(t) { return Object.keys(t.flt || {}); }
  function compare(f, a, b) {   // the order in Access: empty values come first, capital letters do not matter, and a ticked box comes before an empty one
    if (a === null || b === null) { return a === b ? 0 : a === null ? -1 : 1; }
    if (f.t === "yesno") { return a === b ? 0 : a ? -1 : 1; }
    if (typeof a === "string") { a = a.toLowerCase(); b = b.toLowerCase(); }
    return a < b ? -1 : a > b ? 1 : 0;
  }
  function sortWords(f) { return f.t === "yesno" ? ["Selected to Cleared", "Cleared to Selected"] : f.t === "date" ? ["Oldest to Newest", "Newest to Oldest"] : f.t === "text" || f.t === "long" ? ["A to Z", "Z to A"] : ["Smallest to Largest", "Largest to Smallest"]; }
  var SELECT = { eq: "Equals", ne: "Does Not Equal", has: "Contains", no: "Does Not Contain", le: "Less Than or Equal To", ge: "Greater Than or Equal To" };
  function selectOps(f, v) { return v === null || f.t === "yesno" ? ["eq", "ne"] : f.t === "text" || f.t === "long" ? ["eq", "ne", "has", "no"] : ["eq", "ne", "le", "ge"]; }
  function selectWords(f, op, v) {   // a line in the menu of Selection
    if (f.t === "yesno") { return (op === "eq") === !!v ? "Is Selected" : "Is Not Selected"; }
    if (v === null) { return op === "eq" ? "Is Blank" : "Is Not Blank"; }
    return (f.t === "date" && op === "le" ? "On or Before" : f.t === "date" && op === "ge" ? "On or After" : SELECT[op]) + " " + (f.t === "text" || f.t === "long" ? '"' + v + '"' : shown(f, v));
  }
  function passes(f, v, x) {
    var c = x.op === "in" ? 0 : compare(f, v, x.v), low = v === null ? "" : String(v).toLowerCase();
    if (x.op === "in") { return x.v.some(function (w) { return compare(f, v, w) === 0; }); }
    if (x.op === "eq" || x.op === "ne") { return (c === 0) === (x.op === "eq"); }
    if (x.op === "has" || x.op === "no") { return (low.indexOf(String(x.v).toLowerCase()) >= 0) === (x.op === "has"); }
    return v !== null && (x.op === "le" ? c <= 0 : c >= 0);
  }
  function showsRow(t, r, but) { return filters(t).every(function (n) { return n === but || passes(t.fields[fieldAt(t, n)], r.v[fieldAt(t, n)], t.flt[n]); }); }   // but: leave out the filter of this field
  function arrange(t) {   // puts the records in order and hides those that do not pass. With no sort, the order is that of the primary key
    var list = allRows(t).slice(), key = t.key ? fieldAt(t, keyNames(t)[0]) : -1;
    list.sort(function (a, b) {
      for (var i = 0, s = t.srt || [], f, c; i < s.length; i++) { f = fieldAt(t, s[i][0]); c = compare(t.fields[f], a.v[f], b.v[f]) * s[i][1]; if (c) { return c; } }
      return key >= 0 && compare(t.fields[key], a.v[key], b.v[key]) || (a.from < 0) - (b.from < 0) || a.from - b.from || a.k - b.k;
    });
    t.hid = t.fon ? list.filter(function (r) { return !showsRow(t, r); }) : [];
    t.rows = t.fon ? list.filter(function (r) { return showsRow(t, r); }) : list;
  }
  function sortBy(t, name, dir) {   // a new sort becomes the main one, and the earlier sorts stay under it
    t.srt = [[name, dir]].concat((t.srt || []).filter(function (x) { return !same(x[0], name); }));
    arrange(t);
  }
  function filterBy(t, name, x) {   // x null: no filter on this field. A filter that was switched off does not come back with a new one
    var keep = t.fon ? t.flt : {}, out = {};
    Object.keys(keep).forEach(function (n) { if (n !== name) { out[n] = keep[n]; } });
    if (x) { out[name] = x; }
    t.flt = out;
    t.fon = filters(t).length > 0;
    arrange(t);
  }
  function plainView(t) { if (filters(t).length || t.srt && t.srt.length) { t.srt = []; t.flt = {}; t.fon = false; arrange(t); } }   // no sort and no filter
  // Find: the next field that matches, in the records you see. o: {what, f: the field (-1: all fields), match: whole, any or start}, after: [row, field] of the last one -> [row, field] or null
  function findNextIn(t, o, after) {
    var want = tidy(o.what).toLowerCase(), i, j;
    function hit(f, v) { return v !== null && [shown(f, v), String(v)].some(function (x) { x = x.toLowerCase(); return o.match === "any" ? x.indexOf(want) >= 0 : o.match === "start" ? x.indexOf(want) === 0 : x === want; }); }
    for (i = after ? after[0] : 0; i < t.rows.length; i++) {
      for (j = 0; j < t.fields.length; j++) {
        if ((o.f < 0 || o.f === j) && (!o.only || o.only.indexOf(j) >= 0) && !(after && i === after[0] && j <= after[1]) && t.fields[j].t !== "yesno" && hit(t.fields[j], t.rows[i].v[j])) { return [i, j]; }
      }
    }
    return null;
  }
  function makeField(n, type, x, from) { x = x || {}; return { n: n, t: type, s: x.size || (type === "text" ? 255 : type === "number" ? "Long Integer" : ""), f: x.format || (type === "money" ? "Currency" : ""), d: x.desc || "", from: from,
    q: !!x.required, dv: x.default || "", vr: x.rule || "", vt: x.message || "", li: x.list || null, lo: !!x.only, p: x.decimals, dc: x.control === "text" ? "text" : undefined, im: x.mask }; }

  // Design View. The learner changes a copy (draft), and saving puts it in the table
  function draftOf(t) { return t.fields.map(function (f, i) { return withGood(f, { id: i, n: f.n, t: f.t, s: f.s, f: f.f, d: f.d, from: f.from, pk: isKey(t, f.n) }); }); }
  function keyNames(t) { return t.key ? String(t.key).split(";") : []; }   // two names or more: a composite key (Access Advanced)
  function isKey(t, n) { return keyNames(t).some(function (k) { return same(k, n); }); }
  function blankField() { var x = makeField("", "text", null, -1); return withGood(x, { id: -1, n: "", t: "text", s: x.s, f: x.f, d: "", from: -1, pk: false }); }
  function toDesign(t) { if (t.fon) { t.fon = false; arrange(t); } t.view = "design"; t.draft = t.draft || draftOf(t); }
  function dirty(t) { return !!t.draft && (JSON.stringify(t.draft) !== JSON.stringify(draftOf(t)) || !!t.added && t.unsaved && t.draft.length > 0); }
  function toSheet(t) { t.view = ""; t.draft = null; }
  function newTable(st) {   // Create > Table Design
    var n = 1, t;
    while (tableOf(st, "Table" + n)) { n++; }
    t = { name: "Table" + n, first: "", fields: [], key: "", rows: [], count: 0, lock: false, unsaved: true, next: 1, added: true };
    toDesign(t);
    st.tabs.push(t);
    openIn(st, t.name);
    return t;
  }
  function retype(f, type) { var x = makeField(f.n, type, { desc: f.d }, f.from); f.t = type; f.s = x.s; f.f = x.f; f.p = f.dc = undefined; if (type !== "text") { f.li = null; f.lo = false; } if (type === "auto") { withGood(x, f); } }
  function convert(v, a, b) {   // a value when its field a becomes field b -> [the new value, true when a part is lost]
    var r, w;
    if (v === null || b.t === "auto") { return [b.t === "yesno" ? false : v, false]; }
    if (b.t === "text" || b.t === "long") { r = a.t === b.t ? v : showValue(a.t, v); w = b.t === "text" ? r.slice(0, b.s) : r; return [w, w !== r]; }
    if (a.t === "yesno" && b.t !== "yesno") { return b.t === "date" ? [null, true] : [v ? -1 : 0, false]; }
    if (b.t === "yesno") { return a.t === "yesno" ? [v, false] : typeof v === "number" ? [v !== 0, false] : /^(yes|true|on|no|false|off)$/i.test(v) ? [/^(yes|true|on)$/i.test(v), false] : [false, true]; }
    if (b.t === "date") { r = a.t === "date" ? { v: v } : typeof v === "number" ? { bad: 1 } : readValue("date", v, ""); }
    else { r = a.t === "date" ? { bad: 1 } : readValue(b.t, String(v), "", b.s); }
    return r.bad ? [null, true] : [r.v, typeof v === "number" && r.v !== v];
  }
  function losses(t) {   // the values that saving this design cuts or removes
    var out = [];
    t.rows.forEach(function (r) { t.draft.forEach(function (f) { if (f.id >= 0 && convert(r.v[f.id], t.fields[f.id], f)[1]) { out.push(showValue(t.fields[f.id].t, r.v[f.id])); } }); });
    return out;
  }
  function fieldNameProblem(list, i) {
    var n = list[i].n;
    if (!n) { return "This field has no name. Type a Field Name."; }
    if (n.length > 64 || /[.!`\[\]]/.test(n)) { return "A field name can have up to 64 characters, and none of these: . ! ` [ ]"; }
    return list.some(function (f, k) { return k !== i && same(f.n, n); }) ? "There is already a field called " + n + ". Each field needs its own name." : "";
  }
  function designProblem(t) {   // {i: the field, bad: what to tell the learner}, or null when the design can be saved
    var i, p, seen = {}, d = t.draft;
    if (!d.length) { return { i: 0, bad: "A table needs at least one field. Type a Field Name first." }; }
    for (i = 0; i < d.length; i++) { p = fieldNameProblem(d, i); if (p) { return { i: i, bad: p }; } }
    for (i = 0; i < d.length; i++) {   // a rule or a default value that Access cannot read
      p = d[i].vr ? parseRule(d[i].vr, d[i].t, d[i].n).bad : "";
      if (p) { return { i: i, bad: p, part: "vr" }; }
      p = defaultValue(d[i]).bad;
      if (p) { return { i: i, bad: p, part: "dv" }; }
    }
    p = d.filter(function (f) { return f.pk; });
    if (p.length > 1) {   // a composite key: the values together must be different in every record
      return t.rows.some(function (r) { var k = p.map(function (f) { return f.id < 0 ? null : convert(r.v[f.id], t.fields[f.id], f)[0]; }), w = JSON.stringify(k).toLowerCase(), no = k.indexOf(null) >= 0 || seen[w]; seen[w] = 1; return no; }) ? { i: d.indexOf(p[0]), bad: p.map(function (f) { return f.n; }).join(" and ") + " cannot be the primary key together: two records have the same pair of values, or a value is empty." } : null;
    }
    for (i = 0; i < d.length && !d[i].pk; i++) { /* the primary key */ }
    if (i === d.length || d[i].t === "auto") { return null; }
    p = t.rows.some(function (r) {
      var v = d[i].id < 0 ? null : convert(r.v[d[i].id], t.fields[d[i].id], d[i])[0], k = String(v).toLowerCase();
      if (v === null || seen["k" + k]) { p = v; return true; }
      seen["k" + k] = 1;
      return false;
    });
    return p ? { i: i, bad: d[i].n + " cannot be the primary key: two records have the same value, or a record has none. Choose a different field." } : null;
  }
  function applyDesign(t, name, st) {   // the draft becomes the design of the table, and the records follow
    plainView(t);
    var d = t.draft, old = t.fields, auto = d.map(function (f) { return f.t; }).indexOf("auto"), fresh = auto >= 0 && (d[auto].id < 0 || old[d[auto].id].t !== "auto");
    t.rows.forEach(function (r, i) { r.v = d.map(function (f, j) { return j === auto && fresh ? i + 1 : f.id < 0 ? (f.t === "yesno" ? false : null) : convert(r.v[f.id], old[f.id], f)[0]; }); });
    st.rel.forEach(function (r) { [["a", "af"], ["b", "bf"]].forEach(function (x) { var id = same(r[x[0]], t.name) ? fieldAt(t, r[x[1]]) : -1, f = d.filter(function (y) { return y.id === id; })[0]; if (id >= 0 && f) { r[x[1]] = f.n; } }); });   // a new name for a field of a relationship
    t.fields = d.map(function (f) { return withGood(f, { n: f.n, t: f.t, s: f.s, f: f.f, d: f.d, from: f.from }); });
    t.key = d.filter(function (f) { return f.pk; }).map(function (f) { return f.n; }).join(";");
    if (fresh) { t.next = t.rows.length + 1; }
    if (name) { renameIn(st, t, name); }
    t.draft = draftOf(t);
  }
  function newRules(t) {   // are there new rules, or fields that are required now, that the old records may break?
    return t.rows.length > 0 && t.draft.some(function (f) { var o = f.id < 0 ? { q: false, vr: "" } : t.fields[f.id]; return f.q && !o.q || f.vr && f.vr !== o.vr; });
  }
  function broken(t) {   // the records that break a rule or miss a required value: ["Misty: Age"]
    var out = [];
    t.rows.forEach(function (r) { t.fields.forEach(function (f, i) { if (f.q && r.v[i] === null || ruleProblem(f, r.v[i])) { out.push(nameOf(t, r) + ": " + f.n + (r.v[i] === null ? " is empty" : " is " + shown(f, r.v[i]))); } }); });
    return out;
  }

  // Import a text file. The file is a list of lines, each a list of values
  function splitCsv(text, sep) {
    return String(text).replace(/\r/g, "").split("\n").filter(function (l) { return l.trim() !== ""; }).map(function (l) {
      var out = [""], q = false, i, c;
      for (i = 0; i < l.length; i++) { c = l.charAt(i); if (c === '"') { if (q && l.charAt(i + 1) === '"') { out[out.length - 1] += c; i++; } else { q = !q; } } else if (c === sep && !q) { out.push(""); } else { out[out.length - 1] += c; } }
      return out.map(tidy);
    });
  }
  var SLASH = /^(\d{1,2})[\/.](\d{1,2})[\/.](\d{4})$/;
  function slashDate(s, order) {   // "25/3/2027" read with the date order DMY or MDY -> "2027-03-25", or "" when there is no such date
    var m = SLASH.exec(tidy(s)), d, mo, x;
    if (!m) { return ""; }
    d = +m[order === "DMY" ? 1 : 2]; mo = +m[order === "DMY" ? 2 : 1];
    x = new Date(Date.UTC(+m[3], mo - 1, d));
    return x.getUTCDate() === d && x.getUTCMonth() === mo - 1 ? x.toISOString().slice(0, 10) : "";
  }
  function guessType(list, order) {
    var full = list.filter(function (x) { return x !== ""; });
    if (order && full.length && full.filter(function (x) { return slashDate(x, order); }).length * 2 > full.length) { return "date"; }
    function all(type) { return full.length > 0 && full.every(function (x) { return !readValue(type, x, "").bad; }); }
    return all("number") ? "number" : all("date") ? "date" : "text";
  }
  /* o: {file: {name, text}, sep, head: the first row has the field names, to: a table that is there, or name: a new table, key: Access adds a primary key}
     Access Intermediate also gives: order: "DMY" or "MDY", cols: [{name, type, size, skip}] for the columns of the file, keyName: the learner's own primary key
     -> {t: the table, added: how many records, first: the place of the first one, notes: [what went wrong in which row]} or {bad: why nothing was imported} */
  function importFile(st, o) {
    var lines = splitCsv(o.file.text, o.sep || ","), names = o.head ? lines.shift() : (lines[0] || []).map(function (x, i) { return "Field" + (i + 1); }), t = o.to ? tableOf(st, o.to) : null, at, notes = [], first, lost;
    if (!lines.length) { return { bad: "There are no records in this file." }; }
    if (t && t.fon) { t.fon = false; arrange(t); }
    if (t) {
      if (!o.head && names.length !== t.fields.length) { return { bad: "The file has " + names.length + (names.length === 1 ? " column" : " columns") + " and " + t.name + " has " + t.fields.length + " fields, so Access does not know what goes where. Go back and tick First Row Contains Field Names." }; }
      at = names.map(function (n, i) { return o.head ? fieldAt(t, n) : i; });
      if (at.indexOf(-1) >= 0) { return { bad: "There is no field called \u201c" + names[at.indexOf(-1)] + "\u201d in " + t.name + ". The names in the file must match the names in the table." }; }
    } else {
      t = newTable(st);
      renameIn(st, t, o.name);
      var cols = o.cols || importCols(names, lines, o.order), used = {};
      for (var c = 0; c < cols.length; c++) {
        if (cols[c].skip) { continue; }
        var wrong = badName(cols[c].name) || (used[cols[c].name.toLowerCase()] ? "Two fields have the name " + cols[c].name + "." : "");
        if (wrong) { st.tabs.splice(st.tabs.indexOf(t), 1); closeIn(st, o.name); return { bad: wrong }; }
        used[cols[c].name.toLowerCase()] = true;
      }
      var n = 0;
      at = cols.map(function (x) { return x.skip ? -1 : n++; });
      t.fields = cols.filter(function (x) { return !x.skip; }).map(function (x) { return makeField(x.name, x.type, x.size ? { size: x.size } : null, -1); });
      if (o.keyName) {
        var k = fieldAt(t, o.keyName);
        if (k < 0) { st.tabs.splice(st.tabs.indexOf(t), 1); closeIn(st, o.name); return { bad: "Choose a field for the primary key." }; }
        t.key = t.fields[k].n;
      } else if (o.key) { t.fields.unshift(makeField("ID", "auto", null, -1)); t.key = "ID"; at = at.map(function (i) { return i < 0 ? i : i + 1; }); }
      toSheet(t);
    }
    first = t.rows.length;
    var errors = [];
    lines.forEach(function (l, k) {
      var row = newRecord(t), why = "", rowName = "Row " + (k + (o.head ? 2 : 1));
      at.forEach(function (f, i) {
        if (f < 0) { return; }
        var raw = l[i] || "", day = o.order && t.fields[f].t === "date" && SLASH.test(raw) ? slashDate(raw, o.order) : "";
        var x = day ? { v: day } : read(t.fields[f], raw);
        if (x.bad) { errors.push(["Type Conversion Failure", t.fields[f].n, k + 1]); }
        row.v[f] = x.bad ? null : x.v;
        if (x.bad) { notes.push(rowName + ", " + t.fields[f].n + ": \u201c" + l[i] + "\u201d is the wrong type, so the field is empty."); }
      });
      lost = missing(t, row);
      if (lost >= 0) { why = t.fields[lost].n + ": a required field is empty."; }
      t.fields.forEach(function (f, i) { if (!why && ruleProblem(f, row.v[i])) { why = f.n + ": " + shown(f, row.v[i]) + " breaks the validation rule."; } });
      if (!why && keyProblem(t, row)) { why = keyNames(t).join(" and ") + ": the primary key is empty or there already."; }
      if (why) { notes.push(rowName + ", " + why + " This record is not imported."); t.next -= t.fields.some(function (f) { return f.t === "auto"; }) ? 1 : 0; } else { t.rows.push(row); }
    });
    if (o.order && errors.length) { addErrors(st, t.name + "_ImportErrors", errors); }
    openIn(st, t.name);
    st.cur[t.name] = Math.min(first, Math.max(0, t.rows.length - 1));
    return { errors: o.order && errors.length ? t.name + "_ImportErrors" : "", t: t, added: t.rows.length - first, first: first, notes: notes };
  }
  function importCols(names, lines, order) {   // the names and types that Access suggests
    return names.map(function (n, i) {
      var col = lines.map(function (l) { return l[i] || ""; }), type = guessType(col, order);
      return { name: n, type: type, size: type === "number" && col.some(function (x) { return /\.\d/.test(x); }) ? "Double" : "", skip: false };
    });
  }
  function addErrors(st, name, list) {
    var t = newTable(st);
    renameIn(st, t, name);
    t.fields = [makeField("Error", "text", null, -1), makeField("Field", "text", null, -1), makeField("Row", "number", null, -1)];
    toSheet(t);
    t.unsaved = false;
    list.forEach(function (x) { var row = newRecord(t); row.v = x.slice(); t.rows.push(row); });
    closeIn(st, name);
  }
  function startState(base) {
    if (other(base)) { return other(base).start(base); }
    if (ADV) { ADV.turn(base && base.adv); }
    var tabs = ((base && base.tables) || []).map(readTable), open = !base || base.open === undefined ? [tabs[0] && tabs[0].name] : [].concat(base.open || []);
    var st = { tabs: tabs, open: open.filter(Boolean), act: open[0] || "", cur: {}, on: !(base && base.bar), file: { name: (base && base.file) || "Database1", folder: (base && base.save && base.save.folder) || (base && base.save && base.save.folders || [])[0] || "", again: false } };
    st.more = !!(base && MORE && (base.reportMore || base.labels)); st.fmore = !!(base && MORE && base.formMore);
    if (adv()) { st.adv = true; st.pv = {}; st.exp = []; st.mn = (base.menus || []).map(function (m) { return JSON.parse(JSON.stringify(m)); }); ADV.now(st); }
    st.rel = (base && base.relations || []).map(function (x) { return { a: x[0], af: x[1], b: x[2], bf: x[3], e: !!x[4] }; });   // first, because a report can use a query on two tables
    st.qs = (base && base.query && base.queries || []).map(readQuery);
    st.fs = (base && base.form && base.forms || []).map(function (x) { return readForm(st, x); });
    st.rs = (base && base.report && base.reports || []).map(function (x) { return readReport(st, x); });
    st.pdf = null;
    st.rsee = tabs.map(function (t) { return t.name; }).filter(function (n) { return Array.isArray(base && base.relate) && base.relate.indexOf(n) >= 0 || st.rel.some(function (r) { return r.a === n || r.b === n; }); });
    if (st.act && base && base.at) { st.cur[(formOf(st, st.act) || { of: st.act }).of] = base.at - 1; }
    return st;
  }
  /* Forms that can be used and changed ("form": true). st.fs: [{name, of: the table, title, lay: "columnar" or "tabular", box: [{f: field name, l: label, w: width in characters}], view: "layout" or "form",
     unsaved, added: made by the learner, saved: the design as it was saved}]. A form has no data of its own: in Form View the learner works in the records of the table, and the table and the form have the same current record */
  function newBox(f, x) { x = x || {}; return { f: f.n, l: x.label || f.n, w: x.width || { text: 20, long: 30, date: 14, yesno: 4 }[f.t] || 10, c: x.control === "text" ? undefined : x.control, li: x.list }; }
  function fkey(f) { return JSON.stringify(f.rep ? [f.title, f.box, f.grp, f.sort, f.tot, f.land].concat(f.m ? [f.m, f.lay, f.lab || 0] : []) : [f.title, f.lay, f.box].concat(f.m ? [f.m] : [])); }
  function readForm(st, x) {
    var t = tableOf(st, x.of), f = { name: x.name, of: t.name, title: x.title || x.name, lay: x.layout || "columnar", box: (x.boxes || t.fields.map(function (y) { return y.n; })).map(function (b) { b = [].concat(b); return newBox(t.fields[fieldAt(t, b[0])], b[1]); }), view: x.view || "form", unsaved: !!x.unsaved, added: !!x.unsaved, saved: "" };
    if (st.fmore) { f.m = Object.assign({ font: "Calibri", title: 14, labels: 11, boxes: 11, gap: 0 }, x.style); if (adv()) { ADV.readForm(f, x.style); } }
    f.saved = x.unsaved ? "" : fkey(f);
    return f;
  }
  function formOf(st, name) { return (st.fs || []).filter(function (f) { return same(f.name, name); })[0] || null; }
  function fdirty(f) { return f.unsaved || fkey(f) !== f.saved; }
  function newForm(st, of, x) {   // Create > Form: every field of the table. The wizard gives x: {boxes, layout, title}
    var n = 1, f;
    while (nameTaken(st, "Form" + n)) { n++; }
    f = readForm(st, { name: "Form" + n, of: of, title: x && x.title || of, boxes: x && x.boxes, layout: x && x.layout, view: x ? "form" : "layout", unsaved: true });
    if (!x) { f.box.forEach(function (b) { if (b.w > 4) { b.w = 24; } }); }   // the Form tool makes all the boxes equally wide
    st.fs.push(f);
    openIn(st, f.name);
    return f;
  }
  function putBack(f, key) { var x = JSON.parse(key); f.title = x[0]; if (f.rep) { f.box = x[1]; f.grp = x[2]; f.sort = x[3]; f.tot = x[4]; f.land = x[5]; if (x[6]) { f.m = x[6]; f.lay = x[7]; f.lab = x[8] || null; } } else { f.lay = x[1]; f.box = x[2]; if (x[3]) { f.m = x[3]; } } }   // an earlier design
  function keepForm(st, f, name) { if (name) { if (st.pdf && st.pdf.r === f.name) { st.pdf.r = name; } renameIn(st, f, name); } f.unsaved = false; f.saved = fkey(f); }
  function dropForm(st, f) {   // closed without saving
    closeIn(st, f.name);
    var list = f.rep ? st.rs : st.fs;
    if (f.unsaved) { list.splice(list.indexOf(f), 1); return; }
    putBack(f, f.saved);
    f.view = f.rep ? "report" : "form";
  }
  function boxNeeds(t, b) { var i = fieldAt(t, b.f); return t.fields[i].t === "yesno" ? 0 : allRows(t).reduce(function (m, r) { return Math.max(m, shown(t.fields[i], r.v[i]).length); }, 0); }   // the characters of the longest value
  /* Reports that can be changed ("report": true). st.rs: [{rep: true, name, of: a table or a query, title, box: the columns, as the boxes of a form, grp: the field of the groups or "", sort: [[field, 1 or -1]], tot: [[field, "Sum" or "Count Records"]],
     land: landscape, view: "report", "layout" or "preview", unsaved, added, saved}]. st.pdf: the last PDF: {n: file name, r: the report, k: its design then}. A report reads its records each time it is drawn, and never changes them */
  var PAPER = { false: 72, true: 108 }, LINES = { false: 42, true: 26 };   // what fits between the margins of an A4 page, upright (land false) and on its side: characters and lines
  function newCell(f, x) { x = x || {}; return { f: f.n, l: x.label || f.n, w: x.width || Math.max(f.n.length, { text: 16, long: 26, date: 12, money: 10, yesno: 6 }[f.t] || 8), a: x.align, fm: x.format, p: x.decimals }; }
  function readReport(st, x) {
    var r = { rep: true, name: x.name, of: x.of, title: x.title || x.name, grp: x.group || "", sort: (x.sort || []).map(function (y) { return [y[0], y[1] === "desc" ? -1 : 1]; }), tot: (x.totals || []).map(function (y) { return y.slice(); }), land: !!x.landscape, view: x.view || "report", unsaved: !!x.unsaved, added: !!x.unsaved, saved: "" }, t;
    t = srcOf(st, r);
    r.of = t.name;
    r.box = (x.columns || t.fields.map(function (y) { return y.n; })).map(function (b) { b = [].concat(b); return newCell(t.fields[fieldAt(t, b[0])], b[1]); });
    if (st.more) { MORE.readReport(r, x); }
    r.saved = x.unsaved ? "" : fkey(r);
    return r;
  }
  function repOf(st, name) { return (st.rs || []).filter(function (r) { return same(r.name, name); })[0] || null; }
  function srcOf(st, r) { var t = tableOf(st, r.of), q = t ? null : queryOf(st, r.of), x = q && runQuery(st, q); return t || (x && !x.bad ? x : { name: r.of, fields: [], rows: [] }); }   // the record source: the table, or the query as it runs now
  function newReport(st, of, x) {   // Create > Report: every field, all the columns equally wide. The wizard gives x: {columns, group, sort, landscape, title}, and makes the columns fit the page
    var n = 1, r, t, sum;
    while (nameTaken(st, "Report" + n)) { n++; }
    r = readReport(st, { name: "Report" + n, of: of, title: x && x.title || of, columns: x && (x.group ? [x.group].concat(x.columns.filter(function (c) { return c !== x.group; })) : x.columns), group: x && x.group, sort: x && x.sort, landscape: x && x.landscape, layout: x && x.layout, view: x ? "preview" : "layout", unsaved: true });
    t = srcOf(st, r);
    r.box.forEach(function (b) { b.w = x ? Math.max(4, colNeeds(st, r, b, t)) : Math.max(12, b.l.length); });
    if (x && repWide(r) > PAPER[r.land]) { sum = r.box.reduce(function (m, b) { return m + b.w; }, 0); r.box.forEach(function (b) { b.w = Math.max(4, Math.floor(b.w * (PAPER[r.land] - 2 * r.box.length) / sum)); }); }
    st.rs.push(r);
    openIn(st, r.name);
    return r;
  }
  function repWide(r) { return r.lay === "columnar" ? r.box.reduce(function (m, b) { return Math.max(m, b.l.length); }, 0) + r.box.reduce(function (m, b) { return Math.max(m, b.w); }, 0) + 4 : r.box.reduce(function (m, b) { return m + b.w + 2; }, 0); }
  function repAcross(r) { return Math.max(1, Math.ceil(repWide(r) / PAPER[r.land])); }   // how many pages lie next to each other
  function isNum(f) { return f.t === "number" || f.t === "money" || f.t === "auto"; }
  function totalText(t, j, how, rows) { return how === "Sum" ? shown(t.fields[j], Math.round(rows.reduce(function (m, r) { return m + (r.v[j] || 0); }, 0) * 1e4) / 1e4) : String(rows.length); }
  function dressed(t, b) { var f = t.fields[fieldAt(t, b.f)]; return f && (b.fm !== undefined || b.p !== undefined) ? Object.assign({}, f, { f: b.fm !== undefined ? b.fm : f.f, p: b.p !== undefined ? b.p : f.p }) : f; }   // the field with the format of its column on the report
  function repLines(st, r, t) {   // -> [{k: "group", "row", "sub" (the totals of a group) or "end" (the grand totals), c: the text of each column}]
    var at = r.box.map(function (b) { return fieldAt(t, b.f); }), g = r.grp ? fieldAt(t, r.grp) : -1, by = (g < 0 ? [] : [[r.grp, 1]]).concat(r.sort).map(function (x) { return [fieldAt(t, x[0]), x[1]]; }).filter(function (x) { return x[0] >= 0; }), out = [], group = [], now = null, ends = r.m && r.m.gf && r.m.gf.length;
    var rows = allRows(t).map(function (x, i) { return { v: x.v, i: i }; }).sort(function (a, b) { for (var i = 0, c; i < by.length; i++) { c = compare(t.fields[by[i][0]], a.v[by[i][0]], b.v[by[i][0]]) * by[i][1]; if (c) { return c; } } return a.i - b.i; });
    function totals(kind, list) { if (r.tot.length) { out.push({ k: kind, c: at.map(function (j, n) { return r.tot.filter(function (x) { return same(x[0], r.box[n].f); }).map(function (x) { return [x[1] === "Sum" ? "Sum" : "Count", totalText(t, j, x[1], list)]; }); }) }); } }
    rows.forEach(function (x, i) {
      if (g >= 0 && (!i || compare(t.fields[g], x.v[g], rows[i - 1].v[g]))) {
        if (group.length) { totals("sub", group); if (ends) { out.push({ k: "gf", rows: group, c: [] }); } }
        group = now = [];
        out.push({ k: "group", rows: now, c: at.map(function (j) { return j === g ? shown(t.fields[g], x.v[g]) || "(empty)" : ""; }) });
      }
      group.push(x);
      out.push({ k: "row", c: at.map(function (j, n) { return j === g ? "" : shown(dressed(t, r.box[n]), x.v[j]); }) });
    });
    if (g >= 0 && group.length) { totals("sub", group); if (ends) { out.push({ k: "gf", rows: group, c: [] }); } }
    totals("end", rows);
    return out;
  }
  function colNeeds(st, r, b, t) {   // the characters that a column needs: its heading, its longest value and its totals
    var n = r.box.indexOf(b);
    return repLines(st, r, t || srcOf(st, r)).reduce(function (m, l) { var c = l.c[n]; return Math.max(m, c === undefined ? 0 : typeof c === "string" ? c.length : c.reduce(function (k, x) { return Math.max(k, x[1].length); }, 0)); }, b.l.length);
  }
  function repHtml(st, r, mode) {   // mode "report": one long page. "layout": the same, with a line where the page ends. "preview": pages, as they come out of the printer
    if (r.m) { return MORE.repHtml(st, r, mode); }
    var t = srcOf(st, r), lines = repLines(st, r, t), kinds = r.box.map(function (b) { var f = t.fields[fieldAt(t, b.f)]; return !f ? "" : isNum(f) || f.t === "date" ? " is-num" : ""; }), wide = repWide(r), cap = PAPER[r.land], out = "", page = [], used = 6, pages = [];
    function cell(tag, n, inner) { return "<" + tag + ' class="acc-rc' + kinds[n] + '" data-c="' + n + '"' + (tag === "th" ? ' scope="col"' : "") + ">" + inner + "</" + tag + ">"; }
    function value(s, n) { return escHtml(kinds[n] && s.length > r.box[n].w ? new Array(r.box[n].w + 1).join("#") : s); }   // a number or a date that does not fit
    function table(list) {
      return '<table class="acc-rt" style="width:' + wide + 'ch"><colgroup>' + r.box.map(function (b) { return '<col style="width:' + (b.w + 2) + 'ch">'; }).join("") + "</colgroup><thead><tr>" + r.box.map(function (b, n) { return cell("th", n, escHtml(b.l)); }).join("") + "</tr></thead><tbody>"
        + list.map(function (l) { return '<tr class="acc-r-' + l.k + '">' + l.c.map(function (c, n) { return cell("td", n, typeof c === "string" ? value(c, n) : c.map(function (x) { return '<small class="acc-rword">' + x[0] + '</small><span class="acc-rsum">' + value(x[1], n) + "</span>"; }).join("")); }).join("") + "</tr>"; }).join("") + "</tbody></table>";
    }
    var title = '<p class="acc-rtitle">' + escHtml(r.title) + "</p>";
    if (!r.box.length) { return '<div class="acc-rep">' + title + '<p class="acc-none">This report has no columns.</p></div>'; }
    if (mode !== "preview") { return '<div class="acc-rep">' + title + '<div class="acc-rbody">' + table(lines) + (mode === "layout" ? '<span class="acc-redge" style="left:' + cap + 'ch"></span>' : "") + "</div></div>"; }
    lines.forEach(function (l, i) {   // a new page when the lines are full. The heading of a group does not stay alone at the bottom
      var size = l.k === "row" || l.k === "group" ? 1 : 2 * Math.max(1, l.c.reduce(function (m, c) { return Math.max(m, c.length); }, 0));
      if (page.length && used + size + (l.k === "group" ? 1 : 0) > LINES[r.land]) { pages.push(page); page = []; used = 2; }
      page.push(l);
      used += size;
    });
    pages.push(page);
    pages.forEach(function (list, p) {
      for (var x = 0, across = repAcross(r); x < across; x++) {
        out += '<div class="acc-page' + (r.land ? " is-land" : "") + '" role="group" aria-label="Page ' + (p * across + x + 1) + ' of ' + pages.length * across + '"><div class="acc-pagein" style="width:' + cap + 'ch"><div style="margin-left:-' + x * cap + 'ch;width:' + Math.max(wide, cap) + 'ch">' + (p ? "" : title) + table(list) + '</div></div><p class="acc-pageno">Page ' + (p * across + x + 1) + " of " + pages.length * across + "</p></div>";
      }
    });
    return '<div class="acc-pages">' + out + "</div>";
  }
  /* Relationships. st.rel: [{a: the table on the one side, af: its field, b: the table on the many side, bf: its field, e: referential integrity}]. st.rsee: the tables that are in the Relationships window */
  var REL = "Relationships";
  function relType(f) { return f.t === "auto" ? "number Long Integer" : f.t === "number" ? "number " + f.s : f.t; }   // an AutoNumber goes with a Long Integer
  function relKind(st, r) {   // the words of Access
    var x = same(tableOf(st, r.a).key, r.af), y = same(tableOf(st, r.b).key, r.bf);
    return x && y ? "One-To-One" : x || y ? "One-To-Many" : "Indeterminate";
  }
  function oneFirst(st, r) { return !same(tableOf(st, r.a).key, r.af) && same(tableOf(st, r.b).key, r.bf) ? { a: r.b, af: r.bf, b: r.a, bf: r.af, e: r.e } : r; }   // it does not matter from which side you drag
  function partners(st, r, v) { var t = tableOf(st, r.b), f = fieldAt(t, r.bf); return v === null ? [] : allRows(t).filter(function (x) { return x.v[f] !== null && same(x.v[f], v); }); }   // the records on the many side
  function hasOne(st, r, v) { var t = tableOf(st, r.a), f = fieldAt(t, r.af); return allRows(t).some(function (x) { return x.v[f] !== null && same(x.v[f], v); }); }
  function relBad(st, r, old) {   // why this relationship cannot be made. old: the one that it takes the place of
    var x = tableOf(st, r.a), y = tableOf(st, r.b), f = x.fields[fieldAt(x, r.af)], g = y.fields[fieldAt(y, r.bf)], j;
    if (x === y) { return "Choose two different tables."; }
    if (!f || !g) { return "Choose a field in each table."; }
    if (oneFirst(st, r) !== r) { return relBad(st, oneFirst(st, r), old); }
    if (relType(f) !== relType(g)) { return "The two fields must hold the same kind of data. " + r.a + "." + f.n + " is " + (f.t === g.t ? f.s : TYPES[f.t]) + ", and " + r.b + "." + g.n + " is " + (f.t === g.t ? g.s : TYPES[g.t]) + "."; }
    if (st.rel.some(function (o) { return o !== old && (same(o.a, r.a) && same(o.b, r.b) || same(o.a, r.b) && same(o.b, r.a)); })) { return "These two tables are linked already. Change that relationship, or delete it first."; }
    if (!r.e) { return ""; }
    if (relKind(st, r) === "Indeterminate") { return "Referential integrity needs a primary key on one side. Choose the primary key of one of the tables."; }
    j = fieldAt(y, r.bf);
    return allRows(y).some(function (o) { return o.v[j] !== null && !hasOne(st, r, o.v[j]); }) ? "Some records in " + r.b + " have a value in " + r.bf + " that is not in " + r.a + ". Correct them first, then try again." : "";
  }
  function relProblem(st, t, v, was) {   // referential integrity, when a record is saved. v: its values, was: its values before (null: a new record) -> {f: the field, bad} or null
    for (var i = 0, r, f; i < st.rel.length; i++) {
      r = st.rel[i];
      if (!r.e) { continue; }
      f = fieldAt(t, r.bf);
      if (same(r.b, t.name) && v[f] !== null && !hasOne(st, r, v[f])) { return { f: f, bad: "There is no record in " + r.a + " with the " + r.af + " " + v[f] + ", so this record cannot be saved. Type one that is in " + r.a + "." }; }
      f = fieldAt(t, r.af);
      if (same(r.a, t.name) && was && !same(was[f], v[f]) && partners(st, r, was[f]).length) { return { f: f, bad: "The table " + r.b + " has records with this " + r.bf + ", so you cannot change it here." }; }
    }
    return null;
  }
  function keptBy(st, t, row) {   // why a record cannot be deleted
    var r = st.rel.filter(function (x) { return x.e && same(x.a, t.name) && partners(st, x, row.v[fieldAt(t, x.af)]).length; })[0], n = r ? partners(st, r, row.v[fieldAt(t, r.af)]).length : 0;
    return r ? nameOf(t, row) + " still has " + n + (n === 1 ? " record" : " records") + " in the table " + r.b + ", so Access cannot delete this record." : "";
  }
  function relDesign(st, t) {   // a field of a relationship cannot go away or change its type -> {i, bad} or null
    var out = null;
    st.rel.forEach(function (r) {
      var n = same(r.a, t.name) ? r.af : same(r.b, t.name) ? r.bf : "", id = n ? fieldAt(t, n) : -1, i = t.draft.map(function (f) { return f.id; }).indexOf(id), f = t.draft[i];
      if (id >= 0 && (!f || relType(f) !== relType(t.fields[id]) || r.e && same(r.a, t.name) && !f.pk)) { out = out || { i: Math.max(0, i), bad: n + " is part of a relationship. Delete the relationship first, or put the field back as it was." }; }
    });
    return out;
  }
  function seeTable(st, n) { if (st.rsee.indexOf(n) < 0) { st.rsee.push(n); } }
  function putRel(st, r, old) { r = oneFirst(st, r); if (old) { st.rel[st.rel.indexOf(old)] = r; } else { st.rel.push(r); } seeTable(st, r.a); seeTable(st, r.b); return r; }
  function relStep(st, l) {   // the steps of a solution for the Relationships window. false: this line is about something else
    var m, r, bad;
    function between(a, b) { r = st.rel.filter(function (x) { return same(x.a, a) && same(x.b, b); })[0]; if (!r) { throw new Error("no link: " + l); } return r; }
    if ((m = /^\[Add table (.+)\]$/.exec(l)) && tableOf(st, m[1])) { seeTable(st, tableOf(st, m[1]).name); return true; }
    if ((m = /^\[Link (.+?)\.(\w+) to (.+?)\.(\w+)(, Enforce Referential Integrity)?\]$/.exec(l))) { r = { a: m[1], af: m[2], b: m[3], bf: m[4], e: !!m[5] }; bad = relBad(st, r); if (bad) { throw new Error(bad); } putRel(st, r); return true; }
    if ((m = /^\[Edit the link (.+) to (.+): Enforce Referential Integrity\]$/.exec(l))) { between(m[1], m[2]); m = { a: r.a, af: r.af, b: r.b, bf: r.bf, e: true }; bad = relBad(st, m, r); if (bad) { throw new Error(bad); } putRel(st, m, r); return true; }
    if ((m = /^\[Delete the link (.+) to (.+)\]$/.exec(l))) { st.rel.splice(st.rel.indexOf(between(m[1], m[2])), 1); return true; }
    return false;
  }

  /* Queries on two tables. The tables are joined first, and the query works on the joined records as on the records of one table.
     A joined table has off: where the fields of each table start, tabs: its tables, and in each record parts: the records it is made of */
  function joinOf(st, a, b) {   // how two tables are linked in a query: their relationship, or else a field with the same name that is a primary key in one of them, as in Access -> [field of a, field of b, relationship]
    var r = st.rel.filter(function (x) { return same(x.a, a.name) && same(x.b, b.name) || same(x.a, b.name) && same(x.b, a.name); })[0], i, j;
    if (r) { return same(r.a, a.name) ? [fieldAt(a, r.af), fieldAt(b, r.bf), r] : [fieldAt(a, r.bf), fieldAt(b, r.af), r]; }
    for (i = 0; i < a.fields.length; i++) { j = fieldAt(b, a.fields[i].n); if (j >= 0 && (same(a.key, a.fields[i].n) || same(b.key, a.fields[i].n)) && relType(a.fields[i]) === relType(b.fields[j])) { return [i, j, null]; } }
    return null;
  }
  function srcTab(st, n) { return tableOf(st, n) || (adv() ? ADV.asTable(st, n) : null); }   // a table, or (Access Advanced) the result of a query
  function crit(raw, type, name, fields) { return adv() ? ADV.criteria(raw, type, name, fields) : parseCriteria(raw, type, name); }   // with [prompts]
  function joined(st, q, also) {   // also: {table name: [more records]}
    var ts = q.tb.map(function (n) { return srcTab(st, n); }), off = [], fields = [], list = [{ v: [], parts: [] }];
    ts.forEach(function (t, k) {
      var links = ts.slice(0, k).map(function (p, i) { var x = joinOf(st, p, t); return x && [off[i] + x[0], x[1]]; }).filter(Boolean), next = [];
      var rows = allRows(t).concat((also && also[t.name] || []).map(function (v) { return { v: v }; }));
      list.forEach(function (l) { rows.forEach(function (r) { if (links.every(function (x) { return l.v[x[0]] !== null && r.v[x[1]] !== null && same(l.v[x[0]], r.v[x[1]]); })) { next.push({ v: l.v.concat(r.v), parts: l.parts.concat([r]) }); } }); });
      off.push(fields.length);
      list = next;
      fields = fields.concat(t.fields);
    });
    return { name: q.tb.join(" and "), key: "", fields: fields, off: off, tabs: ts, lock: true, rows: list.map(function (x, i) { return { k: i + 1, from: i, v: x.v, parts: x.parts }; }) };
  }
  function tabOf(q, c) { return c.t || q.tb[0]; }   // the table of a column in the grid
  function colField(t, q, c) { var i; if (c.x !== undefined) { return t.cc ? t.cn + t.cc.indexOf(c) : -1; } if (!t.off) { return fieldAt(t, c.f); } i = q.tb.indexOf(tabOf(q, c)); return i < 0 ? -1 : t.off[i] + fieldAt(t.tabs[i], c.f); }

  /* Queries that can be changed ("query": true). st.qs: [{name, tb: [the tables], cols: [{f: field name, t: its table (left out: the first one), s: 1, -1 or 0 for no sort, on: Show, c: [Criteria, or]}], view: "design" or "", unsaved, added: made by the learner,
     saved: the design as it was saved, out: the result (a sheet), made when the query runs}].
     A sheet looks like a table, so the datasheet, sort, filter and find work on it too. Its records know their record in the table (src), so a change goes back to the table */
  function newCol(f, x) { x = x || {}; if (x.calc !== undefined || x.format !== undefined || x.decimals !== undefined) { var z = newCol(f, { table: x.table, sort: x.sort, show: x.show, criteria: x.criteria, or: x.or }); if (x.calc !== undefined) { z.x = x.calc; } if (x.format) { z.fm = x.format; } if (x.decimals !== undefined) { z.p = x.decimals; } return z; } if (x.table) { var y = newCol(f, { sort: x.sort, show: x.show, criteria: x.criteria, or: x.or }); y.t = x.table; return y; } return { f: f, s: x.sort === "Ascending" ? 1 : x.sort === "Descending" ? -1 : 0, on: x.show !== false, c: [x.criteria || "", x.or || ""] }; }
  function qkey(q) { var x = ADV && ADV.extra(q); return JSON.stringify([q.tb, q.cols].concat(x ? [x] : [])); }
  function putQuery(q, x) { q.tb = x[0]; q.cols = x[1]; if (ADV) { ADV.putExtra(q, x[2]); } }   // an earlier design
  function readQuery(x) { var q = { name: x.name, tb: [].concat(x.of), cols: x.grid.map(function (c) { return newCol(c[0], c[1]); }), view: x.view || "", unsaved: !!x.unsaved, added: !!x.unsaved, out: null }; if (adv()) { ADV.readQuery(q, x); } q.saved = x.unsaved ? "" : qkey(q); return q; }
  function queryOf(st, name) { return st.qs.filter(function (q) { return same(q.name, name); })[0] || null; }
  function qdirty(q) { return q.unsaved ? q.tb.length > 0 : qkey(q) !== q.saved; }
  function nameTaken(st, n) { return !!(same(n, REL) || tableOf(st, n) || queryOf(st, n) || formOf(st, n) || repOf(st, n) || menuOf(st, n)); }
  function menuOf(st, n) { return (st.mn || []).filter(function (m) { return same(m.name, n); })[0] || null; }   // a switchboard or a Navigation Form (Access Advanced)
  function newQuery(st) {   // Create > Query Design
    var n = 1, q;
    while (nameTaken(st, "Query" + n)) { n++; }
    q = { name: "Query" + n, tb: [], cols: [], view: "design", unsaved: true, added: true, saved: "", out: null };
    st.qs.push(q);
    openIn(st, q.name);
    return q;
  }
  function runQuery(st, q, also) {   // with two tables, "also" is {table name: [more records]}
    if (st.adv) { ADV.now(st); }
    var many = q.tb.length > 1, twice = {};
    // -> the sheet, or {bad: what to tell the learner, col, part: the box with the mistake}. also: more records, to test the query with
    var t = many ? joined(st, q, also) : q.tb.length ? srcTab(st, q.tb[0]) : null, cols, bad = null, rules = [[], []], key, list, show;
    if (!t) { return { bad: "The query has no table yet. Click Add Tables." }; }
    if (t.bad) { return { bad: t.bad }; }
    if (MORE && q.cols.some(function (c) { return c.x !== undefined; })) { t = MORE.withCalc(t, q); if (t.bad) { return t; } }   // calculated fields
    cols = q.cols.map(function (c) { return { c: c, f: colField(t, q, c) }; }).filter(function (x) { return x.f >= 0; });
    if (q.g) { return ADV.group(st, q, t, function (c) { return colField(t, q, c); }); }   // Access Advanced: totals and crosstab
    cols.forEach(function (x, k) { x.c.c.forEach(function (y, r) { var p = crit(y, t.fields[x.f].t, t.fields[x.f].n, t.fields); if (p.bad) { bad = bad || { bad: p.bad, col: k, part: r }; } else if (!p.empty) { rules[r].push([x.f, p.test]); } }); });
    if (bad) { return bad; }
    show = cols.filter(function (x) { return x.c.on; });
    if (!show.length) { return { bad: cols.length ? "The result needs at least one field. Tick Show under a field." : "The grid is empty. Add at least one field." }; }
    key = t.key ? fieldAt(t, keyNames(t)[0]) : -1;
    list = allRows(t).concat((!many && also || []).map(function (v, k) { return { k: 1e6 + k, from: 1e6 + k, v: v }; })).filter(function (r) {
      var some = rules.filter(function (x) { return x.length; });   // the rules in one row must all be true. One row that is true is enough
      return !some.length || some.some(function (x) { return x.every(function (y) { return y[1](r.v[y[0]]) === true; }); });
    });
    if (q.dp) { list = ADV.onlyDouble(q, t, list); }
    else { list.sort(function (a, b) {   // the field on the left is the main sort field
      for (var i = 0, c; i < cols.length; i++) { c = cols[i].c.s ? compare(t.fields[cols[i].f], a.v[cols[i].f], b.v[cols[i].f]) * cols[i].c.s : 0; if (c) { return c; } }
      return key >= 0 && compare(t.fields[key], a.v[key], b.v[key]) || a.k - b.k;
    }); }
    show.forEach(function (x) { var n = x.c.f.toLowerCase(); twice[n] = (twice[n] || 0) + 1; });   // the same name in two tables: Animals.AnimalID and Visits.AnimalID
    return { name: q.name, q: q, st: t.cc ? st : undefined, src: t, at: show.map(function (x) { return x.f; }), fields: show.map(function (x) { var f = t.fields[x.f], y; if (x.c.fm !== undefined || x.c.p !== undefined) { f = Object.assign({}, f, { f: x.c.fm !== undefined ? x.c.fm : f.f, p: x.c.p !== undefined ? x.c.p : f.p }); } if (!many || twice[x.c.f.toLowerCase()] < 2) { return f; } y = JSON.parse(JSON.stringify(f)); y.n = tabOf(q, x.c) + "." + f.n; return y; }), key: "", next: 1, unsaved: false, count: list.length,
      lock: t.lock === true || (Array.isArray(t.lock) ? t.lock : []).concat(keyNames(t)), rows: list.map(function (r, i) { return { k: i + 1, from: i, src: r, v: show.map(function (x) { return r.v[x.f]; }) }; }) };
  }
  function sheetOf(st, name) {   // the table, or the result of the query, that is open in Datasheet View under this name
    var t = tableOf(st, name), f = formOf(st, name), q, r;
    if (t) { return t; }
    if (f) { return f.view === "layout" ? null : tableOf(st, f.of); }   // a form in Form View: the records of its table
    q = queryOf(st, name);
    if (!q || q.view === "design") { return null; }
    if (!q.out) { r = runQuery(st, q); if (r.bad) { q.view = "design"; return null; } q.out = r; }
    return q.out;
  }
  function pushBack(t, row) { if (t.src) { t.at.forEach(function (f, i) { row.src.v[f] = row.v[i]; }); } }   // a change in the result of a query goes to the table
  function refresh(t) {   // the result shows the values in the table now. Records come in and go out only when the query runs again
    var all;
    if (t.src.cc) { all = { rows: [], fields: t.fields }; if (t.st) { all = runQuery(t.st, t.q); } if (!all.bad && all.rows.length) { t.src = all.src; t.rows = all.rows; t.hid = []; t.fields = all.fields; t.at = all.at; } return; }   // works the answers out again
    if (t.src.tabs) {   // two tables: read the records of both again
      t.src.rows = t.src.rows.filter(function (r) { return r.parts.every(function (p, i) { return allRows(t.src.tabs[i]).indexOf(p) >= 0; }); });
      t.src.rows.forEach(function (r) { r.v = [].concat.apply([], r.parts.map(function (p) { return p.v; })); });
    }
    all = allRows(t.src);
    t.rows = t.rows.filter(function (r) { return all.indexOf(r.src) >= 0; });
    allRows(t).forEach(function (r) { r.v = t.at.map(function (f) { return r.src.v[f]; }); });
  }
  function tableOf(st, name) { return st.tabs.filter(function (t) { return same(t.name, name); })[0] || null; }
  function fieldAt(t, name) { for (var i = 0; i < t.fields.length; i++) { if (same(t.fields[i].n, name)) { return i; } } return -1; }
  function emptyRow(t) { return t.fields.map(function (f) { var d = defaultValue(f); return d.bad ? null : d.v; }); }   // with the default values
  function locked(t, f) { return t.lock === true || t.fields[f].t === "auto" || Array.isArray(t.lock) && t.lock.indexOf(t.fields[f].n) >= 0; }
  function newRecord(t) {   // the next AutoNumber is used up at once, as in Access
    var v = emptyRow(t), a = t.fields.map(function (f) { return f.t; }).indexOf("auto");
    if (a >= 0) { v[a] = t.next++; }
    return { k: ++t.count, from: -1, v: v };
  }
  function keyProblem(t, row) {   // a primary key that is empty or there already
    var ks = keyNames(t), f = t.key ? fieldAt(t, ks[0]) : -1, at = ks.map(function (k) { return fieldAt(t, k); });
    if (ks.length > 1) {
      if (at.some(function (i) { return row.v[i] === null; })) { return ks.join(" and ") + " are the primary key together, so neither of them can be empty."; }
      return allRows(t).some(function (r) { return r !== row && at.every(function (i) { return same(r.v[i], row.v[i]); }); }) ? "Another record has the same pair of values in " + ks.join(" and ") + ". The two together must be different." : "";
    }
    if (f < 0 || t.fields[f].t === "auto") { return ""; }
    if (row.v[f] === null) { return t.key + " is the primary key, so it cannot be empty."; }
    return allRows(t).some(function (r) { return r !== row && same(r.v[f], row.v[f]); }) ? "Another record has the same " + t.key + ". Each one must be different." : "";
  }

  function stamp(base) { var s = JSON.stringify([(base && base.tables) || [], (base && base.file) || ""].concat(base && base.query ? [base.queries || []] : [], base && base.form ? [base.forms || []] : [], base && base.report ? [base.reports || []] : [], base && (base.relate || base.relations) ? [["relations", base.relations || [], base.relate || false]] : [], base && base.menus ? [base.menus] : [])), h = 7; for (var i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) >>> 0; } return h.toString(36); }
  function pack(st, base) {
    return JSON.stringify({ b: stamp(base), t: st.tabs.map(function (t) { 
      var x = { n: t.name, u: t.unsaved ? 1 : 0, x: t.next, r: allRows(t).map(function (r) { return [r.from].concat(r.v); }) };
      if (base && (base.design || base.create || base.import || base.adv)) { x.d = [t.fields, t.key, t.view || "", t.draft || 0, t.added ? 1 : 0]; }
      if (filters(t).length || t.srt && t.srt.length) { x.s = [t.srt || [], t.flt || {}, t.fon ? 1 : 0, (t.hid || []).length]; }
      return x; }), o: st.open, a: st.act, c: st.cur, e: st.on ? 1 : 0, f: st.file, q: base && base.query ? st.qs.map(function (q) { return [q.name, q.tb, q.cols, q.view, q.unsaved ? 1 : 0, q.added ? 1 : 0, q.saved].concat(ADV && ADV.extra(q) ? [ADV.extra(q)] : []); }) : undefined,
      m: base && base.form ? st.fs.map(function (f) { return [f.name, f.of, f.title, f.lay, f.box, f.view, f.unsaved ? 1 : 0, f.added ? 1 : 0, f.saved].concat(f.m ? [f.m] : []); }) : undefined,
      p: base && base.report ? [st.rs.map(function (r) { return [r.name, r.of, fkey(r), r.view, r.unsaved ? 1 : 0, r.added ? 1 : 0, r.saved]; }), st.pdf] : undefined, l: base && base.relate ? [st.rel, st.rsee] : undefined, v: st.adv ? [st.pv, st.mn, st.exp] : undefined });
  }
  function writeEdits(st, base) { if (other(base)) { return other(base).write(st, base); } var s = pack(st, base); return s === pack(startState(base), base) ? "" : s; }
  function readEdits(code, base) {   // saved work -> a state, or null when there is none (or when the task has changed since)
    if (other(base)) { return other(base).load(code, base); }
    var e, st = startState(base);
    try { e = code ? JSON.parse(code) : null; } catch (x) { return null; }
    if (!e || e.b !== stamp(base) || !Array.isArray(e.t) || e.t.length < st.tabs.length && !st.adv) { return null; }
    if (st.adv) { st.tabs.splice(e.t.length); }
    e.t.slice(st.tabs.length).forEach(function () { newTable(st); });
    st.tabs.forEach(function (t, i) {
      var x = e.t[i];
      t.name = x.n; t.unsaved = !!x.u; t.next = x.x; t.count = 0;
      if (x.d) { t.fields = x.d[0]; t.key = x.d[1]; t.view = x.d[2]; t.draft = x.d[3] || null; t.added = !!x.d[4]; }
      t.rows = x.r.map(function (r) { return { k: ++t.count, from: r[0], v: r.slice(1) }; });
      t.srt = x.s ? x.s[0] : []; t.flt = x.s ? x.s[1] : {}; t.fon = !!(x.s && x.s[2]); t.hid = x.s && x.s[3] ? t.rows.splice(-x.s[3]) : [];
    });
    if (e.q) { st.qs = e.q.map(function (x) { var q = { name: x[0], tb: x[1], cols: x[2], view: x[3], unsaved: !!x[4], added: !!x[5], saved: x[6], out: null }; if (x[7]) { ADV.putExtra(q, x[7]); } return q; }); }
    if (e.m) { st.fs = e.m.map(function (x) { var f = { name: x[0], of: x[1], title: x[2], lay: x[3], box: x[4], view: x[5], unsaved: !!x[6], added: !!x[7], saved: x[8] }; if (x[9]) { f.m = x[9]; } return f; }); }
    if (e.p) { st.rs = e.p[0].map(function (x) { var r = { rep: true, name: x[0], of: x[1], view: x[3], unsaved: !!x[4], added: !!x[5], saved: x[6] }; putBack(r, x[2]); return r; }); st.pdf = e.p[1]; }
    if (e.l) { st.rel = e.l[0]; st.rsee = e.l[1]; }
    if (e.v && st.adv) { st.pv = e.v[0]; st.mn = e.v[1]; st.exp = e.v[2]; ADV.now(st); }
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
     sorted: the records you see are in the order of "by": [["Species"], ["Age", "desc"]], the main field first
     filtered: a filter is on, and you see all the records that fit "where", and no others. "none": true when there must be no filter at all
     current: record "n" (or the one that fits "find") is the current record of "table"
     open: the object "name" is the one you see
     saved: the database file has the name "name" (or one of a list) and is in "folder"
     object_saved: the new table was saved with the name "name"
     enabled: Enable Content was clicked ("not": true for not clicked)
     The design of a table, as it was saved:
     field: the field "name" (or one of a list) has "is": {"type", "size" (or [smallest, biggest]), "format", "desc": true for any description, "required", "default", "list": the choices in any order, "only": Limit to List,
         "rule": {"pass": [values it must let in], "stop": [values it must stop]}, "message": true for any validation text, or a list of words that must be in it}.
       "from": the name it had at the start, so its data is still there. "gone": true when there must be no such field
     fields: how many fields ("is"). primary_key: the primary key is the field "name"
     A query. "name": which one. Left out: the one that is open, or the last one
     query_fields: the result shows the fields in "is", and no others ("order": true for in this order too)
     query_records: the result has the records that fit "where": {field: criteria}, or a list of these when one of them is enough. Any criteria that give these records are right.
       "also": [[more records, which are not in the table]] tests the query with these as well
     query_sorted: sorted by "by": [["Species"], ["Age", "desc"]], the main field first
     query_saved: it is saved with the name "name" (or one of a list), with no changes after that. query_view: "is" is "result" or "design"
     A form. "name": which one. Left out: the one that is open, or the last one
     form_fields: it has the fields in "is", and no others ("order": true for in this order too). form_title: the title is "is" (or one of a list)
     form_labels: "is": {field: label, or a list of labels that are all right}. form_layout: "is" is "columnar" or "tabular"
     form_size: the boxes of "fields" are wide enough for their longest value. form_saved: as query_saved. form_view: "is" is "form" or "layout"
     A report. "name": as for a form. report_of: its data comes from the table or query "is"
     report_fields, report_title, report_labels (the headings of the columns), report_saved: as for a form
     report_group: the groups are made by the field "is" ("" for no groups). report_sorted: in each group, or in the whole report, sorted by "by": [["AnimalName"], ["Age", "desc"]]
     report_total: there is a total of the kind "how" ("Sum" or "Count Records") on the field "field" (left out: on any field). "gone": true when there must be no such total
     report_size: the columns of "fields" are wide enough for their heading, values and totals. report_fits: all the columns fit across one page
     report_page: "is" is "portrait" or "landscape". report_view: "is" is "report", "layout" or "preview". report_pdf: a PDF with the name "name" (or one of a list) was made of the report "of", with no changes after that
     Two tables. relationship: there is one from the table "one" to the table "many", "by": [field of one, field of many]. "enforced": true when referential integrity must be on. "gone": true when there must be none
     query_tables: the query has the tables in "is", and no others, and they are linked. query_records with two tables: "also" is {table name: [more records]} */
  function runCheck(c, st, base) {
    if (st.bd) { return DESIGN.check(c, st); }
    if (base && base.lab) { return LAB.check(c, st, base); }
    var t = c.table ? tableOf(st, c.table) : st.tabs[0], start = startState(base), got = "", ok = false, rows, extra = adv() && (ADV.now(st), ADV.check(c, st)) || MORE && MORE.check(c, st);
    if (extra) { return extra; }
    if (/^(records|record|unchanged|complete|current|sorted|filtered|field|fields|fields_exact|primary_key)$/.test(c.type) && !t) { return [false, "not there"]; }
    if (c.type === "records") {
      rows = allRows(t).filter(function (r) { return fits(t, r.v, c.find); });
      got = rows.length;
      ok = (c.is === undefined || got === c.is) && (c.min === undefined || got >= c.min) && (c.max === undefined || got <= c.max);
    } else if (c.type === "record") {
      rows = allRows(t).filter(function (r) { return fits(t, r.v, c.find); });
      ok = rows.some(function (r) { return fits(t, r.v, c.is); });
      if (!ok && rows.length) {
        var bad = Object.keys(c.is).filter(function (n) { var one = {}; one[n] = c.is[n]; return !fits(t, rows[0].v, one); })[0], f = fieldAt(t, bad);
        got = f < 0 ? "not there" : shown(t.fields[f], rows[0].v[f]) || "empty";
      } else if (!ok) { got = "not in the table"; }
    } else if (c.type === "unchanged") {
      var was = start.tabs[st.tabs.indexOf(t)];
      rows = allRows(was).filter(function (r) {
        if ((c.except || []).some(function (x) { return fits(was, r.v, x); })) { return false; }
        var now = allRows(t).filter(function (x) { return x.from === r.from; })[0];
        return !now || t.fields.some(function (f, j) {   // a deleted field, or one that is new, does not count here
          var w = f.from < 0 ? null : r.v[f.from];
          return f.from >= 0 && (f.t === was.fields[f.from].t ? now.v[j] !== w : showValue(f.t, now.v[j]) !== showValue(was.fields[f.from].t, w));
        });
      });
      ok = !rows.length;
      if (!ok) { got = nameOf(was, rows[0]); }
    } else if (c.type === "complete") {
      ok = true;
      allRows(t).forEach(function (r, i) {
        t.fields.forEach(function (f, j) { if (ok && r.v[j] === null && (!c.fields || c.fields.indexOf(f.n) >= 0)) { ok = false; got = "Record " + (i + 1) + " has no " + f.n; } });
      });
    } else if (c.type === "sorted") {
      ok = t.rows.length > 1 && t.rows.every(function (r, i) {
        for (var j = 0, f, d; i && j < c.by.length; j++) { f = fieldAt(t, c.by[j][0]); d = compare(t.fields[f], t.rows[i - 1].v[f], r.v[f]) * (c.by[j][1] === "desc" ? -1 : 1); if (d) { return d < 0; } }
        return true;
      });
      got = t.srt && t.srt.length ? "sorted by " + t.srt.map(function (x) { return x[0] + (x[1] < 0 ? " (descending)" : " (ascending)"); }).join(", then by ") : "not sorted";
    } else if (c.type === "filtered") {
      rows = allRows(t).filter(function (r) { return fits(t, r.v, c.where); });
      ok = c.none ? !filters(t).length : !!t.fon && rows.length === t.rows.length && t.rows.every(function (r) { return rows.indexOf(r) >= 0; });
      got = !filters(t).length ? "no filter" : (t.fon ? "a filter on " : "a filter that is switched off on ") + filters(t).join(" and ") + ", and " + t.rows.length + (t.rows.length === 1 ? " record" : " records");
    } else if (c.type === "current") {
      var at = curOf(st, t);
      var seenIn = same(st.act, t.name) || sheetOf(st, st.act) === t;   // the table, or a form of it
      ok = seenIn && (c.n ? at === c.n - 1 : !!t.rows[at] && fits(t, t.rows[at].v, c.find));
      got = !seenIn ? "not open" : at >= t.rows.length ? "the new record row" : "record " + (at + 1);
    } else if (c.type === "open") {
      ok = same(st.act, c.name);
      got = st.act || "nothing";
    } else if (c.type === "saved") {
      var folderOk = !c.folder || same(st.file.folder, c.folder);
      ok = folderOk && [].concat(c.name).some(function (n) { return same(n, st.file.name); });
      got = st.file.name + ".accdb in " + (st.file.folder || "Documents");
    } else if (c.type === "object_saved") {
      ok = st.tabs.some(function (x, i) { return (x.added || start.tabs[i].unsaved) && !x.unsaved && [].concat(c.name).some(function (n) { return same(n, x.name); }); });
      var u = st.tabs.filter(function (x, i) { return x.added || start.tabs[i].unsaved; })[0];
      got = !u ? "not there" : u.unsaved ? "not saved yet" : "called " + u.name;
    } else if (c.type === "field") {
      var names = [].concat(c.name), fd = t.fields.filter(function (f) { return names.some(function (n) { return same(n, f.n); }); })[0], is = c.is || {};
      if (c.gone) { ok = !fd; got = "still there"; }
      else if (!fd) { got = "not there"; }
      else if (c.from && (fd.from < 0 || !same(start.tabs[st.tabs.indexOf(t)].fields[fd.from].n, c.from))) { got = "a new field without the old data"; }
      else {
        got = [is.type && is.type !== fd.t ? TYPES[fd.t] : "", is.size && !(Array.isArray(is.size) ? fd.s >= is.size[0] && fd.s <= is.size[1] : fd.s === is.size) ? "Field Size " + (fd.s || "empty") : "",
          is.format !== undefined && is.format !== fd.f ? "Format " + (fd.f || "empty") : "", is.desc && !fd.d ? "no description" : "",
          is.required !== undefined && is.required !== !!fd.q ? "Required " + (fd.q ? "Yes" : "No") : "", is.default !== undefined && !same(is.default, fd.dv) ? "Default Value " + (fd.dv || "empty") : "",
          is.rule ? ruleGot(fd, is.rule) : "", is.message && !fd.vt ? "no Validation Text" : Array.isArray(is.message) && !is.message.every(function (w) { return fd.vt.toLowerCase().indexOf(String(w).toLowerCase()) >= 0; }) ? "Validation Text \u201c" + fd.vt + "\u201d" : "",
          is.list ? (!fd.li ? "no drop-down list" : is.list.length !== fd.li.length || !is.list.every(function (x) { return inList(fd, x); }) ? "the list has " + fd.li.join(", ") : "") : "", is.only !== undefined && is.only !== !!fd.lo ? "Limit to List " + (fd.lo ? "Yes" : "No") : ""].filter(Boolean).join(", ");
        ok = !got;
      }
    } else if (c.type === "fields") { got = t.fields.length; ok = got === c.is;
    } else if (c.type === "fields_exact") { var miss = c.is.filter(function (n) { return !t.fields.some(function (f) { return f.n === n; }); }); ok = !miss.length; got = miss.join(", ");
    } else if (c.type === "primary_key") { got = keyNames(t); ok = got.length === [].concat(c.name).length && [].concat(c.name).every(function (n) { return isKey(t, n); }); got = got.join(" and ") || "not set";
    } else if (c.type === "relationship") {
      var rl = st.rel.filter(function (x) { return same(x.a, c.one) && same(x.b, c.many) || same(x.a, c.many) && same(x.b, c.one); })[0], right = rl && same(rl.a, c.one) && same(rl.af, c.by[0]) && same(rl.bf, c.by[1]);
      ok = c.gone ? !rl : !!right && (!c.enforced || rl.e);
      got = !rl ? "not there" : c.gone ? "still there" : !right ? "between " + rl.a + "." + rl.af + " and " + rl.b + "." + rl.bf : "there, but referential integrity is off";
    } else if (/^query_/.test(c.type)) { return checkQuery(c, st);
    } else if (/^form_/.test(c.type)) { return checkForm(c, st);
    } else if (/^report_/.test(c.type)) { return checkReport(c, st);
    } else if (c.type === "enabled") { ok = st.on !== !!c.not; got = st.on ? "on" : "off"; }
    if (!ok && t && dirty(t) && /^(field|fields|fields_exact|primary_key)$/.test(c.type)) { got += " (the new design is not saved yet)"; }
    return [ok, got];
  }
  function checkQuery(c, st) {
    var names = [].concat(c.name || []), q = names.length ? st.qs.filter(function (x) { return names.some(function (n) { return same(n, x.name); }); })[0] : queryOf(st, st.act) || st.qs[st.qs.length - 1], t, r, ok, got, want, extra;
    if (c.type === "query_saved") {
      if (!q || q.unsaved) { r = st.qs.filter(function (x) { return x.added; }).pop(); return [false, q ? "not saved yet" : !r ? "not there" : r.unsaved ? "not saved yet" : "called " + r.name]; }
      return [!qdirty(q), "saved, but you changed it after that"];
    }
    if (!q) { return [false, "no query yet"]; }
    if (c.type === "query_tables") {
      ok = q.tb.length === c.is.length && c.is.every(function (n) { return q.tb.some(function (x) { return same(x, n); }); });
      if (ok && !q.tb.slice(1).every(function (n, i) { return q.tb.slice(0, i + 1).some(function (y) { return joinOf(st, srcTab(st, y), srcTab(st, n)); }); })) { return [false, "both tables, but there is no line between them"]; }
      return [ok, q.tb.length ? q.tb.join(" and ") : "no table"];
    }
    if (c.type === "query_view") { return [q.view !== "design" === (c.is === "result"), q.view === "design" ? "in Design View" : "in Datasheet View"]; }
    if (c.type === "query_sorted") {
      r = q.cols.filter(function (x) { return x.f && x.s; });
      ok = c.by.every(function (b, i) { return r[i] && same(r[i].f, b[0]) && r[i].s === (b[1] === "desc" ? -1 : 1); }) && r.length === c.by.length;
      return [ok, r.length ? "sorted by " + r.map(function (x) { return x.f + (x.s > 0 ? " (ascending)" : " (descending)"); }).join(", then by ") : "not sorted"];
    }
    r = runQuery(st, q, c.also);
    if (r.bad) { return [false, "nothing, because the query cannot run (" + r.bad.replace(/\.$/, "") + ")"]; }
    if (c.type === "query_fields") {
      got = r.fields.map(function (f) { return f.n; });
      ok = got.length === c.is.length && c.is.every(function (n, i) { return c.order ? same(got[i], n) : got.some(function (g) { return same(g, n); }); });
      return [ok, got.join(", ")];
    }
    if (c.also && !Array.isArray(c.also)) {   // two tables: first with today's records, then with the new ones too
      t = checkQuery({ type: c.type, name: c.name, where: c.where }, st);
      if (!t[0]) { return t; }
      c = { type: c.type, where: c.where };
      extra = true;
    }
    t = r.src;
    want = allRows(t).map(function (x) { return x.v; }).concat(c.also || []).filter(function (v) {
      return [].concat(c.where).some(function (w) { return Object.keys(w).every(function (n) { var f = fieldAt(t, n); return parseCriteria(w[n], t.fields[f].t, n).test(v[f]) === true; }); });
    });
    got = r.rows.map(function (x) { return x.src.v; });
    ok = got.length === want.length && want.every(function (v) { return got.indexOf(v) >= 0; });
    if (!ok && extra) { return [false, "the right records today, but it goes wrong when there are new records"]; }
    extra = (c.also || []).filter(function (v) { return got.indexOf(v) >= 0 !== want.indexOf(v) >= 0; })[0];
    got = got.filter(function (v) { return (c.also || []).indexOf(v) < 0; });
    want = want.filter(function (v) { return (c.also || []).indexOf(v) < 0; });
    if (!ok && got.length === want.length && want.every(function (v) { return got.indexOf(v) >= 0; })) { return [false, "the right records today, but it goes wrong with a new record: " + extra.map(function (v, i) { return shown(t.fields[i], v); }).join(", ")]; }
    return [ok, got.length + (got.length === 1 ? " record" : " records") + (got.length ? ": " + got.slice(0, 4).map(function (v) { return nameOf(t, { v: v, from: 0 }); }).join(", ") + (got.length > 4 ? " and more" : "") : "")];
  }
  function checkForm(c, st) {
    var names = [].concat(c.name || []), f = names.length ? st.fs.filter(function (x) { return names.some(function (n) { return same(n, x.name); }); })[0] : formOf(st, st.act) || st.fs[st.fs.length - 1], t, got, bad;
    if (c.type === "form_saved") {
      if (!f || f.unsaved) { got = st.fs.filter(function (x) { return x.added; }).pop(); return [false, f || got && got.unsaved ? "not saved yet" : got ? "called " + got.name : "not there"]; }
      return [!fdirty(f), "saved, but you changed it after that"];
    }
    if (!f) { return [false, "no form yet"]; }
    t = tableOf(st, f.of);
    if (c.type === "form_view") { return [f.view === c.is && same(st.act, f.name), !same(st.act, f.name) ? "not open" : f.view === "layout" ? "in Layout View" : "in Form View"]; }
    if (c.type === "form_title") { return [[].concat(c.is).some(function (x) { return same(x, f.title); }), f.title ? "\u201c" + f.title + "\u201d" : "empty"]; }
    if (c.type === "form_layout") { return [f.lay === c.is, f.lay]; }
    if (c.type === "form_fields") {
      got = f.box.map(function (b) { return b.f; });
      return [got.length === c.is.length && c.is.every(function (n, i) { return c.order ? same(got[i], n) : got.some(function (g) { return same(g, n); }); }), got.join(", ") || "no fields"];
    }
    function boxOf(n) { return f.box.filter(function (b) { return same(b.f, n); })[0]; }
    if (c.type === "form_labels") {
      bad = Object.keys(c.is).filter(function (n) { var b = boxOf(n); return !b || ![].concat(c.is[n]).some(function (x) { return same(x.replace(/:$/, ""), tidy(b.l).replace(/:$/, "")); }); })[0];
      return [!bad, bad ? boxOf(bad) ? "\u201c" + boxOf(bad).l + "\u201d beside " + bad : bad + " is not on the form" : ""];
    }
    bad = c.fields.filter(function (n) { var b = boxOf(n); return !b || b.w < boxNeeds(t, b); })[0];   // form_size
    return [!bad, bad ? boxOf(bad) ? "the box of " + bad + " cuts off a value" : bad + " is not on the form" : ""];
  }
  function checkReport(c, st) {
    var pdf = c.type === "report_pdf", names = [].concat((pdf ? c.of : c.name) || []), r = names.length ? st.rs.filter(function (x) { return names.some(function (n) { return same(n, x.name); }); })[0] : repOf(st, st.act) || st.rs[st.rs.length - 1], t, got, bad;
    if (c.type === "report_saved") {
      if (!r || r.unsaved) { got = st.rs.filter(function (x) { return x.added; }).pop(); return [false, r || got && got.unsaved ? "not saved yet" : got ? "called " + got.name : "not there"]; }
      return [!fdirty(r), "saved, but you changed it after that"];
    }
    if (!r) { return [false, "no report yet"]; }
    t = srcOf(st, r);
    if (pdf) { got = st.pdf; return [!!got && same(got.r, r.name) && got.k === fkey(r) && [].concat(c.name).some(function (n) { return same(n, got.n); }), !got ? "no PDF yet" : !same(got.r, r.name) ? "a PDF of " + got.r : got.k !== fkey(r) ? "a PDF from before your last change" : got.n + ".pdf"]; }
    if (c.type === "report_view") { return [r.view === c.is && same(st.act, r.name), !same(st.act, r.name) ? "not open" : { report: "in Report View", layout: "in Layout View", preview: "in Print Preview", design: "in Design View" }[r.view]]; }
    if (c.type === "report_of") { return [same(r.of, c.is), r.of]; }
    if (c.type === "report_title") { return [[].concat(c.is).some(function (x) { return same(x, r.title); }), r.title ? "\u201c" + r.title + "\u201d" : "empty"]; }
    if (c.type === "report_page") { return [(c.is === "landscape") === r.land, r.land ? "landscape" : "portrait"]; }
    if (c.type === "report_fits") { got = repAcross(r); return [got === 1, got + (got === 1 ? " page wide" : " pages wide")]; }
    if (c.type === "report_group") { return [same(r.grp, c.is), r.grp ? "in groups by " + r.grp : "with no groups"]; }
    if (c.type === "report_sorted") { got = r.sort; return [c.by.every(function (x, i) { return got[i] && same(got[i][0], x[0]) && got[i][1] === (x[1] === "desc" ? -1 : 1); }), got.length ? "sorted by " + got.map(function (x) { return x[0] + (x[1] < 0 ? " (" + sortWords(t.fields[fieldAt(t, x[0])])[1] + ")" : ""); }).join(" and then ") : "not sorted"]; }
    if (c.type === "report_total") {
      got = r.tot.filter(function (x) { return x[1] === c.how && (!c.field || same(x[0], c.field)); });
      return [c.gone ? !got.length : !!got.length, r.tot.map(function (x) { return x[1] + " of " + x[0]; }).join(" and ") || "no totals"];
    }
    if (c.type === "report_fields") {
      got = r.box.map(function (b) { return b.f; });
      return [got.length === c.is.length && c.is.every(function (n, i) { return c.order ? same(got[i], n) : got.some(function (g) { return same(g, n); }); }), got.join(", ") || "no fields"];
    }
    function colOf(n) { return r.box.filter(function (b) { return same(b.f, n); })[0]; }
    if (c.type === "report_labels") {
      bad = Object.keys(c.is).filter(function (n) { var b = colOf(n); return !b || ![].concat(c.is[n]).some(function (x) { return same(x, b.l); }); })[0];
      return [!bad, bad ? colOf(bad) ? "\u201c" + colOf(bad).l + "\u201d over " + bad : bad + " is not on the report" : ""];
    }
    bad = c.fields.filter(function (n) { var b = colOf(n); return !b || b.w < colNeeds(st, r, b, t); })[0];   // report_size
    return [!bad, bad ? colOf(bad) ? "the column " + bad + " is too narrow" : bad + " is not on the report" : ""];
  }
  function ruleGot(f, want) {   // tries values in the rule. "" when it lets the right ones in and stops the wrong ones
    var p = f.vr ? parseRule(f.vr, f.t, f.n) : null, x;
    if (!p) { return "no Validation Rule"; }
    if (p.bad) { return "a Validation Rule that Access cannot read"; }
    x = (want.pass || []).filter(function (v) { return !p.test(v); });
    if (x.length) { return "a rule (" + f.vr + ") that stops " + shown(f, x[0]); }
    x = (want.stop || []).filter(function (v) { return p.test(v); });
    return x.length ? "a rule (" + f.vr + ") that lets " + shown(f, x[0]) + " in" : "";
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
    if (other(base)) { return other(base).solve(text, base); }
    var st = startState(base);
    String(text).split("\n").forEach(function (line) {
      var l = line.trim(), m, p, bad, t = sheetOf(st, st.act), q = queryOf(st, st.act);
      function colAt(n) { var i = q ? q.cols.map(function (c) { return same(c.f, n); }).indexOf(true) : -1; if (i < 0) { throw new Error("no column: " + n); } return i; }
      function runs(x) { var r = runQuery(st, x); if (r.bad) { throw new Error(r.bad); } return r; }
      function put(row, list) { var was = row.v.slice(), rp; list.split(/,\s+(?=[A-Za-z]\w*\s*=)/).forEach(function (x) { var i = x.indexOf("="), f = fieldAt(t, x.slice(0, i)); if (f < 0) { throw new Error("no field: " + x); } row.v[f] = read(t.fields[f], x.slice(i + 1)).v; if (valueProblem(t.fields[f], row.v[f])) { throw new Error("breaks a rule: " + x); } }); if (missing(t, row) >= 0) { throw new Error("a required field is empty: " + list); } rp = t.src ? null : relProblem(st, t, row.v, was); if (rp) { throw new Error(rp.bad); } }
      function design(f, list) {
        list.split(/,\s+(?=(?:Field Name|Data Type|Field Size|Format|Decimal Places|Display Control|Description|Default Value|Validation Rule|Validation Text|Required|List|Limit to List) = )/).forEach(function (x) {
          var i = x.indexOf(" = "), k = x.slice(0, i), v = x.slice(i + 3);
          if (k === "Field Name") { f.n = v; } else if (k === "Data Type") { retype(f, Object.keys(TYPES).filter(function (y) { return TYPES[y] === v; })[0]); } else if (k === "Field Size") { f.s = +v || v; } else if (k === "Format") { f.f = v; } else if (k === "Decimal Places") { f.p = +v; } else if (k === "Display Control") { f.dc = v === "Text Box" ? "text" : undefined; } else if (k === "Description") { f.d = v; } else if (k === "Default Value") { f.dv = v; f.dv = defaultValue(f).raw; } else if (k === "Validation Rule") { f.vr = v; f.vr = parseRule(v, f.t, f.n).text; }
          else if (k === "Validation Text") { f.vt = v; } else if (k === "Required") { f.q = v === "Yes"; } else if (k === "List") { if (f.t !== "text") { retype(f, "text"); } f.li = v.split(/;\s*/); } else if (k === "Limit to List") { f.lo = v === "Yes"; } else { throw new Error("not a part of a field: " + x); }
        });
      }
      function inDraft(n) { var i = t.draft.map(function (f) { return same(f.n, n); }).indexOf(true); if (i < 0) { throw new Error("no field in the design: " + n); } return i; }
      if (!l) { return; }
      if (l === "[Create a query in Design View]") { newQuery(st); return; }
      if (adv()) { ADV.now(st); if (ADV.step(st, l)) { return; } }
      if (MORE && MORE.step(st, l)) { return; }
      if (st.act === REL && relStep(st, l)) { return; }
      if (q) {
        if ((m = /^\[Add table (.+)\]$/.exec(l)) && tableOf(st, m[1])) { if (q.tb.indexOf(tableOf(st, m[1]).name) < 0) { q.tb.push(tableOf(st, m[1]).name); } return; }
        if ((m = /^\[Add field (\w+)(?: from (.+))?\]$/.exec(l))) { var qt = srcTab(st, m[2] || q.tb.filter(function (n) { return fieldAt(srcTab(st, n), m[1]) >= 0; })[0]); q.cols.push(newCol(qt.fields[fieldAt(qt, m[1])].n, { table: qt.name === q.tb[0] ? "" : qt.name })); if (q.g) { q.cols[q.cols.length - 1].g = "Group By"; } return; }
        if ((m = /^\[Add calculated field (.+)\]$/.exec(l))) { p = newCol("", { calc: "" }); bad = MORE.setCalc(p, m[1]); if (bad) { throw new Error(bad); } if (q.g) { p.g = "Group By"; } q.cols.push(p); return; }
        if ((m = /^\[Delete column (\w+)\]$/.exec(l))) { q.cols.splice(colAt(m[1]), 1); return; }
        if ((m = /^\[Move column (\w+) to (\d+)\]$/.exec(l))) { q.cols.splice(m[2] - 1, 0, q.cols.splice(colAt(m[1]), 1)[0]); return; }
        if ((m = /^Column (\w+): (.+)$/.exec(l))) {
          var qc = q.cols[colAt(m[1])];
          m[2].split(/, (?=(?:Sort|Show|Criteria|or|Format|Decimal Places) = )/).forEach(function (x) {
            var i = x.indexOf(" = "), k = x.slice(0, i), v = x.slice(i + 3), src = srcTab(st, tabOf(q, qc)), f = qc.x !== undefined ? MORE.calcField(st, q, qc) : src.fields[fieldAt(src, qc.f)], p;
            if (k === "Format") { qc.fm = v; return; }
            if (k === "Decimal Places") { qc.p = +v; return; }
            if (k === "Sort") { qc.s = { Ascending: 1, Descending: -1, "(not sorted)": 0 }[v]; } else if (k === "Show") { qc.on = v === "Yes"; }
            else { p = crit(v === "(empty)" ? "" : v, f.t, f.n, src && src.fields); if (p.bad) { throw new Error(p.bad); } qc.c[k === "or" ? 1 : 0] = p.text; }
          });
          return;
        }
        if ((l === "[Run]" || l === "[Go to Datasheet View]") && q.view === "design") { if (adv()) { ADV.now(st); } q.out = runs(q); q.view = ""; st.cur[q.name] = 0; return; }
        if ((m = /^\[Save (.+?)(?: as (.+))?\]$/.exec(l)) && same(m[1], q.name)) { runs(q); if (m[2]) { renameIn(st, q, m[2]); } if (q.out) { q.out.name = q.name; } q.saved = qkey(q); q.unsaved = false; return; }
      }
      if (base.form && formStep(st, l) || base.report && reportStep(st, l)) { return; }
      if ((m = /^\[Open (.+) in Design View\]$/.exec(l)) && queryOf(st, m[1])) { openIn(st, m[1]); q = queryOf(st, m[1]); q.view = "design"; q.out = null; return; }
      if ((m = /^\[Close (.+)\]$/.exec(l)) && queryOf(st, m[1])) { q = queryOf(st, m[1]); q.view = ""; q.out = null; }
      if ((m = /^\[Sort (\w+): (.+)\]$/.exec(l)) && t) { var way = sortWords(t.fields[fieldAt(t, m[1])]).indexOf(m[2]); if (way < 0) { throw new Error("no such sort: " + l); } sortBy(t, t.fields[fieldAt(t, m[1])].n, way ? -1 : 1); st.cur[t.name] = 0; }
      else if (l === "[Remove Sort]" && t) { t.srt = []; arrange(t); st.cur[t.name] = 0; }
      else if ((m = /^\[Find (.+) in (\w+?)(?:, (Any Part of Field|Start of Field))?\]$/.exec(l)) && t) { var hit = findNextIn(t, { what: m[1], f: fieldAt(t, m[2]), match: !m[3] ? "whole" : m[3] === "Start of Field" ? "start" : "any" }, null); if (!hit) { throw new Error("not found: " + l); } st.cur[t.name] = hit[0]; }
      else if ((m = /^\[Filter (\w+): (.+)\]$/.exec(l)) && t) { var ff = t.fields[fieldAt(t, m[1])]; filterBy(t, ff.n, { op: "in", v: m[2].split("; ").map(function (x) { return x === "(Blanks)" ? null : read(ff, x).v; }) }); st.cur[t.name] = 0; }
      else if ((m = /^\[Selection (\w+): (Equals|Does Not Equal|Contains|Does Not Contain|Less Than or Equal To|Greater Than or Equal To) (.+)\]$/.exec(l)) && t) { var fs = t.fields[fieldAt(t, m[1])]; filterBy(t, fs.n, { op: Object.keys(SELECT).filter(function (y) { return SELECT[y] === m[2]; })[0], v: read(fs, m[3]).v }); st.cur[t.name] = 0; }
      else if (l === "[Toggle Filter]" && t) { t.fon = !t.fon && filters(t).length > 0; arrange(t); st.cur[t.name] = 0; }
      else if ((m = /^\[Clear filter from (\w+)\]$/.exec(l)) && t) { filterBy(t, t.fields[fieldAt(t, m[1])].n, null); st.cur[t.name] = 0; }
      else if (l === "[Clear All Filters]" && t) { t.flt = {}; t.fon = false; arrange(t); st.cur[t.name] = 0; }
      else if (l === "[Create a table in Design View]") { newTable(st); }
      else if ((m = /^\[Open (.+) in Design View\]$/.exec(l))) { openIn(st, m[1]); toDesign(tableOf(st, m[1])); }
      else if (l === "[Go to Datasheet View]" && t) { toSheet(t); }
      else if ((m = /^New field: (.+)$/.exec(l)) && t && t.draft) { t.draft.push(blankField()); design(t.draft[t.draft.length - 1], m[1]); }
      else if ((m = /^Field (.+?): (.+)$/.exec(l)) && t && t.draft) { design(t.draft[inDraft(m[1])], m[2]); }
      else if ((m = /^Delete field (.+)$/.exec(l)) && t && t.draft) { t.draft.splice(inDraft(m[1]), 1); }
      else if ((m = /^\[Primary Key: (.+)\]$/.exec(l)) && t && t.draft) { var pk = inDraft(m[1]); t.draft.forEach(function (f, i) { f.pk = i === pk; }); }
      else if ((m = /^\[Save (.+?)(?: as (.+))?\]$/.exec(l)) && !/^the database/.test(m[1]) && t && t.draft && same(t.name, m[1])) { var pr = designProblem(t) || relDesign(st, t); if (pr) { throw new Error(pr.bad); } applyDesign(t, m[2], st); }
      else if ((m = /^\[Open (.+)\]$/.exec(l))) { openIn(st, m[1]); }
      else if ((m = /^\[Close (.+)\]$/.exec(l))) { closeIn(st, m[1]); }
      else if ((m = /^\[Go to record (\d+)(?: \(.+\))?\]$/.exec(l)) && t) { st.cur[t.name] = m[1] - 1; }
      else if ((m = /^Record (\d+)(?: \(.+?\))?: (.+)$/.exec(l)) && t && t.rows[m[1] - 1]) { put(t.rows[m[1] - 1], m[2]); pushBack(t, t.rows[m[1] - 1]); st.cur[t.name] = m[1] - 1; }
      else if ((m = /^New record: (.+)$/.exec(l)) && t) { var r = newRecord(t); put(r, m[1]); t.rows.push(r); st.cur[t.name] = t.rows.length - 1; }
      else if ((m = /^Delete record (\d+)(?: \(.+\))?$/.exec(l)) && t && t.rows[m[1] - 1]) { if (keptBy(st, t, t.rows[m[1] - 1])) { throw new Error(keptBy(st, t, t.rows[m[1] - 1])); } t.rows.splice(m[1] - 1, 1); st.cur[t.name] = Math.min(m[1] - 1, t.rows.length); }
      else if ((m = /^\[Save the database as (.+) in (.+)\]$/.exec(l))) { st.file = { name: m[1], folder: m[2], again: true }; }
      else if ((m = /^\[Save (.+) as (.+)\]$/.exec(l)) && tableOf(st, m[1])) { renameIn(st, tableOf(st, m[1]), m[2]); }
      else if ((m = /^\[Import (\S+) (into|as) ([^;\]]+)(; .+)?\]$/.exec(l))) {
        var file = (base.import || []).filter(function (x) { return x.name === m[1]; })[0];
        var im = importFile(st, Object.assign({ file: file, head: true, to: m[2] === "into" ? m[3] : "", name: m[3], key: true }, m[4] ? importWords(file, m[4].slice(2)) : {}));
        if (im.bad) { throw new Error(im.bad); }
      }
      else if (l === "[Enable Content]") { st.on = true; }
      else { throw new Error("cannot read this solution line: " + l); }
    });
    return st;
  }
  var IMPORT_TYPES = { "Short Text": ["text", ""], "Long Integer": ["number", "Long Integer"], "Double": ["number", "Double"], "Currency": ["money", ""], "Date With Time": ["date", ""], "Yes/No": ["yesno", ""] };
  function importWords(file, text) {
    var lines = splitCsv(file.text, ","), names = lines.shift(), out = { order: "MDY", keyName: "", key: true }, cols;
    var parts = text.split("; ");
    if (parts.indexOf("DMY") >= 0) { out.order = "DMY"; }
    cols = importCols(names, lines, out.order);
    parts.forEach(function (x) {
      var m, c;
      function col(n) { var y = cols[names.indexOf(n)]; if (!y) { throw new Error("no column in the file: " + n); } return y; }
      if (x === "DMY" || x === "MDY") { return; }
      if (x === "No key") { out.key = false; } else if ((m = /^Key = (.+)$/.exec(x))) { out.keyName = m[1]; out.key = false; }
      else if ((m = /^Skip = (.+)$/.exec(x))) { col(m[1]).skip = true; }
      else if ((m = /^(.+?)(?: > (.+?))?: (.+)$/.exec(x)) && IMPORT_TYPES[m[3]]) { c = col(m[1]); c.name = m[2] || m[1]; c.type = IMPORT_TYPES[m[3]][0]; c.size = IMPORT_TYPES[m[3]][1]; }
      else if ((m = /^(.+?) > (.+)$/.exec(x))) { col(m[1]).name = m[2]; }
      else { throw new Error("cannot read this import setting: " + x); }
    });
    out.cols = cols;
    return out;
  }
  function formStep(st, l) {   // the steps of a solution that are about forms. false: this line is about something else
    var m, f = formOf(st, st.act), t = f && tableOf(st, f.of), i;
    function boxAt(n) { var k = f.box.map(function (b) { return same(b.f, n); }).indexOf(true); if (k < 0) { throw new Error("no box: " + n); } return k; }
    if ((m = /^\[Create a form for (.+)\]$/.exec(l))) { newForm(st, m[1]); return true; }
    if ((m = /^\[Form Wizard: (.+?); (.+?); (Columnar|Tabular); (.+)\]$/.exec(l))) { keepForm(st, newForm(st, m[1], { boxes: m[2].split(", "), layout: m[3].toLowerCase(), title: m[4] }), m[4]); st.cur[m[1]] = 0; return true; }
    if ((m = /^\[Open (.+?)( in Layout View)?\]$/.exec(l)) && formOf(st, m[1])) { f = formOf(st, m[1]); if (st.open.indexOf(f.name) < 0) { st.cur[f.of] = 0; } openIn(st, f.name); f.view = m[2] ? "layout" : "form"; return true; }
    if (!f) { return false; }
    if ((m = /^\[Go to (Form|Layout) View\]$/.exec(l))) { f.view = m[1].toLowerCase(); return true; }
    if ((m = /^\[Close (.+)\]$/.exec(l)) && formOf(st, m[1])) { dropForm(st, formOf(st, m[1])); return true; }
    if ((m = /^\[Save (.+?)(?: as (.+))?\]$/.exec(l)) && same(m[1], f.name)) { keepForm(st, f, m[2]); return true; }
    if ((m = /^\[Search for (.+)\]$/.exec(l))) { i = findNextIn(t, { what: m[1], f: -1, match: "any", only: f.box.map(function (b) { return fieldAt(t, b.f); }) }, null); if (!i) { throw new Error("not found: " + l); } st.cur[t.name] = i[0]; return true; }
    if (f.view !== "layout") { return false; }
    if ((m = /^Form title: (.+)$/.exec(l))) { f.title = m[1]; return true; }
    if ((m = /^\[Move box (\w+) to (\d+)\]$/.exec(l))) { f.box.splice(m[2] - 1, 0, f.box.splice(boxAt(m[1]), 1)[0]); return true; }
    if ((m = /^\[Delete box (\w+)\]$/.exec(l))) { f.box.splice(boxAt(m[1]), 1); return true; }
    if ((m = /^\[Add box (\w+)\]$/.exec(l))) { f.box.push(newBox(t.fields[fieldAt(t, m[1])])); return true; }
    if ((m = /^Box (\w+): (.+)$/.exec(l))) { i = f.box[boxAt(m[1])]; m[2].split(/, (?=(?:Label|Width) = )/).forEach(function (x) { if (x.indexOf("Label = ") === 0) { i.l = x.slice(8); } else { i.w = +x.slice(8); } }); return true; }
    return false;
  }
  function putSort(r, list) { r.sort = list.filter(function (x) { return x[0] && !same(x[0], r.grp); }); }   // the groups have an order of their own
  function putGroup(r, f) { var i = r.box.map(function (b) { return same(b.f, f); }).indexOf(true); r.grp = f; if (i > 0) { r.box.unshift(r.box.splice(i, 1)[0]); } putSort(r, r.sort); }   // Access moves the field of the groups to the left
  function flipTotal(r, f, how) { var n = r.tot.length; r.tot = r.tot.filter(function (x) { return !(same(x[0], f) && x[1] === how); }); if (r.tot.length === n) { r.tot.push([f, how]); } }
  function dropCol(r, k) { var f = r.box.splice(k, 1)[0].f; r.tot = r.tot.filter(function (x) { return !same(x[0], f); }); r.sort = r.sort.filter(function (x) { return !same(x[0], f); }); if (same(r.grp, f)) { r.grp = ""; } }
  function publish(st, r, n) { st.pdf = { n: n, r: r.name, k: fkey(r) }; }
  function reportStep(st, l) {   // the steps of a solution that are about reports. false: this line is about something else
    var m, r = repOf(st, st.act), t = r && srcOf(st, r), i, x = {}, p;
    function sorts(s) { return s.split(", ").map(function (y) { return / \(desc\)$/.test(y) ? [y.slice(0, -7), "desc"] : [y]; }); }
    function colAt(n) { var k = r.box.map(function (b) { return same(b.f, n); }).indexOf(true); if (k < 0) { throw new Error("no column: " + n); } return k; }
    if ((m = /^\[Create a report for (.+)\]$/.exec(l))) { newReport(st, m[1]); return true; }
    if ((m = /^\[Report Wizard: (.+)\]$/.exec(l))) {
      p = m[1].split("; ");
      x = { title: p[p.length - 1], landscape: p[p.length - 2] === "Landscape", columns: p[1].split(", ") };
      p.slice(2, -2).forEach(function (y) { if (y.indexOf("Group = ") === 0) { x.group = y.slice(8); } else if (y.indexOf("Layout = ") === 0) { x.layout = y.slice(9).toLowerCase(); } else { x.sort = sorts(y.slice(7)); } });
      keepForm(st, newReport(st, p[0], x), x.title);
      return true;
    }
    if ((m = /^\[Open (.+?)(?: in (Layout View|Print Preview))?\]$/.exec(l)) && repOf(st, m[1])) { r = repOf(st, m[1]); openIn(st, r.name); r.view = m[2] ? m[2] === "Layout View" ? "layout" : "preview" : "report"; return true; }
    if (!r) { return false; }
    if ((m = /^\[Go to (Report View|Layout View|Print Preview)\]$/.exec(l))) { r.view = { "Report View": "report", "Layout View": "layout", "Print Preview": "preview" }[m[1]]; return true; }
    if ((m = /^\[Close (.+)\]$/.exec(l)) && repOf(st, m[1])) { dropForm(st, repOf(st, m[1])); return true; }
    if ((m = /^\[Save (.+?)(?: as (.+))?\]$/.exec(l)) && same(m[1], r.name)) { keepForm(st, r, m[2]); return true; }
    if (r.view === "preview") {
      if (l === "[Portrait]" || l === "[Landscape]") { r.land = l === "[Landscape]"; return true; }
      if ((m = /^\[Publish PDF: (.+)\]$/.exec(l))) { publish(st, r, m[1]); return true; }
    }
    if (r.view !== "layout") { return false; }
    if ((m = /^Report title: (.+)$/.exec(l))) { r.title = m[1]; return true; }
    if ((m = /^\[Move column (\w+) to (\d+)\]$/.exec(l))) { r.box.splice(m[2] - 1, 0, r.box.splice(colAt(m[1]), 1)[0]); return true; }
    if ((m = /^\[Delete column (\w+)\]$/.exec(l))) { dropCol(r, colAt(m[1])); return true; }
    if ((m = /^\[Add column (\w+)\]$/.exec(l))) { r.box.push(newCell(t.fields[fieldAt(t, m[1])])); return true; }
    if ((m = /^\[Group On (\w+)\]$/.exec(l))) { putGroup(r, r.box[colAt(m[1])].f); return true; }
    if (l === "[Take away the group]") { r.grp = ""; return true; }
    if ((m = /^\[Sort by (.+)\]$/.exec(l))) { putSort(r, sorts(m[1]).map(function (y) { return [t.fields[fieldAt(t, y[0])].n, y[1] ? -1 : 1]; })); return true; }
    if ((m = /^\[(Take away total|Total) (\w+): (Sum|Count Records)\]$/.exec(l))) { flipTotal(r, r.box[colAt(m[2])].f, m[3]); return true; }
    if ((m = /^Column (\w+): (.+)$/.exec(l))) { i = r.box[colAt(m[1])]; m[2].split(/, (?=(?:Heading|Width) = )/).forEach(function (y) { if (y.indexOf("Heading = ") === 0) { i.l = y.slice(10); } else { i.w = +y.slice(8); } }); return true; }
    return false;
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
    form: "M4 4h16v16H4zM7 8.500h3M12 7h5v3h-5zM7 14.500h3M12 13h5v3h-5z", report: "M6 3h9l4 4v14H6zM15 3v4h4M9 11h7M9 14.500h7M9 18h4", key: "M7 8a4 4 0 1 0 .1 0M11 12h10M17 12v4M21 12v4", sheet: "M3 5h18v14H3zM3 10h18M9.500 5v14", design: "M4 20l2-5L16 5l3 3L9 18zM13 8l3 3M4 4h6M4 4v6",
    insert: "M3 4h18v5H3zM3 19h18M12 12v5M9.500 14.500h5", remove: "M3 4h18v5H3zM3 19h18M9 12l6 5M15 12l-6 5", create: "M3 5h12v14H3zM3 10h12M9 5v14M19 9v6M16 12h6",
    relate: "M3 4h7v7H3zM3 6.500h7M14 13h7v7h-7zM14 15.500h7M10 8h2v9h2", reledit: "M3 4h7v7H3zM3 6.500h7M10 8h2v5M13 20l1.500-4 5-5 2.500 2.500-5 5z",
    asc: "M7 4v15M3.5 15.5L7 19l3.5-3.5M14 10l3-7 3 7M15 8h4M14.5 13.5h5L14.5 20h5", desc: "M7 4v15M3.5 15.5L7 19l3.5-3.5M14.5 3.500h5L14.5 10h5M14 20l3-7 3 7M15 18h4", unsort: "M7 4v15M3.5 15.5L7 19l3.5-3.5M14 9l6 6M20 9l-6 6",
    filter: "M3 5h18l-7 8v7l-4-2v-5z", pick: "M3 4h13l-5 6v6l-3-1.500v-4.500zM17 11l-3.500 6h3.500l-1.500 4.500 5-6.500h-3.500l1.500-4z", toggle: "M3 5h14l-5.500 6v7l-3-1.500v-5.500zM17 14v7M14.500 18.500L17 21l2.500-2.500M20.500 14v-4", unfilter: "M3 5h14l-5.500 6v7l-3-1.500v-5.500zM15 14l6 6M21 14l-6 6", find: "M10 4a6 6 0 1 0 .1 0M14.500 14.500L21 21",
    qcreate: "M3 4h9v6M3 8h9M3 4v10h5M14 20l2-5 5-5 2.500 2.500-5 5zM7 4v10", run: "M12 4v10M12 18.500v.500", addt: "M3 5h12v14H3zM3 10h12M9 5v14M19 9v6M16 12h6", delcol: "M4 4h5v16H4zM13 9l7 7M20 9l-7 7",
    wizard: "M4 4h12v7M4 4v16h7M7 8h6M7 12h3M13 21l7-7M18 9v3M22 13h-3M15 10l1.500 1.500", layout: "M4 4h16v16H4zM4 9h16M8 13h8v3H8zM18 14.500h2", addbox: "M3 5h11v14H3zM6 9h5M6 13h5M19 9v6M16 12h6",
    preview: "M13 3H5v18h7M13 3l4 4v3M13 3v4h4M16 12a3.500 3.500 0 1 0 .1 0M18.600 18l2.900 3", group: "M4 5h6M4 5v14M4 9.500h3M10 9.500h10M4 14h3M10 14h10M4 19h3M10 19h10", total: "M17 7V4H6l6 8-6 8h11v-3", port: "M6 3h12v18H6zM9 8h6M9 12h6M9 16h4", land: "M3 6h18v12H3zM6 10h12M6 14h8", pdf: "M6 3h9l4 4v14H6zM15 3v4h4M12 10v7M9 14.500l3 3 3-3", zoom: "M10 4a6 6 0 1 0 .1 0M14.500 14.500L21 21M7.500 10h5M10 7.500v5", shutp: "M6 3h9l4 4v14H6zM9.500 11l6 6M15.500 11l-6 6",
    import: "M13 3H5v18h8M13 3l4 4v4M13 3v4h4M22 16h-10M15.500 12.5L12 16l3.500 3.500", pencil: "M5 19l1-4L16.5 4.500l3 3L9 18z"
  };
  ICON.qprops = "M4 4h16v16H4zM4 9h16M8 13h3M8 16.500h3M14 13h3M14 16.500h3"; ICON.rdes = ICON.design; ICON.dlabel = "M4 19l5-14 5 14M6 14.500h6M16 19v-8M16 13a3 3 0 1 1 0 4"; ICON.dtext = "M3 6h18v12H3zM7 9v6M6 9h2M6 15h2"; ICON.labels = "M3 4h8v7H3zM13 4h8v7h-8zM3 13h8v7H3zM13 13h8v7h-8z";
  ICON.fkind = "M4 6a2.500 2.500 0 1 0 .1 0M12 7h8M4 14a2.500 2.500 0 1 0 .1 0M12 16h8"; ICON.ffont = "M4 19l6-15 6 15M6 14h8M17 19h4"; ICON.fgap = "M4 4h16v4H4zM4 16h16v4H4zM12 9.500v5M10 12.500l2 2 2-2";
  ICON.qtype = "M3 4h8v7H3zM13 4h8v7h-8zM3 13h8v7H3zM15 14l5 3-5 3z"; ICON.qtot = ICON.total; ICON.qwiz = ICON.wizard; ICON.fsub = "M4 3h16v18H4zM7 7h10M7 11h10v7H7zM7 14.500h10M12 11v7"; ICON.fcalc = "M5 3h14v18H5zM8 7h8M8 12h2M14 12h2M8 16.500h2M14 16.500h2"; ICON.fbtn = "M3 8h18v8H3zM8 12h8"; ICON.fnote = "M4 4h16v12H10l-4 4v-4H4zM8 8h8M8 12h5"; ICON.export = "M13 3H5v18h8M13 3l4 4v4M13 3v4h4M12 16h10M18.500 12.500L22 16l-3.500 3.500"; ICON.sboard = "M4 4h16v16H4zM7 8h3M12 8h5M7 12h3M12 12h5M7 16h3M12 16h5"; ICON.navf = "M3 5h18v14H3zM3 9h18M9 5v4M15 5v4";
  ICON.rview = ICON.report; ICON.rlay = ICON.layout; ICON.rwizard = ICON.wizard; ICON.addcol = ICON.addbox;
  var KINDS = [["tables", "Tables", "table"], ["queries", "Queries", "query"], ["forms", "Forms", "form"], ["reports", "Reports", "report"]];

  /* Builds one database window in mount. o: { base, edits (saved work), task, onChange(code), noHelp }. */
  function buildBase(mount, o) {
    var base = o.base || {}, st = null, edit = null, hold = null, moved = false, last = null, picked = "";
    // edit: the record that is being changed: {t, row, was (its values before, null for a new record)}. hold: a cell whose value Access cannot store
    // moved: the cursor came to the cell with the keys, so its whole value is selected. last: the last saved change, for Undo
    var st0 = MORE ? base : {};   // the options that need js/access-igcse.js
    var X1 = base.adv && WIN ? WIN : null, shot = null, holdShot = false;   // Access Advanced. shot: the work before a query that changed data, for Undo
    function has(tool) { return !base.tools || base.tools.indexOf(tool) >= 0; }
    var others = [].concat((base.query ? [] : base.queries || []).map(function (x) { return ["query", x]; }), (base.form ? [] : base.forms || []).map(function (x) { return ["form", x]; }), (base.report ? [] : base.reports || []).map(function (x) { return ["report", x]; }));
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
    if (base.design || base.create || base.query) { ribbonButton("design", "Design View", "Change the design of this table", function () { if (queryOf(st, st.act)) { if (qd()) { runNow(true); } else { designQuery(); } } else { setView(!des()); } }); }
    if (base.query) {
      ribbonButton("qcreate", "Query Design", "Create a new query in Design View", createQuery);
      ribbonButton("run", "Run", "Run the query and see the result", function () { runNow(false); });
      ribbonButton("addt", "Add Tables", "Choose the table that the query asks", function () { if (relOn()) { askRelTables(); } else { askTables(); } });
      ribbonButton("delcol", "Delete Columns", "Take this field out of the grid", deleteCol);
    }
    if (base.query && base.calc) { ribbonButton("qprops", "Property Sheet", "The format of the selected column", function () { MORE.queryProps(ui, qd(), qcol); }); }
    if (X1 && base.query) {
      ribbonButton("qtype", "Query Type", "Select, Crosstab, Make Table, Append, Update or Delete", function () { X1.askType(ui, qd()); });
      ribbonButton("qtot", "Totals", "Show or hide the row Total", function () { var q = qd(), now = !q.g; if (q.k === "crosstab") { say("A crosstab query always has the row Total.", true); return; } ui.queryChange(function () { ADV.setTotals(q, now); }, now ? "The grid has a row Total now." : "The row Total is gone.", [0, "f"]); });
      ribbonButton("qwiz", "Query Wizard", "Make a crosstab query, or find duplicates", function () { if (!commit(true)) { back(); return; } X1.askWizard(ui); });
    }
    if (base.relate) {
      ribbonButton("relate", "Relationships", "Link two tables (Database Tools > Relationships)", openRel);
      if (!btn.addt) { ribbonButton("addt", "Add Tables", "Choose the tables that you want to link", askRelTables); }
      ribbonButton("reledit", "Edit Relationships", "Choose the two fields, or change a relationship", function () { askRel(null, oneLink()); });
    }
    if (base.create) { ribbonButton("create", "Table Design", "Create a new table in Design View", createTable); }
    if (base.form) {
      ribbonButton("layout", "Layout View", "Change how the form looks", flipForm);
      ribbonButton("form", "Form", "Make a form with all the fields of a table", makeForm);
      ribbonButton("wizard", "Form Wizard", "Make a form step by step", formWizard);
      ribbonButton("addbox", "Add Existing Fields", "Put a field on the form", askBox);
      if (st0.formMore) {
        ribbonButton("fkind", "Controls", "Make the selected box a drop-down list or radio buttons", function () { var f = lay(), b = f.box[fsel]; if (!b) { say("Click a box first. Then click Controls.", true); return; } MORE.askControl(ui, f, b); });
        ribbonButton("ffont", "Font", "Change the font and the sizes", function () { MORE.askFonts(ui, lay()); });
        if (X1) {
          ribbonButton("fsub", "Subform", "Show the matching records of another table (Subform/Subreport)", function () { X1.askSub(ui, lay()); });
          ribbonButton("fcalc", "Text Box", "A box that works out a value", function () { X1.askCalc(ui, lay()); });
          ribbonButton("fbtn", "Button", "A button that does something", function () { X1.askButton(ui, lay()); });
          ribbonButton("fnote", "Label", "Instructions for the user, and a box that stands out", function () { X1.askNote(ui, lay()); });
        }
        ribbonButton("fgap", "Spacing", "Change the space between the fields", function () { MORE.askGap(ui, lay()); });
      }
    }
    if (base.report) {
      ribbonButton("rview", "Report View", "Read the report", function () { goReport("report"); });
      ribbonButton("rlay", "Layout View", "Change how the report looks", function () { goReport("layout"); });
      if (st0.reportMore || st0.labels) {
        ribbonButton("rdes", "Design View", "See the sections of the report", function () { goReport("design"); });
        ribbonButton("dlabel", "Label", "Put words in a section", function () { MORE.askItem(ui, rob(), "l"); });
        ribbonButton("dtext", "Text Box", "Put a formula in a section", function () { MORE.askItem(ui, rob(), "c"); });
      }
      if (st0.labels) { ribbonButton("labels", "Labels", "Make labels step by step", function () { if (!commit(true)) { back(); return; } var of = source(); if (!of) { say("Click a table or a query in the Navigation Pane first. Then click Labels.", true); return; } MORE.labelWizard(ui, of); }); }
      ribbonButton("preview", "Print Preview", "See the pages as they will look on paper", function () { goReport("preview"); });
      ribbonButton("report", "Report", "Make a report with all the fields of a table or query", makeReport);
      ribbonButton("rwizard", "Report Wizard", "Make a report step by step", reportWizard);
      ribbonButton("group", "Group & Sort", "Choose the groups and the order of the records", askGroup);
      ribbonButton("total", "Totals", "Count or add up the selected column", askTotal);
      ribbonButton("addcol", "Add Existing Fields", "Put a field on the report", askBox);
      ribbonButton("port", "Portrait", "Turn the page upright", function () { turnPage(false); });
      ribbonButton("land", "Landscape", "Turn the page on its side", function () { turnPage(true); });
      ribbonButton("zoom", "Zoom", "Make the page bigger or smaller", function () { big = !big; fitPages(); say(big ? "The page is bigger. Scroll to see all of it." : "You see the whole width of the page."); });
      ribbonButton("pdf", "PDF or XPS", "Make a PDF of this report (External Data > PDF or XPS)", askPdf);
      ribbonButton("shutp", "Close Print Preview", "Go back to the report", function () { goReport("report"); });
    }
    if (X1 && base.export) { ribbonButton("export", "Export", "Save a table, query or report as a file (External Data > Export)", function () { if (!commit(true)) { back(); return; } X1.askExport(ui); }); }
    if (X1 && base.menu) {
      ribbonButton("sboard", "Switchboard Manager", "Make a menu with buttons", function () { X1.askMenu(ui, "switch"); });
      ribbonButton("navf", "Navigation", "Make a Navigation Form (Create > Navigation)", function () { X1.askMenu(ui, "nav"); });
    }
    ribbonButton("undo", "Undo", "Undo the last change (Esc)", function () { undo(true); });
    if (has("new")) { ribbonButton("add", "New", "Go to the new record row (Ctrl + +)", toNew); }
    if (has("delete")) { ribbonButton("del", "Delete", "Delete the current record (Ctrl + -)", askDelete); }
    if (base.design || base.create) {
      ribbonButton("key", "Primary Key", "Make this field the primary key", function () { setKey(false); });
      ribbonButton("insert", "Insert Rows", "Add an empty row above this field", insertField);
      ribbonButton("remove", "Delete Rows", "Delete this field", deleteField);
    }
    if (base.sort) {
      ribbonButton("asc", "Ascending", "Sort this field in ascending order", function () { doSort(col, 1); });
      ribbonButton("desc", "Descending", "Sort this field in descending order", function () { doSort(col, -1); });
      ribbonButton("unsort", "Remove Sort", "Take away every sort (Clear All Sorts)", removeSort);
    }
    if (base.filter) {
      ribbonButton("filter", "Filter", "Choose which values of this field you see", function () { askFilter(col); });
      ribbonButton("pick", "Selection", "Filter by the value you clicked", askSelection);
      ribbonButton("toggle", "Toggle Filter", "Switch the filters off and on", toggleFilter);
      ribbonButton("unfilter", "Clear All Filters", "Take away every filter (Advanced > Clear All Filters)", clearFilters);
    }
    if (base.find) { ribbonButton("find", "Find", "Find a value (Ctrl + F)", openFind); }
    if (base.import) { ribbonButton("import", "Text File", "Import a text file (External Data > New Data Source > From File > Text File)", askImport); }
    ribbonButton("save", "Save", "Save (Ctrl + S)", doSave);
    if (base.save) { ribbonButton("saveas", "Save Database As", "Save the whole database with a new name", saveFile); }
    var msgBar = elx("div", "acc-msgbar"), work = elx("div", "acc-work"), side = elx("div", "acc-side"), main = elx("div", "acc-main");
    var sideHead = button("acc-sidehead", null, togglePane), sideList = elx("div", "acc-sidelist");
    sideHead.innerHTML = '<span class="acc-sidename">All Access Objects</span><span class="acc-shutter" aria-hidden="true"></span>';
    sideHead.title = "Show or hide the Navigation Pane (F11)";
    side.appendChild(sideHead);
    side.appendChild(sideList);
    var tabs = elx("div", "acc-tabs"), sheet = elx("div", "acc-sheet"), scroll = elx("div", "acc-scroll"), props = elx("div", "acc-props"), recBar = elx("div", "acc-recbar"), dialog = elx("div", "acc-dialog");
    tabs.setAttribute("role", "group");
    tabs.setAttribute("aria-label", "Open objects");
    recBar.setAttribute("role", "group");
    recBar.setAttribute("aria-label", "Record buttons");
    dialog.hidden = true;
    var qtop = elx("div", "acc-qtop");   // the fields of the table, over the design grid of a query
    if (base.query) { sheet.appendChild(qtop); }
    sheet.appendChild(scroll);
    props.setAttribute("role", "group");
    props.setAttribute("aria-label", "Field Properties");
    sheet.appendChild(props);
    var alertBox = elx("p", "acc-alert");   // the message of a rule, a list or a required field, inside the window
    alertBox.hidden = true;
    sheet.appendChild(alertBox);
    var findBox = elx("div", "acc-find"), fnd = {};   // Find lies under the table, so you can see the record that it finds
    findBox.hidden = true;
    if (base.find) { sheet.appendChild(findBox); }
    var fpanel = elx("div", "acc-fpanel");   // the buttons for the box that is selected in Layout View
    fpanel.setAttribute("role", "group");
    fpanel.setAttribute("aria-label", "Move and resize");
    fpanel.hidden = true;
    if (base.form || base.report) { sheet.appendChild(fpanel); }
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
    function tell() { if (!holdShot) { shot = null; } if (o.onChange) { o.onChange(writeEdits(st, base)); } }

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
    var recFlt = button("acc-rec acc-rec-flt", null, toggleFilter), col = 0;   // col: the current field, which the buttons for sort, find and filter use
    if (base.filter) { recBar.appendChild(recFlt); }
    var seek = elx("input", "acc-search"), seekLast = null;   // Search, beside the record buttons: goes to the first match while you type. Enter goes to the next one
    seek.type = "text"; seek.placeholder = "Search"; seek.autocomplete = "off"; seek.spellcheck = false; seek.enterKeyHint = "search";
    seek.setAttribute("autocapitalize", "off"); seek.setAttribute("autocorrect", "off"); seek.setAttribute("aria-label", "Search");
    if (base.form) { recBar.appendChild(seek); }
    seek.addEventListener("focus", function () { if (!commit(true)) { back(); } });
    seek.addEventListener("input", function () { seekLast = null; seekNow(); });
    seek.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); seekNow(); } else if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); seek.value = ""; unfound(); say(""); } });
    function unfound() { var x = scroll.querySelector(".is-found"); if (x) { x.classList.remove("is-found"); } }
    function seekNow() {
      var t = tab(), o = { what: seek.value, f: -1, match: "any", only: order(t) }, hit;
      unfound();
      if (!tidy(seek.value)) { return; }
      hit = findNextIn(t, o, seekLast) || seekLast && findNextIn(t, o, null);
      seekLast = hit;
      if (!hit) { say("Nothing here matches \u201c" + tidy(seek.value) + "\u201d.", true); return; }
      st.cur[t.name] = hit[0];
      marks();
      tell();
      cellAt(hit[0], hit[1]).closest("td").classList.add("is-found");
      if (!single()) { show(cellAt(hit[0], hit[1])); }
      say("Record " + (hit[0] + 1) + ": " + shown(t.fields[hit[1]], t.rows[hit[0]].v[hit[1]]) + ".");
    }
    recBox.addEventListener("focus", function () { recBox.select(); });
    recBox.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); var n = parseInt(recBox.value, 10); if (n >= 1 && n <= tab().rows.length) { goTo(n - 1, true); } else { marks(); recBox.select(); say("Type a record number from 1 to " + tab().rows.length + ".", true); } }
      else if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); marks(); recBox.select(); }
    });
    recBox.addEventListener("blur", function () { if (tab()) { marks(); } });

    // --- What js/access-igcse.js needs of this window
    function reDraw(words) { draw(); tell(); say(words); }
    var ui = { el: elx, button: button, choice: choice, textField: textField, message: message, option: option, ask: ask, shut: shut, say: say, escTo: escTo, sortRow: sortRow, objectProblem: objectProblem, scroll: scroll, panel: fpanel, sel: null,
      st: function () { return st; }, noChange: function () { return noChange(null); }, alert: function (t) { alertBox.textContent = t; alertBox.hidden = false; say(t, true); }, newShown: newFormShown,
      queryChange: function (fn, words, focus, quiet) { qkeep(); fn(); if (quiet) { qwidths(); queryMarks(); } else { drawQuery(focus); } tell(); say(words); },
      kit: Object.assign({ queryOf: queryOf, formOf: formOf, repOf: repOf, tableOf: tableOf, fieldAt: fieldAt, shown: shown, srcOf: srcOf }, KIT), cannot: function (x) { cannot(x); }, dialog: function () { return dialog; }, openObject: function (n) { openObject(n); }, ready: function () { if (commit(true)) { return true; } back(); return false; },
      remember: function () { shot = writeEdits(st, base); }, redraw: function (words) { st.qs.forEach(function (q) { q.out = null; }); holdShot = true; draw(); tell(); holdShot = false; say(words); toTab(); }, newQueryShown: function (words) { qsteps = []; qcol = 0; picked = ""; if (small) { setPane(false); } draw(); tell(); say(words); toTab(); },
      command: function (n) { if (n === "Add Record") { toNew(); } else if (n === "Save Record") { if (commit(true)) { say("The record is saved."); } else { back(); } } else if (n === "Close Form") { closeObject(st.act); } else { goTo({ First: 0, Previous: at() - 1, Next: at() + 1, Last: tab().rows.length - 1 }[n.split(" ")[0]]); } },
      repChange: function (fn, words) { fsteps.push(fkey(rob())); fn(); if (rob().view === "layout") { redoLayout(words); } else { reDraw(words); } },
      formChange: function (fn, words) { var k = fsel; fkeep(); fn(); fsel = k; redoLayout(words); } };

    // --- Where we are
    function qd() { var q = queryOf(st, st.act); return q && q.view === "design" ? q : null; }     // the query that is open in Design View
    function tab() { var t = sheetOf(st, st.act); return t && t.view !== "design" ? t : null; }   // the table that is open in Datasheet View
    function des() { var t = tableOf(st, st.act); return t && t.view === "design" ? t : null; }     // the table that is open in Design View
    function at() { return curOf(st, tab()); }
    function fob() { return formOf(st, st.act); }                                                    // the form that is open
    function relOn() { return !!base.relate && st.act === REL; }                                      // the Relationships window is open
    function rob() { return repOf(st, st.act); }                                                     // the report that is open
    function lay() { var f = fob() || rob(); return f && f.view === "layout" ? f : null; }           // the form or report that is open in Layout View
    function single() { var f = fob(); return !!f && f.view !== "layout" && f.lay === "columnar"; }   // Form View with one record on the screen
    function order(t) { var f = fob(); return f ? f.box.map(function (b) { return fieldAt(t, b.f); }) : t.fields.map(function (x, i) { return i; }); }   // the fields that you see, from first to last
    function rowOf(t, k) { return t.rows.filter(function (r) { return r.k === k; })[0] || null; }
    function paint() { scroll.textContent = ""; drawTable(tab()); }
    function trOf(k) { return scroll.querySelector('tr[data-k="' + k + '"]'); }
    function cellIn(tr, f) { return tr ? tr.querySelector('[data-f="' + f + '"]') : null; }
    function cellAt(i, f) { var t = tab(), seen1 = order(t); if (seen1.indexOf(f) < 0) { f = seen1[0]; } return cellIn(trOf(i >= t.rows.length ? 0 : t.rows[i].k), f); }
    function field() { var a = DOC.activeElement; return a && scroll.contains(a) && a.hasAttribute("data-f") ? +a.getAttribute("data-f") : -1; }
    function focusCell(c, keys) {   // keys: came with the keyboard or a button, so the whole value is selected
      if (!c) { return; }
      moved = !!keys;
      c.focus({ preventScroll: true });
      if (keys && c.type === "text") { c.select(); }
      show(c);
    }
    function show(c) {   // scrolls the table (and the page when needed) so that the cell is not under the fields that stay in place
      if (single()) { c.closest("td").scrollIntoView({ block: "nearest" }); return; }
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
        t.fields.forEach(function (f, i) { var x = cellIn(tr, i); if (!x) { return; } if (f.t === "auto") { x.value = shown(f, row.v[i]); } name(x, t, i, t.rows.length); });
        if (!single()) { tr.parentNode.appendChild(drawRow(t, null, t.rows.length)); }
      }
      marks();
    }
    function raw(c) { return c.type === "checkbox" ? c.checked : c.value; }
    function changedCell(c) { var t = tab(), row = rowOf(t, +c.closest("tr").getAttribute("data-k")), f = +c.getAttribute("data-f"); return c.type === "text" && c.value !== (row ? shown(t.fields[f], row.v[f]) : t.fields[f].t === "auto" ? "(New)" : shown(t.fields[f], emptyRow(t)[f])); }
    function leave(c) {   // the cursor goes to another field: is the value one that this field can hold?
      var t = tab(), row = rowOf(t, +c.closest("tr").getAttribute("data-k")), f = +c.getAttribute("data-f");
      if (!row || !edit || edit.row !== row || c.readOnly) { return true; }
      var r = read(t.fields[f], raw(c));
      if (r.bad) { hold = c; c.setAttribute("aria-invalid", "true"); say(r.bad, true); return false; }
      var as = seenAs(t, f).radio ? t.fields[f] : seenAs(t, f);
      if (as.li && r.v !== null) { r.v = inList(as, r.v) || r.v; }   // "dog" becomes "Dog", as it is in the list
      var no = valueProblem(as, r.v);
      if (no) { return stopAt(c, no); }
      row.v[f] = r.v;
      if (c.type === "text") { c.value = shown(t.fields[f], r.v); }
      free();
      return true;
    }
    function stopAt(c, why) { hold = c; c.setAttribute("aria-invalid", "true"); alertBox.textContent = why; alertBox.hidden = false; say(why + " Or press Esc.", true); return false; }
    function free() { alertBox.hidden = true; if (hold) { hold.removeAttribute("aria-invalid"); hold = null; } }
    function openCell() { return edit ? Array.prototype.filter.call(trOf(edit.row.k).querySelectorAll("[data-f]"), changedCell)[0] || null : null; }
    function commit(quiet) {   // saves the record that is being changed. false: something is wrong, and the record stays open
      if (!edit) { return true; }
      var c = openCell(), t = edit.t, row = edit.row, bad;
      if (c && !leave(c)) { return false; }
      bad = keyProblem(t, row);
      if (bad) { say(bad, true); hold = cellIn(trOf(row.k), fieldAt(t, keyNames(t)[0])); hold.setAttribute("aria-invalid", "true"); return false; }
      var kin = relProblem(st, t.src || t, fullRow(t, row), t.src ? row.src.v : edit.was);
      if (kin) {
        c = cellIn(trOf(row.k), t.src ? t.at.indexOf(kin.f) : kin.f);
        if (c) { return stopAt(c, kin.bad); }
        alertBox.textContent = kin.bad; alertBox.hidden = false; say("This record cannot be saved. Press Esc to leave it.", true);
        return false;
      }
      var gap = missing(t, row);
      if (gap >= 0 && !cellIn(trOf(row.k), gap)) { alertBox.textContent = "You must enter a value in the field " + t.fields[gap].n + ", but it is not on this form."; alertBox.hidden = false; say("This record cannot be saved. Press Esc to leave it.", true); return false; }
      if (gap >= 0) { return stopAt(cellIn(trOf(row.k), gap), "You must enter a value in the field " + t.fields[gap].n + "."); }
      if (edit.was && JSON.stringify(edit.was) === JSON.stringify(row.v)) { edit = null; marks(); return true; }
      last = { t: t, k: row.k, was: edit.was };
      pushBack(t, row);
      edit = null;
      fit(t);
      marks();
      tell();
      if (!quiet) { say("Record " + (t.rows.indexOf(row) + 1) + " is saved."); }
      return true;
    }
    function fullRow(t, row) { var v; if (!t.src) { return row.v; } v = row.src.v.slice(); t.at.forEach(function (f, i) { v[f] = row.v[i]; }); return v; }   // a record in the result of a query -> the values of the whole record
    function back() { focusCell(hold); }   // to the cell that needs a different value
    function undo(all) {   // Esc: first the field, then the record. The button can also take back the last saved change, as Undo does in Access
      if (shot !== null && !edit && !hold) { var before1 = shot; shot = null; setAll(before1); tell(); say("The change of the query is taken back. Real Access cannot do this."); return true; }
      var c = DOC.activeElement, t, row, i;
      c = hold || (edit && scroll.contains(c) && c.hasAttribute("data-f") && changedCell(c) ? c : openCell());
      if (c && edit) {
        i = +c.getAttribute("data-f");
        c.value = shown(edit.t.fields[i], edit.row.v[i]);
        free();
        if (edit.was && JSON.stringify(edit.was) === JSON.stringify(edit.row.v)) { edit = null; }
        marks();
        focusCell(c, true);
        say("This field is back as it was.");
        return true;
      }
      if (edit) {
        t = edit.t; row = edit.row; i = Math.max(0, field());
        alertBox.hidden = true;
        if (edit.was) { row.v = edit.was; edit = null; refill(t, row); say("The whole record is back as it was."); }
        else { t.rows.splice(t.rows.indexOf(row), 1); edit = null; dropRow(row.k); st.cur[t.name] = t.rows.length; say("The new record is gone. Nothing was saved."); }
        marks();
        focusCell(cellAt(at(), i), true);
        return true;
      }
      if (all && qd()) { return undoQuery(); }
      if (all && (lay() || fob() && fsteps.length && !last)) { return undoForm(); }
      if (all && des()) { return undoDesign(); }
      if (all && last && last.t === tab() && rowOf(last.t, last.k)) {
        t = last.t; row = rowOf(t, last.k); i = t.rows.indexOf(row);
        if (last.was) { row.v = last.was; pushBack(t, row); refill(t, row); } else { t.rows.splice(i, 1); dropRow(row.k); }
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
    function refill(t, row) { var tr = trOf(row.k); t.fields.forEach(function (f, i) { var c = cellIn(tr, i); if (!c) { return; } if (c.type === "checkbox") { c.checked = !!row.v[i]; } else { c.value = shown(f, row.v[i]); } });  syncRadios(tr); }
    function dropRow(k) { if (single()) { scroll.querySelector("tbody tr").setAttribute("data-k", "gone"); return; } var tr = trOf(k); if (tr) { tr.parentNode.removeChild(tr); } var t = tab(); Array.prototype.forEach.call(scroll.querySelectorAll("tbody tr"), function (x, i) { order(t).forEach(function (j) { name(cellIn(x, j), t, j, i + 1); }); }); }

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
    function canAdd(t) { return has("new") && t.lock !== true && !t.src; }   // new records go in the table, not in the result of a query
    function toNew() {
      var t = tab();
      if (!t) { say("Open a table first.", true); return; }
      if (!canAdd(t)) { say("You cannot add records to this table.", true); return; }
      if (!commit(true)) { back(); return; }
      st.cur[t.name] = t.rows.length;
      marks();
      var f = order(t).filter(function (x) { return !locked(t, x); })[0];   // the first field that you can type in
      focusCell(cellAt(t.rows.length, f), true);
      say(single() ? "This is an empty record. Type in the boxes." : "Type in the new record row.");
    }
    function step(c, d) {   // Tab and Shift + Tab. false: the browser moves on, out of the table
      var t = tab(), ord = order(t), n = ord.length, tr = c.closest("tr"), i = Array.prototype.indexOf.call(tr.parentNode.children, tr), f = ord.indexOf(+c.getAttribute("data-f")) + d;
      if (single() && (f < 0 || f >= n)) {   // the next record, or the one before
        i = at() + d;
        if (i < 0 || i >= t.rows.length + (canAdd(t) ? 1 : 0)) { return false; }
        goTo(i);
        if (at() === i) { focusCell(cellAt(i, ord[d > 0 ? 0 : n - 1]), true); }
        return true;
      }
      if (f < 0) { f = n - 1; i--; } else if (f >= n) { f = 0; i++; }
      var row = tr.parentNode.children[i];
      if (!row) { return false; }
      focusCell(cellIn(row, ord[f]), true);
      return true;
    }

    // --- Drawing the datasheet
    function widths(t) { return plainWidths(t).map(function (w, i) { return base.sort || base.filter ? Math.max(w, t.fields[i].n.length + 6) : w; }); }   // with room for the arrow beside the name
    function plainWidths(t) { return t.fields.map(function (f, i) { return f.t === "yesno" ? Math.max(6, f.n.length + (MORE ? 3.500 : 2)) : Math.min(30, Math.max(f.n.length + 2, f.t === "auto" ? 7 : 6, allRows(t).reduce(function (m, r) { return Math.max(m, shown(f, r.v[i]).length + 3); }, shown(f, emptyRow(t)[i]).length + 2)) + (f.li ? 4 : 0)); }); }
    function labelOf(t, f) { var x = fob(), b = x && x.box.filter(function (y) { return same(y.f, t.fields[f].n); })[0]; return b ? b.l : t.fields[f].n; }   // a form has its own label for a field
    function name(c, t, f, n) { c.setAttribute("aria-label", labelOf(t, f) + ", " + (n > t.rows.length ? "new record" : "record " + n)); }
    function seenAs(t, j) {   // the field as the form shows it: with a drop-down list or radio buttons (Access Intermediate)
      var f = t.fields[j], fo = fob(), b = fo && fo.m && fo.box.filter(function (x) { return same(x.f, f.n); })[0];
      return b && b.c === "combo" ? Object.assign({}, f, { li: b.li, lo: true }) : b && b.c === "radio" ? Object.assign({}, f, { li: b.li, radio: true }) : f;
    }
    function radios(td, c, f, v) {   // the text box has the number, and the buttons change it
      var g = elx("span", "acc-radios");
      g.setAttribute("role", "radiogroup");
      g.setAttribute("aria-label", labelOf(tab(), fieldAt(tab(), f.n)));
      td.classList.add("has-radio");
      c.tabIndex = -1;
      f.li.forEach(function (x, k) {
        var o1 = option("radio", "acc-og-" + f.n, x, v === k + 1);
        o1[1].addEventListener("change", function () { focusCell(c); c.value = String(k + 1); begin(c); leave(c); marks(); say(x + " is chosen. The table stores " + (k + 1) + "."); o1[1].focus({ preventScroll: true }); });
        g.appendChild(o1[0]);
      });
      td.appendChild(g);
    }
    function syncRadios(tr) { Array.prototype.forEach.call(tr.querySelectorAll(".has-radio"), function (td) { var v = td.querySelector("[data-f]").value; Array.prototype.forEach.call(td.querySelectorAll('input[type="radio"]'), function (x, k) { x.checked = v === String(k + 1); }); }); }
    function drawRow(t, row, i) {   // row null: the new record row
      var tr = elx("tr", row ? "" : "is-new"), mark = elx("td", "acc-mark"), fresh = row ? null : emptyRow(t);   // the default values show in the new record row
      tr.setAttribute("data-k", row ? row.k : 0);
      var pick = button("acc-pick", null, function () { choose(tr); });
      pick.tabIndex = -1;
      pick.setAttribute("aria-label", row ? "Select record " + (i + 1) : "New record");
      mark.appendChild(pick);
      tr.appendChild(mark);
      order(t).forEach(function (j, nth) {
        var f = seenAs(t, j), tick = f.t === "yesno" && f.dc !== "text", td = elx("td", "acc-" + f.t + (nth === 0 && !single() ? " is-pin" : "")), c = elx("input", tick ? "acc-tick" : "acc-cell");
        c.type = tick ? "checkbox" : "text";
        c.setAttribute("data-f", j);
        name(c, t, j, i + 1);
        if (tick) { c.checked = !!(row || { v: fresh }).v[j]; if (locked(t, j)) { c.setAttribute("aria-readonly", "true"); } }
        else {
          if (f.t === "text" && f.s < 255) { c.maxLength = f.s; }
          c.value = row ? shown(f, row.v[j]) : f.t === "auto" ? "(New)" : shown(f, fresh[j]);
          c.readOnly = locked(t, j);
          c.autocomplete = "off";
          c.spellcheck = false;
          c.setAttribute("autocapitalize", f.t === "text" ? "sentences" : "off");
          c.setAttribute("autocorrect", "off");
          c.enterKeyHint = "next";
          if (f.t === "number" || f.t === "money") { c.inputMode = "decimal"; }
        }
        if (locked(t, j)) { td.classList.add("is-locked"); }
        if (single()) { var lb = elx("span", "acc-flabel", labelOf(t, j)); lb.addEventListener("click", function () { focusCell(c, true); }); td.appendChild(lb); if (f.t !== "yesno") { c.style.width = "calc(" + fob().box[nth].w + "ch + " + (f.li ? 46 : 20) + "px)"; } }
        td.appendChild(c);
        if (f.radio) { radios(td, c, f, row ? row.v[j] : fresh[j]); }
        if (f.li && !f.radio && !locked(t, j)) {   // a drop-down list: a text box with an arrow
          var drop = button("acc-drop", null, function () { if (pop && pop.c === c) { closeList(); } else { openList(c); } });
          td.classList.add("has-list");
          c.setAttribute("role", "combobox");
          c.setAttribute("aria-expanded", "false");
          drop.tabIndex = -1;
          drop.setAttribute("aria-label", "Open the list of " + f.n);
          drop.addEventListener("pointerdown", function (e) { e.preventDefault(); });
          td.appendChild(drop);
        }
        tr.appendChild(td);
      });
      return tr;
    }

    // --- The choices of a drop-down list. It opens with the arrow, F4 or Alt + Down
    var pop = null;   // {c: the text box, ul: the list, i: the marked choice}
    function openList(c) {
      if (hold && hold !== c) { back(); return; }
      var f = seenAs(tab(), +c.getAttribute("data-f"));
      closeList();
      if (DOC.activeElement !== c) { c.inputMode = "none"; focusCell(c); c.addEventListener("blur", function () { c.inputMode = ""; }, { once: true }); }   // no phone keyboard over the list
      if (edit && edit.row.k !== +c.closest("tr").getAttribute("data-k")) { return; }   // the record before this one is not right yet
      pop = { c: c, ul: elx("ul", "acc-list"), i: f.li.indexOf(inList(f, c.value)) };
      pop.ul.setAttribute("role", "listbox");
      pop.ul.setAttribute("aria-label", f.n);
      f.li.forEach(function (x, k) {
        var li = elx("li", "", x);
        li.setAttribute("role", "option");
        li.id = "acc-opt-" + k;
        li.addEventListener("pointerdown", function (e) { e.preventDefault(); });
        li.addEventListener("click", function () { choosePop(k); });
        pop.ul.appendChild(li);
      });
      root.appendChild(pop.ul);
      c.setAttribute("aria-expanded", "true");
      placeList();
      markList(pop.i);
    }
    function placeList() { if (!pop) { return; } var r = pop.c.closest("td").getBoundingClientRect(), o = root.getBoundingClientRect(); pop.ul.style.top = r.bottom - o.top + "px"; pop.ul.style.minWidth = r.width + "px"; pop.ul.style.left = Math.max(0, Math.min(r.left - o.left, o.width - pop.ul.offsetWidth)) + "px"; }
    function markList(i) {
      pop.i = i;
      Array.prototype.forEach.call(pop.ul.children, function (li, k) { li.classList.toggle("is-on", k === i); li.setAttribute("aria-selected", k === i ? "true" : "false"); if (k === i) { pop.c.setAttribute("aria-activedescendant", li.id); pop.ul.scrollTop = Math.max(0, li.offsetTop + li.offsetHeight - pop.ul.clientHeight); } });
    }
    function choosePop(i) { var c = pop.c, v = pop.ul.children[i].textContent; closeList(); c.value = v; c.dispatchEvent(new Event("input", { bubbles: true })); c.select(); moved = true; }
    function closeList() { if (!pop) { return; } pop.ul.parentNode.removeChild(pop.ul); pop.c.setAttribute("aria-expanded", "false"); pop.c.removeAttribute("aria-activedescendant"); pop = null; }
    scroll.addEventListener("scroll", placeList);
    root.addEventListener("focusin", function (e) { if (pop && e.target !== pop.c) { closeList(); } });
    DOC.addEventListener("pointerdown", function (e) { if (pop && !pop.ul.contains(e.target) && !pop.c.closest("td").contains(e.target)) { closeList(); } });
    scroll.addEventListener("keydown", function (e) {   // before the other keys of the datasheet
      var c = e.target, k = e.key;
      if (c.getAttribute("role") !== "combobox") { return; }
      if (k === "F4" || e.altKey && (k === "ArrowDown" || k === "ArrowUp")) { if (pop) { closeList(); } else { openList(c); } }
      else if (!pop) { return; }
      else if (k === "ArrowDown" || k === "ArrowUp") { markList(Math.max(0, Math.min(pop.ul.children.length - 1, pop.i + (k === "ArrowDown" ? 1 : -1)))); }
      else if (k === "Enter" && pop.i >= 0) { choosePop(pop.i); }
      else if (k === "Escape") { closeList(); }
      else { if (k === "Tab") { closeList(); } return; }
      e.preventDefault();
      e.stopImmediatePropagation();
      e.stopPropagation();
    });
    function fit(t) {   // makes the columns wider when a longer value was typed
      var w = widths(t), cols = scroll.querySelectorAll("col");
      if (fob() || t !== tab() || cols.length !== w.length + 1) { return; }
      w = w.map(function (x, j) { x = Math.max(x, parseFloat(cols[j + 1].style.width) || 0); cols[j + 1].style.width = x + "ch"; return x; });
      scroll.firstChild.style.width = "calc(" + w.reduce(function (a, b) { return a + b; }, 0) + "ch + 2.4rem)";
    }
    function drawOne(t) {   // Form View of a columnar form: the title, and the fields of the current record under each other
      var f = fob(), table = elx("table", "acc-one"), body = elx("tbody"), i = at();
      table.setAttribute("role", "presentation");
      scroll.appendChild(elx("p", "acc-ftitle", f.title));
      body.appendChild(t.rows[i] ? drawRow(t, t.rows[i], i) : drawRow(t, null, t.rows.length));
      table.appendChild(body);
      scroll.appendChild(table);
      if (f.m) { MORE.dress(f, table, scroll.querySelector(".acc-ftitle"), table.querySelectorAll(".acc-flabel"), table.querySelectorAll(".acc-cell,.acc-radios"), table.querySelectorAll("td:not(.acc-mark)")); scroll.querySelector(".acc-ftitle").style.fontFamily = table.style.fontFamily; }
      if (X1 && f.m) { extras(t); }
    }
    function noteOf(f) { var p = f.m.note ? elx("p", "acc-fnote", f.m.note) : null; return p; }
    function extras(t) {   // Access Advanced: the instructions, the box that stands out, calculated controls, the subform and the buttons
      var f = fob(), r = t.rows[at()], sum = JSON.stringify([r ? r.k : 0, r && r.v, f.m, f.m.sub ? ADV.subRows(st, f, r && r.v).map(function (x) { return x.v; }) : 0]), old = scroll.querySelector(".acc-fmore"), box, k;
      if (old && old.getAttribute("data-sum") === String(sum.length) + sum) { return; }
      if (old) { old.remove(); }
      if (!scroll.querySelector(".acc-fnote") && f.m.note) { scroll.insertBefore(noteOf(f), scroll.querySelector(".acc-one")); }
      k = f.m.hl ? scroll.querySelector('.acc-one [data-f="' + fieldAt(t, f.m.hl) + '"]') : null;
      if (k) { k.closest("td").classList.add("is-mark"); }
      box = X1.formMore(ui, f, r ? r.v : null, true);
      if (box) { box.setAttribute("data-sum", String(sum.length) + sum); scroll.appendChild(box); }
    }
    function drawTable(t) {
      if (single()) { drawOne(t); return; }
      var table = elx("table", "acc-grid"), head = elx("tr"), body = elx("tbody"), thead = elx("thead"), w = widths(t), cols = elx("colgroup"), fo = fob();
      if (fo) { w = fo.box.map(function (b) { return Math.max(b.w, b.l.length) + 2.500; }); scroll.appendChild(elx("p", "acc-ftitle", fo.title)); }   // Form View of a tabular form
      table.setAttribute("aria-label", fo ? fo.title : t.name + " table");
      cols.appendChild(elx("col", "acc-col-mark"));
      head.appendChild(elx("th", "acc-corner"));
      order(t).forEach(function (j, nth) { var f = t.fields[j], th = elx("th", nth === 0 ? "is-pin" : "", labelOf(t, j)), c = elx("col"); th.scope = "col"; c.style.width = w[nth] + "ch"; cols.appendChild(c); head.appendChild(th); fieldHead(th, t, f, j); });
      head.firstChild.innerHTML = '<span class="visually-hidden">Record mark</span>';
      thead.appendChild(head);
      t.rows.forEach(function (r, i) { body.appendChild(drawRow(t, r, i)); });
      if (canAdd(t)) { body.appendChild(drawRow(t, null, t.rows.length)); }
      [cols, thead, body].forEach(function (x) { table.appendChild(x); });
      table.style.width = "calc(" + w.reduce(function (a, b) { return a + b; }, 0) + "ch + 2.4rem)";
      scroll.appendChild(table);
    }
    function fieldHead(th, t, f, j) {   // a click on the name makes this the current field. The arrow has the sorts and the filter of the field, as in Access
      if (fob() || !(base.sort || base.filter || base.find)) { return; }
      th.setAttribute("data-h", j);
      th.addEventListener("click", function (e) { if (!e.target.closest("button")) { setCol(j); toCell(j); } });
      if (!(base.sort || base.filter)) { return; }
      var s = (t.srt || []).filter(function (x) { return same(x[0], f.n); })[0], on = t.fon && t.flt[f.n], b = button("acc-colbtn" + (on ? " is-flt" : s ? (s[1] > 0 ? " is-asc" : " is-desc") : ""), null, function () { setCol(j); if (base.filter) { askFilter(j); } else { askSort(j); } });
      if (on) { b.innerHTML = icon(ICON.filter); }
      b.setAttribute("aria-label", (base.sort && base.filter ? "Sort or filter " : base.sort ? "Sort " : "Filter ") + f.n + (on ? ", filtered" : "") + (s ? ", sorted " + sortWords(f)[s[1] > 0 ? 0 : 1] : ""));
      if (s) { th.setAttribute("aria-sort", s[1] > 0 ? "ascending" : "descending"); }
      th.classList.add("has-btn");
      th.appendChild(b);
    }
    function setCol(j) {
      col = j;
      Array.prototype.forEach.call(scroll.querySelectorAll("th[data-h]"), function (th) { th.classList.toggle("is-col", +th.getAttribute("data-h") === j); });
      if (!findBox.hidden) { findFields(); }
      if (btn.asc && tab()) { viewButtons(tab()); }
    }

    // --- Sort, filter and find
    function ready() { if (!tab()) { return null; } if (!commit(true)) { back(); return null; } return tab(); }   // the record that is being changed is saved first
    function redraw(words) { st.cur[tab().name] = 0; draw(); tell(); toCell(col); say(words); }
    function seen(t) { return t.rows.length + " of " + allRows(t).length + (allRows(t).length === 1 ? " record" : " records"); }
    function doSort(j, dir) {
      var t = ready(), f;
      if (!t) { return; }
      f = t.fields[j];
      sortBy(t, f.n, dir);
      redraw("Sorted by " + f.n + ", " + sortWords(f)[dir > 0 ? 0 : 1] + (t.srt[1] ? ", then by " + t.srt[1][0] : "") + ".");
    }
    function removeSort() { var t = ready(); if (t) { t.srt = []; arrange(t); redraw("The sort is gone. The records are in their first order again."); } }
    function toggleFilter() { var t = ready(); if (t) { t.fon = !t.fon; arrange(t); redraw(t.fon ? "The filter is on: " + seen(t) + "." : "The filter is off. You see all the records."); } }
    function clearFilters() { var t = ready(); if (t) { t.flt = {}; t.fon = false; arrange(t); redraw("All filters are cleared. You see all " + t.rows.length + " records."); } }
    function putFilter(t, f, x) { shut(); filterBy(t, f.n, x); redraw(x ? "Filtered by " + f.n + ": you see " + seen(t) + "." : "The filter on " + f.n + " is cleared. You see " + seen(t) + "."); }
    function menuLine(d, label, fn) { var b = button("acc-menuline", null, fn); b.innerHTML = (d ? icon(d) : "") + "<span>" + escHtml(label) + "</span>"; return b; }
    function sortLines(j) { var f = tab().fields[j]; return !base.sort ? [] : [1, -1].map(function (d) { return menuLine(d > 0 ? ICON.asc : ICON.desc, "Sort " + sortWords(f)[d > 0 ? 0 : 1], function () { shut(); doSort(j, d); }); }); }
    function noMenu() { shut(); toCell(col); say("Nothing has changed."); }
    function escMenu(e) { if (e.key === "Escape") { e.preventDefault(); noMenu(); } }
    function cancelButton() { return button("quiz-button pdf-secondary acc-cancel", "Cancel", noMenu); }
    function askSort(j) {
      if (!ready()) { return; }
      ask(tab().fields[j].n, sortLines(j), [cancelButton()], escMenu);
      dialog.querySelector("button").focus({ preventScroll: true });
    }
    function askFilter(j) {   // the sorts, and a tick box for each value of the field (of the records that the other filters let through)
      var t = ready(), f, now, values = [], ticks, box = elx("div", "acc-ticks"), msg = message(), all;
      if (!t) { return; }
      f = t.fields[j];
      now = t.fon ? t.flt[f.n] : null;
      allRows(t).forEach(function (r) { if ((!t.fon || showsRow(t, r, f.n)) && r.v[j] !== null && !values.some(function (v) { return compare(f, v, r.v[j]) === 0; })) { values.push(r.v[j]); } });
      values.sort(function (a, b) { return compare(f, a, b); });
      if (f.t !== "yesno") { values.unshift(null); }
      all = option("checkbox", "", "(Select All)", !now);
      ticks = values.map(function (v) { return option("checkbox", "", v === null ? "(Blanks)" : shown(f, v), !now || passes(f, v, now)); });
      [all].concat(ticks).forEach(function (x) { box.appendChild(x[0]); });
      box.setAttribute("role", "group");
      box.setAttribute("aria-label", "Values of " + f.n);
      all[1].addEventListener("change", function () { ticks.forEach(function (x) { x[1].checked = all[1].checked; }); });
      ticks.forEach(function (x) { x[1].addEventListener("change", function () { msg.textContent = ""; all[1].checked = ticks.every(function (y) { return y[1].checked; }); }); });
      function yes() {
        var on = values.filter(function (v, i) { return ticks[i][1].checked; });
        if (!on.length) { msg.textContent = "Tick at least one value."; return; }
        putFilter(t, f, on.length === values.length ? null : { op: "in", v: on });
      }
      ask(f.n, sortLines(j).concat(now ? [menuLine(ICON.unfilter, "Clear filter from " + f.n, function () { putFilter(t, f, null); })] : [], [box, msg]), [button("quiz-button acc-ok", "OK", yes), cancelButton()],
        function (e) { if (e.key === "Enter" && e.target.type === "checkbox") { e.preventDefault(); yes(); } else { escMenu(e); } });
      all[1].focus({ preventScroll: true });
    }
    function askSelection() {   // the value in the current record and the current field
      var t = ready(), f, r;
      if (!t) { return; }
      f = t.fields[col];
      r = t.rows[at()];
      if (!r) { say("Click a value in the table first.", true); return; }
      ask("Selection: " + f.n, selectOps(f, r.v[col]).map(function (op) { return menuLine("", selectWords(f, op, r.v[col]), function () { putFilter(t, f, { op: op, v: r.v[col] }); }); }), [cancelButton()], escMenu);
      dialog.querySelector("button").focus({ preventScroll: true });
    }
    function viewButtons(t) {
      var s = (t.srt || []).filter(function (x) { return same(x[0], (t.fields[col] || {}).n); })[0], flt = filters(t).length > 0;
      if (btn.asc) { btn.asc.setAttribute("aria-pressed", s && s[1] > 0 ? "true" : "false"); btn.desc.setAttribute("aria-pressed", s && s[1] < 0 ? "true" : "false"); btn.unsort.disabled = !(t.srt && t.srt.length); }
      if (btn.toggle) {
        btn.toggle.disabled = btn.unfilter.disabled = recFlt.disabled = !flt;
        btn.toggle.setAttribute("aria-pressed", t.fon ? "true" : "false");
        recFlt.textContent = t.fon ? "Filtered" : flt ? "Unfiltered" : "No Filter";
        recFlt.title = flt ? "Switch the filters off and on" : "There is no filter";
        recFlt.classList.toggle("is-on", !!t.fon);
      }
    }
    function findFields() { fnd.look.options[0].textContent = "Current field (" + tab().fields[col].n + ")"; fnd.last = null; }
    function openFind() {
      var t = ready();
      if (!t) { return; }
      if (!fnd.what) {
        var what = elx("input"), msg = message(), foot = elx("p", "acc-findbtns");
        fnd = { what: what, look: choice([["f", ""], ["all", "Current document (all fields)"]], "f", "Look In"), match: choice([["any", "Any Part of Field"], ["whole", "Whole Field"], ["start", "Start of Field"]], "whole", "Match"), msg: msg, last: null };
        what.type = "text"; what.autocomplete = "off"; what.spellcheck = false; what.enterKeyHint = "search"; what.setAttribute("autocapitalize", "off"); what.setAttribute("autocorrect", "off");
        findBox.setAttribute("role", "group");
        findBox.setAttribute("aria-label", "Find and Replace");
        findBox.appendChild(elx("p", "acc-propshead", "Find and Replace"));
        [["Find What", what], ["Look In", fnd.look], ["Match", fnd.match]].forEach(function (x) { var l = elx("label", "acc-prop"); l.appendChild(elx("span", null, x[0])); l.appendChild(x[1]); findBox.appendChild(l); x[1].addEventListener("input", function () { fnd.last = null; msg.textContent = ""; }); });
        foot.appendChild(button("quiz-button acc-findnext", "Find Next", findNext));
        foot.appendChild(button("quiz-button pdf-secondary acc-cancel", "Cancel", closeFind));
        findBox.appendChild(foot);
        findBox.appendChild(msg);
        findBox.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); closeFind(); } else if (e.key === "Enter" && e.target === what) { e.preventDefault(); findNext(); } });
      }
      findBox.hidden = false;
      findFields();
      fnd.msg.textContent = "";
      fnd.what.focus({ preventScroll: true });
      fnd.what.select();
      findBox.scrollIntoView({ block: "nearest" });
    }
    function findNext() {
      var t = ready(), hit, c, old = scroll.querySelector(".is-found");
      if (!t) { return; }
      if (!tidy(fnd.what.value)) { fnd.msg.textContent = "Type a value in Find What first."; fnd.what.focus(); return; }
      if (old) { old.classList.remove("is-found"); }
      hit = findNextIn(t, { what: fnd.what.value, f: fnd.look.value === "f" ? col : -1, match: fnd.match.value }, fnd.last);
      fnd.last = hit;
      fnd.msg.textContent = hit ? "" : "Access finished searching the records. The search item was not found.";
      if (!hit) { say("Access finished searching the records."); return; }
      st.cur[t.name] = hit[0];
      marks();
      tell();
      c = cellAt(hit[0], hit[1]);
      c.closest("td").classList.add("is-found");
      show(c);
      say("Found in record " + (hit[0] + 1) + ", " + t.fields[hit[1]].n + ": " + shown(t.fields[hit[1]], t.rows[hit[0]].v[hit[1]]) + ".");
    }
    function closeFind() { var hit = fnd.last, old = scroll.querySelector(".is-found"); if (old) { old.classList.remove("is-found"); } findBox.hidden = true; toCell(hit ? hit[1] : col); say(""); }
    function marks() {   // the current record, the pencil and the star, the record buttons and the status bar
      var t = tab(), i, n, rows;
      if (base.report || base.relate) { Object.keys(btn).forEach(function (x) { btn[x].hidden = false; }); }
      btn.undo.disabled = !t && !des() && !qd() && !lay() && !(rob() && rob().view === "design");
      if (base.form) {   // the ribbon changes with the view
        btn.layout.hidden = !fob();
        btn.layout.querySelector("span").textContent = lay() ? "Form View" : "Layout View";
        btn.layout.title = lay() ? "Use the form to read and type records" : "Change how the form looks";
        btn.addbox.hidden = !fob() || !lay();
        ["fkind", "ffont", "fgap", "fsub", "fcalc", "fbtn", "fnote"].forEach(function (x) { if (btn[x]) { btn[x].hidden = !fob() || !lay(); } });
        ["add", "del"].forEach(function (x) { if (btn[x]) { btn[x].hidden = !!lay(); } });
      }
      if (btn.design) {   // the ribbon changes with the view, as in Access
        var isQ = !!queryOf(st, st.act), inD = !!(des() || qd());
        btn.design.disabled = !isQ && !(tableOf(st, st.act) && (base.design || base.create));
        btn.design.querySelector("span").textContent = inD ? "Datasheet View" : "Design View";
        btn.design.title = qd() ? "Run the query and see the result" : isQ ? "Change the design of this query" : inD ? "Go back to the records" : "Change the design of this table";
        ["key", "insert", "remove"].forEach(function (x) { if (btn[x]) { btn[x].hidden = !des(); } });
        ["run", "addt", "delcol", "qprops", "qtype", "qtot"].forEach(function (x) { if (btn[x]) { btn[x].hidden = !qd(); } });
        ["add", "del", "asc", "desc", "unsort", "filter", "pick", "toggle", "unfilter", "find"].forEach(function (x) { if (btn[x]) { btn[x].hidden = inD; } });
      }
      if (btn.import) { btn.import.disabled = !!des(); }
      ["asc", "desc", "unsort", "filter", "pick", "toggle", "unfilter", "find"].forEach(function (x) { if (btn[x]) { btn[x].disabled = !t; } });
      if (t) { viewButtons(t); }
      if (btn.add) { btn.add.disabled = !t || !canAdd(t); }
      if (btn.del) { btn.del.disabled = !t || !!t.src || t.lock === true || at() >= t.rows.length; }
      if (base.report) { reportMarks(); }
      if (base.relate) { relMarks(); }
      if (des()) { designMarks(); }
      if (qd()) { queryMarks(); }
      if (lay()) { layMarks(); }
      if (!t) { return; }
      i = at();
      n = t.rows.length;
      if (single() && scroll.querySelector("tbody tr").getAttribute("data-k") !== String(i < n ? t.rows[i].k : 0)) { paint(); }   // a different record is the current one now
      rows = scroll.querySelectorAll("tbody tr");
      Array.prototype.forEach.call(rows, function (tr, k) {
        if (single()) { k = i; }
        var e = !!edit && +tr.getAttribute("data-k") === edit.row.k, isNew = tr.classList.contains("is-new"), b = tr.querySelector(".acc-pick"), was = b ? b.getAttribute("data-m") : "", m = e ? "e" : isNew ? "n" : "";
        tr.classList.toggle("is-cur", k === i);
        tr.classList.toggle("is-sel", k === i && DOC.activeElement === b);
        if (!b) { return; }   // a line of a subform
        if (was !== m) { b.setAttribute("data-m", m); b.innerHTML = e ? icon(ICON.pencil) : isNew ? "*" : ""; }
        b.setAttribute("aria-label", isNew ? "New record" : "Select record " + (k + 1) + (e ? ", not saved yet" : ""));
      });
      if (X1 && single() && fob().m && !edit) { extras(t); }
      recBox.value = i >= n && !canAdd(t) ? 0 : i + 1;
      recOf.textContent = "of " + (i >= n ? n + 1 : n);
      rec.first.disabled = rec.prev.disabled = i === 0;
      rec.next.disabled = i >= n || i === n - 1 && !canAdd(t);
      rec.last.disabled = !n || i === n - 1;
      rec.new.disabled = !canAdd(t) || i >= n;
      if (fob() && !edit) { formState(); return; }
      stateEl.textContent = edit ? "\u270e\ufe0e Record not saved yet" : t.unsaved ? "Table not saved yet" : t.q && qdirty(t.q) ? "Query not saved yet" : "All records saved";
      stateEl.classList.toggle("is-off", !!edit || t.unsaved || !!t.q && qdirty(t.q));
    }
    function drawPane() {
      sideList.textContent = "";
      KINDS.forEach(function (kind) {
        var names = kind[0] === "tables" ? st.tabs.map(function (t) { return t.name; }) : kind[0] === "queries" && base.query ? st.qs.filter(function (q) { return !q.unsaved; }).map(function (q) { return q.name; }) : kind[0] === "forms" && base.form ? st.fs.filter(function (f) { return !f.unsaved; }).concat(st.mn || []).map(function (f) { return f.name; }) : kind[0] === "reports" && base.report ? st.rs.filter(function (r) { return !r.unsaved; }).map(function (r) { return r.name; }) : (base[kind[0]] || []).map(function (x) { return x.name; });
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
            say(n + " is selected. Double-click it to open it" + (base.form && kind[0] === "tables" ? ", or click Form to make a form with its fields." : base.report && (kind[0] === "tables" || kind[0] === "queries") ? ", or click Report to make a report with its fields." : "."));
          });
          li.appendChild(b);
          ul.appendChild(li);
        });
        sideList.appendChild(ul);
      });
    }
    function openObject(n, asked) {
      if (!commit(true)) { back(); return; }
      if (X1 && !asked && st.open.indexOf(n) < 0) { var qs1 = X1.needs(ui, n); if (qs1.length && !(queryOf(st, n) && /^(make|append|update|delete)$/.test(queryOf(st, n).k || ""))) { X1.askAll(ui, qs1, function () { if (queryOf(st, n)) { queryOf(st, n).out = null; } openObject(n, true); }); return; } }
      if (formOf(st, n) && st.open.indexOf(n) < 0) { formOf(st, n).view = "form"; st.cur[formOf(st, n).of] = 0; }
      if (repOf(st, n) && st.open.indexOf(n) < 0) { repOf(st, n).view = "report"; }
      openIn(st, n);
      if (X1 && queryOf(st, n) && /^(make|append|update|delete)$/.test(queryOf(st, n).k || "")) { queryOf(st, n).view = "design"; setTimeout(function () { say(n + " is open in Design View. In Access, a double-click runs a query of this type at once."); }, 0); }
      fsteps = []; fsel = -1;
      qsteps = []; qcol = 0;
      picked = "";
      if (app.classList.contains("is-small")) { setPane(false); }
      draw();
      tell();
      say(n + " is open.");
      if (tab() && !app.classList.contains("is-small")) { if (tab().fields.length) { focusCell(cellAt(at(), Math.max(0, order(tab())[0])), true); } } else { toTab(); }
    }
    function toTab() { var b = tabs.querySelector(".is-on .acc-tabname"); if (b) { b.focus({ preventScroll: true }); } }   // the tabs are drawn again, so the focus needs a new home
    function closeObject(n) {
      if (!commit(true)) { back(); return; }
      var t = tableOf(st, n);
      if (queryOf(st, n)) { closeQuery(queryOf(st, n)); return; }
      if (formOf(st, n) || repOf(st, n)) { closeForm(formOf(st, n) || repOf(st, n)); return; }
      if (t && dirty(t)) {
        ask("Save changes?", [elx("p", "acc-ask", "Do you want to save changes to the design of the table " + n + "?")], [
          button("quiz-button acc-yes", "Yes", function () { shut(); saveDesign(t, function () { closeObject(t.name); }); }),
          button("quiz-button pdf-secondary acc-no", "No", function () { shut(); forget(t); closeObject(n); }),
          button("quiz-button pdf-secondary acc-cancel", "Cancel", function () { shut(); say(n + " is still open."); toDesignCell(0, "n"); })], function (e) { if (e.key === "Escape") { e.preventDefault(); dialog.querySelector(".acc-cancel").click(); } });
        dialog.querySelector(".acc-yes").focus({ preventScroll: true });
        return;
      }
      if (t && t.added && t.unsaved) { forget(t); closeIn(st, n); st.tabs.splice(st.tabs.indexOf(t), 1); }
      else if (t && t.unsaved) { nameTable(t, true); return; }
      else if (t) { toSheet(t); }
      closeIn(st, n);
      draw();
      tell();
      say(n + " is closed.");
      sideHead.focus({ preventScroll: true });
    }
    function drawTabs() {
      tabs.textContent = "";
      st.open.forEach(function (n) {
        var one = elx("span", "acc-tab" + (n === st.act ? " is-on" : "")), b = button("acc-tabname", n, function () { if (n !== st.act) { if (!commit(true)) { back(); return; } st.act = n; qsteps = []; qcol = 0; fsteps = []; fsel = -1; draw(); tell(); toTab(); } }), x = button("acc-tabclose", "\u00d7", function () { closeObject(n); });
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
      if (tab() && tab().src) { refresh(tab()); }
      lines = null;
      var t = tab(), other = otherOf(st.act);
      edit = hold = null;
      closeList();
      alertBox.hidden = true;
      fileEl.textContent = st.file.name + ".accdb";
      folderEl.textContent = base.save ? "In " + st.file.folder : "Access";
      msgBar.hidden = st.on;
      drawPane();
      drawTabs();
      scroll.textContent = "";
      recBar.hidden = !t;
      props.hidden = !des();
      qtop.hidden = !qd();
      fpanel.hidden = !lay();
      seek.value = ""; seekLast = null;
      scroll.classList.toggle("is-view", !t && !des() && !qd() && !lay() && !relOn());
      scroll.classList.toggle("is-rel", relOn());
      scroll.classList.toggle("is-desk", !!rob() && rob().view === "preview");
      viewEl.textContent = relOn() ? REL : lay() ? "Layout View" : fob() || menuOf(st, st.act) ? "Form View" : des() || qd() ? "Design View" : t || other && other[0] === "query" ? "Datasheet View" : other ? (other[0] === "form" ? "Form View" : "Report View") : rob() ? { preview: "Print Preview", design: "Design View" }[rob().view] || "Report View" : "Ready";
      stateEl.textContent = other ? "You can look at this " + other[0] + ", not change it" : "";
      stateEl.classList.remove("is-off");
      if (relOn()) { drawRel(); } else if (des()) { drawDesign(); } else if (qd()) { drawQuery(); } else if (lay()) { drawLayout(); } else if (rob()) { drawReport(); } else if (t) { drawTable(t); } else if (menuOf(st, st.act)) { X1.drawMenu(ui, menuOf(st, st.act), scroll); } else if (other) { scroll.innerHTML = viewHtml(st, other[0], other[1]); }
      else { scroll.appendChild(elx("p", "acc-none", app.classList.contains("is-small") ? "Nothing is open. Tap an object in the Navigation Pane to open it." : "Nothing is open. Double-click an object in the Navigation Pane to open it.")); }
      if (!t) { findBox.hidden = true; }
      marks();
      if (t) { fnd.last = null; if (col >= t.fields.length) { col = 0; } setCol(col); }
      if (t && at() > 5 && !single()) { var c = cellAt(at(), 0); if (c) { scroll.scrollTop = Math.max(0, c.closest("tr").offsetTop - 80); } }
    }
    function setPane(on) { app.classList.toggle("is-shut", !on); sideHead.setAttribute("aria-expanded", on ? "true" : "false"); sideHead.setAttribute("aria-label", "Navigation Pane"); }
    function togglePane() { setPane(app.classList.contains("is-shut")); }

    // --- Design View: a row for each field, and the properties of the current field under it. Changes go in the draft until the table is saved
    var row = 0, steps = [], shot = "", COARSE = false, small = null;   // row: the current field. steps: the draft before each change, for Undo. shot: the draft when a text box got the cursor
    function snap(before) { steps.push(before || JSON.stringify(des().draft)); if (steps.length > 60) { steps.shift(); } }
    function drow() { return des().draft[row] || null; }
    function dcell(i, col) { var tr = scroll.querySelectorAll("tbody tr")[i]; return tr ? tr.querySelector('[data-d="' + col + '"]') : null; }
    function toDesignCell(i, col) { var c = dcell(i, col); if (c && !(COARSE && app.classList.contains("is-small"))) { c.focus({ preventScroll: true }); show(c); } }
    function choice(list, value, label) {
      var e = elx("select");
      list.forEach(function (x) { var op = elx("option", null, x[1]); op.value = x[0]; e.appendChild(op); });
      e.value = value;
      e.setAttribute("aria-label", label);
      return e;
    }
    function typeList() { return Object.keys(TYPES).map(function (k) { return [k, TYPES[k]]; }).concat(base.rules ? [["lookup", "Lookup Wizard..."]] : []); }
    function designRow(f, i) {   // f null: the empty row at the end
      var tr = elx("tr", f ? "" : "is-new"), mark = elx("td", "acc-mark"), pick = button("acc-pick", null, function () { row = i; designMarks(); drawProps(); pick.focus({ preventScroll: true }); }), who = f && f.n || "row " + (i + 1);
      pick.tabIndex = -1;
      mark.appendChild(pick);
      tr.appendChild(mark);
      [["n", "Field Name", 64], ["t", "Data Type"], ["d", "Description", 255]].forEach(function (x) {
        var td = elx("td", "acc-d-" + x[0] + (x[0] === "n" ? " is-pin" : "")), c;
        if (x[0] === "t") { c = choice(f ? typeList() : [["", ""]].concat(typeList()), f ? f.t : "", ""); }
        else { c = elx("input"); c.type = "text"; c.maxLength = x[2]; c.autocomplete = "off"; c.spellcheck = false; c.setAttribute("autocorrect", "off"); c.setAttribute("autocapitalize", x[0] === "d" ? "sentences" : "off"); c.enterKeyHint = "next"; c.value = f ? f[x[0]] : ""; }
        c.className = "acc-cell";
        c.setAttribute("data-d", x[0]);
        c.setAttribute("aria-label", x[1] + ", " + who);
        td.appendChild(c);
        tr.appendChild(td);
      });
      return tr;
    }
    function drawDesign(focus) {   // focus: [row, column] that gets the cursor
      var t = des(), table = elx("table", "acc-grid acc-design"), head = elx("tr"), thead = elx("thead"), body = elx("tbody"), cols = elx("colgroup");
      scroll.textContent = "";
      table.setAttribute("aria-label", "Design of the table " + t.name);
      ["mark", "n", "t", "d"].forEach(function (x) { cols.appendChild(elx("col", "acc-col-" + x)); });
      head.appendChild(elx("th", "acc-corner"));
      head.firstChild.innerHTML = '<span class="visually-hidden">Primary key mark</span>';
      ["Field Name", "Data Type", "Description"].forEach(function (x, i) { var th = elx("th", i ? "" : "is-pin", x); th.scope = "col"; head.appendChild(th); });
      thead.appendChild(head);
      t.draft.forEach(function (f, i) { body.appendChild(designRow(f, i)); });
      body.appendChild(designRow(null, t.draft.length));
      [cols, thead, body].forEach(function (x) { table.appendChild(x); });
      scroll.appendChild(table);
      row = Math.max(0, Math.min(focus ? focus[0] : row, t.draft.length));
      designMarks();
      drawProps();
      if (focus) { toDesignCell(row, focus[1]); }
    }
    function designMarks() {   // the current row, the key, and what the ribbon and the status bar say
      var t = des(), f = drow(), off = dirty(t);
      Array.prototype.forEach.call(scroll.querySelectorAll("tbody tr"), function (tr, i) {
        var x = t.draft[i], b = tr.querySelector(".acc-pick"), m = x && x.pk ? "k" : "";
        tr.classList.toggle("is-cur", i === row);
        if (b.getAttribute("data-m") !== m) { b.setAttribute("data-m", m); b.innerHTML = m ? icon(ICON.key) : ""; }
        b.setAttribute("aria-label", x ? "Select the field " + (x.n || i + 1) + (m ? ", primary key" : "") : "Empty row");
      });
      btn.key.disabled = btn.remove.disabled = btn.insert.disabled = !f;
      btn.key.setAttribute("aria-pressed", f && f.pk ? "true" : "false");
      stateEl.textContent = off || t.unsaved ? "Design not saved yet" : "Design saved";
      stateEl.classList.toggle("is-off", off || t.unsaved);
    }
    function drawProps() {   // Field Size and Format of the current field
      var f = drow(), c;
      props.textContent = "";
      props.appendChild(elx("p", "acc-propshead", "Field Properties" + (f && f.n ? ": " + f.n : "")));
      function line(label, c, prop) { var l = elx("label", "acc-prop"); l.appendChild(elx("span", null, label)); c.setAttribute("data-p", prop); l.appendChild(c); props.appendChild(l); }
      if (!f) { props.appendChild(elx("p", "acc-propnote", "Type a field name first.")); return; }
      if (f.t === "text") { c = elx("input"); c.type = "text"; c.inputMode = "numeric"; c.maxLength = 3; c.autocomplete = "off"; c.value = f.s; line("Field Size", c, "s"); }
      else if (f.t === "number") { c = choice(SIZES.map(function (x) { return [x, x]; }), f.s, "Field Size"); line("Field Size", c, "s"); }
      if (st0.formats) { MORE.fieldProps({ el: elx, choice: choice }, f, function (label, box, prop) { var l = elx("label", "acc-prop"); l.appendChild(elx("span", null, label)); if (prop) { box.setAttribute("data-p", prop); } l.appendChild(box); props.appendChild(l); }); }
      else if (FORMATS[f.t]) { c = choice([["", "(empty)"]].concat(FORMATS[f.t].map(function (x) { return [x, x]; })), f.f, "Format"); line("Format", c, "f"); }
      if (X1 && f.t === "text") { c = elx("input"); c.type = "text"; c.maxLength = 60; c.autocomplete = "off"; c.spellcheck = false; c.value = f.im || ""; c.setAttribute("autocapitalize", "off"); c.setAttribute("autocorrect", "off"); line("Input Mask", c, "im"); }
      if (base.rules && f.t !== "auto") {
        [["dv", "Default Value", defaultValue(f).text || f.dv], ["vr", "Validation Rule", f.vr], ["vt", "Validation Text", f.vt]].forEach(function (x) {
          c = elx("input", x[0] === "dv" ? "" : "acc-wide");
          c.type = "text"; c.maxLength = 255; c.autocomplete = "off"; c.spellcheck = x[0] === "vt"; c.value = x[2];
          c.setAttribute("autocapitalize", x[0] === "vt" ? "sentences" : "off");
          c.setAttribute("autocorrect", "off");
          line(x[1], c, x[0]);
        });
        if (f.t !== "yesno") { c = choice([["", "No"], ["1", "Yes"]], f.q ? "1" : "", "Required"); line("Required", c, "q"); }
        if (f.li) {
          c = elx("input", "acc-wide"); c.type = "text"; c.autocomplete = "off"; c.spellcheck = false; c.value = f.li.map(function (x) { return '"' + x + '"'; }).join(";"); line("Row Source (the list)", c, "li");
          c = choice([["", "No"], ["1", "Yes"]], f.lo ? "1" : "", "Limit To List"); line("Limit To List", c, "lo");
        }
      }
      if (!FORMATS[f.t] && f.t !== "text" && !(st0.formats && f.t === "yesno") && (!base.rules || f.t === "auto")) { props.appendChild(elx("p", "acc-propnote", "This page has no properties to change for " + TYPES[f.t] + ".")); }
    }
    function changed() { designMarks(); tell(); }
    function undoDesign() {
      if (!steps.length) { say("There is nothing to undo."); return false; }
      des().draft = JSON.parse(steps.pop());
      drawDesign([row, "n"]);
      tell();
      say("The last change to the design is undone.");
      return true;
    }
    function setKey(both1) {   // the button makes one field the primary key, or takes the key away
      var f = drow(), on = f && !f.pk;
      if (!f) { return; }
      var had = des().draft.filter(function (x) { return x.pk; }), at1 = row;
      if (X1 && on && had.length === 1 && !both1) {   // Access Advanced: one key, or two fields together
        var a1 = option("radio", "acc-pk", f.n + " only", true), b1 = option("radio", "acc-pk", had[0].n + " and " + f.n + " together (a composite key)", false), no1 = noChange(btn.key), go1 = function () { var two = b1[1].checked; shut(); row = at1; if (two) { snap(); f.pk = true; changed(); say(had[0].n + " and " + f.n + " are the primary key together now."); toDesignCell(at1, "n"); } else { setKey(true); } };
        ask("Primary Key", [a1[0], b1[0], elx("p", "acc-propnote acc-wnote", "In Access you select both rows with Ctrl, and then click Primary Key.")], [button("quiz-button acc-ok", "OK", go1), button("quiz-button pdf-secondary acc-cancel", "Cancel", no1)], escTo(no1, go1));
        a1[1].focus({ preventScroll: true });
        return;
      }
      snap();
      des().draft.forEach(function (x) { x.pk = false; });
      f.pk = on;
      changed();
      toDesignCell(row, "n");
      say(on ? f.n + " is the primary key now." : f.n + " is not the primary key any more.");
    }
    function insertField() {
      snap();
      des().draft.splice(row, 0, blankField());
      drawDesign([row, "n"]);
      tell();
      say("There is an empty row. Type a Field Name.");
    }
    function deleteField() {
      var t = des(), f = drow(), i = row;
      if (!f) { return; }
      function no() { shut(); toDesignCell(i, "n"); say("Nothing was deleted."); }
      function yes() { shut(); snap(); t.draft.splice(i, 1); drawDesign([i, "n"]); tell(); say("The field " + (f.n || "without a name") + " is gone from the design. Save the table to make it final."); }
      if (f.id < 0 || !t.rows.length) { yes(); return; }
      ask("Delete this field?", [elx("p", "acc-ask", "Do you want to delete the field " + f.n + " and all the data in it?" + (f.pk ? " It is the primary key of this table." : ""))], [button("quiz-button acc-yes", "Yes", yes), button("quiz-button pdf-secondary acc-no", "No", no)],
        function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
      dialog.querySelector(".acc-yes").focus({ preventScroll: true });
    }
    function createTable() {
      if (!commit(true)) { back(); return; }
      steps = [];
      row = 0;
      newTable(st);
      if (small) { setPane(false); }
      draw();
      tell();
      toDesignCell(0, "n");
      say("A new table is open in Design View. Type the first Field Name.");
    }
    function forget(t) { toSheet(t); steps = []; if (t.unsaved && t.added) { t.draft = []; } }
    function setView(design) {
      var t = tableOf(st, st.act);
      if (!t || t.lock === true) { say("You cannot change the design of this table here.", true); return; }
      if (design) {
        if (!commit(true)) { back(); return; }
        if (t.unsaved) { nameTable(t); return; }
        row = 0;
        steps = [];
        toDesign(t);
      } else if (dirty(t) || t.unsaved) {
        ask("Save the table first", [elx("p", "acc-ask", "You must save the table before you can see its records. Do you want to save it now?")], [
          button("quiz-button acc-yes", "Yes", function () { shut(); saveDesign(t, function () { setView(false); }); }),
          button("quiz-button pdf-secondary acc-no", "No", function () { shut(); toDesignCell(row, "n"); say("You are still in Design View."); })], function (e) { if (e.key === "Escape") { e.preventDefault(); dialog.querySelector(".acc-no").click(); } });
        dialog.querySelector(".acc-yes").focus({ preventScroll: true });
        return;
      } else { toSheet(t); }
      last = null;
      draw();
      tell();
      if (design) { toDesignCell(0, "n"); say("This is Design View. Each row is one field."); }
      else { if (!(COARSE && small)) { toCell(0); } say("This is Datasheet View. Each row is one record."); }
    }
    function saveDesign(t, then) {   // first the name, then the primary key, then a warning when data will be lost, as in Access
      var bad = designProblem(t) || relDesign(st, t), name = "";
      if (bad && bad.part) { drawDesign([bad.i, "n"]); var pp = props.querySelector('[data-p="' + bad.part + '"]'); if (pp) { pp.setAttribute("aria-invalid", "true"); pp.focus({ preventScroll: true }); } say(bad.bad, true); return; }
      if (bad) { drawDesign([bad.i, "n"]); var c = dcell(bad.i, "n"); if (c) { c.setAttribute("aria-invalid", "true"); } say(bad.bad, true); return; }
      function stop() { shut(); toDesignCell(row, "n"); say("The table is not saved."); }
      function esc(e) { if (e.key === "Escape") { e.preventDefault(); stop(); } }
      function keyStep() {
        if (t.draft.some(function (f) { return f.pk; })) { lossStep(); return; }
        ask("There is no primary key", [elx("p", "acc-ask", "A table should have a primary key, so that each record can be found. Do you want Access to make one now?")], [
          button("quiz-button acc-yes", "Yes", function () {
            shut();
            snap();
            var a = t.draft.filter(function (f) { return f.t === "auto"; })[0], n = "ID";
            if (!a) { while (t.draft.some(function (f) { return same(f.n, n); })) { n += "1"; } a = blankField(); a.n = n; retype(a, "auto"); t.draft.unshift(a); }
            a.pk = true;
            lossStep();
          }),
          button("quiz-button pdf-secondary acc-no", "No", function () { shut(); lossStep(); }), button("quiz-button pdf-secondary acc-cancel", "Cancel", stop)], esc);
        dialog.querySelector(".acc-yes").focus({ preventScroll: true });
      }
      function lossStep() {
        var gone = losses(t);
        if (!gone.length) { ruleStep(); return; }
        ask("Some data may be lost", [elx("p", "acc-ask", "The new design is too small, or of the wrong type, for " + gone.length + (gone.length === 1 ? " value: " : " values, such as ") + "\u201c" + gone[0] + "\u201d. If you go on, Access cuts or removes " + (gone.length === 1 ? "it." : "them."))],
          [button("quiz-button acc-yes", "Go on", function () { shut(); ruleStep(); }), button("quiz-button pdf-secondary acc-no", "Cancel", stop)], esc);
        dialog.querySelector(".acc-no").focus({ preventScroll: true });
      }
      function ruleStep() {   // Access offers to test the records that are there already
        if (!newRules(t)) { finish(); return; }
        ask("The rules have changed", [elx("p", "acc-ask", "Some records may not follow the new rules. Do you want Access to test the records that are in the table now?")], [
          button("quiz-button acc-yes", "Yes", function () {
            shut();
            finish(true);
            var bad = broken(t), ul = elx("ul", "acc-found");
            bad.slice(0, 6).forEach(function (x) { ul.appendChild(elx("li", "", x)); });
            ask("Test finished", bad.length ? [elx("p", "acc-ask", "The rules are saved. " + (bad.length === 1 ? "This value does not follow them, so mend it:" : "These values do not follow them, so mend them:")), ul] : [elx("p", "acc-ask", "The rules are saved, and all the old records follow them.")],
              [button("quiz-button acc-ok", "OK", function () { shut(); toDesignCell(row, "n"); if (then) { then(); } })], function (e) { if (e.key === "Escape") { e.preventDefault(); dialog.querySelector(".acc-ok").click(); } });
            dialog.querySelector(".acc-ok").focus({ preventScroll: true });
          }),
          button("quiz-button pdf-secondary acc-no", "No", function () { shut(); finish(); }), button("quiz-button pdf-secondary acc-cancel", "Cancel", stop)], esc);
        dialog.querySelector(".acc-yes").focus({ preventScroll: true });
      }
      function finish(wait) {
        applyDesign(t, name, st);
        steps = [];
        last = null;
        draw();
        tell();
        toDesignCell(row, "n");
        say("The design of " + t.name + " is saved.");
        if (then && !wait) { then(); }
      }
      if (t.unsaved) { nameTable(t, false, function (n) { name = n; keyStep(); }); } else { keyStep(); }
    }
    function addRow(c) {   // typing in the empty row makes a field: Short Text, until another type is chosen
      var t = des(), tr = c.closest("tr"), sel = tr.querySelector("select");
      t.draft.push(blankField());
      sel.remove(0);
      if (!sel.value || c !== sel) { sel.value = "text"; }
      tr.classList.remove("is-new");
      tr.parentNode.appendChild(designRow(null, t.draft.length));
    }
    function goRow(c) { var i = Array.prototype.indexOf.call(c.closest("tbody").children, c.closest("tr")); if (i !== row) { row = i; designMarks(); drawProps(); } }   // the row of this box is the current one
    scroll.addEventListener("focusin", function (e) {
      var c = e.target;
      if (!des() || !c.closest("tbody")) { return; }
      shot = JSON.stringify(des().draft);
      goRow(c);
    });
    scroll.addEventListener("input", function (e) {
      var c = e.target, col = c.getAttribute && c.getAttribute("data-d"), f;
      if (!des() || !col || col === "t") { return; }
      goRow(c);
      if (shot) { snap(shot); shot = ""; }
      if (!drow()) { if (!tidy(c.value)) { return; } addRow(c); drawProps(); }
      f = drow();
      f[col] = tidy(c.value);
      c.removeAttribute("aria-invalid");
      if (col === "n") { props.querySelector(".acc-propshead").textContent = "Field Properties: " + f.n; }
      changed();
    });
    scroll.addEventListener("change", function (e) {
      var c = e.target, col = c.getAttribute && c.getAttribute("data-d"), t = des(), f, type, bad;
      if (!t || !col) { return; }
      if (col !== "t") {
        shot = JSON.stringify(t.draft);
        if (col === "n" && drow()) { var i = Array.prototype.indexOf.call(c.closest("tbody").children, c.closest("tr")); bad = t.draft[i] ? fieldNameProblem(t.draft, i) : ""; c.value = t.draft[i] ? t.draft[i].n : ""; if (bad) { c.setAttribute("aria-invalid", "true"); say(bad, true); } else { say(""); } }
        return;
      }
      type = c.value;
      if (!type) { return; }
      goRow(c);
      f = drow();
      if (type === "lookup") { c.value = f ? f.t : ""; if (f && f.n) { lookupWizard(f, row); } else { say("Type the Field Name first. Then choose Lookup Wizard.", true); } return; }
      if (type === "auto") {   // the two rules for AutoNumber
        bad = t.draft.some(function (x) { return x !== f && x.t === "auto"; }) ? "A table can have only one AutoNumber field." : f && f.id >= 0 && t.fields[f.id].t !== "auto" && t.rows.length ? "This field has data in it, so it cannot change to AutoNumber. Add a new field for the AutoNumber." : "";
        if (bad) { c.value = f ? f.t : ""; say(bad, true); return; }
      }
      snap();
      if (!f) { addRow(c); f = drow(); }
      retype(f, type);
      drawProps();
      changed();
      say((f.n || "This field") + " is " + TYPES[type] + " now." + (f.n ? "" : " Type its name too."));
    });
    scroll.addEventListener("keydown", function (e) {
      var c = e.target, k = e.key, col = c.getAttribute && c.getAttribute("data-d"), all, i;
      if (!des() || e.isComposing) { return; }
      if (c.classList.contains("acc-pick")) { if (k === "Delete" || k === "Backspace") { e.preventDefault(); deleteField(); } return; }
      if (!col || e.ctrlKey || e.metaKey || e.altKey) { return; }
      if (k === "Enter") { e.preventDefault(); all = scroll.querySelectorAll("[data-d]"); i = Array.prototype.indexOf.call(all, c) + (e.shiftKey ? -1 : 1); if (all[i]) { all[i].focus({ preventScroll: true }); show(all[i]); } }
      else if ((k === "ArrowDown" || k === "ArrowUp") && col !== "t") { e.preventDefault(); toDesignCell(row + (k === "ArrowDown" ? 1 : -1), col); }
      else if (k === "Escape" && !shot && steps.length) { e.preventDefault(); e.stopPropagation(); undoDesign(); }
    });
    props.addEventListener("change", function (e) {
      var c = e.target, p = c.getAttribute("data-p"), f = des() && drow(), v = c.value, n;
      if (!f || !p) { return; }
      if (p === "s" && f.t === "text") {
        n = /^\d+$/.test(tidy(v)) ? +tidy(v) : 0;
        if (n < 1 || n > 255) { c.value = f.s; say("Type a number from 1 to 255.", true); return; }
        v = n;
      }
      if (p === "q" || p === "lo") { v = v === "1"; }
      if (p === "vt") { v = tidy(v); }
      if (p === "f" && st0.formats) {   // a format from the list, or typed. A format that does not fit is not kept
        v = c.value = MORE.canon(f.t, v);
        n = MORE.badFormat(f.t, v);
        c.toggleAttribute("aria-invalid", !!n);
        if (n) { alertBox.textContent = n; alertBox.hidden = false; say(n, true); return; }
        alertBox.hidden = true;
      }
      if (p === "im") { v = tidy(v) || undefined; n = v ? ADV.badMask(v) : ""; c.toggleAttribute("aria-invalid", !!n); if (n) { alertBox.textContent = n; alertBox.hidden = false; say(n, true); return; } alertBox.hidden = true; }
      if (p === "p") { v = v === "" ? undefined : +v; }
      if (p === "dc") { v = v || undefined; }
      if (p === "li") { v = plainQuotes(v).split(/[;,]/).map(function (x) { return tidy(x.replace(/"/g, "")); }).filter(Boolean); if (!v.length) { v = f.li; } c.value = v.map(function (x) { return '"' + x + '"'; }).join(";"); }
      if (p === "vr" || p === "dv") {   // written neatly, as Access does. A rule that Access cannot read stays in the box, and the table cannot be saved
        var made = !tidy(v) ? {} : p === "vr" ? parseRule(v, f.t, f.n) : defaultValue({ n: f.n, t: f.t, s: f.s, dv: v });
        c.value = made.bad ? v : made.text || "";
        v = made.bad ? tidy(v) : p === "vr" ? made.text || "" : made.raw || "";
        c.toggleAttribute("aria-invalid", !!made.bad);
      }
      if (JSON.stringify(f[p]) === JSON.stringify(v)) { if (made && made.bad) { say(made.bad, true); } return; }
      snap();
      if (v === undefined) { delete f[p]; } else { f[p] = v; }
      changed();
      if (made && made.bad) { say(made.bad, true); return; }
      say({ s: "Field Size", f: "Format", dv: "Default Value", vr: "Validation Rule", vt: "Validation Text", q: "Required", li: "The list", lo: "Limit To List", p: "Decimal Places", dc: "Display Control", im: "Input Mask" }[p] + " of " + f.n + " is " + (v === true ? "Yes" : v === false ? "No" : p === "li" ? v.join(", ") : c.tagName === "INPUT" && c.value || (p === "p" ? c.value || "Auto" : p === "dc" ? (v ? "Text Box" : "Check Box") : v) || "empty") + " now. Save the table to use it." + (p === "p" && !f.f ? " Set a Format too: Decimal Places does nothing without one." : ""));
    });
    function propNow() { var a = DOC.activeElement; if (props.contains(a) && a.tagName === "INPUT") { a.dispatchEvent(new Event("change", { bubbles: true })); } }   // Ctrl + S while the cursor is still in a property

    // --- Design View of a query: the fields of the table, and under them the design grid, with a column for each field. st.qs has the design; a learner's typing goes in at once
    var qdown = false;   // a finger or the mouse button is down: the grid scrolls after the click, or the click would miss its box
    scroll.addEventListener("pointerdown", function () { qdown = true; }, true);
    ["pointerup", "pointercancel"].forEach(function (x) { DOC.addEventListener(x, function () { if (!qdown) { return; } setTimeout(function () { var c = DOC.activeElement; qdown = false; if (qd() && scroll.contains(c) && c.hasAttribute("data-q")) { showBox(c); } }, 0); }); });
    var qcol = 0, qsteps = [], qshot = "";   // qcol: the current column. qsteps: the design before each change, for Undo
    function qkeep(before) { qsteps.push(before || qkey(qd())); if (qsteps.length > 60) { qsteps.shift(); } }
    function qtable() { return qd().tb.length ? srcTab(st, qd().tb[0]) : null; }
    function box(k, part) { return scroll.querySelector('[data-q="' + part + k + '"]'); }
    function toBox(k, part) { var c = box(k, part); if (c && !(COARSE && small)) { c.focus({ preventScroll: true }); } if (c) { showBox(c); } }
    function showBox(c) {   // scrolls the grid so that the column is not under the names of the rows
      var s = scroll.getBoundingClientRect(), r = c.closest("td,th").getBoundingClientRect(), left = scroll.querySelector(".acc-corner").getBoundingClientRect().right;
      if (r.left < left) { scroll.scrollLeft -= left - r.left; } else if (r.right > s.right) { scroll.scrollLeft += Math.min(r.right - s.right, r.left - left); }
    }
    function qchars(c) { return Math.max(17, Math.min(44, Math.max(c.c[0].length, c.c[1].length, c.x === undefined ? c.f.length : MORE.calcText(c).length + 1) + 3)); }
    function qwidths() {
      var q = qd(), cols = scroll.querySelectorAll("col"), sum = 0;
      Array.prototype.slice.call(cols, 1).forEach(function (x, k) { var w = q.cols[k] ? qchars(q.cols[k]) : 17; x.style.width = w + "ch"; sum += w; });
      scroll.firstChild.style.width = "calc(" + sum + "ch + 5rem)";
    }
    function tableBox(t, tip, label, press) {   // a table with the names of its fields, for a query and for the Relationships window. press(field, button, tapped or clicked twice, first click)
      var win = elx("div", "acc-qtable"), ul = elx("ul");
      win.appendChild(elx("p", "acc-qname", t.name));
      t.fields.forEach(function (f) {
        var li = elx("li"), b = elx("button", "acc-qfield", f.n), touch = false;
        b.type = "button";
        b.title = tip;
        b.setAttribute("aria-label", label(f));
        b.setAttribute("data-of", t.name + "." + f.n);
        b.addEventListener("pointerdown", function (e) { touch = e.pointerType === "touch" || e.pointerType === "pen"; });
        b.addEventListener("click", function (e) { press(f, b, touch || e.detail === 0 || e.detail === 2, e.detail === 1); });
        if (isKey(t, f.n)) { b.insertAdjacentHTML("afterbegin", icon(ICON.key)); }
        li.appendChild(b);
        ul.appendChild(li);
      });
      win.appendChild(ul);
      return win;
    }
    function queryLinks(q) {
      var list = [], loose = false;
      q.tb.forEach(function (n, k) {
        var b = srcTab(st, n), hit = false;
        q.tb.slice(0, k).forEach(function (m) { var a = srcTab(st, m), x = joinOf(st, a, b); if (x) { hit = true; list.push({ from: m + "." + a.fields[x[0]].n, to: n + "." + b.fields[x[1]].n, one: x[2] && x[2].e ? (same(x[2].a, m) ? "from" : "to") : "" }); } });
        loose = loose || k > 0 && !hit;
      });
      if (loose) { qtop.appendChild(elx("p", "acc-propnote acc-loose", "There is no line between these tables, so every record is put beside every record of the other table. Make a relationship first.")); }
      drawLines(qtop, list);
    }
    // The lines between tables. list: [{from, to: "Table.Field", one: "from" or "to" (that side has the 1, the other one the \u221e) or "", rel}]
    var lines = null;
    function drawLines(holder, list) {
      var old = holder.querySelector(".acc-lines"), svg = "", h = holder.getBoundingClientRect(), W = holder.scrollWidth, H = holder.scrollHeight;
      lines = [holder, list];
      if (old) { old.parentNode.removeChild(old); }
      list.forEach(function (x, k) {
        var ends = [x.from, x.to].map(function (n) { var e = Array.prototype.filter.call(holder.querySelectorAll(".acc-qfield"), function (b) { return b.getAttribute("data-of") === n; })[0], r = e.getBoundingClientRect(), w = e.closest(".acc-qtable").getBoundingClientRect(); return { l: w.left - h.left + holder.scrollLeft, r: w.right - h.left + holder.scrollLeft, y: (r.top + r.bottom) / 2 - h.top + holder.scrollTop, one: 0 }; });
        if (x.one) { ends[x.one === "to" ? 1 : 0].one = 1; ends[x.one === "to" ? 0 : 1].one = 2; }
        ends.sort(function (p, q) { return p.l - q.l; });
        var a = ends[0], b = ends[1], beside = b.l > a.r, d, at;
        if (beside) { d = "M" + a.r + " " + a.y + "h13L" + (b.l - 13) + " " + b.y + "h13"; at = [[a.r + 8, a.y], [b.l - 8, b.y]]; }
        else { var far = Math.max(a.r, b.r) + 16; d = "M" + a.r + " " + a.y + "H" + far + "V" + b.y + "H" + b.r; at = [[a.r + 8, a.y], [b.r + 8, b.y]]; }   // one under the other: the line goes round the side
        svg += '<g data-l="' + k + '"><path class="acc-linehit" d="' + d + '"/><path class="acc-line' + (x.one ? " is-thick" : "") + '" d="' + d + '"/>' + (x.one ? ends.map(function (e, i) { return '<text x="' + at[i][0] + '" y="' + (at[i][1] - 6) + '">' + (e.one === 1 ? "1" : "\u221e") + "</text>"; }).join("") : "") + "</g>";
      });
      holder.insertAdjacentHTML("beforeend", '<svg class="acc-lines" aria-hidden="true" focusable="false" width="' + W + '" height="' + H + '" viewBox="0 0 ' + W + " " + H + '">' + svg + "</svg>");
    }
    function drawQuery(focus) {   // focus: [column, box] that gets the cursor
      var q = qd(), t = qtable(), many = Math.max(q.cols.length + 1, 3), table = elx("table", "acc-grid acc-qgrid"), cols = elx("colgroup"), thead = elx("thead"), body = elx("tbody"), head = elx("tr"), k;
      if (X1) { q.cols.forEach(function (c) { if (q.g && !c.g) { c.g = "Group By"; } if (q.k === "append" && c.to === undefined) { var t9 = tableOf(st, q.to), i9 = t9 ? fieldAt(t9, ADV.outName(c)) : -1; c.to = i9 < 0 ? "" : t9.fields[i9].n; } }); }
      qtop.textContent = scroll.textContent = "";
      qtop.classList.toggle("is-two", q.tb.length > 1);
      if (!t) { qtop.appendChild(elx("p", "acc-propnote", "This query has no table yet. Click Add Tables.")); }
      else {
        q.tb.forEach(function (n) {
          qtop.appendChild(tableBox(srcTab(st, n), "Double-click to put this field in the grid", function (f) { return "Add " + f.n + " to the grid" + (q.tb.length > 1 ? ", from " + n : ""); }, function (f, b, twice, first) {   // one click selects, two clicks add. A tap, or Enter, adds
            if (twice) { addField(f.n, n); return; }
            Array.prototype.forEach.call(qtop.querySelectorAll("button"), function (x) { x.classList.toggle("is-picked", x === b); });
            if (first) { say(f.n + " is selected. Double-click it to put it in the grid."); }
          }));
        });
        if (q.tb.length > 1) { queryLinks(q); }
      }
      table.setAttribute("aria-label", "Design grid of the query " + q.name);
      cols.appendChild(elx("col", "acc-col-q"));
      head.appendChild(elx("td", "acc-corner"));
      for (k = 0; k < many; k++) { cols.appendChild(elx("col")); head.appendChild(gridHead(q, k)); }
      thead.appendChild(head);
      [["f", "Field:"], ["t", "Table:"]].concat(X1 ? X1.rows(q) : [["s", "Sort:"], ["o", "Show:"], ["0", "Criteria:"], ["1", "or:"]]).forEach(function (r) {
        var tr = elx("tr", "acc-q-" + r[0]), th = elx("th", "acc-qrow", r[1]);
        th.scope = "row";
        tr.appendChild(th);
        for (var j = 0; j < many; j++) { tr.appendChild(gridCell(q, t, j, r[0])); }
        body.appendChild(tr);
      });
      [cols, thead, body].forEach(function (x) { table.appendChild(x); });
      scroll.appendChild(table);
      qwidths();
      qcol = Math.max(0, Math.min(focus ? focus[0] : qcol, q.cols.length));
      queryMarks();
      if (focus) { toBox(qcol, focus[1]); }
    }
    function gridHead(q, k) {   // the grey bar over a column: a click selects the column. The arrows move it (in Access you drag the bar)
      var td = elx("td", "acc-qbar"), c = q.cols[k];
      if (!c) { return td; }
      function move(d, words) {
        var b = button("acc-qmove", d < 0 ? "\u25c0" : "\u25b6", function () { qkeep(); q.cols.splice(k + d, 0, q.cols.splice(k, 1)[0]); drawQuery(); qcol = k + d; queryMarks(); tell(); var n = scroll.querySelectorAll(".acc-qbar")[qcol].querySelectorAll("button"); showBox(n[1]); n = n[d < 0 ? 0 : 2]; if (n.disabled) { n = n.parentNode.children[1]; } n.focus({ preventScroll: true }); say(c.f + " is column " + (qcol + 1) + " now."); });
        b.disabled = !q.cols[k + d];
        b.setAttribute("aria-label", "Move " + c.f + " to the " + words);
        b.title = "Move this column to the " + words;
        return b;
      }
      var pick = button("acc-qpick", null, function () { qcol = k; queryMarks(); say(c.f + " is selected. Delete Columns takes it out of the grid."); });
      pick.setAttribute("aria-label", "Select the column " + c.f);
      pick.addEventListener("keydown", function (e) { if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); qcol = k; deleteCol(); } });
      [move(-1, "left"), pick, move(1, "right")].forEach(function (x) { td.appendChild(x); });
      return td;
    }
    function gridCell(q, t, k, part) {
      var c = q.cols[k], td = elx("td"), e, who = c ? c.f : "column " + (k + 1);
      if (part === "t") { td.textContent = c && c.x === undefined ? tabOf(q, c) : ""; td.className = "acc-qtext"; return td; }
      e = X1 ? X1.cell(ui, q, k, part) : null;
      if (e) { e.className = "acc-cell"; e.setAttribute("data-q", part + k); e.addEventListener("focus", function () { qcol = Math.min(k, q.cols.length); queryMarks(); if (!qdown) { showBox(e); } }); td.appendChild(e); return td; }
      if (part === "f" && c && c.x !== undefined) {   // a calculated field: typed in the Field row, as Name: calculation
        e = elx("input", "acc-calc"); e.type = "text"; e.maxLength = 200; e.value = c.f || c.r ? MORE.calcText(c) : ""; e.placeholder = "Name: [Field]*2"; e.autocomplete = "off"; e.spellcheck = false; e.enterKeyHint = "done"; e.setAttribute("autocapitalize", "off"); e.setAttribute("autocorrect", "off");
        e.setAttribute("aria-label", "Field, column " + (k + 1) + ", a calculation");
        e.addEventListener("input", function () { if (qshot) { qkeep(qshot); qshot = ""; } MORE.setCalc(c, e.value); alertBox.hidden = true; e.removeAttribute("aria-invalid"); queryMarks(); tell(); });
        e.addEventListener("change", function () {
          var no = MORE.setCalc(c, e.value);
          tell();
          if (no) { alertBox.textContent = no; alertBox.hidden = false; e.setAttribute("aria-invalid", "true"); say(no, true); return; }
          e.value = MORE.calcText(c);
          qwidths(); queryMarks();
          say(c.f === "Expr1" ? "Access named this field Expr1. Type your own name and a colon in front." : c.f + " is a calculated field. Click Run to see the answers.");
        });
        e.addEventListener("keydown", function (x) { if (x.key === "Enter" && !x.isComposing) { x.preventDefault(); e.dispatchEvent(new Event("change")); } });
      } else if (part === "f") {
        e = choice([["", ""]].concat(t && q.tb.length < 2 ? t.fields.map(function (f) { return [f.n, f.n]; }) : [], t && st0.calc ? [["=", "Type a calculation\u2026"]] : []), c ? c.f : "", "Field, column " + (k + 1));
        if (q.tb.length > 1) {   // two tables: the fields under the name of their table. The value is Table.Field
          q.tb.forEach(function (n) { var g = elx("optgroup"); g.label = n; srcTab(st, n).fields.forEach(function (f) { var op = elx("option", null, f.n); op.value = n + "." + f.n; g.appendChild(op); }); e.appendChild(g); });
          e.value = c ? tabOf(q, c) + "." + c.f : "";
        }
        e.addEventListener("change", function () {
          var from = q.tb.length > 1 && e.value ? e.value.split(".") : null;
          qkeep();
          if (e.value === "=") {
            if (c) { q.cols[k] = newCol("", { calc: "" }); } else { q.cols.push(newCol("", { calc: "" })); k = q.cols.length - 1; }
            drawQuery([k, "f"]); tell(); say("Type a name, a colon and the calculation, such as Total_Cost: [Days]*[Daily_Price].");
            return;
          }
          if (from) {
            if (!c) { q.cols.push(c = newCol(from[1])); }
            c.f = from[1];
            if (from[0] === q.tb[0]) { delete c.t; } else { c.t = from[0]; }
            drawQuery([k = q.cols.indexOf(c), "f"]);
            testBox(k, 0); testBox(k, 1);
            say(c.f + " from " + from[0] + " is in the grid.");
          }
          else if (!c) { q.cols.push(newCol(e.value)); drawQuery([q.cols.length - 1, "f"]); say(e.value + " is in the grid."); }
          else if (!e.value) { q.cols.splice(k, 1); drawQuery([k, "f"]); say(c.f + " is out of the grid."); }
          else { c.f = e.value; drawQuery([k, "f"]); testBox(k, 0); testBox(k, 1); }
          tell();
        });
      } else if (part === "s") {
        e = choice([["0", c ? "(not sorted)" : ""], ["1", "Ascending"], ["-1", "Descending"]], c ? String(c.s) : "0", "Sort, " + who);
        e.addEventListener("change", function () { qkeep(); c.s = +e.value; queryMarks(); tell(); say(c.f + ": " + (c.s ? e.options[e.selectedIndex].text.toLowerCase() : "not sorted") + "."); });
      } else if (part === "o") {
        e = elx("input"); e.type = "checkbox"; e.checked = !!c && c.on; e.setAttribute("aria-label", "Show, " + who);
        td.className = "acc-yesno";
        e.addEventListener("change", function () { qkeep(); c.on = e.checked; queryMarks(); tell(); say(c.f + (c.on ? " shows in the result." : " is hidden in the result.")); });
      } else {
        e = elx("input"); e.type = "text"; e.maxLength = 200; e.value = c ? c.c[+part] : ""; e.autocomplete = "off"; e.spellcheck = false; e.enterKeyHint = "done"; e.setAttribute("autocapitalize", "off"); e.setAttribute("autocorrect", "off");
        e.setAttribute("aria-label", (part === "0" ? "Criteria, " : "or, ") + who);
        e.addEventListener("input", function () { if (qshot) { qkeep(qshot); qshot = ""; } c.c[+part] = tidy(e.value); e.removeAttribute("aria-invalid"); alertBox.hidden = true; queryMarks(); tell(); });
        e.addEventListener("change", function () { if (testBox(k, +part)) { tell(); } });
        e.addEventListener("keydown", function (x) { if (x.key === "Enter" && !x.isComposing) { x.preventDefault(); if (testBox(k, +part) && c.c[+part]) { say("The criteria for " + c.f + ": " + c.c[+part] + ". Click Run to see the result."); } tell(); } });
      }
      e.className = part === "o" ? "acc-tick" : "acc-cell" + (part === "f" && c && c.x !== undefined ? " acc-calc" : "");
      e.setAttribute("data-q", part + k);
      if (!c && part !== "f") { e.disabled = true; }
      e.addEventListener("focus", function () { qcol = Math.min(k, q.cols.length); qshot = qkey(q); queryMarks(); if (!qdown) { showBox(e); } });
      td.appendChild(e);
      return td;
    }
    function testBox(k, r) {   // writes the criteria as Access does ("Dog" for Dog). false: Access cannot read them
      var q = qd(), c = q && q.cols[k], e = c && box(k, String(r)), t = c && srcTab(st, tabOf(q, c)), f, p;
      if (!e || !t) { return true; }
      f = c.x !== undefined ? MORE.calcField(st, q, c) : t.fields[fieldAt(t, c.f)];
      if (q.g && /^(Sum|Avg|Count|Min|Max)$/.test(c.g || "")) { f = { t: c.g === "Count" ? "number" : f.t, n: ADV.outName(c) }; }
      p = crit(c.c[r], f.t, f.n, t.fields);
      e.toggleAttribute("aria-invalid", !!p.bad);
      if (p.bad) { alertBox.textContent = p.bad; alertBox.hidden = false; say(p.bad, true); return false; }
      c.c[r] = e.value = p.text;
      alertBox.hidden = true;
      qwidths();
      queryMarks();
      return true;
    }
    function neat() { var q = qd(), good = true; if (q) { q.cols.forEach(function (c, k) { good = testBox(k, 0) && testBox(k, 1) && good; }); } return good; }   // all the boxes, before the query runs or is saved
    function queryMarks() {
      var q = qd(), off = qdirty(q);
      Array.prototype.forEach.call(scroll.querySelectorAll(".acc-qbar"), function (x, k) { x.classList.toggle("is-col", k === qcol); });
      btn.addt.disabled = X1 ? false : base.relate ? q.tb.length >= st.tabs.length : q.tb.length > 0;
      btn.run.disabled = !q.cols.length;
      btn.delcol.disabled = !q.cols[qcol];
      if (X1) { app.setAttribute("data-kind", q.k || ""); btn.qtot.setAttribute("aria-pressed", q.g ? "true" : "false"); }
      stateEl.textContent = off || q.unsaved ? "Query not saved yet" : "Query saved";
      stateEl.classList.toggle("is-off", off || q.unsaved);
    }
    function addField(n, of) { qkeep(); qd().cols.push(newCol(n, { table: !of || of === qd().tb[0] ? "" : of })); qcol = qd().cols.length - 1; var at = qtop.contains(DOC.activeElement); drawQuery(); if (at) { var b = Array.prototype.filter.call(qtop.querySelectorAll("button"), function (x) { return x.getAttribute("data-of") === (of || qd().tb[0]) + "." + n; })[0]; b.focus({ preventScroll: true }); } showBox(box(qcol, "f")); tell(); say(n + " is in the grid, in column " + (qcol + 1) + "."); }
    function deleteCol() { var q = qd(), c = q.cols[qcol]; if (!c) { return; } qkeep(); q.cols.splice(qcol, 1); drawQuery([qcol, "f"]); tell(); say(c.f + " is out of the grid. The field is still in the table."); }
    function undoQuery() {
      var x;
      if (!qsteps.length) { say("There is nothing to undo."); return false; }
      x = JSON.parse(qsteps.pop());
      putQuery(qd(), x);
      alertBox.hidden = true;
      drawQuery([qcol, "f"]);
      tell();
      say("The last change to the query is undone.");
      return true;
    }
    function createQuery() {
      if (!commit(true)) { back(); return; }
      qsteps = [];
      qcol = 0;
      newQuery(st);
      if (small) { setPane(false); }
      draw();
      tell();
      askTables();
    }
    function manyTables(names, words, put, no) {   // Add Tables with tick boxes
      var list = names.map(function (n) { return option("checkbox", "", n, false); }), msg = message();
      function yes() { var on = names.filter(function (n, i) { return list[i][1].checked; }); if (!on.length) { msg.textContent = "Tick a table first."; list[0][1].focus(); return; } shut(); put(on); }
      ask("Add Tables", [elx("p", "acc-ask", words)].concat(list.map(function (x) { return x[0]; }), [msg]), [button("quiz-button acc-ok", "Add Selected Tables", yes), button("quiz-button pdf-secondary acc-cancel", "Close", no)],
        function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target.type === "checkbox") { e.preventDefault(); yes(); } });
      list[0][1].focus({ preventScroll: true });
    }
    function askTables() {
      if (base.relate || X1) {
        manyTables(st.tabs.filter(function (t) { return !t.unsaved && qd().tb.indexOf(t.name) < 0; }).map(function (t) { return t.name; }).concat(X1 ? st.qs.filter(function (q) { return !q.unsaved && q !== qd() && qd().tb.indexOf(q.name) < 0 && (!q.k || q.k === "crosstab"); }).map(function (q) { return q.name; }) : []), X1 && st.qs.length > 1 ? "Which tables or queries have the data for your question? Tick them." : "Which tables have the data for your question? Tick them.",
          function (on) { qkeep(); qd().tb = qd().tb.concat(on); drawQuery(); marks(); tell(); say("Now put the fields that you need in the grid."); var b = qtop.querySelector("button"); if (b && !(COARSE && small)) { b.focus({ preventScroll: true }); } },
          function () { shut(); say("Click Add Tables when you are ready."); btn.addt.focus({ preventScroll: true }); });
        return;
      }
      var names = st.tabs.filter(function (t) { return !t.unsaved; }).map(function (t) { return t.name; }), list = names.map(function (n, i) { return option("radio", "acc-addt", n, i === 0); });
      function no() { shut(); say("Click Add Tables when you are ready."); btn.addt.focus({ preventScroll: true }); }
      function yes() { shut(); qkeep(); qd().tb = [names.filter(function (n, i) { return list[i][1].checked; })[0]]; drawQuery(); marks(); tell(); say("Now put the fields that you need in the grid."); var b = qtop.querySelector("button"); if (b && !(COARSE && small)) { b.focus({ preventScroll: true }); } }
      ask("Add Tables", [elx("p", "acc-ask", "Which table has the data for your question?")].concat(list.map(function (x) { return x[0]; })), [button("quiz-button acc-ok", "Add Selected Tables", yes), button("quiz-button pdf-secondary acc-cancel", "Close", no)],
        function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target.type === "radio") { e.preventDefault(); yes(); } });
      list[0][1].focus({ preventScroll: true });
    }
    function cannot(r) { var c = r.part === undefined ? null : box(r.col, String(r.part)); alertBox.textContent = r.bad; alertBox.hidden = false; say(r.bad, true); if (c) { c.setAttribute("aria-invalid", "true"); c.focus({ preventScroll: true }); showBox(c); } }
    function runNow(look) {   // look: the view of the records, which changes nothing
      var q = qd(), r;
      if (!neat() && X1) { return; }
      if (X1 && look !== true && /^(make|append|update|delete)$/.test(q.k || "")) { X1.runAction(ui, q); return; }
      if (X1 && ADV.prompts(st, q).length) { X1.askAll(ui, ADV.prompts(st, q), function () { showResult(q); }); return; }
      showResult(q);
    }
    function showResult(q) {
      var r = runQuery(st, q);
      if (r.bad) { if (X1) { st.pv = {}; ADV.now(st); } cannot(r); return; }
      q.out = r;
      q.view = "";
      st.cur[q.name] = 0;
      last = null;
      col = 0;
      draw();
      tell();
      if (!(COARSE && small)) { toCell(0); }
      say("The result has " + r.rows.length + (r.rows.length === 1 ? " record" : " records") + ". " + (r.src.tabs ? r.src.tabs.map(function (t) { return t.name + " has " + allRows(t).length; }).join(", and ") : "The table " + r.src.name + " has " + allRows(r.src).length) + ".");
    }
    function designQuery() {
      if (!commit(true)) { back(); return; }
      var q = queryOf(st, st.act);
      q.view = "design"; q.out = null; qsteps = []; qcol = 0; last = null;
      draw();
      tell();
      toBox(0, "f");
      say("This is Design View. Each column of the grid is one field.");
    }
    function saveQuery(q, then) {   // a query is saved when it can run. A new one asks for its name first
      var r;
      if (qd()) { neat(); }
      r = runQuery(st, q);
      if (r.bad) { cannot(r); return; }
      if (!q.unsaved && !qdirty(q)) { say("The query " + q.name + " is saved already."); if (then) { then(); } return; }
      function done() { q.saved = qkey(q); q.unsaved = false; if (q.out) { q.out.name = q.name; } draw(); tell(); if (tab()) { toCell(col); } else { toBox(qcol, "f"); } say("The query " + q.name + " is saved. You find it in the Navigation Pane."); if (then) { then(); } }
      if (!q.unsaved) { done(); return; }
      var x = textField("Query name", q.name), msg = message();
      function no() { shut(); say("The query is not saved."); toTab(); }
      function yes() {
        var n = tidy(x[1].value), bad = badName(n).replace("table", "query") || (nameTaken(st, n) && !same(n, q.name) || otherOf(n) ? "There is already an object with this name." : "");
        if (bad) { msg.textContent = bad; x[1].focus(); return; }
        shut();
        renameIn(st, q, n);
        done();
      }
      ask("Save As", [x[0], msg], [button("quiz-button acc-ok", "OK", yes), button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target === x[1]) { e.preventDefault(); yes(); } });
      x[1].focus({ preventScroll: true });
      x[1].select();
    }
    function closeQuery(q) {
      function gone() {
        closeIn(st, q.name);
        q.view = ""; q.out = null; qsteps = [];
        if (q.unsaved) { st.qs.splice(st.qs.indexOf(q), 1); } else if (qdirty(q)) { putQuery(q, JSON.parse(q.saved)); }
        draw();
        tell();
        say(q.name + " is closed.");
        sideHead.focus({ preventScroll: true });
      }
      if (!qdirty(q)) { gone(); return; }
      if (st.act !== q.name) { st.act = q.name; draw(); }
      ask("Save changes?", [elx("p", "acc-ask", "Do you want to save changes to the design of the query " + q.name + "?")], [button("quiz-button acc-yes", "Yes", function () { shut(); saveQuery(q, gone); }), button("quiz-button pdf-secondary acc-no", "No", function () { shut(); gone(); }),
        button("quiz-button pdf-secondary acc-cancel", "Cancel", function () { shut(); say(q.name + " is still open."); toTab(); })], function (e) { if (e.key === "Escape") { e.preventDefault(); dialog.querySelector(".acc-cancel").click(); } });
      dialog.querySelector(".acc-yes").focus({ preventScroll: true });
    }

    // --- The Relationships window: the tables with their fields, and a line for each relationship
    var rpick = "";   // the field that is selected: "Table.Field"
    function relText(r) { return r.a + "." + r.af + " to " + r.b + "." + r.bf; }
    function oneLink() { return st.rel.length === 1 && st.tabs.length < 3 ? st.rel[0] : null; }
    function relMarks() {
      btn.addt.hidden = !relOn() && !qd();
      btn.reledit.hidden = !relOn();
      if (!relOn()) { return; }
      Object.keys(btn).forEach(function (x) { btn[x].hidden = ["relate", "addt", "reledit", "qcreate", "create", "form", "wizard", "report", "rwizard"].indexOf(x) < 0; });
      btn.addt.disabled = st.rsee.length >= st.tabs.filter(function (t) { return !t.unsaved; }).length;
      stateEl.textContent = st.rel.length + (st.rel.length === 1 ? " relationship" : " relationships");
      stateEl.classList.remove("is-off");
    }
    function openRel() {
      if (!commit(true)) { back(); return; }
      if (des() && dirty(des())) { say("Save the design of " + des().name + " first.", true); return; }
      openIn(st, REL);
      rpick = "";
      if (small) { setPane(false); }
      draw();
      tell();
      if (!st.rsee.length) { askRelTables(); } else { say("This window shows how the tables are linked."); toTab(); }
    }
    function askRelTables() {
      function no() { shut(); say("Click Add Tables when you are ready."); btn.addt.focus({ preventScroll: true }); }
      manyTables(st.tabs.filter(function (t) { return !t.unsaved && st.rsee.indexOf(t.name) < 0; }).map(function (t) { return t.name; }), "Which tables do you want to link? Tick them.",
        function (on) { on.forEach(function (n) { seeTable(st, n); }); draw(); tell(); say("Drag the primary key onto the foreign key, or click Edit Relationships."); toTab(); }, no);
    }
    function pickOf(s) { var i = s.lastIndexOf("."); return [s.slice(0, i), s.slice(i + 1)]; }
    function drawRel() {
      var desk = elx("div", "acc-relbox");
      if (!st.rsee.length) { scroll.appendChild(elx("p", "acc-none", "There are no tables here yet. Click Add Tables.")); return; }
      st.rsee.forEach(function (n) {
        var t = tableOf(st, n), win = tableBox(t, "Drag this field onto the matching field in the other table", function (f) { return f.n + ", field of " + n + (isKey(t, f.n) ? ", primary key" : ""); }, function (f, b, twice) {
          var me = n + "." + f.n, was = rpick;
          if (twice && was && pickOf(was)[0] !== n) { rpick = ""; askRel([was, me]); return; }   // a tap, or Enter, on one field and then on a field of the other table
          rpick = me;
          Array.prototype.forEach.call(desk.querySelectorAll(".acc-qfield"), function (x) { x.classList.toggle("is-picked", x === b); });
          say(me + " is selected. " + (twice ? "Now choose the matching field in the other table." : "Drag it onto the matching field in the other table."));
        });
        Array.prototype.forEach.call(win.querySelectorAll(".acc-qfield"), function (b) { dragKey(b, desk); });
        desk.appendChild(win);
      });
      scroll.appendChild(desk);
      st.rel.forEach(function (r) {   // the same in words: for the keyboard, for screen readers and for fingers
        var b = button("acc-rellink", relText(r) + ": " + relKind(st, r).toLowerCase() + ", referential integrity " + (r.e ? "on" : "off"), function () { askRel(null, r); });
        b.title = "Change or delete this relationship";
        b.addEventListener("keydown", function (e) { if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); askRelDelete(r); } });
        scroll.appendChild(b);
      });
      drawLines(desk, st.rel.map(function (r) { return { from: r.a + "." + r.af, to: r.b + "." + r.bf, one: r.e ? "from" : "", rel: r }; }));
      desk.ondblclick = function (e) { var g = e.target.closest ? e.target.closest("g[data-l]") : null; if (g) { askRel(null, st.rel[+g.getAttribute("data-l")]); } };
    }
    function dragKey(b, desk) {   // with a mouse. A finger taps the two fields, or uses Edit Relationships
      b.addEventListener("pointerdown", function (e) {
        if (e.pointerType === "touch" || e.button) { return; }
        var x0 = e.clientX, y0 = e.clientY, on = false, over = null, me = b.getAttribute("data-of");
        function move(ev) {
          if (!on && Math.abs(ev.clientX - x0) + Math.abs(ev.clientY - y0) < 6) { return; }
          on = true;
          desk.classList.add("is-drag");
          b.classList.add("is-picked");
          if (over) { over.classList.remove("is-over"); }
          over = DOC.elementFromPoint(ev.clientX, ev.clientY);
          over = over && desk.contains(over) ? over.closest(".acc-qfield") : null;
          if (over && pickOf(over.getAttribute("data-of"))[0] === pickOf(me)[0]) { over = null; }
          if (over) { over.classList.add("is-over"); }
        }
        function end(ev) {
          DOC.removeEventListener("pointermove", move);
          DOC.removeEventListener("pointerup", end);
          DOC.removeEventListener("pointercancel", end);
          if (!on) { return; }
          desk.classList.remove("is-drag");
          b.classList.remove("is-picked");
          if (over) { over.classList.remove("is-over"); }
          if (ev.type === "pointerup" && over) { askRel([me, over.getAttribute("data-of")]); } else { say("Drop the field on a field of the other table."); }
        }
        DOC.addEventListener("pointermove", move);
        DOC.addEventListener("pointerup", end);
        DOC.addEventListener("pointercancel", end);
      });
    }
    function askRel(ends, old) {   // the box Edit Relationships. ends: two fields "Table.Field". old: the relationship to change
      var names = st.rsee.slice(), msg = message(), kind = elx("p", "acc-relkind"), form = elx("div", "acc-relform"), sides, tick, same2;
      if (names.length < 2) { say("Add two tables first.", true); return; }
      if (!ends) { ends = old ? [old.a + "." + old.af, old.b + "." + old.bf] : [names[0] + ".", names[1] + "."]; }
      same2 = oneFirst(st, readEnds(ends.map(pickOf)));
      if (same2) { ends = [same2.a + "." + same2.af, same2.b + "." + same2.bf]; }
      function readEnds(x) { return { a: x[0][0], af: x[0][1], b: x[1][0], bf: x[1][1], e: !!tick && tick[1].checked }; }
      function fieldsOf(n) { return [["", "(choose a field)"]].concat(tableOf(st, n).fields.map(function (f) { return [f.n, f.n + (isKey(tableOf(st, n), f.n) ? " (primary key)" : "")]; })); }
      sides = ends.map(pickOf).map(function (x, i) {
        var a = choice(names.map(function (n) { return [n, n]; }), x[0], i ? "Related table" : "Table"), f = choice(fieldsOf(x[0]), x[1], i ? "Field of the related table" : "Field of the table"), row = elx("div", "acc-relside");
        row.appendChild(elx("span", null, i ? "Related table" : "Table"));
        a.className = "acc-rel-t" + i; f.className = "acc-rel-f" + i;
        a.addEventListener("change", function () { var g = choice(fieldsOf(a.value), "", ""); f.innerHTML = g.innerHTML; f.value = ""; look(); });
        f.addEventListener("change", look);
        row.appendChild(a); row.appendChild(f);
        form.appendChild(row);
        return [a, f];
      });
      tick = option("checkbox", "", "Enforce Referential Integrity", !!old && old.e);
      tick[1].className = "acc-rel-e";
      function now() { return readEnds(sides.map(function (x) { return [x[0].value, x[1].value]; })); }
      function look() { var r = now(); msg.textContent = ""; kind.textContent = "Relationship type: " + (r.af && r.bf && r.a !== r.b ? relKind(st, r) : "choose a field in each table"); }
      look();
      function no() { shut(); say("Nothing has changed."); toTab(); }
      function yes() {
        var r = now(), bad = relBad(st, r, old);
        if (bad) { msg.textContent = bad; return; }
        shut();
        r = putRel(st, r, old);
        last = null;
        draw();
        tell();
        toTab();
        say((old ? "The relationship is changed: " : "The tables are linked: ") + relText(r) + ".");
      }
      ask("Edit Relationships", [form, kind, tick[0], msg], [button("quiz-button acc-ok", old ? "OK" : "Create", yes)].concat(old ? [button("quiz-button pdf-secondary acc-reldel", "Delete", function () { shut(); askRelDelete(old); })] : [], [button("quiz-button pdf-secondary acc-cancel", "Cancel", no)]),
        function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
      (sides[0][1].value && sides[1][1].value ? tick[1] : sides[0][1]).focus({ preventScroll: true });
    }
    function askRelDelete(r) {
      function no() { shut(); say("Nothing has changed."); toTab(); }
      ask("Delete this relationship?", [elx("p", "acc-ask", "The line between " + r.a + " and " + r.b + " goes away. The records in both tables stay.")], [
        button("quiz-button acc-yes", "Yes", function () { shut(); st.rel.splice(st.rel.indexOf(r), 1); draw(); tell(); toTab(); say("The relationship is deleted."); }), button("quiz-button pdf-secondary acc-no", "No", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
      dialog.querySelector(".acc-yes").focus({ preventScroll: true });
    }

    // --- Forms. In Form View the learner works in the records of the table (the code of the datasheet above). In Layout View each box has a label to type in, and can be moved and resized
    var fsel = -1, fsteps = [];   // fsel: the selected box. fsteps: the design before each change, for Undo
    function fkeep(before) { fsteps.push(before || fkey(lay())); if (fsteps.length > 60) { fsteps.shift(); } }
    function what(f) { return f.rep ? "report" : "form"; }
    function formState() { var f = fob() || rob(), off = fdirty(f); stateEl.textContent = (f.rep ? "Report" : "Form") + (off ? " not saved yet" : " saved"); stateEl.classList.toggle("is-off", off); }
    function typing(cls, value, label, put) {   // the title or a label: a text box to type in
      var i = elx("input", cls), shotF = "";
      i.type = "text"; i.maxLength = 60; i.value = value; i.autocomplete = "off"; i.spellcheck = false; i.enterKeyHint = "done"; i.setAttribute("autocorrect", "off");
      i.setAttribute("aria-label", label);
      i.addEventListener("focus", function () { shotF = fkey(lay()); });
      i.addEventListener("input", function () { if (shotF) { fkeep(shotF); shotF = ""; } put(tidy(i.value)); formState(); tell(); });
      i.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); i.blur(); say("Changed to \u201c" + tidy(i.value) + "\u201d."); } });
      return i;
    }
    function drawLayout() {
      if (rob()) { drawColumns(); return; }
      var f = lay(), t = tableOf(st, f.of), tabular = f.lay === "tabular", wrap = elx("div", "acc-lay" + (tabular ? " is-tab" : "")), items = elx("div", "acc-litems"), rows = tabular ? t.rows.slice(0, 5) : [t.rows[curOf(st, t)] || t.rows[0]].filter(Boolean);
      scroll.textContent = "";
      wrap.appendChild(typing("acc-ltitle", f.title, "Form title", function (v) { f.title = v; }));
      f.box.forEach(function (b, k) {
        var item = elx("div", "acc-litem"), j = fieldAt(t, b.f), l = typing("acc-llabel", b.l, "Label of " + b.f, function (v) { b.l = v; if (tabular) { item.style.width = wide(); } }), v = button("acc-lval", null, function () { pickBox(k); say("The box of " + b.f + " is selected."); }), h = elx("span", "acc-lsize"), hold2 = elx("span", "acc-lbox");
        function wide() { return "calc(" + (tabular ? Math.max(b.w, b.l.length) : b.w) + "ch + 20px)"; }
        l.addEventListener("focus", function () { pickBox(k); });
        rows.forEach(function (r) { v.appendChild(elx("span", "acc-lline", t.fields[j].t === "yesno" ? r.v[j] ? "\u2611" : "\u2610" : f.m && b.c ? MORE.boxText(b, b.c === "radio" ? r.v[j] : shown(t.fields[j], r.v[j])) : shown(t.fields[j], r.v[j]) || "\u00a0")); });
        if (f.m && b.c === "radio") { v.classList.add("is-wrap"); }
        v.setAttribute("aria-label", "Box of " + b.f);
        v.addEventListener("keydown", function (e) {
          var d = { ArrowUp: -1, ArrowLeft: -1, ArrowDown: 1, ArrowRight: 1 }[e.key];
          if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); pickBox(k); deleteBox(); }
          else if (d && e.altKey) { e.preventDefault(); pickBox(k); moveBox(k + d); }
          else if (d && e.shiftKey) { e.preventDefault(); pickBox(k); sizeBox(b.w + d * 2); }
        });
        if (tabular) { item.style.width = wide(); } else { hold2.style.width = wide(); }
        h.setAttribute("aria-hidden", "true");
        hold2.appendChild(v);
        if (t.fields[j].t !== "yesno") { hold2.appendChild(h); }
        item.appendChild(l);
        item.appendChild(hold2);
        items.appendChild(item);
        dragBox(v, k, items, tabular);
        dragSize(h, k, tabular ? item : hold2);
      });
      wrap.appendChild(items);
      scroll.appendChild(wrap);
      if (f.m) { MORE.dress(f, wrap, wrap.querySelector(".acc-ltitle"), wrap.querySelectorAll(".acc-llabel"), wrap.querySelectorAll(".acc-lval"), items.children); }
      if (X1 && f.m) {
        if (f.m.note) { wrap.insertBefore(noteOf(f), items); }
        f.box.forEach(function (b, k) { items.children[k].classList.toggle("is-mark", !!f.m.hl && same(b.f, f.m.hl)); });
        var more1 = X1.formMore(ui, f, (rows[0] || {}).v || null, false);
        if (more1) { wrap.appendChild(more1); }
      }
      fsel = Math.min(fsel, f.box.length - 1);
      drawPanel();
      layMarks();
    }
    function drawPanel() {   // Access has no such buttons: there you drag the box
      var f = lay(), b = f.box[fsel], yes = b && !f.rep && tableOf(st, f.of).fields[fieldAt(tableOf(st, f.of), b.f)].t === "yesno", words = f.rep || f.lay === "tabular" ? ["Move left", "Move right"] : ["Move up", "Move down"], line = elx("p", "acc-findbtns");
      fpanel.textContent = "";
      fpanel.appendChild(elx("p", "acc-propshead", b ? "Selected: " + b.f : f.rep ? "Click a column to select it" : "Click a box to select it"));
      if (f.rep) { fpanel.appendChild(elx("p", "acc-propnote acc-rwide" + (repAcross(f) > 1 ? " is-wide" : ""), repAcross(f) > 1 ? "The report is too wide: some columns go over the dashed line, the edge of the page." : "All the columns fit across one page.")); }
      if (!b && f.rep) { fpanel.appendChild(elx("p", "acc-propnote", "Then drag it to move it, or drag the right edge of its heading to make it wider. To change a heading or the title, click it and type.")); return; }
      if (!b) { fpanel.appendChild(elx("p", "acc-propnote", "Then drag it to move it, or drag its right edge to make it wider. To change a label or the title, click it and type.")); return; }
      [["up", words[0], function () { moveBox(fsel - 1); }, fsel === 0], ["down", words[1], function () { moveBox(fsel + 1); }, fsel === f.box.length - 1], ["less", "Narrower", function () { sizeBox(b.w - 2); }, yes || b.w <= 4], ["more", "Wider", function () { sizeBox(b.w + 2); }, yes || b.w >= 40], ["gone", "Delete", deleteBox, false]].forEach(function (x) {
        var y = button("quiz-button pdf-secondary acc-fb acc-fb-" + x[0], x[1], x[2]);
        y.disabled = x[3];
        line.appendChild(y);
      });
      fpanel.appendChild(line);
      if (f.rep && f.m) { MORE.columnPanel(ui, f, b, fpanel); }
      fpanel.appendChild(elx("p", "acc-propnote", "These buttons are on this page only. In Access you drag the " + (f.rep ? "column" : "box") + ", or press the Delete key."));
    }
    function layMarks() { if (rob()) { Array.prototype.forEach.call(scroll.querySelectorAll("[data-c]"), function (x) { x.classList.toggle("is-sel", +x.getAttribute("data-c") === fsel); }); formState(); return; } Array.prototype.forEach.call(scroll.querySelectorAll(".acc-litem"), function (x, k) { x.classList.toggle("is-sel", k === fsel); x.querySelector(".acc-lval").setAttribute("aria-pressed", k === fsel ? "true" : "false"); }); formState(); }
    function pickBox(k) { if (k !== fsel) { fsel = k; drawPanel(); layMarks(); } }
    function redoLayout(words, key) {   // draws the design again. key: the button of the panel that keeps the cursor
      var c;
      drawLayout();
      tell();
      say(words);
      c = key && fpanel.querySelector(".acc-fb-" + key);
      if (c && c.disabled) { c = null; }
      c = c || (rob() ? fpanel.querySelector(".acc-fb:not(:disabled)") : scroll.querySelectorAll(".acc-lval")[fsel]);
      if (c) { c.focus({ preventScroll: true }); } else if (rob()) { toTab(); }
    }
    function panelKey() { var m = fpanel.contains(DOC.activeElement) && /acc-fb-(\w+)/.exec(DOC.activeElement.className); return m ? m[1] : ""; }
    function moveBox(to) {
      var f = lay(), b = f.box[fsel], key = panelKey();
      to = Math.max(0, Math.min(f.box.length - 1, to));
      if (!b || to === fsel) { return; }
      fkeep();
      f.box.splice(to, 0, f.box.splice(fsel, 1)[0]);
      fsel = to;
      redoLayout(b.f + " is number " + (to + 1) + " on the " + what(f) + " now.", key);
    }
    function sizeBox(w) {
      var f = lay(), b = f.box[fsel], key = panelKey(), t = f.rep ? srcOf(st, f) : tableOf(st, f.of);
      w = Math.max(4, Math.min(40, Math.round(w)));
      if (!b || w === b.w || !f.rep && t.fields[fieldAt(t, b.f)].t === "yesno") { return; }
      fkeep();
      b.w = w;
      redoLayout((f.rep ? "The column " : "The box of ") + b.f + " is " + ((f.rep ? colNeeds(st, f, b, t) : boxNeeds(t, b)) > w ? "too small for its longest value." : "wide enough for its longest value."), key);
    }
    function deleteBox() {
      var f = lay(), b = f.box[fsel];
      if (!b) { return; }
      fkeep();
      if (f.rep) { dropCol(f, fsel); } else { f.box.splice(fsel, 1); }
      redoLayout(b.f + " is off the " + what(f) + ". The field is still in " + (tableOf(st, f.of) ? "the table " : "the query ") + f.of + ".");
    }
    function dragBox(v, k, items, across) {   // with a mouse or a pen. A finger scrolls the page, so a phone has the buttons
      v.addEventListener("pointerdown", function (e) {
        if (e.pointerType === "touch" || e.button) { return; }
        var x0 = e.clientX, y0 = e.clientY, to = k, on = false, list = items.children;
        function place(ev) {
          if (!on && Math.abs(ev.clientX - x0) + Math.abs(ev.clientY - y0) < 7) { return; }
          on = true;
          to = 0;
          Array.prototype.forEach.call(list, function (x, n) { var r = x.getBoundingClientRect(); x.classList.remove("is-before", "is-after"); if (n !== k && (across ? ev.clientX > (r.left + r.right) / 2 : ev.clientY > (r.top + r.bottom) / 2)) { to++; } });
          list[k].classList.add("is-drag");
          if (to !== k) { list[to].classList.add(to < k ? "is-before" : "is-after"); }
        }
        function end(ev) {
          DOC.removeEventListener("pointermove", place);
          DOC.removeEventListener("pointerup", end);
          DOC.removeEventListener("pointercancel", end);
          if (!on || !lay()) { return; }
          Array.prototype.forEach.call(list, function (x) { x.classList.remove("is-before", "is-after", "is-drag"); });
          pickBox(k);
          if (ev.type === "pointerup") { moveBox(to); }
        }
        DOC.addEventListener("pointermove", place);
        DOC.addEventListener("pointerup", end);
        DOC.addEventListener("pointercancel", end);
      });
    }
    function dragSize(h, k, box, col) {   // the right edge of a box, or of a column of a report (col: its col element)
      h.addEventListener("pointerdown", function (e) {
        if (e.button) { return; }
        var b = lay().box[k], x0 = e.clientX, w0 = box.offsetWidth, ch = (w0 - 20) / Math.max(1, b.w), w = b.w;
        if (box.classList.contains("acc-litem")) { ch = (w0 - 20) / Math.max(b.w, b.l.length); }
        if (col) { ch = w0 / (b.w + 2); }
        e.preventDefault();
        function pull(ev) { w = Math.max(4, Math.min(40, b.w + (ev.clientX - x0) / ch)); if (col) { col.parentNode.parentNode.style.width = repWide(lay()) - b.w + w + "ch"; col.style.width = w + 2 + "ch"; return; } box.style.width = "calc(" + w + "ch + 20px)"; }
        function end(ev) {
          DOC.removeEventListener("pointermove", pull);
          DOC.removeEventListener("pointerup", end);
          DOC.removeEventListener("pointercancel", end);
          if (!lay()) { return; }
          pickBox(k);
          if (ev.type === "pointerup" && Math.round(w) !== b.w) { sizeBox(w); } else { drawLayout(); }
        }
        DOC.addEventListener("pointermove", pull);
        DOC.addEventListener("pointerup", end);
        DOC.addEventListener("pointercancel", end);
      });
    }
    function undoForm() {
      var f = fob() || rob();
      if (!fsteps.length) { say("There is nothing to undo."); return false; }
      putBack(f, fsteps.pop());
      draw();
      tell();
      if (f.rep) { btn.undo.focus({ preventScroll: true }); }
      say("The last change to the " + what(f) + " is undone.");
      return true;
    }
    function flipForm() {   // Home > View
      var f = fob();
      if (!f || !commit(true)) { back(); return; }
      f.view = f.view === "layout" ? "form" : "layout";
      last = null;
      fsel = -1;
      draw();
      tell();
      if (lay()) { say("This is Layout View. Change the title, the labels and the boxes."); btn.layout.focus({ preventScroll: true }); }
      else { if (!(COARSE && small)) { toCell(0); } say("This is Form View. Read and type your records here."); }
    }
    function newFormShown(words) { fsteps = []; fsel = -1; last = null; picked = ""; if (small) { setPane(false); } draw(); tell(); say(words); if (X1 && rob()) { var l1 = X1.needs(ui, st.act); if (l1.some(function (p) { return st.pv[p] === undefined; })) { X1.askAll(ui, l1, function () { draw(); tell(); }); } } }
    function makeForm() {   // the Form tool: the table that is selected in the Navigation Pane, or the one that is open
      if (!commit(true)) { back(); return; }
      var t = tableOf(st, picked) || tableOf(st, st.act);
      if (!t || t.unsaved) { say("Click a table in the Navigation Pane first. Then click Form.", true); return; }
      newForm(st, t.name);
      newFormShown("A form with all the fields of " + t.name + " is open in Layout View. It is not saved yet.");
      toTab();
    }
    function askBox() {   // Add Existing Fields
      var f = lay(), t = f.rep ? srcOf(st, f) : tableOf(st, f.of), left = t.fields.filter(function (x) { return !f.box.some(function (b) { return same(b.f, x.n); }); });
      function no() { shut(); (f.rep ? btn.addcol : btn.addbox).focus({ preventScroll: true }); say("Nothing has changed."); }
      ask("Add Existing Fields", left.length ? left.map(function (x) { return menuLine("", x.n, function () { shut(); fkeep(); f.box.push(f.rep ? newCell(x) : newBox(x)); fsel = f.box.length - 1; redoLayout(x.n + " is on the " + what(f) + " now, at the end."); }); }) : [elx("p", "acc-ask", "All the fields of " + t.name + " are on the " + what(f) + " already.")],
        [button("quiz-button pdf-secondary acc-cancel", "Close", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } });
      dialog.querySelector("button").focus({ preventScroll: true });
    }
    function objectProblem(n, kind) { return badName(n).replace("table", kind || "form") || (nameTaken(st, n) || otherOf(n) ? "There is already an object with this name. Type a different one." : ""); }
    function saveForm(f, then) {
      function done(name) { keepForm(st, f, name); draw(); tell(); if (tab()) { toCell(0); } else { toTab(); } say("The " + what(f) + " " + f.name + " is saved. You find it in the Navigation Pane."); if (then) { then(); } }
      if (!fdirty(f)) { say("The " + what(f) + " " + f.name + " is saved already."); if (then) { then(); } return; }
      if (!f.unsaved) { done(); return; }
      var x = textField(f.rep ? "Report name" : "Form name", f.name), msg = message();
      function no() { shut(); say("The " + what(f) + " is not saved."); toTab(); }
      function yes() { var n = tidy(x[1].value), bad = same(n, f.name) ? "" : objectProblem(n, what(f)); if (bad) { msg.textContent = bad; x[1].focus(); return; } shut(); done(n); }
      ask("Save As", [x[0], msg], [button("quiz-button acc-ok", "OK", yes), button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target === x[1]) { e.preventDefault(); yes(); } });
      x[1].focus({ preventScroll: true });
      x[1].select();
    }
    function closeForm(f) {
      function gone() { var n = f.name; dropForm(st, f); fsteps = []; fsel = -1; draw(); tell(); say(n + " is closed."); sideHead.focus({ preventScroll: true }); }
      if (!fdirty(f)) { gone(); return; }
      if (st.act !== f.name) { st.act = f.name; draw(); }
      ask("Save changes?", [elx("p", "acc-ask", "Do you want to save changes to the design of the " + what(f) + " " + f.name + "?")], [button("quiz-button acc-yes", "Yes", function () { shut(); saveForm(f, gone); }), button("quiz-button pdf-secondary acc-no", "No", function () { shut(); gone(); }),
        button("quiz-button pdf-secondary acc-cancel", "Cancel", function () { shut(); say(f.name + " is still open."); toTab(); })], function (e) { if (e.key === "Escape") { e.preventDefault(); dialog.querySelector(".acc-cancel").click(); } });
      dialog.querySelector(".acc-yes").focus({ preventScroll: true });
    }
    // The first page of the Form Wizard and the Report Wizard. names: [[name, words]]. on: the chosen fields, in their order. put(of, on) is called after each change
    function fieldPicker(names, of, on, put) {
      var l = elx("label", "wd-field"), c = choice(names, of, "Tables/Queries"), two1 = elx("div", "acc-pickers"), mark = "";
      l.appendChild(elx("span", null, "Tables/Queries"));
      l.appendChild(c);
      c.addEventListener("change", function () { of = c.value; on = []; mark = ""; lists(); });
      function all() { return srcOf(st, { of: of }).fields.map(function (f) { return f.n; }); }
      function list(title, words, chosen) {
        var d = elx("div", "acc-picker"), ul = elx("ul");
        d.appendChild(elx("p", "acc-qname", title));
        words.forEach(function (n) {
          var li = elx("li"), b = elx("button", "acc-qfield", n), touch = false;
          b.type = "button";
          b.setAttribute("aria-label", (chosen ? "Take out " : "Choose ") + n);
          b.title = "Double-click to move it";
          b.classList.toggle("is-picked", n === mark);
          b.addEventListener("pointerdown", function (e) { touch = e.pointerType === "touch" || e.pointerType === "pen"; });
          b.addEventListener("click", function (e) {   // one click selects, two clicks move. A tap, or Enter, moves
            if (touch || e.detail === 0 || e.detail === 2) { flip(n); return; }
            mark = n;
            Array.prototype.forEach.call(two1.querySelectorAll(".acc-qfield"), function (x) { x.classList.toggle("is-picked", x === b); });
            arrows();
          });
          li.appendChild(b);
          ul.appendChild(li);
        });
        d.appendChild(ul);
        return d;
      }
      function flip(n) { var i = on.indexOf(n), b; if (i < 0) { on.push(n); } else { on.splice(i, 1); } mark = ""; lists(); b = two1.querySelector(".acc-qfield"); if (b) { b.focus({ preventScroll: true }); } }
      var mid = elx("div", "acc-pickbtns"), bs = [[">", "Choose this field", function () { flip(mark); }], [">>", "Choose all the fields", function () { on = on.concat(all().filter(function (n) { return on.indexOf(n) < 0; })); mark = ""; lists(); }], ["<", "Take this field out", function () { flip(mark); }], ["<<", "Take all the fields out", function () { on = []; mark = ""; lists(); }]]
        .map(function (x) { var b = button("quiz-button pdf-secondary acc-pb", x[0], x[2]); b.setAttribute("aria-label", x[1]); b.title = x[1]; mid.appendChild(b); return b; });
      function arrows() { var has1 = on.indexOf(mark) >= 0; bs[0].disabled = !mark || has1; bs[2].disabled = !mark || !has1; bs[1].disabled = on.length === all().length; bs[3].disabled = !on.length; }
      function lists() { put(of, on); two1.textContent = ""; two1.appendChild(list("Available Fields", all().filter(function (n) { return on.indexOf(n) < 0; }), false)); two1.appendChild(mid); two1.appendChild(list("Selected Fields", on, true)); arrows(); }
      lists();
      return { parts: [l, two1], focus: function () { (two1.querySelector(".acc-qfield") || c).focus({ preventScroll: true }); } };
    }
    function formWizard() {   // three pages: the fields, the layout, the title
      if (!commit(true)) { back(); return; }
      var names = st.tabs.filter(function (t) { return !t.unsaved; }).map(function (t) { return t.name; }), of = (tableOf(st, picked) || tableOf(st, st.act) || (fob() ? tableOf(st, fob().of) : null) || st.tabs[0]).name, on = [], way = "columnar";   // on: the chosen fields, in their order on the form
      function no() { shut(); say("No form was made."); btn.wizard.focus({ preventScroll: true }); }
      function keys(next) { return function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target.tagName === "INPUT") { e.preventDefault(); next(); } }; }
      function foot(back1, next, word) { return [button("quiz-button acc-next", word || "Next", next)].concat(back1 ? [button("quiz-button pdf-secondary acc-back", "Back", back1)] : [], [button("quiz-button pdf-secondary acc-cancel", "Cancel", no)]); }
      function one() {
        var msg = message(), p = fieldPicker(names.map(function (n) { return [n, "Table: " + n]; }), of, on, function (a, b) { of = a; on = b; msg.textContent = ""; });
        function next() { if (!on.length) { msg.textContent = "Choose at least one field."; return; } shut(); two(); }
        ask("Form Wizard", [elx("p", "acc-ask", "Which fields do you want on your form?")].concat(p.parts, msg), foot(null, next), keys(next));
        p.focus();
      }
      function two() {
        var a = option("radio", "acc-way", "Columnar", way === "columnar"), b = option("radio", "acc-way", "Tabular", way === "tabular");
        function take2() { way = b[1].checked ? "tabular" : "columnar"; shut(); }
        function next() { take2(); three(); }
        ask("Form Wizard", [elx("p", "acc-ask", "What layout would you like for your form?"), a[0], b[0], elx("p", "acc-propnote acc-wnote", "Access also has the layouts Datasheet and Justified.")], foot(function () { take2(); one(); }, next), keys(next));
        (b[1].checked ? b : a)[1].focus({ preventScroll: true });
      }
      function three() {
        var x = textField("What title do you want for your form?", of + " form"), msg = message();
        function next() {
          var n = tidy(x[1].value), bad = objectProblem(n);
          if (bad) { msg.textContent = bad; x[1].focus(); return; }
          shut();
          keepForm(st, newForm(st, of, { boxes: on, layout: way, title: n }), n);
          st.cur[of] = 0;
          newFormShown("The form " + n + " is saved, and it is open in Form View.");
          if (!(COARSE && small)) { toCell(0); }
        }
        ask("Form Wizard", [x[0], elx("p", "acc-propnote acc-wnote", "Access uses the title as the name of the form too."), msg], foot(function () { shut(); two(); }, next, "Finish"), keys(next));
        x[1].focus({ preventScroll: true });
        x[1].select();
      }
      one();
    }

    // --- Reports. Report View and Print Preview are for reading. Layout View has a text box for each heading, and the columns can be moved and resized
    var big = false;   // Print Preview: the page at its full size
    function drawReport() { if (rob().view === "design") { MORE.drawDesign(ui, rob()); return; } scroll.innerHTML = repHtml(st, rob(), rob().view); fitPages(); }
    function fitPages() {   // the pages get as wide as the window, or their full size with Zoom
      var p = scroll.querySelector(".acc-pages"), one = p && p.querySelector(".acc-page"), w = scroll.clientWidth - 28;
      if (!one || w < 60) { return; }
      p.style.fontSize = "16px";
      if (!big && one.offsetWidth > w) { p.style.fontSize = Math.max(4, Math.floor(160 * w / one.offsetWidth) / 10) + "px"; }
    }
    function reportMarks() {   // the ribbon changes with the view
      var r = rob(), v = r ? r.view : "";
      function hide(names, on) { names.forEach(function (x) { if (btn[x]) { btn[x].hidden = on; } }); }
      hide(["rview", "rlay", "preview", "group", "total", "addcol", "port", "land", "zoom", "pdf", "shutp", "rdes", "dlabel", "dtext"], true);
      if (!r) { return; }
      hide(["add", "del", "asc", "desc", "unsort", "filter", "pick", "toggle", "unfilter", "find", "design"], true);
      if (v === "preview") {   // Access shows only the tab Print Preview here
        hide(Object.keys(btn), true);
        hide(["port", "land", "zoom", "pdf", "shutp", "save", "export"], false);
        btn.port.setAttribute("aria-pressed", r.land ? "false" : "true");
        btn.land.setAttribute("aria-pressed", r.land ? "true" : "false");
      } else { hide(v === "layout" ? ["rview", "preview", "group", "total", "addcol", "rdes"] : v === "design" ? ["rview", "preview", "rlay"].concat(r.lab ? [] : ["dlabel", "dtext"]) : ["rlay", "preview", "pdf", "rdes"], false); }
      if (r.lab) { hide(["rlay", "group", "total", "addcol"], true); }
      btn.undo.disabled = v !== "layout" && v !== "design";
      formState();
    }
    function goReport(view) {
      var r = rob(), n;
      r.view = view;
      fsel = -1;
      draw();
      tell();
      n = view === "preview" ? scroll.querySelectorAll(".acc-page").length : 0;
      say(view === "design" ? "This is Design View. Click a section or an item to change it." : view === "layout" ? "This is Layout View. Change the title, the headings and the columns." : view === "report" ? "This is Report View. You can read the report here." : "This is Print Preview: " + n + (n === 1 ? " page." : " pages."));
      (view === "layout" || view === "design" ? btn.rview : view === "report" ? (rob().lab ? btn.rdes : btn.rlay) : btn.shutp).focus({ preventScroll: true });
    }
    function turnPage(land) {
      var r = rob(), n;
      if (r.land === land) { say("The page is " + (land ? "landscape" : "portrait") + " already."); return; }
      r.land = land;
      draw();
      tell();
      n = scroll.querySelectorAll(".acc-page").length;
      say("The page is " + (land ? "landscape" : "portrait") + " now. The report has " + n + (n === 1 ? " page." : " pages."));
      (land ? btn.land : btn.port).focus({ preventScroll: true });
    }
    function drawColumns() {   // Layout View of a report
      var r = lay(), heads, cols;
      scroll.innerHTML = repHtml(st, r, "layout");
      scroll.firstChild.classList.add("is-lay");
      heads = scroll.querySelectorAll("th.acc-rc");
      cols = scroll.querySelectorAll("col");
      scroll.querySelector(".acc-rtitle").replaceWith(typing("acc-ltitle", r.title, "Report title", function (v) { r.title = v; }));
      fsel = Math.min(fsel, r.box.length - 1);
      r.box.forEach(function (b, k) {
        var i = typing("acc-rhead", b.l, "Heading of " + b.f, function (v) { b.l = v; }), h = elx("span", "acc-lsize");
        i.addEventListener("focus", function () { pickBox(k); });
        i.addEventListener("keydown", function (e) { var d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (d && e.altKey) { e.preventDefault(); moveBox(k + d); } });
        h.setAttribute("aria-hidden", "true");
        heads[k].textContent = "";
        heads[k].appendChild(i);
        heads[k].appendChild(h);
        dragSize(h, k, heads[k], cols[k]);
        Array.prototype.forEach.call(scroll.querySelectorAll('td[data-c="' + k + '"]'), function (td) {
          td.addEventListener("click", function () { pickBox(k); say("The column " + b.f + " is selected."); });
          if (r.lay !== "columnar") { dragBox(td, k, heads[0].parentNode, true); }
        });
        [].concat(heads[k], Array.prototype.slice.call(scroll.querySelectorAll('td[data-c="' + k + '"]'))).forEach(function (c) { c.addEventListener("contextmenu", function (e) { if (!COARSE) { e.preventDefault(); pickBox(k); columnMenu(); } }); });
      });
      drawPanel();
      layMarks();
    }
    function noChange(b) { return function () { shut(); say("Nothing has changed."); if (b && !b.hidden) { b.focus({ preventScroll: true }); } }; }
    function escTo(no, yes) { return function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (yes && e.key === "Enter" && e.target.tagName === "INPUT") { e.preventDefault(); yes(); } }; }
    function totalLines() {   // the totals that fit the selected column. A total that is there already goes away again
      var r = lay(), b = r.box[fsel], t = srcOf(st, r);
      if (r.m) { return (isNum(t.fields[fieldAt(t, b.f)]) ? ["Sum", "Average", "Count Records", "Max", "Min"] : ["Count Records"]).map(function (how) { return menuLine(ICON.total, "Total " + b.f + ": " + how, function () { shut(); fkeep(); MORE.addTotal(st, r, b.f, how); redoLayout(how + " is in the report footer, with no label. Open Design View to add one."); }); }); }
      return (isNum(t.fields[fieldAt(t, b.f)]) ? ["Sum"] : []).concat("Count Records").map(function (how) {
        var on = r.tot.some(function (x) { return same(x[0], b.f) && x[1] === how; });
        return menuLine(ICON.total, (on ? "Take away " : "") + "Total " + b.f + ": " + how, function () { shut(); fkeep(); flipTotal(r, b.f, how); redoLayout(on ? how + " is gone." : how + " is " + (r.grp ? "under each group and " : "") + "at the end of the report."); });
      });
    }
    function columnMenu() {   // right-click on a column
      var r = lay(), b = r.box[fsel], t = srcOf(st, r), f = t.fields[fieldAt(t, b.f)], no = noChange(null), on = same(r.grp, b.f);
      ask(b.f, [menuLine(ICON.group, on ? "Take away the group" : "Group On " + b.f, function () { shut(); fkeep(); if (on) { r.grp = ""; } else { putGroup(r, b.f); fsel = 0; } redoLayout(on ? "There are no groups now." : "The records are in groups by " + b.f + "."); })]
        .concat(on ? [] : sortWords(f).map(function (w, i) { return menuLine(i ? ICON.desc : ICON.asc, "Sort " + w, function () { shut(); fkeep(); putSort(r, [[b.f, i ? -1 : 1]]); redoLayout("Sorted by " + b.f + ": " + w + "."); }); }), totalLines(),
          [menuLine(ICON.delcol, "Delete Column", function () { shut(); deleteBox(); })]), [button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], escTo(no));
      dialog.querySelector("button").focus({ preventScroll: true });
    }
    function askTotal() {
      var r = lay(), no = noChange(btn.total);
      if (!r.box[fsel]) { say("Click a column first. Then click Totals.", true); return; }
      ask("Totals", totalLines().concat(r.m ? [] : elx("p", "acc-propnote acc-wnote", "Access also has Average, Max and Min.")), [button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], escTo(no));
      dialog.querySelector("button").focus({ preventScroll: true });
    }
    function sortRow(t, words, now, none) {   // a list of the fields, and a list with the two orders -> [line, function that gives [field, 1 or -1]]
      var l = elx("div", "acc-sortrow"), a = choice([["", none]].concat(t.fields.map(function (f) { return [f.n, f.n]; })), now ? now[0] : "", words), d = elx("select");
      function ways() { var v = d.value; d.textContent = ""; (a.value ? sortWords(t.fields[fieldAt(t, a.value)]) : ["", ""]).forEach(function (w, i) { var op = elx("option", null, w); op.value = i ? "-1" : "1"; d.appendChild(op); }); d.value = v || "1"; d.disabled = !a.value; }
      d.setAttribute("aria-label", words + ", order");
      l.appendChild(elx("span", null, words));
      l.appendChild(a);
      l.appendChild(d);
      ways();
      d.value = now && now[1] < 0 ? "-1" : "1";
      a.addEventListener("change", ways);
      return [l, function () { return [a.value, +d.value]; }];
    }
    function groupRow(t, now) { var l = elx("div", "acc-sortrow"), a = choice([["", "(no groups)"]].concat(t.fields.map(function (f) { return [f.n, f.n]; })), now, "Group on"); l.appendChild(elx("span", null, "Group on")); l.appendChild(a); return [l, a]; }
    function askGroup() {
      var r = lay(), t = srcOf(st, r), no = noChange(btn.group), g = groupRow(t, r.grp), a = sortRow(t, "Sort by", r.sort[0], "(no sort)"), b = sortRow(t, "Then by", r.sort[1], "(no sort)");
      function yes() {
        var f = g[1].value, i;
        shut();
        fkeep();
        [f, a[1]()[0], b[1]()[0]].forEach(function (n) { if (n && !r.box.some(function (x) { return same(x.f, n); })) { r.box.push(newCell(t.fields[fieldAt(t, n)])); } });   // a field that was not on the report yet
        if (f && !same(f, r.grp)) { putGroup(r, f); } else if (!f) { r.grp = ""; }
        putSort(r, [a[1](), b[1]()]);
        i = r.sort.map(function (x) { return x[0]; }).join(" and then ");
        fsel = -1;
        redoLayout((r.grp ? "The records are in groups by " + r.grp : "There are no groups") + (i ? ", sorted by " + i + "." : ", and they are not sorted."));
      }
      ask("Group, Sort, and Total", [g[0], a[0], b[0]], [button("quiz-button acc-ok", "OK", yes), button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], escTo(no));
      g[1].focus({ preventScroll: true });
    }
    function askPdf() {   // nothing is written to the learner's computer
      var r = rob(), x = textField("File name", r.name, ".pdf"), msg = message(), no = noChange(btn.pdf);
      function yes() {
        var n = tidy(x[1].value).replace(/\.pdf$/i, ""), bad = badName(n, true);
        if (bad) { msg.textContent = bad; x[1].focus(); return; }
        shut();
        publish(st, r, n);
        r.view = "preview";
        draw();
        tell();
        say(n + ".pdf is ready. It looks like these pages. (This page makes no real file. Access does.)");
        btn.pdf.focus({ preventScroll: true });
      }
      ask("Publish as PDF or XPS", [x[0], elx("p", "acc-propnote acc-wnote", "Save as type: PDF"), msg], [button("quiz-button acc-ok", "Publish", yes), button("quiz-button pdf-secondary acc-cancel", "Cancel", no)], escTo(no, yes));
      x[1].focus({ preventScroll: true });
      x[1].select();
    }
    function sources() { return st.tabs.filter(function (t) { return !t.unsaved; }).map(function (t) { return [t.name, "Table: " + t.name]; }).concat(st.qs.filter(function (q) { return !q.unsaved && (!q.k || q.k === "crosstab") && !runQuery(st, q).bad; }).map(function (q) { return [q.name, "Query: " + q.name]; })); }
    function source() { var names = sources().map(function (x) { return x[0]; }); return [picked, st.act].filter(function (n) { return names.indexOf(n) >= 0; })[0] || ""; }   // the table or query that is selected in the Navigation Pane, or open
    function makeReport() {   // the Report tool
      if (!commit(true)) { back(); return; }
      var of = source();
      if (!of) { say("Click a table or a query in the Navigation Pane first. Then click Report.", true); return; }
      newReport(st, of);
      newFormShown("A report with all the fields of " + of + " is open in Layout View. It is not saved yet.");
      toTab();
    }
    function reportWizard() {   // five pages: the fields, the groups, the order, the paper, the title
      if (!commit(true)) { back(); return; }
      var names = sources(), of = source() || rob() && rob().of || names[0][0], on = [], grp = "", sort = [], land = false, way = "tabular";
      function src() { return srcOf(st, { of: of }); }
      function chosen() { var t = src(); return { fields: on.map(function (n) { return t.fields[fieldAt(t, n)]; }) }; }   // only the fields that are on the report
      function no() { shut(); say("No report was made."); btn.rwizard.focus({ preventScroll: true }); }
      function page(words, parts, before, next, last) {
        ask("Report Wizard", (words ? [elx("p", "acc-ask", words)] : []).concat(parts), [button("quiz-button acc-next", last || "Next", next)].concat(before ? [button("quiz-button pdf-secondary acc-back", "Back", before)] : [], button("quiz-button pdf-secondary acc-cancel", "Cancel", no)), escTo(no, next));
      }
      function one() {
        var msg = message(), p = fieldPicker(names, of, on, function (a, b) { if (a !== of) { grp = ""; sort = []; } of = a; on = b; msg.textContent = ""; });
        page("Which fields do you want on your report?", p.parts.concat(msg), null, function () { if (!on.length) { msg.textContent = "Choose at least one field."; return; } shut(); two(); });
        p.focus();
      }
      function two() {
        var g = groupRow(chosen(), on.indexOf(grp) >= 0 ? grp : "");
        function take() { grp = g[1].value; shut(); }
        page("Do you want to add any grouping levels?", [g[0], elx("p", "acc-propnote acc-wnote", "Leave this as it is when you want one long list.")], function () { take(); one(); }, function () { take(); three(); });
        g[1].focus({ preventScroll: true });
      }
      function three() {
        var c = chosen(), a, b;
        c.fields = c.fields.filter(function (f) { return f.n !== grp; });
        sort = sort.filter(function (x) { return fieldAt(c, x[0]) >= 0; });
        a = sortRow(c, "Sort by", sort[0], "(no sort)"); b = sortRow(c, "Then by", sort[1], "(no sort)");
        function take() { sort = [a[1](), b[1]()].filter(function (x) { return x[0]; }); shut(); }
        page("What sort order do you want for your records?", [a[0], b[0]], function () { take(); two(); }, function () { take(); four(); });
        a[0].querySelector("select").focus({ preventScroll: true });
      }
      function four() {
        var a = option("radio", "acc-way", "Portrait", !land), b = option("radio", "acc-way", "Landscape", land);
        var c1 = option("radio", "acc-lay2", "Columnar", way === "columnar"), c2 = option("radio", "acc-lay2", "Tabular", way === "tabular"), more = st0.reportMore && !grp;   // Access asks for the layout here when there are no groups
        function take() { land = b[1].checked; way = more && c1[1].checked ? "columnar" : "tabular"; shut(); }
        page("How would you like to lay out your report?", (more ? [elx("p", "acc-qname", "Layout"), c1[0], c2[0], elx("p", "acc-qname", "Orientation")] : []).concat([a[0], b[0], elx("p", "acc-propnote acc-wnote", more ? "Access also has the layout Justified." : "Access also has a few layouts to choose from here. The first one is fine.")]), function () { take(); three(); }, function () { take(); five(); });
        (land ? b : a)[1].focus({ preventScroll: true });
      }
      function five() {
        var x = textField("What title do you want for your report?", of), msg = message();
        page("", [x[0], elx("p", "acc-propnote acc-wnote", "Access uses the title as the name of the report too."), msg], function () { shut(); four(); }, function () {
          var n = tidy(x[1].value), bad = objectProblem(n, "report");
          if (bad) { msg.textContent = bad; x[1].focus(); return; }
          shut();
          keepForm(st, newReport(st, of, { columns: on, group: grp, sort: sort.map(function (y) { return [y[0], y[1] < 0 ? "desc" : ""]; }), landscape: land, title: n, layout: way }), n);
          newFormShown("The report " + n + " is saved, and it is open in Print Preview.");
          btn.shutp.focus({ preventScroll: true });
        }, "Finish");
        x[1].focus({ preventScroll: true });
        x[1].select();
      }
      one();
    }

    // --- The Lookup Wizard: three pages, as in Access
    function lookupWizard(f, i) {
      var vals = (f.li || []).join("\n"), only = f.li ? f.lo : false;
      function no() { shut(); toDesignCell(i, "t"); say("No list was made."); }
      function keys(next) { return function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target.type !== "textarea" && e.target.tagName !== "BUTTON") { e.preventDefault(); next(); } }; }
      function foot(back, next, word) { return [button("quiz-button acc-next", word || "Next", next)].concat(back ? [button("quiz-button pdf-secondary acc-back", "Back", back)] : [], [button("quiz-button pdf-secondary acc-cancel", "Cancel", no)]); }
      function one() {
        var a = option("radio", "acc-how", "Get the values from another table or query", false), b = option("radio", "acc-how", "I will type in the values that I want", true), msg = message();
        function next() { if (b[1].checked) { shut(); two(); } else { msg.textContent = "There is no other table for this here. Choose the second way."; } }
        ask("Lookup Wizard", [elx("p", "acc-ask", "How do you want to get the values for the list?"), a[0], b[0], msg], foot(null, next), keys(next));
        b[1].focus({ preventScroll: true });
      }
      function two() {
        var l = elx("label", "wd-field"), box = elx("textarea", "acc-values"), msg = message();
        box.rows = 5; box.value = vals; box.spellcheck = false;
        l.appendChild(elx("span", null, "Type each value on a new line"));
        l.appendChild(box);
        function list() { return box.value.split("\n").map(tidy).filter(Boolean); }
        function next() { vals = box.value; if (!list().length) { msg.textContent = "Type at least one value."; box.focus(); return; } shut(); three(list()); }
        ask("Lookup Wizard", [l, msg], foot(function () { vals = box.value; shut(); one(); }, next), keys(next));
        box.focus({ preventScroll: true });
      }
      function three(list) {
        var a = option("checkbox", "", "Limit to List", only);
        function done() {
          only = a[1].checked;
          shut();
          snap();
          if (f.t !== "text") { retype(f, "text"); }
          f.li = list.filter(function (x, k) { return list.map(function (y) { return y.toLowerCase(); }).indexOf(x.toLowerCase()) === k; });
          f.lo = only;
          drawDesign([i, "t"]);
          tell();
          say(f.n + " has a drop-down list now. Save the table to use it.");
        }
        ask("Lookup Wizard", [elx("p", "acc-ask", "The list of " + f.n + ": " + list.join(", ") + "."), elx("p", "acc-ask", "Do you want to limit entries to the choices?"), a[0]], foot(function () { only = a[1].checked; shut(); two(); }, done, "Finish"), keys(done));
        a[1].focus({ preventScroll: true });
      }
      one();
    }
    function message() { var m = elx("p", "wd-savebox-msg"); m.setAttribute("role", "alert"); return m; }
    function option(type, group, label, on) { var l = elx("label", "acc-option"), i = elx("input"); i.type = type; if (group) { i.name = group + (mount.id || ""); } i.checked = on; l.appendChild(i); l.appendChild(elx("span", null, label)); return [l, i]; }

    // --- Import a text file: where it goes, how it is read, and what happened
    function askImport() {
      if (!commit(true)) { back(); return; }
      var more = base.importMore && window.AccessMore;
      var o = { file: base.import[0], to: st.tabs[0] && !st.tabs[0].added ? st.tabs[0].name : "", head: false, sep: ",", key: true, order: more ? "MDY" : "" }, f = field(), into = false;
      function no() { shut(); toCell(f); say("Nothing was imported."); }
      function keys(next) { return function (e) { if (e.key === "Escape") { e.preventDefault(); no(); } else if (e.key === "Enter" && e.target.tagName !== "BUTTON") { e.preventDefault(); next(); } }; }
      function foot(back, next, word) { return [button("quiz-button acc-next", word || "Next", next)].concat(back ? [button("quiz-button pdf-secondary acc-back", "Back", back)] : [], [button("quiz-button pdf-secondary acc-cancel", "Cancel", no)]); }
      function picker(label, list, value) { var l = elx("label", "wd-field"), c = choice(list, value, label); l.appendChild(elx("span", null, label)); l.appendChild(c); return [l, c]; }
      function one() {
        var file = picker("File name", base.import.map(function (x) { return [x.name, x.name]; }), o.file.name), a = option("radio", "acc-into", "Import the source data into a new table", !into), b = option("radio", "acc-into", "Append a copy of the records to the table:", into), t = picker("Table", st.tabs.map(function (x) { return [x.name, x.name]; }), o.to || st.tabs[0] && st.tabs[0].name);
        t[1].addEventListener("change", function () { b[1].checked = true; });
        function next() { o.file = base.import.filter(function (x) { return x.name === file[1].value; })[0]; into = b[1].checked; o.to = t[1].value; shut(); two(); }
        ask("Get External Data - Text File", st.tabs.length ? [file[0], a[0], b[0], t[0]] : [file[0], a[0]], foot(null, next, "OK"), keys(next));
        file[1].focus({ preventScroll: true });
      }
      function two() {
        var sep = picker("Delimiter (the sign between the values)", [[",", "Comma"], [";", "Semicolon"], ["\t", "Tab"]], o.sep), head = option("checkbox", "", "First Row Contains Field Names", o.head), look = elx("div", "acc-staticbox acc-preview"), msg = message();
        function show() {
          var lines = splitCsv(o.file.text, sep[1].value), tb = elx("table", "acc-static"), hd = elx("thead"), bd = elx("tbody"), tr = elx("tr"), top = head[1].checked ? lines.shift() : lines[0].map(function (x, i) { return "Field" + (i + 1); });
          top.forEach(function (x) { var th = elx("th", "", x); th.scope = "col"; tr.appendChild(th); });
          hd.appendChild(tr);
          lines.slice(0, 5).forEach(function (l) { var r = elx("tr"); top.forEach(function (x, i) { r.appendChild(elx("td", "", l[i] || "")); }); bd.appendChild(r); });
          tb.appendChild(hd); tb.appendChild(bd);
          tb.setAttribute("aria-label", "The start of " + o.file.name);
          look.textContent = "";
          look.appendChild(tb);
        }
        function next() {
          o.sep = sep[1].value; o.head = head[1].checked;
          if (!into) { shut(); if (more) { fields(); } else { three(); } return; }
          var res = importFile(st, { file: o.file, sep: o.sep, head: o.head, to: o.to });
          if (res.bad) { msg.textContent = res.bad; return; }
          shut();
          done(res);
        }
        sep[1].addEventListener("change", show);
        head[1].addEventListener("change", function () { msg.textContent = ""; show(); });
        show();
        ask("Import Text Wizard", [sep[0], head[0], look, msg], foot(function () { o.sep = sep[1].value; o.head = head[1].checked; shut(); one(); }, next, into ? "Finish" : "Next"), keys(next));
        head[1].focus({ preventScroll: true });
      }
      function fields() {   // Access Intermediate: the Field Options page of js/access-igcse.js
        more.fieldPage(o, { elx: elx, button: button, picker: picker, option: option, textField: textField, message: message, ask: ask, shut: shut, keys: keys, foot: foot, splitCsv: splitCsv, importCols: importCols }, two, three);
      }
      function three() {
        var a = option("radio", "acc-key", "Let Access add primary key", !o.keyName && o.key), b = option("radio", "acc-key", "No primary key", !o.keyName && !o.key), x = textField("Import to Table", o.name || o.file.name.replace(/\.[^.]*$/, "")), msg = message();
        var own = more && option("radio", "acc-key", "Choose my own primary key", !!o.keyName), pick = more && picker("Primary key field", o.cols.filter(function (y) { return !y.skip; }).map(function (y) { return [y.name, y.name]; }), o.keyName || "");
        if (more) { pick[1].addEventListener("change", function () { own[1].checked = true; }); }
        function next() {
          var n = tidy(x[1].value), bad = badName(n) || (nameTaken(st, n) || otherOf(n) ? "There is already an object with this name." : ""), res;
          if (bad) { msg.textContent = bad; x[1].focus(); return; }
          o.name = n; o.key = a[1].checked; o.keyName = more && own[1].checked ? pick[1].value : "";
          res = importFile(st, { file: o.file, sep: o.sep, head: o.head, name: n, key: o.key, keyName: o.keyName, cols: o.cols, order: o.order });
          if (res.bad) { msg.textContent = res.bad; return; }
          shut();
          done(res);
        }
        ask("Import Text Wizard", [a[0]].concat(more ? [own[0], pick[0]] : [], [b[0], x[0], msg]), foot(function () { shut(); if (more) { fields(); } else { two(); } }, next, "Finish"), keys(next));
        x[1].focus({ preventScroll: true });
        x[1].select();
      }
      function done(res) {
        var ul = elx("ul", "acc-found"), word = res.added + (res.added === 1 ? " record" : " records") + " imported into " + res.t.name + ".";
        last = null;
        draw();
        tell();
        res.notes.slice(0, 6).forEach(function (x) { ul.appendChild(elx("li", "", x)); });
        ask("Import finished", [elx("p", "acc-ask", word)].concat(res.notes.length ? [elx("p", "acc-ask", "Problems in the file:"), ul] : [], res.errors ? [elx("p", "acc-ask", "Access made the table " + res.errors + ". Open it to see each problem.")] : []), [button("quiz-button acc-ok", "OK", function () { shut(); toCell(0); say(word); })], function (e) { if (e.key === "Escape") { e.preventDefault(); dialog.querySelector(".acc-ok").click(); } });
        dialog.querySelector(".acc-ok").focus({ preventScroll: true });
      }
      one();
    }
    props.addEventListener("keydown", function (e) { if (e.key === "Enter" && e.target.tagName === "INPUT") { e.preventDefault(); e.target.dispatchEvent(new Event("change", { bubbles: true })); } });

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
          var list = card.querySelectorAll("input,select,textarea,button"), i = Array.prototype.indexOf.call(list, DOC.activeElement);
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
      var kept = keptBy(st, t, row);
      if (kept) {   // referential integrity
        var fine = function () { shut(); toCell(f); say("Nothing was deleted."); };
        ask("This record cannot be deleted", [elx("p", "acc-ask", kept)], [button("quiz-button acc-ok", "OK", fine)], function (e) { if (e.key === "Escape") { e.preventDefault(); fine(); } });
        dialog.querySelector(".acc-ok").focus({ preventScroll: true });
        return;
      }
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
      if (relOn()) { say("Access saved each relationship when you clicked Create."); return; }
      if (rob() && fpanel.contains(DOC.activeElement)) { DOC.activeElement.blur(); }
      if (fob() || rob()) { if (commit(true)) { saveForm(fob() || rob()); } else { back(); } return; }
      if (queryOf(st, st.act)) { if (commit(true)) { saveQuery(queryOf(st, st.act)); } else { back(); } return; }
      if (des()) { propNow(); if (dirty(des()) || des().unsaved) { saveDesign(des()); } else { say("The design of " + des().name + " is saved already."); } return; }
      if (!commit(true)) { back(); return; }
      if (t && t.unsaved) { nameTable(t); return; }
      say(t ? "Everything in " + t.name + " is saved." : "There is nothing to save.");
    }
    function nameTable(t, closing, then) {   // then: what to do with the name, when the design still has to be saved
      var f = field(), x = textField("Table name", t.name), msg = elx("p", "wd-savebox-msg");
      msg.setAttribute("role", "alert");
      function no() { shut(); toCell(f); say("The table is not saved."); }
      function yes() {
        var n = tidy(x[1].value), bad = badName(n) || (st.tabs.some(function (y) { return y !== t && same(y.name, n); }) || queryOf(st, n) || otherOf(n) ? "There is already an object with this name." : "");
        if (bad) { msg.textContent = bad; x[1].focus(); return; }
        shut();
        if (then) { then(n); return; }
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
      if (!single()) { st.cur[tab().name] = Array.prototype.indexOf.call(tr.parentNode.children, tr); }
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
      var i = single() ? at() : Array.prototype.indexOf.call(c.closest("tbody").children, c.closest("tr"));
      unfound();
      if (i !== at() || !(t.name in st.cur)) { st.cur[t.name] = i; tell(); }
      if (+c.getAttribute("data-f") !== col) { setCol(+c.getAttribute("data-f")); }
      viewEl.textContent = t.fields[+c.getAttribute("data-f")].d || (fob() ? "Form View" : "Datasheet View");   // the description of the field, as in Access
      marks();
    });
    scroll.addEventListener("pointerdown", function () { moved = false; });
    scroll.addEventListener("click", function (e) {
      var c = e.target, td = c.closest ? c.closest("td") : null;
      if (c.type === "checkbox" && c.getAttribute("aria-readonly")) { e.preventDefault(); lockedSay(c); return; }
      if (td && td === c && td.querySelector("[data-f]")) { focusCell(td.querySelector("[data-f]")); return; }   // the space beside a tick box
      if (c.readOnly && c.hasAttribute("data-f")) { show(c); if (c.closest(".is-locked") && tab().lock !== true && tab().fields[+c.getAttribute("data-f")].t !== "auto") { lockedSay(c); } }
    });
    function lockedSay(c) { var t = tab(), f = +c.getAttribute("data-f"); say(t.fields[f].t === "auto" ? "Access fills in " + t.fields[f].n + " for you. You cannot type here." : t.src && t.src.tabs ? "On this page, you change records in the tables, not in this result." : "This part is locked in this task.", true); }
    scroll.addEventListener("input", function (e) {
      var c = e.target;
      if (!c.hasAttribute("data-f") || c.type === "checkbox") { return; }
      moved = false;
      begin(c);
      if (c === hold) { free(); say(""); }
    });
    scroll.addEventListener("change", function (e) { var c = e.target; if (c.type === "checkbox" && tab()) { begin(c); leave(c); marks(); say(c.checked ? "Ticked: yes." : "Not ticked: no."); } });
    scroll.addEventListener("keydown", function (e) {
      var c = e.target, k = e.key, t = tab(), ctrl = e.ctrlKey || e.metaKey;
      if (!t || e.isComposing) { return; }
      if (c.classList.contains("acc-pick")) {
        if (k === "Delete" || k === "Backspace") { e.preventDefault(); askDelete(); }
        else if (k === "ArrowDown" || k === "ArrowUp") { var tr = c.closest("tr")[k === "ArrowDown" ? "nextSibling" : "previousSibling"]; e.preventDefault(); if (tr) { choose(tr); } }
        else if (k === "Tab" && !e.shiftKey) { e.preventDefault(); focusCell(cellIn(c.closest("tr"), order(t)[0]), true); }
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
      if (single() && !e.altKey && /^(Arrow(Up|Down)|Page(Up|Down)|Home|End)$/.test(k) && (ctrl || !/^(Home|End)$/.test(k))) {   // one record on the screen: up and down go to the next box, Page Up and Page Down to the next record
        var od = order(t), nx = od[od.indexOf(f) + (k === "ArrowUp" ? -1 : 1)];
        e.preventDefault();
        if (/^Arrow/.test(k) && !ctrl) { if (nx !== undefined) { focusCell(cellAt(i, nx), true); } } else { goTo(/^Page/.test(k) ? i + (k === "PageUp" ? -1 : 1) : k === "Home" || k === "ArrowUp" ? 0 : t.rows.length - 1, true); }
        return;
      }
      if (ctrl && (k === "ArrowUp" || k === "ArrowDown")) { to = [k === "ArrowUp" ? 0 : t.rows.length - 1, f]; }
      else if (ctrl && (k === "Home" || k === "End")) { to = k === "Home" ? [0, 0] : [t.rows.length - 1, t.fields.length - 1]; }
      else if (ctrl && k === ";" && !locked(t, f) && text) { e.preventDefault(); begin(c); var d = new Date(); c.value = showValue("date", d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2)); return; }
      else if (ctrl || e.altKey) { return; }
      else if (k === "ArrowUp" || k === "ArrowDown") { to = [i + (k === "ArrowUp" ? -1 : 1), f]; }
      else if (k === "PageUp" || k === "PageDown") { to = [Math.max(0, Math.min(t.rows.length - 1, i + (k === "PageUp" ? -8 : 8))), f]; }
      else if (keys && !e.shiftKey && (k === "ArrowLeft" || k === "ArrowRight")) { e.preventDefault(); if (f + (k === "ArrowLeft" ? -1 : 1) >= 0 || i > 0) { step(c, k === "ArrowLeft" ? -1 : 1); } return; }
      else if (keys && !e.shiftKey && (k === "Home" || k === "End")) { to = [i, order(t)[k === "Home" ? 0 : order(t).length - 1]]; }
      else { if (c.readOnly && k.length === 1) { lockedSay(c); } return; }
      e.preventDefault();
      if (to[0] >= 0 && to[0] < scroll.querySelectorAll("tbody tr").length) { focusCell(cellAt(to[0], to[1]), true); }
    });
    app.addEventListener("keydown", function (e) {   // the keys that work anywhere in the window
      var k = e.key, ctrl = e.ctrlKey || e.metaKey;
      if (k === "F6" && des()) { e.preventDefault(); var pp = props.querySelector("[data-p]"); if (scroll.contains(DOC.activeElement) && pp) { pp.focus(); } else if (props.contains(DOC.activeElement)) { toDesignCell(row, "n"); } else { sideHead.focus(); } return; }
      if (k === "F6" && relOn()) { e.preventDefault(); var rb = scroll.querySelector("button"); if (scroll.contains(DOC.activeElement) || !rb) { sideHead.focus(); } else { rb.focus(); } return; }
      if (k === "F6" && lay()) { e.preventDefault(); if (scroll.contains(DOC.activeElement)) { sideHead.focus(); } else { scroll.querySelector("input,button").focus(); } return; }
      if (k === "F6" && qd()) { e.preventDefault(); if (scroll.contains(DOC.activeElement) || qtop.contains(DOC.activeElement)) { sideHead.focus(); } else { toBox(0, "f"); } return; }
      if (k === "F6") { e.preventDefault(); if (scroll.contains(DOC.activeElement)) { if (commit(true)) { (rec.next.disabled ? rec.prev : rec.next).focus(); } else { back(); } } else if (recBar.contains(DOC.activeElement)) { sideHead.focus(); } else { toCell(0); } return; }
      if (k === "F11") { e.preventDefault(); togglePane(); return; }
      if (!ctrl || e.altKey) { return; }
      if (k === "s" || k === "S") { e.preventDefault(); e.stopPropagation(); doSave(); }
      else if ((k === "z" || k === "Z") && !e.shiftKey && e.target !== recBox) { e.preventDefault(); undo(true); }
      else if ((k === "f" || k === "F") && base.find && tab()) { e.preventDefault(); openFind(); }
      else if ((k === "+" || k === "=") && tab() && canAdd(tab())) { e.preventDefault(); toNew(); }
      else if (k === "-" && tab() && has("delete")) { e.preventDefault(); askDelete(); }
    });
    COARSE = !!(window.matchMedia && window.matchMedia("(pointer: coarse)").matches);
    function resize() {
      var s = app.clientWidth < 600;
      if (st && rob()) { fitPages(); }
      if (st && lines && lines[0].isConnected && lines[0].clientWidth) { drawLines(lines[0], lines[1]); }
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
      steps = [];
      row = col = qcol = 0;
      qsteps = []; fsteps = []; fsel = -1;
      findBox.hidden = true;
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
      apply: function (solution) { st = parseSolution(solution, base); last = null; steps = []; row = col = qcol = 0; qsteps = []; fsteps = []; fsel = -1; findBox.hidden = true; shut(); draw(); if (small) { setPane(!st.act); } },
      focus: function () { toCell(0); }
    };
  }

  // A query, form or report to look at. generate.py has the same table for questions and solutions (acc_static)
  function viewHtml(st, kind, x) {
    var t = tableOf(st, x.of), names = x.fields || t.fields.map(function (f) { return f.n; }), at = names.map(function (n) { return fieldAt(t, n); });
    var rows = allRows(t).filter(function (r) { return fits(t, r.v, x.where); });
    function val(r, f) { return escHtml(shown(t.fields[f], r.v[f])); }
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
    var pg = (other(task.base) ? other(task.base).build : buildBase)(mount, {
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

    if (box) { box.xlMark = function () { pg.finish(); return runChecks(task.checks || [], pg.state(), task.base); }; }   // a practice exam marks every task at the end
    function mark() {
      var typing = kit.keyboardOpen ? kit.keyboardOpen() : false;
      if (!pg.finish()) { pg.back(); return; }   // a value that the field cannot hold: the message under the window says what to do
      typing = (kit.closeKeyboard ? kit.closeKeyboard() : false) || typing;
      if (box && box.examSaved && box.examSaved(result)) { pg.say("Submitted."); return; }   // a practice exam is on (Access Expert, js/excel-exam.js): no marks yet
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
      var go = function () { if (passed && kit.resultThenContinue) { kit.resultThenContinue(result); } else if (kit.reveal) { kit.reveal(result, false); } };   // a pass shows the result, then glides to Continue (the page is too tall to show both)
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

  var KIT = { stamp: stamp, elx: elx, button: button, icon: icon, escHtml: escHtml, same: same, readValue: readValue, parseCriteria: parseCriteria, readQuery: readQuery, asTable: srcTab, keyNames: keyNames, isKey: isKey, newTable: newTable, newRecord: newRecord, closeIn: closeIn, keyProblem: keyProblem, relProblem: relProblem, missing: missing, valueProblem: valueProblem, keptBy: keptBy, read: read, menuOf: menuOf, nameTaken: nameTaken };
  if (DESIGN) { DESIGN.link(KIT); }
  if (LAB) { LAB.link(KIT); }
  if (MORE) { MORE.link({ same: same, fieldAt: fieldAt, allRows: allRows, makeField: makeField, tableOf: tableOf, queryOf: queryOf, joined: joined, runQuery: runQuery, showValue: showValue, shown: shown, isNum: isNum, srcOf: srcOf, repLines: repLines, repWide: repWide, repAcross: repAcross, compare: compare,
    draftOf: draftOf, repOf: repOf, formOf: formOf, keepForm: keepForm, openIn: openIn, newReport: newReport, escHtml: escHtml, PAPER: PAPER, LINES: LINES, TYPES: TYPES }, KIT); }

  function initExamples() {
    DOC.querySelectorAll("[data-acc-base]").forEach(function (holder, k) {
      var base;
      try { base = JSON.parse(holder.getAttribute("data-acc-base")); } catch (e) { return; }
      holder.textContent = "";
      var pg = (other(base) ? other(base).build : buildBase)(holder, { base: base, noHelp: k > 0 });
      var rb = button("quiz-button pdf-secondary", "Reset", function () { pg.setEdits(""); pg.say("The database is back as it was."); });
      rb.title = "Put the database back as it was";
      pg.tools.appendChild(rb);
      holder.classList.add("is-live");
    });
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initExamples); } else { initExamples(); }
  }

  // The certificate on the last lesson ("certificate": true in the section file): type a name, then print only the certificate.
  // Same markup and print rules as the Logo and HTML courses (generate.py pc_certificate, css .lc-cert and body.lc-print-cert).
  function initCertificate() {
    var box = DOC.querySelector("[data-lc-cert-box]");
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]");
    var name = box.querySelector("[data-lc-cert-name]");
    var print = box.querySelector("[data-lc-cert-print]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    function cleanUp() {
      DOC.body.classList.remove("lc-print-cert");
      var old = DOC.querySelector(".lc-print-copy");
      if (old) { old.parentNode.removeChild(old); }
    }
    print.addEventListener("click", function () {
      var copy = DOC.createElement("div");
      copy.className = "lc-print-copy";
      copy.appendChild(box.querySelector("[data-lc-cert]").cloneNode(true));
      copy.querySelector("[data-lc-cert]").removeAttribute("data-lc-cert");
      DOC.body.appendChild(copy);
      DOC.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initCertificate); } else { initCertificate(); }
  }

  var api = { colour: escHtml, editor: makeEditor, buildBase: buildBase, runChecks: runChecks, parseSolution: parseSolution, startState: startState, readEdits: readEdits, writeEdits: writeEdits,
    relBad: relBad, relProblem: relProblem, keptBy: keptBy, parseRule: parseRule, parseCriteria: parseCriteria, runQuery: runQuery, readQuery: readQuery, repHtml: repHtml, repOf: repOf, importFile: importFile, readValue: readValue, showValue: showValue, tableOf: tableOf };
  if (typeof window !== "undefined") { window.AccessCourse = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
