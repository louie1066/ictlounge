// Tests the rules of Penalty Shootout (js/penalty-engine.js) and shows how hard it is. Run: node scripts/test_penalty.js [shots]
"use strict";
require("../js/penalty-engine.js");
const E = globalThis.PenaltyEngine, S = E.SETTINGS, N = Number(process.argv[2]) || 40000;
let bad = 0; const ok = (yes, what) => { if (!yes) { bad++; console.log("FAIL: " + what); } };
const rnd = (n) => Math.floor(Math.random() * n), good = (S.power.weak + S.power.strong) / 2, dives = Array.from({ length: 4000 }, () => E.newDive(rnd));
const all = (x, y, p) => dives.map((d) => E.judge({ x: x, y: y }, p, d)), share = (list, r) => list.filter((s) => s.result === r).length / list.length;

// 1. Every outcome
ok(all(3.7, 1, good).every((s) => s.result === "missed" && s.why === "wide") && all(-4.5, 1, good).every((s) => s.why === "wide"), "outside the posts is missed");
ok(all(2, 2.5, good).every((s) => s.result === "missed" && s.why === "over"), "above the bar is missed");
ok(all(2, 1.5, 100).every((s) => s.result === "missed" && s.why === "power"), "too much power goes over the bar");
ok(all(2, 0.3, 85).every((s) => s.ball.y > 0.3 && s.result !== "missed"), "a little too much power rises above the aim");
for (const p of [5, good, 85, 100]) ok(all(0.3, 1.2, p).every((s) => s.result !== "goal"), "straight at the keeper is never a goal, power " + p);
ok(all(0, 1.2, good).every((s) => s.result === "saved" && s.why === "straight"), "straight at the keeper is saved");
const save = (x, y, p) => share(all(x, y, p), "saved"), mid = save(1.3, 0.9, good), corner = save(3.3, 2.1, good), low = save(3.3, 0.3, good);
ok(mid > corner + 0.1 && mid > low + 0.1, "corners are harder to save than the centre");
const spots = []; for (let x = -3.4; x <= 3.4; x += 0.2) for (let y = 0.2; y < 2.4; y += 0.2) if (Math.abs(x) > 0.6) spots.push([x, y]);
const mean = (p) => spots.reduce((t, s) => t + save(s[0], s[1], p), 0) / spots.length, weak = mean(15), firm = mean(good);
ok(weak > firm * 1.5, "a slow shot is much easier to save");
ok(E.flight(10) > E.flight(good) && E.flight(good) > E.flight(100), "more power is faster");

// 2. The result agrees with the keeper's dive and the ball's path, and the dive never depends on the aim
for (let i = 0; i < N; i++) {
  const d = dives[i % dives.length], before = JSON.stringify(d), s = E.judge({ x: Math.random() * 9.4 - 4.7, y: 0.15 + Math.random() * 3 }, Math.random() * 100, d), inside = Math.abs(s.ball.x) < E.POST && s.ball.y < E.BAR, n = E.nearest(d, s.ball);
  ok(JSON.stringify(d) === before && s.dive === d, "the dive changed");
  ok(inside === (s.result !== "missed"), "ball outside, but not missed (or the other way round)");
  if (s.result === "saved" && s.why !== "straight") ok(n.far <= (s.weak ? S.keeper.slowReach : S.keeper.reach), "saved without touching the ball");
  if (s.result === "goal" && !s.touch) ok(n.far > S.keeper.reach, "goal through the keeper");
}
ok(Math.abs(dives.filter((d) => d.side > 0).length / dives.length - 0.5) < 0.05, "both sides are equally likely");
const liked = Array.from({ length: 4000 }, () => E.newDive(rnd, 1)).filter((d) => d.side > 0).length / 4000; ok(Math.abs(liked - 0.5 - S.keeper.memory) < 0.05, "a player who always shoots right meets a keeper who often dives right");

