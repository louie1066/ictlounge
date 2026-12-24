/* Tests for the BASIC course: the language (js/basic-run.js) and the Star Rescue game (content/basic-course/star-rescue.bas).
   Run: node scripts/test_basic.js            (add --play for a longer run of 300 games) */
"use strict";
const fs = require("fs"), path = require("path");
const { Machine, SPEED } = require("../js/basic-run.js");
let good = 0, bad = 0;
function ok(name, yes, extra) { if (yes) { good++; } else { bad++; console.log("FAIL " + name + (extra === undefined ? "" : "  got: " + JSON.stringify(extra))); } }
function run(src, frames, opts) {
  const m = new Machine(Object.assign({ seed: 1 }, opts)), errors = m.load(src);
  if (errors.length) { return { m, error: errors[0].message, text: "" }; }
  m.start();
  for (let i = 0; i < (frames || 200) && m.state === "running"; i++) { m.frame(); }
  return { m, error: m.error && m.error.message, text: m.text() };
}
const out = (src, want) => { const r = run(src); ok(src, r.text === want && !r.error, r.error || r.text); };
const err = (src, part) => { const r = run(src); ok(src, r.error && r.error.includes(part), r.error || r.text); };

// Numbers, text and the order of sums
out('10 PRINT 2+3*4', "14"); out('10 PRINT (2+3)*4', "20"); out('10 PRINT -2^2', "-4"); out('10 PRINT 2^3^2', "64");
out('10 PRINT 7/2;" ";1/3', "3.5 0.33333333"); out('10 PRINT 100000000', "1E+8"); out('10 PRINT 0.5;" ";INT -2.5', "0.5 -3");
out('10 PRINT NOT 1=2', "1"); out('10 PRINT 5 AND 0;5 AND 1;0 OR 3', "051"); out('10 PRINT "yes" AND 1>0', "yes"); out('10 PRINT ABS -5+1', "6");
out('10 PRINT SQR 9^2', "9"); out('10 PRINT 1<2;1>2;1<>2;2<=2;2>=3', "10110"); out('10 PRINT "a"<"b";"a"="a"', "11");
out('10 LET a$="HELLO": PRINT a$(2);a$(2 TO 4);a$(TO 2);a$(4 TO);"[";a$(3 TO 2);"]"', "EELLHELO[]");
out('10 LET a$="HELLO"\n20 LET a$(2 TO 3)="ipx"\n30 PRINT a$;LEN a$', "HipLO5");
out('10 PRINT CHR$ 65;CODE "A";STR$ 12+"3";VAL "2*3"', "A651236"); out('10 PRINT BIN 00011000;" ";BIN 11', "24 3"); out('10 PRINT "say ""hi"""', 'say "hi"');
out('10 let Score=5: print SCORE', "5"); out('10 PRINT \u201Chi\u201D', "hi"); out('10 PRINT "\u00A35"', "`5");
// PRINT layout
out('10 PRINT "a","b"', "a               b"); out('10 PRINT "a"\'"b"', "a\nb"); out('10 PRINT AT 1,2;"x";AT 0,0;"y"', "y\n  x"); out('10 PRINT TAB 3;"x"', "   x");
out('10 PRINT "a";\n20 PRINT "b"\n30 PRINT\n40 PRINT "c"', "ab\n\nc");
out('10 FOR n=1 TO 24\n20 PRINT n\n30 NEXT n', Array.from({ length: 22 }, (_, i) => i + 3).join("\n"));
// Loops, jumps, arrays, data
out('10 FOR n=1 TO 3: PRINT n;: NEXT n: PRINT n', "1234"); out('10 FOR n=9 TO 1 STEP -4: PRINT n;: NEXT n', "951"); out('10 FOR n=5 TO 1: PRINT "no": NEXT n: PRINT "ok"', "ok");
out('10 FOR a=1 TO 2\n20 FOR b=1 TO 2\n30 PRINT a;b;" ";\n40 NEXT b\n50 NEXT a', "11 12 21 22");
out('10 IF 1=2 THEN PRINT "a": PRINT "b"\n20 IF 1=1 THEN PRINT "c": PRINT "d"', "c\nd"); out('10 GO TO 25\n20 PRINT "a"\n30 PRINT "b"', "b"); out('10 GOTO 9000\n20 PRINT 1', "");
out('10 GO SUB 100: PRINT "b"\n20 STOP\n100 PRINT "a";: RETURN', "ab"); out('10 IF 1 THEN GO SUB 100: PRINT "x"\n20 STOP\n100 PRINT "a";: RETURN', "ax");
out('10 DIM a(3): LET a(2)=7: PRINT a(1);a(2)', "07"); out('10 DIM a(2,3): LET a(2,3)=5: PRINT a(2,3)', "5"); out('10 DIM a$(2,4): LET a$(1)="abcdef": LET a$(2)="x": PRINT a$(1);a$(2);"|";a$(1,2 TO 3)', "abcdx   |bc");
out('10 READ a,b$: PRINT a;b$\n20 RESTORE 50: READ a: PRINT a\n40 DATA 1,"z"\n50 DATA 2*4', "1z\n8"); out('10 LET a=1: DIM a(2): PRINT a;a(1)', "10");
out('30 PRINT "c"\n10 PRINT "a"\n20 PRINT "b"', "a\nb\nc"); out('10 PRINT "a": STOP: PRINT "b"', "a"); out('10 REM PRINT 1: PRINT 2', "");
out('10 PRINT "old": CLS: PRINT "new"', "new"); out('10 PRINT INK 2;PAPER 6;BRIGHT 1;"x";ATTR (0,0)', "x114"); out('10 PRINT "Q";SCREEN$ (0,0)', "QQ");
out('10 POKE USR "a",BIN 11110000: PRINT CHR$ 144', "?"); out('10 PRINT CHR$ 144', "A");
// Clear messages with the line number
err('10 PRINT x', "Line 10: There is no variable called x"); err('10 PRIMT "a"', "Did you mean PRINT?"); err('10 x=5', "Start with LET"); err('10 LET a$=5', "holds text"); err('10 LET a="x"', "ends in $");
err('10 PRINT "a', "quote mark is missing"); err('10 PRINT 1/0', "divide by 0"); err('10 GO SUB 10', "without a RETURN"); err('10 RETURN', "nowhere to go back"); err('10 NEXT n', "has no FOR"); err('10 FOR n=2 TO 1', "has no NEXT");
err('10 DIM a(3)\n20 LET a(4)=1', "Line 20: a(4) does not exist"); err('10 READ a', "no DATA left"); err('10 READ a\n20 DATA "x"', "DATA in line 20 is text"); err('10 PRINT AT 22,0;"x"', "off the screen"); err('10 INK 12', "0 to 9");
err('10 IF 1=1 PRINT 2', "needs THEN"); err('10 IF 1=1 THEN 50', "THEN GO TO 50"); err('10 PRINT "a"+1', "STR$"); err('10 LET name$="x"', "one letter and $"); err('10 PLOT 1,1', "real Spectrum command"); err('PRINT 1', "line number"); err('10 PRINT (1+2', "closing bracket"); err('10 PRINT 1\n10 PRINT 2', "two lines"); err('10 LET a$="abc": PRINT a$(5)', "3 characters"); err('10 IF 1=1 THEN', "after THEN"); err('10 CLS 5', "does not need");

