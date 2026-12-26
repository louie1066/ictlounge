/* Access Advanced (for A-Level IT), Sections 1 to 3: the design board, on top of js/access-course.js (window.AccessCourse).
   Load order: js/access-igcse.js, js/access-advanced.js, this file, js/access-course.js, js/py-course.js. It gives window.AccessDesign.

   A code step has "board" in its "base" (and "tables": []). One board does three jobs:
     "board": {"mode": "erd", "level": "conceptual" | "logical" | "physical", "tables": [...], "links": [...]}   rounded boxes with crow's foot lines
     "board": {"mode": "normal", "list": ["MemberID", ...], "tables": [...]}                                      put the fields of one big table in smaller tables, and choose the keys
     "board": {"mode": "dict", "tables": [...]}                                                                    a data dictionary: one line for each field
   A table (or entity): {"name": "Members", "fields": [["MemberID", {"key": "P", "type": "Text", "size": 5, "check": "Presence check"}]]}. "key": "P" primary, "F" foreign, "PF" both.
   A link: ["Members", "1:M", "Bookings"] (also "1:1" and "M:M"). In 1:M the first one has the one.
   The state: {bd: {e: [{n, a: [{n, k, t, s, v}]}], l: [{a, b, k}]}}. Checks read the state, never the page.
   Solution steps: "Table Members: MemberID, Last_Name", "Fields of Members: Town", "Delete table X", "Delete field Town from Members", "Rename table A to B", "Link Members 1:M Bookings", "Delete link Members to Bookings",
     "Field Members.MemberID: Key = P, Type = Text, Size = 5, Check = Presence check".
   Checks: design_tables ("is": names, each one name or a list of names that are all right), design_fields (table, "is": all its fields, or "has": some of them), design_link (a, b, "is": "1:M"; "gone": true), design_links (how many),
     design_key (table, "primary": [names], "foreign": [names]), design_type (table, "is": {field: type or list}), design_size (table, "is": {field: [smallest, biggest]}), design_check (table, "is": {field: check or list}),
     design_normal ("is": [{"key": [...], "fields": [...]}]: the same tables, whatever their names are). */
