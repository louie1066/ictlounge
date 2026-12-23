/* Tobbo's Game Workshop (/blocks-course-4/): the child makes games that somebody plays. Only level 4 pages load this file,
   before js/blocks-course.js, which calls BlocksGame.install() once (the only link between the two files).
   A game puzzle has "kind": "game". Its cards say "When I tap [button]" ("events": key-up, key-down, key-left, key-right, key-star).
   Go plays the "plays" (lists of taps): after every tap Tobbo must be where the puzzle's own solution puts Tobbo. When all of
   them work it is the child's turn: play the game to the end with the buttons or the arrow keys, and the puzzle is won.
   "own": cards where any blocks are right. "into": the card new blocks go into first.
   tap(), test() and goal() are the rule book: generate.py has the same rules (bc_game_tap, bc_game_test).
   Styles: "Tobbo's Game Workshop" block at the end of css/styles.css. */
(function () {
  "use strict";
  var core = typeof module !== "undefined" && module.exports ? require("./blocks-course.js") : null;      // node: to test the rules

  // ---------- Rules ----------
  // Where the game is now: Tobbo's square and what is still on the snow.
  function begin(p) { return { x: p.pip[0], y: p.pip[1], left: (p.presents || []).slice() }; }

  // One tap runs one card from where Tobbo is now. Returns {steps, reason, now}. A step that is blocked ends the card
  // ("edge" or "bump"), and Tobbo stays on the last square.
  function tap(p, now, program) {
    var r = core.simulate({ cols: p.cols, rows: p.rows, pip: [now.x, now.y], presents: now.left, things: p.things, blocks: [] }, program);
    var end = r.steps[r.steps.length - 1] || now, took = r.steps.filter(function (s) { return s.pick; });
    return {
      steps: r.steps, reason: r.reason === "empty" || r.failAt >= 0 ? r.reason : "",
      now: { x: end.x, y: end.y, left: now.left.filter(function (a) { return !took.some(function (s) { return s.x === a[0] && s.y === a[1]; }); }) }
    };
  }

  function goal(p, now) { return !now.left.length && (!p.tree || now.x === p.tree[0] && now.y === p.tree[1]); }

  // All the test plays, up to the first tap that goes wrong. Returns {ok, reason, src, play, at, want}: want is the right square.
  function test(p, scripts) {
    var right = core.scriptsFromJSON(p.solution, p.events), own = p.own || [], bad = null;
    own.forEach(function (src) { if (!bad && !core.flatten(scripts[src]).length) bad = { ok: false, reason: "empty", src: src, play: -1, at: -1 }; });
    if (bad) return bad;
    for (var i = 0; i < p.plays.length; i++) {
      var a = begin(p), b = begin(p);
      for (var k = 0; k < p.plays[i].length; k++) {
        var src = p.plays[i][k], r = tap(p, a, scripts[src] || []);
        a = r.now; b = tap(p, b, right[src]).now;
        var why = r.reason || (a.x !== b.x || a.y !== b.y || a.left.length !== b.left.length ? "wrong" : "");
        if (why) return { ok: false, reason: why, src: src, play: i, at: k, want: [b.x, b.y] };
      }
    }
    return { ok: true, reason: "" };
  }

  var KEYS = ["key-up", "key-left", "key-right", "key-down", "key-star"];
  var RULES = { begin: begin, tap: tap, goal: goal, test: test };
  if (core) { module.exports = RULES; return; }

  // ---------- The game on the page ----------
  var ARROW = { "key-up": "up", "key-down": "down", "key-left": "left", "key-right": "right" };
  var NAME = { "key-up": "the up button", "key-down": "the down button", "key-left": "the left button", "key-right": "the right button", "key-star": "the star button" };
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

    // Runs fn instead of the game's own function, on game puzzles only. fn gets the old function first.
    function wrap(name, fn) {
      var old = P[name];
      P[name] = function () {
        return this.game ? fn.apply(this, [old.bind(this)].concat([].slice.call(arguments))) : old.apply(this, arguments);
      };
    }

    var load = P.load;
    P.load = function (i, quiet) {
      var g = this, p = g.data.puzzles[i];
      if (!g.pad) g.addPad();
      g.game = p.kind === "game";
      g.tested = ""; g.testsDone = 0; g.testing = false; g.next = "";
      load.call(g, i, quiet);
      g.stage.classList.toggle("bc-stage--game", g.game);
      g.root.classList.toggle("bc-app--game", g.game);
      g.tests.hidden = g.pad.hidden = !g.game;
      if (!g.game) return;
      g.go.hidden = false;
      if (p.into) { g.current = p.into; g.program = g.scripts[p.into]; }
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
      g.stage.insertBefore(g.tests, g.board);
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

    wrap("drawBoard", function (old) {
      old();
      var g = this, p = g.puzzle();
      g.pad.innerHTML = "";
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
      this.now = begin(this.puzzle());
      this.atGoal = false;
      this.board.querySelectorAll(".bc-want").forEach(function (n) { n.remove(); });
    });

    P.isTested = function () { return !!this.tested && this.tested === JSON.stringify(this.scripts); };
    wrap("drawStrip", function (old) {
      old();
      if (!this.isTested()) this.testsDone = 0;               // the code changed: test it again
      this.root.classList.toggle("is-your-turn", !this.lesson && this.isTested());
      this.drawTests(-1);
    });
    P.drawTests = function (current) {
      var g = this;
      g.tests.innerHTML = "";
      g.tests.hidden = !!g.lesson;
      if (g.lesson) return;
      g.puzzle().plays.forEach(function (taps, i) {
        var li = el("li", "bc-test" + (i === current ? " is-current" : "") + (i < g.testsDone ? " is-done" : ""),
          '<span class="visually-hidden">Test ' + (i + 1) + ": tap " + taps.map(function (s) { return NAME[s].replace(/^the | button$/g, ""); }).join(", ") + (i < g.testsDone ? ". It works." : ".") + '</span>' +
          '<span aria-hidden="true">Test ' + (i + 1) + '</span><span class="bc-test-taps" aria-hidden="true">' + taps.map(function (s) { return K.ART[s]; }).join("") + '</span>' +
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
      var g = this, id = g.runId, r = tap(g.puzzle(), g.now, g.scripts[src] || []), key = g.srcEl[src], chain = Promise.resolve();
      g.now = r.now;
      key.classList.add("is-down");
      r.steps.forEach(function (step) {
        chain = chain.then(function () {
          if (id !== g.runId) return;
          g.light({ path: src + "." + step.path });
          var told = null;
          if (say) { g.lessonTell(K.BLOCK_NAME[step.op] + "."); told = g.read(K.BLOCK_NAME[step.op] + "."); }
          if (core.ACTION[step.op]) return g.act(step.op);
          if (step.fail) {                                   // blocked: a little bump, then back to the square
            g.pip.style.setProperty("--x", step.x + (step.tx - step.x) * 0.3);
            g.pip.style.setProperty("--y", step.y + (step.ty - step.y) * 0.3);
            return g.pause(200).then(function () { if (id === g.runId) { g.pip.style.setProperty("--x", step.x); g.pip.style.setProperty("--y", step.y); } });
          }
          g.pip.style.setProperty("--x", step.x); g.pip.style.setProperty("--y", step.y); SOUND.step();
          if (step.pick) {
            g.cells[step.x + "," + step.y].querySelector(".bc-thing--gift").classList.add("is-taken");
            setTimeout(SOUND.pick, 150);
          }
          return told || g.pause(ms);
        });
      });
      return chain.then(function () {
        key.classList.remove("is-down");
        if (id === g.runId) g.light(null);
        return r;
      });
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
      var id = g.runId;
      g.tapKey(src, 240).then(function (r) {
        if (id !== g.runId) return;
        g.running = false;
        if (goal(p, g.now)) { g.next = ""; g.reached(p); return; }
        if (r.reason) SOUND.oops();
        var next = g.next;
        g.next = "";
        if (next) g.fire(next);
      });
    });

    P.reached = function (p) {
      var g = this, id = g.runId;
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
        then(function () { g.placePip(p.pip, true); g.drawTests(i); g.tell("Test " + (i + 1) + ". Watch the buttons."); return g.pause(1300); });
        taps.some(function (src, k) {
          then(function () { SOUND.tap(); return g.tapKey(src, 380); });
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
    P.testFailed = function (p, result) {
      var g = this, id = g.runId, card = g.strip.querySelector('[data-src="' + result.src + '"]');
      var cell = g.cells[result.want.join(",")], msg = "Oops! I tapped " + NAME[result.src] + ", " + WHY[result.reason] + ". Look for the green ring. Tobbo should be there.";
      var ring = el("span", "bc-look is-yes bc-want");
      ring.setAttribute("aria-hidden", "true");
      cell.appendChild(ring);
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
    function nextStep(have, want) {
      var k = 0;
      while (k < have.length && k < want.length && K.sameKind(have[k], want[k])) {
        if (want[k].body) {
          var inside = nextStep(have[k].body, want[k].body);
          if (inside.msg) return { msg: "Look inside the Repeat block. " + inside.msg, op: inside.op };
          if (have[k].n !== want[k].n) return { msg: "Change the Repeat number to " + want[k].n + "." };
        }
        k++;
      }
      if (k < have.length) return { msg: k < want.length ? "Block " + (k + 1) + " is not right. Tap it to take it away." : "There are too many blocks. Tap block " + (k + 1) + " to take it away." };
      if (k < want.length) return { msg: (k ? "Next, use the " : "Start with the ") + K.BLOCK_NAME[want[k].op] + " block.", op: want[k].op };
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
        g.current = result.src; g.program = g.scripts[result.src]; g.target = null; g.drawStrip();
        var msg = "Look at the card for " + NAME[result.src] + ". " + (step.msg || "");
        line("bc-hint-text", msg);
        g.tell(msg);
        var btn = step.op && g.palette.querySelector(".bc-block--" + step.op);
        if (btn) { btn.classList.add("bc-hint-pulse"); setTimeout(function () { btn.classList.remove("bc-hint-pulse"); }, 3500); }
      } else {
        line("bc-hint-text", "Here is the plan:");
        var plan = p.events.map(function (src) {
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
      var b = el("button", "bc-guide-row", '<span class="bc-guide-key" aria-hidden="true">' + K.ART[g.puzzle().events[0]] + '</span><span><strong>When I tap:</strong> ' + help + '</span>');
      b.type = "button";
      b.addEventListener("click", function () { K.speak("When I tap. " + help); });
      li.appendChild(b);
      list.insertBefore(li, list.firstChild);
      g.root.style.minHeight = g.overlay.firstChild.offsetHeight + 72 + "px";
    });

    // ---------- "Watch Tobbo" lessons about buttons ----------
    wrap("startLesson", function (old, i) {
      old(i);
      this.root.classList.add("bc-app--lesson-small");       // the snow, the buttons and the cards are on screen together
    });
    // "tap" in a lesson step is one button, or a list of taps. Tobbo names the blocks of one tap, and counts the taps of a list.
    wrap("tapCard", function (old, src) {
      var g = this, id = g.runId, many = Array.isArray(src), chain = Promise.resolve();
      if (g.childTaps) {
        if (tap(g.puzzle(), g.now, g.scripts[src]).reason) g.placePip(g.puzzle().pip, true);      // no room left: from the start again
        return g.tapKey(src, 400, true);
      }
      [].concat(src).forEach(function (s, k) {
        chain = chain.then(function () {
          if (id !== g.runId) return;
          var msg = many ? "Tap " + (k + 1) + "." : "Tap " + NAME[s] + "!";
          SOUND.tap();
          g.srcEl[s].classList.add("is-down");
          g.lessonTell(msg);
          return g.read(msg).then(function () { if (id === g.runId) return g.tapKey(s, 500, !many); });
        });
      });
      return chain;
    });
  }

  window.BlocksGame = { install: install, rules: RULES };
})();
