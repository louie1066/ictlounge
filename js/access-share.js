/* Access Expert: files and folders, linked back ends, two people, security, indexes and care (Sections 8 to 10). On top of js/access-expert.js and the other files of this course.

   "lab": {"disk": {"me": "boiler-care.accdb", "at": "Ana's PC", "v": 1,            the file that is open now, and its version number
                    "places": ["Ana's PC", "Ben's PC", "Office server", "OneDrive"],  the folders of the File Explorer. It shows when no object is open, or after "[File Explorer]"
                    "files": [{"n": "boiler-care_be.accdb", "at": "Office server", "v": 1, "mb": 4, "web": true, "macros": true}],
                    "rights": {"Office server": {"Office": "Change"}}, "groups": ["Office", "Engineers"]},
           "people": true (Ana and Ben each have their own windows, but the same tables), "next": [{"say": "...", "drop": {"n", "at"}, "to": "...", "sql": ["UPDATE ..."]}] what the button "Next Day" does,
           "big": {"Jobs": [40000, 4]} "Count Records Read" says 40,000 records, and 4 for each record of the answer}
   A linked table: "link": "access", "file": "boiler-care_be.accdb", "place": "Office server" in "tables".
   Lines: "[Split Database: File name = boiler-care_be.accdb; Save in = Office server]", "[Linked Table Manager: Do = Relink; Tables = Jobs, Customers; New place = Office server]", "[Move File: File = a.accdb (Ana's PC); To = Office server]", "[Copy File: ...]",
     "[Make ACCDE: File name = a.accde; Save in = Office server]", "[Open File: File = a.accde (Ana's PC)]", "[Save a New Version]", "[Ana's Computer]", "[Ben's Computer]", "Form: Record Locks = Edited Record", "[Save Record] and answer: Drop Changes",
     "[Let Both Work]", "[Folder Rights: Place = ...; Group = ...; Right = Change]", "[Open Exclusive]", "[Encrypt with Password: Password = ...; Verify = ...]", "[Add Trusted Location: Place = ...]", "[Enable Content]", "[Current Database Options: ...]", "[Close and Open]", "[Open with Shift]",
     "[Count Records Read]", "[Performance Analyzer: Objects = ...]", "[Compact and Repair Database]", "[Database Documenter: Object = ...]", "[Object Dependencies: Object = ...]", "[Restore Table: Backup = ...; Table = ...]", "[Next Day]".
   State: st.K = {me, at, v, places, files, rights, mode ("accde"), trust: [], ex, on: {settings that work now}, op: {settings for the next start}, bar}. st.U = {who, o: {Ben: his windows}}. st.rep = {t, l}: a report under the window.
   Checks: x_file {"n": "a.accde", "at": "Ben's PC", "v": 2, "pw": true, "gone": true}: a file is in a place. x_right {"place", "group", "is"}. */
