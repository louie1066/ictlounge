/* Node test of the activities spot, password, call and scan: every action, allowed and refused. Run: node scripts/test_pc_lab_more.js */
"use strict";
const assert = require("assert");
const Lab = require("../js/pc-lab.js");
let count = 0;

function make(win) { return Lab.machine(win); }
function ok(m, name, args, words) {
  const r = m.act(name, args);
  assert.ok(r.ok, name + " " + JSON.stringify(args) + ": " + r.message);
  if (words) { assert.ok(r.message.includes(words), r.message); }
  assert.ok(!/[–—]|undefined/.test(r.message), r.message);
  count++;
}
function refused(m, name, args, words) {
  const before = JSON.stringify([m.s.log, Object.assign({}, m.s, { tried: null })]);
  const r = m.act(name, args);
  assert.ok(!r.ok, "should be refused: " + name + " " + JSON.stringify(args));
  assert.strictEqual(JSON.stringify([m.s.log, Object.assign({}, m.s, { tried: null })]), before, "a refused act changed the state");
  if (words) { assert.ok(r.message.includes(words), r.message); }
  assert.ok(!/[–—]|undefined/.test(r.message), r.message);
  count++;
}
function has(m, want) { Object.keys(want).forEach(k => assert.deepStrictEqual(m.s[k], want[k], k)); }
/* the "do" list solves it, every check passes, no check is true at the start, and the state survives saving */
function solved(win, checks) {
  const task = { win, checks };
  assert.ok(Lab.mark(task, make(win)).every(k => !k.ok), "a check is true at the start: " + win.lab);
  const m = Lab.solve(task);
  assert.deepStrictEqual(m.bad, []);
  assert.ok(Lab.mark(task, m).every(k => k.ok), win.lab + " checks");
  const again = make(win);
  assert.ok(again.load(m.save()));
  assert.deepStrictEqual(again.s, m.s);
}
const is = (what, v) => ({ type: "is", what, is: v });

/* spot */
const SCAM = { lab: "spot", kind: "email", from: "Parcel Office", address: "help@parcel-fee.example", subject: "Your parcel", verdict: "scam", after: "Delete it.",
  address_clue: { id: "addr", why: "Odd address." },
  lines: [{ id: "hi", text: "Hello", clue: false, why: "Just a greeting." }, { id: "pay", text: "Pay now", clue: true, why: "It rushes you." }] };
let m = make(SCAM);
has(m, { found: [], left: 2, verdict: null, done: false });
refused(m, "tap", { id: "hi" }, "Just a greeting.");
refused(m, "tap", { id: "from" }, "not a warning sign");
refused(m, "tap", { id: "zz" });
refused(m, "tap", { id: "address" });   // the clue has its own id
refused(m, "verdict", { is: "scam" }, "2 to go");
refused(m, "verdict", { is: "maybe" });
ok(m, "tap", { id: "addr" }, "Odd address.");
refused(m, "tap", { id: "addr" }, "already");
ok(m, "tap", { id: "pay" }, "found them all");
refused(m, "verdict", { is: "fine" }, "2 warning signs");
ok(m, "verdict", { is: "scam" });
has(m, { found: ["addr", "pay"], left: 0, verdict: "scam", done: true });
refused(m, "verdict", { is: "scam" }, "already");
m = make({ lab: "spot", kind: "text", from: "Library", from_why: "You know them.", verdict: "fine", lines: [{ id: "a", text: "Your book is here", why: "No link." }] });
refused(m, "tap", { id: "a" }, "No link.");
refused(m, "tap", { id: "from" }, "You know them.");
refused(m, "verdict", { is: "scam" }, "Nothing here");
ok(m, "verdict", { is: "fine" });
has(m, { left: 0, verdict: "fine", done: true });
solved(Object.assign({ do: [["tap", { id: "addr" }], ["tap", { id: "pay" }], ["verdict", { is: "scam" }]] }, SCAM), [is("left", 0), is("verdict", "scam"), is("done", true)]);

