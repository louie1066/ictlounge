// Tests the rules of Snakes and Ladders (js/snakes-engine.js). Run: node scripts/test_snakes.js [boards]
// The board rules are measured again here in a different way (a fine grid of points), so a mistake in the engine shows up.
require("../js/snakes-engine.js");
const E = globalThis.SnakesEngine, N = Number(process.argv[2]) || 100;
let bad = 0;
const ok = (yes, what) => { if (!yes) { bad++; console.log("FAIL " + what); } };
const inRow = (n) => Math.ceil(n / 10);

/* ---------- Boards ---------- */
const cards = [], covered = [], snakes = {}, ladders = {}, seen = new Set(); let slowest = 0, all = 0, slanted = 0;
for (let b = 0; b < N; b++) {
  const t = performance.now(), players = 1 + b % 4, board = E.makeBoard(undefined, players); slowest = Math.max(slowest, performance.now() - t);
  // every point of a 0.02 grid that is inside a snake or ladder marks its square
  const on = new Set(), dots = [];
  board.snakes.forEach((s) => { const line = E.snakeLine(s, 300), a = line[0], c = line[12], d = Math.hypot(a.x - c.x, a.y - c.y); line.forEach((p) => dots.push([p.x, p.y, E.thick(p.t)])); dots.push([a.x, a.y, E.HEAD]); for (let k = 0; k <= 10; k++) dots.push([a.x + (a.x - c.x) / d * E.TONGUE * k / 10, a.y + (a.y - c.y) / d * E.TONGUE * k / 10, 0.01]); });
  board.ladders.forEach((l) => E.ladderLine(l, 300).forEach((p) => dots.push([p.x, p.y, E.LADDER])));
  dots.forEach(([x, y, r]) => { for (let i = Math.floor(x - r); i <= Math.floor(x + r); i++) for (let j = Math.floor(y - r); j <= Math.floor(y + r); j++) { const nx = Math.max(i, Math.min(x, i + 1)), ny = Math.max(j, Math.min(y, j + 1)); if (Math.hypot(nx - x, ny - y) < r) { const n = E.squareAt(i + 0.5, j + 0.5); if (n) on.add(n); } } });
  const ends = [...board.snakes.flatMap((s) => [s[0], s[1]]), ...board.ladders.flat()], free = Array.from({ length: 98 }, (_, i) => i + 2).filter((n) => !on.has(n));
  const why = "board " + (b + 1) + ": ";
  ok(board.snakes.length >= 5 && board.snakes.length <= 7 && board.ladders.length >= 5 && board.ladders.length <= 7, why + "numbers");
  ok(on.size <= 50, why + "covers " + on.size);
  ok(board.snakes.every((s) => inRow(s[0]) > inRow(s[1]) && s[0] !== 100) && board.ladders.every((l) => inRow(l[1]) > inRow(l[0])), why + "direction");
  ok(new Set(ends).size === ends.length && !ends.includes(1), why + "ends");
  const tipSet = new Set([...board.snakes, ...board.ladders].flatMap((x) => [x[0], x[1]]));
  ok(board.cards.every((n) => n > 1 && n < 100 && !tipSet.has(n)), why + "Question square on an end square");
  ok(board.cards.length === [40, 40, 45, 50][players - 1], why + "Question squares " + board.cards.length);
  ok(board.snakes.some((s) => inRow(s[0]) === 10), why + "no snake head on the top row");
  ok(board.snakes.filter((s) => inRow(s[0]) === 10).length <= 2, why + "more than two snake heads on the top row");
  ok(board.ladders.some((l) => inRow(l[1]) >= 9 && inRow(l[1]) - inRow(l[0]) >= 3), why + "no medium or long ladder to the top two rows");
  const rows = (x) => Math.abs(inRow(x[0]) - inRow(x[1])) + 1;
  ok(board.ladders.filter((l) => l[0] <= 30 && rows(l) <= 3).length >= 2, why + "fewer than 2 short ladders from squares 1 to 30");
  ok(board.ladders.some((l) => rows(l) >= 5 && l[0] <= 50 && l[1] >= 51), why + "no long comeback ladder");
  ok(board.snakes.some((s) => rows(s) >= 5 && s[0] >= 81) && board.snakes.filter((s) => rows(s) >= 4 && s[0] >= 81).length >= 2, why + "big snakes are not near the end");
  ok(board.snakes.some((s) => s[0] >= 96 && s[0] <= 99), why + "no snake head on 96 to 99");
  const quarter = (n) => (inRow(n) <= 5 ? 0 : 2) + ((((inRow(n) % 2) ? (n - 1) % 10 : 9 - ((n - 1) % 10))) < 5 ? 0 : 1), tips = [...board.snakes, ...board.ladders].flatMap((x) => [x[0], x[1]]);
  ok([0, 1, 2, 3].every((k) => tips.filter((n) => quarter(n) === k).length >= 4), why + "a quarter has fewer than 4 ends");
  ok([board.snakes, board.ladders].every((list) => [0, 1, 2, 3].every((k) => list.some((x) => quarter(x[0]) === k || quarter(x[1]) === k))), why + "a quarter has no snake or no ladder");
  for (let r = 0; r < 7; r++) for (let c = 0; c < 7; c++) ok([...on].some((n) => inRow(n) - 1 >= r && inRow(n) - 1 < r + 4 && E.colOf(n) >= c && E.colOf(n) < c + 4), why + "an empty 4 by 4 block");
  [board.snakes, board.ladders].forEach((list) => { const rows = list.map((x) => Math.abs(inRow(x[0]) - inRow(x[1])) + 1);
    ok(rows.filter((r) => r >= 5).length === 1 && rows.every((r) => r >= 2 && r <= 7), why + "lengths: " + rows); });
  ok(Array.from({ length: 10 }, (_, r) => board.cards.filter((n) => inRow(n) === r + 1).length).every((k) => k >= Math.floor(board.cards.length / 10) && k <= Math.ceil(board.cards.length / 10)), why + "a row has the wrong number of Question squares");
  for (let r = 0; r < 8; r++) for (let c = 0; c < 8; c++) ok(board.cards.some((n) => inRow(n) - 1 >= r && inRow(n) - 1 < r + 3 && E.colOf(n) >= c && E.colOf(n) < c + 3), why + "a 3 by 3 block has no Question square");
  ok([board.snakes, board.ladders].every((l) => l.filter((x) => E.colOf(x[0]) !== E.colOf(x[1])).length >= 1 && l.filter((x) => E.colOf(x[0]) !== E.colOf(x[1])).length <= 2), why + "not one or two diagonals of each kind");
  [...board.snakes, ...board.ladders].forEach((x) => { all++; if (Math.abs(E.colOf(x[0]) - E.colOf(x[1])) > 0) slanted++; });
  cards.push(board.cards.length); covered.push(on.size); snakes[board.snakes.length] = (snakes[board.snakes.length] || 0) + 1; ladders[board.ladders.length] = (ladders[board.ladders.length] || 0) + 1; seen.add(JSON.stringify(board));
}
const facts = (a) => "lowest " + Math.min(...a) + ", highest " + Math.max(...a) + ", average " + (a.reduce((x, y) => x + y, 0) / a.length).toFixed(1);
ok(seen.size === N, "two boards were the same");
ok(all < 5000 || Math.abs(slanted / all - 0.195) < 0.015, "diagonal share " + slanted + "/" + all);
console.log("Diagonal: " + (100 * slanted / all).toFixed(1) + "%");
console.log(N + " boards. Question squares: " + facts(cards) + ". Squares covered: " + facts(covered) + ". Snakes " + JSON.stringify(snakes) + ", ladders " + JSON.stringify(ladders) + ". Slowest " + slowest.toFixed(0) + " ms.");

