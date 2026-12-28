/* Rules of the upgrade activity (js/pc-lab-upgrade.js) and the parts of a practice PC (win.specs). Run: node scripts/test_pc_lab_upgrade.js */
"use strict";
const assert = require("assert"), W = require("../js/pc-lab.js");
let count = 0;
const lab = (o) => W.machine(Object.assign({ lab: "upgrade" }, o));
const ok = (m, n, a) => { const r = m.act(n, a); assert(r.ok, n + " refused: " + r.message); count++; return r.message; };
const bad = (m, n, a, re) => { const b = JSON.stringify({ ...m.s, tried: 0 }), r = m.act(n, a); assert(!r.ok, n + " was allowed"); assert(re.test(r.message), n + ": " + r.message); assert.strictEqual(JSON.stringify({ ...m.s, tried: 0 }), b); count++; };
const safe = (m) => ["backup", "off", "unplug", "drain", "open", "ground"].forEach((n) => { if (n !== "backup" || !m.s.backup) { ok(m, n); } });
const end = (m) => ["close", "plug", "start"].forEach((n) => ok(m, n));

// the safe start: every wrong order is refused
let m = lab({ goal: "safe" });
bad(m, "open", {}, /Shut it down/); bad(m, "unplug", {}, /Never pull/); bad(m, "ground", {}, /cover off first/); bad(m, "drain", {}, /Shut it down/); bad(m, "off", {}, /Back up/);
ok(m, "backup"); ok(m, "off"); bad(m, "open", {}, /plugged in/); bad(m, "drain", {}, /button will start/); ok(m, "unplug"); bad(m, "open", {}, /power button/);
ok(m, "drain"); ok(m, "open"); assert(!m.s.done); ok(m, "ground"); assert(m.s.done);

// memory
m = lab({ parts: ["ddr5-16", "laptop-8", "ddr4-8"], turned: ["ddr4-8"], want: { memory: 16 } });
assert.strictEqual(m.s.memory, 8); assert(!m.s.done);
bad(m, "fit", { part: "ddr4-8", to: "b" }, /cover is still on/);
["backup", "off", "unplug", "drain", "open"].forEach((n) => ok(m, n));
bad(m, "fit", { part: "ddr4-8", to: "b" }, /static/); ok(m, "ground");
bad(m, "fit", { part: "ddr5-16", to: "b" }, /DDR5/); bad(m, "fit", { part: "laptop-8", to: "b" }, /too short/); bad(m, "fit", { part: "ddr4-8", to: "a" }, /already a part/);
bad(m, "fit", { part: "ddr4-8", to: "m2" }, /memory slots/); bad(m, "fit", { part: "ddr4-8", to: "b" }, /Turn the memory/); ok(m, "turn", { part: "ddr4-8" }); ok(m, "fit", { part: "ddr4-8", to: "b" });
end(m); assert.strictEqual(m.s.screen, "dark"); assert(!m.s.done);
["off", "unplug", "drain", "open", "ground"].forEach((n) => ok(m, n)); ok(m, "push", { slot: "b" }); bad(m, "plug", {}, /cover back on/); end(m); assert(m.s.done); assert.strictEqual(m.s.memory, 16);

// a 2.5-inch SSD, then an M.2 one
m = lab({ parts: ["ssd25", "m2"], backup: true, want: { drive: "ssd25", copied: true } }); safe(m);
bad(m, "fit", { part: "ssd25", to: "m2" }, /too big/); bad(m, "fit", { part: "m2", to: "bay2" }, /M\.2 slot/); bad(m, "fit", { part: "ssd25", to: "bay1" }, /Windows is on it/); bad(m, "fit", { part: "ssd25", to: "a" }, /memory slot/);
bad(m, "remove", { from: "bay1" }, /Leave the old/); bad(m, "cable", { which: "data" }, /SSD in the bay/); ok(m, "fit", { part: "ssd25", to: "bay2" }); ok(m, "cable", { which: "data" });
end(m); assert.deepStrictEqual(m.s.seen, ["hdd"]); bad(m, "copy", {}, /only one drive/);
["off", "unplug", "drain", "open", "ground"].forEach((n) => ok(m, n)); ok(m, "cable", { which: "power" }); end(m); assert(!m.s.done); ok(m, "copy"); assert(m.s.done);
m = lab({ parts: ["m2"], backup: true, want: { drive: "m2" } }); safe(m); ok(m, "fit", { part: "m2", to: "m2" }); bad(m, "close", {}, /sticks up/); ok(m, "screw"); end(m); assert(m.s.done);

// faults
m = lab({ slots: { a: "ddr4-8", b: "ddr4-8" }, fault: "loose-b", want: { memory: 16 }, backup: true });
assert.strictEqual(m.s.screen, "dark"); safe(m); ok(m, "push", { slot: "b" }); end(m); assert(m.s.done);
m = lab({ drives: { bay1: "hdd", bay2: "ssd25", m2: null }, fault: "data", want: { drive: "ssd25" }, backup: true });
assert.deepStrictEqual(m.s.seen, ["hdd"]); safe(m); ok(m, "cable", { which: "data" }); end(m); assert(m.s.done);
ok(m, "off"); assert(!m.s.done);

// the parts of a practice PC
m = W.machine({ world: "garden", specs: "ivan" });
assert.strictEqual(m.s.specs.disks[0].type, "HDD"); assert.strictEqual(m.s.store.total, 931); assert(!m.s.specs.store);
assert(!W.machine({ world: "garden" }).s.specs); assert.strictEqual(W.machine({ world: "garden" }).s.store.total, 256);
console.log("all good (" + count + " actions)");
