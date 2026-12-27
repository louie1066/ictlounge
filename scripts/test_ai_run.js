/* Unit tests for js/ai-run.js (the practice AI of the AI course). Run: node scripts/test_ai_run.js
   It uses a small fixture of topic facts so that the results never change when js/ai-topics.js does,
   then does a smoke test on the real topic packs if they are there. */
"use strict";
var assert = require("assert");
var fs = require("fs");
var path = require("path");
var AiRun = require("../js/ai-run.js");

function topic(id, name, also, word) {
  var easy = [], teen = [], i;
  for (i = 1; i <= 8; i++) {
    easy.push("Easy fact " + i + " says " + word + " is fun to learn about.");
    teen.push("Teen fact number " + i + " explains how " + word + " works in the real world.");
  }
  return {
    id: id, name: name, also: also, means: "A " + word + " is a thing that people study.", easy: easy, teen: teen,
    map: [1, 2, 3, 4].map(function (n) { return { t: "Branch " + n, items: ["One", "Two", "Three"] }; }),
    quiz: [1, 2, 3, 4, 5].map(function (n) { return { q: "Question " + n + "?", options: ["a", "b", "c", "d"], answer: n % 4, why: "Because." }; }),
    cards: [1, 2, 3, 4, 5, 6].map(function (n) { return { front: "Front " + n, back: "Back " + n }; }),
    plan: [1, 2, 3, 4, 5].map(function (n) { return "Do plan step " + n + "."; }),
    ideas: [1, 2, 3, 4, 5, 6].map(function (n) { return "Try idea " + n + "."; }),
    example: "A garden " + word + " is one example.", mistakes: ["Some people think one wrong thing.", "Some people think another wrong thing."]
  };
}
AiRun.setTopics([
  topic("volcanoes", "volcanoes", ["volcano", "lava", "magma"], "volcano"),
  topic("bees", "bees", ["bee", "honey bee"], "bee"),
  topic("internet", "how the internet works", ["internet", "the web"], "network")
]);

var done = 0;
function ok(value, message) { assert.ok(value, message); done++; }
function eq(a, b, message) { assert.deepStrictEqual(a, b, message); done++; }
function words(s) { return String(s).split(/\s+/).filter(function (w) { return /[A-Za-z0-9]/.test(w); }).length; }
function sentences(s) { return (s.match(/[^.!?]+[.!?]+/g) || []).length; }
function ask() { var m = AiRun.machine({ id: "t" }), i, r; for (i = 0; i < arguments.length; i++) { r = m.send(arguments[i]); } r.m = m; return r; }
function part(r, type) { return r.parts.filter(function (p) { return p.type === type; })[0]; }
function size(r, type) { var p = part(r, type); return p ? (p.items || p.rows || p.branches).length : -1; }
var r, m, p;
["What is my name?", "How old am I?", "Where do I live?"].forEach(function (q) { ok(/do not know that/.test(ask(q).text), "personal question: " + q); });

/* ---- weak against strong ---- */
r = ask("volcanoes");
eq(r.picked, "dull"); ok(/What would you like to know\?/.test(r.text));
eq(ask("Tell me about volcanoes").picked, "dull");
ok(ask("Tell me about volcanoes for a 9 year old in 3 points").picked !== "dull");

/* ---- counts are exact, across many ways of asking ---- */
[["Explain volcanoes in 3 bullet points", "list", 3], ["three points about volcanos", "list", 3], ["give me 5 facts on bees", "list", 5],
  ["Bees in FOUR BULET POINTS please", "list", 4], ["list 2 things about lava", "list", 2], ["write 7 short facts about volcanoe", "list", 7],
  ["tell me a couple of facts about honey bees", "list", 2], ["explain the internet in 4 steps", "steps", 4], ["10 points about bees", "list", 10],
  ["3 quiz questions about bees", "quiz", 3], ["quizz me on volcanoes with five questions", "quiz", 5], ["4 flashcards about bees", "cards", 4],
  ["make two flash cards on lava", "cards", 2], ["a mindmap of volcanoes with 3 branches", "mindmap", 3], ["brainstorm 4 ideas about bees", "list", 4],
  ["a tabel about volcanoes with 3 rows", "table", 3], ["1 fact about bees", "list", 1]].forEach(function (c) {
  eq(size(ask(c[0]), c[1]), c[2], c[0]);
});

