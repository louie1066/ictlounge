/* Plays Star Rescue without a screen (loaded by scripts/test_basic.js). A simple robot player aims, shoots, dodges and catches,
   so every part of the game runs: waves, boss, power-ups, game over, play again and the saved best score. */
"use strict";
const fs = require("fs"), path = require("path");
const { ok, Machine, SPEED } = require("./test_basic.js");
const src = fs.readFileSync(path.join(__dirname, "../content/basic-course/star-rescue.bas"), "utf8");
const many = process.argv.includes("--play"), stats = [], seen = {};
let loops = 0; const turns = {}, waveTime = {};

// skill 0 = a beginner who reacts late, 1 = a good player
function play(seed, skill, limit) {
  const d = {}, m = new Machine({ seed, store: { get: (k) => d[k] || null, set: (k, v) => { d[k] = v; } } });
  const errors = m.load(src);
  if (errors.length) { ok("the game loads", false, errors); return; }
  // counts the commands and the frames in every turn of the game loop (from line 120 back to line 120)
  const top = m.code.find((c) => c.line === 120), was = top.run; let at = -1;
  top.run = (x) => { if (at >= 0) { loops++; turns[x.frames - at] = (turns[x.frames - at] || 0) + 1; } at = x.frames; was(x); };
  const next = m.code.find((c) => c.line === 7010), was2 = next.run; next.run = (x) => { at = -1; was2(x); };
  m.start();
  let wave = 0, waveAt = 0, rnd = seed * 7 + 1; const chance = () => (rnd = rnd * 16807 % 2147483647) / 2147483647;
  const set = (k, on) => { const h = m.keys[k] && !m.keys[k].up; if (on && !h) { m.keyDown(k); } if (!on && h) { m.keyUp(k); } };
  for (let f = 0; f < limit; f++) {
    m.frame(); seen[m.lastLine] = 1;
    if (m.state === "error") { ok("seed " + seed, false, m.error.message); return; }
    if (m.state !== "running") { ok("seed " + seed + " still running", false, m.lastLine); return; }
    const v = m.vars, a = m.arrays;
    if (v.wave > wave) { if (wave && skill) { (waveTime[wave] = waveTime[wave] || []).push((f - waveAt) / 50); } wave = v.wave; waveAt = f; }
    if (m.lastLine === 7710) { stats.push({ skill, seconds: Math.round((f) / 50), score: v.score, wave: v.wave }); ok("best score saved", JSON.parse(d.best).data[0] === v.score); set("o", 0); set("p", 0); return m; }
    if (v.lives === 0) { set(" ", 0); continue; }
    if (!a.t || v.lives === undefined) { set(" ", f % 20 < 10); continue; }
    if (f % (skill ? 3 : 9)) { continue; }
    let go = 0, shoot = false, best = 99;
    for (let i = 0; i < 6; i++) {
      const t = a.t.data[i], y = a.y.data[i], dx = a.c.data[i] - v.x;
      if (t === 3 && 21 - y < best) { best = 21 - y; go = dx; }
      if ((t === 1 || t === 2) && y > 14 && Math.abs(dx) < 3 && skill) { go = dx > 0 || v.x > 28 ? -3 : 3; best = 0; }
      if ((t === 1 || t === 2) && 24 - y < best) { best = 24 - y; go = dx; }
      if ((t === 1 || t === 2) && Math.abs(dx) < 2) { shoot = true; }
    }
    for (let i = 0; i < 6; i++) { if (a.t.data[i] === 3 && Math.abs(a.c.data[i] - v.x) < 2 && skill) { shoot = false; } }
    if (v.hp > 0) { if (best > 4) { go = v.bx + 1 - v.x; } shoot = Math.abs(v.bx + 1 - v.x) < 3; }
    if (chance() < (skill ? 0.05 : 0.3)) { go = Math.round(chance() * 4 - 2); }
    set("o", go < 0); set("p", go > 0); set(" ", shoot);
  }
  stats.push({ skill, seconds: limit / 50, score: m.vars.score, wave: m.vars.wave, unfinished: true });
  return m;
}
const count = many ? 150 : 12;
for (let s = 1; s <= count; s++) { play(s, 0, 50 * 900); play(s + 1000, 1, 50 * 900); }
ok("every turn of the game loop takes 3 frames", turns[3] > loops * 0.99, turns);
console.log("Frames in a turn of the game loop: " + JSON.stringify(turns));
const mid = (k, key) => { const l = stats.filter((s) => s.skill === k).map((s) => s[key]).sort((a, b) => a - b); return l[l.length >> 1]; };
ok("the good player reaches the boss", mid(1, "wave") >= 3, mid(1, "wave"));
const long = src.split("\n").filter((l) => l.length > 42 && !/ DATA | IF /.test(l));
ok("no very long lines", long.length === 0, long);
console.log("Seconds in each wave: " + Object.keys(waveTime).map((w) => w + ": " + Math.round(waveTime[w].reduce((a, b) => a + b) / waveTime[w].length)).join(", "));
console.log("Star Rescue: " + stats.length + " games. Beginner robot: " + mid(0, "seconds") + " s, wave " + mid(0, "wave") + ", score " + mid(0, "score") +
  ". Good robot: " + mid(1, "seconds") + " s, wave " + mid(1, "wave") + ", score " + mid(1, "score") + ". Lines: " + src.trim().split("\n").length);
