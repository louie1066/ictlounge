/* Data Analysis Intermediate (/data-course-2/), Sections 6 to 8: pictures that the learner can change. A learn step has "demo": {"kind": ...} in
   content/data-course-2 and generate.py writes <div class="ds-demo" data-ds-demo='{"kind": ...}'>. One function for each kind:
   mean (one slow trip pulls the mean), hist (histogram and box plot of the real trips), normal (the normal curve and the 68-95 rule), sample (many samples
   from 100,000 trips), interval (20 surveys and their confidence intervals), scatter (r and the dots), groups (all together, or area by area).
   Colours come from css/data-stats.css. Every picture has a line of text that says the same thing (aria-live), so nothing depends on seeing the picture. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", ids = 0;
  function el(tag, attrs, parent, text) {
    var e = document.createElementNS(NS, tag);
    Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    if (text !== undefined) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function make(tag, cls, parent, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function frame(box, height) {   // the picture, the controls under it and the line of text
    box.textContent = "";
    var svg = el("svg", { viewBox: "0 0 640 " + height, "aria-hidden": "true" }, box), bar = make("div", "ds-bar", box), say = make("p", "ds-say", box);
    say.setAttribute("aria-live", "polite");
    return { svg: svg, bar: bar, say: say, clear: function () { svg.textContent = ""; } };
  }
  function slider(bar, label, min, max, step, value, fn, show) {
    var wrap = make("div", "ds-field", bar), id = "ds-" + (++ids), lab = make("label", "", wrap, label + ": "), out = make("strong", "", lab), input = make("input", "", wrap);
    lab.htmlFor = input.id = id;
    input.type = "range";
    input.min = min; input.max = max; input.step = step; input.value = value;
    function go() { out.textContent = show ? show(+input.value) : input.value; fn(+input.value); }
    input.addEventListener("input", go);
    return { go: go, set: function (v) { input.value = v; go(); }, get: function () { return +input.value; } };
  }
  function choice(bar, label, options, fn) {   // a row of buttons, one pressed
    var wrap = make("div", "ds-choice", bar), list = [];
    wrap.setAttribute("role", "group");
    wrap.setAttribute("aria-label", label);
    make("span", "ds-label", wrap, label + ":");
    options.forEach(function (o, k) {
      var b = make("button", "ds-button", wrap, o.text);
      b.type = "button";
      b.setAttribute("aria-pressed", String(!k));
      b.addEventListener("click", function () { list.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); fn(o.value); });
      list.push(b);
    });
  }
  function button(bar, text, fn) { var b = make("button", "ds-button ds-main", bar, text); b.type = "button"; b.addEventListener("click", fn); return b; }
  function round(v, n) { var p = Math.pow(10, n || 0); return (Math.round(v * p) / p).toLocaleString("en-GB", { minimumFractionDigits: n || 0, maximumFractionDigits: n || 0 }); }
  function mean(a) { return a.reduce(function (s, v) { return s + v; }, 0) / a.length; }
  function sd(a) { var m = mean(a); return Math.sqrt(mean(a.map(function (v) { return (v - m) * (v - m); }))); }
  function axis(svg, y, x0, x1, lo, hi, step, unit) {
    el("path", { d: "M" + x0 + " " + y + "H" + x1, "class": "ds-axis" }, svg);
    for (var v = lo; v <= hi + 1e-9; v += step) {
      var x = x0 + (x1 - x0) * (v - lo) / (hi - lo);
      el("path", { d: "M" + x + " " + y + "v6", "class": "ds-axis" }, svg);
      el("text", { x: x, y: y + 24, "text-anchor": "middle" }, svg, String(Math.round(v * 100) / 100));
    }
    if (unit) { el("text", { x: (x0 + x1) / 2, y: y + 46, "text-anchor": "middle" }, svg, unit); }
  }
  function mark(svg, x, y0, y1, cls, label, ly, anchor) {
    el("path", { d: "M" + x + " " + y0 + "V" + y1, "class": "ds-line " + cls }, svg);
    el("text", { x: x + (anchor === "end" ? -6 : anchor === "start" ? 6 : 0), y: ly, "text-anchor": anchor || "middle", "class": "ds-strong " + cls }, svg, label);
  }

  var KINDS = {
    mean: function (box) {
      var f = frame(box, 220), base = [8, 10, 11, 12, 13, 14, 15, 17, 18];
      slider(f.bar, "The tenth trip, in minutes", 20, 180, 2, 20, function (last) {
        var all = base.concat(last), m = mean(all), med = 13.5, at = function (v) { return 30 + 580 * v / 180; };
        f.clear();
        axis(f.svg, 150, 30, 610, 0, 180, 20, "minutes");
        all.forEach(function (v, k) { el("circle", { cx: at(v), cy: 132, r: 9, "class": k === 9 ? "ds-dot ds-c" : "ds-dot ds-a" }, f.svg); });
        mark(f.svg, at(med), 14, 150, "ds-b", "median " + round(med, 1), 30, "start");
        mark(f.svg, at(m), 50, 150, "ds-c", "mean " + round(m, 1), 64, "start");
        f.say.textContent = "The other nine trips take 8 to 18 minutes. With a tenth trip of " + last + " minutes, the mean is " + round(m, 1) + " and the median is still 13.5.";
      }).go();
    },

    hist: function (box, d) {
      var f = frame(box, 330), who = d.sets[0], width = 5, top = 120;
      function quant(c, n, p) { var need = Math.floor(n * p), s = 0, v = 0; for (v = 0; v < c.length; v++) { s += c[v]; if (s > need) { break; } } return v; }
      function draw() {
        var c = who.counts, n = c.reduce(function (s, v) { return s + v; }, 0), bins = [], k, at = function (v) { return 30 + 580 * v / top; };
        for (k = 0; k < top / width; k++) { bins[k] = 0; }
        c.forEach(function (v, k) { if (k < top) { bins[Math.floor(k / width)] += v; } });
        var most = Math.max.apply(null, bins), q1 = quant(c, n, 0.25), q2 = quant(c, n, 0.5), q3 = quant(c, n, 0.75);
        f.clear();
        bins.forEach(function (v, k) {
          var h = 150 * v / most;
          el("rect", { x: at(k * width), y: 200 - h, width: 580 * width / top, height: h, "class": "ds-bar1" }, f.svg);
        });
        mark(f.svg, at(q2), 4, 200, "ds-b", "median " + q2, 20, "start");
        mark(f.svg, at(who.mean), 32, 200, "ds-c", "mean " + round(who.mean, 1), 48, "start");
        axis(f.svg, 200, 30, 610, 0, top, 20);
        var low = who.low, high = Math.min(top, q3 + 1.5 * (q3 - q1));
        el("path", { d: "M" + at(low) + " 262H" + at(q1) + "M" + at(q3) + " 262H" + at(high) + "M" + at(low) + " 250v24M" + at(high) + " 250v24", "class": "ds-axis" }, f.svg);
        el("rect", { x: at(q1), y: 242, width: at(q3) - at(q1), height: 40, "class": "ds-box" }, f.svg);
        el("path", { d: "M" + at(q2) + " 242v40", "class": "ds-line ds-b" }, f.svg);
        el("text", { x: at(q1) + 8, y: 308, "text-anchor": "end" }, f.svg, "Q1 " + q1);
        el("text", { x: at(q3) - 8, y: 308, "text-anchor": "start" }, f.svg, "Q3 " + q3);
        f.say.textContent = who.name + ": " + n.toLocaleString("en-GB") + " trips. Half of them take between " + q1 + " and " + q3 + " minutes. The median is " + q2 + " and the mean is " + round(who.mean, 1) + ". Trips over 120 minutes are not drawn.";
      }
      choice(f.bar, "Riders", d.sets.map(function (s) { return { text: s.name, value: s }; }), function (s) { who = s; draw(); });
      choice(f.bar, "Width of a bin", [{ text: "5 minutes", value: 5 }, { text: "2 minutes", value: 2 }, { text: "20 minutes", value: 20 }], function (w) { width = w; draw(); });
      draw();
    },

    normal: function (box) {
      var f = frame(box, 290), k = 1, s = 6, m = 60, share = { 1: "68", 2: "95", 3: "99.7" };
      function draw() {
        var at = function (v) { return 20 + 600 * (v - 20) / 80; }, h = function (v) { return Math.exp(-(v - m) * (v - m) / (2 * s * s)) * 190 * 5 / s; }, v, line = "", area = "";
        f.clear();
        for (v = 20; v <= 100; v += 0.5) { line += (line ? "L" : "M") + at(v).toFixed(1) + " " + (230 - h(v)).toFixed(1); }
        var a = Math.max(20, m - k * s), b = Math.min(100, m + k * s);
        for (v = a; v <= b + 1e-9; v += 0.25) { area += (area ? "L" : "M" + at(a) + " 230L") + at(v).toFixed(1) + " " + (230 - h(v)).toFixed(1); }
        el("path", { d: area + "L" + at(b) + " 230Z", "class": "ds-area" }, f.svg);
        el("path", { d: line, "class": "ds-curve" }, f.svg);
        axis(f.svg, 230, 20, 620, 20, 100, 10);
        el("path", { d: "M" + at(m) + " " + (230 - h(m)) + "V230", "class": "ds-line ds-b" }, f.svg);
        el("text", { x: at(m), y: 28, "text-anchor": "middle", "class": "ds-strong" }, f.svg, share[k] + "%");
        el("text", { x: 320, y: 280, "text-anchor": "middle" }, f.svg, "from " + round(m - k * s) + " to " + round(m + k * s));
        f.say.textContent = "The mean is 60 and the standard deviation is " + s + ". About " + share[k] + "% of the values are between " + round(m - k * s) + " and " + round(m + k * s) + ": " + k + (k === 1 ? " standard deviation" : " standard deviations") + " on each side of the mean.";
      }
      choice(f.bar, "Standard deviations", [1, 2, 3].map(function (x) { return { text: String(x), value: x }; }), function (x) { k = x; draw(); });
      slider(f.bar, "Size of one standard deviation", 5, 12, 1, 6, function (x) { s = x; draw(); }).go();
    },

    sample: function (box, d) {
      var f = frame(box, 270), size = 10, shares = [];
      function one(n) { var c = 0, i; for (i = 0; i < n; i++) { if (Math.random() < d.p) { c++; } } return c * 100 / n; }
      function draw(last) {
        var bins = [], k, most, at = function (v) { return 30 + 580 * v / 100; };
        for (k = 0; k <= 50; k++) { bins[k] = 0; }
        shares.forEach(function (v) { bins[Math.min(50, Math.round(v / 2))]++; });
        most = Math.max(6, Math.max.apply(null, bins));
        f.clear();
        bins.forEach(function (v, k) { if (v) { var h = 160 * v / most; el("rect", { x: at(k * 2) - 5.8, y: 205 - h, width: 11.6, height: h, "class": "ds-bar1" }, f.svg); } });
        axis(f.svg, 205, 30, 610, 0, 100, 10, "percentage of visitors in a sample");
        mark(f.svg, at(d.p * 100), 34, 205, "ds-c", "the true share: " + round(d.p * 100, 1) + "%", 26);
        f.say.textContent = !shares.length ? "Choose a size, and take a sample of trips. Each sample gives one answer." : shares.length === 1 ? "This sample of " + size + " trips says: " + round(shares[0], 1) + "% visitors. The true share is " + round(d.p * 100, 1) + "%."
          : shares.length.toLocaleString("en-GB") + " samples of " + size + " trips. The answers go from " + round(Math.min.apply(null, shares), 1) + "% to " + round(Math.max.apply(null, shares), 1) + "%. Their standard deviation is " + round(sd(shares), 1) + (last !== undefined ? ". The last sample says " + round(last, 1) + "%." : ".");
      }
      choice(f.bar, "Trips in a sample", [10, 100, 1000].map(function (n) { return { text: n.toLocaleString("en-GB"), value: n }; }), function (n) { size = n; shares = []; draw(); });
      button(f.bar, "Take 1 sample", function () { shares.push(one(size)); draw(shares[shares.length - 1]); });
      button(f.bar, "Take 200 samples", function () { for (var i = 0; i < 200; i++) { shares.push(one(size)); } draw(); });
      draw();
    },

    interval: function (box, d) {
      var f = frame(box, 345), size = 100, total = 0, hits = 0;
      function go(fresh) {
        var at = function (v) { return 30 + 580 * v / 100; }, k, now = 0;
        f.clear();
        if (!fresh) {
          for (k = 0; k < 20; k++) {
            var c = 0, i;
            for (i = 0; i < size; i++) { if (Math.random() < d.p) { c++; } }
            var p = c / size, m = 1.96 * Math.sqrt(p * (1 - p) / size), ok = p - m <= d.p && d.p <= p + m, y = 44 + k * 12;
            el("path", { d: "M" + at((p - m) * 100) + " " + y + "H" + at((p + m) * 100), "class": "ds-ci " + (ok ? "ds-a" : "ds-c") + (ok ? "" : " ds-miss") }, f.svg);
            el("circle", { cx: at(p * 100), cy: y, r: 4, "class": "ds-dot " + (ok ? "ds-a" : "ds-c") }, f.svg);
            total++; now += ok ? 1 : 0;
          }
          hits += now;
        }
        axis(f.svg, 288, 30, 610, 0, 100, 10, "percentage of happy customers");
        mark(f.svg, at(d.p * 100), 32, 288, "ds-b", "the truth: " + round(d.p * 100) + "%", 24);
        f.say.textContent = fresh ? "Each line will be one survey with its 95% confidence interval. Press the button." : now + " of these 20 intervals contain the truth. The ones that miss it are thick and dashed. In all: " + hits + " of " + total + " (" + round(hits * 100 / total) + "%).";
      }
      choice(f.bar, "People in each survey", [{ text: "100", value: 100 }, { text: "400", value: 400 }, { text: "25", value: 25 }], function (n) { size = n; total = hits = 0; go(true); });
      button(f.bar, "Do 20 surveys", function () { go(false); });
      go(true);
    },

    scatter: function (box) {
      var f = frame(box, 330), seed = [], k, far = false;
      function rnd() { return Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random()); }
      for (k = 0; k < 60; k++) { seed.push([rnd(), rnd()]); }
      function fit() {   // make the two columns exactly independent, so the slider value is the real r of the 60 dots
        var a = seed.map(function (p) { return p[0]; }), b = seed.map(function (p) { return p[1]; }), ma = mean(a), sa = sd(a), mb = mean(b);
        a = a.map(function (v) { return (v - ma) / sa; });
        b = b.map(function (v) { return v - mb; });
        var r = mean(a.map(function (v, i) { return v * b[i]; }));
        b = b.map(function (v, i) { return v - r * a[i]; });
        var sb = sd(b);
        seed = a.map(function (v, i) { return [v, b[i] / sb]; });
      }
      fit();
      var s = slider(f.bar, "r", -1, 1, 0.05, 0.8, draw, function (v) { return round(v, 2); });
      choice(f.bar, "One dot far away", [{ text: "No", value: false }, { text: "Yes", value: true }], function (v) { far = v; s.go(); });
      function draw(r) {
        var pts = seed.map(function (p) { return [p[0], r * p[0] + Math.sqrt(1 - r * r) * p[1]]; });
        if (far) { pts.push([3.2, -3.2]); }
        var xs = pts.map(function (p) { return p[0]; }), ys = pts.map(function (p) { return p[1]; }), mx = mean(xs), my = mean(ys);
        var real = mean(pts.map(function (p) { return (p[0] - mx) * (p[1] - my); })) / (sd(xs) * sd(ys)), at = function (v) { return 320 + v * 70; }, up = function (v) { return 155 - v * 38; };
        f.clear();
        el("path", { d: "M60 16V300H600", "class": "ds-axis", fill: "none" }, f.svg);
        pts.forEach(function (p, k) { el("circle", { cx: Math.max(66, Math.min(594, at(p[0]))), cy: Math.max(20, Math.min(294, up(p[1]))), r: 6, "class": "ds-dot " + (k === 60 ? "ds-c" : "ds-a") }, f.svg); });
        var size = Math.abs(real), word = size < 0.2 ? "almost no straight-line pattern" : (size < 0.5 ? "a weak" : size < 0.8 ? "a clear" : "a strong") + " pattern, and it goes " + (real > 0 ? "up" : "down");
        f.say.textContent = "r = " + round(real, 2) + ": " + word + "." + (far ? " The red dot alone changed r from " + round(r, 2) + "." : "");
      }
      s.go();
    },

    groups: function (box, d) {
      var f = frame(box, 260);
      function draw(split) {
        var list = split ? d.groups : [d.all], w = 580 / list.length;
        f.clear();
        list.forEach(function (g, k) {
          ["Basic", "Plus"].forEach(function (p, j) {
            var v = g[p], h = 160 * v / 45, x = 30 + k * w + w / 2 - 90 + j * 100;
            el("rect", { x: x, y: 200 - h, width: 80, height: h, "class": j ? "ds-bar2" : "ds-bar1" }, f.svg);
            el("text", { x: x + 40, y: 192 - h, "text-anchor": "middle", "class": "ds-strong" }, f.svg, round(v, 1) + "%");
            el("text", { x: x + 40, y: 222, "text-anchor": "middle" }, f.svg, p);
          });
          el("text", { x: 30 + k * w + w / 2, y: 248, "text-anchor": "middle", "class": "ds-strong" }, f.svg, g.name);
        });
        el("path", { d: "M30 200H610", "class": "ds-axis" }, f.svg);
        f.say.textContent = split ? "In the Centre and in the Suburb, a smaller share of the Plus members has left. Plus looks better." : "All members together: a bigger share of the Plus members has left. Plus looks worse.";
      }
      choice(f.bar, "Members who left", [{ text: "All together", value: false }, { text: "Area by area", value: true }], draw);
      draw(false);
    }
  };

  document.querySelectorAll("[data-ds-demo]").forEach(function (box) {
    var d = JSON.parse(box.getAttribute("data-ds-demo"));
    if (KINDS[d.kind]) { KINDS[d.kind](box, d); }
  });
})();
