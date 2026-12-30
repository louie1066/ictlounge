/* Circuit solver for Electronics Basic (electronics-course/ pages). It works out the voltages and currents in a battery circuit.
   It draws nothing: the Circuit Bench gives it a list of parts and shows the results. Works in the browser (window.CircuitSolve) and in Node (tests).

   Parts: { id, type, a, b, ... }. a and b are the names of the points (nodes) that the two legs join. Legs with the same name are joined.
     battery   a = +, b = -. "volts" (9), "ohms" inside (1.5)
     wire      joins a and b with no resistance
     switch    "closed": true joins a and b
     resistor  "ohms"
     buzzer    a = +, b = -. Sounds from 3 V, the right way round
     led       a = long leg (+), b = short leg. "vf": its voltage at 15 mA (2)
     diode     a = +, b = the end with the stripe (1N4001)
     capacitor a = +, b = -. "uF"
     npn       c, b, e = collector, base, emitter. "gain" (200)
     meter     a = red lead, b = black lead. "mode": "V", "mA" or "ohm" (ohm only works with the battery out)

   var sim = CircuitSolve.create(parts);  sim.solve();  sim.step(0.01) moves time on for the capacitors, in seconds.
   sim.setParts(parts).solve() after a change keeps the charge in the capacitors.
   Results: sim.v(node), sim.i(id) in amps (from a to b; for npn the collector current, and sim.ib(id) for the base), sim.across(id),
   sim.read(id) for a meter, sim.on(id) for an LED or a buzzer, sim.warnings = [{ id, kind }], sim.ok.
   Warning kinds: short, led-high, led-burn, hot, cap-reverse, meter-fuse, ohm-live.

   Method: nodal analysis. One equation for each point: the currents add up to 0. Curved parts are solved with Newton's method. */
