/* Tests js/circuit-solve.js against hand calculations, for the circuits in Electronics Basic. Run: node scripts/test_circuit_solve.js */
"use strict";
const S = require("../js/circuit-solve.js");
let bad = 0, n = 0;
const near = (name, got, want, tol) => { n++; const ok = Math.abs(got - want) <= tol; if (!ok) bad++; console.log((ok ? "ok   " : "FAIL ") + name + ": " + (+got).toPrecision(4) + " (want " + want + ")"); };
const is = (name, got, want) => { n++; const ok = got === want; if (!ok) bad++; console.log((ok ? "ok   " : "FAIL ") + name + ": " + got); };
const B = { id: "B", type: "battery", a: "+", b: "-" };
const R = (id, a, b, ohms) => ({ id, type: "resistor", a, b, ohms }), L = (id, a, b) => ({ id, type: "led", a, b });
const M = (mode, a, b) => ({ id: "M", type: "meter", mode, a, b }), W = (id, a, b, closed) => ({ id, type: "switch", a, b, closed });
const go = parts => { const s = S.create(parts).solve(); if (!s.ok) { bad++; console.log("FAIL not solved"); } return s; };
const kinds = s => s.warnings.map(w => w.kind).join();
let s;
s = go([B, R("R", "+", "-", 1000)]); near("9 V across 1k, mA", s.i("R") * 1e3, 9, .05); is("no warnings", kinds(s), "");
s = go([B, R("R", "+", "x", 1000), M("mA", "x", "-")]); near("meter in series, mA", s.read("M"), 9, .05);
s = go([B, R("R", "+", "x", 1000), { id: "w", type: "wire", a: "x", b: "y" }, R("Q", "y", "-", 1000), M("V", "y", "-")]); near("two 1k share the voltage", s.read("M"), 4.5, .02); near("series current, mA", s.i("R") * 1e3, 4.5, .02);
s = go([B, { id: "Z", type: "buzzer", a: "+", b: "x" }, W("S", "x", "-", false)]); is("open switch, buzzer", s.on("Z"), false);
s = go([B, { id: "Z", type: "buzzer", a: "+", b: "x" }, W("S", "x", "-", true)]); is("closed switch, buzzer", s.on("Z"), true);
s = go([B, { id: "Z", type: "buzzer", a: "-", b: "+" }]); is("buzzer backwards", s.on("Z"), false);
s = go([B, R("R", "+", "x", 470), L("D", "x", "-")]); near("LED and 470, mA", s.i("D") * 1e3, 14.9, .3); near("LED voltage", s.across("D"), 2, .05); is("no warnings", kinds(s), "");
s = go([B, R("R", "+", "x", 470), L("D", "-", "x")]); is("LED backwards", s.on("D"), false);
s = go([B, L("D", "+", "-")]); is("LED with no resistor burns", /led-burn/.test(kinds(s)), true);
s = go([B, R("R", "+", "x", 470), L("D", "x", "y"), L("E", "y", "-")]); near("2 LEDs in series, mA", s.i("D") * 1e3, 10.7, .4);
s = go([B, R("R", "+", "x", 470), L("D", "x", "-"), R("Q", "+", "y", 470), L("E", "y", "-")]); near("2 LEDs in parallel, battery mA", s.i("B") * 1e3, 29.8, .6);
s = go([B, R("R", "+", "x", 470), L("D", "x", "-"), R("Q", "+", "y", 470)]); near("one LED taken out, other mA", s.i("D") * 1e3, 14.9, .3);
s = go([B, { id: "P", type: "diode", a: "+", b: "x" }, R("R", "x", "-", 1000)]); near("diode drop", s.across("P"), .7, .03);
s = go([B, { id: "P", type: "diode", a: "x", b: "+" }, R("R", "x", "-", 1000)]); near("diode backwards, mA", s.i("R") * 1e3, 0, .001);
s = go([B, W("S", "+", "-", true)]); is("short circuit", kinds(s), "short");
s = go([B, M("mA", "+", "-")]); is("mA meter across the battery", kinds(s), "short,meter-fuse");
s = go([B, R("R", "+", "-", 220)]); is("220 across 9 V is too hot", kinds(s), "hot");
s = go([R("R", "x", "y", 470), M("ohm", "x", "y")]); near("ohmmeter", s.read("M"), 470, .1);
s = go([R("R", "x", "y", 470), M("ohm", "x", "z")]); is("ohmmeter, no path", s.read("M"), Infinity);
s = go([B, R("R", "+", "-", 470), M("ohm", "+", "-")]); is("ohms with the battery in", kinds(s), "ohm-live");
s = go([{ id: "B", type: "battery", a: "+", b: "-" }, R("F", "+", "f", 300000), R("K", "f", "b", 10000), R("R", "+", "x", 470), L("D", "x", "c"), { id: "T", type: "npn", c: "c", b: "b", e: "-" }]);
near("touch light, 300k finger: gain", s.i("T") / s.ib("T"), 200, 2); near("touch light, mA", s.i("D") * 1e3, 5.4, .3);
// Charging 1000 uF through 1k: 63.2% after 1 s
s = S.create([B, R("R", "+", "c", 1000), { id: "C", type: "capacitor", a: "c", b: "-", uF: 1000 }]);
for (let k = 0; k < 1000; k++) s.step(.001); near("capacitor after 1 time constant", s.across("C"), 5.69, .03);
s = S.create([B, R("R", "+", "c", 1000), { id: "C", type: "capacitor", a: "-", b: "c", uF: 100 }]);
for (let k = 0; k < 100; k++) s.step(.01); is("capacitor backwards", kinds(s), "cap-reverse");
// Goodnight Light: hold 2 s, let go, time it
const night = (uF, gain, held, flip) => [{ id: "B", type: "battery", a: flip ? "-" : "+", b: flip ? "+" : "-" }, { id: "P", type: "diode", a: "+", b: "r" }, W("S", "r", "p", held), R("R1", "p", "c", 470),
  { id: "C", type: "capacitor", a: "c", b: "-", uF }, R("R2", "c", "b", 10000), { id: "T", type: "npn", c: "k", b: "b", e: "-", gain }, R("R3", "r", "x", 470), L("D", "x", "k")];
function time(uF, gain) {
  const q = S.create(night(uF, gain, false)).solve(), before = q.on("D");
  q.setParts(night(uF, gain, true)); for (let k = 0; k < 200; k++) { q.step(.01); if (!q.ok || q.warnings.length) { bad++; console.log("FAIL while held", kinds(q)); } }
  const full = q.i("D"); q.setParts(night(uF, gain, false)).solve(); let bright = 0, t = 0;
  while (q.on("D") && t < 200) { q.step(.02); t += .02; if (!q.ok) { bad++; console.log("FAIL step", t); break; } if (q.i("D") > .95 * full) bright = t; }
  console.log(`     ${uF} uF, gain ${gain}: ${(full * 1e3).toFixed(1)} mA, bright ${bright.toFixed(1)} s, out at ${t.toFixed(1)} s`);
  return { before, full, bright };
}
for (const c of [100, 470]) time(c, 200);
for (const g of [100, 200, 300]) { const r = time(1000, g); is("off before the press", r.before, false); near("LED mA", r.full * 1e3, 13.3, 1); is("bright for 15 s or more", r.bright >= 15, true); }
s = go(night(1000, 200, true, true)); is("battery backwards: no warnings", kinds(s), ""); near("and no current", s.i("B"), 0, 1e-6);
console.log(bad ? bad + " FAILED" : "All " + n + " checks passed"); process.exit(bad ? 1 : 0);
