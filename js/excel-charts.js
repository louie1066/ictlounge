/* Excel Advanced, Section 8: exam charts. Only the excel-advanced/ pages load this file, before js/excel-advanced.js, which calls it
   (window.ExcelExamCharts) when a sheet has "charts" in its "adv" list, or "chart" in its "state". The simple charts of Excel Basic stay in js/excel-course.js.

   What it adds: a chart of separate ranges (A3:A9,D3:E9), Switch Row/Column, combination charts with a secondary axis, the scale of each number axis,
   labels with a name, a value or a percentage, and a pie sector that is pulled out. A sheet holds one chart, which is drawn under the cells.

   A sheet can start with a chart: "state": {"chart": {"src": "A3:A9,D3:E9", "type": "combo" (column, bar, line, pie), "swap": true (Switch Row/Column),
     "ser": [{"t": "column"}, {"t": "line", "a2": true}] (combo only: the type of each series, a2 for the secondary axis), "title", "x", "y", "y2" (titles; x is
     the horizontal one, y2 the secondary one), "legend": true, "lab": {"name": true, "value": true, "pct": true, "pos": "out"}, "scale": {"y": [0, 5000, 1000],
     "y2": [0, 25, 5]} (minimum, maximum, interval; null is automatic), "out": {"2": 20} (sector number from 0, and how far in percent)}}.

   Solution lines: "Insert Column chart: A3:A9,D3:E9", "Chart data: A3:A9,C3:C9", "Change to Line chart", "Combo: Visitors = Column, Temperature = Line (secondary axis)",
     "Switch Row/Column", "Give it the title: Text", "Horizontal title: Text", "Vertical title: Text", "Secondary title: Text", "Turn the legend off" (or on),
     "Primary scale: 0 to 5000, interval 1000", "Secondary scale: 0 to 25, interval 5" ("auto" for any of them), "Labels: Category name, Percentage (Outside End)", "Labels: none",
     "Pull out Slide photos: 20%", "Delete the chart".
   Check exam_chart (the "cell" is not used), any of: "kind" (or a list), "series" (the names, in any order), "cats" (the categories, in any order), "combo": {"Temperature": ["line", true]},
     "title", "x", "y", "y2" (true, or text it must hold), "legend", "labels": ["name", "pct"] (exactly these), "pos", "scale": {"y": [0, 5000, 1000]}, "out": ["Slide photos"] (the only sectors pulled out).

   Parts: 1. The numbers   2. Drawing   3. Changes   4. Solution lines and checks   5. The chart on the page */