(function (root) {
  "use strict";

  var VT = 0.02585, GMIN = 1e-10, CLOSED = 1e-3;
  var BUZZER_OHMS = 450, METER_V = 1e7, METER_MA = 1, FUSE = 0.2, OHM_TEST = 1e-4;

  function exp(x) { return x > 80 ? Math.exp(80) * (1 + x - 80) : Math.exp(x); }

  // Gaussian elimination with row swaps. Returns null when there is no single answer.
  function linear(A, z) {
    var n = z.length, k, r, c, p, f, t;
    for (k = 0; k < n; k++) {
      p = k;
      for (r = k + 1; r < n; r++) { if (Math.abs(A[r][k]) > Math.abs(A[p][k])) { p = r; } }
      if (Math.abs(A[p][k]) < 1e-18) { return null; }
      if (p !== k) { t = A[p]; A[p] = A[k]; A[k] = t; t = z[p]; z[p] = z[k]; z[k] = t; }
      for (r = k + 1; r < n; r++) {
        f = A[r][k] / A[k][k];
        if (f) { for (c = k; c < n; c++) { A[r][c] -= f * A[k][c]; } z[r] -= f * z[k]; }
      }
    }
    for (k = n - 1; k >= 0; k--) {
      for (c = k + 1; c < n; c++) { z[k] -= A[k][c] * z[c]; }
      z[k] /= A[k][k];
    }
    return z;
  }

  // One curved junction: current and slope at v. It is set so that the part has "vf" volts across it at "at" amps.
  function junction(p) {
    var nvt = 2 * VT, vf = p.type === "led" ? p.vf || 2 : 0.7, at = p.type === "led" ? 0.015 : 0.01;
    return { nvt: nvt, is: at / Math.exp(vf / nvt) };
  }

  // Stops a junction voltage from jumping too far in one round, so that Newton's method settles.
  function limit(now, old, nvt, is) {
    var crit = nvt * Math.log(nvt / (Math.SQRT2 * is));
    if (now > crit && Math.abs(now - old) > 2 * nvt) {
      if (old > 0) { return now > old ? old + nvt * Math.log(1 + (now - old) / nvt) : old - nvt * Math.log(1 + (old - now) / nvt); }
      return nvt * Math.log(now / nvt);
    }
    return now;
  }

  function create(parts) {
    var sim = { ok: true, warnings: [], time: 0 }, charge = {}, guess = {}, nodeOf = {}, count = 0, volts = [], amps = {}, base = {};

    // Wires join their points into one node. The rest get a number each.
    function number() {
      var up = {};
      function top(n) { while (up[n] !== n) { n = up[n]; } return n; }
      function add(n) { n = String(n); if (!(n in up)) { up[n] = n; } return n; }
      parts.forEach(function (p) {
        add(p.a != null ? p.a : p.c); add(p.b); if (p.type === "npn") { add(p.e); }
        if (p.type === "wire") { up[top(add(p.a))] = top(add(p.b)); }
      });
      var ids = {}; nodeOf = {}; count = 0;
      Object.keys(up).forEach(function (n) { var t = top(n); if (!(t in ids)) { ids[t] = count++; } nodeOf[n] = ids[t]; });
    }

    function N(n) { return nodeOf[String(n)]; }
    function at(n) { var k = N(n); return k == null ? 0 : volts[k] || 0; }

    // Solves the circuit once. dt = 0: the capacitors hold their voltage. Otherwise time moves on by dt.
    function run(dt) {
      var testing = parts.some(function (p) { return p.type === "meter" && p.mode === "ohm"; });
      var A, z, next, round, done;

      function G(a, b, g) { A[a][a] += g; A[b][b] += g; A[a][b] -= g; A[b][a] -= g; }
      function I(a, b, i) { z[a] -= i; z[b] += i; }          // i amps flow through the part from a to b
      function slope(a, b, c, d, g) { A[a][c] += g; A[a][d] -= g; A[b][c] -= g; A[b][d] += g; }   // current a to b, set by the voltage c to d
      function curve(p, key, a, b, is, nvt) {                // junction from a to b: its current and slope at the last guess
        var old = guess[p.id + key] || 0, v = limit(volts[a] - volts[b], old, nvt, is), e = exp(v / nvt);
        if (Math.abs(v - (volts[a] - volts[b])) > 1e-5) { done = false; }
        guess[p.id + key] = v;
        return { v: v, i: is * (e - 1), g: is * e / nvt };
      }

      function stamp(p) {
        var a = N(p.a), b = N(p.b), g, q;
        if (p.type === "battery") {
          g = 1 / (p.ohms || 1.5); G(a, b, g); I(a, b, -g * (p.volts == null ? 9 : p.volts));
          amps[p.id] = function () { return ((p.volts == null ? 9 : p.volts) - at(p.a) + at(p.b)) * g; };   // out of the + end
        } else if (p.type === "led" || p.type === "diode") {
          var j = junction(p); q = curve(p, "", a, b, j.is, j.nvt);
          G(a, b, q.g); I(a, b, q.i - q.g * q.v);
          amps[p.id] = function () { return j.is * (exp((at(p.a) - at(p.b)) / j.nvt) - 1); };
        } else if (p.type === "capacitor") {
          var F = (p.uF || 100) * 1e-6, was = charge[p.id] || 0;
          g = dt ? F / dt : 1e3; G(a, b, g); I(a, b, -g * was);
          amps[p.id] = function () { return (at(p.a) - at(p.b) - was) * g; };
        } else if (p.type === "npn") {
          var c = N(p.c), e = N(p.e), is = 1e-14, bf = p.gain || 200, br = 4;
          var f = curve(p, "e", b, e, is, VT), r = curve(p, "c", b, c, is, VT);
          G(b, e, f.g / bf); I(b, e, (f.i - f.g * f.v) / bf);
          G(b, c, r.g / br); I(b, c, (r.i - r.g * r.v) / br);
          slope(c, e, b, e, f.g); slope(c, e, b, c, -r.g); I(c, e, f.i - f.g * f.v - (r.i - r.g * r.v));
          var now = function () { return { f: is * (exp((at(p.b) - at(p.e)) / VT) - 1), r: is * (exp((at(p.b) - at(p.c)) / VT) - 1) }; };
          amps[p.id] = function () { var x = now(); return x.f - x.r - x.r / br; };
          base[p.id] = function () { var x = now(); return x.f / bf + x.r / br; };
        } else if (p.type === "meter" && p.mode === "ohm") {
          I(a, b, -OHM_TEST); amps[p.id] = function () { return OHM_TEST; };
        } else {
          g = p.type === "resistor" ? 1 / p.ohms : p.type === "buzzer" ? 1 / BUZZER_OHMS : p.type === "switch" ? (p.closed ? 1 / CLOSED : 0)
            : p.type === "meter" ? 1 / (p.mode === "mA" ? METER_MA : METER_V) : 0;
          if (p.type === "buzzer") {                          // passes current one way only. After 60 rounds it stops changing its mind near 0 V
            if (round < 60) { guess[p.id] = at(p.a) < at(p.b); }
            if (guess[p.id]) { g = GMIN; }
          }
          G(a, b, g); amps[p.id] = function () { return (at(p.a) - at(p.b)) * g; };
        }
      }

      var live = parts.filter(function (p) { return p.type !== "wire" && !(testing && p.type === "battery"); });
      var ref = live.filter(function (p) { return p.type === "battery"; })[0] || live.filter(function (p) { return p.type === "meter"; })[0];
      var zero = ref ? N(ref.b) : 0;
      if (volts.length !== count) { volts = []; for (var k = 0; k < count; k++) { volts.push(0); } guess = {}; }
      amps = {}; base = {};
      if (!count) { return true; }

      for (round = 0; round < 300; round++) {
        A = []; z = []; done = true;
        for (var m = 0; m < count; m++) { A.push([]); z.push(0); for (var n = 0; n < count; n++) { A[m].push(m === n ? GMIN : 0); } }
        A[zero][zero] += 1e6;                                 // this point is 0 V (the - end of the battery)
        live.forEach(stamp);
        next = linear(A, z);
        if (!next) { return false; }
        for (m = 0; m < count; m++) { if (Math.abs(next[m] - volts[m]) > 1e-6) { done = false; } }
        volts = next;
        if (done && round) { return true; }
      }
      return false;
    }

    function warn() {
      var testing = parts.some(function (p) { return p.type === "meter" && p.mode === "ohm"; });
      sim.warnings = [];
      function add(p, kind) { sim.warnings.push({ id: p.id, kind: kind }); }
      parts.forEach(function (p) {
        var i = Math.abs(sim.i(p.id));
        if (p.type === "battery" && testing) { add(p, "ohm-live"); return; }
        if (p.type === "battery" && i > 1) { add(p, "short"); }
        if (p.type === "led" && i > 0.02) { add(p, i > 0.05 ? "led-burn" : "led-high"); }
        if (p.type === "resistor" && i * i * p.ohms > 0.25) { add(p, "hot"); }
        if (p.type === "capacitor" && sim.across(p.id) < -0.5) { add(p, "cap-reverse"); }
        if (p.type === "meter" && p.mode === "mA" && i > FUSE) { add(p, "meter-fuse"); }
      });
    }

    function part(id) { return parts.filter(function (p) { return p.id === id; })[0]; }

    sim.setParts = function (list) { parts = list; number(); guess = {}; volts = []; return sim; };
    sim.solve = function () { sim.ok = run(0); warn(); return sim; };
    sim.step = function (dt) {
      sim.ok = run(dt);
      parts.forEach(function (p) { if (p.type === "capacitor") { charge[p.id] = at(p.a) - at(p.b); } });
      sim.time += dt; warn(); return sim;
    };
    sim.empty = function () { charge = {}; sim.time = 0; return sim; };   // empties every capacitor
    sim.v = at;
    sim.i = function (id) { return amps[id] ? amps[id]() : 0; };
    sim.ib = function (id) { return base[id] ? base[id]() : 0; };
    sim.across = function (id) { var p = part(id); return p ? p.type === "npn" ? at(p.c) - at(p.e) : at(p.a) - at(p.b) : 0; };
    sim.on = function (id) {
      var p = part(id);
      return !!p && (p.type === "led" ? sim.i(id) > 0.0005 : p.type === "buzzer" ? sim.across(id) >= 3 : false);
    };
    sim.read = function (id) {   // volts, milliamps or ohms. Infinity = no path ("OL" on a real meter)
      var p = part(id);
      if (!p || p.type !== "meter") { return null; }
      if (p.mode === "V") { return sim.across(id); }
      if (p.mode === "mA") { return sim.i(id) * 1000; }
      var ohms = Math.abs(sim.across(id)) / OHM_TEST;
      return ohms > 2e7 ? Infinity : ohms;
    };
    number();
    return sim;
  }

  var API = { create: create };
  if (typeof module !== "undefined" && module.exports) { module.exports = API; } else { root.CircuitSolve = API; }
})(typeof window !== "undefined" ? window : this);
