/* Excel Expert, Section 8: expert charts (Histogram, Box and Whisker, Waterfall). Only the excel-expert/ pages load this file, before js/excel-advanced.js, which calls it
   (window.ExcelExpertCharts) when a sheet has "expcharts" in its "adv" list, or "expchart" in its "state". The exam charts of Excel Advanced stay in js/excel-charts.js.
   A sheet holds one expert chart, which is drawn under the cells.

   A sheet can start with a chart: "state": {"expchart": ["Histogram of B1:B23", "Bins: width 20"]}. The list holds solution lines.
   Solution lines: "Histogram of B1:B23", "Box and Whisker chart of A1:B23", "Waterfall chart of A1:B8",
     "Bins: width 20, underflow 40, overflow 100", "Bins: count 5", "Bins: automatic",
     "Quartiles: Inclusive median" (or Exclusive), "Outlier points: on", "Inner points: on", "Mean markers: off", "Mean line: on",
     "Set as total: Opening balance, Closing balance", "Clear total: Closing balance", "Connector lines: off",
     "The chart title is ...", "The horizontal axis title is ...", "The vertical axis title is ...", "The legend is off", "The data labels are on", "Delete the expert chart".
   Check expert_chart (the "cell" is not used), any of: "kind" (hist, box, fall), "n" (how many numbers it draws), "groups" (the names of the boxes or columns, in order),
     "title", "x", "y" (true, or text it must hold), "legend", "labels" (true or false), "bins": {"width", "count", "under", "over"} (null: must be off), "counts": [1, 11, 7, 2, 1],
     "quart": "inc" or "exc", "outliers": [132], "show": {"out", "inner", "mean", "line", "conn": true or false}, "totals": ["Opening balance"] (exactly these).

   The maths: a bin holds its right edge, not its left one, and the first bin holds both. Automatic bins use Scott's rule (3.5 x standard deviation / cube root of n), rounded to 2 digits.
   Exclusive quartiles are at (n + 1) x 1/4, and inclusive ones at (n - 1) x 1/4 + 1, as in QUARTILE.EXC and QUARTILE.INC. A whisker ends at the last number within 1.5 box lengths of the box.
   A waterfall total is drawn from 0 to the number in its cell, and the next column starts there.

   Parts: 1. The numbers   2. Drawing   3. Changes   4. Solution lines and checks   5. The chart on the page */
