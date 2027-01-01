/* Circuit Bench for Electronics Basic (electronics-course/ pages): build a battery circuit, switch it on and measure it.
   Load js/circuit-solve.js first: it works out the volts and amps. This file draws the board and handles taps, drags and keys.
   Buttons and boxes use the same classes as the Logic Gates board (.lb-..., .quiz-button), so that the two look alike. Styles: css/circuit-bench.css.

   var bench = CircuitBench.make(element, options)
     board    "loose" (parts joined with wires) or "breadboard"
     cols, rows   size: holes across (breadboard, 15), or squares (loose, 14 x 12)
     parts    the buttons: ["resistor", "led", ...]. See KINDS
     values   { resistor: [470, 1000], capacitor: [100], led: ["red"] }: the choices for a selected part
     meter    true shows the multimeter. "modes": ["V", "mA", "ohm"]
     numbers  true shows the volts and milliamps of a selected part
     start    the circuit at the beginning (as get() returns it). Reset goes back to it
     circuit  the learner's saved circuit, shown in place of start
     tip      the text over the board at the beginning
     onChange called after each change: onChange(bench, what). what is "reset", "undo" or "turn" after those buttons
     onState  called after each drawing of the board, with bench.state(): what is picked, held, half done and switched on
   bench.get(), bench.set(circuit), bench.sim (the solver), bench.list() (what the solver gets), bench.node("h:3,5") (the name of the joined holes),
   bench.nodes("R1") (the same for each leg), bench.title("R1")
   bench.hint([...]) shows where to tap: a point ("h:3,5", "p:B1:0"), a part or wire ("S1"), "probe0", "add:led", or a button: "do:sound", "do:turn",
   "do:delete", "do:undo", "do:symbols", "do:V", "do:mA", "do:ohm", or "value:470": that value, when its part is selected

   A circuit is data: { parts: [{ id, type, x, y, turn, value, on }], wires: [{ id, a, b, color }], probes: [red, black], mode }.
     x, y   the place of the first leg, in squares. turn: quarter turns, 0 to 3. value: ohms, microfarads or a colour
     a, b and the probes are points: "h:3,5" = the hole in column 3, row 5. "p:R1:0" = leg 0 of part R1
   Breadboard rows: 0 and 1 = top rails + and -, 3 to 7 = j to f, 10 to 14 = e to a, 16 and 17 = bottom rails + and -. The battery sits below.

   Parts of this file: 1. The kinds of part  2. Points and joins  3. The solver's list  4. Drawing parts  5. The bench: drawing  6. Taps, drags and keys
   7. Running: light, sound, time and the meter */
