/* Flowchart courses (flowchart-course/ pages): the "Watch it run" animation, the step-by-step drawings, the draw tasks and their marking.
   Needs js/flowchart-core.js first, then js/flowchart-scenes.js (live pictures) and js/flowchart-board.js (draw tasks). It must load before js/py-course.js.

   What the learner sees: a fixed flowchart, buttons with different inputs or answers to try, and the data beside it. A dot follows the
   arrows. A value moves from its symbol into its variable box, or onto the screen. One sentence explains each step.

     window.FlowchartCourse.watch(box, options)
       code    the flowchart as pseudocode (see flowchart-core.js)
       tries   [{ label: "139", in: [139] }, { label: "Yes", ask: ["yes"] }]    one button each. ask answers everyday questions
       pick    the words before those buttons, such as "Choose a height"
       own     "Height": a box to type any number, for a flowchart with one input
       name    what the flowchart does, for screen readers
       scene   a live picture that follows the run (js/flowchart-scenes.js)
       chart   a chart with its own layout (see flowchart-core.js), in place of code
       trace   ["Price", "Total", "OUTPUT"]: a trace table fills in beside the flowchart, in place of the variable boxes and the screen
       forever 12: a loop that never stops, on purpose. The animation stops after 12 steps and says why
       wait    true: only the flowchart shows, until the question on the page is right. Then the learner can run it
     It gives back { go(k), choose(n), frames() } for tests.
     window.FlowchartCourse.frames(chart, try) works in Node too: every step as data, so Back and the tests need no drawing.

   Content format (content/flowchart-course/section-N.json). Any step can have one of these:
     "watch": the options above      "chart": { code or chart, name }, a flowchart that does not move
     "grow":  { code, name, why: ["Every flowchart begins with START.", ...] }, drawn one symbol at a time, with one reason for each symbol
   A code step is a draw task: "flow": {
     answer   the finished flowchart, as pseudocode. It is also the solution for the help ladder
     start    the flowchart on the board at the beginning (code or chart). Leave it out for an empty board
     without  ["STOP"]: symbols to take out of the start, with their arrows
     symbols  the symbol buttons, such as ["terminator", "process", "decision"]
     words    true: the learner taps the words of the answer in place of typing (everyday flowcharts). extra: more words, which are wrong
     scene    a live picture
     cases    what Submit tests (a program with no input needs only one: { "in": [], "out": [15] }). Everyday: [{ "name": "When it is raining", "ask": { "Is it raining?": ["yes"] } }], and the learner's flowchart must do the
              same steps in the same order as the answer. Programs: [{ "in": [139], "out": ["Too short"] }], at least 3 of them
     most     the most symbols it may have
     sub      { name, code }: a subroutine with its own flowchart on the board (also in watch and chart). On a phone it goes under the main flowchart }
   Flowcharts Advanced: a step of type "tree" has a structure diagram to finish, and a step of type "sort" has parts to put in groups (part 5b).
   "stages" shows the stages of a binary search, an insertion sort or a merge sort with number cards. In a step of type "stages" the learner writes them (part 5c)
   Checks, each with "label": complete, symbols, path (everyday), output (programs), decision, loop, no_loop, most. mark(chart, flow, checks) works in Node too.

   Parts: 1. The run as a list of steps   2. The player: drawing, moving, buttons   3. Marking   4. The draw task   5. The worksheet of a section (notes pages)   6. Lesson and notes pages */
