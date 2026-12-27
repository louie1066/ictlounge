/* Node test of the activities match, point, mouse and keys: every action, allowed and refused. Run: node scripts/test_pc_lab_basic.js */
"use strict";
const assert = require("assert");
const Lab = require("../js/pc-lab.js");
let count = 0;

function make(win) { return Lab.machine(win); }
function ok(m, name, args) { const r = m.act(name, args); assert.ok(r.ok, name + " " + JSON.stringify(args) + ": " + r.message); count++; return r.message; }
function refused(m, name, args, words) {
  const before = JSON.stringify([m.s.log, Object.assign({}, m.s, { tried: null })]);
  const r = m.act(name, args);
  assert.ok(!r.ok, "should be refused: " + name + " " + JSON.stringify(args));
  assert.strictEqual(JSON.stringify([m.s.log, Object.assign({}, m.s, { tried: null })]), before, "a refused act changed the state");
  if (words) { assert.ok(r.message.includes(words), r.message); }
  count++;
  return r.message;
}

/* match */
let m = make({ lab: "match", boxes: [{ id: "in", label: "Input" }, { id: "out", label: "Output" }],
  cards: [["kb", "Keyboard", "in"], ["mo", "Mouse", "in"], ["sc", "Screen", "out"], ["pr", "Printer", "out"]].map(c => ({ id: c[0], label: c[1], box: c[2], why: c[1] + " why" })) });
assert.deepStrictEqual([m.s.left, m.s.done], [4, false]);
refused(m, "put", { card: "kb", box: "out" }, "Keyboard why");
refused(m, "put", { card: "zz", box: "out" });
refused(m, "put", { card: "kb", box: "zz" });
ok(m, "put", { card: "kb", box: "in" });
refused(m, "put", { card: "kb", box: "in" }, "already");
ok(m, "put", { card: "mo", box: "in" }); ok(m, "put", { card: "sc", box: "out" }); ok(m, "put", { card: "pr", box: "out" });
assert.deepStrictEqual([m.s.done, m.s.left, m.s.placed.sc], [true, 0, "out"]);
assert.ok(Lab.mark({ win: { lab: "match" }, checks: [] }, m));

/* point */
const SCENES = { desk: "monitor case keyboard mouse speakers webcam printer router", laptop: "screen keyboard touchpad powerbutton camera usb charger",
  inside: "motherboard processor fan memory storage powersupply graphics", back: "powersocket usb hdmi displayport network audio psuswitch" };
for (const scene of Object.keys(SCENES)) {
  const ids = SCENES[scene].split(" ");
  assert.deepStrictEqual(Object.keys(globalThis.PcLab.scenes[scene].parts).sort(), ids.slice().sort(), scene);
  m = make({ lab: "point", scene, find: ids });
  refused(m, "tap", { part: ids[1] }, "Look for the");
  refused(m, "tap", { part: "nothing" });
  refused(m, "look", { part: ids[0] });
  ids.forEach(part => ok(m, "tap", { part }));
  assert.deepStrictEqual([m.s.done, m.s.left, m.s.found.length], [true, 0, ids.length]);
  refused(m, "tap", { part: ids[0] });
  m = make({ lab: "point", scene, explore: true });
  refused(m, "tap", { part: ids[0] });
  refused(m, "look", { part: "nothing" });
  ids.forEach(part => ok(m, "look", { part }));
  ok(m, "look", { part: ids[0] });
  assert.deepStrictEqual([m.s.found.length, m.s.done], [ids.length, true]);
}

/* mouse */
const drills = ["move", "click", "double", "right", "drag", "scroll"];
m = make({ lab: "mouse", drills });
refused(m, "finish", { drill: "click" });
ok(m, "slow", {});
assert.strictEqual(m.s.slow, true);
drills.forEach(drill => ok(m, "finish", { drill }));
assert.deepStrictEqual([m.s.at, m.s.done], [6, true]);
refused(m, "finish", { drill: "move" });

/* keys */
m = make({ lab: "keys", lines: ["Hi, Tess!", "it's £2"], keyboard: true });
refused(m, "enter", {}, "not finished");
ok(m, "type", { text: "hi" });
refused(m, "enter", {}, "Backspace");
ok(m, "type", { text: "Hi, Tess!" });
assert.strictEqual(m.s.log.length, 1, "typing keeps one entry");
ok(m, "enter", {});
assert.deepStrictEqual([m.s.line, m.s.typed, m.s.done], [1, "", false]);
ok(m, "type", { text: "it’s £2" });
ok(m, "enter", {});
assert.deepStrictEqual([m.s.line, m.s.done], [2, true]);
refused(m, "type", { text: "a" });
refused(m, "enter", {});

/* solve, save and load */
m = Lab.solve({ win: { lab: "keys", lines: ["ok"], do: [["type", { text: "ok" }], ["enter", {}]] } });
assert.ok(m.s.done && !m.bad.length);
const again = make({ lab: "keys", lines: ["ok"] });
assert.ok(again.load(m.save()) && again.s.done);
console.log("pc-lab basic: all good, " + count + " actions tried");
