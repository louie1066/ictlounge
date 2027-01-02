/* Snakes and Ladders, the rules (tools/snakes-and-ladders.html). No page code here: the browser uses it for games on one screen,
   and the game server (worker/board-room.js) uses the same file for games on two devices, so both always play by the same rules.
   1. Squares   2. Shapes of snakes and ladders, and the squares they touch   3. Making and checking a board   4. Playing a game
   Tested by scripts/test_snakes.js.

   Values to change: LIMITS (how many snakes, ladders and Question squares (by number of players)), just below.
   A board is { snakes: [[head, tail, bend], ...], ladders: [[bottom, top], ...], cards: [Question squares] }. "bend" is the shape
   of the snake's body. The screen draws the same shapes that are measured here, so what you see is what was checked. */
(function (g) {
  "use strict";
  const LIMITS = { least: 5, most: 7, covered: 50, cards: [45, 45, 50, 50], topHeads: 2, climb: 3, long: 5, short: 2, quarter: 9, quarterEnds: 4, blank: 4,
    early: 2, earlyTop: 30, lateHead: 81, lateRows: 4, finish: [96, 99],   // early ladders, late snakes and the snake near 100
    longest: 7, second: [30, 30], lean: 3 };   // most rows for the long ones; % chance of a second diagonal snake and ladder (there is always one of each), and the most columns a diagonal leans. All others are straight up

  /* ---------- 1. Squares. The board is 10 by 10 units, with 0,0 at the top left ---------- */
  const rowOf = (n) => Math.floor((n - 1) / 10);   // 0 is the bottom row
  const colOf = (n) => (rowOf(n) % 2 ? 9 - ((n - 1) % 10) : (n - 1) % 10);
  const centre = (n) => ({ x: colOf(n) + 0.5, y: 9.5 - rowOf(n) });
  const squareNo = (row, col) => row * 10 + (row % 2 ? 9 - col : col) + 1;   // row 0 is the bottom, column 0 the left
  const squareAt = (x, y) => { const row = 9 - Math.floor(y), col = Math.floor(x); return row < 0 || row > 9 || col < 0 || col > 9 ? 0 : row * 10 + (row % 2 ? 9 - col : col) + 1; };

  /* ---------- 2. Shapes ---------- */
  const LADDER = 0.21, HEAD = 0.27, TONGUE = 0.45;   // half the width of a ladder, the size of a snake's head, and how far its tongue reaches
  const thick = (t) => 0.15 * Math.min(1, (1.04 - t) * 2.2) + 0.012;   // half the width of a snake's body: thin at the tail (t = 1)
  // The middle line of a snake from its head (t = 0) to its tail (t = 1), as points. It waves from side to side, but not at the ends.
  function snakeLine(s, steps) {
    const a = centre(s[0]), b = centre(s[1]), dx = b.x - a.x, dy = b.y - a.y, len = Math.hypot(dx, dy), out = [];
    const waves = Math.max(1, Math.round(len / 2.1)), size = s[2] * Math.min(0.3, 0.12 * len);
    for (let i = 0; i <= steps; i++) {
      const t = i / steps, off = size * Math.sin(Math.PI * 2 * waves * t) * Math.min(1, t * 5, (1 - t) * 5);
      out.push({ x: a.x + dx * t - dy / len * off, y: a.y + dy * t + dx / len * off, t: t });
    }
    return out;
  }
  // Every square touched by any part of a snake or ladder, with a little to spare for its outline.
  function touched(line, half) {
    const on = new Set(), spare = 0.015;
    line.forEach((p) => {
      const r = half(p.t) + spare;
      for (let k = 0; k < 16; k++) { const a = Math.PI * k / 8, n = squareAt(p.x + Math.cos(a) * r, p.y + Math.sin(a) * r); if (n) on.add(n); }
      const n = squareAt(p.x, p.y); if (n) on.add(n);
    });
    return on;
  }
  function snakeSquares(s) {
    const line = snakeLine(s, 120), on = touched(line, thick), a = line[0], b = line[5], d = Math.hypot(a.x - b.x, a.y - b.y) || 1;
    touched([a], () => HEAD).forEach((n) => on.add(n));
    on.add(squareAt(a.x + (a.x - b.x) / d * TONGUE, a.y + (a.y - b.y) / d * TONGUE));
    return on;
  }
  function ladderLine(l, steps) {
    const a = centre(l[0]), b = centre(l[1]), out = [];
    for (let i = 0; i <= steps; i++) out.push({ x: a.x + (b.x - a.x) * i / steps, y: a.y + (b.y - a.y) * i / steps, t: i / steps });
    return out;
  }
  const ladderSquares = (l) => touched(ladderLine(l, 120), () => LADDER);
  const occupied = (board) => { const on = new Set(); board.snakes.forEach((s) => snakeSquares(s).forEach((n) => on.add(n))); board.ladders.forEach((l) => ladderSquares(l).forEach((n) => on.add(n))); return on; };

  /* ---------- 3. Making a board ---------- */
  // How evenly the Question squares lie: much the same number in every row and column, no 3 by 3 block without one
  // and no 2 by 2 block full of them. There are more of them with more players: see LIMITS.cards.
  const cardCount = (players) => LIMITS.cards[Math.max(1, Math.min(4, players || 1)) - 1];
  const block = (on, row, col, size) => Array.from({ length: size * size }, (_, k) => on.has(squareNo(row + Math.floor(k / size), col + k % size)));
  const solid = (on, row) => [0, 1, 2, 3, 4, 5, 6, 7, 8].some((col) => block(on, row, col, 2).every(Boolean));   // a full 2 by 2 block on rows "row" and "row + 1"
  function cardProblems(cards) {
    const bad = [], say = (ok, what) => { if (!ok) bad.push(what); }, on = new Set(cards), ten = Array.from({ length: 10 }, (_, i) => i), share = cards.length / 10;
    say(LIMITS.cards.includes(cards.length), "wrong number of Question squares");
    say(ten.every((row) => { const k = cards.filter((n) => rowOf(n) === row).length; return k >= Math.floor(share) && k <= Math.ceil(share); }), "a row has the wrong number of Question squares");
    say(ten.every((col) => Math.abs(cards.filter((n) => colOf(n) === col).length - share) <= 2), "a column has too few or too many Question squares");
    say(ten.slice(0, 8).every((row) => ten.slice(0, 8).every((col) => block(on, row, col, 3).some(Boolean))), "a 3 by 3 block has no Question square");
    say(ten.slice(0, 9).every((row) => !solid(on, row)), "a 2 by 2 block is all Question squares");
    return bad;
  }
  // Chooses the Question squares, one row at a time, away from the ends of the snakes and ladders. Null if no even spread was found.
  function dealCards(random, ends, total) {
    for (let i = 0; i < 100; i++) {
      const each = mix(Array.from({ length: 10 }, (_, row) => Math.floor(total / 10) + (row < total % 10 ? 1 : 0)), random), on = new Set();
      let fits = true;
      for (let row = 0; row < 10 && fits; row++) {
        const free = Array.from({ length: 10 }, (_, k) => row * 10 + k + 1).filter((n) => n > 1 && n < 100 && !ends.has(n));
        fits = false;
        for (let k = 0; k < 30 && !fits && free.length >= each[row]; k++) {
          const pick = mix(free, random).slice(0, each[row]); pick.forEach((n) => on.add(n));
          if (row && solid(on, row - 1)) pick.forEach((n) => on.delete(n)); else fits = true;
        }
      }
      const cards = Array.from(on).sort((a, b) => a - b);
      if (fits && !cardProblems(cards).length) return cards;
    }
    return null;
  }

  // Gives a list of the rules this board breaks. An empty list means it is ready to play.
  function problems(board) {
    const bad = [], say = (ok, what) => { if (!ok) bad.push(what); }, ends = [], between = (n) => n >= LIMITS.least && n <= LIMITS.most;
    say(between(board.snakes.length), "number of snakes"); say(between(board.ladders.length), "number of ladders");
    board.snakes.forEach((s) => { ends.push(s[0], s[1]); say(rowOf(s[0]) > rowOf(s[1]), "a snake must go down a row"); say(s[0] !== 100, "snake head on 100"); });
    board.ladders.forEach((l) => { ends.push(l[0], l[1]); say(rowOf(l[1]) > rowOf(l[0]), "a ladder must go up a row"); });
    say(ends.every((n) => Number.isInteger(n) && n > 1 && n <= 100), "an end on square 1 or off the board");
    say(new Set(ends).size === ends.length, "two share an end square");
    const spans = (list) => list.map((x) => Math.abs(rowOf(x[0]) - rowOf(x[1])));
    // Rows are counted with both ends: one snake and one ladder cover 5 to 7 rows (LIMITS.long to LIMITS.longest), all the others 2 to 4.
    [board.snakes, board.ladders].forEach((list) => { const rows = spans(list).map((n) => n + 1), big = rows.filter((n) => n >= LIMITS.long);
      say(big.length === 1 && big[0] <= LIMITS.longest, "there must be one long one, of 5 to 7 rows"); say(rows.every((n) => n >= LIMITS.short), "one is too short"); });
    const on = occupied(board);
    say(on.size <= LIMITS.covered, "too many squares covered");
    // Spread out, but not evenly: each quarter of the board (5 by 5) has some of the drawings and some of their ends.
    const quarter = (n) => (rowOf(n) < 5 ? 0 : 2) + (colOf(n) < 5 ? 0 : 1), inQuarters = (list) => [0, 1, 2, 3].map((k) => list.filter((n) => quarter(n) === k).length);
    say(inQuarters([...on]).every((k) => k >= LIMITS.quarter), "a quarter of the board is nearly empty");
    say(inQuarters(ends).every((k) => k >= LIMITS.quarterEnds), "a quarter has too few heads, tails or ladder ends");
    say([board.snakes, board.ladders].every((list) => inQuarters(list.flatMap((x) => [x[0], x[1]])).every((k) => k > 0)), "a quarter has no snake or no ladder");
    // No large hole anywhere, including across the middle: every block of 4 by 4 squares has part of a snake or ladder in it.
    const n4 = LIMITS.blank, empty = (r, c) => !Array.from({ length: n4 * n4 }, (_, k) => squareNo(r + Math.floor(k / n4), c + k % n4)).some((n) => on.has(n));
    say(!Array.from({ length: (11 - n4) * (11 - n4) }, (_, k) => empty(Math.floor(k / (11 - n4)), k % (11 - n4))).some(Boolean), "a large part of the board is empty");
    const heads = board.snakes.filter((s) => rowOf(s[0]) === 9).length;
    say(heads >= 1, "no snake head on the top row"); say(heads <= LIMITS.topHeads, "too many snake heads on the top row");
    say(board.ladders.some((l) => rowOf(l[1]) >= 8 && rowOf(l[1]) - rowOf(l[0]) >= LIMITS.climb), "no medium or long ladder to the top two rows");
    // Early momentum, comeback lane, late drama and finish-line tension. "height" is the number of rows covered, counting both ends.
    const height = (x) => Math.abs(rowOf(x[0]) - rowOf(x[1])) + 1;
    say(board.ladders.filter((l) => l[0] <= LIMITS.earlyTop && height(l) <= 3).length >= LIMITS.early, "too few short ladders in the lower rows");
    say(board.ladders.some((l) => height(l) >= LIMITS.long && l[0] <= 50 && l[1] > 50), "the long ladder must climb from the lower half to the upper half");
    say(board.snakes.some((s) => height(s) >= LIMITS.long && s[0] >= LIMITS.lateHead), "the long snake must start near the end");
    say(board.snakes.filter((s) => height(s) >= LIMITS.lateRows && s[0] >= LIMITS.lateHead).length >= 2, "too few big snakes near the end");
    say(board.snakes.some((s) => s[0] >= LIMITS.finish[0] && s[0] <= LIMITS.finish[1]), "no snake head just before 100");
    [board.snakes, board.ladders].forEach((list) => { const lean = list.map((x) => Math.abs(colOf(x[0]) - colOf(x[1]))).filter((n) => n > 0);
      say(lean.length >= 1 && lean.length <= 2 && lean.every((n) => n <= LIMITS.lean), "there must be one or two diagonals of each kind"); });
    // Question squares are spread over the whole board. They may be under part of a snake or ladder, but never on one of its ends.
    cardProblems(board.cards).forEach((what) => bad.push(what));
    say(new Set(board.cards).size === board.cards.length && board.cards.every((n) => Number.isInteger(n) && n > 1 && n < 100 && !ends.includes(n)), "a Question square is on 1, 100 or the end of a snake or ladder");
    return bad;
  }

  const inBrowser = (n) => { const b = new Uint32Array(1); g.crypto.getRandomValues(b); return b[0] % n; };   // a fair random whole number from 0 to n - 1
  const mix = (list, random) => { const a = list.slice(); for (let i = a.length - 1; i > 0; i--) { const j = random(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  // One try at a layout, or null when it runs out of room.
  function attempt(random, snakes, ladders, total) {
    const board = { snakes: [], ladders: [], cards: [] };
    // How far each one climbs (rows covered, less one). One snake and one ladder are long (5 to 7 rows), the rest are 2 to 4 rows.
    // Each job also says where it may start, so that the board keeps the placement rules in problems().
    const long = () => LIMITS.long - 1 + random(LIMITS.longest - LIMITS.long + 1), any = () => 1 + random(3);
    const snakeJobs = [long(), 3].concat(Array.from({ length: snakes - 2 }, any)).map((rows) => ({ rows: rows, snake: true }));
    const ladderJobs = [long(), 1 + random(2), 1 + random(2), 3].concat(Array.from({ length: ladders - 4 }, any)).map((rows) => ({ rows: rows, snake: false }));
    const top2 = (job) => () => 8 + random(2) - job.rows;   // ends on one of the top two rows
    const drop = snakeJobs[random(2)];   // of the two big late snakes, this one has its head just before 100
    snakeJobs.slice(0, 2).forEach((job) => { job.low = job === drop ? () => 9 - job.rows : top2(job); });
    drop.finish = true;
    ladderJobs[0].low = () => { const from = Math.max(0, 5 - ladderJobs[0].rows), to = Math.min(4, 9 - ladderJobs[0].rows); return from + random(to - from + 1); };   // lower half to upper half
    ladderJobs[1].low = ladderJobs[2].low = () => random(3);   // early momentum
    ladderJobs[3].low = top2(ladderJobs[3]);
    const jobs = [...snakeJobs, ...ladderJobs].sort((a, b) => b.rows - a.rows);
    [snakeJobs, ladderJobs].forEach((list, i) => mix(list, random).slice(0, random(100) < LIMITS.second[i] ? 2 : 1).forEach((job) => { job.slant = true; }));   // which ones are diagonal is random
    const placed = [], all = new Set(), ends = new Set();
    for (const [i, job] of jobs.entries()) {
      const most = Math.max(job.rows + 1, Math.ceil((LIMITS.covered - all.size) * (job.rows + 1.5) / jobs.slice(i).reduce((sum, j) => sum + j.rows + 1.5, 0)));   // its fair share of the squares that are left
      let done = false;
      for (let k = 0; k < 40 && !done; k++) {
        const low = job.low ? job.low() : random(10 - job.rows), sideways = job.slant ? (random(2) ? 1 : -1) * (1 + random(LIMITS.lean)) : 0;   // diagonal, or straight up
        const c1 = random(10), c2 = c1 + sideways; if (c2 < 0 || c2 > 9) continue;
        const at = (row, col) => row * 10 + (row % 2 ? 9 - col : col) + 1, bottom = at(low, c1), top = at(low + job.rows, c2);
        if (bottom === 1 || (job.finish && (top < LIMITS.finish[0] || top > LIMITS.finish[1])) || (job.snake && top === 100) || all.has(bottom) || all.has(top)) continue;
        const item = job.snake ? [top, bottom, (random(2) ? 1 : -1) * (0.7 + random(4) / 10)] : [bottom, top], on = job.snake ? snakeSquares(item) : ladderSquares(item);
        const extra = [...on].filter((n) => !all.has(n)).length;
        if (extra > most + 2 * Math.abs(sideways)) continue;   // a diagonal one needs more squares
        const line = job.snake ? snakeLine(item, 40) : ladderLine(item, 40);
        // No drawing covers the end of another one, and no two cross, so it is always clear where each one leads.
        if ([...ends].some((n) => on.has(n)) || placed.some((p) => p.line.some((a) => line.some((b) => Math.abs(a.x - b.x) < 0.5 && Math.hypot(a.x - b.x, a.y - b.y) < 0.5)))) continue;
        on.forEach((n) => all.add(n)); ends.add(bottom); ends.add(top); placed.push({ on: on, line: line });
        (job.snake ? board.snakes : board.ladders).push(item); done = true;
      }
      if (!done) return null;
    }
    board.cards = dealCards(random, ends, total);
    if (!board.cards) return null;
    return board;
  }
  function makeBoard(random, players) {   // players: how many will play, which sets the number of Question squares
    random = random || inBrowser;
    const count = () => LIMITS.least + random(LIMITS.most - LIMITS.least + 1), snakes = count(), ladders = count();
    for (let i = 0; i < 20000; i++) { const board = attempt(random, snakes, ladders, cardCount(players)); if (board && !problems(board).length) return board; }
    throw new Error("No board could be made");
  }

  /* ---------- 4. Playing ---------- */
  // game = { board, players: [{ name, char, pos, right, wrong, turns }], turn, phase: "roll" | "question" | "end", bonus, deck, last, ask, dice, winner, started, ended }
  // questions = [{ q, options (4), correct, explain, ... }]. "ask" is the question on screen: { i, order, correct }, where order says
  // which answer is shown in each place. The right answer is only given in the result of answer().
  function newGame(players, count, random, now, old, limit, each, bounce) {   // limit: seconds to answer, 0 for none. each: Penalty Shootout only. bounce: an exact roll is needed to finish
    random = random || inBrowser;
    return { board: makeBoard(random, players.length), players: players.map((p, i) => ({ name: p.name, char: p.char, col: p.col === undefined ? i : p.col, pos: 1, right: 0, wrong: 0, turns: 0 })), turn: random(players.length), phase: "roll", bonus: false,
      bounce: bounce === undefined ? !!(old && old.bounce) : !!bounce,
      limit: limit === undefined ? (old && old.limit) || 0 : limit,
      count: count, deck: old ? old.deck : [], places: (old && old.places) || {}, last: old ? old.last : -1, ask: null, dice: 1, winner: -1, started: now, ended: 0 };
  }
  // The next question, in random order. Nothing repeats until every question has been used. Then they are mixed again.
  function deal(game, random) {
    if (!game.deck.length) {
      game.deck = mix(Array.from({ length: game.count }, (_, i) => i), random);
      if (game.count > 1 && game.deck[game.count - 1] === game.last) game.deck.unshift(game.deck.pop());   // not the same one twice in a row
    }
    game.last = game.deck.pop();
    return game.last;
  }
  const LEAD = 4000;   // the dice and the move are shown before the question, so that time is not counted
  // A player goes home in the middle of a game. If it was their turn, the next player rolls.
  function remove(game, i) {
    game.players.splice(i, 1);
    if (game.turn === i) { game.turn = i % game.players.length; game.bonus = false; game.phase = "roll"; game.ask = null; } else if (game.turn > i) game.turn -= 1;
  }
  function pass(game) { game.turn = (game.turn + 1) % game.players.length; game.bonus = false; game.phase = "roll"; }

  // Rolls for the player whose turn it is. Gives what happened: { who, dice, from, land, kind, to, bonus, over, won }.
  // kind is "snake", "ladder", "question", "finish" or "none". over says the turn has ended.
  function roll(game, questions, random, now) {
    random = random || inBrowser;
    if (game.phase !== "roll") return null;
    const who = game.turn, p = game.players[who], dice = 1 + random(6), from = p.pos, past = from + dice - 100, bonus = game.bonus;
    const bounced = game.bounce && past > 0, land = bounced ? 100 - past : Math.min(100, from + dice);   // bounce: the extra steps go back from 100
    game.dice = dice; if (!bonus) p.turns += 1;
    const snake = game.board.snakes.find((s) => s[0] === land), ladder = game.board.ladders.find((l) => l[0] === land);
    const out = { who: who, dice: dice, from: from, land: land, bonus: bonus, kind: "none", to: land, over: true, won: false, bounced: bounced };
    if (snake) { out.kind = "snake"; out.to = snake[1]; } else if (ladder) { out.kind = "ladder"; out.to = ladder[1]; }
    else if (land === 100) out.kind = "finish"; else if (game.board.cards.includes(land)) { out.kind = "question"; out.over = false; }
    p.pos = out.to;
    if (p.pos === 100) { out.won = true; game.phase = "end"; game.winner = who; game.ended = now; }
    else if (out.kind === "question") {
      const i = deal(game, random), order = mix([0, 1, 2, 3], random), right = questions[i].correct;
      // A question that comes back never has its right answer in the same place as last time.
      const at = order.indexOf(right); if (at === game.places[i]) { const to = (at + 1 + random(3)) % 4; [order[at], order[to]] = [order[to], order[at]]; }
      game.places[i] = order.indexOf(right);
      game.phase = "question"; game.ask = { i: i, order: order, correct: game.places[i], until: game.limit ? now + game.limit * 1000 + LEAD : 0 };
    } else pass(game);
    return out;
  }
  // The question on screen, without saying which answer is right.
  const asked = (game, questions) => { const a = game.ask, q = a && questions[a.i]; return q ? { q: q.q, cat: q.cat || "", options: a.order.map((k) => q.options[k]), alt: q.alt || "", i: a.i, limit: game.limit, until: a.until } : null; };
  // Marks an answer (0 to 3, as shown, or -1 when the time ran out). Gives { who, choice, correct, right, explain }. Right: the same player rolls again.
  function answer(game, questions, choice) {
    if (game.phase !== "question" || !Number.isInteger(choice) || choice < -1 || choice > 3) return null;
    const a = game.ask, p = game.players[game.turn], right = choice === a.correct, out = { who: game.turn, choice: choice, correct: a.correct, right: right, explain: questions[a.i].explain || "" };
    game.ask = null;
    if (right) { p.right += 1; game.bonus = true; game.phase = "roll"; } else { p.wrong += 1; pass(game); }
    return out;
  }

  g.SnakesEngine = { LIMITS: LIMITS, HEAD: HEAD, TONGUE: TONGUE, LADDER: LADDER, rowOf: rowOf, colOf: colOf, centre: centre, squareAt: squareAt, thick: thick, snakeLine: snakeLine, ladderLine: ladderLine,
    snakeSquares: snakeSquares, ladderSquares: ladderSquares, occupied: occupied, problems: problems, makeBoard: makeBoard, newGame: newGame, roll: roll, asked: asked, answer: answer, remove: remove };
})(globalThis);