/* password */
const PW = { lab: "password", choices: [{ id: "name", text: "tess1984", ok: false, why: "It has a name and a year." }, { id: "long", text: "Kettle-River-Mango-42", ok: true, why: "It is long." }], steps: ["choose", "save", "twostep", "signin", "refuse"] };
m = make(PW);
has(m, { at: 0, chosen: null, saved: false, twostep: false, signedin: false, kept: false, done: false });
refused(m, "save", {}, "First choose");
refused(m, "code", { text: "482913" }, "First choose");
refused(m, "refuse", {});
refused(m, "choose", { id: "name" }, "a name and a year");
refused(m, "choose", { id: "zz" });
ok(m, "choose", { id: "long" }, "It is long.");
refused(m, "choose", { id: "long" }, "already");
refused(m, "twostep", {}, "First save");
ok(m, "save");
refused(m, "signin", {}, "First turn on");
ok(m, "twostep");
refused(m, "code", { text: "482913" }, "Sign in first");
refused(m, "share", {}, "First sign in");
ok(m, "signin");
refused(m, "signin", {}, "already on the phone");
refused(m, "code", {}, "Type the code");
refused(m, "code", { text: "111111" }, "not the code");
ok(m, "code", { text: " 482 913 " });
refused(m, "share", {}, "never asks");
ok(m, "refuse", {}, "All the steps");
has(m, { at: 5, chosen: "long", saved: true, twostep: true, signedin: true, kept: true, done: true });
refused(m, "refuse", {}, "already");
m = make(Object.assign({}, PW, { steps: ["refuse", "choose"] }));   // always in the usual order, some left out
refused(m, "save", {}, "not part");
ok(m, "choose", { id: "long" }); ok(m, "refuse");
has(m, { at: 2, done: true, saved: false });
solved(Object.assign({ do: [["choose", { id: "long" }], ["save", {}], ["twostep", {}], ["signin", {}], ["code", { text: "482913" }], ["refuse", {}]] }, PW),
  [is("chosen", "long"), is("saved", true), is("twostep", true), is("signedin", true), is("kept", true), is("at", 5), is("done", true)]);

/* call */
const CALL = { lab: "call", mic: false, camera: false, joined: false };
m = make(CALL);
has(m, { mic: false, camera: false, background: "none", joined: false, heard: false, chats: [], hand: false, sharing: false, shared: false, left: false });
refused(m, "camera", { on: false }, "already off"); refused(m, "mic", { on: false }, "already off");
refused(m, "background", { to: "none" }); refused(m, "background", { to: "beach" });
refused(m, "speak", {}, "not joined"); refused(m, "chat", { text: "Hi" }, "Join the call"); refused(m, "hand", { up: true }, "Join the call");
refused(m, "share", { what: "window" }, "Join the call"); refused(m, "stop_share", {}); refused(m, "leave", {});
ok(m, "camera", { on: true }, "Only you"); refused(m, "camera", { on: true }, "already on");
ok(m, "background", { to: "blur" }); refused(m, "background", { to: "blur" });
ok(m, "join", {}, "You are muted"); refused(m, "join", {});
refused(m, "speak", {}, "Ivan cannot hear you. You are muted.");
ok(m, "mic", { on: true }); refused(m, "mic", { on: true }, "already on");
ok(m, "speak");
refused(m, "chat", { text: "  " }); refused(m, "chat", {}); refused(m, "chat", { text: "a".repeat(201) });
ok(m, "chat", { text: " Hello Ivan " });
refused(m, "hand", { up: false }); ok(m, "hand", { up: true }); refused(m, "hand", { up: true }); ok(m, "hand", { up: false }); ok(m, "hand", { up: true });
refused(m, "share", { what: "screen" }, "your email"); refused(m, "share", { what: "sofa" });
ok(m, "share", { what: "window" }); refused(m, "share", { what: "window" }); refused(m, "share", { what: "screen" });
has(m, { sharing: true, shared: true });
ok(m, "stop_share"); has(m, { sharing: false, shared: true }); refused(m, "stop_share", {});
ok(m, "share", { what: "window" });
ok(m, "leave");
has(m, { mic: true, camera: true, background: "blur", joined: false, heard: true, chats: ["Hello Ivan"], hand: false, sharing: false, shared: true, left: true });
refused(m, "speak", {}, "left"); refused(m, "chat", { text: "Hi" }, "left the call"); refused(m, "leave", {});
ok(m, "join"); has(m, { joined: true, left: false });
ok(m, "camera", { on: false }); ok(m, "mic", { on: false }); ok(m, "background", { to: "none" });
has(make({ lab: "call", mic: true, camera: true, joined: true }), { mic: true, camera: true, joined: true });
solved(Object.assign({ do: [["camera", { on: true }], ["mic", { on: true }], ["background", { to: "blur" }], ["join", {}], ["speak", {}], ["chat", { text: "Hello" }], ["hand", { up: true }], ["share", { what: "window" }], ["stop_share", {}], ["leave", {}]] }, CALL),
  [is("mic", true), is("camera", true), is("background", "blur"), is("heard", true), { type: "is", what: "chats", len: 1 }, is("shared", true), is("left", true), { type: "did", act: "hand", args: { up: true } }]);

