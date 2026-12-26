/* Access Expert: macros (Section 5) and data macros (Sections 5 and 9). On top of js/access-expert.js and js/access-layout.js.

   A list of actions: [{a: "OpenForm", v: {"Form Name": "Job form", "Where Condition": "..."}}, {a: "If", c: "[Paid]=False", t: [actions], e: [actions]}, {a: "CreateRecord", v: {"Create a Record In": "Log"}, t: [actions]}].
   Where it is: a macro {n, a: list} in st.M (content: "macros": [{"name", "actions"}]). An embedded macro in the "ev" of a form or a control: {"On Click": {m: list}}; {r: "Name"} runs a macro, {v: 1} runs code.
     A data macro in the "ev" of a table: {"Before Change": list}. st.mac: the embedded macro or data macro that is open in the Macro Builder: {id: "F:Job form", c: control or "", e: event}.
   Lines: "[New Macro]", "[Add New Action: Action = OpenForm; Place = End]" (or "2 Then", "2 Else", "2 Inside"), "Action 1: Form Name = Job form", "Action 2.1: Message = ..." (inside Then), "Action 2.E1: ..." (inside Else),
     "[Delete Action: Action = 2]", "[Move Action: Action = 2; Direction = Up]", "[Run Macro]", "[Build Event: Control = cmdShow; Event = On Click]", "[Data Macro: Event = Before Change]", "[Close Macro Builder]", "[Close and Open]", "[Single Step]".
   st.say: the message boxes of the last action, st.trace: the steps of Single Step, st.tv: TempVars. The log gets {e: "message", m}. */
