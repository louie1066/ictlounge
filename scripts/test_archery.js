// Tests the rules of Archery Quiz (js/archery-engine.js) and shows how hard it is. Run: node scripts/test_archery.js
"use strict";
require("../js/penalty-engine.js"); require("../js/archery-engine.js");
const E = globalThis.ArcheryEngine, S = E.SETTINGS, I = S.power.ideal;
let bad = 0; const ok = (yes, what) => { if (!yes) { bad++; console.log("FAIL: " + what); } };
const rnd = (n) => Math.floor(Math.random() * n), far = (s) => Math.hypot(s.land.x, s.land.y);

// 1. The target
ok(S.rings.map((r) => r.points).join() === "40,20,10,5", "four zones: 40, 20, 10 and 5 points");
const areas = S.rings.map((r, i) => r.radius ** 2 - (i ? S.rings[i - 1].radius ** 2 : 0)), widths = S.rings.map((r, i) => r.radius - (i ? S.rings[i - 1].radius : 0));
ok(areas.every((a, i) => !i || a > areas[i - 1]), "each zone is smaller than the one around it");
const W = (speed, dir = 90) => ({ speed: speed, dir: dir }), calm = W(0, 0);
const at = (x, y) => E.judge({ x: x, y: y }, I, calm);
[[0, 100], [0.019, 100], [0.021, 40], [0.07, 40], [0.09, 20], [0.19, 20], [0.21, 10], [0.39, 10], [0.41, 5], [0.59, 5], [0.61, 0], [1, 0]].forEach(([d, p]) => [0, 1, 2, 3, 4, 5, 6, 7].forEach((k) => {
  const a = k * Math.PI / 4, y = d * Math.sin(a), s = at(d * Math.cos(a), y); ok(s.points === p, `${d} m from the middle scores ${p}, not ${s.points}`);
}));

// 2. Aim, power and wind work together
ok(Math.abs(at(0.3, -0.2).land.x - 0.3) < 1e-9 && Math.abs(at(0.3, -0.2).land.y + 0.2) < 1e-9, "ideal power and no wind hits the aim");
ok(E.judge({ x: 0, y: 0 }, I - 15, calm).land.y < -0.2 && E.judge({ x: 0, y: 0 }, I + 15, calm).land.y > 0.2, "too little power lands low, too much lands high");
for (let w = 1; w <= 10; w++) for (let dir = 0; dir < 360; dir += 45) {
  const p = E.parts(W(w, dir)), s = E.judge({ x: 0, y: 0 }, I, W(w, dir));
  ok(Math.abs(s.land.x - p.x * S.wind.push) < 1e-9 && Math.abs(s.land.y - p.on * S.wind.lift) < 1e-9, "wind " + w + " at " + dir + " moves the arrow sideways and up or down");
  ok(E.judge({ x: -p.x * S.wind.push, y: -p.on * S.wind.lift }, I, W(w, dir)).points === 100, "a player can allow for the wind and hit dead centre");
}
ok(E.judge({ x: 0, y: 0 }, I, W(10, 0)).land.y > 0.1 && E.judge({ x: 0, y: 0 }, I, W(10, 180)).land.y < -0.1, "a wind from behind lifts, a head-on wind drops");
ok(E.judge({ x: 0, y: 0 }, I - 20, W(8)).land.x > E.judge({ x: 0, y: 0 }, I, W(8)).land.x, "the wind moves a slow arrow more");
ok(E.judge({ x: 0, y: 0 }, 100, calm).points === 0 && E.judge({ x: 0, y: 0 }, 5, calm).points === 0 && at(1.1, 0).points === 0, "a badly judged shot misses");
for (let i = 0; i < 20000; i++) {
  const s = E.judge({ x: Math.random() * 2.3 - 1.15, y: Math.random() * 1.95 - 0.9 }, Math.random() * 100, E.newWind(rnd, null)), p = E.flightAt(s, 1);
  ok(Math.abs(p.x - s.land.x) < 1e-9 && Math.abs(p.y - s.land.y) < 1e-9, "the drawn flight ends where it scores");
  ok(s.points ? far(s) <= E.EDGE && s.stop === 1 && !s.why : far(s) > E.EDGE + 0.06 && !!s.why, "points only on the target, and a miss is clearly outside");
}
let last = null; const winds = Array.from({ length: 20000 }, () => { const w = E.newWind(rnd, last); ok(w.speed >= 0 && w.speed <= 10 && (!last || w.speed !== last.speed), "a different wind each time"); last = w; return w; });
const blowing = winds.filter((w) => w.speed), share = 1 - blowing.length / winds.length;
ok(share > 0.12 && share < 0.25, "some shots have no wind: " + share); ok(new Set(blowing.map((w) => w.dir)).size === 8 && new Set(blowing.map((w) => w.speed)).size === 10, "every direction and every strength");
const whys = new Set(); for (let i = 0; i < 5000; i++) { const s = E.wild(rnd); whys.add(s.why); ok(s.points === 0 && far(s) > 0.66, "a wrong answer always misses the target"); } ok(whys.size === 3, "three kinds of wild arrow");

