/* Access Expert: forms and reports of the practice window (Section 2), and forms that run: records, typing, saving (Sections 2, 5, 6 and 7). On top of js/access-expert.js.

   Content format:
     "forms": [{"name": "Job form", "of": "Jobs" (a table or a query; "" for an unbound form), "title": "Jobs", "controls": ["Kind", ["Cost", {"label": "Price", ...}], ["btnShow", {"kind": "button", "label": "Show"}]], "view"...}]
       settings of a control: label, kind (text, check, combo, label, button, image), source ("=[Hours]*[Rate]", a field, or "" for an unbound box), format, enabled, locked, visible, tip, list, section ("header", "detail", "footer"), stop, rules
       more settings of a form: sort, additions, deletions, edits, logo, events: {"On Open": macro} (js/access-macro.js), code (js/access-vba.js)
     "reports": [{"name", "of", "title", "columns": [fields], "kind": "columnar" or "tabular", "width": 9 (cm), "page": {"n": 2, "cs": 0.5, "rs": 0, "lay": "Down, then Across", "land", "data"}}]
   State. A form: {n, of, t, c: [{n, src, k, l, fm, dis, lk, inv, tip, sb, nostop, dv, list, at: "h" | "d" | "f", cf: [rules], pic, ev: {event: action}}], sort, onl, noadd, nodel, noedit, tabs: [names], logo, ev}
     A report: {n, of, t, k, c: [{n, l, cf}], w, pg: {n, cs, rs, lay, land, data}, logo, sort, flt}
     st.fr: {form name: {at: record, flt: condition, d: {field: typed}, un: {unbound box: value}, nw: a new record}} */
