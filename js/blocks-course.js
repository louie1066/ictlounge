/* Code with Tobbo (/blocks-course/): block coding for children aged 4 to 5, played with a grown-up.
   Section pages hold their puzzles as JSON in <script data-bc-data>. The child taps picture blocks to build Tobbo's code,
   then presses Go; Tobbo walks the grid one block at a time. Every instruction is spoken (the browser's own voice), sounds
   are made with Web Audio (no sound files) and Tobbo, the presents and the stickers are drawn here as SVG.
   Progress (stars, stickers, settings, where the child got to and the code in each puzzle) is saved in localStorage as the
   child plays, like the other courses; grown-ups can also save and load it as a file.
   simulate() is the rule book: generate.py has the same rules (bc_simulate) and checks every puzzle at build time.
   Styles: "Code with Tobbo" block at the end of css/styles.css. */
(function () {
  "use strict";

  // ---------- Rules (no page needed: node can load this file to test puzzles) ----------
  var MOVES = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] };
  // Tobbo's Polar Expedition: a puzzle with "facing" ("up", "right", "down" or "left") is a turning puzzle. Tobbo has a front:
  // "forward" goes one square the way Tobbo faces, "turn-left" and "turn-right" turn Tobbo a quarter turn on the spot.
  var CLOCK = ["up", "right", "down", "left"];
  var TURNS = { "turn-left": 3, "turn-right": 1 };
  var POWER = { "power-up": 1, "power-down": -1 }, MOST_POWER = 9;      // same in generate.py
  function turned(face, op) { return CLOCK[(CLOCK.indexOf(face) + TURNS[op]) % 4]; }

  // Puzzle JSON writes a repeat as {"repeat": 3, "do": [...]}; the game uses {op: "repeat", n: 3, body: [...]}.
  // Tobbo's Coding Quest Section 4: {"if": "right", "see": "snowman", "do": [...]} becomes {op: "if", dir, see, body}.
  // Section 5: {"repeat": "counter", "do": [...]} becomes {op: "repeat", n: "counter", body}: repeat as many times as the counter says.
  // Tobbo's Polar Expedition Section 2: {"until": "snowman", "do": [...]} becomes {op: "until", see, body}: do the inside again and
  // again until there is a snowman ahead ("edge": the edge of the snow is ahead; "tree": Tobbo is at the tree).
  // {"if": "ahead", "see": ..., "do": [...], "else": [...]} becomes {op: "if", dir: "ahead", see, body, not: {op: "else", body}}.
  // Section 4: {"magic": 3} becomes {op: "magic", n: 3}: the magic move with a number. In the move, {"repeat": "number", "do": [...]}
  // becomes {op: "repeat", n: "number", body}: repeat as many times as the number the move was given.
  // Section 5: a puzzle (or each of its maps) with "power": 3 has a power number that starts at 3. "power-up" adds one, "power-down"
  // takes one away (0 to MOST_POWER). {"until": "zero"} and {"if": "ahead", "see": "zero"} ask "is the power 0?" instead of looking ahead.
  // Tobbo's Game Workshop Section 3: {"if": "number", "see": "score", "n": 4, "do": [...]} asks "is the score more than 4?", and
  // "see": "lives" asks "is lives n?". Only js/blocks-game.js runs these ("n" is undefined in every other if block).
  // Section 5: "see": "and" (or "or") asks two questions: "ask": ["score", "dice"], "n": [4, 3]. "not" has one: "ask": ["dice"], "n": [3].
  function fromJSON(list) {
    return (list || []).map(function (b) {
      if (typeof b === "string") return { op: b };
      if (b.magic) return { op: "magic", n: b.magic };
      if (b.until) return { op: "until", see: b.until, body: fromJSON(b["do"]) };
      if (b["if"] === "ahead") return { op: "if", dir: "ahead", see: b.see, body: fromJSON(b["do"]), not: { op: "else", body: fromJSON(b["else"]) } };
      if (b["if"]) return { op: "if", dir: b["if"], see: b.see, n: b.n && b.n.slice ? b.n.slice() : b.n, ask: b.ask, body: fromJSON(b["do"]) };
      return { op: "repeat", n: b.repeat, body: fromJSON(b["do"]) };
    });
  }

  // The blocks in the order they run. path is where the block sits in the code ("2" or "2.0"), so it can light up.
  // routine: the blocks of the magic move (Tobbo's Coding Quest Section 3). A magic block runs them; their paths start
  // with "m" ("m.0") and step.call is the path of the magic block that ran them.
  // num: the number the magic move was given. A magic block with a number is a step too (op "call"), so the page can show the number.
  function flatten(program, prefix, routine, num) {
    var out = [];
    program.forEach(function (b, i) {
      var path = prefix === undefined ? String(i) : prefix + "." + i;
      if (b.op === "repeat") {
        for (var k = 0, times = b.n === "number" ? num : b.n; k < times; k++) {
          flatten(b.body, path, routine, num).forEach(function (s) { s.outer = s.outer || path; out.push(s); });
        }
      } else if (b.op === "magic") {
        if (b.n) out.push({ op: "call", path: path, n: b.n });
        flatten(routine || [], "m", undefined, b.n).forEach(function (s) { s.call = s.call || path; out.push(s); });
      } else {
        out.push({ op: b.op, path: path });
      }
    });
    return out;
  }

  // Every block inside a box: an if / else has two lists (body and not.body).
  function kids(b) { return b.not ? b.body.concat(b.not.body) : b.body || []; }

  function countBlocks(program) {
    return program.reduce(function (n, b) { return n + 1 + countBlocks(kids(b)); }, 0);   // a repeat or an if counts its inside too
  }

  // True when a program has this block, in its boxes too.
  function hasOp(program, op) { return program.some(function (b) { return b.op === op || hasOp(kids(b), op); }); }

  function usesMagic(program) {
    return program.some(function (b) { return b.op === "magic" || ((b.op === "repeat" || b.op === "until" || b.not) && usesMagic(kids(b))); });
  }

  // Programs that ask a question as Tobbo goes: an if block or a repeat until block.
  function usesIf(program) {
    return program.some(function (b) { return b.op === "if" || b.op === "until" || (b.body && usesIf(b.body)); });
  }

  // Section 5: a repeat counter block (its number is whatever the counter says when it starts).
  function usesCounter(program) {
    return program.some(function (b) { return b.n === "counter" || usesCounter(kids(b)); });
  }

  // Tobbo's Polar Expedition Section 4: Tobbo's code gives the magic move a number ("my move 3").
  function givesNumber(program) {
    return program.some(function (b) { return (b.op === "magic" && !!b.n) || givesNumber(kids(b)); });
  }

  // Section 4: a puzzle with "boards" (2 or 3 maps) is played on each map: the shared fields plus the map's own presents,
  // snowmen and tree. One program must win on every map. Same as bc_boards() in generate.py.
  function boardOf(puzzle, m) {
    if (!puzzle.boards) return puzzle;
    return Object.assign({}, puzzle, { presents: [], things: [], tree: null }, puzzle.boards[m]);
  }
  function simulateAll(puzzle, program, routine) {
    var n = puzzle.boards ? puzzle.boards.length : 1;
    for (var m = 0; m < n; m++) {
      var r = simulate(boardOf(puzzle, m), program, routine);
      if (!r.ok) { r.map = m; return r; }
    }
    return { ok: true, reason: "", steps: [], failAt: -1 };
  }

  function key(x, y) { return x + "," + y; }
  var MOST_CHECKS = 1000;      // repeat until: a run that asks its question more often than this counts as "never stops" (same in generate.py)

  // Runs a program without drawing anything. Returns {ok, reason, steps, failAt}: steps are the squares Tobbo visits.
  function simulate(puzzle, program, routine) {
    var x = puzzle.pip[0], y = puzzle.pip[1], face = puzzle.facing;
    var presents = {}, blocked = {}, total = 0, got = 0;
    (puzzle.presents || []).forEach(function (p) { presents[key(p[0], p[1])] = true; total++; });
    (puzzle.things || []).forEach(function (t) {
      if (t.type === "snowman" || t.type === "ice") blocked[key(t.at[0], t.at[1])] = t.type;
    });
    var autopick = puzzle.blocks.indexOf("gift") < 0;
    if (usesMagic(program) && !(routine && routine.length)) return { ok: false, reason: "nomagic", steps: [], failAt: -1 };
    var checks = 0;
    var taken = {}, steps = [], counter = puzzle.power || 0, num = 0;    // num: the number the magic move was given; Section 5: the counter (add one blocks make it go up)
    // One block: returns "" when it worked, else why Tobbo stopped (the failing step is the last one in steps).
    function doStep(s) {
      var step = { op: s.op, path: s.path, outer: s.outer, call: s.call, x: x, y: y, pick: false };
      if (s.op === "count") { counter++; step.count = counter; }
      else if (POWER[s.op]) {
        if (counter + POWER[s.op] < 0 || counter + POWER[s.op] > MOST_POWER) {
          step.fail = counter ? "full" : "nopower"; steps.push(step);
          return step.fail;
        }
        counter += POWER[s.op]; step.count = counter;
      }
      else if (s.op === "call") step.n = s.n;
      else if (TURNS[s.op]) { face = turned(face, s.op); step.face = face; }
      else if (MOVES[s.op] || s.op === "forward") {
        var way = s.op === "forward" ? face : s.op;
        if (face) step.face = face;                // turning puzzles only: which way Tobbo looks on this step
        var nx = x + MOVES[way][0], ny = y + MOVES[way][1];
        if (nx < 0 || ny < 0 || nx >= puzzle.cols || ny >= puzzle.rows) {
          step.fail = "edge"; step.tx = nx; step.ty = ny; steps.push(step);
          return "edge";
        }
        if (blocked[key(nx, ny)]) {
          step.fail = "bump"; step.tx = nx; step.ty = ny; steps.push(step);
          return "bump";
        }
        x = nx; y = ny; step.x = x; step.y = y;
        if (autopick && presents[key(x, y)] && !taken[key(x, y)]) { taken[key(x, y)] = true; got++; step.pick = true; }
      } else if (s.op === "gift") {
        if (!presents[key(x, y)] || taken[key(x, y)]) {
          step.fail = "nogift"; steps.push(step);
          return "nogift";
        }
        taken[key(x, y)] = true; got++; step.pick = true;
      }
      steps.push(step);
      return "";
    }
    // One question about the square at lx, ly ("tree" asks about Tobbo's own square).
    function sees(see, lx, ly) {
      var look = key(lx, ly);
      if (see === "edge") return lx < 0 || ly < 0 || lx >= puzzle.cols || ly >= puzzle.rows;
      if (see === "zero") return counter === 0;
      if (see === "tree") return !!puzzle.tree && x === puzzle.tree[0] && y === puzzle.tree[1];
      return see === "snowman" ? blocked[look] === "snowman" : !!presents[look] && !taken[look];
    }
    // Repeat until: ask, then do the inside, then ask again. If Tobbo is ever back in exactly the same place, facing the same
    // way with nothing new picked up, the loop can never stop: "forever". Each question is a step (yes = time to stop).
    function until(b, path, outer, call) {
      var seen = {};
      for (;;) {
        var here = b.see === "tree", lx = here ? x : x + MOVES[face][0], ly = here ? y : y + MOVES[face][1], yes = sees(b.see, lx, ly);
        if (yes && b.see === "edge") { lx = x; ly = y; }        // nothing to show past the edge: the ring goes round Tobbo
        steps.push({ op: "until", path: path, outer: outer, call: call, x: x, y: y, lx: lx, ly: ly, yes: yes, power: b.see === "zero" || undefined, pick: false });
        if (yes) return "";
        var now = [x, y, face, got, counter].join();
        if (seen[now] || ++checks > MOST_CHECKS) return "forever";
        seen[now] = true;
        var why = walk(b.body, path, outer || path, call);
        if (why) return why;
      }
    }
    // Section 4: programs with an if block run block by block, because the answer depends on where Tobbo is then.
    // Section 5: so do programs with a repeat counter block (the counter changes as Tobbo goes).
    // The if block is a step too (op "if", yes = what Tobbo saw), so it lights up and the board shows where Tobbo looked.
    function walk(list, prefix, outer, call) {
      for (var i = 0; i < list.length; i++) {
        var b = list[i], path = prefix === undefined ? String(i) : prefix + "." + i, why = "";
        if (b.op === "repeat") {
          var times = b.n === "number" ? num : b.n;
          if (b.n === "counter") {               // Section 5: read the counter when the repeat starts; the board shows it
            times = counter;
            steps.push({ op: "counter", path: path, outer: outer, call: call, x: x, y: y, n: counter, pick: false });
          }
          for (var k = 0; k < times && !why; k++) why = walk(b.body, path, outer || path, call);
        } else if (b.op === "if") {
          var way = b.dir === "ahead" ? face : b.dir;                // turning puzzles look the way Tobbo faces
          var lx = x + MOVES[way][0], ly = y + MOVES[way][1], yes = sees(b.see, lx, ly);
          if (yes && b.see === "edge") { lx = x; ly = y; }
          steps.push({ op: "if", path: path, outer: outer, call: call, x: x, y: y, lx: lx, ly: ly, yes: yes, power: b.see === "zero" || undefined, pick: false });
          if (yes) why = walk(b.body, path, outer || path, call);
          else if (b.not) why = walk(b.not.body, path + ".e", outer || path, call);     // the else blocks have paths like "2.e.0"
        } else if (b.op === "until") {
          why = until(b, path, outer, call);
        } else if (b.op === "magic") {
          if (b.n) { num = b.n; doStep({ op: "call", path: path, outer: outer, call: call, n: b.n }); }
          why = walk(routine || [], "m", undefined, path);
        } else why = doStep({ op: b.op, path: path, outer: outer, call: call });
        if (why) return why;
      }
      return "";
    }
    // The question can also be inside the magic move (all levels).
    if (usesIf(program) || usesCounter(program) || (usesMagic(program) && usesIf(routine))) {
      var stop = walk(program);
      if (stop) return { ok: false, reason: stop, steps: steps, failAt: steps.length - 1 };
    } else {
      var run = flatten(program, undefined, routine);
      if (!run.length) return { ok: false, reason: "empty", steps: steps, failAt: -1 };
      for (var i = 0; i < run.length; i++) {
        var why = doStep(run[i]);
        if (why) return { ok: false, reason: why, steps: steps, failAt: i };
      }
    }
    if (got < total) return { ok: false, reason: "notyet", steps: steps, failAt: -1 };
    // Section 5: "count": "gift" means the counter must say how many Tobbo picked up
    if (puzzle.count === "gift" && counter !== got) return { ok: false, reason: "miscount", steps: steps, failAt: -1, got: got, counter: counter };
    if (puzzle.tree && (x !== puzzle.tree[0] || y !== puzzle.tree[1])) return { ok: false, reason: "notree", steps: steps, failAt: -1 };
    return { ok: true, reason: "", steps: steps, failAt: -1 };
  }

  // 3 stars for the shortest code, 2 for up to two extra blocks, else 1. The magic move's blocks count too.
  function starsFor(puzzle, program, routine) {
    var best = countBlocks(fromJSON(puzzle.solution)) + countBlocks(fromJSON(puzzle.routine));
    var used = countBlocks(program) + countBlocks(routine || []);
    return used <= best ? 3 : used <= best + 2 ? 2 : 1;
  }

  // ---------- Event puzzles (Section 5: "when I tap this, do that") ----------
  // An event puzzle has "kind": "event" and "events": the things the child can tap ("pip", "bell", "tree", "snowman").
  // Each one has its own code. "solution" is {"pip": [...], "bell": [...]}: tapping a thing must run exactly the
  // actions of its solution, in that order (a repeat may be used or not). With "free": true any blocks will do,
  // as long as every thing has at least one. ACTION says which picture does each action ("sky" = the whole board).
  var ACTION = { jump: "pip", dance: "pip", sing: "pip", ring: "bell", lights: "tree", snow: "sky" };

  function scriptsFromJSON(obj, events) {
    var out = {};
    events.forEach(function (src) { out[src] = fromJSON((obj || {})[src]); });
    return out;
  }

  // Returns {ok, reason, steps, failAt} for one tap: steps are the blocks that run before it stops.
  function simulateEvent(puzzle, src, script) {
    var run = flatten(script, src);
    if (!run.length) return { ok: false, reason: "empty", steps: [], failAt: -1 };
    if (puzzle.free) return { ok: true, reason: "", steps: run, failAt: -1 };
    var want = flatten(fromJSON((puzzle.solution || {})[src]));
    for (var i = 0; i < run.length; i++) {
      if (i >= want.length || run[i].op !== want[i].op) {
        return { ok: false, reason: "wrong", steps: run.slice(0, i + 1), failAt: i };
      }
    }
    if (run.length < want.length) return { ok: false, reason: "missing", steps: run, failAt: -1 };
    return { ok: true, reason: "", steps: run, failAt: -1 };
  }

  function simulateEvents(puzzle, scripts) {
    return puzzle.events.every(function (src) { return simulateEvent(puzzle, src, scripts[src] || []).ok; });
  }

  function eventStars(puzzle, scripts) {
    if (puzzle.free) return 3;
    var best = 0, used = 0;
    puzzle.events.forEach(function (src) {
      best += countBlocks(fromJSON(puzzle.solution[src]));
      used += countBlocks(scripts[src] || []);
    });
    return used <= best ? 3 : used <= best + 2 ? 2 : 1;
  }

  // ---------- Section 6: free path, build your own puzzle, real code ----------
  // "kind": "path": any arrows win, as long as Tobbo stays on the snow (simulate() with no presents does exactly that).
  // "kind": "build": the child puts one present and some snowmen on the snow, then a grown-up writes the code.
  // canReach() checks that Tobbo can walk to every present (and the tree, if there is one) before the grown-up starts.
  function canReach(puzzle) {
    var blocked = {}, seen = {}, queue = [puzzle.pip];
    (puzzle.things || []).forEach(function (t) { if (t.type === "snowman" || t.type === "ice") blocked[key(t.at[0], t.at[1])] = true; });
    seen[key(puzzle.pip[0], puzzle.pip[1])] = true;
    while (queue.length) {
      var at = queue.shift();
      Object.keys(MOVES).forEach(function (m) {
        var nx = at[0] + MOVES[m][0], ny = at[1] + MOVES[m][1], k = key(nx, ny);
        if (nx < 0 || ny < 0 || nx >= puzzle.cols || ny >= puzzle.rows || blocked[k] || seen[k]) return;
        seen[k] = true; queue.push([nx, ny]);
      });
    }
    var goals = (puzzle.presents || []).concat(puzzle.tree ? [puzzle.tree] : []);
    return goals.every(function (a) { return seen[key(a[0], a[1])]; });
  }

  // Blocks written as real code words. codeWords: one line (Grown-up peek). codeLines: one block per line (the reveal).
  var CODE_WORD = { gift: "pick up", ring: "ring bell", lights: "lights on", snow: "make it snow", magic: "my move", count: "counter = counter + 1",
    "turn-left": "turn left", "turn-right": "turn right", "power-up": "power = power + 1", "power-down": "power = power - 1" };
  // Section 4: where an if block looks, and the question Tobbo asks ("Is there a snowman to the right?").
  var WAY = { right: "to the right", left: "to the left", up: "above", down: "below", ahead: "ahead" };
  var SEE_WORD = { snowman: "snowman", gift: "{gift}", edge: "edge" };
  // Repeat until: the question in code words, and in a spoken sentence.
  var UNTIL_WORD = { snowman: "snowman ahead", edge: "edge ahead", tree: "at the {home}", zero: "power is 0" };
  var UNTIL_SAY = { snowman: "there is a snowman ahead", edge: "the edge is ahead", tree: "Tobbo is at the {home}", zero: "the power is 0" };
  function blockWord(b) { return b.op === "magic" && b.n ? "my move " + b.n : CODE_WORD[b.op] || b.op; }
  function ifSay(b) { return b.see === "gift" ? "there is a {gift} ahead" : UNTIL_SAY[b.see]; }      // the question of an if / else block, spoken
  function numWords(b) {
    if (b.ask) return b.ask.map(function (s, i) { return numWords({ see: s, n: b.n[i] }).replace(" is ", b.see === "not" ? " is not " : " is "); }).join(" " + b.see + " ");
    return b.see === "lives" ? "lives is " + b.n : b.see + " is more than " + b.n;      // the question of an if block with a number
  }
  function ifWords(b) { return b.n !== undefined ? "if " + numWords(b) : b.see === "zero" ? "if power is 0" : "if " + SEE_WORD[b.see] + " " + WAY[b.dir]; }
  function codeWords(list) {
    return list.map(function (b) {
      return b.op === "repeat" ? "repeat " + b.n + " times { " + codeWords(b.body) + " }"     // n can be "counter" (Section 5) or "number"
        : b.op === "until" ? "repeat until " + UNTIL_WORD[b.see] + " { " + codeWords(b.body) + " }"
        : b.op === "if" ? ifWords(b) + " { " + codeWords(b.body) + " }" + (b.not ? " else { " + codeWords(b.not.body) + " }" : "") : blockWord(b);
    }).join(", ");
  }
  function codeLines(list, pad) {
    var out = [];
    pad = pad || "";
    list.forEach(function (b) {
      if (b.op === "repeat") out = out.concat([pad + "repeat " + b.n + " times {"], codeLines(b.body, pad + "  "), [pad + "}"]);
      else if (b.op === "until") out = out.concat([pad + "repeat until " + UNTIL_WORD[b.see] + " {"], codeLines(b.body, pad + "  "), [pad + "}"]);
      else if (b.op === "if") out = out.concat([pad + ifWords(b) + " {"], codeLines(b.body, pad + "  "),
        b.not ? [pad + "} else {"].concat(codeLines(b.not.body, pad + "  ")) : [], [pad + "}"]);
      else out.push(pad + blockWord(b));
    });
    return out;
  }

  // Tobbo's Coding Quest Section 6: real code with the magic move written out first ("my move is { ... }").
  // Each row has the path of its block (so it can light up when the block runs) and the block's op. The move's rows
  // have paths "m.0" like flatten(). A program with no magic move gives exactly codeLines() (Code with Tobbo has none).
  function codeRows(list, prefix, pad) {
    var out = [];
    pad = pad || "";
    list.forEach(function (b, i) {
      var path = prefix === undefined ? String(i) : prefix + "." + i;
      if (b.body) out = out.concat([{ text: pad + (b.op === "repeat" ? "repeat " + b.n + " times {" : b.op === "until" ? "repeat until " + UNTIL_WORD[b.see] + " {" : ifWords(b) + " {"), path: path, op: b.op }],
        codeRows(b.body, path, pad + "  "), b.not ? [{ text: pad + "} else {", path: "", op: "" }].concat(codeRows(b.not.body, path + ".e", pad + "  ")) : [], [{ text: pad + "}", path: "", op: "" }]);
      else out.push({ text: pad + blockWord(b), path: path, op: b.op });
    });
    return out;
  }
  function realRows(program, routine) {
    var head = usesMagic(program) && routine && routine.length
      ? [{ text: givesNumber(program) ? "my move (number) is {" : "my move is {", path: "", op: "" }].concat(codeRows(routine, "m", "  "), [{ text: "}", path: "", op: "" }]) : [];
    return head.concat(codeRows(program));
  }
  function realLines(program, routine) { return realRows(program, routine).map(function (r) { return r.text; }); }
  // The way Tobbo goes first: the reveal step asks the child to find the line that makes Tobbo go that way.
  // Turning puzzles: the first turn, or forward when Tobbo never turns.
  function askOp(program, routine) {
    var ran = flatten(program, undefined, routine).filter(function (s) { return MOVES[s.op] || TURNS[s.op] || s.op === "forward"; });
    var first = ran.filter(function (s) { return TURNS[s.op]; })[0] || ran[0];
    return first ? first.op : "";
  }
  function askSay(op) { return TURNS[op] ? CODE_WORD[op] : "go " + op; }      // "go up", "go forward", "turn left"

  var API = { simulate: simulate, flatten: flatten, fromJSON: fromJSON, countBlocks: countBlocks, starsFor: starsFor, usesMagic: usesMagic,
    usesIf: usesIf, usesCounter: usesCounter, givesNumber: givesNumber, boardOf: boardOf, simulateAll: simulateAll,
    simulateEvent: simulateEvent, simulateEvents: simulateEvents, scriptsFromJSON: scriptsFromJSON, eventStars: eventStars, ACTION: ACTION,
    canReach: canReach, codeWords: codeWords, codeLines: codeLines, realRows: realRows, realLines: realLines, askOp: askOp };
  if (typeof module !== "undefined" && module.exports) module.exports = API;
  if (typeof document === "undefined") return;
  window.BlocksCourse = API;

  // ---------- Progress and settings ----------
  // Each course saves on its own. The page wrapper (generate.py bc_page_open) names the course; Code with Tobbo keeps its
  // first key and file name, so progress saved before Tobbo's Coding Quest still loads.
  var PAGE = document.querySelector("[data-bc-course]");
  var COURSE = PAGE ? PAGE.getAttribute("data-bc-course") : "blocks-course";
  var COURSE_NAME = (PAGE && PAGE.getAttribute("data-bc-name")) || "Code with Tobbo";
  var FIRST = COURSE === "blocks-course";
  var STORE = FIRST ? "computelounge-blockscourse-v1" : "computelounge-" + COURSE.replace(/-/g, "") + "-v1";
  var APP = FIRST ? "computelounge-code-with-pip" : "computelounge-" + COURSE;      // the old name stays here (never shown), so old progress files still load
  var FILE = COURSE_NAME.toLowerCase().replace(/'/g, "").replace(/[^a-z0-9]+/g, "-");
  var state = load();

  function blank() { return { v: 1, puzzles: {}, stickers: {}, code: {}, last: null, xmas: "auto", voice: true, sound: true, peek: false }; }
  // Progress saved before the penguin was renamed (23 Dec 2026) may name an old section page: point it at the new one.
  function newPage(s) {
    if (s.last && s.last.page) s.last.page = s.last.page.replace(/-pip\.html$/, "-tobbo.html").replace(/^pips-/, "tobbos-");
    return s;
  }
  function load() {
    try {
      var s = JSON.parse(localStorage.getItem(STORE) || "null");
      if (s && s.v === 1 && typeof s.puzzles === "object") return newPage(Object.assign(blank(), s));
    } catch (e) { /* private browsing or bad data: start fresh */ }
    return blank();
  }
  function save() { try { localStorage.setItem(STORE, JSON.stringify(state)); } catch (e) { /* storage full or blocked */ } }

  // Christmas extras (hat, presents, tree) are on from 1 December to 15 January unless a grown-up chooses.
  function xmasOn() {
    if (state.xmas === "on") return true;
    if (state.xmas === "off") return false;
    var d = new Date();
    return d.getMonth() === 11 || (d.getMonth() === 0 && d.getDate() <= 15);
  }
  function words(text) {
    var x = xmasOn();
    return String(text || "").replace(/\{gift\}/g, x ? "present" : "fish").replace(/\{home\}/g, x ? "Christmas tree" : "igloo")
      .replace(/\{place\}/g, x ? "tree" : "igloo");       // short name, for a block
  }

  // ---------- Pictures (SVG drawn in code) ----------
  // face (turning puzzles): "up" shows Tobbo's back, "left" and "right" a side view; "down" or nothing is the front view.
  function pipSVG(face) {
    var hat = xmasOn()
      ? '<g class="bc-pip-hat"><path d="M30 30 Q52 -6 74 26 Z" fill="#d93636"/><circle cx="74" cy="22" r="7" fill="#fff" stroke="#111" stroke-width="1.6"/>' +
        '<rect x="26" y="26" width="52" height="10" rx="5" fill="#fff" stroke="#111" stroke-width="1.6"/></g>'
      : '<g class="bc-pip-hat"><path d="M32 32 Q52 6 72 32 Z" fill="#2f7fd8"/><circle cx="52" cy="10" r="6" fill="#fff" stroke="#111" stroke-width="1.6"/>' +
        '<rect x="29" y="29" width="46" height="8" rx="4" fill="#fff" stroke="#111" stroke-width="1.6"/></g>';
    if (face && face !== "down") return pipTurned(face, hat);
    return '<svg class="bc-pip-svg" viewBox="0 0 104 110" aria-hidden="true" focusable="false">' +
      '<ellipse cx="52" cy="104" rx="30" ry="5" fill="rgba(0,40,80,.15)"/>' +
      '<g class="bc-pip-body">' +
      '<path class="bc-pip-wing bc-pip-wing--l" d="M22 58 Q6 70 12 86 Q22 78 26 68 Z" fill="#1f2937"/>' +
      '<path class="bc-pip-wing bc-pip-wing--r" d="M82 58 Q98 70 92 86 Q82 78 78 68 Z" fill="#1f2937"/>' +
      '<ellipse cx="52" cy="66" rx="32" ry="36" fill="#1f2937"/>' +
      '<ellipse cx="52" cy="74" rx="22" ry="26" fill="#fff"/>' +
      '<ellipse cx="52" cy="52" rx="24" ry="16" fill="#fff"/>' +
      '<g class="bc-pip-eyes"><circle cx="43" cy="50" r="5" fill="#1f2937"/><circle cx="61" cy="50" r="5" fill="#1f2937"/>' +
      '<circle cx="44.6" cy="48.4" r="1.6" fill="#fff"/><circle cx="62.6" cy="48.4" r="1.6" fill="#fff"/></g>' +
      '<circle cx="36" cy="60" r="4" fill="#f7a8b8" opacity=".8"/><circle cx="68" cy="60" r="4" fill="#f7a8b8" opacity=".8"/>' +
      '<path d="M46 58 L58 58 L52 66 Z" fill="#f59e0b"/>' +
      '<path d="M30 84 Q52 92 74 84 L74 90 Q52 98 30 90 Z" fill="#2e9e4f"/><rect x="62" y="86" width="8" height="14" rx="3" fill="#2e9e4f"/>' +
      '<ellipse cx="40" cy="101" rx="9" ry="4" fill="#f59e0b"/><ellipse cx="64" cy="101" rx="9" ry="4" fill="#f59e0b"/>' +
      hat + '</g></svg>';
  }

  // Tobbo from behind, or from the side (drawn looking right; left is the same picture flipped).
  function pipTurned(face, hat) {
    var back = face === "up";
    return '<svg class="bc-pip-svg" viewBox="0 0 104 110" aria-hidden="true" focusable="false">' +
      '<ellipse cx="52" cy="104" rx="30" ry="5" fill="rgba(0,40,80,.15)"/>' +
      '<g' + (face === "left" ? ' transform="translate(104 0) scale(-1 1)"' : '') + '><g class="bc-pip-body">' +
      (back
        ? '<ellipse cx="40" cy="101" rx="9" ry="4" fill="#f59e0b"/><ellipse cx="64" cy="101" rx="9" ry="4" fill="#f59e0b"/>' +
          '<path class="bc-pip-wing bc-pip-wing--l" d="M22 58 Q6 70 12 86 Q22 78 26 68 Z" fill="#1f2937"/>' +
          '<path class="bc-pip-wing bc-pip-wing--r" d="M82 58 Q98 70 92 86 Q82 78 78 68 Z" fill="#1f2937"/>' +
          '<ellipse cx="52" cy="66" rx="32" ry="36" fill="#1f2937"/><path d="M44 97 L52 107 L60 97 Z" fill="#1f2937"/>' +
          '<path d="M24 56 Q52 68 80 56 L81 64 Q52 76 23 64 Z" fill="#2e9e4f"/><rect x="38" y="66" width="9" height="20" rx="3" fill="#2e9e4f"/>'
        : '<path d="M30 92 L14 102 L36 100 Z" fill="#1f2937"/>' +
          '<ellipse cx="50" cy="66" rx="28" ry="36" fill="#1f2937"/>' +
          '<ellipse cx="65" cy="76" rx="13" ry="23" fill="#fff"/><ellipse cx="65" cy="51" rx="13" ry="13" fill="#fff"/>' +
          '<circle cx="66" cy="48" r="5" fill="#1f2937"/><circle cx="67.6" cy="46.4" r="1.6" fill="#fff"/>' +
          '<circle cx="61" cy="59" r="4" fill="#f7a8b8" opacity=".8"/><path d="M76 49 L95 55 L76 61 Z" fill="#f59e0b"/>' +
          '<path d="M25 62 Q52 74 78 64 L78 71 Q52 82 24 70 Z" fill="#2e9e4f"/>' +
          '<path class="bc-pip-wing" d="M40 70 Q28 84 36 96 Q50 88 50 72 Z" fill="#374151"/>' +
          '<ellipse cx="50" cy="101" rx="11" ry="4" fill="#f59e0b"/><ellipse cx="66" cy="101" rx="11" ry="4" fill="#f59e0b"/>') +
      hat + '</g></g></svg>';
  }

  var ART = {
    present: '<svg viewBox="0 0 60 60" aria-hidden="true"><rect x="8" y="22" width="44" height="32" rx="4" fill="#d93636"/>' +
      '<rect x="5" y="16" width="50" height="10" rx="3" fill="#ef4444"/><rect x="26" y="16" width="8" height="38" fill="#fbbf24"/>' +
      '<path d="M30 16 Q16 2 14 12 Q14 18 30 16 Q44 18 46 12 Q44 2 30 16Z" fill="#fbbf24"/></svg>',
    fish: '<svg viewBox="0 0 60 60" aria-hidden="true"><path d="M8 30 Q24 12 42 30 Q24 48 8 30Z" fill="#f97316"/>' +
      '<path d="M40 30 L54 18 L54 42Z" fill="#fb923c"/><circle cx="18" cy="27" r="3" fill="#1f2937"/></svg>',
    tree: '<svg viewBox="0 0 60 60" aria-hidden="true"><rect x="26" y="46" width="8" height="10" fill="#92400e"/>' +
      '<path d="M30 4 L50 48 L10 48Z" fill="#15803d"/><circle cx="24" cy="34" r="3" fill="#ef4444"/><circle cx="37" cy="40" r="3" fill="#fbbf24"/>' +
      '<circle cx="32" cy="24" r="3" fill="#3b82f6"/><path d="M30 0 L32 5 L37 5 L33 8 L35 13 L30 10 L25 13 L27 8 L23 5 L28 5Z" fill="#fbbf24"/></svg>',
    igloo: '<svg viewBox="0 0 60 60" aria-hidden="true"><path d="M6 50 Q6 14 30 14 Q54 14 54 50Z" fill="#fff" stroke="#93c5fd" stroke-width="2"/>' +
      '<path d="M22 50 Q22 36 30 36 Q38 36 38 50Z" fill="#1e3a5f"/><path d="M10 38 H50 M14 26 H46" stroke="#93c5fd" stroke-width="2"/></svg>',
    snowman: '<svg viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="42" r="15" fill="#fff" stroke="#93c5fd" stroke-width="2"/>' +
      '<circle cx="30" cy="20" r="11" fill="#fff" stroke="#93c5fd" stroke-width="2"/><circle cx="26" cy="18" r="1.8" fill="#1f2937"/>' +
      '<circle cx="34" cy="18" r="1.8" fill="#1f2937"/><path d="M30 21 L38 23 L30 24Z" fill="#f97316"/>' +
      '<rect x="19" y="28" width="22" height="4" rx="2" fill="#d93636"/></svg>',
    ice: '<svg viewBox="0 0 60 60" aria-hidden="true"><ellipse cx="30" cy="32" rx="24" ry="16" fill="#1e6fb8"/>' +
      '<ellipse cx="30" cy="30" rx="18" ry="10" fill="#3b8fd9"/><path d="M18 28 q6 -4 12 0 q6 4 12 0" stroke="#bfdbfe" stroke-width="2" fill="none"/></svg>',
    bell: '<svg viewBox="0 0 60 60" aria-hidden="true"><path d="M30 9 Q46 11 46 32 L51 44 H9 L14 32 Q14 11 30 9Z" fill="#fbbf24" stroke="#b45309" stroke-width="2.5"/>' +
      '<circle cx="30" cy="50" r="5" fill="#b45309"/><path d="M22 9 Q30 1 38 9" stroke="#d93636" stroke-width="4" fill="none"/></svg>',
    star: '<svg viewBox="0 0 60 60" aria-hidden="true"><path d="M30 6 L37 22 L54 23 L41 34 L45 51 L30 42 L15 51 L19 34 L6 23 L23 22Z" fill="#fbbf24" stroke="#d97706" stroke-width="2"/></svg>',
    edge: '<svg viewBox="0 0 60 60" aria-hidden="true"><rect x="2" y="8" width="56" height="44" rx="6" fill="#1e6fb8"/><path d="M8 8 H34 L30 18 L36 29 L30 41 L34 52 H8 Q2 52 2 46 V14 Q2 8 8 8Z" fill="#fff" stroke="#93c5fd" stroke-width="2"/>' +
      '<path d="M41 22 q4 -4 8 0 M41 38 q4 -4 8 0" stroke="#bfdbfe" stroke-width="2.5" fill="none"/><path d="M7 30 H20 M15 23 L23 30 L15 37" stroke="#1f2937" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
  };

  var BOLT = '<path d="M33 3 L11 33 H26 L21 57 L45 24 H30Z" ';      // Polar Expedition Section 5: snow power
  ART.zero = '<svg viewBox="0 0 60 60" aria-hidden="true">' + BOLT + 'fill="#fbbf24" stroke="#b45309" stroke-width="3" stroke-linejoin="round"/></svg>';

  var STICKERS = {
    hat: '<path d="M18 62 Q48 -4 80 50 Z" fill="#d93636"/><circle cx="80" cy="48" r="9" fill="#fff"/><rect x="12" y="56" width="62" height="16" rx="8" fill="#fff"/>',
    snowflake: '<g stroke="#2f7fd8" stroke-width="6" stroke-linecap="round"><path d="M50 12 V88 M17 31 L83 69 M17 69 L83 31"/>' +
      '<path d="M40 18 L50 26 L60 18 M40 82 L50 74 L60 82"/></g>',
    magnifier: '<circle cx="42" cy="42" r="22" fill="#cfe8ff" stroke="#374151" stroke-width="7"/><path d="M58 58 L82 82" stroke="#92400e" stroke-width="11" stroke-linecap="round"/>',
    tree: '<rect x="44" y="74" width="12" height="16" fill="#92400e"/><path d="M50 10 L80 76 L20 76Z" fill="#15803d"/>' +
      '<circle cx="40" cy="56" r="5" fill="#ef4444"/><circle cx="58" cy="64" r="5" fill="#fbbf24"/><circle cx="52" cy="40" r="5" fill="#3b82f6"/>',
    bell: '<path d="M50 14 Q74 18 74 50 L80 70 H20 L26 50 Q26 18 50 14Z" fill="#fbbf24" stroke="#b45309" stroke-width="3"/>' +
      '<circle cx="50" cy="76" r="7" fill="#b45309"/><path d="M38 14 Q50 4 62 14" stroke="#d93636" stroke-width="5" fill="none"/>',
    medal: '<path d="M34 8 L50 40 L66 8" stroke="#d93636" stroke-width="10" fill="none"/><circle cx="50" cy="62" r="24" fill="#fbbf24" stroke="#b45309" stroke-width="4"/>' +
      '<path d="M50 48 L54 58 L65 58 L56 65 L59 76 L50 69 L41 76 L44 65 L35 58 L46 58Z" fill="#fff"/>',
    // Tobbo's Coding Quest: compass (Bigger Board), loops, magic wand (Make a Move), signpost, counting beads, sleigh.
    compass: '<circle cx="50" cy="50" r="30" fill="#fff" stroke="#2f7fd8" stroke-width="6"/><path d="M50 24 L58 50 L50 76 L42 50Z" fill="#d93636"/>' +
      '<path d="M50 50 L58 50 L50 76 L42 50Z" fill="#94a3b8"/><circle cx="50" cy="50" r="4" fill="#1f2937"/>',
    loops: '<circle cx="38" cy="50" r="20" fill="none" stroke="#f59e0b" stroke-width="8"/><circle cx="62" cy="50" r="20" fill="none" stroke="#2f7fd8" stroke-width="8"/>' +
      '<path d="M18 50 l-6 -8 M18 50 l8 -6" stroke="#b45309" stroke-width="5" stroke-linecap="round"/>',
    magic: '<path d="M26 78 L64 40" stroke="#1f2937" stroke-width="9" stroke-linecap="round"/><path d="M58 46 L70 34" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' +
      '<path d="M70 14 L74 26 L86 30 L74 34 L70 46 L66 34 L54 30 L66 26Z" fill="#fbbf24"/><circle cx="34" cy="30" r="4" fill="#a855f7"/><circle cx="80" cy="60" r="4" fill="#2f7fd8"/>',
    signpost: '<rect x="46" y="20" width="8" height="66" rx="3" fill="#92400e"/><path d="M20 26 H60 L70 34 L60 42 H20Z" fill="#2b8a45"/>' +
      '<path d="M80 48 H40 L30 56 L40 64 H80Z" fill="#2f7fd8"/>',
    abacus: '<rect x="18" y="20" width="64" height="60" rx="6" fill="none" stroke="#92400e" stroke-width="6"/>' +
      '<path d="M18 40 H82 M18 60 H82" stroke="#92400e" stroke-width="3"/>' +
      '<circle cx="32" cy="40" r="7" fill="#d93636"/><circle cx="47" cy="40" r="7" fill="#d93636"/><circle cx="68" cy="40" r="7" fill="#d93636"/>' +
      '<circle cx="32" cy="60" r="7" fill="#2f7fd8"/><circle cx="54" cy="60" r="7" fill="#2f7fd8"/><circle cx="69" cy="60" r="7" fill="#2f7fd8"/>',
    sleigh: '<path d="M18 46 H70 Q78 46 78 56 Q78 66 66 66 H26 Q18 66 18 56Z" fill="#d93636"/><path d="M14 74 H80 Q90 74 88 64" stroke="#b45309" stroke-width="5" fill="none" stroke-linecap="round"/>' +
      '<path d="M30 66 V74 M64 66 V74" stroke="#b45309" stroke-width="5"/><rect x="28" y="32" width="18" height="16" rx="2" fill="#2b8a45"/><rect x="50" y="36" width="14" height="12" rx="2" fill="#fbbf24"/>',
    // Tobbo's Polar Expedition: turn arrow (Which Way, Tobbo?), finish flag, forked path, number dial, snow power, mountain.
    turn: '<path d="M32 82 V52 Q32 34 50 34 H62" stroke="#0f766e" stroke-width="12" stroke-linecap="round" fill="none"/><path d="M58 16 L84 34 L58 52Z" fill="#0f766e"/>',
    flag: '<rect x="26" y="16" width="7" height="68" rx="3" fill="#92400e"/><path d="M33 20 H78 V52 H33Z" fill="#fff" stroke="#1f2937" stroke-width="3"/>' +
      '<path d="M33 20 H48 V36 H33Z M63 20 H78 V36 H63Z M48 36 H63 V52 H48Z" fill="#1f2937"/>',
    fork: '<path d="M50 86 V58 L26 30 M50 58 L74 30" stroke="#2f7fd8" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' +
      '<path d="M14 36 L18 14 L38 24Z" fill="#2b8a45"/><path d="M86 36 L82 14 L62 24Z" fill="#d93636"/>',
    dial: '<circle cx="50" cy="52" r="32" fill="#fff" stroke="#be185d" stroke-width="7"/><path d="M50 52 L66 34" stroke="#1f2937" stroke-width="7" stroke-linecap="round"/>' +
      '<circle cx="50" cy="52" r="6" fill="#1f2937"/><g fill="#be185d"><circle cx="50" cy="28" r="4"/><circle cx="26" cy="52" r="4"/><circle cx="74" cy="52" r="4"/><circle cx="33" cy="35" r="4"/></g>',
    power: '<rect x="20" y="30" width="54" height="40" rx="7" fill="#fff" stroke="#6d28d9" stroke-width="6"/><rect x="76" y="42" width="8" height="16" rx="3" fill="#6d28d9"/>' +
      '<path d="M50 32 L34 54 H46 L42 69 L60 46 H48Z" fill="#fbbf24" stroke="#b45309" stroke-width="2"/>',
    mountain: '<path d="M10 80 L40 28 L58 58 L66 46 L90 80Z" fill="#5b8fc9"/><path d="M40 28 L51 47 L43 44 L37 50 L30 45Z" fill="#fff"/>' +
      '<rect x="38.5" y="10" width="4" height="20" rx="2" fill="#92400e"/><path d="M42 10 L58 16 L42 22Z" fill="#d93636"/>',
    // Tobbo's Game Workshop: gamepad (You Are in Control), seal, trophy, dice, two switches, toolbox.
    gamepad: '<path d="M28 34 H72 Q88 34 90 56 Q91 74 80 74 Q74 74 66 62 H34 Q26 74 20 74 Q9 74 10 56 Q12 34 28 34Z" fill="#5b21b6"/>' +
      '<path d="M27 42 H34 V48 H40 V55 H34 V61 H27 V55 H21 V48 H27Z" fill="#fff"/><circle cx="66" cy="54" r="5" fill="#facc15"/><circle cx="77" cy="46" r="5" fill="#4ade80"/>',
    seal: '<path d="M8 66 Q14 58 26 62 Q42 64 52 48 Q54 26 70 24 Q86 24 87 38 Q88 50 80 62 Q74 78 52 78 Q30 79 20 72 Q12 78 6 76 Q4 70 8 66Z" fill="#64748b"/>' +
      '<path d="M58 68 L50 86 Q62 88 70 72Z" fill="#475569"/><path d="M62 46 Q66 62 78 60 Q86 50 87 40 Q78 50 62 46Z" fill="#cbd5e1"/>' +
      '<circle cx="73" cy="34" r="3.5" fill="#0f172a"/><ellipse cx="86" cy="38" rx="4.5" ry="3.5" fill="#0f172a"/><path d="M80 43 L70 45 M80 46 L71 50" stroke="#0f172a" stroke-width="1.5"/>',
    trophy: '<path d="M30 18 H70 V40 Q70 60 50 60 Q30 60 30 40Z" fill="#fbbf24" stroke="#b45309" stroke-width="3"/><path d="M30 24 H18 Q18 44 33 46 M70 24 H82 Q82 44 67 46" stroke="#b45309" stroke-width="5" fill="none"/>' +
      '<rect x="46" y="60" width="8" height="12" fill="#b45309"/><rect x="32" y="72" width="36" height="10" rx="3" fill="#92400e"/>',
    dice: '<rect x="22" y="22" width="56" height="56" rx="11" fill="#fff" stroke="#be185d" stroke-width="6"/><g fill="#be185d"><circle cx="37" cy="37" r="5.5"/><circle cx="63" cy="37" r="5.5"/><circle cx="50" cy="50" r="5.5"/>' +
      '<circle cx="37" cy="63" r="5.5"/><circle cx="63" cy="63" r="5.5"/></g>',
    switches: '<rect x="18" y="26" width="64" height="20" rx="10" fill="#15803d"/><circle cx="71" cy="36" r="8" fill="#fff"/><rect x="18" y="54" width="64" height="20" rx="10" fill="#64748b"/><circle cx="29" cy="64" r="8" fill="#fff"/>',
    toolbox: '<path d="M38 36 V26 H62 V36" stroke="#1f2937" stroke-width="6" fill="none"/><rect x="16" y="36" width="68" height="40" rx="5" fill="#d93636"/><rect x="16" y="50" width="68" height="6" fill="#8f1f28"/><rect x="44" y="46" width="12" height="14" rx="2" fill="#fbbf24"/>'
  };
  function stickerSVG(name) {
    return '<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false"><circle cx="50" cy="50" r="48" fill="#fff8e1" stroke="#f59e0b" stroke-width="3"/>' +
      (STICKERS[name] || "") + '</svg>';
  }

  var BLOCK_ICON = {
    up: '<path d="M30 10 L50 32 H38 V52 H22 V32 H10Z"/>',
    down: '<path d="M30 50 L50 28 H38 V8 H22 V28 H10Z"/>',
    left: '<path d="M10 30 L32 10 V22 H52 V38 H32 V50Z"/>',
    right: '<path d="M50 30 L28 10 V22 H8 V38 H28 V50Z"/>',
    gift: '<rect x="12" y="24" width="36" height="26" rx="3"/><rect x="9" y="17" width="42" height="9" rx="2"/>' +
      '<path d="M30 17 Q18 5 16 13 Q16 18 30 17 Q42 18 44 13 Q42 5 30 17Z"/>',
    repeat: '<path d="M14 26 A16 16 0 0 1 44 20 L50 14 V32 H32 L38 26 A9 9 0 0 0 21 28Z"/><path d="M46 34 A16 16 0 0 1 16 40 L10 46 V28 H28 L22 34 A9 9 0 0 0 39 32Z"/>'
  };
  // Section 5 action blocks: purple ones are things Tobbo does, teal ones are things the world does.
  BLOCK_ICON.jump = '<rect x="12" y="50" width="36" height="5" rx="2.5"/><circle cx="30" cy="19" r="10"/>' +
    '<rect x="19" y="34" width="4" height="9" rx="2"/><rect x="28" y="33" width="4" height="12" rx="2"/><rect x="37" y="34" width="4" height="9" rx="2"/>';
  BLOCK_ICON.dance = '<circle cx="30" cy="12" r="7"/><ellipse cx="30" cy="32" rx="9" ry="12"/>' +
    '<path d="M23 27 L11 14 M37 27 L49 38 M26 42 L18 55 M34 42 L42 55" stroke="currentColor" stroke-width="5" stroke-linecap="round" fill="none"/>';
  BLOCK_ICON.sing = '<ellipse cx="21" cy="46" rx="10" ry="7.5"/><rect x="27" y="9" width="5" height="38"/><path d="M32 9 Q48 13 47 30 Q41 20 32 22Z"/>';
  BLOCK_ICON.ring = '<path d="M30 7 Q46 9 46 31 L51 43 H9 L14 31 Q14 9 30 7Z"/><circle cx="30" cy="50" r="5"/>';
  BLOCK_ICON.lights = '<path d="M25 5 L30 21 L46 26 L30 31 L25 47 L20 31 L4 26 L20 21Z"/><path d="M46 37 L48.5 45.5 L57 48 L48.5 50.5 L46 59 L43.5 50.5 L35 48 L43.5 45.5Z"/>';
  BLOCK_ICON.snow = '<path d="M14 31 Q7 31 7 24 Q7 16 16 17 Q18 8 28 9 Q37 9 40 17 Q51 15 52 24 Q53 31 45 31Z"/>' +
    '<circle cx="17" cy="41" r="3.5"/><circle cx="31" cy="45" r="3.5"/><circle cx="45" cy="40" r="3.5"/><circle cx="23" cy="54" r="3.5"/><circle cx="39" cy="54" r="3.5"/>';
  // Tobbo's Coding Quest Section 3: the magic move block (a wand with a star) runs the child's own move.
  BLOCK_ICON.magic = '<path d="M8 52 L34 26" stroke="currentColor" stroke-width="7" stroke-linecap="round" fill="none"/>' +
    '<path d="M42 4 L46 15 L57 18 L46 22 L42 33 L38 22 L27 18 L38 15Z"/><circle cx="20" cy="16" r="3.5"/><circle cx="52" cy="44" r="3.5"/>';
  // Tobbo's Coding Quest Section 4: the if blocks (a question mark and the thing Tobbo looks for).
  var ASK = '<path d="M7 19 Q7 6 18 6 Q29 6 29 16 Q29 23 20 27 L20 34" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><circle cx="20" cy="45" r="4.5"/>';
  BLOCK_ICON["if-snowman"] = ASK + '<circle cx="44" cy="44" r="11"/><circle cx="44" cy="24" r="8"/>';
  BLOCK_ICON["if-gift"] = ASK + '<rect x="33" y="30" width="22" height="20" rx="2"/><rect x="31" y="24" width="26" height="7" rx="2"/><path d="M44 24 Q36 14 35 20 Q35 24 44 24 Q53 24 53 20 Q52 14 44 24Z"/>';
  // Tobbo's Coding Quest Section 5: the counter is an abacus (the counter box, and the "counter" in a repeat counter block).
  // Add one is a big "+1"; repeat counter is the repeat arrows with a purple abacus badge.
  function abacus(c) {
    return '<rect x="6" y="10" width="48" height="40" rx="5" fill="none" stroke="' + c + '" stroke-width="4"/>' +
      '<path d="M8 23 H52 M8 37 H52" stroke="' + c + '" stroke-width="2.5"/><g fill="' + c + '"><circle cx="16" cy="23" r="5.5"/>' +
      '<circle cx="27" cy="23" r="5.5"/><circle cx="16" cy="37" r="5.5"/><circle cx="44" cy="37" r="5.5"/></g>';
  }
  BLOCK_ICON.counter = abacus("currentColor");
  BLOCK_ICON.count = '<path d="M7 30 H29 M18 19 V41" stroke="currentColor" stroke-width="7" stroke-linecap="round" fill="none"/>' +
    '<path d="M37 21 L46 13 H51 V47 H44 V24 L37 29Z"/>';
  BLOCK_ICON["repeat-counter"] = '<g transform="scale(.78)">' + BLOCK_ICON.repeat + '</g>' +
    '<g transform="translate(29 29) scale(.52)"><rect x="-2" y="-2" width="64" height="64" rx="12" fill="#6d28d9" stroke="#fff" stroke-width="4"/>' + abacus("#fff") + '</g>';
  // Tobbo's Polar Expedition Section 1: forward has the same arrowheads as the one that shows the way Tobbo faces; turns are quarter-turn arrows.
  BLOCK_ICON.forward = '<path d="M13 31 L30 14 L47 31 M13 49 L30 32 L47 49" stroke="currentColor" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>';
  BLOCK_ICON["turn-right"] = '<path d="M16 52 V34 Q16 21 29 21 H36" stroke="currentColor" stroke-width="8.5" stroke-linecap="round" fill="none"/><path d="M34 6 L54 21 L34 36Z"/>';
  BLOCK_ICON["turn-left"] = '<path d="M44 52 V34 Q44 21 31 21 H24" stroke="currentColor" stroke-width="8.5" stroke-linecap="round" fill="none"/><path d="M26 6 L6 21 L26 36Z"/>';
  // Section 2: repeat until is the repeat arrows with a badge that shows what Tobbo waits for (snowman, edge of the snow, tree or igloo).
  // The if / else blocks of turning puzzles use the same edge shape.
  var EDGE_SHAPE = '<path d="M8 30 H34 M24 18 L36 30 L24 42" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M47 8 V52" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 11"/>';
  [["snowman", '<circle cx="30" cy="41" r="15"/><circle cx="30" cy="17" r="11"/>'], ["edge", EDGE_SHAPE],
   ["tree", '<path d="M30 4 L52 46 H8Z"/><rect x="25" y="44" width="10" height="12"/>'],
   ["igloo", '<path d="M5 50 Q5 12 30 12 Q55 12 55 50 H39 Q39 36 30 36 Q21 36 21 50Z"/>']].forEach(function (u) {
    BLOCK_ICON["until-" + u[0]] = untilIcon(u[1]);
  });
  function untilIcon(shape) {
    return '<g transform="scale(.78)">' + BLOCK_ICON.repeat + '</g><g transform="translate(26 26) scale(.57)" color="#fff" fill="#fff">' +
      '<rect x="-3" y="-3" width="66" height="66" rx="12" fill="#3b1d00" stroke="#f59e0b" stroke-width="4"/>' + shape + '</g>';
  }
  BLOCK_ICON["if-edge"] = ASK + '<g transform="translate(27 16) scale(.58)">' + EDGE_SHAPE + '</g>';
  // Section 4: My move with a number is the magic wand with a number sign; repeat number is the repeat arrows with a pink number sign.
  var NUM_BADGE = '<g transform="translate(29 29) scale(.52)"><rect x="-2" y="-2" width="64" height="64" rx="12" fill="#831843" stroke="#fff" stroke-width="4"/>' +
    '<path d="M24 11 L18 49 M42 11 L36 49 M11 23 H50 M9 38 H48" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none"/></g>';
  BLOCK_ICON["magic-number"] = '<g transform="scale(.8)">' + BLOCK_ICON.magic + '</g>' + NUM_BADGE;
  BLOCK_ICON["repeat-number"] = '<g transform="scale(.78)">' + BLOCK_ICON.repeat + '</g>' + NUM_BADGE;
  // Section 5: power up and power down are a bolt with + or -; the questions about the power show a 0.
  var ZERO_SHAPE = '<ellipse cx="30" cy="30" rx="15" ry="22" stroke="currentColor" stroke-width="9" fill="none"/>';
  BLOCK_ICON.power = BOLT + '/>';
  BLOCK_ICON["power-up"] = '<g transform="translate(-9 3) scale(.9)">' + BOLT + '/></g><path d="M40 38 H57 M48.5 29.5 V46.5" stroke="currentColor" stroke-width="6.5" stroke-linecap="round" fill="none"/>';
  BLOCK_ICON["power-down"] = '<g transform="translate(-9 3) scale(.9)">' + BOLT + '/></g><path d="M40 38 H57" stroke="currentColor" stroke-width="6.5" stroke-linecap="round" fill="none"/>';
  BLOCK_ICON["until-zero"] = untilIcon(ZERO_SHAPE);
  BLOCK_ICON["if-zero"] = ASK + '<g transform="translate(27 16) scale(.58)">' + ZERO_SHAPE + '</g>';
  var WAY_MARK = '<span class="bc-way" aria-hidden="true"><svg viewBox="0 0 40 26" focusable="false"><path d="M20 3 L37 23 H3Z"/></svg></span>';
  var TAP_ICON = '<svg class="bc-tap-ico" viewBox="0 0 60 60" aria-hidden="true" focusable="false"><circle cx="30" cy="30" r="9" fill="currentColor"/>' +
    '<circle cx="30" cy="30" r="17" fill="none" stroke="currentColor" stroke-width="4"/><circle cx="30" cy="30" r="25" fill="none" stroke="currentColor" stroke-width="3" opacity=".5"/></svg>';
  var BLOCK_NAME = { up: "Up", down: "Down", left: "Left", right: "Right", gift: "Pick up", repeat: "Repeat",
    jump: "Jump", dance: "Dance", sing: "Sing", ring: "Ring the bell", lights: "Lights on", snow: "Make it snow", magic: "Magic move",
    "if-snowman": "If snowman", "if-gift": "If {gift}", count: "Add one", "repeat-counter": "Repeat counter",
    forward: "Forward", "turn-left": "Turn left", "turn-right": "Turn right",
    "until-snowman": "Until snowman", "until-edge": "Until edge", "until-tree": "Until {place}", "if-edge": "If edge",
    "magic-number": "My move", "repeat-number": "Repeat number",
    "power-up": "Power up", "power-down": "Power down", "until-zero": "Until power", "if-zero": "If power" };
  // "What do these blocks do?" ("guide" in the course's course.json): one plain sentence or two for each block.
  var BLOCK_HELP = {
    up: "Tobbo walks one square up.", down: "Tobbo walks one square down.", left: "Tobbo walks one square left.", right: "Tobbo walks one square right.",
    jump: "Tobbo jumps.", dance: "Tobbo dances.", sing: "Tobbo sings a song.", ring: "The bell rings.", lights: "The lights come on.", snow: "Snow falls.",
    forward: "Tobbo walks one square, the way Tobbo is facing.",
    "turn-left": "Tobbo turns left on the spot. Tobbo stays on the same square.",
    "turn-right": "Tobbo turns right on the spot. Tobbo stays on the same square.",
    gift: "Tobbo picks up the {gift} on Tobbo's square.",
    repeat: "Tobbo does the blocks inside again and again. You choose how many times.",
    "until-snowman": "Tobbo does the blocks inside again and again, and stops when there is a snowman ahead.",
    "until-edge": "Tobbo does the blocks inside again and again, and stops when the edge of the snow is ahead.",
    "until-tree": "Tobbo does the blocks inside again and again, and stops at the {home}.",
    "if-snowman": "Tobbo looks one square ahead. Is there a snowman? If yes, Tobbo does the yes box. If no, Tobbo does the else box.",
    "if-gift": "Tobbo looks one square ahead. Is there a {gift}? If yes, Tobbo does the yes box. If no, Tobbo does the else box.",
    "if-edge": "Tobbo looks ahead. Is it the edge of the snow? If yes, Tobbo does the yes box. If no, Tobbo does the else box.",
    "magic-number": "Tobbo does all the blocks in the pink box. The number tells the pink box how many.",
    "repeat-number": "This goes in the pink box. It repeats as many times as the number you give my move.",
    magic: "Tobbo does all the blocks in the pink box.",
    count: "The counter goes up by one.",
    "repeat-counter": "Tobbo does the blocks inside again and again. The counter says how many times.",
    "power-up": "The power goes up by one.",
    "power-down": "The power goes down by one.",
    "until-zero": "Tobbo does the blocks inside again and again, and stops when the power is 0.",
    "if-zero": "Tobbo checks the power. Is it 0? If yes, Tobbo does the yes box. If no, Tobbo does the else box."
  };
  // Tobbo's Coding Quest: the if block has an arrow that shows where Tobbo looks, and no else box.
  var IF_HELP = {
    "if-snowman": "Tobbo looks the way the arrow points. If there is a snowman, Tobbo does the blocks inside.",
    "if-gift": "Tobbo looks the way the arrow points. If there is a {gift}, Tobbo does the blocks inside."
  };
  // Section 6 free path: Tobbo's footprints (two little three-toed feet), turned to the way Tobbo walked.
  var FOOT = '<svg viewBox="0 0 60 60" aria-hidden="true" focusable="false"><g fill="#5b8fc9">' +
    '<path d="M17 46 L11 33 L17 36 L19 27 L22 36 L28 33 L23 46Z"/><path d="M37 33 L31 20 L37 23 L39 14 L42 23 L48 20 L43 33Z"/></g></svg>';
  var SRC_NAME = { pip: "Tobbo", bell: "the bell", tree: "the {home}", snowman: "the snowman" };
  function blockIcon(op) {
    if (op === "until-tree" && !xmasOn()) op = "until-igloo";
    return '<svg class="bc-block-ico" viewBox="0 0 60 60" aria-hidden="true" focusable="false"><g fill="currentColor">' + BLOCK_ICON[op] + '</g></svg>';
  }

  // A course with "words" (Tobbo's Polar Expedition) writes the block's name under its picture.
  function blockFace(op, withWords) {
    return blockIcon(op) + (withWords ? '<span class="bc-block-word">' + words(BLOCK_NAME[op]) + '</span>' : "");
  }

  // ---------- Voice and sounds ----------
  // Tobbo speaks with a voice from the device or browser. Every English voice gets a score, so the most natural one is used:
  // a natural child's voice, then other natural voices, then Google and downloaded voices, then the rest. British English wins a tie.
  var voice = null, talking = 0, talkId = 0, VOICE_KEY = "computelounge-pip-voice";      // one choice for all the Tobbo courses, on this device
  var CHILD = /\b(maisie|ana)\b/i, NATURAL = /natural|neural|premium|siri/i;
  var ROBOT = /compact|espeak|eloquence|\b(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley|albert|bad news|bahh|bells|boing|bubbles|cellos|good news|jester|organ|superstar|trinoids|whisper|wobble|zarvox|fred|junior|kathy|ralph)\b/i;
  function voiceScore(v) {
    var name = v.name + " " + v.voiceURI, lang = v.lang.replace("_", "-").toLowerCase();
    return (NATURAL.test(name) ? (CHILD.test(name) ? 60 : 50) : /enhanced/i.test(name) ? 40 : /google/i.test(name) ? 35 : ROBOT.test(name) ? 0 : 20) +
      (lang === "en-gb" ? 5 : /^en-(au|ie|nz)/.test(lang) ? 3 : lang === "en-us" ? 2 : 0);
  }
  function voiceList() {      // the English voices, best first
    if (!("speechSynthesis" in window)) return [];
    return window.speechSynthesis.getVoices().filter(function (v) { return /^en([-_]|$)/i.test(v.lang || ""); })
      .map(function (v, i) { return { v: v, i: i, s: voiceScore(v) }; })
      .sort(function (a, b) { return b.s - a.s || a.i - b.i; }).map(function (x) { return x.v; });
  }
  function chosenVoice() { try { return localStorage.getItem(VOICE_KEY) || ""; } catch (e) { return ""; } }
  function pickVoice() {
    var list = voiceList(), mine = chosenVoice();
    voice = list.filter(function (v) { return v.voiceURI === mine; })[0] || list[0] || null;
    document.querySelectorAll("[data-bc-voice]").forEach(fillVoices);
  }
  // The "Tobbo's voice" list in the Grown-ups menu. Hidden when there is nothing to choose.
  function fillVoices(select) {
    var list = voiceList(), mine = chosenVoice();
    select.innerHTML = "";
    select.appendChild(new Option("Best voice on this device", ""));
    list.forEach(function (v) { select.appendChild(new Option(v.name.replace(/^Microsoft /, "") + " (" + v.lang.replace("_", "-") + ")", v.voiceURI)); });
    select.value = list.some(function (v) { return v.voiceURI === mine; }) ? mine : "";
    select.closest(".bc-setting").hidden = list.length < 2;
  }
  if ("speechSynthesis" in window) {
    pickVoice();
    window.speechSynthesis.onvoiceschanged = pickVoice;      // some browsers find their best voices a moment later
  }
  function hush() { talkId++; talking = 0; try { if ("speechSynthesis" in window) window.speechSynthesis.cancel(); } catch (e) { /* no voice */ } }
  // One sentence at a time: a short natural pause between them, and Chrome does not cut off long text.
  function speak(text) {
    if (!state.voice || !("speechSynthesis" in window)) return;
    hush();
    var id = talkId, parts = words(text).match(/[^.!?]+[.!?]*["']?\s*/g) || [];
    function say(from, v) {
      parts.slice(from).forEach(function (part, k) {
        var u = new SpeechSynthesisUtterance(part.trim()), natural = v && NATURAL.test(v.name + " " + v.voiceURI);
        if (v) u.voice = v;
        u.lang = v ? v.lang.replace("_", "-") : "en-GB";
        u.rate = natural ? 0.95 : 0.9;
        u.pitch = natural ? (CHILD.test(v.name) ? 1 : 1.08) : 1.12;      // a big pitch change makes a natural voice sound like a robot
        u.onend = function () { if (id === talkId) talking = Math.max(0, talking - 1); };
        u.onerror = function () {
          if (id !== talkId) return;
          var spare = v && !v.localService && voiceList().filter(function (x) { return x.localService; })[0];
          if (!spare) { talking = 0; return; }
          hush(); id = talkId; talking = parts.length - from - k;      // an online voice with no internet: go on with a voice on the device
          say(from + k, spare);
        };
        window.speechSynthesis.speak(u);
      });
    }
    talking = parts.length;
    try { say(0, voice); } catch (e) { talking = 0; /* no voice on this device */ }
  }

  var audio = null;
  function unlockAudio() {
    if (audio || !(window.AudioContext || window.webkitAudioContext)) return;
    try { audio = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { audio = null; }
  }
  function tone(freq, start, length, type, volume) {
    if (!audio || !state.sound) return;
    var t = audio.currentTime + start, osc = audio.createOscillator(), gain = audio.createGain();
    osc.type = type || "sine";
    osc.frequency.setValueAtTime(freq, t);
    gain.gain.setValueAtTime(0.0001, t);
    gain.gain.exponentialRampToValueAtTime(volume || 0.15, t + 0.01);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + length);
    osc.connect(gain); gain.connect(audio.destination);
    osc.start(t); osc.stop(t + length + 0.02);
  }
  var SOUND = {
    tap: function () { tone(880, 0, 0.06, "triangle", 0.08); },
    turn: function () { tone(440, 0, 0.08, "sine", 0.1); tone(587, 0.06, 0.08, "sine", 0.08); },
    step: function () { tone(523, 0, 0.09, "triangle", 0.1); tone(659, 0.05, 0.08, "triangle", 0.07); },
    pick: function () { tone(1047, 0, 0.12, "sine", 0.12); tone(1319, 0.08, 0.15, "sine", 0.1); },
    oops: function () { tone(220, 0, 0.18, "square", 0.05); tone(165, 0.15, 0.25, "square", 0.05); },
    jump: function () { tone(392, 0, 0.12, "triangle", 0.12); tone(784, 0.1, 0.18, "triangle", 0.12); },
    dance: function () { [523, 659, 784, 659, 523, 659].forEach(function (f, i) { tone(f, i * 0.15, 0.12, "triangle", 0.1); }); },
    sing: function () { [659, 659, 659, 0, 659, 659, 659].forEach(function (f, i) { if (f) tone(f, i * 0.17, i === 2 || i === 6 ? 0.3 : 0.14, "sine", 0.13); }); },
    ring: function () { [0, 0.3].forEach(function (t) { tone(1319, t, 0.6, "sine", 0.12); tone(2637, t, 0.35, "sine", 0.05); }); },
    lights: function () { [1568, 2093, 2637, 3136, 2637].forEach(function (f, i) { tone(f, i * 0.1, 0.15, "sine", 0.06); }); },
    snow: function () { [1047, 880, 784, 659].forEach(function (f, i) { tone(f, i * 0.28, 0.4, "sine", 0.06); }); },
    yes: function () { tone(784, 0, 0.1, "sine", 0.1); tone(1175, 0.08, 0.14, "sine", 0.1); },
    no: function () { tone(392, 0, 0.12, "triangle", 0.06); },
    win: function () { [784, 988, 1175, 1568, 1175, 1568].forEach(function (f, i) { tone(f, i * 0.12, 0.4, "sine", 0.12); }); }
  };

  // ---------- Helpers ----------
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html !== undefined) e.innerHTML = html;
    return e;
  }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, reduce ? Math.min(ms, 250) : ms); }); }
  // A soft, endless snowfall for the first screen and the course page: little flakes drifting down around Tobbo.
  // Pure decoration (aria-hidden, no clicks); the CSS stops the movement when reduced motion is on.
  function snowLayer(front, calm) {
    var layer = el("div", "bc-snowdrift" + (front ? " bc-snowdrift--front" : "") + (calm ? " bc-snowdrift--calm" : ""));
    layer.setAttribute("aria-hidden", "true");
    for (var i = front ? 100 : 0; i < (front ? 114 : 26); i++) {     // the front layer uses other numbers, so its flakes sit in other places
      var f = el("span");
      f.style.left = ((i * 37) % 96 + 2) + "%";
      f.style.setProperty("--size", (5 + (i * 5) % 7) + "px");
      f.style.setProperty("--top", ((i * 53) % 90 + 4) + "%");       // where a flake rests when motion is reduced
      if (calm) {                                  // Tobbo's Coding Quest: all flakes fall at nearly the same speed, and every one sways (8 to 10 seconds)
        f.style.setProperty("--fall", (8 + (i * 7) % 3) + "s");
        f.style.setProperty("--sway", (6 + (i * 5) % 7) + "px");
        f.style.setProperty("--sway-time", (2.5 + (i * 7) % 5 / 4) + "s");
        f.style.animationDelay = "-" + ((i * 7) % 10) + "s, -" + ((i * 3) % 5) + "s";
      } else {
        f.style.animationDuration = (5 + (i * 3) % 5) + "s";
        f.style.animationDelay = "-" + ((i * 7) % 10) + "s";      // start part-way down, so the snow is already falling
      }
      layer.appendChild(f);
    }
    return layer;
  }
  function realCode(lines) {
    var pre = el("pre", "bc-realcode");
    pre.textContent = lines.join("\n");
    return pre.outerHTML;
  }
  var CERT_SAY = "You wrote real code! You are a coder!";
  function starsHTML(n, size) {
    var out = "";
    for (var i = 1; i <= 3; i++) out += '<span class="bc-star' + (i <= n ? " is-on" : "") + (size ? " bc-star--" + size : "") + '" aria-hidden="true">&#9733;</span>';
    return out;
  }

  // ---------- The game on a section page ----------
  function Game(root, data) {
    this.root = root;
    this.data = data;
    if (data.reorder) root.classList.add("bc-reorder");     // grab cursor on placed blocks (desktop)
    this.index = 0;
    this.program = [];
    this.target = null;      // the repeat block that new blocks go into, or null for the main code
    this.routine = [];       // magic move puzzles: the blocks of the child's own move
    this.into = "main";      // magic move puzzles: the card new blocks go into ("main" or "routine")
    this.map = 0;            // puzzles with several maps (Section 4): the map on screen
    this.mapsDone = {};      // ... and the maps the last run got right (a tick on the map button)
    this.running = false;
    this.started = false;
    this.runId = 0;          // Stop (Tobbo's Coding Quest): a run that is not the latest one has been stopped and must do nothing more
    this.sleepers = [];      // the pauses of the run on screen, so Stop can end them at once
    this.hintLevel = 0;      // 0 none, 1 first block, 2 the whole plan
    this.shown = false;      // the child tapped "Show me the answer": that puzzle gives 1 star
    if (data.help) root.classList.add("bc-app--help");
    if (data.words) root.classList.add("bc-app--words");
    if (FIRST) root.classList.add("bc-app--young");         // Code with Tobbo: bigger lesson buttons with pictures (children who cannot read yet)
    this.build();
  }

  Game.prototype.build = function () {
    var g = this;
    Array.prototype.slice.call(g.root.children).forEach(function (n) { if (!n.hasAttribute("data-bc-data")) n.remove(); });
    g.dots = el("ol", "bc-dots");
    g.dots.setAttribute("aria-label", "Puzzles");
    g.top = el("div", "bc-top");
    g.say = el("p", "bc-say");
    g.say.setAttribute("aria-live", "polite");
    g.hear = el("button", "bc-icon-btn bc-hear", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4zM16 9a4 4 0 0 1 0 6M18.5 6.5a8 8 0 0 1 0 11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    g.hear.type = "button";
    g.hear.setAttribute("aria-label", "Hear it again");
    g.hear.addEventListener("click", function () { speak(g.instruction()); });
    if (g.data.help) {      // Tobbo's Coding Quest: a Menu button (back to the course page), above the puzzle numbers
      g.back = el("button", "bc-small-button bc-back", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4l-8 8 8 8" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Menu</span>');
      g.back.type = "button";
      g.back.setAttribute("aria-label", "Back to the menu");
      g.back.addEventListener("click", function () { g.goBack(); });
    }
    g.top.appendChild(g.say);
    g.top.appendChild(g.hear);

    g.board = el("div", "bc-board");
    g.play = el("div", "bc-play");
    g.stage = el("div", "bc-stage");
    g.maps = el("div", "bc-maps");           // Section 4: Map 1, Map 2, Map 3 buttons (hidden on other puzzles)
    g.maps.setAttribute("aria-label", "Maps");
    g.maps.hidden = true;
    g.stage.appendChild(g.maps);
    // Section 5: the counter box above the board (a bead and a big number). Shown on puzzles with the add one block.
    g.counter = el("div", "bc-counter", '<span class="bc-counter-bead" aria-hidden="true">' + blockIcon("counter") + '</span>' +
      '<span class="bc-counter-label">Counter</span><span class="bc-counter-num">0</span>');
    g.counter.setAttribute("role", "status");
    g.counter.hidden = true;
    g.stage.appendChild(g.counter);
    g.stage.appendChild(g.board);

    g.strip = el("div", "bc-strip");
    g.strip.setAttribute("aria-label", "Tobbo's code");
    g.strip.addEventListener("click", function (e) { if (e.target === g.strip || e.target.classList.contains("bc-strip-end")) { g.target = null; g.drawStrip(); } });
    g.palette = el("div", "bc-palette");
    g.palette.setAttribute("aria-label", "Blocks");
    g.go = el("button", "bc-go", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z" fill="currentColor"/></svg><span>Go</span>');
    g.go.type = "button";
    if (g.data.help) {      // while Tobbo runs, the Go button becomes a Stop button (the code can then be fixed)
      g.go.classList.add("bc-go--help");
      g.go.innerHTML = '<svg class="bc-go-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z" fill="currentColor"/></svg><span class="bc-go-play">Go</span>' +
        '<svg class="bc-go-stop" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="5" width="14" height="14" rx="2" fill="currentColor"/></svg><span class="bc-go-stop">Stop</span>';
    }
    g.go.addEventListener("click", function () { if (g.running && g.data.help) g.stop(); else g.run(); });
    g.clear = el("button", "bc-icon-btn bc-clear", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    g.clear.type = "button";
    g.clear.setAttribute("aria-label", "Clear Tobbo's code");
    g.clear.addEventListener("click", function () {
      if (g.running) return;
      SOUND.tap();
      if (g.event) {
        Object.keys(g.scripts).forEach(function (src) { g.scripts[src] = []; });
        g.program = g.scripts[g.current];
      } else g.program = [];
      g.routine = [];
      g.target = null; g.keep(); g.drawStrip(); g.placePip(g.puzzle().pip, true);
    });

    // Restart: puts this puzzle back to how it began (the starter code, Tobbo and the board). Stars and the other puzzles stay.
    g.restart = el("button", "bc-icon-btn bc-restart", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.5-5.8M4 4v5h5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>');
    g.restart.type = "button";
    g.restart.setAttribute("aria-label", "Start this puzzle again");
    g.restart.addEventListener("click", function () { g.restartPuzzle(); });

    var codeHead = el("div", "bc-code-head", '<span class="bc-code-label">Tobbo\'s code</span>');
    // Build-your-own puzzle: go back and move the present or the snowmen.
    g.remake = el("button", "bc-small-button bc-remake", "Change my puzzle");
    g.remake.type = "button";
    g.remake.hidden = true;
    g.remake.addEventListener("click", function () { if (!g.running) { SOUND.tap(); g.startMaking(); } });
    codeHead.appendChild(g.remake);
    if (g.data.help) {      // hints: first block, then the plan, then "Show me the answer" (1 star)
      g.hintBtn = el("button", "bc-small-button bc-hint-btn", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Hint</span>');
      g.hintBtn.type = "button";
      g.hintBtn.addEventListener("click", function () { g.hint(); });
      codeHead.appendChild(g.hintBtn);
    }
    codeHead.appendChild(g.restart);
    codeHead.appendChild(g.clear);
    g.code = el("div", "bc-code");
    g.code.appendChild(codeHead);
    g.code.appendChild(g.strip);
    g.revealBox = el("div", "bc-reveal");     // Section 6 reveal step: the child's blocks and the same code as real code
    g.revealBox.hidden = true;
    g.code.appendChild(g.revealBox);
    g.peek = el("p", "bc-peek");
    g.code.appendChild(g.peek);
    g.hintBox = el("div", "bc-hintbox");
    g.hintBox.hidden = true;
    if (g.data.help) g.code.appendChild(g.hintBox);
    if (g.data.guide) {     // a small button above the blocks: what each block does, and the lessons again
      g.guideBtn = el("button", "bc-guide-btn", "What do these blocks do?");
      g.guideBtn.type = "button";
      g.guideBtn.addEventListener("click", function () { g.guide(); });
      g.code.appendChild(g.guideBtn);
    }
    var row = el("div", "bc-controls");
    row.appendChild(g.palette);
    row.appendChild(g.go);
    g.code.appendChild(row);

    // Build-your-own puzzle: the child picks the present or the snowman, taps the snow, then taps Ready.
    g.maker = el("div", "bc-maker");
    g.maker.hidden = true;
    g.tools = el("div", "bc-tools");
    g.tools.setAttribute("aria-label", "Things to put on the snow");
    g.readyBtn = el("button", "bc-ready", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12l5 5L20 6" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Ready</span>');
    g.readyBtn.type = "button";
    g.readyBtn.addEventListener("click", function () { g.ready(); });
    var makerRow = el("div", "bc-controls");
    makerRow.appendChild(g.tools);
    makerRow.appendChild(g.readyBtn);
    g.maker.appendChild(el("p", "bc-code-label", "Make a puzzle"));
    g.maker.appendChild(makerRow);

    g.play.appendChild(g.stage);
    g.play.appendChild(g.maker);
    g.play.appendChild(g.code);

    g.overlay = el("div", "bc-overlay");
    g.overlay.hidden = true;

    if (g.back) g.root.appendChild(g.back);
    g.root.appendChild(g.dots);
    g.root.appendChild(g.top);
    g.teach = el("div", "bc-teach");         // a "Watch Tobbo" lesson: its buttons, between the words and the snow
    g.teach.hidden = true;
    g.root.appendChild(g.teach);
    g.root.appendChild(g.play);
    g.root.appendChild(g.overlay);

    // First screen: one big button, so the voice and sounds may start (browsers need a tap first).
    var first = 0, last = state.last;
    var at = last && last.id ? g.data.puzzles.map(function (q) { return q.id; }).indexOf(last.id) : last ? last.index : -1;     // by name, so new puzzles do not move the child
    if (last && last.page === pageName() && g.data.puzzles[at]) first = at;   // carry on where the child was
    else for (var i = 0; i < g.data.puzzles.length; i++) { if (!state.puzzles[g.data.puzzles[i].id]) { first = i; break; } }
    g.splash(first);
  };

  // ---------- Autosave (like the other courses) ----------
  // The page name is the section, e.g. "step-by-step.html". state.last is where the child got to.
  function pageName() { return location.pathname.split("/").pop() || "index.html"; }

  // Saves the code in the puzzle on screen, so the child can carry on later. Called after every change to the code.
  // Event puzzles keep one script per card; build puzzles keep the presents and snowmen, and the grown-up's code once Ready.
  Game.prototype.keep = function () {
    var p = this.data.puzzles[this.index];
    if (p.kind === "build") {
      state.code[p.id] = { presents: this.custom.presents, things: this.custom.things, ready: !this.making, program: this.program };
      if (this.magic) state.code[p.id].routine = this.routine;      // Tobbo's Coding Quest: the grown-up may make a magic move too
    } else if (this.reveal) return;                                 // the reveal step only shows code: nothing to keep
    else if (this.event) state.code[p.id] = this.scripts;
    else if (this.magic) state.code[p.id] = { main: this.program, routine: this.routine };
    else if (p.kind !== "hello") state.code[p.id] = this.program;
    state.last = { page: pageName(), index: this.index, id: p.id };
    save();
    if (Object.keys(this.mapsDone).length) { this.mapsDone = {}; this.drawMaps(); }   // the code changed: run it again
  };

  // Puts back what keep() saved for this puzzle (called by load, before anything is drawn).
  Game.prototype.restore = function (saved) {
    var p = this.data.puzzles[this.index], g = this;
    if (p.kind === "build") {
      this.custom.presents = saved.presents || [];
      this.custom.things = saved.things || [];
      if (saved.ready) { this.making = false; this.program = saved.program || []; }
      if (this.magic && Array.isArray(saved.routine)) this.routine = saved.routine;
      return;
    }
    if (this.event) {
      p.events.forEach(function (src) { if (Array.isArray(saved[src])) g.scripts[src] = saved[src]; });
      this.program = this.scripts[this.current];
    } else if (this.magic && Array.isArray(saved.main)) {
      this.program = saved.main;
      this.routine = Array.isArray(saved.routine) ? saved.routine : [];
    } else if (Array.isArray(saved)) this.program = saved;
  };

  // A build-your-own puzzle plays the child's own copy (this.custom), with their present and snowmen.
  // During a lesson the board shows the lesson's own little map.
  Game.prototype.puzzle = function () { return this.lesson ? boardOf(this.lesson, this.map) : this.custom || boardOf(this.data.puzzles[this.index], this.map); };
  Game.prototype.instruction = function () { return this.lesson ? this.lessonSay : this.custom && !this.making ? this.puzzle().solve : this.puzzle().say; };

  Game.prototype.splash = function (first) {
    var g = this;
    g.load(first, true);
    g.showOverlay('<div class="bc-pip-big">' + pipSVG() + '</div>' +
      '<p class="bc-overlay-title">' + (first ? "Welcome back!" : "Let's play with Tobbo!") + '</p>' +
      '<button type="button" class="bc-big-button" data-bc-start><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l13 8-13 8z" fill="currentColor"/></svg> Play</button>' +
      (g.data.help ? '<p class="bc-overlay-buttons"><a class="bc-small-button" href="' + g.data.home + '">Back</a></p>' : ''));
    g.overlay.querySelector(".bc-pip-big").appendChild(snowLayer(true, g.data.calm_snow));     // some flakes fall in front of Tobbo
    g.overlay.insertBefore(snowLayer(false, g.data.calm_snow), g.overlay.firstChild);     // snow around Tobbo on the first screen and "Welcome back"
    g.overlay.querySelector("[data-bc-start]").addEventListener("click", function () {
      unlockAudio(); SOUND.tap();
      g.started = true;
      g.hideOverlay();
      g.begin();
    });
  };

  // A puzzle opens: its lesson first, if it has one the child has not seen, else the instruction out loud.
  Game.prototype.begin = function () {
    var p = this.data.puzzles[this.index];
    if (p.lesson && !(state.lessons || {})[p.id]) this.startLesson(this.index);
    else speak(this.instruction());
  };

  Game.prototype.drawDots = function () {
    var g = this;
    g.dots.innerHTML = "";
    g.data.puzzles.forEach(function (p, i) {
      var li = el("li");
      var stars = state.puzzles[p.id] || 0;
      var b = el("button", "bc-dot" + (i === g.index ? " is-current" : "") + (stars ? " is-done" : ""),
        '<span class="bc-dot-num">' + (i + 1) + '</span><span class="bc-dot-stars">' + starsHTML(stars, "sm") + '</span>');
      b.type = "button";
      b.setAttribute("aria-label", "Puzzle " + (i + 1) + (stars ? ", " + stars + " stars" : ""));
      if (i === g.index) b.setAttribute("aria-current", "step");
      b.addEventListener("click", function () {
        if (g.running) return;
        SOUND.tap(); g.load(i); g.begin();
      });
      li.appendChild(b);
      g.dots.appendChild(li);
    });
  };

  Game.prototype.load = function (i, quiet) {
    var g = this, p;
    if (g.lesson) g.closeLesson();
    g.index = i;
    g.custom = null;
    g.map = 0; g.mapsDone = {};
    p = g.puzzle();
    g.reveal = p.kind === "reveal";          // Section 6: the child's snow picture as real code
    g.path = p.kind === "path" || g.reveal;  // footprints in the snow
    g.making = p.kind === "build";
    if (p.kind === "build") g.custom = Object.assign({}, p, { presents: [], things: [] });
    g.tool = "gift";
    g.hintLevel = 0; g.shown = false; g.tipped = false;
    g.hintBox.hidden = true; g.hintBox.innerHTML = "";
    if (g.hintBtn) g.hintBtn.hidden = !(p.tip || p.solution && !p.kind);       // only puzzles with a tip or a worked answer (not the hello, free path and build puzzles)
    g.program = fromJSON(Array.isArray(p.start) ? p.start : []);      // cards: a starter for each card (below)
    g.target = null;
    // a puzzle with a magic move of the child's own (Tobbo's Coding Quest Section 6: the free path and build-your-own too)
    g.magic = (!p.kind || p.kind === "path" || p.kind === "build") && (p.blocks || []).some(function (b) { return b.indexOf("magic") === 0; });
    g.numbered = g.magic && p.blocks.indexOf("magic-number") >= 0;      // Polar Expedition Section 4: the move takes a number
    g.routine = fromJSON(p.start_routine);
    g.into = "main";
    g.event = p.kind === "event" || p.kind === "game";      // a game (js/blocks-game.js) has "When I tap" cards too
    g.done = {}; g.ranAs = {};             // event puzzles: which things already did the right thing, and with which code
    if (g.event) {
      g.scripts = scriptsFromJSON(p.start, p.events);
      g.current = p.events[0];             // the card that new blocks go into
      g.program = g.scripts[g.current];
    }
    var saved = state.code[p.id];           // the code the child left in this puzzle
    if (saved) g.restore(saved);
    var box = g.program[p.into];             // "into": 0 = the first block of the starter is a repeat, and new blocks go straight into it
    if (box && box.body) g.target = box;
    if (p.into === "routine") g.into = "routine";      // new blocks go into the pink box first
    if (g.reveal) g.useMine(p);
    state.last = { page: pageName(), index: i, id: p.id };
    save();
    g.root.classList.toggle("bc-app--event", g.event);
    g.code.querySelector(".bc-code-label").textContent = g.event || g.magic ? "My code" : "Tobbo's code";
    g.go.hidden = g.event;
    g.say.textContent = words(p.say);
    g.drawDots();
    g.drawBoard();
    g.drawMaps();
    g.power = p.power !== undefined;                                    // Polar Expedition Section 5: the box shows Tobbo's power
    g.counter.hidden = !g.power && (p.blocks || []).indexOf("count") < 0;
    if (g.power) {
      g.counter.classList.add("bc-counter--power");
      g.counter.querySelector(".bc-counter-label").textContent = "Power";
      g.counter.querySelector(".bc-counter-bead").innerHTML = blockIcon("power");
    }
    g.stage.classList.toggle("bc-stage--counter", !g.counter.hidden);
    g.setCounter(p.power || 0);
    var hello = p.kind === "hello";
    g.code.hidden = hello || g.making;
    g.restart.hidden = g.reveal || p.kind === "build";      // not on the real code step (nothing to redo) or the build-your-own puzzle (it has "Change my puzzle")
    g.maker.hidden = !g.making;
    g.remake.hidden = !g.custom || g.making;
    g.root.classList.toggle("bc-app--hello", hello);
    g.root.classList.toggle("bc-app--making", g.making);
    if (g.making) g.drawTools();
    if (!hello) { g.drawPalette(); g.drawStrip(); }
    g.root.classList.toggle("bc-app--reveal", g.reveal);       // CSS hides the blocks, the strip, the peek and the bin
    g.revealBox.hidden = !g.reveal;
    if (g.reveal) { g.code.querySelector(".bc-code-label").textContent = "My real code"; g.drawReveal(); }
    if (!quiet) g.root.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
  };

  Game.prototype.drawBoard = function () {
    var g = this, p = g.puzzle(), x = xmasOn();
    g.board.innerHTML = "";
    g.board.classList.toggle("bc-board--making", !!g.making);
    g.board.style.setProperty("--cols", p.cols);
    g.board.style.setProperty("--rows", p.rows);
    if (g.making) g.board.removeAttribute("role"); else g.board.setAttribute("role", "img");
    g.board.setAttribute("aria-label", g.describe());
    g.cells = {};
    for (var y = 0; y < p.rows; y++) {
      for (var c = 0; c < p.cols; c++) {
        var cell = el("div", "bc-cell" + ((c + y) % 2 ? " bc-cell--alt" : ""));
        g.cells[key(c, y)] = cell;
        if (g.making) g.makeTappable(cell, c, y);
        g.board.appendChild(cell);
      }
    }
    function put(at, html, cls) {
      var cell = g.cells[key(at[0], at[1])];
      if (cell) { var t = el("div", "bc-thing " + cls, html); cell.appendChild(t); return t; }
      return null;
    }
    g.srcEl = {};
    (p.presents || []).forEach(function (at) { put(at, x ? ART.present : ART.fish, "bc-thing--gift"); });
    if (p.tree) g.srcEl.tree = put(p.tree, x ? ART.tree : ART.igloo, "bc-thing--home");
    (p.things || []).forEach(function (t) {
      var made = put(t.at, ART[t.type], "bc-thing--" + t.type);
      if (!g.srcEl[t.type]) g.srcEl[t.type] = made;
    });
    if (g.event) {
      p.events.forEach(function (src) {
        var t = g.srcEl[src];
        if (src === "pip" || !t || g.lesson && src !== g.childTaps) return;      // a lesson: only the thing the child is asked to tap
        t.classList.add("bc-tappable");
        t.setAttribute("role", "button");
        t.tabIndex = 0;
        t.setAttribute("aria-label", words(SRC_NAME[src].replace(/^the /, "The ")) + ". Tap to run its code.");
        t.addEventListener("click", function () { g.fire(src); });
        t.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); g.fire(src); } });
      });
    }
    g.pip = el("button", "bc-pip", pipSVG(p.facing) + (p.facing ? WAY_MARK : ""));     // turning puzzles: an arrowhead shows the way Tobbo faces
    g.angle = CLOCK.indexOf(p.facing) * 90;
    g.face = p.facing;
    if (p.facing) g.pip.style.setProperty("--turn", g.angle + "deg");
    g.pip.type = "button";
    g.pip.setAttribute("aria-label", "Tobbo the Penguin");
    g.srcEl.pip = g.pip;
    var tapPip = p.kind === "hello" || (g.event && (g.lesson ? g.childTaps === "pip" : p.events.indexOf("pip") >= 0));
    g.pip.tabIndex = tapPip ? 0 : -1;
    g.pip.classList.toggle("bc-tappable", g.event && tapPip);
    if (g.event && tapPip) g.pip.setAttribute("aria-label", "Tobbo the Penguin. Tap to run Tobbo's code.");
    g.pip.addEventListener("click", function () { g.tapPip(); });
    g.board.appendChild(g.pip);
    g.placePip(p.pip, true);
  };

  Game.prototype.describe = function () {
    var p = this.puzzle();
    var at = function (a) { return "row " + (a[1] + 1) + ", square " + (a[0] + 1); };
    var parts = [(p.boards ? "Map " + (this.map + 1) + " of " + p.boards.length + ". " : "") + "A snowy grid " + p.cols + " squares wide and " + p.rows + " squares high. Tobbo is at " + at(p.pip) + (p.facing ? ", facing " + p.facing : "") + "." + (p.power === undefined ? "" : " The power starts at " + p.power + ".")];
    (p.presents || []).forEach(function (a) { parts.push(words("A {gift} is at ") + at(a) + "."); });
    if (p.tree) parts.push(words("The {home} is at ") + at(p.tree) + ".");
    (p.things || []).forEach(function (t) { parts.push("A " + (t.type === "ice" ? "hole in the ice" : t.type) + " is at " + at(t.at) + "."); });
    return parts.join(" ");
  };

  // Section 4: one button per map. Tap one to look at that map; Go runs every map, one after the other.
  Game.prototype.mapCount = function () {
    var p = this.data.puzzles[this.index];
    return p.boards && !this.custom && !this.lesson ? p.boards.length : 1;
  };
  Game.prototype.drawMaps = function () {
    var g = this, n = g.mapCount();
    g.maps.innerHTML = "";
    g.maps.hidden = n < 2;
    g.stage.classList.toggle("bc-stage--maps", n > 1);
    if (n < 2) return;
    for (var m = 0; m < n; m++) {
      (function (m) {
        var b = el("button", "bc-map" + (m === g.map ? " is-current" : "") + (g.mapsDone[m] ? " is-done" : ""),
          '<span>Map ' + (m + 1) + '</span><span class="bc-map-tick" aria-hidden="true">&#10003;</span>');
        b.type = "button";
        b.setAttribute("aria-pressed", m === g.map ? "true" : "false");
        b.setAttribute("aria-label", "Map " + (m + 1) + (g.mapsDone[m] ? ", it works" : "") + ". Tap to look at it.");
        b.addEventListener("click", function () { if (!g.running) { SOUND.tap(); g.showMap(m); } });
        g.maps.appendChild(b);
      })(m);
    }
  };
  Game.prototype.showMap = function (m) { this.map = m; this.drawBoard(); this.drawMaps(); this.setCounter(this.puzzle().power || 0); };

  // Section 5: show a number in the counter box ("lit" = the counter is being read by a repeat counter block).
  Game.prototype.setCounter = function (n, lit) {
    this.counter.querySelector(".bc-counter-num").textContent = n;
    this.counter.setAttribute("aria-label", (this.power ? "Power: " : "Counter: ") + n);
    this.counter.classList.toggle("is-lit", !!lit);
  };

  // Section 4: show the square an if block looked at (a green ring with a tick if the thing is there, else a grey ring).
  Game.prototype.look = function (step) {
    var g = this;
    g.board.querySelectorAll(".bc-look").forEach(function (n) { n.remove(); });
    if (g.power) {                           // a question about the power: the power box says the answer
      var ask = step && step.power;
      g.counter.classList.toggle("is-lit", !!ask);
      g.counter.classList.toggle("is-yes", !!ask && step.yes);
      g.counter.querySelector(".bc-counter-label").textContent = ask ? (step.yes ? "Is it 0? Yes" : "Is it 0? No") : "Power";
    }
    if (!step) return;
    if (step.op !== "until" || step.yes) (step.yes ? SOUND.yes : SOUND.no)();      // repeat until asks before every step: quiet until it is time to stop
    var cell = !step.power && g.cells[key(step.lx, step.ly)];
    if (!cell) return;                       // Tobbo looked past the edge of the snow: nothing there
    var ring = el("span", "bc-look" + (step.yes ? " is-yes" : ""), step.yes ? '<span class="bc-look-tick">&#10003;</span>' : "");
    ring.setAttribute("aria-hidden", "true");
    cell.appendChild(ring);
  };

  // Turning puzzles: show Tobbo looking this way (the picture changes and the arrowhead swings round the short way).
  Game.prototype.turnPip = function (face) {
    var g = this;
    if (!face || face === g.face) return;
    g.face = face;
    g.angle += ((CLOCK.indexOf(face) * 90 - g.angle) % 360 + 540) % 360 - 180;
    g.pip.style.setProperty("--turn", g.angle + "deg");
    g.pip.querySelector(".bc-pip-svg").outerHTML = pipSVG(face);
  };

  Game.prototype.placePip = function (at, instant) {
    var g = this;
    if (instant) { g.pip.classList.add("bc-no-move"); g.turnPip(g.puzzle().facing); }
    g.pip.style.setProperty("--x", at[0]);
    g.pip.style.setProperty("--y", at[1]);
    if (instant) { void g.pip.offsetWidth; g.pip.classList.remove("bc-no-move"); }
    if (instant) {
      Object.keys(g.cells).forEach(function (k) {
        var t = g.cells[k].querySelector(".bc-thing--gift");
        if (t) t.classList.remove("is-taken");
        g.cells[k].querySelectorAll(".bc-foot").forEach(function (f) { f.remove(); });
      });
    }
  };

  // ---------- Build your own puzzle (Section 6) ----------
  Game.prototype.drawTools = function () {
    var g = this, x = xmasOn();
    g.tools.innerHTML = "";
    [["gift", x ? ART.present : ART.fish, "the {gift}"], ["snowman", ART.snowman, "a snowman"]].forEach(function (t) {
      var b = el("button", "bc-tool" + (g.tool === t[0] ? " is-picked" : ""), t[1]);
      b.type = "button";
      b.dataset.tool = t[0];
      b.setAttribute("aria-pressed", g.tool === t[0] ? "true" : "false");
      b.setAttribute("aria-label", words("Put " + t[2] + " on the snow"));
      b.addEventListener("click", function () {
        if (g.running) return;
        SOUND.tap(); g.tool = t[0]; g.drawTools();
        g.tell(t[0] === "gift" ? "Now tap the snow to put the {gift} there." : "Now tap the snow to put a snowman there.");
      });
      g.tools.appendChild(b);
    });
  };

  Game.prototype.makeTappable = function (cell, c, y) {
    var g = this;
    cell.setAttribute("role", "button");
    cell.tabIndex = 0;
    cell.dataset.at = c + "," + y;
    cell.setAttribute("aria-label", "Row " + (y + 1) + ", square " + (c + 1));
    cell.addEventListener("click", function () { g.place(c, y); });
    cell.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); g.place(c, y); } });
  };

  // Tap an empty square to put the chosen thing there; tap a full square to take its thing away. One present only.
  Game.prototype.place = function (x, y) {
    var g = this, p = g.custom, most = p.snowmen || 3;
    if (!g.making || g.running) return;
    unlockAudio();
    function here(a) { return a[0] === x && a[1] === y; }
    if (here(p.pip)) { SOUND.oops(); g.tell("That is Tobbo's square. Tap another square."); return; }
    var had = p.presents.some(here) || p.things.some(function (t) { return here(t.at); });
    p.presents = p.presents.filter(function (a) { return !here(a); });
    p.things = p.things.filter(function (t) { return !here(t.at); });
    if (!had) {
      if (g.tool === "gift") p.presents = [[x, y]];
      else if (p.things.length >= most) { SOUND.oops(); g.tell("That is lots of snowmen! Tap a snowman to take it away."); return; }
      else p.things.push({ type: "snowman", at: [x, y] });
    }
    SOUND.tap();
    g.keep();
    g.drawBoard();
    var again = g.cells[key(x, y)];
    if (again) again.focus({ preventScroll: true });
  };

  Game.prototype.ready = function () {
    var g = this, p = g.custom;
    if (!g.making || g.running) return;
    unlockAudio();
    if (!p.presents.length) { SOUND.oops(); g.tell("First put a {gift} on the snow."); return; }
    if (!canReach(p)) { SOUND.oops(); g.tell("Oops! Tobbo can't get to the {gift}. Move a snowman."); return; }
    SOUND.pick();
    g.making = false;
    g.program = [];
    if (g.magic) { g.routine = []; g.into = "main"; }    // a new puzzle: the grown-up starts with an empty magic move too
    g.target = null;
    g.root.classList.remove("bc-app--making");
    g.maker.hidden = true;
    g.code.hidden = false;
    g.remake.hidden = false;
    g.keep();
    g.drawBoard(); g.drawStrip();
    g.tell(p.solve);
  };

  Game.prototype.startMaking = function () {
    var g = this;
    g.making = true;
    g.root.classList.add("bc-app--making");
    g.code.hidden = true;
    g.maker.hidden = false;
    g.remake.hidden = true;
    g.keep();
    g.drawTools(); g.drawBoard();
    g.tell(g.puzzle().say);
  };

  Game.prototype.tapPip = function () {
    var g = this, p = g.puzzle();
    unlockAudio();
    if (g.event) { g.fire("pip"); return; }
    if (g.making) { g.place(p.pip[0], p.pip[1]); return; }    // build your own puzzle: Tobbo's square stays empty
    if (p.kind !== "hello" || g.running) return;
    g.running = true;
    g.pip.classList.add("bc-wave");
    SOUND.pick();
    speak(p.win);
    wait(1800).then(function () {
      g.pip.classList.remove("bc-wave");
      g.running = false;
      g.solved(3);
    });
  };

  Game.prototype.drawPalette = function () {
    var g = this, p = g.puzzle();
    g.palette.innerHTML = "";
    p.blocks.forEach(function (op) {
      var b = el("button", "bc-block bc-block--" + op, blockFace(op, g.data.words));
      b.type = "button";
      b.setAttribute("aria-label", words(op === "count" ? BLOCK_NAME[op] : "Add " + BLOCK_NAME[op]));     // "Add one", not "Add Add one"
      b.addEventListener("click", function () { g.add(op); });
      g.palette.appendChild(b);
    });
  };

  var MAX_BLOCKS = 14;      // a course can raise it ("max_blocks" in its course.json)

  // How deep a repeat block sits: 1 in the main code, 2 inside another repeat.
  function depthOf(list, block, d) {
    for (var i = 0; i < list.length; i++) {
      if (list[i] === block) return d;
      if (list[i].not === block) return d;                 // the else list of an if / else block
      if (list[i].body) { var k = depthOf(kids(list[i]), block, d + 1); if (k) return k; }
    }
    return 0;
  }

  Game.prototype.add = function (op) {
    var g = this;
    if (g.running) return;
    if (countBlocks(g.program) + countBlocks(g.routine) >= (g.data.max_blocks || MAX_BLOCKS)) { SOUND.oops(); return; }
    var card = g.into === "routine" ? g.routine : g.program;
    if (op === "repeat-number" && g.into !== "routine") {
      SOUND.oops(); g.tell("Repeat number only works inside my magic move. Tap the pink box first."); return;
    }
    if (op.indexOf("magic") === 0 && g.into === "routine") {
      SOUND.oops(); g.tell("The magic move can't go inside itself. Tap Tobbo's code first."); return;
    }
    // "nest" (a course setting): how many repeats (and if blocks) may sit inside each other. Code with Tobbo has no limit.
    var isIf = op.indexOf("if-") === 0;      // Section 4: "if-snowman" or "if-gift" makes an if block that looks to the right
    var isUntil = op.indexOf("until-") === 0;
    var box = op === "repeat" || op === "repeat-counter" || op === "repeat-number" || isIf || isUntil;      // blocks that hold other blocks
    if (box && g.data.nest && g.target && depthOf(card, g.target, 1) >= g.data.nest) {
      SOUND.oops();
      g.tell(isIf || isUntil || usesIf(card) ? "Only two boxes can go inside each other. Tap outside first." : "Only two repeats can go inside each other. Tap outside this repeat first.");
      return;
    }
    SOUND.tap();
    var block = op === "repeat" ? { op: "repeat", n: 2, body: [] } : op === "repeat-counter" ? { op: "repeat", n: "counter", body: [] }
      : op === "repeat-number" ? { op: "repeat", n: "number", body: [] } : op === "magic-number" ? { op: "magic", n: 2 }
      : isUntil ? { op: "until", see: op.slice(6), body: [] }
      : isIf && (op === "if-score" || op === "if-lives" || op === "if-dice") ? { op: "if", dir: "number", see: op.slice(3), n: 1, body: [] }     // js/blocks-game.js
      : isIf && (op === "if-and" || op === "if-or" || op === "if-not") ? { op: "if", dir: "number", see: op.slice(3), ask: g.puzzle().ask[op === "if-not" ? "not" : "two"], n: op === "if-not" ? [1] : [1, 1], body: [] }
      : isIf && g.puzzle().facing ? { op: "if", see: op.slice(3), dir: "ahead", body: [], not: { op: "else", body: [] } }     // turning puzzles: if / else
      : isIf ? { op: "if", see: op.slice(3), dir: "right", body: [] } : { op: op };
    (g.target ? g.target.body : card).push(block);
    if (box) g.target = block;
    g.placePip(g.puzzle().pip, true);
    g.keep();
    g.drawStrip();
  };

  Game.prototype.remove = function (list, i) {
    var g = this;
    if (g.running) return;
    SOUND.tap();
    var gone = list.splice(i, 1)[0];
    if (gone === g.target || (gone.body && g.inside(gone, g.target))) g.target = null;
    g.placePip(g.puzzle().pip, true);
    g.keep();
    g.drawStrip();
  };

  // Drag a placed block out of Tobbo's code to take it away. Let go inside the code area and it stays where it was.
  // A tap (no drag) still takes the block away, so both ways work. Works with finger, pen and mouse.
  Game.prototype.dragOut = function (node, list, i) {
    var g = this;
    node.addEventListener("pointerdown", function (e) {
      if (g.running || (e.pointerType === "mouse" && e.button !== 0)) return;
      var id = e.pointerId, sx = e.clientX, sy = e.clientY, ghost = null, out = false, drop = null;
      function leaving(x, y) {                      // outside the code area, with a little room so a wobble does not count
        var r = g.strip.getBoundingClientRect(), m = 12;
        return x < r.left - m || x > r.right + m || y < r.top - m || y > r.bottom + m;
      }
      function move(ev) {
        if (ev.pointerId !== id) return;
        if (!ghost) {
          if (Math.abs(ev.clientX - sx) + Math.abs(ev.clientY - sy) < 10) return;   // small movement is still a tap
          ghost = node.cloneNode(true);
          ["aria-label", "data-path", "id"].forEach(function (a) { ghost.removeAttribute(a); });
          ghost.setAttribute("aria-hidden", "true");
          ghost.tabIndex = -1;
          ghost.className += " bc-ghost";
          g.root.appendChild(ghost);
          node.classList.add("is-dragging");
        }
        ev.preventDefault();
        ghost.style.left = ev.clientX + "px";
        ghost.style.top = ev.clientY + "px";
        out = leaving(ev.clientX, ev.clientY);
        ghost.classList.toggle("is-leaving", out);
        drop = g.data.reorder && !out ? g.dropAt(list, list[i], ev.clientX, ev.clientY) : null;     // where it would land (courses with "reorder")
        g.showDrop(drop);
      }
      function end(ev) {
        if (ev.pointerId !== id) return;
        document.removeEventListener("pointermove", move);
        document.removeEventListener("pointerup", end);
        document.removeEventListener("pointercancel", end);
        if (!ghost) return;                         // it was a tap: the click handler takes the block away
        ghost.remove();
        g.showDrop(null);
        node.classList.remove("is-dragging");
        g.justDragged = true;                       // the click that follows a drag must not remove it a second time
        setTimeout(function () { g.justDragged = false; }, 80);
        if (out && ev.type === "pointerup" && !g.running) g.remove(list, i);
        else if (drop && ev.type === "pointerup" && !g.running) g.moveBlock(list, i, drop);
      }
      document.addEventListener("pointermove", move, { passive: false });
      document.addEventListener("pointerup", end);
      document.addEventListener("pointercancel", end);
    });
  };

  // Reorder (a course with "reorder": true in its course.json). Every list of blocks on the screen is a "zone": Tobbo's code,
  // the inside of each repeat or if box, each card. A block can be dropped in any zone of its own code, never inside itself.
  function height(b) { return b.body ? 1 + Math.max.apply(null, [0].concat(kids(b).map(height))) : 0; }     // boxes inside boxes: a lone repeat is 1

  Game.prototype.fits = function (block, zone, src) {
    var g = this;
    if (zone.root !== src.root) return false;                                                   // another card's code
    if (block.body && zone.owner && (zone.owner === block || g.inside(block, zone.owner))) return false;     // not inside itself
    if (block.body && g.data.nest) {                                                            // the course's limit on boxes inside boxes
      var d = zone.owner ? depthOf(zone.root, zone.owner, 1) : 0;
      if (d + height(block) > g.data.nest) return false;
    }
    return true;
  };

  // Which zone is under the finger, and the place in it where the block would land: {zone, index, x, y, h} or null.
  Game.prototype.dropAt = function (list, block, x, y) {
    var g = this, src = g.zones.filter(function (z) { return z.list === list; })[0];
    if (!src) return null;
    for (var k = g.zones.length - 1; k >= 0; k--) {          // inner zones come later in the list, so the deepest one wins
      var z = g.zones[k], r = z.el.getBoundingClientRect();
      if (x < r.left || x > r.right || y < r.top || y > r.bottom || !g.fits(block, z, src)) continue;
      var items = [].slice.call(z.el.children).filter(function (c) { return c.classList.contains("bc-loop") || c.classList.contains("bc-block--placed"); });
      var at = items.length;
      for (var n = 0; n < items.length; n++) {               // before the first block that is below, or whose middle is to the right
        var b = items[n].getBoundingClientRect();
        if (y < b.top || (y <= b.bottom && x < b.left + b.width / 2)) { at = n; break; }
      }
      var prev = items[at - 1] ? items[at - 1].getBoundingClientRect() : null, next = items[at] ? items[at].getBoundingClientRect() : null;
      var after = prev && (!next || (next.top >= prev.bottom - 2 && y <= prev.bottom));     // the end of a row, when the next block wraps to the row below
      var h = after ? prev.height : next ? next.height : Math.min(r.height, 60);
      return { zone: z, index: at, h: h, x: after ? prev.right + 4 : next ? next.left - 4 : r.left + 12,
               y: after ? prev.top : next ? next.top : r.top + (r.height - h) / 2 };
    }
    return null;
  };

  // The coloured bar that shows where the block will land (position: fixed, so nothing moves while dragging).
  Game.prototype.showDrop = function (d) {
    var g = this;
    if (!d) { if (g.dropMark) { g.dropMark.remove(); g.dropMark = null; } return; }
    if (!g.dropMark) { g.dropMark = el("div", "bc-drop-mark"); g.dropMark.setAttribute("aria-hidden", "true"); g.root.appendChild(g.dropMark); }
    g.dropMark.style.left = d.x + "px"; g.dropMark.style.top = d.y + "px"; g.dropMark.style.height = d.h + "px";
  };

  Game.prototype.moveBlock = function (list, i, drop) {
    var g = this, block = list[i], to = drop.zone.list;
    var at = to === list && drop.index > i ? drop.index - 1 : drop.index;      // taking the block out first shifts the places after it
    if (to === list && at === i) return;                                        // dropped where it was
    list.splice(i, 1);
    to.splice(at, 0, block);
    SOUND.tap();
    g.placePip(g.puzzle().pip, true);
    g.keep();
    g.drawStrip();
  };

  Game.prototype.inside = function (block, wanted) {
    var g = this;
    if (block.not && block.not === wanted) return true;
    return kids(block).some(function (b) { return b === wanted || (b.body && g.inside(b, wanted)); });
  };

  Game.prototype.drawStrip = function () {
    var g = this;
    g.strip.innerHTML = "";
    g.strip.classList.toggle("is-target", !g.target && !g.event && !g.magic);
    g.strip.classList.toggle("bc-strip--events", !!(g.event || g.magic));
    if (!g.event && !g.magic && !g.program.length) {
      g.strip.appendChild(el("span", "bc-strip-empty", "Tap the blocks below"));
      g.strip.firstChild.setAttribute("aria-hidden", "true");
    }
    g.zones = [];                                  // every list of blocks on screen, for dropping a dragged block (reorder)
    function draw(list, into, prefix, owner, root) {
      root = root || list;
      g.zones.push({ el: into, list: list, owner: owner || null, root: root });
      list.forEach(function (b, i) {
        var path = prefix === undefined ? String(i) : prefix + "." + i;
        var isCall = b.op === "magic" && !!b.n;      // my move with a number: a box with the number to change, and nothing inside
        if (b.op === "repeat" || b.op === "if" || b.op === "until" || isCall) {
          var isIf = b.op === "if", isUntil = b.op === "until";
          var box = el("div", "bc-loop" + (isCall ? " bc-call" : "") + (isIf ? " bc-if" : "") + (b.not ? " bc-if--else" : "") + (b === g.target ? " is-target" : ""));
          box.dataset.path = path;
          var head = el("div", "bc-loop-head");
          var byCounter = b.n === "counter";       // Section 5: repeat as many times as the counter says
          var byNumber = b.n === "number";         // Polar Expedition Section 4: repeat as many times as the move's number says
          var hasNum = isCall || (b.op === "repeat" && !byCounter && !byNumber);      // a number to change
          var rm = el("button", "bc-block bc-block--" + (isIf ? "if" : paletteOp(b)) + " bc-block--placed", blockFace(paletteOp(b), g.data.words));
          rm.type = "button";
          rm.setAttribute("aria-label", isUntil ? "Take away the repeat until block" : isIf ? "Take away the if block" : byCounter ? "Take away the repeat counter block" : byNumber ? "Take away the repeat number block" : isCall ? "Take away my move" : "Take away the repeat block");
          rm.addEventListener("click", function (e) { e.stopPropagation(); if (!g.justDragged) g.remove(list, i); });
          g.dragOut(rm, list, i);
          head.appendChild(rm);
          if (isIf && b.n !== undefined) head.appendChild(g.askNumber(b, path));      // js/blocks-game.js: a question about the score or the lives
          else if (isUntil || b.not) head.appendChild(g.asks(b));       // turning puzzles: what Tobbo looks for, ahead (tap to hear the question)
          else if (isIf) {                         // the thing Tobbo looks for and the way Tobbo looks: tap to turn the arrow
            var pic = b.see === "snowman" ? ART.snowman : xmasOn() ? ART.present : ART.fish;
            var look = el("button", "bc-if-look", '<span class="bc-if-pic">' + pic + '</span>' +
              '<svg class="bc-if-way" viewBox="0 0 60 60" aria-hidden="true" focusable="false"><g fill="currentColor">' + BLOCK_ICON[b.dir] + '</g></svg>');
            look.type = "button";
            look.setAttribute("aria-label", words("If there is a " + SEE_WORD[b.see] + " " + WAY[b.dir] + ". Tap to change the way."));
            look.addEventListener("click", function (e) { e.stopPropagation(); g.turnIf(b, path); });
            head.appendChild(look);
          }
          var most = mostFor(g, b);
          if (byCounter) {                         // no number to change: the bead says "as many as the counter"; tap to hear it
            var asCounter = el("button", "bc-loop-count bc-loop-count--counter", '<span class="bc-loop-bead">' + blockIcon("counter") + '</span><span class="bc-loop-word">counter</span>');
            asCounter.type = "button";
            asCounter.setAttribute("aria-label", "Repeat as many times as the counter says.");
            asCounter.addEventListener("click", function (e) { e.stopPropagation(); if (!g.running) { SOUND.tap(); g.tell("Repeat as many times as the counter says."); } });
            head.appendChild(asCounter);
          }
          if (byNumber) {                          // the same for the move's number
            var asNumber = el("button", "bc-loop-count bc-loop-count--number", '<span class="bc-loop-word">number</span>');
            asNumber.type = "button";
            asNumber.setAttribute("aria-label", "Repeat as many times as the number you give my move.");
            asNumber.addEventListener("click", function (e) { e.stopPropagation(); if (!g.running) { SOUND.tap(); g.tell("Repeat as many times as the number you give my move."); } });
            head.appendChild(asNumber);
          }
          var count = el("button", "bc-loop-count", '<span class="bc-loop-dots">' + loopDots(b.n) + '</span><span class="bc-loop-num">' + b.n + '</span>');
          count.type = "button";
          count.setAttribute("aria-label", isCall ? "My move " + b.n + ". Tap to change the number." : "Repeat " + b.n + " times. Tap to change.");
          count.addEventListener("click", function (e) { e.stopPropagation(); g.setRepeat(b, b.n >= most ? 2 : b.n + 1); });
          if (hasNum) head.appendChild(count);
          if (most > 5 && hasNum) {                          // big numbers: a minus and a plus button, so 9 is not 7 taps away
            var steps = el("span", "bc-loop-steps");
            [["-", isCall ? "Smaller number" : "Fewer times", -1], ["+", isCall ? "Bigger number" : "More times", 1]].forEach(function (s) {
              var sb = el("button", "bc-loop-step", s[0] === "-" ? "&minus;" : "+");
              sb.type = "button";
              sb.setAttribute("aria-label", s[1]);
              sb.disabled = s[2] < 0 ? b.n <= 2 : b.n >= most;
              sb.addEventListener("click", function (e) { e.stopPropagation(); g.setRepeat(b, b.n + s[2]); });
              steps.appendChild(sb);
            });
            head.appendChild(steps);
          }
          if (isCall) { box.appendChild(head); into.appendChild(box); return; }
          var body = el("div", "bc-loop-body");
          body.addEventListener("click", function (e) {
            e.stopPropagation();
            if (!g.running) { g.target = b; g.into = path.charAt(0) === "m" ? "routine" : "main"; g.drawStrip(); }
          });
          if (!b.body.length) body.appendChild(el("span", "bc-loop-hint", "+"));
          draw(b.body, body, path, b, root);
          // Repeats inside repeats (Tobbo's Coding Quest): a big "+" to tap to go back to this repeat; the gutter around the inner repeat is too small for a finger
          if (g.data.nest && b.body.some(function (x) { return x.body; })) body.appendChild(el("span", "bc-loop-hint bc-loop-hint--end", "+")).setAttribute("aria-hidden", "true");
          box.appendChild(head);
          if (b.not) box.appendChild(elseBox(b, body, path, root)); else box.appendChild(body);
          into.appendChild(box);
        } else {
          var btn = el("button", "bc-block bc-block--" + b.op + " bc-block--placed", blockFace(b.op, g.data.words));
          btn.type = "button";
          btn.dataset.path = path;
          btn.setAttribute("aria-label", BLOCK_NAME[b.op] + ". Tap to take it away.");
          btn.addEventListener("click", function (e) { e.stopPropagation(); if (!g.justDragged) g.remove(list, i); });
          g.dragOut(btn, list, i);
          into.appendChild(btn);
        }
      });
    }
    // If / else: the blocks for yes, the word "else", then the blocks for no. The else list is a place for blocks like any other.
    function elseBox(b, yesBody, path, root) {
      var both = el("div", "bc-if-bodies"), no = el("div", "bc-loop-body bc-else-body" + (b.not === g.target ? " is-target" : ""));
      no.dataset.path = path + ".e";
      no.addEventListener("click", function (e) {
        e.stopPropagation();
        if (!g.running) { g.target = b.not; g.into = path.charAt(0) === "m" ? "routine" : "main"; g.drawStrip(); }
      });
      if (!b.not.body.length) no.appendChild(el("span", "bc-loop-hint", "+"));
      draw(b.not.body, no, path + ".e", b.not, root);
      if (g.data.nest && b.not.body.some(function (x) { return x.body; })) no.appendChild(el("span", "bc-loop-hint bc-loop-hint--end", "+")).setAttribute("aria-hidden", "true");
      both.appendChild(yesBody);
      both.appendChild(el("span", "bc-else-word", "else"));
      both.appendChild(no);
      return both;
    }
    if (g.event) g.drawEvents(draw);
    else if (g.magic) g.drawMagic(draw);
    else draw(g.program, g.strip);
    // Same big "+" at the end of Tobbo's code, to go back out of every repeat
    if ((g.data.nest || FIRST) && !g.event && !g.magic && g.program.some(function (x) { return x.body; })) g.strip.appendChild(el("span", "bc-loop-hint bc-loop-hint--end bc-strip-end", "+")).setAttribute("aria-hidden", "true");
    g.drawPeek();
  };

  // Turning puzzles: the picture of what Tobbo looks for in a repeat until or an if / else block. Tap it to hear the question.
  Game.prototype.asks = function (b) {
    var g = this, until = b.op === "until", home = b.see === "tree";
    var pic = home ? (xmasOn() ? ART.tree : ART.igloo) : b.see === "gift" ? (xmasOn() ? ART.present : ART.fish) : ART[b.see];
    var say = until ? "Repeat until " + UNTIL_SAY[b.see] + "." : "If " + ifSay(b) + ", do the yes box. If not, do the else box.";
    var btn = el("button", "bc-asks" + (until ? " bc-asks--until" : ""), '<span class="bc-asks-pic">' + pic + '</span><span class="bc-loop-word">' + (home ? "here" : b.see === "zero" ? "is 0" : "ahead") + '</span>');
    btn.type = "button";
    btn.setAttribute("aria-label", words(say));
    btn.addEventListener("click", function (e) { e.stopPropagation(); if (!g.running) { SOUND.tap(); g.tell(say); } });
    return btn;
  };

  // Dots for a repeat number, in rows of five (easier to count): 7 = five dots, then two.
  function loopDots(n) {
    var rows = [];
    for (var i = 0; i < n; i += 5) rows.push(new Array(Math.min(5, n - i) + 1).join("&#9679;"));
    return rows.join("<br>");
  }

  // The biggest number for this block: a repeat goes up to the course's "repeat_max" (Tobbo's Coding Quest: 10), my move up to 8 (the widest board).
  function mostFor(g, b) { return b.op === "magic" ? 8 : g.data.repeat_max || 5; }

  // Change a repeat number. Tobbo's Coding Quest says the number out loud (big numbers are hard to count from dots).
  Game.prototype.setRepeat = function (b, n) {
    var g = this, most = mostFor(g, b);
    if (g.running || n < 2 || n > most) return;
    SOUND.tap(); b.n = n; g.keep(); g.drawStrip();
    if (most > 5) speak(String(n));
  };

  // Section 4: tap the arrow in an if block to turn it (right, down, left, up). Tobbo asks the new question out loud.
  var TURN = { right: "down", down: "left", left: "up", up: "right" };
  Game.prototype.turnIf = function (b, path) {
    var g = this;
    if (g.running) return;
    SOUND.tap(); b.dir = TURN[b.dir]; g.keep(); g.drawStrip();
    g.tell("Is there a " + SEE_WORD[b.see] + " " + WAY[b.dir] + "?");
    var again = g.strip.querySelector('[data-path="' + path + '"] > .bc-loop-head > .bc-if-look');
    if (again) again.focus({ preventScroll: true });
  };

  // Event puzzles: one card per thing to tap ("When I tap [picture]"), each holding that thing's own blocks.
  Game.prototype.drawEvents = function (draw) {
    var g = this, p = g.puzzle(), x = xmasOn();
    p.events.forEach(function (src) {
      var script = g.scripts[src];
      if (g.done[src] && JSON.stringify(script) !== g.ranAs[src]) delete g.done[src];   // code changed: tap it again
      var card = el("div", "bc-event" + (src === g.current && !g.target ? " is-target" : "") + (g.done[src] ? " is-done" : ""));
      card.dataset.src = src;
      var pic = src === "pip" ? pipSVG() : src === "tree" ? (x ? ART.tree : ART.igloo) : ART[src];
      var head = el("button", "bc-event-head", TAP_ICON + '<span class="bc-event-pic">' + pic + '</span>' +
        '<span class="bc-event-when">When I tap</span><span class="bc-event-tick" aria-hidden="true">&#10003;</span>');
      head.type = "button";
      head.setAttribute("aria-label", words("When I tap " + SRC_NAME[src]) + (g.done[src] ? ". Done" : "") + ". Tap to put blocks here.");
      head.addEventListener("click", function (e) { e.stopPropagation(); g.pick(src); });
      var body = el("div", "bc-event-body");
      body.addEventListener("click", function (e) { e.stopPropagation(); g.pick(src); });
      if (!script.length) body.appendChild(el("span", "bc-loop-hint", "+"));
      draw(script, body, src);
      card.appendChild(head);
      card.appendChild(body);
      g.strip.appendChild(card);
    });
  };

  // Magic move puzzles: a card for the child's own move ("My magic move"), then a card for Tobbo's code.
  // Tap a card to put new blocks in it. Paths in the move start with "m", so its blocks light up when it runs.
  Game.prototype.drawMagic = function (draw) {
    var g = this;
    [["routine", g.routine, "m", '<svg class="bc-block-ico" viewBox="0 0 60 60" aria-hidden="true" focusable="false"><g fill="currentColor">' + BLOCK_ICON.magic + '</g></svg>', "My magic move"],
     ["main", g.program, undefined, pipSVG(), "Tobbo's code"]].forEach(function (c) {
      var card = el("div", "bc-event bc-magic-card bc-magic-card--" + c[0] + (g.into === c[0] && !g.target ? " is-target" : ""));
      card.dataset.card = c[0];
      var head = el("button", "bc-event-head", '<span class="bc-event-pic">' + c[3] + '</span><span class="bc-event-when">' + c[4] + '</span>' +
        (g.numbered && c[0] === "routine" ? '<span class="bc-move-num">number</span>' : ""));
      head.type = "button";
      head.setAttribute("aria-label", c[4] + ". Tap to put blocks here.");
      function pick(e) { e.stopPropagation(); if (!g.running) { SOUND.tap(); g.into = c[0]; g.target = null; g.drawStrip(); } }
      head.addEventListener("click", pick);
      var body = el("div", "bc-event-body");
      body.addEventListener("click", pick);
      if (!c[1].length) body.appendChild(el("span", "bc-loop-hint", "+"));
      draw(c[1], body, c[2]);
      // a big "+" after a repeat, to go back out of it into this card (the gap around a repeat is too small for a finger)
      if (c[1].some(function (x) { return x.body; })) body.appendChild(el("span", "bc-loop-hint bc-loop-hint--end bc-card-end", "+")).setAttribute("aria-hidden", "true");
      card.appendChild(head);
      card.appendChild(body);
      g.strip.appendChild(card);
    });
  };

  // Polar Expedition Section 4: while my move runs, its card shows the number it was given ("number: 3"). No n: back to "number".
  Game.prototype.setNumber = function (n) {
    var chip = this.strip.querySelector(".bc-move-num");
    if (!chip) return;
    chip.textContent = n ? "number: " + n : "number";
    chip.classList.toggle("is-lit", !!n);
  };

  // ---------- Section 6 reveal step (Tobbo's Coding Quest): "kind": "reveal" ----------
  // Shows the child's own snow picture code (saved when the free path puzzle was won) as small blocks and as real code,
  // one line per block. Go: Tobbo walks it and each line lights up. Then Tobbo asks which line makes Tobbo go one way, and the
  // child taps that line to win. If there is no saved code, or it does not fit this board, the puzzle's own code is used.
  Game.prototype.useMine = function (p) {
    var g = this, mine = state.myProg;
    g.program = fromJSON(p.solution); g.routine = fromJSON(p.routine); g.mine = false;
    if (mine && Array.isArray(mine.main) && mine.main.length) {
      var routine = Array.isArray(mine.routine) ? mine.routine : [], fits = false;
      try { fits = simulate(p, mine.main, routine).ok && !!askOp(mine.main, routine); } catch (e) { fits = false; }
      if (fits) { g.program = mine.main; g.routine = routine; g.mine = true; }
    }
    g.asking = false; g.ask = askOp(g.program, g.routine);
  };

  Game.prototype.drawReveal = function () {
    var g = this, box = g.revealBox;
    box.innerHTML = "";
    var blocks = el("div", "bc-reveal-blocks");
    blocks.appendChild(el("p", "bc-reveal-title", g.mine ? "My blocks" : "Tobbo's blocks"));
    if (usesMagic(g.program) && g.routine.length) {
      blocks.appendChild(el("p", "bc-hint-small", "My magic move"));
      blocks.appendChild(hintChips(g.routine));
      blocks.appendChild(el("p", "bc-hint-small", "Tobbo's code"));
    }
    blocks.appendChild(hintChips(g.program));
    var code = el("div", "bc-reveal-code");
    code.appendChild(el("p", "bc-reveal-title", "Real code"));
    var lines = el("div", "bc-reveal-lines");
    realRows(g.program, g.routine).forEach(function (r) {
      var line = el("button", "bc-code-line");
      line.type = "button";
      line.textContent = words(r.text);
      if (r.path) line.dataset.path = r.path;
      line.setAttribute("aria-label", lineSay(r));
      line.addEventListener("click", function () { g.pickLine(r, line); });
      lines.appendChild(line);
    });
    code.appendChild(lines);
    box.appendChild(blocks);
    box.appendChild(code);
    box.classList.toggle("is-asking", !!g.asking);
  };

  // What a line of real code says, for the voice ("repeat 4 times {" is read "repeat 4 times").
  function lineSay(r) {
    var t = words(r.text.trim()).replace(/\s*\{$/, "");
    if (t === "}") return "This line ends the box.";
    if (t === "my move is") return "This line starts my magic move.";
    if (t === "my move (number) is") return "This line starts my magic move. The move takes a number.";
    return "This line says " + t + ".";
  }

  Game.prototype.askLine = function () {
    var g = this;
    g.light(null);
    g.running = false;
    g.root.classList.remove("is-running");
    g.asking = true;
    g.revealBox.classList.add("is-asking");
    SOUND.pick();
    // when that way is only inside the magic move, say where to look (the "my move" line runs the whole move)
    g.askInMove = !realRows(g.program, g.routine).some(function (r) { return r.op === g.ask && r.path.charAt(0) !== "m"; });
    g.tell((g.askInMove ? "Look in my magic move. Tap" : "Now tap") + " the line of real code that makes Tobbo " + askSay(g.ask) + ".");
    return Promise.resolve();
  };

  Game.prototype.pickLine = function (r, line) {
    var g = this, p = g.puzzle();
    if (g.running) return;
    unlockAudio();
    if (!g.asking) { SOUND.tap(); g.tell(lineSay(r)); return; }        // before Go: tap a line to hear what it says
    if (r.op === g.ask) {
      g.running = true;
      g.asking = false;
      g.revealBox.classList.remove("is-asking");
      line.classList.add("is-right");
      g.pip.classList.add("bc-happy");
      SOUND.win();
      g.tell(p.win);
      wait(1800).then(function () { g.pip.classList.remove("bc-happy"); line.classList.remove("is-right"); g.running = false; g.solved(3); });
      return;
    }
    SOUND.oops();
    line.classList.add("bc-wiggle");
    setTimeout(function () { line.classList.remove("bc-wiggle"); }, 900);
    g.tell(r.op === "magic" ? "That line runs the whole magic move. Find the line inside the move that makes Tobbo " + askSay(g.ask) + "."
      : "Not that one. " + lineSay(r) + " Find the line that makes Tobbo " + askSay(g.ask) + ".");
  };

  Game.prototype.pick = function (src) {
    var g = this;
    if (g.running) return;
    SOUND.tap();
    g.current = src; g.program = g.scripts[src]; g.target = null;
    g.drawStrip();
  };

  // Grown-up peek: Tobbo's blocks written as words. Shown only when the grown-ups menu switches it on.
  Game.prototype.drawPeek = function () {
    var g = this;
    g.peek.hidden = !state.peek;
    if (!state.peek) return;
    var asWords = codeWords;
    if (g.event) {
      g.peek.textContent = "Grown-up peek: " + g.puzzle().events.map(function (src) {
        return words("when " + SRC_NAME[src] + " is tapped { ") + (g.scripts[src].length ? asWords(g.scripts[src]) : "") + " }";
      }).join("; ");
      return;
    }
    if (g.magic) {
      g.peek.textContent = "Grown-up peek: my move = { " + asWords(g.routine) + " }; Tobbo's code: " + (g.program.length ? asWords(g.program) : "no blocks yet");
      return;
    }
    g.peek.textContent = words("Grown-up peek: " + (g.program.length ? asWords(g.program) : "no blocks yet"));
  };

  Game.prototype.light = function (step) {
    var g = this, root = g.reveal ? g.revealBox : g.strip;      // the reveal step lights the lines of real code
    root.querySelectorAll(".is-running").forEach(function (n) { n.classList.remove("is-running"); });
    if (!step) { g.setNumber(); return; }
    [step.path, step.call].forEach(function (path) {
      if (!path) return;
      var n = root.querySelector('[data-path="' + path + '"]');
      if (n) n.classList.add("is-running");
      var parts = path.split(".");
      for (var k = 1; k < parts.length; k++) {
        var loop = root.querySelector((g.reveal ? "" : ".bc-loop") + '[data-path="' + parts.slice(0, k).join(".") + '"]');
        if (loop) loop.classList.add("is-running");
      }
    });
  };

  var OOPS = {
    empty: "Tap the arrow blocks to make Tobbo's code first.",
    edge: "Oops! Tobbo can't go that way. Let's try again.",
    bump: "Oops! Something is in the way. Let's try again.",
    nogift: "Oops! There is no {gift} there. Let's try again.",
    notyet: "Tobbo didn't get the {gift} yet. Let's try again.",
    notree: "Tobbo needs to go to the {home}. Let's try again.",
    nopower: "Oops! The power is 0, so it can't go down.",
    full: "Oops! The power is full. It can't go past " + MOST_POWER + ".",
    forever: "Oops! This repeat would never stop. Check the blocks inside it, and what Tobbo is looking for.",
    nomagic: "The magic move is empty. Put some blocks in it first."
  };
  // Section 5: the counter does not match (never "3 {gift}": the number stands alone).
  function miscount(result) {
    return "Tobbo picked up " + result.got + ". The counter says " + result.counter + ". Add one each time Tobbo picks one up.";
  }

  // Tobbo's Coding Quest ("scroll_to_board" in its course.json): pressing Go scrolls smoothly up to the snow, because on a phone the
  // Go button is below the board and Tobbo would walk out of sight. Does nothing when the whole stage is already on screen.
  // ---------- Stop, Back and hints (Tobbo's Coding Quest: "help" in its course.json) ----------
  // A pause that Stop can end early.
  Game.prototype.pause = function (ms) {
    var g = this;
    return new Promise(function (resolve) {
      var t = setTimeout(done, reduce ? Math.min(ms, 250) : ms);
      function done() { clearTimeout(t); var i = g.sleepers.indexOf(done); if (i >= 0) g.sleepers.splice(i, 1); resolve(); }
      g.sleepers.push(done);
    });
  };

  // Stop: ends the run on screen, puts Tobbo and the presents back, and leaves the code as it was, ready to be fixed.
  Game.prototype.stop = function () {
    var g = this;
    if (!g.running) return;
    g.runId++;
    g.sleepers.slice().forEach(function (wake) { wake(); });
    hush();
    g.pip.classList.remove("bc-oops", "bc-happy");
    g.counter.classList.remove("is-pop");
    g.light(null);
    g.look(null);
    g.running = false;
    g.root.classList.remove("is-running");
    g.mapsDone = {};
    if (g.mapCount() > 1) g.showMap(0); else { g.placePip(g.puzzle().pip, true); g.setCounter(g.puzzle().power || 0); }
    g.drawMaps();
    g.tell("Stopped! Change Tobbo's code, then tap Go.");
    g.go.focus({ preventScroll: true });
  };

  // Restart: forget the saved code for this puzzle and load it again from its starter (Tobbo's Coding Quest stops a run first).
  Game.prototype.restartPuzzle = function () {
    var g = this;
    if (g.running) { if (g.data.help) g.stop(); else return; }
    SOUND.tap();
    delete state.code[g.puzzle().id];
    g.load(g.index, true);
    g.tell("Let's start again. " + g.puzzle().say);
  };

  // Menu (the Back button): the course page, where the sections are. The code is already saved after every change.
  Game.prototype.goBack = function () {
    var g = this;
    if (g.running) g.stop();
    SOUND.tap();
    location.href = g.data.home;
  };

  // The block in the palette that matches a block of the answer.
  function paletteOp(b) { return b.op === "until" ? "until-" + b.see : b.op === "if" ? "if-" + b.see : b.op === "repeat" && b.n === "counter" ? "repeat-counter" : b.n === "number" ? "repeat-number" : b.op === "magic" && b.n ? "magic-number" : b.op; }
  function sameKind(a, b) { return a.op === b.op && (a.op === "if" ? a.dir === b.dir && a.see === b.see : a.op === "until" ? a.see === b.see : ["number", "counter"].every(function (w) { return (a.n === w) === (b.n === w); })); }     // a repeat counts even when its number is different

  // Pictures of the answer, small and not tappable.
  function hintChips(list) {
    var wrap = el("span", "bc-chips");
    list.forEach(function (b) {
      if (b.body) {
        var box = el("span", "bc-chip-loop" + (b.op === "if" ? " bc-chip-loop--if" : ""));
        box.appendChild(el("span", "bc-block bc-block--mini bc-block--" + paletteOp(b), blockIcon(paletteOp(b))));
        box.appendChild(el("span", "bc-chip-note", b.op === "until" ? words(UNTIL_WORD[b.see]).replace("Christmas ", "") : b.op === "if" ? (b.n !== undefined ? numWords(b) : b.see === "zero" ? UNTIL_WORD.zero : WAY[b.dir]) : b.n === "counter" || b.n === "number" ? b.n : "&times;" + b.n));
        box.appendChild(hintChips(b.body));
        if (b.not && b.not.body.length) { box.appendChild(el("span", "bc-chip-note", "else")); box.appendChild(hintChips(b.not.body)); }
        wrap.appendChild(box);
      } else {
        wrap.appendChild(el("span", "bc-block bc-block--mini bc-block--" + paletteOp(b), blockIcon(paletteOp(b))));
        if (b.n) wrap.appendChild(el("span", "bc-chip-note", String(b.n)));       // my move with a number
      }
    });
    return wrap;
  }

  // Tobbo's Coding Quest: the right if block, but its arrow points the wrong way.
  function arrowHint(have, want) {
    return have && want && have.op === "if" && want.op === "if" && have.see === want.see && have.dir !== want.dir
      ? "Look at the " + words(BLOCK_NAME[paletteOp(want)]) + " block. Tap its arrow until it points " + want.dir + "." : "";
  }

  // The first box whose blocks are not right yet, in words ("" when every box is right).
  function boxHint(have, list, inner) {
    for (var i = 0; i < list.length; i++) {
      var b = list[i], h = have[i];
      if (!b.body || !h || !sameKind(h, b)) continue;
      var pairs = [[h.body, b.body, b.not ? "the yes box of the " : "the "]].concat(b.not ? [[h.not.body, b.not.body, "the else box of the "]] : []);
      for (var j = 0; j < pairs.length; j++) {
        var got = pairs[j][0], want = pairs[j][1], k = 0;
        while (k < got.length && k < want.length && sameKind(got[k], want[k])) k++;
        var rep = function (x) { return x.op === "repeat" && x.n > 1; };      // a repeat inside a repeat: "big" and "small", as in the lesson
        var box = pairs[j][2] + (rep(b) ? inner ? "small " : b.body.some(rep) ? "big " : "" : "") + words(BLOCK_NAME[paletteOp(b)]) + " block";
        if (arrowHint(got[k], want[k])) return arrowHint(got[k], want[k]);
        if (k < want.length) return "Look in " + box + ". " + (k < got.length ? "Block " + (k + 1) + " in there is not right yet." : "It needs the " + (rep(b) && rep(want[k]) ? "small " : "") + words(BLOCK_NAME[paletteOp(want[k])]) + " block" + (k ? " next." : "."));
        if (got.length > want.length) return "Look in " + box + ". There are too many blocks in there.";
        var deeper = boxHint(got, want, true);
        if (deeper) return deeper;
      }
      if (inner && b.op === "repeat" && b.n > 1 && h.n > 1 && h.n !== b.n) return "Look at the small Repeat block. Change its number to " + b.n + ".";      // a repeat inside a repeat
    }
    return "";
  }

  // The answer in short spoken words, e.g. "Repeat 3 times: right, up. Then pick up."
  function planWords(list) {
    return list.map(function (b) {
      if (b.op === "repeat") return "repeat " + (b.n === "counter" ? "as many times as the counter says" : b.n === "number" ? "number times" : b.n + " times") + ": " + planWords(b.body);
      if (b.op === "until") return "repeat until " + UNTIL_SAY[b.see] + ": " + planWords(b.body);
      if (b.not) return "if " + ifSay(b) + ": " + (planWords(b.body) || "do nothing") + (b.not.body.length ? ", else: " + planWords(b.not.body) : "");
      if (b.n !== undefined && b.op === "if") return "if " + numWords(b) + ": " + planWords(b.body);
      if (b.op === "if") return "if Tobbo sees a " + SEE_WORD[b.see] + " " + WAY[b.dir] + ": " + planWords(b.body);
      if (b.op === "magic" && b.n) return "my move " + b.n;
      return (BLOCK_NAME[b.op] || b.op).toLowerCase();
    }).join(", then ");
  }

  // Hint 1: the next block to use (and that block in the palette wiggles). Hint 2: the whole plan in pictures and words.
  // Then the box offers "Show me the answer", which puts the answer in Tobbo's code for 1 star.
  Game.prototype.hint = function () {
    var g = this, p = g.puzzle(), answer = g.event ? [] : fromJSON(p.solution), mine = fromJSON(p.routine);
    var own = g.magic && (!g.routine.length || (g.numbered ? JSON.stringify(g.routine) !== JSON.stringify(mine)
      : !simulateAll(g.data.puzzles[g.index], answer, g.routine).ok));     // a magic move puzzle: the move comes first, until it works
    var list = own ? mine : answer, have = own ? g.routine : g.program, k = 0;
    SOUND.tap();
    if (g.running) return;
    g.hintBox.innerHTML = "";
    if (p.tip && (p.kind || !g.tipped)) {    // a puzzle with a "tip": the idea first (why, not which block). Free path, build and real code: only the tip
      g.tipped = true;
      g.hintBox.appendChild(el("p", "bc-hint-text", words(p.tip)));
      if (!p.kind) g.hintBox.appendChild(el("p", "bc-hint-small", "Still stuck? Tap Hint again."));
      if (p.kind) speak(p.tip); else g.tell(p.tip);      // the real code question stays on screen
      g.hintBox.hidden = false;
      g.showHint();
      return;
    }
    g.hintLevel = Math.min(g.hintLevel + 1, 2);
    if (g.hintLevel === 1) {
      var wrong = null;
      while (k < have.length && k < list.length && sameKind(have[k], list[k])) {
        if ((have[k].op === "repeat" || have[k].n) && have[k].n !== list[k].n && list[k].n !== "counter") { wrong = list[k]; break; }
        k++;
      }
      var next = list[Math.min(k, list.length - 1)], msg;
      if (wrong) { msg = "Good start! Change the " + (wrong.op === "magic" ? "My move" : "Repeat") + " number to " + wrong.n + "."; next = wrong; }
      else if (arrowHint(have[k], list[k])) { msg = arrowHint(have[k], list[k]); next = null; }
      else if (own && !g.numbered && have.length > k) { msg = "Block " + (k + 1) + " in the pink box is not right. Tap it to take it away."; next = null; }
      else if ((k >= list.length ? g.data.guide : !p.facing && k) && (msg = boxHint(have, list))) next = null;      // the big blocks are right: name the box to look in (levels 1 and 2: before the next big block)
      else if (FIRST && have.length > k && (p.start || k >= list.length)) { msg = "Look at block " + (k + 1) + " in Tobbo's code. Tap it to take it away."; next = null; }      // Code with Tobbo: a wrong or extra block goes first
      else if (k >= list.length) msg = "All the big blocks are there. Check the numbers and the blocks inside, then tap Go.";
      else msg = (k ? "Good start! Next, use the " : "Start with the ") + (next.op === "if" && !g.data.guide ? "If" : next.op === "if" || next.op === "until" || typeof next.n === "string" || next.n && next.op === "magic" ? words(BLOCK_NAME[paletteOp(next)]) : BLOCK_NAME[next.op] || next.op) + " block." +
        (next.n && next.n !== "counter" && next.n !== "number" ? " Make it " + next.n + "." : "") + (next.op !== "if" || p.facing ? "" : next.see === "zero" ? " It asks if the power is 0." : " Tobbo looks " + WAY[next.dir] + ".");
      if (own && (next || g.numbered)) msg = (g.routine.length && !g.numbered ? "Finish the pink box first. " : "First make your own move. ") + msg;
      g.hintBox.appendChild(el("p", "bc-hint-text", msg));
      g.tell(msg);
      var btn = wrong || !next || k >= list.length ? null : g.palette.querySelector(".bc-block--" + paletteOp(next));
      if (btn) { btn.classList.add("bc-hint-pulse"); setTimeout(function () { btn.classList.remove("bc-hint-pulse"); }, 3500); }
    } else {
      var plan = (g.magic ? "My move: " + planWords(mine) + ". Then Tobbo: " : "") + planWords(answer) + ".";
      g.hintBox.appendChild(el("p", "bc-hint-text", "Here is the plan:"));
      if (g.magic) { g.hintBox.appendChild(el("p", "bc-hint-small", "My move")); g.hintBox.appendChild(hintChips(mine)); g.hintBox.appendChild(el("p", "bc-hint-small", "Tobbo's code")); }
      g.hintBox.appendChild(hintChips(answer));
      var show = el("button", "bc-small-button bc-show-me", "Show me the answer");
      show.type = "button";
      show.addEventListener("click", function () { g.showAnswer(); });
      g.hintBox.appendChild(el("p", "bc-hint-small", "If I show you the answer, you get 1 star."));
      g.hintBox.appendChild(show);
      g.tell("Here is the plan: " + plan);
    }
    g.hintBox.hidden = false;
    g.showHint();
  };

  // ---------- "Watch Tobbo" lessons and the block guide ----------
  // A puzzle's "lesson" is shown before the puzzle the first time: a small map, a finished program and some steps. Each step says
  // something and can point at a part of the code ("point"), run the program on one of the lesson's maps ("run") or ask what Tobbo
  // will do ("ask", with the answers, then Tobbo shows it). It uses the same board and code box as the puzzles; the code is not tappable.
  Game.prototype.startLesson = function (i) {
    var g = this;
    g.load(i, true);
    var own = g.data.puzzles[i].lesson, picks = !own.events && hasOp(fromJSON(own.program).concat(fromJSON(own.routine)), "gift");
    g.lesson = Object.assign({ blocks: picks ? ["gift"] : [] }, own);       // a lesson with the pick up block: Tobbo only picks up when told
    g.root.classList.add("bc-app--lesson");
    g.strip.setAttribute("inert", "");
    g.teach.hidden = false;
    g.event = !!own.events;                              // a lesson about "When I tap" cards has its own cards
    g.path = g.reveal = false;
    g.magic = !!g.lesson.routine;                        // a lesson about my move shows the pink box too
    g.numbered = g.magic && givesNumber(fromJSON(own.program));
    g.root.classList.toggle("bc-app--lesson-small", g.magic || g.power || FIRST || g.lesson.tell === "count");      // CSS: tighter boxes and a smaller map on phones, so all of it is on screen
    g.root.classList.toggle("bc-app--lesson-row", g.lesson.rows === 1);       // a map of one row can be as wide as the screen
    g.target = null; g.into = "";
    g.routine = fromJSON(g.lesson.routine);
    g.code.hidden = false;
    g.code.querySelector(".bc-code-label").textContent = g.magic ? "My code" : "Tobbo's code";
    g.drawMaps();
    g.lessonStep(0);
    g.root.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
  };

  // Leaves the lesson screen. load() then puts the puzzle and the child's own code back.
  Game.prototype.closeLesson = function () {
    var g = this;
    g.quiet();
    g.point("");
    g.lesson = null; g.childTaps = "";
    g.root.classList.remove("bc-app--lesson", "bc-app--lesson-small", "bc-app--lesson-row");
    g.strip.removeAttribute("inert");
    g.teach.hidden = true;
    g.teach.innerHTML = "";
  };
  Game.prototype.endLesson = function () {
    var g = this;
    state.lessons = state.lessons || {};
    state.lessons[g.data.puzzles[g.index].id] = true;
    g.load(g.index);                         // saves too
    speak(g.puzzle().say);
  };

  // Stops whatever the lesson is doing (a run or a pause), so a tap on Next is never slow.
  Game.prototype.quiet = function () {
    this.runId++;
    this.sleepers.slice().forEach(function (wake) { wake(); });
    hush();
    this.light(null);
    this.look(null);
  };

  Game.prototype.lessonTell = function (msg) { this.lessonSay = msg; this.tell(msg); };
  // Long enough to hear or read the words. Not shortened by "reduce motion", because it is reading time.
  Game.prototype.read = function (msg) {
    var g = this;
    return new Promise(function (resolve) {
      var more = 40, t = setTimeout(check, 1000 + words(msg).length * 62);
      function check() { if (talking && more--) t = setTimeout(check, 150); else done(); }      // still speaking: wait for the end (6 seconds at most)
      function done() { clearTimeout(t); var i = g.sleepers.indexOf(done); if (i >= 0) g.sleepers.splice(i, 1); resolve(); }
      g.sleepers.push(done);
    });
  };

  // What Tobbo decides at an if / else block, in words: the question, the answer and the box Tobbo does.
  Game.prototype.ifTell = function (step) {
    var list = this.program, b = null, parts = step.path.split(".");
    for (var k = 0; k < parts.length; k++) {
      if (parts[k] === "e") list = b.not.body; else { b = list[+parts[k]]; list = b.body || []; }
    }
    if (!b.not && this.lesson.brief) return step.yes ? "A " + SEE_WORD[b.see] + " " + WAY[b.dir] + "? Yes!" : "";
    if (!b.not) return "A " + SEE_WORD[b.see] + " " + WAY[b.dir] + "? " + (step.yes ? "Yes! Do the blocks inside." : "No.");      // Tobbo's Coding Quest: an arrow and no else box
    var box = step.yes ? b.body : b.not.body;
    if (this.lesson.brief) return (b.see === "zero" ? "Is the power 0? " : (b.see === "gift" ? "{gift}" : b.see === "edge" ? "Edge" : "Snowman") + " ahead? ") + (step.yes ? "Yes! " : "No. ") + (box.length ? "So " + planWords(box) + "." : "");
    var ask = b.see === "zero" ? "Is the power 0?" : b.see === "edge" ? "Is the edge ahead?" : "Is there a " + SEE_WORD[b.see] + " ahead?";
    return ask + (step.yes ? " Yes! Tobbo does the yes box" : " No. Tobbo does the else box") + (box.length ? ": " + planWords(box) + "." : ". It is empty, so Tobbo does nothing.");
  };

  // What Tobbo says at a turn, a repeat or a repeat until block, for a lesson with "tell": "turns", "repeat", "move" (the number my move
  // was given, then each time round its repeat number), "count" (every block; in a repeat the number of the step, and the round of a big repeat), "power" (every new power, and the until questions) or
  // "until" (one repeat or until block, not one inside another). "" = say nothing. time: how many times the first block of the repeat has started.
  Game.prototype.stepTell = function (step, time) {
    var tell = this.lesson && this.lesson.tell;
    if (tell === "turns" && TURNS[step.op]) return BLOCK_NAME[step.op] + ". Now Tobbo is facing " + step.face + ".";
    if (step.op === "counter") return "";      // the repeat counter block says its number itself (animate)
    if (tell === "repeat" && FIRST) return time ? time + "." : /\./.test(step.path) ? "" : BLOCK_NAME[step.op] + ".";      // "Right. Right." the long way, "1. 2." in a repeat
    if (tell === "repeat" && time) return "Time " + time + " of " + this.program[+step.path.split(".")[0]].n + ".";
    if (tell === "count") {
      if (step.op === "if") return "";      // ifTell says the question
      if (step.call) return (step.path === "m.0" ? "Magic move! " : "") + BLOCK_NAME[step.op] + ".";
      if (step.op === "count") return "Add one. The counter says " + step.count + ".";
      var at = step.path.split("."), box = this.program[+at[0]], big = at.length > 2;
      if (this.lesson.brief && hasOp(this.program, "count") && box.n !== "counter") return "";      // only the counting is said, not every step
      if (at.length < 2 || box.op === "if" || hasOp(box.body, "count") || +at[at.length - 1]) return BLOCK_NAME[step.op] + ".";      // not in a repeat, or not the first block in it
      this.lap = this.lapOf === at[0] ? this.lap + 1 : 1;      // the next repeat block starts at 1 again
      this.lapOf = at[0];
      if (!big) return this.lap + ".";
      var small = box.body[+at[1]].n, k = (this.lap - 1) % small;
      return (k ? "" : "Round " + ((this.lap - 1) / small + 1) + ". ") + "Step " + (k + 1) + ".";
    }
    if (tell === "move" && step.op === "call") {
      this.given = step.n; this.lap = 0;
      return "My move " + step.n + "." + (this.lesson.brief ? "" : " The number is " + step.n + ".");
    }
    if (tell === "move" && step.path === "m.0.0" && !this.lesson.brief) return ++this.lap + " of " + this.given + ".";
    if (tell === "power" && step.count !== undefined) return "Now the power is " + step.count + ".";
    if ((tell === "until" || tell === "power") && step.op === "until") {
      var see = this.program[+step.path].see;
      return (see === "zero" ? "Is the power 0? " : see === "tree" ? "At the {home}? " : see === "edge" ? "Edge ahead? " : "Snowman ahead? ") + (step.yes ? "Yes! Stop repeating." : "No. Tobbo does the box.");
    }
    return "";
  };

  // The part of the code a step points at: "0" is the block at path 0, "0:ask" its question, "0:times" its number, "0:yes" and "0:no" its boxes.
  // "pip" or "bell" is that thing's card ("pip.0" its first block).
  // "m" is the pink box ("m.0" its first block, "m:number" its number), "main" is Tobbo's code box, "power" is the power box and "counter" is the counter box.
  Game.prototype.point = function (where) {
    var g = this;
    g.root.querySelectorAll(".bc-point").forEach(function (n) { n.classList.remove("bc-point"); });
    if (!where) return;
    if (where === "power" || where === "counter") { g.counter.classList.add("bc-point"); return; }
    var bit = where.split(":"), card = { m: "routine", main: "main" }[bit[0]];
    var box = g.strip.querySelector(card ? '[data-card="' + card + '"]' : '[data-path="' + bit[0] + '"], .bc-event[data-src="' + bit[0] + '"]');
    var part = { number: ".bc-move-num", ask: ".bc-asks, .bc-if-look", times: ".bc-loop-count", yes: ".bc-if-bodies > .bc-loop-body", no: ".bc-if-bodies > .bc-else-body" }[bit[1]];
    if (box && part) box = box.querySelector(part);
    if (box) box.classList.add("bc-point");
  };

  // Answers as pictures (Code with Tobbo, for children who cannot read): {"dots": 3} is three dots and the number, {"block": "up"} is that block.
  function answerName(a) { return typeof a === "string" ? "" : a.block ? BLOCK_NAME[a.block] : String(a.dots); }
  function answerPic(a) {
    return a.block ? '<span class="bc-block bc-block--mini bc-block--' + a.block + '">' + blockIcon(a.block) + '</span>'
      : '<span class="bc-loop-dots">' + loopDots(a.dots) + '</span><span class="bc-loop-num">' + a.dots + '</span>';
  }
  var NEXT_ICON = ' <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 4l9 8-9 8" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var AGAIN_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.5-5.8M4 4v5h5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg> ';

  Game.prototype.lessonStep = function (n) {
    var g = this, L = g.lesson, s = L.steps[n], last = n === L.steps.length - 1;
    g.quiet();
    g.map = s.map || 0;
    g.childTaps = s["try"] ? s.tap : "";                 // "try": the child taps this thing ("tap") on the snow
    g.drawBoard();
    g.setCounter(g.puzzle().power || 0);
    if (g.event) { g.scripts = scriptsFromJSON(s.program || L.program, L.events); g.done = {}; g.current = ""; }
    g.program = g.event ? [] : fromJSON(s.program || L.program);        // a step can show another program: the long way first, then the short way
    if (L.routine) g.magic = usesMagic(g.program);       // the long way has no pink box
    g.drawStrip();
    g.point(s.point);
    g.teach.innerHTML = "";
    g.teach.appendChild(el("p", "bc-teach-title", "Watch Tobbo: " + words(L.title) + ' <span class="bc-teach-count">' + (n + 1) + " of " + L.steps.length + "</span>"));
    var answers = el("div", "bc-teach-answers"), row = el("div", "bc-teach-row");
    function button(cls, label, then) {
      var b = el("button", cls, label);
      b.type = "button";
      b.addEventListener("click", function () { unlockAudio(); SOUND.tap(); then(b); });
      return b;
    }
    var next = button("bc-big-button bc-teach-next", (last ? "Let's try!" : "Next") + (FIRST ? NEXT_ICON : ""), function () { if (last) g.endLesson(); else g.lessonStep(n + 1); });
    if (n) row.appendChild(button("bc-small-button", "Back", function () { g.lessonStep(n - 1); }));
    if (s.run) row.appendChild(button("bc-small-button", (FIRST ? AGAIN_ICON : "") + "Again", function () { show(s.say); }));
    if (!last) row.appendChild(button("bc-small-button bc-teach-skip", "Skip", function () { g.endLesson(); }));
    row.appendChild(next);
    // Say the words, then Tobbo runs the program on this step's map.
    function show(msg, after) {
      g.quiet();
      g.point(s.point);
      g.placePip(g.puzzle().pip, true);
      g.lessonTell(msg);
      var id = g.runId, p = g.puzzle();
      return g.read(msg).then(function () {
        if (id !== g.runId) return;
        g.point("");
        return g.event ? g.tapCard(s.tap) : g.animate(p, simulate(p, g.program, g.routine));
      }).then(function () {
        if (id !== g.runId) return;
        g.light(null);
        (s.oops ? SOUND.oops : SOUND.pick)();        // "oops": this step's program goes wrong on purpose, to show why
        if (after || s.end) g.lessonTell(after || s.end);
      });
    }
    if (s.ask) {
      next.hidden = true;
      s.ask.forEach(function (label, k) {
        var name = answerName(label), b = button("bc-small-button bc-teach-answer" + (name ? " bc-teach-answer--pic" : ""), name ? answerPic(label) : words(label), function (b) {
          if (k !== s.right) {
            b.disabled = true;
            SOUND.oops();
            g.lessonTell((name ? name + ". " : "") + s.no);         // a picture answer is said out loud first
            return;
          }
          answers.querySelectorAll("button").forEach(function (x) { x.disabled = true; });
          b.classList.add("is-right");
          next.hidden = false;
          show(s.yes);
        });
        if (name) b.setAttribute("aria-label", name);
        answers.appendChild(b);
      });
      g.teach.appendChild(answers);
      g.lessonTell(s.say);
    } else if (s["try"]) {                               // the child taps; Next comes after the first tap, and more taps are fine
      next.hidden = true;
      g.srcEl[s.tap].classList.add("bc-point");
      g.lessonTell(s.say);
      var busy = false;
      g.onTap = function () {
        if (busy) return;
        busy = true;
        g.quiet();
        var id = g.runId;
        g.tapCard(s.tap).then(function () {
          busy = false;
          if (id !== g.runId) return;
          g.light(null);
          SOUND.pick();
          next.hidden = false;
          g.lessonTell(s.end);
        });
      };
    } else if (s.run) show(s.say);
    else g.lessonTell(s.say);
    g.teach.appendChild(row);
    if (!next.hidden) next.focus({ preventScroll: true });
  };

  // A lesson about "When I tap" cards: a ring shows the tap, then that thing's card lights up and runs. Tobbo says each block.
  Game.prototype.tapCard = function (src) {
    var g = this, id = g.runId, ring = el("span", "bc-tap-ring", TAP_ICON), chain;
    g.srcEl[src].appendChild(ring);
    if (g.childTaps) chain = g.pause(300);               // the child's own tap: no need to say it
    else { SOUND.tap(); g.lessonTell("Tap!"); chain = g.read("Tap!"); }
    chain = chain.then(function () {
      ring.remove();
      if (id === g.runId) g.strip.querySelector('[data-src="' + src + '"]').classList.add("is-target");
    });
    flatten(g.scripts[src], src).forEach(function (step) {
      chain = chain.then(function () {
        if (id !== g.runId) return;
        g.light(step);
        g.lessonTell(BLOCK_NAME[step.op] + ".");
        return g.act(step.op);
      });
    });
    return chain;
  };

  // "What do these blocks do?": every block of this puzzle with its meaning (tap one to hear it), and the lessons so far.
  Game.prototype.guide = function () {
    var g = this;
    if (g.running) return;
    SOUND.tap();
    g.showOverlay('<p class="bc-overlay-title">What the blocks do</p><ul class="bc-guide"></ul><p class="bc-overlay-buttons"><button type="button" class="bc-big-button">Got it</button></p>');
    g.overlay.firstChild.classList.add("bc-overlay-card--guide");
    var list = g.overlay.querySelector(".bc-guide"), buttons = g.overlay.querySelector(".bc-overlay-buttons");
    g.data.puzzles[g.index].blocks.forEach(function (op) {
      var help = !g.data.puzzles[g.index].facing && IF_HELP[op] || BLOCK_HELP[op];
      var li = el("li"), b = el("button", "bc-guide-row", '<span class="bc-block bc-block--mini bc-block--' + op + '" aria-hidden="true">' + blockIcon(op) + '</span>' +
        '<span><strong>' + words(BLOCK_NAME[op]) + ':</strong> ' + words(help) + '</span>');
      b.type = "button";
      b.addEventListener("click", function () { speak(BLOCK_NAME[op] + ". " + help); });
      li.appendChild(b);
      list.appendChild(li);
    });
    g.data.puzzles.forEach(function (q, i) {
      if (!q.lesson || i > g.index) return;
      var b = el("button", "bc-small-button", "Watch Tobbo: " + words(q.lesson.title));
      b.type = "button";
      b.addEventListener("click", function () { SOUND.tap(); g.hideOverlay(); g.startLesson(i); });
      buttons.insertBefore(b, buttons.lastChild);
    });
    g.root.style.minHeight = g.overlay.firstChild.offsetHeight + 72 + "px";      // a long list may be taller than the game (hideOverlay puts it back)
    g.overlay.querySelector(".bc-big-button").addEventListener("click", function () {
      SOUND.tap(); g.hideOverlay();
      hush();
      g.guideBtn.focus({ preventScroll: true });
    });
  };

  // Smooth scroll to the hint box, just under the header (nothing happens if it is already in view).
  Game.prototype.showHint = function () {
    var g = this;
    var css = getComputedStyle(document.documentElement);
    var head = (parseFloat(css.getPropertyValue("--brand-h")) || 0) + (parseFloat(css.getPropertyValue("--nav-h")) || 0);
    var r = g.hintBox.getBoundingClientRect(), top = head + 8;
    if (r.top >= top && r.bottom <= window.innerHeight) return;
    window.scrollTo({ top: window.pageYOffset + r.top - top, behavior: reduce ? "auto" : "smooth" });
  };

  Game.prototype.showAnswer = function () {
    var g = this, p = g.puzzle();
    if (g.running) return;
    SOUND.tap();
    g.shown = true;
    g.program = fromJSON(p.solution);
    g.routine = fromJSON(p.routine);
    g.target = null; g.into = "main";
    g.keep(); g.drawStrip();
    g.placePip(p.pip, true);
    g.hintBox.hidden = true; g.hintBox.innerHTML = "";
    g.tell("Here is one way. Tap Go to watch Tobbo.");
  };

  Game.prototype.showBoard = function () {
    var g = this;
    if (!g.data.scroll_to_board) return;
    var css = getComputedStyle(document.documentElement);      // the header: brand bar, plus the menu bar that comes back when scrolling up
    var head = (parseFloat(css.getPropertyValue("--brand-h")) || 0) + (parseFloat(css.getPropertyValue("--nav-h")) || 0);   // 0 for the menu bar on phones
    var r = g.stage.getBoundingClientRect(), top = head + 8;
    if (r.top >= top && r.bottom <= window.innerHeight) return;
    window.scrollTo({ top: window.pageYOffset + r.top - top, behavior: reduce ? "auto" : "smooth" });
  };

  Game.prototype.run = function () {
    var g = this;
    if (g.running || g.event) return;
    unlockAudio();
    var maps = g.mapCount(), m = 0;          // Section 4: Go runs map 1, then map 2 (and map 3); all must work
    if (maps > 1 && g.map !== 0) g.showMap(0);
    var p = g.puzzle(), result = simulate(p, g.program, g.routine);
    if (result.reason === "empty" || result.reason === "nomagic") {
      var why = result.reason === "nomagic" ? OOPS.nomagic : g.magic ? "Put some blocks in Tobbo's code first." : OOPS.empty;
      SOUND.oops(); speak(why); g.say.textContent = words(why); return;
    }
    if (g.reveal) { g.asking = false; g.revealBox.classList.remove("is-asking"); }     // Go again: watch first, then the question
    g.running = true;
    var id = ++g.runId;                        // Stop makes this number old, and the run then does nothing more
    g.root.classList.add("is-running");
    g.showBoard();
    if (maps > 1) { g.mapsDone = {}; g.drawMaps(); }
    function next() {
      return g.animate(p, result).then(function () {
        if (id !== g.runId) return;
        if (!result.ok) return g.failed(p, result, maps > 1 ? m : -1);
        if (maps > 1) { g.mapsDone[m] = true; g.drawMaps(); }
        if (m === maps - 1) return g.won(p);
        SOUND.pick();
        g.tell("Map " + (m + 1) + " works! Now map " + (m + 2) + ".");
        return g.pause(1500).then(function () {
          if (id !== g.runId) return;
          m++; g.showMap(m);
          p = g.puzzle(); result = simulate(p, g.program, g.routine);
          return next();
        });
      });
    }
    next();
  };

  // Tobbo walks the steps of one run on the board on screen. The promise ends when the last step is done.
  Game.prototype.animate = function (p, result) {
    var g = this, id = g.runId;
    g.placePip(p.pip, true);
    g.setCounter(p.power || 0);
    var chain = g.pause(250), from = p.pip, times = 0;
    g.lapOf = "";
    result.steps.forEach(function (step) {
      chain = chain.then(function () {
        if (id !== g.runId) return;              // stopped
        g.light(step);
        var told = g.stepTell(step, /^\d+\.0$/.test(step.path) ? ++times : 0), heard = null;      // a lesson: Tobbo says what this block does
        if (told) { g.lessonTell(told); heard = g.read(told); }
        if (step.count !== undefined) {          // Section 5: the counter goes up (or the power goes up or down) and Tobbo says the number
          g.setCounter(step.count); g.counter.classList.add("is-pop"); SOUND.yes(); if (!told) speak(String(step.count));
          return (heard || g.pause(g.power ? 450 : 700)).then(function () { g.counter.classList.remove("is-pop"); });
        }
        if (step.op === "call") {                // my move starts: its number goes into the pink card, and Tobbo says it
          g.setNumber(step.n); SOUND.yes(); if (!told) speak("My move " + step.n);
          return heard || g.pause(900);
        }
        if (step.op === "counter") {             // a repeat counter block starts: it reads the counter
          g.setCounter(step.n, true);
          var now = "The counter says " + step.n + ". Repeat " + step.n + (step.n === 1 ? " time." : " times.");
          if (g.lesson) g.lessonTell(now); else g.tell(now);
          return (g.lesson ? g.read(now) : g.pause(2200)).then(function () { g.setCounter(step.n); });
        }
        if (step.op === "if") {                  // Section 4: show where Tobbo looks, and what Tobbo sees
          g.look(step);
          if (g.lesson) { var why = g.ifTell(step); if (why) g.lessonTell(why); return (why ? g.read(why) : g.pause(700)).then(function () { g.look(null); }); }
          return g.pause(700).then(function () { g.look(null); });
        }
        if (step.op === "until") {               // repeat until: a quick look before each go, and a longer one when it is time to stop
          g.look(step);
          return (heard || g.pause(step.yes ? 700 : step.power ? 450 : 220)).then(function () { g.look(null); });
        }
        if (TURNS[step.op]) { g.turnPip(step.face); SOUND.turn(); return heard || g.pause(600); }     // turn on the spot
        if (step.fail === "edge" || step.fail === "bump") {
          g.pip.style.setProperty("--x", step.x + (step.tx - step.x) * 0.3);
          g.pip.style.setProperty("--y", step.y + (step.ty - step.y) * 0.3);
          return g.pause(260);
        }
        if (MOVES[step.op] || step.op === "forward") {
          if (g.path) {                            // free path: Tobbo leaves footprints in the snow behind it
            var foot = el("span", "bc-foot bc-foot--" + (step.face || step.op), FOOT);
            g.cells[key(from[0], from[1])].appendChild(foot);
            from = [step.x, step.y];
          }
          g.pip.style.setProperty("--x", step.x); g.pip.style.setProperty("--y", step.y); SOUND.step();
        }
        if (step.pick) {
          var t = g.cells[key(step.x, step.y)].querySelector(".bc-thing--gift");
          if (t) t.classList.add("is-taken");
          setTimeout(SOUND.pick, 250);
        }
        return heard || g.pause(600);
      });
    });
    return chain;
  };

  Game.prototype.won = function (p) {
    var g = this, id = g.runId;
    if (g.reveal) return g.askLine();         // Section 6 reveal: Tobbo has walked the code; now the child finds a line
    g.light(null);
    g.running = false;
    g.root.classList.remove("is-running");
    g.pip.classList.add("bc-happy");
    SOUND.win();
    speak(p.win);
    var free = g.path || p.kind === "build";   // free path and build-your-own: any working code gets 3 stars
    // A free path waits longer, so the child can look at the footprint picture first.
    return wait(g.path ? 2600 : 1400).then(function () {
      if (id !== g.runId) return;              // the child tapped Back or started again meanwhile
      g.pip.classList.remove("bc-happy"); g.solved(free ? 3 : g.shown ? 1 : starsFor(p, g.program, g.routine));
    });
  };

  // map: the map that went wrong (Section 4), or -1. Tobbo stays on that map, so the child can see what happened.
  Game.prototype.failed = function (p, result, map) {
    var g = this, id = g.runId;
    SOUND.oops();
    var msg = (map >= 0 ? "Map " + (map + 1) + ": " : "") + (result.reason === "miscount" ? miscount(result) : OOPS[result.reason]);
    speak(msg);
    g.say.textContent = words(msg);
    g.pip.classList.add("bc-oops");
    var bad = result.failAt >= 0 ? g.strip.querySelector('[data-path="' + result.steps[result.failAt].path + '"]') : null;
    if (bad) bad.classList.add("bc-wiggle");
    return g.pause(1600).then(function () {
      if (id !== g.runId) return;              // Stop was tapped while Tobbo was saying oops
      g.pip.classList.remove("bc-oops");
      if (bad) bad.classList.remove("bc-wiggle");
      g.light(null);
      g.placePip(p.pip, true);
      if (g.power) g.setCounter(p.power);
      g.running = false;
      g.root.classList.remove("is-running");
    });
  };

  var EVENT_OOPS = {
    wrong: "Oops! That block is not right. Let's try again.",
    missing: "Good start! Something is missing. Add another block."
  };

  Game.prototype.tell = function (msg) { speak(msg); this.say.textContent = words(msg); };

  // Event puzzles: the child tapped a thing on the board, so run that thing's code.
  Game.prototype.fire = function (src) {
    var g = this, p = g.puzzle();
    unlockAudio();
    if (g.lesson) { if (src === g.childTaps) g.onTap(); return; }
    if (g.running || !g.event || p.events.indexOf(src) < 0) return;
    if (g.current !== src || g.target) { g.current = src; g.program = g.scripts[src]; g.target = null; g.drawStrip(); }
    var script = g.scripts[src], result = simulateEvent(p, src, script);
    if (result.reason === "empty") { SOUND.oops(); g.tell("Put some blocks next to " + SRC_NAME[src] + " first."); return; }
    g.running = true;
    g.root.classList.add("is-running");
    var chain = wait(200);
    result.steps.forEach(function (step, i) {
      chain = chain.then(function () { g.light(step); return i === result.failAt ? null : g.act(step.op); });
    });
    chain.then(function () {
      if (result.ok) {
        g.light(null);
        g.done[src] = true;
        g.ranAs[src] = JSON.stringify(script);
        g.drawStrip();
        var left = p.events.filter(function (s) { return !g.done[s]; });
        if (left.length) {
          g.running = false;
          g.root.classList.remove("is-running");
          SOUND.pick();
          g.tell("Yes! Now tap " + SRC_NAME[left[0]] + ".");
          return;
        }
        g.root.classList.remove("is-running");
        g.pip.classList.add("bc-happy");
        SOUND.win();
        g.tell(p.win);
        return wait(1600).then(function () { g.pip.classList.remove("bc-happy"); g.running = false; g.solved(eventStars(p, g.scripts)); });
      }
      SOUND.oops();
      g.tell(EVENT_OOPS[result.reason]);
      g.pip.classList.add("bc-oops");
      var bad = result.failAt >= 0 ? g.strip.querySelector('[data-path="' + result.steps[result.failAt].path + '"]') : null;
      if (bad) bad.classList.add("bc-wiggle");
      return wait(1600).then(function () {
        g.pip.classList.remove("bc-oops");
        if (bad) bad.classList.remove("bc-wiggle");
        g.light(null);
        g.running = false;
        g.root.classList.remove("is-running");
      });
    });
  };

  // One action block: the right picture moves (or glows when motion is reduced), with its own sound.
  Game.prototype.act = function (op) {
    var g = this, who = ACTION[op], target = who === "sky" ? g.board : g.srcEl[who], extra = null;
    if (!target) return wait(300);
    if (SOUND[op]) SOUND[op]();
    if (op === "snow") {
      extra = el("div", "bc-snowfall");
      extra.setAttribute("aria-hidden", "true");
      for (var i = 0; i < 18; i++) {
        var f = el("span");
        f.style.left = ((i * 37) % 96 + 2) + "%";
        f.style.top = ((i * 53) % 90 + 4) + "%";
        f.style.animationDelay = ((i * 7) % 10) / 10 + "s";
        extra.appendChild(f);
      }
      g.board.appendChild(extra);
    } else if (op === "sing") {
      extra = el("span", "bc-notes", "<span>&#9834;</span><span>&#9835;</span><span>&#9834;</span>");
      extra.setAttribute("aria-hidden", "true");
      g.pip.appendChild(extra);
    }
    target.classList.add("bc-act-" + op, "bc-acting");
    var hold = op === "snow" ? 1600 : op === "sing" || op === "dance" ? 1300 : 1000;
    // Full time even with reduced motion: then the picture glows instead of moving, and a child needs time to see it.
    return new Promise(function (r) { setTimeout(r, hold); }).then(function () {
      target.classList.remove("bc-act-" + op, "bc-acting");
      if (extra) extra.remove();
      return wait(150);                    // a short gap, so the same action twice looks like two
    });
  };

  Game.prototype.solved = function (stars) {
    var g = this, p = g.puzzle(), build = p.kind === "build";
    state.puzzles[p.id] = Math.max(stars, state.puzzles[p.id] || 0);
    if (p.kind === "path") {                                       // the child's own code, for the certificate
      state.myCode = realLines(g.program, g.routine);              // same as codeLines() when there is no magic move
      if (g.data.puzzles.some(function (q) { return q.kind === "reveal"; }))       // ... and for the reveal step (Tobbo's Coding Quest)
        state.myProg = JSON.parse(JSON.stringify({ main: g.program, routine: g.routine }));
    }
    delete state.code[p.id];                    // finished: the next visit starts from the starter again
    var all = g.data.puzzles.every(function (q) { return state.puzzles[q.id]; });
    var newSticker = all && !state.stickers[g.data.section];
    if (all) state.stickers[g.data.section] = true;
    save();
    g.drawDots();
    var last = g.index === g.data.puzzles.length - 1;
    var html = '<div class="bc-stars-big">' + starsHTML(stars, "lg") + '</div>' +
      '<p class="bc-overlay-title">' + (stars === 3 ? "Super!" : stars === 2 ? "Well done!" : "You did it!") + '</p>' +
      (stars < 3 && p.kind !== "hello" ? '<p class="bc-overlay-note">' + (g.shown ? "You looked at the answer, so this is 1 star. Try again for more!" : "For 3 stars, try with fewer blocks.") + '</p>' : "") +
      (build ? '<p class="bc-overlay-note">This is real code:</p>' + realCode(realLines(g.program, g.routine)) : "") +
      '<p class="bc-overlay-buttons">' +
      (stars < 3 && p.kind !== "hello" ? '<button type="button" class="bc-small-button" data-bc-again>Try again</button>' : "") +
      (build ? '<button type="button" class="bc-small-button" data-bc-again>Make another</button>' : "") +
      '<button type="button" class="bc-big-button" data-bc-next>' + (last ? "Finish" : "Next") + ' <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 4l9 8-9 8" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></button></p>';
    g.showOverlay(html);
    if (build) speak("You wrote real code!");
    var again = g.overlay.querySelector("[data-bc-again]");
    if (again) again.addEventListener("click", function () { SOUND.tap(); g.hideOverlay(); g.load(g.index, true); speak(g.puzzle().say); });
    g.overlay.querySelector("[data-bc-next]").addEventListener("click", function () {
      SOUND.tap();
      g.hideOverlay();
      if (all && (last || newSticker)) { g.sticker(); return; }
      var next = g.index + 1;
      if (next >= g.data.puzzles.length) next = 0;
      for (var k = 0; k < g.data.puzzles.length; k++) {      // the next puzzle not done yet
        var n = (g.index + 1 + k) % g.data.puzzles.length;
        if (!state.puzzles[g.data.puzzles[n].id]) { next = n; break; }
      }
      g.load(next);
      g.begin();
    });
  };

  Game.prototype.sticker = function () {
    var g = this, d = g.data;
    drawHome();                              // the certificate (last section) unlocks now, behind the sticker
    SOUND.win();
    speak("Hooray! You finished " + d.title + ". Here is your sticker!");
    g.showOverlay('<div class="bc-sticker-big">' + stickerSVG(d.sticker) + '</div>' +
      '<p class="bc-overlay-title">You won a sticker!</p>' +
      '<p class="bc-overlay-buttons"><a class="bc-small-button" href="' + d.home + '">Sticker book</a>' +
      (d.next ? '<a class="bc-big-button" href="' + d.next + '">Next section</a>'
        : d.certificate ? '<button type="button" class="bc-big-button" data-bc-cert-go>My certificate</button>'
        : '<button type="button" class="bc-big-button" data-bc-replay>Play again</button>') + '</p>');
    var cert = g.overlay.querySelector("[data-bc-cert-go]");
    if (cert) cert.addEventListener("click", function () {
      SOUND.tap(); g.hideOverlay(); drawHome();
      var box = document.querySelector("[data-bc-cert]");
      if (box) box.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
      speak(CERT_SAY);
    });
    var replay = g.overlay.querySelector("[data-bc-replay]");
    if (replay) replay.addEventListener("click", function () { SOUND.tap(); g.hideOverlay(); g.load(0); g.begin(); });
  };

  Game.prototype.showOverlay = function (html) {
    this.overlay.innerHTML = '<div class="bc-overlay-card" role="dialog" aria-modal="false">' + html + '</div>';
    this.overlay.hidden = false;
    this.play.setAttribute("inert", "");
    this.dots.setAttribute("inert", "");
    if (this.back) this.back.setAttribute("inert", "");
    var focus = this.overlay.querySelector(".bc-big-button");
    if (focus) focus.focus({ preventScroll: true });
    if (this.started) this.root.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });   // the card sits near the top of the game
  };
  Game.prototype.hideOverlay = function () {
    this.overlay.hidden = true;
    this.overlay.innerHTML = "";
    this.root.style.minHeight = "";
    this.play.removeAttribute("inert");
    this.dots.removeAttribute("inert");
    if (this.back) this.back.removeAttribute("inert");
  };

  // ---------- Grown-ups menu (landing page and section pages) ----------
  function grownups(box, onChange) {
    var body = box.querySelector(".bc-grownups-body");
    function row(label, name, options) {
      return '<fieldset class="bc-setting"><legend>' + label + '</legend>' + options.map(function (o) {
        return '<label><input type="radio" name="' + name + '" value="' + o[0] + '"' + (String(state[name]) === o[0] ? " checked" : "") + '> ' + o[1] + '</label>';
      }).join("") + '</fieldset>';
    }
    body.innerHTML =
      row("Voice", "voice", [["true", "On"], ["false", "Off"]]) +
      '<p class="bc-setting"><label><strong>Tobbo\'s voice</strong> <select data-bc-voice></select></label> <button type="button" class="quiz-button pdf-secondary" data-bc-voice-try>Hear Tobbo</button></p>' +
      row("Sounds", "sound", [["true", "On"], ["false", "Off"]]) +
      row("Grown-up peek (show Tobbo's code as words under the blocks)", "peek", [["true", "On"], ["false", "Off"]]) +
      row("Christmas extras (hat, presents, tree)", "xmas", [["auto", "December to mid January"], ["on", "Always"], ["off", "Never (fish and igloo)"]]) +
      '<p class="quiz-buttons"><button type="button" class="quiz-button" data-bc-save>Save progress</button>' +
      '<input type="file" id="bc-load-' + Math.random().toString(36).slice(2, 7) + '" class="visually-hidden" accept=".json,application/json" data-bc-load>' +
      '<label class="quiz-button pdf-secondary" data-bc-load-label>Load progress</label>' +
      '<button type="button" class="quiz-button pdf-secondary" data-bc-reset>Start again</button></p>' +
      '<p class="pc-status" role="status" aria-live="polite" data-bc-status></p>';
    var input = body.querySelector("[data-bc-load]"), status = body.querySelector("[data-bc-status]");
    body.querySelector("[data-bc-load-label]").setAttribute("for", input.id);
    var voices = body.querySelector("[data-bc-voice]");
    fillVoices(voices);
    function hearPip() { speak("Hello! I am Tobbo the Penguin. Let's go and find the {gift}!"); }
    body.querySelector("[data-bc-voice-try]").addEventListener("click", hearPip);
    body.addEventListener("change", function (e) {
      var t = e.target;
      if (t === voices) {
        try { if (t.value) localStorage.setItem(VOICE_KEY, t.value); else localStorage.removeItem(VOICE_KEY); } catch (err) { /* not saved */ }
        var picked = voiceList().filter(function (v) { return v.voiceURI === t.value; })[0];
        voice = picked || voiceList()[0] || null;
        hearPip();
      }
      if (t.type === "radio") {
        state[t.name] = t.name === "xmas" ? t.value : t.value === "true";
        if (t.name === "voice" && !state.voice) hush();
        save(); onChange();
      }
    });
    body.querySelector("[data-bc-save]").addEventListener("click", function () {
      var blob = new Blob([JSON.stringify({ app: APP, saved: new Date().toISOString(), progress: state }, null, 2)], { type: "application/json" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = FILE + "-progress-" + new Date().toISOString().slice(0, 10) + ".json";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
      status.textContent = "Progress saved to your downloads.";
    });
    input.addEventListener("change", function () {
      var file = input.files[0];
      if (!file) return;
      file.text().then(function (text) {
        var data = JSON.parse(text);
        if (!data || data.app !== APP || !data.progress || data.progress.v !== 1) throw new Error("bad");
        state = newPage(Object.assign(blank(), data.progress));
        save();
        status.textContent = "Progress loaded.";
        onChange(true);
      }).catch(function () { status.textContent = "That file is not a " + COURSE_NAME + " progress file."; });
      input.value = "";
    });
    body.querySelector("[data-bc-reset]").addEventListener("click", function () {
      var ask = window.siteConfirm ? window.siteConfirm({ title: "Start again?", message: "This takes away all stars and stickers saved in this browser.", confirmText: "Yes, start again" })
        : Promise.resolve(window.confirm("Take away all stars and stickers?"));
      ask.then(function (yes) {
        if (!yes) return;
        var keep = { xmas: state.xmas, voice: state.voice, sound: state.sound, peek: state.peek };
        state = Object.assign(blank(), keep);
        save();
        status.textContent = "Progress cleared.";
        onChange(true);
      });
    });
  }

  // ---------- Landing page: Tobbo, the sticker book and progress per section ----------
  // Section 6 certificate: locked until the section's sticker is won; shows the child's own snow path as real code.
  function drawCert() {
    document.querySelectorAll("[data-bc-cert]").forEach(function (box) {
      var won = !!state.stickers[box.getAttribute("data-bc-section")], code = state.myCode || [];
      box.querySelector("[data-bc-cert-locked]").hidden = won;
      box.querySelector("[data-bc-cert-paper]").hidden = !won;
      box.querySelector("[data-bc-cert-buttons]").hidden = !won;
      box.querySelector("[data-bc-cert-code-box]").hidden = !code.length;
      box.querySelector("[data-bc-cert-code]").textContent = code.join("\n");
      box.querySelector("[data-bc-cert-date]").textContent = new Date().toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
    });
  }

  function drawHome() {
    drawCert();
    var start = document.querySelector("[data-bc-start-link]");
    if (start && state.last && /\.html$/.test(state.last.page) && state.last.page !== "index.html") {
      start.setAttribute("href", state.last.page);
      start.textContent = "Carry on";
    }
    document.querySelectorAll("[data-bc-pip]").forEach(function (n) { n.innerHTML = pipSVG(); });
    document.querySelectorAll(".bc-hero-pip").forEach(function (n) { if (!n.querySelector(".bc-snowdrift")) { var calm = n.hasAttribute("data-bc-calm"); n.appendChild(snowLayer(false, calm)); n.appendChild(snowLayer(true, calm)); } });
    document.querySelectorAll("[data-bc-sticker]").forEach(function (slot) {
      var earned = !!state.stickers[slot.getAttribute("data-bc-section")];
      slot.classList.toggle("is-earned", earned);
      slot.querySelector(".bc-sticker-art").innerHTML = stickerSVG(slot.getAttribute("data-bc-sticker"));
      slot.setAttribute("aria-label", slot.querySelector(".bc-sticker-name").textContent + (earned ? ": sticker won" : ": not won yet"));
    });
    document.querySelectorAll("[data-bc-section-progress]").forEach(function (n) {
      if (!n.dataset.ids) return;
      var ids = n.dataset.ids.split(","), done = ids.filter(function (id) { return state.puzzles[id]; }).length;
      n.textContent = done + " of " + ids.length + " puzzles done";
    });
  }

  // ---------- Printing the activity ----------
  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest("[data-bc-cert-hear]")) { speak(CERT_SAY); return; }
    var btn = e.target.closest && e.target.closest("[data-bc-print], [data-bc-print-cert]");
    if (!btn) return;
    var cls = btn.hasAttribute("data-bc-print-cert") ? "bc-printing-cert" : "bc-printing";
    document.documentElement.classList.add(cls);
    window.print();
    setTimeout(function () { document.documentElement.classList.remove(cls); }, 500);
  });
  window.addEventListener("afterprint", function () { document.documentElement.classList.remove("bc-printing", "bc-printing-cert"); });

  // Tobbo's Game Workshop: js/blocks-game.js (level 4 pages only) adds game puzzles to the class above.
  if (window.BlocksGame) window.BlocksGame.install({ Game: Game, rules: API, el: el, wait: wait, words: words, speak: speak, unlockAudio: unlockAudio, SOUND: SOUND,
    ART: ART, BLOCK_ICON: BLOCK_ICON, BLOCK_NAME: BLOCK_NAME, BLOCK_HELP: BLOCK_HELP, SRC_NAME: SRC_NAME, sameKind: sameKind, hintChips: hintChips, planWords: planWords,
    save: save, store: function () { return state; } });

  // ---------- Start ----------
  function start() {
    var app = document.querySelector("[data-bc-app]"), game = null;
    if (app) {
      var data = JSON.parse(app.querySelector("[data-bc-data]").textContent);
      game = new Game(app, data);
    }
    drawHome();
    document.querySelectorAll("[data-bc-grownups]").forEach(function (box) {
      grownups(box, function (reload) {
        drawHome();
        if (game) { game.drawDots(); game.load(game.index, true); if (reload) game.splash(0); }
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
