/* Dynamic arrays for Excel Expert (Section 3): formulas that work on whole ranges, spilling, the # sign, FILTER, SORT, SORTBY, UNIQUE,
   SEQUENCE and RANDARRAY.
   Only the excel-expert/ pages load it, before js/excel-advanced.js. js/excel-course.js calls it (see ARR() there) when a formula needs it, so
   without this file, and for every formula with no array in it, the older engine works exactly as before.

   How it works: needs() says if a formula has an array in it: a range where one value is expected (=B2:B6*C2:C6), a reference such as D2#, or a
   function that gives an array (see ARRAYS). settle() works out all such formulas of a sheet, again and again until nothing changes, because one spill can feed
   another. The answers go in the map that js/excel-course.js already uses for TRANSPOSE: at (the filled cells), bad (#SPILL!) and loop (circular).
   An answer that is not on the sheet, such as FILTER(...) inside SUM, gets a sheet of its own for a moment: its cells have keys such as "~1!A1".

   To add an array function, add it to ARRAYS and to GIVE, and add its name to the quick test in arrays() in js/excel-course.js. To say which parts of a function
   take a whole range, see RANGES.
   Random numbers (RANDARRAY) come from a seed: what is on the sheets, and a number that redraw() changes. So every part of the page sees the same numbers, they
   stay the same while settle() works, and any edit gives new ones. F9 (js/excel-team.js, "calc") calls redraw().
   A sheet's option: "adv": ["arrays"] adds a line about spilling to the help text. The formulas work without it.
   Checks: spills ("cell": "D2:D6": the formula in D2 fills exactly these cells. Copied formulas do not pass) and
     uses_spill ("cell": "F2", "refs": ["D2#"]: the formula uses these) and
     if_empty ("cell": "E2": every FILTER in the formula has its third part, If empty) and
     random ("cell": "B2", "lo": 1, "hi": 6, "whole": true: RANDARRAY in B2 has these limits. With "typed": true, the cells in "cell" hold such numbers) and
     each_once ("cell": "E2:E12", "is": ["Ana", "Ben"]: the cells show each of these one time, in any order).

   Different from Excel:
     Merged cells do not block a spill here. Two formulas that want the same cells: here the lower one, or the one more to the right, shows #SPILL!.
     A spill that is longer than the practice sheet is cut off at its edge. In Manual calculation (js/excel-team.js) a spill is not kept.
     Array constants such as {1,2,3} cannot be typed. Too few or too many parts in a function show #N/A; Excel does not accept the formula.
     Entering the same formula again keeps the same random numbers (change a cell or press F9). SEQUENCE and RANDARRAY make at most 100,000 values. */