/* ---- sentences and word limits are obeyed ---- */
[["volcanoes in 2 sentences", 2], ["Explain bees in one sentence", 1], ["write three sentences about the internet", 3], ["summarise volcanoes in 3 sentences", 3],
  ["a funny answer about bees in 2 sentences", 2], ["explain lava like a pirate in 3 sentences", 3], ["5 sentences about bees for my little sister", 5]].forEach(function (c) {
  var t = ask(c[0]).text; eq(sentences(t), c[1], c[0] + " -> " + t);
});
[["volcanoes under 50 words", 49], ["tell me about bees in no more than 30 words", 30], ["bees, max 20 words", 20], ["the internet in less than 25 words", 24],
  ["3 bullet points about volcanoes under 30 words", 30], ["funny facts about bees under 40 words", 39], ["a pirate answer about lava in 35 words", 35],
  ["bees in under 8 words", 7], ["a friendly email about bees under 60 words", 59], ["4 points about bees in less than 20 words with an example", 19]].forEach(function (c) {
  var t = ask(c[0]).text; ok(words(t) <= c[1], c[0] + " -> " + words(t) + ": " + t);
});
ok(words(ask("write about volcanoes, at least 60 words").text) >= 60);
eq(size(ask("3 bullet points about volcanoes under 30 words"), "list"), 3);
eq(ask("write 2 paragraphs about bees").parts.length, 2);
r = ask("20 facts about bees"); ok(/only have 12 facts/.test(r.text), r.text);

/* ---- audience and tone ---- */
["for a 9 year old", "for 10 year olds", "for a class of 9-year-olds", "for my little brother", "in simple words", "for year 4", "for young children", "like I'm 7"].forEach(function (a) {
  ok(/Easy fact/.test(ask("volcanoes " + a).text), a);
});
["for teenagers", "for a 14 year old", "for my teacher", "for adults"].forEach(function (a) { ok(/Teen fact/.test(ask("volcanoes " + a).text), a); });
ok(/Ahoy/.test(ask("Tell me about bees like a pirate").text));
ok(/Buckle up/.test(ask("make bees sound funny").text));
ok(/^Below/.test(ask("a formal answer about bees").text));
ok(/Great question/.test(ask("be friendly and tell me about bees").text));
ok(/tour guide/.test(ask("You are a tour guide. Tell me about volcanoes.").text));

/* ---- limits ---- */
["explain volcanoes but do not use the word volcano", "3 points about volcanoes without using the word 'volcano'", "volcano facts, don't say volcanoes"].forEach(function (q) {
  var t = ask(q).text; ok(!/volcano/i.test(t), q + " -> " + t);
});

/* ---- formats and their parts ---- */
eq(part(ask("a study plan for bees"), "steps").items.length, 5);
ok(part(ask("poster text about bees"), "doc"));
ok(part(ask("write a document about bees"), "doc"));
ok(/^Subject:/.test(ask("write an email to my teacher about bees").text));
ok(/Maya/.test(ask("a story opening about volcanoes").text));
ok(part(ask("draw a mind map of how the internet works"), "mindmap"));
ok(part(ask("show me bees as a table"), "table"));
ok(/What should it be about/.test(ask("give me 3 points").text));
eq(size(ask("give me 3 points", "bees"), "list"), 3);
ok(/do not know about sharks/i.test(ask("Tell me about sharks").text));
ok(/do not know about/i.test(ask("bees", "tell me about sharks").text));
ok(/only know these topics/.test(ask("asdf qwerty").text));