// 3. Whole games
const people = [{ name: "A", char: 0 }, { name: "B", char: 1 }], bank = (n) => Array.from({ length: n }, (_, i) => ({ q: "Q" + i, options: ["a", "b", "c", "d"], correct: i % 4, explain: "" }));
function game(count, n, right, take, old, each = 10) {
  const qs = bank(n), G = E.newGame(people.slice(0, count), n, rnd, 1000, old, 20, each), used = [], turns = [];
  while (G.phase !== "end") {
    turns.push(G.turn); ok(E.roll(G, qs, rnd, 1000), "a question"); used.push(G.ask.i);
    ok(!("correct" in E.asked(G, qs)) && !E.shoot(G, 1, 2), "no answer sent, and no shot before it");
    const c = G.ask.correct, who = G.turn, r = right(who); E.answer(G, qs, r ? c : (c + 1) % 4, rnd, 1000);
    if (r) { ok(G.phase === "shot" && !("dive" in E.ready(G)), "a shot is earned and the dive is secret"); if (take) G.shot.dive = E.newDive(rnd); const s = take ? take(G, who) : E.shoot(G, rnd(5000) / 1000, rnd(5000) / 1000, 1000); ok(s.kind === "shot" && s.who === who, "shot"); }
  }
  ok(new Set(used).size === used.length && used.length === count * each, "each player gets " + each + " questions, none twice");
  ok(turns.every((t, i) => !i || count < 2 || t !== turns[i - 1]), "turns alternate");
  G.players.forEach((p) => ok(p.marks.length === each && p.right + p.wrong === each && p.shots === p.right && p.goals === p.marks.filter((m) => m === "goal").length, "the numbers add up"));
  return G;
}
for (let i = 0; i < 300; i++) { game(1, 10, () => rnd(2)); game(2, 20 + rnd(30), () => rnd(2)); }
for (const each of S.questions) for (let i = 0; i < 50; i++) { game(1, each, () => rnd(2), null, null, each); game(2, each * 2, () => rnd(2), null, null, each); }
let G = game(2, 20, () => false); ok(G.winner === -1 && G.players.every((p) => p.shots === 0), "no right answers: no shots and a draw");
const put = (G, x, y) => { G.shot.start = [Math.asin(x / S.crosshair.width) / (2 * Math.PI), Math.asin((y - (S.crosshair.low + S.crosshair.high) / 2) / ((S.crosshair.high - S.crosshair.low) / 2)) / (2 * Math.PI)]; G.shot.dive = Object.assign(E.newDive(rnd), { side: 1, hands: { x: 2, y: 0.4 }, feet: { x: -0.4, y: 0.2 } }); return E.shoot(G, 0, S.meter.seconds * 0.27, 1000); };
G = game(2, 20, () => true, (G, who) => put(G, who ? -3 : 4.5, 1.2)); ok(G.winner === 1 && G.players[1].goals === 10 && G.players[0].goals === 0, "most goals wins");
G = game(2, 20, () => true, (G) => put(G, -3, 1.2)); ok(G.winner === -1 && G.players[0].goals === 10, "equal goals is a draw");
const first = game(1, 40, () => true), second = game(1, 40, () => true, null, first); ok(second.seen.slice(0, 20).length === new Set(second.seen.slice(0, 20)).size, "Play again uses new questions first");
for (const n of [20, 27, 40]) { let old = null; for (let i = 0; i < 6; i++) old = game(2, n, () => rnd(2), null, old); }   // rematches, also with no questions to spare
G = E.newGame(people.slice(0, 1), 10, rnd, 0, null, 0); E.roll(G, bank(10), rnd, 0); E.answer(G, bank(10), G.ask.correct, rnd, 0);
const aim = E.aimAt(G.shot.start, S.timeLimit), late = E.shoot(G, NaN, 99, 0); ok(late.late && late.aim.x === aim.x && late.power === E.powerAt(S.timeLimit), "when time runs out, the shot uses the crosshair and the power at that moment");

// Time runs out: the shot always hits the woodwork and never scores, wherever the crosshair was.
{ const seen = new Set(); let fine = true;
  for (let i = 0; i < 2000; i++) {
    const g = E.newGame([{ name: "A" }], 40, undefined, 0, null, 0, 5); g.phase = "shot";
    g.shot = { start: [Math.random(), Math.random()], dive: E.newDive((n) => Math.floor(Math.random() * n), 0) };
    const s = E.shoot(g, i % 2 ? NaN : Math.random() * 4, NaN, 0); seen.add(s.why);
    if (!(s.late && s.result === "missed" && g.players[0].goals === 0 && (s.why === "post" ? Math.abs(s.ball.x) === E.POST : s.ball.y === E.BAR))) fine = false;
  }
  ok(fine && seen.size === 2, "a late shot always hits a post or the bar");
}

// 4. How hard it is. These are made-up players, not real ones: they wait for a good spot, then press a little early or late.
const bell = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random());
function player(off, careful) {
  const n = { goal: 0, saved: 0, missed: 0 }, why = {};
  for (let i = 0; i < N; i++) {
    const G = { phase: "shot", turn: 0, players: [{ marks: [], goals: 0, shots: 0 }], shot: { start: [Math.random(), Math.random()], dive: E.newDive(rnd) } };
    // Looks for the best moment: near a post but inside it, not high. A first-time player takes any spot that looks good enough.
    let best = -9, ta = 1; const enough = careful ? 0.9 : 0.55;
    for (let t = 0.5; t < 3; t += 0.02) { const a = E.aimAt(G.shot.start, t), x = Math.abs(a.x), v = 1 - Math.abs(x - 2.7) / 1.6 - Math.max(0, a.y - 1.7) * 0.9; if (v > best) { best = v; ta = t; } if (best > enough && t > ta + 0.05) break; }
    const mid = S.meter.seconds * Math.acos(1 - 2 * good / 100) / (2 * Math.PI); let tp = 9;
    for (let c = 0; c < 6; c++) for (const m of [c * S.meter.seconds + mid, (c + 1) * S.meter.seconds - mid]) if (m > ta + 0.45 && m < tp) tp = m;
    const s = E.shoot(G, Math.max(0, ta + bell() * off), Math.min(S.timeLimit, tp + bell() * off), 0); n[s.result]++; why[s.why || "clean"] = (why[s.why || "clean"] || 0) + 1;
  }
  return { rate: n.goal / N, text: Object.entries(Object.assign({}, n, why)).map(([k, v]) => k + " " + Math.round(100 * v / N) + "%").join(", ") };
}
const beginner = player(0.14, false), expert = player(0.045, true);
console.log("First-time player: " + beginner.text + "\nPractised player:  " + expert.text + "\nSaved: near the middle " + Math.round(mid * 100) + "%, top corner " + Math.round(corner * 100) + "%, bottom corner " + Math.round(low * 100) + "%. Whole goal: good power " + Math.round(firm * 100) + "%, slow " + Math.round(weak * 100) + "%");
ok(beginner.rate >= 0.22 && beginner.rate <= 0.34, "a first-time player should score about 25 to 30%"); ok(expert.rate >= 0.52 && expert.rate <= 0.65, "a practised player should score about 58%");
console.log(bad ? bad + " problems" : "All tests passed."); process.exit(bad ? 1 : 0);
