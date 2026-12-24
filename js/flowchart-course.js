/* Flowchart courses (flowchart-course/ pages): the "Watch it run" animation for lessons and notes. Needs js/flowchart-core.js first.
   The Flowchart Creator tool (js/flowchart-board.js) is separate and is not changed by this file.

   What the learner sees: a fixed flowchart, buttons with different inputs or answers to try, and the data beside it. A dot follows the
   arrows. A value moves from its symbol into its variable box, or onto the screen. One sentence explains each step.

     window.FlowchartCourse.watch(box, options)
       code    the flowchart as pseudocode (see flowchart-core.js)
       tries   [{ label: "139", in: [139] }, { label: "Yes", ask: ["yes"] }]    one button each. ask answers everyday questions
       pick    the words before those buttons, such as "Choose a height"
       own     "Height": a box to type any number, for a flowchart with one input
       name    what the flowchart does, for screen readers
     It gives back { go(k), choose(n), frames() } for tests.
     window.FlowchartCourse.frames(chart, try) works in Node too: every step as data, so Back and the tests need no drawing.

   Parts: 1. The run as a list of steps   2. The player: drawing, moving, buttons */
(function (root, make) {
  "use strict";
  if (typeof module !== "undefined" && module.exports) { module.exports = make(require("./flowchart-core.js")); } else { root.FlowchartCourse = make(root.Flowchart); }
})(typeof self !== "undefined" ? self : this, function (F) {
  "use strict";
  const NS = "http://www.w3.org/2000/svg", MOST = 400;

  /* ---------- 1. The run as a list of steps ---------- */

  function show(v) { return typeof v === "string" ? '"' + v + '"' : F.showValue(v); }
  function kindOf(s) { return s.type === "io" ? (/^\s*(input|read|enter)\b/i.test(s.text) ? "input" : "output") : s.type; }

  // One step for each symbol: { shape, via, kind, vars, set: [names], was: {name: old value}, reads: [names], out, screen: [lines], sum: [stages], text }
  function frames(chart, given) {
    const r = F.run(chart), ins = (given.in || []).slice(), asks = (given.ask || []).slice(), list = [];
    let values = {};
    while (list.length < MOST && r.state === "ready") {
      const logs = r.log.length, rows = r.rows.length, before = r.output.length;
      r.step();
      while (r.state === "input" && ins.length) { r.answer(ins.shift()); }
      const asked = r.state === "ask";
      if (asked && asks.length) { r.answer(asks.shift()); }
      const s = chart.shapes.find(function (x) { return x.id === r.at; }), kind = kindOf(s), said = s.text.replace(/\s+/g, " ").trim();
      const f = { shape: r.at, via: r.via, kind: kind, vars: {}, set: [], was: {}, reads: [], out: null, screen: r.output.slice(), sum: [], text: "" };
      r.rows.slice(rows).forEach(function (row) {
        Object.keys(row.set).forEach(function (n) {
          if (f.set.indexOf(n) < 0) { f.set.push(n); if (n in values) { f.was[n] = values[n]; } }
          values = Object.assign({}, values); values[n] = row.set[n];
        });
      });
      f.vars = values;
      if (r.output.length > before) { f.out = r.output.slice(before).join("\n"); }
      const used = kind === "process" ? said.replace(/^[^\u2190]*\u2190/, "") : kind === "decision" || kind === "output" ? said : "";
      f.reads = Object.keys(values).filter(function (n) { return new RegExp("(^|[^A-Za-z0-9_\"])" + n.replace(/[[\]]/g, "\\$&") + "(?![A-Za-z0-9_])", "i").test(used.replace(/"[^"]*"/g, "")); });
      const log = r.log.slice(logs).map(function (l) { return l.text; });
      if (r.state === "error") { f.text = r.error; f.error = true; }
      else if (r.state === "input" || r.state === "ask") { f.text = "This flowchart needs another " + (r.state === "input" ? "value." : "answer."); f.error = true; }
      else if (kind === "terminator") { f.text = r.state === "done" ? "The flowchart has finished." : "The flowchart begins here. Follow the arrow."; }
      else if (kind === "input") { f.text = f.set.map(function (n) { return show(values[n]) + " goes into the variable " + n + "."; }).join(" "); }
      else if (kind === "output") { f.text = "This goes on the screen: " + f.out; }
      else if (kind === "decision") {
        const label = (chart.lines.find(function (l) { return r.go && l.id === r.go.id; }) || {}).label, word = F.word(chart, label);
        const m = / becomes (.*)\. That is /.exec(log[0] || "");
        f.answer = word;
        f.sum = [said].concat(m ? [m[1] + "?"] : [], [word]);
        f.text = "The answer is " + word + ". Take the " + word + " arrow.";
      } else if (kind === "process" && f.set.length) {
        f.text = log.map(function (t) {
          const m = /^(.*) becomes (.*)\. (\S+) is now (.*)\.$/.exec(t);
          if (m && f.set.length === 1) { f.sum = [said, m[2], m[4]]; }
          return m ? (f.sum.length || m[2] === m[4] ? "" : m[2] + " = " + m[4] + ". ") + m[3] + " is now " + m[4] + "." : t;
        }).join(" ");
      } else { f.text = kind === "subroutine" ? log.join(" ") : "Do this step: " + said + "."; }
      list.push(f);
      if (f.error || r.state === "done") { break; }
    }
    return list;
  }

  /* ---------- 2. The player ---------- */

  function el(tag, cls, text, parent) { const e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined && text !== null) { e.textContent = text; } if (parent) { parent.appendChild(e); } return e; }
  function svg(tag, attrs, parent) { const e = document.createElementNS(NS, tag); Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); }); if (parent) { parent.appendChild(e); } return e; }
  let count = 0;

  function watch(host, o) {
    const chart = F.fromPseudocode(o.code), paths = F.routes(chart), edge = F.bounds(chart, paths), id = "fa" + (++count);
    const still = window.matchMedia("(prefers-reduced-motion: reduce)");
    let list = [], at = -1, tried = 0, playing = false, timer = 0, turn = 0, moving = [];

    host.classList.add("fa");
    host.textContent = "";

    // The buttons with different data to try
    const picks = el("div", "fa-picks", null, host), group = el("div", "fa-tries", null, picks);
    group.setAttribute("role", "group");
    const pickWords = el("span", "fa-pick", o.pick || "Try", group);
    pickWords.id = id + "-pick";
    group.setAttribute("aria-labelledby", pickWords.id);
    const tryButtons = o.tries.map(function (t, k) {
      const b = el("button", "fa-try", t.label, group);
      b.type = "button";
      b.addEventListener("click", function () { choose(k); play(); });
      return b;
    });
    if (o.own) {
      const form = el("form", "fa-own", null, picks), label = el("label", "", "or", form), box = el("input", "", null, form), send = el("button", "fa-try", "Go", form);
      box.id = label.htmlFor = id + "-own"; box.type = "text"; box.inputMode = "decimal"; box.maxLength = 7; box.autocomplete = "off";
      box.setAttribute("aria-label", "Type your own value for " + o.own);
      send.type = "submit";
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        const v = box.value.trim(), n = Number(v);
        if (v === "" || !isFinite(n)) { say("Type a number first, such as 12."); return; }
        box.blur();
        choose(-1, { in: [n] });
        play();
      });
    }

    const main = el("div", "fa-main", null, host), frame = el("div", "fa-frame", null, main), side = el("div", "fa-side", null, main);
    frame.tabIndex = 0;
    frame.setAttribute("role", "region");
    frame.setAttribute("aria-label", "Flowchart: " + (o.name || "watch it run"));

    // The flowchart, drawn once. Only classes change after this.
    const pad = 14, W = edge.r - edge.l + 2 * pad, H = edge.b - edge.t + 2 * pad;
    const pic = svg("svg", { viewBox: [edge.l - pad, edge.t - pad, W, H].join(" "), "class": "fa-chart", role: "img", "aria-label": (o.name || "Flowchart") + ". " + chart.shapes.map(function (s) { return s.text; }).join(", ") }, frame);
    pic.style.width = "min(" + W + "px, max(100%, " + Math.round(W * 0.7) + "px))";
    const lines = {}, shapes = {};
    chart.lines.forEach(function (l) {
      const p = paths[l.id], g = svg("g", { "class": "fa-line" }, pic);
      lines[l.id] = { g: g, wire: svg("path", { "class": "fa-wire", d: F.linePath(p) }, g) };
      svg("path", { "class": "fa-head", d: F.arrowHead(p) }, g);
      if (l.label) {
        const q = F.labelAt(p, l.fromSide);
        svg("text", { x: q[0], y: q[1], "text-anchor": q[2], "class": "fa-answer" }, g).textContent = F.word(chart, l.label);
      }
    });
    chart.shapes.forEach(function (s) {
      const g = svg("g", { "class": "fa-part fa-" + kindOf(s), transform: "translate(" + s.x + " " + s.y + ")" }, pic), z = F.size(s);
      F.outline(s).filter(Boolean).forEach(function (d, i) { svg("path", { d: d, "class": i ? "fa-shape fa-inner" : "fa-shape" }, g); });
      z.lines.forEach(function (t, i) { svg("text", { x: 0, y: F.textY(z, i), "class": "fa-text" }, g).textContent = t; });
      shapes[s.id] = g;
    });
    const dot = svg("circle", { r: 7, "class": "fa-dot", visibility: "hidden" }, pic);

    // The explanation, the variables and the screen
    const now = el("div", "fa-now", null, side), sum = el("p", "fa-sum", null, now), words = el("p", "fa-words", null, now);
    words.setAttribute("role", "status");
    const names = [];
    o.tries.forEach(function (t) { const f = frames(chart, t); Object.keys((f[f.length - 1] || {}).vars || {}).forEach(function (n) { if (names.indexOf(n) < 0) { names.push(n); } }); });
    const boxes = {};
    if (names.length) {
      el("p", "fa-label", names.length > 1 ? "Variables" : "Variable", side);
      const row = el("div", "fa-vars", null, side);
      names.forEach(function (n) {
        const b = el("div", "fa-var", null, row);
        el("span", "fa-name", n, b);
        boxes[n] = { box: b, value: el("span", "fa-value", "", b), was: el("span", "fa-was", "", b) };
      });
    }
    let screen = null;
    if (chart.shapes.some(function (s) { return kindOf(s) === "output"; })) { const place = el("div", "fa-screenrow", null, side); el("p", "fa-label", "Screen", place); screen = el("div", "fa-screen", null, place); }

    const bar = el("div", "fa-bar", null, host);
    function control(text, fn, main2) { const b = el("button", main2 ? "fa-go" : "fa-step", text, bar); b.type = "button"; b.addEventListener("click", fn); return b; }
    const back = control("Back", function () { stop(); go(at - 1); }), playButton = control("Play", function () { if (playing) { stop(); } else { play(); } }, true), next = control("Next", function () { stop(); go(at + 1, true); });

    function say(text) { words.textContent = text; }
    function later(fn, ms) { const mine = turn; timer = window.setTimeout(function () { if (mine === turn) { fn(); } }, ms); }
    function halt() { turn++; window.clearTimeout(timer); moving.forEach(function (m) { m.remove(); }); moving = []; dot.setAttribute("visibility", "hidden"); }

    // Everything on the page for step n. early: the value has not arrived yet, so the old data is still shown
    function draw(n, early) {
      const f = list[n], old = early ? list[n - 1] : f, seen = {};
      list.slice(0, n + 1).forEach(function (x) { if (x.via) { seen[x.via] = true; } });
      Object.keys(lines).forEach(function (k) { lines[k].g.classList.toggle("fa-went", !!seen[k]); });
      Object.keys(shapes).forEach(function (k) { shapes[k].classList.toggle("fa-on", !!f && String(f.shape) === k); });
      names.forEach(function (x) {
        const b = boxes[x], has = !!old && x in old.vars, fresh = !!f && !early && f.set.indexOf(x) >= 0;
        b.value.textContent = has ? show(old.vars[x]) : "empty";
        b.box.classList.toggle("fa-empty", !has);
        b.box.classList.toggle("fa-new", fresh);
        b.box.classList.toggle("fa-read", !!f && !fresh && f.reads.indexOf(x) >= 0);
        b.was.textContent = fresh && x in f.was ? "was " + show(f.was[x]) : "";
      });
      if (screen) {
        screen.textContent = "";
        (old ? old.screen : []).forEach(function (t, i, all) { el("div", f && !early && f.out !== null && i === all.length - 1 ? "fa-fresh" : "", t, screen); });
        screen.scrollTop = screen.scrollHeight;
      }
      sum.textContent = "";
      (f ? f.sum : []).forEach(function (t, i, all) { const step = el("span", "fa-then", null, sum); if (i) { el("span", "", "\u2192 ", step).setAttribute("aria-hidden", "true"); } el("span", i === all.length - 1 ? "fa-chip fa-last" : "fa-chip", t, step); });
      say(f ? f.text : "Press Play to watch, or Next to go one step at a time.");
      back.disabled = n < 0;
      next.disabled = n >= list.length - 1;
    }

    function follow(n) {      // keep the symbol, and the one after it, in sight inside the frame
      const g = shapes[list[Math.max(0, n)].shape].getBoundingClientRect(), v = frame.getBoundingClientRect();
      const top = frame.scrollTop + g.top - v.top - Math.max(12, v.height * 0.28), left = frame.scrollLeft + g.left + g.width / 2 - v.left - v.width / 2;
      frame.scrollTo({ top: n < 0 ? 0 : top, left: left, behavior: still.matches ? "auto" : "smooth" });
    }

    // A copy of a value that moves from the symbol to its variable box, or to the screen
    function fly(from, to, text, done) {
      const h = host.getBoundingClientRect(), a = from.getBoundingClientRect(), b = to.getBoundingClientRect(), v = frame.getBoundingClientRect(), chip = el("span", "fa-fly", text, host);
      const c = chip.getBoundingClientRect(), x = a.left + a.width / 2 - h.left - c.width / 2, y = Math.min(v.bottom - 20, Math.max(v.top + 10, a.top + a.height / 2)) - h.top - c.height / 2;
      const x2 = b.left + b.width / 2 - h.left - c.width / 2, y2 = b.top + b.height / 2 - h.top - c.height / 2;
      moving.push(chip);
      chip.animate([{ transform: "translate(" + x + "px," + y + "px) scale(0.6)", opacity: 0 }, { transform: "translate(" + x + "px," + y + "px) scale(1.15)", opacity: 1, offset: 0.25 },
        { transform: "translate(" + x2 + "px," + y2 + "px) scale(1)", opacity: 1 }], { duration: 900, easing: "ease-in-out", fill: "both" });
      later(function () { chip.remove(); done(); }, 900);
    }

    function travel(line, done) {     // the dot goes along the arrow
      const wire = lines[line].wire, long = wire.getTotalLength(), ms = Math.min(2000, Math.max(450, long * 3.6)), start = performance.now(), mine = turn;
      lines[line].g.classList.add("fa-went");
      dot.setAttribute("visibility", "visible");
      (function tick(t) {
        if (mine !== turn) { return; }
        const k = Math.min(1, Math.max(0, (t - start) / ms)), p = wire.getPointAtLength(long * k);
        dot.setAttribute("cx", p.x); dot.setAttribute("cy", p.y);
        const d = dot.getBoundingClientRect(), v = frame.getBoundingClientRect(), room = v.height * 0.25;      // a long arrow, such as a loop, can leave the frame: keep the dot in sight
        if (d.top < v.top + room) { frame.scrollTop -= v.top + room - d.top; } else if (d.bottom > v.bottom - room) { frame.scrollTop += d.bottom - v.bottom + room; }
        if (d.left < v.left + 20) { frame.scrollLeft -= v.left + 20 - d.left; } else if (d.right > v.right - 20) { frame.scrollLeft += d.right - v.right + 20; }
        if (k < 1) { window.requestAnimationFrame(tick); } else { dot.setAttribute("visibility", "hidden"); done(); }
      })(start);
    }

    function go(n, slowly, done) {
      halt();
      n = Math.max(-1, Math.min(list.length - 1, n));
      const f = list[n];
      at = n;
      function finish() { draw(n); if (done) { done(); } }
      if (!slowly || still.matches || !f) { finish(); follow(n); return; }
      function arrive() {
        follow(n);
        const to = f.set.length ? boxes[f.set[f.set.length - 1]].box : f.out !== null ? screen : null;
        if (!to) { finish(); return; }
        draw(n, true);
        later(function () { fly(shapes[f.shape], to, f.set.length ? show(f.vars[f.set[f.set.length - 1]]) : f.out, finish); }, f.sum.length ? 1100 : 350);
      }
      if (f.via) { travel(f.via, arrive); } else { arrive(); }
    }

    function buttonWords() { playButton.textContent = playing ? "Pause" : at >= list.length - 1 && at >= 0 ? "Play again" : "Play"; }
    function stop() { playing = false; buttonWords(); }
    function play() {
      if (at >= list.length - 1) { go(-1); }
      playing = true;
      buttonWords();
      (function more() {
        if (!playing) { return; }
        if (at >= list.length - 1) { stop(); return; }
        go(at + 1, true, function () {
          if (at >= list.length - 1) { stop(); return; }
          later(more, 900 + 32 * list[at].text.length + 500 * list[at].sum.length);      // longer sentences get more time
        });
      })();
    }
    function choose(k, given) {
      stop();
      tried = k;
      list = frames(chart, given || o.tries[k]);
      tryButtons.forEach(function (b, i) { b.setAttribute("aria-pressed", String(i === tried)); });
      go(-1);
      buttonWords();
    }
    choose(0);
    frame.scrollTop = 0;
    return { go: go, choose: choose, play: play, stop: stop, frames: function () { return list; }, at: function () { return at; }, playing: function () { return playing; } };
  }

  return { frames: frames, watch: watch };
});