// 3. Whole games
const names = ["A", "B", "C", "D"].map((n, i) => ({ name: n, char: i })), bank = (n) => Array.from({ length: n }, (_, i) => ({ q: "Q" + i, options: ["a", "b", "c", "d"], correct: i % 4, explain: "" }));
function game(count, each, right, take, spare = 0, leave = -1) {
  const n = count * each + spare, qs = bank(n), G = E.newGame(names.slice(0, count), n, rnd, 1000, null, 20, each), used = [], turns = [], whole = leave < 0;
  while (G.phase !== "end") {
    if (used.length === leave) { E.remove(G, rnd(G.players.length)); leave = -1; continue; }
    const who = G.turn; turns.push(who); ok(E.roll(G, qs, rnd, 1000), "a question"); used.push(G.ask.i);
    ok(!("correct" in E.asked(G, qs)) && !E.shoot(G, { x: 0, y: 0 }, 1), "no answer sent, and no shot before it");
    const c = G.ask.correct, r = right(who), e = E.answer(G, qs, r ? c : (c + 1) % 4, rnd, 1000), before = G.players[who] && G.players[who].points;
    if (r) { ok(G.phase === "shot" && E.ready(G).wind.speed >= 0 && !e.wild, "a right answer earns a shot"); const s = take ? take(G, who) : E.shoot(G, { x: rnd(200) / 100 - 1, y: rnd(150) / 100 - 0.8 }, rnd(3000) / 1000, 1000); ok(s.kind === "shot" && s.who === who && s.total === before + s.points, "shot and new total"); }
    else ok(e.wild && e.wild.points === 0 && G.phase !== "shot", "a wrong answer: no shot, and a miss to show");
  }
  ok(new Set(used).size === used.length, "no question twice");
  if (whole) ok(turns.every((t, i) => !i || t === (turns[i - 1] + 1) % count), "turns go round");
  G.players.forEach((p) => ok(p.marks.length === each && p.right + p.wrong === each && p.shots === p.right && p.points === p.marks.reduce((t, m) => t + Math.max(0, m), 0) && p.best === Math.max(0, ...p.marks), "the numbers add up"));
  return G;
}
for (const each of S.questions) for (let n = 1; n <= 4; n++) for (let i = 0; i < 40; i++) { game(n, each, () => rnd(2), null, rnd(9)); if (n > 2) game(n, each, () => rnd(2), null, 0, rnd(n * each)); }
const time = (p) => Math.acos(1 - p / 50) / (2 * Math.PI) * S.meter.seconds, bull = (G) => E.shoot(G, { x: -E.parts(G.shot.wind).x * S.wind.push, y: -E.parts(G.shot.wind).on * S.wind.lift }, time(I), 0);
let G = game(4, 5, () => true, (G, who) => (who === 2 ? bull(G) : E.shoot(G, { x: 1.1, y: 1 }, 0, 0))); ok(G.winner === 2 && G.players[2].points === 500 && G.players[2].best === 100, "the highest total wins");
G = game(3, 5, () => true, bull); ok(G.winner === -1 && E.ranked(G.players).every((r) => r.place === 1), "equal top scores: a tie");
ok(E.ranked([{ points: 10 }, { points: 30 }, { points: 30 }, { points: 0 }]).map((r) => r.i + ":" + r.place).join() === "1:1,2:1,0:3,3:4", "equal points share a place");
G = E.newGame(names.slice(0, 1), 5, rnd, 0, null, 0, 5); E.roll(G, bank(5), rnd, 0); E.answer(G, bank(5), G.ask.correct, rnd, 0); const late = E.shoot(G, null, null, 0); ok(late.late && late.points === 0, "time runs out: the arrow drops short");

// 4. How hard it is. These are made-up players, not real ones: they guess the wind, aim a little off and let go a little early or late.
const bell = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random());
// They wait for the crosshair to pass near the place they want (patience, in seconds), and tap a little early or late (reflex, in seconds).
function tap(x, y, reflex, patience) { const a = Math.random() * 99; let t = 0.5, best = 9, when = t; for (; t < patience; t += 0.03) { const s = E.sweepAt(t, a), d = Math.hypot(s.x - x, s.y - y); if (d < best - 0.02) { best = d; when = t; } } return E.sweepAt(Math.max(0, when + bell() * reflex), a); }
for (let i = 0; i < 5000; i++) { const t = Math.random() * 25, a = Math.random() * 99, s = E.sweepAt(t, a), n = E.sweepAt(t + 0.3, a); ok(Math.abs(s.x) <= S.sweep.wide && Math.abs(s.y) <= S.sweep.high && (s.x !== n.x || s.y !== n.y), "the crosshair keeps moving over the target"); }
ok(S.sweep.wide * 0.88 > S.wind.strongest * S.wind.push && S.sweep.high * 0.9 > S.wind.strongest * S.wind.lift, "the crosshair reaches far enough to allow for the strongest wind");
function player(guess, hand, timing, reflex, patience) {   // guess: how much of the wind they allow for, on average
  const n = { 100: 0, 40: 0, 20: 0, 10: 0, 5: 0, 0: 0 }, N = 20000; let sum = 0;
  for (let i = 0; i < N; i++) { const w = E.newWind(rnd, null), p = E.parts(w), k = guess + bell() * (1 - guess) * 0.5, s = E.judge(tap(-p.x * S.wind.push * k + bell() * hand, -p.on * S.wind.lift * k + bell() * hand, reflex, patience), E.powerAt(Math.max(0, time(I) + bell() * timing)), w); n[s.points]++; sum += s.points; }
  return { mean: sum / N, text: "average " + (sum / N).toFixed(1) + " points. " + [100, 40, 20, 10, 5, 0].map((k) => k + ": " + Math.round(100 * n[k] / N) + "%").join(", ") };
}
const first = player(0.35, 0.06, 0.1, 0.12, 5), good = player(0.9, 0.025, 0.035, 0.05, 12);
console.log("Zone widths: " + widths.map((w) => w.toFixed(2)).join(", ") + " m\nFirst-time player: " + first.text + "\nPractised player:  " + good.text);
ok(first.mean > 5 && first.mean < 13, "a first-time player should average 5 to 13 points"); ok(good.mean > 17 && good.mean < 30, "a practised player should average 17 to 30");
console.log(bad ? bad + " problems" : "All tests passed."); process.exit(bad ? 1 : 0);