(function () {
  "use strict";
  var node = typeof window === "undefined", Lab = node ? require("./access-expert.js") : window.AccessLab, S = Lab.S, same = Lab.same, bad = Lab.bad, cmd = Lab.cmd, esc = Lab.esc, low = Lab.low;
  var PATH = { "Ana's PC": "C:\\Database", "Ben's PC": "C:\\Database", "Office server": "\\\\OFFICE\\Database", "OneDrive": "OneDrive\\Database", "USB stick": "E:\\", "New server": "\\\\NEWOFFICE\\Database", "Downloads": "C:\\Users\\Ana\\Downloads", "Backup disk": "F:\\Backups", "Office PC": "C:\\Work", "Reports folder": "\\\\OFFICE\\Reports" };
  function K(st) { return st.K; }
  function on(p) { return (p === "Downloads" ? "in " : /server|disk|stick/i.test(p) ? "on the " : /folder/i.test(p) ? "in the " : "on ") + p; }   // "on the Office server"
  function path(p) { return PATH[p] || p; }
  function hash(s) { var h = 7, i; for (i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) >>> 0; } return h; }
  function nm(f) { return f.n + " (" + f.at + ")"; }
  function file(st, n, at) { return K(st).files.filter(function (f) { return same(f.n, n) && same(f.at, at); })[0] || null; }
  function named(st, s) { return K(st).files.filter(function (f) { return same(nm(f), s); })[0] || null; }
  function me(st) { return file(st, K(st).me, K(st).at); }
  function front(f) { return !/_be\.accdb$/i.test(f.n) && !f.bk; }
  function links(st) { return st.T.filter(function (t) { return t.link === "access"; }); }
  function test(st) {   // which linked tables find their file
    if (!st.K) { return; }
    links(st).forEach(function (t) { var f = file(st, t.file, t.place), p = path(t.place) + "\\" + t.file; if (!f) { t.gone = p; t.miss = "Could not find file '" + p + "'."; } else if (f.pw && t.pw !== f.pw) { t.gone = p; t.miss = "Not a valid password. The back end has a password now. Link its tables again, with the password."; } else { delete t.gone; delete t.miss; } });
  }
  function put(st, f) { var o = file(st, f.n, f.at); if (o) { K(st).files.splice(K(st).files.indexOf(o), 1); } K(st).files.push(f); return !!o; }
  Lab.READ.push(function (st, base) {
    var d = Lab.spec().disk;
    if (d) {
      st.K = { me: d.me, at: d.at, places: d.places.slice(), files: Lab.copy(d.files || []), rights: Lab.copy(d.rights || {}), trust: [], on: {}, op: {} };
      if (d.me && !file(st, d.me, d.at)) { st.K.files.unshift({ n: d.me, at: d.at, v: d.v || 1 }); if (d.mb) { st.K.files[0].mb = d.mb; } }
      (base.tables || []).forEach(function (t) { if (t.place) { Lab.tab(st, t.name).place = t.place; } });
      if (d.bar) { st.K.bar = d.bar; }
      test(st);
    }
    if (Lab.spec().people) { st.U = { who: "Ana", o: { Ben: { act: "", view: "", tabs: [], fr: {} } } }; }
  });

  /* ---------- The File Explorer ---------- */
  Lab.home = function (st) {
    var k = st.K, open = {};
    if (!k) { return ""; }
    links(st).forEach(function (t) { if (!t.gone) { open[low(t.file + "|" + t.place)] = 1; } });
    return bar(st) + '<div class="acx-disk">' + k.places.map(function (p) {
      var r = k.rights[p], l = k.files.filter(function (f) { return same(f.at, p); });
      return '<section class="acx-place"><p class="acx-placehead"><strong>' + esc(p) + "</strong><span>" + esc(path(p)) + (k.trust.indexOf(p) >= 0 ? " \u00b7 trusted location" : "") + "</span></p>" + (r ? '<p class="acx-rights">' + Object.keys(r).map(function (g) { return esc(g) + ": <strong>" + esc(r[g]) + "</strong>"; }).join("<br>") + "</p>" : "") + (l.length ? "<ul>" + l.map(function (f) {
        var on = same(f.n, k.me) && same(f.at, k.at), be = open[low(f.n + "|" + f.at)];
        return '<li class="' + (on ? "is-on" : "") + '"><strong>' + esc(f.n) + "</strong><span>" + [on ? "open now" : "", f.v ? "version " + f.v : "", f.mb ? f.mb + " MB" : "", f.pw ? "password" : "", f.web ? "from the internet" : "", f.note || ""].filter(Boolean).join(", ") + "</span></li>" + (be ? '<li class="is-lock"><strong>' + esc(f.n.replace(/\.accdb$/i, ".laccdb")) + "</strong><span>lock file: somebody has the tables open</span></li>" : "");
      }).join("") + "</ul>" : '<p class="acx-nofile">No files</p>') + "</section>";
    }).join("") + "</div>";
  };
  function bar(st) {
    var k = st.K, b = k && k.bar;
    return b === "block" ? '<p class="acx-bar is-red"><strong>SECURITY RISK</strong> Microsoft has blocked macros from running because the source of this file is untrusted.</p>' : b === "warn" ? '<p class="acx-bar"><strong>SECURITY WARNING</strong> Some active content has been disabled.' + (Lab.has("enable") ? ' <button type="button" class="acc-rec" data-cmd="enable">Enable Content</button>' : "") + "</p>" : "";
  }
  cmd("disk", "File Explorer", "form", { on: function (st) { return !!st.K && !!st.act; }, tip: "Windows + E", go: function (st) { st.act = ""; delete st.cod; return "These are the folders and the files."; } });
  function pickF(st, t, fn) { return { k: "File", t: "pick", o: K(st).files.filter(fn || function () { return true; }).map(nm) }; }
  function places(st, k) { return { k: k, t: "pick", o: K(st).places }; }
  cmd("movefile", "Move File", "link", { tip: "In Windows: Cut, and then Paste", f: function (st) { return [pickF(st), places(st, "To")]; }, go: function (st, v) {
    var f = named(st, v.File), was = f.at; if (same(f.at, v.To)) { return bad("The file is there already."); } if (file(st, f.n, v.To)) { return bad("There is already a file with this name " + on(v.To) + "."); }
    if (same(f.n, K(st).me) && same(was, K(st).at)) { K(st).at = v.To; } f.at = v.To; test(st); Lab.did(st, "move", { n: f.n, to: v.To });
    return f.n + " is " + on(v.To) + " now." + (links(st).some(function (t) { return t.gone && same(t.file, f.n); }) ? " The linked tables still look for it " + on(was) + "." : "");
  } });
  cmd("copyfile", "Copy File", "copy", { tip: "In Windows: Copy, and then Paste", f: function (st) { return [pickF(st), places(st, "To")]; }, go: function (st, v) {
    var f = named(st, v.File), c, old; if (same(f.at, v.To)) { return bad("Choose another place."); } c = Lab.copy(f); c.at = v.To; delete c.web; old = put(st, c); test(st); Lab.did(st, "copy", { n: f.n, to: v.To });
    return "A copy of " + f.n + " is " + on(v.To) + " now." + (old ? " It took the place of the old file." : "");
  } });
  cmd("openfile", "Open File", "table", { tip: "File > Open", f: function (st) { return [pickF(st, "", front)]; }, go: function (st, v) {
    var f = named(st, v.File), k = K(st); k.me = f.n; k.at = f.at; if (/\.accde$/i.test(f.n)) { k.mode = "accde"; } else { delete k.mode; } delete k.ex; delete k.bar; k.on = {};
    st.tabs = []; st.act = ""; st.fr = {}; delete st.cod; delete st.mac;
    if (f.macros && k.trust.indexOf(f.at) < 0 && !f.ok) { k.bar = f.web ? "block" : "warn"; }
    Lab.did(st, "openfile", { n: f.n, at: f.at, bar: k.bar || "" });
    return f.n + " is open." + (k.bar ? " Look at the bar over the window." : "") + (k.mode ? " In an ACCDE file, nobody can change the forms, reports or code." : "");
  } });
  cmd("newver", "Save a New Version", "add", { on: function (st) { return st.K && !st.K.mode; }, tip: "Change the version number on your start form, and save", go: function (st) { var f = me(st); f.v = (f.v || 1) + 1; Lab.did(st, "newver", { v: f.v }); return f.n + " is version " + f.v + " now. Your colleagues still have their old copies."; } });

  /* ---------- Split, link, ACCDE ---------- */
  cmd("split", "Split Database", "wizard", { tip: "Database Tools > Move Data > Access Database > Split Database", ok: "Split", f: function (st) { return [{ k: "File name", t: "text", v: K(st).me.replace(/\.accdb$/i, "_be.accdb") }, places(st, "Save in")]; }, go: function (st, v) {
    var l = st.T.filter(function (t) { return !t.link; }), n = v["File name"].trim(), f;
    if (!l.length) { return bad("There are no tables to move. This file has only linked tables."); }
    if (!/\.accdb$/i.test(n)) { return bad("The name must end in .accdb."); }
    if (same(n, K(st).me)) { return bad("The back end needs its own name, such as boiler-care_be.accdb."); }
    f = { n: n, at: v["Save in"], v: 0 }; put(st, f); l.forEach(function (t) { t.link = "access"; t.file = n; t.place = f.at; }); test(st); Lab.did(st, "split", { n: n, at: f.at });
    return "Database successfully split. " + Lab.s1(l.length, "table") + " moved to " + n + ", and this file has links to them.";
  } });
  cmd("ltm", "Linked Table Manager", "link", { on: function (st) { return links(st).length > 0; }, tip: "External Data > Import & Link > Linked Table Manager", f: function (st) {
    var x = [{ k: "Do", t: "pick", o: ["Refresh", "Relink"], note: "Refresh tests the links. Relink gives them a new place." }, { k: "Tables", t: "ticks", o: links(st).map(function (t) { return [t.n, t.n + " \u2192 " + path(t.place) + "\\" + t.file + (t.gone ? " (failed)" : "")]; }) }, places(st, "New place")];
    if (Lab.has("encrypt")) { x.push({ k: "Database password", t: "secret", note: "Only for a file with a password. Never type one of your real passwords here." }); } return x;
  }, go: function (st, v) {
    var l = links(st).filter(function (t) { return v.Tables.indexOf(t.n) >= 0; }), f, no;
    if (!l.length) { return bad("Tick the tables first."); }
    if (v.Do === "Refresh") { no = l.filter(function (t) { return t.gone; }); Lab.did(st, "refresh", { bad: no.length }); return no.length ? { bad: "Failed: " + no.map(function (t) { return t.n; }).join(", ") + ". " + no[0].miss, keep: true } : "All the links work."; }
    f = file(st, l[0].file, v["New place"]); if (!f) { return bad("'" + path(v["New place"]) + "\\" + l[0].file + "' is not there. Choose the place where the back end is now."); }
    if (f.pw && hash(v["Database password"] || "") !== f.pw) { return bad("Not a valid password."); }
    l.forEach(function (t) { t.place = f.at; if (f.pw) { t.pw = f.pw; } else { delete t.pw; } }); test(st); Lab.did(st, "relink", { at: f.at, n: l.length }); return Lab.s1(l.length, "table") + " linked to " + path(f.at) + "\\" + f.n + ".";
  } });
  cmd("accde", "Make ACCDE", "lock", { on: function (st) { return st.K && !st.K.mode; }, tip: "File > Save As > Make ACCDE", ok: "Save", f: function (st) { return [{ k: "File name", t: "text", v: K(st).me.replace(/\.accdb$/i, ".accde") }, places(st, "Save in")]; }, go: function (st, v) {
    var n = v["File name"].trim(), f = me(st), old; if (!/\.accde$/i.test(n)) { return bad("The name must end in .accde."); }
    old = put(st, { n: n, at: v["Save in"], v: f.v, macros: f.macros }); Lab.did(st, "accde", { n: n }); return n + " is " + on(v["Save in"]) + (old ? ". It took the place of the old one" : "") + ". Keep your .accdb file: you can change only that one.";
  } });
  // an ACCDE file has no design
  function shut(st) { return st.K && st.K.mode === "accde" ? "This command isn't available in an ACCDE file. Open the .accdb file to change the design." : ""; }
  [["F", 1], ["R", 1]].forEach(function (x) { var v = Lab.VIEW[x[0]][x[1]], next = v[2]; v[2] = function (st) { return shut(st) || next && next(st) || ""; }; });
  ["builder", "codeview", "newmod", "newmacro", "event"].forEach(function (k) { var c = Lab.CMD[k], next = c.on; c.on = function (st) { return !shut(st) && (!next || next(st)); }; });
  Lab.DOER.push(function (st, l) { var m = /^\[Open (.+)\]$/.exec(l), id = m && Lab.idOf(st, m[1]); if (id && shut(st) && /^[CM]/.test(id)) { return bad(shut(st)); } if (id && st.K && st.K.bar && id.charAt(0) === "M") { return bad("The macros of this file are switched off."); } return null; });

  /* ---------- Two people ---------- */
  var OWN = ["act", "view", "tabs", "fr", "say", "tv", "clip"];
  function swap(st, who) { var u = st.U, was = u.who, o = {}; OWN.forEach(function (k) { if (st[k] !== undefined) { o[k] = st[k]; } delete st[k]; }); u.o[was] = o; Object.assign(st, { act: "", view: "", tabs: [], fr: {} }, u.o[who]); delete u.o[who]; u.who = who; delete st.cod; Lab.did(st, "person", { who: who }); return "You are at " + who + "'s computer now."; }
  ["Ana", "Ben"].forEach(function (n) { cmd("pc" + n, n + "'s Computer", "form", { on: function (st) { return !!st.U; }, lit: function (st) { return st.U.who === n; }, tip: "The same tables, on the computer of " + n, go: function (st) { return st.U.who === n ? "You are at " + n + "'s computer already." : swap(st, n); } }); });
  function rowKey(w) { return w.l.t ? w.l.t.n + "|" + w.r.src : ""; }
  Lab.begin = function (st, f, w) {   // before the first change of a record. -> a message when it is locked
    var other, no = "", x = st.fr[f.n];
    if (!st.U || w.i < 0) { return ""; }
    other = Object.keys(st.U.o)[0];
    Object.keys(st.U.o[other].fr || {}).forEach(function (n) { var y = st.U.o[other].fr[n], g = Lab.get(st, "F:" + n), lock = g && (g.lock || "No Locks"); if (!g || !w.l.t || !same(g.of, w.l.t.n)) { return; } if (lock === "All Records" && st.U.o[other].tabs.indexOf("F:" + g.n) >= 0 || lock === "Edited Record" && Object.keys(y.d || {}).length && y.key === rowKey(w)) { no = "This record is locked: " + other + " is editing it. Wait, and try again."; } });
    if (no) { Lab.did(st, "locked", { who: st.U.who }); st.lockhit = (st.lockhit || 0) + 1; return no; }
    x.b = JSON.stringify(w.r); x.key = rowKey(w); return "";
  };
  Lab.clash = function (st, f, w) {   // just before a record is saved. -> "drop", or nothing
    var x = st.fr[f.n], a;
    if (!st.U || w.i < 0 || !x.b || x.b === JSON.stringify(w.r)) { return ""; }
    a = Lab.ask(["Save Record", "Copy to Clipboard", "Drop Changes"], "Write Conflict: This record has been changed by another user since you started editing it. If you save the record, you will overwrite the changes the other user made.");
    Lab.dropped = a !== "Save Record"; Lab.did(st, "conflict", { a: a }); if (a === "Copy to Clipboard") { st.clip = JSON.stringify(x.d); }
    return a === "Save Record" ? "" : "drop";
  };
  Lab.formMore = function (st, f) { return Lab.has("locks") ? [{ k: "Record Locks", t: "pick", o: ["No Locks", "All Records", "Edited Record"], v: f.lock || "No Locks", set: function (v) { if (v === "No Locks") { delete f.lock; } else { f.lock = v; } return ""; } }] : []; };
  cmd("locks", "Record Locks", "lock", { on: function () { return false; }, go: function () { return ""; } });   // the tool that shows the property Record Locks
  cmd("both", "Let Both Work", "run", { on: function (st) { return !!st.K && !st.act; }, tip: "Ana and Ben each add one job at the same time", go: function (st) {
    var t = links(st)[0], f, r;
    if (!t) { r = "alone"; Lab.did(st, "both", { r: r }); return { bad: "The tables are inside the file " + on(K(st).at) + ". Ben has no way to reach them. Split the database first.", keep: true }; }
    if (t.gone) { return { bad: "Nobody can work. " + t.miss, keep: true }; }
    f = file(st, t.file, t.place);
    r = f.at === "OneDrive" ? "two" : /PC$/.test(f.at) ? "off" : f.at === "USB stick" ? "stick" : "ok";
    if (r === "two") { put(st, { n: f.n.replace(/\.accdb$/i, "-BEN-PC.accdb"), at: "OneDrive", note: "only Ben's job is in it" }); f.note = "only Ana's job is in it"; }
    Lab.did(st, "both", { r: r });
    return r === "ok" ? "Both new jobs are in the back end. Ana and Ben see each other's work." : { bad: r === "two" ? "OneDrive made two files. Ana's job is in one of them, and Ben's job is in the other one. Nobody has all the data." : r === "stick" ? "The USB stick is in Ana's computer. Ben cannot work." : "It works only while this computer is on. In the evening it is off, and nobody can work.", keep: true };
  } });
  cmd("next", "Next Day", "clock", { on: function (st) { return (Lab.spec().next || []).length > (st.day || 0); }, tip: "See what happens at work tomorrow", go: function (st) {
    var e = Lab.spec().next[st.day || 0], f; st.day = (st.day || 0) + 1;
    if (e.drop) { f = file(st, e.drop.n, e.drop.at); if (f) { if (e.to) { f.at = e.to; } else { st.K.files.splice(st.K.files.indexOf(f), 1); } } }
    if (e.place) { st.K.places = st.K.places.map(function (p) { return p === e.place[0] ? e.place[1] : p; }); st.K.files.forEach(function (y) { if (y.at === e.place[0]) { y.at = e.place[1]; } }); }
    (e.sql || []).forEach(function (q) { var r = S.run(q, { T: st.T, Q: st.Q, today: Lab.spec().today }); if (r.go) { r.go(); } });
    test(st); Lab.did(st, "day", { n: st.day }); return e.say;
  } });

  /* ---------- Security ---------- */
  cmd("rights", "Folder Rights", "lock", { on: function (st) { return !!st.K && !st.act; }, tip: "Windows: right-click the folder > Properties > Security", f: function (st) { return [places(st, "Place"), { k: "Group", t: "pick", o: Lab.spec().disk.groups || [] }, { k: "Right", t: "pick", o: ["No access", "Read", "Change"], note: "Change means: read, write and delete files." }]; }, go: function (st, v) { K(st).rights[v.Place] = K(st).rights[v.Place] || {}; K(st).rights[v.Place][v.Group] = v.Right; Lab.did(st, "rights", v); return v.Group + " in " + v.Place + ": " + v.Right + "."; } });
  cmd("exclusive", "Open Exclusive", "table", { on: function (st) { return st.K && !st.K.ex; }, tip: "File > Open > Browse > the arrow next to Open > Open Exclusive", f: function (st) { return [pickF(st, "", function (f) { return !/\.accde$/i.test(f.n) && !f.bk; })]; }, go: function (st, v) { var f = named(st, v.File); K(st).ex = nm(f); Lab.did(st, "exclusive", { n: f.n }); return f.n + " is open only for you. Nobody else can open it now."; } });
  cmd("encrypt", "Encrypt with Password", "lock", { on: function (st) { return !!st.K; }, tip: "File > Info > Encrypt with Password", f: function () { return [{ k: "Password", t: "secret", note: "Type a word for practice, not one of your real passwords." }, { k: "Verify", t: "secret" }]; }, go: function (st, v) {
    var f = K(st).ex && named(st, K(st).ex);
    if (!f) { return bad("You must have the database open for exclusive use to set or remove the database password."); }
    if (v.Password.length < 12) { return bad("On this page, use 12 characters or more. A long password is hard to guess."); }
    if (v.Password !== v.Verify) { return bad("The two passwords are not the same."); }
    f.pw = hash(v.Password); delete K(st).ex; test(st); Lab.did(st, "encrypt", { n: f.n }); return f.n + " has a password now. On this page we only show the steps: no real file was encrypted.";
  } });
  cmd("trust", "Add Trusted Location", "add", { on: function (st) { return !!st.K; }, tip: "File > Options > Trust Center > Trust Center Settings > Trusted Locations", f: function (st) { return [places(st, "Place"), { k: "Allow Trusted Locations on my network", t: "yes" }]; }, go: function (st, v) { var k = K(st); if (/server/i.test(v.Place) && !v["Allow Trusted Locations on my network"]) { return bad("The path you entered is on a network. Access does not allow this until you tick the box."); } if (k.trust.indexOf(v.Place) < 0) { k.trust.push(v.Place); } Lab.did(st, "trust", { at: v.Place }); return path(v.Place) + " is a trusted location now. Files that you open from there can run their macros and code at once."; } });
  cmd("enable", "Enable Content", "run", { on: function (st) { return st.K && st.K.bar === "warn"; }, tip: "Click it only when you know the file and who made it", go: function (st) { delete st.K.bar; me(st).ok = true; Lab.did(st, "enable", { n: st.K.me }); return "The macros and the code of " + st.K.me + " can run now."; } });
  var OPT = ["Application Title", "Display Form", "Display Navigation Pane", "Use Access Special Keys", "Allow Full Menus"];
  cmd("options", "Current Database Options", "design", { on: function (st) { return !!st.K; }, tip: "File > Options > Current Database", f: function (st) { var o = K(st).op; return OPT.map(function (n, i) { return i === 0 ? { k: n, t: "text", v: o[n] || "" } : i === 1 ? { k: n, t: "pick", o: [""].concat(st.F.map(function (f) { return f.n; })), v: o[n] || "" } : { k: n, t: "yes", v: o[n] !== false }; }); }, go: function (st, v) { K(st).op = v; Lab.did(st, "options", {}); return "You must close and reopen the current database for these options to take effect."; } });
  Lab.reopened = function (st, shift) { var k = st.K, o; if (!k) { return; } k.on = shift ? {} : Lab.copy(k.op); o = k.on; if (o["Display Form"]) { Lab.openForm(st, o["Display Form"]); } };
  cmd("shift", "Open with Shift", "undo", { on: function (st) { return !!st.K; }, tip: "Hold down Shift while the file opens", go: function (st) { st.tabs = []; st.act = ""; st.fr = {}; Lab.reopened(st, true); Lab.did(st, "shift", {}); return "The file opened, and the startup options did not work. Everybody who knows the Shift key can do this."; } });

  /* ---------- Speed and care ---------- */
  Lab.under = (function (next) { return function (st) { return (next ? next(st) : "") + (st.rep ? '<div class="acx-imm"><p><strong>' + esc(st.rep.t) + "</strong></p><ul>" + st.rep.l.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul></div>" : ""); }; }(Lab.under));
  function indexed(t, i) { var f = t.f[i]; return !!(f.ix && !/^no$/i.test(f.ix)) || !!t.k && same(t.k.split(";")[0], f.n) || /^(id|key|code|num)|(id|key|code|num)$/i.test(f.n); }   // Access makes an index for the key and for these names by itself
  function uses(q, st) {   // the fields of the conditions and joins of a query -> [{t, i, how: "find" or "all"}]
    var out = [], from = [];
    function src(s) { if (!s) { return; } if (Array.isArray(s)) { s.forEach(src); return; } if (s.k === "tab") { var t = Lab.tab(st, s.n); if (t) { from.push({ a: s.as || s.n, t: t }); } } else { src(s.a); src(s.b); src(s.l); src(s.r); if (s.on) { walk(s.on, true); } } }
    function find(x) { var r = null; from.forEach(function (y) { if (!r && (!x.t || same(x.t, y.a)) && Lab.fld(y.t, x.n) >= 0) { r = { t: y.t, i: Lab.fld(y.t, x.n) }; } }); return r; }
    function add(x, how) { var r = find(x); if (r) { r.how = how; out.push(r); } }
    function walk(x, join) {
      if (!x || typeof x !== "object") { return; }
      if (x.k === "and" || x.k === "or") { walk(x.a, join); walk(x.b, join); return; }
      if (x.k === "cmp" && x.o !== "<>") { if (x.a.k === "f") { add(x.a, "find"); } else { walk(x.a); } if (x.b.k === "f") { add(x.b, "find"); } return; }
      if (x.k === "between" && x.a.k === "f") { add(x.a, "find"); return; }
      if (x.k === "like" && x.a.k === "f") { add(x.a, /^[*?#\[]/.test(String(x.b.v)) ? "all" : "find"); return; }
      if (x.k === "f") { add(x, "all"); return; }
      Object.keys(x).forEach(function (k) { if (k !== "at") { if (Array.isArray(x[k])) { x[k].forEach(function (y) { walk(y); }); } else { walk(x[k]); } } });
    }
    src(q.from); out.from = from; walk(q.where); return out;
  }
  Lab.reads = function (st, sql) {   // how many records Access reads to find the answer
    var q = S.parse(sql), u, t, big, r, hit;
    if (!q || q.bad || q.k !== "select") { return null; }
    u = uses(q, st); t = u.from[0] && u.from[0].t; if (!t) { return null; }
    big = [].concat((Lab.spec().big || {})[t.n] || [t.r.length, 1]); r = S.run(sql, Lab.db(st)); if (r.bad) { return null; }
    hit = u.some(function (x) { return x.t === t && x.how === "find" && indexed(t, x.i); });
    return { all: big[0], n: hit ? Math.max(1, r.r.length * (big[1] || 1)) : big[0], hit: hit };
  };
  cmd("count", "Count Records Read", "total", { on: Lab.on("Q"), tip: "Only on this page. Access does not show this number", go: function (st) { var q = Lab.cur(st, "Q"), r = Lab.reads(st, q.sql); if (!r) { return bad("Save and run the query first."); } Lab.did(st, "count", { n: q.n, hit: r.hit, reads: r.n }); return "Access reads " + r.n.toLocaleString("en-US") + " of " + r.all.toLocaleString("en-US") + " records. " + (r.hit ? "It uses an index." : "It uses no index."); } });
  cmd("perf", "Performance Analyzer", "wizard", { on: function (st) { return !!st.Q.length; }, tip: "Database Tools > Analyze > Performance Analyzer", f: function (st) { return [{ k: "Objects", t: "ticks", o: st.T.concat(st.Q).map(function (x) { return x.n; }) }]; }, go: function (st, v) {
    var l = [], seen = {}; if (!v.Objects.length) { return bad("Tick the objects first."); }
    st.Q.forEach(function (q) { var p; if (v.Objects.indexOf(q.n) < 0) { return; } p = S.parse(q.sql); if (!p || p.k !== "select") { return; } uses(p, st).forEach(function (x) { var f = x.t.f[x.i], s = "Table '" + x.t.n + "': Suggestion: Add an index to field '" + f.n + "'. It helps the query '" + q.n + "'."; if (x.how === "find" && !indexed(x.t, x.i) && !seen[x.t.n + f.n]) { seen[x.t.n + f.n] = 1; l.push(s); } }); });
    st.rep = { t: "Performance Analyzer", l: l.length ? l : ["Performance Analyzer has no suggestions to improve the objects you selected."] }; Lab.did(st, "perf", { n: l.length }); return l.length ? Lab.s1(l.length, "suggestion") + "." : "No suggestions.";
  } });
  cmd("compact", "Compact and Repair Database", "bolt", { on: function (st) { return !!st.K; }, tip: "File > Info > Compact & Repair Database", f: function (st) { return [pickF(st, "", function (f) { return !!f.mb && !f.bk; })]; }, go: function (st, v) {
    var f = named(st, v.File), was = f.mb; if (f.busy) { return bad("You attempted to open a database that is already opened exclusively by user 'Admin' on machine 'BEN-PC'. Try again when the database is available."); }
    f.mb = f.small || Math.max(1, Math.round(was / 3)); Lab.did(st, "compact", { n: f.n, was: was, mb: f.mb }); return f.n + " had " + was + " MB, and now it has " + f.mb + " MB.";
  } });
  cmd("ask", "Ask Ben to Close Access", "form", { on: function (st) { return st.K && st.K.files.some(function (f) { return f.busy; }); }, tip: "Phone him, or write a message", go: function (st) { st.K.files.forEach(function (f) { delete f.busy; }); Lab.did(st, "ask", {}); return "Ben closed Access. Nobody has the file open now."; } });
  (function () {   // Back Up Database keeps a file when there are folders
    var c = Lab.CMD.backup, next = c.go;
    c.f = function (st) { return st.K ? [places(st, "Save in")] : []; };
    c.go = function (st, v) {
      var t, n, f; if (!st.K) { return next(st, v); }
      t = links(st)[0]; n = (t && !t.gone ? t.file : K(st).me).replace(/\.accd[be]$/i, "") + "_" + (Lab.spec().today || "2027-03-01").replace(/\d\d$/, function (d) { return String(Number(d) + (st.day || 0)).padStart(2, "0"); }) + ".accdb";
      f = { n: n, at: v["Save in"], bk: true, note: "backup", snap: st.T.map(function (x) { return { n: x.n, r: Lab.copy(x.r) }; }) }; put(st, f); Lab.did(st, "backup", { n: n, at: f.at }); return "Access made the copy " + n + " " + on(f.at) + ".";
    };
  }());
  function backups(st) { return st.K ? st.K.files.filter(function (f) { return f.bk; }) : []; }
  cmd("restore", "Restore Table", "undo", { on: function (st) { return backups(st).length > 0; }, tip: "External Data > New Data Source > From Database > Access: import the table from the backup file", f: function (st) { return [{ k: "Backup", t: "pick", o: backups(st).map(nm) }, { k: "Table", t: "pick", o: st.T.map(function (t) { return t.n; }) }]; }, go: function (st, v) { var f = named(st, v.Backup), t = Lab.tab(st, v.Table), s = f.snap.filter(function (x) { return same(x.n, t.n); })[0]; if (!s) { return bad("This backup does not have the table " + t.n + "."); } t.r = Lab.copy(s.r); Lab.did(st, "restore", { n: t.n, from: f.n }); return t.n + " has the " + Lab.s1(t.r.length, "record") + " of the backup again."; } });
  cmd("testbk", "Test the Backup", "find", { on: function (st) { return backups(st).length > 0; }, tip: "Open the backup file, and count the records", f: function (st) { return [{ k: "Backup", t: "pick", o: backups(st).map(nm) }]; }, go: function (st, v) { var f = named(st, v.Backup); st.rep = { t: f.n, l: f.snap.map(function (x) { return x.n + ": " + Lab.s1(x.r.length, "record"); }) }; Lab.did(st, "testbk", { n: f.n }); return "The backup opens, and you can see its tables."; } });
  function objs(st) { return st.T.concat(st.Q, st.F, st.R).map(function (x) { return x.n; }); }
  cmd("docu", "Database Documenter", "report", { tip: "Database Tools > Analyze > Database Documenter", f: function (st) { return [{ k: "Object", t: "pick", o: objs(st) }]; }, go: function (st, v) {
    var id = Lab.idOf(st, v.Object), o = Lab.get(st, id), l;
    if (id.charAt(0) === "T") { l = o.f.map(function (f) { return f.n + ": " + Lab.TYPES[f.t] + (f.s && f.t === "text" ? " " + f.s : "") + (o.k && o.k.split(";").some(function (k) { return same(k, f.n); }) ? ", primary key" : "") + (f.ix && !/^no$/i.test(f.ix) ? ", index: " + f.ix : "") + (f.d ? ", " + f.d : ""); }).concat(st.L.filter(function (x) { return same(x[0], o.n) || same(x[2], o.n); }).map(function (x) { return "Relationship: " + x[0] + "." + x[1] + " \u2013 " + x[2] + "." + x[3]; })); } else { l = o.sql ? o.sql.split("\n").map(function (x) { return "SQL: " + x; }) : ["Record source: " + o.of].concat(o.c.map(function (c) { return "Control: " + c.n; })); }
    st.rep = { t: "Documenter: " + o.n, l: l }; Lab.did(st, "docu", { n: o.n }); return "This is the list for " + o.n + ". In Access, print it or save it as a PDF.";
  } });
  function needs(st, x) { var s = x.sql || "", l = []; if (x.of) { l.push(x.of); } st.T.concat(st.Q).forEach(function (o) { if (o !== x && l.indexOf(o.n) < 0 && new RegExp("(^|[^\\w])" + o.n.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^\\w]|$)", "i").test(s)) { l.push(o.n); } }); return l; }
  cmd("deps", "Object Dependencies", "link", { tip: "Database Tools > Relationships > Object Dependencies", f: function (st) { return [{ k: "Object", t: "pick", o: objs(st) }]; }, go: function (st, v) {
    var id = Lab.idOf(st, v.Object), o = Lab.get(st, id), up = st.Q.concat(st.F, st.R).filter(function (x) { return x !== o && needs(st, x).some(function (n) { return same(n, o.n); }); }).map(function (x) { return x.n; }), dn = id.charAt(0) === "T" ? [] : needs(st, o);
    st.L.forEach(function (x) { if (same(x[0], o.n)) { up.push("table " + x[2]); } if (same(x[2], o.n)) { up.push("table " + x[0]); } });
    st.rep = { t: "Object Dependencies: " + o.n, l: ["Objects that depend on me: " + (up.join(", ") || "none"), "Objects that I depend on: " + (dn.join(", ") || "none")] }; Lab.did(st, "deps", { n: o.n, up: up.length }); return up.length ? Lab.s1(up.length, "object") + " would have a problem without " + o.n + "." : "No object needs " + o.n + ". Macros and code can still use it, so search there too.";
  } });

  Lab.CHECK.x_file = function (c, st) { var f = st.K && st.K.files.filter(function (x) { return (new RegExp("^" + c.n + "$", "i")).test(x.n) && (!c.at || same(x.at, c.at)); })[0], l = st.K ? st.K.files.filter(function (x) { return (new RegExp("^" + c.n + "$", "i")).test(x.n); }).map(function (x) { return x.at + (x.v ? " (version " + x.v + ")" : ""); }) : []; if (c.gone) { return [!f, "still there"]; } if (!f) { return [false, l.length ? "it is in " + l.join(" and in ") : "no file"]; } if (c.v && f.v !== c.v) { return [false, "version " + f.v]; } if (c.pw && !f.pw) { return [false, "no password"]; } return [true, ""]; };
  Lab.CHECK.x_right = function (c, st) { var r = st.K && st.K.rights[c.place], g = r && r[c.group] || "nothing"; return [g === c.is, g]; };
}());