(function () {
  "use strict";
  var X = null, K = null, SC = null;   // the helpers of js/excel-course.js, its chart helpers, and the axis scale of js/excel-charts.js
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  var NAMES = { hist: "Histogram", box: "Box and Whisker", fall: "Waterfall" }, TYPES = ["hist", "box", "fall"];
  var FULL = { hist: "histogram", box: "box and whisker chart", fall: "waterfall chart" };
  var COL = { up: "#4472C4", down: "#ED7D31", total: "#A5A5A5" }, KIND = { up: "Increase", down: "Decrease", total: "Total" };
  function num(v) { return typeof v === "number"; }
  function empty(v) { return v === null || v === undefined || v === ""; }
  function round(v) { return Math.round(v * 1e6) / 1e6; }
  function tick(v) { return K.tick(Math.round(v * 100) / 100); }

  /* ---------- 1. The numbers ---------- */
  // The rows of a range, split into headings, one column of names (or null) and the columns of numbers
  function read_(src, read) {
    var b = X.boxOf(src), rows = b ? read(X.boxText(b)) : [], head, names, cols = [], body;
    if (!rows.length) { return null; }
    head = rows.length > 1 && !rows[0].some(num) && rows[0].some(function (v) { return !empty(v); });
    body = rows.slice(head ? 1 : 0);
    rows[0].forEach(function (v, c) { cols.push({ name: head && !empty(v) ? String(v) : "", vals: body.map(function (r) { return r[c]; }), nums: body.some(function (r) { return num(r[c]); }) }); });
    names = cols.length > 1 && !cols[0].nums ? cols[0].vals.map(function (v) { return empty(v) ? "" : X.display(v); }) : null;
    return { names: names, text: names ? cols[0].name : "", series: cols.slice(names ? 1 : 0).filter(function (c) { return c.nums; }), words: cols.slice(names ? 1 : 0).filter(function (c) { return !c.nums; }).length };
  }
  function why(type, d, src) {   // why this range cannot make the chart, or ""
    if (!d || !d.series.length) { return src + " has no numbers to draw."; }
    if (type === "hist") {
      if (d.names) { return "A histogram needs only the column of numbers. Leave out the column with words" + (d.text ? " (" + d.text + ")" : "") + "."; }
      if (d.series.length > 1) { return "A histogram needs only one column of numbers. Select one column."; }
    }
    if (type === "fall") {
      if (d.series.length > 1) { return "A waterfall chart needs one column of names and one column of numbers."; }
      if (!d.names) { return "Select the names too, so that each column in the chart has a label."; }
    }
    return "";
  }
  function sorted(l) { return l.slice().sort(function (a, b) { return a - b; }); }
  function mean(l) { return l.reduce(function (a, b) { return a + b; }, 0) / l.length; }
  function quart(s, p, inc) {
    var at = inc ? (s.length - 1) * p : (s.length + 1) * p - 1, k = Math.floor(at);
    if (at <= 0) { return s[0]; }
    if (at >= s.length - 1) { return s[s.length - 1]; }
    return round(s[k] + (at - k) * (s[k + 1] - s[k]));
  }
  function boxStats(vals, inc) {
    var s = sorted(vals), q1 = quart(s, 0.25, inc), q3 = quart(s, 0.75, inc), far = 1.5 * (q3 - q1), ins = s.filter(function (v) { return v >= q1 - far - 1e-9 && v <= q3 + far + 1e-9; });
    if (!ins.length) { ins = s; }
    return { n: s.length, q1: q1, med: quart(s, 0.5, inc), q3: q3, lo: Math.min(ins[0], q1), hi: Math.max(ins[ins.length - 1], q3), mean: round(mean(s)), out: s.filter(function (v) { return v < ins[0] || v > ins[ins.length - 1]; }), inner: ins };
  }
  function sig2(v) { var p = Math.pow(10, Math.floor(Math.log(v) / Math.LN10) - 1); return round(Math.round(v / p) * p); }
  function bins(vals, b) {
    var s = sorted(vals), n = s.length, lo = b.under !== null ? b.under : s[0], hi = b.over !== null ? b.over : s[n - 1], w, m = mean(s), out = [], a, z, k, first = b.under === null, mid;
    if (b.mode === "width") { w = b.width; } else if (b.mode === "count") { mid = Math.max(1, b.count - (b.under !== null ? 1 : 0) - (b.over !== null ? 1 : 0)); w = round((hi - lo) / mid); } else {
      w = 3.5 * Math.sqrt(s.reduce(function (t, v) { return t + (v - m) * (v - m); }, 0) / Math.max(1, n - 1)) / Math.pow(n, 1 / 3);
      w = w > 0 ? sig2(w) : 1;
    }
    if (!(w > 0)) { w = 1; }
    if (b.under !== null) { out.push({ t: "\u2264 " + tick(b.under), say: tick(b.under) + " or less", n: s.filter(function (v) { return v <= b.under; }).length }); }
    for (k = 0; k < 200; k++) {
      a = round(lo + k * w); z = round(lo + (k + 1) * w);
      if (b.mode === "count" ? k >= mid : a >= hi - 1e-6 && k) { break; }
      if (b.over !== null && z > b.over || b.mode === "count" && k === mid - 1) { z = hi; }
      if (z <= a) { break; }
      out.push({ t: (first && !k ? "[" : "(") + tick(a) + ", " + tick(z) + "]", say: tick(a) + " to " + tick(z), n: s.filter(count(a, z, first && !k)).length });
    }
    if (b.over !== null) { out.push({ t: "> " + tick(b.over), say: "more than " + tick(b.over), n: s.filter(function (v) { return v > b.over; }).length }); }
    return { list: out, w: w };
  }
  function count(a, z, both) { return function (v) { return (both ? v >= a - 1e-9 : v > a + 1e-9) && v <= z + 1e-9; }; }
  // What the chart draws now
  function data(ch, read) {
    var d = read_(ch.src, read), bad = why(ch.type, d, ch.src), out = { bad: bad }, run = 0;
    if (bad) { return out; }
    var vals = d.series[0].vals;
    if (ch.type === "hist") { out.vals = vals.filter(num); out.name = d.series[0].name; var h = bins(out.vals, ch.bins); out.bins = h.list; out.w = h.w; return out; }
    if (ch.type === "box") {
      out.cats = []; out.n = 0;
      if (d.names) { d.names.forEach(function (t) { if (t && out.cats.indexOf(t) === -1) { out.cats.push(t); } }); } else { out.cats = [""]; }
      out.series = d.series.map(function (s, i) { return s.name || "Series" + (i + 1); });
      out.boxes = [];
      out.cats.forEach(function (t, c) {
        d.series.forEach(function (s, i) {
          var v = s.vals.filter(function (x, r) { return num(x) && (!d.names || d.names[r] === t); });
          out.n += v.length;
          if (v.length) { out.boxes.push(Object.assign({ c: c, s: i, name: d.series.length > 1 ? (t ? t + ", " : "") + out.series[i] : t || out.series[i] }, boxStats(v, ch.quart === "inc"))); }
        });
      });
      return out;
    }
    out.steps = [];
    d.names.forEach(function (t, i) {
      var v = num(vals[i]) ? vals[i] : 0, tot = (ch.totals || []).indexOf(i) !== -1, from = tot ? 0 : run;
      run = round(tot ? v : run + v);
      out.steps.push({ name: t || String(i + 1), v: v, from: from, to: run, kind: tot ? "total" : v < 0 ? "down" : "up" });
    });
    out.n = out.steps.length;
    return out;
  }

  /* ---------- 2. Drawing: SVG text in a viewBox of 440 by 320, white in both themes, like a chart in Excel ---------- */
  var W = 440, H = 320;
  function n1(v) { return v.toFixed(1); }
  function T(x, y, s, cls, anchor, more) { return K.text(x, y, s, ' class="' + (cls || "xl-ch-text") + '" text-anchor="' + (anchor || "middle") + '"' + (more || "")); }
  function line(cls, x1, y1, x2, y2, more) { return '<line class="' + cls + '" x1="' + n1(x1) + '" y1="' + n1(y1) + '" x2="' + n1(x2) + '" y2="' + n1(y2) + '"' + (more || "") + "/>"; }
  function rect(x, y, w, h, fill, more) { return '<rect x="' + n1(x) + '" y="' + n1(y) + '" width="' + n1(Math.max(1, w)) + '" height="' + n1(Math.max(0.8, h)) + '" fill="' + fill + '"' + (more || "") + "/>"; }
  function legendOf(ch, d) {
    if (ch.type === "fall") { return ["up", "down", "total"].map(function (k) { return [KIND[k], COL[k]]; }); }
    if (ch.type === "box") { return d.series.map(function (s, i) { return [s, K.colours[i % K.colours.length]]; }); }
    return [[d.name || "Series1", COL.up]];
  }
  function svg(ch, d, picked) {
    var out = ['<rect class="xl-ch-bg" x="0.5" y="0.5" width="' + (W - 1) + '" height="' + (H - 1) + '" rx="3"/>'], b = { x1: 12, x2: W - 12, y1: 14, y2: H - 10 };
    var wrap = function () { return '<svg class="xl-ch-svg" viewBox="0 0 ' + W + " " + H + '" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">' + out.join("") + "</svg>"; };
    if (ch.title) { out.push(T(W / 2, 28, K.fit(ch.title, W - 20), "xl-ch-title")); b.y1 = 44; }
    if (d.bad) { K.fit(d.bad, 1e4).match(/.{1,52}(\s|$)/g).forEach(function (t, i) { out.push(T(W / 2, 140 + i * 20, t.trim())); }); return wrap(); }
    if (ch.legend) {
      var items = legendOf(ch, d).map(function (t) { var s = K.fit(t[0], 130); return { t: s, c: t[1], w: 30 + s.length * 7.2 }; }), x = (W - items.reduce(function (a, i) { return a + i.w; }, 0)) / 2;
      b.y2 -= 21;
      items.forEach(function (i) { out.push(rect(x, b.y2 + 7, 12, 12, i.c)); out.push(T(x + 17, b.y2 + 17, i.t, "", "start")); x += i.w; });
    }
    if (ch.x) { out.push(T(W / 2, b.y2 - 3, K.fit(ch.x, W - 40), "xl-ch-axt")); b.y2 -= 20; }
    if (ch.y) { var my = n1((b.y1 + b.y2) / 2); out.push(T(b.x1 + 8, Number(my), K.fit(ch.y, b.y2 - b.y1), "xl-ch-axt", "middle", ' transform="rotate(-90 ' + (b.x1 + 8) + " " + my + ')"')); b.x1 += 20; }
    var cats = ch.type === "hist" ? d.bins.map(function (q) { return q.t; }) : ch.type === "box" ? d.cats : d.steps.map(function (s) { return s.name; });
    var nums = ch.type === "hist" ? d.bins.map(function (q) { return q.n; }) : ch.type === "box" ? d.boxes.reduce(function (a, q) { return a.concat([q.lo, q.hi], ch.show.out ? q.out : []); }, []) : d.steps.reduce(function (a, s) { return a.concat([s.from, s.to]); }, []);
    if (ch.type === "fall" && ch.labels && Math.min.apply(null, nums) < 0) { nums.push(Math.min.apply(null, nums) * 1.12); }   // room for the label under the lowest column
    var sc = SC(nums, ch.type === "box" ? null : [Math.min(0, Math.min.apply(null, nums)) < 0 ? null : 0, null, null]);
    if (ch.type === "hist" && sc.step < 1) { sc = SC(nums, [0, null, 1]); }
    var pl = b.x1 + Math.max.apply(null, sc.ticks.map(function (v) { return tick(v).length; })) * 7.2 + 8, pr = b.x2, band = (pr - pl) / cats.length, longest = Math.max.apply(null, cats.map(function (c) { return c.length; })) * 7.2, turn = longest > band - 2, lean = Math.min(112, longest) * 0.68;
    if (turn && pl + band / 2 < lean + b.x1) { pl = Math.max(pl, lean + b.x1 - band / 2); band = (pr - pl) / cats.length; }   // room for the first long name
    var pt = b.y1 + 6, pb = b.y2 - (turn ? lean + 14 : cats.join("") ? 20 : 4);
    var at = function (v) { return pb - (v - sc.lo) / (sc.hi - sc.lo) * (pb - pt); }, marks = [];
    sc.ticks.forEach(function (v) { out.push(line("xl-ch-grid", pl, at(v), pr, at(v)) + T(pl - 6, at(v) + 4.5, tick(v), "", "end")); });
    cats.forEach(function (c, i) { var x = pl + band * (i + 0.5); out.push(turn ? T(x + 4, pb + 14, K.fit(c, 112), "", "end", ' transform="rotate(-42 ' + n1(x + 4) + " " + n1(pb + 14) + ')"') : T(x, pb + 16, c)); });
    var part = function (i) { return ' data-part="' + i + '" class="ec-part' + (picked === "all" || picked === i ? " is-picked" : "") + '"'; };
    if (ch.type === "hist") {
      d.bins.forEach(function (q, i) { out.push(rect(pl + band * i, at(q.n), band, pb - at(q.n), COL.up, part(i) + (q.n ? ' stroke="#ffffff" stroke-width="1.5"' : ""))); if (ch.labels) { marks.push(T(pl + band * (i + 0.5), at(q.n) - 4, String(q.n), "xl-ch-text xl-ch-lab")); } });
    } else if (ch.type === "box") {
      drawBoxes(ch, d, out, marks, { pl: pl, band: band, at: at, part: part });
    } else {
      var bw = band * 0.68;
      d.steps.forEach(function (s, i) {
        var x = pl + band * i + band * 0.16, hi = Math.max(s.from, s.to), lo = Math.min(s.from, s.to), nx = d.steps[i + 1];
        out.push(rect(x, at(hi), bw, at(lo) - at(hi), COL[s.kind], part(i)));
        if (ch.show.conn && nx) { out.push(line("ec-conn", x + bw, at(s.to), x + band, at(nx.kind === "total" ? nx.to : nx.from))); }   // it slopes when a total does not match the columns before it
        if (ch.labels) { marks.push(T(x + bw / 2, s.v < 0 ? at(lo) + 13 : at(hi) - 4, tick(s.v), "xl-ch-text xl-ch-lab" + (band < 46 ? " ec-small" : ""))); }
      });
    }
    out.push(line("xl-ch-axis", pl, at(Math.max(sc.lo, Math.min(0, sc.hi))), pr, at(Math.max(sc.lo, Math.min(0, sc.hi)))) + '<g pointer-events="none">' + marks.join("") + "</g>");
    return wrap();
  }
  function drawBoxes(ch, d, out, marks, g) {
    var k = d.series.length, w = Math.min(70, g.band * 0.62 / k), step = g.band * 0.8 / k, at = g.at, old = {};
    d.boxes.forEach(function (q, i) {
      var cx = g.pl + g.band * (q.c + 0.5) + (q.s - (k - 1) / 2) * step, c = K.colours[q.s % K.colours.length], x = cx - w / 2, dark = K.light(c) ? "#1f1f1f" : "#ffffff";
      out.push(line("ec-line", cx, at(q.hi), cx, at(q.q3)) + line("ec-line", cx, at(q.q1), cx, at(q.lo)) + line("ec-line", cx - w / 4, at(q.hi), cx + w / 4, at(q.hi)) + line("ec-line", cx - w / 4, at(q.lo), cx + w / 4, at(q.lo)));
      out.push(rect(x, at(q.q3), w, at(q.q1) - at(q.q3), c, g.part(i) + ' stroke="#404040" stroke-width="1.2"'));
      out.push('<g pointer-events="none">' + line("ec-med", x, at(q.med), x + w, at(q.med), ' stroke="' + dark + '"') + "</g>");
      if (ch.show.inner) { q.inner.forEach(function (v) { out.push('<circle cx="' + n1(cx) + '" cy="' + n1(at(v)) + '" r="2.6" fill="#ffffff" stroke="#404040" pointer-events="none"/>'); }); }
      if (ch.show.out) { q.out.forEach(function (v) { out.push('<circle data-out="' + i + '" cx="' + n1(cx) + '" cy="' + n1(at(v)) + '" r="4.5" fill="' + c + '" stroke="#404040"/>'); if (ch.labels) { marks.push(T(cx + 9, at(v) + 4.5, tick(v), "xl-ch-text xl-ch-lab", "start")); } }); }
      if (ch.show.mean) { var y = at(q.mean); out.push('<path d="M' + n1(cx - 5) + " " + n1(y - 5) + "l10 10m0 -10l-10 10" + '" stroke="' + dark + '" stroke-width="2.4" fill="none" pointer-events="none"/>'); }
      if (ch.show.line && old[q.s]) { out.push(line("ec-meanline", old[q.s][0], old[q.s][1], cx, at(q.mean), ' stroke="' + c + '"')); }
      old[q.s] = [cx, at(q.mean)];
      if (ch.labels) {
        var last = 1e9;   // the lowest number first; a label that has no room is left out
        sorted([q.lo, q.q1, q.med, q.q3, q.hi]).forEach(function (v) { var ly = at(v) + 4.5; if (last - ly < 12.5) { return; } last = ly; marks.push(T(x + w + 6, ly, tick(v), "xl-ch-text xl-ch-lab", "start")); });
      }
    });
  }
  // One part of the chart in words: a bin, a box or a column
  function partWords(ch, d, i) {
    var q;
    if (ch.type === "hist") { q = d.bins[i]; return q.say + ": " + q.n + (q.n === 1 ? " number" : " numbers"); }
    if (ch.type === "box") { q = d.boxes[i]; return (q.name || "The box") + ": median " + tick(q.med) + ", box from " + tick(q.q1) + " to " + tick(q.q3) + ", whiskers from " + tick(q.lo) + " to " + tick(q.hi) + ", mean " + tick(q.mean) + (q.out.length ? ", outlier" + (q.out.length > 1 ? "s " : " ") + q.out.map(tick).join(" and ") : ", no outliers"); }
    q = d.steps[i];
    return q.name + ": " + (q.kind === "total" ? "total " + tick(q.v) : (q.v < 0 ? "decrease of " : "increase of ") + tick(Math.abs(q.v)) + ", from " + tick(q.from) + " to " + tick(q.to));
  }
  function parts(ch, d) { return ch.type === "hist" ? d.bins : ch.type === "box" ? d.boxes : d.steps; }
  function words(ch, d) {   // for screen readers
    var t = [NAMES[ch.type] + " chart of " + ch.src, ch.title ? "title: " + ch.title : "no title"];
    if (d.bad) { return t.concat(d.bad).join(". "); }
    if (ch.x) { t.push("horizontal axis title: " + ch.x); }
    if (ch.y) { t.push("vertical axis title: " + ch.y); }
    t.push(ch.legend ? "legend on" : "no legend");
    return t.concat(parts(ch, d).map(function (q, i) { return partWords(ch, d, i); })).join(". ") + ".";
  }

  /* ---------- 3. Changes ---------- */
  function fresh(type, src) {   // a new chart, with Excel's first choices
    var fall = type === "fall";
    return { type: type, src: src, title: "Chart Title", x: null, y: null, legend: fall, labels: fall, bins: { mode: "auto", width: null, count: null, under: null, over: null }, quart: "exc", show: { out: true, inner: false, mean: true, line: false, conn: true }, totals: [] };
  }
  function start(lines, read) {
    var s = { ec: null };
    (lines || []).forEach(function (t) { var op = parseLine(t), bad = op ? apply(s, op.ec, read) : "not read"; if (bad) { throw new Error("expchart: " + t + ": " + bad); } });
    return s.ec;
  }
  // One change to the sheet s. Returns "" or why not
  function apply(s, op, read) {
    var ch = s.ec, n, d, bad = "", b;
    if (op.ins) {
      b = X.boxOf(op.ins.src);
      if (!b) { return "Type one range, such as B1:B23."; }
      n = fresh(op.ins.type, X.boxText(b));
      d = read_(n.src, read); bad = why(n.type, d, n.src);
      if (bad) { return bad; }
      if (n.type === "box") { n.legend = d.series.length > 1; }
      s.ec = n;
      return "";
    }
    if (!ch) { return "Insert a chart first."; }
    if (op.del) { s.ec = null; return ""; }
    n = copy(ch);
    if (op.src) {
      b = X.boxOf(op.src);
      if (!b) { return "Type one range, such as B1:B23."; }
      n.src = X.boxText(b); bad = why(n.type, read_(n.src, read), n.src);
      if (bad) { return bad; }
      n.totals = [];
    }
    if (op.set) { Object.keys(op.set).forEach(function (k) { n[k] = op.set[k]; }); }
    if (op.bins) {
      if (n.type !== "hist") { return "Only a histogram has bins."; }
      b = Object.assign({ mode: "auto", width: null, count: null, under: null, over: null }, op.bins);
      if (b.mode === "width" && !(b.width > 0)) { return "The bin width must be more than 0."; }
      if (b.mode === "count" && !(b.count >= 1 && b.count === Math.floor(b.count))) { return "The number of bins must be a whole number, such as 5."; }
      if (b.under !== null && b.over !== null && b.over <= b.under) { return "The overflow number must be bigger than the underflow number."; }
      if (b.mode === "count" && b.count < 1 + (b.under !== null ? 1 : 0) + (b.over !== null ? 1 : 0)) { return "The number of bins includes the overflow and underflow bins. Type a bigger number."; }
      n.bins = b; d = data(n, read);
      if (!d.bad && d.bins.length > 40) { return "That makes more than 40 bins. Type a bigger bin width."; }
    }
    if (op.show || op.quart) {
      if (n.type !== (op.show && "conn" in op.show ? "fall" : "box")) { return "This chart does not have that choice."; }
      Object.assign(n.show, op.show || {}); n.quart = op.quart || n.quart;
    }
    if (op.total) {
      if (n.type !== "fall") { return "Only a waterfall chart has columns that you set as totals."; }
      d = data(n, read);
      if (d.bad) { return d.bad; }
      op.total.names.forEach(function (t) {
        var i = num(t) ? t : d.steps.map(function (q) { return X.loose(q.name); }).indexOf(X.loose(t)), k = n.totals.indexOf(i);
        if (i < 0 || !d.steps[i]) { bad = "There is no column called " + t + "."; return; }
        if (op.total.on && k < 0) { n.totals.push(i); } else if (!op.total.on && k >= 0) { n.totals.splice(k, 1); }
      });
      if (bad) { return bad; }
      n.totals.sort(function (p, q) { return p - q; });
    }
    s.ec = n;
    return "";
  }

  /* ---------- 4. Solution lines and checks ---------- */
  function parseLine(t) {   // {ec: op}, null (a mistake in the line) or undefined (not one of these lines)
    var m, o = {}, w = function (op) { return { ec: op }; }, on = function (v) { return /^on$/i.test(v); };
    if ((m = /^(Histogram|Box and Whisker chart|Waterfall chart) of ([A-Za-z]{1,3}\d+:[A-Za-z]{1,3}\d+)$/i.exec(t))) { return w({ ins: { type: { h: "hist", b: "box", w: "fall" }[m[1].charAt(0).toLowerCase()], src: m[2].toUpperCase() } }); }
    if ((m = /^Bins: (.+)$/i.exec(t))) {
      o = { mode: "auto" };
      return m[1].split(/, ?/).every(function (p) {
        var q = /^(width|count|underflow|overflow) (-?[\d.]+)$/i.exec(p), k = q && q[1].toLowerCase();
        if (/^automatic$/i.test(p)) { return true; }
        if (!q) { return false; }
        if (k === "width" || k === "count") { o.mode = k; o[k] = Number(q[2]); } else { o[k === "underflow" ? "under" : "over"] = Number(q[2]); }
        return true;
      }) ? w({ bins: o }) : null;
    }
    if ((m = /^Quartiles: (In|Ex)clusive median$/i.exec(t))) { return w({ quart: m[1].toLowerCase() === "in" ? "inc" : "exc" }); }
    if ((m = /^(Outlier points|Inner points|Mean markers|Mean line|Connector lines): (on|off)$/i.exec(t))) { o[{ "outlier points": "out", "inner points": "inner", "mean markers": "mean", "mean line": "line", "connector lines": "conn" }[m[1].toLowerCase()]] = on(m[2]); return w({ show: o }); }
    if ((m = /^(Set as|Clear) total: (.+)$/i.exec(t))) { return w({ total: { on: /^set/i.test(m[1]), names: m[2].split(/, ?/) } }); }
    if ((m = /^The (chart|horizontal axis|vertical axis) title is (.+)$/i.exec(t))) { o[{ c: "title", h: "x", v: "y" }[m[1].charAt(0).toLowerCase()]] = m[2]; return w({ set: o }); }
    if ((m = /^The legend is (on|off)$/i.exec(t))) { return w({ set: { legend: on(m[1]) } }); }
    if ((m = /^The data labels are (on|off)$/i.exec(t))) { return w({ set: { labels: on(m[1]) } }); }
    if (/^Delete the expert chart$/i.test(t)) { return w({ del: true }); }
    return /^(Histogram of|Box and Whisker|Waterfall chart|Bins:|Quartiles:|Set as total|Clear total)/i.test(t) ? null : undefined;
  }
  var SHOWN = { out: "Show outlier points", inner: "Show inner points", mean: "Show mean markers", line: "Show mean line", conn: "Show connector lines" };
  function check(c, s, read) {
    var ch = s.ec, d, got = "", list = function (l) { return l.length ? l.join(", ") : "none"; }, fail = function (t) { got = got || t; };
    var low = function (l) { return l.map(function (t) { return X.loose(String(t)); }).join("|"); };
    if (!ch) { return { ok: false, got: "There is no chart yet" }; }
    if (c.kind && c.kind !== ch.type) { return { ok: false, got: "It is a " + FULL[ch.type] }; }
    d = data(ch, read);
    if (d.bad) { return { ok: false, got: d.bad }; }
    var names = ch.type === "hist" ? d.bins.map(function (q) { return q.t; }) : ch.type === "box" ? d.boxes.map(function (q) { return q.name; }) : d.steps.map(function (q) { return q.name; }), n = ch.type === "hist" ? d.vals.length : d.n;
    if ("n" in c && n !== c.n) { fail("The chart draws " + n + " numbers, but it should draw " + c.n); }
    if (c.groups && low(names) !== low(c.groups)) { fail("The chart shows: " + list(names)); }
    if (c.bins) {
      if (ch.type !== "hist") { fail("There are no bins"); } else {
        [["width", "bin width"], ["count", "number of bins"], ["under", "underflow bin"], ["over", "overflow bin"]].forEach(function (k) {
          var now = ch.bins[k[0]];
          if (k[0] in c.bins && now !== c.bins[k[0]]) { fail("The " + k[1] + (now === null ? " is not set" : " is " + tick(now))); }
        });
      }
    }
    if (c.counts && (ch.type !== "hist" || low(d.bins.map(function (q) { return q.n; })) !== low(c.counts))) { fail(ch.type === "hist" ? "The columns show " + d.bins.map(function (q) { return q.n; }).join(", ") : "There are no bins"); }
    if (c.quart && ch.quart !== c.quart) { fail("The quartile calculation is " + (ch.quart === "inc" ? "Inclusive" : "Exclusive") + " median"); }
    if (c.outliers) { var o = ch.type === "box" && ch.show.out ? d.boxes.reduce(function (a, q) { return a.concat(q.out); }, []) : []; if (low(sorted(o)) !== low(sorted(c.outliers))) { fail("Outliers in the chart: " + list(o.map(tick))); } }
    Object.keys(c.show || {}).forEach(function (k) { if (ch.show[k] !== c.show[k]) { fail(SHOWN[k] + " is " + (ch.show[k] ? "on" : "off")); } });
    if (c.totals) { var t = ch.type === "fall" ? d.steps.filter(function (q) { return q.kind === "total"; }).map(function (q) { return q.name; }) : []; if (low(t) !== low(c.totals)) { fail(t.length ? "Set as total: " + list(t) : "No column is set as a total yet"); } }
    ["title", "x", "y"].forEach(function (k) {
      if (!(k in c)) { return; }
      var name = { title: "chart title", x: "horizontal axis title", y: "vertical axis title" }[k], now = ch[k] || "", plain = /^(chart|axis) title$/i.test(now.trim());
      if (!now || c[k] === true && plain || typeof c[k] === "string" && X.loose(now).indexOf(X.loose(c[k])) === -1) { fail(now ? "The " + name + " is \u201c" + now + "\u201d" : "There is no " + name); }
    });
    if ("legend" in c && !!ch.legend !== c.legend) { fail("The legend is " + (ch.legend ? "on" : "off")); }
    if ("labels" in c && !!ch.labels !== c.labels) { fail("The data labels are " + (ch.labels ? "on" : "off")); }
    return { ok: !got, got: got };
  }

  /* ---------- 5. The chart on the page ----------
     c: as in attach() of js/excel-advanced.js. h: { run(op, said, what), sheet(), read(box), region() } */
  function attach(c, h) {
    var elx = c.elx, lock = c.cfg.lockAll, box = null, bar, panel, pic, was = "", pick = null, Tap = c.coarse ? "Tap" : "Click";
    function C() { return h.sheet().ec; }
    function D() { return data(C(), h.read); }
    function say(t, bad) { c.say(t, bad); }
    function ready() { return !(c.editing() && !c.commit()); }
    function go(op, said, what) { return h.run(op, said, what || "the chart is as it was"); }
    function reveal(el, focus) {
      if (focus) { focus.focus({ preventScroll: true }); }
      var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (el.scrollIntoView) { el.scrollIntoView({ block: "nearest", behavior: still ? "auto" : "smooth" }); }
    }

    // --- Buttons above the sheet ---
    function ribbon(group, btn) {
      var g = group("Insert > Charts");
      TYPES.forEach(function (t) { btn(g, "xl-rb-adv", NAMES[t], "Insert a " + FULL[t] + " of the selected cells", function () { insert(t); }); });
    }
    function insert(t) {
      if (!ready()) { return; }
      var b = c.box(), src = X.boxText(b), had = !!C();
      if (b.c1 === b.c2 && b.r1 === b.r2) { src = h.region(); if (!src) { say("Select the data first: the headings and the numbers.", true); return; } }
      pick = null;
      if (go({ ins: { type: t, src: src } }, "A " + FULL[t] + " of " + src + "." + (had ? " It took the place of the old chart." : ""), had ? "the old chart is back" : "the chart is gone")) { reveal(box); }
    }

    // --- Boxes above the chart ---
    function button(text, title, act, id) {
      var b = elx("button", "xl-rb", text);
      b.type = "button"; b.title = title; b.setAttribute("aria-label", title); b.setAttribute("data-ec", id);
      b.addEventListener("click", function () { if (ready()) { act(); } });
      return b;
    }
    function shut() { panel.hidden = true; panel.textContent = ""; }
    function openBox(title, id, ok) {   // ok returns false to keep the box open
      panel.textContent = ""; panel.hidden = false; panel.setAttribute("aria-label", title);
      panel.appendChild(elx("p", "xl-panel-title", title));
      var body = elx("div"), row = elx("div", "xl-panel-buttons"), a = elx("button", "quiz-button xl-panel-ok", "OK"), b = elx("button", "quiz-button pdf-secondary", "Cancel");
      var back = function () { var f = bar.querySelector("[data-ec='" + id + "']"); if (f) { f.focus({ preventScroll: true }); } };
      a.type = b.type = "button";
      a.addEventListener("click", function () { if (ok() !== false) { shut(); back(); } });
      b.addEventListener("click", function () { shut(); back(); say("Cancelled. Nothing changed."); });
      panel.appendChild(body); row.appendChild(a); row.appendChild(b); panel.appendChild(row);
      return body;
    }
    var radios = 0;
    function tickbox(text, on, group) { var l = elx("label", "xl-panel-choice"), i = elx("input"); i.type = group ? "radio" : "checkbox"; if (group) { i.name = group; } i.checked = !!on; l.appendChild(i); l.appendChild(elx("span", null, text)); return { el: l, inp: i }; }
    function hint(body, t) { body.appendChild(elx("p", "xl-ce-note", t)); }
    function enter(i) { i.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); panel.querySelector(".xl-panel-ok").click(); } }); }
    function withBox(t, label, value, wide) {   // a tick or a choice with a box beside it. Typing in the box ticks it
      var row = elx("div", "xl-ce-row"), i = elx("input", wide ? "xl-ce-text" : "xl-dv-in cx-num");
      i.type = "text"; i.maxLength = 60; i.value = value === null || value === undefined ? "" : String(value); i.setAttribute("aria-label", label); i.setAttribute("autocomplete", "off"); i.spellcheck = false;
      if (!wide) { i.setAttribute("inputmode", "decimal"); }
      i.addEventListener("input", function () { if (t.inp.type === "radio") { t.inp.checked = true; } else { t.inp.checked = i.value.trim() !== ""; } });
      enter(i); row.appendChild(t.el); row.appendChild(i);
      return { el: row, t: t.inp, inp: i };
    }
    function openElements() {
      var ch = C(), got = {}, body = openBox("Chart Elements", "elements", function () {
        var n = { legend: got.legend.inp.checked, labels: got.labels.inp.checked };
        ["title", "x", "y"].forEach(function (k) { n[k] = got[k].t.checked ? got[k].inp.value.trim() || (k === "title" ? "Chart Title" : "Axis Title") : null; });
        return go({ set: n }, "The chart is changed.");
      });
      [["title", "Chart Title"], ["x", "Horizontal axis title"], ["y", "Vertical axis title"]].forEach(function (x) { got[x[0]] = withBox(tickbox(x[1], !!ch[x[0]]), x[1] + " text", ch[x[0]], true); body.appendChild(got[x[0]].el); });
      got.labels = tickbox("Data Labels", ch.labels); body.appendChild(got.labels.el);
      got.legend = tickbox("Legend", ch.legend); body.appendChild(got.legend.el);
      reveal(panel, got.title.inp);
    }
    function openBins() {
      var b = C().bins, grp = "ec-bins" + (++radios), w, k, over, under, auto, bad = "", val = function (f, what) { var t = f.inp.value.replace(/[\s,]/g, ""); if (!/^-?\d*\.?\d+$/.test(t)) { bad = bad || "Type a number for the " + what + "."; return null; } return Number(t); };
      var body = openBox("Format Axis", "bins", function () {
        bad = "";
        var n = { mode: w.t.checked ? "width" : k.t.checked ? "count" : "auto" };
        if (w.t.checked) { n.width = val(w, "bin width"); } else if (k.t.checked) { n.count = val(k, "number of bins"); }
        if (over.t.checked) { n.over = val(over, "overflow bin"); }
        if (under.t.checked) { n.under = val(under, "underflow bin"); }
        if (bad) { say(bad, true); return false; }
        return go({ bins: n }, "The histogram has new bins.");
      });
      hint(body, "Bins");
      auto = tickbox("Automatic", b.mode === "auto", grp); body.appendChild(auto.el);
      var d = D();
      w = withBox(tickbox("Bin width", b.mode === "width", grp), "Bin width", b.mode === "width" ? b.width : d.bad ? "" : d.w); body.appendChild(w.el);
      k = withBox(tickbox("Number of bins", b.mode === "count", grp), "Number of bins", b.mode === "count" ? b.count : d.bad ? "" : d.bins.length); body.appendChild(k.el);
      over = withBox(tickbox("Overflow bin", b.over !== null), "Overflow bin", b.over); body.appendChild(over.el);
      under = withBox(tickbox("Underflow bin", b.under !== null), "Underflow bin", b.under); body.appendChild(under.el);
      reveal(panel, panel.querySelector("input[type=radio]:checked"));
    }
    function openSeries() {
      var ch = C(), got = {}, grp = "ec-q" + (++radios), exc, body = openBox("Format Data Series", "series", function () {
        var op = { show: {} };
        Object.keys(got).forEach(function (k) { op.show[k] = got[k].inp.checked; });
        if (exc) { op.quart = exc.inp.checked ? "exc" : "inc"; }
        return go(op, "The chart is changed.");
      });
      (ch.type === "box" ? ["inner", "out", "mean", "line"] : ["conn"]).forEach(function (k) { got[k] = tickbox(SHOWN[k], ch.show[k]); body.appendChild(got[k].el); });
      if (ch.type === "box") {
        hint(body, "Quartile Calculation");
        body.appendChild(tickbox("Inclusive median", ch.quart === "inc", grp).el);
        exc = tickbox("Exclusive median", ch.quart === "exc", grp); body.appendChild(exc.el);
      }
      reveal(panel, body.querySelector("input"));
    }
    function openTotal() {
      var d = D(), who = elx("select", "xl-rsel"), l = elx("label", "xl-panel-field"), t, body;
      if (d.bad) { say(d.bad, true); return; }
      body = openBox("Format Data Point", "total", function () {
        var i = Number(who.value), on = t.inp.checked;
        pick = null;
        return go({ total: { on: on, names: [i] } }, d.steps[i].name + (on ? " is a total now. Its column starts at 0." : " is not a total now. Its column floats."));
      });
      d.steps.forEach(function (q, i) { var o = elx("option", null, q.name); o.value = String(i); who.appendChild(o); });
      who.value = String(num(pick) ? pick : 0);
      l.appendChild(elx("span", null, "Column")); l.appendChild(who); body.appendChild(l);
      t = tickbox("Set as total", false); body.appendChild(t.el);
      var fill = function () { t.inp.checked = d.steps[Number(who.value)].kind === "total"; };
      who.addEventListener("change", fill); fill();
      reveal(panel, num(pick) ? t.inp : who);
    }
    function openData() {
      var l = elx("label", "xl-panel-field"), i = elx("input", "xl-ce-text"), body = openBox("Select Data Source", "data", function () { return go({ src: i.value.replace(/[$\s=]/g, "") }, "The chart has new data."); });
      i.type = "text"; i.value = C().src; i.setAttribute("autocomplete", "off"); i.spellcheck = false; enter(i);
      l.appendChild(elx("span", null, "Chart data range")); l.appendChild(i); body.appendChild(l);
      reveal(panel, i);
    }
    function onPic(e) {   // one part in words. In a waterfall chart, the first click selects all the columns and the second one selects one, as in Excel
      var at = e.target.closest && (e.target.closest("[data-part]") || e.target.closest("[data-out]")), ch = C(), i, d;
      if (!ch) { return; }
      if (!at) { if (pick !== null) { pick = null; draw(); } return; }
      d = D(); i = Number(at.getAttribute(at.hasAttribute("data-part") ? "data-part" : "data-out"));
      if (ch.type === "fall" && !lock && pick === null) { pick = "all"; draw(); say("All the columns are selected. " + Tap + " one column again to select only that column."); return; }
      pick = i; draw();
      say(partWords(ch, d, i) + "." + (ch.type === "fall" && !lock ? " Use the Set as Total button to change this column." : ""));
    }
    function draw() { var ch = C(), d = D(); pic.innerHTML = svg(ch, d, pick); pic.setAttribute("aria-label", words(ch, d)); }
    function drawBar() {
      var ch = C();
      bar.textContent = "";
      if (lock) { bar.hidden = true; return; }
      bar.appendChild(button("+ Elements", "Chart Elements: titles, data labels and the legend", openElements, "elements"));
      if (ch.type === "hist") { bar.appendChild(button("Format Axis\u2026", "Format Axis: the bins", openBins, "bins")); } else {
        if (ch.type === "fall") { bar.appendChild(button("Set as Total\u2026", "Format Data Point: set one column as a total", openTotal, "total")); }
        bar.appendChild(button("Format Data Series\u2026", ch.type === "box" ? "Format Data Series: points, mean and quartiles" : "Format Data Series: connector lines", openSeries, "series"));
      }
      bar.appendChild(button("Select Data\u2026", "Select Data: change the cells that the chart uses", openData, "data"));
      bar.appendChild(button("Delete", "Delete the chart. The cells stay", function () { pick = null; go({ del: true }, "The chart is deleted. The numbers are still in the sheet.", "the chart is back"); }, "delete"));
    }
    function place() {
      box = elx("div", "cx ec"); box.hidden = true;
      box.setAttribute("role", "region"); box.setAttribute("aria-label", "The chart");
      bar = elx("div", "pv-chartbar cx-bar"); panel = elx("div", "xl-panel cx-panel"); pic = elx("div", "cx-pic");
      panel.hidden = true; panel.setAttribute("role", "group"); pic.setAttribute("role", "img");
      panel.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); shut(); say("Cancelled. Nothing changed."); } });
      pic.addEventListener("click", onPic);
      [bar, panel, pic].forEach(function (x) { box.appendChild(x); });
      c.root.appendChild(box);
    }
    function paint() {
      if (!box) { return; }
      var ch = C(), key = JSON.stringify([ch, ch ? D() : null]), had;
      if (key === was) { return; }
      was = key;
      had = document.activeElement && bar.contains(document.activeElement) ? document.activeElement.getAttribute("data-ec") : null;
      box.hidden = !ch;
      shut();
      if (!ch) { pick = null; return; }
      drawBar(); draw();
      if (had && bar.querySelector("[data-ec='" + had + "']")) { bar.querySelector("[data-ec='" + had + "']").focus({ preventScroll: true }); }
    }
    return {
      ribbon: ribbon, place: place, paint: paint, reset: function () { pick = null; },
      help: function () { return " Charts: select the headings and the numbers, then " + (c.coarse ? "tap" : "click") + " a chart type. " + Tap + " a part of the chart to read its numbers."; }
    };
  }

  var api = { use: function (lib, charts) { X = lib; K = lib.chartKit; SC = charts.scaleOf; }, start: start, apply: apply, parseLine: parseLine, checks: ["expert_chart"], check: check, data: data, svg: svg, words: words, attach: attach };
  if (typeof window !== "undefined") { window.ExcelExpertCharts = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
