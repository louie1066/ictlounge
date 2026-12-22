/* Logic Gate Simulator (content/tools/logic-gate-simulator.html).
   Build a logic circuit from input switches, gates (AND, OR, NOT, NAND, NOR, XOR) and output lamps, joined by wires.
   Tap a switch to change it between 0 and 1; wires carrying 1 turn green and lamps light up. The truth table and the
   expression for each output update as the circuit changes. A circuit can also be drawn from an expression.
   Mouse and touch both work: drag a part to move it, tap a pin and then another pin to join them with a wire.
   The 1s and 0s going into and out of each gate are shown beside its pins. The board can be zoomed, made taller
   or shown full screen, and a drop-down explains why each gate gives 1 or 0. */
(function () {
  "use strict";

  var NS = "http://www.w3.org/2000/svg";
  var LE = window.LogicExpression;          // the shared expression reader (js/logic-expression.js)
  var MAX_INPUTS = 6, MAX_PARTS = 40;
  var INPUT_NAMES = "ABCDEFGH", OUTPUT_NAMES = "XYZPQRSTUVW";
  var GATES = ["AND", "OR", "NOT", "NAND", "NOR", "XOR"];

  // Size of each kind of part (in pixels), and where its pins are, measured from its top-left corner.
  var SIZE = { in: [58, 36], out: [62, 36], gate: [74, 50] };
  function sizeOf(item) { return item.type === "in" ? SIZE.in : item.type === "out" ? SIZE.out : SIZE.gate; }
  function inPins(item) {
    if (item.type === "in") { return []; }
    if (item.type === "out") { return [[0, 18]]; }
    if (item.type === "NOT") { return [[0, 25]]; }
    return [[0, 15], [0, 35]];
  }
  function outPin(item) {
    if (item.type === "out") { return null; }
    if (item.type === "in") { return [58, 18]; }
    return [74, 25];
  }

  // Gate shapes (the standard symbols used in IGCSE papers), drawn in a 74 x 50 box.
  // Each has: body path, the x where the input wires meet the body, the x where the output leaves, and a bubble (NOT, NAND, NOR).
  var SHAPES = {
    AND:  { body: "M12 5H40A20 20 0 0 1 40 45H12Z", inX: 12, outX: 60 },
    NAND: { body: "M10 5H36A20 20 0 0 1 36 45H10Z", inX: 10, outX: 64, bubble: 60 },
    OR:   { body: "M10 5Q24 25 10 45Q42 45 62 25Q42 5 10 5Z", inX: 16, outX: 62 },
    NOR:  { body: "M8 5Q22 25 8 45Q38 45 56 25Q38 5 8 5Z", inX: 14, outX: 64, bubble: 60 },
    XOR:  { body: "M16 5Q30 25 16 45Q46 45 64 25Q46 5 16 5Z", extra: "M9 5Q23 25 9 45", inX: 14, outX: 64 },
    NOT:  { body: "M14 8L52 25L14 42Z", inX: 14, outX: 60, bubble: 56 }
  };

  function gateValue(type, a, b) {
    switch (type) {
      case "AND": return a & b;
      case "OR": return a | b;
      case "XOR": return a ^ b;
      case "NAND": return 1 - (a & b);
      case "NOR": return 1 - (a | b);
      case "NOT": return 1 - a;
    }
    return 0;
  }

  // Why a gate gives its output, in one or two short sentences. a and b are { name, value }.
  function reason(type, a, b) {
    if (type === "NOT") { return "NOT gives the opposite of its input. The input is " + a.value + ", so the output is " + (1 - a.value) + "."; }
    var ones = a.value + b.value, zero = a.value ? b : a, one = a.value ? a : b;
    var both = ones === 2 ? "Both inputs are 1" : ones === 0 ? "Both inputs are 0" : "";
    switch (type) {
      case "AND": return both ? (ones ? both + ", so the output is 1." : both + ". AND needs both to be 1, so the output is 0.")
        : "Only " + one.name + " is 1. AND needs both inputs to be 1, so the output is 0.";
      case "OR": return ones === 0 ? both + ". OR needs at least one 1, so the output is 0."
        : (both || one.name + " is 1") + ". OR needs at least one 1, so the output is 1.";
      case "XOR": return both ? both + ". XOR gives 1 only when the inputs are different, so the output is 0."
        : "The inputs are different, so XOR gives 1.";
      case "NAND": return "NAND is the opposite of AND. " + (ones === 2 ? "Both inputs are 1, so AND would give 1. NAND flips it to 0."
        : (both || zero.name + " is 0") + ", so AND would give 0. NAND flips it to 1.");
      case "NOR": return "NOR is the opposite of OR. " + (ones === 0 ? "Both inputs are 0, so OR would give 0. NOR flips it to 1."
        : (both || one.name + " is 1") + ", so OR would give 1. NOR flips it to 0.");
    }
    return "";
  }

  // The same in a few words, for the popup shown when the mouse is over a gate.
  function shortReason(type, a, b) {
    var ones = a + b, zeroMeans = ones < 2 ? "at least one input is 0" : "both inputs are 1", oneMeans = ones ? "at least one input is 1" : "both inputs are 0";
    return "Output " + gateValue(type, a, b) + " because " + (type === "NOT" ? "the input is " + a
      : type === "XOR" ? "the inputs are " + (a === b ? "the same" : "different")
      : type === "AND" || type === "NAND" ? zeroMeans : oneMeans) + ".";
  }

  function svg(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) { if (attrs.hasOwnProperty(k)) { e.setAttribute(k, attrs[k]); } }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined) { e.textContent = text; }
    return e;
  }

  function setUp(root) {
    var board = root.querySelector("[data-board]");
    var message = root.querySelector("[data-message]");
    var delButton = root.querySelector("[data-delete]");
    var exprBox = root.querySelector("[data-expression]");
    var example = root.querySelector("[data-example]");
    var results = root.querySelector("[data-results]");
    var stage = root.querySelector("[data-stage]");       // everything shown in full screen
    var frame = root.querySelector("[data-frame]");       // the box around the board; it scrolls when the board is bigger
    var zoomText = root.querySelector("[data-zoom-level]");
    var bitsChoice = root.querySelector("[data-bits]");
    var fullButton = root.querySelector("[data-full]");
    var whyBox = root.querySelector("[data-why]"), whyBody = root.querySelector("[data-why-body]");

    var items = [], wires = [], nextId = 1;
    var selected = null;       // { kind: "item" | "wire", id }
    var pending = null;        // a pin tapped first, waiting for the second: { id, pin } (pin -1 = output pin)
    var drag = null;
    var zoom = 1, autoFit = true;      // autoFit: keep the whole circuit in view until the visitor zooms
    var fitHeight = 300, chosenHeight = 0;   // board height in pixels: worked out from the circuit, or chosen with the buttons
    var lastWidth = 0;

    function find(id) { for (var i = 0; i < items.length; i++) { if (items[i].id === id) { return items[i]; } } return null; }
    function say(text, isError) { message.textContent = text || ""; message.classList.toggle("nt-error", !!isError); }

    // ---------- Working out the values ----------

    // The value (0 or 1) leaving a part. A pin with no wire counts as 0. A loop in the circuit counts as 0 and is reported.
    function valueOf(id, values, visiting) {
      var item = find(id);
      if (!item) { return 0; }
      if (item.type === "in") { return values ? values[item.name] : item.value; }
      if (visiting[id]) { visiting.loop = true; return 0; }
      visiting[id] = true;
      var inputs = inPins(item).map(function (p, i) {
        var w = wireInto(id, i);
        return w ? valueOf(w.from, values, visiting) : 0;
      });
      delete visiting[id];
      if (item.type === "out") { return inputs[0]; }
      return gateValue(item.type, inputs[0], inputs[1] || 0);
    }
    function wireInto(id, pin) {
      for (var i = 0; i < wires.length; i++) { if (wires[i].to === id && wires[i].pin === pin) { return wires[i]; } }
      return null;
    }

    // The expression a part stands for, as a tree the shared reader can write out ("?" = a pin with no wire).
    function treeOf(id, visiting) {
      var item = find(id);
      if (!item) { return { input: "?" }; }
      if (item.type === "in") { return { input: item.name }; }
      if (visiting[id]) { visiting.loop = true; return { input: "?" }; }
      visiting[id] = true;
      var kids = inPins(item).map(function (p, i) {
        var w = wireInto(id, i);
        return w ? treeOf(w.from, visiting) : { input: "?" };
      });
      delete visiting[id];
      if (item.type === "out") { return kids[0]; }
      return item.type === "NOT" ? { op: "NOT", a: kids[0] } : { op: item.type, a: kids[0], b: kids[1] };
    }

    // ---------- Drawing ----------

    // ---------- Zoom and board size ----------

    var ZOOMS = [0.25, 0.33, 0.5, 0.67, 0.8, 1, 1.25, 1.5, 2, 2.5, 3];
    function isFull() { return stage.classList.contains("lg--full"); }

    // The space the circuit needs, before zooming.
    function contentSize() {
      var w = 0, h = 0;
      items.forEach(function (it) { var s = sizeOf(it); w = Math.max(w, it.x + s[0] + 24); h = Math.max(h, it.y + s[1] + 24); });
      return { w: w, h: h };
    }

    // The board always fills its frame. Zoomed out, that gives more room for parts; zoomed in, the frame scrolls.
    function sizeBoard() {
      var c = contentSize();
      frame.style.height = isFull() ? "" : (chosenHeight || fitHeight) + "px";
      board.style.width = Math.floor(c.w * zoom) + "px";
      board.style.height = Math.floor(c.h * zoom) + "px";
      board.style.backgroundSize = 20 * zoom + "px " + 20 * zoom + "px";
      var box = board.getBoundingClientRect();
      board.setAttribute("viewBox", "0 0 " + (box.width || 320) / zoom + " " + (box.height || 300) / zoom);
      zoomText.textContent = Math.round(zoom * 100) + "%";
      root.querySelector('[data-zoom="out"]').disabled = zoom <= ZOOMS[0];
      root.querySelector('[data-zoom="in"]').disabled = zoom >= ZOOMS[ZOOMS.length - 1];
    }

    // Choose the zoom that shows the whole circuit. Full screen may enlarge it; on the page it is never above 100%.
    function fit() {
      var c = contentSize(), w = frame.clientWidth || 320;
      zoom = Math.min(isFull() ? 2 : 1, c.w ? w / c.w : 1);
      if (isFull() && c.h) { zoom = Math.min(zoom, frame.clientHeight / c.h); }
      zoom = Math.max(ZOOMS[0], zoom);
      fitHeight = Math.min(700, Math.max(300, Math.ceil(c.h * zoom)));
      autoFit = true;
    }

    // Change the zoom and keep the same spot of the circuit under the point (cx, cy) of the frame (its middle by default).
    function setZoom(z, cx, cy) {
      if (cx === undefined) { cx = frame.clientWidth / 2; cy = frame.clientHeight / 2; }
      var x = (frame.scrollLeft + cx) / zoom, y = (frame.scrollTop + cy) / zoom;
      zoom = Math.min(ZOOMS[ZOOMS.length - 1], Math.max(ZOOMS[0], z));
      autoFit = false;
      render();
      frame.scrollLeft = x * zoom - cx;
      frame.scrollTop = y * zoom - cy;
    }
    function stepZoom(up) {
      var next = ZOOMS.filter(function (z) { return up ? z > zoom + 0.01 : z < zoom - 0.01; });
      if (next.length) { setZoom(up ? next[0] : next[next.length - 1]); }
    }

    // Scroll the frame just enough to show a part (at most "limit" pixels at a time, so dragging to an edge scrolls gently).
    function reveal(it, limit) {
      var s = sizeOf(it), gap = 12;
      function shift(start, size, scroll, view) {
        var from = start * zoom - gap, to = (start + size) * zoom + gap;
        var by = to > scroll + view ? to - scroll - view : from < scroll ? from - scroll : 0;
        return Math.max(-limit, Math.min(limit, by));
      }
      frame.scrollLeft += shift(it.x, s[0], frame.scrollLeft, frame.clientWidth);
      frame.scrollTop += shift(it.y, s[1], frame.scrollTop, frame.clientHeight);
    }

    function setHeight(change) {
      chosenHeight = Math.min(1400, Math.max(240, (chosenHeight || fitHeight) + change));
      render();
    }

    // Full screen covers the page with CSS as well, because iPhones do not allow real full screen for this.
    function setFull(on) {
      stage.classList.toggle("lg--full", on);
      document.documentElement.classList.toggle("lg-no-scroll", on);
      fullButton.textContent = on ? "Exit full screen" : "Full screen";
      if (on && stage.requestFullscreen) { stage.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && document.fullscreenElement) { document.exitFullscreen().catch(function () {}); }
      frame.style.height = "";
      fit();
      render();
    }

    // ---------- Putting it on the screen ----------

    function render() {
      sizeBoard();
      board.classList.toggle("lg-wiring", !!pending);
      while (board.firstChild) { board.removeChild(board.firstChild); }

      var visiting = {};
      // Wires first, so the parts sit on top of them.
      wires.forEach(function (w) {
        var a = find(w.from), b = find(w.to);
        var p1 = outPin(a), p2 = inPins(b)[w.pin];
        var x1 = a.x + p1[0], y1 = a.y + p1[1], x2 = b.x + p2[0], y2 = b.y + p2[1];
        var dx = Math.max(30, Math.abs(x2 - x1) / 2);
        var d = "M" + x1 + " " + y1 + "C" + (x1 + dx) + " " + y1 + " " + (x2 - dx) + " " + y2 + " " + x2 + " " + y2;
        var on = valueOf(w.from, null, visiting) === 1;
        var g = svg("g", { "data-wire": w.id }, board);
        svg("path", { d: d, "class": "lg-wire-hit" }, g);
        svg("path", { d: d, "class": "lg-wire" + (on ? " lg-on" : "") + (isSelected("wire", w.id) ? " lg-selected" : "") }, g);
      });

      items.forEach(function (it) {
        var g = svg("g", { "data-item": it.id, transform: "translate(" + it.x + " " + it.y + ")",
          "class": "lg-part" + (isSelected("item", it.id) ? " lg-selected" : "") }, board);
        var s = sizeOf(it);
        if (isSelected("item", it.id)) { svg("rect", { x: -4, y: -4, width: s[0] + 8, height: s[1] + 8, rx: 6, "class": "lg-select-box" }, g); }
        if (it.type === "in") { drawSwitch(g, it); }
        else if (it.type === "out") { drawLamp(g, it, valueOf(it.id, null, visiting)); }
        else { drawGate(g, it, valueOf(it.id, null, visiting)); }
        // Pins: a small dot, with a larger invisible circle around it so it is easy to tap.
        inPins(it).forEach(function (p, i) { drawPin(g, it, i, p, wireInto(it.id, i) ? 1 : 0); });
        var o = outPin(it);
        if (o) { drawPin(g, it, -1, o, 1); }
      });
      if (visiting.loop) { say("This circuit has a loop: a wire goes back into an earlier gate. Parts in the loop are shown as 0.", true); }
      delButton.disabled = !selected;
      showResults();
      showWhy();
      showTip();
    }

    function isSelected(kind, id) { return selected && selected.kind === kind && selected.id === id; }

    function drawPin(g, it, index, p, joined) {
      var isPending = pending && pending.id === it.id && pending.pin === index;
      var pin = svg("g", { "data-pin": index, "class": "lg-pin" + (isPending ? " lg-pending" : "") + (index === -1 ? " lg-pin-out" : " lg-pin-in") }, g);
      svg("circle", { cx: p[0], cy: p[1], r: 13, "class": "lg-pin-hit" }, pin);
      svg("circle", { cx: p[0], cy: p[1], r: isPending ? 6 : 4, "class": "lg-pin-dot" + (joined ? "" : " lg-free") }, pin);
    }

    // A 1 or 0 in a small circle.
    function drawBit(parent, x, y, value) {
      var b = svg("g", { "class": "lg-bit" + (value ? " lg-on" : ""), "aria-hidden": "true" }, parent);
      svg("circle", { cx: x, cy: y, r: 8 }, b);
      svg("text", { x: x, y: y + 4 }, b).textContent = value;
      return b;
    }

    function drawSwitch(g, it) {
      svg("rect", { x: 1, y: 1, width: 56, height: 34, rx: 6, "class": "lg-switch" + (it.value ? " lg-on" : "") }, g);
      var t = svg("text", { x: 15, y: 23, "class": "lg-name" }, g); t.textContent = it.name;
      var v = svg("text", { x: 40, y: 23, "class": "lg-switch-value" + (it.value ? " lg-on" : "") }, g); v.textContent = it.value;
      g.setAttribute("tabindex", "0");
      g.setAttribute("role", "switch");
      g.setAttribute("aria-checked", it.value ? "true" : "false");
      g.setAttribute("aria-label", "Input " + it.name + ", now " + it.value + ". Press to change.");
    }

    function drawLamp(g, it, value) {
      svg("line", { x1: 0, y1: 18, x2: 6, y2: 18, "class": "lg-line" }, g);
      svg("circle", { cx: 22, cy: 18, r: 15, "class": "lg-lamp" + (value ? " lg-on" : "") }, g);
      var v = svg("text", { x: 22, y: 23, "class": "lg-lamp-value" + (value ? " lg-on" : "") }, g); v.textContent = value;
      var t = svg("text", { x: 44, y: 23, "class": "lg-name" }, g); t.textContent = it.name;
      g.setAttribute("aria-label", "Output " + it.name + " is " + value);
    }

    function drawGate(g, it, value) {
      var sh = SHAPES[it.type];
      inPins(it).forEach(function (p) { svg("line", { x1: 0, y1: p[1], x2: sh.inX, y2: p[1], "class": "lg-line" }, g); });
      svg("line", { x1: sh.outX, y1: 25, x2: 74, y2: 25, "class": "lg-line" }, g);
      if (sh.extra) { svg("path", { d: sh.extra, "class": "lg-gate-extra" }, g); }
      svg("path", { d: sh.body, "class": "lg-gate" }, g);
      if (sh.bubble) { svg("circle", { cx: sh.bubble, cy: 25, r: 4, "class": "lg-gate" }, g); }
      var t = svg("text", { x: it.type === "NOT" ? 28 : 33, y: 29, "class": "lg-gate-label" }, g);
      t.textContent = it.type;
      if (bitsChoice.checked) {
        // Beside each pin: the first input above its line, the second below, the output above.
        inPins(it).forEach(function (p, i) {
          var w = wireInto(it.id, i);
          drawBit(g, -2, i ? p[1] + 13 : p[1] - 13, w ? valueOf(w.from, null, {}) : 0);
        });
        drawBit(g, 73, 9, value);
      }
      g.setAttribute("aria-label", it.type + " gate, output " + value);
    }

    // ---------- Why each gate gives 1 or 0 ----------

    // One entry for each gate, in the order the signals reach them. Only worked out while the drop-down is open.
    function showWhy() {
      if (!whyBox.open) { return; }
      whyBody.innerHTML = "";
      var gates = items.filter(function (i) { return GATES.indexOf(i.type) !== -1; });
      if (!gates.length) { whyBody.appendChild(el("p", "nt-note", "Add a gate to see why its output is 1 or 0.")); return; }
      function depth(id, seen) {
        if (seen[id]) { return 0; }
        seen[id] = true;
        var most = 0;
        wires.forEach(function (w) { if (w.to === id) { most = Math.max(most, 1 + depth(w.from, seen)); } });
        delete seen[id];
        return most;
      }
      var order = gates.map(function (g) { return { gate: g, depth: depth(g.id, {}) }; })
        .sort(function (a, b) { return a.depth - b.depth || a.gate.y - b.gate.y; });
      var list = el("ol", "lg-why-list");
      order.forEach(function (o) {
        var g = o.gate, check = {}, missing = false;
        var tree = treeOf(g.id, check);
        var li = el("li", isSelected("item", g.id) ? "lg-why-now" : "");
        if (check.loop) {
          li.appendChild(el("strong", "", g.type + " gate"));
          li.appendChild(el("p", "", "This gate is part of a loop, so its output cannot be worked out here."));
          list.appendChild(li);
          return;
        }
        var inputs = inPins(g).map(function (p, i) {
          var w = wireInto(g.id, i);
          if (!w) { missing = true; }
          return { name: w ? LE.describe(treeOf(w.from, {}), true) : "The input with no wire", value: w ? valueOf(w.from, null, {}) : 0, wire: !!w };
        });
        var value = valueOf(g.id, null, {});
        li.appendChild(el("code", "", LE.describe(tree, false)));
        li.appendChild(document.createTextNode(" "));
        li.appendChild(el("strong", "lg-why-value" + (value ? " lg-on" : ""), "Output " + value));
        li.appendChild(el("p", "nt-note", (inputs.length > 1 ? "Inputs: " : "Input: ") + inputs.map(function (i) {
          return i.wire ? i.name + " = " + i.value : "no wire (counts as 0)";
        }).join(", ")));
        li.appendChild(el("p", "", reason(g.type, inputs[0], inputs[1])));
        list.appendChild(li);
      });
      whyBody.appendChild(el("p", "nt-note", "Tap a switch and this list changes. Tap a gate on the board to highlight it here."));
      whyBody.appendChild(list);
    }

    // ---------- Truth table and expressions ----------

    function showResults() {
      results.innerHTML = "";
      var ins = items.filter(function (i) { return i.type === "in"; }).sort(byName);
      var outs = items.filter(function (i) { return i.type === "out"; }).sort(byName);
      if (!ins.length || !outs.length) {
        results.appendChild(el("p", "nt-note", "Add at least one input and one output to see the truth table."));
        return;
      }
      var list = el("ul", "lg-expressions");
      var unjoined = false;
      outs.forEach(function (o) {
        var tree = treeOf(o.id, {});
        var text = LE.describe(tree, false);
        if (text.indexOf("?") !== -1) { unjoined = true; }
        var li = el("li");
        li.appendChild(el("code", "", o.name + " = " + text));
        list.appendChild(li);
      });
      results.appendChild(el("p", "tt-caption", "The circuit as an expression"));
      results.appendChild(list);
      if (unjoined) { results.appendChild(el("p", "nt-note", "? means a gate input with no wire. It counts as 0.")); }

      var n = ins.length, rows = Math.pow(2, n);
      var wrap = el("div", "table-wrap");
      var table = el("table", "lesson-table tt-table");
      table.setAttribute("aria-label", "Truth table for the circuit");
      var head = el("tr");
      ins.forEach(function (i) { var th = el("th", "tt-in", i.name); th.scope = "col"; head.appendChild(th); });
      outs.forEach(function (o, k) { var th = el("th", "tt-out" + (k === 0 ? " tt-first" : ""), o.name); th.scope = "col"; head.appendChild(th); });
      var thead = el("thead"); thead.appendChild(head); table.appendChild(thead);
      var tbody = el("tbody");
      var now = ins.map(function (i) { return i.value; }).join("");
      for (var r = 0; r < rows; r++) {
        var values = {}, tr = el("tr"), bits = "";
        ins.forEach(function (i, k) { values[i.name] = (r >> (n - 1 - k)) & 1; bits += values[i.name]; tr.appendChild(el("td", "tt-in", String(values[i.name]))); });
        outs.forEach(function (o, k) {
          var v = valueOf(o.id, values, {});
          tr.appendChild(el("td", "tt-out" + (k === 0 ? " tt-first" : "") + (v ? " tt-one" : ""), String(v)));
        });
        if (bits === now) { tr.className = "lg-now"; tr.setAttribute("aria-current", "true"); }
        tbody.appendChild(tr);
      }
      table.appendChild(tbody);
      wrap.appendChild(table);
      results.appendChild(el("p", "tt-caption", "Truth table"));
      results.appendChild(wrap);
      results.appendChild(el("p", "nt-note", "The highlighted row matches the switches as they are now."));
    }
    function byName(a, b) { return a.name < b.name ? -1 : a.name > b.name ? 1 : 0; }

    // ---------- Adding, joining and removing parts ----------

    function nextName(type) {
      var used = {};
      items.forEach(function (i) { if (i.name) { used[i.name] = true; } });
      var pool = type === "in" ? INPUT_NAMES : OUTPUT_NAMES;
      for (var k = 0; k < pool.length; k++) { if (!used[pool[k]]) { return pool[k]; } }
      return null;
    }

    function overlaps(x, y, s) {
      return items.some(function (it) {
        var t = sizeOf(it);
        return x < it.x + t[0] + 16 && x + s[0] + 16 > it.x && y < it.y + t[1] + 16 && y + s[1] + 16 > it.y;
      });
    }

    function add(type) {
      if (items.length >= MAX_PARTS) { say("The circuit has " + MAX_PARTS + " parts, which is the most it can take.", true); return; }
      var item = { id: nextId++, type: type, x: 0, y: 0 };
      if (type === "in" || type === "out") {
        if (type === "in" && items.filter(function (i) { return i.type === "in"; }).length >= MAX_INPUTS) {
          say("The simulator takes up to " + MAX_INPUTS + " inputs.", true); return;
        }
        item.name = nextName(type);
        if (!item.name) { say("There are no more names for outputs.", true); return; }
        if (type === "in") { item.value = 0; }
      }
      // Inputs go on the left, outputs on the right, gates in between: the first free spot from the top.
      var s = sizeOf(item), width = Math.max(frame.clientWidth || 320, contentSize().w, 300);
      var columns = type === "in" ? [16] : type === "out" ? [Math.max(width - s[0] - 16, 220)] : [];
      if (!columns.length) { for (var x = 110; x + s[0] < width - 70; x += 100) { columns.push(x); } if (!columns.length) { columns = [110]; } }
      placing:
      for (var y = 16; y < 2000; y += 58) {
        for (var c = 0; c < columns.length; c++) {
          if (!overlaps(columns[c], y, s)) { item.x = columns[c]; item.y = y; break placing; }
        }
      }
      items.push(item);
      selected = { kind: "item", id: item.id };
      pending = null;
      say(type === "in" ? "Input " + item.name + " added. Tap it to change it between 0 and 1."
        : type === "out" ? "Output " + item.name + " added. Join a wire to its pin on the left."
        : type + " gate added. Drag it where you want it, then join its pins with wires.");
      if (autoFit) { fit(); }
      render();
      reveal(item, Infinity);
    }

    // Join two pins: one output pin (-1) and one input pin. A wire already going into that input pin is replaced.
    function join(a, b) {
      var from = a.pin === -1 ? a : b, to = a.pin === -1 ? b : a;
      if (from.pin !== -1 || to.pin === -1) { say("Join an output pin (on the right of a part) to an input pin (on the left of a part).", true); return; }
      if (from.id === to.id) { say("A gate cannot be joined to itself.", true); return; }
      wires = wires.filter(function (w) { return !(w.to === to.id && w.pin === to.pin); });
      wires.push({ id: nextId++, from: from.id, to: to.id, pin: to.pin });
      say("Wire added.");
    }

    function removeSelected() {
      if (!selected) { return; }
      if (selected.kind === "wire") {
        wires = wires.filter(function (w) { return w.id !== selected.id; });
        say("Wire removed.");
      } else {
        var id = selected.id;
        items = items.filter(function (i) { return i.id !== id; });
        wires = wires.filter(function (w) { return w.from !== id && w.to !== id; });
        say("Part removed.");
      }
      selected = null;
      pending = null;
      render();
    }

    // ---------- Drawing a circuit from an expression ----------

    // "X = A AND B; Y = NOT A" gives one output for each part. Gates that appear twice are shared.
    function build(text) {
      var lines = text.split(/[;\n]/).filter(function (s) { return s.trim() !== ""; });
      if (!lines.length) { throw new LE.Problem("Type an expression, such as X = A AND B."); }
      var outputsWanted = [], inputNames = {}, outNames = {};
      lines.forEach(function (line, k) {
        var split = /=/.test(line) ? LE.splitName(line) : { name: OUTPUT_NAMES[k] || "X", expression: line };
        var tree = LE.parse(LE.tokenise(split.expression));
        if (outNames[split.name]) { throw new LE.Problem("Two outputs are called " + split.name + ". Give each output its own letter."); }
        outNames[split.name] = true;
        LE.collect(tree).inputs.forEach(function (n) { inputNames[n] = true; });
        outputsWanted.push({ name: split.name, tree: tree });
      });
      var names = Object.keys(inputNames).sort();
      names.forEach(function (n) { if (outNames[n]) { throw new LE.Problem(n + " is used as an input and as an output. Give the output a different letter, such as X."); } });
      if (names.length > MAX_INPUTS) { throw new LE.Problem("This has " + names.length + " inputs. The simulator takes up to " + MAX_INPUTS + "."); }

      // Make the parts. Each gate remembers its level: 1 for a gate fed only by inputs, one more for each gate in front.
      var newItems = [], newWires = [], id = 1, byText = {}, inputIds = {};
      names.forEach(function (n) { var it = { id: id++, type: "in", name: n, value: 0, level: 0 }; newItems.push(it); inputIds[n] = it; });
      function make(node) {
        if (node.input) { return inputIds[node.input]; }
        var key = LE.describe(node, false);
        if (byText[key]) { return byText[key]; }
        var kids = node.op === "NOT" ? [make(node.a)] : [make(node.a), make(node.b)];
        var gate = { id: id++, type: node.op, level: 1 + Math.max.apply(null, kids.map(function (k) { return k.level; })), kids: kids };
        newItems.push(gate);
        kids.forEach(function (k, pin) { newWires.push({ id: 0, from: k.id, to: gate.id, pin: pin }); });
        byText[key] = gate;
        return gate;
      }
      var outs = outputsWanted.map(function (o) {
        var src = make(o.tree);
        var lamp = { id: id++, type: "out", name: o.name, src: src };
        newItems.push(lamp);
        newWires.push({ id: 0, from: src.id, to: lamp.id, pin: 0 });
        return lamp;
      });

      // Lay it out: inputs in a column on the left, each level of gates in the next column, outputs on the right.
      // A gate sits level with the middle of the parts that feed it; parts in a column are then pushed apart so none overlap.
      var maxLevel = 0;
      newItems.forEach(function (it) { if (it.type !== "in" && it.type !== "out") { maxLevel = Math.max(maxLevel, it.level); } });
      var colW = 112, gap = 70;
      var centre = {};
      newItems.filter(function (i) { return i.type === "in"; }).forEach(function (it, k) { it.x = 16; centre[it.id] = 34 + k * gap; });
      for (var level = 1; level <= maxLevel; level++) {
        var column = newItems.filter(function (i) { return i.level === level && i.type !== "in" && i.type !== "out"; });
        column.forEach(function (g) {
          var ys = g.kids.map(function (k) { return centre[k.id]; });
          centre[g.id] = ys.reduce(function (s, v) { return s + v; }, 0) / ys.length;
          g.x = 16 + level * colW - 20;
        });
        spread(column, centre);
      }
      outs.forEach(function (o) { o.x = 16 + (maxLevel + 1) * colW - 20; centre[o.id] = centre[o.src.id]; });
      spread(outs, centre);
      newItems.forEach(function (it) {
        it.y = Math.round(centre[it.id] - sizeOf(it)[1] / 2);
        delete it.level; delete it.kids; delete it.src;
      });
      // Make sure nothing sits above the top edge.
      var top = Math.min.apply(null, newItems.map(function (i) { return i.y; }));
      if (top < 12) { newItems.forEach(function (i) { i.y += 12 - top; }); }
      newWires.forEach(function (w) { w.id = id++; });

      items = newItems; wires = newWires; nextId = id; selected = null; pending = null;
    }

    function spread(column, centre) {
      column.sort(function (a, b) { return centre[a.id] - centre[b.id]; });
      for (var k = 1; k < column.length; k++) {
        var min = centre[column[k - 1].id] + 70;
        if (centre[column[k].id] < min) { centre[column[k].id] = min; }
      }
    }

    function buildFromBox() {
      try {
        build(exprBox.value);
        say("Circuit drawn. Tap the switches to try every input.");
        fit();
        render();
      } catch (err) {
        if (err instanceof LE.Problem) { say(err.text, true); return; }
        throw err;
      }
    }

    // ---------- Popup when the mouse is over a gate (never for touch) ----------

    var tip = el("div", "lg-tip"), tipGate = null;
    tip.hidden = true;
    tip.setAttribute("aria-hidden", "true");   // the drop-down under the board gives the same information to screen readers
    stage.appendChild(tip);

    function showTip() {
      var g = tipGate && find(tipGate), box = g && board.querySelector('[data-item="' + g.id + '"] .lg-gate');
      tip.hidden = !box || !!(drag && drag.moved);
      if (tip.hidden) { return; }
      var check = {};
      treeOf(g.id, check);
      var v = inPins(g).map(function (p, i) { var w = wireInto(g.id, i); return w ? valueOf(w.from, null, {}) : 0; });
      tip.textContent = check.loop ? "This gate is part of a loop." : shortReason(g.type, v[0], v[1] || 0);
      // Above the gate, or below it when there is no room; always inside the window.
      var r = box.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
      var above = r.top - h - 14;
      tip.style.left = Math.max(8, Math.min(document.documentElement.clientWidth - w - 8, r.left + r.width / 2 - w / 2)) + "px";
      tip.style.top = (above > 8 ? above : r.bottom + 14) + "px";
    }
    function hideTip() { tipGate = null; tip.hidden = true; }

    board.addEventListener("pointerover", function (evt) {
      if (evt.pointerType !== "mouse" || drag) { return; }
      var itemEl = evt.target.closest("[data-item]"), it = itemEl && find(Number(itemEl.getAttribute("data-item")));
      if (it && GATES.indexOf(it.type) !== -1) { tipGate = it.id; showTip(); } else { hideTip(); }
    });
    board.addEventListener("pointerleave", function () { if (!drag) { hideTip(); } });
    frame.addEventListener("scroll", hideTip);
    window.addEventListener("scroll", hideTip, { passive: true });
    document.addEventListener("keydown", function (evt) { if (evt.key === "Escape") { hideTip(); } });

    // ---------- Mouse and touch ----------

    function point(evt) {
      var pt = board.createSVGPoint();
      pt.x = evt.clientX; pt.y = evt.clientY;
      return pt.matrixTransform(board.getScreenCTM().inverse());
    }

    board.addEventListener("pointerdown", function (evt) {
      if (evt.button !== undefined && evt.button > 0) { return; }
      var pinEl = evt.target.closest("[data-pin]");
      var itemEl = evt.target.closest("[data-item]");
      var wireEl = evt.target.closest("[data-wire]");
      var p = point(evt);
      if (pinEl && itemEl) {
        drag = { pin: { id: Number(itemEl.getAttribute("data-item")), pin: Number(pinEl.getAttribute("data-pin")) }, sx: p.x, sy: p.y };
      } else if (itemEl) {
        var it = find(Number(itemEl.getAttribute("data-item")));
        drag = { item: it, sx: p.x, sy: p.y, ox: it.x, oy: it.y, moved: false };
      } else if (wireEl) {
        drag = { wire: Number(wireEl.getAttribute("data-wire")), sx: p.x, sy: p.y };
      } else {
        drag = { empty: true, sx: p.x, sy: p.y };
        if (evt.pointerType !== "mouse") { return; }   // a finger on the background scrolls the board or the page by itself
        drag.pan = { x: evt.clientX, y: evt.clientY, left: frame.scrollLeft, top: frame.scrollTop };
      }
      board.setPointerCapture(evt.pointerId);
      evt.preventDefault();
    });

    board.addEventListener("pointermove", function (evt) {
      if (drag && drag.pan) {   // the mouse drags the background: move around a zoomed-in board
        frame.scrollLeft = drag.pan.left - (evt.clientX - drag.pan.x);
        frame.scrollTop = drag.pan.top - (evt.clientY - drag.pan.y);
        return;
      }
      if (!drag || !drag.item) { return; }
      var p = point(evt);
      var dx = p.x - drag.sx, dy = p.y - drag.sy;
      if (!drag.moved && Math.abs(dx) + Math.abs(dy) < 6) { return; }   // a small wobble is still a tap
      drag.moved = true;
      drag.item.x = Math.max(4, Math.round(drag.ox + dx));
      drag.item.y = Math.max(4, Math.round(drag.oy + dy));
      render();
      reveal(drag.item, 10);
    });

    board.addEventListener("pointerup", function () {
      var d = drag;
      drag = null;
      if (!d) { return; }
      if (d.pin) {
        if (!pending) {
          pending = d.pin;
          say(d.pin.pin === -1 ? "Now tap an input pin (on the left of a gate or lamp) to join the wire."
            : "Now tap an output pin (on the right of a switch or gate) to join the wire.");
        } else if (pending.id === d.pin.id && pending.pin === d.pin.pin) {
          pending = null; say("Wire cancelled.");
        } else { join(pending, d.pin); pending = null; }
      } else if (d.item) {
        if (!d.moved) {
          if (d.item.type === "in") { d.item.value = 1 - d.item.value; say(""); }
          selected = { kind: "item", id: d.item.id };
        }
      } else if (d.wire) {
        selected = { kind: "wire", id: d.wire };
        say("Wire selected. Press Delete to remove it.");
      } else if (d.empty) {
        selected = null;
        if (pending) { pending = null; say("Wire cancelled."); }
      }
      render();
    });
    board.addEventListener("pointercancel", function () { drag = null; });

    // Keyboard: Enter or Space changes a focused switch; Delete removes the selected part or wire.
    board.addEventListener("keydown", function (evt) {
      var itemEl = evt.target.closest && evt.target.closest("[data-item]");
      if ((evt.key === "Enter" || evt.key === " ") && itemEl) {
        var it = find(Number(itemEl.getAttribute("data-item")));
        if (it && it.type === "in") {
          evt.preventDefault();
          it.value = 1 - it.value;
          render();
          var again = board.querySelector('[data-item="' + it.id + '"]');
          if (again) { again.focus(); }
        }
      } else if ((evt.key === "Delete" || evt.key === "Backspace") && selected) {
        evt.preventDefault();
        removeSelected();
      }
    });

    // ---------- Buttons ----------

    root.querySelectorAll("[data-add]").forEach(function (b) {
      b.addEventListener("click", function () { add(b.getAttribute("data-add")); });
    });
    delButton.addEventListener("click", removeSelected);
    root.querySelector("[data-clear]").addEventListener("click", function () {
      items = []; wires = []; selected = null; pending = null;
      say("The board is empty. Add inputs, gates and outputs, or draw a circuit from an expression.");
      fit();
      render();
    });
    root.querySelector("[data-build]").addEventListener("click", buildFromBox);
    exprBox.addEventListener("keydown", function (evt) { if (evt.key === "Enter") { evt.preventDefault(); buildFromBox(); } });
    example.addEventListener("change", function () {
      if (!example.value) { return; }
      exprBox.value = example.value;
      buildFromBox();
      example.value = "";
    });
    root.querySelectorAll("[data-zoom]").forEach(function (b) {
      b.addEventListener("click", function () {
        var what = b.getAttribute("data-zoom");
        if (what === "fit") { fit(); render(); frame.scrollLeft = 0; frame.scrollTop = 0; } else { stepZoom(what === "in"); }
      });
    });
    root.querySelectorAll("[data-height]").forEach(function (b) {
      b.addEventListener("click", function () { setHeight(Number(b.getAttribute("data-height"))); });
    });
    fullButton.addEventListener("click", function () { setFull(!isFull()); });
    document.addEventListener("fullscreenchange", function () {
      if (!document.fullscreenElement && isFull()) { setFull(false); } else if (isFull()) { fit(); render(); }
    });
    document.addEventListener("keydown", function (evt) {
      if (evt.key === "Escape" && isFull() && !document.fullscreenElement) { setFull(false); }
    });
    // Ctrl + mouse wheel (or a pinch on a laptop touchpad) zooms at the pointer.
    frame.addEventListener("wheel", function (evt) {
      if (!evt.ctrlKey) { return; }
      evt.preventDefault();
      var box = frame.getBoundingClientRect();
      setZoom(zoom * Math.exp(-Math.max(-50, Math.min(50, evt.deltaY)) / 200), evt.clientX - box.left, evt.clientY - box.top);
    }, { passive: false });
    bitsChoice.addEventListener("change", render);
    whyBox.addEventListener("toggle", showWhy);
    // Fit the circuit again when the frame changes width (turning a phone, leaving full screen), unless the visitor has zoomed.
    function widthChanged() {
      if (frame.offsetWidth === lastWidth) { return; }
      lastWidth = frame.offsetWidth;
      if (autoFit) { fit(); }
      render();
    }
    if (window.ResizeObserver) { new ResizeObserver(widthChanged).observe(frame); } else { window.addEventListener("resize", widthChanged); }


    buildFromBox();   // start with the example already in the box
  }

  // The gate symbols in the "What each gate does" drop-down use the same shapes as the board.
  document.querySelectorAll("[data-gate-symbol]").forEach(function (box) {
    var type = box.getAttribute("data-gate-symbol"), sh = SHAPES[type];
    inPins({ type: type }).forEach(function (p) { svg("line", { x1: 0, y1: p[1], x2: sh.inX, y2: p[1], "class": "lg-line" }, box); });
    svg("line", { x1: sh.outX, y1: 25, x2: 74, y2: 25, "class": "lg-line" }, box);
    if (sh.extra) { svg("path", { d: sh.extra, "class": "lg-gate-extra" }, box); }
    svg("path", { d: sh.body, "class": "lg-gate" }, box);
    if (sh.bubble) { svg("circle", { cx: sh.bubble, cy: 25, r: 4, "class": "lg-gate" }, box); }
  });

  document.querySelectorAll("[data-logicgates]").forEach(function (root) {
    if (!window.LogicExpression) { return; }
    root.hidden = false;
    setUp(root);
  });
})();
