/* Node test of the garden world's web pages, email, store apps and photos (js/pc-web.js, js/pc-world.js): every action allowed and refused,
   the check examples of the lesson writers, saved work, and no word of the other world. Run: node scripts/test_pc_web.js */
"use strict";
const assert = require("assert"), fs = require("fs"), path = require("path");
const W = require("../js/pc-lab.js"), Run = require("../js/win-run.js"), Web = require("../js/pc-web.js");
let count = 0;
const garden = (win) => W.machine(Object.assign({ world: "garden" }, win));
const at = (page, win) => garden(Object.assign({ open: [["browser", { page }]] }, win));
function ok(m, name, args) { const r = m.act(name, args); assert.ok(r.ok, `${name} ${JSON.stringify(args)}: ${r.message}`); count++; }
function refused(m, name, args, words) {
  const now = () => JSON.stringify(Object.assign({}, m.s, { tried: null })), before = now(), r = m.act(name, args);
  assert.ok(!r.ok, `should be refused: ${name} ${JSON.stringify(args)}`);
  assert.strictEqual(now(), before, "a refused act changed the state");
  assert.ok(r.message.length < 140 && !/[\u2013\u2014]/.test(r.message), "too long: " + r.message);
  if (words) { assert.ok(r.message.includes(words), `${r.message} (wanted: ${words})`); }
  count++;
}
const is = (m, what, want) => { assert.ok(W.mark({ win: {}, checks: [Object.assign({ type: "is", what }, want)] }, m)[0].ok, `${what} ${JSON.stringify(want)}: ${JSON.stringify(m.s.web)}`); count++; };
const did = (m, act, args, any) => { assert.ok(W.mark({ win: {}, checks: [{ type: "did", act, args, any }] }, m)[0].ok, `did ${act}`); count++; };
const NOBODY = /moonlight|riley|noor|omar|cinema|\bfilms?\b|popcorn/i;

/* pages: every link leads to a page, and going there works */
Object.keys(Web.PAGES).forEach((a) => {
  assert.ok(/\.example(\/|$)/.test(a), a);
  const m = at("https://www." + a + "/");
  is(m, "web.page", { is: a }); is(m, "web.seen", { has: a });
  Web.linksOf(m.s).forEach((to) => { assert.ok(Web.PAGES[to], `${a} links to ${to}`); const n = at(a); ok(n, "web_link", { to: "https://" + to }); is(n, "web.page", { is: to }); });
});
for (const t of Web.TOPICS) {
  assert.ok(t.results.length >= 4 && t.results.length <= 6);
  t.results.forEach((r) => assert.ok(Web.PAGES[r[0]], r[0]));
}

/* search, links, back, favourites */
let m = garden();
["web_search", "web_link", "web_back", "web_fav", "web_cookies", "web_form", "shop_add", "shop_remove", "shop_checkout", "web_download"].forEach((n) => refused(m, n, { text: "bus", form: "library" }, "browser"));
is(m, "web.page", { is: null });
ok(m, "open", { app: "browser" }); is(m, "web.page", { is: "start.example" });
refused(m, "web_search", { text: "  " }, "Type a word"); refused(m, "web_back", {}, "no earlier"); refused(m, "web_fav", {}, "press the star");
ok(m, "web_search", { text: "Bus times to town" }); is(m, "web.searches", { len: 1 }); is(m, "web.page", { is: "search.example" });
refused(m, "web_link", { to: "miracle-tomato.example" }, "no link");
ok(m, "web_link", { to: "bus-times.example" }); did(m, "web_link", { to: "bus-times.example" });
ok(m, "web_back"); is(m, "web.page", { is: "search.example" }); is(m, "web.q", { is: "bus times to town" });
ok(m, "web_back"); is(m, "web.page", { is: "start.example" });
ok(m, "web_link", { to: "greenlane.example" }); ok(m, "web_fav"); is(m, "web.favs", { has: "greenlane.example" }); refused(m, "web_fav", {}, "already");
ok(m, "open", { app: "browser", page: "nowhere.example" }); refused(m, "web_fav", {}); is(m, "web.seen", { lacks: "nowhere.example" });
ok(m, "close", { app: "browser" }); is(m, "web.page", { is: null });
const first = (q) => (Web.results(q)[0] || [])[0], has = (q, a) => assert.ok(Web.results(q).some((r) => r[0] === a), q);
has("tomatoes", "growguide.example/tomatoes"); has("watering", "growguide.example/tomatoes"); has("timetable", "bus-times.example"); has("library", "citylibrary.example"); has("a book", "citylibrary.example");
has("buy tomato seeds", "seedshop.example"); has("sunflower photo", "openpics.example"); has("slow pc", "pc-help.example/slow-pc"); has("PC cleaner", "free-pc-cleaner.example"); has("Green Lane garden", "greenlane.example");
assert.strictEqual(first("tomato"), "miracle-tomato.example"); assert.deepStrictEqual(Web.results("zebra"), []); assert.deepStrictEqual(Web.results(""), []);