// The clock: an endless loop never freezes, and time is the same on every device
{
  const m = new Machine(); m.load("10 LET n=0\n20 LET n=n+1\n30 GO TO 20"); m.start(); for (let i = 0; i < 50; i++) { m.frame(); }
  ok("endless loop keeps running", m.state === "running" && Math.abs(m.vars.n - 25 * SPEED) < 5, m.vars.n); m.stop(); ok("stop works", m.state === "done");
  const t = (src) => { const x = new Machine(); x.load(src); x.start(); let n = 0; while (x.state === "running" && n < 999) { x.frame(); n++; } return n; };
  ok("PAUSE 50 is one second", t("10 PAUSE 50") === 51, t("10 PAUSE 50")); ok("BEEP takes its time", t("10 BEEP 1,0") >= 50 && t("10 BEEP 1,0") <= 52, t("10 BEEP 1,0"));
  ok("BEEP .04 and PAUSE 1 fit in 3 frames", t("10 FOR n=1 TO 10: BEEP .04,1: PAUSE 1: NEXT n") <= 32 && t("10 FOR n=1 TO 10: PAUSE 3: NEXT n") === 31);
}
// Keys: two at once, a quick tap, PAUSE 0
{
  const m = new Machine(), src = '10 LET a=0: LET b=0\n20 IF INKEY$="o" THEN LET a=a+1\n30 IF INKEY$=" " THEN LET b=b+1\n40 PAUSE 3: GO TO 20';
  m.load(src); m.start(); m.frame(); m.keyDown("o"); m.keyDown(" "); for (let i = 0; i < 30; i++) { m.frame(); }
  ok("two keys held together", m.vars.a >= 9 && m.vars.b === m.vars.a, m.vars); m.keyUp("o"); m.keyUp(" "); m.frame(); m.frame(); m.frame(); m.frame();
  const a = m.vars.a; for (let i = 0; i < 9; i++) { m.frame(); } ok("keys let go", m.vars.a === a);
  for (let d = 0; d < 3; d++) { const before = m.vars.a; for (let i = 0; i < d; i++) { m.frame(); } m.keyDown("o"); m.keyUp("o"); for (let i = 0; i < 12; i++) { m.frame(); } ok("a quick tap counts once " + d, m.vars.a === before + 1, m.vars.a - before); }
  const p = new Machine(); p.load("10 PAUSE 0\n20 PRINT INKEY$"); p.start(); for (let i = 0; i < 99; i++) { p.frame(); } ok("PAUSE 0 waits", p.state === "running"); p.keyDown("k"); p.frame(); p.frame(); ok("PAUSE 0 ends with a key", p.text() === "k", p.text());
}
// INPUT, typed lines, saving
{
  const m = new Machine(); m.load('10 INPUT "Name? ";n$;"Age? ";a\n20 PRINT n$;a'); m.start(); m.frame();
  ok("INPUT waits", m.state === "asking" && m.text().includes("Name? ")); m.answer("Ann"); ok("INPUT number check", m.answer("x") !== "" && m.answer("12") === ""); m.frame(); m.frame(); ok("INPUT", m.text().startsWith("Ann12"), m.text());
  const e = new Machine(); ok("enter", e.enter('20 PRINT "b"') === "" && e.enter('10 PRINT "a"') === "" && e.lines.length === 2); e.enter("RUN"); e.frame(); e.frame(); ok("typed RUN", e.text() === "a\nb", e.text());
  e.enter("CLS"); e.frame(); e.enter("LIST"); e.frame(); ok("LIST", e.text() === '  10 PRINT "a"\n  20 PRINT "b"', e.text()); e.enter("20"); ok("a number alone removes the line", e.lines.length === 1); ok("typed mistake", e.enter("PRNT 1").includes("PRINT"));
  const d = {}, store = { get: (k) => d[k] || null, set: (k, v) => { d[k] = v; } }, prog = '10 DIM b(1): LOAD "best" DATA b()\n20 PRINT b(1)\n30 LET b(1)=b(1)+5: SAVE "best" DATA b()';
  ok("nothing saved yet", run(prog, 9, { store }).text === "0"); ok("saved for next time", run(prog, 9, { store }).text === "5");
}
// Submit: "again" checks, seeds and typed answers (js/basic-course.js)
{
  const { mark } = require("../js/basic-course.js"), dice = '10 INPUT "Add? ";a\n20 PRINT "Sum ";INT (RND*6)+1+a';
  const again = (inputs, seed, text) => mark([{ type: "again", inputs, seed, checks: [{ type: "output_has", text }] }], dice, ["0"]).marks[0].ok;
  ok("again: seeds 1, 524 and 786 give 1, 4 and 6", again(["0"], 1, "Sum 1") && again(["0"], 524, "Sum 4") && again(["0"], 786, "Sum 6"));
  ok("again types its own answers", again(["10"], 786, "Sum 16") && !again(["10"], 786, "Sum 6")); ok("again without an answer fails", !again([], 1, "Sum 1"));
}
// Submit: place, colour, notes, time and endless (Section 3)
{
  const { mark } = require("../js/basic-course.js"), is = (src, c) => mark([c], src).marks[0].ok;
  const hi = '10 PRINT AT 2,24;"Hi"', cls = '10 BORDER 1: PAPER 0: INK 5: CLS: PRINT "Deep"';
  ok("at", is(hi, { type: "at", row: 2, col: 24, text: "hi" }) && !is(hi, { type: "at", row: 2, col: 25, text: "i" }) && !is(hi, { type: "at", row: 24, col: 2, text: "Hi" }) && !is(hi, { type: "at", row: 2, col: 23, text: "Hi" }));
  ok("colour", is(cls, { type: "colour", part: "border", n: 1 }) && is(cls, { type: "colour", part: "paper", n: 0 }) && is(cls, { type: "colour", part: "ink", n: 5, text: "deep" }) && !is(cls, { type: "colour", part: "ink", n: 5, text: "Not there" }));
  ok("paper without CLS is not the whole screen", !is('10 PAPER 1: PRINT "x"', { type: "colour", part: "paper", n: 1 }) && is('10 PAPER 1: PRINT "x"', { type: "colour", part: "paper", n: 1, text: "x" }));
  const tune = "10 BEEP .1,-60: BEEP .1,0: BEEP .1,12.4: BEEP .1,69";
  ok("notes", is(tune, { type: "notes", min: 4, list: [-60, 0, 12, 69] }) && !is(tune, { type: "notes", min: 5 }) && !is(tune, { type: "notes", list: [0] }) && !is("10 PRINT 1", { type: "notes" }));
  ok("lasts", is("10 PAUSE 50", { type: "lasts", min: 50 }) && !is("10 PAUSE 5", { type: "lasts", min: 50 }));
  ok("endless", is("10 GO TO 10", { type: "endless", yes: true }) && !is("10 GO TO 10", { type: "endless", yes: false }) && is("10 PRINT 1", { type: "endless", yes: false }) && !is("", { type: "endless", yes: false }));
}
// Submit: pictures in memory and on the screen (Section 4)
{
  const { mark } = require("../js/basic-course.js"), get = (src, c) => mark([Object.assign({ fail: "No." }, c)], src).marks[0], is = (src, c) => get(src, c).ok;
  const box = [255, 129, 129, 129, 129, 129, 129, 255], full = Array(8).fill(255);
  const load = '10 FOR n=0 TO 15: READ b: POKE USR "t"+n,b: NEXT n\n20 DATA ' + box.concat(full) + "\n", show = load + "30 INK 2: PRINT AT 5,30;CHR$ 163;CHR$ 164";
  ok("picture", is(load, { type: "picture", letter: "t", rows: box }) && is(load, { type: "picture", letter: "t", rows: box.concat(full) }) && !is(load, { type: "picture", letter: "s", rows: box }));
  ok("picture names the wrong row", get(load, { type: "picture", letter: "t", rows: box.concat([255, 255, 0, 255, 255, 255, 255, 255]) }).message === "No. Look at row 2 of picture u. Row 0 is the top row.");
  ok("drawn", is(show, { type: "drawn", rows: box.concat(full) }) && is(show, { type: "drawn", rows: box.concat(full), row: 5, col: 30, ink: 2 }) && !is(show, { type: "drawn", rows: box, row: 5, col: 31 }) && !is(show, { type: "drawn", rows: box, ink: 4 }) && !is(load, { type: "drawn", rows: box }));
  ok("drawn does not run over the end of a row", !is(load + '30 PRINT AT 5,31;CHR$ 163;CHR$ 164', { type: "drawn", rows: box.concat(full) }));
  const g = fs.readFileSync(path.join(__dirname, "../content/basic-course/star-rescue.bas"), "utf8"), crew = require("../content/basic-course/section-4.json").lessons[7].steps.filter((s) => s.project)[0];
  const nums = (rows) => rows.join("\n").match(/DATA [\d,]+$/gm).join(",").replace(/DATA /g, "").split(",");
  ok("the project has the numbers of the game", nums(crew.solution.filter((r) => +r.split(" ")[0] < 500)).join() === g.split("\n").filter((r) => /^96[0-7]\d DATA/.test(r)).map((r) => /DATA ([\d,]+)/.exec(r)[1]).join());
}
// Quizzes: when one option is exactly what the program shows, it must be the option marked right
const COURSE = path.join(__dirname, "..", "content", "basic-course");
for (const f of fs.readdirSync(COURSE).filter(f => /^section-\d+\.json$/.test(f))) {
  for (const l of JSON.parse(fs.readFileSync(path.join(COURSE, f), "utf8")).lessons) {
    for (const s of l.steps.filter(s => s.type === "quiz" && s.predict && s.code)) {
      const shown = run(s.code.join("\n")).text.trim().split(/\s*\n\s*/).join(", ") || "nothing";
      const same = s.options.findIndex(o => o.toLowerCase() === shown.toLowerCase());
      if (same >= 0) { ok(f + " " + l.id + ": " + s.ask, same === s.answer, shown); }
    }
  }
}
// Section 5, Spot the bug: with the key held down, the starter shows the mistake and the solution puts it right
{
  const bugs = require("../content/basic-course/section-5.json").lessons.map((l) => l.steps.find((s) => /^Spot the bug/.test(s.title))).filter((s) => s);
  const held = (rows, key, frames) => { const m = new Machine({ seed: 1 }); m.load(rows.join("\n")); m.start(); m.keyDown(key); for (let i = 0; i < frames; i++) { m.frame(); } return { v: m.vars, shown: m.text().replace(/\s+/g, "") }; };
  const both = (k, key, frames = 30) => [bugs[k].starter, bugs[k].solution].map((r) => held(r, key, frames)), a = both(0, "p"), b = both(1, "p"), c = both(2, "p"), d = both(3, " ", 18);   // 6 turns: the laser has not yet reached the top
  ok("bug 1: the star stays, then moves", a[0].v.x <= 6 && a[1].v.x > 12, a); ok("bug 2: a trail, then one star", b[0].shown.length > 5 && b[1].shown === "*", b);
  ok("bug 3: two answers, then one", c[0].shown === "12" && c[1].shown === "2", c); ok("bug 4: the laser is stuck, then flies", d[0].v.l === 16 && d[1].v.l < 10 && d[1].shown === "|", d);
}
// Section 6: plays the falling programs with the keys held down. No picture may leave a trail, and every turn takes 3 frames
{
  const les = require("../content/basic-course/section-6.json").lessons, last = (k) => les[k].steps.filter((s) => s.type === "code").pop().solution.join("\n");
  for (const [k, loop] of [[2, 130], [3, 180], [4, 400], [5, 300]]) {
    let trail = 0, slow = 0, most = 0, left = 99, right = -1, high = 0; const kinds = {};
    for (let seed = 1; seed <= 6; seed++) {
      const m = new Machine({ seed }); m.load(last(k)); const top = m.code.find((c) => c.line === loop), was = top.run; let at = -1;
      top.run = (x) => { if (at >= 0 && x.frames - at > 3) { slow++; } at = x.frames; was(x); };
      m.start();
      for (let f = 0; f < 3000; f++) {
        if (f % 700 === 0) { m.keyDown("o"); } if (f % 700 === 250) { m.keyUp("o"); m.keyDown("p"); } if (f % 700 === 550) { m.keyUp("p"); }
        if (f % 60 === 0) { m.keyDown(" "); } if (f % 60 === 20) { m.keyUp(" "); }
        m.frame(); if (f < 100 || !m.wait) { continue; }
        const v = m.vars, a = m.arrays, here = {}, big = (r, c) => { r = Math.floor(r) * 32 + c; [r, r + 1, r + 32, r + 33].forEach((q) => { here[q] = 1; }); };
        if (!a.y) { big(v.y, v.c); } else { a.y.data.forEach((y, i) => { if (!a.t || a.t.data[i]) { big(y, a.c.data[i]); } }); }
        if (a.t) { most = Math.max(most, a.t.data.filter((t) => t).length); a.t.data.forEach((t) => { kinds[t] = 1; }); }
        if (k === 5) { big(20, v.x); left = Math.min(left, v.x); right = Math.max(right, v.x); if (v.l) { high += v.l === 2; here[v.l * 32 + v.lx] = here[v.l * 32 + v.lx + 1] = 1; } }
        for (let q = 0; q < 704; q++) { if (!here[q] && m.pix.subarray(q * 8, q * 8 + 8).some((b) => b)) { trail++; } }
      }
      ok("Section 6 lesson " + (k + 1) + " runs", m.state === "running", m.error);
    }
    ok("Section 6 lesson " + (k + 1) + " leaves no trail and keeps its speed", !trail && !slow, { trail, slow });
    if (k > 3) { ok("all three kinds, six at once", most === 6 && kinds[1] && kinds[2] && kinds[3], { most, kinds }); }
    if (k === 5) { ok("the ship reaches both edges and the laser the top", left === 0 && right === 30 && high > 0, { left, right, high }); }
  }
}
module.exports = { run, ok, Machine, SPEED, done() { console.log(good + " passed, " + bad + " failed"); process.exitCode = bad ? 1 : 0; } };
const game = path.join(__dirname, "test_basic_game.js");
if (require.main === module) { if (fs.existsSync(game)) { require(game); } module.exports.done(); }
