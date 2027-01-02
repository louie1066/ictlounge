/* Penalty Shootout, the rules. No page code here: a game on one screen (js/snakes-game.js) and the server (worker/board-room.js) both use it.
   1. SETTINGS: change the difficulty here   2. The crosshair, the power meter and the keeper   3. What happens to a shot   4. The game */
(function (g) {
  "use strict";

  /* ---------- 1. SETTINGS: everything that makes the game easier or harder ---------- */
  // Distances are in metres, times in seconds. The goal is 7.32 m wide and 2.44 m high, like a real one. x is 0 in the middle.
  // After a change, run: node scripts/test_penalty.js   It shows how often a first-time and a practised player would score.
  const SETTINGS = {
    questions: [5, 10, 15, 20],    // the choices for "Questions for each player" on the page. Each right answer earns one penalty
    usual: 10,                     // used when no choice is given
    whistle: [1, 2],               // the wait before the whistle: a random time between these two
    timeLimit: 10,                 // from the whistle to the shot
    crosshair: {                   // a smaller number of seconds is a faster crosshair
      across: 2.1, up: 1.55,        // seconds to go from side to side and back, and from bottom to top and back
      width: 4.7,                  // how far it goes to each side. The posts are at 3.66
      low: 0.15, high: 3.1         // lowest and highest point. The bar is at 2.44
    },
    meter: { seconds: 1.15 },       // seconds for the power to go from 0 to 100 and back
    power: {
      weak: 40, strong: 76,        // good power is between these two
      rise: 2.4,                   // how far above the aim a shot at power 100 goes. It starts from 0 at "strong"
      slowest: 1.35, slow: 0.95, good: 0.62, fastest: 0.46   // flight times at power 0, "weak", "strong" and 100
    },
    keeper: {
      body: 0.75, head: 2.1,       // a crosshair this close to the middle, and no higher than this, is straight at the keeper
      dive: [2, 3.3],              // how far to the side his hands get: a random distance between these two
      height: [0.4, 1.9],          // how high his hands get: a random height between these two
      reach: 1.2,                  // he can touch a ball this close to his arms and body
      slowReach: 2.2,              // the same for a shot with too little power, because he has more time
      memory: 0.25                 // he remembers this player's earlier shots, and dives more often to the side they like. 0: always a random side, 0.5: always their side
    },
    save: { centre: 1, corner: 0.9, slow: 1 }   // the chance that he keeps out a ball he can touch: near the middle, in a corner, and a slow one
  };
  const S = SETTINGS, POST = 3.66, BAR = 2.44, BALL = 0.16, LENGTH = 2.75;   // LENGTH: the keeper from his feet to his hands at full stretch
  const LEAD = 4000;   // time for the "Correct!" message and a slow connection before a shot on two devices counts as too late

  const inBrowser = (n) => { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; };
  const part = (random) => random(10001) / 10000, between = (pair, random) => pair[0] + (pair[1] - pair[0]) * part(random), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const mix = (list, random) => { for (let i = list.length - 1; i > 0; i--) { const j = random(i + 1); [list[i], list[j]] = [list[j], list[i]]; } return list; };

  /* ---------- 2. The crosshair, the power meter and the keeper ---------- */
  // Both only depend on the time since the whistle, so they move at the same speed on every device, whatever its frame rate.
  const aimAt = (start, t) => { const c = S.crosshair, w = 2 * Math.PI; return { x: c.width * Math.sin(w * (t / c.across + start[0])), y: (c.low + c.high) / 2 + (c.high - c.low) / 2 * Math.sin(w * (t / c.up + start[1])) }; };
  const powerAt = (t) => 50 - 50 * Math.cos(2 * Math.PI * t / S.meter.seconds);
  // The dive is chosen here, before the whistle and before the player has aimed. Nothing changes it afterwards.
  // habit: -1 when all this player's shots so far went left, 1 when all went right, 0 for no shots or an equal number. The keeper never knows about this shot.
  function newDive(random, habit) {
    const side = part(random) < 0.5 + S.keeper.memory * (habit || 0) ? 1 : -1, hands = { x: side * between(S.keeper.dive, random), y: between(S.keeper.height, random) }, up = hands.y - 0.2;
    return { side: side, hands: hands, feet: { x: hands.x - side * Math.sqrt(LENGTH * LENGTH - up * up), y: 0.2 }, luck: part(random) };
  }
  const newShot = (random, now, p) => { const wait = Math.round(1000 * between(S.whistle, random)); return { start: [part(random), part(random)], wait: wait, until: now + LEAD + wait + S.timeLimit * 1000, dive: newDive(random, p.shots ? (p.side || 0) / p.shots : 0) }; };

  /* ---------- 3. What happens to a shot ---------- */
  // How long the ball is in the air, in seconds.
  function flight(power) {
    const p = S.power, mixed = (a, b, t) => a + (b - a) * t;
    return power < p.weak ? mixed(p.slowest, p.slow, power / p.weak) : power <= p.strong ? mixed(p.slow, p.good, (power - p.weak) / (p.strong - p.weak)) : mixed(p.good, p.fastest, (power - p.strong) / (100 - p.strong));
  }
  // The point of the keeper's body nearest to the ball. along: 0 at his feet, 1 at his hands.
  function nearest(dive, b) {
    const a = dive.feet, h = dive.hands, dx = h.x - a.x, dy = h.y - a.y, along = clamp(((b.x - a.x) * dx + (b.y - a.y) * dy) / (dx * dx + dy * dy), 0, 1);
    return { along: along, far: Math.hypot(b.x - a.x - dx * along, b.y - a.y - dy * along) };
  }
  // aim: where the crosshair was locked, power: 0 to 100. Gives { result: "goal" | "saved" | "missed", why, ball: where it crosses the line, ... }.
  // The drawing in js/penalty-game.js uses the same ball and the same dive, so what is shown is what happened.
  function judge(aim, power, dive) {
    const k = S.keeper, p = S.power, lift = power > p.strong ? p.rise * (power - p.strong) / (100 - p.strong) : 0, weak = power < p.weak;
    const out = { result: "goal", why: "", aim: { x: aim.x, y: aim.y }, power: power, seconds: flight(power), weak: weak, ball: { x: aim.x, y: aim.y + lift }, dive: dive, touch: "" }, b = out.ball;
    const wide = Math.abs(aim.x) > POST, over = b.y > BAR;
    if (wide || over) {   // the whole ball is drawn outside, so a near miss never looks like a goal
      if (wide) b.x = Math.sign(b.x) * Math.max(Math.abs(b.x), POST + 0.06 + BALL); else b.y = Math.max(b.y, BAR + 0.06 + BALL);
      out.result = "missed"; out.why = wide ? "wide" : aim.y > BAR ? "over" : "power"; return out;
    }
    b.x = clamp(b.x, -POST + BALL, POST - BALL); b.y = clamp(b.y, BALL, BAR - BALL);
    // Straight at the keeper: it reaches his body before he can leave the middle.
    if (Math.abs(aim.x) <= k.body && aim.y <= k.head) { out.result = "saved"; out.why = "straight"; out.touch = "body"; return out; }
    const n = nearest(dive, b), corner = clamp((Math.abs(b.x) / POST + b.y / BAR * 0.35) / 1.2, 0, 1);
    if (n.far > (weak ? k.slowReach : k.reach)) return out;
    const chance = weak ? S.save.slow : S.save.centre + (S.save.corner - S.save.centre) * corner;
    out.touch = n.along < 0.45 ? "legs" : "hands";
    if (dive.luck < chance) { out.result = "saved"; out.why = weak ? "slow" : "dive"; } else out.why = "gloves";   // he touched it, but it went in
    return out;
  }

  // Time ran out: the ball is kicked for the player and always hits the woodwork, whichever of the post or the bar is nearer the aim.
  function woodwork(out) {
    const x = out.aim.x, side = x < 0 ? -1 : 1, post = POST - Math.abs(x) < BAR - out.aim.y;
    return Object.assign(out, { result: "missed", why: post ? "post" : "bar", touch: "", weak: false, seconds: flight(S.power.strong),
      ball: post ? { x: side * POST, y: clamp(out.aim.y, 0.4, BAR - 0.3) } : { x: clamp(x, -POST + 0.4, POST - 0.4), y: BAR } });
  }

  /* ---------- 4. The game ---------- */
  // game = { players: [{ name, char, col, right, wrong, goals, shots, marks }], turn, phase: "roll" | "question" | "shot" | "end", ... }
  // "roll" means the next question can be shown. It has the same name as in Snakes and Ladders, so both games use the same messages.
  // marks has one word for each question so far: "goal", "saved", "missed" or "none" (a wrong answer, so no shot).
  function newGame(players, count, random, now, old, limit, each) {   // each: questions for each player
    random = random || inBrowser; each = S.questions.includes(each) ? each : (old && old.each) || S.usual;
    const seen = new Set(old && old.count === count ? old.seen : []), all = mix(Array.from({ length: count }, (_, i) => i), random), fresh = all.filter((i) => !seen.has(i)), deck = all.filter((i) => seen.has(i)).concat(fresh);   // taken from the end, so new questions come first
    if (fresh.length < players.length * each) seen.clear();   // questions from the last game come back only when there are not enough new ones
    return { players: players.map((p, i) => ({ name: p.name, char: p.char, col: p.col === undefined ? i : p.col, right: 0, wrong: 0, goals: 0, shots: 0, marks: [] })), turn: random(players.length), phase: "roll", each: each,
      limit: limit === undefined ? (old && old.limit) || 0 : limit, count: count, seen: [...seen], deck: deck, places: (old && old.count === count && old.places) || {}, ask: null, shot: null, winner: -1, started: now, ended: 0 };
  }
  function roll(game, questions, random, now) {   // shows the next question
    random = random || inBrowser;
    if (game.phase !== "roll" || !game.deck.length) return null;
    const i = game.deck.pop(), right = questions[i].correct, order = mix([0, 1, 2, 3], random), at = order.indexOf(right);
    if (at === game.places[i]) { const to = (at + 1 + random(3)) % 4; [order[at], order[to]] = [order[to], order[at]]; }   // a question that comes back has its right answer in a new place
    game.places[i] = order.indexOf(right); game.seen.push(i); game.phase = "question";
    game.ask = { i: i, order: order, correct: game.places[i], until: game.limit ? now + game.limit * 1000 + 1000 : 0 };
    return { who: game.turn, kind: "question" };
  }
  const asked = (game, questions) => { const a = game.ask, q = a && questions[a.i]; return q ? { q: q.q, cat: q.cat || "", options: a.order.map((k) => q.options[k]), alt: q.alt || "", i: a.i, limit: game.limit, until: a.until } : null; };
  // The next player's turn, or the end when everyone has had all their questions. winner is -1 for a draw.
  function pass(game, now) {
    const done = (p) => p.marks.length >= game.each, P = game.players;
    game.ask = game.shot = null; game.turn = (game.turn + 1) % P.length; game.phase = "roll";
    if (P.every(done)) { const best = Math.max(...P.map((p) => p.goals)), top = P.filter((p) => p.goals === best); game.phase = "end"; game.ended = now; game.winner = top.length === 1 ? P.indexOf(top[0]) : -1; }
  }
  function answer(game, questions, choice, random, now) {
    random = random || inBrowser; now = now || Date.now();
    if (game.phase !== "question" || !Number.isInteger(choice) || choice < -1 || choice > 3) return null;
    const a = game.ask, p = game.players[game.turn], right = choice === a.correct, out = { who: game.turn, choice: choice, correct: a.correct, right: right, explain: questions[a.i].explain || "" };
    if (right) { p.right += 1; game.ask = null; game.phase = "shot"; game.shot = newShot(random, now, p); } else { p.wrong += 1; p.marks.push("none"); pass(game, now); }
    return out;
  }
  // What the screens may know before the shot is taken. The keeper's dive is not in it.
  const ready = (game) => { const s = game.shot; return s ? { start: s.start, wait: s.wait, until: s.until } : null; };
  // Takes the shot. aimed and powered: seconds from the whistle to each press. A press that never came counts as the end of the time limit.
  function shoot(game, aimed, powered, now) {
    if (game.phase !== "shot") return null;
    const end = S.timeLimit, time = (t) => (Number.isFinite(t) && t >= 0 && t < end ? t : end), p = game.players[game.turn], shot = game.shot, tp = time(powered), ta = Math.min(time(aimed), tp);
    const out = Object.assign({ kind: "shot", who: game.turn }, judge(aimAt(shot.start, ta), powerAt(tp), shot.dive), { late: tp === end });
    if (out.late) woodwork(out);
    p.shots += 1; p.side = (p.side || 0) + (out.late ? 0 : Math.sign(out.ball.x));   // a late shot says nothing about the side a player likes
    if (out.result === "goal") p.goals += 1; p.marks.push(out.result); pass(game, now);
    return out;
  }

  g.PenaltyEngine = { SETTINGS: SETTINGS, POST: POST, BAR: BAR, BALL: BALL, LENGTH: LENGTH, aimAt: aimAt, powerAt: powerAt, newDive: newDive, flight: flight, nearest: nearest, judge: judge, newGame: newGame, roll: roll, asked: asked, answer: answer, ready: ready, shoot: shoot };
})(globalThis);