/* no internet */
m = garden({ set: { wifi: false }, open: [["browser", { page: "bus-times.example" }]] });
is(m, "web.seen", { len: 0 }); refused(m, "web_search", { text: "bus" }, "internet"); refused(m, "mail_send", { to: "ivan@greenlane.example", subject: "a", body: "b" }, "internet"); refused(m, "mail_reply", { id: "m1", body: "b" }, "internet");
ok(m, "set", { key: "wifi", value: true }); is(m, "web.seen", { has: "bus-times.example" });

/* cookies */
m = at("bus-times.example"); refused(m, "web_cookies", { choice: "reject" }, "Go to");
m = at("growguide.example/tomatoes"); refused(m, "web_cookies", { choice: "maybe" }); ok(m, "web_cookies", { choice: "reject" });
assert.strictEqual(m.s.web.cookies["growguide.example"], "reject"); refused(m, "web_cookies", { choice: "accept" }, "already");

/* the library form */
const good = { name: "Tess Moore", email: "tess@greenlane.example", birth_year: "1984", phone: "", offers: false, agree: true };
const form = (x) => ({ form: "library", values: Object.assign({}, good, x) });
refused(m, "web_form", form(), "Go to"); m = at("citylibrary.example/join");
refused(m, "web_form", { form: "other" }); refused(m, "web_form", form({ name: " " }), "Full name"); refused(m, "web_form", form({ email: "tess.greenlane" }), "Email"); refused(m, "web_form", form({ email: "me@mail.com" }), "made-up");
refused(m, "web_form", form({ birth_year: "84" }), "Year of birth"); refused(m, "web_form", form({ phone: "abc" }), "Phone"); refused(m, "web_form", form({ agree: false }), "Agree"); refused(m, "web_form", { form: "library" }, "Full name");
ok(m, "web_form", form()); is(m, "web.forms.library.offers", { is: false }); is(m, "web.forms.library.birth_year", { is: 1984 }); is(m, "web.forms.library.birth_year", { is: "1984" });
ok(m, "web_form", { form: "library", values: { name: "Tess Moore", email: "tess@greenlane.example", agree: true } }); is(m, "web.forms.library.offers", { is: true });