/* ---------- Numbering ---------- */
ok(E.squareAt(0.5, 9.5) === 1 && E.squareAt(9.5, 9.5) === 10 && E.squareAt(9.5, 8.5) === 11 && E.squareAt(0.5, 8.5) === 20 && E.squareAt(9.5, 0.5) === 91 && E.squareAt(0.5, 0.5) === 100, "numbering");

/* ---------- Turns: a made-up board and loaded dice ---------- */
const board = { snakes: [[17, 4, 1], [98, 50, 1]], ladders: [[5, 25], [95, 100]], cards: [3, 6, 9, 12] }, qs = Array.from({ length: 3 }, (_, i) => ({ q: "Q" + i, options: ["a", "b", "c", "d"], correct: i }));
const game = (pos, players = 2) => { const G = E.newGame(Array.from({ length: players }, (_, i) => ({ name: "P" + i, char: i })), qs.length, null, 1000); G.board = board; G.turn = 0; G.players[0].pos = pos; return G; };
const dice = (n) => (max) => (max === 6 ? n - 1 : Math.floor(Math.random() * max));
let G = game(14), r = E.roll(G, qs, dice(3), 2000); ok(r.kind === "snake" && r.to === 4 && G.players[0].pos === 4 && G.turn === 1 && G.phase === "roll" && !G.ask && !G.bonus, "snake's head: goes to the tail, turn ends");
G = game(1); r = E.roll(G, qs, dice(4), 2000); ok(r.kind === "ladder" && r.to === 25 && G.players[0].pos === 25 && G.turn === 1 && G.phase === "roll" && !G.ask, "ladder: goes to the top, turn ends");
G = game(2); r = E.roll(G, qs, dice(2), 2000); ok(r.kind === "none" && G.players[0].pos === 4 && G.turn === 1, "a snake's tail does nothing");
G = game(24); r = E.roll(G, qs, dice(1), 2000); ok(r.kind === "none" && G.turn === 1, "the top of a ladder does nothing");
G = game(1); r = E.roll(G, qs, dice(2), 2000); ok(r.kind === "question" && G.phase === "question" && G.turn === 0 && !E.roll(G, qs, dice(1), 1) && !("correct" in E.asked(G, qs)), "Question square asks, and nobody can roll");
r = E.answer(G, qs, G.ask.correct); ok(r.right && G.turn === 0 && G.phase === "roll" && G.bonus, "right answer: same player rolls again");
r = E.roll(G, qs, dice(3), 2000); ok(r.kind === "question" && r.bonus && G.players[0].turns === 1, "a chain of questions is one turn");
E.answer(G, qs, G.ask.correct); r = E.roll(G, qs, dice(3), 2000); r = E.answer(G, qs, (G.ask.correct + 1) % 4);
ok(!r.right && G.turn === 1 && !G.bonus && G.players[0].right === 2 && G.players[0].wrong === 1 && G.players[0].turns === 1, "wrong answer: turn ends and the totals are right");
G = game(97); r = E.roll(G, qs, dice(6), 9000); ok(r.won && r.land === 100 && G.phase === "end" && G.winner === 0 && G.ended === 9000 && !E.roll(G, qs), "a roll past 100 stops on 100 and wins");
G = game(94); r = E.roll(G, qs, dice(1), 9000); ok(r.won && r.kind === "ladder" && G.winner === 0, "a ladder to 100 wins");
G = game(7, 1); r = E.roll(G, qs, dice(1), 1); ok(G.turn === 0 && G.phase === "roll" && !G.bonus, "1 player: the next turn begins"); E.roll(G, qs, dice(2), 1); ok(G.players[0].turns === 2, "1 player: turns are counted");

