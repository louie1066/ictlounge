/* Rules of the bench and clean activities. Run: node scripts/test_pc_lab_bench.js */
"use strict";
const assert = require("assert"), W = require("../js/pc-lab.js");
let count = 0;
const bench = (extra) => W.machine(Object.assign({ lab: "bench", pc: "desktop" }, extra));
const clean = (item) => W.machine({ lab: "clean", item: item || "screen" });
function ok(m, name, args) { const r = m.act(name, args); assert(r.ok, name + " " + JSON.stringify(args) + " refused: " + r.message); count++; return r.message; }
function bad(m, name, args, re) {
  const before = JSON.stringify(Object.assign({}, m.s, { tried: 0 }));
  const r = m.act(name, args);
  assert(!r.ok, name + " " + JSON.stringify(args) + " was allowed");
  assert(re.test(r.message), name + ": " + r.message);
  assert.strictEqual(JSON.stringify(Object.assign({}, m.s, { tried: 0 })), before);
  count++;
}
const is = (m, o) => Object.keys(o).forEach((k) => { assert.deepStrictEqual(k.split(".").reduce((v, x) => v[x], m.s), o[k], k); count++; });

// ---------- bench: connecting from nothing ----------
let m = bench();
is(m, { screen: "dark", sound: false, ready: false, stuck: false, "plugged.video": null, "on.wall": false });
bad(m, "plug", { cable: "video", port: "usb1" }, /does not fit\. HDMI is wide with two slanted corners/);
bad(m, "plug", { cable: "keyboard", port: "hdmi" }, /does not fit.*USB/);
bad(m, "plug", { cable: "mouse", port: "wall1" }, /Only a power lead/);
bad(m, "plug", { cable: "pcpower", port: "monitorsocket" }, /other device/);
bad(m, "plug", { cable: "nothing", port: "usb1" }, /no such cable/);
bad(m, "plug", { cable: "mouse", port: "usb9" }, /no such port/);
bad(m, "unplug", { cable: "mouse" }, /not plugged/);
bad(m, "press", { what: "monitor" }, /no power/);
bad(m, "press", { what: "pc" }, /no power/);
bad(m, "hold", {}, /already off/);
bad(m, "volume", { to: 20 }, /on first/);
bad(m, "input", { to: "hdmi" }, /monitor on first/);
bad(m, "wait", {}, /nothing to wait/);
bad(m, "flip", { what: "kettle" }, /no such switch/);
bad(m, "press", { what: "kettle" }, /no such button/);
ok(m, "plug", { cable: "keyboard", port: "usb3" });
bad(m, "plug", { cable: "mouse", port: "usb3" }, /already has a plug/);
bad(m, "plug", { cable: "keyboard", port: "usb1" }, /already plugged/);
ok(m, "plug", { cable: "mouse", port: "usb4" });
ok(m, "plug", { cable: "video", port: "hdmi" });
ok(m, "plug", { cable: "speakers", port: "audio" });
ok(m, "plug", { cable: "network", port: "network" });
ok(m, "plug", { cable: "monitorpower", port: "monitorsocket" });
assert(/until last/.test(ok(m, "plug", { cable: "pcpower", port: "wall1" })));
is(m, { "plugged.pcpower": "pcsocket", "plugged.monitorpower": "monitorsocket" });
assert(/wall last/.test(ok(m, "flip", { what: "wall" })));
ok(m, "press", { what: "monitor" });
is(m, { screen: "nosignal" });
bad(m, "press", { what: "pc" }, /no power/);
ok(m, "flip", { what: "psu" });
is(m, { "on.pc": false });
ok(m, "press", { what: "pc" });
is(m, { screen: "desktop", sound: true, ready: true });
ok(m, "unplug", { cable: "mouse" });
is(m, { ready: false, "on.pc": true });
ok(m, "plug", { cable: "mouse", port: "usb1" });
is(m, { ready: true });
bad(m, "unplug", { cable: "pcpower" }, /Shut it down first/);
bad(m, "flip", { what: "wall" }, /Shut it down first/);
bad(m, "flip", { what: "psu" }, /Shut it down first/);
ok(m, "unplug", { cable: "speakers" });
is(m, { sound: false });
ok(m, "volume", { to: 80 });
bad(m, "volume", { to: 180 }, /0 to 100/);
bad(m, "input", { to: "tv" }, /no input/);
ok(m, "input", { to: "displayport" });
is(m, { screen: "nosignal", ready: false });
ok(m, "input", { to: "hdmi" });
ok(m, "unplug", { cable: "monitorpower" });
is(m, { screen: "dark", "on.pc": true });
ok(m, "press", { what: "pc" });
is(m, { "on.pc": false });
ok(m, "flip", { what: "wall" });
ok(m, "flip", { what: "wall" });
is(m, { "on.pc": false });
ok(m, "press", { what: "pc" });
ok(m, "hold", {});
is(m, { "on.pc": false });
const saved = m.save(), again = bench();
assert(again.load(saved) && again.s.plugged.mouse === "usb1");

