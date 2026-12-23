/* Dynamic arrays for Excel Expert (Section 3): formulas that work on whole ranges, spilling, the # sign and FILTER.
   Only the excel-expert/ pages load it, before js/excel-advanced.js. js/excel-course.js calls it (see ARR() there) when a formula needs it, so
   without this file, and for every formula with no array in it, the older engine works exactly as before.

   How it works: needs() says if a formula has an array in it: a range where one value is expected (=B2:B6*C2:C6), a reference such as D2#, or a
   function that gives an array (FILTER). settle() works out all such formulas of a sheet, again and again until nothing changes, because one spill can feed
   another. The answers go in the map that js/excel-course.js already uses for TRANSPOSE: at (the filled cells), bad (#SPILL!) and loop (circular).
   An answer that is not on the sheet, such as FILTER(...) inside SUM, gets a sheet of its own for a moment: its cells have keys such as "~1!A1".

   To add an array function, add it to ARRAYS and to give(). To say which parts of a function take a whole range, see RANGES.
   A sheet's option: "adv": ["arrays"] adds a line about spilling to the help text. The formulas work without it.
   Checks: spills ("cell": "D2:D6": the formula in D2 fills exactly these cells. Copied formulas do not pass) and
     uses_spill ("cell": "F2", "refs": ["D2#"]: the formula uses these) and
     if_empty ("cell": "E2": every FILTER in the formula has its third part, If empty).

   Different from Excel:
     Merged cells do not block a spill here. Two formulas that want the same cells: here the lower one, or the one more to the right, shows #SPILL!.
     A spill that is longer than the practice sheet is cut off at its edge. In Manual calculation (js/excel-team.js) a spill is not kept.
     Array constants such as {1,2,3} cannot be typed. Too few or too many parts in FILTER show #N/A; Excel does not accept the formula. */
