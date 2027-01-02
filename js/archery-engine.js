/* Archery Quiz, the rules. No page code here: a game on one screen (js/snakes-game.js) and the server (worker/board-room.js) both use it.
   The questions are dealt by js/penalty-engine.js, which must be loaded first, so both games follow the same question rules.
   1. SETTINGS: change the difficulty here   2. The wind and the power meter   3. Where an arrow lands   4. The game */
(function (g) {
  "use strict";
  const Deal = g.PenaltyEngine;

  /* ---------- 1. SETTINGS: everything that makes the game easier or harder ---------- */
  // Distances are in metres, times in seconds. x and y are measured from the middle of the target: x to the right, y up.
  // After a change, run: node scripts/test_archery.js   It shows how a first-time and a practised player would score.
  const SETTINGS = {
    questions: [5, 10, 15, 20, 25, 30, 40, 50, 75, 100],   // the choices for "Questions for each player" on the page. Each right answer earns one arrow
    usual: 10,                     // used when no choice is given
    timeLimit: 25,                 // to aim and shoot
    rings: [                       // from the middle outwards. Each one is smaller and worth more than the one around it
      { points: 40, radius: 0.08, name: "Bullseye" },
      { points: 20, radius: 0.2, name: "2nd inner ring" },
      { points: 10, radius: 0.4, name: "1st inner ring" },
      { points: 5, radius: 0.6, name: "Outer ring" }
    ],
    centre: { points: 100, radius: 0.02, name: "Dead centre" },   // the plus in the middle of the bullseye. It is drawn exactly this big
    meter: { seconds: 2.4 },       // seconds for the power to go from 0 to 100 and back
    power: { ideal: 60, good: 3, slowest: 160, fastest: 226.7 },   // ideal: the arrow flies exactly as high as the aim. good: half the width of the green part of the meter. Arrow speeds at power 0 and 100
    wind: { strongest: 10, push: 0.05, lift: 0.02, calm: 4 },  // push and lift: how far one point of wind moves an arrow with the ideal power, sideways and up or down. calm: about one shot in this many has no wind
    sweep: { wide: 0.66, high: 0.24, seconds: 4.4 }   // the crosshair moves by itself, and a tap stops it. wide and high: how far it goes from the middle. seconds: from left to right and back. Fewer seconds is harder
  };
  const S = SETTINGS, FAR = 150, G = 9.81, GROUND = -1.3, EDGE = S.rings[S.rings.length - 1].radius;   // FAR: distance to the target. GROUND: the grass, below the middle of the target
  const START = { x: -1, y: 0.15 }, REACH = { left: -1.15, right: 1.15, low: -0.9, high: 1.05 };   // START: where the arrow leaves the bow. REACH: how far the crosshair can move
  const BANK = { z: 184, top: 0.9 };   // the grass bank behind the target, which stops most of the arrows that miss
  const LEAD = 5000;   // time for the "Correct!" message, the wind and a slow connection before a shot on separate devices counts as too late

  const inBrowser = (n) => { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; };
  const part = (random) => random(10001) / 10000, clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  /* ---------- 2. The wind and the power meter ---------- */
  // The wind is { speed, dir }. speed: 0 (calm) to 10. dir: where it blows to, in degrees, in steps of 45: 0 is away from the archer (from behind),
  // 90 to the right, 180 towards the archer (head-on), 270 to the left. It is never calm twice running, and never as strong as for the shot before.
  function newWind(random, last) {
    if (last && last.speed && !random(S.wind.calm)) return { speed: 0, dir: 0 };
    let n; do n = 1 + random(S.wind.strongest); while (last && n === last.speed);
    return { speed: n, dir: 45 * random(8) };
  }
  // The two parts of a wind: x to the right, and on from behind (below 0: head-on).
  const parts = (w) => ({ x: w.speed * Math.round(Math.sin(w.dir * Math.PI / 180) * 1e6) / 1e6, on: w.speed * Math.round(Math.cos(w.dir * Math.PI / 180) * 1e6) / 1e6 });
  const newShot = (random, now, last) => ({ wind: newWind(random, last), until: now + LEAD + S.timeLimit * 1000 });
  const powerAt = (t) => 50 - 50 * Math.cos(2 * Math.PI * t / S.meter.seconds);   // t: seconds since the aim was locked
  // Where the crosshair is, t seconds after aiming began. Side to side with a bob up and down, never quite the same twice. start: a random number, so each shot is different.
  function sweepAt(t, start) {
    const w = (part, k) => Math.sin(2 * Math.PI * t / (S.sweep.seconds * part) + start * k);
    return { x: S.sweep.wide * (0.88 * w(1, 1) + 0.12 * w(0.37, 2)), y: S.sweep.high * (0.7 * w(0.47, 3) + 0.3 * w(0.29, 5)) };
  }

  /* ---------- 3. Where an arrow lands ---------- */
  // Air slows the arrow, gravity pulls it down and the wind carries it sideways. A wind from behind lifts it, and a head-on wind makes it drop. DRAG: how quickly the air slows it. gone(t): how far it gets in t seconds, for a start speed of 1.
  const DRAG = 0.3, gone = (t) => (1 - Math.exp(-DRAG * t)) / DRAG, late = (t) => t - gone(t);   // late: how far behind it is because of the air. Gravity and wind both depend on it
  const seconds = (power) => -Math.log(1 - FAR * DRAG / (S.power.slowest + (S.power.fastest - S.power.slowest) * power / 100)) / DRAG, IDEAL = seconds(S.power.ideal);
  // The arrow's place when u of its time has passed (u = 1: it is level with the target). The bow is pointed so that the ideal power, with no wind, hits the aim.
  // A slower arrow is in the air for longer, so it falls further and the wind moves it more.
  function flightAt(s, u) {
    const t = s.seconds * u, f = gone(t) / gone(s.seconds), up = s.aim.y - START.y + G / DRAG * late(IDEAL), n = s.nudge || { x: 0, y: 0 }, w = parts(s.wind), drift = late(t) / late(IDEAL);
    return { x: START.x + (s.aim.x - START.x) * f + w.x * S.wind.push * drift + n.x * u, y: START.y + up * f - G / DRAG * late(t) + w.on * S.wind.lift * drift + n.y * u, z: FAR * f };
  }
  // aim: { x, y }, power: 0 to 100, wind: { speed, dir }. Gives { points, ring, land: where it crosses the target, stop: how far it flies, why, ... }.
  // The drawing in js/archery-game.js uses flightAt() too, so what is shown is what happened.
  function judge(aim, power, wind) {
    const s = { aim: { x: aim.x, y: aim.y }, power: power, wind: wind, seconds: seconds(power), points: 0, ring: -1, why: "", stop: 1 };
    let land = flightAt(s, 1), far = Math.hypot(land.x, land.y);
    s.ring = S.rings.findIndex((r) => far <= r.radius);
    if (s.ring >= 0) s.points = far <= S.centre.radius ? S.centre.points : S.rings[s.ring].points;
    else {
      // A near miss is drawn clearly outside, so it never looks like a hit.
      if (far < EDGE + 0.07) { const k = (EDGE + 0.07) / far - 1; s.nudge = { x: land.x * k, y: land.y * k }; land = flightAt(s, 1); }
      let u = 0.3; for (; u < 2.2; u += 0.002) { const p = flightAt(s, u); if (p.y <= GROUND || p.z >= BANK.z && p.y <= BANK.top) break; }   // the grass, the bank, or away over the top
      s.stop = u;
      const wide = Math.abs(land.x) > Math.abs(land.y), blown = Math.abs(aim.x) <= EDGE && Math.sign(land.x) === Math.sign(parts(wind).x);
      s.why = wide ? (blown ? "wind" : "wide") : land.y < 0 ? (power < S.power.ideal - S.power.good ? "weak" : "low") : power > S.power.ideal + S.power.good ? "strong" : "high";
    }
    s.land = { x: land.x, y: land.y };
    return s;
  }

  /* ---------- 4. The game ---------- */
  // game = { players: [{ name, char, col, right, wrong, points, shots, best, marks }], turn, phase: "roll" | "question" | "shot" | "end", ... }
  // "roll" means the next question can be shown. It has the same name as in the other games, so they all use the same messages.
  // marks has one number for each question so far: the points of the shot, or -1 for a wrong answer (no shot).
  function newGame(players, count, random, now, old, limit, each) {
    each = S.questions.includes(each) ? each : (old && old.each) || S.usual;
    const game = Deal.newGame(players, count, random, now, old, limit, each);
    game.each = each;   // the shared dealer knows only Penalty Shootout's choices
    if (count - game.seen.length < players.length * each) game.seen = [];
    game.players = game.players.map((p) => ({ name: p.name, char: p.char, col: p.col, right: 0, wrong: 0, points: 0, shots: 0, best: 0, marks: [] }));
    game.wind = null; return game;
  }
  // The end, when everyone has had all their questions. winner is -1 for a tie.
  function finish(game, now) {
    const P = game.players; if (!P.every((p) => p.marks.length >= game.each)) return;
    const best = Math.max(...P.map((p) => p.points)), top = P.filter((p) => p.points === best);
    game.phase = "end"; game.ended = now; game.winner = top.length === 1 ? P.indexOf(top[0]) : -1;
  }
  function pass(game, now) { game.ask = game.shot = null; game.turn = (game.turn + 1) % game.players.length; game.phase = "roll"; finish(game, now); }
  // An arrow that always misses, for a wrong answer: it drops short, flies wide or goes over. It is made here so that every screen shows the same one.
  function wild(random) {
    const side = random(2) ? 1 : -1, kind = random(3), some = part(random), across = (speed) => ({ speed: speed, dir: side > 0 ? 90 : 270 });
    return Object.assign(kind === 0 ? judge({ x: side * 0.3 * some, y: -0.3 }, 10 + 14 * some, across(1)) : kind === 1 ? judge({ x: side * (0.95 + 0.2 * some), y: 0.1 }, S.power.ideal, across(3)) : judge({ x: side * 0.5 * some, y: 1.05 }, 72 + 8 * some, across(1)), { why: ["weak", "wide", "high"][kind] });
  }
  function answer(game, questions, choice, random, now) {
    random = random || inBrowser; now = now || Date.now();
    if (game.phase !== "question" || !Number.isInteger(choice) || choice < -1 || choice > 3) return null;
    const a = game.ask, p = game.players[game.turn], right = choice === a.correct, out = { who: game.turn, choice: choice, correct: a.correct, right: right, explain: questions[a.i].explain || "" };
    if (right) { p.right += 1; game.ask = null; game.phase = "shot"; game.shot = newShot(random, now, game.wind); game.wind = game.shot.wind; }
    else { p.wrong += 1; p.marks.push(-1); out.wild = wild(random); pass(game, now); }
    return out;
  }
  // What the screens may know before the shot is taken.
  const ready = (game) => { const s = game.shot; return s ? { wind: s.wind, until: s.until } : null; };
  // Takes the shot. aim: { x, y }. drawn: seconds from locking the aim to letting go. Anything else means that time ran out, and the arrow drops short.
  function shoot(game, aim, drawn, now) {
    if (game.phase !== "shot") return null;
    const p = game.players[game.turn], fine = !!aim && Number.isFinite(aim.x) && Number.isFinite(aim.y) && Number.isFinite(drawn) && drawn >= 0;
    const s = fine ? judge({ x: clamp(aim.x, REACH.left, REACH.right), y: clamp(aim.y, REACH.low, REACH.high) }, powerAt(drawn), game.shot.wind) : Object.assign(judge({ x: 0, y: -0.3 }, 8, game.shot.wind), { why: "late" });
    p.shots += 1; p.points += s.points; p.best = Math.max(p.best, s.points); p.marks.push(s.points);
    const out = Object.assign({ kind: "shot", who: game.turn, total: p.points, late: !fine }, s); pass(game, now);
    return out;
  }
  // A player goes home in the middle of a game. If it was their turn, the next player has a question.
  function remove(game, i) {
    game.players.splice(i, 1);
    if (game.turn === i) { game.turn = i % game.players.length; game.phase = "roll"; game.ask = game.shot = null; } else if (game.turn > i) game.turn -= 1;
    finish(game, Date.now());
  }
  // The leaderboard: [{ i: the player's number, place }, ...]. Equal points share a place.
  function ranked(players) {
    return players.map((p, i) => ({ i: i, place: 1 + players.filter((q) => q.points > p.points).length })).sort((a, b) => a.place - b.place || a.i - b.i);
  }

  g.ArcheryEngine = { SETTINGS: SETTINGS, FAR: FAR, GROUND: GROUND, EDGE: EDGE, REACH: REACH, BANK: BANK, START: START, sweepAt: sweepAt, newWind: newWind, parts: parts, powerAt: powerAt, flightAt: flightAt, judge: judge, wild: wild, newGame: newGame, roll: Deal.roll, asked: Deal.asked, answer: answer, ready: ready, shoot: shoot, remove: remove, ranked: ranked };
})(globalThis);