(function () {
  "use strict";
  var A = null, DOC = typeof document !== "undefined" ? document : null;
  var TYPES = ["Text", "Integer", "Decimal", "Currency", "Percentage", "Date/Time", "Boolean"], CHECKS = ["None", "Presence check", "Range check", "Lookup check", "Format check", "Length check"];
  var KEYS = [["", "No key"], ["P", "Primary key"], ["F", "Foreign key"], ["PF", "Primary and foreign key"]], KINDS = [["1:1", "one to one"], ["1:M", "one to many"], ["M:M", "many to many"]];

  /* ---------- The board as data ---------- */
  function read(b) {
    return { e: (b.tables || []).map(function (t) { return { n: t.name, a: (t.fields || []).map(function (f) { f = [].concat(f); var x = f[1] || {}; return { n: f[0], k: x.key || "", t: x.type || "", s: x.size || "", v: x.check || "" }; }) }; }), l: (b.links || []).map(function (x) { return { a: x[0], k: x[1], b: x[2] }; }) };
  }
  function start(base) { return { bd: read(base.board), tabs: [], qs: [], fs: [], rs: [], rel: [], open: [], act: "", cur: {} }; }
  function write(st, base) { var s = JSON.stringify({ b: A.stamp(base) + JSON.stringify(base.board).length, d: st.bd }); return s === JSON.stringify({ b: A.stamp(base) + JSON.stringify(base.board).length, d: read(base.board) }) ? "" : s; }
  function load(code, base) { var e; try { e = code ? JSON.parse(code) : null; } catch (x) { return null; } if (!e || !e.d || e.b !== A.stamp(base) + JSON.stringify(base.board).length) { return null; } e = { bd: e.d, st: start(base) }; e.st.bd = e.bd; return e.st; }
  function ent(b, n) { return b.e.filter(function (x) { return A.same(x.n, n); })[0] || null; }
  function att(e, n) { return e ? e.a.filter(function (x) { return A.same(x.n, n); })[0] || null : null; }
  function plain(s) { return String(s).toLowerCase().replace(/[^a-z0-9]/g, "").replace(/s$/, ""); }
  function like(n, want) { return [].concat(want).some(function (w) { return plain(w) === plain(n); }); }   // capitals, spaces, _ and a last s do not matter
  function find(b, want) { return b.e.filter(function (x) { return like(x.n, want); })[0] || null; }
  function linkOf(b, x, y) { return b.l.filter(function (l) { return A.same(l.a, x.n) && A.same(l.b, y.n) || A.same(l.a, y.n) && A.same(l.b, x.n); })[0] || null; }
  function drop(b, e) { b.e.splice(b.e.indexOf(e), 1); b.l = b.l.filter(function (l) { return !A.same(l.a, e.n) && !A.same(l.b, e.n); }); }
  function rename(b, e, n) { b.l.forEach(function (l) { if (A.same(l.a, e.n)) { l.a = n; } if (A.same(l.b, e.n)) { l.b = n; } }); e.n = n; }
  function nameBad(list, n, me, what) { return !n ? "Type a name for the " + what + "." : /[.!`\[\]]/.test(n) ? "A name cannot have any of these: . ! ` [ ]" : list.some(function (x) { return x !== me && A.same(x.n, n); }) ? "There is already one with the name " + n + "." : ""; }

  function solve(text, base) {
    var st = start(base), b = st.bd;
    String(text).split("\n").forEach(function (line) {
      var l = line.trim(), m, e, a;
      function need(x) { if (!x) { throw new Error("not on the board: " + l); } return x; }
      if (!l) { return; }
      if ((m = /^Table (.+?): (.*)$/.exec(l))) { b.e.push({ n: m[1], a: m[2] ? m[2].split(", ").map(function (n) { return { n: n, k: "", t: "", s: "", v: "" }; }) : [] }); }
      else if ((m = /^Fields of (.+?): (.+)$/.exec(l))) { e = need(ent(b, m[1])); m[2].split(", ").forEach(function (n) { e.a.push({ n: n, k: "", t: "", s: "", v: "" }); }); }
      else if ((m = /^Delete table (.+)$/.exec(l))) { drop(b, need(ent(b, m[1]))); }
      else if ((m = /^Delete field (.+) from (.+)$/.exec(l))) { e = need(ent(b, m[2])); e.a.splice(e.a.indexOf(need(att(e, m[1]))), 1); }
      else if ((m = /^Rename table (.+) to (.+)$/.exec(l))) { rename(b, need(ent(b, m[1])), m[2]); }
      else if ((m = /^Rename field (.+?)\.(.+) to (.+)$/.exec(l))) { need(att(ent(b, m[1]), m[2])).n = m[3]; }
      else if ((m = /^Link (.+) (1:1|1:M|M:M) (.+)$/.exec(l))) { need(ent(b, m[1])); need(ent(b, m[3])); b.l.push({ a: m[1], k: m[2], b: m[3] }); }
      else if ((m = /^Delete link (.+) to (.+)$/.exec(l))) { b.l.splice(b.l.indexOf(need(linkOf(b, need(ent(b, m[1])), need(ent(b, m[2]))))), 1); }
      else if ((m = /^Field (.+?)\.(.+?): (.+)$/.exec(l))) { a = need(att(ent(b, m[1]), m[2])); m[3].split(", ").forEach(function (x) { var y = x.split(" = "); a[{ Key: "k", Type: "t", Size: "s", Check: "v" }[y[0]]] = y[0] === "Size" ? +y[1] : y[1]; }); }
      else { throw new Error("not a step for the board: " + l); }
    });
    return st;
  }

  function word(list, v) { return (list.filter(function (x) { return x[0] === v; })[0] || [0, "nothing"])[1]; }
  function check(c, st) {   // -> [ok, what is there now]
    var b = st.bd, e, x, y, bad, got, noun = "the box";
    function names(l) { return l.map(function (z) { return z.n; }).join(", ") || "nothing yet"; }
    if (c.type === "design_tables") {
      bad = c.is.filter(function (w) { return !find(b, w); });
      return [!bad.length && b.e.length === c.is.length, names(b.e) + (bad.length ? "" : ", which is " + b.e.length + " and not " + c.is.length)];
    }
    if (c.type === "design_links") { return [b.l.length === c.is, String(b.l.length)]; }
    if (c.type === "design_link") {
      x = find(b, c.a); y = find(b, c.b);
      if (!x || !y) { return [!!c.gone, (x ? [].concat(c.b)[0] : [].concat(c.a)[0]) + " is not on the board"]; }
      e = linkOf(b, x, y);
      if (c.gone) { return [!e, "a line that is still there"]; }
      if (!e) { return [false, "no line between them"]; }
      got = word(KINDS, e.k) + (e.k === "1:M" ? ", with the one at " + e.a : "");
      return [e.k === c.is && (e.k !== "1:M" || A.same(e.a, x.n)), got];
    }
    if (c.type === "design_normal") {
      bad = "";
      c.is.forEach(function (w) {
        var k = b.e.filter(function (t) { return set(keysOf(t), w.key); })[0], more, less;
        if (bad) { return; }
        if (!k) { bad = "no table with the primary key " + w.key.join(" + "); return; }
        less = w.fields.filter(function (n) { return !att(k, n); }); more = k.a.filter(function (z) { return !w.fields.some(function (n) { return A.same(n, z.n); }); });
        bad = less.length ? less[0] + " is not in the table with the key " + w.key.join(" + ") : more.length ? more[0].n + " does not belong in the table with the key " + w.key.join(" + ") : "";
      });
      return [!bad && b.e.length === c.is.length, bad || b.e.length + " tables, and not " + c.is.length];
    }
    e = find(b, c.table);
    if (!e) { return [false, [].concat(c.table)[0] + " is not on the board"]; }
    if (c.type === "design_fields") {
      bad = (c.is || c.has).filter(function (w) { return !e.a.some(function (z) { return like(z.n, w); }); });
      if (bad.length) { return [false, "no " + [].concat(bad[0])[0]]; }
      return [!c.is || e.a.length === c.is.length, names(e.a)];
    }
    if (c.type === "design_key") {
      got = keysOf(e); y = e.a.filter(function (z) { return /F/.test(z.k); }).map(function (z) { return z.n; });
      if (c.primary && !set(got, c.primary)) { return [false, "the primary key is " + (got.join(" + ") || "not set")]; }
      return [!c.foreign || set(y, c.foreign), "foreign key: " + (y.join(", ") || "none")];
    }
    bad = Object.keys(c.is).map(function (n) {
      var z = e.a.filter(function (q) { return like(q.n, n); })[0], w = c.is[n];
      if (!z) { return n + " is not there"; }
      if (c.type === "design_type") { return [].concat(w).indexOf(z.t) >= 0 ? "" : z.n + " is " + (z.t || "without a data type"); }
      if (c.type === "design_check") { return [].concat(w).indexOf(z.v || "None") >= 0 ? "" : z.n + " has " + (z.v && z.v !== "None" ? "a " + z.v.toLowerCase() : "no check"); }
      return +z.s >= w[0] && +z.s <= w[1] ? "" : z.n + " has the size " + (z.s || "nothing");
    }).filter(Boolean);
    return [!bad.length, bad[0] || noun];
  }
  function keysOf(e) { return e.a.filter(function (z) { return /P/.test(z.k); }).map(function (z) { return z.n; }); }
  function set(a, b) { return a.length === b.length && b.every(function (n) { return a.some(function (z) { return A.same(z, n); }); }); }

  /* ---------- The board on the page ---------- */
  var ICON = { table: "M3 5h18v14H3zM3 10h18M12 12.5v4M10 14.500h4", field: "M4 7h10M4 12h10M4 17h6M18 13v8M14 17h8", link: "M3 6h5v12H3zM16 6h5v12h-5zM8 12h8M12.500 12L16 8.500M12.500 12L16 15.500", del: "M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13", left: "M15 5l-7 7 7 7", right: "M9 5l7 7-7 7", undo: "M9 7L4 12l5 5M4 12h10a6 6 0 0 1 6 6" };
  var KEYPIC = '<svg class="adz-key" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 8a4 4 0 1 0 .1 0M11 12h10M17 12v4M21 12v4"/></svg>';

  function html(b, o) {   // the boxes or the grids, as text. o: {mode, level}. The lines come later, when the boxes have a place
    var esc = A.escHtml, dict = o.mode === "dict", phys = o.level === "physical", keys = o.mode !== "erd" || o.level !== "conceptual";
    function keyMark(a) { return (/P/.test(a.k) ? KEYPIC + '<b class="adz-pk">PK</b>' : "") + (/F/.test(a.k) ? '<b class="adz-fk">FK</b>' : ""); }
    if (dict) {
      return b.e.map(function (e, i) {
        return '<div class="adz-dict" data-e="' + i + '"><button type="button" class="adz-name" data-at="' + i + '">' + esc(e.n || "(no name)") + '</button><div class="adz-dscroll"><table class="adz-grid"><thead><tr><th scope="col">Field name</th><th scope="col">Data type</th><th scope="col">Size</th><th scope="col">Key</th><th scope="col">Validation</th></tr></thead><tbody>'
          + e.a.map(function (a, k) { return '<tr data-row="' + i + "." + k + '"><td><button type="button" class="adz-att" data-at="' + i + "." + k + '">' + esc(a.n || "(no name)") + "</button></td><td>" + esc(a.t || "\u2013") + "</td><td>" + esc(a.s || "\u2013") + "</td><td>" + (a.k ? word(KEYS, a.k).replace(" key", "") : "\u2013") + "</td><td>" + esc(a.v && a.v !== "None" ? a.v : "\u2013") + "</td></tr>"; }).join("") + "</tbody></table></div></div>";
      }).join("");
    }
    return b.e.map(function (e, i) {
      return '<div class="adz-box' + (o.mode === "erd" ? " is-round" : "") + '" data-e="' + i + '"><button type="button" class="adz-name" data-at="' + i + '">' + esc(e.n || "(no name)") + '</button><ul>'
        + e.a.map(function (a, k) { return '<li><button type="button" class="adz-att" data-at="' + i + "." + k + '">' + (keys ? keyMark(a) : "") + '<span class="' + (/P/.test(a.k) && keys ? "adz-u" : "") + '">' + esc(a.n || "(no name)") + "</span>" + (phys ? '<small>' + esc(a.t || "no type") + (a.s ? " (" + a.s + ")" : "") + "</small>" : "") + "</button></li>"; }).join("") + "</ul></div>";
    }).join("");
  }
  function lines(area, b) {   // crow's foot lines between the boxes. The boxes lie in one row, or under each other on a narrow screen
    var old = area.querySelector(".adz-lines"), host = area.getBoundingClientRect(), out = "", k = 0, W, H, col, count = {};
    if (old) { old.remove(); }
    if (!b.l.length || !area.clientWidth) { return; }
    function rect(n) { var i = b.e.map(function (e) { return A.same(e.n, n); }).indexOf(true), x = area.querySelector('[data-e="' + i + '"]'), r = x.getBoundingClientRect(); return { i: i, l: r.left - host.left + area.scrollLeft, r: r.right - host.left + area.scrollLeft, t: r.top - host.top + area.scrollTop, b: r.bottom - host.top + area.scrollTop }; }
    col = area.classList.contains("is-col");
    W = area.scrollWidth; H = area.scrollHeight;
    function end(x, y, dx, dy, many) {   // a mark on the line, 14 px long, that starts at the box and goes in the direction dx, dy
      var px = dy, py = dx, e = [x + dx * 15, y + dy * 15];
      return many ? "M" + (x + px * 9) + " " + (y + py * 9) + "L" + e[0] + " " + e[1] + "L" + (x - px * 9) + " " + (y - py * 9) + "M" + e[0] + " " + e[1] + "L" + x + " " + y : "M" + (x + dx * 9 + px * 8) + " " + (y + dy * 9 + py * 8) + "L" + (x + dx * 9 - px * 8) + " " + (y + dy * 9 - py * 8);
    }
    function spot(i, side, n) { var key = i + side; count[key] = (count[key] || 0) + 1; return n + (count[key] - 1) * 22; }
    b.l.forEach(function (l) {
      var p = rect(l.a), q = rect(l.b), ma = l.k === "M:M", mb = l.k !== "1:1", z, d, u, v, far;
      if (p.i < 0 || q.i < 0) { return; }
      if (p.i > q.i) { z = p; p = q; q = z; z = ma; ma = mb; mb = z; }
      if (q.i - p.i === 1) {
        if (col) { u = spot(p.i, "b", Math.max(p.l, q.l) + 34); d = "M" + u + " " + p.b + "V" + q.t; out += line(d, end(u, p.b, 0, 1, ma) + end(u, q.t, 0, -1, mb)); }
        else { u = spot(p.i, "r", Math.max(p.t, q.t) + 24); d = "M" + p.r + " " + u + "H" + q.l; out += line(d, end(p.r, u, 1, 0, ma) + end(q.l, u, -1, 0, mb)); }
      } else {
        k++;
        if (col) { far = Math.max.apply(null, b.e.map(function (e) { return rect(e.n).r; })) + 8 + k * 14; u = p.t + 46; v = q.t + 18; d = "M" + p.r + " " + u + "H" + far + "V" + v + "H" + q.r; out += line(d, end(p.r, u, 1, 0, ma) + end(q.r, v, 1, 0, mb)); }
        else { far = Math.max.apply(null, b.e.map(function (e) { return rect(e.n).b; })) + 10 + k * 16; u = p.l + 40; v = q.l + 40; d = "M" + u + " " + p.b + "V" + far + "H" + v + "V" + q.b; out += line(d, end(u, p.b, 0, 1, ma) + end(v, q.b, 0, 1, mb)); }
      }
    });
    function line(d, ends) { return '<path class="adz-line" d="' + d + '"/><path class="adz-end" d="' + ends + '"/>'; }
    area.insertAdjacentHTML("beforeend", '<svg class="adz-lines" aria-hidden="true" focusable="false" width="' + W + '" height="' + H + '" viewBox="0 0 ' + W + " " + H + '">' + out + "</svg>");
  }
  function wordsOf(b) { return b.l.map(function (l) { return l.a + " to " + l.b + ": " + word(KINDS, l.k) + "."; }).join(" "); }

  function build(mount, o) {   // the same interface as buildBase in access-course.js
    var base = o.base, bo = base.board, dict = bo.mode === "dict", erd = bo.mode === "erd", st = null, sel = null, steps = [], el = A.elx;   // sel: {e, a} or {link: k} or {add: true}
    var keys = !erd || bo.level !== "conceptual", types = dict || bo.level === "physical", T = erd ? "entity" : "table", F = erd ? "attribute" : "field";
    var root = el("div", "acc adz"), app = el("div", "wd-app acc-app"), bar = el("div", "wd-title"), ribbon = el("div", "wd-ribbon"), area = el("div", "adz-area"), panel = el("div", "adz-panel"), foot = el("div", "wd-statusbar"), status = el("p", "pc-status wd-status"), tools = el("div", "pc-toolbar wd-tools"), alertBox = el("p", "acc-alert"), btn = {}, desc = el("p", "visually-hidden");
    app.setAttribute("role", "group"); app.setAttribute("aria-label", "Design board");
    bar.appendChild(el("span", "wd-file", dict ? "Data dictionary" : erd ? { conceptual: "Conceptual ERD", logical: "Logical ERD", physical: "Physical ERD" }[bo.level] : "Normalisation board"));
    ribbon.setAttribute("role", "group"); ribbon.setAttribute("aria-label", "Tools");
    status.setAttribute("role", "status"); alertBox.hidden = true;
    panel.setAttribute("role", "group"); panel.setAttribute("aria-label", "Change the selected part");
    function rb(name, label, tip, fn) { var b = A.button("wd-rb acc-rb-" + name, null, fn); b.innerHTML = A.icon(ICON[name]) + "<span>" + label + "</span>"; b.title = tip; ribbon.appendChild(b); btn[name] = b; }
    function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
    function say(t, bad) { status.textContent = t || ""; status.classList.toggle("ce-bad", !!bad); }
    function no(t) { alertBox.textContent = t; alertBox.hidden = !t; if (t) { say(t, true); } }
    function tell() { if (o.onChange) { o.onChange(write(st, base)); } }
    function keep() { steps.push(JSON.stringify(st.bd)); if (steps.length > 60) { steps.shift(); } }
    function change(fn, words) { keep(); fn(); no(""); draw(); tell(); say(words); }
    if (!bo.fixed) { rb("table", "Add " + T, "Put a new " + T + " on the board", function () { var n = 1; while (ent(st.bd, cap(T) + n)) { n++; } change(function () { st.bd.e.push({ n: cap(T) + n, a: [] }); sel = { e: st.bd.e.length - 1 }; }, "A new " + T + ". Type its name."); toName(); }); }
    rb("field", "Add " + F, "Put a new " + F + " in the selected " + T, addField);
    if (erd) { rb("link", "Link", "Draw a line between two entities", function () { if (st.bd.e.length < 2) { say("Put two entities on the board first.", true); return; } sel = { add: true }; draw(); panel.querySelector("select").focus({ preventScroll: true }); }); }
    rb("left", "Move back", "Move the selected part one place back", function () { move(-1); });
    rb("right", "Move on", "Move the selected part one place on", function () { move(1); });
    rb("del", "Delete", "Delete the selected part", del);
    rb("undo", "Undo", "Undo the last change", function () { if (!steps.length) { say("There is nothing to undo."); return; } st.bd = JSON.parse(steps.pop()); sel = null; no(""); draw(); tell(); say("The last change is undone."); });
    function cur() { return sel && sel.e !== undefined ? st.bd.e[sel.e] : null; }
    function toName() { var i = panel.querySelector("[data-first]"); if (i) { i.focus({ preventScroll: true }); if (i.select) { i.select(); } } }
    function addField() {
      var e = cur() || (st.bd.e.length === 1 ? st.bd.e[0] : null), n = 1, left;
      if (!e) { say("Click " + (erd ? "an entity" : "a table") + " first. Then click Add " + F + ".", true); return; }
      left = (bo.list || []).filter(function (x) { return !att(e, x); });
      if (bo.list && !left.length) { say("Every field is in this table already.", true); return; }
      while (att(e, cap(F) + n)) { n++; }
      change(function () { e.a.push({ n: bo.list ? left[0] : cap(F) + n, k: "", t: "", s: "", v: "" }); sel = { e: st.bd.e.indexOf(e), a: e.a.length - 1 }; }, bo.list ? "Choose the field." : "Type the name of the " + F + ".");
      toName();
    }
    function move(d) {
      var e = cur(), list = e ? (sel.a === undefined ? st.bd.e : e.a) : null, i = e && (sel.a === undefined ? sel.e : sel.a);
      if (!list) { say("Click a part first.", true); return; }
      if (!list[i + d]) { say("It cannot move further."); return; }
      change(function () { list.splice(i + d, 0, list.splice(i, 1)[0]); if (sel.a === undefined) { sel.e += d; } else { sel.a += d; } }, "Moved.");
    }
    function del() {
      var e = cur(), a = e && sel.a !== undefined ? e.a[sel.a] : null;
      if (sel && sel.link !== undefined) { change(function () { st.bd.l.splice(sel.link, 1); sel = null; }, "The line is gone."); return; }
      if (!e) { say("Click a part first. Then click Delete.", true); return; }
      if (!a && bo.fixed) { say("This table stays. You can delete its fields.", true); return; }
      change(function () { if (a) { e.a.splice(sel.a, 1); delete sel.a; } else { drop(st.bd, e); sel = null; } }, (a || e).n + " is deleted.");
    }
    function labelled(words, c) { var l = el("label", "adz-set"); l.appendChild(el("span", null, words)); l.appendChild(c); return l; }
    function choice(list, value) { var s = el("select"); list.forEach(function (x) { var p = el("option", null, x[1]); p.value = x[0]; s.appendChild(p); }); s.value = value; return s; }
    function text(value, max) { var i = el("input"); i.type = "text"; i.value = value; i.maxLength = max || 40; i.autocomplete = "off"; i.spellcheck = false; i.setAttribute("autocapitalize", "off"); i.setAttribute("autocorrect", "off"); i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); i.blur(); } }); return i; }
    function set(c, fn) { c.addEventListener("change", fn); return c; }
    function drawPanel() {
      var e = cur(), a = e && sel.a !== undefined ? e.a[sel.a] : null, c, x, y, k, l;
      panel.textContent = "";
      if (sel && sel.add) {
        var names = st.bd.e.map(function (z) { return [z.n, z.n]; });
        panel.appendChild(el("p", "adz-head", "A new line"));
        x = choice(names, names[0][0]); k = choice(KINDS, "1:M"); y = choice(names, names[1][0]);
        [labelled("From", x), labelled("Type", k), labelled("To", y)].forEach(function (z) { panel.appendChild(z); });
        panel.appendChild(A.button("quiz-button adz-ok", "Draw the line", function () {
          if (x.value === y.value) { no("Choose two different entities."); return; }
          if (linkOf(st.bd, ent(st.bd, x.value), ent(st.bd, y.value))) { no("There is a line between these two already. Click it in the list to change it."); return; }
          var v = [x.value, k.value, y.value];
          change(function () { st.bd.l.push({ a: v[0], k: v[1], b: v[2] }); sel = null; }, v[0] + " to " + v[2] + ": " + word(KINDS, v[1]) + ".");
        }));
        panel.appendChild(el("p", "adz-note", "In one to many, the first one (From) has the one."));
      } else if (sel && sel.link !== undefined) {
        l = st.bd.l[sel.link];
        panel.appendChild(el("p", "adz-head", l.a + " to " + l.b));
        c = set(choice(KINDS, l.k), function () { change(function () { l.k = c.value; }, l.a + " to " + l.b + ": " + word(KINDS, l.k) + "."); });
        c.setAttribute("data-first", ""); panel.appendChild(labelled("Type", c));
        if (l.k === "1:M") { panel.appendChild(A.button("quiz-button pdf-secondary adz-turn", "Swap the ends", function () { change(function () { var z = l.a; l.a = l.b; l.b = z; }, "The one is at " + l.a + " now."); })); }
      } else if (a) {
        panel.appendChild(el("p", "adz-head", cap(F) + " of " + e.n));
        if (bo.list) { c = set(choice(bo.list.filter(function (n) { return A.same(n, a.n) || !att(e, n); }).map(function (n) { return [n, n]; }), a.n), function () { change(function () { a.n = c.value; }, a.n + " is in " + e.n + "."); }); }
        else { c = set(text(a.n), function () { var n = c.value.trim(), w = nameBad(e.a, n, a, F); if (w) { no(w); return; } change(function () { a.n = n; }, "The name is " + n + " now."); }); }
        c.setAttribute("data-first", ""); panel.appendChild(labelled("Name", c));
        if (keys) { x = set(choice(KEYS, a.k), function () { change(function () { a.k = x.value; }, a.n + ": " + word(KEYS, a.k).toLowerCase() + "."); }); x.setAttribute("data-set", "k"); panel.appendChild(labelled("Key", x)); }
        if (types) {
          y = set(choice([["", "Choose\u2026"]].concat(TYPES.map(function (z) { return [z, z]; })), a.t), function () { change(function () { a.t = y.value; if (a.t !== "Text") { a.s = ""; } }, a.n + ": " + (a.t || "no data type") + "."); }); y.setAttribute("data-set", "t"); panel.appendChild(labelled("Data type", y));
          k = set(text(a.s, 3), function () { var n = +k.value; if (k.value && !(n >= 1 && n <= 255 && n % 1 === 0)) { no("Type a whole number from 1 to 255."); return; } change(function () { a.s = n || ""; }, a.n + ": size " + (a.s || "empty") + "."); }); k.inputMode = "numeric"; k.disabled = a.t !== "Text"; k.setAttribute("data-set", "s"); panel.appendChild(labelled("Size (text only)", k));
        }
        if (dict) { l = set(choice(CHECKS.map(function (z) { return [z, z]; }), a.v || "None"), function () { change(function () { a.v = l.value; }, a.n + ": " + a.v.toLowerCase() + "."); }); l.setAttribute("data-set", "v"); panel.appendChild(labelled("Validation", l)); }
      } else if (e) {
        panel.appendChild(el("p", "adz-head", cap(T)));
        if (bo.fixed) { panel.appendChild(el("p", "adz-note", e.n + ". Click a field to change it, or click Add field.")); }
        else { c = set(text(e.n), function () { var n = c.value.trim(), w = nameBad(st.bd.e, n, e, T); if (w) { no(w); return; } change(function () { rename(st.bd, e, n); }, "The name is " + n + " now."); }); c.setAttribute("data-first", ""); panel.appendChild(labelled("Name", c)); }
      } else { panel.appendChild(el("p", "adz-note", st.bd.e.length ? "Click a name to change it." : "The board is empty. Click Add " + T + ".")); }
      if (erd && st.bd.l.length) {
        var ul = el("ul", "adz-links"); ul.setAttribute("aria-label", "Lines");
        st.bd.l.forEach(function (z, n) { var li = el("li"), b = A.button("adz-linkbtn" + (sel && sel.link === n ? " is-sel" : ""), z.a + " \u2013 " + z.b + ": " + word(KINDS, z.k), function () { sel = { link: n }; draw(); toName(); say("The line is selected."); }); li.appendChild(b); ul.appendChild(li); });
        panel.appendChild(ul);
      }
    }
    function place() { if (!dict) { area.classList.toggle("is-col", area.clientWidth < Math.max(520, st.bd.e.length * 190)); lines(area, st.bd); } }
    function draw() {
      var b = st.bd, on;
      if (sel && sel.e !== undefined && (!b.e[sel.e] || sel.a !== undefined && !b.e[sel.e].a[sel.a])) { sel = null; }
      if (sel && sel.link !== undefined && !b.l[sel.link]) { sel = null; }
      area.innerHTML = html(b, bo) || '<p class="acc-none">Nothing here yet.</p>';
      if (sel && sel.e !== undefined) { on = area.querySelector('[data-at="' + sel.e + (sel.a === undefined ? "" : "." + sel.a) + '"]'); on.classList.add("is-sel"); on.setAttribute("aria-pressed", "true"); }
      desc.textContent = wordsOf(b);
      drawPanel();
      place();
      foot.textContent = b.e.length + " " + (b.e.length === 1 ? T : erd ? "entities" : "tables") + (erd ? ", " + b.l.length + (b.l.length === 1 ? " line" : " lines") : "");
    }
    area.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-at]") || (e.target.closest("[data-row]") || DOC).querySelector("tr [data-at]") : null, p;
      if (e.target.closest && !e.target.closest("[data-at],[data-row]")) { return; }
      p = b.getAttribute("data-at").split(".").map(Number);
      sel = p.length > 1 ? { e: p[0], a: p[1] } : { e: p[0] };
      no(""); draw();
      say((p.length > 1 ? cur().a[p[1]].n : cur().n) + " is selected. Change it under the board.");
      b = area.querySelector(".is-sel"); if (b) { b.focus({ preventScroll: true }); }
    });
    [bar, ribbon, area, alertBox, panel, foot].forEach(function (x) { app.appendChild(x); });
    area.tabIndex = -1;
    [app, desc, tools, status].forEach(function (x) { root.appendChild(x); });
    mount.appendChild(root);
    function setAll(code) { var e = load(code, base); st = e || start(base); sel = null; steps = []; no(""); draw(); return !!e; }
    setAll(o.edits || "");
    if (window.ResizeObserver) { new ResizeObserver(place).observe(area); } else { window.addEventListener("resize", place); }
    return { root: root, tools: tools, say: say, back: function () {}, state: function () { return st; }, finish: function () { var a = DOC.activeElement; if (a && panel.contains(a) && a.tagName === "INPUT") { a.blur(); } return true; }, edits: function () { return write(st, base); }, setEdits: setAll,
      apply: function (s) { st = solve([].concat(s).join("\n"), base); sel = null; steps = []; no(""); draw(); }, focus: function () { area.focus({ preventScroll: true }); } };
  }

  var api = { link: function (kit) { A = kit; }, start: start, write: write, load: load, solve: solve, check: check, build: build, html: html, lines: lines, TYPES: TYPES, CHECKS: CHECKS };
  if (typeof window !== "undefined") { window.AccessDesign = api; }
  if (typeof module !== "undefined") { module.exports = api; }
})();