(function () {
  "use strict";
  var X = null;
  var ARRAYS = ["FILTER", "TRANSPOSE", "SORT", "SORTBY", "UNIQUE", "SEQUENCE", "RANDARRAY"];   // functions that give an array
  // Which parts of a function take a whole range ("r") or one value ("s"). The last letters after + repeat. A function that is not here takes single values
  var RANGES = { SUM: "+r", AVERAGE: "+r", MIN: "+r", MAX: "+r", COUNT: "+r", COUNTA: "+r", AND: "+r", OR: "+r", MAXA: "+r", COUNTBLANK: "r", SUBTOTAL: "s+r",
    COUNTIF: "rs", SUMIF: "rsr", AVERAGEIF: "rsr", COUNTIFS: "+rs", SUMIFS: "r+rs", AVERAGEIFS: "r+rs", MAXIFS: "r+rs", MINIFS: "r+rs",
    VLOOKUP: "srss", HLOOKUP: "srss", XLOOKUP: "srrsss", MATCH: "srs", INDEX: "rss", LOOKUP: "srr", FILTER: "rrs", TRANSPOSE: "r",
    SORT: "rsss", SORTBY: "r+rs", UNIQUE: "rss", WORKDAY: "ssr", NETWORKDAYS: "ssr" };
  var CELLS_ONLY = /^(COUNTIF|SUMIF|AVERAGEIF|COUNTIFS|SUMIFS|AVERAGEIFS|MAXIFS|MINIFS|COUNTBLANK|SUBTOTAL)$/;   // Excel takes only cells of the sheet here, not worked-out arrays
  var PASSES = 20, MOST = 100000;
  var drawn = Math.floor(Math.random() * 1e9);   // changes with F9, and each time the page opens
  var sheets = [];   // what draws each sheet on the page again

  /* ---------- 0. Random numbers ---------- */
  function hash(text) { for (var h = 2166136261, i = 0; i < text.length; i++) { h = Math.imul(h ^ text.charCodeAt(i), 16777619); } return h >>> 0; }
  function dice(seed) {   // gives a function that gives the next number from 0 up to 1 (mulberry32)
    var s = hash(seed);
    return function () { s = s + 0x6D2B79F5 | 0; var t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  }
  function stamp(cells) { return Object.keys(cells).filter(function (k) { return cells[k] != null && cells[k] !== ""; }).sort().map(function (k) { return k + "=" + cells[k]; }).join("\n"); }
  function redraw(list) {   // list: the cells of each sheet. New random numbers, if there are any: true or false
    var any = list.some(function (cells) { return Object.keys(cells).some(function (k) { return X.isFormula(cells[k] || "") && /RANDARRAY/i.test(cells[k]); }); });
    if (any) { drawn++; sheets.forEach(function (paint) { paint(); }); }   // every sheet on the page shows its new numbers, as every open workbook does in Excel
    return any;
  }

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
    var made = 0, own = {}, rolls = 0;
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
      if (/^(NET)?WORKDAYS?$/.test(n.name) && n.args.slice(0, 2).some(function (a) { return a.type === "range" || a.type === "spill"; })) { throw new X.XlError("#VALUE!"); }   // Excel takes one date here, not a range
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
    // One value for a part of a function, or std when it is left out. num: it must be a number. An array gives its first value
    function part(n, std, num) {
      var v = !n || n.type === "blank" ? std : go(n);
      if (isArr(v)) { v = v.rows[0][0]; }
      if (X.isErr(v)) { throw v; }
      if (v === null) { v = 0; }
      if (num) { v = typeof v === "boolean" ? Number(v) : typeof v === "string" && v.trim() !== "" ? Number(v) : v; if (typeof v !== "number" || !isFinite(v)) { throw new X.XlError("#VALUE!"); } }
      return v;
    }
    function flag(n) { return !!n && n.type !== "blank" && X.toBool(part(n, false)); }
    function order(n) { var o = part(n, 1, true); if (o !== 1 && o !== -1) { throw new X.XlError("#VALUE!"); } return o; }
    function flip(t) { return new Arr(t.rows[0].map(function (_, c) { return t.rows.map(function (row) { return row[c]; }); })); }
    function sorted(rows, keys) {   // keys: [{ v: one value for each row, o: 1 or -1 }]. Equal rows keep their order, and empty cells go last
      return rows.map(function (row, i) { return { row: row, i: i }; }).sort(function (x, y) {
        for (var k = 0; k < keys.length; k++) { var c = X.sortCmp(keys[k].v[x.i], keys[k].v[y.i], keys[k].o === -1); if (c) { return c; } }
        return x.i - y.i;
      }).map(function (x) { return x.row; });
    }
    function size(a) {   // the rows and columns of SEQUENCE and RANDARRAY
      var h = Math.trunc(part(a[0], 1, true)), w = Math.trunc(part(a[1], 1, true));
      if (h < 0 || w < 0 || h * w > MOST) { throw new X.XlError("#VALUE!"); }
      if (!h || !w) { throw new X.XlError("#CALC!"); }
      return { h: h, w: w };
    }
    function fill(z, fn) { var rows = []; for (var r = 0; r < z.h; r++) { rows.push([]); for (var c = 0; c < z.w; c++) { rows[r].push(fn(r * z.w + c)); } } return new Arr(rows); }
    var GIVE = {
      SORT: function (a) {   // SORT(array, [sort_index], [sort_order], [by_col])
        var across = flag(a[3]), t = table(a[0]), at1 = Math.trunc(part(a[1], 1, true)), o = order(a[2]);
        if (across) { t = flip(t); }
        if (at1 < 1 || at1 > t.w) { throw new X.XlError("#VALUE!"); }
        t = new Arr(sorted(t.rows, [{ v: t.rows.map(function (r) { return r[at1 - 1]; }), o: o }]));
        return across ? flip(t) : t;
      },
      SORTBY: function (a) {   // SORTBY(array, by_array1, [sort_order1], [by_array2, sort_order2], ...): each by_array is one column as tall as the array, or one row as wide
        var t = table(a[0]), keys = [], across = null;
        for (var i = 1; i < a.length; i += 2) {
          var b = table(a[i]), down = b.w === 1 && b.h === t.h, side = b.h === 1 && b.w === t.w;
          if (across === null) { across = !down; }
          if (across ? !side : !down) { throw new X.XlError("#VALUE!"); }
          keys.push({ v: across ? b.rows[0] : b.rows.map(function (r) { return r[0]; }), o: order(a[i + 1]) });
        }
        if (across) { t = flip(t); }
        t = new Arr(sorted(t.rows, keys));
        return across ? flip(t) : t;
      },
      UNIQUE: function (a) {   // UNIQUE(array, [by_col], [exactly_once]): capital letters do not matter
        var across = flag(a[1]), once = flag(a[2]), t = table(a[0]), seen = {}, ids, keep;
        if (across) { t = flip(t); }
        ids = t.rows.map(function (r) { return JSON.stringify(r.map(function (v) { return v === null ? null : X.isErr(v) ? { e: v.code } : typeof v === "string" ? v.toLowerCase() : v; })); });
        ids.forEach(function (k) { seen["#" + k] = (seen["#" + k] || 0) + 1; });
        keep = t.rows.filter(function (_, i) { return once ? seen["#" + ids[i]] === 1 : ids.indexOf(ids[i]) === i; });
        if (!keep.length) { throw new X.XlError("#CALC!"); }
        t = new Arr(keep);
        return across ? flip(t) : t;
      },
      SEQUENCE: function (a) {   // SEQUENCE(rows, [columns], [start], [step])
        var z = size(a), from = part(a[2], 1, true), step = part(a[3], 1, true);
        return fill(z, function (i) { return Number((from + i * step).toPrecision(15)); });
      },
      RANDARRAY: function (a) {   // RANDARRAY([rows], [columns], [min], [max], [whole_number])
        var z = size(a), lo = part(a[2], 0, true), hi = part(a[3], 1, true), whole = flag(a[4]), next = dice((get.seed || "") + "|" + (rolls++));
        if (lo > hi || whole && (lo % 1 || hi % 1)) { throw new X.XlError("#VALUE!"); }
        return fill(z, function () { var u = next(); return whole ? lo + Math.floor(u * (hi - lo + 1)) : lo + u * (hi - lo); });
      }
    };
    var PARTS = { SORT: [1, 4], SORTBY: [2, 99], UNIQUE: [1, 3], SEQUENCE: [1, 4], RANDARRAY: [0, 5] };   // the fewest and the most parts
    function give(n) {
      var a = n.args, t, inc, keep = [], down;
      if (GIVE[n.name]) {
        if (a.length < PARTS[n.name][0] || a.length > PARTS[n.name][1] || /^(SORT|SORTBY|UNIQUE)$/.test(n.name) && a[0].type === "blank") { throw new X.XlError("#N/A"); }
        return GIVE[n.name](a);
      }
      if (n.name === "TRANSPOSE") {
        if (a.length !== 1) { throw new X.XlError("#N/A"); }
        return flip(table(a[0]));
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
    var before = "", stuck = {}, n, res, seed = drawn + "|" + S.ids.map(function (id) { return stamp(S.cells(id)); }).join("|");
    function full(id, k) { return id === S.near ? k : id + "!" + k; }
    for (n = 0; n < PASSES; n++) {
      S.clear();
      res = S.list.map(function (f) {
        var seen = {}, get = function (k) { return S.get(k, seen); }, out = { seen: seen };
        get.off = S.get.off; get.raw = S.get.raw; get.seed = seed + "|" + full(f.id, f.key);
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
  function attach(scroll, tds, paint) {
    sheets.push(paint);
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
    if (c.type === "each_once") {
      var left = c.is.slice(), odd = "";
      X.boxKeys(b).some(function (x) {
        var v = sh.value(x), i = left.map(X.loose).indexOf(X.loose(X.display(v)));
        if (v === null || v === "") { odd = x + " is empty"; } else if (i === -1) { odd = x + " shows " + X.display(v) + (c.is.some(function (w) { return X.loose(w) === X.loose(X.display(v)); }) ? " again" : ""); } else { left.splice(i, 1); }
        return !!odd;
      });
      return { ok: !odd, got: odd };
    }
    if (c.type === "random" && c.typed) {
      X.boxKeys(b).some(function (x) {
        var v = sh.value(x);
        if (X.isFormula(cells[x] || "")) { got = x + " still holds a formula"; }
        else if (typeof v !== "number") { got = v === null || v === "" ? x + " is empty" + (sh.spill(x) ? " under its answer" : "") : x + " does not hold a number"; }
        else if (v < c.lo || v > c.hi || c.whole && v % 1) { got = x + " holds " + X.display(v); }
        return !!got;
      });
      return { ok: !got, got: got };
    }
    if (!X.isFormula(raw)) { return { ok: false, got: k + (raw === "" ? " is empty" : " holds " + raw + ", not a formula") }; }
    if (c.type === "random") {
      var rn = null, seek = function (n) { if (!n || rn) { return; } if (n.name === "RANDARRAY") { rn = n; return; } [n.l, n.r, n.a].concat(n.args || []).forEach(seek); }, val = function (i, std) { var g = rn.args[i]; return !g || g.type === "blank" ? std : X.evalNode(g, sh.value); };
      try { seek(X.parseFormula(raw.slice(1))); if (!rn) { return { ok: false, got: k + " has no RANDARRAY yet" }; }
        var lo = val(2, 0), hi = val(3, 1), wh = X.toBool(val(4, false));
        got = lo !== c.lo ? "The smallest number is " + X.display(lo) + ", but it should be " + c.lo : hi !== c.hi ? "The biggest number is " + X.display(hi) + ", but it should be " + c.hi : wh !== !!c.whole ? "The numbers should be " + (c.whole ? "whole. Add TRUE at the end" : "decimals, so leave out TRUE") : "";
      } catch (e) { got = k + " has no RANDARRAY that works yet"; }
      return { ok: !got, got: got };
    }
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

  var api = { use: function (lib) { X = lib; }, needs: needs, settle: settle, words: words, attach: attach, help: help, redraw: redraw, checks: ["spills", "uses_spill", "if_empty", "random", "each_once"], check: check };
  if (typeof window !== "undefined") { window.ExcelArrays = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