/* ---------- Exact roll to finish, with bounce back ---------- */
{
  const B = (pos, n) => { const X = game(pos); X.bounce = true; return { X: X, r: E.roll(X, qs, dice(n), 9000) }; };
  let t = B(99, 2); ok(t.r.bounced && t.r.land === 99 && t.X.players[0].pos === 99 && !t.r.won, "99 and a roll of 2 bounces back to 99");
  t = B(99, 1); ok(t.r.won && !t.r.bounced, "the exact roll wins");
  t = B(97, 5); ok(t.r.land === 98 && t.r.kind === "snake" && t.r.to === 50, "a bounce onto a snake's head slides down");
  ok(E.newGame(t.X.players, qs.length, null, 0, t.X).bounce === true && E.newGame(t.X.players, qs.length, null, 0, t.X, 0, 0, false).bounce === false, "a new game keeps or changes the bounce rule");
}

/* ---------- A player leaves ---------- */
{
  const L = (turn, out) => { const X = E.newGame([0, 1, 2, 3].map((i) => ({ name: "P" + i, char: i })), 3, null, 0); X.turn = turn; X.phase = "question"; X.ask = {}; E.remove(X, out); return X.players[X.turn].name + X.phase; };
  ok(L(1, 1) === "P2roll", "the next player rolls when the player whose turn it is leaves"); ok(L(3, 3) === "P0roll", "the last player leaves"); ok(L(2, 0) === "P2question" && L(1, 3) === "P1question", "someone else leaves: the turn stays");
  const c = E.newGame([0, 1, 2, 3].map((i) => ({ name: "P" + i, char: i })), 3, null, 0).players.map((p) => p.col); ok(new Set(c).size === 4, "every player has a different colour");
}