(function () {
  "use strict";
  var node = typeof window === "undefined", Lab = node ? require("./access-expert.js") : window.AccessLab, S = Lab.S, esc = Lab.esc, same = Lab.same, bad = Lab.bad, cmd = Lab.cmd;
  var PICS = { "sun-logo.png": '<circle cx="32" cy="32" r="13" fill="#f59e0b"/><path d="M32 4v9M32 51v9M4 32h9M51 32h9M12 12l7 7M45 45l7 7M52 12l-7 7M19 45l-7 7" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>', "flame-logo.png": '<path d="M32 4c4 12 18 18 18 36a18 18 0 0 1-36 0c0-10 6-14 8-20 4 4 6 6 6 10 6-6 6-16 4-26z" fill="#c2410c"/><path d="M32 34c2 6 8 8 8 14a8 8 0 0 1-16 0c0-6 6-8 8-14z" fill="#fbbf24"/>', "service-van.png": '<path d="M4 18h34v28H4zM38 26h12l10 10v10H38z" fill="#1d4ed8"/><circle cx="16" cy="48" r="7" fill="#1f2937"/><circle cx="48" cy="48" r="7" fill="#1f2937"/><path d="M42 30h7l6 6h-13z" fill="#dbeafe"/>', "frame-logo.png": '<path d="M6 6h52v52H6z" fill="#a16207"/><path d="M14 14h36v36H14z" fill="#fef9c3"/><path d="M14 50l12-16 8 9 6-7 10 14z" fill="#15803d"/><circle cx="40" cy="23" r="4" fill="#f59e0b"/>', "workshop.png": '<path d="M6 28L32 8l26 20v28H6z" fill="#7c2d12"/><path d="M24 36h16v20H24z" fill="#fde68a"/>', "glass-logo.png": '<path d="M32 4l24 20-24 36L8 24z" fill="#1d4ed8"/><path d="M32 4L20 24h24z" fill="#fbbf24"/><path d="M20 24l12 36 12-36z" fill="#dc2626"/>', "blind-logo.png": '<path d="M8 8h48v8H8zM8 20h48v8H8zM8 32h48v8H8z" fill="#0f766e"/><path d="M50 40v16" stroke="#1f2937" stroke-width="3"/>' };
  var COLS = { Red: "red", Yellow: "yellow", Green: "green", "Light blue": "blue" }, OPS = ["greater than", "less than", "equal to", "not equal to", "between", "greater than or equal to", "less than or equal to"], SIGN = { "greater than": ">", "less than": "<", "equal to": "=", "not equal to": "<>", "greater than or equal to": ">=", "less than or equal to": "<=" };
  function pic(n, size) { return '<svg class="acx-pic" width="' + size + '" height="' + size + '" viewBox="0 0 64 64" role="img" aria-label="' + esc(n) + '">' + (PICS[n] || "") + "</svg>"; }

  /* ---------- Reading ---------- */
  function control(c, i, f) {
    c = [].concat(c); var x = c[1] || {}, y = { n: c[0], k: x.kind || "text", l: x.label !== undefined ? x.label : c[0] };
    if (y.k !== "label" && y.k !== "button" && y.k !== "image") { y.src = x.source !== undefined ? x.source : c[0]; }
    [["fm", "format"], ["tip", "tip"], ["list", "list"], ["cf", "rules"], ["pic", "picture"], ["dv", "default"], ["ev", "events"], ["w", "width"]].forEach(function (p) { if (x[p[1]] !== undefined) { y[p[0]] = Lab.copy(x[p[1]]); } });
    if (x.enabled === false) { y.dis = true; } if (x.locked) { y.lk = true; } if (x.visible === false) { y.inv = true; } if (x.stop === false) { y.nostop = true; }
    if (x.section && x.section !== "detail") { y.at = x.section.charAt(0); }
    return y;
  }
  function form(x) { var y = { n: x.name, of: x.of || "", t: x.title || x.name, c: (x.controls || []).map(control) }; if (x.hidden) { y.hid = true; } [["sort", "sort"], ["logo", "logo"], ["ev", "events"], ["code", "code"], ["miss", "missing"]].forEach(function (p) { if (x[p[1]] !== undefined) { y[p[0]] = Lab.copy(x[p[1]]); } }); if (x.additions === false) { y.noadd = true; } if (x.deletions === false) { y.nodel = true; } if (x.edits === false) { y.noedit = true; } return y; }
  function report(x) { var y = { n: x.name, of: x.of, t: x.title || x.name, k: x.kind || "tabular", w: x.width || 16, c: (x.columns || []).map(function (c) { c = [].concat(c); return { n: c[0], l: c[1] || c[0] }; }), pg: Object.assign({ n: 1, rs: 0, cs: 0.6, lay: "Across, then Down" }, x.page) }; if (x.logo) { y.logo = x.logo; } if (x.sort) { y.sort = x.sort; } if (x.hidden) { y.hid = true; } return y; }
  Lab.make.F = form; Lab.make.R = report;
  Lab.READ.push(function (st, base) { st.F = (base.forms || []).map(form); st.R = (base.reports || []).map(report); st.fr = {}; });
  Lab.VIEW.F = [["form", "Form View", function (st) { return leave(st); }], ["layout", "Layout View", function (st) { return leave(st); }]];
  Lab.VIEW.R = [["preview", "Print Preview"], ["layout", "Layout View"]];
  function leave(st) { var f = Lab.cur(st, "F"); return f && st.view === "form" ? save(st, f) : ""; }

  /* ---------- A form that runs ---------- */
  function run(st, f) { st.fr[f.n] = st.fr[f.n] || { at: 0, d: {}, un: {} }; return st.fr[f.n]; }
  function order(s) { return s ? " ORDER BY " + s : ""; }
  function rows(st, f) {   // the records of a form -> {f, r (r.src: the place in the table), t: the table, bad}
    var x = run(st, f), r, t;
    if (!f.of) { return { f: [], r: [[]], t: null }; }
    t = Lab.tab(st, f.of);
    r = S.run("SELECT * FROM [" + f.of + "]" + (x.flt ? " WHERE " + x.flt : "") + order(f.sort && f.onl !== false ? f.sort : x.sort), Lab.db(st));
    if (r.bad) { return { f: [], r: [], bad: r.bad }; }
    if (!t && r.f.length && r.f.every(function (y) { return y.src; })) { t = null; }
    return { f: t ? t.f : r.f, r: r.r, t: t };
  }
  function now(st, f) { var x = run(st, f), l = rows(st, f), r; if (x.nw || !l.r.length && f.of) { r = l.f.map(function () { return null; }); return { l: l, r: r, i: -1 }; } x.at = Math.max(0, Math.min(x.at, l.r.length - 1)); return { l: l, r: l.r[x.at], i: x.at }; }
  function ctl(f, n) { return f.c.filter(function (c) { return same(c.n, n); })[0] || null; }
  function field(l, n) { for (var i = 0; i < l.f.length; i++) { if (same(l.f[i].n, n)) { return i; } } return -1; }
  function raw(st, f, n, w) {   // the value of a field of the record on the screen, or undefined
    var x = run(st, f), i, k; w = w || now(st, f); i = field(w.l, n);
    if (i < 0) { return undefined; }
    k = Object.keys(x.d).filter(function (y) { return same(y, n); })[0];
    if (k !== undefined) { return S.inn(w.l.f[i].t, S.fit(w.l.f[i], x.d[k]).v === undefined ? null : S.fit(w.l.f[i], x.d[k]).v); }
    if (w.i < 0 && w.l.t) { k = w.l.t.f[i].dv; if (k !== undefined && k !== "") { k = S.expr(k, {}, Lab.db(st)); return k.bad ? null : k.v; } return w.l.f[i].t === "yesno" ? false : null; }
    return S.inn(w.l.f[i].t, w.r[i]);
  }
  function look(st, f, w) {   // names in an expression: a control or a field of this form, or Forms!Other!Box
    return function (n, t) {
      var m = /^\[?forms\]?!(.+)$/i.exec(t || ""), g, c;
      if (m) { g = Lab.get(st, "F:" + m[1]); if (!g || st.tabs.indexOf("F:" + g.n) < 0) { return undefined; } return value(st, g, n); }
      if (t && !/^me$/i.test(t)) { return undefined; }
      c = ctl(f, n);
      return c && c.src !== undefined ? value(st, f, c, w) : raw(st, f, n, w);
    };
  }
  function value(st, f, c, w) {   // -> a value of an expression, or undefined
    if (typeof c === "string") { var k = ctl(f, c); if (!k) { return raw(st, f, c, w); } c = k; }
    if (c.src === undefined) { return undefined; }
    if (/^=/.test(c.src)) { var r = S.expr(c.src, look(st, f, w), Lab.db(st)); return r.bad ? { bad: r.bad } : r.v; }
    if (c.src) { return raw(st, f, c.src, w); }
    var v = run(st, f).un[c.n]; return v === undefined || v === "" ? null : v;
  }
  function fmt(st, f, c, w) {   // what the box shows
    var v = value(st, f, c, w), i, x;
    if (v && v.bad) { return "#Error"; }
    if (v === undefined) { return c.src ? "#Name?" : ""; }
    if (c.fm && v !== null) { return S.format(v, c.fm); }
    w = w || now(st, f); i = c.src && !/^=/.test(c.src) ? field(w.l, c.src) : -1;
    if (i >= 0) { x = w.l.f[i]; return S.show(x.t, S.out(v), x.fm); }
    return S.str(v);
  }
  function fire(st, f, c, e) { return Lab.fire ? Lab.fire(st, f, c, e) : null; }   // the macros and the code. -> null, or {bad}, or {stop: true}
  function save(st, f) {   // saves the record on the screen -> "" or a message. A form that is not changed is not saved
    var x = run(st, f), w, r, no, vals;
    if (!Object.keys(x.d).length) { return ""; }
    w = now(st, f);
    if (!w.l.t) { return "This recordset is not updateable."; }
    if (Lab.clash && Lab.clash(st, f, w)) { x.d = {}; return ""; }   // another person changed the record too
    r = fire(st, f, null, "Before Update");
    if (r && (r.bad || r.stop)) { return r.bad || "The record is not saved, because the event Before Update was cancelled. Correct it, or press Undo Record."; }
    vals = Lab.copy(x.d);
    if (w.i < 0) { no = Lab.put(st, w.l.t, -1, vals); } else { no = Lab.put(st, w.l.t, w.r.src, vals); }
    if (no) { return no; }
    x.d = {};
    Lab.did(st, "saved", { n: f.n });
    if (x.nw) { x.nw = false; r = rows(st, f); x.at = Math.max(0, r.r.map(function (y) { return y.src; }).indexOf(w.l.t.r.length - 1)); }
    r = fire(st, f, null, "After Update");
    return r && r.bad || "";
  }
  function type(st, f, c, v) {   // typing in a box, and leaving it
    var x = run(st, f), w, i, y, was;
    if (c.lk || c.dis) { return bad(c.l + " cannot be changed: " + (c.dis ? "Enabled is No." : "Locked is Yes.")); }
    if (f.noedit && c.src && !x.nw) { return bad("This form does not allow changes: Allow Edits is No."); }
    if (/^=/.test(c.src)) { return bad("Control can't be edited; it's bound to the expression '" + c.src.slice(1) + "'."); }
    if (!c.src) { x.un[c.n] = v; }
    else {
      w = now(st, f); i = field(w.l, c.src);
      if (i < 0) { return bad("There is no field " + c.src + "."); }
      if (w.i < 0 && f.noadd) { return bad("This form does not allow new records."); }
      y = S.fit(w.l.f[i], v); if (y.bad || w.l.f[i].t === "auto") { return bad(y.bad ? "The value you entered isn't valid for this field. " + c.l + " is " + Lab.TYPES[w.l.f[i].t] + "." : "You cannot type in an AutoNumber."); }
      if (w.i < 0) { x.nw = true; }
      if (Lab.begin && !Object.keys(x.d).length) { y = Lab.begin(st, f, w); if (y) { return { bad: y }; } }
      was = x.d[c.src]; x.d[c.src] = v;
      y = fire(st, f, c, "Before Update"); if (y && (y.stop || y.bad)) { if (was === undefined) { delete x.d[c.src]; } else { x.d[c.src] = was; } return y.bad ? bad(y.bad) : { bad: Lab.lastSaid || "The new value of " + c.l + " was cancelled.", keep: true }; }
    }
    y = fire(st, f, c, "After Update");
    return y && y.bad ? bad(y.bad) : null;
  }
  function move(st, f, to) {   // to another record. to: a number, "first", "last", "next", "prev", "new"
    var x = run(st, f), n, no = save(st, f), r;
    if (no) { return no; }
    n = rows(st, f).r.length;
    if (to === "new") { if (f.noadd) { return "You can't go to the specified record. This form does not allow new records."; } x.nw = true; } else {
      r = to === "first" ? 0 : to === "last" ? n - 1 : to === "next" ? (x.nw ? -1 : x.at + 1) : to === "prev" ? (x.nw ? n - 1 : x.at - 1) : to - 1;
      if (to === "next" && r === n && !f.noadd) { x.nw = true; r = x.at; } else if (r < 0 || r >= n) { return "You can't go to the specified record."; } else { x.nw = false; }
      x.at = r;
    }
    r = fire(st, f, null, "On Current");
    return r && r.bad || "";
  }
  function openForm(st, n, where, mode) {   // -> "" or a message
    var f = Lab.get(st, "F:" + n), r, x, id;
    if (!f) { return "The form name '" + n + "' is misspelled or refers to a form that doesn't exist."; }
    id = "F:" + f.n;
    if (st.tabs.indexOf(id) < 0) { delete st.fr[f.n]; }
    x = run(st, f); x.flt = where || ""; x.at = 0; x.d = {}; x.nw = mode === "add"; if (!where) { delete x.flt; }
    r = rows(st, f); if (r.bad) { return r.bad; }
    Lab.open(st, id, "form"); Lab.did(st, "openform", { n: f.n, where: where || "" });
    r = fire(st, f, null, "On Open"); if (r && r.stop) { Lab.close(st, id); return "The OpenForm action was canceled."; }
    if (r && r.bad) { return r.bad; }
    r = fire(st, f, null, "On Load") || fire(st, f, null, "On Current");
    return r && r.bad || "";
  }
  function closeForm(st, n) { var f = Lab.get(st, "F:" + n), no = f && st.view === "form" ? save(st, f) : ""; if (no) { return no; } Lab.close(st, "F:" + n); delete st.fr[n]; return ""; }

  Lab.DOER.push(function (st, l) {
    var m, f = Lab.cur(st, "F"), no, c, w, r;
    if ((m = /^\[Open (.+)\]$/.exec(l)) && Lab.idOf(st, m[1]).charAt(0) === "F") { no = Lab.act(st, function () { return openForm(st, Lab.get(st, Lab.idOf(st, m[1])).n); }); return no ? no.bad ? no : bad(no) : m[1] + " is open."; }
    if ((m = /^\[Close (.+)\]$/.exec(l)) && Lab.idOf(st, m[1]).charAt(0) === "F") { no = closeForm(st, Lab.get(st, Lab.idOf(st, m[1])).n); return no ? bad(no) : m[1] + " is closed."; }
    if (!f || st.view !== "form") { return null; }
    if ((m = /^\[(First|Previous|Next|Last|New) Record\]$/.exec(l))) { no = Lab.act(st, function () { return move(st, f, { First: "first", Previous: "prev", Next: "next", Last: "last", New: "new" }[m[1]]); }); return no ? bad(no.bad || no) : "Record " + (run(st, f).nw ? "new" : run(st, f).at + 1) + "."; }
    if (l === "[Save Record]") { Lab.dropped = false; no = Lab.act(st, function () { return save(st, f); }); return no ? bad(no.bad || no) : Lab.dropped ? "Your changes are gone. You see the record that is saved now." : "The record is saved."; }
    if (l === "[Undo Record]") { run(st, f).d = {}; return "The changes of this record are gone."; }
    if (l === "[Delete Record]") { w = now(st, f); if (w.i < 0) { return bad("There is no record to delete."); } if (f.nodel) { return bad("This form does not allow deletions."); } no = Lab.del(st, w.l.t, w.r.src); return no ? bad(no) : "The record is deleted."; }
    if ((m = /^\[Click (.+)\]$/.exec(l))) { c = f.c.filter(function (x) { return x.k === "button" && (same(x.n, m[1]) || same(x.l, m[1])); })[0]; if (!c) { return bad("There is no button " + m[1] + "."); } if (c.dis) { return bad("The button is switched off: Enabled is No."); } r = Lab.act(st, function () { return fire(st, f, c, "On Click"); }); return r && r.bad ? r : r && r.none ? "Nothing happens. This button has no action yet." : Lab.lastSaid || "Done."; }
    return null;
  });
  Lab.act = Lab.act || function (st, fn) { Lab.lastSaid = ""; return fn(); };
  Lab.SETTER.push(function (st, who, prop, v) {
    var m = /^Box (.+)$/.exec(who), f = Lab.cur(st, "F"), c, r;
    if (!m || !f || st.view !== "form") { return null; }
    c = ctl(f, m[1]); if (!c) { return bad("There is no box " + m[1] + "."); }
    r = Lab.act(st, function () { return type(st, f, c, v); });
    return r || Lab.lastSaid || c.l + " is " + (v === "" ? "empty" : v === true ? "ticked" : v === false ? "not ticked" : v) + ". The record is " + (c.src ? "not saved yet." : "not changed.");
  });

  /* ---------- Colours by rule ---------- */
  function ruleWords(r) { return r.k + " " + (r.k === "Field Value Is" ? r.op + " " + r.v + (r.op === "between" ? " and " + r.v2 : "") : r.v) + ": " + r.col + (r.b ? ", bold" : ""); }
  function ruled(cf, v, lookup, st) {   // the first rule that is true
    return (cf || []).filter(function (r) { var x = r.k === "Expression Is" ? S.expr(r.v, lookup, Lab.db(st)) : S.expr(r.op === "between" ? "[v] Between " + r.v + " And " + r.v2 : "[v]" + SIGN[r.op] + r.v, { v: v === undefined ? null : v }, Lab.db(st)); return !x.bad && !!x.v; })[0];
  }
  function dress(r) { return r ? " is-" + COLS[r.col] + (r.b ? " is-bold" : "") : ""; }

  /* ---------- Drawing ---------- */
  function head(f) { return '<div class="acx-fhead">' + (f.logo ? pic(f.logo, 52) : "") + '<span class="acx-ftitle">' + esc(f.t) + "</span>" + (f.date ? '<span class="acx-fdate">' + esc(S.str(S.expr("Date()", {}, Lab.db({ T: [], Q: [] })).v)) + "</span>" : ""); }
  function box(st, f, c, w, lay) {
    var v = c.src !== undefined ? fmt(st, f, c, w) : "", val = c.src !== undefined ? value(st, f, c, w) : null, r = c.cf ? ruled(c.cf, val && val.bad ? null : val, look(st, f, w), st) : null, id = 'data-set="Box ' + esc(c.n) + ': Value"', cls = "acx-ctl" + dress(r), t = c.tip ? ' title="' + esc(c.tip) + '"' : "", i = c.src && !/^=/.test(c.src) ? field(w.l, c.src) : -1, yn = c.k === "check" || i >= 0 && w.l.f[i].t === "yesno";
    if (lay) { return '<button type="button" class="acx-pick acx-lay" data-who="Control ' + esc(c.n) + '">' + (c.k === "button" ? '<span class="acx-fbtn">' + esc(c.l) + "</span>" : c.k === "image" ? pic(c.pic, 44) : c.k === "label" ? esc(c.l) : '<span class="acx-flab">' + esc(c.l) + '</span><span class="' + cls + '">' + (yn ? val ? "\u2611" : "\u2610" : esc(v) || "&nbsp;") + "</span>") + (c.inv ? '<small> (not visible)</small>' : "") + "</button>"; }
    if (c.inv) { return ""; }
    if (c.k === "button") { return '<div class="acx-row"><button type="button" class="acx-fbtn" data-do="[Click ' + esc(c.n) + ']" data-ctl="' + esc(c.n) + '"' + (c.dis ? " disabled" : "") + t + ">" + esc(c.l) + "</button></div>"; }
    if (c.k === "image") { return '<div class="acx-row">' + pic(c.pic, 64) + "</div>"; }
    if (c.k === "label") { return '<div class="acx-row acx-words">' + esc(c.l) + "</div>"; }
    if (yn) { return '<label class="acx-row"><span class="acx-flab">' + esc(c.l) + '</span><input type="checkbox" class="acc-tick" ' + id + ' data-ctl="' + esc(c.n) + '"' + (val ? " checked" : "") + (c.dis || c.lk ? " disabled" : "") + t + "></label>"; }
    if (c.k === "combo") { return '<label class="acx-row"><span class="acx-flab">' + esc(c.l) + '</span><select class="' + cls + '" ' + id + ' data-ctl="' + esc(c.n) + '"' + (c.dis ? " disabled" : "") + t + '><option value=""></option>' + (typeof c.list === "string" ? (function () { var q = S.run(c.list, Lab.db(st)); return q.bad ? [] : q.r.map(function (y) { return S.str(y[0]); }); }()) : c.list || []).map(function (o) { return "<option" + (same(o, v) ? " selected" : "") + ">" + esc(o) + "</option>"; }).join("") + "</select></label>"; }
    return '<label class="acx-row"><span class="acx-flab">' + esc(c.l) + '</span><input class="' + cls + '" ' + id + ' data-ctl="' + esc(c.n) + '" value="' + esc(v) + '"' + (c.dis ? " disabled" : c.lk || /^=/.test(c.src) ? " readonly" : "") + t + ' autocomplete="off" autocapitalize="off" spellcheck="false"></label>';
  }
  Lab.draw.F = function (st) {
    var f = Lab.cur(st, "F"), lay = st.view === "layout", x = run(st, f), w = now(st, f), part = function (p) { return f.c.filter(function (c) { return (c.at || "d") === p; }).map(function (c) { return box(st, f, c, w, lay); }).join(""); }, n = w.l.r.length, tail = part("f"), dirty = Object.keys(x.d).length;
    if (w.l.bad) { return '<p class="acc-none">' + esc(w.l.bad) + "</p>"; }
    return '<div class="acx-form' + (lay ? " is-lay" : "") + '">' + head(f) + part("h") + "</div>" + '<div class="acx-fbody">' + (lay && f.tabs ? "" : "") + part("d") + "</div>" + (tail ? '<div class="acx-ffoot">' + tail + "</div>" : "")
      + (!f.of || lay ? "" : '<div class="acc-recbar"><span class="acc-recname">Record</span>' + [["First", "\u23ee"], ["Previous", "\u25c0"]].map(rb).join("") + '<span class="acc-recof">' + (w.i < 0 ? "New" : w.i + 1 + " of " + n) + "</span>" + [["Next", "\u25b6"], ["Last", "\u23ed"], ["New", "\u25b6*"]].map(rb).join("") + (x.flt ? '<span class="acx-flt">Filtered</span>' : "") + (dirty ? '<button type="button" class="acc-rec" data-do="[Save Record]">\u270e Save Record</button><button type="button" class="acc-rec" data-do="[Undo Record]">Undo Record</button>' : "") + "</div>") + "</div>";
  };
  function rb(b) { return '<button type="button" class="acc-rec" data-do="[' + b[0] + ' Record]" aria-label="' + b[0] + ' record">' + b[1] + "</button>"; }
  Lab.drawn = function (st, area) {   // the Tab key goes through the controls of a form in the tab order
    var f = Lab.cur(st, "F"), ord;
    if (!f || st.view !== "form") { return; }
    ord = tabs(f);
    Array.prototype.forEach.call(area.querySelectorAll("[data-ctl]"), function (e) { e.addEventListener("keydown", function (k) { var i, n; if (k.key !== "Tab" || k.altKey || k.ctrlKey) { return; } i = ord.indexOf(e.getAttribute("data-ctl")) + (k.shiftKey ? -1 : 1); n = ord[i] && area.querySelector('[data-ctl="' + ord[i].replace(/"/g, '\\"') + '"]'); if (n && !n.disabled) { k.preventDefault(); e.blur(); n = area.querySelector('[data-ctl="' + ord[i].replace(/"/g, '\\"') + '"]'); if (n) { n.focus(); if (n.select) { n.select(); } } } }); });
  };
  function tabs(f) { var l = f.c.filter(function (c) { return c.k !== "label" && c.k !== "image"; }), o = f.tabs || l.map(function (c) { return c.n; }); return o.filter(function (n) { var c = ctl(f, n); return c && !c.nostop && !c.inv && !c.dis; }); }

  var A4 = [21, 29.7], EDGE = 0.6;
  function room(r) { return (r.pg.land ? A4[1] : A4[0]) - 2 * EDGE; }
  function wide(r) { return r.pg.n * (r.pg.w || r.w) + (r.pg.n - 1) * r.pg.cs; }
  function repRows(st, r) { return S.run("SELECT * FROM [" + r.of + "]" + (r.flt ? " WHERE " + r.flt : "") + order(r.sort), Lab.db(st)); }
  function pages(st, r) { var q = repRows(st, r), h = r.k === "columnar" ? r.c.length * 0.62 + 0.3 + r.pg.rs : 0.62 + r.pg.rs, per = Math.max(1, Math.floor(((r.pg.land ? A4[0] : A4[1]) - 2 * EDGE - 3.4) / h)) * r.pg.n; return { q: q, per: per, n: q.bad ? 0 : Math.max(1, Math.ceil(q.r.length / per)) * (wide(r) > room(r) + 0.01 ? 2 : 1) }; }
  Lab.draw.R = function (st) {
    var r = Lab.cur(st, "R"), p = pages(st, r), q = p.q, lay = st.view === "layout", k = 100 / (r.pg.land ? A4[1] : A4[0]), over = wide(r) > room(r) + 0.01, cells, rowsn;
    if (q.bad) { return '<p class="acc-none">' + esc(q.bad) + "</p>"; }
    function one(v, plain) { return r.c.map(function (c, i) { var j = field(q, c.n), z = S.show(q.f[j].t, v[j], c.fm || q.f[j].fm), x = c.cf ? ruled(c.cf, S.inn(q.f[j].t, v[j]), function (n) { var h = field(q, n); return h < 0 ? undefined : S.inn(q.f[h].t, v[h]); }, st) : null, val = '<span class="acx-rv' + dress(x) + (/^(number|money|date|auto)$/.test(q.f[j].t) && r.k !== "columnar" ? " is-num" : "") + '">' + esc(z) + "</span>"; return r.k === "columnar" ? "<div>" + (r.pg.data ? "" : (lay && plain ? '<button type="button" class="acx-pick" data-who="Control ' + esc(c.n) + '">' + esc(c.l) + "</button>" : "<b>" + esc(c.l) + "</b> ")) + val + "</div>" : "<td>" + val + "</td>"; }).join(""); }
    rowsn = q.r.slice(0, Math.min(p.per, 40));
    function heads() { return r.pg.data ? "" : "<thead><tr>" + r.c.map(function (c) { return "<th>" + (lay ? '<button type="button" class="acx-pick" data-who="Control ' + esc(c.n) + '">' + esc(c.l) + "</button>" : esc(c.l)) + "</th>"; }).join("") + "</tr></thead>"; }
    if (r.pg.n > 1 && r.pg.lay === "Down, then Across") { var hgt = Math.ceil(rowsn.length / r.pg.n) || 1; if (rowsn.length < p.per && !lay) { hgt = rowsn.length <= p.per / r.pg.n ? rowsn.length : Math.ceil(rowsn.length / r.pg.n); } cells = []; for (var a = 0; a < r.pg.n; a++) { cells.push(rowsn.slice(a * hgt, a * hgt + hgt)); } } else { cells = []; for (a = 0; a < r.pg.n; a++) { cells.push(rowsn.filter(function (_, i) { return i % r.pg.n === a; })); } }
    return (over ? '<p class="acx-note is-warn">The section width is greater than the page width, and there are no items in the additional space, so some pages may be blank. The columns need ' + Number(wide(r).toFixed(1)) + " cm, and the page has " + Number(room(r).toFixed(1)) + " cm.</p>" : "")
      + '<div class="acc-scroll acx-desk"><div class="acx-page' + (r.pg.land ? " is-land" : "") + '">' + (r.pg.data ? "" : '<div class="acx-fhead">' + (r.logo ? pic(r.logo, 44) : "") + '<span class="acx-ftitle">' + esc(r.t) + "</span></div>")
      + '<div class="acx-cols" style="gap:' + Math.max(0, r.pg.cs * k) + '%">' + cells.map(function (l) { return '<div class="acx-col" style="flex:0 0 ' + Math.min(100, (r.pg.w || r.w) * k) + '%">' + (r.k === "columnar" ? l.map(function (v, i) { return '<div class="acx-card" style="margin-bottom:' + (4 + r.pg.rs * 10) + 'px">' + one(v, i === 0) + "</div>"; }).join("") : '<table class="acx-rt">' + heads() + "<tbody>" + l.map(function (v) { return "<tr>" + one(v) + "</tr>"; }).join("") + "</tbody></table>") + "</div>"; }).join("") + "</div>" + '<p class="acx-pageno">Page 1 of ' + p.n + "</p></div></div>";
  };

  /* ---------- Property Sheet ---------- */
  function yn(k, o, key, off) { return { k: k, t: "yes", v: off ? !o[key] : !!o[key], set: function (v) { if (v !== !!off) { o[key] = true; } else { delete o[key]; } return ""; } }; }
  function tx(k, o, key, type, list) { return { k: k, t: type || "text", o: list, v: o[key] === undefined ? "" : o[key], set: function (v) { if (v === "") { delete o[key]; } else { o[key] = v; } return ""; } }; }
  Lab.SHEET.push(function (st) {
    var f = Lab.cur(st, "F"), l;
    if (!f || st.view !== "layout") { return null; }
    l = f.c.map(function (c) {
      var p = [{ k: "Name", t: "text", v: c.n, set: function (v) { v = v.trim(); if (!v) { return "A control needs a name."; } if (f.c.some(function (x) { return x !== c && same(x.n, v); })) { return "There is already a control " + v + "."; } if (f.tabs) { f.tabs = f.tabs.map(function (n) { return n === c.n ? v : n; }); } c.n = v; return ""; } }, tx("Caption", c, "l")];
      if (c.src !== undefined) { p.push({ k: "Control Source", t: "text", v: c.src, wide: true, set: function (v) { var w = now(st, f); if (v && !/^=/.test(v) && field(w.l, v) < 0) { return "There is no field " + v + " in " + f.of + ". A calculation starts with =."; } if (/^=/.test(v)) { var x = S.parseExpr(v); if (x.bad) { return x.bad; } } c.src = v; return ""; } }, tx("Format", c, "fm", "pick", ["", "Currency", "Fixed", "Standard", "Percent", "Long Date", "Medium Date", "Short Date"]), yn("Locked", c, "lk")); }
      if (c.k !== "label" && c.k !== "image") { p.push(yn("Enabled", c, "dis", true), yn("Tab Stop", c, "nostop", true), tx("ControlTip Text", c, "tip"), tx("Status Bar Text", c, "sb")); }
      p.push(yn("Visible", c, "inv", true));
      if (Lab.events) { p = p.concat(Lab.events(st, f, c)); }
      return { id: "Control " + c.n, p: p };
    });
    l.push({ id: "Form", first: !l.length, p: [tx("Caption", f, "t"), { k: "Record Source", t: "pick", o: [""].concat(Lab.names2(st)), v: f.of, set: function (v) { f.of = v; return ""; } }, { k: "Order By", t: "text", v: f.sort || "", set: function (v) { var r = v ? S.run("SELECT * FROM [" + f.of + "] ORDER BY " + v, Lab.db(st)) : {}; if (r.bad) { return r.bad; } if (v) { f.sort = v; } else { delete f.sort; } return ""; } }, { k: "Order By On Load", t: "yes", v: f.onl !== false, set: function (v) { if (v) { delete f.onl; } else { f.onl = false; } return ""; } }, yn("Allow Edits", f, "noedit", true), yn("Allow Additions", f, "noadd", true), yn("Allow Deletions", f, "nodel", true)].concat(Lab.formMore ? Lab.formMore(st, f) : [], Lab.events ? Lab.events(st, f, null) : []) });
    return l;
  });
  Lab.names2 = function (st) { return st.T.concat(st.Q).map(function (x) { return x.n; }); };
  Lab.SHEET.push(function (st) {
    var r = Lab.cur(st, "R");
    if (!r || st.view !== "layout") { return null; }
    return r.c.map(function (c) { return { id: "Control " + c.n, p: [tx("Caption", c, "l"), tx("Format", c, "fm", "pick", ["", "Currency", "Fixed", "Standard", "Long Date", "Medium Date", "Short Date"])] }; }).concat([{ id: "Report", first: true, p: [tx("Caption", r, "t"), { k: "Order By", t: "text", v: r.sort || "", set: function (v) { var q = v ? S.run("SELECT * FROM [" + r.of + "] ORDER BY " + v, Lab.db(st)) : {}; if (q.bad) { return q.bad; } if (v) { r.sort = v; } else { delete r.sort; } return ""; } }, { k: "Width", t: "text", v: String(r.w), set: function (v) { v = parseFloat(v); if (!(v >= 3 && v <= 27)) { return "Type a width in cm, from 3 to 27."; } r.w = v; return ""; } }], note: "Width is the width of one record in cm." }]);
  });

  /* ---------- Buttons ---------- */
  var FL = Lab.on("F", ["layout"]), RL = Lab.on("R", ["layout"]), FR = function (st) { return FL(st) || RL(st); };
  function cur(st) { return Lab.cur(st, "F") || Lab.cur(st, "R"); }
  cmd("taborder", "Tab Order", "order", { on: FL, tip: "Form Design > Tools > Tab Order", f: function (st) { var f = Lab.cur(st, "F"); return [{ k: "Order", t: "order", v: (f.tabs || f.c.filter(function (c) { return c.k !== "label" && c.k !== "image"; }).map(function (c) { return c.n; })).slice() }]; }, go: function (st, v) { var f = Lab.cur(st, "F"), all = f.c.filter(function (c) { return c.k !== "label" && c.k !== "image"; }).map(function (c) { return c.n; }); if (v.Order.length !== all.length || !all.every(function (n) { return v.Order.indexOf(n) >= 0; })) { return bad("The list needs every control once."); } f.tabs = v.Order; return "The Tab key goes " + v.Order.join(", ") + " now. Try it in Form View."; } });
  cmd("sortf", "Sort", "filter", { on: FL, tip: "Home > Sort & Filter", f: function (st) { return [{ k: "Field", t: "pick", o: now(st, Lab.cur(st, "F")).l.f.map(function (x) { return x.n; }) }, { k: "Order", t: "pick", o: ["Ascending", "Descending"] }]; }, go: function (st, v) { var f = Lab.cur(st, "F"); f.sort = v.Field + (v.Order === "Descending" ? " DESC" : ""); return "The form shows the records by " + v.Field + " now. Order By in the Property Sheet of the form is " + f.sort + "."; } });
  cmd("logo", "Logo", "pic", { on: FR, tip: "Form Layout Design > Header / Footer > Logo", f: function () { return [{ k: "Picture", t: "pick", o: Lab.spec().pics || ["flame-logo.png", "service-van.png"] }]; }, go: function (st, v) { cur(st).logo = v.Picture; return v.Picture + " is in the header, at the left of the title."; } });
  cmd("ftitle", "Title", "design", { on: FR, tip: "Form Layout Design > Header / Footer > Title", f: function (st) { return [{ k: "Text", t: "text", v: cur(st).t }]; }, go: function (st, v) { if (!v.Text.trim()) { return bad("Type a title."); } cur(st).t = v.Text.trim(); return "The title is " + v.Text.trim() + " now."; } });
  cmd("datetime", "Date and Time", "clock", { on: FL, tip: "Form Layout Design > Header / Footer > Date and Time", f: function () { return [{ k: "Include Date", t: "yes", v: true }]; }, go: function (st, v) { var f = Lab.cur(st, "F"); if (v["Include Date"]) { f.date = true; } else { delete f.date; } return v["Include Date"] ? "The header shows the date of today." : "The header has no date now."; } });
  function put(st, k, l, sec, more) { var f = Lab.cur(st, "F"), n = 1, c; while (ctl(f, k + n)) { n++; } c = Object.assign({ n: k + n, k: k.toLowerCase(), l: l }, more); if (sec !== "Detail") { c.at = sec === "Form Header" ? "h" : "f"; } f.c.push(c); return c; }
  var SEC = ["Form Header", "Detail", "Form Footer"];
  cmd("image", "Insert Image", "pic", { on: FL, tip: "Form Layout Design > Controls > Insert Image", f: function () { return [{ k: "Picture", t: "pick", o: Lab.spec().pics || ["flame-logo.png", "service-van.png"] }, { k: "Section", t: "pick", o: SEC, v: "Detail" }]; }, go: function (st, v) { put(st, "Image", v.Picture, v.Section, { pic: v.Picture }); return v.Picture + " is in the section " + v.Section + "."; } });
  cmd("label", "Label", "code", { on: FL, tip: "Form Design > Controls > Label", f: function () { return [{ k: "Text", t: "text" }, { k: "Section", t: "pick", o: SEC, v: "Form Footer" }]; }, go: function (st, v) { if (!v.Text.trim()) { return bad("Type the words of the label."); } put(st, "Label", v.Text.trim(), v.Section); return "The label is in the section " + v.Section + "."; } });
  cmd("delctl", "Delete Control", "del", { on: FL, f: function (st) { return [{ k: "Control", t: "pick", o: Lab.cur(st, "F").c.map(function (c) { return c.n; }) }]; }, go: function (st, v) { var f = Lab.cur(st, "F"); f.c = f.c.filter(function (c) { return c.n !== v.Control; }); if (f.tabs) { f.tabs = f.tabs.filter(function (n) { return n !== v.Control; }); } return v.Control + " is gone from the form. The data stays in the table."; } });
  cmd("condfmt", "Conditional Formatting", "colour", { on: FR, tip: "Format > Control Formatting > Conditional Formatting", ok: "Add the rule", f: function (st) { return [{ k: "Control", t: "pick", o: cur(st).c.filter(function (c) { return c.k !== "label" && c.k !== "button" && c.k !== "image"; }).map(function (c) { return c.n; }) }, { k: "Rule", t: "pick", o: ["Field Value Is", "Expression Is"] }, { k: "Compare", t: "pick", o: OPS, note: "Only for Field Value Is." }, { k: "Value", t: "text" }, { k: "And", t: "text", note: "Only for between." }, { k: "Colour", t: "pick", o: Object.keys(COLS) }, { k: "Bold", t: "yes" }]; },
    go: function (st, v) { var c = cur(st).c.filter(function (x) { return x.n === v.Control; })[0], r = { k: v.Rule, v: v.Value.trim(), col: v.Colour }, x; if (!r.v || v.Compare === "between" && r.k === "Field Value Is" && !v.And.trim()) { return bad("Type the value."); } if (r.k === "Field Value Is") { r.op = v.Compare; if (r.op === "between") { r.v2 = v.And.trim(); } } x = S.parseExpr(r.v); if (x.bad) { return bad(x.bad); } if (r.k === "Expression Is" && !/[\[<>=]|\bis\b/i.test(r.v)) { return bad("An expression is a test, such as [Paid]=False."); } if (v.Bold) { r.b = true; } c.cf = (c.cf || []).concat([r]); return "Rule " + c.cf.length + " of " + c.n + ": " + ruleWords(r) + "."; } });
  cmd("clearcf", "Delete Rules", "unfilter", { on: function (st) { return FR(st) && cur(st).c.some(function (c) { return c.cf; }); }, f: function (st) { return [{ k: "Control", t: "pick", o: cur(st).c.filter(function (c) { return c.cf; }).map(function (c) { return c.n; }) }]; }, go: function (st, v) { cur(st).c.forEach(function (c) { if (c.n === v.Control) { delete c.cf; } }); return v.Control + " has no colour rules now."; } });
  cmd("rules", "Rules Manager", "order", { on: function (st) { return FR(st) && cur(st).c.some(function (c) { return (c.cf || []).length > 1; }); }, f: function (st) { var c = cur(st).c.filter(function (x) { return (x.cf || []).length > 1; })[0]; return [{ k: "Order of the rules", t: "order", v: c.cf.map(ruleWords), note: "Access takes the first rule that is true." }]; }, go: function (st, v) { var c = cur(st).c.filter(function (x) { return (x.cf || []).length > 1; })[0]; c.cf = v["Order of the rules"].map(function (w) { return c.cf.filter(function (r) { return ruleWords(r) === w; })[0]; }); return "The first rule is: " + v["Order of the rules"][0] + "."; } });
  cmd("page", "Page Setup", "cols", { on: Lab.on("R"), tip: "Print Preview > Page Layout > Page Setup", f: function (st) { var p = Lab.cur(st, "R").pg; return [{ k: "Number of Columns", t: "text", v: String(p.n) }, { k: "Column Spacing (cm)", t: "text", v: String(p.cs) }, { k: "Row Spacing (cm)", t: "text", v: String(p.rs) }, { k: "Column Width (cm)", t: "text", v: String(p.w || Lab.cur(st, "R").w), note: "This is the width of the record, unless you type a new one (Same as Detail)." }, { k: "Column Layout", t: "pick", o: ["Across, then Down", "Down, then Across"], v: p.lay }, { k: "Orientation", t: "pick", o: ["Portrait", "Landscape"], v: p.land ? "Landscape" : "Portrait" }, { k: "Print Data Only", t: "yes", v: p.data }]; },
    go: function (st, v) { var r = Lab.cur(st, "R"), n = Number(v["Number of Columns"]), cs = Number(v["Column Spacing (cm)"]), rs = Number(v["Row Spacing (cm)"]), w = Number(v["Column Width (cm)"]); if (!(n >= 1 && n <= 5 && n % 1 === 0)) { return bad("Type a whole number of columns, from 1 to 5."); } if (!(cs >= 0 && cs < 8 && rs >= 0 && rs < 8 && w >= 2 && w <= 27)) { return bad("Type the sizes in cm, such as 0.5."); } r.pg = { n: n, rs: rs, cs: cs, lay: v["Column Layout"] }; if (w !== r.w) { r.pg.w = w; } if (v.Orientation === "Landscape") { r.pg.land = true; } if (v["Print Data Only"]) { r.pg.data = true; } return wide(r) > room(r) + 0.01 ? "The columns do not fit on the page. Read the yellow line." : s(n, "column") + ", " + s(pages(st, r).n, "page") + "."; } });
  function s(n, w) { return Lab.s1(n, w); }
  cmd("print", "Print", "print", { on: function (st) { return /^[TFR]/.test(st.act); }, tip: "File > Print > Print (Ctrl + P)", ok: "Print", f: function (st) { return [{ k: "Print Range", t: "pick", o: ["All", "Pages"].concat(st.act.charAt(0) === "R" ? [] : ["Selected Record(s)"]) }, { k: "From", t: "text" }, { k: "To", t: "text", note: st.act.charAt(0) === "T" ? "From and To are for Pages. For Selected Record(s), type the first and the last key, such as C103 and C105." : "From and To are for Pages." }, { k: "Number of Copies", t: "text", v: "1" }]; },
    go: function (st, v) {
      var k = st.act.charAt(0), n = +v["Number of Copies"], a = +v.From, b = +v.To, max = k === "R" ? pages(st, Lab.cur(st, "R")).n : 1, rng = v["Print Range"], t, i, j, key;
      if (!(n >= 1 && n <= 99)) { return bad("Type the number of copies."); }
      if (rng === "Pages") { if (!(a >= 1 && b >= a)) { return bad("Type the first page and the last page."); } if (b > max) { return bad("There " + (max === 1 ? "is only 1 page." : "are only " + max + " pages.")); } }
      if (rng === "Selected Record(s)" && k === "T") { t = Lab.cur(st, "T"); key = t.k ? Lab.fld(t, t.k) : 0; i = t.r.map(function (r) { return String(r[key]).toLowerCase(); }).indexOf(v.From.trim().toLowerCase()); j = t.r.map(function (r) { return String(r[key]).toLowerCase(); }).indexOf(v.To.trim().toLowerCase()); if (i < 0 || j < i) { return bad("Type the keys of the first and the last record."); } }
      Lab.did(st, "print", { n: st.act.slice(2), range: rng, from: v.From.trim(), to: v.To.trim(), copies: n, flt: k === "T" ? (Lab.cur(st, "T").flt || []).map(function (x) { return x.join("="); }).join(";") : k === "R" ? Lab.cur(st, "R").flt || "" : "", at: k === "F" ? now(st, Lab.cur(st, "F")).i + 1 : 0 });
      return "This page does not print. In Access, the printer would now make " + s(n, "copy").replace("copys", "copies") + " of " + (rng === "All" ? "everything" : rng === "Pages" ? a === b ? "page " + a : "pages " + a + " to " + b : k === "F" ? "this one record" : "the records " + v.From + " to " + v.To) + ".";
    } });
  cmd("rfilter", "Filter the Report", "filter", { on: Lab.on("R", ["layout"]), tip: "Right-click a value in Layout View > Equals ...", f: function (st) { return [{ k: "Field", t: "pick", o: Lab.cur(st, "R").c.map(function (c) { return c.n; }) }, { k: "Equals", t: "text" }]; }, go: function (st, v) { var r = Lab.cur(st, "R"), q = repRows(st, r), t = q.f[field(q, v.Field)].t, was = r.flt; if (!v.Equals) { delete r.flt; return "The report shows all records."; } r.flt = "[" + v.Field + "]=" + (/^(number|money|auto)$/.test(t) ? v.Equals : t === "yesno" ? (/^y/i.test(v.Equals) ? "True" : "False") : t === "date" ? "#" + v.Equals + "#" : '"' + v.Equals.replace(/"/g, '""') + '"'); q = repRows(st, r); if (q.bad || !q.r.length) { r.flt = was; return bad(q.bad || "No record has this value."); } return s(q.r.length, "record") + " in the report now."; } });
  cmd("newbtn", "Button", "add", { on: FL, tip: "Form Design > Controls > Button. Click Cancel in the wizard.", f: function () { return [{ k: "Caption", t: "text" }, { k: "Name", t: "text" }]; }, go: function (st, v) { var f = Lab.cur(st, "F"), n = v.Name.trim() || "Command" + f.c.length; if (!v.Caption.trim()) { return bad("Type the words on the button."); } if (ctl(f, n)) { return bad("There is already a control " + n + "."); } f.c.push({ n: n, k: "button", l: v.Caption.trim() }); return "The button " + v.Caption.trim() + " is on the form."; } });
  cmd("newbox", "Text Box", "addbox", { on: FL, tip: "Form Design > Controls > Text Box", f: function () { return [{ k: "Label", t: "text" }, { k: "Name", t: "text" }, { k: "Control Source", t: "text", note: "Leave it empty for an unbound box." }]; }, go: function (st, v) { var f = Lab.cur(st, "F"), n = v.Name.trim(), src = v["Control Source"].trim(), x; if (!n || ctl(f, n)) { return bad(n ? "There is already a control " + n + "." : "Type a name for the box."); } if (/^=/.test(src) && (x = S.parseExpr(src)).bad) { return bad(x.bad); } if (src && !/^=/.test(src) && field(now(st, f).l, src) < 0) { return bad("There is no field " + src + ". A calculation starts with =."); } f.c.push({ n: n, k: "text", l: v.Label.trim() || n, src: src }); return "The text box " + n + " is on the form."; } });

  Lab.CHECK.x_fits = function (c, st) { var r = Lab.get(st, "R:" + c.name); return [!!r && wide(r) <= room(r) + 0.01, r ? Number(wide(r).toFixed(1)) + " cm, and the page has " + Number(room(r).toFixed(1)) + " cm" : "no report"]; };   // the columns of the report "name" fit on the page

  Object.assign(Lab, { formRows: rows, formNow: now, formRun: run, ctl: ctl, ctlValue: value, look: look, saveRec: save, typeIn: type, moveTo: move, openForm: openForm, closeForm: closeForm, tabsOf: tabs, repPages: pages });
}());