(function (root, make) {
  "use strict";
  if (typeof module !== "undefined" && module.exports) { module.exports = make(require("./flowchart-core.js"), {}); } else { root.FlowchartCourse = make(root.Flowchart, root); }
})(typeof self !== "undefined" ? self : this, function (F, root) {
  "use strict";
  const NS = "http://www.w3.org/2000/svg", MOST = 400;

  /* ---------- 1. The run as a list of steps ---------- */

  function show(v) { return typeof v === "string" ? '"' + v + '"' : F.showValue(v); }
  function kindOf(s) { return s.type === "io" ? (/^\s*(input|read|enter)\b/i.test(s.text) ? "input" : "output") : s.type; }

  // Arrays: which element does Score[Index] mean now? Gives ["Score[2]"]. inside() puts the value of each element in its place: 12 + Score[2] becomes 12 + 8
  function elements(text, values) {
    const vars = {}, found = [];
    Object.keys(values).forEach(function (n) { vars[n.toLowerCase()] = { name: n, value: values[n] }; });
    text.replace(/"[^"]*"|([A-Za-z]\w*)\s*\[([^[\]]+)\]/g, function (all, name, index) {
      if (name) { try { found.push(name + "[" + F.showValue(F.value(F.parse(index), vars)) + "]"); } catch (e) { /* the run itself says what is wrong */ } }
      return all;
    });
    return found;
  }
  function inside(text, values) {
    return text.replace(/"[^"]*"|[A-Za-z]\w*\[[^[\]]+\]/g, function (w) { const e = w[0] === '"' ? "" : String(elements(w, values)[0]).toLowerCase(), n = Object.keys(values).find(function (k) { return k.toLowerCase() === e; }); return n ? show(values[n]) : w; });
  }

  // One step for each symbol: { shape, via, kind, vars, set: [names], was: {name: old value}, reads: [names], out, screen: [lines], sum: [stages], text }
  function frames(chart, given) {
    const r = F.run(chart), ins = (given.in || []).slice(), asks = (given.ask || []).slice(), list = [];
    let values = {};
    while (list.length < MOST && r.state === "ready") {
      const logs = r.log.length, rows = r.rows.length, before = r.output.length, old = values;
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
      const cells = elements(used, old).map(function (n) { return n.toLowerCase(); });
      Object.keys(values).forEach(function (n) { if (cells.indexOf(n.toLowerCase()) >= 0) { f.reads.push(n); } });
      const log = r.log.slice(logs).map(function (l) { return l.text; });
      if (r.state === "error") { f.text = r.error.replace(/^(\S+ has no value yet)\. [\s\S]*$/, "$1, so the run stops here."); f.error = true; }
      else if (r.state === "input" || r.state === "ask") { f.text = "This flowchart needs another " + (r.state === "input" ? "value." : "answer."); f.error = true; }
      else if (kind === "terminator") { f.text = r.state === "done" ? "The flowchart has finished." : /the subroutine begins\.$/.test(log[0] || "") ? "The subroutine begins here. Follow the arrow." : "The flowchart begins here. Follow the arrow."; }
      else if (kind === "input") { f.text = f.set.map(function (n) { return show(values[n]) + (/\[/.test(n) ? " goes into " : " goes into the variable ") + n + "."; }).join(" "); }
      else if (kind === "output") { f.text = "This goes on the screen: " + f.out; if (cells.length) { f.sum = [said].concat(elements(used, old), [f.out]); } }
      else if (kind === "decision") {
        const label = (chart.lines.find(function (l) { return r.go && l.id === r.go.id; }) || {}).label, word = F.word(chart, label);
        const m = / becomes (.*)\. That is /.exec(log[0] || "");
        f.answer = word;
        f.sum = [said].concat(m ? [m[1] + "?"] : [], m && inside(m[1], old) !== m[1] ? [inside(m[1], old) + "?"] : [], [word]);
        f.text = "The answer is " + word + ". Take the " + word + " arrow.";
      } else if (kind === "process" && f.set.length) {
        f.text = log.map(function (t) {
          const m = /^(.*) becomes (.*)\. (\S+) is now (.*)\.$/.exec(t);
          if (m && f.set.length === 1) { f.sum = [said, m[2]].concat(inside(m[2], old) !== m[2] && inside(m[2], old) !== m[4] ? [inside(m[2], old)] : [], [m[4]]); }
          return m ? (f.sum.length || m[2] === m[4] ? "" : m[2] + " = " + m[4] + ". ") + m[3] + " is now " + m[4] + "." : t;
        }).join(" ");
      } else { f.text = kind === "subroutine" ? log.join(" ") : "Do this step: " + said + "."; }
      list.push(f);
      if (f.error || r.state === "done") { break; }
    }
    return list;
  }

  // The trace table of a run: { rows: [[text or null, ...]], cells: [[row, column] for each step, or null] }. columns: variable names and OUTPUT.
  // Write from left to right. When a value belongs further left, or its box is full, begin a new row (so each time round the loop gets its own row).
  // A sum that gives the same value again is not a change, so its box stays empty
  function traceRows(list, columns) {
    const rows = [], cells = [], names = columns.map(function (c) { return c.toLowerCase(); });
    let last = columns.length;      // the column that was used last
    function write(name, value) {
      const c = names.indexOf(name.toLowerCase());
      if (c < 0) { return null; }
      if (c <= last) { rows.push(columns.map(function () { return null; })); }
      last = c;
      rows[rows.length - 1][c] = String(value);
      return [rows.length - 1, c];
    }
    list.forEach(function (f) {
      let at = null;
      f.set.forEach(function (n) { if (f.kind === "process" && f.was[n] === f.vars[n]) { return; } at = write(n, F.showValue(f.vars[n])) || at; });
      if (f.out !== null) { at = write("OUTPUT", f.out) || at; }
      cells.push(at);
    });
    return { rows: rows, cells: cells };
  }

  /* ---------- 2. The player ---------- */

  function el(tag, cls, text, parent) { const e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined && text !== null) { e.textContent = text; } if (parent) { parent.appendChild(e); } return e; }
  function svg(tag, attrs, parent) { const e = document.createElementNS(NS, tag); Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); }); if (parent) { parent.appendChild(e); } return e; }
  let count = 0;

  // sub: { name: "Heat oven", code } draws the flowchart of a subroutine to the right of the main one. Its first symbol has its name, and the run goes there and comes back
  function chartOf(o) {
    const phone = root.matchMedia && root.matchMedia("(max-width: 767.98px)").matches;
    if (o.chart) { const c = F.clean(JSON.parse(JSON.stringify(o.chart))); return phone ? under(c) : c; }
    const c = F.fromPseudocode(o.code);
    if (!o.sub) { return c; }
    const s = F.fromPseudocode(o.sub.code), top = Math.max.apply(null, c.shapes.map(function (x) { return x.id; }).concat(c.lines.map(function (x) { return x.id; }))) + 1, by = F.bounds(c, F.routes(c)).r + 36 - F.bounds(s, F.routes(s)).l;
    s.shapes.forEach(function (x) { x.id += top; x.x += by; if (/^start$/i.test(x.text)) { x.text = o.sub.name; } });
    s.lines.forEach(function (l) { l.id += top; l.from += top; l.to += top; });
    c.shapes = c.shapes.concat(s.shapes);
    c.lines = c.lines.concat(s.lines);
    return phone ? under(c) : c;
  }
  // On a phone, a subroutine that makes the drawing too wide goes under the main flowchart (from beside it). Its first symbol has the name that the main flowchart calls
  function under(c) {
    const plainName = function (s) { return s.text.trim().toLowerCase(); }, calls = c.shapes.filter(function (s) { return s.type === "subroutine"; }).map(plainName);
    const head = c.shapes.find(function (s) { return s.type === "terminator" && calls.indexOf(plainName(s)) >= 0; }), all = F.bounds(c, F.routes(c)), part = {}, todo = head ? [head.id] : [];
    if (!head || all.r - all.l <= 420) { return c; }
    while (todo.length) { const id = todo.pop(); if (!part[id]) { part[id] = true; c.lines.forEach(function (l) { if (l.from === id) { todo.push(l.to); } }); } }
    const mine = c.shapes.filter(function (s) { return part[s.id]; }), main = { words: c.words, shapes: c.shapes.filter(function (s) { return !part[s.id]; }), lines: c.lines.filter(function (l) { return !part[l.from]; }) };
    const dx = main.shapes[0].x - head.x, dy = 10 * Math.ceil((F.bounds(main, F.routes(main)).b + 50 - head.y) / 10);
    mine.forEach(function (s) { s.x += dx; s.y += dy; });
    return c;
  }

  // The flowchart in a frame that can scroll, drawn once. Only classes change after this.
  function drawChart(chart, place, name, words) {
    const paths = F.routes(chart), edge = F.bounds(chart, paths), frame = el("div", "fa-frame", null, place);
    frame.tabIndex = 0;
    frame.setAttribute("role", "region");
    frame.setAttribute("aria-label", "Flowchart: " + (name || words));
    const pad = 14, W = edge.r - edge.l + 2 * pad, H = edge.b - edge.t + 2 * pad;
    const pic = svg("svg", { viewBox: [edge.l - pad, edge.t - pad, W, H].join(" "), "class": "fa-chart", role: "img", "aria-label": (name || "Flowchart") + ". " + chart.shapes.map(function (s) { return s.text; }).join(", ") }, frame);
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
    return { frame: frame, pic: pic, lines: lines, shapes: shapes };
  }
  function scrollTo(frame, g, smooth) {      // keep a symbol, and the one after it, in sight inside the frame
    const a = g.getBoundingClientRect(), v = frame.getBoundingClientRect();
    frame.scrollTo({ top: frame.scrollTop + a.top - v.top - Math.max(12, v.height * 0.28), left: frame.scrollLeft + a.left + a.width / 2 - v.left - v.width / 2, behavior: smooth ? "smooth" : "auto" });
  }

  function watch(host, o) {
    const chart = chartOf(o), id = "fa" + (++count), scene = o.scene && root.FlowchartScenes ? root.FlowchartScenes.make(o.scene) : null;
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

    const main = el("div", "fa-main", null, host), side = el("div", "fa-side"), made = drawChart(chart, main, o.name, "watch it run");
    const frame = made.frame, pic = made.pic, lines = made.lines, shapes = made.shapes;
    main.appendChild(side);
    const dot = svg("circle", { r: 7, "class": "fa-dot", visibility: "hidden" }, pic);

    // The live picture, the explanation, the variables and the screen
    if (scene) { scene.root.querySelector(".lbs-text").removeAttribute("aria-live"); side.appendChild(scene.root); host.classList.add("fa--scene"); }
    const now = el("div", "fa-now", null, side), sum = el("p", "fa-sum", null, now), words = el("p", "fa-words", null, now);
    words.setAttribute("role", "status");
    const names = [];
    o.tries.forEach(function (t) { const f = frames(chart, t); Object.keys((f[f.length - 1] || {}).vars || {}).forEach(function (n) { if (names.indexOf(n) < 0) { names.push(n); } }); });
    chart.shapes.forEach(function (x) { const m = /^\s*(?:INPUT\s+([A-Za-z]\w*)\b(?!\s*\[)|([A-Za-z]\w*)\s*\u2190)/i.exec(x.text), n = m && (m[1] || m[2]); if (n && !names.some(function (y) { return y.toLowerCase() === n.toLowerCase(); })) { names.push(n); } });      // a run that stops at a bug: its variables stay empty
    const boxes = {};
    let table = null, traced = null;
    if (o.trace) {      // a trace table in place of the variable boxes and the screen
      names.length = 0;
      host.classList.add("fa--trace");
      el("p", "fa-label", "Trace table", side);
      table = el("table", "fa-trace", null, el("div", "fa-tracebox", null, side));
    }
    if (names.length) {
      const single = names.filter(function (n) { return !/\[/.test(n); }), arrays = {};
      names.forEach(function (n) { const m = /^(\w+)\[(-?\d+)\]$/.exec(n); if (m) { (arrays[m[1]] = arrays[m[1]] || []).push(Number(m[2])); } });
      el("p", "fa-label", names.length > 1 ? "Variables" : "Variable", side);
      host.classList.add("fa--data");
      // An array is one row of boxes, with the index above each value
      Object.keys(arrays).forEach(function (a) {
        const line = el("div", "fa-array", null, side), cells = el("div", "fa-cells", null, line);
        line.insertBefore(el("span", "fa-name", a), cells);
        cells.style.setProperty("--n", arrays[a].length);
        host.classList.add("fa--array");
        arrays[a].sort(function (x, y) { return x - y; }).forEach(function (i) { variable(a + "[" + i + "]", "[" + i + "]", "fa-var fa-cell", cells); });
      });
      const row = single.length ? el("div", single.length > 3 ? "fa-vars fa-vars--4" : "fa-vars", null, side) : null;
      single.forEach(function (n) { variable(n, n, "fa-var", row); });
      function variable(n, label, cls, place) {
        const b = el("div", cls, null, place);
        el("span", "fa-name", label, b);
        boxes[n] = { box: b, value: el("span", "fa-value", "", b), was: el("span", "fa-was", "", b) };
      }
    }
    let screen = null;
    if (!table && chart.shapes.some(function (s) { return kindOf(s) === "output"; })) { const place = el("div", "fa-screenrow", null, side); el("p", "fa-label", "Screen", place); screen = el("div", "fa-screen", null, place); }
    host.classList.toggle("fa--tall", !!scene && !!screen && host.classList.contains("fa--array") && side.querySelectorAll(".fa-vars .fa-var").length > 2);      // a phone needs a smaller frame for all this

    const bar = el("div", "fa-bar", null, host);
    function control(text, fn, main2) { const b = el("button", main2 ? "fa-go" : "fa-step", text, bar); b.type = "button"; b.addEventListener("click", fn); return b; }
    const back = control("Back", function () { stop(); go(at - 1); }), playButton = control("Play", function () { if (playing) { stop(); } else { play(); } }, true), next = control("Next", function () { stop(); go(at + 1, true); });

    function say(text) { words.textContent = text; }
    function later(fn, ms) { const mine = turn; timer = window.setTimeout(function () { if (mine === turn) { fn(); } }, ms); }
    function halt() { turn++; window.clearTimeout(timer); moving.forEach(function (m) { m.remove(); }); moving = []; dot.setAttribute("visibility", "hidden"); }

    // The trace table: every row is there from the start (empty), so nothing on the page moves while it fills
    function makeTable() {
      traced = traceRows(list, o.trace);
      table.textContent = "";
      const head = el("tr", "", null, el("thead", "", null, table)), body = el("tbody", "", null, table);
      o.trace.forEach(function (c) { el("th", "", c, head).scope = "col"; });
      traced.boxes = traced.rows.map(function (r) { const line = el("tr", "", null, body); return r.map(function () { return el("td", "", "", line); }); });
    }
    function fillTable(n, early) {
      const now = traced.cells[n], row = now && now[0];
      traced.boxes.forEach(function (r, i) { r.forEach(function (b, k) { b.textContent = ""; b.className = i === row ? "fa-now-row" : ""; }); });
      traced.cells.slice(0, early ? n : n + 1).forEach(function (c) { if (c) { traced.boxes[c[0]][c[1]].textContent = traced.rows[c[0]][c[1]]; } });
      if (now && !early) { traced.boxes[now[0]][now[1]].className = "fa-now-row fa-now-cell"; }
    }

    // Everything on the page for step n. early: the value has not arrived yet, so the old data is still shown
    function draw(n, early) {
      const f = list[n], old = early ? list[n - 1] : f, seen = {};
      list.slice(0, n + 1).forEach(function (x) { if (x.via) { seen[x.via] = true; } });
      Object.keys(lines).forEach(function (k) { lines[k].g.classList.toggle("fa-went", !!seen[k]); });
      Object.keys(shapes).forEach(function (k) { shapes[k].classList.toggle("fa-on", !!f && String(f.shape) === k); });
      names.forEach(function (x) {
        const b = boxes[x], has = !!old && x in old.vars, fresh = !!f && !early && f.set.indexOf(x) >= 0;
        b.value.textContent = has ? show(old.vars[x]) : "empty";
        b.box.classList.toggle("fa-long", b.value.textContent.length > 4);
        b.box.classList.toggle("fa-longer", b.value.textContent.length > 6);
        b.box.classList.toggle("fa-empty", !has);
        b.box.classList.toggle("fa-flag", /^(TRUE|FALSE)$/.test(b.value.textContent));
        b.box.classList.toggle("fa-new", fresh);
        b.box.classList.toggle("fa-read", !!f && !fresh && f.reads.indexOf(x) >= 0);
        b.was.textContent = fresh && x in f.was ? "was " + show(f.was[x]) : "";
      });
      if (table) { fillTable(n, early); }
      if (screen) {
        screen.textContent = "";
        (old ? old.screen : []).forEach(function (t, i, all) { el("div", f && !early && f.out !== null && i === all.length - 1 ? "fa-fresh" : "", t, screen); });
        screen.scrollTop = screen.scrollHeight;
      }
      sum.textContent = "";
      (f ? f.sum : []).forEach(function (t, i, all) { const step = el("span", "fa-then", null, sum); if (i) { el("span", "", "\u2192 ", step).setAttribute("aria-hidden", "true"); } el("span", i === all.length - 1 ? "fa-chip fa-last" : "fa-chip", t, step); });
      if (scene) { scene.set(root.FlowchartScenes.fromFrames(chart, list, early ? n - 1 : n)); }
      say(f ? f.text : "Press Play to watch, or Next to go one step at a time.");
      back.disabled = n < 0;
      next.disabled = n >= list.length - 1;
    }

    function follow(n) { if (n < 0) { frame.scrollTo({ top: 0, behavior: still.matches ? "auto" : "smooth" }); } else { scrollTo(frame, shapes[list[n].shape], !still.matches); } }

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
        const cell = table && traced.cells[n], to = table ? cell && traced.boxes[cell[0]][cell[1]] : f.set.length ? boxes[f.set[f.set.length - 1]].box : f.out !== null ? screen : null;
        if (!to) { finish(); return; }
        draw(n, true);
        later(function () { fly(shapes[f.shape], to, f.set.length ? show(f.vars[f.set[f.set.length - 1]]) : f.out, finish); }, f.sum.length ? 1100 : 350);
      }
      if (f.via) { travel(f.via, arrive); } else { arrive(); }
    }

    function buttonWords() { playButton.textContent = playing ? "Pause" : at >= list.length - 1 && at >= 0 ? "Play again" : "Play"; }
    function stop() { playing = false; buttonWords(); }
    function inSight() {      // phones: glide so that the flowchart, the picture and the buttons are all on the screen
      const r = host.getBoundingClientRect(), under = parseFloat(window.getComputedStyle(host).scrollMarginTop) || 0;
      if (r.top < under - 8 || r.bottom > window.innerHeight) { host.scrollIntoView({ behavior: still.matches ? "auto" : "smooth", block: "start" }); }
    }
    function play() {
      if (at >= list.length - 1) { go(-1); }
      inSight();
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
      if (o.forever && list.length > o.forever) { list = list.slice(0, o.forever); list[list.length - 1].text += " This loop goes on for ever, so the animation stops here."; }
      if (table) { makeTable(); }
      tryButtons.forEach(function (b, i) { b.setAttribute("aria-pressed", String(i === tried)); });
      go(-1);
      buttonWords();
    }
    if (o.tries.length < 2 && !o.own) { picks.hidden = true; }      // nothing to choose: one way through
    choose(0);
    frame.scrollTop = 0;
    return { go: go, choose: choose, play: play, stop: stop, frames: function () { return list; }, at: function () { return at; }, playing: function () { return playing; } };
  }

  // A flowchart that does not move
  function still(host, o) { host.classList.add("fa", "fa--still"); host.textContent = ""; return drawChart(chartOf(o), host, o.name, "a drawing"); }

  // From a story to a flowchart: one symbol at a time, with a reason for each one
  function grow(host, o) {
    const chart = chartOf(o), calm = window.matchMedia("(prefers-reduced-motion: reduce)");
    host.classList.add("fa", "fa--grow");
    host.textContent = "";
    const main = el("div", "fa-main", null, host), made = drawChart(chart, main, o.name, "one symbol at a time"), side = el("div", "fa-side", null, main);
    const now = el("div", "fa-now", null, side), title = el("p", "fa-label", "", now), words = el("p", "fa-words", "", now);
    now.setAttribute("role", "status");
    const bar = el("div", "fa-bar fa-bar--two", null, host), back = el("button", "fa-step", "Back", bar), next = el("button", "fa-go", "Next symbol", bar), order = chart.shapes.map(function (s) { return s.id; });
    let at = 0;
    back.type = next.type = "button";
    function go(n) {
      at = Math.max(0, Math.min(order.length - 1, n));
      const seen = order.slice(0, at + 1);
      order.forEach(function (id, k) { made.shapes[id].classList.toggle("fa-hide", k > at); made.shapes[id].classList.toggle("fa-on", k === at); });
      chart.lines.forEach(function (l) { made.lines[l.id].g.classList.toggle("fa-hide", seen.indexOf(l.from) < 0 || seen.indexOf(l.to) < 0); });
      title.textContent = "Symbol " + (at + 1) + " of " + order.length;
      words.textContent = o.why[at] || "";
      back.disabled = !at;
      next.disabled = at === order.length - 1;
      if (at) { scrollTo(made.frame, made.shapes[order[at]], !calm.matches); } else { made.frame.scrollTop = 0; }
    }
    back.addEventListener("click", function () { go(at - 1); });
    next.addEventListener("click", function () { go(at + 1); });
    go(0);
    return { go: go };
  }

  /* ---------- 3. Marking ---------- */

  function plain(t) { return String(t).toLowerCase().replace(/(^|[^\p{L}\p{N}])[-\u2212](?=\d)/gu, "$1minus ").replace(/[^\p{L}\p{N}]+/gu, " ").trim(); }      // capitals, spaces and punctuation do not matter, but -4 is not 4
  function quote(t) { return "\u201c" + String(t).replace(/\s+/g, " ").trim() + "\u201d"; }
  function isEveryday(flow) { return (flow.cases || []).some(function (c) { return !c.in; }); }

  // Does an everyday flowchart with the given answers: { "Is it raining?": ["yes"] }. Gives the steps in order, so two flowcharts can be compared
  function walk(chart, answers) {
    const r = F.run(chart), left = {}, path = [];
    Object.keys(answers || {}).forEach(function (q) { left[plain(q)] = answers[q].slice(); });
    while (path.length < MOST && r.state === "ready") {
      r.step();
      const s = chart.shapes.find(function (x) { return x.id === r.at; });
      if (s && s.type !== "terminator") { path.push({ text: s.text, key: plain(s.text), id: s.id }); }
      if (r.state !== "ask") { continue; }
      const queue = left[plain(r.wants)];
      if (!queue || !queue.length) { return { path: path, end: queue ? "again" : "strange", asks: r.wants }; }
      r.answer(queue.shift());
    }
    return { path: path, end: r.state };
  }

  // The first place where the learner's path is not the same as the right one, in one sentence. "" when they are the same
  function pathProblem(chart, right, c) {
    const mine = walk(chart, c.ask), good = walk(right, c.ask).path, when = c.name ? c.name + ": " : "";
    let k = 0;
    while (k < good.length && mine.path[k] && mine.path[k].key === good[k].key) { k++; }
    if (k === good.length && mine.path.length === k && mine.end === "done") { return null; }
    const last = k ? good[k - 1] : null, after = last ? "after " + quote(last.text) : "after START", got = mine.path[k];
    const text = !last && good[k] ? "the first step should be " + quote(good[k].text) + ". " + (got ? "Yours is " + quote(got.text) + "." : "Yours has no steps.") : !good[k] ? (got ? after + " your flowchart goes on to " + quote(got.text) + ". It should stop." : "your flowchart does not reach STOP.")
      : after + " the next step should be " + quote(good[k].text) + ". " + (got ? "Yours goes to " + quote(got.text) + "." : "Yours stops.");
    return { message: when + (when ? text : text.charAt(0).toUpperCase() + text.slice(1)), id: got ? got.id : last && mine.path[k - 1].id };
  }

  // Programs. Extra words before an input (OUTPUT "Type a number") are welcome, so they are left out before the output is compared
  function outputProblem(chart, c) {
    const label = c.in.length ? "For " + c.in.map(function (v) { return v === "" ? "nothing" : F.showValue(v); }).join(", ") + ": " : "", first = F.test(chart, [Object.assign({}, c, { out: null })]).results[0];
    if (!first.pass) { return label + (/^(It|A) /.test(first.why) && label ? first.why.charAt(0).toLowerCase() + first.why.slice(1) : first.why); }
    if (!c.out) { return ""; }
    const r = F.finish(chart, c.in, c.ask), want = c.out.map(plain), got = [];
    r.rows.forEach(function (row, k) {
      if (row.out === null) { return; }
      const s = chart.shapes.find(function (x) { return x.id === row.shape; }), next = r.rows[k + 1], before = next && next.out === null && chart.shapes.some(function (x) { return x.id === next.shape && kindOf(x) === "input"; });
      got.push({ text: row.out, prompt: !!before && /^\s*(output|print|display)\s+(["\u201c][^"\u201d]*["\u201d]|[^"&,]*[a-z]\s+[a-z][^"&,]*)\s*$/i.test(s.text) });
    });
    let k = 0;
    const same = got.every(function (g) { if (k < want.length && plain(g.text) === want[k]) { k++; return true; } return g.prompt; }) && k === want.length;
    const shown = got.filter(function (g) { return !g.prompt || want.indexOf(plain(g.text)) >= 0; }).map(function (g) { return g.text; });
    return same ? "" : label + (label ? "it" : "It") + " should show " + (c.out.map(F.showValue).join(", ") || "nothing") + ". Yours shows " + (shown.join(", ") || "nothing") + ".";
  }

  function hasLoop(chart) {
    return chart.shapes.some(function (s) {
      const seen = {}, todo = [s.id];
      while (todo.length) { const id = todo.pop(), next = chart.lines.filter(function (l) { return l.from === id; }); if (next.some(function (l) { return l.to === s.id; })) { return true; } next.forEach(function (l) { if (!seen[l.to]) { seen[l.to] = true; todo.push(l.to); } }); }
      return false;
    });
  }

  // [{ ok, message, id }], one for each check. ok is null when an earlier mistake must be put right first
  function mark(chart, flow, checks) {
    const right = flow.answer ? chartOf({ code: flow.answer, sub: flow.sub }) : null, everyday = isEveryday(flow), problems = F.check(chart).filter(function (f) { return !f.tip; });
    const PLACE = { process: "is something to do. It goes in a process symbol (rectangle).", decision: "is a question. It goes in a decision symbol (diamond).", io: "goes in an input / output symbol (parallelogram).", subroutine: "goes in a subroutine symbol." };
    const wrongPlace = problems.filter(function (f) { return /belongs? in an? /.test(f.text); }), broken = problems.filter(function (f) { return wrongPlace.indexOf(f) < 0; });
    let place = wrongPlace.length ? { message: wrongPlace[0].text, id: wrongPlace[0].shape } : null;
    if (everyday && right) {
      const want = {};
      right.shapes.forEach(function (s) { if (s.type !== "terminator") { want[plain(s.text)] = s; } });
      const steps = chart.shapes.filter(function (s) { return s.type !== "terminator" && s.text.trim(); });
      const odd = steps.find(function (s) { const w = want[plain(s.text)]; return w && w.type !== s.type; });
      if (odd) { place = { message: quote(odd.text) + " " + PLACE[want[plain(odd.text)].type], id: odd.id }; }
      else if (!place) {
        const extra = steps.find(function (s) { return !want[plain(s.text)]; }), missing = Object.keys(want).find(function (k) { return !steps.some(function (s) { return plain(s.text) === k; }); });
        place = extra ? { message: quote(extra.text) + " is not a step in this story.", id: extra.id } : missing && steps.length ? { message: "One step is missing: " + quote(want[missing].text) + "." } : null;
      }
    }
    const stopped = !!(broken.length || place);
    let bad = null;
    if (!stopped) {
      (flow.cases || []).some(function (c) {
        if (c.in) { const why = outputProblem(chart, c); bad = why ? { message: why } : null; } else { bad = pathProblem(chart, right, c); }
        return !!bad;
      });
    }
    return checks.map(function (c) {
      const no = c.type === "complete" ? (broken[0] ? { message: broken[0].text, id: broken[0].shape } : null)
        : c.type === "symbols" ? (chart.shapes.length ? place : { message: "" })
        : c.type === "path" || c.type === "output" ? (stopped ? { message: "" } : bad)
        : c.type === "decision" ? (chart.shapes.some(function (s) { return s.type === "decision"; }) ? null : { message: "There is no decision symbol (diamond) yet." })
        : c.type === "loop" ? (hasLoop(chart) ? null : { message: "There is no loop yet. One arrow must go back to an earlier step." })
        : c.type === "no_loop" ? (hasLoop(chart) ? { message: "There is a loop. This time, use DIV and MOD in place of the loop." } : null)
        : c.type === "most" ? (chart.shapes.length > flow.most ? { message: "It has " + chart.shapes.length + " symbols. It needs only " + flow.most + "." } : null) : null;
      return !no ? { ok: true, message: "" } : { ok: no.message ? false : null, message: no.message, id: no.id };
    });
  }

  /* ---------- 4. The draw task ---------- */

  // The words of the answer, from A to Z, so the order gives nothing away
  function wordsOf(flow) {
    const all = F.fromPseudocode(flow.answer).shapes.filter(function (s) { return s.type !== "terminator"; }).map(function (s) { return s.text; }).concat(flow.extra || []);
    return all.filter(function (t, k) { return all.indexOf(t) === k; }).sort(function (a, b) { return a < b ? -1 : 1; });
  }
  function board(place, flow, chart, onChange) {
    if (isEveryday(flow)) { place.classList.add("fc--everyday"); }
    return root.FlowchartBoard.create(place, { data: !isEveryday(flow), chart: chart, symbols: flow.symbols || ["terminator", "process"], check: false, words: !flow.words ? null : (flow.symbols || ["process"]).some(function (k) { return k !== "terminator"; }) ? wordsOf(flow) : [], onChange: onChange });
  }
  function tidy(place) {      // the board of a task: arrows and Delete go under the board, so the words are right above it
    const main = place.querySelector(".fc-main");
    main.insertBefore(place.querySelector(".fc-edit"), main.querySelector(".fc-bar"));
    place.classList.add("fc--task");
    return main;
  }
  function startOf(flow) {
    const c = !flow.start ? { words: ["Yes", "No"], shapes: [], lines: [] } : chartOf(typeof flow.start === "string" ? { code: flow.start, sub: flow.sub } : { chart: flow.start });
    if (flow.without) { const gone = c.shapes.filter(function (s) { return flow.without.indexOf(s.text) >= 0; }).map(function (s) { return s.id; }); c.shapes = c.shapes.filter(function (s) { return gone.indexOf(s.id) < 0; }); c.lines = c.lines.filter(function (l) { return gone.indexOf(l.from) < 0 && gone.indexOf(l.to) < 0; }); }
    if (flow.scene) { c.scene = flow.scene; }
    return c;
  }
  // The board is made while its step is hidden, so it cannot measure itself: put a starting flowchart in the middle here
  function centre(c, mount) {
    const card = mount.closest(".pc-lesson, .pc-notes-card"), wide = window.matchMedia("(min-width: 900px)").matches;
    if (!card || !c.shapes.length) { return c; }
    const css = window.getComputedStyle(card), room = card.clientWidth - parseFloat(css.paddingLeft) - parseFloat(css.paddingRight) - (wide ? 304 : 0), by = 10 * Math.floor((room - F.bounds(c, F.routes(c)).r - 36) / 20);
    if (by > 0) { c.shapes.forEach(function (s) { s.x += by; }); }
    return c;
  }
  function solved(flow) { const c = chartOf({ code: flow.answer, sub: flow.sub }); if (flow.scene) { c.scene = flow.scene; } return c; }

  // Used by js/py-course.js. kit: its helpers. opts: { code (the learner's work), task: { flow, checks }, taskId, onPass }
  function editor(mount, opts, kit) {
    const task = opts.task, flow = task.flow, box = mount.closest("[data-pc-task]"), items = box ? Array.from(box.querySelectorAll("[data-pc-check]")) : [];
    let saved = null, before = null, ready = false;
    try { saved = opts.code ? F.clean(JSON.parse(opts.code)) : null; } catch (e) { /* not a flowchart: begin again */ }
    if (saved && flow.scene) { saved.scene = flow.scene; }
    const place = el("div", "", null, mount), b = board(place, flow, saved || centre(startOf(flow), mount), function () { if (ready) { keep(); undo.hidden = true; clear(); } });

    const tools = el("div", "pc-toolbar fc-submitrow"), submit = el("button", "quiz-button pc-submit", "\u2713 Submit", tools), result = el("div", "pc-result");
    submit.type = "button";
    submit.setAttribute("data-pc-action", "");
    submit.addEventListener("click", check);
    result.hidden = true;
    result.tabIndex = -1;
    const main = tidy(place);
    main.parentNode.insertBefore(tools, main.nextSibling);
    main.parentNode.insertBefore(result, tools.nextSibling);
    const row = el("p", "pc-reset-row", null, mount), undo = el("button", "py-linkbtn", "Undo reset", row), reset = el("button", "py-linkbtn", "Reset board", row);
    undo.type = reset.type = "button";
    undo.hidden = true;
    function put(c, words) { ready = false; b.set(c); ready = true; clear(); if (words) { b.say(words); } }
    function keep(now) { opts.code = JSON.stringify(b.get()); kit.progress.code[opts.taskId] = opts.code; kit.saveProgress(!now); }
    reset.addEventListener("click", function () { before = b.get(); put(startOf(flow), "The board is back to how it started."); keep(true); undo.hidden = false; });
    undo.addEventListener("click", function () { put(before, "Your flowchart is back."); keep(true); undo.hidden = true; });

    function clear() {      // old marks do not belong to a changed flowchart
      result.hidden = true;
      items.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); const m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
    }
    function check() {
      clear();
      const got = mark(b.get(), flow, task.checks || []), first = got.find(function (r) { return r.ok === false; }), pass = got.every(function (r) { return r.ok; });
      items.forEach(function (li, k) {
        if (got[k].ok === null) { return; }
        li.classList.add(got[k].ok ? "is-pass" : "is-fail");
        if (!got[k].ok) { el("span", "pc-check-msg", got[k].message, li); }
      });
      result.hidden = false;
      result.className = "pc-result " + (pass ? "is-pass" : "is-fail");
      result.textContent = "";
      const p = el("p", null, null, result);
      el("strong", null, pass ? "Great work! " : "Not yet. ", p);
      p.appendChild(document.createTextNode(pass ? task.done || "Your flowchart does every step in the right order." : (first || { message: "Put the first mistake right, then submit again." }).message));
      if (pass && (flow.cases || []).some(function (c) { return c.in || c.name; })) {
        el("p", "fc-tested", "Submit tested it:", result);
        const list = el("ul", "fc-tests", null, result);
        flow.cases.forEach(function (c) { el("li", null, "\u2713 " + (c.in ? (c.in.map(F.showValue).join(", ") || "It") + (c.out ? " shows " + c.out.map(F.showValue).join(", ") : "") : c.name), list); });
      }
      if (!pass && first && first.id) { b.pick(first.id); }
      if (pass) { if (opts.onPass) { opts.onPass(); } if (kit.revealFinish) { kit.revealFinish(result); } } else if (kit.reveal) { kit.reveal(result, false); }
    }

    if (box) {      // the help ladder in js/py-course.js puts the solution on the board with these
      box.wdPage = {
        get: function () { return JSON.stringify(b.get()); },
        set: function (v) { put(JSON.parse(v)); keep(true); },
        solve: function () { put(solved(flow)); keep(true); }
      };
    }
    ready = true;
    if (saved) { b.say("Your saved flowchart is back from last time."); }
    return { focus: function () { place.querySelector(".fc-add").focus(); }, board: b, check: check };
  }

  /* ---------- 5. The worksheet of a section ---------- */

  // The questions of content/flowchart-course/worksheet-N.json, made by scripts/make_flowchart_worksheets.py together with the PDF files. In options and words the
  // right answer comes first. Styles: .lb-q and .lb-sheet (the Logic Gates worksheet). Answers are kept in this browser under data-key.
  function worksheet(box) {
    const q = JSON.parse(box.getAttribute("data-fa-sheet")), KEY = box.getAttribute("data-key"), items = [], ABC = "abcdefgh", calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
    let saved = null, ready = false, n = 0;
    try { saved = JSON.parse(localStorage.getItem(KEY)); } catch (e) { /* private browsing */ }
    box.textContent = "";
    const bar = el("p", "quiz-buttons lb-sheet-bar"), result = el("div", "pc-result");
    result.hidden = true;
    result.setAttribute("role", "status");
    function keep() { if (ready) { try { localStorage.setItem(KEY, JSON.stringify(items.map(function (i) { return i.get(); }))); } catch (e) { /* the answers last until the page closes */ } } }
    function part(title, cls) { el("h3", "section-divider", ++n + ". " + title, box); return el("div", "lb-q-list" + (cls ? " " + cls : ""), null, box); }
    function add(list, letter) {      // one question, with room for its tick or cross
      const row = el("div", "lb-q", null, list);
      row.id = "q" + n + letter;
      row.setAttribute("role", "group");
      row.setAttribute("aria-label", "Question " + n + letter);
      if (letter) { el("span", "lb-q-letter", letter, row); }
      const item = { box: row, name: "question " + n + letter, body: el("div", "lb-q-body", null, row), note: el("p", "lb-q-note", null, row) };
      row.classList.add("fa-q");
      item.changed = function () { row.classList.remove("is-right", "is-wrong"); item.note.textContent = ""; result.hidden = true; keep(); };
      items.push(item);
      return item;
    }
    function choices(item, options, long) {      // tap one answer. options[0] is right; they are shown from A to Z
      const set = el("div", "lb-pick" + (long ? " lb-pick--long" : ""), null, item.body), inputs = options.slice().sort().map(function (t) {
        const l = el("label", null, null, set), i = el("input", null, null, l);
        i.type = "radio"; i.name = item.box.id; i.value = t;
        i.addEventListener("change", item.changed);
        el("span", null, t, l);
        return i;
      });
      item.get = function () { return (inputs.find(function (i) { return i.checked; }) || { value: "" }).value; };
      item.set = function (v) { inputs.forEach(function (i) { i.checked = i.value === v; }); };
      item.answer = options[0];
    }
    function list(place, options, label, changed) {      // a drop-down list
      const s = el("select", "lb-select", null, place);
      s.setAttribute("aria-label", label);
      [""].concat(options).forEach(function (t) { el("option", null, t || "Choose", s).value = t; });
      s.addEventListener("change", changed);
      return s;
    }
    function selects(item, all, right) {      // a question with some lists: right or wrong as a whole
      item.get = function () { const v = all.map(function (s) { return s.value; }); return v.some(Boolean) ? v.join("|") : ""; };
      item.set = function (v) { const w = String(v).split("|"); all.forEach(function (s, k) { s.value = Array.from(s.options).some(function (o) { return o.value === w[k]; }) ? w[k] : ""; }); };
      item.answer = right.join("|");
    }

    let place;      // Section 6 of Flowcharts Advanced has no flowcharts: a part that is not in the file is left out
    if (q.symbols) {
      place = part("Name each symbol", "lb-q-list--three");
      const LOOKS = { terminator: "A shape with round ends", process: "A rectangle", subroutine: "A rectangle with a double line on the left and right", decision: "A diamond", io: "A parallelogram" };
      q.symbols.forEach(function (type, k) {
        const item = add(place, ABC[k]);
        still(el("div", null, null, item.body), { chart: { words: ["Yes", "No"], shapes: [{ id: 1, type: type, text: "", x: 200, y: 26 }], lines: [] }, name: LOOKS[type] });
        choices(item, [type].concat(q.symbols.filter(function (t) { return t !== type; })).map(function (t) { return F.NAMES[t]; }));
      });

      
    }

    place = part("Put the steps in order");
    const sort = add(place, ""), numbers = q.order.steps.map(function (t, k) { return String(k + 1); });
    el("p", "lb-story", q.order.text, sort.body);
    const table = el("div", "fa-order", null, sort.body);
    selects(sort, q.order.shown.map(function (t) { const row = el("p", null, null, table), s = list(row, numbers, "Number for: " + t, sort.changed); el("span", null, t, row); return s; }),
      q.order.shown.map(function (t) { return String(q.order.steps.indexOf(t) + 1); }));

    if (q.follow) {
      place = part("Follow the flowchart");
      still(el("div", null, null, place), q.follow);
      q.follow.asks.forEach(function (a, k) { const item = add(place, ABC[k]); el("p", "lb-story", a[0], item.body); choices(item, a[1], true); });

      
    }

    if (q.choose) {      // the best method for a job
      place = part("Choose the method");
      q.choose.forEach(function (a, k) { const item = add(place, ABC[k]); el("p", "lb-story", a[0], item.body); choices(item, a[1], true); });
    }

    place = part("Finish the sentences");
    if (q.wordsText) { el("p", "lb-story", q.wordsText, place); }
    q.words.forEach(function (w, k) {
      const item = add(place, ABC[k]), p = el("p", "lb-sum", w[0] + " ", item.body), end = el("span", "fa-keep", null, p);
      selects(item, [list(end, w[2].slice().sort(), "Choose the missing word", item.changed)], [w[2][0]]);
      (/^\w/.test(w[1]) ? p : end).appendChild(document.createTextNode((/^\w/.test(w[1]) ? " " : "") + w[1]));      // a full stop stays beside its list
    });

    if (q.gaps) {
      place = part("Finish the flowchart");
      const gaps = add(place, ""), pairs = q.gaps.right.map(function (t, k) { return "(" + (k + 1) + ")"; });
      el("p", "lb-story", q.gaps.text, gaps.body);
      still(el("div", null, null, gaps.body), q.gaps);
      const fills = el("div", "fa-order", null, gaps.body);
      selects(gaps, pairs.map(function (t) { const row = el("p", null, null, fills); el("strong", null, t, row); return list(row, q.gaps.right.concat(q.gaps.extra || []).sort(), "Words for symbol " + t, gaps.changed); }), q.gaps.right);

      
    }

    if (q.tree) {      // Flowcharts Advanced: a structure diagram with numbers in place of some words
      place = part("Finish the structure diagram");
      const item = add(place, ""), right = q.tree.right, count2 = right.map(function (t, k) { return "(" + (k + 1) + ")"; });
      el("p", "lb-story", q.tree.text, item.body);
      tree(el("div", null, null, item.body), q.tree);
      const box = el("div", "fa-order", null, item.body);
      selects(item, count2.map(function (t) { const row = el("p", null, null, box); el("strong", null, t, row); return list(row, right.concat(q.tree.extra || []).sort(), "Words for box " + t, item.changed); }), right);
    }

    if (q.draw) {
      place = part("Read the story. Draw the flowchart");
      q.draw.forEach(function (d, k) {
        const item = add(place, ABC[k]);
        el("p", "lb-story", d.text, item.body);
        const mount = el("div", null, null, item.body), b = board(mount, d.flow, startOf(d.flow), item.changed), checks = d.checks.map(function (t) { return { type: t }; });
        tidy(mount);
        item.get = function () { const c = b.get(); return c.shapes.length ? JSON.stringify(c) : ""; };
        item.set = function (v) { let c = startOf(d.flow); try { if (v) { c = F.clean(JSON.parse(v)); } } catch (e) { /* begin again */ } b.set(c); };
        item.right = function () { const bad = mark(b.get(), d.flow, checks).find(function (r) { return !r.ok; }); item.why = bad ? bad.message : ""; return !bad; };
        item.show = function () { b.set(solved(d.flow)); };
      });

      
    }

    if (q.stages) {      // the stages of a search or a sort to write, with the boxes of a lesson
      place = part("Write the stages");
      q.stages.forEach(function (d, k) {
        const item = add(place, ABC[k]);
        el("p", "lb-story", d.text, item.body);
        const task = stageTask(el("div", null, null, item.body), d.stages, item.changed);
        item.get = function () { const v = task.boxes().map(function (b) { return b.value.trim(); }); return v.some(Boolean) ? v.join("|") : ""; };
        item.set = function (v) { const w = String(v).split("|"); task.boxes().forEach(function (b, i) { b.value = w[i] || ""; }); };
        item.right = function () { const bad = task.fault(); item.why = bad ? bad.text : ""; return !bad; };
        item.show = task.show;
      });
    }

    place = part("Find the mistake");
    const last = add(place, "");
    el("p", "lb-story", q.mistake.text, last.body);
    choices(last, q.mistake.options, true);

    // Check, show the answers, start again
    function button(cls, text, fn) { const b = el("button", cls, text, bar); b.type = "button"; b.addEventListener("click", fn); return b; }
    function goodItem(i) { return i.right ? i.right() : i.get() === i.answer; }
    function note(i, good, text) { i.box.classList.toggle("is-right", good); i.box.classList.toggle("is-wrong", !good); i.note.textContent = (good ? "\u2713 " : "\u2717 ") + text; }
    function say(text, good, first) {
      result.hidden = false;
      result.className = "pc-result " + (good ? "is-pass" : "is-fail");
      result.textContent = "";
      const p = el("p", null, text + " ", result);
      if (first) {
        const a = el("a", null, "Go to " + first.name, p);
        a.href = "#" + first.box.id;
        a.addEventListener("click", function (e) { e.preventDefault(); first.box.scrollIntoView({ block: "start", behavior: calm }); });
      }
      result.scrollIntoView({ block: "nearest", behavior: calm });
    }
    button("quiz-button", "Check my answers", function () {
      const bad = items.filter(function (i) { const good = goodItem(i); note(i, good, good ? "Right" : !i.get() ? "Not answered yet" : "Not quite. " + (i.why || "Try again.")); return !good; });
      answers.hidden = !bad.length;
      say("You got " + (items.length - bad.length) + " out of " + items.length + "." + (bad.length ? " Fix the ones with a cross, then check again." : " Every answer is right. Well done!"), !bad.length, bad[0]);
    });
    const answers = button("quiz-button pdf-secondary", "Show the answers", function () { items.forEach(function (i) { if (i.show) { i.show(); } else { i.set(i.answer); } note(i, true, "Answer"); }); keep(); say("The answers are filled in. Compare them with your own work.", true); answers.hidden = true; });
    button("quiz-button pdf-secondary", "Start again", function () {
      items.forEach(function (i) { i.set(""); i.box.classList.remove("is-right", "is-wrong"); i.note.textContent = ""; });
      result.hidden = answers.hidden = true;
      keep();
      box.scrollIntoView({ block: "start", behavior: calm });
    });
    answers.hidden = true;
    box.appendChild(bar);
    box.appendChild(result);
    if (Array.isArray(saved) && saved.length === items.length) { items.forEach(function (i, k) { i.set(typeof saved[k] === "string" ? saved[k] : ""); }); }
    ready = true;
  }

  /* ---------- 5b. Structure diagrams, and parts to sort (Flowcharts Advanced) ---------- */

  function wordsAZ(list) { return list.filter(function (t, k) { return list.indexOf(t) === k; }).sort(function (a, b) { return a.toLowerCase() < b.toLowerCase() ? -1 : 1; }); }

  // The Check button, "Show the answer" after two tries, and the sentence under them. test() gives { ok, text }; show() puts the answer in
  function checker(host, test, show) {
    const place = host.parentNode, box = place.querySelector("[data-pc-feedback]") || el("div", "pc-feedback", null, place), old = box.querySelector("[data-pc-verdict]"), verdict = old || el("p", null, null, box), more = Array.from(box.children).filter(function (p) { return p !== verdict; });
    const row = el("p", "quiz-buttons", null, host), go = el("button", "quiz-button", "Check", row), answer = el("button", "quiz-button pdf-secondary", "Show the answer", row);
    let tries = 0;
    go.type = answer.type = "button";
    go.setAttribute("data-pc-action", "");
    answer.hidden = box.hidden = true;
    box.setAttribute("role", "status");
    function say(good, text) {
      box.hidden = false;
      box.classList.toggle("is-right", good);
      box.classList.toggle("is-wrong", !good);
      verdict.textContent = "";
      el("strong", null, good ? "Correct! " : "Not yet. ", verdict);
      verdict.appendChild(document.createTextNode(text));
      more.forEach(function (p) { p.hidden = !good; });      // the explanation gives the answer away
      if (good && host.faPass) { host.faPass(); }
      if (host.faKit && host.faKit.reveal) { host.faKit.reveal(box, false); }
    }
    go.addEventListener("click", function () { const r = test(); if (!r.ok) { tries++; answer.hidden = tries < 2; } else { answer.hidden = true; } say(r.ok, r.text); });
    answer.addEventListener("click", function () { show(); answer.hidden = true; say(true, "Here is the answer. Read it from the top."); });
    return { clear: function () { box.hidden = true; } };
  }

  // tree: { name, root: { t: "Cake stall", kids: [{ t: "Take the order", kids: [{ t: "Input the cakes" }] }] } }. Three levels at most: the lowest one goes under its parent, so it fits a phone.
  //   why: ["reason for the top", "for the second level", ...]   one level at a time, as grow() does for a flowchart
  //   "gap": true on a box makes it a box to fill in. extra: more words, which are wrong. Boxes with the same parent can be in any order
  function tree(host, o) {
    const gaps = [], levels = [[], [], []];
    host.textContent = "";
    host.classList.add("fa", "fa--tree");
    const pic = el("div", "ft", null, host);
    pic.setAttribute("role", "group");
    pic.setAttribute("aria-label", "Structure diagram: " + (o.name || o.root.t));
    function box(part, place, level, parent) {
      const b = el(part.gap ? "button" : "div", "ft-box" + (part.gap ? " ft-gap" : ""), part.gap ? "?" : part.t, place);
      levels[level].push(b);
      if (part.gap) { b.type = "button"; gaps.push({ box: b, want: part.t, parent: parent, kids: !!part.kids, has: "", name: "Empty box under " + parent.t }); }
      return b;
    }
    box(o.root, pic, 0, null);
    const row = el("ul", "ft-row", null, pic);
    row.style.setProperty("--n", o.root.kids.length);
    o.root.kids.forEach(function (kid) {
      const col = el("li", "ft-col", null, row);
      box(kid, col, 1, o.root);
      if (kid.kids) { const low = el("ul", "ft-leaves", null, col); kid.kids.forEach(function (leaf) { box(leaf, el("li", null, null, low), 2, kid); }); }
    });

    if (o.why) {      // one level at a time
      const now = el("div", "fa-now ft-now", null, host), title = el("p", "fa-label", "", now), words = el("p", "fa-words", "", now), bar = el("div", "fa-bar fa-bar--two", null, host), back = el("button", "fa-step", "Back", bar), next = el("button", "fa-go", "Next level", bar);
      let at = 0;
      now.setAttribute("role", "status");
      back.type = next.type = "button";
      const go = function (n) {
        at = Math.max(0, Math.min(o.why.length - 1, n));
        pic.setAttribute("data-level", at);
        levels.forEach(function (l, k) { l.forEach(function (b) { b.classList.toggle("ft-on", k === at); }); });
        title.textContent = "Level " + (at + 1) + " of " + o.why.length;
        words.textContent = o.why[at];
        back.disabled = !at;
        next.disabled = at === o.why.length - 1;
      };
      back.addEventListener("click", function () { go(at - 1); });
      next.addEventListener("click", function () { go(at + 1); });
      go(0);
      return { go: go };
    }
    if (!gaps.length) { host.classList.add("fa--still"); return {}; }

    // Boxes to fill in: tap a box, then tap its words
    let picked = null;
    el("p", "pc-tiles-label", "Tap an empty box. Then tap its words:", host);
    const list = el("ul", "pc-tiles ft-tiles", null, host), said = el("p", "visually-hidden", null, host);
    said.setAttribute("role", "status");
    const tiles = wordsAZ(gaps.map(function (g) { return g.want; }).concat(o.extra || [])).map(function (t) {
      const b = el("button", "pc-tile", t, el("li", null, null, list));
      b.type = "button";
      b.addEventListener("click", function () { if (picked) { put(picked, t); said.textContent = t + " is in the box."; pick(gaps.find(function (g) { return !g.has; }) || null); } else { said.textContent = "Tap a box first."; } });
      return b;
    });
    function pick(g) { picked = g; gaps.forEach(function (x) { x.box.classList.toggle("ft-picked", x === g); x.box.setAttribute("aria-pressed", String(x === g)); }); }
    function put(g, t) {      // each word can be used once: it leaves the box it was in
      gaps.forEach(function (x) { if (x !== g && x.has === t) { x.has = ""; } });
      g.has = t;
      draw();
      marks.clear();
    }
    function draw() {
      gaps.forEach(function (g) { g.box.textContent = g.has || "?"; g.box.setAttribute("aria-label", g.has ? g.has + ", under " + g.parent.t : g.name); g.box.classList.remove("ft-right", "ft-wrong"); });
      tiles.forEach(function (b) { b.classList.toggle("ft-used", gaps.some(function (g) { return g.has === b.textContent; })); });
    }
    gaps.forEach(function (g) { g.box.addEventListener("click", function () { pick(g); }); });
    // A box with boxes under it has only one right place. The others can change places with a box beside them
    function fits(g) { return g.has === g.want || !g.kids && gaps.some(function (x) { return x.parent === g.parent && !x.kids && x.want === g.has; }); }
    const marks = checker(host, function () {
      const empty = gaps.filter(function (g) { return !g.has; }).length, bad = gaps.filter(function (g) { return g.has && !fits(g); });
      gaps.forEach(function (g) { if (g.has) { g.box.classList.add(fits(g) ? "ft-right" : "ft-wrong"); g.box.setAttribute("aria-label", g.has + ", under " + g.parent.t + (fits(g) ? ", right" : ", not right")); } });
      return bad.length ? { ok: false, text: "\u201c" + bad[0].has + "\u201d does not belong under \u201c" + bad[0].parent.t + "\u201d." } : empty ? { ok: false, text: empty === 1 ? "One box is still empty." : empty + " boxes are still empty." } : { ok: true, text: "Every job is in the right place." };
    }, function () { gaps.forEach(function (g) { g.has = g.want; }); draw(); gaps.forEach(function (g) { g.box.classList.add("ft-right"); }); pick(null); });
    draw();
    pick(gaps[0]);
    return { gaps: gaps };
  }

  // sort: { groups: ["Input", "Process", "Output", "Storage"], items: [["The number of cakes", "Input"], ...] }. One row for each part, with one button for each group
  function sorter(host, o) {
    const id = "fs" + (++count);
    host.textContent = "";
    host.classList.add("fa-sort");
    const rows = o.items.map(function (item, n) {
      const set = el("fieldset", "fa-sortrow", null, host);
      el("legend", null, item[0], set);
      const picks = el("div", "lb-pick", null, set), row = { want: item[1], name: item[0], box: set };
      row.inputs = o.groups.map(function (g) {
        const l = el("label", null, null, picks), i = el("input", null, null, l);
        i.type = "radio"; i.name = id + "-" + n; i.value = g;
        i.addEventListener("change", function () { set.classList.remove("is-right", "is-wrong"); marks.clear(); });
        el("span", null, g, l);
        return i;
      });
      return row;
    });
    function has(r) { return (r.inputs.find(function (i) { return i.checked; }) || { value: "" }).value; }
    const marks = checker(host, function () {
      let first = null, empty = 0;
      rows.forEach(function (r) { const v = has(r), good = v === r.want; r.box.classList.toggle("is-right", good); r.box.classList.toggle("is-wrong", !!v && !good); if (!v) { empty++; } else if (!good && !first) { first = r; } });
      return first ? { ok: false, text: "Look again at \u201c" + first.name + "\u201d." } : empty ? { ok: false, text: empty === 1 ? "One part has no group yet." : empty + " parts have no group yet." } : { ok: true, text: "Every part is in the right group." };
    }, function () { rows.forEach(function (r) { r.inputs.forEach(function (i) { i.checked = i.value === r.want; }); r.box.classList.remove("is-wrong"); r.box.classList.add("is-right"); }); });
    return {};
  }
  /* ---------- 5c. The stages of a search or a sort, with number cards (Flowcharts Advanced, Section 6) ---------- */

  // stages: { method, list, name, ... }
  //   method  "binary" (binary search: needs find), "insertion" (insertion sort) or "merge" (merge sort)
  //   down    true: the list is in descending order, or must be sorted into descending order
  //   tries   [{ label: "41", find: 41 }] or [{ label: "6, 3, 8", list: [6, 3, 8] }]    one button each. A try can change any option. pick: the words before the buttons
  //   own     true: a box to type any number to find
  //   look    "lockers": the cards look like lockers
  //   quick   true: merge sort shows one step for each merge, not one step for each number (for 8 numbers)
  //   task    true: the learner writes the stages. No answers are needed here: they are worked out from the method and the list
  // The stages are worked out by stageFrames(), which also runs in Node, so the animation, the task and the tests all use the same answers.

  function commas(list) { return list.join(", "); }

  // Binary search: every check, with the part of the list that is still possible. Positions begin at 0 here. The same middle as (Low + High) DIV 2
  function halves(o) {
    const list = o.list, all = [];
    let low = 0, high = list.length - 1;
    while (low <= high) {
      const mid = Math.floor((low + high) / 2), found = list[mid] === o.find, right = o.down ? o.find < list[mid] : o.find > list[mid];
      all.push({ low: low, high: high, mid: mid, found: found, right: right });
      if (found) { break; }
      if (right) { low = mid + 1; } else { high = mid - 1; }
    }
    return all;
  }

  // Every step as data: { cards: [{ x, y, s }], groups: [{ x, n, y, t }], tag: { x, t } or null, rows, sum, text }. cards keep the order of the list.
  // s: "" , "now" (in use), "done" (sorted or found), "gone" (thrown away), "oops". rows: what a learner writes, one row for each stage. Each row is a list of groups
  function stageFrames(given, t) {
    const o = Object.assign({}, given, t || {}), list = o.list, n = list.length, out = [], rows = [];
    function add(cards, text, more) { out.push(Object.assign({ cards: cards.map(function (c) { return Object.assign({}, c); }), groups: [], tag: null, sum: [], text: text, rows: rows.map(function (r) { return r.map(function (g) { return g.slice(); }); }) }, more)); }
    const before = o.down ? function (a, b) { return a > b; } : function (a, b) { return a < b; }, word = o.down ? "larger" : "smaller";

    if (o.method === "binary") {
      const cards = list.map(function (v, i) { return { x: i, y: 0, s: "" }; }), checks = halves(o), seen = [], first = checks[0];
      rows.push([seen]);
      add(cards, "Find " + o.find + ". It can be in any of these " + n + " places.");
      checks.forEach(function (c, k) {
        const v = list[c.mid], left = c.high - c.low + 1;
        seen.push(v);
        cards[c.mid].s = "now";
        add(cards, left === 1 ? "Only one item is left: " + v + ". Compare it with " + o.find + "." : left % 2 ? (c === first ? "There are " : "Now there are ") + left + " items. The middle one is " + v + ". Compare it with " + o.find + "."
          : (c === first ? "There are " : "Now there are ") + left + " items, so two are in the middle: " + v + " and " + list[c.mid + 1] + ". Take the left one, " + v + ".", { tag: { x: c.mid, t: left === 1 ? "last one" : "middle" } });
        if (c.found) {
          cards[c.mid].s = "done";
          add(cards, "This is the value that you want. It is in place " + (c.mid + 1) + ". You needed " + (k + 1) + (k ? " checks." : " check."), { sum: [o.find + " = " + v, "Found"], tag: { x: c.mid, t: "found" } });
          return;
        }
        const from = c.right ? c.low : c.mid, to = c.right ? c.mid : c.high;
        for (let i = from; i <= to; i++) { cards[i].s = "gone"; }
        add(cards, o.find + " is " + (o.find > v ? "larger" : "smaller") + " than " + v + ", so it must come " + (c.right ? "after " : "before ") + v + ". Throw away " + v + (from === to ? "." : " and everything " + (c.right ? "before" : "after") + " it."), { sum: [o.find + (o.find > v ? " > " : " < ") + v, "Look " + (c.right ? "right" : "left")] });
      });
      if (!checks.length || !checks[checks.length - 1].found) {
        const at = list.indexOf(o.find);
        if (at >= 0) { cards[at].s = "oops"; }
        add(cards, at >= 0 ? "No items are left, so the search says: Not here. But " + o.find + " is in place " + (at + 1) + "! The list is not sorted." : "No items are left, so stop. " + o.find + " is not in the list. You needed " + checks.length + " checks.", { sum: ["Not here"], tag: at >= 0 ? { x: at, t: "here!" } : null });
      }
      return out;
    }

    if (o.method === "insertion") {      // the card in your hand is in the row on top (y 0). The list is under it (y 1)
      const cards = list.map(function (v, i) { return { x: i, y: 1, s: i ? "" : "done" }; }), hand = [0];      // hand: the sorted cards, from left to right
      const group = function (k) { return { groups: [{ x: 0, n: k, y: 1, t: "sorted" }] }; }, write = function () { rows.push([hand.map(function (i) { return list[i]; }).concat(list.slice(hand.length))]); };
      write();
      add(cards, "The first item, " + list[0] + ", is already sorted. Begin with the second item.", group(1));
      for (let k = 1; k < n; k++) {
        const v = list[k];
        let at = k;
        cards[k].y = 0; cards[k].s = "now";
        add(cards, "Take the next item: " + v + ".", group(k));
        while (at > 0 && before(v, list[hand[at - 1]])) {
          const c = hand[at - 1];
          cards[c].x++; cards[k].x--; at--;
          add(cards, v + " is " + word + " than " + list[c] + ", so " + list[c] + " moves one place to the right.", Object.assign(group(k + 1), { sum: [v + (o.down ? " > " : " < ") + list[c], "Move " + list[c]] }));
        }
        const stop = at ? list[hand[at - 1]] : null;
        hand.splice(at, 0, k);
        cards[k].y = 1; cards[k].s = "done";
        write();
        add(cards, at === k ? v + " is not " + word + " than " + stop + ". It is already in place, but still write the stage." : at ? v + " is not " + word + " than " + stop + ", so put it after " + stop + "." : "There are no more items before it, so " + v + " goes first.", Object.assign(group(k + 1), at ? { sum: [v + (v === stop ? " = " : o.down ? " < " : " > ") + stop, "Stop"] } : {}));
      }
      return out;
    }

    // Merge sort: the lists to merge are on top (y 0). The new list grows under them (y 1)
    const cards = list.map(function (v, i) { return { x: i, y: 0, s: "" }; }), val = function (i) { return list[i]; };
    let groups = [list.map(function (v, i) { return i; })], size = 1;
    const boxes = function (y) { let x = 0; return groups.map(function (g) { const b = { x: x, n: g.length, y: y }; x += g.length; return b; }); };
    add(cards, "Here are " + n + " numbers. First, split the list.", { groups: boxes(0) });
    while (size * 2 < n) { size *= 2; }
    for (; size >= 1; size /= 2) {
      const cut = [];
      groups.forEach(function (g) { for (let i = 0; i < g.length; i += size) { cut.push(g.slice(i, i + size)); } });
      groups = cut;
      if (size === 1) { rows.push(groups.map(function (g) { return g.map(val); })); }
      add(cards, size > 1 ? groups.length > 2 ? "Split each list again." : "Split the list into two lists." : "Now every number is alone. A list with one number is always sorted.", { groups: boxes(0) });
    }
    while (groups.length > 1) {
      const next = [];
      let start = 0;
      for (let g = 0; g < groups.length; g += 2) {
        const a = groups[g].slice(), b = (groups[g + 1] || []).slice(), made = [], long = a.length + b.length, names = [commas(a.map(val)), commas(b.map(val))], over = boxes(0).concat({ x: start, n: long, y: 1, t: "" });
        const move = function (i) { cards[i].x = start + made.length; cards[i].y = 1; cards[i].s = "now"; made.push(i); };
        const step = function (text, sum) { add(cards, text, { groups: over, sum: sum || [] }); made.forEach(function (i) { cards[i].s = "done"; }); };
        if (!b.length) { a.splice(0).forEach(move); step(names[0] + " has no partner, so it waits for the next stage."); }
        while (a.length && b.length) {
          const p = a[0], q = b[0], i = before(list[q], list[p]) ? b.shift() : a.shift(), other = i === p ? q : p;
          move(i);
          if (o.quick) { continue; }
          cards[other].s = "now";
          step((made.length === 1 ? "Merge " + names[0] + " and " + names[1] + ". " : "") + "Compare " + list[p] + " and " + list[q] + ". " + (list[p] === list[q] ? "They are equal, so take the first one." : list[i] + " is " + word + ", so it goes " + (made.length === 1 ? "first." : "next.")), [list[i] + (list[p] === list[q] ? " = " : o.down ? " > " : " < ") + list[other], "Take " + list[i]]);
          cards[other].s = "";
        }
        const rest = a.concat(b);
        if (rest.length) {
          rest.forEach(move);
          step(o.quick ? "Merge " + names[0] + " and " + names[1] + ". The new list is " + commas(made.map(val)) + "." : "One list is empty. So " + commas(rest.map(val)) + (rest.length > 1 ? " go" : " goes") + " to the end.");
        }
        next.push(made);
        start += long;
      }
      groups = next;
      rows.push(groups.map(function (g) { return g.map(val); }));
      cards.forEach(function (c) { c.y = 0; c.s = groups.length > 1 ? "" : "done"; });
      add(cards, groups.length > 1 ? "Now there are " + groups.length + " sorted lists. Merge them in pairs again." : "There is only one list now, so the sort is finished.", { groups: boxes(0) });
    }
    return out;
  }
  function stageRows(o) { const f = stageFrames(o); return f[f.length - 1].rows; }
  function mostChecks(n) { return Math.floor(Math.log2(n)) + 1; }

  // The first mistake in a learner's stages, or null. rows: what the learner wrote, one list of texts for each stage ("" is an empty box). { row, at, text }
  function stageFault(o, rows) {
    const right = stageRows(o), same = function (a, b) { return String(a).trim() === String(b); };
    if (o.method === "binary") {
      const checks = halves(o), mine = rows[0];
      for (let k = 0; k < mine.length; k++) {
        const c = checks[k], last = checks[k - 1];
        if (!c) {
          if (mine[k].trim() === "") { continue; }
          return { row: 0, at: k, text: "You do not need check " + (k + 1) + ". " + (last.found ? "You found " + o.find + " at check " + k + "." : "No items are left after check " + k + ".") };
        }
        if (same(mine[k], o.list[c.mid])) { continue; }
        const left = commas(o.list.slice(c.low, c.high + 1)), two = (c.high - c.low) % 2 === 1 && same(mine[k], o.list[c.mid + 1]);
        return { row: 0, at: k, text: "Check " + (k + 1) + (mine[k].trim() === "" ? " is empty. " : " is not right. ") + (two ? "Two items are in the middle. Take the left one." : !k ? "Begin with the middle of the whole list." : c.low === c.high ? "Only one item is left: " + left + "." : "These items are left: " + left + ". Check the middle one.") };
      }
      return null;
    }
    const sorted = function (l, down) { return l.every(function (v, i) { return !i || (down ? Number(l[i - 1]) >= Number(v) : Number(l[i - 1]) <= Number(v)); }); };
    for (let r = 0; r < rows.length; r++) {
      const want = [].concat.apply([], right[r + 1]), mine = rows[r], name = "Stage " + (r + 1), at = mine.findIndex(function (v, i) { return !same(v, want[i]); });
      if (at < 0) { continue; }
      const no = function (text) { return { row: r, at: at, text: name + " is not right yet. " + text }; };
      if (mine.some(function (v) { return String(v).trim() === ""; })) { return { row: r, at: at, text: name + " still has an empty box." }; }
      if (mine.slice().map(function (v) { return String(v).trim(); }).sort().join() !== o.list.map(String).sort().join()) { return no("Use every number of the list once."); }
      const way = "The order must be " + (o.down ? "descending: from the largest to the smallest." : "ascending: from the smallest to the largest.");
      if (o.method === "insertion") {
        const part = mine.slice(0, r + 2);
        return no(sorted(part, !o.down) && !sorted(part, o.down) ? way : "Take " + o.list[r + 1] + ". Put it in the right place beside " + commas(right[r][0].slice(0, r + 1)) + ". The other items stay as they are.");
      }
      let from = 0, g = 0;
      while (from + right[r + 1][g].length <= at) { from += right[r + 1][g].length; g++; }
      const part = mine.slice(from, from + right[r + 1][g].length), pair = right[r].slice(2 * g, 2 * g + 2).map(commas);
      return no(sorted(part, !o.down) && !sorted(part, o.down) ? way : "Look at list " + (g + 1) + ". " + (pair[1] ? "Merge " + pair[0] + " and " + pair[1] + "." : pair[0] + " has no partner, so it stays the same."));
    }
    return null;
  }

  const WRITTEN = { binary: "Values that you checked", insertion: "What you write down", merge: "What you write down" };
  function stages(host, o) {
    if (o.task) { return stageTask(host, o); }
    const id = "fst" + (++count), calm = window.matchMedia("(prefers-reduced-motion: reduce)"), tries = o.tries || [{}];
    let list = [], at = 0, playing = false, timer = 0, pic = null, cards = [], tag = null;
    host.textContent = "";
    host.classList.add("fa", "fs", "fs--" + o.method);
    if (o.look) { host.classList.add("fs--" + o.look); }

    const picks = el("div", "fa-picks", null, host), group = el("div", "fa-tries", null, picks), title = el("span", "fa-pick", o.pick || "Try", group);
    title.id = id;
    group.setAttribute("role", "group");
    group.setAttribute("aria-labelledby", id);
    const buttons = tries.map(function (t, k) { const b = el("button", "fa-try", t.label || "", group); b.type = "button"; b.addEventListener("click", function () { choose(t, k); play(); }); return b; });
    if (o.own) {
      const form = el("form", "fa-own", null, picks), label = el("label", "", "or", form), box = el("input", "", null, form);
      box.id = label.htmlFor = id + "-own"; box.type = "text"; box.inputMode = "numeric"; box.maxLength = 4; box.autocomplete = "off";
      box.setAttribute("aria-label", "Type any number to find");
      el("button", "fa-try", "Go", form).type = "submit";
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        const v = box.value.trim();
        if (v === "" || !isFinite(Number(v))) { words.textContent = "Type a number first, such as " + o.list[1] + "."; return; }
        box.blur();
        choose({ find: Number(v) }, -1);
        play();
      });
    }
    picks.hidden = tries.length < 2 && !o.own;

    const place = el("div", "fs-place", null, host), now = el("div", "fa-now", null, host), sum = el("p", "fa-sum", null, now), words = el("p", "fa-words", null, now);
    words.setAttribute("role", "status");
    el("p", "fa-label", WRITTEN[o.method], host);
    const paper = el("div", "fs-paper", null, host), bar = el("div", "fa-bar", null, host);
    function control(text, cls, fn) { const b = el("button", cls, text, bar); b.type = "button"; b.addEventListener("click", fn); return b; }
    const back = control("Back", "fa-step", function () { stop(); go(at - 1); }), playButton = control("Play", "fa-go", function () { if (playing) { stop(); } else { play(); } }), next = control("Next", "fa-step", function () { stop(); go(at + 1); });

    function choose(t, k) {
      stop();
      const now2 = Object.assign({}, o, t);
      list = stageFrames(now2);
      place.textContent = "";
      pic = el("div", "fs-pic", null, place);
      pic.style.setProperty("--n", now2.list.length);
      pic.setAttribute("role", "img");
      cards = now2.list.map(function (v, i) {
        if (o.method === "binary") { el("span", "fs-index", i + 1, pic).style.setProperty("--x", i); }
        const c = el("span", "fs-card", null, pic);
        el("span", "fs-face", v, c);
        return c;
      });
      tag = el("span", "fs-tag", "", pic);
      buttons.forEach(function (b, i) { b.setAttribute("aria-pressed", String(i === k)); });
      go(0);
    }
    function go(n) {
      window.clearTimeout(timer);
      at = Math.max(0, Math.min(list.length - 1, n));
      const f = list[at], last = list[list.length - 1].rows;
      pic.querySelectorAll(".fs-group").forEach(function (g) { g.remove(); });
      f.groups.forEach(function (g) {
        const b = el("span", "fs-group", null, null);
        b.style.setProperty("--x", g.x); b.style.setProperty("--y", g.y); b.style.setProperty("--w", g.n);
        if (g.t) { el("span", "fs-name", g.t, b); }
        pic.insertBefore(b, pic.firstChild);
      });
      cards.forEach(function (c, i) { const s = f.cards[i]; c.style.setProperty("--x", s.x); c.style.setProperty("--y", s.y); c.className = "fs-card" + (s.s ? " fs-" + s.s : ""); });
      tag.hidden = !f.tag;
      if (f.tag) { tag.textContent = f.tag.t; tag.style.setProperty("--x", f.tag.x); }
      pic.setAttribute("aria-label", (o.name || "Number cards") + ": " + f.cards.map(function (c, i) { return { x: c.x + 100 * c.y, t: cards[i].textContent + ({ now: " (in use)", gone: " (thrown away)", done: o.method === "binary" ? " (found)" : " (sorted)" }[c.s] || "") }; }).sort(function (a, b) { return a.x - b.x; }).map(function (c) { return c.t; }).join(", "));
      sum.textContent = "";
      f.sum.forEach(function (t, i, all) { const step = el("span", "fa-then", null, sum); if (i) { el("span", "", "\u2192 ", step).setAttribute("aria-hidden", "true"); } el("span", i === all.length - 1 ? "fa-chip fa-last" : "fa-chip", t, step); });
      words.textContent = f.text;
      // Every line of the paper is there from the start, so nothing on the page moves while it fills
      paper.textContent = "";
      last.forEach(function (r, i) { const line = el("p", i === f.rows.length - 1 && (!at || list[at - 1].rows.length < f.rows.length) ? "fs-fresh" : "", null, paper); (f.rows[i] || []).forEach(function (g, k) { if (k) { el("span", "fs-bar", "|", line); } el("span", "", g.join(o.method === "binary" ? ", " : "  "), line); }); if (!line.textContent) { line.textContent = "\u00a0"; } });
      back.disabled = !at;
      next.disabled = at === list.length - 1;
      buttonWords();
    }
    function buttonWords() { playButton.textContent = playing ? "Pause" : at === list.length - 1 ? "Play again" : "Play"; }
    function stop() { playing = false; window.clearTimeout(timer); if (list.length) { buttonWords(); } }
    function play() {
      if (at === list.length - 1) { go(0); }
      const r = host.getBoundingClientRect(), under = parseFloat(window.getComputedStyle(host).scrollMarginTop) || 0;
      if (r.top < under - 8 || r.bottom > window.innerHeight) { host.scrollIntoView({ behavior: calm.matches ? "auto" : "smooth", block: "start" }); }
      playing = true;
      buttonWords();
      (function more() { timer = window.setTimeout(function () { go(at + 1); if (at === list.length - 1) { stop(); } else { more(); } }, 900 + 32 * list[at].text.length + 400 * list[at].sum.length); })();
    }
    choose(tries[0], 0);
    return { go: go, choose: function (k) { choose(tries[k], k); }, play: play, stop: stop, frames: function () { return list; }, at: function () { return at; } };
  }

  // The task: one row of boxes for each stage. Tap the numbers, or type them
  // edited: only on a worksheet, which has its own Check button. It is called after every change
  function stageTask(host, o, edited) {
    const binary = o.method === "binary", right = stageRows(o), want = binary ? [right[0][0].slice()] : right.slice(1).map(function (r) { return [].concat.apply([], r); }), lines = [];
    if (binary) { while (want[0].length < (o.boxes || mostChecks(o.list.length))) { want[0].push(""); } }
    host.textContent = "";
    host.classList.add("fa", "fs", "fs--task");
    let picked = null;
    function row(name, groups, parent) {      // groups: how many boxes in each group
      const line = el("div", "fs-line", null, parent);
      el("p", "fs-title", name, line);
      const box = el("div", "fs-boxes", null, line);
      box.style.setProperty("--n", o.list.length);
      return { line: line, sets: groups.map(function (n) { const s = el("div", "fs-set", null, box); s.style.setProperty("--k", n); return s; }) };
    }
    if (!binary) { const first = row("Start", right[0].map(function (g) { return g.length; }), host); right[0].forEach(function (g, i) { g.forEach(function (v) { el("span", "fs-given", v, first.sets[i]); }); }); }
    want.forEach(function (w, r) {
      const made = row(binary ? "Your checks, in order" : "Stage " + (r + 1), binary ? [w.length] : right[r + 1].map(function (g) { return g.length; }), host), boxes = [];
      made.sets.forEach(function (s) {
        for (let k = Number(s.style.getPropertyValue("--k")); k > 0; k--) {
          const b = el("input", "fs-box", null, s), i = boxes.length;
          b.type = "text"; b.inputMode = "none"; b.maxLength = 4; b.autocomplete = "off";      // "none": the numbers under the boxes take the place of the phone keyboard
          b.setAttribute("aria-label", binary ? "Check " + (i + 1) : "Stage " + (r + 1) + ", place " + (i + 1));
          b.addEventListener("focus", function () { pick(b); });
          b.addEventListener("input", function () { changed(); });
          b.addEventListener("keydown", function (e) { const by = { Enter: 1, ArrowRight: 1, ArrowLeft: -1 }[e.key], all = every(), to = all[all.indexOf(b) + by]; if (by) { e.preventDefault(); if (to) { to.focus(); to.select(); } } });
          boxes.push(b);
        }
      });
      lines.push({ line: made.line, boxes: boxes });
    });
    function every() { return [].concat.apply([], lines.map(function (l) { return l.boxes; })); }
    function lineOf(b) { return lines.find(function (l) { return l.boxes.indexOf(b) >= 0; }); }

    el("p", "pc-tiles-label", binary ? "The list. Tap the values that you check, in order:" : "Tap the numbers in order, or type them:", host);
    const tray = el("ul", "pc-tiles fs-tiles", null, host);
    tray.style.setProperty("--n", o.list.length);
    const tiles = o.list.map(function (v) {
      const b = el("button", "pc-tile", v, el("li", null, null, tray));
      b.type = "button";
      b.addEventListener("click", function () {
        if (!picked) { return; }
        const other = b.classList.contains("ft-used") && lineOf(picked).boxes.find(function (x) { return x !== picked && x.value.trim() === String(v); });
        if (other) { other.value = picked.value; }      // it is in this row already: the two boxes change places
        picked.value = v;
        said.textContent = v + " is in " + picked.getAttribute("aria-label") + ".";
        changed();
        const all = every(), from = all.indexOf(picked);
        pick(all.slice(from).concat(all.slice(0, from)).find(function (x) { return !x.value; }) || picked);
      });
      return b;
    });
    const wipe = el("button", "fa-step fs-wipe", "Delete", host), said = el("p", "visually-hidden", null, host);
    wipe.type = "button";
    said.setAttribute("role", "status");
    wipe.addEventListener("click", function () {
      const all = every(), end = picked ? all.indexOf(picked) : all.length - 1;
      const b = picked && picked.value ? picked : all.slice(0, end + 1).reverse().find(function (x) { return x.value; });
      if (b) { b.value = ""; said.textContent = b.getAttribute("aria-label") + " is empty."; changed(); pick(b); }
    });

    function pick(b) {
      picked = b;
      every().forEach(function (x) { x.classList.toggle("fs-picked", x === b); });
      used();
    }
    function used() {      // a number that is in this row already is pale, once for each time it is there
      const has = picked ? lineOf(picked).boxes.filter(function (x) { return x !== picked; }).map(function (x) { return x.value.trim(); }) : [];
      tiles.forEach(function (t) { const k = has.indexOf(t.textContent); t.classList.toggle("ft-used", k >= 0); if (k >= 0) { has.splice(k, 1); } });
    }
    function clean() { lines.forEach(function (l) { l.line.classList.remove("is-right", "is-wrong"); l.boxes.forEach(function (b) { b.removeAttribute("aria-invalid"); }); }); }
    function changed() { clean(); used(); marks.clear(); }
    function values() { return lines.map(function (l) { return l.boxes.map(function (b) { return b.value; }); }); }
    function show() { lines.forEach(function (l, r) { l.boxes.forEach(function (b, i) { b.value = want[r][i]; }); }); pick(null); }
    const marks = edited ? { clear: edited } : checker(host, function () {
      const bad = stageFault(o, values());
      clean();
      lines.forEach(function (l, r) { if (!bad || r < bad.row) { l.line.classList.add("is-right"); } });
      if (!bad) { return { ok: true, text: binary ? "Every check is right." : "Every stage is right." }; }
      lines[bad.row].line.classList.add("is-wrong");
      lines[bad.row].boxes[bad.at].setAttribute("aria-invalid", "true");
      pick(lines[bad.row].boxes[bad.at]);
      return { ok: false, text: bad.text };
    }, function () { show(); lines.forEach(function (l) { l.line.classList.add("is-right"); }); });
    pick(every()[0]);
    return { boxes: every, show: show, fault: function () { return stageFault(o, values()); } };
  }

  // js/py-course.js: a "tree", "sort" or "stages" step is done when every answer is right
  function initParts(step, onPass, kit) { const host = step.querySelector("[data-fa-tree], [data-fa-sort], [data-fa-stages]"); host.faPass = onPass; host.faKit = kit; }

  /* ---------- 6. Lesson and notes pages ---------- */

  function colour(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }      // js/py-course.js asks for this: the cheat sheet has no code to colour

  // The certificate on the last lesson: type a name, then print only the certificate. The same markup and print rules as the Logic Gates course (generate.py, pc_certificate)
  function certificate(box) {
    const input = box.querySelector("[data-lc-cert-input]"), name = box.querySelector("[data-lc-cert-name]");
    try { const saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* storage may be off */ }
    });
    function cleanUp() { document.body.classList.remove("lc-print-cert"); document.querySelectorAll(".lc-print-copy").forEach(function (x) { x.remove(); }); }
    box.querySelector("[data-lc-cert-print]").addEventListener("click", function () {
      const copy = el("div", "lc-print-copy", null, document.body), cert = box.querySelector("[data-lc-cert]").cloneNode(true);
      cert.removeAttribute("data-lc-cert");
      copy.appendChild(cert);
      document.body.classList.add("lc-print-cert");
      window.print();
      window.setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }

  function begin() {
    const all = function (name, fn) { document.querySelectorAll("[data-fa-" + name + "]").forEach(function (box) { fn(box, JSON.parse(box.getAttribute("data-fa-" + name))); }); };
    all("still", still);
    all("grow", grow);
    all("tree", tree);
    all("sort", sorter);
    all("stages", stages);
    document.querySelectorAll("[data-fa-sheet]").forEach(worksheet);
    document.querySelectorAll("[data-lc-cert-box]").forEach(certificate);
    const kit = { progress: { code: {} }, saveProgress: function () { /* notes pages: nothing is saved */ }, reveal: function (e) { e.scrollIntoView({ block: "nearest" }); } };
    all("practice", function (box, task) { editor(box, { task: task, taskId: "notes" }, kit); });
    all("watch", function (box, o) {
      const player = watch(box, o), step = box.closest("[data-pc-step]");
      if (!o.wait || !step) { return; }
      box.classList.add("fa--wait");
      new MutationObserver(function (m, me) {
        if (!step.classList.contains("is-right")) { return; }
        me.disconnect();
        box.classList.remove("fa--wait");
        player.go(-1);
      }).observe(step, { attributes: true, attributeFilter: ["class"] });
    });
  }
  if (typeof document !== "undefined") { if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", begin); } else { begin(); } }


  return { frames: frames, traceRows: traceRows, watch: watch, grow: grow, still: still, mark: mark, walk: walk, chartOf: chartOf, under: under, initParts: initParts, stages: stages, stageFrames: stageFrames, stageRows: stageRows, stageFault: stageFault, editor: editor, colour: colour };
});
