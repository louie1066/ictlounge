/* Tobbo's Game Workshop (/blocks-course-4/): the child makes games that somebody plays. Only level 4 pages load this file,
   before js/blocks-course.js, which calls BlocksGame.install() once (the only link between the two files).
   A game puzzle has "kind": "game". Its cards say "When I tap [button]" ("events": key-up, key-down, key-left, key-right, key-star).
   Go plays the "plays" (lists of taps): after every tap Tobbo must be where the puzzle's own solution puts Tobbo. When all of
   them work it is the child's turn: play the game to the end with the buttons or the arrow keys, and the puzzle is won.
   "own": cards where any blocks are right. "into": the card new blocks go into first.
   Section 2: "seal": [x, y] puts a seal on the snow. Its card "beat" (Each beat) runs by itself: one block on every beat, and
   after the last block it starts again. The card "meet" (When we meet) runs when Tobbo and the seal come to the same square; it
   ends the card that was running. In "plays" the word "beat" is one beat. While the child plays, the beat starts with the
   first tap or the Start button; Pause stops it and Slower makes it 2 seconds.
   Section 3: "score": 0 and "lives": 3 are the numbers a game starts with (the box above the snow). The card "get" (When I get a
   {gift}) runs each time Tobbo gets one. Blocks: "score-up", "lose-life", "win" and "game-over" (the last two end the game), and
   {"if": "number", "see": "score", "n": 4, "do": [...]} (is the score more than 4?) or "see": "lives" (is lives n?). A game with the
   win block is won by that block, the others by getting everything. "ready": cards that are done and cannot be changed.
   Section 4: "new-gift" puts a new {gift} on a random free square. "dice": 0 gives the game a dice: "roll" gives it a number from
   1 to 6, and "see": "dice" asks if it is more than n. "seeds" has one start number for each test play (a lesson has "seed", and a step can have its own), so
   the tests are always the same; while the child plays, the start number is random.
   Section 5: one if block with two questions, {"if": "number", "see": "and" (or "or"), "ask": ["score", "dice"], "n": [2, 3], "do": [...]},
   or with one question turned round, "see": "not", "ask": ["dice"], "n": [3]. "ask" in the puzzle says what the child's new blocks ask
   about: {"two": ["score", "dice"], "not": ["dice"]}. A tap on the word changes and into or.
   Section 6: "make": "game" is a game of the child's own. First the child puts things on the snow, chooses the parts (score, lives, dice,
   star button) and a name; then the child writes the cards. There is no right answer, so Go checks the code (faults) and Tobbo looks for
   a way to win (findWin) and plays it. "blocks" lists every block; PARTS says which card and which part a block belongs to.
   "make": "snow" is the easy step before it: the cards are ready and the child only makes the snow. "make": "code" shows the game of the
   puzzle named in "from" as real code (or its own "start" game, when the child has no finished one); the lines light up while the child plays.
   tap(), beat(), test() and goal() are the rule book: generate.py has the same rules (bc_game_tap, bc_game_beat, bc_game_test).
   Styles: "Tobbo's Game Workshop" block at the end of css/styles.css. */