/* the shop */
m = at("seedshop.example");
refused(m, "shop_add", { item: "rake" }, "not sell"); refused(m, "shop_add", { item: "toString" }); refused(m, "shop_add", { item: "gloves", qty: 0 }); refused(m, "shop_add", { item: "gloves", qty: 1.5 }); refused(m, "shop_add", { item: "gloves", qty: 21 }, "20");
ok(m, "shop_add", { item: "bean-seeds", qty: 2 }); is(m, "web.basket.bean-seeds", { is: 2 }); ok(m, "shop_add", { item: "gloves" }); ok(m, "shop_add", { item: "gloves" }); is(m, "web.basket.gloves", { is: 2 });
ok(m, "shop_remove", { item: "gloves" }); refused(m, "shop_remove", { item: "gloves" }, "not in your basket"); refused(m, "shop_checkout", { delivery: "post", pay: "card" }, "checkout");
ok(m, "web_link", { to: "seedshop.example/checkout" });
refused(m, "shop_checkout", { pay: "card" }, "how to get"); refused(m, "shop_checkout", { delivery: "post", pay: "transfer" }, "transfer"); refused(m, "shop_checkout", { delivery: "post" }, "how to pay");
ok(m, "shop_checkout", { delivery: "post", pay: "card", save_card: false }); is(m, "web.orders", { len: 1 }); assert.deepStrictEqual(m.s.web.orders[0], { items: { "bean-seeds": 2 }, total: 8.95, delivery: "post", pay: "card", save_card: false });
assert.deepStrictEqual(m.s.web.basket, {}); refused(m, "shop_checkout", { delivery: "post", pay: "card" }, "empty");
m = at("seed-sale-90.example"); refused(m, "shop_add", { item: "offer" }, "bank transfers"); did(m, "shop_add", {}, true);
m = at("miracle-tomato.example"); refused(m, "shop_add", { item: "offer" }, "proof");
m = at("bus-times.example"); refused(m, "shop_add", { item: "gloves" }, "Go to seedshop.example");

/* pictures and the unwanted app */
refused(m, "web_download", { file: "bee" }, "Go to"); m = at("openpics.example");
refused(m, "web_download", { file: "bee" }, "rights"); refused(m, "web_download", { file: "cat" }); ok(m, "web_download", { file: "sunflower-field" }); refused(m, "web_download", { file: "sunflower-field" }, "already");
assert.ok(m.s.fs["Downloads/sunflower-field.jpg"]); is(m, "web.downloads", { has: "sunflower-field" });
refused(m, "install", { app: "free-pc-cleaner", from: "web" }, "SmartScreen"); refused(m, "install", { app: "free-pc-cleaner" }, "not in the");
ok(m, "set", { key: "smartscreen", value: false }); ok(m, "install", { app: "free-pc-cleaner", from: "web" }); is(m, "sec.threats", { len: 1 }); assert.ok(m.s.fs["Downloads/free-pc-cleaner.exe"]);
ok(m, "scan", { kind: "quick" }); ok(m, "threat_remove", { name: m.s.sec.threats[0].name }); is(m, "apps.free-pc-cleaner.on", { is: false }); assert.ok(!m.s.fs["Downloads/free-pc-cleaner.exe"] && !m.s.apps["free-codec-pack"].on);

/* email */
const ivan = { to: "ivan@greenlane.example", subject: "Beans", body: "I will water them." };
m = garden({ state: { mail: [{ id: "m1", from: "Ivan", addr: "ivan@greenlane.example", subject: "Seeds", body: "Here is my list.", link: "", scam: false, state: "in", file: "Seed list.txt", fileText: "Beans\nPeas" },
  { id: "m2", from: "Prize", addr: "win@prize.example", subject: "You won", body: "Open the file.", link: "http://prize.example/win", scam: true, state: "in", file: "prize.exe" }] } });