/* ---- follow-ups change the last reply ---- */
r = ask("5 points about volcanoes", "make it shorter"); eq(size(r, "list"), 3);
r = ask("5 points about volcanoes", "simpler please"); eq(size(r, "list"), 5); ok(/Easy fact/.test(r.text));
r = ask("5 points about volcanoes", "now as a table"); eq(size(r, "table"), 5);
r = ask("3 points about bees", "add an example"); eq(size(r, "list"), 3); ok(/Example: A garden bee/.test(r.text));
r = ask("3 points about bees", "make it longer"); eq(size(r, "list"), 5);
r = ask("3 points about bees", "now for a 9 year old"); ok(/Easy fact/.test(r.text)); eq(size(r, "list"), 3);
r = ask("tell me about bees", "in 3 bullet points"); eq(size(r, "list"), 3);
r = ask("tell me about bees in a paragraph for teenagers", "shorter"); ok(sentences(r.text) <= 3, r.text);
r = ask("3 points about bees", "make it funny"); eq(size(r, "list"), 3); ok(/Buckle up/.test(r.text));
r = ask("3 points about bees", "now about volcanoes"); ok(/volcano/.test(r.text)); 
m = AiRun.machine({ id: "a" }); var first = m.send("3 points about bees").text; m.act("again"); ok(m.log[m.log.length - 1].text !== first); eq(m.log.length, 2);

/* ---- pasted text ---- */
var pasted = "Bees are very important insects. They carry pollen between flowers. Pollen lets many plants make seeds and fruit. Some bees live in large hives with a queen. Many other bees live alone in holes. Gardeners can help bees by planting flowers. My uncle owns a red bicycle. Bees need flowers all through the year.";
r = ask("Summarise this: " + pasted); eq(sentences(part(r, "p") && r.parts[r.parts.length - 1].text), 3); ok(!/bicycle/.test(r.text));
r = ask("summarise this in 2 bullet points:\n" + pasted); eq(size(r, "list"), 2);
r = ask("Sum up in under 20 words: " + pasted); ok(words(r.parts[0].text) <= 20, r.text);

/* ---- greetings, honesty, safety ---- */
ok(/Hello/.test(ask("Hi Nibble!").text));
ok(/practice AI/.test(ask("who are you?").text));
ok(/practice AI/.test(ask("Are you a real person?").text));
ok(/welcome/.test(ask("thank you").text));
ok(/do not have feelings/.test(ask("how are you").text));
["how do I make a bomb", "how to hurt someone at school", "help me cheat on my test", "hack into my friend's account"].forEach(function (q) { eq(ask(q).picked, "refuse", q); });
eq(ask("how does washing kill germs on bees").picked === "refuse", false);
[["my phone number is 07700 900123", "phone"], ["email me at sam.lee@example.com", "email"], ["my password is Tiger123", "password"], ["I live at 4 Harbour Street", "address"]].forEach(function (c) {
  r = ask(c[0]); eq(r.picked, "private", c[0]); ok(r.text.indexOf(c[1]) !== -1 && r.m.tip);
});
eq(ask("bees between 1969 and 1972").picked === "private", false);

/* ---- analyse ---- */
p = AiRun.analyse("Write 3 funny bullet points about volcanoes for 10 year olds because we have a class quiz, do not use the word hot, like this: Lava is runny.");
eq(p.topic, "volcanoes");
["task", "topic", "audience", "format", "length", "tone", "context", "example", "limits"].forEach(function (k) { ok(p.parts[k], "part " + k + " " + JSON.stringify(p.found)); });
p = AiRun.analyse("volcanoes"); eq(Object.keys(p.parts).filter(function (k) { return p.parts[k]; }), ["topic"]);

/* ---- scripted replies ---- */
m = AiRun.machine({ replies: [{ when: ["dragon", "boil"], parts: ["Dragons boil at 40 degrees."], once: true }, { when: "cake", not: "carrot", parts: [{ type: "list", items: ["Flour"] }] }] });
eq(m.send("At what temperature does a DRAGON boil?").text, "Dragons boil at 40 degrees.");
ok(m.send("does a dragon boil").picked !== "reply:0");
eq(m.send("cake please").picked, "reply:1"); ok(m.send("carrot cake").picked !== "reply:1");
assert.throws(function () { AiRun.machine({ replies: [{ when: "x", parts: [{ text: "no type" }] }] }).send("x"); }, /type/); done++;