// ---------- bench: every fault starts broken and can be fixed ----------
const FIX = {
  desktop: {
    video: [["plug", { cable: "video", port: "hdmi" }]],
    wall: [["flip", { what: "wall" }], ["press", { what: "pc" }]],
    psu: [["flip", { what: "psu" }], ["press", { what: "pc" }]],
    monitor: [["press", { what: "monitor" }]],
    input: [["input", { to: "hdmi" }]],
    sound: [["volume", { to: 50 }]],
    frozen: [["hold", {}], ["press", { what: "pc" }]]
  },
  laptop: {
    battery: [["plug", { cable: "charger", port: "chargeport" }], ["wait", {}], ["press", { what: "pc" }]],
    wall: [["flip", { what: "wall" }], ["wait", {}], ["press", { what: "pc" }]],
    sound: [["volume", { to: 50 }]],
    frozen: [["hold", {}], ["press", { what: "pc" }]]
  }
};
Object.keys(FIX).forEach((pc) => Object.keys(FIX[pc]).forEach((fault) => {
  const t = { win: { lab: "bench", pc, fault, do: FIX[pc][fault] }, checks: [{ type: "is", what: "ready", is: true }, { type: "is", what: "sound", is: true }] };
  const start = W.machine(t.win);
  assert(!(start.s.ready && start.s.sound), pc + " " + fault + " is not broken at the start");
  const done = W.solve(t);
  assert.strictEqual(done.bad.length, 0, pc + " " + fault + ": " + JSON.stringify(done.bad));
  assert(W.mark(t, done).every((k) => k.ok), pc + " " + fault + " not fixed: " + JSON.stringify(done.s));
  count++;
}));
is(bench({ fault: "video" }), { screen: "nosignal", "plugged.video": null });
is(bench({ fault: "wall" }), { screen: "dark", "on.wall": false });
is(bench({ fault: "psu" }), { screen: "nosignal", "on.pc": false });
is(bench({ fault: "monitor" }), { screen: "dark" });
is(bench({ fault: "input" }), { screen: "nosignal" });
is(bench({ fault: "sound" }), { sound: false, ready: true });
assert.throws(() => bench({ fault: "gremlins" }));
m = bench({ fault: "frozen" });
is(m, { stuck: true, ready: false, screen: "desktop" });
bad(m, "press", { what: "pc" }, /frozen/);
bad(m, "volume", { to: 10 }, /frozen/);
ok(m, "unplug", { cable: "pcpower" });   // a frozen PC: pulling the power is not refused
is(m, { stuck: false, "on.pc": false });