(function () {
  "use strict";
  var node = typeof window === "undefined", Lab = node ? require("./access-expert.js") : window.AccessLab, S = Lab.S, esc = Lab.esc, same = Lab.same, bad = Lab.bad, cmd = Lab.cmd;
  function objs(k) { return function (st) { return [""].concat(st[k].map(function (x) { return x.n; })); }; }
  var REC = ["Previous", "Next", "First", "Last", "Go To", "New"];
  var ACT = {   // name: [[argument, type, options, value at the start]...]
    OpenForm: [["Form Name", "pick", objs("F")], ["View", "pick", ["Form", "Layout", "Design"]], ["Where Condition", "text"], ["Data Mode", "pick", ["", "Add", "Edit", "Read Only"]]],
    OpenReport: [["Report Name", "pick", objs("R")], ["View", "pick", ["Report", "Print Preview", "Print"]], ["Where Condition", "text"]],
    OpenQuery: [["Query Name", "pick", objs("Q")]], CloseWindow: [["Object Type", "pick", ["", "Form", "Report", "Query", "Table"]], ["Object Name", "text"]],
    MessageBox: [["Message", "text"], ["Beep", "pick", ["Yes", "No"]], ["Type", "pick", ["None", "Critical", "Warning?", "Warning!", "Information"]], ["Title", "text"]],
    GoToRecord: [["Record", "pick", REC, "Next"], ["Offset", "text"]], GoToControl: [["Control Name", "text"]], ApplyFilter: [["Where Condition", "text"]], ShowAllRecords: [],
    SetProperty: [["Control Name", "text"], ["Property", "pick", ["Enabled", "Visible", "Locked", "Caption", "Value"]], ["Value", "text"]], SetTempVar: [["Name", "text"], ["Expression", "text"]],
    SaveRecord: [], UndoRecord: [], DeleteRecord: [], Requery: [["Control Name", "text"]], RunMacro: [["Macro Name", "pick", objs("M")]], CancelEvent: [], StopMacro: [], OnError: [["Go to", "pick", ["Next", "Macro Name", "Fail"]], ["Macro Name", "text"]], ClearMacroError: [], QuitAccess: [], Comment: [["Text", "text"]]
  }, DATA = { SetField: [["Name", "text"], ["Value", "text"]], RaiseError: [["Error Number", "text"], ["Error Description", "text"]], CreateRecord: [["Create a Record In", "pick", objs("T")]], StopMacro: [], Comment: [["Text", "text"]] };
  var FEV = ["On Open", "On Load", "On Current", "Before Update", "After Update"], CEV = ["On Click", "Before Update", "After Update"], TEV = ["Before Change", "Before Delete", "After Insert", "After Update", "After Delete"];
  Lab.READ.push(function (st, base) { st.M = (base.macros || []).map(function (m) { return { n: m.name, a: Lab.copy(m.actions || []) }; }); st.say = []; st.tv = {}; base.tables.forEach(function (t) { if (t.events) { Lab.tab(st, t.name).ev = Lab.copy(t.events); } }); });
  Lab.VIEW.M = [["design", "Design View"]];

  /* ---------- Running ---------- */
  function Err(n, t) { var e = new Error(t); e.no = n; return e; }
  function names(st, ctx) {   // what a name means in a macro
    return function (n, t) {
      var k, f = ctx.f && Lab.get(st, "F:" + ctx.f), m;
      if (/^\[?macroerror\]?$/i.test(t || "")) { return ctx.err ? { number: ctx.err.no, description: ctx.err.message, actionname: ctx.err.act }[n.toLowerCase()] : /number/i.test(n) ? 0 : ""; }
      if (/^\[?tempvars\]?$/i.test(t || "")) { k = Object.keys(st.tv).filter(function (x) { return same(x, n); })[0]; return k === undefined ? null : S.inn(typeof st.tv[k] === "string" && /^\d{4}-\d\d-\d\d$/.test(st.tv[k]) ? "date" : "text", st.tv[k]); }
      if (ctx.t) { m = Lab.fld(ctx.t, n); if (/^old$/i.test(t || "")) { return m < 0 ? undefined : ctx.old ? S.inn(ctx.t.f[m].t, ctx.old[m]) : null; } if (/^isinsert$/i.test(n)) { return !ctx.old; } return m < 0 || t && !same(t, ctx.t.n) ? undefined : S.inn(ctx.t.f[m].t, ctx.row[m]); }
      if (/^\[?forms\]?!/i.test(t || "")) { return Lab.look(st, f || { c: [], n: "" })(n, t); }
      return f ? Lab.look(st, f)(n, t) : undefined;
    };
  }
  function ev(st, x, ctx) {   // the value of an expression. MsgBox(...) waits for an answer
    var s = String(x).replace(/^\s*=/, ""), db = Lab.db(st), r;
    s = s.replace(/\bUpdated\(\s*["[]?(\w+)["\]]?\s*\)/gi, function (_, n) { var i = Lab.fld(ctx.t, n); return ctx.old && i >= 0 && ctx.old[i] === ctx.row[i] ? "False" : "True"; });
    db.fn = Object.assign({}, db.fn, { MsgBox: function (a) { if ((a[1] || 0) % 16 === 4) { return Lab.ask("yesno", S.str(a[0])) === "Yes" ? 6 : 7; } said(st, a[0], a[2]); return 1; } });
    r = S.expr(s, names(st, ctx), db);
    if (r.bad) { throw Err(2482, r.bad.replace(/^Access asks: Enter Parameter Value (\S+?)\..*$/, "Microsoft Access cannot find the name '$1' you entered in the expression.")); }
    return r.v;
  }
  function text(st, s, ctx) { return /^\s*=/.test(s || "") ? S.str(ev(st, s, ctx)) : String(s || ""); }
  function cond(st, s, ctx) {   // a Where Condition: Forms!Form!Box gets its value
    s = text(st, s, ctx);
    return s.replace(/\[?\bforms\]?!(?:\[([^\]]+)\]|(\w+))!(?:\[([^\]]+)\]|(\w+))/gi, function (all, a, b, c, d) { return lit(ev(st, all, ctx)); }).replace(/\[?\btempvars\]?!(?:\[([^\]]+)\]|(\w+))/gi, function (all) { return lit(ev(st, all, ctx)); });
  }
  function lit(v) { return v === null || v === undefined ? "Null" : v instanceof S.D ? "#" + S.str(v) + "#" : typeof v === "string" ? '"' + v.replace(/"/g, '""') + '"' : typeof v === "boolean" ? (v ? "True" : "False") : String(v); }
  function said(st, m, title, type) { st.say.push({ m: S.str(m), t: S.str(title) || "Microsoft Access", k: type || "" }); Lab.lastSaid = S.str(m); Lab.did(st, "message", { m: S.str(m) }); }
  function one(st, x, ctx) {   // does one action. It can throw an Err
    var v = x.v || {}, f = ctx.f && Lab.get(st, "F:" + ctx.f), no = "", o, c, i;
    function need(k) { if (!v[k]) { throw Err(2493, "This action requires a " + k + " argument."); } return v[k]; }
    switch (x.a) {
      case "OpenForm": no = Lab.openForm(st, need("Form Name"), cond(st, v["Where Condition"], ctx), v["Data Mode"] === "Add" ? "add" : ""); if (v["Data Mode"] === "Read Only" && !no) { st.fr[Lab.get(st, "F:" + v["Form Name"]).n].ro = true; } break;
      case "OpenReport": o = Lab.get(st, "R:" + need("Report Name")); if (!o) { throw Err(2103, "The report name '" + v["Report Name"] + "' you entered is misspelled or refers to a report that isn't open or doesn't exist."); } i = cond(st, v["Where Condition"], ctx); o.flt = i || undefined; c = S.run("SELECT * FROM [" + o.of + "]" + (i ? " WHERE " + i : ""), Lab.db(st)); if (c.bad) { throw Err(3075, c.bad); } Lab.did(st, v.View === "Print" ? "print" : "openreport", { n: o.n, where: i, rows: c.r.length }); if (v.View !== "Print") { Lab.open(st, "R:" + o.n, "preview"); } break;
      case "OpenQuery": o = Lab.get(st, "Q:" + need("Query Name")); if (!o) { throw Err(7874, "Microsoft Access can't find the object '" + v["Query Name"] + "'."); } c = S.run(o.sql, Lab.db(st)); if (c.bad) { throw Err(3075, c.bad); } if (c.act) { no = c.go(); Lab.did(st, "action", { n: o.n, act: c.act, rows: c.n }); } else { Lab.open(st, "Q:" + o.n, "data"); } break;
      case "CloseWindow": if (v["Object Name"]) { i = Lab.idOf(st, v["Object Name"]); if (i.charAt(0) === "F") { no = Lab.closeForm(st, i.slice(2)); } else if (i) { Lab.close(st, i); } } else if (f) { no = Lab.closeForm(st, f.n); } else if (st.act) { Lab.close(st, st.act); } break;
      case "MessageBox": said(st, text(st, v.Message, ctx), text(st, v.Title, ctx), v.Type); break;
      case "GoToRecord": f = f || Lab.cur(st, "F"); if (!f) { throw Err(2046, "The command or action 'GoToRecord' isn't available now."); } no = Lab.moveTo(st, f, v.Record === "Go To" ? +text(st, v.Offset, ctx) : { Previous: "prev", Next: "next", First: "first", Last: "last", New: "new" }[v.Record || "Next"]); if (no) { throw Err(2105, no); } break;
      case "GoToControl": if (!f || !Lab.ctl(f, need("Control Name"))) { throw Err(2109, "There is no field named '" + v["Control Name"] + "' in the current record."); } st.focus = v["Control Name"]; break;
      case "ApplyFilter": f = f || Lab.cur(st, "F"); if (!f) { throw Err(2046, "The command or action 'ApplyFilter' isn't available now."); } i = cond(st, need("Where Condition"), ctx); o = Lab.formRun(st, f); c = o.flt; o.flt = i; if (Lab.formRows(st, f).bad) { i = Lab.formRows(st, f).bad; o.flt = c; throw Err(3075, i); } o.at = 0; o.nw = false; break;
      case "ShowAllRecords": f = f || Lab.cur(st, "F"); if (f) { delete Lab.formRun(st, f).flt; } break;
      case "SetProperty": c = f && Lab.ctl(f, need("Control Name")); if (!c) { throw Err(32004, "The control name '" + v["Control Name"] + "' is misspelled or refers to a control that doesn't exist."); } i = v.Value === undefined || v.Value === "" ? "" : v.Property === "Caption" ? text(st, v.Value, ctx) : ev(st, v.Value, ctx); o = { Enabled: ["dis", 1], Visible: ["inv", 1], Locked: ["lk", 0] }[v.Property]; if (o) { if (!!S.val({ k: "v", v: i }, {}) !== !!o[1]) { c[o[0]] = true; } else { delete c[o[0]]; } } else if (v.Property === "Caption") { c.l = i; } else { no = Lab.typeIn(st, f, c, S.str(S.out(i))); no = no && no.bad; } break;
      case "SetTempVar": i = S.out(ev(st, need("Expression"), ctx)); st.tv[need("Name")] = i; break;
      case "SaveRecord": f = f || Lab.cur(st, "F"); no = f ? Lab.saveRec(st, f) : ""; break;
      case "UndoRecord": if (f) { Lab.formRun(st, f).d = {}; } break;
      case "DeleteRecord": o = f && Lab.formNow(st, f); if (!o || o.i < 0) { throw Err(2046, "The command or action 'DeleteRecord' isn't available now."); } no = Lab.del(st, o.l.t, o.r.src); break;
      case "RunMacro": o = Lab.get(st, "M:" + need("Macro Name")); if (!o) { throw Err(2485, "Microsoft Access cannot find the macro '" + v["Macro Name"] + "'."); } if (ctx.deep > 5) { throw Err(2501, "Too many macros run each other."); } i = run(st, o.a, Object.assign({}, ctx, { deep: (ctx.deep || 0) + 1 })); if (i.bad) { throw Err(2501, i.bad); } break;
      case "CancelEvent": ctx.stop = true; break;
      case "OnError": ctx.on = v["Go to"] || "Next"; ctx.onm = v["Macro Name"]; break;
      case "ClearMacroError": ctx.err = null; break;
      case "QuitAccess": Lab.did(st, "quit", {}); said(st, "Access would close now."); break;
      case "SetField": i = Lab.fld(ctx.nt || ctx.t, need("Name").replace(/^.*\./, "")); if (i < 0) { throw Err(3061, "The identifier '" + v.Name + "' could not be found."); } o = (ctx.nt || ctx.t).f[i]; c = S.fit(o, S.out(ev(st, need("Value"), ctx))); if (c.bad) { throw Err(3421, c.bad); } (ctx.nt ? ctx.nrow : ctx.row)[i] = c.v; break;
      case "RaiseError": i = Err(+v["Error Number"] || 1, text(st, v["Error Description"], ctx)); i.raised = true; throw i;
      case "CreateRecord": o = Lab.tab(st, need("Create a Record In")); if (!o) { throw Err(3011, "There is no table " + v["Create a Record In"] + "."); } c = o.f.map(function (y) { return y.t === "auto" ? o.r.reduce(function (m, z) { return Math.max(m, z[Lab.fld(o, y.n)] || 0); }, 0) + 1 : y.dv ? S.fit(y, S.out(S.expr(y.dv, {}, Lab.db(st)).v)).v : y.t === "yesno" ? false : null; }); i = run(st, x.t || [], Object.assign({}, ctx, { nt: o, nrow: c, deep: (ctx.deep || 0) + 1 })); if (i.bad) { throw Err(3000, i.bad); } o.r.push(c); break;
      case "Beep": case "Requery": case "Comment": case "StopMacro": case "StopAllMacros": break;
      default: throw Err(2950, "This page cannot run the action " + x.a + ". Try it in Access.");
    }
    if (no) { throw Err(2501, no); }
  }
  function run(st, list, ctx) {   // -> {stop: the event is cancelled, bad: the message of an error that nobody handles}
    var i, x, yes, r;
    for (i = 0; i < list.length; i++) {
      x = list[i];
      try {
        if (x.a === "If") { yes = ev(st, x.c || "False", ctx); yes = yes !== null && !!(yes instanceof S.D ? yes.n : yes); if (ctx.tr) { ctx.tr.push("If " + x.c + " Then: the condition is " + (yes ? "True" : "False")); } r = run(st, yes ? x.t || [] : x.e || [], ctx); if (r.bad || ctx.end) { return r; } continue; }
        if (ctx.tr && x.a !== "Comment") { ctx.tr.push(x.a + (Object.keys(x.v || {}).filter(function (k) { return x.v[k]; }).length ? " (" + Object.keys(x.v).filter(function (k) { return x.v[k]; }).map(function (k) { return k + ": " + x.v[k]; }).join(", ") + ")" : "")); }
        if (x.a === "StopMacro") { ctx.end = true; break; }
        one(st, x, ctx);
      } catch (e) {
        if (e.no === undefined) { throw e; }
        e.act = x.a; ctx.err = e;
        if (ctx.tr) { ctx.tr.push("Error " + e.no + ": " + e.message); }
        if (e.raised) { return { bad: e.message }; }
        if (ctx.on === "Next") { continue; }
        if (ctx.on === "Macro Name") { r = Lab.get(st, "M:" + ctx.onm); if (r) { ctx.on = ""; run(st, r.a, ctx); } return { stop: ctx.stop }; }
        return { bad: e.message + " (Action Failed: " + x.a + ", Error Number " + e.no + ")" };
      }
    }
    return { stop: ctx.stop };
  }
  function start(st, list, ctx) { if (st.step) { ctx.tr = st.trace = []; } return run(st, list, ctx); }
  Lab.act = function (st, fn) { Lab.lastSaid = ""; st.say = []; delete st.trace; delete st.trt; delete st.focus; return fn(); };
  Lab.fire = function (st, f, c, e) {
    var h = ((c || f).ev || {})[e], m;
    if (h && h.v || !h && Lab.code) { m = Lab.code(st, f, c, e, h); if (m || h) { return m || {}; } }
    if (!h) { return e === "On Click" ? { none: true } : null; }
    if (h.r) { m = Lab.get(st, "M:" + h.r); if (!m) { return bad("Microsoft Access cannot find the object '" + h.r + "'."); } return start(st, m.a, { f: f.n }); }
    return start(st, h.m || [], { f: f.n });
  };
  Lab.before = function (st, act, t, rows, idx) {   // the data macros Before Change and Before Delete
    var l = (t.ev || {})[act === "delete" ? "Before Delete" : "Before Change"], no = "";
    if (l) { rows.forEach(function (r, i) { if (!no) { no = run(st, l, { t: t, row: r, old: act === "insert" ? null : act === "delete" ? r : t.r[idx[i]] }).bad || ""; } }); }
    return no;
  };
  Lab.after = function (st, act, t, row, was) { var l = (t.ev || {})[{ insert: "After Insert", update: "After Update", "delete": "After Delete" }[act]]; if (l && !(st.deepData > 3)) { st.deepData = (st.deepData || 0) + 1; run(st, l, { t: t, row: row, old: was }); st.deepData--; if (!st.deepData) { delete st.deepData; } } };

  /* ---------- The Macro Builder ---------- */
  function place(st) {   // the list that is open -> {l: list, data: true for a data macro, words} or null
    var m = st.mac, o, e;
    if (m && st.act === m.id) { o = Lab.get(st, m.id); if (o && m.id.charAt(0) === "F" && m.c) { o = Lab.ctl(o, m.c); } if (!o) { return null; } e = (o.ev || {})[m.e]; if (!e) { return null; } return m.id.charAt(0) === "T" ? { l: e, data: true, words: m.id.slice(2) + " : " + m.e } : { l: e.m, words: m.id.slice(2) + " : " + (m.c || "Form") + " : " + m.e }; }
    o = Lab.cur(st, "M"); return o ? { l: o.a, words: o.n } : null;
  }
  function walk(l, pre, out) { l.forEach(function (x, i) { var p = pre + (i + 1); out.push({ p: p, x: x, l: l, i: i }); if (x.t) { walk(x.t, p + ".", out); } if (x.e) { walk(x.e, p + ".E", out); } }); return out; }
  function all(st) { var p = place(st); return p ? walk(p.l, "", []) : []; }
  function open(st) { return !!place(st); }
  function places(st) { var o = ["End"]; all(st).forEach(function (y) { if (y.x.a === "If") { o.push(y.p + " Then", y.p + " Else"); } if (y.x.a === "CreateRecord") { o.push(y.p + " Inside"); } }); return o; }
  cmd("newmacro", "New Macro", "M", { tip: "Create > Macros & Code > Macro", go: function (st) { var n = 1; while (Lab.idOf(st, "Macro" + n)) { n++; } st.M.push({ n: "Macro" + n, a: [] }); Lab.open(st, "M:Macro" + n, "design"); delete st.mac; return "An empty macro. Click Add New Action."; } });
  cmd("addact", "Add New Action", "add", { on: open, f: function (st) { return [{ k: "Action", t: "pick", o: ["If"].concat(Object.keys(place(st).data ? DATA : ACT)) }, { k: "Place", t: "pick", o: places(st), v: Lab.lastPlace && places(st).indexOf(Lab.lastPlace) >= 0 ? Lab.lastPlace : "End" }]; }, go: function (st, v) {
    var l = place(st).l, m = /^(\S+) (Then|Else|Inside)$/.exec(v.Place), x = v.Action === "If" ? { a: "If", c: "", t: [] } : { a: v.Action, v: {} }, y, arg = (place(st).data ? DATA : ACT)[v.Action] || [];
    arg.forEach(function (g) { if (g[1] === "pick") { x.v[g[0]] = g[3] || (typeof g[2] === "function" ? "" : g[2][0]); } }); if (v.Action === "CreateRecord") { x.t = []; }
    if (m) { y = all(st).filter(function (z) { return z.p === m[1]; })[0].x; l = m[2] === "Else" ? (y.e = y.e || []) : y.t; }
    l.push(x); Lab.pickWho = "Action " + all(st).filter(function (z) { return z.x === x; })[0].p; Lab.lastPlace = v.Place;
    return v.Action + " is in the macro. Fill in its arguments under the list.";
  } });
  cmd("delact", "Delete Action", "del", { on: function (st) { return all(st).length > 0; }, f: function (st) { return [{ k: "Action", t: "pick", o: all(st).map(function (y) { return y.p; }), note: all(st).map(function (y) { return y.p + ": " + y.x.a; }).join(", ") }]; }, go: function (st, v) { var y = all(st).filter(function (z) { return z.p === v.Action; })[0]; y.l.splice(y.i, 1); return y.x.a + " is gone."; } });
  cmd("moveact", "Move Action", "order", { on: function (st) { return all(st).length > 1; }, f: function (st) { return [{ k: "Action", t: "pick", o: all(st).map(function (y) { return y.p; }), note: all(st).map(function (y) { return y.p + ": " + y.x.a; }).join(", ") }, { k: "Direction", t: "pick", o: ["Up", "Down"] }]; }, go: function (st, v) { var y = all(st).filter(function (z) { return z.p === v.Action; })[0], to = y.i + (v.Direction === "Up" ? -1 : 1); if (to < 0 || to >= y.l.length) { return bad("It cannot move further."); } y.l.splice(to, 0, y.l.splice(y.i, 1)[0]); return y.x.a + " moved " + v.Direction.toLowerCase() + "."; } });
  cmd("savem", "Save As", "copy", { on: Lab.on("M"), f: function (st) { return [{ k: "Name", t: "text", v: /^Macro\d+$/.test(Lab.cur(st, "M").n) ? "" : Lab.cur(st, "M").n }]; }, go: function (st, v) { var n = v.Name.trim(); if (!n) { return bad("Type a name."); } if (Lab.get(st, "M:" + n) && !same(n, Lab.cur(st, "M").n)) { return bad("There is already a macro with the name " + n + "."); } Lab.rename(st, st.act, n); return "The macro is saved as " + n + "."; } });
  cmd("runm", "Run Macro", "run", { on: Lab.on("M"), tip: "Macro Design > Tools > Run (!)", go: function (st) { var m = Lab.cur(st, "M"), r; if (!m.a.length) { return bad("The macro is empty."); } r = Lab.act(st, function () { return start(st, m.a, {}); }); Lab.did(st, "runmacro", { n: m.n }); return r.bad ? { bad: r.bad, keep: !!st.step } : Lab.lastSaid || "The macro ran."; } });
  function target(st) { var f = Lab.cur(st, "F"); return f ? ["Form"].concat(f.c.filter(function (c) { return c.k !== "label" && c.k !== "image"; }).map(function (c) { return c.n; })) : []; }
  cmd("event", "Build Event", "wizard", { on: function (st) { return Lab.on("F", ["layout"])(st) && !open(st); }, tip: "Property Sheet > Event > the button with three dots > Macro Builder", f: function (st) { return [{ k: "Control", t: "pick", o: target(st) }, { k: "Event", t: "pick", o: CEV.concat(FEV.slice(0, 3)), note: "On Click is for a button. On Open, On Load and On Current are for the form." }]; }, go: function (st, v) { var f = Lab.cur(st, "F"), o = v.Control === "Form" ? f : Lab.ctl(f, v.Control); if ((v.Control === "Form" ? FEV : CEV).indexOf(v.Event) < 0) { return bad((v.Control === "Form" ? "The form" : v.Control) + " does not have the event " + v.Event + " here."); } o.ev = o.ev || {}; if (!o.ev[v.Event] || !o.ev[v.Event].m) { o.ev[v.Event] = { m: [] }; } st.mac = { id: st.act, c: v.Control === "Form" ? "" : v.Control, e: v.Event }; return "The Macro Builder is open for " + v.Control + ", " + v.Event + "."; } });
  cmd("datamacro", "Data Macro", "bolt", { on: function (st) { return Lab.on("T", ["data"])(st) && !open(st); }, tip: "Table > Before Events or After Events", f: function () { return [{ k: "Event", t: "pick", o: TEV }]; }, go: function (st, v) { var t = Lab.cur(st, "T"); t.ev = t.ev || {}; t.ev[v.Event] = t.ev[v.Event] || []; st.mac = { id: st.act, c: "", e: v.Event }; return "The Macro Builder is open for the table " + t.n + ", " + v.Event + "."; } });
  cmd("endmac", "Close Macro Builder", "unfilter", { on: function (st) { return !!st.mac && open(st); }, tip: "Macro Design > Close > Close. Click Yes to save.", go: function (st) { delete st.mac; return "The macro is saved in the object. It does not show in the Navigation Pane."; } });
  cmd("reopen", "Close and Open", "undo", { tip: "Close the database, and open it again", go: function (st) { var m = Lab.get(st, "M:AutoExec"), r; delete st.mac; st.tabs = []; st.act = ""; st.fr = {}; st.tv = {}; Lab.did(st, "reopen", {}); if (Lab.reopened) { Lab.reopened(st); } r = m ? Lab.act(st, function () { return start(st, m.a, {}); }) : {}; return r.bad ? { bad: r.bad, keep: true } : "The database closed and opened again." + (m ? " AutoExec ran." : ""); } });
  cmd("single", "Single Step", "order", { on: Lab.on("M"), lit: function (st) { return !!st.step; }, tip: "Macro Design > Tools > Single Step", go: function (st) { if (st.step) { delete st.step; delete st.trace; } else { st.step = true; } return st.step ? "Single Step is on. Run the macro, and read what each step does." : "Single Step is off."; } });

  Lab.SHEET.push(function (st) {
    var p = place(st), D = p && p.data ? DATA : ACT;
    if (!p) { return null; }
    return walk(p.l, "", []).map(function (y) {
      var x = y.x;
      if (x.a === "If") { return { id: "Action " + y.p, name: "Arguments", p: [{ k: "Condition", t: "text", wide: true, v: x.c, set: function (v) { var r = v ? S.parseExpr(v.replace(/^=/, "")) : {}; if (r.bad) { return r.bad; } x.c = v; return ""; } }] }; }
      return { id: "Action " + y.p, name: "Arguments", p: (D[x.a] || []).map(function (a) { return { k: a[0], t: a[1], wide: a[1] === "text" && !/^(Name|Control Name|Title|Object Name|Offset|Error Number|Macro Name)$/.test(a[0]), o: typeof a[2] === "function" ? a[2](st) : a[2], v: (x.v || {})[a[0]] || "", set: function (v) { x.v = x.v || {}; if (v === "") { delete x.v[a[0]]; } else { x.v[a[0]] = v; } return ""; } }; }), note: (D[x.a] || []).length ? "" : "This action has no arguments." };
    });
  });
  function cards(l, pre) {
    return '<ol class="acx-acts">' + l.map(function (x, i) {
      var p = pre + (i + 1), h = '<button type="button" class="acx-act' + (x.a === "Comment" ? " is-note" : "") + '" data-who="Action ' + p + '"><span class="acx-actno">' + p + "</span> ";
      if (x.a === "If") { return "<li>" + h + "<b>If</b> " + esc(x.c || "(no condition yet)") + " <b>Then</b></button>" + cards(x.t || [], p + ".") + (x.e ? '<p class="acx-else"><b>Else</b></p>' + cards(x.e, p + ".E") : "") + '<p class="acx-else"><b>End If</b></p></li>'; }
      if (x.a === "Comment") { return "<li>" + h + "/* " + esc((x.v || {}).Text) + " */</button></li>"; }
      return "<li>" + h + "<b>" + x.a + "</b>" + Object.keys(x.v || {}).filter(function (k) { return x.v[k] && !(k === "Beep" || k === "Type" && x.v[k] === "None" || k === "View" && /^(Form|Report)$/.test(x.v[k])); }).map(function (k) { return "<br><small>" + esc(k) + "</small> " + esc(x.v[k]); }).join("") + "</button>" + (x.t ? cards(x.t, p + ".") + '<p class="acx-else"><b>End CreateRecord</b></p>' : "") + "</li>";
    }).join("") + "</ol>" + (l.length ? "" : '<p class="acx-more">No actions here yet.</p>');
  }
  function builder(st) { var p = place(st); return '<p class="acx-note"><strong>Macro Builder:</strong> ' + esc(p.words) + (p.data ? " (data macro)" : "") + "</p>" + cards(p.l, ""); }
  Lab.draw.M = builder;
  ["F", "T"].forEach(function (k) { var old = Lab.draw[k]; Lab.draw[k] = function (st) { return st.mac && place(st) ? builder(st) : old ? old(st) : Lab.tableView(st); }; });
  Lab.under = (function (next) { return function (st) { return (st.say || []).map(function (m) { return '<div class="acx-msg" role="alertdialog" aria-label="Message box"><p class="acx-msgt">' + esc(m.t) + '</p><p class="acx-msgm">' + (m.k && m.k !== "None" ? '<b class="acx-msgi">' + ({ Critical: "\u2716", "Warning?": "?", "Warning!": "!", Information: "i" }[m.k] || "") + "</b> " : "") + esc(m.m) + "</p></div>"; }).join("") + (st.trace ? '<div class="acx-trace"><p><strong>' + (st.trt || "Single Step") + '</strong></p><ol>' + st.trace.map(function (t) { return "<li" + (/^Error/.test(t) ? ' class="is-err"' : "") + ">" + esc(t) + "</li>"; }).join("") + "</ol></div>" : "") + (next ? next(st) : ""); }; }(Lab.under));

  var EVS = Lab.events;
  Lab.events = function (st, f, c) {   // the event properties in the Property Sheet of a form
    var o = c || f, l = c ? (c.k === "button" ? ["On Click"] : ["Before Update", "After Update"]) : FEV;
    if (!Lab.has("event") && !Lab.has("codeview")) { return []; }
    return l.map(function (e) { var h = (o.ev || {})[e], v = !h ? "" : h.r ? h.r : h.v ? "[Event Procedure]" : "[Embedded Macro]"; return { k: e, t: "pick", v: v, o: ["", "[Embedded Macro]"].concat(Lab.has("codeview") ? ["[Event Procedure]"] : [], st.M.map(function (m) { return m.n; })), set: function (n) { o.ev = o.ev || {}; if (!n) { delete o.ev[e]; } else if (n === "[Event Procedure]") { o.ev[e] = { v: 1 }; } else if (n === "[Embedded Macro]") { if (!h || !h.m) { return "Click Build Event to make an embedded macro."; } } else { o.ev[e] = { r: n }; } return ""; } }; }).concat(EVS ? EVS(st, f, c) : []);
  };
  Lab.CHECK.x_form = function (c, st) { var f = Lab.get(st, "F:" + c.name), l, i, g; if (!f || st.tabs.indexOf("F:" + f.n) < 0) { return [false, c.name + " is not open"]; } l = Lab.formRows(st, f); i = l.f.map(function (x) { return x.n.toLowerCase(); }).indexOf(c.field.toLowerCase()); g = l.r.map(function (r) { return S.show(l.f[i].t, r[i]); }).join(", "); return [g === c.is, l.r.length > 6 ? "all " + l.r.length + " records" : g || "no records"]; };   // the records that an open form shows: "field" of each one

  Object.assign(Lab, { runActions: start, say: said, lit: lit, inlineForms: cond, macroPlace: place });
}());