refused(m, "mail_send", Object.assign({}, ivan, { to: "" }), "To box"); refused(m, "mail_send", Object.assign({}, ivan, { to: "ivan@greenlane" }), "not right"); refused(m, "mail_send", Object.assign({}, ivan, { to: "win@prize.example" }), "scam");
refused(m, "mail_send", Object.assign({}, ivan, { subject: "" }), "subject"); refused(m, "mail_send", Object.assign({}, ivan, { body: " " }), "message"); refused(m, "mail_send", Object.assign({}, ivan, { attach: "Documents/None.txt" }), "not there"); refused(m, "mail_send", Object.assign({}, ivan, { attach: "Documents" }));
ok(m, "mail_send", Object.assign({}, ivan, { attach: "documents/garden/plant list.txt" })); is(m, "sent[to=ivan@greenlane.example].subject", { is: "Beans" }); is(m, "sent[subject=Beans].attach", { is: "Documents/Garden/Plant list.txt" }); did(m, "mail_send", { to: "ivan@greenlane.example" });
refused(m, "mail_reply", { id: "m1", body: "" }, "message"); refused(m, "mail_reply", { id: "m9", body: "x" }); refused(m, "mail_reply", { id: "m2", body: "x" }, "Do not answer");
ok(m, "mail_reply", { id: "m1", body: "Thank you!" }); is(m, "sent[re=m1].subject", { is: "Re: Seeds" });
ok(m, "mail_save", { id: "m1" }); assert.strictEqual(m.s.fs["Downloads/Seed list.txt"].t, "Beans\nPeas"); refused(m, "mail_save", { id: "m1" }, "already"); refused(m, "mail_save", { id: "m2" }, "Do not save"); refused(m, "mail_save", { id: "m9" });
ok(m, "mail_link", { id: "m2" }); is(m, "web.page", { is: "prize.example/win" }); is(m, "web.seen", { has: "prize.example/win" });
m = garden(); ["m1", "m2", "m3"].forEach((id) => ok(m, "mail_open", { id })); refused(m, "mail_save", { id: "m3" }, "no file"); is(m, "mail[id=m3].addr", { is: "library@citylibrary.example" });
ok(m, "mail_send", { to: "library@citylibrary.example", subject: "My book", body: "Thank you." });

/* store apps and photos */
["plant-diary", "bird-quiz", "garden-planner", "paint"].forEach((app) => { ok(m, "install", { app }); ok(m, "open", { app }); ok(m, "pin", { app, to: "start" }); ok(m, "uninstall", { app }); });
["seat-planner", "film-quiz", "poster-maker"].forEach((app) => refused(m, "install", { app }, "no app called"));
[1, 2, 3].forEach((n) => ok(m, "open", { app: "photos", path: `OneDrive/Camera/IMG_300${n}.jpg` }));

/* saved work comes back; work saved before these pages existed still opens; a reset PC stays Tess's */
m = at("seedshop.example"); ok(m, "shop_add", { item: "gloves" }); let n = garden(); assert.ok(n.load(m.save()).ok); assert.strictEqual(n.save(), m.save());
const old = JSON.parse(garden().save()); delete old.web; delete old.sent; delete old.world; delete old.apps["plant-diary"]; delete old.apps["free-pc-cleaner"];
n = garden(); assert.ok(n.load(JSON.stringify(old)).ok); ok(n, "install", { app: "plant-diary" }); ok(n, "open", { app: "browser" }); ok(n, "web_search", { text: "bus" });
ok(n, "reset_pc", { keep: true }); assert.ok(n.s.apps["plant-diary"] && !n.s.apps["film-quiz"] && n.s.set.background === "plain");

/* the other world is as before */
m = W.machine({});
assert.ok(!("web" in m.s) && !("sent" in m.s) && !("world" in m.s) && !m.s.apps["plant-diary"] && m.s.apps["film-quiz"]);
["web_search", "web_fav", "mail_send", "mail_reply", "shop_add"].forEach((a) => refused(m, a, {}, "cannot do that")); refused(m, "install", { app: "plant-diary" }, "no app called");

/* words: the state, every page, the store and the drawings never name the other world; no long dashes */
const data = JSON.stringify([garden().s, Web.PAGES, Web.TOPICS, Web.PICTURES, Web.GOODS, Web.WORDS, Web.BIRDS, Object.keys(Web.SCENES).map((k) => Web.SCENES[k][0])]);
const said = data + fs.readFileSync(path.join(__dirname, "../js/pc-web.js"), "utf8").replace(/^.*\["seat-planner", "poster-maker".*$/m, "");
assert.ok(!NOBODY.test(said), "a word of the other world: " + (said.match(NOBODY) || [])[0]);
assert.ok(!/[\u2013\u2014]/.test(said), "long dash");
(data.match(/[a-z0-9.-]+\.(com|org|net|co\.uk)\b/gi) || []).forEach((a) => assert.ok(/\.example\.net$/.test(a), "a real address: " + a));
console.log("pc-web: all good, " + count + " tries");