/* ---------- The time limit ---------- */
{
  const T = game(2); T.limit = 30; E.roll(T, qs, dice(1), 1000);
  ok(E.asked(T, qs).limit === 30 && T.ask.until === 35000, "the time limit starts when the question is asked");
  const late = E.answer(T, qs, -1); ok(late && !late.right && T.turn === 1 && T.players[0].wrong === 1, "time up counts as wrong and ends the turn");
  ok(E.newGame(T.players, qs.length, null, 0, T).limit === 30 && E.newGame(T.players, qs.length, null, 0, T, 0).limit === 0, "a new game keeps or changes the limit");
}

/* ---------- Questions: no repeats until all are used, and answers move about ---------- */
G = game(2); const order = [], places = [0, 0, 0, 0];
for (let i = 0; i < 300; i++) { G.players[G.turn].pos = 2; E.roll(G, qs, dice(1), 1); order.push(G.ask.i); places[G.ask.correct]++; E.answer(G, qs, 0); }
for (let i = 0; i < 300; i += 3) ok(new Set(order.slice(i, i + 3)).size === 3, "a question came back too soon");
ok(order.every((q, i) => !i || q !== order[i - 1]), "the same question twice in a row"); ok(places.every((n) => n > 45), "right answers are not spread out: " + places);

{
  const P = game(2), last = {};
  for (let i = 0; i < 600; i++) { P.players[P.turn].pos = 2; E.roll(P, qs, dice(1), 1); ok(P.ask.correct !== last[P.ask.i], "right answer in the same place as last time"); ok(P.ask.order[P.ask.correct] === qs[P.ask.i].correct, "wrong answer marked right"); last[P.ask.i] = P.ask.correct; E.answer(P, qs, 0); }
}

/* ---------- Whole games, with players who are right 70% of the time ---------- */
const lengths = [], asks = [], one = [];
for (let k = 0; k < 400; k++) {
  const players = k % 4 + 1, H = E.newGame(Array.from({ length: players }, (_, i) => ({ name: "P" + i, char: i })), 100, null, 0); let n = 0, q = 0, turns = [0, 0, 0, 0], last = -1;
  while (H.phase !== "end" && n++ < 3000) { if (H.phase === "roll") { const who = H.turn, fresh = !H.bonus; if (fresh) turns[who]++; E.roll(H, Array(100).fill(qs[0])); } else { q++; E.answer(H, Array(100).fill(qs[0]), Math.random() < 0.7 ? H.ask.correct : (H.ask.correct + 1) % 4); } }
  ok(H.phase === "end" && H.players[H.winner].pos === 100, "game " + k + " did not finish"); ok(H.players.every((p, i) => p.turns === turns[i]) && H.players.reduce((s, p) => s + p.right + p.wrong, 0) === q, "totals in game " + k);
  lengths.push(H.players[H.winner].turns); (players === 1 ? one : asks).push(q);
}
console.log("400 whole games. Winner's turns: " + facts(lengths) + ". Questions with 1 player: " + facts(one) + "; with 2 to 4: " + facts(asks) + ".");
console.log(bad ? bad + " FAILED" : "All passed."); process.exit(bad ? 1 : 0);