/* scan */
const SCAN = { lab: "scan", page: "Seed order form" };
m = make(SCAN);
has(m, { lid: false, page: "off", colour: "colour", dpi: 150, previewed: false, scanned: false, saved: null, done: false });
refused(m, "lid", { open: false }, "already closed");
refused(m, "place", { way: "down" }, "Open the lid");
refused(m, "preview", {}, "no page"); refused(m, "scan", {}, "no page"); refused(m, "save", { name: "Form", as: "pdf" }, "no scan");
ok(m, "lid", { open: true }); refused(m, "lid", { open: true }, "already open");
refused(m, "place", { way: "up" }, "printed side"); refused(m, "place", {});
ok(m, "place", { way: "down" }); refused(m, "place", { way: "down" }, "already on"); refused(m, "place", { way: "up" }, "already on");
refused(m, "preview", {}, "Close the lid"); refused(m, "scan", {}, "Close the lid");
ok(m, "lid", { open: false });
refused(m, "settings", {}); refused(m, "settings", { colour: "red" }); refused(m, "settings", { dpi: 75 });
ok(m, "settings", { colour: "grey" }); ok(m, "settings", { dpi: 600 }); ok(m, "settings", { colour: "colour", dpi: 300 });
ok(m, "preview"); has(m, { previewed: true, scanned: false });
ok(m, "scan"); has(m, { scanned: true, done: false });
refused(m, "save", { name: "Form" }, "PDF or JPG"); refused(m, "save", { name: " ", as: "pdf" }, "Type a name"); refused(m, "save", { name: ".pdf", as: "pdf" }); refused(m, "save", { name: "a/b", as: "pdf" }, "cannot have");
ok(m, "save", { name: "Order.pdf", as: "pdf" }, "Order.pdf");
has(m, { saved: { name: "Order", as: "pdf" }, done: true });
ok(m, "settings", { dpi: 300 }); has(m, { scanned: true, done: true });
ok(m, "settings", { dpi: 600 }, "Scan again"); has(m, { scanned: false, done: false });
ok(m, "scan"); has(m, { saved: null }); ok(m, "save", { name: "Photo", as: "jpg" }); has(m, { done: true });
solved(Object.assign({ do: [["lid", { open: true }], ["place", { way: "down" }], ["lid", { open: false }], ["settings", { colour: "grey", dpi: 300 }], ["preview", {}], ["scan", {}], ["save", { name: "Seed order", as: "pdf" }]] }, SCAN),
  [is("page", "down"), is("dpi", 300), is("colour", "grey"), is("previewed", true), is("scanned", true), is("saved.as", "pdf"), is("saved.name", "Seed order"), is("done", true)]);

console.log("pc-lab more: all good, " + count + " actions tried");