(function () {
  "use strict";
  var X = null, K = null;   // the helpers of js/excel-course.js, and its chart helpers
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  var TYPES = ["column", "bar", "line", "pie", "combo"];
  var NAMES = { column: "Column", bar: "Bar", line: "Line", pie: "Pie", combo: "Combo" };
  var POS = { out: "Outside End", in: "Inside End", mid: "Center" };
  var PARTS = [["name", "Category name"], ["value", "Value"], ["pct", "Percentage"]];

  /* ---------- 1. The numbers ---------- */
  // "A3:A9, D3:E9" -> the boxes, from left to right and from top to bottom, or null when a part is not a range
  function areas(text) {
    var out = String(text || "").replace(/[$\s=]/g, "").toUpperCase().split(",").filter(Boolean).map(function (t) { return X.boxOf(t); });
    if (!out.length || out.some(function (b) { return !b; })) { return null; }
    return out.sort(function (a, b) { return a.c1 - b.c1 || a.r1 - b.r1; });
  }
  function srcText(list) { return list.map(function (b) { return X.boxText(b); }).join(","); }
  // Why these ranges cannot make a chart, or "". Together they must make a rectangle
  function badSrc(list) {
    if (!list) { return "Type one or more ranges, such as A3:A9,D3:E9."; }
    if (list.length < 2) { return ""; }
    var f = list[0], over = list.some(function (a, i) { return list.some(function (b, k) { return k > i && a.c1 <= b.c2 && b.c1 <= a.c2 && a.r1 <= b.r2 && b.r1 <= a.r2; }); });
    if (over) { return "Some cells are in two of the ranges. Select each column only once."; }
    if (list.every(function (b) { return b.r1 === f.r1 && b.r2 === f.r2; }) || list.every(function (b) { return b.c1 === f.c1 && b.c2 === f.c2; })) { return ""; }
    var odd = list.filter(function (b) { return b.r1 !== f.r1 || b.r2 !== f.r2; })[0];
    return X.boxText(f) + " and " + X.boxText(odd) + " do not start and end on the same rows, so Excel cannot draw the right chart. Select them again.";
  }
  /* The numbers of a chart, read the way Excel reads them: the top row holds the headings and the first column holds the categories when they have no
     numbers in them, or when the corner cell is empty. Then every column is a series (or every row, after Switch Row/Column). */
  function data(ch, read) {
    var list = areas(ch.src), rows = [], side;
    if (!list) { return null; }
    side = list.every(function (b) { return b.r1 === list[0].r1 && b.r2 === list[0].r2; });
    list.forEach(function (b, i) {
      var part = read(X.boxText(b));
      if (side) { part.forEach(function (r, k) { rows[k] = (rows[k] || []).concat(r); }); } else { rows = rows.concat(part); }
    });
    var num = function (v) { return typeof v === "number"; }, empty = function (v) { return v === null || v === ""; };
    var corner = rows.length > 1 && rows[0].length > 1 && empty(rows[0][0]);
    var head = rows.length > 1 && (corner || !rows[0].some(num)), first = rows[0].length > 1 && (corner || !rows.slice(head ? 1 : 0).some(function (r) { return num(r[0]); }));
    var body = rows.slice(head ? 1 : 0), top = head ? rows[0].slice(first ? 1 : 0) : null;
    var text = function (v) { return empty(v) ? "" : X.display(v); };
    var down = body.map(function (r, i) { return first ? text(r[0]) : ""; }), grid = body.map(function (r) { return r.slice(first ? 1 : 0); });
    var across = grid[0].map(function (v, i) { return top ? text(top[i]) : ""; });
    if (ch.swap) { var t = down; down = across; across = t; grid = (grid[0] || []).map(function (v, i) { return grid.map(function (r) { return r[i]; }); }); }
    var series = across.map(function (n, i) { return { name: n || "Series" + (i + 1), named: !!n, vals: grid.map(function (r) { return num(r[i]) ? r[i] : null; }) }; });
    return { cats: down.map(function (c, i) { return c || String(i + 1); }), series: series, nums: series.some(function (s) { return s.vals.some(function (v) { return v !== null; }); }) };
  }
  function seriesOf(ch, d) { return ch.type === "pie" ? d.series.slice(0, 1) : d.series; }
  function kindOf(ch, i) { return ch.type === "combo" ? ((ch.ser || [])[i] || { t: "column" }) : { t: ch.type, a2: false }; }
  function hasSecond(ch) { return ch.type === "combo" && (ch.ser || []).some(function (s) { return s.a2; }); }
  /* The scale of an axis: set is [minimum, maximum, interval], and null is automatic. Excel starts an automatic axis at 0, unless the values are close
     together (less than one sixth of the biggest value). */
  function scaleOf(vals, set) {
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals), s = set || [null, null, null], a, z, step;
    if (!vals.length) { lo = 0; hi = 1; }
    var close = lo > 0 && hi > lo && (hi - lo) / hi < 1 / 6;
    a = s[0] !== null ? s[0] : lo < 0 ? lo : close ? lo - (hi - lo) / 2 : 0;
    z = s[1] !== null ? s[1] : hi <= 0 ? 0 : hi + (hi - (close ? lo : Math.min(lo, 0))) * 0.05;
    if (z <= a) { z = a + (s[2] || 1); }
    step = s[2];
    if (step === null) { var raw = (z - a) / 6, p = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10)), f = raw / p; step = (f <= 1 ? 1 : f <= 2 ? 2 : f <= 5 ? 5 : 10) * p; }
    if (s[0] === null) { a = Math.floor(a / step + 1e-9) * step; }
    if (s[1] === null) { z = Math.ceil((z - a) / step - 1e-9) * step + a; }
    var ticks = [];
    for (var i = 0; i <= 60 && a + i * step <= z + step / 1e6; i++) { ticks.push(Math.round((a + i * step) * 1e9) / 1e9); }
    return { lo: a, hi: z, step: step, ticks: ticks };
  }
  function valsOn(ch, d, second) { var out = []; seriesOf(ch, d).forEach(function (s, i) { if (!!kindOf(ch, i).a2 === second) { s.vals.forEach(function (v) { if (v !== null) { out.push(v); } }); } }); return out; }

  /* ---------- 2. Drawing: SVG text in a viewBox of 440 by 320, white in both themes, like a chart in Excel ---------- */
  var W = 440, H = 320;
  function n1(v) { return v.toFixed(1); }
  function T(x, y, s, cls, anchor, more) { return K.text(x, y, s, ' class="' + (cls || "xl-ch-text") + '" text-anchor="' + (anchor || "middle") + '"' + (more || "")); }
  function colour(i) { return K.colours[i % K.colours.length]; }
  function labelText(lab, name, v, sum) {   // the lines of one label
    var out = [];
    if (lab.name) { out.push(name); }
    if (lab.value) { out.push(K.tick(v)); }
    if (lab.pct && sum) { out.push(Math.round(v / sum * 100) + "%"); }
    return out;
  }
  function svg(ch, d, picked) {
    var out = ['<rect class="xl-ch-bg" x="0.5" y="0.5" width="' + (W - 1) + '" height="' + (H - 1) + '" rx="3"/>'], top = 14, bottom = H - 10, left = 12, right = W - 12;
    var wrap = function () { return '<svg class="xl-ch-svg" viewBox="0 0 ' + W + " " + H + '" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">' + out.join("") + "</svg>"; };
    if (ch.title) { out.push(T(W / 2, 28, K.fit(ch.title, W - 20), "xl-ch-title")); top = 44; }
    if (!d || !d.nums) { out.push(T(W / 2, (top + bottom) / 2, "No numbers to draw in " + ch.src)); return wrap(); }
    var ser = seriesOf(ch, d), pie = ch.type === "pie", lab = ch.lab || {};
    if (ch.legend) {
      var items = (pie ? d.cats : ser.map(function (s) { return s.name; })).map(function (s, i) { var t = K.fit(s, 170); return { t: t, w: 34 + t.length * 7.2, i: i }; }), lines = [[]], lw = [0];
      items.forEach(function (it) { var k = lines.length - 1; if (lw[k] + it.w > W - 16 && lines[k].length) { lines.push([]); lw.push(0); k++; } lines[k].push(it); lw[k] += it.w; });
      bottom -= lines.length * 19 + 2;
      lines.forEach(function (line, li) {
        var x = (W - lw[li]) / 2, y = bottom + 17 + li * 19;
        line.forEach(function (it) {
          var c = colour(it.i);
          out.push(!pie && kindOf(ch, it.i).t === "line" ? '<path class="xl-ch-line" stroke="' + c + '" d="M' + n1(x - 2) + " " + (y - 4) + "H" + n1(x + 14) + '"/><circle cx="' + n1(x + 6) + '" cy="' + (y - 4) + '" r="3.5" fill="' + c + '"/>'
            : '<rect x="' + n1(x) + '" y="' + (y - 10) + '" width="12" height="12" fill="' + c + '"/>');
          out.push(T(x + 18, y, it.t, "", "start"));
          x += it.w;
        });
      });
    }
    if (pie) { drawPie(ch, d, out, { x1: left, x2: right, y1: top, y2: bottom }, picked); return wrap(); }
    drawAxes(ch, d, ser, lab, out, { x1: left, x2: right, y1: top, y2: bottom });
    return wrap();
  }
  function drawPie(ch, d, out, b, picked) {
    var vals = d.series[0].vals.map(function (v) { return v !== null && v > 0 ? v : 0; }), sum = vals.reduce(function (p, q) { return p + q; }, 0), lab = ch.lab || {}, pull = ch.out || {};
    var cx = (b.x1 + b.x2) / 2, cy = (b.y1 + b.y2) / 2;
    if (!sum) { out.push(T(cx, cy, "Every value is 0 or less")); return; }
    var on = lab.name || lab.value || lab.pct, lines = (lab.name ? 1 : 0) + (lab.value ? 1 : 0) + (lab.pct ? 1 : 0);
    var far = Math.max.apply(null, [0].concat(Object.keys(pull).map(function (k) { return pull[k]; }))) / 100;
    var room = Math.min((b.y2 - b.y1) / 2 - (on && lab.pos === "out" ? 14 + lines * 8 : 4), (b.x2 - b.x1) / 2 - (on && lab.pos === "out" ? (lab.name ? 84 : 44) : 4));
    var R = room / (1 + far), a = -Math.PI / 2, texts = [];   // as in Excel, the pie gets smaller when a sector moves out, so that all of it fits
    vals.forEach(function (v, i) {
      if (!v) { return; }
      var z = a + v / sum * 2 * Math.PI, mid = (a + z) / 2, off = R * (pull[i] || 0) / 100, ox = cx + off * Math.cos(mid), oy = cy + off * Math.sin(mid), c = colour(i);
      var p = function (t, r) { return n1(ox + r * Math.cos(t)) + " " + n1(oy + r * Math.sin(t)); };
      var cls = "xl-ch-slice" + (picked === "all" || picked === i ? " is-picked" : "");
      out.push(v === sum ? '<circle data-slice="' + i + '" class="' + cls + '" cx="' + n1(ox) + '" cy="' + n1(oy) + '" r="' + n1(R) + '" fill="' + c + '"/>'
        : '<path data-slice="' + i + '" class="' + cls + '" fill="' + c + '" d="M' + n1(ox) + " " + n1(oy) + " L" + p(a, R) + " A" + n1(R) + " " + n1(R) + " 0 " + (z - a > Math.PI ? 1 : 0) + " 1 " + p(z, R) + 'Z"/>');
      if (on) {
        var say = labelText(lab, d.cats[i], v, sum), outside = lab.pos === "out", dist = outside ? R + 10 : R * (lab.pos === "mid" ? 0.5 : 0.68), x = ox + dist * Math.cos(mid), y = oy + dist * Math.sin(mid), co = Math.cos(mid);
        var anchor = outside ? (co > 0.25 ? "start" : co < -0.25 ? "end" : "middle") : "middle", cl = outside ? "xl-ch-text xl-ch-lab" : K.light(c) ? "xl-ch-in xl-ch-in--dark" : "xl-ch-in";
        if (outside && Math.sin(mid) < -0.5) { y -= (say.length - 1) * 7; } else if (outside && Math.sin(mid) > 0.5) { y += (say.length - 1) * 7 + 4; }
        say.forEach(function (t, k) { texts.push(T(x, y + 5 + (k - (say.length - 1) / 2) * 16, K.fit(t, outside ? 100 : 90), cl, anchor)); });
      }
      a = z;
    });
    out.push('<g pointer-events="none">' + texts.join("") + "</g>");
  }
  function drawAxes(ch, d, ser, lab, out, b) {
    var bar = ch.type === "bar", two = hasSecond(ch), set = ch.scale || {}, s1 = scaleOf(valsOn(ch, d, false), set.y), s2 = two ? scaleOf(valsOn(ch, d, true), set.y2) : null;
    var wide = function (sc) { return Math.max.apply(null, sc.ticks.map(function (v) { return K.tick(v).length; })) * 7.2 + 8; }, longest = Math.max.apply(null, d.cats.map(function (c) { return c.length; })) * 7.2;
    if (ch.x) { out.push(T(W / 2, b.y2 - 3, K.fit(ch.x, W - 40), "xl-ch-axt")); b.y2 -= 20; }
    var side = function (t, x) { var y = n1((b.y1 + b.y2) / 2); out.push(T(x, Number(y), K.fit(t, b.y2 - b.y1), "xl-ch-axt", "middle", ' transform="rotate(-90 ' + x + " " + y + ')"')); };
    if (ch.y) { side(ch.y, b.x1 + 8); b.x1 += 20; }
    if (two && ch.y2) { side(ch.y2, b.x2 - 1); b.x2 -= 20; }
    var pl = b.x1 + (bar ? Math.min(130, longest + 8) : wide(s1)), pr = b.x2 - (two ? wide(s2) : bar ? 14 : 0), n = d.cats.length, band = (pr - pl) / n;
    var turn = !bar && longest > band - 2, pt = b.y1 + 4, pb = b.y2 - (turn ? Math.min(72, longest * 0.68 + 14) : 20), inside = [], marks = [];
    var at = function (sc, v) { return bar ? pl + (v - sc.lo) / (sc.hi - sc.lo) * (pr - pl) : pb - (v - sc.lo) / (sc.hi - sc.lo) * (pb - pt); };
    var line = function (cls, x1, y1, x2, y2) { return '<line class="' + cls + '" x1="' + n1(x1) + '" y1="' + n1(y1) + '" x2="' + n1(x2) + '" y2="' + n1(y2) + '"/>'; };
    s1.ticks.forEach(function (v) {
      var q = at(s1, v);
      out.push(bar ? line("xl-ch-grid", q, pt, q, pb) + T(q, pb + 16, K.tick(v)) : line("xl-ch-grid", pl, q, pr, q) + T(pl - 6, q + 4.5, K.tick(v), "", "end"));
    });
    if (two) { s2.ticks.forEach(function (v) { out.push(T(pr + 6, at(s2, v) + 4.5, K.tick(v), "", "start")); }); }
    d.cats.forEach(function (c, i) {
      if (bar) { out.push(T(pl - 6, pb - (pb - pt) / n * (i + 0.5) + 4.5, K.fit(c, 124), "", "end")); return; }
      var x = pl + band * (i + 0.5);
      out.push(turn ? T(x + 4, pb + 14, K.fit(c, 92), "", "end", ' transform="rotate(-42 ' + n1(x + 4) + " " + n1(pb + 14) + ')"') : T(x, pb + 16, c));
    });
    // Columns and bars first and lines on top. The columns of the secondary axis stand in front of the others, as in Excel
    var clip = function (sc, v) { return Math.max(sc.lo, Math.min(sc.hi, v)); };
    [false, true].forEach(function (a2) {
      var group = ser.map(function (s, i) { return i; }).filter(function (i) { return kindOf(ch, i).t !== "line" && !!kindOf(ch, i).a2 === a2; }), sc = a2 ? s2 : s1, size = bar ? (pb - pt) / n : band, thick = size * 0.66 / (group.length || 1);
      group.forEach(function (i, g) {
        ser[i].vals.forEach(function (v, k) {
          if (v === null) { return; }
          var base = at(sc, clip(sc, 0)), end = at(sc, clip(sc, v)), cut = v > sc.hi || v < sc.lo, q = size * k + size * 0.17 + thick * g, x, y;
          if (bar) { y = pb - q - thick; inside.push(rect(Math.min(base, end), y, Math.max(0.5, Math.abs(end - base)), thick - 1, i)); } else { x = pl + q; inside.push(rect(x, Math.min(base, end), thick - 1, Math.max(0.5, Math.abs(end - base)), i)); }
          if (shows(lab)) {
            var t = labelText({ name: lab.name, value: lab.value }, d.cats[k], v).join(", "), p = lab.pos || "out", cl = p === "out" || cut ? "xl-ch-text xl-ch-lab" : K.light(colour(i)) ? "xl-ch-in xl-ch-in--dark" : "xl-ch-in", up = v >= 0 ? 1 : -1;
            if (bar) { marks.push(p === "out" ? T(end + 4 * up, y + thick / 2 + 4.5, t, cl, up > 0 ? "start" : "end") : T(p === "in" ? end - 4 * up : (base + end) / 2, y + thick / 2 + 4.5, t, cl, p === "mid" ? "middle" : up > 0 ? "end" : "start")); }
            else { marks.push(T(x + thick / 2, p === "out" ? end + (up > 0 ? -4 : 14) : p === "in" ? end + (up > 0 ? 15 : -5) : (base + end) / 2 + 4.5, t, cl)); }
          }
        });
      });
    });
    function rect(x, y, w, h, i) { return '<rect class="xl-ch-bar" x="' + n1(x) + '" y="' + n1(y) + '" width="' + n1(Math.max(1, w)) + '" height="' + n1(Math.max(0.5, h)) + '" fill="' + colour(i) + '"/>'; }
    ser.forEach(function (s, i) {
      if (kindOf(ch, i).t !== "line") { return; }
      var sc = kindOf(ch, i).a2 ? s2 : s1, path = "", pen = false, dots = "";
      s.vals.forEach(function (v, k) {
        if (v === null) { pen = false; return; }
        var x = pl + band * (k + 0.5), y = at(sc, v);
        path += (pen ? " L" : " M") + n1(x - pl) + " " + n1(y - pt); pen = true;
        if (v < sc.lo || v > sc.hi) { return; }
        dots += '<circle class="xl-ch-dot" cx="' + n1(x) + '" cy="' + n1(y) + '" r="4" fill="' + colour(i) + '"/>';
        if (shows(lab)) { marks.push(T(x, y - 9, labelText({ name: lab.name, value: lab.value }, d.cats[k], v).join(", "), "xl-ch-text xl-ch-lab")); }
      });
      inside.push('<svg x="' + n1(pl) + '" y="' + n1(pt) + '" width="' + n1(pr - pl) + '" height="' + n1(pb - pt) + '" overflow="hidden"><path class="xl-ch-line" stroke="' + colour(i) + '" d="' + path.trim() + '"/></svg>' + dots);   // a line outside the scale is cut off
    });
    var zero = at(s1, clip(s1, 0));
    out.push(inside.join("") + (bar ? line("xl-ch-axis", zero, pt, zero, pb) : line("xl-ch-axis", pl, zero, pr, zero)) + marks.join(""));
  }
  function shows(lab) { return !!(lab && (lab.name || lab.value)); }
  function cutOff(ch, d) {   // the values that the scale does not show
    var out = [];
    if (ch.type === "pie" || !d || !d.nums) { return out; }
    [false, true].forEach(function (a2) {
      if (a2 && !hasSecond(ch)) { return; }
      var sc = scaleOf(valsOn(ch, d, a2), (ch.scale || {})[a2 ? "y2" : "y"]);
      seriesOf(ch, d).forEach(function (s, i) { if (!!kindOf(ch, i).a2 === a2) { s.vals.forEach(function (v, k) { if (v !== null && (v > sc.hi || v < sc.lo)) { out.push(d.cats[k] + " (" + K.tick(v) + ")"); } }); } });
    });
    return out;
  }
  // Words for screen readers
  function words(ch, d) {
    var t = [NAMES[ch.type] + " chart of " + ch.src.replace(/,/g, " and "), ch.title ? "title: " + ch.title : "no title"], set = ch.scale || {};
    if (ch.x) { t.push("horizontal axis title: " + ch.x); }
    if (ch.y) { t.push("vertical axis title: " + ch.y); }
    if (ch.y2) { t.push("secondary axis title: " + ch.y2); }
    t.push(ch.legend ? "legend on" : "no legend");
    if (d && d.nums) {
      if (ch.type !== "pie") { [["y", false], ["y2", true]].forEach(function (q) { if (q[1] && !hasSecond(ch)) { return; } var s = scaleOf(valsOn(ch, d, q[1]), set[q[0]]); t.push((q[1] ? "secondary" : "main") + " scale from " + K.tick(s.lo) + " to " + K.tick(s.hi) + " in steps of " + K.tick(s.step)); }); }
      var sum = ch.type === "pie" ? d.series[0].vals.reduce(function (a, v) { return a + Math.max(0, v || 0); }, 0) : 0;
      seriesOf(ch, d).forEach(function (s, i) {
        t.push(s.name + (ch.type === "combo" ? " (" + kindOf(ch, i).t + (kindOf(ch, i).a2 ? ", secondary axis" : "") + ")" : "") + ": " + d.cats.map(function (c, k) { return c + " " + (s.vals[k] === null ? "no value" : K.tick(s.vals[k])) + (sum ? " (" + Math.round(Math.max(0, s.vals[k] || 0) / sum * 100) + "%" + ((ch.out || {})[k] ? ", pulled out" : "") + ")" : ""); }).join(", "));
      });
    }
    return t.join(". ") + ".";
  }

  /* ---------- 3. Changes ----------
     read(box): the values in the cells now. start() and apply() are called by js/excel-advanced.js. */
  function start(o) {
    if (!o) { return null; }
    var pie = o.type === "pie", t = function (v) { return v === undefined || v === null || v === false ? null : String(v); };
    return { src: srcText(areas(o.src)), type: o.type, swap: !!o.swap, ser: o.type === "combo" ? copy(o.ser || []).map(function (s) { return { t: s.t, a2: !!s.a2 }; }) : null, title: t(o.title), x: pie ? null : t(o.x), y: pie ? null : t(o.y), y2: t(o.y2),
      legend: !!o.legend, lab: o.lab ? Object.assign({ name: false, value: false, pct: false, pos: "out" }, o.lab) : null, scale: copy(o.scale || {}), out: copy(o.out || {}) };
  }
  function setType(ch, type, d) {
    if (type === ch.type) { return; }
    if (type === "pie") { ch.x = ch.y = null; ch.scale = {}; ch.legend = true; } else if (ch.type === "pie") { ch.legend = d.series.length > 1; ch.out = {}; if (ch.lab) { ch.lab.pct = false; if (!shows(ch.lab)) { ch.lab = null; } } }
    ch.ser = type === "combo" ? d.series.map(function (s, i) { return { t: i && i === d.series.length - 1 ? "line" : "column", a2: false }; }) : null;   // Excel's first idea: the last series is a line
    if (type !== "combo") { ch.y2 = null; delete ch.scale.y2; }
    if (type === "line" || type === "combo") { if (ch.lab) { ch.lab.pos = "out"; } }
    ch.type = type;
  }
  // One change to the sheet s. Returns "" or why not
  function apply(s, op, read) {
    var ch = s.cx, n, d, list, why;
    if (op.ins) {
      list = areas(op.ins.src); why = badSrc(list);
      if (why) { return why; }
      n = { src: srcText(list), type: "column", swap: false, ser: null, title: null, x: null, y: null, y2: null, legend: false, lab: null, scale: {}, out: {} };
      d = data(n, read);
      if (!d.nums) { return n.src + " has no numbers to draw."; }
      if (d.series.length > 1 && d.series.length >= d.cats.length) { n.swap = true; d = data(n, read); }   // Excel puts the longer side along the axis
      if (op.ins.type === "combo" && d.series.length < 2) { return "A combo chart needs at least two series. Select one more column of numbers."; }
      n.legend = d.series.length > 1;
      setType(n, op.ins.type, d);
      n.title = (d.series.length === 1 || n.type === "pie") && d.series[0].named ? d.series[0].name : "Chart Title";
      s.cx = n;
      return "";
    }
    if (!ch) { return "Insert a chart first."; }
    if (op.del) { s.cx = null; return ""; }
    n = copy(ch);
    if (op.src) {
      list = areas(op.src); why = badSrc(list);
      if (why) { return why; }
      n.src = srcText(list); d = data(n, read);
      if (!d.nums) { return n.src + " has no numbers to draw."; }
      if (n.type === "combo" && d.series.length < 2) { return "A combo chart needs at least two series. Select one more column of numbers."; }
      if (d.series.length !== data(ch, read).series.length) { if (n.type === "combo") { n.type = "column"; setType(n, "combo", d); } if (n.type !== "pie") { n.legend = d.series.length > 1; } }
      n.out = {};
    }
    if (op.swap) { if (n.type === "combo") { return "Change the combo chart to a column chart first."; } n.swap = !n.swap; n.out = {}; d = data(n, read); if (n.type !== "pie") { n.legend = d.series.length > 1; } }
    d = data(n, read);
    if (op.type) { if (op.type === "combo" && d.series.length < 2) { return "A combo chart needs at least two series. Select one more column of numbers."; } setType(n, op.type, d); }
    if (op.ser) {   // [{n: name (or i: place), t, a2}]
      if (d.series.length < 2) { return "A combo chart needs at least two series. Select one more column of numbers."; }
      setType(n, "combo", d);
      op.ser.forEach(function (q, i) { var k = q.n === undefined ? i : d.series.map(function (z) { return z.name.toLowerCase(); }).indexOf(q.n.toLowerCase()); if (k < 0 || !d.series[k]) { why = "There is no series called " + q.n + "."; } else { n.ser[k] = { t: q.t, a2: !!q.a2 }; } });
      if (why) { return why; }
      if (n.ser.every(function (q) { return q.a2; })) { return "Keep at least one series on the primary axis."; }
      if (!hasSecond(n)) { n.y2 = null; delete n.scale.y2; }
    }
    if (op.set) {
      Object.keys(op.set).forEach(function (k) {
        if (n.type === "pie" && (k === "x" || k === "y") && op.set[k]) { why = "A pie chart has no axes, so it has no axis titles."; }
        if (k === "y2" && op.set[k] && !hasSecond(n)) { why = "There is no secondary axis yet. Open the Combo box and tick Secondary Axis for one series."; }
        n[k] = op.set[k];
      });
    }
    if (op.scale) {
      if (n.type === "pie") { return "A pie chart has no axes, so it has no scale."; }
      if (op.scale.on === "y2" && !hasSecond(n)) { return "There is no secondary axis yet. Open the Combo box and tick Secondary Axis for one series."; }
      var v = op.scale.is;
      if (v[0] !== null && v[1] !== null && v[1] <= v[0]) { return "The maximum must be bigger than the minimum."; }
      if (v[2] !== null && v[2] <= 0) { return "The interval (Major unit) must be bigger than 0."; }
      var sc = scaleOf(valsOn(n, d, op.scale.on === "y2"), v);
      if ((sc.hi - sc.lo) / sc.step > 50) { return "That interval is too small: it makes more than 50 lines. Type a bigger number."; }
      if (v[0] === null && v[1] === null && v[2] === null) { delete n.scale[op.scale.on]; } else { n.scale[op.scale.on] = v.slice(); }
    }
    if ("lab" in op) {
      if (op.lab && op.lab.pct && n.type !== "pie") { return "Percentages are only for pie and doughnut charts."; }
      n.lab = op.lab && (op.lab.name || op.lab.value || op.lab.pct) ? { name: !!op.lab.name, value: !!op.lab.value, pct: !!op.lab.pct, pos: op.lab.pos || "out" } : null;
    }
    if (op.pull) {
      if (n.type !== "pie") { return "Only a pie chart has sectors to pull out."; }
      if (!(op.pull.by >= 0 && op.pull.by <= 400)) { return "Type a percentage from 0 to 400."; }
      var low = d.cats.map(function (c) { return c.toLowerCase(); }), hit = op.pull.n === "all" ? low.map(function (c, i) { return i; }) : [low.indexOf(String(op.pull.n).toLowerCase())];
      if (hit[0] < 0) { return "There is no sector called " + op.pull.n + "."; }
      hit.forEach(function (i) { if (op.pull.by) { n.out[i] = op.pull.by; } else { delete n.out[i]; } });
    }
    s.cx = n;
    return "";
  }

  /* ---------- 4. Solution lines and checks ---------- */
  function parseLine(t) {   // an op, null (a mistake in the line) or undefined (not one of these lines)
    var m, R = "((?:[A-Za-z]{1,3}\\d+:[A-Za-z]{1,3}\\d+)(?:, ?[A-Za-z]{1,3}\\d+:[A-Za-z]{1,3}\\d+)*)", num = function (v) { return /^auto$/i.test(v) ? null : Number(v); }, wrap = function (op) { return { cx: op }; };
    if ((m = new RegExp("^Insert (Column|Bar|Line|Pie|Combo) chart: " + R + "$", "i").exec(t))) { return wrap({ ins: { type: m[1].toLowerCase(), src: m[2] } }); }
    if ((m = new RegExp("^Chart data: " + R + "$", "i").exec(t))) { return wrap({ src: m[1] }); }
    if ((m = /^Change to (Column|Bar|Line|Pie|Combo) chart$/i.exec(t))) { return wrap({ type: m[1].toLowerCase() }); }
    if (/^Switch Row\/Column$/i.test(t)) { return wrap({ swap: true }); }
    if ((m = /^Combo: (.+)$/i.exec(t))) {
      var bad = false, ser = m[1].split(/, (?=[^,]+ = )/).map(function (p) { var q = /^(.+) = (Column|Line)( \(secondary axis\))?$/i.exec(p); if (!q) { bad = true; return null; } return { n: q[1], t: q[2].toLowerCase(), a2: !!q[3] }; });
      return bad ? null : wrap({ ser: ser });
    }
    if ((m = /^(Give it the title|Horizontal title|Vertical title|Secondary title): (.+)$/i.exec(t))) { var o = {}; o[{ g: "title", h: "x", v: "y", s: "y2" }[m[1].charAt(0).toLowerCase()]] = m[2]; return wrap({ set: o }); }
    if ((m = /^Turn the legend (on|off)$/i.exec(t))) { return wrap({ set: { legend: /^on$/i.test(m[1]) } }); }
    if ((m = /^(Primary|Secondary) scale: (-?[\d.]+|auto) to (-?[\d.]+|auto), interval ([\d.]+|auto)$/i.exec(t))) { return wrap({ scale: { on: /^p/i.test(m[1]) ? "y" : "y2", is: [num(m[2]), num(m[3]), num(m[4])] } }); }
    if (/^Labels: none$/i.test(t)) { return wrap({ lab: null }); }
    if ((m = /^Labels: ([A-Za-z ,]+?)(?: \((Outside End|Inside End|Center)\))?$/i.exec(t))) {
      var lab = { pos: "out" }, ok = m[1].split(/, ?/).every(function (p) { return PARTS.some(function (q) { if (q[1].toLowerCase() === p.toLowerCase()) { lab[q[0]] = true; return true; } return false; }); });
      Object.keys(POS).forEach(function (k) { if (m[2] && POS[k].toLowerCase() === m[2].toLowerCase()) { lab.pos = k; } });
      return ok ? wrap({ lab: lab }) : null;
    }
    if ((m = /^Pull out (.+): (\d+)%$/i.exec(t))) { return wrap({ pull: { n: m[1], by: Number(m[2]) } }); }
    if (/^Delete the chart$/i.test(t)) { return wrap({ del: true }); }
    return /^(Insert (Column|Bar|Line|Pie|Combo)|Chart data|Change to|Switch Row|Combo:|(Primary|Secondary) scale|Labels:|Pull out)/i.test(t) ? null : undefined;
  }
  function same(a, b) { var f = function (l) { return l.map(function (t) { return X.loose(String(t)); }).sort().join("|"); }; return f(a) === f(b); }
  function check(c, s, read) {
    var ch = s.cx, d, got = "", list = function (l) { return l.length ? l.join(", ") : "nothing"; };
    if (!ch) { return { ok: false, got: "There is no chart yet" }; }
    d = data(ch, read);
    var fail = function (t) { got = got || t; }, names = seriesOf(ch, d).map(function (q) { return q.name; });
    if (c.kind && [].concat(c.kind).indexOf(ch.type) === -1) { fail("It is a " + NAMES[ch.type].toLowerCase() + " chart"); }
    if (c.series && !same(names, c.series)) { fail("The chart draws " + list(names) + " but should draw " + list(c.series)); }
    if (c.cats && !same(d.cats, c.cats)) { fail("Along the axis or in the slices: " + list(d.cats.slice(0, 6)) + (d.cats.length > 6 ? " and more" : "") + ". It should be " + list(c.cats.slice(0, 6))); }
    if (c.combo) {
      Object.keys(c.combo).forEach(function (k) {
        var i = d.series.map(function (q) { return X.loose(q.name); }).indexOf(X.loose(k)), now = i < 0 ? null : kindOf(ch, i), want = c.combo[k];
        if (!now) { fail(k + " is not in the chart"); } else if (now.t !== want[0] || !!now.a2 !== !!want[1]) { fail(k + " is a " + now.t + " on the " + (now.a2 ? "secondary" : "primary") + " axis"); }
      });
    }
    var part = {};
    ["title", "x", "y", "legend"].forEach(function (k) { if (k in c) { part[k] = c[k]; } });
    var ck = X.checkChart(part, { type: ch.type, title: ch.title, x: ch.x, y: ch.y, legend: ch.legend, range: ch.src });
    if (!ck.ok) { fail(ck.got.charAt(0).toUpperCase() + ck.got.slice(1)); }
    if ("y2" in c && (!ch.y2 || c.y2 === true && X.loose(ch.y2) === X.loose("Axis Title") || typeof c.y2 === "string" && X.loose(ch.y2).indexOf(X.loose(c.y2)) === -1)) { fail(ch.y2 ? "The secondary axis title is \u201c" + ch.y2 + "\u201d" : "The secondary axis has no title"); }
    if (c.labels) {
      var on = PARTS.filter(function (p) { return ch.lab && ch.lab[p[0]]; });
      if (!same(on.map(function (p) { return p[0]; }), c.labels)) { fail(on.length ? "The labels show: " + list(on.map(function (p) { return p[1]; })) : "There are no labels"); }
      if (c.pos && ch.lab && ch.lab.pos !== c.pos) { fail("The labels are at " + POS[ch.lab.pos]); }
    }
    Object.keys(c.scale || {}).forEach(function (k) {
      if (ch.type === "pie" || k === "y2" && !hasSecond(ch)) { fail(k === "y2" ? "There is no secondary axis yet" : "There is no number axis"); return; }
      var now = scaleOf(valsOn(ch, d, k === "y2"), (ch.scale || {})[k]), w = c.scale[k];
      ["lo", "hi", "step"].forEach(function (q, i) { if (w[i] !== null && Math.abs(now[q] - w[i]) > 1e-9) { fail("The " + (k === "y2" ? "secondary" : "primary") + " axis goes from " + K.tick(now.lo) + " to " + K.tick(now.hi) + " with an interval of " + K.tick(now.step)); } });
    });
    if (c.out) { var o = d.cats.filter(function (x, i) { return ch.type === "pie" && (ch.out || {})[i] > 0; }); if (!same(o, c.out)) { fail(o.length ? "These sectors are pulled out: " + list(o) : "No sector is pulled out yet"); } }
    return { ok: !got, got: got };
  }

  /* ---------- 5. The chart on the page ----------
     c: as in attach() of js/excel-advanced.js. h: { run(op, said, what), sheet(), read(box), region() } */
  function attach(c, h) {
    var elx = c.elx, lock = c.cfg.lockAll, box = null, bar, panel, pic, note, was = "", picks = [], keep = false, slice = null, ctl = {}, tap = c.coarse ? "tap" : "click", Tap = c.coarse ? "Tap" : "Click";
    function C() { return h.sheet().cx; }
    function D() { return data(C(), h.read); }
    function say(t, bad) { c.say(t, bad); }
    function ready() { return !(c.editing() && !c.commit()); }
    function go(op, said, what) { return h.run(op, said, what || "the chart is as it was"); }

    // --- Several ranges at once: Ctrl and a drag, the Add Range button, or A3:A9,D3:E9 in the Name Box ---
    function now() { return X.boxText(c.box()); }
    function chosen() {
      var last = now(), all = picks.indexOf(last) === -1 ? picks.concat([last]) : picks.slice(), b = c.box();
      if (picks.length && b.c1 === b.c2 && b.r1 === b.r2) { all = picks.slice(); }   // one cell clicked by accident
      return all;
    }
    function mark() {
      var on = {};
      picks.forEach(function (t) { X.boxKeys(X.boxOf(t)).forEach(function (k) { on[k] = true; }); });
      Object.keys(c.tds).forEach(function (k) { c.tds[k].classList.toggle("is-picked", !!on[k]); });
      if (ctl.clear) { ctl.clear.disabled = !picks.length; }
    }
    function clearPicks() { picks = []; keep = false; mark(); }
    function add() { var t = now(); if (picks.indexOf(t) === -1) { picks.push(t); } mark(); }
    function addRange() {
      if (!ready()) { return; }
      add(); keep = true;
      say(picks.join(" and ") + (picks.length > 1 ? " are" : " is") + " selected. Now select the next range, then choose a chart.");
    }
    function listen() {
      c.scroll.addEventListener("pointerdown", function (e) {
        if (e.button !== 0 || c.editing() || !e.target.closest || !e.target.closest("td.xl-cell")) { return; }
        if (e.ctrlKey || e.metaKey) { var b = c.box(); if (picks.length || b.c1 !== b.c2 || b.r1 !== b.r2) { add(); } keep = false; } else if (!keep && !e.shiftKey && picks.length) { clearPicks(); }
      }, true);
      c.scroll.addEventListener("keydown", function (e) { if (!keep && picks.length && !e.shiftKey && /^(Arrow|Enter|Tab|Home)/.test(e.key)) { clearPicks(); } }, true);
      var nb = c.root.querySelector(".xl-namebox");
      function typed(e) {   // the last range goes on to the ordinary Name Box, and the others are kept here
        if (e.target !== nb || e.type === "keydown" && e.key !== "Enter" || nb.value.indexOf(",") === -1) { return; }
        var l = areas(nb.value), off = l && l.some(function (b) { return b.c2 > c.cfg.cols || b.r2 > c.cfg.rows; });
        if (!l || off) { e.stopPropagation(); e.preventDefault(); say(off ? "This practice sheet only goes up to " + X.refKey(c.cfg.cols, c.cfg.rows) + "." : "Type the ranges with a comma between them, such as A3:A9,D3:E9.", true); return; }
        picks = l.slice(0, -1).map(X.boxText); keep = false;
        nb.value = X.boxText(l[l.length - 1]);
        setTimeout(function () { mark(); say(srcText(l).replace(/,/g, " and ") + " are selected."); }, 0);
      }
      c.root.addEventListener("keydown", typed, true);
      c.root.addEventListener("change", typed, true);
    }

    // --- Buttons above the sheet ---
    function ribbon(group, btn) {
      var g = group("Select");
      btn(g, "xl-rb-adv", "+ Add Range", "Keep the selected cells and select one more range (in Excel, hold Ctrl)", function () { addRange(); });
      ctl.clear = btn(g, "xl-rb-adv", "Clear", "Forget the ranges that you added", function () { clearPicks(); say("Only the selected cells are left."); });
      ctl.clear.disabled = true;
      g = group("Insert > Charts");
      TYPES.forEach(function (t) { btn(g, "xl-rb-adv", NAMES[t], "Insert a " + t + " chart of the selected cells", function () { insert(t); }); });
    }
    function insert(t) {
      if (!ready()) { return; }
      var l = chosen(), b = X.boxOf(l[0]), had = !!C();
      if (l.length === 1 && b.c1 === b.c2 && b.r1 === b.r2) { var r = h.region(); if (!r) { say("Select the data first: the headings and the numbers.", true); return; } l = [r]; }
      if (!go({ ins: { type: t, src: l.join(",") } }, "A " + t + " chart of " + srcText(areas(l.join(","))).replace(/,/g, " and ") + "." + (had ? " It took the place of the old chart." : ""), had ? "the old chart is back" : "the chart is gone")) { return; }
      clearPicks(); slice = null;
      reveal(box);
      if (t === "combo") { openCombo(); }
    }
    function reveal(el, focus) {
      if (focus) { focus.focus({ preventScroll: true }); }
      var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (el.scrollIntoView) { el.scrollIntoView({ block: "nearest", behavior: still ? "auto" : "smooth" }); }
    }

    // --- Boxes above the chart ---
    function button(text, title, act, id) {
      var b = elx("button", "xl-rb", text);
      b.type = "button"; b.title = title; b.setAttribute("aria-label", title); b.setAttribute("data-cx", id);
      b.addEventListener("click", function () { if (ready()) { act(); } });
      return b;
    }
    function openBox(title, id, ok) {   // ok returns false to keep the box open
      panel.textContent = ""; panel.hidden = false;
      panel.setAttribute("aria-label", title);
      panel.appendChild(elx("p", "xl-panel-title", title));
      var body = elx("div"), row = elx("div", "xl-panel-buttons"), a = elx("button", "quiz-button xl-panel-ok", "OK"), b = elx("button", "quiz-button pdf-secondary", "Cancel");
      var back = function () { var f = bar.querySelector("[data-cx='" + id + "']"); if (f) { f.focus({ preventScroll: true }); } };
      a.type = b.type = "button";
      a.addEventListener("click", function () { if (ok() !== false) { shut(); back(); } });
      b.addEventListener("click", function () { shut(); back(); say("Cancelled. Nothing changed."); });
      panel.appendChild(body); row.appendChild(a); row.appendChild(b); panel.appendChild(row);
      return body;
    }
    function shut() { panel.hidden = true; panel.textContent = ""; }
    function tick(text, on) { var l = elx("label", "xl-panel-choice"), i = elx("input"); i.type = "checkbox"; i.checked = !!on; l.appendChild(i); l.appendChild(elx("span", null, text)); return { el: l, inp: i }; }
    function choice(text, list, value) {
      var l = elx("label", "xl-panel-field"), s = elx("select", "xl-rsel");
      list.forEach(function (x) { var o = elx("option", null, x[1]); o.value = x[0]; s.appendChild(o); });
      s.value = value; l.appendChild(elx("span", null, text)); l.appendChild(s);
      return { el: l, sel: s };
    }
    function field(text, value, wide) {
      var l = elx("label", "xl-panel-field"), i = elx("input", wide ? "xl-ce-text" : "xl-dv-in cx-num");
      i.type = "text"; i.value = value; i.maxLength = 60; i.setAttribute("autocomplete", "off"); i.spellcheck = false;
      if (!wide) { i.setAttribute("inputmode", "decimal"); i.placeholder = "Auto"; }
      i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); panel.querySelector(".xl-panel-ok").click(); } });
      l.appendChild(elx("span", null, text)); l.appendChild(i);
      return { el: l, inp: i };
    }
    function hint(body, t) { body.appendChild(elx("p", "xl-ce-note", t)); }
    function openElements() {
      var ch = C(), pie = ch.type === "pie", got = {}, body = openBox("Chart Elements", "elements", function () {
        var n = {};
        ["title", "x", "y", "y2"].forEach(function (k) { if (got[k]) { n[k] = got[k].t.inp.checked ? got[k].inp.value.trim() || (k === "title" ? "Chart Title" : "Axis Title") : null; } });
        n.legend = got.legend.t.inp.checked;
        return go({ set: n }, "The chart is changed.");
      });
      [["title", "Chart Title"], ["x", "Horizontal axis title"], ["y", hasSecond(ch) ? "Primary vertical axis title" : "Vertical axis title"], ["y2", "Secondary vertical axis title"]].forEach(function (x) {
        if (pie && x[0] !== "title" || x[0] === "y2" && !hasSecond(ch)) { return; }
        var row = elx("div", "xl-ce-row"), t = tick(x[1], !!ch[x[0]]), inp = elx("input", "xl-ce-text");
        inp.type = "text"; inp.maxLength = 60; inp.value = ch[x[0]] || ""; inp.setAttribute("aria-label", x[1] + " text"); inp.setAttribute("autocomplete", "off");
        inp.addEventListener("input", function () { t.inp.checked = inp.value.trim() !== ""; });
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); panel.querySelector(".xl-panel-ok").click(); } });
        row.appendChild(t.el); row.appendChild(inp); body.appendChild(row);
        got[x[0]] = { t: t, inp: inp };
      });
      got.legend = { t: tick("Legend", ch.legend) }; body.appendChild(got.legend.t.el);
      if (pie) { hint(body, "A pie chart has no axes, so it has no axis titles."); }
      reveal(panel, got.title.inp);
    }
    function openCombo() {
      var ch = C(), d = D(), rows, first = ch.type === "combo", body = openBox("Combo chart", "type", function () {
        return go({ ser: rows.map(function (r) { return { t: r.t.sel.value, a2: r.a.inp.checked }; }) }, "The combo chart is ready." + (rows.some(function (r) { return r.a.inp.checked; }) ? " The secondary axis is on the right." : ""));
      });
      hint(body, "Choose the chart type and axis for your data series:");
      rows = d.series.map(function (s, i) {
        var k = first ? kindOf(ch, i) : { t: i && i === d.series.length - 1 ? "line" : "column", a2: false }, set = elx("fieldset", "xl-panel-set"), row = elx("div", "xl-panel-row"), t = choice("Chart type", [["column", "Clustered Column"], ["line", "Line"]], k.t), a = tick("Secondary Axis", k.a2);
        set.appendChild(elx("legend", null, s.name)); row.appendChild(t.el); row.appendChild(a.el); set.appendChild(row); body.appendChild(set);
        return { t: t, a: a };
      });
      reveal(panel, rows[0].t.sel);
    }
    function openScale() {
      var ch = C(), two = hasSecond(ch), axes = two ? [["y", "Primary axis (left)"], ["y2", "Secondary axis (right)"]] : [["y", ch.type === "bar" ? "Horizontal (value) axis" : "Vertical (value) axis"]], got = {}, body = openBox("Format Axis", "scale", function () {
        return axes.every(function (x) {
          var bad = false, v = got[x[0]].map(function (f) { var t = f.inp.value.replace(/[\s,]/g, ""); if (t === "" || /^auto$/i.test(t)) { return null; } if (!/^-?\d*\.?\d+$/.test(t)) { bad = true; } return Number(t); });
          if (bad) { say("Type a number in each box, or leave it empty for Auto.", true); return false; }
          if (JSON.stringify(v) === JSON.stringify((C().scale || {})[x[0]] || [null, null, null])) { return true; }
          if (!go({ scale: { on: x[0], is: v } }, "The scale is changed.")) { return false; }
          var cut = cutOff(C(), D());
          if (cut.length) { say("The scale is changed, but it does not show all of: " + cut.slice(0, 4).join(", ") + ". Check the minimum and the maximum.", true); }
          return true;
        });
      });
      axes.forEach(function (x) {
        var set = elx("fieldset", "xl-panel-set"), row = elx("div", "xl-panel-row"), v = (ch.scale || {})[x[0]] || [null, null, null];
        set.appendChild(elx("legend", null, x[1]));
        got[x[0]] = ["Minimum", "Maximum", "Major unit"].map(function (t, i) { var f = field(t, v[i] === null ? "" : String(v[i])); row.appendChild(f.el); return f; });
        set.appendChild(row); body.appendChild(set);
      });
      hint(body, "The major unit is the interval between the numbers. An empty box is automatic: Excel chooses.");
      reveal(panel, got.y[0].inp);
    }
    function openLabels() {
      var ch = C(), lab = ch.lab || {}, got = {}, pie = ch.type === "pie", pos = null, body = openBox("Format Data Labels", "labels", function () {
        var n = { pos: pos ? pos.sel.value : "out" };
        PARTS.forEach(function (p) { n[p[0]] = got[p[0]].inp.checked; });
        return go({ lab: n }, n.name || n.value || n.pct ? "The labels are on the chart." : "The labels are off.");
      });
      hint(body, "Label contains:");
      PARTS.forEach(function (p) { var t = tick(p[1], lab[p[0]]); got[p[0]] = t; if (p[0] === "pct" && !pie) { t.inp.disabled = true; t.inp.checked = false; } body.appendChild(t.el); });
      if (!pie) { hint(body, "Percentages are only for pie and doughnut charts."); }
      if (ch.type !== "line" && ch.type !== "combo") { pos = choice("Label position", Object.keys(POS).map(function (k) { return [k, POS[k]]; }), lab.pos || "out"); body.appendChild(pos.el); }
      reveal(panel, got.name.inp);
    }
    function openPull() {
      var ch = C(), d = D(), who, by, body = openBox("Pull out a sector", "pull", function () {
        var t = by.inp.value.replace(/[%\s]/g, "");
        if (!/^\d+$/.test(t)) { say("Type a percentage, such as 20.", true); return false; }
        var n = who.sel.value === "all" ? "all" : d.cats[Number(who.sel.value)];
        slice = null;
        return go({ pull: { n: n, by: Number(t) } }, Number(t) ? (n === "all" ? "Every sector is" : n + " is") + " pulled out by " + t + "%." : (n === "all" ? "The pie is" : n + " is") + " back together.");
      });
      who = choice("Sector", [["all", "All the slices"]].concat(d.cats.map(function (t, i) { return [String(i), t]; })), typeof slice === "number" ? String(slice) : "all");
      by = field("Pie explosion (%)", "");
      by.inp.placeholder = "0";
      var fill = function () { var i = who.sel.value; by.inp.value = String((ch.out || {})[i === "all" ? 0 : i] || 0); };
      who.sel.addEventListener("change", fill); fill();
      var row = elx("div", "xl-panel-row"); row.appendChild(who.el); row.appendChild(by.el); body.appendChild(row);
      hint(body, "0% is a whole pie. A bigger number moves the sector further out.");
      reveal(panel, who.sel);
    }
    function openData() {
      var f, body = openBox("Select Data Source", "data", function () { return go({ src: f.inp.value }, "The chart uses " + srcText(areas(f.inp.value) || []) + " now."); });
      f = field("Chart data range", C().src, true);
      body.appendChild(f.el);
      hint(body, "Put a comma between separate ranges, such as A3:A9,D3:E9.");
      reveal(panel, f.inp);
    }
    function onPic(e) {   // one click selects the whole pie, and a second click selects one slice, as in Excel
      var s = e.target.closest && e.target.closest("[data-slice]"), ch = C();
      if (lock || !ch || ch.type !== "pie") { return; }
      if (!s) { if (slice !== null) { slice = null; draw(); } return; }
      slice = slice === null ? "all" : Number(s.getAttribute("data-slice"));
      draw();
      say(slice === "all" ? "All the slices are selected. " + Tap + " one slice again to select only that slice." : "Only " + D().cats[slice] + " is selected. Now " + tap + " Pull Out\u2026 above the chart.");
    }
    function draw() {
      var ch = C(), d = D();
      pic.innerHTML = svg(ch, d, slice);
      pic.setAttribute("aria-label", words(ch, d));
      var cut = cutOff(ch, d);
      note.hidden = !cut.length;
      note.textContent = cut.length ? "The scale is too small for: " + cut.join(", ") + "." : "";
    }
    function drawBar() {
      var ch = C(), pie = ch.type === "pie", pick;
      bar.textContent = "";
      if (lock) { bar.hidden = true; return; }
      pick = choice("Change Chart Type", TYPES.map(function (t) { return [t, NAMES[t]]; }), ch.type);
      pick.sel.setAttribute("data-cx", "type");
      pick.sel.addEventListener("change", function () {
        var t = pick.sel.value;
        if (!ready()) { pick.sel.value = C().type; return; }
        slice = null;
        if (!go({ type: t }, "It is a " + t + " chart now.")) { pick.sel.value = C().type; return; }
        if (t === "combo") { openCombo(); }
      });
      bar.appendChild(pick.el);
      if (ch.type === "combo") { bar.appendChild(button("Combo\u2026", "Combo: choose the chart type and the axis of each series", openCombo, "combo")); }
      bar.appendChild(button("+ Elements", "Chart Elements: titles and the legend", openElements, "elements"));
      if (!pie) { bar.appendChild(button("Axis Scale\u2026", "Format Axis: the minimum, the maximum and the interval", openScale, "scale")); }
      bar.appendChild(button("Labels\u2026", "Format Data Labels: name, value or percentage", openLabels, "labels"));
      if (pie) { bar.appendChild(button("Pull Out\u2026", "Pull a sector out of the pie", openPull, "pull")); }
      bar.appendChild(button("Switch Row/Column", "Switch Row/Column: swap the categories and the series", function () { slice = null; go({ swap: true }, "The categories and the series have changed places."); }, "swap"));
      bar.appendChild(button("Select Data\u2026", "Select Data: change the cells that the chart uses", openData, "data"));
      bar.appendChild(button("Delete", "Delete the chart. The cells stay", function () { slice = null; go({ del: true }, "The chart is deleted. The numbers are still in the sheet.", "the chart is back"); }, "delete"));
    }
    function place() {
      box = elx("div", "cx"); box.hidden = true;
      box.setAttribute("role", "region"); box.setAttribute("aria-label", "The chart");
      bar = elx("div", "pv-chartbar cx-bar"); panel = elx("div", "xl-panel cx-panel"); pic = elx("div", "cx-pic"); note = elx("p", "cx-cut");
      panel.hidden = true; panel.setAttribute("role", "group"); pic.setAttribute("role", "img"); note.hidden = true;
      panel.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); shut(); say("Cancelled. Nothing changed."); } });
      pic.addEventListener("click", onPic);
      [bar, panel, pic, note].forEach(function (x) { box.appendChild(x); });
      c.root.appendChild(box);
      if (!lock) { listen(); }
    }
    function paint() {
      if (!box) { return; }
      var ch = C(), d = ch ? D() : null, key = JSON.stringify([ch, d]), had;
      if (key === was) { return; }
      was = key;
      had = document.activeElement && bar.contains(document.activeElement) ? document.activeElement.getAttribute("data-cx") : null;
      box.hidden = !ch;
      shut();
      if (!ch) { slice = null; return; }
      drawBar(); draw();
      if (had && bar.querySelector("[data-cx='" + had + "']")) { bar.querySelector("[data-cx='" + had + "']").focus({ preventScroll: true }); }
    }
    return {
      ribbon: ribbon, place: place, paint: paint, reset: function () { clearPicks(); slice = null; },
      help: function () {
        return c.coarse ? " Charts: select the first range (or type it in the Name Box), tap + Add Range, then select the next range. You can also type A3:A9,D3:E9 in the Name Box. Then tap a chart type."
          : " Charts: select the first range, hold Ctrl (Mac: Command) and select the next one, or type A3:A9,D3:E9 in the Name Box. Then click a chart type.";
      }
    };
  }

  var api = { use: function (lib) { X = lib; K = lib.chartKit; }, start: start, apply: apply, parseLine: parseLine, checks: ["exam_chart"], check: check, data: data, svg: svg, words: words, scaleOf: scaleOf, attach: attach };
  if (typeof window !== "undefined") { window.ExcelExamCharts = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