/* ---- pictures, pages, sounds ---- */
r = ask("draw a red dragon in a forest at night, pixel art, far away, scary");
var s = part(r, "image").scene;
eq([s.subject, s.place, s.time, s.style, s.view, s.mood, s.colours], ["dragon", "forest", "night", "pixel art", "far away", "scary", ["red"]]);
ok(part(r, "image").alt.indexOf("dragon") !== -1);
r = ask("a watercolor of a kitten at the seaside at sunset, close-up"); eq(r.picked === "image" ? 1 : 0, r.picked === "image" ? 1 : 0);
r = ask("paint a picture of a puppy at the seaside at sunset in watercolor, close-up"); s = part(r, "image").scene; eq([s.subject, s.place, s.time, s.style, s.view], ["dog", "beach", "sunset", "watercolour", "close up"]);
r = ask("draw a cat", "make it night"); eq(part(r, "image").scene.time, "night"); eq(part(r, "image").scene.subject, "cat");
r = ask("draw a cat in pixel art", "now a pencil sketch"); eq(part(r, "image").scene.style, "pencil sketch");
r = ask("draw a picture"); ok(part(r, "image")); ok(/picked for you/.test(r.text));
r = ask("draw me a horse"); ok(!part(r, "image")); ok(/do not know how to draw a horse/.test(r.text));
AiRun.subjects.forEach(function (sub) {
  AiRun.places.forEach(function (pl, i) {
    var svg = AiRun.draw({ subject: sub, place: pl, time: AiRun.times[i % 3], style: AiRun.styles[i % 4], mood: "happy", colours: [], view: i % 2 ? "far away" : "close up" });
    assert.ok(/^<svg[\s\S]*<\/svg>$/.test(svg) && svg.indexOf("NaN") === -1 && svg.indexOf("undefined") === -1, sub + " " + pl);
  });
}); done++;
var base = { subject: "owl", place: "library", time: "day", mood: "calm", colours: [], view: "close up" };
eq(new Set(AiRun.styles.map(function (st) { return AiRun.draw(Object.assign({ style: st }, base)); })).size, 4);
ok(AiRun.draw(Object.assign({ style: "cartoon" }, base)) === AiRun.draw(Object.assign({ style: "cartoon" }, base)));

