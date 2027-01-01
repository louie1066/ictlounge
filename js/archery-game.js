/* Archery Quiz, the game screen. js/snakes-game.js has the window, names, join codes, questions and connection. This file gives it the
   parts that are different (window.BoardKind), in the same way as js/penalty-game.js. The rules and the settings are in js/archery-engine.js.
   1. The scoreboard   2. Whose turn it is   3. Aiming and shooting   4. Showing the shot   5. The end card   6. One picture   7. Sounds */
(function () {
  "use strict";
  const BQ = window.BQ, E = window.ArcheryEngine, S = E.SETTINGS, esc = BQ.esc;
  const EARNED = 1100, GUST = 1500, LOOSE = 0.45, AFTER = 2600, SLOW = 1.7;   // EARNED: milliseconds for "Correct!". GUST: how long the wind is shown before the player can aim. LOOSE: seconds to draw the bow before the arrow goes. AFTER: how long the result stays. SLOW: the flight is shown this much slower than it is, so it can be followed
  const WHY = { weak: "Too little power. The arrow dropped short.", low: "Too low.", strong: "Too much power. The arrow went over.", high: "Too high.", wide: "Wide of the target.", wind: "The wind blew it wide.", late: "Time ran out. The arrow slipped." };
  const WILD = { weak: "The arrow dropped short.", wide: "The arrow flew wide.", high: "The arrow flew over the target." };
  const points = (n) => BQ.plural(n, "point");

  function play(X) {
    const $ = (s) => X.stage.querySelector(s), art = window.ArcheryArt(E);
    let live = null, shot = null, nextTimer = 0, looping = false, drag = null;   // live: a shot that is being aimed. shot: an arrow that is being shown
    const asking = () => !!X.box.querySelector(".bq-ask");   // "End the game?" is open

    /* ---------- 1. The scoreboard ---------- */
    // turn: the player whose arrow is on screen. Left out, it is the player whose turn it is now. hide: leave out the newest score until the arrow has landed.
    function hud(turn, hide) {
      const G = X.view.game, end = G.phase === "end" && turn === undefined, at = turn === undefined ? G.turn : turn, p = G.players[at], h = $(".ar-hud"); if (!h) return;
      h.dataset.n = G.players.length; h.style.setProperty("--n", G.players.length); h.style.setProperty("--each", G.each);
      h.innerHTML = '<p class="pk-count">Question <b>' + Math.min(G.each, p.marks.length + (turn === undefined && !end ? 1 : 0)) + " of " + G.each + "</b></p>" + '<ul class="ar-side">' + G.players.map((x, i) => {
        const now = i === at && !end, marks = hide && i === at ? x.marks.slice(0, -1) : x.marks, total = marks.reduce((t, m) => t + Math.max(0, m), 0);
        return '<li class="pk-side' + (now ? " is-turn" : "") + '" style="' + X.ring(x) + '"' + (now ? ' aria-current="true"' : "") + "><b>" + esc(x.name) + "<small>" + (now ? (G.players.length < 2 ? "Playing" : X.view.me === i ? "Your turn" : "Playing now") : "") + '</small></b><span class="pk-goals">' + total + '<span class="visually-hidden"> points</span></span>' +
          '<ol class="ar-marks" aria-label="Shots">' + Array.from({ length: G.each }, (_, k) => { const m = marks[k]; return '<li class="' + (m === undefined ? (now && turn === undefined && k === marks.length ? "is-now" : "") : m < 0 ? "is-none" : "is-" + m) + '">' + (m === undefined ? "" : m < 0 ? '<span aria-hidden="true">&#8211;</span><span class="visually-hidden">Wrong answer</span>' : m) + "</li>"; }).join("") + "</ol></li>";
      }).join("") + "</ul>";
    }

    function table() {   // draws the whole screen from the state, with no animation
      live = shot = drag = null; clearTimeout(nextTimer);
      X.screen("play", '<div class="ar-hud"></div><div class="pk-scene ar-scene"><canvas class="pk-pitch" data-pitch tabindex="0" role="application" aria-label="The target. Move the crosshair with the mouse, your finger or the arrow keys. Press Space to lock your aim, then again to shoot."></canvas><div class="ar-wind" data-wind hidden></div><div data-ready></div><div data-result></div><div data-over></div></div>' +
        '<div class="ar-foot"><p class="pk-note" data-note></p><button type="button" class="bq-btn bq-btn--go ar-act" data-act hidden>Lock aim</button></div>');
      X.shown = { seq: X.view.seq, pos: [] };
      const c = $("[data-pitch]"), act = $("[data-act]");
      c.addEventListener("pointerdown", grab); c.addEventListener("pointermove", move); ["pointerup", "pointercancel"].forEach((n) => c.addEventListener(n, () => { drag = null; }));
      act.addEventListener("pointerdown", (e) => { if (!e.button) { e.preventDefault(); BQ.sound.wake(); press(); } });   // at once, because the power is a matter of timing
      act.addEventListener("click", (e) => { BQ.sound.wake(); if (!e.detail && !e.pointerType) press(); });   // the keyboard, or a screen reader
      if (!X.box.dataset.keys) { X.box.dataset.keys = "1"; X.box.addEventListener("keydown", key); }
      if (window.ResizeObserver) new ResizeObserver(() => draw()).observe(c); hud(); draw();
    }

    /* ---------- 2. Whose turn it is ---------- */
    // js/snakes-game.js calls this whenever nothing is moving, so it starts whatever comes next.
    function panel() {
      const G = X.view.game, p = G.players[G.turn], seq = X.view.seq; if (!$(".ar-hud")) return;
      hud(); $("[data-ready]").innerHTML = ""; clearTimeout(nextTimer);
      if (G.phase === "shot") { if (!live || live.seq !== seq) begin(); return; }
      if (G.phase !== "roll") return;
      wind(null);
      if (G.players.length < 2) {   // on your own: the next question comes by itself
        const go = () => { if (!X.box || !X.view || X.view.seq !== seq || !$(".ar-hud")) return; if (asking()) { nextTimer = setTimeout(go, 500); return; } X.driver.roll(); };
        nextTimer = setTimeout(go, 700); return;
      }
      const me = X.mine(), here = X.view.me === "all";
      $("[data-ready]").innerHTML = '<div class="ar-turn" style="' + X.ring(p) + '"><section><h2>' + esc(p.name) + "'s turn</h2><p>" + (here ? "Pass to <b>" + esc(p.name) + "</b>" : me ? "This is you. Get ready!" : "Waiting for <b>" + esc(p.name) + "</b>") + "</p>" + (me ? '<button type="button" class="bq-btn bq-btn--go" data-question>Show my question</button>' : "") + "</section></div>";
      X.note(me ? p.name + "'s turn." : "Waiting for " + p.name + ".");
      const b = $("[data-question]"); if (!b) return;
      b.addEventListener("click", () => { b.disabled = true; if (!X.driver.roll()) b.disabled = false; });
      if (!asking()) b.focus({ preventScroll: true });
    }
    // After a right answer: "Correct!" for a moment, then the shot. work() in js/snakes-game.js calls panel() next, which starts it.
    async function earned(after) {
      after.innerHTML = '<p class="sl-verdict is-right">Correct! Take your shot.</p>'; after.scrollIntoView({ block: "nearest" });
      await X.wait(EARNED); if (X.box) X.clearOver();
    }
    function wind(n, big) {   // the wind card: an arrow that points the way the wind blows, and its strength
      const el = $("[data-wind]"); if (!el) return; el.hidden = n === null; if (n === null) return;
      el.classList.toggle("is-big", !!big); el.dataset.value = n;
      el.innerHTML = "<span>Wind</span>" + '<svg viewBox="0 0 48 24" aria-hidden="true"' + (n < 0 ? ' style="transform:scaleX(-1)"' : "") + '><path d="M3 9h24V2l18 10-18 10v-7H3z"/></svg><b>' + Math.abs(n) + '</b><small>to the ' + (n < 0 ? "left" : "right") + "</small>";
    }

    /* ---------- 3. Aiming and shooting ---------- */
    function begin() {
      const G = X.view.game, s = G.shot, p = G.players[G.turn], mine = X.mine(), now = performance.now(), gust = GUST;
      const left = X.driver.online ? Math.min(S.timeLimit * 1000, s.until - X.view.now - (now - X.view.got) - gust) : S.timeLimit * 1000;   // less after a reload in the middle of a shot
      live = { seq: X.view.seq, mine: mine, wind: s.wind, aim: { x: -0.7, y: -0.55 }, want: { x: -0.7, y: -0.55 }, base: { x: -0.7, y: -0.55 }, sway: Math.random() * 99, t: 0, began: now, opens: now + gust, ends: now + gust + Math.max(2000, left), locked: 0, drawn: null, sent: 0, last: now, open: false };
      shot = null; $("[data-result]").innerHTML = ""; wind(s.wind, true); BQ.sound.play("gust");
      const act = $("[data-act]"); act.hidden = !mine; act.disabled = true; act.textContent = "Lock aim";
      X.note(mine ? "Look at the wind first." : "Waiting for " + p.name + " to shoot.");
      if (mine && !asking()) $("[data-pitch]").focus({ preventScroll: true });
      loop(); const id = setInterval(() => { if (!live || !X.box) return clearInterval(id); clock(); }, 100);   // keeps the time limit going when the picture is not being drawn
    }
    function clock() {
      if (!live || !X.box) return;
      const now = performance.now(), gone = now - live.last; live.last = now;
      if (!X.driver.online && asking()) { live.opens += gone; live.ends += gone; if (live.locked) live.locked += gone; }   // one screen: the game waits while "End the game?" is open
      if (!live.open && now >= live.opens) {
        live.open = true; wind(live.wind); if (live.mine) { $("[data-pitch]").classList.add("is-live"); $("[data-act]").disabled = false; X.note("Your arm sways. Steer the crosshair, allow for the wind, and lock your aim at the right moment."); }
      }
      if (live.open && live.mine && !live.locked && live.drawn === null && !asking()) {   // the crosshair follows the player a little late, and never stops drifting
        live.t += gone / 1000; const k = 1 - Math.exp(-gone / 1000 / S.sway.lag), off = E.swayAt(live.t, live.sway), b = live.base, w = live.want;
        b.x += (w.x - b.x) * k; b.y += (w.y - b.y) * k; live.aim = reach(b.x + off.x, b.y + off.y);
      }
      if (live.mine && now >= live.ends && live.drawn === null) live.drawn = -1;   // too late
      if (live.mine && live.drawn !== null && now - live.sent > 1500) { live.sent = now; if (live.drawn < 0) X.driver.shoot(null, null); else X.driver.shoot(live.aim, live.drawn); }   // sent again if the connection has dropped
      if (!live) return;
      if (!live.mine && now > live.ends + 10000 && now - live.sent > 3000) { live.sent = now; X.driver.late(); }   // the player has gone: the server takes the shot
    }
    const ready = () => live && live.mine && live.open && live.drawn === null && !asking();
    function press() {   // once to lock the aim and start the power meter, and once more to shoot
      if (!ready()) return;
      if (!live.locked) { live.locked = performance.now(); drag = null; BQ.sound.play("pull"); $("[data-act]").textContent = "Shoot!"; X.note("Aim locked. Shoot when the power is on green."); return; }
      live.drawn = (performance.now() - live.locked) / 1000; $("[data-act]").disabled = true; clock();
    }
    const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), reach = (x, y) => ({ x: clamp(x, E.REACH.left, E.REACH.right), y: clamp(y, E.REACH.low, E.REACH.high) }), put = (x, y) => { live.want = reach(x, y); };   // want: where the player is steering to
    const place = (e) => { const r = $("[data-pitch]").getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
    // The crosshair follows the mouse, and a click is a press. A finger drags it from wherever it is, so the finger never covers the target.
    function grab(e) {
      if (e.button) return; BQ.sound.wake(); if (!ready()) return; e.preventDefault(); $("[data-pitch]").focus({ preventScroll: true });
      if (e.pointerType === "mouse" || live.locked) { if (!live.locked) { const q = art.point(...place(e)); put(q.x, q.y); } press(); return; }
      drag = { id: e.pointerId, at: place(e), from: live.want }; try { $("[data-pitch]").setPointerCapture(e.pointerId); } catch (x) { /* the finger has gone already */ }
    }
    function move(e) {
      if (!ready() || live.locked) return;
      if (e.pointerType === "mouse") { const q = art.point(...place(e)); put(q.x, q.y); }
      else if (drag && drag.id === e.pointerId) { const q = place(e); put(drag.from.x + art.metres(q[0] - drag.at[0]), drag.from.y - art.metres(q[1] - drag.at[1])); }
    }
    const STEPS = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] };
    function key(e) {
      if (!ready() || e.target.closest(".bq-top, [data-act]")) return;
      const d = STEPS[e.key]; if (d && !live.locked) { e.preventDefault(); const k = e.shiftKey ? 0.1 : 0.025; put(live.want.x + d[0] * k, live.want.y + d[1] * k); }
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); if (!e.repeat) { BQ.sound.wake(); press(); } }
    }

    /* ---------- 4. Showing the shot ---------- */
    // s: a shot from js/archery-engine.js. Shows the archer letting go, the flight and the landing. Gives false if the screen has changed meanwhile.
    async function fly(s, who) {
      const was = live; live = null; $("[data-act]").hidden = true; $("[data-pitch]").classList.remove("is-live"); $("[data-ready]").innerHTML = "";
      const own = was && was.mine && was.drawn !== null && was.drawn >= 0;   // this player has just drawn the bow, so the arrow goes at once
      const me = shot = { s: s, who: who, at: performance.now() - (own ? LOOSE * 1000 : 0), colour: X.ring(X.view.game.players[who]).split(":")[1] }, next = async (ms) => { await X.wait(ms); return X.box && shot === me; };
      loop(); if (!own) { BQ.sound.play("pull"); if (!await next(LOOSE * 1000)) return false; }
      BQ.sound.play("twang"); if (!await next(s.seconds * SLOW * s.stop * 1000)) return false;
      if (s.points) BQ.sound.play("thud"); else if (s.stop < 2.2) BQ.sound.play("turf");
      return true;
    }
    function banner(cls, big, small) { $("[data-result]").innerHTML = '<div class="pk-banner ar-banner ' + cls + '"><b>' + big + "</b>" + esc(small) + "</div>"; }
    async function rolled(ev) {
      const G = X.view.game, p = G.players[ev.who];
      if (ev.kind !== "shot") {   // the next question
        $("[data-ready]").innerHTML = $("[data-result]").innerHTML = ""; shot = null; wind(null); hud(); draw(); X.question(); X.note(X.mine() ? "" : "Waiting for " + p.name + " to answer."); return;
      }
      wind(ev.wind); hud(ev.who, true); X.note(ev.late ? "Time is up!" : p.name + " shoots...");
      if (!document.hidden && !await fly(ev, ev.who)) return;
      live = null; $("[data-act]").hidden = true; hud(ev.who);
      const big = ev.points === 40 ? "BULLSEYE! +40" : ev.points ? "+" + ev.points : "MISSED! 0", small = ev.points ? (ev.points === 40 ? "" : S.rings[ev.ring].name + ". ") : WHY[ev.why] + " ";
      banner(ev.points ? "is-goal" : "is-missed", big, small + p.name + "'s total: " + ev.total); X.note(p.name + ": " + points(ev.points) + ". Total: " + ev.total + ".");
      BQ.sound.play(ev.points >= 20 ? "cheer" : ev.points ? "right" : "groan"); if (ev.points === 40) BQ.confetti(X.box, 40);
      await X.wait(AFTER); if (!X.box) return;
      $("[data-result]").innerHTML = ""; shot = null; wind(null); draw();
      if (G.phase === "end") card(false);
    }
    // After a wrong answer: the player has no control. The arrow in ev.wild always misses, and it is the same on every screen.
    // js/snakes-game.js calls this when the answer card closes.
    async function fluffed(ev) {
      const p = X.view.game.players[ev.who]; if (document.hidden || !$("[data-pitch]") || !p) return;
      hud(ev.who); X.note(p.name + ": wrong answer, so the arrow misses."); if (!await fly(ev.wild, ev.who)) return;
      banner("is-missed", "MISSED! 0", "Wrong answer. " + WILD[ev.wild.why] + " " + p.name + "'s total: " + p.points); BQ.sound.play("groan"); X.note(p.name + ": 0 points. Total: " + p.points + ".");
      await X.wait(AFTER); if (!X.box) return;
      $("[data-result]").innerHTML = ""; shot = null; draw();
    }

    /* ---------- 5. The end card ---------- */
    const shotName = (n) => (n ? n + (n === 40 ? " (bullseye)" : "") : "None");
    function card(quiet) {   // quiet: it was on the screen before, so no sound and no confetti
      const G = X.view.game, P = G.players, one = P.length < 2, list = E.ranked(P), first = list.filter((r) => r.place === 1).map((r) => P[r.i]), w = P[G.winner]; X.clearOver(); hud(); X.note(""); $("[data-ready]").innerHTML = ""; wind(null);
      const title = one ? "You scored " + points(P[0].points) + "!" : w ? w.name + " wins!" : "It is a tie!", share = first.map((p) => p.name), who = (share.length > 1 ? share.slice(0, -1).join(", ") + " and " : "") + share[share.length - 1];
      const body = one ? '<dl class="sl-facts"><div><dt>Total points</dt><dd>' + P[0].points + "</dd></div><div><dt>Correct answers</dt><dd>" + P[0].right + " of " + G.each + "</dd></div><div><dt>Best shot</dt><dd>" + shotName(P[0].best) + "</dd></div></dl>"
        : "<p>" + esc(w ? "Winner with " + points(w.points) + "." : who + " share first place with " + points(first[0].points) + ".") + '</p><table><caption class="visually-hidden">Final leaderboard</caption><thead><tr><th scope="col">Place</th><th scope="col">Player</th><th scope="col">Points</th><th scope="col">Correct</th><th scope="col">Best shot</th></tr></thead><tbody>' +
          list.map((r) => { const p = P[r.i]; return '<tr class="' + (r.place === 1 ? "is-first" : "") + '"><td>' + BQ.place(r.place) + '</td><th scope="row"><span><i class="ar-dot" style="' + X.ring(p) + '"></i>' + esc(p.name) + "</span></th><td>" + p.points + "</td><td>" + p.right + " of " + G.each + "</td><td>" + shotName(p.best).replace(" (bullseye)", "") + "</td></tr>"; }).join("") + "</tbody></table>";
      $("[data-over]").innerHTML = '<div class="sl-over"><section class="sl-card sl-end ar-end" aria-labelledby="sl-end"><h2 id="sl-end" tabindex="-1">' + esc(title) + "</h2>" + body + '<p class="sl-small" data-again-note role="status"></p><div class="sl-buttons" data-buttons></div></section></div>';
      X.again(); $("#sl-end").focus();
      if (!quiet && (one ? P[0].points : w)) { BQ.sound.play("win"); BQ.confetti(X.box, 90); }   // not for a tie or for no points
    }

    /* ---------- 6. One picture ---------- */
    function draw() {
      if (!X.box || !X.view || !X.view.game || !art.size($("[data-pitch]"))) return;
      const now = performance.now(), sec = now / 1000, G = X.view.game, s = shot && shot.s, t = shot ? (now - shot.at) / 1000 - LOOSE : 0, colour = shot ? shot.colour : X.ring(G.players[Math.min(G.turn, G.players.length - 1)]).split(":")[1];
      const air = s ? s.seconds * SLOW : 1, u = s ? clamp(t / air, 0, s.stop) : 0, landed = s ? t - air * s.stop : -1, breeze = s ? s.wind : live ? live.wind : 2;
      const near = s && s.points && !BQ.calm ? clamp((t - air * 0.45) / 0.6, 0, 1) : 0; art.camera(1 + (art.close() - 1) * near * near * (3 - 2 * near));   // closer to the target for an arrow that hits
      art.background(); art.flag(breeze, BQ.calm ? 0 : sec);
      const arrow = () => {
        // The bow is not in the same place on every screen, so the path starts at the bow that is drawn and joins the real path by the time it lands.
        const shift = art.hand() - E.START.x, path = (v) => { const p = E.flightAt(s, v); p.x += shift * Math.max(0, 1 - v / Math.min(1, s.stop)); return p; };
        const tip = path(u), b = path(Math.max(0, u - 0.03)), a = path(Math.max(0.03, u)), shake = landed > 0 && !BQ.calm ? Math.exp(-landed * 7) * Math.sin(landed * 55) * 0.05 : 0;
        // A flying arrow points along its path. Once it has landed, it is turned a little so that its whole length can be seen.
        const len = 0.72, dz = Math.max(0.001, a.z - b.z), lean = landed > 0 ? 0.16 : 0, tail = { x: tip.x - (a.x - b.x) / dz * len + lean * (tip.x < 0 ? -1 : 1) * 0.8, y: tip.y - (a.y - b.y) / dz * len + lean + shake, z: tip.z - len };
        if (t > 0 && (landed < 0 || s.stop < 2.19)) { art.arrow(tip, tail, shot.colour, landed < 0 && !BQ.calm ? [0.15, 0.12, 0.09, 0.06, 0.03].map((d) => path(Math.max(0, u - d))) : null); if (landed >= 0) art.mark(tip, landed); }
      };
      const behind = s && u > 1; if (behind) arrow(); art.target(landed >= 0 && s.points ? s.ring : -1); if (s && !behind) arrow();
      const turn = s ? s.aim : live ? live.aim : { x: 0, y: 0 }, pull = s ? (t < 0 ? 1 + t / LOOSE : 0) : live && live.locked ? 0.35 + 0.65 * E.powerAt((now - live.locked) / 1000) / 100 : 0;
      if (near < 1) art.archer({ aim: turn, draw: pull, raise: s ? 1 : live ? clamp((now - live.began) / 600, 0, 1) : 0, armed: s ? t < 0 : !!live, loose: s && t >= 0 ? t : -1, colour: colour, look: shot ? shot.who : G.turn, t: BQ.calm ? 0 : sec, fade: near });
      art.camera(1);
      if (live && live.open && live.mine) { art.cross(live.aim, !!live.locked); art.meter(live.locked ? E.powerAt(live.drawn > 0 ? live.drawn : (now - live.locked) / 1000) : 0, !!live.locked, S.power.ideal, S.power.good); }
      if (live && live.open) art.time((live.ends - now) / (S.timeLimit * 1000));
    }
    function loop() {   // draws again and again while something is moving
      if (looping) return; looping = true;
      const step = () => { if (!X.box || !X.view || !$("[data-pitch]") || (!live && !shot)) { looping = false; return; } clock(); if (X.box && X.view) draw(); requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }

    return { table: table, panel: panel, rolled: rolled, card: card, earned: earned, fluffed: fluffed };
  }

  /* ---------- 7. Sounds ---------- */
  // The cheer and the groan come from js/penalty-sound.js. These are the sounds of the bow.
  const note = BQ.sound.note, noise = BQ.sound.noise;
  BQ.sound.add({
    gust: () => { noise(0, 1.3, 0.12, 350, 900); },
    pull: () => { [0, 0.1, 0.19, 0.27, 0.34].forEach((t, i) => noise(t, 0.05, 0.12, 500 + i * 90, 380)); },
    twang: () => { note(50, 0, 0.28, "triangle", 0.4, 38); note(69, 0, 0.12, "sawtooth", 0.06, 57); noise(0.03, 0.4, 0.2, 3200, 700); },
    thud: () => { note(43, 0, 0.16, "sine", 0.6, 30); noise(0, 0.07, 0.5, 1400, 300); note(57, 0.02, 0.3, "triangle", 0.07, 55); },
    turf: () => { note(38, 0, 0.14, "sine", 0.4, 28); noise(0, 0.1, 0.3, 500, 150); }
  }, {});

  window.BoardKind = { id: "archery", name: "Archery Quiz", logo: "Archery <b>Quiz</b>", seat: "computelounge-archery", players: 4, plain: true, full: "All the players have already joined.", join: "/archery", engine: E, quiet: true, first: "Your first question is coming.", home: "./#classroom-and-revision-tools", play: play };
})();