(function () {
  "use strict";
  var X = null;
  var ARRAYS = ["FILTER", "TRANSPOSE"];   // functions that give an array
  // Which parts of a function take a whole range ("r") or one value ("s"). The last letters after + repeat. A function that is not here takes single values
  var RANGES = { SUM: "+r", AVERAGE: "+r", MIN: "+r", MAX: "+r", COUNT: "+r", COUNTA: "+r", AND: "+r", OR: "+r", MAXA: "+r", COUNTBLANK: "r", SUBTOTAL: "s+r",
    COUNTIF: "rs", SUMIF: "rsr", AVERAGEIF: "rsr", COUNTIFS: "+rs", SUMIFS: "r+rs", AVERAGEIFS: "r+rs", MAXIFS: "r+rs", MINIFS: "r+rs",
    VLOOKUP: "srss", HLOOKUP: "srss", XLOOKUP: "srrsss", MATCH: "srs", INDEX: "rss", LOOKUP: "srr", FILTER: "rrs", TRANSPOSE: "r" };
  var CELLS_ONLY = /^(COUNTIF|SUMIF|AVERAGEIF|COUNTIFS|SUMIFS|AVERAGEIFS|MAXIFS|MINIFS|COUNTBLANK|SUBTOTAL)$/;   // Excel takes only cells of the sheet here, not worked-out arrays
  var PASSES = 20;

  /* ---------- 1. Arrays ---------- */
  function Arr(rows) { this.rows = rows; this.h = rows.length; this.w = rows[0].length; }   // rows of values: null, a number, text, true/false or an XlError
  function kind(name, i) {
    var p = RANGES[name], cut, head, tail;
    if (!p) { return "s"; }
    cut = p.indexOf("+"); head = cut < 0 ? p : p.slice(0, cut); tail = cut < 0 ? "" : p.slice(cut + 1);
    return i < head.length ? head.charAt(i) : tail ? tail.charAt((i - head.length) % tail.length) : "s";
  }
  function needs(n) {   // does this parsed formula have an array in it?
    if (!n) { return false; }
    switch (n.type) {
      case "range": case "spill": return true;
      case "bin": return needs(n.l) || needs(n.r);
      case "neg": case "pct": return needs(n.a);
      case "call":
        if (n.name === "TRANSPOSE" && n.args.length === 1 && n.args[0].type === "range") { return false; }   // js/excel-course.js does this one
        return ARRAYS.indexOf(n.name) !== -1 || n.args.some(function (a, i) { return !(a.type === "range" && kind(n.name, i) === "r") && needs(a); });
    }
    return false;
  }
  function one(v) { return { type: "num", v: v }; }   // a value as a piece of formula, so that js/excel-course.js can work with it
  function at(a, r, c) {   // one row or column is used again and again; past the end of a bigger one, Excel gives #N/A
    var rr = a.h === 1 ? 0 : r, cc = a.w === 1 ? 0 : c;
    return rr < a.h && cc < a.w ? a.rows[rr][cc] : new X.XlError("#N/A");
  }
  function each(list, fn) {   // list: values and Arrs. fn gets one value from each, for every place in the answer
    var h = 1, w = 1, rows = [];
    list.forEach(function (a) { if (a instanceof Arr) { h = Math.max(h, a.h); w = Math.max(w, a.w); } });
    for (var r = 0; r < h; r++) {
      rows.push([]);
      for (var c = 0; c < w; c++) {
        var v;
        try { v = fn(list.map(function (a) { return a instanceof Arr ? at(a, r, c) : a; })); } catch (e) { if (!(e instanceof X.XlError)) { throw e; } v = e; }
        rows[r].push(v);
      }
    }
    return new Arr(rows);
  }
  function isArr(a) { return a instanceof Arr; }

  /* ---------- 2. Working out a formula ----------
     get(key) gives the value of a cell. block(node) gives the cells that D2# means, as a range, or null. Gives one value or an Arr; an error is thrown. */
  function work(ast, get, block) {
    var made = 0, own = {};
    function read(key) { var s = key.charAt(0) === "~" ? own[key.slice(0, key.indexOf("!"))] : null, p; if (!s) { return get(key); } p = X.parseRef(key.slice(key.indexOf("!") + 1)); return s.rows[p.row - 1][p.col - 1]; }
    read.off = get.off; read.raw = function (key) { return key.charAt(0) === "~" ? "" : get.raw ? get.raw(key) : ""; };
    function asRange(a) { var id = "~" + (++made); own[id] = a; return { type: "range", from: { col: 1, row: 1 }, to: { col: a.w, row: a.h }, sheet: id }; }
    function spilled(n) { var b = block(n); if (!b) { throw new X.XlError("#REF!"); } return b; }
    function table(n) {   // the value of a node, always as an Arr
      var v = go(n);
      return isArr(v) ? v : new Arr([[v]]);
    }
    function safe(n) { try { return go(n); } catch (e) { if (e instanceof X.XlError) { return e; } throw e; } }   // an error as a value, so that IFERROR can see it
    function go(n) {
      var a, b;
      switch (n.type) {
        case "spill": return go(spilled(n));
        case "range":
          a = X.sizeOf(n); b = [];
          for (var r = 0; r < a.tall; r++) { b.push(a.keys.slice(r * a.wide, (r + 1) * a.wide).map(read)); }
          return new Arr(b);
        case "bin":
          if (!needs(n)) { return X.evalNode(n, read); }
          a = safe(n.l); b = safe(n.r);
          return lift([a, b], function (v) { return X.evalNode({ type: "bin", op: n.op, l: one(v[0]), r: one(v[1]) }, read); });
        case "neg": case "pct":
          return lift([safe(n.a)], function (v) { return X.evalNode({ type: n.type, a: one(v[0]) }, read); });
        case "call": return needs(n) ? call(n) : X.evalNode(n, read);
      }
      return X.evalNode(n, read);
    }
    function lift(list, fn) { return list.some(isArr) ? each(list, fn) : fn(list); }
    function call(n) {
      if (ARRAYS.indexOf(n.name) !== -1) { return give(n); }
      var args = n.args.map(function (a, i) {
        if (a.type === "blank") { return a; }
        if (kind(n.name, i) === "s") { return safe(a); }
        if (a.type === "spill") { return spilled(a); }
        if (a.type === "range" || a.type === "ref" || !needs(a)) { return a; }
        if (CELLS_ONLY.test(n.name)) { throw new X.XlError("#VALUE!"); }
        var v = go(a);
        return isArr(v) ? asRange(v) : one(v);
      });
      var free = args.map(function (a, i) { return a && a.type && kind(n.name, i) === "r" || a && a.type === "blank" ? null : i; }).filter(function (i) { return i !== null; });
      return lift(free.map(function (i) { return args[i]; }), function (v) {
        var full = args.slice();
        free.forEach(function (i, k) { full[i] = one(v[k]); });
        return X.evalNode({ type: "call", name: n.name, args: full }, read);
      });
    }
    function give(n) {
      var a = n.args, t, inc, keep = [], down;
      if (n.name === "TRANSPOSE") {
        if (a.length !== 1) { throw new X.XlError("#N/A"); }
        t = table(a[0]);
        return new Arr(t.rows[0].map(function (_, c) { return t.rows.map(function (row) { return row[c]; }); }));
      }
      // FILTER(array, include, [if_empty]): include is one column as tall as the array, or one row as wide
      if (a.length < 2 || a.length > 3 || a[0].type === "blank" || a[1].type === "blank") { throw new X.XlError("#N/A"); }
      t = table(a[0]); inc = table(a[1]); down = inc.w === 1 && inc.h === t.h;
      if (!down && !(inc.h === 1 && inc.w === t.w)) { throw new X.XlError("#VALUE!"); }
      (down ? inc.rows.map(function (r) { return r[0]; }) : inc.rows[0]).forEach(function (v, i) { if (X.toBool(v)) { keep.push(i); } });
      if (!keep.length) {
        if (!a[2] || a[2].type === "blank") { throw new X.XlError("#CALC!"); }
        return go(a[2]);
      }
      return new Arr(down ? keep.map(function (i) { return t.rows[i]; }) : t.rows.map(function (r) { return keep.map(function (i) { return r[i]; }); }));
    }
    return go(ast);
  }

  /* ---------- 3. A sheet ----------
     S: { list: [{ id, key, ast, home, table }] (the formulas with arrays, from the top left), map(id): { at, bad, loop, size }, base(id): that map with no arrays in it,
     cells(id), clear() (forget the values), get(key) (a value of the first sheet, or of another with its name in front), near (the id of the first sheet) }.
     Called once, before the first value is read. Fills the maps. */
  function settle(S) {
    var before = "", stuck = {}, n, res;
    function full(id, k) { return id === S.near ? k : id + "!" + k; }
    for (n = 0; n < PASSES; n++) {
      S.clear();
      res = S.list.map(function (f) {
        var seen = {}, get = function (k) { return S.get(k, seen); }, out = { seen: seen };
        get.off = S.get.off; get.raw = S.get.raw;
        S.clear();
        seen.home = full(f.id, f.key);
        try { out.v = work(f.ast, get, function (node) { return block(S, node, f.id); }); }
        catch (e) { if (e instanceof X.XlError) { out.v = e; } else if (e && e.circular) { out.circular = true; } else { throw e; } }
        return out;
      });
      place(S, res, stuck);
      var now = JSON.stringify(S.ids.map(function (id) { var m = S.map(id); return [Object.keys(m.at).map(function (k) { var v = m.at[k].v; return [k, m.at[k].home, X.isErr(v) ? v.code : v]; }), m.bad, m.loop]; }));
      if (now === before) { break; }
      before = now;
      if (n === PASSES - 2) { S.list.forEach(function (f) { stuck[full(f.id, f.key)] = true; }); }   // never comes to rest: Excel shows #SPILL! too
    }
    S.clear();
  }
  function block(S, node, id) {   // the cells D2# means
    var on = S.sheetId(node.sheet, id), m = on === null ? null : S.map(on), k = X.refKey(node.ref.col, node.ref.row), z = m && m.size[k];
    if (!z || m.bad[k]) { return null; }
    return z.w === 1 && z.h === 1 ? { type: "ref", ref: node.ref, sheet: node.sheet } : { type: "range", from: node.ref, to: { col: node.ref.col + z.w - 1, row: node.ref.row + z.h - 1 }, sheet: node.sheet };
  }
  function place(S, res, stuck) {
    var where = {};   // each filled cell -> the place in S.list of its formula
    S.ids.forEach(function (id) { S.map(id, S.base(id)); });
    S.list.forEach(function (f, i) {
      var m = S.map(f.id), src = S.cells(f.id), name = f.id === S.near ? f.key : f.id + "!" + f.key, r = res[i], a = isArr(r.v) ? r.v : new Arr([[r.v]]), list = [], blocked = "";
      if (r.circular) { m.loop[f.key] = true; return; }
      a.rows.forEach(function (row, y) { row.forEach(function (v, x) { list.push({ to: X.refKey(f.home.col + x, f.home.row + y), v: v, off: f.home.col + x > X.MAX_COL || f.home.row + y > X.MAX_ROW }); }); });
      m.size[f.key] = { w: a.w, h: a.h };
      list.forEach(function (x) { if (!blocked && x.to !== f.key && (x.off || src[x.to] != null && src[x.to] !== "" || m.at[x.to])) { blocked = x.to; } });
      if (f.table && list.length > 1) { blocked = "table"; }   // this comes first: an empty cell would not help
      if (blocked || stuck[name] && list.length > 1) { m.bad[f.key] = true; m.why[f.key] = blocked || "stuck"; where[name] = i; return; }
      list.forEach(function (x) { m.at[x.to] = { arr: true, v: x.v, home: f.key }; where[f.id === S.near ? x.to : f.id + "!" + x.to] = i; });
    });
    // Circular: a formula that reads its own answers, straight away or through other cells
    var next = res.map(function (r) { var o = {}; Object.keys(r.seen).forEach(function (k) { if (k !== "home" && where[k] !== undefined) { o[where[k]] = true; } }); return Object.keys(o).map(Number); });
    S.list.forEach(function (f, i) {
      var todo = next[i].slice(), done = {}, k, m = S.map(f.id);
      while (todo.length) { k = todo.pop(); if (k === i) { break; } if (!done[k]) { done[k] = true; todo = todo.concat(next[k]); } k = null; }
      if (k !== i) { return; }
      Object.keys(m.at).forEach(function (c) { if (m.at[c].arr && m.at[c].home === f.key) { delete m.at[c]; } });
      delete m.bad[f.key]; m.loop[f.key] = true;
    });
  }

  /* ---------- 4. The page ---------- */
  // What to add to "D2 now shows 45": the cells it fills, or what is in the way. b: from sheet.block(key)
  function words(key, b) {
    if (!b) { return ""; }
    if (b.why === "table") { return " A formula cannot spill inside an Excel table. Put it outside the table."; }
    if (b.why) { return b.why === "stuck" ? "" : " It needs " + X.boxText(b.box) + ", but " + b.why + " is in the way."; }
    return b.box.c1 === b.box.c2 && b.box.r1 === b.box.r2 ? "" : " It fills " + X.boxText(b.box) + ".";
  }
  // The line around a spill: blue, or with dashes around the cells that a #SPILL! formula needs. Like Excel, it shows while one of its cells is selected
  function attach(scroll, tds) {
    var el = document.createElement("span");
    el.className = "xl-spillbox"; el.hidden = true; el.setAttribute("aria-hidden", "true");
    scroll.appendChild(el);
    return function (b, cols, rows) {
      var a = b && tds[X.refKey(b.box.c1, b.box.r1)], z = b && tds[X.refKey(Math.min(b.box.c2, cols), Math.min(b.box.r2, rows))];
      el.hidden = !a || !z || a === z && !b.why || b.why === "table";
      if (el.hidden) { return; }
      el.classList.toggle("is-blocked", !!b.why);
      el.style.left = a.offsetLeft - 1 + "px"; el.style.top = a.offsetTop - 1 + "px";
      el.style.width = z.offsetLeft + z.offsetWidth - a.offsetLeft + 1 + "px"; el.style.height = z.offsetTop + z.offsetHeight - a.offsetTop + 1 + "px";
    };
  }
  function help(coarse) { return " A formula can fill many cells: type it in one cell and keep the cells next to it empty. " + (coarse ? "Tap" : "Click") + " one of the answers to see a blue line around all of them. While you type another formula, drag across all the answers to use them, such as D2#."; }

  /* ---------- 5. Checks ---------- */
  function check(c, cells, sh) {
    var b = X.boxOf(c.cell), k = X.refKey(b.c1, b.r1), raw = cells[k] || "", now, mine, got = "";
    if (!X.isFormula(raw)) { return { ok: false, got: k + (raw === "" ? " is empty" : " holds " + raw + ", not a formula") }; }
    if (c.type === "uses_spill") {
      var t = X.formulaText(raw);
      c.refs.some(function (r) { if (t.indexOf(r.toUpperCase()) === -1) { got = k + " should use " + r + ". It has " + raw; } return !!got; });
      return { ok: !got, got: got };
    }
    if (c.type === "if_empty") {
      var fs = 0, short = 0, look = function (n) { if (!n) { return; } if (n.name === "FILTER") { fs++; if (!n.args[2] || n.args[2].type === "blank") { short++; } } [n.l, n.r, n.a].concat(n.args || []).forEach(look); };
      try { look(X.parseFormula(raw.slice(1))); } catch (e) { fs = 0; }
      return { ok: fs > 0 && !short, got: fs ? "FILTER in " + k + " has no If empty part yet" : k + " has no FILTER that works yet" };
    }
    now = sh.block(k);
    if (now && now.why) { return { ok: false, got: k + " shows #SPILL!." + words(k, now).replace(/\.$/, "") }; }
    mine = X.boxKeys(b).filter(function (x) { return x !== k && X.isFormula(cells[x] || ""); })[0];
    if (mine) { return { ok: false, got: mine + " has a formula of its own. Only " + k + " should have one" }; }
    if (!now) { return { ok: false, got: k + " fills only one cell" }; }
    return { ok: X.boxText(now.box) === X.boxText(b), got: k + " fills " + (X.boxText(now.box) === k ? "only one cell" : X.boxText(now.box)) + ", but it should fill " + X.boxText(b) };
  }

  var api = { use: function (lib) { X = lib; }, needs: needs, settle: settle, words: words, attach: attach, help: help, checks: ["spills", "uses_spill", "if_empty"], check: check };
  if (typeof window !== "undefined") { window.ExcelArrays = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