(function () {
  "use strict";

  var U = 24, NS = "http://www.w3.org/2000/svg", LETTERS = { 3: "j", 4: "i", 5: "h", 6: "g", 7: "f", 10: "e", 11: "d", 12: "c", 13: "b", 14: "a" };
  var WIRES = { red: "#d62828", black: "#30343b", blue: "#1f6fd6", green: "#1a8a3a", orange: "#d9730d", purple: "#8438c9" }, CYCLE = ["blue", "green", "orange", "purple"];
  var LEDS = { red: ["#ff3b30", 2], yellow: ["#ffc400", 2], green: ["#22c55e", 2.1] };
  var BANDS = ["#1d1d1d", "#7b4a21", "#d62828", "#f07f13", "#f2cf1d", "#2c9c3f", "#2456c9", "#8438c9", "#8a8f98", "#fafafa"];

  /* ---------- 1. The kinds of part ---------- */
  // legs: where the legs are when loose. bb: on the breadboard. names: what each leg is called. box: room round the legs (left, top, right, bottom) when loose
  var KINDS = {
    battery: { name: "Battery", legs: [[0, 0], [4, 0]], bb: [[0, 0], [2, 0]], names: ["plus", "minus"], box: [0.6, 1.2, 0.6, 1.2] },
    buzzer: { name: "Buzzer", legs: [[0, 0], [4, 0]], bb: [[0, 0], [3, 0]], names: ["plus", "minus"], box: [0.5, 1.3, 0.5, 1.3] },
    resistor: { name: "Resistor", legs: [[0, 0], [4, 0]], bb: [[0, 0], [4, 0]], names: ["leg 1", "leg 2"], box: [0.5, 0.6, 0.5, 0.6], value: 470 },
    led: { name: "LED", legs: [[0, 0], [2, 0]], bb: [[0, 0], [1, 0]], names: ["long leg, plus", "short leg, minus"], box: [0.5, 2, 0.5, 0.5], value: "red" },
    diode: { name: "Diode", legs: [[0, 0], [4, 0]], bb: [[0, 0], [3, 0]], names: ["plus end", "stripe end"], box: [0.5, 0.6, 0.5, 0.6] },
    capacitor: { name: "Capacitor", legs: [[0, 0], [2, 0]], bb: [[0, 0], [1, 0]], names: ["plus leg", "minus leg, stripe"], box: [0.5, 2.4, 0.5, 0.5], value: 1000 },
    "switch": { name: "Switch", legs: [[0, 0], [3, 0]], names: ["leg 1", "leg 2"], box: [0.5, 1.2, 0.5, 0.6] },
    button: { name: "Push button", legs: [[0, 0], [3, 0]], bb: [[0, 0], [2, 0], [0, 3], [2, 3]], names: ["leg 1", "leg 2", "leg 3", "leg 4"], box: [0.5, 1.1, 0.5, 1.1] },
    slide: { name: "Slide switch", legs: [[0, 0], [2, 0], [4, 0]], bb: [[0, 0], [1, 0], [2, 0]], names: ["left leg", "middle leg", "right leg"], box: [0.5, 1.2, 0.5, 0.6] },
    npn: { name: "Transistor", legs: [[0, 0], [2, 0], [4, 0]], bb: [[0, 0], [1, 0], [2, 0]], names: ["emitter", "base", "collector"], box: [0.5, 2.2, 0.5, 0.6] },
    touch: { name: "Touch pad", legs: [[0, 0], [3, 0]], bb: [[0, 0], [3, 0]], names: ["pad 1", "pad 2"], box: [0.5, 1.1, 0.5, 0.6] },
    thing: { name: "Test object", legs: [[0, 0], [4, 0]], names: ["end 1", "end 2"], box: [0.5, 0.9, 0.5, 0.9] }
  };
  var CHOICES = { resistor: [470, 1000, 4700, 10000], capacitor: [100, 470, 1000], led: ["red", "yellow", "green"] };
  var LETTER = { battery: "B", buzzer: "Z", resistor: "R", led: "D", diode: "P", capacitor: "C", "switch": "S", button: "K", slide: "L", npn: "T", touch: "F", thing: "O" };
  var BODY = { resistor: [-26, -12, 52, 24], diode: [-20, -12, 40, 24], thing: [-36, -16, 72, 32], battery: [-36, -22, 72, 44], buzzer: [-24, -24, 48, 48], led: [-13, -48, 26, 34], capacitor: [-15, -54, 30, 44],
    "switch": [-33, -26, 66, 40], button: [-24, -24, 48, 48], touch: [-27, -15, 54, 30], npn: [-18, -48, 36, 34] };
  function pressed(p) { return p.type === "button" || p.type === "touch"; }   // works only while it is held
  function finger(n) { return n ? Math.round(2e6 * Math.pow(0.05, n / 100)) : 1e12; }   // a light touch is about 2 megohms, a firm one 100 kilohms. No finger: no path

  // The first one that applies is shown
  var WARN = [
    ["meter-fuse", "Stop! On mA, the meter is like a plain wire. Straight across the battery it blows its fuse. Put it into the loop."],
    ["led-burn", "Too much current! This LED burns out. It needs a resistor in its loop."],
    ["short", "Stop! This is a short circuit. The current goes straight round, and the battery gets very hot. Take out a wire."],
    ["ohm-live", "Take the battery out before you measure ohms."],
    ["cap-reverse", "The capacitor is the wrong way round. It can get hot and burst. Turn it round."],
    ["hot", "This resistor gets too hot. Use one with more ohms."],
    ["led-high", "This LED gets more than 20 mA. It will not last long. Use a resistor with more ohms."]
  ];
  function warnText(list) { var w = WARN.filter(function (x) { return list.some(function (y) { return y.kind === x[0]; }); })[0]; return w ? w[1] : ""; }

  function s(tag, attrs, parent, text) {
    var e = document.createElementNS(NS, tag), k;
    for (k in attrs) { if (attrs[k] != null) { e.setAttribute(k, attrs[k]); } }
    if (text != null) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function el(tag, cls, text, parent) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function button(cls, text, fn, parent) { var b = el("button", cls, text, parent); b.type = "button"; b.addEventListener("click", fn); return b; }
  function ohms(v) { return v >= 1000 ? v / 1000 + " kΩ" : v + " Ω"; }
  function short(v) { var a = Math.abs(v); return a < 0.005 ? "0.00" : a < 100 ? v.toFixed(a < 10 ? 2 : 1) : v.toFixed(0); }
  function valueText(type, v) { return type === "resistor" ? ohms(v) : type === "capacitor" ? v + " µF" : v; }
  function title(p) { var n = KINDS[p.type].name; return p.type === "thing" ? p.name : p.type === "led" ? p.value.charAt(0).toUpperCase() + p.value.slice(1) + " LED" : KINDS[p.type].value ? n + " " + valueText(p.type, p.value) : n; }
  function calm() { return window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches; }

  function make(mount, o) {
    var bread = o.board === "breadboard", cols = o.cols || (bread ? 15 : 14), rows = bread ? 22 : o.rows || 12;
    var c, undo = [], picked = null, pending = null, cursor = null, drag = null, held = null, symbols = false, sound = false, zoom = 1, message = "", bad = false;
    var sim = window.CircuitSolve.create([]), refs = {}, fresh = clean(o.start), hints = [], touch = 0;   // touch: how firmly the finger slider presses, 0 to 100

    function clean(x) { x = JSON.parse(JSON.stringify(x || {})); return { parts: x.parts || [], wires: x.wires || [], probes: x.probes || [null, null], mode: x.mode || (o.modes || ["V"])[0] }; }
    c = clean(o.circuit || fresh);

    /* ---------- 2. Points and joins ---------- */
    function find(id) { return c.parts.filter(function (p) { return p.id === id; })[0] || null; }
    function off(p) { return bread && p.type === "battery"; }   // the battery is beside the breadboard, not in it
    function legsAt(type, x, y, turn) {
      return (bread ? KINDS[type].bb : KINDS[type].legs).map(function (l) {
        var a = l[0], b = l[1], t = turn || 0, k;
        while (t-- > 0) { k = a; a = -b; b = k; }
        return [x + a, y + b];
      });
    }
    function legs(p) { return legsAt(p.type, p.x, p.y, p.turn); }
    function isHole(x, y) { return bread && x >= 1 && x <= cols && (y === 0 || y === 1 || LETTERS[y] || y === 16 || y === 17); }
    function place(ref) {   // where a point is, in squares
      var a = ref.split(":"), p;
      if (a[0] === "h") { return a[1].split(",").map(Number); }
      p = find(a[1]);
      return p ? legs(p)[Number(a[2])] : null;
    }
    function group(ref) {   // points with the same name are joined under the board
      if (ref.charAt(0) === "p") { return ref; }
      var a = place(ref), x = a[0], y = a[1];
      return y < 2 ? "top" + y : y > 15 ? "bottom" + y : (y < 9 ? "up" : "low") + x;
    }
    function legRef(p, k) { var l = legs(p)[k]; return bread && !off(p) ? "h:" + l[0] + "," + l[1] : "p:" + p.id + ":" + k; }
    function pointName(ref) {
      var a = ref.split(":"), p, xy;
      if (a[0] === "p") { p = find(a[1]); return title(p) + ", " + KINDS[p.type].names[Number(a[2])]; }
      xy = place(ref);
      return LETTERS[xy[1]] ? "hole " + LETTERS[xy[1]] + xy[0] : (xy[1] < 2 ? "top " : "bottom ") + (xy[1] % 16 ? "minus" : "plus") + " rail, hole " + xy[0];
    }
    function points() {   // every point a wire can go to
      var out = [], x, y;
      c.parts.forEach(function (p) { if (!bread || off(p)) { legs(p).forEach(function (l, k) { out.push("p:" + p.id + ":" + k); }); } });
      if (bread) { for (y = 0; y < 18; y++) { for (x = 1; x <= cols; x++) { if (isHole(x, y)) { out.push("h:" + x + "," + y); } } } }
      return out;
    }
    function user(ref) {   // the part in a hole ({ part }) or the wire ({ wire }), if there is one
      var a = place(ref).join(), hit = null;
      c.parts.forEach(function (p) { if (!off(p) && legs(p).some(function (l) { return l.join() === a; })) { hit = { part: p }; } });
      c.wires.forEach(function (w) { if (w.a === ref || w.b === ref) { hit = { wire: w }; } });
      return hit;
    }
    function nearest(at, far, not) {
      var best = null, d = far;
      points().forEach(function (r) { var q = place(r), e = Math.hypot(q[0] - at[0], q[1] - at[1]); if (r !== not && e < d) { d = e; best = r; } });
      return best;
    }

    function holeAt(at, far) {   // the hole nearest to a tap
      var x = Math.max(1, Math.min(cols, Math.round(at[0]))), best = null, d = far, y, e;
      for (y = 0; y < 18; y++) { e = Math.hypot(x - at[0], y - at[1]); if (isHole(x, y) && e < d) { d = e; best = "h:" + x + "," + y; } }
      return best;
    }
    function legAt(at) {   // the leg under a tap: { part, point }
      var hit = null;
      c.parts.forEach(function (p) { if (!off(p)) { legs(p).forEach(function (l) { if (Math.abs(l[0] - at[0]) <= 0.5 && Math.abs(l[1] - at[1]) <= 0.5) { hit = { part: p, point: "h:" + l.join() }; } }); } });
      return hit;
    }
    function freeIn(ref) {   // the nearest free hole that is joined to this one, or null
      var a = place(ref), best = null, d = 1e9;
      points().forEach(function (r) {
        if (r.charAt(0) !== "h" || group(r) !== group(ref) || user(r)) { return; }
        var q = place(r), e = Math.hypot(q[0] - a[0], q[1] - a[1]) + (covered(q) ? 50 : 0);   // a hole that can be seen comes first
        if (e < d) { d = e; best = r; }
      });
      return best;
    }
    function covered(q) {   // is this hole under the picture of a part?
      return Object.keys(refs).some(function (id) {
        var b = refs[id].box; if (!b) { return false; }
        var p = board.createSVGPoint(); p.x = q[0] * U; p.y = q[1] * U; p = p.matrixTransform(board.getScreenCTM()).matrixTransform(b.getScreenCTM().inverse());
        return p.x > +b.getAttribute("x") && p.x < +b.getAttribute("x") + +b.getAttribute("width") && p.y > +b.getAttribute("y") && p.y < +b.getAttribute("y") + +b.getAttribute("height");
      });
    }
    function landing(p, x, y) {   // the place nearest to x, y where the part fits
      var best = null, d = 5, cx = Math.round(x), cy = Math.round(y), i, j, e;
      for (i = cx - 4; i <= cx + 4; i++) { for (j = cy - 4; j <= cy + 4; j++) { e = Math.hypot(i - x, j - y); if (e < d && fits(p, i, j, p.turn)) { d = e; best = [i, j]; } } }
      return best;
    }

    function boxOf(type, l, turn) {
      var b = KINDS[type].box, xs = l.map(function (q) { return q[0]; }), ys = l.map(function (q) { return q[1]; }), t = turn || 0, k;
      b = b.slice();
      if (t % 2) { k = Math.max(b[1], b[3]); b = [k, b[0], k, b[2]]; }
      return [Math.min.apply(null, xs) - b[0], Math.min.apply(null, ys) - b[1], Math.max.apply(null, xs) + b[2], Math.max.apply(null, ys) + b[3]];
    }
    function fits(p, x, y, turn, roomy) {   // can the part go here? roomy: its holes must also not be joined to anything yet
      var l = legsAt(p.type, x, y, turn), others = c.parts.filter(function (q) { return q !== p && !off(q); });
      if (bread) {
        return l.every(function (h) {
          var ref = "h:" + h[0] + "," + h[1], u = isHole(h[0], h[1]) && user(ref);
          if (!isHole(h[0], h[1]) || (u && u.part !== p)) { return false; }
          return !roomy || (LETTERS[h[1]] && !others.some(function (q) { return legs(q).some(function (m) { return group("h:" + m.join()) === group(ref); }); })
            && !c.wires.some(function (w) { return [w.a, w.b].some(function (r) { return group(r) === group(ref); }); }));
        }) && (p.type !== "button" || (y === 7 && !turn));   // a real push button sits over the gap in the middle
      }
      var b = boxOf(p.type, l, turn);
      return b[0] >= 0 && b[1] >= 0 && b[2] <= cols && b[3] <= rows && !others.some(function (q) {
        var e = boxOf(q.type, legs(q), q.turn);
        return b[0] < e[2] && b[2] > e[0] && b[1] < e[3] && b[3] > e[1];
      });
    }
    function freeSpot(p) {
      var order = bread ? [5, 12, 4, 6, 11, 13, 3, 7, 10, 14] : [], tight, k, x, y;
      if (!bread) { for (y = 1; y < rows; y++) { order.push(y); } }
      if (p.type === "button" && bread) { order = [7]; }
      for (tight = 0; tight < (bread ? 2 : 1); tight++) {
        for (k = 0; k < order.length; k++) { for (x = 1; x <= cols; x++) { if (fits(p, x, order[k], 0, bread && !tight)) { return [x, order[k]]; } } }
      }
      return null;
    }

    /* ---------- 3. The solver's list ---------- */
    function solverParts() {
      var out = c.wires.map(function (w) { return { id: w.id, type: "wire", a: group(w.a), b: group(w.b) }; });
      c.parts.forEach(function (p) {
        var n = legs(p).map(function (l, k) { return group(legRef(p, k)); }), down = held === p.id;
        function add(t, a, b, more) { var q = { id: p.id, type: t, a: a, b: b, part: p.id, of: p.type }, k; for (k in more) { q[k] = more[k]; } out.push(q); }
        if (p.type === "resistor") { add("resistor", n[0], n[1], { ohms: p.value }); }
        else if (p.type === "thing") { add("resistor", n[0], n[1], { ohms: p.value }); }
        else if (p.type === "led") { add("led", n[0], n[1], { vf: LEDS[p.value][1] }); }
        else if (p.type === "capacitor") { add("capacitor", n[0], n[1], { uF: p.value }); }
        else if (p.type === "switch") { add("switch", n[0], n[1], { closed: !!p.on }); }
        else if (p.type === "slide") { add("switch", n[1], n[2], { closed: !!p.on }); add("switch", n[1], n[0], { id: p.id + "-", closed: !p.on }); }
        else if (p.type === "button") {
          add("switch", n[0], n[1], { closed: down });
          if (n.length > 2) { add("wire", n[0], n[2], { id: p.id + "a" }); add("wire", n[1], n[3], { id: p.id + "b" }); }
        } else if (p.type === "touch") { add("resistor", n[0], n[1], { ohms: finger(down ? 100 : touch) }); }
        else if (p.type === "npn") { out.push({ id: p.id, type: "npn", e: n[0], b: n[1], c: n[2], part: p.id, of: "npn" }); }
        else { add(p.type, n[0], n[1]); }
      });
      if (o.meter && c.probes[0] && c.probes[1]) { out.push({ id: "meter", type: "meter", mode: c.mode, a: group(c.probes[0]), b: group(c.probes[1]) }); }
      return out;
    }

    /* ---------- 4. Drawing parts ---------- */
    function line(g, a, b, cls) { return s("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], "class": cls || "cb-leg" }, g); }
    // A group that lies along the line from leg 0 to leg 1. In it, 0,0 is the middle, and x runs from leg 0 to leg 1
    function along(g, a, b) {
      return s("g", { transform: "translate(" + (a[0] + b[0]) / 2 + " " + (a[1] + b[1]) / 2 + ") rotate(" + Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI + ")" }, g);
    }
    // A group that stands on two legs. In it, 0,0 is between the legs, up is away from them, and dir is 1 when leg 0 is on the left
    function stand(g, a, b) {
      var flat = Math.abs(b[0] - a[0]) >= Math.abs(b[1] - a[1]), dir = flat ? Math.sign(b[0] - a[0]) : Math.sign(b[1] - a[1]);
      return { g: s("g", { transform: "translate(" + (a[0] + b[0]) / 2 + " " + (a[1] + b[1]) / 2 + ")" + (flat ? "" : " rotate(90)") }, g), dir: dir };
    }
    function plusMinus(g, a, b, dy) {
      s("text", { x: a[0], y: a[1] + dy, "class": "cb-sign" }, g, "+");
      s("text", { x: b[0], y: b[1] + dy, "class": "cb-sign" }, g, "−");
    }
    function bands(v) { var t = String(v), n = t.replace(/0+$/, ""); if (n.length < 2) { n += "0"; } return [Number(n.charAt(0)), Number(n.charAt(1)), t.length - 2]; }

    function picture(g, p, l, r) {
      var a = l[0], b = l[1], q, h, half, k;
      if (p.type === "resistor" || p.type === "diode" || p.type === "thing") {
        line(g, a, b); q = r.body = p.type === "thing" ? s("g", { transform: "translate(" + (a[0] + b[0]) / 2 + " " + (a[1] + b[1]) / 2 + ")" }, g) : along(g, a, b);
        if (p.type === "resistor") {
          s("path", { d: "M-24 -7q5 -3 10 0h28q5 -3 10 0v14q-5 3 -10 0h-28q-5 3 -10 0z", fill: "#e6cfa0", stroke: "#8a6d3b", "stroke-width": 1.2 }, q);
          k = bands(p.value);
          [[-17, BANDS[k[0]]], [-9, BANDS[k[1]]], [-1, BANDS[k[2]]], [14, "#b8902c"]].forEach(function (n) { s("rect", { x: n[0], y: -7.4, width: 4.4, height: 14.8, fill: n[1] }, q); });
        } else if (p.type === "diode") {
          s("rect", { x: -17, y: -7, width: 34, height: 14, rx: 2, fill: "#25282e", stroke: "#0b0c0e" }, q);
          s("rect", { x: 9, y: -7, width: 4.5, height: 14, fill: "#dfe3e8" }, q);
        } else {
          s("rect", { x: -34, y: -14, width: 68, height: 28, rx: 6, fill: "#f3e3b5", stroke: "#8a6d3b", "stroke-width": 1.5 }, g).setAttribute("transform", "translate(" + (a[0] + b[0]) / 2 + " " + (a[1] + b[1]) / 2 + ")");
          s("text", { x: (a[0] + b[0]) / 2, y: (a[1] + b[1]) / 2 + 4.5, "class": "cb-ink" }, g, p.name);
        }
      } else if (p.type === "battery") {
        half = Math.hypot(b[0] - a[0], b[1] - a[1]) / 2;
        if (bread) {
          q = r.body = s("g", { transform: "translate(" + (a[0] + b[0]) / 2 + " " + a[1] + ")" }, g); r.size = [-36, 8, 72, 38];
          s("rect", { x: -34, y: 8, width: 68, height: 36, rx: 4, fill: "#2b2f36", stroke: "#0b0c0e" }, q);
          s("rect", { x: -34, y: 8, width: 68, height: 11, rx: 4, fill: "#e0912a" }, q);
          s("text", { x: 0, y: 36, "class": "cb-ink cb-ink--light" }, q, "9 V");
          s("rect", { x: -29, y: 0, width: 10, height: 9, rx: 2, fill: "#b9bec6" }, q); s("rect", { x: 19, y: 0, width: 10, height: 9, rx: 2, fill: "#b9bec6" }, q);
          s("text", { x: -46, y: 5, "class": "cb-sign" }, q, "+"); s("text", { x: 46, y: 5, "class": "cb-sign" }, q, "−");
        } else {
          line(g, a, b); q = r.body = along(g, a, b);
          s("rect", { x: -half + 10, y: -20, width: 2 * half - 20, height: 40, rx: 4, fill: "#2b2f36", stroke: "#0b0c0e" }, q);
          s("rect", { x: -half + 10, y: -20, width: 14, height: 40, rx: 4, fill: "#e0912a" }, q);
          s("text", { x: (a[0] + b[0]) / 2 + (a[1] === b[1] ? 6 * Math.sign(b[0] - a[0]) : 0), y: (a[1] + b[1]) / 2 + 5 + (a[1] === b[1] ? 0 : 6 * Math.sign(b[1] - a[1])), "class": "cb-ink cb-ink--light" }, g, "9 V");
          sign(g, a, b);
        }
      } else if (p.type === "buzzer") {
        line(g, a, b); q = r.body = s("g", { transform: "translate(" + (a[0] + b[0]) / 2 + " " + (a[1] + b[1]) / 2 + ")" }, g);
        r.waves = s("g", { "class": "cb-waves" }, q);
        [27, 33].forEach(function (d) { s("path", { d: "M" + -d * 0.7 + " " + -d * 0.7 + "A" + d + " " + d + " 0 0 1 " + d * 0.7 + " " + -d * 0.7 }, r.waves); s("path", { d: "M" + -d * 0.7 + " " + d * 0.7 + "A" + d + " " + d + " 0 0 0 " + d * 0.7 + " " + d * 0.7 }, r.waves); });
        s("circle", { r: 21, fill: "#25282e", stroke: "#0b0c0e" }, q); s("circle", { r: 5, fill: "#000", stroke: "#5b616b" }, q);
        sign(g, a, b);
      } else if (p.type === "led") {
        q = stand(g, a, b); r.body = q.g; h = q.dir * U * (bread ? 0.5 : 1);
        s("path", { d: "M" + -h + " 0V-8L" + -5 * q.dir + " -16V-24", "class": "cb-leg cb-leg--long" }, q.g);
        s("path", { d: "M" + h + " 0V-6L" + 5 * q.dir + " -14V-24", "class": "cb-leg" }, q.g);
        r.glow = s("circle", { cy: -30, r: 34, fill: "url(#" + uid + "-" + p.value + ")", "class": "cb-glow", opacity: 0 }, q.g);
        r.bulb = s("path", { d: "M-10 -20V-34a10 10 0 0 1 20 0V-20z", fill: LEDS[p.value][0], "fill-opacity": 0.45, stroke: "#4a4f57", "stroke-width": 1.2 }, q.g);
        s("path", { d: "M" + -13 * q.dir + " -20H" + 10 * q.dir, stroke: LEDS[p.value][0], "stroke-width": 5 }, q.g);   // the rim is flat on the short leg's side
        r.burst = s("path", { d: "M0 -52l4 10 10 -4 -4 10 10 4 -10 4 4 10 -10 -4 -4 10 -4 -10 -10 4 4 -10 -10 -4 10 -4 -4 -10 10 4z", "class": "cb-burst" }, q.g);
        s("text", { x: -h - 7 * q.dir, y: 1, "class": "cb-sign cb-sign--small" }, q.g, "+");
      } else if (p.type === "capacitor") {
        q = stand(g, a, b); r.body = q.g; h = q.dir * U * (bread ? 0.5 : 1);
        s("path", { d: "M" + -h + " 0L" + -6 * q.dir + " -10M" + h + " 0L" + 6 * q.dir + " -10", "class": "cb-leg" }, q.g);
        s("rect", { x: -13, y: -52, width: 26, height: 43, rx: 3, fill: "#24407e", stroke: "#101d3d" }, q.g);
        s("rect", { x: q.dir > 0 ? 5 : -13, y: -51, width: 8, height: 41, fill: "#c9d3ea" }, q.g);
        s("text", { x: 9 * q.dir, y: -27, "class": "cb-ink" }, q.g, "−");
        r.level = s("rect", { x: q.dir > 0 ? -9 : 0, y: -12, width: 9, height: 0, fill: "#5eead4" }, q.g);
        s("text", { x: -h - 7 * q.dir, y: 1, "class": "cb-sign cb-sign--small" }, q.g, "+");
      } else if (p.type === "switch") {
        lever(g, p, l, r, true);
      } else if (p.type === "button") {
        q = r.body = s("g", { transform: "translate(" + (l[0][0] + l[l.length - 1][0]) / 2 + " " + (l[0][1] + l[l.length - 1][1]) / 2 + ")" }, g);
        if (bread) { l.forEach(function (m) { line(g, m, [m[0], (l[0][1] + l[3][1]) / 2]); }); } else { line(g, a, b); }
        s("rect", { x: -23, y: -23, width: 46, height: 46, rx: 4, fill: "#3a3f47", stroke: "#0b0c0e" }, q);
        r.cap = s("circle", { r: 14, fill: "#e5484d", stroke: "#7f1d1d", "stroke-width": 2, "class": "cb-cap" }, q);
      } else if (p.type === "touch") {   // two bare pieces of metal, close together
        line(g, a, b); q = r.body = along(g, a, b);
        s("rect", { x: -25, y: -13, width: 50, height: 26, rx: 5, fill: "#d9b382", stroke: "#8a6d3b" }, q);
        [-20, 3].forEach(function (x) { s("rect", { x: x, y: -9, width: 17, height: 18, rx: 2, fill: "#dfe3e8", stroke: "#6b7280" }, q); });
        r.finger = s("path", { d: "M-9 6V-9a9 9 0 0 1 18 0V6a9 9 0 0 1 -18 0zM-5 -11a5.5 5.5 0 0 1 10 0", "class": "cb-finger" }, q);
      } else if (p.type === "slide") {
        q = stand(g, l[0], l[2]); half = Math.hypot(l[2][0] - l[0][0], l[2][1] - l[0][1]) / 2; r.body = q.g; r.size = [-half - 10, -32, 2 * half + 20, 28];
        [-half, 0, half].forEach(function (x) { s("path", { d: "M" + x + " 0V-8", "class": "cb-leg" }, q.g); });
        s("rect", { x: -half - 8, y: -26, width: 2 * half + 16, height: 20, rx: 3, fill: "#b9bec6", stroke: "#4a4f57" }, q.g);
        s("rect", { x: -half, y: -21, width: 2 * half, height: 10, fill: "#3a3f47" }, q.g);
        s("rect", { x: (p.on ? 1 : -1) * q.dir * half / 2 - half / 2, y: -30, width: half, height: 20, rx: 2, fill: "#1d1f24", stroke: "#8a8f98" }, q.g);
      } else if (p.type === "npn") {
        q = stand(g, l[0], l[2]); half = Math.hypot(l[2][0] - l[0][0], l[2][1] - l[0][1]) / 2; r.body = q.g;
        [-1, 0, 1].forEach(function (n) { s("path", { d: "M" + n * half + " 0V-6L" + n * 7 + " -14V-20", "class": "cb-leg" }, q.g); });
        s("path", { d: "M-16 -18V-40q0 -6 6 -6H10q6 0 6 6V-18z", fill: "#25282e", stroke: "#0b0c0e" }, q.g);
        ["E", "B", "C"].forEach(function (n, i) { s("text", { x: (i - 1) * 10 * q.dir, y: -26, "class": "cb-ink cb-ink--light cb-ink--small" }, q.g, n); });
      }
    }
    function sign(g, a, b) {   // + and - beside the legs of a part that lies flat
      var level = a[1] === b[1], d = level ? [0, -11] : [-13, 5];
      s("text", { x: a[0] + d[0], y: a[1] + d[1], "class": "cb-sign" }, g, "+");
      s("text", { x: b[0] + d[0], y: b[1] + d[1], "class": "cb-sign" }, g, "−");
    }
    function lever(g, p, l, r, real) {   // a switch: two posts and an arm that opens
      var a = l[0], b = l[1], q = along(g, a, b), h = Math.hypot(b[0] - a[0], b[1] - a[1]) / 2, w = 22;
      if (real) { r.body = q; }
      s("path", { d: "M" + -h + " 0H" + -w + "M" + w + " 0H" + h, "class": real ? "cb-leg" : "cb-line" }, q);
      if (real) { s("rect", { x: -w - 9, y: -7, width: 2 * w + 18, height: 18, rx: 4, fill: "#d9b382", stroke: "#8a6d3b" }, q); }
      s("path", { d: p.on ? "M" + -w + " 0H" + w : "M" + -w + " 0L" + (w - 4) + " -22", "class": real ? "cb-arm" : "cb-line cb-line--thick" }, q);
      [-w, w].forEach(function (x) { s("circle", { cx: x, r: real ? 5 : 3, "class": real ? "cb-post" : "cb-node" }, q); });
    }

    // Circuit symbols (loose board only), as in IGCSE: a rectangle for a resistor
    function symbol(g, p, l, r) {
      var a = l[0], b = l[1], q = along(g, a, l[l.length - 1]), h = Math.hypot(l[l.length - 1][0] - a[0], l[l.length - 1][1] - a[1]) / 2;
      function path(d, cls) { return s("path", { d: d, "class": cls || "cb-line" }, q); }
      function ends(w) { path("M" + -h + " 0H" + -w + "M" + w + " 0H" + h); }
      if (p.type === "resistor") { ends(24); s("rect", { x: -24, y: -8, width: 48, height: 16, "class": "cb-line" }, q); }
      else if (p.type === "battery") { ends(14); path("M-14 -16V16M14 -8V8"); path("M-6 -8V8M6 -16V16"); path("M-6 0H6", "cb-line cb-line--dash"); sign(g, a, b); }
      else if (p.type === "buzzer") { path("M" + -h + " 0H-10V8M" + h + " 0H10V8"); path("M-18 8H18"); path("M-18 8A18 18 0 0 0 18 8"); r.waves = s("g", { "class": "cb-waves" }, q); s("path", { d: "M-14 32Q0 40 14 32" }, r.waves); sign(g, a, b); }
      else if (p.type === "led" || p.type === "diode") {
        ends(9);
        if (p.type === "led") { r.glow = s("circle", { r: 30, fill: "url(#" + uid + "-" + p.value + ")", "class": "cb-glow", opacity: 0 }, q); }
        r.bulb = s("path", { d: "M-9 -10V10L9 0z", "class": "cb-line", fill: p.type === "led" ? LEDS[p.value][0] : null, "fill-opacity": 0.35 }, q); path("M9 -10V10");
        if (p.type === "led") { path("M0 -13l7 -9m-5 1l5 -1 0 5M8 -11l7 -9m-5 1l5 -1 0 5"); r.burst = s("path", { d: "M-16 -16L16 16M16 -16L-16 16", "class": "cb-burst" }, q); }
      } else if (p.type === "capacitor") { ends(4); path("M-4 -13V13M4 -13V13"); s("text", { x: -12, y: -5, "class": "cb-sign" }, q, "+"); }
      else if (p.type === "switch") { lever(g, p, l, r, false); }
      else if (p.type === "button") { ends(16); s("circle", { cx: -16, r: 3, "class": "cb-node" }, q); s("circle", { cx: 16, r: 3, "class": "cb-node" }, q); r.cap = path("M-20 -9H20M0 -9V-20M-7 -20H7", "cb-line cb-line--thick cb-cap"); }
      else if (p.type === "touch") { ends(6); path("M-6 -10V10M6 -10V10", "cb-line cb-line--thick"); r.finger = path("M0 -30V-12m-4 -5l4 5 4 -5", "cb-line cb-finger"); }
      else if (p.type === "thing") { ends(34); s("rect", { x: -34, y: -12, width: 68, height: 24, "class": "cb-line" }, q); s("text", { x: (a[0] + b[0]) / 2, y: (a[1] + b[1]) / 2 + 4.5, "class": "cb-name" }, g, p.name); }
      else if (p.type === "slide") { path("M" + -h + " 0V-14H-22M" + h + " 0V-14H22M0 0V-6"); path(p.on ? "M0 -6L20 -14" : "M0 -6L-20 -14", "cb-line cb-line--thick"); }
      else if (p.type === "npn") {
        s("circle", { cy: -26, r: 17, "class": "cb-line" }, q);
        path("M0 0V-19M-11 -19H11M-6 -19L-14 -34H" + -h + "V0M6 -19L14 -34H" + h + "V0"); path("M-9 -31l-5 -3 0 6", "cb-line");
        ["e", "b", "c"].forEach(function (n, i) { s("text", { x: l[i][0] + 9, y: l[i][1] - 6, "class": "cb-name" }, g, n); });
      }
    }

    /* ---------- 5. The bench: drawing ---------- */
    var uid = "cb" + Math.random().toString(36).slice(2, 7);
    var root = el("div", "lb cb", null, mount), bar = el("div", "lb-bar cb-parts", null, root), tip = el("p", "lb-tip cb-tip", null, root), frame = el("div", "lb-frame cb-frame", null, root);
    tip.setAttribute("role", "status");
    var board = s("svg", { "class": "cb-board" + (bread ? " cb-board--bread" : ""), role: "group", "aria-label": bread ? "Breadboard" : "Circuit board" }, frame);
    var edit = el("div", "lb-bar lb-edit cb-edit", null, root), choose = el("div", "cb-choose", null, root), info = el("p", "cb-info", null, root);
    (o.parts || []).forEach(function (t) {
      var name = typeof t === "string" ? KINDS[t].name : t.name;
      var b = button("lb-add cb-add", null, function () { add(t); }, bar), i = s("svg", { viewBox: "0 0 48 36", "aria-hidden": "true" }, b); b.setAttribute("data-add", typeof t === "string" ? t : t.name);
      icon(i, typeof t === "string" ? t : "thing"); el("span", null, name, b); b.setAttribute("aria-label", "Add: " + name);
    });
    var touchRow = el("label", "cb-touch"), touchIn, touchOut;   // the finger for a touch pad
    el("span", null, "Finger on the touch pad", touchRow); touchIn = el("input", null, null, touchRow); touchOut = el("output", null, "", touchRow);
    touchIn.type = "range"; touchIn.min = 0; touchIn.max = 100; touchIn.step = 1; touchIn.value = 0;
    touchIn.addEventListener("input", function () { touch = Number(touchIn.value); recalc(); });
    root.insertBefore(touchRow, edit);
    var moveRow = el("div", "cb-move"); el("span", null, "Move it:", moveRow);
    [["←", -1, 0, "left"], ["↑", 0, -1, "up"], ["↓", 0, 1, "down"], ["→", 1, 0, "right"]].forEach(function (m) { button("quiz-button pdf-secondary", m[0], function () { nudge(find(picked), m[1], m[2]); }, moveRow).setAttribute("aria-label", "Move " + m[3]); });
    root.insertBefore(moveRow, edit);
    var turnBtn = button("quiz-button pdf-secondary", "Turn", turn, edit), delBtn = button("quiz-button pdf-secondary", "Delete", remove, edit);
    var undoBtn = button("quiz-button pdf-secondary", "Undo", function () { if (undo.length) { c = JSON.parse(undo.pop()); picked = pending = null; say("The last change is undone."); changed("undo"); } }, edit);
    button("quiz-button pdf-secondary", "Reset", function () { before(); c = clean(fresh); picked = pending = null; sim.empty(); say("The board is back to the start. Undo brings your work back."); changed("reset"); }, edit);
    var viewBtn = null;
    if (!bread) { viewBtn = button("quiz-button pdf-secondary cb-view", "Show symbols", function () { symbols = !symbols; viewBtn.textContent = symbols ? "Show pictures" : "Show symbols"; render(); }, edit); }
    var soundBtn = button("quiz-button pdf-secondary", "Sound: off", function () { sound = !sound; soundBtn.textContent = "Sound: " + (sound ? "on" : "off"); beep(); tell(); }, edit);
    var zoomBox = el("div", "lb-zoom", null, edit);
    [["−", -1, "Zoom out"], ["+", 1, "Zoom in"]].forEach(function (z) { var b = button("quiz-button pdf-secondary", z[0], function () { zoom = Math.max(0.5, Math.min(2.5, zoom + z[1] * 0.25)); size(); }, zoomBox); b.setAttribute("aria-label", z[2]); });

    var meter = null, screen, modeBtns = {};
    if (o.meter) {
      meter = el("div", "cb-meter"); root.insertBefore(meter, edit);   // under the board, so that both are in view
      meter.setAttribute("role", "group"); meter.setAttribute("aria-label", "Multimeter");
      screen = el("output", "cb-screen", "", meter);
      var modes = el("div", "cb-modes", null, meter);
      (o.modes || ["V"]).forEach(function (m) {
        modeBtns[m] = button("quiz-button pdf-secondary", { V: "Volts", mA: "mA", ohm: "Ohms" }[m], function () { c.mode = m; say({ V: "Volts: touch one probe on each side of a part.", mA: "Milliamps: the meter must be part of the loop. Take out a wire and put the probes in its place.", ohm: "Ohms: take the battery out first. Then touch both ends of the part." }[m]); changed(); }, modes);
      });
      button("quiz-button pdf-secondary", "Put away", function () { c.probes = [null, null]; pending = null; say("The probes are put away."); changed(); }, modes);
    }

    function icon(i, t) {
      function p(d, f) { s("path", { d: d, fill: f || "none", stroke: "currentColor", "stroke-width": 2, "stroke-linejoin": "round", "stroke-linecap": "round" }, i); }
      ({ battery: function () { p("M2 18H17M31 18H46M17 7V29M22 13V23M26 7V29M31 13V23"); }, buzzer: function () { p("M10 14H38A14 14 0 0 1 10 14M18 14V5M30 14V5"); }, resistor: function () { p("M2 18H11M37 18H46M11 12H37V24H11z"); },
        led: function () { p("M4 20H18M30 20H44M18 12V28L30 20zM30 12V28M27 9l5 -6M33 11l5 -6"); }, diode: function () { p("M4 18H18M30 18H44M18 10V26L30 18zM30 10V26"); }, capacitor: function () { p("M4 18H20M28 18H44M20 7V29M28 7V29M9 11h6M12 8v6"); },
        "switch": function () { p("M4 24H14M34 24H44M14 24L32 11"); }, button: function () { p("M4 24H14M34 24H44M12 15H36M24 15V6M18 6H30"); }, slide: function () { p("M8 12H40V24H8zM12 24V31M24 24V31M36 24V31"); p("M10 14H23V22H10z", "currentColor"); },
        npn: function () { p("M6 18H20M20 9V27M20 14L34 6M20 22L34 30M28 30h6v-5"); }, touch: function () { p("M2 27H12M36 27H46M12 21H22V33H12zM26 21H36V33H26z"); p("M20 17V8a4 4 0 0 1 8 0V17"); }, thing: function () { p("M2 18H8M40 18H46M8 9H40V27H8z"); } })[t]();
    }

    function say(t, isBad) { message = t; bad = !!isBad; showTip(); }
    function showTip() {
      var w = warning();
      tip.textContent = w || message || o.tip || (bread ? "Add a part, then tap one hole and another hole to join them with a wire." : "Add a part, then tap one dot and another dot to join them with a wire.");
      tip.classList.toggle("is-bad", !!w || bad);
    }
    function warning() {
      if (!sim.ok) { return "This circuit cannot be worked out. Check your wires."; }
      var filling = c.parts.some(function (p) { return p.type === "capacitor" && sim.i(p.id) > 0.5; });   // an empty capacitor takes a big current for about a hundredth of a second: that is not a short circuit
      return warnText(filling ? sim.warnings.filter(function (w) { return w.kind !== "short"; }) : sim.warnings);
    }

    function size() {
      var w = (cols + (bread ? 1.6 : 0)) * U, room = frame.clientWidth || 340, tall = (bread ? rows + 0.6 : rows) * U, finger = navigator.maxTouchPoints > 0, least = bread ? finger ? 27 / U : 0.62 : 0.8;
      var scale = Math.min(1.6, Math.max(least, Math.min(room / w, window.innerHeight * 0.76 / tall))) * zoom;   // the whole board fits on the screen, unless it would be too small to tap
      frame.classList.toggle("is-zoomed", zoom > 1);
      board.style.width = Math.round(w * scale) + "px";
      board.style.height = Math.round(tall * scale) + "px";
    }

    function wirePath(w) {
      var a = place(w.a), b = place(w.b);
      if (!a || !b) { return ""; }
      a = [a[0] * U, a[1] * U]; b = [b[0] * U, b[1] * U];
      var dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1, bend = Math.min(26, d * 0.14);
      return "M" + a + "Q" + [(a[0] + b[0]) / 2 - dy / d * bend, (a[1] + b[1]) / 2 + dx / d * bend] + " " + b;
    }

    function render() {
      var keep = document.activeElement && root.contains(document.activeElement) ? document.activeElement.getAttribute("data-key") : null, defs, g, layer, x, y;
      // A phone stops a drag when the thing under the finger is taken off the page. So that one stays, hidden, until the finger lifts
      var stay = drag && drag.target && board.contains(drag.target) ? drag.target : null;
      while (stay && stay.parentNode !== board) { stay = stay.parentNode; }
      Array.prototype.slice.call(board.childNodes).forEach(function (n) { if (n !== stay) { n.remove(); } });
      if (stay && !stay.classList.contains("cb-stay")) {
        stay.setAttribute("class", "cb-stay"); stay.setAttribute("aria-hidden", "true");
        [stay].concat(Array.prototype.slice.call(stay.querySelectorAll("*"))).forEach(function (n) { ["data-part", "data-key", "data-dot", "data-wire", "data-probe", "tabindex", "role"].forEach(function (k) { n.removeAttribute(k); }); });
      }
      refs = {};
      board.setAttribute("viewBox", bread ? "0 " + -0.8 * U + " " + (cols + 1.6) * U + " " + (rows + 0.6) * U : "0 0 " + cols * U + " " + rows * U);
      defs = s("defs", {}, board);
      Object.keys(LEDS).forEach(function (n) {
        g = s("radialGradient", { id: uid + "-" + n }, defs);
        s("stop", { offset: 0, "stop-color": "#fff", "stop-opacity": 0.95 }, g); s("stop", { offset: 0.3, "stop-color": LEDS[n][0], "stop-opacity": 0.8 }, g); s("stop", { offset: 1, "stop-color": LEDS[n][0], "stop-opacity": 0 }, g);
      });
      s("rect", { x: 0, y: -0.8 * U, width: "100%", height: "100%", "class": "cb-back", "data-empty": 1 }, board);
      if (bread) { drawBreadboard(); } else {
        for (y = 1; y < rows; y++) { for (x = 1; x < cols; x++) { s("circle", { cx: x * U, cy: y * U, r: 1, "class": "cb-grid" }, board); } }
      }
      var used = pending && bread && pending.charAt(0) === "h" ? group(pending) : null;
      if (used) { points().forEach(function (r) { if (group(r) === used) { var q = place(r); s("circle", { cx: q[0] * U, cy: q[1] * U, r: 8, "class": "cb-joined" }, board); } }); }   // the holes that are joined to this one

      layer = s("g", {}, board);
      c.parts.forEach(function (p) {
        var l = legs(p).map(function (q) { return [q[0] * U, q[1] * U]; }), r = refs[p.id] = {}, press = pressed(p), flips = p.type === "switch" || p.type === "slide";
        g = s("g", { "class": "cb-part" + (picked === p.id ? " is-picked" : "") + (press ? " cb-part--press" : ""), "data-part": p.id, "data-key": p.id, tabindex: 0, role: "button",
          "aria-label": title(p) + (flips ? p.on ? ", on" : ", off" : "") + (press ? ". Hold Space to press" : "") }, layer);
        (symbols ? symbol : picture)(g, p, l, r);
        var bb = g.getBBox ? g.getBBox() : null;
        if (r.glow) { bb = { x: Math.min(l[0][0], l[1][0]) - 14, y: Math.min(l[0][1], l[1][1]) - (symbols ? 20 : 50), width: Math.abs(l[0][0] - l[1][0]) + 28, height: Math.abs(l[0][1] - l[1][1]) + (symbols ? 40 : 58) }; if (l[0][0] === l[1][0] && !symbols) { bb = { x: l[0][0] - 8, y: Math.min(l[0][1], l[1][1]) - 14, width: 58, height: Math.abs(l[0][1] - l[1][1]) + 28 }; } }
        var solid = !symbols && r.body, w = solid && (r.size || BODY[p.type]);
        if (solid) {   // legs: a tap there starts a wire. Body: a tap picks the part up. When it is picked, there is more room to hold it
          if (bread && !off(p)) { l.forEach(function (q) { g.insertBefore(s("rect", { x: q[0] - 12, y: q[1] - 12, width: 24, height: 24, "class": "cb-clear" }), g.firstChild); }); }
          r.box = s("rect", { x: w[0], y: w[1], width: w[2], height: w[3], rx: 6, "class": "cb-hit" }); r.body.insertBefore(r.box, r.body.firstChild);
          if (picked === p.id) { r.body.insertBefore(s("rect", { x: w[0] - 12, y: w[1] - 12, width: w[2] + 24, height: w[3] + 24, "class": "cb-clear", "data-grab": 1 }), r.body.firstChild); }
        } else if (bb && bb.width) { g.insertBefore(s("rect", { x: bb.x - 3, y: bb.y - 3, width: bb.width + 6, height: bb.height + 6, rx: 6, "class": "cb-hit" }), g.firstChild); }
        r.g = g;
      });
      if (meter && !bread) { drawProbes(); }   // under the dots, so that a dot with a probe on it can still be tapped
      if (!bread || c.parts.some(off)) {
        points().forEach(function (r) {
          if (r.charAt(0) !== "p") { return; }
          var q = place(r), t = s("g", { "class": "cb-dot" + (pending === r ? " is-now" : ""), "data-dot": r }, board);
          s("circle", { cx: q[0] * U, cy: q[1] * U, r: 14, "class": "cb-clear" }, t); s("circle", { cx: q[0] * U, cy: q[1] * U, r: 5.5 }, t);
        });
      }
      c.wires.forEach(function (w) {
        var d = wirePath(w), a = place(w.a), b = place(w.b);
        g = s("g", { "class": "cb-wire" + (picked === w.id ? " is-picked" : ""), "data-wire": w.id, "data-key": w.id, tabindex: 0, role: "button", "aria-label": "Wire from " + pointName(w.a) + " to " + pointName(w.b) }, bread ? board : layer);
        s("path", { d: d, "class": "cb-wire-hit" }, g); s("path", { d: d, "class": "cb-wire-edge" }, g); s("path", { d: d, "class": "cb-wire-line", stroke: WIRES[w.color] || WIRES.blue }, g);
        if (bread) { [a, b].forEach(function (q) { s("circle", { cx: q[0] * U, cy: q[1] * U, r: 4.5, fill: WIRES[w.color], stroke: "#fff", "stroke-width": 1 }, g); }); }
      });
      if (pending && pending.charAt(0) === "h") { x = place(pending); s("circle", { cx: x[0] * U, cy: x[1] * U, r: 7, "class": "cb-now" }, board); }
      if (cursor && place(cursor)) { x = place(cursor); } else { cursor = points()[0] || null; x = cursor && place(cursor); }
      if (cursor) { s("circle", { cx: x[0] * U, cy: x[1] * U, r: 11, "class": "cb-cursor", tabindex: 0, role: "button", "data-key": "cursor", "aria-label": pointName(cursor) + ". Arrow keys move, Enter starts or ends a wire" }, board); }
      if (meter && bread) { drawProbes(); }
      refs.rubber = s("path", { "class": "cb-rubber" }, board);

      moveRow.hidden = !(picked && find(picked) && !off(find(picked)));
      turnBtn.disabled = !(picked && find(picked) && !(bread && (find(picked).type === "button" || off(find(picked)))));
      delBtn.disabled = !picked; undoBtn.disabled = !undo.length;
      drawChoices();
      if (keep) { var again = root.querySelector('[data-key="' + keep + '"]'); if (again) { again.focus({ preventScroll: true }); } }
      touchRow.hidden = !c.parts.some(function (p) { return p.type === "touch"; });
      live(); showHints(); tell();
    }

    function showHints() {   // "tap here": rings on the board, and a glow round parts and buttons
      root.querySelectorAll(".is-hint").forEach(function (n) { n.classList.remove("is-hint"); });
      board.querySelectorAll(".cb-hint").forEach(function (n) { n.remove(); });
      hints.forEach(function (h) {
        var q = /^[hp]:/.test(h) ? place(h) : null, doing = { "do:sound": soundBtn, "do:turn": turnBtn, "do:delete": delBtn, "do:undo": undoBtn, "do:symbols": viewBtn, "do:V": modeBtns.V, "do:mA": modeBtns.mA, "do:ohm": modeBtns.ohm, "do:touch": touchRow };
        var n = h.indexOf("add:") === 0 ? bar.querySelector('[data-add="' + h.slice(4) + '"]') : h.indexOf("do:") === 0 ? doing[h] : h.indexOf("value:") === 0 ? choose.querySelector('[data-key="v' + h.slice(6) + '"]') : board.querySelector('[data-key="' + h + '"]');
        if (q) { s("circle", { cx: q[0] * U, cy: q[1] * U, r: 10, "class": "cb-hint" }, board); } else if (n) { n.classList.add("is-hint"); if (n.matches(".cb-wire") && document.activeElement !== n) { n.parentNode.appendChild(n); } }   // that wire goes on top, so a tap does not take the one beside it
      });
    }

    function drawBreadboard() {
      var w = (cols + 1) * U, x, y, h;
      s("rect", { x: 0.3 * U, y: -0.7 * U, width: w, height: 18.4 * U, rx: 8, "class": "cb-bb" }, board);
      s("rect", { x: 0.3 * U, y: 8 * U, width: w, height: U, "class": "cb-gap" }, board);
      [[0, "+"], [1, "−"], [16, "+"], [17, "−"]].forEach(function (r) {
        var yy = r[0] * U + (r[1] === "+" ? -10 : 10);
        s("line", { x1: 0.7 * U, y1: yy, x2: (cols + 0.9) * U, y2: yy, stroke: r[1] === "+" ? "#c81e1e" : "#1d4ed8", "stroke-width": 1.6 }, board);
        s("text", { x: 0.55 * U, y: r[0] * U + 5, "class": "cb-rail", fill: r[1] === "+" ? "#b91c1c" : "#1e40af" }, board, r[1]);
      });
      for (y in LETTERS) { [0.55, cols + 0.95].forEach(function (k) { s("text", { x: k * U, y: y * U + 4, "class": "cb-letter" }, board, LETTERS[y]); }); }
      for (x = 1; x <= cols; x++) {
        if (x === 1 || x % 5 === 0) { [2.25, 15.25].forEach(function (k) { s("text", { x: x * U, y: k * U, "class": "cb-letter" }, board, x); }); }
        for (y = 0; y < 18; y++) { if (isHole(x, y)) { h = "h:" + x + "," + y; s("rect", { x: x * U - 3.5, y: y * U - 3.5, width: 7, height: 7, rx: 1.5, "class": "cb-hole" }, board); s("rect", { x: x * U - 12, y: y * U - 12, width: 24, height: 24, "class": "cb-clear", "data-hole": h }, board); } }
      }
    }

    var HOME = [];   // where the probes lie when they are put away
    function drawProbes() {
      var base = bread ? 20.6 : rows - 0.8;
      HOME = [[cols - 3.4, base - 1], [cols - 1.2, base - 1]];
      c.probes.forEach(function (r, k) {
        var at = r ? place(r) : HOME[k], g, col = k ? "#30343b" : "#d62828", x, y, name = k ? "Black probe" : "Red probe";
        if (!at) { c.probes[k] = null; at = HOME[k]; }
        if (drag && drag.probe === k && drag.at) { at = drag.at; }
        x = at[0] * U; y = at[1] * U;
        var plug = bread && r && !(drag && drag.probe === k && drag.at);   // in a hole: a small round plug, so that the holes round it stay free
        s("path", { d: plug ? "M" + x + " " + y + "Q" + (x + 20) + " " + (y + 90) + " " + (cols - 1 + k * 0.6) * U + " " + (rows + 1) * U : "M" + (x + 15) + " " + (y + 32) + "Q" + (x + 30) + " " + (y + 60) + " " + (cols - 1 + k * 0.6) * U + " " + (rows + 1) * U, "class": "cb-lead" + (plug ? " cb-lead--thin" : ""), stroke: col }, board);
        g = s("g", { "class": "cb-probe" + (pending === "probe" + k ? " is-picked" : ""), "data-probe": k, "data-key": "probe" + k, tabindex: 0, role: "button", "aria-label": name + (r ? " on " + pointName(r) : ", put away") + ". Press Enter, then choose a point", transform: "translate(" + x + " " + y + ")" }, board);
        if (plug) {
          s("rect", { x: -11.5, y: -11.5, width: 23, height: 23, "class": "cb-clear" }, g);
          s("circle", { r: 9, fill: col, stroke: "#fff", "stroke-width": 1.5 }, g); s("circle", { r: 3.5, fill: "#d5d9df" }, g);
          return;
        }
        s("rect", { x: -6, y: -8, width: 34, height: 48, "class": "cb-clear" }, g);
        s("path", { d: "M0 0L6 13", stroke: "#8a8f98", "stroke-width": 3, "stroke-linecap": "round" }, g);
        s("path", { d: "M3 13L10 10L21 33L14 36z", fill: col, stroke: "#fff", "stroke-width": 1.2, "stroke-linejoin": "round" }, g);
      });
    }

    function drawChoices() {
      var p = picked && find(picked), list = p && ((o.values || {})[p.type] || CHOICES[p.type]);
      choose.textContent = "";
      if (!list || list.length < 2) { return; }
      list.forEach(function (v) {
        var b = button("quiz-button pdf-secondary cb-choice" + (p.value === v ? " is-on" : ""), valueText(p.type, v), function () { before(); p.value = v; say(KINDS[p.type].name + " changed to " + valueText(p.type, v) + "."); changed(); }, choose);
        b.setAttribute("aria-pressed", p.value === v ? "true" : "false"); b.setAttribute("data-key", "v" + v);
      });
    }

    /* ---------- 6. Taps, drags and keys ---------- */
    function before() { undo.push(JSON.stringify(c)); if (undo.length > 60) { undo.shift(); } }
    function changed(what) { sim.setParts(solverParts()).solve(); render(); beep(); run(); if (o.onChange) { o.onChange(api, what || ""); } }
    function recalc() { sim.setParts(solverParts()).solve(); live(); beep(); run(); tell(); }   // a finger or a pressed button: the board itself does not change
    function newId(t) { var n = 1; while (find(t + n) || c.wires.some(function (w) { return w.id === t + n; })) { n++; } return t + n; }

    function add(t) {
      var type = typeof t === "string" ? t : "thing", p = { id: newId(LETTER[type]), type: type, x: 0, y: 0, turn: 0 }, vals = (o.values || {})[type], at;
      if (type === "thing") { p.name = t.name; p.value = t.ohms; } else if (KINDS[type].value) { p.value = vals ? vals[0] : KINDS[type].value; }
      if (type === "battery" && c.parts.some(function (q) { return q.type === "battery"; })) { say("One battery is enough. Two would be more than 9 V.", true); return; }
      at = off(p) ? [2, 19] : freeSpot(p);
      if (!at) { say("There is no room for this part. Move or delete something first.", true); return; }
      before(); p.x = at[0]; p.y = at[1]; c.parts.push(p); picked = p.id; pending = null;
      say(title(p) + " added. " + (off(p) ? "Join it to the rails with wires." : "Drag it to where you want it."));
      changed();
    }
    function turn() {
      var p = find(picked), n, d, dx, dy;
      if (!p) { return; }
      if (bread && p.turn % 3 === 0) {   // on the breadboard, first turn it round in its own holes: that is how a real LED is put right
        var ends = legs(p), far = ends[ends.length - 1];
        before(); p.x = far[0]; p.y = far[1]; p.turn = (p.turn + 2) % 4; say(title(p) + " is turned round."); changed("turn"); return;
      }
      for (n = 1; n < 4; n++) {   // the next quarter turn that fits, here or close by
        var t = (p.turn + (bread && p.turn === 1 ? 4 - n : n)) % 4;
        for (d = 0; d < 6; d++) { for (dy = -d; dy <= d; dy++) { for (dx = -d; dx <= d; dx++) {
          if (Math.max(Math.abs(dx), Math.abs(dy)) === d && fits(p, p.x + dx, p.y + dy, t)) { before(); p.x += dx; p.y += dy; p.turn = t; say(title(p) + " is turned."); changed("turn"); return; }
        } } }
      }
      say("There is no room to turn it here.", true);
    }
    function nudge(p, dx, dy) {   // one place that way, or over what is there
      for (var n = 1; p && n < 8; n++) { if (fits(p, p.x + dx * n, p.y + dy * n, p.turn)) { before(); p.x += dx * n; p.y += dy * n; picked = p.id; say(title(p) + " is moved."); changed(); return; } }
      say("There is no room that way.", true);
    }
    function remove() {
      if (!picked) { return; }
      var p = find(picked), id = picked;
      before();
      if (p) {
        c.parts = c.parts.filter(function (q) { return q !== p; });
        c.wires = c.wires.filter(function (w) { return ![w.a, w.b].some(function (r) { return r.indexOf("p:" + id + ":") === 0; }); });
        c.probes = c.probes.map(function (r) { return r && r.indexOf("p:" + id + ":") === 0 ? null : r; });
      } else { c.wires = c.wires.filter(function (w) { return w.id !== id; }); }
      picked = pending = null; say(p ? title(p) + " deleted." : "Wire deleted."); changed();
    }
    function wireColor(a, b) {
      function pole(r) { var xy = r.charAt(0) === "h" ? place(r) : null, p = xy ? null : find(r.split(":")[1]); return xy ? { 0: "red", 1: "black", 16: "red", 17: "black" }[xy[1]] : p.type === "battery" ? r.slice(-1) === "0" ? "red" : "black" : null; }
      return pole(a) || pole(b) || CYCLE[c.wires.length % CYCLE.length];
    }
    function join(a, b) {
      pending = null;
      if (a === b) { say("Stopped. No wire was added."); render(); return; }
      if (c.wires.some(function (w) { return (w.a === a && w.b === b) || (w.a === b && w.b === a); })) { say("There is a wire here already."); render(); return; }
      before(); c.wires.push({ id: newId("W"), a: a, b: b, color: wireColor(a, b) }); picked = null; say("Joined: " + pointName(a) + " to " + pointName(b) + "."); changed();
    }
    function tapPoint(ref) {
      cursor = ref;
      if (pending && pending.indexOf("probe") === 0) { c.probes[Number(pending.slice(5))] = ref; pending = null; say("The probe is on " + pointName(ref) + "."); changed(); return; }
      if (bread && ref.charAt(0) === "h") {
        var u = user(ref);
        if (u && u.wire && !pending) { picked = u.wire.id; say("This wire is selected. Tap Delete to remove it."); render(); return; }
        if (u) {   // a leg or a wire is in this hole: use the next free hole of the same line. That is the same point of the circuit
          ref = freeIn(ref);
          if (!ref) { say("This line has no free hole left.", true); return; }
        }
        if (pending && pending !== ref && group(pending) === group(ref)) { say("These two holes are joined already, under the board. Tap a hole in another line.", true); return; }
      }
      if (pending) { join(pending, ref); return; }
      pending = ref; picked = null;
      say("Wire from " + pointName(ref) + ". Now tap where it goes." + (bread ? " The marked holes are joined to this one." : "")); render();
    }
    function tapPart(p) {
      if (p.type === "switch" || p.type === "slide") { p.on = !p.on; picked = p.id; say(title(p) + (p.on ? " is on." : " is off.")); changed(); return; }
      picked = picked === p.id ? null : p.id; pending = null; say(picked ? title(p) + " is selected." : ""); render();
    }
    function hold(id) { if (held === id) { return; } held = id; recalc(); }
    function state() { return { pending: pending, picked: picked, held: held, sound: sound, symbols: symbols, mode: c.mode, touch: touch }; }
    function tell() { if (o.onState) { o.onState(state()); } }

    function where(e) { var m = board.getScreenCTM(), q = board.createSVGPoint(); q.x = e.clientX; q.y = e.clientY; q = q.matrixTransform(m.inverse()); return [q.x / U, q.y / U]; }
    // What is exactly under the finger. (Phones move a touch to the nearest button, and that can be a part beside the hole)
    function hitOf(e, name) { var n = document.elementFromPoint(e.clientX, e.clientY) || e.target, t = n.closest && n.closest("[data-" + name + "]"); return t && board.contains(t) ? t.getAttribute("data-" + name) : null; }

    function partAt(e) {   // the part under a tap: the one that the steps ask for, then a body, then a leg
      var all = (document.elementsFromPoint ? document.elementsFromPoint(e.clientX, e.clientY) : [e.target]).map(function (n) { var g = board.contains(n) && n.closest("[data-part]"); return g && { id: g.getAttribute("data-part"), soft: n.classList.contains("cb-clear") }; }).filter(Boolean);
      var best = all.filter(function (x) { return hints.indexOf(x.id) >= 0; })[0] || all.filter(function (x) { return !x.soft; })[0] || all[0];
      return best ? best.id : null;
    }
    board.addEventListener("pointerdown", function (e) {
      if (drag || (e.button && e.button > 0)) { return; }
      var at = where(e), id = partAt(e), p = id && find(id), probe = hitOf(e, "probe"), dot = hitOf(e, "dot"), hole = hitOf(e, "hole");
      var aim = e.pointerType === "touch" && hints.filter(function (r) { var q = /^[hp]:/.test(r) && place(r); return q && Math.hypot(q[0] - at[0], q[1] - at[1]) < (bread ? 1.3 : 1); })[0], leg = null, grab = hitOf(e, "grab");
      if (aim) { p = null; probe = null; dot = aim; }   // a finger is wide: a touch beside the ring counts as the ring
      else if (bread && !dot) {
        leg = legAt(at); if (leg && p && !grab && leg.part !== p) { leg = null; }   // the body of a part on top of another part's leg
        if (pending) { hole = holeAt(at, 1.1); p = null; if (hole) { probe = null; } }   // a wire or a probe is on its way: every tap is for a hole, also on top of a part
        else if (leg && probe === null) { p = leg.part; hole = leg.point; }
        else if (p && !grab) { hole = null; }
        else if (hitOf(e, "wire")) { hole = holeAt(at, 0.25); if (hole && user(hole)) { hole = null; } }   // a wire lies over this hole: the hole counts only for a tap right on it
        else if (probe === null && !hitOf(e, "wire")) { hole = holeAt(at, 0.8); }
      } else if (!bread && !dot && !p && probe === null && e.pointerType === "touch") { dot = nearest(at, 0.9); }
      drag = { pointer: e.pointerId, target: e.target, from: at, sx: e.clientX, sy: e.clientY, touch: e.pointerType === "touch", part: p, wire: aim || (bread && (pending || hole)) ? null : hitOf(e, "wire"), probe: probe === null ? null : Number(probe), point: dot || hole, moved: false };
      if (p) { drag.dx = p.x - at[0]; drag.dy = p.y - at[1]; }
      if (p && pressed(p) && !pending && !hole) { hold(p.id); }
      if (p || drag.probe !== null || dot || (hole && !drag.touch)) { try { board.setPointerCapture(e.pointerId); } catch (x) { /* the pointer has gone */ } }
    });
    board.addEventListener("pointermove", function (e) {
      if (!drag || drag.pointer !== e.pointerId) { return; }
      if (!drag.moved && Math.hypot(e.clientX - drag.sx, e.clientY - drag.sy) < 8) { return; }   // a small wobble is still a tap
      var at = where(e), first = !drag.moved, p = drag.part, x, y;
      drag.moved = true;
      var edge = frame.getBoundingClientRect();   // near the side of a board that is wider than the screen: the board moves along
      if (drag.part || drag.probe !== null || drag.point) { frame.scrollLeft += e.clientX > edge.right - 40 ? 14 : e.clientX < edge.left + 40 ? -14 : 0; }
      if (drag.probe !== null) { drag.at = [at[0] - 0.1, at[1] - 0.6]; pending = null; render(); }   // the tip sits above the finger, so it can be seen
      else if (p && !off(p)) {
        if (first) { drag.before = JSON.stringify(c); picked = p.id; pending = null; if (held) { hold(null); } }
        x = at[0] + drag.dx; y = at[1] + drag.dy - (bread && drag.touch ? 34 * board.viewBox.baseVal.width / U / board.getBoundingClientRect().width : 0);   // above the finger, so it can be seen
        var spot = landing(p, x, y);
        if (spot && (spot[0] !== p.x || spot[1] !== p.y)) { p.x = spot[0]; p.y = spot[1]; drag.done = true; sim.setParts(solverParts()).solve(); render(); }
        else if (first) { render(); }
        var lifted = refs[p.id].g;   // the picture follows the finger, and rings show where the legs will go
        lifted.setAttribute("transform", "translate(" + (x - p.x) * U + " " + (y - p.y) * U + ")"); lifted.classList.add("is-lifted");
        board.querySelectorAll(".cb-land").forEach(function (n) { n.remove(); });
        legs(p).forEach(function (q) { s("circle", { cx: q[0] * U, cy: q[1] * U, r: 8, "class": "cb-land" }, board); });
      } else if (drag.point && !(drag.touch && drag.point.charAt(0) === "h")) {
        if (first) { pending = drag.point; picked = null; render(); }
        var a = place(drag.point);
        refs.rubber.setAttribute("d", "M" + a[0] * U + " " + a[1] * U + "L" + at[0] * U + " " + at[1] * U);
      }
    });
    function finish(e, stopped) {
      if (!drag || drag.pointer !== e.pointerId) { return; }
      var d = drag, at = where(e), end;
      drag = null;
      if (held) { hold(null); if (!d.moved && !stopped) { picked = d.part.id; say(d.part.type === "touch" ? "Touch pad: hold it, or move the finger slider." : "Push button: hold it down to join its two sides."); render(); } return; }
      if (stopped) { if (d.done) { undo.push(d.before); changed(); } else if (d.moved) { render(); } return; }
      if (d.moved) {
        if (d.probe !== null) {
          end = nearest(d.at, 1.1); c.probes[d.probe] = end;
          say(end ? "The " + (d.probe ? "black" : "red") + " probe is on " + pointName(end) + "." : "The probe is put away. Drop it on a " + (bread ? "hole." : "dot.")); changed();
        } else if (d.part) { if (d.done) { undo.push(d.before); say(title(d.part) + " is moved."); changed(); } else { render(); } }
        else if (d.point && pending === d.point) {
          end = nearest(at, 0.9, d.point);
          if (!end) { pending = null; say("No wire was added. Drop it on a " + (bread ? "hole." : "dot.")); render(); } else { tapPoint(end); if (pending) { pending = null; render(); } }
        }
        return;
      }
      if (d.point) { tapPoint(d.point); }
      else if (d.probe !== null && pending && pending.indexOf("probe") && c.probes[d.probe]) { tapPoint(c.probes[d.probe]); }   // a wire to the point under the probe
      else if (d.probe !== null) { pending = "probe" + d.probe; picked = null; say("Now tap where the " + (d.probe ? "black" : "red") + " probe goes."); render(); }
      else if (pending && d.part) { end = nearest(at, 1); if (end) { tapPoint(end); } }
      else if (d.part) { tapPart(d.part); }
      else if (d.wire) { picked = d.wire; pending = null; say("This wire is selected. Tap Delete to remove it."); render(); }
      else { end = pending && nearest(at, 0.9); if (end) { tapPoint(end); return; } if (pending) { say("Stopped."); } picked = pending = null; render(); }
    }
    // Phones ignore touch-action inside a drawing, and would scroll the page in place of moving the part. This stops the scroll, but only for things that can be dragged
    board.addEventListener("touchmove", function (e) {
      if (drag && e.cancelable && ((drag.part && !off(drag.part)) || drag.probe !== null || (drag.point && drag.point.charAt(0) === "p"))) { e.preventDefault(); }
    }, { passive: false });
    board.addEventListener("pointerup", function (e) { finish(e, false); });
    board.addEventListener("pointercancel", function (e) { finish(e, true); });
    board.addEventListener("contextmenu", function (e) { if (hitOf(e, "part")) { e.preventDefault(); } });   // a long press on the push button

    board.addEventListener("keydown", function (e) {
      var key = e.target.getAttribute && e.target.getAttribute("data-key"), p = key && find(key), go = e.key === "Enter" || e.key === " ", move = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[e.key];
      if (!key || e.ctrlKey || e.metaKey || e.altKey) { return; }
      if (e.key === "Escape" && (pending || picked)) { e.stopPropagation(); pending = picked = null; say("Stopped."); render(); }
      else if (key === "cursor" && move) {   // the nearest point in that direction
        var here = place(cursor), best = null, d = 1e9;
        points().forEach(function (r) { var q = place(r), f = (q[0] - here[0]) * move[0] + (q[1] - here[1]) * move[1], side = Math.abs((q[0] - here[0]) * move[1]) + Math.abs((q[1] - here[1]) * move[0]); if (f > 0 && f + side * 3 < d) { d = f + side * 3; best = r; } });
        if (best) { cursor = best; render(); }
      } else if (key === "cursor" && go) { tapPoint(cursor); }
      else if (key.indexOf("probe") === 0 && go) { pending = key; say("Move to a point and press Enter."); render(); var cur = board.querySelector(".cb-cursor"); if (cur) { cur.focus(); } }
      else if (p && pressed(p) && go) { hold(p.id); }
      else if (go) { if (p) { tapPart(p); } else { picked = key; say("This wire is selected. Press Delete to remove it."); render(); } }
      else if ((e.key === "Delete" || e.key === "Backspace") && (p || c.wires.some(function (w) { return w.id === key; }))) { picked = key; remove(); undoBtn.focus({ preventScroll: true }); }
      else if (p && move && !off(p)) {
        nudge(p, move[0], move[1]);
      } else if (p && (e.key === "r" || e.key === "R")) { picked = p.id; turn(); }
      else { return; }
      e.preventDefault();
    });
    board.addEventListener("keyup", function (e) { if (held && (e.key === " " || e.key === "Enter")) { e.preventDefault(); hold(null); } });
    board.addEventListener("focusout", function () { if (held && !drag) { hold(null); } });

    /* ---------- 7. Running: light, sound, time and the meter ---------- */
    function live() {   // shows the values of this moment, without drawing the board again
      c.parts.forEach(function (p) {
        var r = refs[p.id], mA, on;
        if (!r) { return; }
        if (r.glow) {
          mA = Math.max(0, sim.i(p.id) * 1000); on = mA > 0.3; var burnt = mA > 50;
          r.glow.setAttribute("opacity", on && !burnt ? Math.min(1, 0.25 + 0.75 * Math.sqrt(mA / 15)).toFixed(2) : 0);
          r.bulb.setAttribute("fill-opacity", on && !burnt ? 1 : 0.4);
          r.burst.classList.toggle("is-on", burnt);
        }
        if (r.waves) { r.waves.classList.toggle("is-on", sim.on(p.id)); }
        if (r.finger) { on = held === p.id ? 100 : touch; r.finger.classList.toggle("is-on", on > 0); r.finger.style.opacity = on ? (0.45 + on / 200).toFixed(2) : ""; }
        if (r.cap) { r.cap.classList.toggle("is-down", held === p.id); }
        if (r.level) { mA = Math.max(0, Math.min(1, sim.across(p.id) / 9)) * 36; r.level.setAttribute("height", mA.toFixed(1)); r.level.setAttribute("y", (-12 - mA).toFixed(1)); }
      });
      var push = held && find(held).type === "touch" ? 100 : touch;
      touchOut.textContent = push ? (push < 34 ? "Light" : push < 67 ? "Medium" : "Firm") + ", " + short(finger(push) / 1000) + " kΩ" : "Not touching";
      if (meter) {
        var v = c.probes[0] && c.probes[1] ? sim.read("meter") : null, kinds = sim.warnings.map(function (w) { return w.kind; });
        screen.textContent = v === null ? "– – –" : kinds.indexOf("meter-fuse") >= 0 ? "FUSE" : kinds.indexOf("ohm-live") >= 0 ? "– – –" : c.mode === "ohm" ? v === Infinity ? "OL" : v < 1 ? "0.0 Ω" : v >= 1000 ? short(v / 1000) + " kΩ" : short(v) + " Ω" : short(v) + (c.mode === "V" ? " V" : " mA");
        Object.keys(modeBtns).forEach(function (m) { modeBtns[m].classList.toggle("is-on", m === c.mode); modeBtns[m].setAttribute("aria-pressed", m === c.mode ? "true" : "false"); });
      }
      var p = o.numbers && picked && find(picked);
      info.hidden = !o.numbers;
      if (o.numbers) { info.textContent = !p ? "Tap a part to see its volts and milliamps." : pressed(p) || p.type === "slide" || p.type === "switch" ? title(p) + (pressed(p) ? "." : p.on ? " is on." : " is off.") : title(p) + ": " + short(Math.abs(sim.across(p.id))) + " V across it, " + short(Math.abs(sim.i(p.id)) * 1000) + " mA through it" + (p.type === "npn" ? ", " + (Math.abs(sim.ib(p.id)) * 1000).toFixed(3) + " mA into the base." : "."); }
      showTip();
    }

    var ticking = false, last = 0;
    function run() {   // time passes only while a capacitor is filling or emptying
      if (ticking || !c.parts.some(function (p) { return p.type === "capacitor"; })) { return; }
      ticking = true; last = 0; requestAnimationFrame(tick);
    }
    function tick(now) {
      if (!root.isConnected) { ticking = false; return; }
      var dt = last ? Math.min(0.1, (now - last) / 1000) : 0.016, n = Math.ceil(dt / 0.02), k, busy;
      last = now;
      for (k = 0; k < n; k++) { sim.step(dt / n); }
      if (!drag || !drag.moved) { live(); beep(); }
      busy = c.parts.some(function (p) { return p.type === "capacitor" && Math.abs(sim.i(p.id)) > 2e-6; });
      if (busy && sim.ok) { requestAnimationFrame(tick); } else { ticking = false; }
    }

    var audio = null, tone = null;
    function beep() {
      var on = sound && c.parts.some(function (p) { return p.type === "buzzer" && sim.on(p.id); });
      if (on && !tone) {
        try {
          audio = audio || new (window.AudioContext || window.webkitAudioContext)(); audio.resume();
          var gain = audio.createGain(); gain.gain.value = 0.04; gain.connect(audio.destination);
          tone = audio.createOscillator(); tone.type = "square"; tone.frequency.value = 2300; tone.connect(gain); tone.start();
        } catch (e) { tone = null; }
      } else if (!on && tone) { tone.stop(); tone = null; }
    }

    soundBtn.hidden = !((o.parts || []).indexOf("buzzer") >= 0 || c.parts.some(function (p) { return p.type === "buzzer"; }));
    if (calm()) { root.classList.add("cb--calm"); }
    var seen = !!frame.clientWidth;   // a hidden board (a later task of a lesson) cannot measure its parts: it is drawn again when it appears
    if (window.ResizeObserver) { new ResizeObserver(function () { size(); if (frame.clientWidth && !seen) { render(); } seen = !!frame.clientWidth; }).observe(frame); } else { window.addEventListener("resize", size); }
    var api = {
      root: root, sim: sim, say: say, get: function () { return JSON.parse(JSON.stringify(c)); },
      set: function (x) { before(); c = clean(x); picked = pending = null; sim.empty(); changed(); }, press: hold,
      touch: function (n) { touchIn.value = touch = n; recalc(); }, state: state, list: solverParts, title: function (id) { return title(find(id)); },
      nodes: function (id) { var p = find(id); return p ? legs(p).map(function (l, k) { return group(legRef(p, k)); }) : []; },
      node: function (ref) { var a = ref.split(":"), p = a[0] === "p" && find(a[1]); return a[0] === "p" && !p ? null : group(p ? legRef(p, Number(a[2])) : ref); },
      hint: function (list) { list = list || []; if (list.join() !== hints.join()) { hints = list; showHints(); } }
    };
    size(); changed();
    return api;
  }

  window.CircuitBench = { make: make, KINDS: KINDS, LEDS: LEDS, warnText: warnText, finger: finger };
})();
