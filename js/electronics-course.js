/* Electronics Basic (electronics-course/ pages). The lesson player is js/py-course.js, the same as the other courses. This file puts the
   Circuit Bench (js/circuit-bench.js) into the tasks, shows the numbered steps beside it and marks the circuits, as window.ElectronicsCourse.
   Load js/circuit-solve.js and js/circuit-bench.js first. Styles: css/circuit-bench.css and css/electronics-course.css.

   A code step has "elec": {
     board, cols, rows, parts, values, meter, modes, numbers     as for CircuitBench.make
     start    the circuit at the beginning
     answer   the finished circuit. The help ladder puts it on the board, and the tests mark it
     steps    the numbered steps (below)
     ask      questions under the board: { say, options: ["Yes", "No"], answer: 0 }, or { say, unit: "Ω", answer: 4700, tol: 10 } (tol: % either way) }

   A numbered step: { say, tap, done, on, once, word }
     say    what to do, as HTML. Name the exact thing: "Tap the <b>+ dot</b> on the battery. Then tap the <b>+ dot</b> on the buzzer."
     tap    what lights up on the board, in order, as for bench.hint: ["p:B1:0", "p:Z1:0"]. The step ticks itself when it is done:
              two points           they are joined by wires            ["add:led"]          there is one more LED than before
              a switch             it is on (or off, with on: false)  a button or pad      it is pressed
              ["probe0", point]    the red probe is on that point     ["W1", "do:delete"]  it is gone
              ["R1", "value:470"]  pick the part, then that value (use it with "done")
              another part or button: it is picked, or that button was used
     done   a check (below) that decides instead. "next": the learner presses Next, for a step such as "Look at the meter"
     once   true: the step stays ticked, also when a later step takes it apart again
     word   ["circuit", "A circuit is a loop that current can flow round."]: explains a new word under the step

   Naming parts, in the checks: "led" = every LED, "led:red", "resistor:470", "thing:Coin", "switch:2" = the second switch, or an id such as "D1".
   "when" sets the switches for a check: { "switch": true, "button:1": false, "touch": 50, flip: true }. true = on or pressed. What is not named is on, or off
   with all: false. A slide switch that is not named may be either way. touch is 0 to 100. flip turns the battery round.

   Checks, each with "label" and "fail" (what to say when nothing better is known):
     part      at least "min" (1) and at most "max" parts of "kind"
     works     every part in "on" works (lights, sounds or carries current), and none in "off" does. "when"
     safe      nothing burns, gets hot or makes a short circuit, for every way to set the switches. flip: true also tries the battery the wrong way round
     amps      "of" has "min" to "max" milliamps through it. "when"
     volts     the same, in volts across it
     series    the parts in "of" are on one path: take one out, and the others stop
     parallel  the parts in "of" have a path each: take one out, and the others go on
     rule      two of "press" work "light" as "is" says: "AND" or "OR"
     each      every "press" lights a "light" of its own
     stays_on  hold "hold" for "seconds" (2), then let go: "of" stays bright for "bright" seconds or more, and is out after "out" seconds
               "fade": for a light that fades at once: it takes this many seconds or more to go out (use "bright": 0 with it)
     meter     the probes are on "of", the meter is on "mode", and it shows "min" to "max" (leave out "of" for any place)
     asks      every question in "ask" is right

   Parts: 1. Finding parts and setting switches   2. What is wrong?   3. Checks   4. The numbered steps   5. The task */