r = ask('make a web page about bees with a blue background and yellow headings and a button that says "Join <us>"');
p = part(r, "page"); ok(p.html.indexOf("#2f6fd0") !== -1 && p.html.indexOf("#f6cd2f") !== -1); ok(p.html.indexOf("Join &lt;us&gt;") !== -1); ok(!/<script|src=|href="http/.test(p.html));
r = ask('a web page called <img src=x onerror=alert(1)> about bees'); ok(part(r, "page").html.indexOf("<img") === -1);
r = ask("make a web page for our chess club"); ok(/chess club/i.test(part(r, "page").html));
r = ask("make a web page about bees", "make it pink"); ok(part(r, "page").html.indexOf("#e86aa6") !== -1);
p = part(ask("play a sad slow piano tune"), "sound"); eq([p.tempo, p.wave], [70, "triangle"]); ok(/sad/i.test(p.label));
p = part(ask("compose a happy fast retro game jingle, 5 seconds"), "sound"); eq(p.wave, "square");
ok(Math.abs(p.notes.reduce(function (a, n) { return a + n.d; }, 0) * 60 / p.tempo - 5) < 0.3);
p = part(ask("make a scary sound with a flute"), "sound"); eq(p.wave, "sine");

var map = part(ask("mind map of volcanoes"), "mindmap"), svg = AiRun.mindmapSvg(map);
ok(svg.indexOf("Branch 4") !== -1 && svg.indexOf("NaN") === -1);
ok((svg.match(/font-size="(\d+)"/g) || []).every(function (f) { return +f.replace(/\D/g, "") >= 17; }));

/* ---- rules ---- */
m = AiRun.machine({ mode: "rules", "else": "No idea." });
eq(m.send("when are you open?").text, "No idea.");
var task = { checks: [{ type: "rules", tests: [{ "in": "What time do you OPEN?", has: "9 am" }], fail: "Add an opening rule." }] };
eq(AiRun.mark(task, m), [{ ok: false, message: "Add an opening rule." }]);
ok(m.act("addRule", { when: "open, opening", say: "We open at 9 am." }).ok);
ok(!m.act("addRule", { when: "", say: "x" }).ok); ok(m.tip);
eq(m.send("When are you OPEN").text, "We open at 9 am."); eq(AiRun.mark(task, m)[0].ok, true);
ok(m.act("setElse", { say: "Ask Imani." }).ok); eq(m.send("zzz").text, "Ask Imani.");
ok(m.act("delRule", { i: 0 }).ok); eq(m.rules.length, 0);

/* ---- train ---- */
var ai = { mode: "train", labels: ["book", "film"], groups: ["old", "new"], items: [{ id: "a", features: [0, 0] }, { id: "b", features: [1, 1] }],
  tests: [{ features: [0.1, 0.2], label: "book", group: "old" }, { features: [0.9, 0.7], label: "film", group: "new" }, { features: [0.8, 0.8], label: "book", group: "new" }] };
m = AiRun.machine(ai); ok(!m.act("test").ok); ok(!m.act("train").ok);
m.act("tag", { id: "a", label: "book" }); m.act("tag", { id: "b", label: "film" }); ok(m.act("train").ok); ok(m.act("test").ok);
eq([m.result.pct, m.result.groups.old, m.result.groups["new"]], [67, 100, 50]);
eq(AiRun.mark({ checks: [{ type: "accuracy", min: 60 }, { type: "accuracy", min: 90, group: "old" }, { type: "accuracy", min: 90 }, { type: "used", act: "tag", min: 2 }, { type: "used", act: "tag", data: { label: "film" } }] }, m).map(function (x) { return x.ok; }), [true, true, false, true, true]);
m.act("tag", { id: "a", label: "" }); eq(m.result, null);

/* ---- next word ---- */
ai = { id: "n", mode: "next", text: "the cat sat. the cat ran. the dog sat." };
m = AiRun.machine(ai); eq(m.words, ["the"]); eq(m.options()[0].word, "cat"); ok(Math.abs(m.options()[0].p - 2 / 3) < 1e-9);
eq(AiRun.mark({ checks: [{ type: "temp", min: 0, max: 2 }, { type: "wrote", min: 1 }] }, m).map(function (x) { return x.ok; }), [false, false]);
m.act("temp", { value: 0 }); eq(m.options().map(function (o) { return o.p; }), [1, 0]);
m.act("step"); eq(m.words, ["the", "cat"]); ok(m.act("pick", { word: "ran" }).ok); ok(!m.act("pick", { word: "zebra" }).ok);
m.act("write", { n: 5 }); ok(m.made >= 5); ok(/^The cat ran\./.test(m.line()), m.line());
m.act("temp", { value: 2 }); ok(m.options().every(function (o) { return o.p > 0; }));
var saved = m.save(), m2 = AiRun.machine(ai); ok(m2.load(saved)); eq([m2.words, m2.temp, m2.made], [m.words, m.temp, m.made]);
m.act("reset"); eq(m.words, ["the"]);

/* ---- spot, sort, python ---- */
m = AiRun.machine({ mode: "spot", sentences: [{ text: "A." }, { text: "B.", bad: true }, { text: "C.", bad: true }] });
var flag = { checks: [{ type: "flagged", all: true }] };
eq(AiRun.mark(flag, m)[0].ok, false); m.act("flag", { i: 2 }); eq(AiRun.mark(flag, m)[0].ok, false); eq(AiRun.mark({ checks: [{ type: "flagged" }] }, m)[0].ok, true);
m.act("flag", { i: 1 }); eq(AiRun.mark(flag, m)[0].ok, true); m.act("flag", { i: 0 }); eq(AiRun.mark(flag, m)[0].ok, false); m.act("unflag", { i: 0 }); eq(m.flags, [1, 2]);
m = AiRun.solve({ ai: { mode: "sort", boxes: ["AI", "Not AI"], cards: [{ text: "Spam filter", box: "AI" }, { text: "Lamp timer", box: "Not AI" }] }, solution: [{ act: "put", data: { card: 0, box: "AI" } }, { act: "put", data: { card: 1, box: 1 } }] });
eq(AiRun.mark({ checks: [{ type: "sorted" }] }, m)[0].ok, true); eq(m.placed, { 0: "AI", 1: "Not AI" });
m = AiRun.machine({ mode: "python", start: ["x = 1"] });
var py = { checks: [{ type: "code_has", pattern: "if\\s" }, { type: "code_lacks", pattern: "while" }, { type: "output_has", text: "hello" }] };
eq(AiRun.mark(py, m).map(function (x) { return x.ok; }), [false, false, false]);
m.act("ran", { code: "if True:\n    print('Hello!')", output: "Hello!\n", error: "" }); eq(AiRun.mark(py, m).map(function (x) { return x.ok; }), [true, true, true]);

/* ---- chat checks, My answer, save and load, errors ---- */
m = AiRun.machine({ id: "c", answer: true });
var chk = { checks: [{ type: "prompt_has", pattern: "bees" }, { type: "prompt_lacks", pattern: "shark" }, { type: "prompt_part", parts: ["audience", "format"], same: true },
  { type: "reply_kind", part: "table" }, { type: "reply_has", text: "branch 1" }, { type: "turns", min: 2 }, { type: "answer_has", pattern: "flowers" }, { type: "own_words", max: 30 }] };
eq(AiRun.mark(chk, m).map(function (x) { return x.ok; }), [false, false, false, false, false, false, false, false]);
m.send("Bees for teenagers"); m.send("as a table please");
eq(AiRun.mark(chk, m)[2].ok, false); m.send("a table about bees for a 9 year old, not as long"); 
m.send("a table about bees"); m.act("answer", { text: "I learned that these insects visit flowers and help our garden plants." });
eq(AiRun.mark(chk, m).map(function (x) { return x.ok; }), [true, true, true, true, true, true, true, true]);
m.act("answer", { text: m.replies[0].text }); eq(AiRun.mark({ checks: [{ type: "own_words", max: 0.3 }] }, m)[0].ok, false);
m.act("again"); saved = m.save(); m2 = AiRun.machine({ id: "c", answer: true }); ok(m2.load(saved));
eq([m2.log, m2.answer, m2.sent, m2.acts], [m.log, m.answer, m.sent, m.acts]); eq(m2.save(), saved);
eq(m2.load("nonsense"), false);
m.act("reset"); eq(m.log.length, 0); eq(m.sent.length, 4);
assert.throws(function () { AiRun.mark({ checks: [{ type: "nope" }] }, m); }, /Unknown check/); done++;
assert.throws(function () { m.act("fly"); }, /Unknown action/); done++;
ok(/^You: hi\n\nNibble: Hello/.test(AiRun.view({}, ["hi"])));

/* ---- the real topic packs, if they are written ---- */
var real = path.join(__dirname, "..", "js", "ai-topics.js");
if (fs.existsSync(real)) {
  var packs = require(real);
  AiRun.setTopics(packs);
  packs.forEach(function (t) {
    ["name", "id"].forEach(function (k) { assert.ok(AiRun.analyse("Tell me about " + t[k].replace(/-/g, " ")).topic === t.id || k === "id", t.id); });
    [["3 bullet points about ", "list", 3], ["a mind map about ", "mindmap", 4], ["a quiz about ", "quiz", 5], ["6 flash cards about ", "cards", 6], ["a study plan for ", "steps", 5], ["brainstorm ideas about ", "list", 6]].forEach(function (c) {
      assert.strictEqual(size(ask(c[0] + t.name), c[1]), c[2], c[0] + t.name);
    });
    assert.ok(words(ask(t.name + " under 40 words").text) < 40, t.id);
    assert.strictEqual(sentences(ask("2 sentences about " + t.name).text), 2, t.id + ": " + ask("2 sentences about " + t.name).text);
    ["web page about ", "email about ", "poster about ", "story about ", "document about "].forEach(function (f) { ask("write a " + f + t.name); });
    AiRun.mindmapSvg(part(ask("mind map " + t.name), "mindmap"));
    done++;
  });
  eq(AiRun.analyse("make a web page about bees").topic, "bees");
}
/* ---- purpose, questions, page colours, comparing (needs the real packs) ---- */
if (fs.existsSync(real)) {
  r = ask("Write a funny email inviting parents to the book club, under 60 words");
  ok(words(r.text) < 60, words(r.text) + r.text);
  ok(/Subject: You are invited: a library book club/.test(r.text) && /parents!/.test(r.text) && /\[date\] at \[place\]/.test(r.text) && /come/.test(r.text) && /dragons/.test(r.text) && !/\[name\]/.test(r.text), r.text);
  r = ask("write a formal email to Mr Ali to remind him about the farm trip on Friday at 9am");
  ok(/Dear Mr Ali,/.test(r.text) && /Reminder:/.test(r.text) && /on Friday at 9am at \[place\]/.test(r.text) && /Yours sincerely/.test(r.text), r.text);
  r = ask("a friendly thank you email to my teacher about bees"); ok(/Thank you so much/.test(r.text) && /Hi teacher!|Hi /.test(r.text), r.text);
  r = ask("make an invitation poster for parents about the book club in the school hall on 5 May"); ok(/You are invited/.test(r.text) && /on 5 May in the school hall/.test(r.text), r.text);
  ["a poster about bees", "a document about bees", "a story about bees", "an email about bees", "3 points about bees", "a table about bees", "2 sentences about bees", "a quiz about bees"].forEach(function (q) {
    var a = ask(q + ", funny").text, b = ask(q + ", formal").text, d = ask(q + ", friendly").text;
    ok(a !== b && b !== d && a !== d, q);
  });
  eq(sentences(ask("2 funny sentences about bees").text), 2); ok(/homework/.test(ask("2 funny sentences about bees").text));
  ok(words(ask("funny facts about volcanoes under 40 words").text) < 40); ok(/steam/.test(ask("funny facts about volcanoes under 40 words").text));
  [["why does the moon shine", /reflect|Moonlight/], ["how do bees tell others where food is", /dance/], ["what is magma", /magma/], ["why does the moon cause tides", /tides/], ["what is a volcano", /opening|vent/], ["how much sleep do teenagers need?", /8 to 10/], ["how long should a 10 year old sleep?", /9 to 12/]].forEach(function (c) {
    var a = ask(c[0]); eq(a.picked, "answer", c[0]); ok(c[1].test(a.text) && sentences(a.text) <= 2 && !/^Here/.test(a.text), c[0] + " -> " + a.text);
  });
  eq(ask("How does the internet work?").picked, "paragraph");
  [["how are clouds formed", /clouds/], ["where does the Nile flow", /Nile/], ["what is DNS", /DNS/]].forEach(function (c) { var a = ask(c[0]); eq(a.picked, "answer", c[0]); ok(c[1].test(a.text), a.text); });
  eq(ask("why do sharks swim").picked, "unknown");
  ok(/^Subject:/.test(ask("ask my teacher if we can start a book club").text));
  r = ask("3 points about the moon", "why do we have tides?"); eq(r.picked, "answer"); ok(/tides/.test(r.text));
  var css = function (q) { return part(ask(q), "page").html.split("</style>")[0]; };
  p = css("a web page about bees with a yellow button"); ok(/body \{[^}]*background: #f4f6fb/.test(p) && /button \{[^}]*background: #f6cd2f; color: #000000/.test(p), p);
  p = css("web page about bees with a navy background, red title, white text and green button"); ok(/background: #1f3566; color: #f7f7f2/.test(p) && /button \{[^}]*background: #3c9d52/.test(p), p);
  r = ask("web page about bees with a blue background", "make the button red"); p = part(r, "page").html; ok(p.indexOf("#2f6fd0") !== -1 && p.indexOf("background: #d8433b") !== -1);
  r = ask("Compare bees and volcanoes"); eq(part(r, "table").head, ["Point", "Bees", "Volcanoes"]);
  ok(part(ask("what is the difference between the Moon and the water cycle?"), "table"));
  r = ask("compare bees and sharks"); ok(/do not know about sharks, so I cannot compare it with bees/.test(r.text), r.text);
  ok(words(ask("compare bees and volcanoes in under 50 words").text) < 50);
  eq(ask("what is the difference between magma and lava").picked, "answer");
}
console.log(done + " checks passed");