(function () {
  "use strict";
  var core = typeof module !== "undefined" && module.exports ? require("./blocks-course.js") : null;      // node: to test the rules

  // ---------- Rules ----------
  // Where the game is now: Tobbo's square and what is still on the snow, and the seal's square and how many beats have gone.
  // seed: the start number of the random numbers (Section 4). The new {gift}s (gs) and the dice (ds) each have their own row of
  // numbers, so the order of those two blocks in a card does not matter.
  function lucky(now, seed) { now.ds = seed; now.gs = (seed * 31 + 7) % 65536; }
  function next(s) { return (s * 75 + 74) % 65537; }
  function begin(p, seed) {
    var now = { x: p.pip[0], y: p.pip[1], left: (p.presents || []).slice() };
    if (p.seal) { now.sx = p.seal[0]; now.sy = p.seal[1]; now.beat = 0; }
    if (p.score !== undefined) now.score = p.score;
    if (p.lives !== undefined) now.lives = p.lives;
    if (p.dice !== undefined) now.dice = p.dice;
    if (p.seeds || p.seed !== undefined) lucky(now, seed !== undefined ? seed : p.seed !== undefined ? p.seed : Math.floor(Math.random() * 65536));
    return now;
  }

  // One block from square x, y. first: the square that Back to start goes to. An action (jump, dance, sing) stays on the square.
  var MOVE = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] };
  function move(p, x, y, b, first) {
    var step = { op: b.op, path: b.path, x: x, y: y, pick: false }, way = MOVE[b.op];
    if (b.op === "back-to-start") { step.x = first[0]; step.y = first[1]; }
    if (!way) return step;
    var nx = x + way[0], ny = y + way[1];
    if (nx < 0 || ny < 0 || nx >= p.cols || ny >= p.rows) step.fail = "edge";
    else if ((p.things || []).some(function (t) { return (t.type === "snowman" || t.type === "ice") && t.at[0] === nx && t.at[1] === ny; })) step.fail = "bump";
    if (step.fail) { step.tx = nx; step.ty = ny; } else { step.x = nx; step.y = ny; }
    return step;
  }

  // Runs a card from where Tobbo is now. Returns {steps, reason, met, got, now}. A step that is blocked ends the card ("edge" or
  // "bump"), and Tobbo stays on the last square. meets: stop on the seal's square. get: the "When I get a {gift}" card, which runs
  // as soon as Tobbo gets one (its steps have src "get"). You win and Game over end the card and the game (now.over).
  var OVER = { win: "won", "game-over": "lost" };
  function answers(b, now) { return b.ask.map(function (s, i) { return asks({ see: s, n: b.n[i] }, now); }); }      // Section 5: yes or no for each question
  function asks(b, now) {
    if (b.ask) return b.see === "not" ? !answers(b, now)[0] : answers(b, now)[b.see === "and" ? "every" : "some"](Boolean);
    return b.see === "lives" ? now.lives === b.n : now[b.see] > b.n;
  }
  // The squares with nothing on them, row by row: a new {gift} can come on any of these.
  function free(p, now) {
    var full = now.left.concat((p.things || []).map(function (t) { return t.at; }), p.tree ? [p.tree] : [], [[now.x, now.y], [now.sx, now.sy]]).map(String), out = [];
    for (var y = 0; y < p.rows; y++) for (var x = 0; x < p.cols; x++) if (full.indexOf(x + "," + y) < 0) out.push([x, y]);
    return out;
  }
  function runCard(p, start, program, meets, get) {
    var now = Object.assign({}, start), r = { steps: [], reason: core.flatten(program).length ? "" : "empty", met: false, got: false, now: now };
    function run(list, path, src) {                          // false: the card stops here
      return list.every(function (b, i) {
        var at = path + i;
        if (b.op === "repeat") {
          for (var k = 0; k < b.n; k++) if (!run(b.body, at + ".", src)) return false;
          return true;
        }
        if (b.op === "if") {
          var yes = asks(b, now);
          r.steps.push({ op: "if", path: at, src: src, see: b.see, n: b.n, yes: yes, ask: b.ask, parts: b.ask && answers(b, now) });
          return !yes || run(b.body, at + ".", src);
        }
        return one({ op: b.op, path: at }, src);
      });
    }
    function one(b, src) {
      var step = move(p, now.x, now.y, b, p.pip), moved = step.x !== now.x || step.y !== now.y;
      step.src = src;
      r.steps.push(step);
      if (step.fail) { r.reason = step.fail; return false; }
      if (b.op === "score-up") step.score = ++now.score;
      if (b.op === "lose-life") step.lives = now.lives = Math.max(0, now.lives - 1);
      if (b.op === "roll") { now.ds = next(now.ds); step.dice = now.dice = now.ds % 6 + 1; }
      if (b.op === "new-gift") {
        var at = free(p, now);
        if (at.length) { now.gs = next(now.gs); step.gift = at[now.gs % at.length]; now.left = now.left.concat([step.gift]); }
      }
      if (OVER[b.op]) { step.over = now.over = OVER[b.op]; return false; }
      now.x = step.x; now.y = step.y;
      if (!moved) return true;
      step.pick = now.left.some(function (a) { return a[0] === now.x && a[1] === now.y; });
      if (step.pick) {
        now.left = now.left.filter(function (a) { return a[0] !== now.x || a[1] !== now.y; });
        r.got = true;
        if (get && !run(get, "", "get")) return false;
      }
      r.met = !!meets && now.x === now.sx && now.y === now.sy;
      return !r.met;
    }
    run(program, "");
    return r;
  }

  // One tap runs one card. meet: the "When we meet" card, if the game has one. When they meet, "at" is the game just before
  // that card and "then" is what the card did.
  function met(p, r, meet, get) {
    if (r.met) { r.at = r.now; r.then = runCard(p, r.now, meet, false, get); r.now = r.then.now; }
    return r;
  }
  function tap(p, now, program, meet, get) { return met(p, runCard(p, now, program, !!meet, get), meet, get); }

  // One beat runs the next block of the seal's card.
  function beat(p, start, program, meet, get) {
    var now = Object.assign({}, start), ops = core.flatten(program), r = { steps: [], reason: "empty", met: false, now: now };
    if (!ops.length) return r;
    var step = move(p, now.sx, now.sy, ops[now.beat % ops.length], p.seal), moved = step.x !== now.sx || step.y !== now.sy;
    r.steps.push(step);
    r.reason = step.fail || "";
    now.beat++; now.sx = step.x; now.sy = step.y;
    r.met = !!meet && moved && now.x === now.sx && now.y === now.sy;
    return met(p, r, meet, get);
  }

  function winBlock(p) { return p.make ? !!p.wins : p.blocks.indexOf("win") >= 0; }
  function goal(p, now) { return winBlock(p) ? now.over === "won" : !now.over && !now.left.length && (!p.tree || now.x === p.tree[0] && now.y === p.tree[1]); }

  function same(a, b) { return a.x === b.x && a.y === b.y && a.sx === b.sx && a.sy === b.sy && (a.gs !== undefined || a.left.length === b.left.length); }
  function gifts(now) { return now.gs === undefined ? "" : now.left.map(String).sort().join(" "); }
  // What is not as it should be: "over" (the game ended, or did not), "wrong" (a square), "gift" (the ones on the snow, in a game with
  // random numbers), "score", "lives" or "dice". "" = all the same.
  // Where Tobbo stands does not matter when the game is over.
  function differs(a, b) {
    return a.over !== b.over ? "over" : !a.over && !same(a, b) ? "wrong" : !a.over && gifts(a) !== gifts(b) ? "gift" : a.score !== b.score ? "score" : a.lives !== b.lives ? "lives" :
      a.dice !== b.dice ? "dice" : "";
  }

  // All the test plays, up to the first tap or beat that goes wrong. Returns {ok, reason, src, play, at, want}: src is the card
  // to look at and want is the right square. An "own" card is always right, so the solution plays with the child's own card.
  function test(p, scripts) {
    var right = core.scriptsFromJSON(p.solution, p.events), own = p.own || [], bad = null;
    own.forEach(function (src) { right[src] = scripts[src]; if (!bad && !core.flatten(scripts[src]).length) bad = { ok: false, reason: "empty", src: src, play: -1, at: -1 }; });
    if (bad) return bad;
    function go(now, src, cards) { return (src === "beat" ? beat : tap)(p, now, cards[src] || [], cards.meet, cards.get); }
    // The card to look at: the get card when it ran and the card that was tapped (or the meeting) is as it should be.
    function blame(src, ran) { return ran.got && scripts.get && JSON.stringify(scripts[src]) === JSON.stringify(right[src]) ? "get" : src; }
    for (var i = 0; i < p.plays.length; i++) {
      var seed = p.seeds && p.seeds[i], a = begin(p, seed), b = begin(p, seed);
      for (var k = 0; k < p.plays[i].length; k++) {
        var src = p.plays[i][k], r = go(a, src, scripts), w = go(b, src, right), end = w.at || w.now;
        var why = r.reason && !w.reason ? r.reason : differs(r.at || r.now, end) || (r.met !== w.met ? "wrong" : "");
        if (why) src = blame(src, r);
        else if (r.met) {
          why = r.then.reason && !w.then.reason ? r.then.reason : differs(r.now, w.now);
          if (why) { src = blame("meet", r.then); end = w.now; }
        }
        if (why) return { ok: false, reason: why, src: src, play: i, at: k, want: src === "beat" ? [end.sx, end.sy] : [end.x, end.y], end: end, have: r.now };
        a = r.now; b = w.now;
      }
    }
    return { ok: true, reason: "" };
  }

  var NAME = { "key-up": "the up button", "key-down": "the down button", "key-left": "the left button", "key-right": "the right button", "key-star": "the star button", beat: "the seal", meet: "the meeting", get: "the {gift}" };

  // ---------- Section 6: a game of the child's own (rules) ----------
  // The blocks for each card. A block in NEEDS is there only when the game has all of those parts.
  var PARTS = {
    get: ["score-up", "new-gift", "roll", "if-score", "if-dice", "if-and", "if-not", "win", "lose-life", "if-lives", "game-over"],
    meet: ["back-to-start", "score-up", "lose-life", "roll", "if-score", "if-dice", "if-not", "if-lives", "win", "game-over"],
    beat: ["up", "left", "right", "down", "repeat"],
    "key-star": ["up", "left", "right", "down", "roll", "if-score", "if-dice", "if-and", "score-up", "new-gift", "win", "lose-life", "if-lives", "game-over"]
  };
  var NEEDS = { "score-up": ["score"], "if-score": ["score"], "if-not": ["score"], "lose-life": ["lives"], "if-lives": ["lives"], roll: ["dice"], "if-dice": ["dice"], "if-and": ["score", "dice"], "if-or": ["score", "dice"] };
  function cardBlocks(p, src) {
    return (PARTS[src] || []).filter(function (op) { return (NEEDS[op] || []).every(function (part) { return p[part] !== undefined; }); });
  }
  function hasBlock(p, scripts, test) {      // the first open card with such a block, in its boxes too
    function any(list) { return list.some(function (b) { return test(b) || any(b.body || []); }); }
    return p.events.filter(function (src) { return any(scripts[src] || []); })[0] || "";
  }
  function uses(p, scripts, op) { return hasBlock(p, scripts, function (b) { return b.op === op; }); }

  // What is not finished in the code: {src, msg}, or null. Things that a search for a way to win cannot say clearly.
  function faults(p, scripts) {
    var empty = p.events.filter(function (src) { return src !== "get" && !core.flatten(scripts[src] || []).length; })[0];
    if (empty) return { src: empty, msg: "The card for " + NAME[empty] + " is empty. Put a block in it." };
    var box = hasBlock(p, scripts, function (b) { return b.body && !b.body.length; });
    if (box) return { src: box, msg: "Look at the card for " + NAME[box] + ". There is an empty box in it. Put a block inside." };
    if (p.score !== undefined && !uses(p, scripts, "score-up")) return { src: "get", msg: "Your game has a score, but nothing gives points. Use the Score +1 block." };
    if (p.dice !== undefined && !uses(p, scripts, "roll")) return { src: "get", msg: "Your game has a dice, but nobody rolls it. Use the Roll block." };
    var life = uses(p, scripts, "lose-life");
    if (p.lives !== undefined && !life) return { src: p.seal ? "meet" : "get", msg: "Your game has lives, but nothing takes one away. Use the Lose a life block." };
    if (life && !uses(p, scripts, "game-over")) return { src: life, msg: "What happens when there are 0 lives? Use If lives, and put Game over inside." };
    var more = uses(p, scripts, "new-gift");
    if (more && !p.wins) return { src: more, msg: "A new {gift} comes every time, so the game never ends. Use the You win block." };
    if (more && !core.canReach(Object.assign({}, p, { presents: free(p, begin(p, 0)) }))) return { src: more, msg: "A new {gift} can come where Tobbo can't go. Tap Change my game, and open the way." };
    if (!p.wins && !p.presents.length) return { src: "get", msg: "How does the player win? Use the You win block, or put a {gift} on the snow." };
    return null;
  }

  // Tobbo looks for a way to win: every tap and beat from every place, the best places first (more points, nearer to a {gift}).
  // Returns {ok, taps, seed, sure, best}. sure: every way was tried, so nobody can win. best: the most points anybody can get.
  var MOST_PLACES = 6000;
  function findWin(p, scripts, most) {
    var acts = p.events.filter(function (s) { return s !== "get" && s !== "meet"; }), luck = uses(p, scripts, "roll") || uses(p, scripts, "new-gift"), out = { ok: false, sure: true, best: 0 };
    var size = core.flatten(scripts.beat || []).length || 1, seeds = luck ? [11, 2024, 40961] : [0];
    for (var n = 0; n < seeds.length; n++) {
      var seen = {}, rows = {}, low = 0, count = 0, first = { now: begin(p, seeds[n]), far: 0, got: 0 };
      var add = function (node) {
        var w = node.now, near = w.left.reduce(function (d, a) { return Math.min(d, Math.abs(a[0] - w.x) + Math.abs(a[1] - w.y)); }, 20);
        var id = [w.x, w.y, w.sx, w.sy, (w.beat || 0) % size, Math.min(w.score || 0, 10), w.lives, w.dice, luck && w.ds, luck && w.gs, w.left.map(String).sort().join(" ")].join("|");
        if (seen[id]) return;
        seen[id] = true; count++;
        var at = Math.max(0, 400 + node.far + near - 12 * (node.got + (w.score || 0)));
        (rows[at] = rows[at] || []).push(node);
        low = Math.min(low, at);
      };
      add(first);
      while (count < (most || MOST_PLACES)) {
        while (low < 2000 && !(rows[low] && rows[low].length)) low++;
        if (low >= 2000) break;
        var node = rows[low].shift();
        for (var k = 0; k < acts.length; k++) {
          var r = (acts[k] === "beat" ? beat : tap)(p, node.now, scripts[acts[k]] || [], scripts.meet, scripts.get);
          var next = { now: r.now, far: node.far + 1, got: node.got + (r.got ? 1 : 0), from: node, act: acts[k] };
          out.best = Math.max(out.best, r.now.score || 0);
          if (goal(p, r.now)) {
            for (var taps = [], b = next; b.from; b = b.from) taps.unshift(b.act);
            return { ok: true, taps: taps, seed: seeds[n], sure: true, best: out.best };
          }
          if (!r.now.over) add(next);
        }
        low = 0;
      }
      if (low < 2000) out.sure = false;
    }
    if (luck) out.sure = false;
    return out;
  }

  var KEYS = ["key-up", "key-left", "key-right", "key-down", "key-star"];
  var RULES = { begin: begin, tap: tap, beat: beat, goal: goal, test: test, faults: faults, findWin: findWin, cardBlocks: cardBlocks };
  if (core) { module.exports = RULES; return; }

  // ---------- The game on the page ----------
  var ARROW = { "key-up": "up", "key-down": "down", "key-left": "left", "key-right": "right" };
  var SLOW = "computelounge-blocks-slower";                      // the Slower switch, remembered in this browser
  var KEYBOARD = { ArrowUp: "key-up", ArrowDown: "key-down", ArrowLeft: "key-left", ArrowRight: "key-right", s: "key-star", S: "key-star" };

  // K: the parts of js/blocks-course.js that a game uses (see the call at the end of that file).
  function install(K) {
    var P = K.Game.prototype, el = K.el, SOUND = K.SOUND, words = K.words;
    core = K.rules;
    RULES.core = core;

    // The picture of each button: on its card, on the buttons under the snow and on the test plays.
    KEYS.forEach(function (src) {
      K.SRC_NAME[src] = NAME[src];
      K.ART[src] = '<svg viewBox="0 0 60 60" aria-hidden="true" focusable="false"><rect x="3" y="3" width="54" height="54" rx="14" fill="#5b21b6" stroke="#c4b5fd" stroke-width="3"/>' +
        (ARROW[src] ? '<g fill="#fff" transform="translate(6 6) scale(.8)">' + K.BLOCK_ICON[ARROW[src]] + '</g>'
          : '<path d="M30 11 L35.5 23.5 L49 25 L39 34 L42 47.5 L30 40.5 L18 47.5 L21 34 L11 25 L24.5 23.5Z" fill="#facc15"/>') + '</svg>';
    });

    // The seal and its two cards, and the Back to start block.
    var SEAL = '<ellipse cx="50" cy="91" rx="34" ry="5" fill="rgba(0,40,80,.15)"/><path d="M24 70 Q6 74 6 88 Q20 92 32 84Z M76 70 Q94 74 94 88 Q80 92 68 84Z" fill="#475569"/>' +
      '<path d="M50 12 Q76 12 76 40 Q88 60 80 80 Q74 92 50 92 Q26 92 20 80 Q12 60 24 40 Q24 12 50 12Z" fill="#64748b" stroke="#334155" stroke-width="2.5"/>' +
      '<path d="M50 56 Q66 56 68 74 Q66 88 50 88 Q34 88 32 74 Q34 56 50 56Z" fill="#cbd5e1"/><circle cx="39" cy="33" r="5.5" fill="#0f172a"/><circle cx="61" cy="33" r="5.5" fill="#0f172a"/>' +
      '<circle cx="40.8" cy="31.2" r="1.8" fill="#fff"/><circle cx="62.8" cy="31.2" r="1.8" fill="#fff"/><ellipse cx="50" cy="47" rx="14" ry="9" fill="#e2e8f0"/><ellipse cx="50" cy="42.5" rx="5" ry="3.6" fill="#0f172a"/>' +
      '<path d="M50 46 V50 M44 52 Q50 56 56 52 M35 45 L22 42 M35 49 L22 51 M65 45 L78 42 M65 49 L78 51" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" fill="none"/>';
    K.ART.beat = '<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">' + SEAL + '</svg>';
    K.ART.meet = '<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false"><g transform="translate(40 26) scale(.6)">' + SEAL + '</g><g transform="translate(0 26) scale(.6)"><ellipse cx="50" cy="56" rx="38" ry="42" fill="#1f2937"/>' +
      '<ellipse cx="50" cy="66" rx="26" ry="29" fill="#fff"/><ellipse cx="50" cy="42" rx="28" ry="18" fill="#fff"/><circle cx="39" cy="40" r="5.5" fill="#1f2937"/><circle cx="61" cy="40" r="5.5" fill="#1f2937"/><path d="M42 50 H58 L50 61Z" fill="#f59e0b"/></g>' +
      '<path d="M50 4 V20 M34 8 L40 21 M66 8 L60 21" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/></svg>';
    K.SRC_NAME.beat = NAME.beat; K.SRC_NAME.meet = NAME.meet; K.SRC_NAME.get = NAME.get;
    Object.defineProperty(K.ART, "get", { get: function () { return K.ART[words("{gift}")]; } });      // the present or the fish, as on the snow
    K.BLOCK_ICON["back-to-start"] = '<path d="M12 8 V52" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path d="M20 30 L38 14 V24 H53 V36 H38 V46Z"/>';
    K.BLOCK_NAME["back-to-start"] = "Back to start";
    K.BLOCK_HELP["back-to-start"] = "Tobbo goes back to the first square. In the seal's card, the seal goes back to its first square.";
    // Section 4: a dice with 1 to 6 dots (0: not rolled yet, a question mark). face and dots are the two colours.
    var DOTS = { 0: "", 1: "c", 2: "ai", 3: "aci", 4: "agdi", 5: "agcdi", 6: "agbhdi" }, SPOT = { a: [18, 18], b: [18, 30], d: [18, 42], c: [30, 30], g: [42, 18], h: [42, 30], i: [42, 42] };
    function dice(n, face, dots) {
      return '<rect x="5" y="5" width="50" height="50" rx="11" ' + face + '/>' + DOTS[n].split("").map(function (s) { return '<circle cx="' + SPOT[s][0] + '" cy="' + SPOT[s][1] + '" r="5" fill="' + dots + '" stroke="none"/>'; }).join("");
    }
    // Section 3: the score, the lives and the end of the game.
    var STAR = 'M30 5 L37 22 L55 23 L41 35 L46 53 L30 43 L14 53 L19 35 L5 23 L23 22Z', HEART = 'M30 53 Q5 35 5 20 Q5 7 17 7 Q26 7 30 16 Q34 7 43 7 Q55 7 55 20 Q55 35 30 53Z';
    var ASK = '<path d="M7 19 Q7 6 18 6 Q29 6 29 16 Q29 23 20 27 L20 34" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><circle cx="20" cy="45" r="4.5"/>';
    // Section 5: two questions side by side (and, or), or one question with a line through it (not).
    function WORD(w) {
      return w === "not" ? '<g transform="translate(10 4)">' + ASK + '</g><path d="M10 52 L50 8" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>'
        : '<g transform="translate(-2 6) scale(.8)">' + ASK + '</g><g transform="translate(33 6) scale(.8)">' + ASK + '</g>' +
          (w === "and" ? '<path d="M29 18 V40 M18 29 H40" transform="translate(12 14) scale(.62)" stroke="currentColor" stroke-width="7" stroke-linecap="round"/>' : '<path d="M30 14 V46" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>');
    }
    [["score-up", "Score +1", "The score goes up by 1.", '<path d="M4 30 H24 M14 20 V40" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path transform="translate(24 12) scale(.6)" d="' + STAR + '"/>'],
     ["lose-life", "Lose a life", "The lives go down by 1.", '<path d="M4 30 H21" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path transform="translate(24 13) scale(.6)" d="' + HEART + '"/>'],
     ["win", "You win", "The game ends, and the player wins.", '<path d="M18 6 H42 V26 Q42 38 30 38 Q18 38 18 26Z"/><path d="M18 11 H8 Q8 25 20 27 M42 11 H52 Q52 25 40 27" stroke="currentColor" stroke-width="4.5" fill="none"/><rect x="26" y="36" width="8" height="10"/><rect x="16" y="45" width="28" height="8" rx="2"/>'],
     ["game-over", "Game over", "The game ends, and the player loses.", '<path d="M13 8 V54" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><path d="M16 9 Q29 3 36 10 Q44 15 53 10 V34 Q44 39 36 34 Q29 27 16 33Z"/>'],
     ["roll", "Roll", "Tobbo rolls the dice. It gives a number from 1 to 6. Nobody knows which one.", dice(5, 'fill="currentColor"', "var(--bc-dice, #6d28d9)")],
     ["if-dice", "If dice", "Tobbo looks at the dice. Is it more than the number? If yes, the blocks inside run.", ASK + '<g transform="translate(29 18) scale(.5)">' + dice(5, 'fill="currentColor"', "var(--bc-if, #0e7490)") + '</g>'],
     ["if-and", "If and", "Two questions in one block. Both answers must be yes. Then the blocks inside run. Tap the word to change it to or.", WORD("and")],
     ["if-or", "If or", "Two questions in one block. One yes is enough. Then the blocks inside run. Tap the word to change it to and.", WORD("or")],
     ["if-not", "If not", "Not turns the answer round. If the answer to the question is no, the blocks inside run.", WORD("not")],
     ["new-gift", "", "A new {gift} comes on the snow, on a random square. Random means that nobody knows where.", ""],
     ["if-score", "If score", "Tobbo looks at the score. Is it more than the number? If yes, the blocks inside run.", ASK + '<path transform="translate(29 18) scale(.5)" d="' + STAR + '"/>'],
     ["if-lives", "If lives", "Tobbo looks at the lives. Is it the same as the number? If yes, the blocks inside run.", ASK + '<path transform="translate(30 19) scale(.48)" d="' + HEART + '"/>']
    ].forEach(function (b) { K.BLOCK_NAME[b[0]] = b[1]; K.BLOCK_HELP[b[0]] = b[2]; K.BLOCK_ICON[b[0]] = b[3]; });
    Object.defineProperty(K.BLOCK_NAME, "new-gift", { get: function () { return words("New {gift}"); } });
    Object.defineProperty(K.BLOCK_ICON, "new-gift", { get: function () {      // a plus, and the present or the fish
      return '<path d="M13 16 V40 M1 28 H25" stroke="currentColor" stroke-width="7" stroke-linecap="round"/>' + (words("{gift}") === "fish" ? '<path d="M26 30 Q39 10 50 27 L60 17 V43 L50 33 Q39 50 26 30Z"/>'
        : '<path d="M30 20 H58 V29 H30Z M32 32 H42 V52 H32Z M46 32 H56 V52 H46Z"/><path d="M44 19 Q32 4 35 14 Q37 18 44 19 Q56 4 53 14 Q51 18 44 19Z" fill="none" stroke="currentColor" stroke-width="4"/>');
    } });
    function picture(shape, cls) { return '<svg class="' + cls + '" viewBox="0 0 60 60" aria-hidden="true" focusable="false"><path d="' + shape + '"/></svg>'; }
    var CARD = {
      get: { when: "When I get a {gift}", say: "When Tobbo gets a {gift}.", help: "Nobody taps this card. Each time Tobbo gets a {gift}, all of its blocks run." },
      beat: { when: "Each beat", say: "Each beat: the seal's card.", help: "Nobody taps this card. On each beat, the seal does the next block. After the last block, the card starts again." },
      meet: { when: "When we meet", say: "When Tobbo meets the seal.", help: "This card waits until Tobbo and the seal are on the same square. Then all of its blocks run." }
    };

    // Runs fn instead of the game's own function, on game puzzles only. fn gets the old function first.
    function wrap(name, fn) {
      var old = P[name];
      P[name] = function () {
        return this.game ? fn.apply(this, [old.bind(this)].concat([].slice.call(arguments))) : old.apply(this, arguments);
      };
    }

    // An if block with an empty box: the next block goes in it.
    function emptyBox(list) { return list.filter(function (b) { return b.op === "if" && !b.body.length; })[0] || null; }
    var load = P.load;
    P.load = function (i, quiet) {
      var g = this, p = g.data.puzzles[i];
      if (!g.pad) g.addPad();
      g.game = p.kind === "game";
      g.tested = ""; g.testsDone = 0; g.testing = false; g.next = "";
      load.call(g, i, quiet);
      g.stage.classList.toggle("bc-stage--game", g.game);
      g.root.classList.toggle("bc-app--game", g.game);
      g.root.classList.toggle("bc-app--numbers", p.score !== undefined || p.lives !== undefined || p.dice !== undefined);
      g.tests.hidden = g.pad.hidden = !g.game;
      if (!g.game) return;
      g.go.hidden = false;
      if (p.into) {
        g.current = p.into; g.program = g.scripts[p.into];
        g.target = emptyBox(g.program);
      }
      g.drawStrip();
    };

    // The test plays (above the snow) and the buttons (under it).
    P.addPad = function () {
      var g = this;
      g.tests = el("ul", "bc-tests");
      g.tests.setAttribute("aria-label", "Test plays");
      g.pad = el("div", "bc-pad");
      g.pad.setAttribute("role", "group");
      g.pad.setAttribute("aria-label", "Game buttons");
      g.hud = el("div", "bc-hud");                             // Section 3: the score and the lives
      g.hud.setAttribute("role", "status");
      g.stage.insertBefore(g.tests, g.board);
      g.stage.insertBefore(g.hud, g.board);
      g.stage.appendChild(g.pad);
      document.addEventListener("keydown", function (e) { g.onKey(e); });
    };

    // Arrow keys and S play the game while all of the snow is on screen; otherwise they scroll the page as usual.
    P.onKey = function (e) {
      var g = this, src = KEYBOARD[e.key], at = document.activeElement, r = g.board.getBoundingClientRect();
      if (!src || !g.game || !g.started || !g.overlay.hidden || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey && e.key !== "S") return;
      if (at && at !== document.body && !g.root.contains(at) || g.puzzle().events.indexOf(src) < 0 || r.top < 0 || r.bottom > window.innerHeight) return;
      e.preventDefault();
      if (!e.repeat || !g.running) g.fire(src);
    };

    // ---------- Section 3: the score and the lives ----------
    // changed: "score", "lives" or "dice", the one that just changed (it jumps).
    P.showHud = function (now, changed) {
      var g = this, p = g.puzzle(), html = "", hearts = "";
      g.hud.hidden = p.score === undefined && p.lives === undefined && p.dice === undefined;
      if (p.score !== undefined) html += '<span class="bc-hud-part" data-hud="score">' + picture(STAR, "bc-hud-star") + 'Score <strong>' + now.score + '</strong></span>';
      for (var i = 0; i < p.lives; i++) hearts += picture(HEART, "bc-hud-heart" + (i < now.lives ? "" : " is-gone"));
      if (hearts) html += '<span class="bc-hud-part" data-hud="lives">Lives <strong>' + now.lives + '</strong>' + hearts + '</span>';
      if (p.dice !== undefined) html += '<span class="bc-hud-part" data-hud="dice"><svg class="bc-hud-dice" viewBox="0 0 60 60" aria-hidden="true" focusable="false">' + dice(now.dice, 'class="bc-hud-face"', "#4c1d95") + '</svg>Dice <strong>' + (now.dice || "?") + '</strong></span>';
      g.hud.innerHTML = html;
      g.hud.classList.toggle("bc-hud--three", g.hud.children.length > 2);
      if (changed) g.hud.querySelector('[data-hud="' + changed + '"]').classList.add("is-pop");
    };
    wrap("point", function (old, where) {
      var part = this.hud.querySelector('[data-hud="' + where + '"]');
      this.hud.querySelectorAll(".bc-point").forEach(function (n) { n.classList.remove("bc-point"); });
      old(part ? "" : where);
      if (part) part.classList.add("bc-point");
    });
    // The question of an if block about a number: "more than 4" or "is 0", with buttons to change the number. Section 5: a block with two
    // questions has a row for each one, and the word between them ("and" or "or") is a button. The rows sit beside the block (CSS grid).
    P.askNumber = function (b, path) {
      if (!b.ask) return this.askRow(b, path);
      var g = this, box = el("div", "bc-ask-two");
      b.ask.forEach(function (see, i) {
        if (i) {
          var word = el("button", "bc-ask-word", b.see);
          word.type = "button";
          word.setAttribute("aria-label", "The word is " + b.see + ". Tap to change it to " + OTHER[b.see] + ".");
          word.addEventListener("click", function (e) {
            e.stopPropagation();
            if (g.running || g.lesson) return;
            b.see = OTHER[b.see];
            g.asked(b, path, ".bc-ask-word");
          });
          box.appendChild(word);
        }
        box.appendChild(g.askRow(b, path, i));
      });
      return box;
    };
    var OTHER = { and: "or", or: "and" };
    // A question was changed: the game starts again, and Tobbo says the new question. again: the button that keeps the focus.
    P.asked = function (b, path, again) {
      var g = this;
      SOUND.tap();
      g.placePip(g.puzzle().pip, true); g.keep(); g.drawStrip();
      g.tell("If " + question(b) + ".");
      again = g.strip.querySelector('[data-path="' + path + '"] ' + again);
      if (again) again.focus({ preventScroll: true });
    };
    // One question. i: which one, in a block with two.
    P.askRow = function (b, path, i) {
      var g = this, two = i !== undefined, q = two ? { see: b.ask[i], n: b.n[i] } : b, most = q.see === "score" ? 9 : 5, box = el("div", "bc-ask-num"), steps = el("span", "bc-loop-steps");
      function button(cls, html, label, n) {
        var btn = el("button", cls, html);
        btn.type = "button";
        btn.setAttribute("aria-label", label);
        btn.disabled = n < 0 || n > most;
        btn.addEventListener("click", function (e) {
          e.stopPropagation();
          if (g.running || g.lesson) return;
          if (two) b.n[i] = n; else b.n = n;
          g.asked(b, path, '[aria-label="' + label + '"]');
        });
        return btn;
      }
      var name = two ? " for the " + q.see : "";
      box.appendChild(button("bc-loop-count", '<span class="bc-loop-word">' + (two ? "<span>" + q.see + " </span>" : "") + (q.see === "lives" ? "is" : "more than") + '</span><span class="bc-loop-num">' + q.n + '</span>', "If " + question(q) + ". Tap to change the number.", q.n >= most ? 0 : q.n + 1));
      steps.appendChild(button("bc-loop-step", "&minus;", "Smaller number" + name, q.n - 1));
      steps.appendChild(button("bc-loop-step", "+", "Bigger number" + name, q.n + 1));
      box.appendChild(steps);
      return box;
    };
    function question(b) {
      if (b.ask) return b.ask.map(function (s, i) { return question({ see: s, n: b.n[i] }).replace(" is ", b.see === "not" ? " is not " : " is "); }).join(" " + b.see + " ");
      return b.see === "lives" ? "the number of lives is " + b.n : "the " + b.see + " is more than " + b.n;
    }
    // The answer of an if block, on its box while it is lit.
    wrap("light", function (old, step) {
      this.strip.querySelectorAll("[data-answer]").forEach(function (n) { n.removeAttribute("data-answer"); });
      old(step);
      var box = step && step.yes !== undefined && this.strip.querySelector('.bc-loop[data-path="' + step.path + '"]');
      if (box) box.setAttribute("data-answer", step.yes ? "Yes" : "No");
      if (box && step.parts) step.parts.forEach(function (yes, i) { box.querySelectorAll(":scope > .bc-loop-head .bc-ask-num")[i].setAttribute("data-answer", yes ? "Yes" : "No"); });
    });
    // The blocks of Sections 3 and 4 on screen. Returns what Tobbo says about the step in a lesson, or "" for a block of the other sections.
    P.showNumber = function (step) {
      var g = this;
      if (step.op === "if") {
        (step.yes ? SOUND.yes : SOUND.no)();
        if (step.ask) return step.ask.map(function (s, i) { return s.replace(/^./, function (c) { return c.toUpperCase(); }) + (s === "lives" ? " " : " more than ") + step.n[i] + "? " + (step.parts[i] ? "Yes. " : "No. "); }).join("") +
          { and: "And needs two times yes: ", or: "Or needs only one yes: ", not: "Not turns it round: " }[step.see] + (step.yes ? "yes!" : "no.");
        return (step.see === "lives" ? "Is the number of lives " : "Is the " + step.see + " more than ") + step.n + "? " + (step.yes ? "Yes!" : "No.");
      }
      if (step.score !== undefined) { SOUND.yes(); g.showHud(Object.assign({}, g.shownNow, step), "score"); }
      else if (step.lives !== undefined) { SOUND.no(); g.showHud(Object.assign({}, g.shownNow, step), "lives"); }
      else if (step.over) {
        (step.over === "won" ? SOUND.pick : SOUND.oops)();
        var end = el("span", "bc-end" + (step.over === "won" ? " is-won" : ""), step.over === "won" ? "You win!" : "Game over");
        end.setAttribute("aria-hidden", "true");
        g.board.appendChild(end);
      } else if (step.dice !== undefined) {
        SOUND.jump(); g.showHud(Object.assign({}, g.shownNow, step), "dice"); g.shownNow.dice = step.dice;
        return "Roll! The dice says " + step.dice + ".";
      } else if (step.op === "new-gift") {
        if (!step.gift) return K.BLOCK_NAME[step.op] + ".";
        var cell = g.cells[step.gift.join(",")], there = cell.querySelector(".bc-thing--gift");      // one that was taken here can come back
        SOUND.pick();
        if (there) there.classList.remove("is-taken");
        else cell.appendChild(el("div", "bc-thing bc-thing--gift bc-new-gift", K.ART.get));
      } else return "";
      ["score", "lives"].forEach(function (k) { if (step[k] !== undefined) g.shownNow[k] = step[k]; });
      return K.BLOCK_NAME[step.op] + (step.over ? "!" : ".");
    };

    wrap("drawBoard", function (old) {
      old();
      var g = this, p = g.puzzle();
      g.pad.innerHTML = "";
      g.seal = null;
      if (p.seal) {
        g.seal = el("div", "bc-seal", K.ART.beat);
        g.board.insertBefore(g.seal, g.pip);
        g.placeSeal(p.seal, true);
      }
      KEYS.forEach(function (src) {
        if (p.events.indexOf(src) < 0) return;
        var b = el("button", "bc-key bc-" + src, K.ART[src]);
        b.type = "button";
        b.setAttribute("aria-label", NAME[src].replace("the ", "").replace(/^./, function (c) { return c.toUpperCase(); }));
        b.disabled = !!g.lesson && src !== g.childTaps;      // a lesson: only the button the child is asked to tap
        b.addEventListener("click", function () { g.fire(src); });
        g.srcEl[src] = b;
        g.pad.appendChild(b);
      });
      if (p.events.indexOf("beat") >= 0 && (!g.lesson || g.childTaps === "beat")) g.addTime();
      if (g.lesson) return;
      var home = el("button", "bc-small-button bc-pad-home", "Back to start");
      home.type = "button";
      home.addEventListener("click", function () { if (g.running) return; SOUND.tap(); g.placePip(p.pip, true); });
      g.pad.appendChild(home);
      g.pad.appendChild(el("p", "bc-pad-keys", p.events.indexOf("key-star") < 0 ? "You can use the arrow keys too." : "You can use the arrow keys too. The S key is the star."));
    });

    // Tobbo back at the start: the game starts again too.
    wrap("placePip", function (old, at, instant) {
      old(at, instant);
      if (!instant) return;
      this.now = begin(this.puzzle(), this.lesson ? this.stepSeed : undefined);
      this.atGoal = false;
      this.setBeat(false);
      if (this.seal && this.puzzle().seal) this.placeSeal(this.puzzle().seal, true);
      this.shownNow = { score: this.now.score, lives: this.now.lives, dice: this.now.dice };
      this.showHud(this.now);
      this.board.querySelectorAll(".bc-want, .bc-end, .bc-new-gift").forEach(function (n) { n.remove(); });
    });

    // ---------- The seal and the beat ----------
    P.placeSeal = function (at, instant) {
      var g = this;
      g.seal.classList.toggle("bc-no-move", !!instant);
      g.seal.style.setProperty("--x", at[0]); g.seal.style.setProperty("--y", at[1]);
      if (instant) { void g.seal.offsetWidth; g.seal.classList.remove("bc-no-move"); }
      g.together();
    };
    // On the same square they stand beside each other, so both can be seen.
    P.together = function () {
      var g = this, s = g.seal && g.seal.style, t = g.pip.style;
      g.board.classList.toggle("bc-together", !!s && ["--x", "--y"].every(function (v) { return +s.getPropertyValue(v) === +t.getPropertyValue(v); }));
    };
    // Start / Pause and Slower, under the buttons.
    P.addTime = function () {
      var g = this, box = el("div", "bc-pad-time"), start = el("button", "bc-small-button bc-pad-beat"), slow = el("button", "bc-small-button bc-pad-slow", "Slower");
      start.type = slow.type = "button";
      g.srcEl.beat = start;
      box.appendChild(start);
      g.pad.appendChild(box);
      g.setBeat(false);
      if (g.lesson) { start.addEventListener("click", function () { g.fire("beat"); }); return; }
      start.addEventListener("click", function () {
        if (g.testing) return;
        K.unlockAudio(); SOUND.tap();
        if (!g.beating && !core.flatten(g.scripts.beat).length) { g.pick("beat"); g.tell("The card for the seal is empty. Put a block in it."); return; }
        if (!g.beating && g.atGoal) g.placePip(g.puzzle().pip, true);
        g.setBeat(!g.beating);
      });
      slow.setAttribute("aria-pressed", String(g.isSlow()));
      slow.addEventListener("click", function () {
        g.slow = !g.isSlow();
        try { localStorage.setItem(SLOW, g.slow ? "1" : ""); } catch (e) { /* storage blocked: this page only */ }
        slow.setAttribute("aria-pressed", String(g.slow));
        SOUND.tap();
        if (g.beating) g.setBeat(true);
      });
      box.appendChild(slow);
    };
    P.isSlow = function () {
      if (this.slow === undefined) try { this.slow = localStorage.getItem(SLOW) === "1"; } catch (e) { this.slow = false; }
      return this.slow;
    };
    P.setBeat = function (on) {
      var g = this, b = g.srcEl && g.srcEl.beat;
      clearTimeout(g.beatTimer);
      g.beating = on;
      if (b) b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + (on ? "M6 4h4v16H6zM14 4h4v16h-4z" : "M7 4l13 8-13 8z") + '" fill="currentColor"/></svg><span>' + (on ? "Pause" : "Start") + '</span>';
      if (on) g.beatTimer = setTimeout(function () { g.tick(); }, g.isSlow() ? 2000 : 1000);
    };
    // The next beat of a game the child is playing. It waits for a card that is still running, and stops when nobody can see it.
    P.tick = function () {
      var g = this, id = g.runId;
      if (g.lesson || document.hidden || !g.overlay.hidden) { g.setBeat(false); return; }
      if (g.running) { g.beatTimer = setTimeout(function () { g.tick(); }, 60); return; }
      g.setBeat(true);
      var step = g.beatStep();
      if (!step.r.met) return;
      g.running = true;
      step.done.then(function () {
        if (id !== g.runId) return;
        g.running = false;
        if (g.now.over) { g.ended(); return; }
        g.fireNext();
      });
    };
    // One beat on screen: the next block of the seal's card lights up and the seal does it. Then the meeting, if there is one.
    P.beatStep = function (say) {
      var g = this, id = g.runId, r = beat(g.puzzle(), g.now, g.scripts.beat || [], g.scripts.meet, g.scripts.get), step = r.steps[0], done = Promise.resolve();
      g.now = r.now;
      if (step) {
        g.light({ path: "beat." + step.path });
        if (step.fail) {
          g.placeSeal([step.x + (step.tx - step.x) * 0.3, step.y + (step.ty - step.y) * 0.3]);
          done = g.pause(200).then(function () { if (id === g.runId) g.placeSeal([step.x, step.y]); });
        } else g.placeSeal([step.x, step.y]);
        if (say) { say += " " + K.BLOCK_NAME[step.op] + "."; g.lessonTell(say); done = g.read(say); }
      }
      if (r.met) done = done.then(function () { return g.pause(350); }).then(function () { if (id === g.runId) return g.showMeeting(r, 380); });
      return { r: r, done: done };
    };
    P.showMeeting = function (r, ms) {
      var g = this, id = g.runId, first = Promise.resolve();
      if (g.lesson) { g.lessonTell("They meet!"); first = g.read("They meet!"); }
      return first.then(function () { if (id === g.runId) return g.showSteps("meet", r.then.steps, ms, !!g.lesson); });
    };
    // The new cards say when they run. The ready cards are small, side by side under the others, and cannot be changed.
    wrap("drawEvents", function (old, draw) {
      old(draw);
      var g = this, ready = !g.lesson && g.puzzle().ready, row = el("div", "bc-ready-cards", '<p class="bc-ready-title">These cards are ready</p>');
      if (ready) {
        ready.forEach(function (src) {
          var card = g.strip.querySelector('.bc-event[data-src="' + src + '"]');
          card.setAttribute("inert", "");
          row.appendChild(card);
        });
        g.strip.appendChild(row);
      }
      ["beat", "meet", "get"].forEach(function (src) {
        var head = g.strip.querySelector('[data-src="' + src + '"] .bc-event-head');
        if (!head) return;
        head.querySelector(".bc-event-when").textContent = words(CARD[src].when);
        head.setAttribute("aria-label", words(CARD[src].say) + " Tap to put blocks here.");
      });
    });
    wrap("drawPeek", function (old) {
      old();
      this.peek.textContent = this.peek.textContent.replace("when the seal is tapped", "on each beat, the seal does the next of").replace("when the meeting is tapped", "when Tobbo meets the seal").replace(/when the (present|fish) is tapped/, "when Tobbo gets a $1");
    });
    wrap("describe", function (old) {
      var s = this.puzzle().seal;
      return old() + (s ? " A seal is at row " + (s[1] + 1) + ", square " + (s[0] + 1) + "." : "") + (this.puzzle().score === undefined ? "" : " The score starts at " + this.puzzle().score + ".") +
        (this.puzzle().lives === undefined ? "" : " The player has " + this.puzzle().lives + " lives.") +
        (this.puzzle().dice === undefined ? "" : " There is a dice.");
    });

    P.isTested = function () { return !!this.tested && this.tested === JSON.stringify(this.scripts); };
    wrap("drawStrip", function (old) {
      var g = this, p = g.puzzle();
      if (!g.lesson) (p.ready || []).forEach(function (src) { g.scripts[src] = core.fromJSON(p.start[src]); });      // the bin does not empty the ready cards
      old();
      if (!this.isTested()) this.testsDone = 0;               // the code changed: test it again
      this.root.classList.toggle("is-your-turn", !this.lesson && this.isTested());
      this.drawTests(-1);
      var code = JSON.stringify(this.scripts);               // new code in a game with a seal: the game starts again
      if (this.seal && !this.lesson && !this.running && this.played !== code) this.placePip(this.puzzle().pip, true);
      this.played = code;
    });
    P.drawTests = function (current) {
      var g = this;
      g.tests.innerHTML = "";
      g.tests.hidden = !!g.lesson;
      if (g.lesson) return;
      g.puzzle().plays.forEach(function (taps, i) {
        var li = el("li", "bc-test" + (i === current ? " is-current" : "") + (i < g.testsDone ? " is-done" : ""),
          '<span class="visually-hidden">Test ' + (i + 1) + ": tap " + taps.map(function (s) { return s === "beat" ? "wait one beat" : NAME[s].replace(/^the | button$/g, ""); }).join(", ") + (i < g.testsDone ? ". It works." : ".") + '</span>' +
          '<span aria-hidden="true">Test ' + (i + 1) + '</span><span class="bc-test-taps" aria-hidden="true">' + taps.map(function (s, k) {
            if (s !== "beat") return K.ART[s];
            for (var n = 0; taps[k + n] === "beat";) n++;       // beats one after the other: one seal and how many
            return taps[k - 1] === "beat" ? "" : K.ART.beat + (n > 1 ? "<span>&times;" + n + "</span>" : "");
          }).join("") + '</span>' +
          '<span class="bc-map-tick" aria-hidden="true">&#10003;</span>');
        g.tests.appendChild(li);
      });
    };

    // A full card says so (the other courses only make a sound).
    wrap("add", function (old, op) {
      if (!this.running && core.countBlocks(this.program) >= this.data.max_blocks) { SOUND.oops(); this.tell("This card is full. " + this.data.max_blocks + " blocks is the most."); return; }
      old(op);
    });

    // One tap on screen: the button goes down, its card lights up and Tobbo does the blocks. ms: time for each block.
    P.tapKey = function (src, ms, say) {
      var g = this, id = g.runId, r = tap(g.puzzle(), g.now, g.scripts[src] || [], g.scripts.meet, g.scripts.get), key = g.srcEl[src];
      g.now = r.now;
      key.classList.add("is-down");
      return g.showSteps(src, r.steps, ms, say).then(function () {
        if (r.met && id === g.runId) return g.showMeeting(r, ms);
      }).then(function () {
        key.classList.remove("is-down");
        if (id === g.runId) g.light(null);
        return r;
      });
    };
    // Tobbo does the steps of one card.
    P.showSteps = function (src, steps, ms, say) {
      var g = this, id = g.runId, chain = Promise.resolve();
      steps.forEach(function (step) {
        chain = chain.then(function () {
          if (id !== g.runId) return;
          g.light({ path: (step.src || src) + "." + step.path, yes: step.yes, parts: step.parts });
          var told = null, number = g.showNumber(step);
          if (number) {                                      // the score, the lives, a question or the end
            if (!g.lesson) return g.pause(Math.max(ms, 380));
            g.lessonTell(number);
            return g.read(number);
          }
          if (say || step.src && g.lesson) { g.lessonTell(K.BLOCK_NAME[step.op] + "."); told = g.read(K.BLOCK_NAME[step.op] + "."); }
          if (core.ACTION[step.op]) return g.act(step.op);
          if (step.fail) {                                   // blocked: a little bump, then back to the square
            g.pip.style.setProperty("--x", step.x + (step.tx - step.x) * 0.3);
            g.pip.style.setProperty("--y", step.y + (step.ty - step.y) * 0.3);
            return g.pause(200).then(function () { if (id === g.runId) { g.pip.style.setProperty("--x", step.x); g.pip.style.setProperty("--y", step.y); } });
          }
          g.pip.style.setProperty("--x", step.x); g.pip.style.setProperty("--y", step.y); SOUND[step.op === "back-to-start" ? "jump" : "step"]();
          g.together();
          if (step.pick) {
            g.cells[step.x + "," + step.y].querySelector(".bc-thing--gift").classList.add("is-taken");
            setTimeout(SOUND.pick, 150);
          }
          return told || g.pause(ms);
        });
      });
      return chain;
    };

    // The child taps a button (or presses its key). One more tap can wait while Tobbo is still moving.
    wrap("fire", function (old, src) {
      var g = this, p = g.puzzle();
      if (g.lesson) { old(src); return; }
      K.unlockAudio();
      if (g.testing || p.events.indexOf(src) < 0) return;
      if (g.running) { g.next = src; return; }
      if (!core.flatten(g.scripts[src]).length) {
        SOUND.oops();
        g.current = src; g.program = g.scripts[src]; g.target = null; g.drawStrip();
        g.tell("The card for " + NAME[src] + " is empty. Put a block in it.");
        return;
      }
      if (g.atGoal) g.placePip(p.pip, true);
      g.running = true;
      SOUND.tap();
      if (!g.beating && core.flatten(g.scripts.beat || []).length) g.setBeat(true);      // the first tap starts the beat
      var id = g.runId;
      g.tapKey(src, 240).then(function (r) {
        if (id !== g.runId) return;
        g.running = false;
        if (goal(p, g.now)) { g.next = ""; g.reached(p); return; }
        if (g.now.over) { g.ended(); return; }
        if (r.reason) SOUND.oops();
        else if (r.got && winBlock(p) && !g.now.left.length && p.events.indexOf("key-star") < 0) g.tell("Every {gift} is gone, but the game goes on! Look at your code again.");
        g.fireNext();
      });
    });
    P.fireNext = function () {
      var next = this.next;
      this.next = "";
      if (next) this.fire(next);
    };

    // Section 3: You win or Game over ended the game the child is playing. The next tap starts it again.
    P.ended = function () {
      var g = this;
      g.next = "";
      g.setBeat(false);
      if (goal(g.puzzle(), g.now)) { g.reached(g.puzzle()); return; }
      g.atGoal = true;
      g.tell("Game over! Tap a button to play again.");
    };
    P.reached = function (p) {
      var g = this, id = g.runId;
      g.setBeat(false);
      if (!g.isTested()) {
        g.atGoal = true;
        SOUND.pick();
        g.tell("You got to the end! Now tap Go, so Tobbo can test every button.");
        return;
      }
      g.running = true;
      g.pip.classList.add("bc-happy");
      SOUND.win();
      g.tell(p.win);
      K.wait(1600).then(function () {
        if (id !== g.runId) return;
        g.pip.classList.remove("bc-happy");
        g.running = false;
        var own = p.own || [];
        g.solved(g.shown ? 1 : core.eventStars(Object.assign({}, p, { events: p.events.filter(function (s) { return own.indexOf(s) < 0; }) }), g.scripts));
      });
    };

    // Go scrolls to Tobbo's words when the words, the snow and the buttons fit on the screen together (else to the snow, as in the other courses).
    wrap("showBoard", function (old) {
      var g = this, css = getComputedStyle(document.documentElement), top = g.top.getBoundingClientRect().top, bottom = g.stage.getBoundingClientRect().bottom;
      var head = (parseFloat(css.getPropertyValue("--brand-h")) || 0) + (parseFloat(css.getPropertyValue("--nav-h")) || 0) + 8;
      if (bottom - top > window.innerHeight - head) { old(); return; }
      if (top < head || bottom > window.innerHeight) window.scrollTo({ top: window.pageYOffset + top - head, behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    });

    // Go: Tobbo plays every test, then it is the child's turn.
    wrap("run", function () {
      var g = this, p = g.puzzle();
      if (g.running) return;
      K.unlockAudio();
      var result = test(p, g.scripts), id = ++g.runId;
      if (result.play < 0) { SOUND.oops(); g.pick(result.src); g.tell("The card for " + NAME[result.src] + " is empty. Put any blocks you like in it."); return; }
      if (!p.events.some(function (s) { return core.flatten(g.scripts[s]).length; })) { SOUND.oops(); g.tell("Put some blocks in the cards first."); return; }
      g.running = g.testing = true;
      g.tested = ""; g.testsDone = 0;
      g.root.classList.remove("is-your-turn");
      g.root.classList.add("is-running");
      g.showBoard();
      var chain = Promise.resolve();
      function then(fn) { chain = chain.then(function () { if (id === g.runId) return fn(); }); }
      p.plays.some(function (taps, i) {
        then(function () { g.placePip(p.pip, true); if (p.seeds) g.now = begin(p, p.seeds[i]); g.drawTests(i); g.tell("Test " + (i + 1) + ". Watch the buttons."); return g.pause(1300); });
        taps.some(function (src, k) {
          then(function () { if (src === "beat") return g.beatStep().done.then(function () { return g.pause(430); }); SOUND.tap(); return g.tapKey(src, 380); });
          if (result.play === i && result.at === k) { then(function () { return g.testFailed(p, result); }); return true; }
          then(function () { return g.pause(220); });
        });
        if (result.play === i) return true;
        then(function () { g.testsDone = i + 1; g.drawTests(i); SOUND.pick(); return g.pause(700); });
      });
      if (result.ok) then(function () {
        g.running = g.testing = false;
        g.root.classList.remove("is-running");
        g.tested = JSON.stringify(g.scripts);
        g.placePip(p.pip, true);
        g.drawStrip();
        g.tell("Your game works! Now you play. " + p.play);
      });
    });

    var WHY = { empty: "but its card is empty", edge: "but Tobbo can't go that way", bump: "but something is in the way", wrong: "but Tobbo went to the wrong square" };
    var SEAL_WHY = { empty: "did not move. Its card is empty", edge: "can't go that way", bump: "bumped into something", wrong: "went to the wrong square" };
    P.testFailed = function (p, result) {
      var g = this, id = g.runId, card = g.strip.querySelector('[data-src="' + result.src + '"]');
      var cell = g.cells[result.want.join(",")], end = result.end, part = g.hud.querySelector('[data-hud="' + result.reason + '"]');
      var lead = { meet: "Tobbo met the seal", get: "Tobbo got a {gift}", beat: "The seal moved" }[result.src] || "I tapped " + NAME[result.src];
      var number = { score: "but the score is wrong. It should be " + end.score + ".", lives: "but the number of lives is wrong. It should be " + end.lives + ".",
        dice: "but the dice is wrong. It should say " + end.dice + ". Roll it one time.",
        gift: result.have.left.length < end.left.length ? "but no new {gift} came." : result.have.left.length > end.left.length ? "but too many new ones came. There should be only 1." : "but the new {gift} is on the wrong square.",
        over: end.over ? "but the game did not end. It should say " + (end.over === "won" ? "You win." : "Game over.") : "but the game ended too early." }[result.reason];
      var msg = number ? "Oops! " + lead + ", " + number : (result.src === "beat" ? "Oops! The seal " + SEAL_WHY[result.reason] : "Oops! " + lead + ", " + WHY[result.reason]) +
        ". Look for the green ring. " + (result.src === "beat" ? "The seal" : "Tobbo") + " should be there.";
      if (part) part.classList.add("is-wrong");
      if (!number) {
        var ring = el("span", "bc-look is-yes bc-want");
        ring.setAttribute("aria-hidden", "true");
        cell.appendChild(ring);
      }
      SOUND.oops();
      g.tell(msg);
      g.pip.classList.add("bc-oops");
      card.classList.add("bc-card-wrong");
      return g.read(msg).then(function () {
        if (id !== g.runId) return;
        g.running = g.testing = false;
        g.pip.classList.remove("bc-oops");
        card.classList.remove("bc-card-wrong");
        g.root.classList.remove("is-running");
        g.placePip(p.pip, true);
        g.pick(result.src);                                  // new blocks go into the card that went wrong
        if (p.seeds || p.ask) { g.target = emptyBox(g.program); g.drawStrip(); }
      });
    };

    wrap("stop", function (old) {
      if (!this.running) return;
      this.testing = false; this.next = "";
      this.strip.querySelectorAll(".bc-card-wrong").forEach(function (n) { n.classList.remove("bc-card-wrong"); });
      this.pad.querySelectorAll(".is-down").forEach(function (n) { n.classList.remove("is-down"); });
      old();
      this.drawStrip();
    });

    // ---------- Hints: the idea, then the card and block to look at, then the whole plan ----------
    function blockOf(b) { return b.op === "if" ? "if-" + b.see : b.op; }      // the block among the blocks to choose from
    function nextStep(have, want) {
      var k = 0;
      function word(b) { return b.see === "and" || b.see === "or"; }
      while (k < have.length && k < want.length && (K.sameKind(have[k], want[k]) || word(have[k]) && word(want[k]))) {
        if (want[k].body) {
          var inside = nextStep(have[k].body, want[k].body);
          var isIf = want[k].op === "if";
          if (inside.msg) return { msg: "Look inside the " + K.BLOCK_NAME[blockOf(want[k])] + " block. " + inside.msg, op: inside.op };
          if (want[k].ask && have[k].see !== want[k].see) return { msg: "One word in the question is not right. Tap the word " + have[k].see + " to change it to " + want[k].see + "." };
          var off = (want[k].ask || []).filter(function (s, i) { return have[k].n[i] !== want[k].n[i]; })[0];
          if (off) return { msg: "Look at the question about the " + off + ". Change its number to " + want[k].n[want[k].ask.indexOf(off)] + "." };
          if (!want[k].ask && have[k].n !== want[k].n) return { msg: isIf ? "The question is not right yet. Change its number to " + want[k].n + "." : "Change the Repeat number to " + want[k].n + "." };
        }
        k++;
      }
      if (k < have.length) return { msg: k < want.length ? "Block " + (k + 1) + " is not right. Tap it to take it away." : "There are too many blocks. Tap block " + (k + 1) + " to take it away." };
      if (k < want.length) return { msg: (k ? "Next, use the " : "Start with the ") + K.BLOCK_NAME[blockOf(want[k])] + " block.", op: blockOf(want[k]) };
      return {};
    }
    wrap("hint", function () {
      var g = this, p = g.puzzle(), box = g.hintBox, result = test(p, g.scripts);
      SOUND.tap();
      if (g.running) return;
      box.innerHTML = "";
      function line(cls, text) { box.appendChild(el("p", cls, words(text))); }
      if (!g.tipped) {
        g.tipped = true;
        line("bc-hint-text", p.tip); line("bc-hint-small", "Still stuck? Tap Hint again.");
        g.tell(p.tip);
      } else if (result.ok) {
        line("bc-hint-text", g.isTested() ? "Your code works. " + p.play : "Your code works! Tap Go.");
        g.tell(box.textContent);
      } else if (g.hintLevel < 1) {
        g.hintLevel = 1;
        var step = result.play < 0 ? { msg: "Put any blocks you like in it." } : nextStep(g.scripts[result.src], core.fromJSON(p.solution[result.src]));
        g.current = result.src; g.program = g.scripts[result.src]; g.target = p.seeds || p.ask ? emptyBox(g.program) : null; g.drawStrip();
        var msg = "Look at the card for " + NAME[result.src] + ". " + (step.msg || "");
        line("bc-hint-text", msg);
        g.tell(msg);
        var btn = step.op && g.palette.querySelector(".bc-block--" + step.op);
        if (btn) { btn.classList.add("bc-hint-pulse"); setTimeout(function () { btn.classList.remove("bc-hint-pulse"); }, 3500); }
      } else {
        line("bc-hint-text", "Here is the plan:");
        var plan = p.events.filter(function (src) { return (p.ready || []).indexOf(src) < 0; }).map(function (src) {
          var list = core.fromJSON(p.solution[src]), row = el("div", "bc-hint-card", '<span class="bc-hint-key">' + K.ART[src] + '</span>');
          row.appendChild(K.hintChips(list));
          box.appendChild(row);
          return NAME[src] + ": " + K.planWords(list);
        });
        line("bc-hint-small", "If I show you the answer, you get 1 star.");
        var show = el("button", "bc-small-button bc-show-me", "Show me the answer");
        show.type = "button";
        show.addEventListener("click", function () { g.showAnswer(); });
        box.appendChild(show);
        g.tell("Here is the plan. " + plan.join(". ") + ".");
      }
      box.hidden = false;
      g.showHint();
    });
    wrap("showAnswer", function () {
      var g = this, p = g.puzzle();
      if (g.running) return;
      SOUND.tap();
      g.shown = true;
      g.scripts = core.scriptsFromJSON(p.solution, p.events);
      g.program = g.scripts[g.current];
      g.target = null;
      g.keep(); g.drawStrip();
      g.placePip(p.pip, true);
      g.hintBox.hidden = true; g.hintBox.innerHTML = "";
      g.tell("Here is one way. Tap Go to test it.");
    });

    // "What do these blocks do?": the cards come first.
    wrap("guide", function (old) {
      var g = this, list, li = el("li"), help = "The card waits. Each time the player taps that button, all the blocks in the card run, from first to last.";
      old();
      list = g.overlay.querySelector(".bc-guide");
      if (!list) return;
      var b = el("button", "bc-guide-row", '<span class="bc-guide-key" aria-hidden="true">' + K.ART[g.puzzle().events.filter(function (s) { return NAME[s] && !CARD[s]; })[0]] + '</span><span><strong>When I tap:</strong> ' + help + '</span>');
      b.type = "button";
      b.addEventListener("click", function () { K.speak("When I tap. " + help); });
      li.appendChild(b);
      list.insertBefore(li, list.firstChild);
      ["meet", "beat", "get"].forEach(function (src) {       // the cards that nobody taps
        if (g.puzzle().events.indexOf(src) < 0) return;
        var row = el("li"), c = CARD[src], t = el("button", "bc-guide-row", '<span class="bc-guide-key" aria-hidden="true">' + K.ART[src] + '</span><span><strong>' + words(c.when) + ':</strong> ' + words(c.help) + '</span>');
        t.type = "button";
        t.addEventListener("click", function () { K.speak(c.when + ". " + c.help); });
        row.appendChild(t);
        list.insertBefore(row, li.nextSibling);
      });
      g.root.style.minHeight = g.overlay.firstChild.offsetHeight + 72 + "px";
    });

    // ---------- "Watch Tobbo" lessons about buttons ----------
    wrap("lessonStep", function (old, n) {
      this.stepSeed = this.lesson.steps[n].seed;             // Section 4: a step can have its own start number, so another number or square comes
      old(n);
    });
    wrap("startLesson", function (old, i) {
      old(i);
      this.root.classList.add("bc-app--lesson-small");       // the snow, the buttons and the cards are on screen together
    });
    // "tap" in a lesson step is one button, or a list of taps and beats. Tobbo names the blocks of one tap, and counts the taps of a
    // list. The child's tap on Start ("beat") plays the seal's card once.
    wrap("tapCard", function (old, src) {
      var g = this, id = g.runId, many = Array.isArray(src), chain = Promise.resolve(), taps = 0, beats = 0;
      if (g.childTaps === "beat") {
        g.placePip(g.puzzle().pip, true);
        src = core.flatten(g.scripts.beat).map(function () { return "beat"; });
      } else
      if (g.childTaps) {
        if (g.now.gs !== undefined) lucky(g.now, Math.floor(Math.random() * 65536));      // Section 4: the child's own tap is really random
        if (g.now.over || tap(g.puzzle(), g.now, g.scripts[src], g.scripts.meet, g.scripts.get).reason) g.placePip(g.puzzle().pip, true);      // no room left: from the start again
        return g.tapKey(src, 400, true);
      }
      [].concat(src).forEach(function (s) {
        chain = chain.then(function () {
          if (id !== g.runId) return;
          if (s === "beat") return g.beatStep("Beat " + ++beats + ".").done;
          var msg = many ? "Tap " + ++taps + "." : "Tap " + NAME[s] + "!";
          SOUND.tap();
          g.srcEl[s].classList.add("is-down");
          g.lessonTell(msg);
          return g.read(msg).then(function () { if (id === g.runId) return g.tapKey(s, 500, !many); });
        });
      });
      return chain;
    });

    // ---------- Section 6: make a game ("make": "game") ----------
    // g.custom is the child's game: the puzzle with its own snow, parts and name. It is saved with the cards and stays after a win.
    function wrapMake(name, fn) {
      wrap(name, function (old) { return !this.lesson && this.data.puzzles[this.index].make ? fn.apply(this, arguments) : old.apply(null, [].slice.call(arguments, 1)); });
    }
    var SIZES = [["Small", 5, 4], ["Medium", 6, 5], ["Big", 7, 6]], MOST_GIFTS = 8, MOST_THINGS = 10;
    var TOOLS = [["gift", "{gift}", "Tap the snow to put a {gift} there."], ["snowman", "snowman", "Tap the snow. A snowman blocks the way."], ["ice", "hole", "Tap the snow. Nobody can walk on a hole in the ice."],
      ["seal", "seal", "Tap the snow. The seal starts there, and you write its code."], ["pip", "Tobbo", "Tap the square where Tobbo starts."]];
    var PART = [["score", "Score", "Count points"], ["lives", "Lives", "Start with 3"], ["dice", "Dice", "A lucky number"], ["star", "Star button", "It does what you want"]];
    var STEPS = [["Snow", ""], ["Parts", "Which parts does your game need? Tap the ones you want."], ["Name", "What is the name of your game?"]];
    var NAMES = [["Snowy", "Icy", "Frosty", "Speedy", "Sneaky", "Lucky", "Super"], ["Snow Dash", "Ice Quest", "Treasure Hunt", "Polar Race", "Penguin Run", "Snow Maze"]];
    var ARROWS = ["key-up", "key-left", "key-right", "key-down"];

    // The cards and blocks that go with the snow and the parts. Blocks of a part that is gone leave the code.
    P.shape = function () {
      var g = this, c = g.custom, p = g.data.puzzles[g.index];
      c.events = ["get"].concat(c.seal ? ["meet", "beat"] : [], c.star ? ["key-star"] : [], ARROWS);
      c.ready = p.make === "snow" ? c.events : p.make === "code" ? [] : ARROWS;
      function clean(list, can) {
        return list.filter(function (b) { return can.indexOf(b.op === "if" ? b.see === "or" ? "if-and" : "if-" + b.see : b.op) >= 0; }).map(function (b) { if (b.body) b.body = clean(b.body, can); return b; });
      }
      c.events.forEach(function (src) { g.scripts[src] = ARROWS.indexOf(src) >= 0 ? core.fromJSON([ARROW[src]]) : clean(g.scripts[src] || [], cardBlocks(c, src)); });
      if (c.events.indexOf(g.current) < 0) g.current = "get";
      g.program = g.scripts[g.current]; g.target = null;
    };
    wrap("restore", function (old, saved) { if (this.data.puzzles[this.index].make) this.mine = saved; else old(saved); });
    wrapMake("keep", function () {
      var g = this, c = g.custom, p = g.data.puzzles[g.index], s = K.store();
      if (!c || p.make === "code") return;
      s.code[p.id] = { ready: !g.making, scripts: g.scripts, game: { cols: c.cols, rows: c.rows, pip: c.pip, presents: c.presents, things: c.things, seal: c.seal, score: c.score, lives: c.lives, dice: c.dice, star: c.star, name: c.name } };
      K.save();
    });
    var open = P.load;
    P.load = function (i, quiet) {
      var g = this, p = g.data.puzzles[i];
      g.mine = null;
      open.call(g, i, quiet);
      g.root.classList.toggle("bc-app--make", !!p.make);
      g.root.classList.remove("bc-app--ready", "bc-app--gamecode");
      if (g.panel) g.panel.hidden = !p.make;
      g.remake.textContent = p.make ? "Change my game" : "Change my puzzle";
      if (!p.make) return;
      if (!g.panel) { g.panel = el("div", "bc-make"); g.maker.appendChild(g.panel); }
      var mine = p.make === "code" ? myGame(p) : g.mine || {};
      g.custom = Object.assign({ name: "", solve: p.say }, p, { presents: p.presents || [], things: p.things || [], seeds: [] }, JSON.parse(JSON.stringify(mine.game || {})));
      if (mine.game) ["seal", "score", "lives", "dice"].forEach(function (k) { if (mine.game[k] === undefined) delete g.custom[k]; });      // Tobbo's game may have parts that the child's game does not
      Object.keys(mine.scripts || {}).forEach(function (src) { g.scripts[src] = mine.scripts[src]; });
      g.shape();
      g.restart.hidden = true;
      g.root.classList.toggle("bc-app--ready", p.make === "snow");
      if (p.make === "code") { g.reveal = true; g.root.classList.add("bc-app--reveal", "bc-app--gamecode"); g.revealBox.hidden = false; g.code.querySelector(".bc-code-label").textContent = "Real code"; }
      g.setMaking(p.make !== "code" && !mine.ready);
      if (p.make === "code") { g.remake.hidden = true; g.quiz = []; g.drawReveal(); }
    };
    // The child's finished game from another puzzle, or nothing (then the page shows Tobbo's game).
    function myGame(p) {
      var mine = K.store().code[p.from];
      if (!mine || !mine.game || !mine.ready) return {};
      try {
        var c = Object.assign({}, p, { ready: [], events: ["get"].concat(mine.game.seal ? ["meet", "beat"] : [], mine.game.star ? ["key-star"] : [], ARROWS), score: undefined, lives: undefined, dice: undefined, seal: undefined, seeds: [] }, mine.game);
        c.wins = !!uses(c, mine.scripts, "win");
        return faults(c, mine.scripts) || !findWin(c, mine.scripts).ok ? {} : { game: mine.game, scripts: mine.scripts };
      } catch (e) { return {}; }
    }
    // The maker (true) or the code (false).
    P.setMaking = function (on) {
      var g = this;
      g.making = on; g.tested = "";
      g.root.classList.toggle("bc-app--making", on);
      g.maker.hidden = !on; g.code.hidden = on; g.remake.hidden = on;
      g.tool = "gift"; g.step = 0;
      g.shape(); g.drawBoard(); g.drawStrip();
      g.say.textContent = words(g.instruction());
      if (on) g.drawMaker();
    };
    wrapMake("startMaking", function () { this.setMaking(true); this.keep(); this.tell(this.custom.say); this.showWords(); });
    wrap("startLesson", function (old, i) {
      old(i);
      this.making = false;
      this.maker.hidden = this.remake.hidden = true;
      this.root.classList.remove("bc-app--making");
    });
    wrapMake("tapPip", function () { if (this.making) this.place(this.custom.pip[0], this.custom.pip[1]); });

    // The three steps of the maker: the snow, the parts and the name.
    P.drawMaker = function () {
      var g = this, c = g.custom, box = g.panel, tabs = el("div", "bc-make-steps"), body = el("div", "bc-make-body bc-make-body--" + g.step);
      box.innerHTML = "";
      g.root.classList.toggle("bc-app--no-snow", g.step > 0);
      function button(cls, html, on, fn) {
        var b = el("button", cls + (on ? " is-picked" : ""), html);
        b.type = "button";
        if (on !== undefined) b.setAttribute("aria-pressed", String(!!on));
        b.addEventListener("click", function () { K.unlockAudio(); SOUND.tap(); fn(b); });
        return b;
      }
      function goTo(n) { g.step = n; g.drawMaker(); g.tell(STEPS[n][1] || c.say); g.showWords(); }
      STEPS.forEach(function (s, n) { tabs.appendChild(button("bc-make-step", '<span class="bc-make-num">' + (n + 1) + '</span>' + s[0], n === g.step, function () { goTo(n); })); });
      if (g.step === 0) {
        var sizes = el("div", "bc-make-sizes"), tools = el("div", "bc-make-tools");
        SIZES.forEach(function (s) { sizes.appendChild(button("bc-make-size", s[0], c.cols === s[1], function () { g.resize(s[1], s[2]); })); });
        TOOLS.forEach(function (t) {
          tools.appendChild(button("bc-make-tool", (t[0] === "pip" ? g.pip.querySelector("svg").outerHTML : K.ART[{ gift: "get", seal: "beat" }[t[0]] || t[0]]) + '<span>' + words(t[1]) + '</span>', g.tool === t[0], function () { g.tool = t[0]; g.drawMaker(); g.tell(t[2]); }));
        });
        body.appendChild(sizes); body.appendChild(tools);
      } else if (g.step === 1) {
        PART.forEach(function (t) {
          var on = t[0] === "star" ? !!c.star : c[t[0]] !== undefined;
          var pic = { score: picture(STAR, "bc-hud-star"), lives: picture(HEART, "bc-hud-heart"), dice: '<svg class="bc-hud-dice" viewBox="0 0 60 60" aria-hidden="true">' + dice(5, 'class="bc-hud-face"', "#4c1d95") + '</svg>', star: K.ART["key-star"] }[t[0]];
          body.appendChild(button("bc-make-part", pic + '<span><strong>' + t[1] + '</strong>' + t[2] + '</span><span class="bc-map-tick" aria-hidden="true">&#10003;</span>', on, function () {
            c[t[0]] = on ? undefined : { score: 0, lives: 3, dice: 0, star: true }[t[0]];
            g.shape(); g.keep(); g.drawBoard(); g.drawMaker();
          }));
        });
      } else {
        var name = el("input", "bc-make-name");
        name.type = "text"; name.maxLength = 24; name.value = c.name; name.placeholder = "My game";
        name.setAttribute("aria-label", "The name of your game"); name.autocomplete = "off";
        name.addEventListener("input", function () { c.name = name.value; g.keep(); g.drawTests(); });
        body.appendChild(name);
        body.appendChild(button("bc-small-button", "Pick a name for me", undefined, function () {
          c.name = NAMES.map(function (list) { return list[Math.floor(Math.random() * list.length)]; }).join(" ");
          name.value = c.name; g.keep(); g.drawTests(); g.tell(c.name + "!");
        }));
      }
      var last = c.make === "snow" || g.step > 1;
      if (c.make !== "snow") box.appendChild(tabs);
      box.appendChild(body);
      box.appendChild(button("bc-big-button bc-make-next", last ? "Ready" : "Next", undefined, function () { if (!last) goTo(g.step + 1); else g.ready(); }));
    };
    // The words of the next step are at the top of the screen, just under the header.
    P.showWords = function () {
      var head = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--brand-h")) || 0, top = this.top.getBoundingClientRect().top;
      if (top < head + 8) window.scrollTo({ top: window.pageYOffset + top - head - 8, behavior: "auto" });
    };
    P.resize = function (cols, rows) {
      var g = this, c = g.custom;
      function fits(a) { return a[0] < cols && a[1] < rows; }
      c.cols = cols; c.rows = rows;
      c.pip = [Math.min(c.pip[0], cols - 1), Math.min(c.pip[1], rows - 1)];
      function stays(a) { return fits(a) && String(a) !== String(c.pip); }
      c.presents = c.presents.filter(stays);
      c.things = c.things.filter(function (t) { return stays(t.at); });
      if (c.seal && !stays(c.seal)) c.seal = c.make === "snow" ? [cols - 1, 0] : undefined;
      c.presents = c.presents.filter(function (a) { return String(a) !== String(c.seal); });
      c.things = c.things.filter(function (t) { return String(t.at) !== String(c.seal); });
      g.shape(); g.keep(); g.drawBoard(); g.drawMaker();
    };
    // A tap on an empty square puts the chosen thing there; a tap on a thing takes it away.
    wrapMake("place", function (old, x, y) {
      var g = this, c = g.custom, tool = g.tool;
      if (!g.making) return;
      K.unlockAudio();
      function here(a) { return !!a && a[0] === x && a[1] === y; }
      function no(msg) { SOUND.oops(); g.tell(msg); }
      if (here(c.pip)) { no("Tobbo starts here. Tap another square."); return; }
      if (c.make === "snow" && here(c.seal)) { no("This game needs the seal. To move it, tap the seal button first. Then tap a new square."); return; }
      var had = c.presents.some(here) || c.things.some(function (t) { return here(t.at); }) || here(c.seal);
      c.presents = c.presents.filter(function (a) { return !here(a); });
      c.things = c.things.filter(function (t) { return !here(t.at); });
      if (here(c.seal)) c.seal = undefined;
      if (tool === "pip") c.pip = [x, y];
      else if (!had) {
        if (tool === "seal") c.seal = [x, y];
        else if (tool === "gift") { if (c.presents.length >= MOST_GIFTS) { no("The snow is full! Tap a {gift} to take it away."); return; } c.presents.push([x, y]); }
        else if (c.things.length >= MOST_THINGS) { no("That is enough! Tap a snowman or a hole to take it away."); return; }
        else c.things.push({ type: tool, at: [x, y] });
      }
      SOUND.tap();
      g.shape(); g.keep(); g.drawBoard();
      if (g.cells[x + "," + y]) g.cells[x + "," + y].focus({ preventScroll: true });
    });
    wrapMake("ready", function () {
      var g = this, c = g.custom;
      if (!core.canReach(c)) { SOUND.oops(); g.step = 0; g.drawMaker(); g.tell("Oops! Tobbo can't get to every {gift}. Open the way."); return; }
      SOUND.pick();
      if (!c.name.trim()) c.name = c.make === "snow" ? "" : "My game";
      g.setMaking(false); g.keep();
      g.tell(c.solve);
      g.root.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    });

    // The code: the blocks to choose from go with the card that is open.
    wrapMake("drawPalette", function (old) {
      var p = this.puzzle(), all = p.blocks;
      if (this.custom) p.blocks = p.make === "game" ? cardBlocks(p, this.current) : [];
      old();
      p.blocks = all;
    });
    wrapMake("drawStrip", function (old) {
      if (!this.custom) return;                              // load() is still busy: it draws the code at the end
      this.custom.wins = !!uses(this.custom, this.scripts, "win");
      old();
      this.drawPalette();
    });
    wrapMake("guide", function (old) {
      var p = this.data.puzzles[this.index], all = p.blocks;
      if (p.make === "game") p.blocks = cardBlocks(this.custom, this.current);
      old();
      p.blocks = all;
    });
    wrapMake("drawTests", function () {
      this.tests.innerHTML = "";
      this.tests.hidden = false;
      this.tests.appendChild(el("li", "bc-game-name")).textContent = this.custom && this.custom.name || (this.data.puzzles[this.index].make === "game" ? "My game" : "Tobbo's game");
    });

    // Go: is the code finished? Then Tobbo looks for a way to win and plays it, and it is the child's turn.
    wrapMake("run", function () {
      if (this.running) return;
      if (this.custom.make === "code") { this.startQuiz(); return; }
      var g = this, p = g.custom, id = ++g.runId, bad = p.make === "game" && faults(p, g.scripts);
      K.unlockAudio();
      if (bad) { SOUND.oops(); g.pick(bad.src); g.target = emptyBox(g.program); g.drawStrip(); g.tell(bad.msg); return; }
      var found = findWin(p, g.scripts), chain = Promise.resolve();
      if (!found.ok && found.sure) { SOUND.oops(); g.tell(g.whyNot(found)); return; }
      function then(fn) { chain = chain.then(function () { if (id === g.runId) return fn(); }); }
      function yourTurn(msg) {
        g.running = g.testing = false;
        g.root.classList.remove("is-running");
        g.tested = JSON.stringify(g.scripts);
        g.placePip(p.pip, true); g.drawStrip(); g.tell(msg);
      }
      if (!found.ok) { yourTurn("I tried many ways, but I did not win. Can you do it? If not, make the game easier."); return; }
      g.running = g.testing = true;
      g.tested = "";
      g.root.classList.remove("is-your-turn");
      g.root.classList.add("is-running");
      g.showBoard();
      var ms = Math.max(110, Math.min(380, 7000 / found.taps.length));      // a long game is played faster
      then(function () { g.placePip(p.pip, true); g.now = begin(p, found.seed); g.tell("I can win this game! Watch me."); return g.pause(1500); });
      found.taps.forEach(function (src) {
        then(function () { if (src === "beat") return g.beatStep().done.then(function () { return g.pause(ms); }); SOUND.tap(); return g.tapKey(src, ms); });
        then(function () { return g.pause(ms / 3); });
      });
      then(function () { SOUND.pick(); return g.pause(900); });
      then(function () { yourTurn((found.taps.length < 3 ? "That was very easy! You can make it harder. Or play it now." : "Your game works! Now you play. " + p.play)); });
    });
    P.whyNot = function (found) {
      var p = this.custom;
      if (p.score !== undefined && p.wins) return "Nobody can win this game. The player can only get " + found.best + (found.best === 1 ? " point" : " points") + (p.make === "snow" ? ". Look at the If block. Then tap Change my game, and put more on the snow." : ". Look at the number in your If block.");
      return "Nobody can win this game yet. Look at your cards, or tap Change my game.";
    };
    wrapMake("reached", function (old, p) {
      var g = this, id = g.runId;
      if (p.make === "code") { g.setBeat(false); g.atGoal = true; SOUND.pick(); g.tell("You won! Now tap Go. I have questions about the code."); return; }
      if (!g.isTested()) { old(p); return; }
      g.setBeat(false);
      g.running = true;
      g.pip.classList.add("bc-happy");
      SOUND.win();
      g.tell(p.win);
      K.wait(1600).then(function () {
        if (id !== g.runId) return;
        g.pip.classList.remove("bc-happy");
        g.running = false;
        g.solved(3);
      });
    });
    wrapMake("solved", function (old, stars) {                 // the game is not cleared, so the child can play it and change it later
      var g = this, s = K.store(), p = g.data.puzzles[g.index], mine = s.code[p.id];
      if (p.make === "game") s.myCode = ["game: " + g.custom.name].concat(g.codeRows().map(function (r) { return words(r.text); }));      // for the certificate
      old(stars);
      if (mine) { s.code[p.id] = mine; K.save(); }
      if (p.make === "code") return;
      var again = el("button", "bc-small-button", "Change my game"), next = g.overlay.querySelector("[data-bc-next]");
      again.type = "button";
      again.addEventListener("click", function () { SOUND.tap(); g.hideOverlay(); g.load(g.index, true); g.startMaking(); });
      next.parentNode.insertBefore(again, next);
    });

    // ---------- Section 6: the child's game as real code ("make": "code") ----------
    // One line for each block. path: the block, so that its line lights up when it runs. say: the line in spoken words.
    var REAL = { up: "up", down: "down", left: "left", right: "right", "back-to-start": "back to start", "score-up": "score = score + 1", "lose-life": "lives = lives - 1",
      win: "you win", "game-over": "game over", roll: "dice = random 1 to 6", "new-gift": "new {gift}" };
    var WHEN = { get: "when Tobbo gets a {gift} {", meet: "when Tobbo meets the seal {", beat: "each beat, do the next {", "key-star": "when star is tapped {" };
    function realQuestion(b) {
      if (b.ask) return b.see === "not" ? "not " + b.ask[0] + " > " + b.n[0] : b.ask.map(function (s, i) { return s + " > " + b.n[i]; }).join(" " + b.see + " ");
      return b.see + (b.see === "lives" ? " == " : " > ") + b.n;
    }
    P.codeRows = function () {
      var g = this, out = [];
      function add(list, path, pad) {
        list.forEach(function (b, i) {
          var at = path + "." + i, isIf = b.op === "if";
          if (!b.body) { out.push({ text: pad + REAL[b.op], path: at, op: b.op, say: K.BLOCK_NAME[b.op] }); return; }
          out.push({ text: pad + (isIf ? "if " + realQuestion(b) : "repeat " + b.n + " times") + " {", path: at, op: b.op, say: isIf ? "If " + question(b) : "Repeat " + b.n + " times" });
          add(b.body, at, pad + "  ");
          out.push({ text: pad + "}", path: "", op: "", say: "" });
        });
      }
      g.custom.events.forEach(function (src) {
        if (ARROW[src]) { out.push({ text: "when " + ARROW[src] + " is tapped { " + ARROW[src] + " }", path: src + ".0", op: "key", say: "When " + ARROW[src] + " is tapped, Tobbo goes " + ARROW[src] }); return; }
        if (!g.scripts[src].length) return;
        out.push({ text: WHEN[src], path: "", op: "when", say: WHEN[src].replace(/ \{$/, "").replace(/^./, function (c) { return c.toUpperCase(); }) });
        add(g.scripts[src], src, "  ");
        out.push({ text: "}", path: "", op: "", say: "" });
      });
      return out;
    };
    wrapMake("drawReveal", function () {
      var g = this, lines = el("div", "bc-reveal-lines"), box = g.revealBox;
      box.innerHTML = "";
      g.codeRows().forEach(function (r) {
        var line = el("button", "bc-code-line");
        line.type = "button";
        line.textContent = words(r.text);
        if (r.path) line.dataset.path = r.path;
        line.setAttribute("aria-label", words(lineSays(r)));
        line.addEventListener("click", function () { g.pickLine(r, line); });
        lines.appendChild(line);
      });
      box.appendChild(lines);
      box.classList.toggle("is-asking", g.quiz.length > 0);
    });
    function lineSays(r) { return r.say ? "This line says: " + r.say + "." : "This line ends the box."; }
    // Go: one or two questions. The child finds the line that does a job, then a line that asks a question.
    var JOBS = [["score-up", "gives the player a point"], ["lose-life", "takes a life away"], ["win", "ends the game, and the player wins"], ["new-gift", "puts a new {gift} on the snow"], ["roll", "rolls the dice"], ["key", "makes Tobbo move when you tap a button"]];
    P.startQuiz = function () {
      var g = this, ops = g.codeRows().map(function (r) { return r.op; });
      K.unlockAudio();
      g.setBeat(false); g.placePip(g.puzzle().pip, true); g.light(null);
      g.quiz = JOBS.filter(function (j) { return ops.indexOf(j[0]) >= 0; }).slice(0, 1);
      if (ops.indexOf("if") >= 0) g.quiz.push(["if", "asks a question"]);
      SOUND.pick();
      g.drawReveal();
      g.askJob();
    };
    P.askJob = function () { this.tell("Tap the line of real code that " + this.quiz[0][1] + "."); this.revealBox.scrollIntoView({ block: "nearest" }); };
    wrapMake("pickLine", function (old, r, line) {
      var g = this, p = g.puzzle(), id = g.runId;
      if (g.running) return;
      K.unlockAudio();
      if (!g.quiz.length) { SOUND.tap(); g.tell(lineSays(r)); return; }      // before Go: tap a line to hear it
      if (r.op !== g.quiz[0][0]) {
        SOUND.oops();
        line.classList.add("bc-wiggle");
        setTimeout(function () { line.classList.remove("bc-wiggle"); }, 900);
        g.tell("Not that one. " + lineSays(r) + " Find the line that " + g.quiz[0][1] + ".");
        return;
      }
      g.quiz.shift();
      g.running = true;
      line.classList.add("is-right");
      if (g.quiz.length) SOUND.pick(); else { SOUND.win(); g.pip.classList.add("bc-happy"); g.revealBox.classList.remove("is-asking"); }
      g.tell(g.quiz.length ? "Yes! " + r.say + "." : p.win);
      K.wait(1800).then(function () {
        if (id !== g.runId) return;
        line.classList.remove("is-right"); g.pip.classList.remove("bc-happy");
        g.running = false;
        if (g.quiz.length) g.askJob(); else g.solved(3);
      });
    });
    wrapMake("hint", function () {
      var g = this, code = g.custom.make === "code", bad = g.custom.make === "game" && faults(g.custom, g.scripts), msg = g.tipped && !code ? bad ? bad.msg : "Your code is finished. Tap Go!" : g.custom.tip;
      SOUND.tap();
      if (g.running) return;
      if (g.tipped && bad) g.pick(bad.src);
      g.hintBox.innerHTML = "";
      g.hintBox.appendChild(el("p", "bc-hint-text", words(msg)));
      if (!g.tipped && !code) g.hintBox.appendChild(el("p", "bc-hint-small", "Still stuck? Tap Hint again."));
      g.tipped = true;
      g.tell(msg);
      g.hintBox.hidden = false;
      g.showHint();
    });
  }

  window.BlocksGame = { install: install, rules: RULES };
})();
