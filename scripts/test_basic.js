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
// Section 7: a simple player moves, fires, catches and crashes. The counters must be right, no touch may be missed, no trail left, and a turn takes 3 frames, and 10 more for each crash
{
  const les = require("../content/basic-course/section-7.json").lessons, last = (k) => les[k].steps.filter((s) => s.type === "code").pop().solution.join("\n");
  const near = (a, b) => Math.abs(a - b) < 2;
  for (const k of [1, 2, 3, 4, 5]) {
    let trail = 0, slow = 0, missed = 0, wrong = 0, ended = 0; const all = { hits: 0, saved: 0, resets: 0, crashes: 0 };
    for (let seed = 1; seed <= 12; seed++) {
      const m = new Machine({ seed }); m.load(last(k)); let at = -1, crash = 0, hits = 0, saved = 0, lives = 3;
      const spy = (line, f) => { const c = m.code.find((q) => q.line === line), was = c && c.run; if (c) { c.run = (x) => { f(x); was(x); }; } };
      spy(300, (x) => { if (at >= 0 && x.frames - at > 3 + 10 * crash) { slow++; } at = x.frames; crash = 0; });
      spy(1000, (x) => { if (x.vars.k === 3) { saved = 0; all.resets++; } else { hits++; all.hits++; } });
      spy(1100, (x) => { if (x.vars.k === 3) { saved++; all.saved++; } else if (k > 2) { lives--; all.crashes++; crash++; } });
      m.start();
      for (let f = 0; f < (k > 3 ? 20000 : 4000) && m.state === "running"; f++) {
        const v = m.vars, a = m.arrays;
        if (a.t && v.x !== undefined && f % 3 === 0) {   // goes to the lowest thing. In some games it shoots and touches everything
          let low = -1; a.t.data.forEach((t, i) => { if (t && a.y.data[i] < 20 && (low < 0 || a.y.data[i] > a.y.data[low])) { low = i; } });
          ["o", "p", " "].forEach((q) => m.keyUp(q));
          if (low >= 0) { const d = a.c.data[low] - v.x; if (d) { m.keyDown(d < 0 ? "o" : "p"); } if (Math.abs(d) < 2 && (a.t.data[low] < 3 || seed % 3 === 0) && seed % 4) { m.keyDown(" "); } }
        }
        m.frame(); if (f < 100 || !m.wait || m.border === 2 || m.state !== "running") { continue; }
        const here = {}, big = (r, c) => { r = Math.floor(r) * 32 + c; [r, r + 1, r + 32, r + 33].forEach((q) => { here[q] = 1; }); };
        a.t.data.forEach((t, i) => {
          if (!t) { return; }
          const n = Math.floor(a.y.data[i]), c = a.c.data[i]; big(n, c);
          if (n > 2 && v.l && near(v.l, n) && near(v.lx, c)) { missed++; }
          if (n >= 19 && near(v.x, c) && (k > 2 || (k === 2 && t === 3))) { missed++; }
        });
        big(20, v.x); if (v.l) { here[v.l * 32 + v.lx] = here[v.l * 32 + v.lx + 1] = 1; }
        for (let q = k > 1 ? 32 : 0; q < 704 && f < 3000; q++) { if (!here[q] && m.pix.subarray(q * 8, q * 8 + 8).some((b) => b)) { trail++; } }
        if (f % 10) { continue; }
        const top = m.text().split("\n")[0].trim().replace(/ +/g, " "), want = "HITS " + hits + " SAVED " + saved + (k > 3 ? " LIVES " + lives : "");
        if (k > 1 && top !== want) { wrong++; }
      }
      ended += m.state === "done" && m.text().includes("GAME OVER") && m.text().includes("LIVES 0") && lives === 0 && m.border === 0;
      ok("Section 7 lesson " + (k + 1) + " has no error", !m.error, m.error);
    }
    ok("Section 7 lesson " + (k + 1) + ": no trail, right speed, no missed touch, right counters", !trail && !slow && !missed && !wrong, { trail, slow, missed, wrong });
    ok("Section 7 lesson " + (k + 1) + ": everything happened", all.hits > 20 && (k < 2 || (all.saved > 5 && all.resets > 2)) && (k < 3 || all.crashes > 5), all);
    ok("Section 7 lesson " + (k + 1) + ": the game ends only from lesson 5 on", k > 3 ? ended === 12 : ended === 0, ended);
  }
  // The bug in lesson 2: with OR, one laser empties the sky
  const bug = les[1].steps.find((s) => /^Spot the bug/.test(s.title)), shots = (rows) => { const m = new Machine({ seed: 2 }); m.load(rows.join("\n")); m.start(); let n = 0; const c = m.code.find((q) => q.line === 1000), was = c.run; c.run = (x) => { n++; was(x); }; for (let f = 0; f < 900; f++) { if (f % 90 === 0) { m.keyDown(" "); } if (f % 90 === 9) { m.keyUp(" "); } m.frame(); } return n; };
  ok("lesson 2 bug: far more hits with OR", shots(bug.starter) > shots(bug.solution) + 4, [shots(bug.starter), shots(bug.solution)]);
  // Notes: Play again. RUN starts the counters again
  const again = new Machine({ seed: 3 }); again.load(require("../content/basic-course/notes-7.json").concepts[4].practice[2].solution.join("\n")); again.start();
  for (let f = 0; f < 9000 && !again.text().includes("Press n"); f++) { again.frame(); }
  const over = again.text().includes("GAME OVER"); again.keyDown("n"); for (let f = 0; f < 20; f++) { again.frame(); } again.keyUp("n"); for (let f = 0; f < 60; f++) { again.frame(); }
  ok("notes: play again", over && !again.text().includes("GAME OVER") && again.text().includes("LIVES 3") && again.state === "running", again.text());
}
// Section 8: the same simple player. Score, power-ups and lives are counted here too and must match the game. No trail, no GO SUB left open, and short turns
{
  const les = require("../content/basic-course/section-8.json").lessons, notes = require("../content/basic-course/notes-8.json").concepts, last = (k) => les[k].steps.filter((s) => s.type === "code").pop().solution.join("\n");
  const play = (src, k, seeds, strong) => {
    const n = { trail: 0, open: 0, slow: 0, wrong: 0, ended: 0, errors: 0, resets: 0, boom: 0, double: 0, shieldOn: 0, shieldHit: 0, dodged: 0 };
    for (let seed = 1; seed <= seeds; seed++) {
      const m = new Machine({ seed }); m.load(src); let at = -1, pause = 0, score = 0, saved = 0, lives = 3, lasers = 1, shield = 0;
      const spy = (line, f) => { const c = m.code.find((q) => q.line === line), was = c && c.run; if (c) { c.run = (x) => { f(x); was(x); }; } };
      spy(300, (x) => { if (at >= 0 && x.frames - at > 3 + pause) { n.slow++; } if (x.stack.length) { n.open++; } at = x.frames; pause = 0; });
      spy(1000, (x) => { pause += 3; if (x.vars.k === 3) { score = Math.max(0, score - 50); saved = 0; n.resets++; } else { score += 10 * x.vars.k; } });
      spy(1100, (x) => {
        pause += 4;
        if (x.vars.k === 3) { score += 50; saved++; if (k > 2 && saved === 3) { pause += 6; saved = 0; if (k > 3 && lasers === 2) { shield = strong || 1; n.shieldOn++; } else { lasers = 2; n.double++; } } }
        else if (shield) { shield--; n.shieldHit++; } else { lives--; lasers = 1; pause += 11; }
      });
      spy(1400, () => { n.boom++; });
      m.start();
      for (let f = 0; f < 9000 && m.state === "running"; f++) {
        const v = m.vars, a = m.arrays;
        if (a.t && v.x !== undefined && f % 3 === 0) {
          let low = -1; a.t.data.forEach((t, i) => { if (t && t < 5 && a.y.data[i] < 20 && (low < 0 || a.y.data[i] > a.y.data[low])) { low = i; } });
          ["o", "p", " "].forEach((q) => m.keyUp(q));
          if (low >= 0) { const d = a.c.data[low] - v.x; if (d) { m.keyDown(d < 0 ? "o" : "p"); } if (Math.abs(d) < 2 && (a.t.data[low] < 3 || seed % 5 === 0)) { m.keyDown(" "); } }
        }
        m.frame(); if (f < 100 || m.lastLine !== 700 || m.state !== "running") { continue; }
        const here = {}, big = (r, c) => { r = Math.floor(r) * 32 + c; [r, r + 1, r + 32, r + 33].forEach((q) => { here[q] = 1; }); };
        a.t.data.forEach((t, i) => { if (t) { big(a.y.data[i], a.c.data[i]); } }); big(20, v.x);
        if (v.l) { const w = v.w || 1; for (let q = v.lx - w + 1; q <= v.lx + w; q++) { if (q >= 0 && q < 32) { here[v.l * 32 + q] = 1; } } }
        for (let q = 64; q < 704 && f < 1200; q++) { if (!here[q] && m.pix.subarray(q * 8, q * 8 + 8).some((b) => b)) { n.trail++; } }
        const rows = m.text().split("\n"), top = rows[0].trim().replace(/ +/g, " "), words = (lasers === 2 ? "DOUBLE LASER" : "") + (shield ? "SHIELD" : "");
        if (k > 0 && top !== "SCORE " + score + " SAVED " + saved + " LIVES " + lives) { n.wrong++; }
        if (k > 2 && rows[1].trim().replace(/ {2,}/, "") !== words) { n.wrong++; }
        if (k > 3 && !strong && (m.attr[20 * 32 + v.x] & 7) !== (shield ? 5 : 7)) { n.wrong++; }
      }
      if (m.error) { n.errors++; console.log(m.error); }
      n.ended += m.state === "done" && m.text().includes("GAME OVER") && lives === 0;
    }
    return n;
  };
  for (const k of [0, 1, 2, 3, 4]) {
    const n = play(last(k), k, 12), name = "Section 8 lesson " + (k + 1);
    ok(name + ": no error, no trail, no open GO SUB, right speed, right numbers", !(n.errors + n.trail + n.open + n.slow + n.wrong), n);
    ok(name + ": everything happened", n.ended > 6 && n.resets > 2 && (k < 2 || n.boom > 100) && (k < 3 || n.double > 5) && (k < 4 || (n.shieldOn > 5 && n.shieldHit > 5)), n);
  }
  const strong = play(notes[4].practice[2].solution.join("\n"), 4, 5, 2); ok("notes: a stronger shield", !(strong.errors + strong.trail + strong.open + strong.wrong) && strong.shieldHit > 1, strong);
  const text = (rows, n) => run(rows.join("\n"), n || 900), bug = (k) => les[k].steps.find((s) => /^Spot the bug/.test(s.title));
  ok("lesson 1 bug: a third line, then an error", text(bug(0).starter).text.split("-----").length === 7 && /nowhere to go back/.test(text(bug(0).starter).error));
  const trail = (rows) => text(rows).m.pix.some((b) => b); ok("lesson 4 bug: a trail only in the starter", trail(bug(3).starter) && !trail(bug(3).solution));
  for (const c of notes) { for (const t of c.practice) { ok("notes: " + t.title + " has no error", !text(t.solution).error, text(t.solution).error); } }
}
// Section 9: a beginner and a good player. Waves, the boss, the end screen, the best score and play again. Row 0 and row 1 must match the game, no trail, no open GO SUB, right speed
{
  const les = require("../content/basic-course/section-9.json").lessons, notes = require("../content/basic-course/notes-9.json").concepts, tasks = (k) => les[k].steps.filter((s) => s.type === "code"), last = (k) => tasks(k).pop().solution.join("\n");
  const play = (src, o) => {   // o: seeds, seconds, boss (it can be hit), end (there is an end screen)
    const n = { errors: 0, trail: 0, open: 0, slow: 0, wrong: 0, gap: 0, ended: 0, again: 0, best: 0, boss: 0, beaten: 0, wave: 0, sideways: 0 }, kinds = {};
    for (let seed = 1; seed <= o.seeds; seed++) {
      const d = {}, m = new Machine({ seed, store: { get: (q) => d[q] || null, set: (q, v) => { d[q] = v; } } }), good = seed % 2; let at = -1, pause = 0, over = false; m.load(src);
      const spy = (line, f) => { const c = m.code.find((q) => q.line === line), was = c && c.run; if (c) { c.run = (x) => { f(x); was(x); }; } };
      spy(300, (x) => { if (at >= 0 && x.frames - at > 3 + pause) { n.slow++; } if (x.stack.length) { n.open++; } at = x.frames; pause = 0; });
      [[1000, 3], [1100, 21], [2010, 60], [2425, 3], [2460, 20]].forEach(([line, more]) => spy(line, () => { pause += more; }));
      spy(2220, () => { n.boss++; }); spy(2460, () => { n.beaten++; }); spy(1290, () => { over = true; at = -1; }); spy(558, () => { n.sideways++; });
      m.start();
      for (let f = 0; f < 50 * o.seconds && m.state === "running"; f++) {
        const v = m.vars, a = m.arrays;
        if (m.lastLine === 4100) { m.keyDown(" "); m.frame(); m.keyUp(" "); continue; }   // the title screen
        if (over && o.end) {
          if (m.lastLine !== 1390) { m.frame(); continue; }
          n.ended++; n.best += !!d.best && JSON.parse(d.best).data[0] === v.score && m.text().includes("BEST " + v.score);
          ["o", "p", " "].forEach((q) => m.keyUp(q)); for (let q = 0; q < 30; q++) { m.frame(); } m.keyDown(" "); for (let q = 0; q < 6; q++) { m.frame(); } m.keyUp(" "); for (let q = 0; q < 70; q++) { m.frame(); }
          n.again += m.state === "running" && !m.text().includes("GAME OVER") && v.wave === 1 && v.lives > 2 && v.shield === 0 && v.lasers === 1; break;
        }
        if (a.t && v.x !== undefined && f % (good ? 3 : 9) === 0) {
          let low = -1, go = 0, fire = false; a.t.data.forEach((t, i) => { if (t && t < 5 && a.y.data[i] < 20 && (low < 0 || a.y.data[i] > a.y.data[low])) { low = i; } });
          ["o", "p", " "].forEach((q) => m.keyUp(q));
          if (low >= 0) { go = a.c.data[low] - v.x; fire = Math.abs(go) < 2 && a.t.data[low] < 3; if (good && a.t.data[low] < 3 && a.y.data[low] > 15 && Math.abs(go) < 3) { go = v.x > 27 ? -1 : v.x < 3 ? 1 : go > 0 ? -1 : 1; } }
          if (v.boss && o.boss && (low < 0 || a.y.data[low] < 12)) { go = v.bx + 1 - v.x; fire = Math.abs(go) < 4; }
          if (go) { m.keyDown(go < 0 ? "o" : "p"); } if (fire) { m.keyDown(" "); }
        }
        m.frame(); n.wave = Math.max(n.wave, v.wave || 0); if (f < 100 || m.lastLine !== 700 || m.state !== "running") { continue; }
        const here = {}, big = (r, c) => { r = Math.floor(r) * 32 + c; [r, r + 1, r + 32, r + 33].forEach((q) => { here[q] = 1; }); }, ink = (q) => m.pix.subarray(q * 8, q * 8 + 8).some((b) => b);
        a.t.data.forEach((t, i) => { if (t) { big(a.y.data[i], a.c.data[i]); kinds[t] = 1; } }); big(20, v.x);
        if (v.l) { for (let q = v.lx - v.w + 1; q <= v.lx + v.w; q++) { if (q >= 0 && q < 32) { here[v.l * 32 + q] = 1; } } }
        if (v.boss) { for (let q = 0; q < 4; q++) { [96, 128].forEach((r) => { here[r + v.bx + q] = 1; n.gap += !ink(r + v.bx + q); }); } }
        for (let q = 64; q < 704; q++) { if (!here[q] && ink(q)) { n.trail++; } }
        const rows = m.text().split("\n"), label = rows[1].slice(14, 22).trim(), third = v.wave % 3 === 0 && o.boss;   // after the boss, BOSS 0 stays until the wave ends
        n.wrong += label !== (third ? "BOSS " + v.hp : "WAVE " + v.wave) || !rows[0].startsWith("SCORE " + v.score + " ") || !rows[0].includes("LIVES " + v.lives) || v.lives > 5;
      }
      if (m.error) { n.errors++; console.log(m.error); }
    }
    n.kinds = Object.keys(kinds).length; return n;
  };
  const clean = (n) => !(n.errors + n.trail + n.open + n.wrong + n.gap + n.slow);
  let n = play(last(0), { seeds: 10, seconds: 200 }); ok("Section 9 lesson 1: waves", clean(n) && n.wave > 4 && n.kinds === 4, n);
  n = play(last(1).replace("235 LET wave=0", "235 LET wave=2"), { seeds: 6, seconds: 30 }); ok("Section 9 lesson 2: the boss flies from edge to edge", clean(n) && n.boss === 6 && n.wave === 3, n);
  n = play(last(2), { seeds: 10, seconds: 300, boss: true }); ok("Section 9 lesson 3: the boss can be beaten", clean(n) && n.boss > 8 && n.beaten > 5 && n.wave > 5, n);
  for (const [name, src] of [["lesson 4", last(3)], ["title", tasks(5)[1].solution.join("\n")], ["project", last(5)], ["notes: aliens move sideways", notes[5].practice[2].solution.join("\n")]]) {
    n = play(src, { seeds: 8, seconds: 200, boss: true, end: true }); ok("Section 9 " + name + ": the whole game", clean(n) && n.ended > 3 && n.again === n.ended && n.best === n.ended && n.beaten > 3 && (!name.startsWith("notes") || n.sideways > 50), n);
  }
  n = play(notes[2].practice[2].solution.join("\n"), { seeds: 4, seconds: 200, boss: true }); ok("notes: an angry boss", clean(n) && n.beaten > 0, n);
  ok("Section 9 lesson 5: the repaired game is the game of lesson 4", last(4) === last(3));
  const text = (rows, k) => run(rows.join("\n"), k || 900);
  const win = new Machine({ seed: 2 }); win.load(notes[0].practice[2].solution.join("\n").replace("235 LET wave=0", "235 LET wave=3")); win.start(); for (let f = 0; f < 200; f++) { win.frame(); } ok("notes: YOU WIN", win.state === "done" && win.text().includes("YOU WIN"), win.text());
  for (const c of notes) {
    for (const t of c.practice) { ok("notes: " + t.title + " has no error", !text(t.solution).error, text(t.solution).error); ok("notes: " + t.title + " changes something", t.starter.join() !== t.solution.join()); }
    for (const q of c.mistakes) { ok("notes: the right way runs", !text(q.right.split("\n")).error, q.right); const w = text(q.wrong.split("\n")); ok("notes: the wrong way is wrong as it says", /gives an error/.test(q.why) === !!w.error, q.wrong); }
  }
}
module.exports = { run, ok, Machine, SPEED, done() { console.log(good + " passed, " + bad + " failed"); process.exitCode = bad ? 1 : 0; } };
const game = path.join(__dirname, "test_basic_game.js");
if (require.main === module) { if (fs.existsSync(game)) { require(game); } module.exports.done(); }