(function () {
  "use strict";

  const RING = "The orange ring shows where to tap.", Bench = window.CircuitBench, KINDS = Bench.KINDS;
  function el(tag, cls, text, parent) {
    const e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function button(cls, text, fn, parent) { const b = el("button", cls, text, parent); b.type = "button"; b.addEventListener("click", fn); return b; }
  function low(t) { return /^LED/.test(t) ? t : t.charAt(0).toLowerCase() + t.slice(1); }
  function up(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function an(t) { return (/^(LED|[aeio])/i.test(t) ? "an " : "a ") + t; }
  function num(v) { return String(Math.abs(v) < 10 ? Math.round(v * 100) / 100 : Math.round(v * 10) / 10); }

  /* ---------- 1. Finding parts and setting switches ---------- */

  // Everything the checks need to know about the circuit on a bench
  function read(bench) {
    const c = bench.get(), b = { parts: c.parts, probes: c.probes, mode: c.mode, list: bench.list(), legs: {}, name: {} };
    c.parts.forEach(function (p) { b.legs[p.id] = bench.nodes(p.id); b.name[p.id] = low(bench.title(p.id)).replace(/^(resistor|capacitor) (.+)/, "$2 $1"); });
    b.nets = nets(b.list);
    b.meter = c.probes[0] && c.probes[1] ? [bench.node(c.probes[0]), bench.node(c.probes[1])] : null;
    return b;
  }
  function nets(list) {                   // gives a function: point -> the name of everything that wires join to it
    const to = {};
    function top(n) { while (to[n] && to[n] !== n) { n = to[n]; } return n; }
    list.forEach(function (x) { if (x.type === "wire") { to[top(x.a)] = top(x.b); } });
    return top;
  }
  function pick(b, what) {
    if (Array.isArray(what)) { return what.reduce(function (all, w) { return all.concat(pick(b, w)); }, []); }
    const a = what.split(":"), all = b.parts.filter(function (p) { return p.type === a[0]; });
    if (!KINDS[a[0]]) { return b.parts.filter(function (p) { return p.id === what; }); }
    if (a.length < 2) { return all; }
    if (["switch", "slide", "button", "touch"].indexOf(a[0]) >= 0) { return all.slice(a[1] - 1, a[1]); }
    return all.filter(function (p) { return a[0] === "thing" ? p.name === a[1] : String(p.value) === a[1]; });
  }
  function called(what) { const a = String(what).split(":"), k = KINDS[a[0]]; return !k ? "part" : a[0] === "led" ? (a[1] ? a[1] + " LED" : "LED") : a[0] === "thing" && a[1] ? a[1].toLowerCase() : (a[0] === "resistor" && a[1] ? a[1] + " Ω " : "") + low(k.name); }

  const HAND = { "switch": 1, slide: 1, button: 1, touch: 1 };   // the parts that a person works
  // The settings to try for "when": a list of { part id: on? }. More than one only when a slide switch is not named
  function settings(b, when) {
    when = when || {};
    let out = [{}];
    b.parts.filter(function (p) { return HAND[p.type]; }).forEach(function (p) {
      const key = Object.keys(when).filter(function (k) { return k !== "all" && k !== "flip" && pick(b, k).indexOf(p) >= 0; }).pop();
      const values = key ? [when[key]] : p.type === "slide" ? [true, false] : [when.all !== false];
      out = [].concat.apply([], values.map(function (v) { return out.map(function (o) { const n = Object.assign({}, o); n[p.id] = v; return n; }); }));
    });
    return out;
  }
  function every(b) {                     // every way to set the switches
    return b.parts.filter(function (p) { return HAND[p.type]; }).slice(0, 5).reduce(function (all, p) {
      return [].concat.apply([], [false, true].map(function (v) { return all.map(function (o) { const n = Object.assign({}, o); n[p.id] = v; return n; }); }));
    }, [{}]);
  }
  // The solver's list with those settings. o: { flip, without: part id, turned: part id, meter: keep an ohmmeter, dry: capacitors stay empty }
  function solverList(b, set, o) {
    o = o || {};
    return b.list.filter(function (x) { return !(x.part && x.part === o.without) && (x.type !== "meter" || x.mode !== "ohm" || o.meter); }).map(function (x) {
      const y = Object.assign({}, x), v = set[x.part];
      if (x.of === "touch") { y.ohms = Bench.finger(v === true ? 100 : Number(v) || 0); }
      else if (x.type === "switch" && v !== undefined) { y.closed = x.id === x.part + "-" ? !v : !!v; }
      if (x.part && (x.part === o.turned || (o.flip && x.type === "battery"))) { y.a = x.b; y.b = x.a; }
      return y;
    });
  }
  function solve(b, set, o) {
    const list = solverList(b, set, o), sim = window.CircuitSolve.create(list).solve();
    if (!(o && o.dry) && list.some(function (x) { return x.type === "capacitor"; })) { for (let k = 0; k < 400 && sim.ok; k++) { sim.step(0.1); } }   // 40 s: the capacitors have settled
    return sim;
  }
  function works(sim, p) { return p.type === "led" || p.type === "buzzer" ? sim.on(p.id) && sim.i(p.id) < 0.05 : Math.abs(sim.i(p.id)) > 1e-4; }

  /* ---------- 2. What is wrong? ---------- */

  function legName(p, k) {
    const n = KINDS[p.type].names[k];
    return n === "plus" || n === "minus" ? (n === "plus" ? "+" : "−") + " side" : n.replace(/, (.*)/, " ($1)");
  }
  function its(b, p, k) {                 // "its long leg (plus)", or "its other leg" for a part that works either way round
    const n = legName(p, k), plain = /^(leg|pad|end) \d$/.exec(n);
    return !plain ? "its " + n : freeLegs(b, p).map(function (free, i) { return free && b.nets(b.legs[p.id][i]); }).filter(function (n, i, all) { return n && all.indexOf(n) === i; }).length > 1 ? "its " + plain[1] + "s" : "its other " + plain[1];
  }
  function freeLegs(b, p) {              // for each leg: is it joined to nothing?
    return b.legs[p.id].map(function (n) {
      return !b.parts.some(function (q) { return q !== p && b.legs[q.id].some(function (m) { return b.nets(m) === b.nets(n); }); })
        && !(b.meter && b.meter.some(function (m) { return b.nets(m) === b.nets(n); }));
    });
  }
  function loose(b, p) {                  // the leg of p that is joined to nothing: its number, or -1
    const free = freeLegs(b, p);
    if (p.type === "slide") { return free[1] ? 1 : free[0] && free[2] ? 0 : -1; }   // one outside leg is enough
    return free.indexOf(true);
  }
  function why(b, set, p, o) {            // why p does not work, or "" if this does not know
    const sim = solve(b, set, o), title = "the " + b.name[p.id];
    if (!b.parts.some(function (q) { return q.type === "battery"; })) { return "There is no battery on the board, so nothing can push the current."; }
    const bad = Bench.warnText(sim.warnings);
    if (bad) { return bad; }
    let k = loose(b, p);
    if (k >= 0) { return up(title) + " is not joined up yet. Join " + its(b, p, k) + "."; }
    const ends = b.legs[p.id].map(b.nets);
    if (ends.length === 2 && ends[0] === ends[1]) { return "Both legs of " + title + " are joined together, so the current goes past it. Give each leg its own place."; }
    if (!(o && o.flip)) {
      const turned = [p].concat(b.parts).filter(function (q) { return /^(led|buzzer|diode|capacitor)$/.test(q.type); }).filter(function (q) { return works(solve(b, set, { turned: q.id }), p); })[0];
      if (turned) { return "The " + b.name[turned.id] + " is the wrong way round. Its " + legName(turned, 0) + " must face the + side of the battery."; }
    }
    const other = b.parts.filter(function (q) { k = loose(b, q); return k >= 0 && b.legs[q.id].some(function (n, i) { return i !== k && b.parts.some(function (r) { return r !== q && b.legs[r.id].some(function (m) { return b.nets(m) === b.nets(n); }); }); }); })[0];
    if (other) { k = loose(b, other); return "There is a gap in the loop at the " + b.name[other.id] + ". Join " + its(b, other, k) + "."; }
    if (p.type === "buzzer" && sim.across(p.id) > 0.3) { return "Only " + num(sim.across(p.id)) + " V reaches the buzzer. That is not enough to make a sound."; }
    return "";
  }

  /* ---------- 3. Checks ---------- */

  function missing(what) { return "There is no " + called(what) + " on the board yet."; }
  function range(v, c) { return (c.min === undefined || v >= c.min) && (c.max === undefined || v <= c.max); }
  function setText(set, b) {              // " with the switch on and the push button let go"
    const list = Object.keys(set).map(function (id) { const p = b.parts.filter(function (q) { return q.id === id; })[0], v = set[id]; return "the " + b.name[id] + (p.type === "button" || p.type === "touch" ? v ? " pressed" : " let go" : v ? " on" : " off"); });
    return list.length ? " with " + list.join(" and ") : "";
  }
  function first(b, c, test) {            // the settings that pass, or the reason from the first ones that do not
    let bad = "";
    const ok = settings(b, c.when).some(function (set) { const m = test(set); if (m && !bad) { bad = m; } return !m; });
    return ok ? "" : bad;
  }

  const CHECKS = {
    part: function (b, c) {
      const n = pick(b, c.kind).length, least = c.min === undefined ? 1 : c.min;
      if (!n && /^(resistor|capacitor):/.test(c.kind) && pick(b, c.kind.split(":")[0]).length) { return c.fail; }   // the part is there, but with another value
      return n < least ? n ? "You have " + n + " of the " + least + " you need: " + called(c.kind) + "." : missing(c.kind) : c.max !== undefined && n > c.max ? "There are too many: " + n + ". You need " + c.max + "." : "";
    },
    works: function (b, c) {
      const gone = [].concat(c.on || [], c.off || []).filter(function (w) { return !pick(b, w).length; })[0];
      if (gone) { return missing(gone); }
      const o = { flip: !!(c.when && c.when.flip) };
      return first(b, c, function (set) {
        const sim = solve(b, set, o), dead = pick(b, c.on || []).filter(function (p) { return !works(sim, p); })[0], live = pick(b, c.off || []).filter(function (p) { return works(sim, p); })[0];
        if (dead) { return why(b, set, dead, o) || c.fail; }
        return live ? "The " + b.name[live.id] + " should be off" + setText(set, b) + ", but it is on. " + c.fail : "";
      });
    },
    safe: function (b, c) {
      const sets = every(b);
      let bad = "";
      (c.flip ? [false, true] : [false]).some(function (flip) {
        return sets.some(function (set) {
          const text = Bench.warnText(solve(b, set, { flip: flip }).warnings);
          if (text) { bad = text + (Object.keys(set).length ? " It happens" + setText(set, b) + (flip ? ", when the battery is the wrong way round." : ".") : flip ? " It happens when the battery is the wrong way round." : ""); }
          return !!text;
        });
      });
      return bad;
    },
    amps: function (b, c) { return amount(b, c, "mA", function (sim, p) { return Math.abs(sim.i(p.id)) * 1000; }, " through the "); },
    volts: function (b, c) { return amount(b, c, "V", function (sim, p) { return Math.abs(sim.across(p.id)); }, " across the "); },
    series: function (b, c) { return paths(b, c, true); },
    parallel: function (b, c) { return paths(b, c, false); },
    rule: function (b, c) {
      const keys = pick(b, c.press), lamp = pick(b, c.light)[0];
      if (keys.length !== 2) { return "This circuit needs 2 of these: " + called(c.press) + ". You have " + keys.length + "."; }
      if (!lamp) { return missing(c.light); }
      let bad = "";
      [[true, true], [true, false], [false, true], [false, false]].some(function (v) {
        const set = {}; keys.forEach(function (k, i) { set[k.id] = v[i]; });
        const want = c.is === "AND" ? v[0] && v[1] : v[0] || v[1], got = works(solve(b, set), lamp);
        if (want !== got) { bad = want && v[0] && v[1] ? why(b, set, lamp) || c.fail : "With one " + called(c.press) + " " + (v[0] !== v[1] ? "on and the other off" : "off and the other off too") + ", the " + b.name[lamp.id] + " is " + (got ? "on" : "off") + ". It should be " + (want ? "on" : "off") + ". " + c.fail; }
        return !!bad;
      });
      return bad;
    },
    each: function (b, c) {
      const keys = pick(b, c.press), lamps = pick(b, c.light), taken = {};
      if (!keys.length) { return missing(c.press); }
      if (!lamps.length) { return missing(c.light); }
      function lit(on) { const set = {}; keys.forEach(function (k) { set[k.id] = k === on; }); const sim = solve(b, set); return lamps.filter(function (p) { return works(sim, p); }); }
      if (lit(null).length) { return "The " + b.name[lit(null)[0].id] + " is on before you press anything. " + c.fail; }
      let bad = "";
      keys.some(function (k, n) {
        const got = lit(k), nth = "Number " + (n + 1) + " of your " + called(c.press) + "s";
        if (!got.length) { const set = {}; set[k.id] = true; keys.forEach(function (q) { if (q !== k) { set[q.id] = false; } }); const spare = lamps.filter(function (p) { return !taken[p.id]; })[0]; bad = nth + " does not light an LED yet. " + (loose(b, k) >= 0 ? "It is not joined up." : spare && loose(b, spare) >= 0 ? why(b, set, spare) : c.fail); }
        else if (got.length > 1) { bad = nth + " lights " + got.length + " LEDs. It should light only one."; }
        else if (taken[got[0].id]) { bad = "Two of your " + called(c.press) + "s light the " + b.name[got[0].id] + ". Each one needs its own LED."; }
        else { taken[got[0].id] = true; }
        return !!bad;
      });
      return bad;
    },
    stays_on: function (b, c) {
      const p = pick(b, c.of)[0], key = pick(b, c.hold || "button")[0], bright = c.bright === undefined ? 1 : c.bright;
      if (!p) { return missing(c.of); }
      if (!key) { return missing(c.hold || "button"); }
      return first(b, { when: Object.assign({ all: true }, c.when) }, function (set) {
        const down = Object.assign({}, set), let_go = Object.assign({}, set), DT = 0.02;
        down[key.id] = true; let_go[key.id] = false;
        if (works(solve(b, let_go), p)) { return "The " + b.name[p.id] + " is on before you press the " + b.name[key.id] + "."; }
        const sim = solve(b, down, { dry: true }), open = solverList(b, let_go);
        let k, t = 0, lasts = 0;
        for (k = 0; k < (c.seconds || 2) / DT; k++) { sim.step(DT); }
        if (!works(sim, p)) { return why(b, down, p) || c.fail; }
        const full = sim.i(p.id);
        sim.setParts(open).solve();
        while (works(sim, p) && t < (c.out || bright + 1)) { sim.step(DT); t += DT; if (sim.i(p.id) > 0.9 * full) { lasts = t; } }
        if (c.fade && t < c.fade) { return "The " + b.name[p.id] + " goes out " + num(t) + " seconds after you let go. It should take " + c.fade + " seconds or more. " + c.fail; }
        if (lasts < bright) { return "The " + b.name[p.id] + " stays bright for " + num(lasts) + " seconds after you let go. It should be " + bright + " seconds or more. " + c.fail; }
        return c.out && works(sim, p) ? "The " + b.name[p.id] + " is still on after " + c.out + " seconds." : "";
      });
    },
    meter: function (b, c) {
      const word = { V: "Volts", mA: "mA", ohm: "Ohms" }[c.mode], unit = { V: " V", mA: " mA", ohm: " Ω" }[c.mode];
      if (!b.meter) { return "Put both probes on the board first: tap a probe, then tap a point."; }
      if (b.mode !== c.mode) { return "The meter is on " + { V: "Volts", mA: "mA", ohm: "Ohms" }[b.mode] + ". Tap " + word + "."; }
      const set = {}; b.parts.forEach(function (p) { if (HAND[p.type] && p.type !== "button" && p.type !== "touch") { set[p.id] = !!p.on; } else if (HAND[p.type]) { set[p.id] = false; } });
      const sim = solve(b, set, { meter: true }), v = sim.read("meter"), bad = Bench.warnText(sim.warnings);
      if (bad) { return bad; }
      if (c.of) {
        const p = pick(b, c.of)[0];
        if (!p) { return missing(c.of); }
        const ends = [b.legs[p.id][0], b.legs[p.id][b.legs[p.id].length > 2 ? 2 : 1]].map(b.nets).sort().join("|"), on = b.meter.map(b.nets).sort().join("|");
        if (c.mode !== "mA" && ends !== on) { return "The probes are not on the " + b.name[p.id] + " yet. Put one probe on each side of it."; }
      }
      if (v === Infinity) { return "The meter shows OL. There is no path between the probes."; }
      if (c.mode === "mA" && Math.abs(v) < 0.01) { return "No current goes through the meter. It must be part of the loop: take out a wire and put the probes in its place."; }
      if (v < -0.01 && c.mode !== "ohm") { return "The meter shows a minus number. Swap the two probes, so that red is nearer to the + side of the battery."; }
      return range(v, c) ? "" : "The meter shows " + num(v) + unit + ". " + c.fail;
    }
  };
  function amount(b, c, unit, value, where) {
    const list = pick(b, c.of);
    if (!list.length) { return missing(c.of); }
    return first(b, c, function (set) {
      const sim = solve(b, set), wrong = list.filter(function (p) { return !range(value(sim, p), c); })[0];
      if (!wrong) { return ""; }
      const v = value(sim, wrong);
      return (v < 0.05 && c.min && why(b, set, wrong)) || "There " + (unit === "V" ? "are " : "is ") + num(v) + " " + unit + where + b.name[wrong.id] + ". " + c.fail;
    });
  }
  function paths(b, c, series) {
    const list = pick(b, c.of);
    if (list.length < 2) { return "You need two parts for this. " + c.fail; }
    return first(b, c, function (set) {
      const sim = solve(b, set), dead = list.filter(function (p) { return !works(sim, p); })[0];
      if (dead) { return why(b, set, dead) || c.fail; }
      let bad = "";
      list.some(function (p) {
        const without = solve(b, set, { without: p.id }), q = list.filter(function (x) { return x !== p && works(without, x) === series; })[0];
        if (q) { bad = "Take out the " + b.name[p.id] + ", and the " + (b.name[q.id] === b.name[p.id] ? "other one" : b.name[q.id]) + (series ? " still works. So they are not on one path. " : " stops too. So they do not have a path each. ") + c.fail; }
        return !!q;
      });
      return bad;
    });
  }

  // One line for each check: { ok, message }. answers: what the learner chose or typed under the board
  function mark(bench, checks, asks, answers) {
    const b = read(bench);
    return (checks || []).map(function (c) {
      const text = c.type === "asks" ? askMarks(asks, answers).map(function (r) { return r.message; }).filter(Boolean)[0] : CHECKS[c.type] ? CHECKS[c.type](b, Object.assign({}, c, { fail: c.fail || "This is not right yet." })) : "Unknown check: " + c.type;
      return { ok: !text, message: String(text || "").trim() };
    });
  }
  function toNumber(t) {                  // "4,700", "4.7k", "4k7" and "4.7 kΩ" are all 4700
    t = String(t).replace(/[\s,]|Ω|ohms?/gi, "");
    const m = /^(\d*\.?\d+|\d+\.?)(k?)(\d*)$/i.exec(t);
    return !m || (m[3] && (!m[2] || m[1].indexOf(".") >= 0)) ? NaN : Number(m[3] ? m[1] + "." + m[3] : m[1]) * (m[2] ? 1000 : 1);
  }
  function askMarks(asks, answers) {
    return (asks || []).map(function (a, k) {
      const got = (answers || [])[k], n = "Question " + (k + 1) + ": ";
      if (got === undefined || got === null || got === "") { return { ok: false, message: n + "you have not answered it yet." }; }
      if (a.options) { return { ok: got === a.answer, message: got === a.answer ? "" : n + "“" + a.options[got] + "” is not right. " + (a.fail || "Test it again on the board.") }; }
      const v = toNumber(got), ok = Math.abs(v - a.answer) <= Math.abs(a.answer) * (a.tol === undefined ? 1 : a.tol) / 100 + 1e-9;
      return { ok: ok, message: ok ? "" : n + (isNaN(v) ? "type a number." : (a.fail || "that number is not right. Measure again.")) };
    });
  }

  /* ---------- 4. The numbered steps ---------- */

  // o: { steps, start, save(), ended(yes) }. ended(yes) is told when the last step is done. Gives back { see(bench, what), state(info), ticked(), tick(list), finish() }
  function guide(place, o) {
    const box = el("section", "elc-guide", null, place), head = el("div", "elc-head", null, box), count = el("p", "elc-count", null, head), list = el("ol", "elc-steps", null, box);
    const all = button("py-linkbtn elc-all", "Show all steps", function () { const open = box.classList.toggle("is-all"); all.textContent = open ? "Show one step" : "Show all steps"; all.setAttribute("aria-expanded", open ? "true" : "false"); }, head);
    const note = el("p", "elc-note"), end = el("p", "elc-end", "All steps done. Tap Submit to check your work.", box);
    let bench = null, info = {}, now = -2, base = -2, wires = 0, stuck = false, ticks = {}, used = {};
    box.setAttribute("aria-label", "What to do"); all.setAttribute("aria-expanded", "false");
    count.setAttribute("role", "status"); note.setAttribute("role", "status");
    const rows = o.steps.map(function (s, k) {
      const li = el("li", "elc-step", null, list); li.setAttribute("data-n", k + 1);
      const say = el("div", "elc-say", null, li);
      say.innerHTML = s.say;
      if (s.word) { const w = el("p", "elc-word", null, li); el("strong", null, up(s.word[0]) + ": ", w); w.appendChild(document.createTextNode(s.word[1])); }
      if (s.done === "next") { button("quiz-button elc-next", "Next", function () { ticks[k] = true; look(); o.save(); const n = rows[now]; if (n) { n.tabIndex = -1; n.focus({ preventScroll: true }); } }, li); }
      return li;
    });

    function joined(a, b) { const n = nets(bench.list()), x = bench.node(a), y = bench.node(b); return !!x && !!y && n(x) === n(y); }
    function point(t) { return /^[hp]:/.test(t); }
    function kindOf(add) { const t = add.slice(4); return KINDS[t] ? t : "thing:" + t; }
    function lasting(s) { const t = s.tap || []; return !s.once && s.done !== "next" && (typeof s.done === "object" || (point(t[0] || "") && t.length > 1) || (t[0] || "").indexOf("add:") === 0); }   // these steps are looked at again each time
    function isDone(s, k) {
      const t = s.tap || [], c = bench.get(), last = t[t.length - 1] || "";
      if (s.done === "next") { return false; }
      if (s.done) { return mark(bench, [s.done])[0].ok; }
      if (last === "do:delete") { return !c.parts.concat(c.wires).some(function (x) { return x.id === t[0]; }); }
      if (last.indexOf("add:") === 0) {
        const what = kindOf(last), had = pick({ parts: (o.start && o.start.parts) || [] }, what).length, more = o.steps.slice(0, k + 1).filter(function (x) { const y = x.tap || []; return y[y.length - 1] === last; }).length;
        return pick({ parts: c.parts }, what).length >= had + more;
      }
      if (/^probe[01]$/.test(t[0]) && point(last)) { const r = c.probes[Number(t[0].slice(5))]; return !!r && joined(r, last); }
      if (t.length > 1 && point(t[0]) && point(last)) { return joined(t[0], last); }
      if (last === "do:sound") { return !!info.sound; }
      if (last === "do:symbols") { return !!info.symbols; }
      if (last === "do:touch") { return info.touch > 0; }
      if (/^do:(V|mA|ohm)$/.test(last)) { return info.mode === last.slice(3); }
      if (last.indexOf("do:") === 0) { return !!used[last]; }
      const p = c.parts.filter(function (x) { return x.id === last; })[0];
      if (p && (p.type === "switch" || p.type === "slide")) { return !!p.on === (s.on !== false); }
      if (p && (p.type === "button" || p.type === "touch")) { return info.held === p.id; }
      return info.picked === last;
    }
    function lights(s) {                  // which of the things to tap comes next
      const t = s.tap || [], at = t.findIndex(function (x) { return x === info.pending || (info.pending && point(x) && point(info.pending) && bench.node(x) === bench.node(info.pending)); });   // another hole of the same line is just as good
      if (at >= 0) { return t.filter(function (x, k) { return k !== at; }).slice(0, 1); }
      if (t.length > 1 && t[0] === info.picked) { return t.slice(1, 2); }
      return t.slice(0, 1);
    }
    let follow = 0, was = "";
    function show(list) {                 // lights up the next thing to tap, and moves the page or the board when it is out of sight
      const next = list.join();
      bench.hint(list);
      if (next === was || !next) { return; }
      const early = !was; was = next; window.clearTimeout(follow);
      if (early) { return; }
      follow = window.setTimeout(function go() {
        const n = bench.root.querySelector(".cb-hint, .is-hint"), frame = bench.root.querySelector(".cb-frame");
        if (!n || !n.getClientRects().length) { return; }
        if (bench.state().held) { follow = window.setTimeout(go, 300); return; }
        const how = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", r = n.getBoundingClientRect(), f = frame.getBoundingClientRect(), g = place.getBoundingClientRect();
        if (frame.contains(n) && (r.left < f.left + 20 || r.right > f.right - 20)) { frame.scrollBy({ left: (r.left + r.right) / 2 - (f.left + f.right) / 2, behavior: how }); }
        const top = g.right > r.left && g.left < r.right ? Math.max(76, g.bottom) + 12 : 76, bottom = window.innerHeight - 24;   // under the steps when they lie over the board
        if (r.top < top || r.bottom > bottom) { window.scrollBy({ top: r.top < top ? r.top - top - 60 : r.bottom - bottom + 60, behavior: how }); }
      }, 250);
    }
    function look() {
      if (!bench) { return; }
      let k = 0;
      for (; k < o.steps.length; k++) {
        if (ticks[k] && !lasting(o.steps[k])) { continue; }
        if (!isDone(o.steps[k], k)) { break; }
        ticks[k] = true;
      }
      if (k < o.steps.length && lasting(o.steps[k])) { delete ticks[k]; }
      const step = o.steps[k];
      if (k !== now) {
        now = k; stuck = false; used = {};
        rows.forEach(function (li, n) {
          li.classList.toggle("is-done", n < k || !!ticks[n]); li.classList.toggle("is-now", n === k);
          if (n === k) { li.setAttribute("aria-current", "step"); li.appendChild(note); } else { li.removeAttribute("aria-current"); }
        });
        count.textContent = step ? "Step " + (k + 1) + " of " + rows.length : "Steps finished";
        box.classList.toggle("is-end", !step);
        o.ended(!step);
        const li = rows[k];
        if (li && list.scrollHeight > list.clientHeight + 4) { list.scrollTop = li.offsetTop - list.offsetTop - 40; }
      }
      if (bench.get().wires.length === wires) { base = now; }
      note.textContent = stuck ? "That wire went to a different place. Tap Undo, then try this step again." : "";
      show(stuck ? ["do:undo"] : step ? lights(step) : []);
    }
    return {
      see: function (b, what) {           // after a change of the circuit
        const c = b.get(), more = c.wires.length > wires, was = base;   // base: the step before this wire (state() has looked already)
        bench = b;
        if (what === "reset") { ticks = {}; used = {}; now = -2; }
        if (what) { used["do:" + what] = true; }
        stuck = false; look(); wires = c.wires.length;
        const s = o.steps[now];
        if (more && was === now && !what && s && !s.done && s.tap && s.tap.length === 2 && point(s.tap[0]) && point(s.tap[1])) { stuck = true; }
        look();
      },
      state: function (i) {
        info = i;
        look();
      },
      ticked: function () { return Object.keys(ticks).map(Number); },
      tick: function (l) { (l || []).forEach(function (k) { ticks[k] = true; }); now = -2; look(); },
      finish: function () { o.steps.forEach(function (s, k) { ticks[k] = true; }); now = -2; look(); }
    };
  }

  /* ---------- 5. The task ---------- */

  // Used by js/py-course.js. kit: its helpers. opts: { code (the learner's saved work), task: { elec, checks, done }, taskId, onPass }
  function editor(mount, opts, kit) {
    const task = opts.task, E = task.elec, asks = E.ask || [], box = mount.closest("[data-pc-task]"), items = box ? Array.from(box.querySelectorAll("[data-pc-check]")) : [];
    const root = el("div", "elc" + (E.steps ? " elc--steps" : ""), null, mount), side = E.steps ? el("div", "elc-side", null, root) : null, main = el("div", "elc-main", null, root), place = el("div", null, null, main);
    let saved = null, answers = [], ready = false, bench = null, steps = null;
    try { saved = opts.code ? JSON.parse(opts.code) : null; } catch (e) { saved = null; }
    if (!saved || !saved.c || !Array.isArray(saved.c.parts)) { saved = null; }
    if (saved) { answers = saved.a || []; }

    function pack() { return JSON.stringify({ c: bench.get(), a: answers, s: steps ? steps.ticked() : [] }); }
    function keep(now) { if (ready) { opts.code = kit.progress.code[opts.taskId] = pack(); kit.saveProgress(!now); } }
    function clear() {                    // old marks do not belong to a changed circuit
      result.hidden = true;
      items.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); const m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
      rows.forEach(function (r) { r.box.classList.remove("is-pass", "is-fail"); });
    }

    // The questions under the board
    const rows = asks.map(function (a, k) {
      const field = el(a.options ? "fieldset" : "div", "elc-ask"), r = { box: field };
      if (a.options) {
        el("legend", null, (k + 1) + ". " + a.say, field);
        const list = el("div", "elc-options", null, field);
        a.options.forEach(function (t, n) {
          const l = el("label", "elc-option", null, list), i = el("input", null, null, l);
          i.type = "radio"; i.name = opts.taskId + "-ask" + k; i.value = n;
          i.addEventListener("change", function () { answers[k] = n; clear(); keep(); });
          el("span", null, t, l);
        });
        r.show = function () { field.querySelectorAll("input").forEach(function (i, n) { i.checked = answers[k] === n; }); };
      } else {
        const l = el("label", null, null, field), i = el("input", "elc-number");
        el("span", null, (k + 1) + ". " + a.say + " ", l); l.appendChild(i); if (a.unit) { el("span", null, " " + a.unit, l); }
        i.type = "text"; i.autocomplete = "off"; i.spellcheck = false; i.size = 8; if (a.unit !== "Ω") { i.inputMode = "decimal"; }
        i.addEventListener("input", function () { answers[k] = i.value.trim(); clear(); keep(); });
        r.show = function () { i.value = answers[k] === undefined || answers[k] === null ? "" : answers[k]; };
      }
      return r;
    });
    if (rows.length) { const q = el("div", "elc-asks", null, main); rows.forEach(function (r) { q.appendChild(r.box); r.show(); }); }

    const bar = el("div", "pc-toolbar elc-bar", null, main), submit = button("quiz-button pc-submit", "\u2713 Submit", check, bar);
    const fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "\u26f6 Full screen", function () { full(!screen.classList.contains("hc-full"), true); }, bar), screen = box || root;
    const result = el("div", "pc-result", null, main);
    function lead(yes) {                  // Submit turns gold when the steps are done: until then the next thing to do is on the board
      if (yes) { submit.setAttribute("data-pc-action", ""); } else { submit.removeAttribute("data-pc-action"); }
      if (kit.refreshNext) { kit.refreshNext(); }
      if (bench && E.steps) { setup.tip = yes ? "Your circuit is ready. Tap Submit." : RING; }
    }
    if (!E.steps) { lead(true); }
    fullBtn.setAttribute("aria-pressed", "false");
    result.hidden = true; result.tabIndex = -1;

    if (E.steps) { steps = guide(side, { steps: E.steps, start: E.start, save: function () { keep(); }, ended: lead }); }
    const setup = Object.assign({}, E, {
      circuit: saved && saved.c, tip: E.steps ? RING : "",
      onChange: function (b, what) { if (steps) { steps.see(b, what); } if (what === "reset") { answers = []; rows.forEach(function (r) { r.show(); }); } if (ready) { clear(); keep(); } },
      onState: function (i) { if (steps) { steps.state(i); } }
    });
    bench = Bench.make(place, setup);
    if (steps && saved) { steps.tick(saved.s); }
    ready = true;
    if (saved) { bench.say("Your saved circuit is back from last time."); }

    function check() {
      clear();
      const got = mark(bench, task.checks, asks, answers), bad = got.filter(function (r) { return !r.ok; }), pass = !bad.length;
      items.forEach(function (li, k) {
        if (!got[k]) { return; }
        li.classList.add(got[k].ok ? "is-pass" : "is-fail");
        if (!got[k].ok) { el("span", "pc-check-msg", got[k].message, li); }
      });
      askMarks(asks, answers).forEach(function (r, k) { rows[k].box.classList.add(r.ok ? "is-pass" : "is-fail"); });
      result.hidden = false;
      result.className = "pc-result " + (pass ? "is-pass" : "is-fail");
      result.textContent = "";
      const p = el("p", null, null, result);
      el("strong", null, pass ? "Great work! " : "Not yet. ", p);
      p.appendChild(document.createTextNode(pass ? task.done || "Your circuit passes every check." : bad[0].message));
      if (pass && steps) { steps.finish(); }
      keep(true);
      if (pass && opts.onPass) { opts.onPass(); }
      if (pass && kit.resultThenContinue && !screen.classList.contains("hc-full")) { kit.resultThenContinue(result); } else if (kit.reveal) { kit.reveal(result, false); }
      return got;
    }

    if (box) {                            // the help ladder in js/py-course.js puts the finished circuit on the board with these
      box.wdPage = {
        get: pack,
        set: function (v) { const d = JSON.parse(v); answers = d.a || []; rows.forEach(function (r) { r.show(); }); bench.set(d.c); if (steps) { steps.tick(d.s); } keep(true); },
        solve: function () { answers = asks.map(function (a) { return a.answer; }); rows.forEach(function (r) { r.show(); }); bench.set(E.answer || E.start); if (steps) { steps.finish(); } keep(true); }
      };
    }

    // Full screen, the same as the other courses (js/full-steps.js puts the task text on the left)
    function full(on, ask) {
      screen.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "\u2715 Exit full screen" : "\u26f6 Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      if (ask && on && screen.requestFullscreen) { screen.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (ask && !on && document.fullscreenElement) { document.exitFullscreen().catch(function () {}); }
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && screen.classList.contains("hc-full")) { full(false); } });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !document.fullscreenElement && screen.classList.contains("hc-full")) { full(false); } });

    return { focus: function () { root.querySelector("button").focus(); }, check: check, bench: bench };
  }

  window.ElectronicsCourse = {
    editor: editor, mark: mark, toNumber: toNumber, CHECKS: Object.keys(CHECKS).concat("asks"),
    colour: function (t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }   // js/py-course.js asks for this: there is no code to colour
  };
}());