// ---------- bench: laptop ----------
m = bench({ pc: "laptop", fault: "battery" });
is(m, { battery: 0, screen: "dark" });
bad(m, "press", { what: "pc" }, /battery may be flat/);
bad(m, "wait", {}, /charger/);
bad(m, "press", { what: "monitor" }, /no button/);
bad(m, "input", { to: "hdmi" }, /no input/);
bad(m, "flip", { what: "psu" }, /no switch/);
ok(m, "unplug", { cable: "mouse" });
bad(m, "plug", { cable: "mouse", port: "hdmi" }, /does not fit/);
ok(m, "plug", { cable: "charger", port: "wall2" });
bad(m, "press", { what: "pc" }, /completely flat/);
ok(m, "wait", {});
ok(m, "press", { what: "pc" });
ok(m, "unplug", { cable: "charger" });
is(m, { "on.pc": true, battery: 30 });
m = bench({ pc: "laptop" });
ok(m, "plug", { cable: "mouse", port: "usb2" });
ok(m, "plug", { cable: "charger", port: "chargeport" });
ok(m, "flip", { what: "wall" });
ok(m, "press", { what: "pc" });
is(m, { ready: true, sound: true });
ok(m, "wait", {});
bad(m, "wait", {}, /full/);

// ---------- clean ----------
const RIGHT = { screen: ["cloth", "damp"], keyboard: ["air", "brush", "damp"], vents: ["air", "brush"], mouse: ["damp", "cloth"] };
Object.keys(RIGHT).forEach((item) => {
  RIGHT[item].forEach((tool) => {
    const steps = [["off", {}], ["unplug", {}], ["tool", { id: tool }]].concat([1, 2, 3, 4].map((spot) => ["use", { spot }]),
      tool === "damp" ? [["dry", {}]] : [], [["plug", {}], ["start", {}]]);
    const t = { win: { lab: "clean", item, do: steps }, checks: [{ type: "is", what: "done", is: true }, { type: "is", what: "dirty", is: 0 }] };
    assert(W.mark(t, W.machine(t.win)).every((k) => !k.ok));
    const done = W.solve(t);
    assert.strictEqual(done.bad.length, 0, item + " " + tool + ": " + JSON.stringify(done.bad));
    assert(W.mark(t, done).every((k) => k.ok));
    count++;
  });
  ["cloth", "damp", "air", "brush"].filter((x) => RIGHT[item].indexOf(x) < 0).forEach((tool) => {
    const c = clean(item);
    ok(c, "off"); ok(c, "unplug"); ok(c, "tool", { id: tool });
    bad(c, "use", { spot: 1 }, /./);
  });
});
m = clean();
is(m, { power: true, plugged: true, tool: null, dirty: 4, wet: false, done: false });
bad(m, "use", { spot: 1 }, /still on/);
bad(m, "unplug", {}, /Shut it down first/);
bad(m, "start", {}, /already on/);
bad(m, "plug", {}, /already plugged/);
bad(m, "dry", {}, /Nothing is wet/);
bad(m, "tool", { id: "spray" }, /inside the edges/);
bad(m, "tool", { id: "towel" }, /scratch/);
bad(m, "tool", { id: "vacuum" }, /static electricity/);
bad(m, "tool", { id: "hammer" }, /no such tool/);
ok(m, "off");
bad(m, "off", {}, /already off/);
bad(m, "use", { spot: 1 }, /Unplug it first/);
ok(m, "unplug");
bad(m, "unplug", {}, /already unplugged/);
bad(m, "use", { spot: 1 }, /Pick a tool/);
bad(m, "start", {}, /Plug it in/);
ok(m, "tool", { id: "damp" });
bad(m, "use", { spot: 7 }, /no dirty spot/);
ok(m, "use", { spot: 2 });
bad(m, "use", { spot: 2 }, /already clean/);
is(m, { wet: true, dirty: 3 });
bad(m, "plug", {}, /still wet/);
ok(m, "dry");
ok(m, "plug");
ok(m, "start");
is(m, { done: false, dirty: 3 });
const v = clean("vents");
ok(v, "off"); ok(v, "unplug"); ok(v, "tool", { id: "air" });
assert(/upright.*short bursts/.test(ok(v, "use", { spot: 1 })));
console.log("test_pc_lab_bench: " + count + " checks passed, 0 problems");
