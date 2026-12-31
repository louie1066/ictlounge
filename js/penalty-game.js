/* Penalty Shootout, the game screen. js/snakes-game.js has the window, names, join codes, questions and connection. This file gives it
   the parts that are different (window.BoardKind). The rules and the difficulty settings are in js/penalty-engine.js.
   1. The scores   2. Whose turn it is   3. Taking a shot   4. Showing the result   5. The end card   6. How people move
   7. One picture of the scene. The drawing itself is in js/penalty-art.js */
(function () {
  "use strict";
  const BQ = window.BQ, E = window.PenaltyEngine, S = E.SETTINGS, esc = BQ.esc;
  const RUN = 0.6, DIVE = 0.42, AFTER = 2.1, EARNED = 1100;   // seconds: the run-up, the dive, how long the result stays. EARNED: milliseconds for "Correct!"
  const MARKS = { goal: ["Goal", "M5 13l5 5 9-12"], saved: ["Saved", "M7 21V11M11 21V5M15 21V5M19 21V9M7 21h12"], missed: ["Missed", "M6 6l12 12M18 6L6 18"], none: ["Wrong answer, no shot", "M7 12h10"] };
  const mark = (m) => '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + MARKS[m][1] + '"/></svg>';
  const FLUFFS = ["Slipped over!", "Missed the ball!", "Kicked the ground!"];
  const WORDS = {
    goal: ["GOAL!", { "": "What a shot!", gloves: "Off his gloves and in!" }], saved: ["SAVED!", { straight: "Straight at the keeper.", dive: "The keeper got to it.", slow: "Too slow. The keeper had plenty of time." }],
    missed: ["MISSED!", { wide: "Wide of the post.", over: "Over the bar.", power: "Too much power. It went over the bar.", post: "The ball hit the post.", bar: "The ball hit the crossbar." }]
  };

  function play(X) {
    const $ = (s) => X.stage.querySelector(s);
    let live = null, kick = null, nextTimer = 0, looping = false;   // live: a shot that is being aimed. kick: a shot that is being shown

    /* ---------- 1. The scores ---------- */
    function hud(turn) {
      const G = X.view.game, end = G.phase === "end", at = turn === undefined ? G.turn : turn, p = G.players[at], number = Math.min(G.each, p.marks.length + (turn === undefined && !end ? 1 : 0));
      const side = (x, i) => { const now = i === at && !end; return '<section class="pk-side' + (now ? " is-turn" : "") + '" style="' + X.ring(x) + '" aria-label="' + esc(x.name) + '">' + "<b>" + esc(x.name) + "<small>" + (now ? (G.players.length < 2 ? "Playing" : X.view.me === i ? "Your turn" : "Playing now") : "") + '</small></b><span class="pk-goals"><span class="visually-hidden">Goals: </span>' + x.goals + "</span>" + row(x, G.each, now && turn === undefined ? x.marks.length : -1) + "</section>"; };
      const count = '<p class="pk-count">Question <b>' + number + " of " + G.each + "</b></p>", h = $(".pk-hud");
      h.dataset.n = G.players.length; h.style.setProperty("--n", G.players.length); h.style.setProperty("--each", G.each);
      h.innerHTML = side(G.players[0], 0) + count + (G.players[1] ? side(G.players[1], 1) : "");
    }
    const row = (p, each, now) => '<ol class="pk-marks" aria-label="Results">' + Array.from({ length: each }, (_, i) => { const m = p.marks[i]; return '<li class="' + (m ? "is-" + m : i === now ? "is-now" : "") + '"' + (m ? ' title="' + MARKS[m][0] + '">' + mark(m) + '<span class="visually-hidden">' + MARKS[m][0] + "</span>" : ">") + "</li>"; }).join("") + "</ol>";

    function table() {   // draws the whole screen from the state, with no animation
      live = kick = null; clearTimeout(nextTimer);
      X.screen("play", '<div class="pk-hud"></div><div class="pk-scene"><canvas class="pk-pitch" data-pitch tabindex="0" role="button" aria-label="The goal. Wait for the whistle. Then click, tap or press Space twice: first to lock your aim, then to lock your power."></canvas><div data-ready></div><div data-result></div><div data-over></div></div><p class="pk-note" data-note></p>');
      X.shown = { seq: X.view.seq, pos: [] };
      const c = $("[data-pitch]");
      c.addEventListener("pointerdown", (e) => { if (e.button) return; if (live) e.preventDefault(); c.focus({ preventScroll: true }); press(); });
      c.addEventListener("click", (e) => { BQ.sound.wake(); if (!e.detail && !e.pointerType) press(); });   // a screen reader's click has no pointer
      if (!X.box.dataset.keys) { X.box.dataset.keys = "1"; X.box.addEventListener("keydown", key); }
      if (window.ResizeObserver) new ResizeObserver(() => draw()).observe(c); draw(); hud();
      if (document.fonts) document.fonts.ready.then(() => { art.reset(); if (X.box) draw(); });
    }
    function key(e) {
      if (e.key !== " " && e.key !== "Enter" || !live || !live.mine || X.box.querySelector(".bq-ask") || e.target.closest(".bq-top")) return;
      e.preventDefault(); if (!e.repeat) { BQ.sound.wake(); press(); }
    }

    /* ---------- 2. Whose turn it is ---------- */
    // js/snakes-game.js calls this whenever nothing is moving, so it starts whatever comes next.
    function panel() {
      const G = X.view.game, p = G.players[G.turn], seq = X.view.seq; if (!$(".pk-hud")) return;
      hud(); $("[data-ready]").innerHTML = ""; clearTimeout(nextTimer);
      if (G.phase === "shot") { if (!live || live.seq !== seq) begin(); return; }
      if (G.phase !== "roll") return;
      if (G.players.length < 2) {   // on your own: the next question comes by itself
        const go = () => { if (!X.box || !X.view || X.view.seq !== seq || !$(".pk-hud")) return; if (X.box.querySelector(".bq-ask")) { nextTimer = setTimeout(go, 500); return; } X.driver.roll(); };
        nextTimer = setTimeout(go, 700); return;
      }
      const me = X.mine();
      $("[data-ready]").innerHTML = '<div class="pk-next">' + (me ? '<button type="button" class="bq-btn bq-btn--go" data-question>' + esc(X.view.me === "all" ? p.name + ": show my question" : "Show my question") + "</button>" : "<p>Waiting for " + esc(p.name) + "...</p>") + "</div>";
      const b = $("[data-question]"); if (!b) return;
      b.addEventListener("click", () => { b.disabled = true; if (!X.driver.roll()) b.disabled = false; });
      if (!X.box.querySelector(".bq-ask")) b.focus({ preventScroll: true });
    }
    // After a right answer: "Correct!" for a moment, then the shot. work() in js/snakes-game.js calls panel() next, which starts it.
    async function earned(after) {
      after.innerHTML = '<p class="sl-verdict is-right">Correct! Take your penalty.</p>'; after.scrollIntoView({ block: "nearest" });
      await X.wait(EARNED); if (X.box) X.clearOver();
    }

    /* ---------- 3. Taking a shot ---------- */
    function begin() {
      const G = X.view.game, s = G.shot, p = G.players[G.turn], mine = X.mine();
      live = { seq: X.view.seq, start: s.start, whistleAt: performance.now() + s.wait, blown: false, aimed: null, powered: null, mine: mine, sent: 0, last: performance.now() };
      kick = null; $("[data-result]").innerHTML = ""; $("[data-pitch]").classList.add("is-live");
      X.note(mine ? (X.view.me === "all" && G.players.length > 1 ? p.name + ": wait" : "Wait") + " for the whistle..." : p.name + " is taking a penalty.");
      if (mine && !X.box.querySelector(".bq-ask")) $("[data-pitch]").focus({ preventScroll: true });
      loop(); const id = setInterval(() => { if (!live || !X.box) return clearInterval(id); clock(); }, 100);   // keeps the time limit going when the picture is not being drawn
    }
    const since = () => (performance.now() - live.whistleAt) / 1000;   // seconds from the whistle
    function clock() {
      if (!live || !X.box) return;
      const now = performance.now(); if (!X.driver.online && X.box.querySelector(".bq-ask")) live.whistleAt += now - live.last;   // one screen: the game waits while "End the game?" is open
      live.last = now; const t = since(); if (t < 0) return;
      if (!live.blown) { live.blown = true; BQ.sound.play("whistle"); BQ.sound.play("murmur", S.timeLimit + 1); if (live.mine) X.note("Click, tap or press Space to lock your aim."); }
      if (live.mine && t >= S.timeLimit && live.powered === null) { if (live.aimed === null) live.aimed = S.timeLimit; live.powered = S.timeLimit; }
      if (live.mine && live.powered !== null && now - live.sent > 1500) { live.sent = now; X.driver.shoot(live.aimed, live.powered); }   // sent again if the connection has dropped
      if (!live) return;
      if (!live.mine && t > S.timeLimit + 8 && now - live.sent > 3000) { live.sent = now; X.driver.late(); }   // the other player has gone: the server takes the shot
    }
    function press() {
      if (!live || !live.mine || X.box.querySelector(".bq-ask")) return;
      const t = since(); if (t < 0 || t >= S.timeLimit) return;   // locked until the whistle
      if (live.aimed === null) { live.aimed = t; BQ.sound.play("tick"); X.note("Aim locked. Now stop the power on green."); }
      else if (live.powered === null) { live.powered = t; clock(); }
    }

    /* ---------- 4. Showing the result ---------- */
    async function rolled(ev) {
      if (ev.kind !== "shot") { $("[data-ready]").innerHTML = ""; $("[data-result]").innerHTML = ""; kick = null; draw(); hud(); X.note(""); X.question(); return; }
      const G = X.view.game, p = G.players[ev.who]; live = null; $("[data-pitch]").classList.remove("is-live");
      if (!document.hidden) {
        X.note(ev.late ? "Time is up! The ball is kicked for you." : "");
        const me = kick = { ev: ev, at: performance.now(), colour: X.ring(p).split(":")[1] }; loop();
        await X.wait(RUN * 1000); if (!X.box || kick !== me) return; BQ.sound.play("kick");
        await X.wait(ev.seconds * 1000); if (!X.box || kick !== me) return;
        if (ev.result === "saved" || ev.touch) BQ.sound.play("stop");
        if (ev.why === "post" || ev.why === "bar") BQ.sound.play("post");
        if (ev.result === "goal") BQ.sound.play("net");
      }
      hud(ev.who); BQ.sound.play(ev.result === "goal" ? "cheer" : "groan");
      const words = WORDS[ev.result], why = (ev.late ? "Time ran out. " : "") + words[1][ev.why];
      $("[data-result]").innerHTML = '<div class="pk-banner is-' + ev.result + '"><b>' + words[0] + "</b>" + esc(why) + "</div>"; X.note(p.name + ": " + words[0].toLowerCase().replace(/^./, (c) => c.toUpperCase()) + " " + why);
      if (ev.result === "goal") BQ.confetti(X.box, 30);
      await X.wait(AFTER * 1000); if (!X.box) return;
      $("[data-result]").innerHTML = ""; kick = null; draw(); X.note("");
      if (G.phase === "end") card(false);
    }

    // After a wrong answer: the player runs up and makes a mess of it. It is only for fun, so nothing is counted.
    // js/snakes-game.js calls this when the answer card closes, on both devices. The kind of mess changes each time.
    async function fluffed(ev) {
      const p = X.view.game.players[ev.who]; if (document.hidden || !$("[data-pitch]")) return;
      const n = (p.marks.length + ev.who) % FLUFFS.length, me = kick = { fluff: n, who: ev.who, at: performance.now() - (BQ.calm ? 9000 : 0), colour: X.ring(p).split(":")[1] };   // reduced motion: only the last picture
      live = null; $("[data-ready]").innerHTML = ""; hud(ev.who); X.note(p.name + ": wrong answer, so no goal."); loop();
      const next = async (ms) => { await X.wait(ms); return X.box && kick === me; };
      if (!BQ.calm) { if (!await next(RUN * 1000)) return; BQ.sound.play("fluff", n); if (!await next(500)) return; }
      $("[data-result]").innerHTML = '<div class="pk-banner is-fluffed"><b>FLUFFED IT!</b>' + FLUFFS[n] + " Wrong answer, so no goal.</div>";
      if (!await next(2200)) return;
      $("[data-result]").innerHTML = ""; kick = null; draw(); X.note("");
    }

    /* ---------- 5. The end card ---------- */
    function card(quiet) {   // quiet: it was on the screen before, so no sound and no confetti
      const G = X.view.game, one = G.players.length < 2, w = G.players[G.winner]; X.clearOver(); hud(); X.note(""); $("[data-ready]").innerHTML = "";
      const title = one ? "You scored " + BQ.plural(G.players[0].goals, "goal") + "!" : w ? w.name + " wins!" : "It is a draw!";
      $("[data-over]").innerHTML = '<div class="sl-over"><section class="sl-card sl-end" aria-labelledby="sl-end">' + '<h2 id="sl-end" tabindex="-1">' + esc(title) + "</h2>" +
        '<table><caption class="visually-hidden">Results</caption><thead><tr><th scope="col">Player</th><th scope="col">Goals</th><th scope="col">Shots</th><th scope="col">Right answers</th></tr></thead><tbody>' +
        G.players.map((p) => '<tr><th scope="row"><span>' + esc(p.name) + "</span></th><td>" + p.goals + "</td><td>" + p.shots + "</td><td>" + p.right + " of " + G.each + "</td></tr>").join("") + '</tbody></table><p class="sl-small" data-again-note role="status"></p><div class="sl-buttons" data-buttons></div></section></div>';
      X.again(); $("#sl-end").focus();
      if (!quiet && w && (!one || w.goals)) { BQ.sound.play("win"); BQ.confetti(X.box, 90); }   // not for a draw or for no goals
    }

    /* ---------- 6. How people move ---------- */
    // The pictures are in js/penalty-art.js. A person is a set of points in metres: { hip, chest, head, handL, handR, kneeL, kneeR, footL, footR }, each [x, y].
    const art = window.PenaltyArt(E), FAR = art.FAR, NET = art.NET;
    const lerp = (a, b, t) => a + (b - a) * t, mixPose = (a, b, t) => { const o = {}; for (const k in a) o[k] = [lerp(a[k][0], b[k][0], t), lerp(a[k][1], b[k][1], t)]; return o; }, movePose = (a, x, y) => { const o = {}; for (const k in a) o[k] = [a[k][0] + x, a[k][1] + y]; return o; };
    const between = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
    const KEEPER = { shirt: "#d3f02a", trim: "#161c38", shorts: "#1d2440", socks: "#d3f02a", skin: "#c68a63", hair: "#2c1b12", boots: "#ff4f7b", gloves: "#f6f8ff", palm: "#ff4f7b", number: "1", size: 1.1 };
    const TALL = 1.1, two = (s, lead, other) => (s > 0 ? { R: lead, L: other } : { L: lead, R: other });   // two: the side he dives to, then the other side
    const make = (s, o) => { const q = { hip: o.hip, chest: o.chest, head: o.head }; for (const n of ["hand", "knee", "foot"]) { const d = two(s, o[n][0], o[n][1]); q[n + "L"] = d.L; q[n + "R"] = d.R; } return q; };
    const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), smooth = (x) => x * x * (3 - 2 * x), out = (x) => 1 - (1 - x) * (1 - x), fall = (x) => x * x;
    // Goes from pose to pose. steps: [seconds, pose, how it speeds up or slows down on the way there].
    const through = (t, steps) => { let q = steps[0][1]; for (let i = 1; i < steps.length; i++) { const a = steps[i - 1][0], b = steps[i][0]; if (t <= a) break; q = mixPose(q, steps[i][1], (steps[i][2] || smooth)(clamp((t - a) / (b - a), 0, 1))); } return q; };
    // Waiting: knees bent, on his toes, moving along the line and sometimes making himself big. It only follows the clock, never the aim. busy: 1 to 0 as he gets set in the middle.
    const stand = (t, busy) => {
      const on = BQ.calm ? 0 : 1, a = on * (busy === undefined ? 1 : busy), b = on * Math.abs(Math.sin(t * 5.5)) * 0.06, x = a * Math.sin(t * 1.9) * 0.45, w = a * Math.sin(t * 5.5) * 0.07, big = a * Math.pow(Math.max(0, Math.sin(t * 1.25)), 5), step = (n) => 0.06 + a * Math.max(0, Math.sin(t * 5.5 + n)) * 0.09;
      const arm = (e) => [e * lerp(0.66, 0.82, big), lerp(1.02, 1.72, big) + b + e * w];
      const q = { hip: [0, 0.76 + b], chest: [0, 1.23 + b], head: [0, 1.58 + b], handL: arm(-1), handR: arm(1), kneeL: [-0.37, 0.44 + b / 2], kneeR: [0.37, 0.44 + b / 2], footL: [-0.4, step(0)], footR: [0.4, step(Math.PI)] };
      for (const k in q) q[k] = [q[k][0] * TALL + x, q[k][1] * TALL]; return q;
    };
    // The keeper at full stretch with his hands at h. s: 1 for his dive to the right, -1 to the left. raw: his feet are exactly where js/penalty-engine.js has them.
    function stretched(s, h, raw) {
      const up = h[1] - 0.2, far = h[0] * s, feet = Math.max(raw ? -9 : 0.05, far - Math.sqrt(Math.max(0, E.LENGTH * E.LENGTH - up * up))), L = Math.hypot(far - feet, up), u = [(far - feet) / L, up / L], v = [-u[1], u[0]];   // v: towards the sky
      const at = (a, b) => [s * (feet + u[0] * a + v[0] * b), 0.2 + u[1] * a + v[1] * b], spare = Math.max(0, E.LENGTH - L), arm = 1.14 - Math.min(0.4, spare), chest = L - arm, hip = chest - 0.55, bend = Math.sqrt(Math.max(0, 1.1 - hip * hip)) * 0.5;   // a shorter dive bends his arms, then his legs
      return make(s, { hip: at(hip, 0), chest: at(chest, 0.03), head: at(chest + 0.38, 0.1), hand: [[h[0], h[1]], at(L - 0.06, 0.2)], knee: [at(hip * 0.5, Math.min(0.4, bend)), at(hip - 0.3, 0.36)], foot: [at(0, 0), at(hip - 0.72, 0.3)] });
    }
    // On one knee after it is over. x: where, how: "ball" (he has it), "save" (a fist in the air), "goal" (head down) or "" (watching).
    const kneel = (x, s, how) => make(s, { hip: [x, 0.52], chest: [x + s * 0.02, how === "goal" ? 1.02 : 1.08], head: [x + s * (how === "goal" ? 0.08 : 0.02), how === "goal" ? 1.33 : 1.47], hand: how === "ball" ? [[x + s * 0.13, 0.95], [x - s * 0.13, 0.95]] : how === "save" ? [[x + s * 0.42, 1.86], [x - s * 0.4, 0.75]] : how === "goal" ? [[x + s * 0.3, 0.5], [x - s * 0.3, 0.5]] : [[x + s * 0.5, 0.8], [x - s * 0.5, 0.8]], knee: [[x + s * 0.3, 0.6], [x - s * 0.2, 0.14]], foot: [[x + s * 0.34, 0.07], [x - s * 0.34, 0.09]] });
    const caught = (ev) => ev.result === "saved" && (ev.touch === "body" || ev.touch === "hands" && ev.power < 62);   // he holds the ball. A harder shot is pushed away
    // t: seconds after the kick. He steps, pushes off, stretches, lands and gets up. He always reaches the ball when it reaches him, in the direction chosen before the whistle.
    function keeper(ev, t, now) {
      const T = ev.seconds, d = ev.dive, b = ev.ball, s = d.side, hold = caught(ev), ready = stand(now, clamp(-t / RUN, 0, 1)), end = hold ? "ball" : ev.result === "saved" ? "save" : ev.result === "goal" ? "goal" : "", go = T - DIVE;
      const near = ev.touch && ev.touch !== "legs" && (ev.touch === "body" || b.x * s < 1.4), gloves = (q) => { const a = hold ? [0.12, 0] : [0, 0], o = two(s, [b.x + s * a[0], b.y], [b.x - s * (hold ? 0.12 : 0.14), b.y + (hold ? 0 : 0.1)]); q.handL = o.L; q.handR = o.R; return q; };
      if (near) {   // close to him: a quick step, and his hands go to the ball
        const x = clamp(b.x * 0.5, -0.8, 0.8), y = clamp(b.y + 0.2, 0.85, 1.42), jump = Math.max(0, b.y - 1.95), e = b.x < 0 ? -1 : 1, block = make(e, { hip: [x * 0.6, y - 0.5 + jump], chest: [x, y + jump], head: [x * 1.1, y + 0.4 + jump], hand: [[0, 0], [0, 0]], knee: [[x * 0.6 + e * 0.42, Math.max(0.2, y * 0.36) + jump], [x * 0.6 - e * 0.36, Math.max(0.16, y * 0.33) + jump]], foot: [[x * 0.6 + e * 0.46, 0.07 + jump], [x * 0.6 - e * 0.5, 0.07 + jump]] });
        if (ev.touch === "body" && b.y > 1.45) block.head = [x - e * 0.2, y + 0.38];   // his head moves out of the ball's way
        return through(t, [[T - 0.28, ready], [T, gloves(block), out], [T + 0.12, block], [T + 0.55, kneel(x, s, end)]]);
      }
      let full;
      if (ev.touch === "hands") full = gloves(stretched(s, [b.x, b.y]));
      else {
        full = stretched(s, [d.hands.x, d.hands.y], ev.touch === "legs");
        if (ev.touch === "legs") {   // his foot or knee gets there
          const n = E.nearest(d, b), gx = b.x - lerp(d.feet.x, d.hands.x, n.along), gy = b.y - lerp(d.feet.y, d.hands.y, n.along), g = Math.hypot(gx, gy) || 1, k = Math.max(0, g - 0.3) / g, o = s > 0 ? "L" : "R"; full = movePose(full, gx * k, gy * k);
          for (const p in full) full[p][1] = Math.max(0.1, full[p][1]); full["foot" + o] = [b.x, b.y]; full["knee" + o] = [lerp(full.hip[0], b.x, 0.5), lerp(full.hip[1], b.y, 0.5) + 0.08];
        }
      }
      // Load: a low step to that side. Push: his near foot is still on the grass and his body is already flying.
      const top = full["hand" + (s > 0 ? "R" : "L")], load = make(s, { hip: [s * 0.24, 0.66], chest: [s * 0.4, 1.1], head: [s * 0.54, 1.46], hand: [[s * 0.95, 0.72], [-s * 0.12, 0.7]], knee: [[s * 0.68, 0.46], [-s * 0.16, 0.42]], foot: [[s * 0.62, 0.07], [-s * 0.46, 0.07]] });
      const a = lerp(Math.PI / 2, Math.atan2(full.chest[1] - full.hip[1], Math.abs(full.chest[0] - full.hip[0])), 0.62), c = Math.cos(a), i = Math.sin(a), at = (f, u, v) => [s * (f[0] + c * u - i * v), f[1] + i * u + c * v], foot = [0.6, 0.09];
      const push = make(s, { hip: at(foot, 0.86, 0), chest: at(foot, 1.4, 0.02), head: at(foot, 1.76, 0.08), hand: [at(foot, 2.05, -0.12), at(foot, 1.8, 0.42)], knee: [at(foot, 0.44, -0.05), at(foot, 0.8, 0.42)], foot: [[s * 0.6, 0.09], at(foot, 0.4, 0.44)] });
      const floor = stretched(s, [clamp(top[0] + s * 0.12, -3.6, 3.6), 0.24]), x = clamp(floor.hip[0], -2.9, 2.9);
      if (hold) floor["hand" + (s > 0 ? "L" : "R")] = [floor["hand" + (s > 0 ? "R" : "L")][0] - s * 0.26, 0.24];
      return through(t, [[go - 0.2, ready], [go, load], [go + 0.17, push, (x) => x], [T, full, out], [T + 0.06, full], [T + 0.36, floor, fall], [T + 0.75, floor], [T + 1.2, kneel(x, s, end)]]);
    }
    // The player taking the penalty, seen from behind. t: seconds from the start of the run-up. Gives [pose, z].
    function taker(t, end) {
      const go = Math.max(0, Math.min(1, t / RUN)), x = lerp(-1.75, -0.42, go), z = lerp(-1.7, -0.25, go), run = t > 0 && t < RUN ? Math.sin(go * Math.PI * 3) : 0, hop = Math.abs(run) * 0.05;
      const q = { hip: [0, 0.92 + hop], chest: [0.04 * go, 1.42 + hop], head: [0.05 * go, 1.72 + hop], handL: [-0.31, 0.87 + run * 0.22], handR: [0.31, 0.87 - run * 0.22], kneeL: [-0.12, 0.5 + Math.max(0, run) * 0.14], kneeR: [0.12, 0.5 + Math.max(0, -run) * 0.14], footL: [-0.14, 0.06 + Math.max(0, run) * 0.32], footR: [0.14, 0.06 + Math.max(0, -run) * 0.32] };
      if (t >= RUN - 0.12) { const s = Math.min(1, (t - RUN + 0.12) / 0.2), off = Math.max(0, 1 - Math.max(0, t - RUN - 0.25) / 0.35); q.kneeR = [0.12 + 0.12 * s * off, 0.5 + 0.18 * s * off]; q.footR = [0.14 + 0.24 * s * off, 0.06 + 0.42 * s * off]; q.handL = [-0.31 - 0.36 * s * off, 0.87 + 0.42 * s * off]; }
      if (end) { const k = Math.min(1, end.t / 0.3); if (end.goal) { const j = BQ.calm ? 0 : Math.abs(Math.sin(end.t * 6)) * 0.12; for (const n in q) q[n][1] += j; q.handL = between(q.handL, [-0.42, 2.05 + j], k); q.handR = between(q.handR, [0.42, 2.05 + j], k); } else { q.handL = between(q.handL, [-0.17, 1.8], k); q.handR = between(q.handR, [0.17, 1.8], k); q.head[1] -= 0.05 * k; } }
      return [movePose(q, x, 0), z];
    }

    // A fluffed shot. n: 0 he slips over, 1 he misses the ball and sits down, 2 he kicks the ground and hops about holding his foot. t: seconds from the start of the run-up.
    const SIT = { hip: [0, 0.2], chest: [0, 0.7], head: [0, 1.02], handL: [-0.45, 0.12], handR: [0.45, 0.12], kneeL: [-0.36, 0.42], kneeR: [0.36, 0.42], footL: [-0.5, 0.12], footR: [0.5, 0.12] };
    function fluffer(n, t) {
      const [q, z] = taker(Math.min(t, RUN - 0.13)), s = t - RUN + 0.12, x = -0.42; if (s <= 0) return [taker(t)[0], taker(t)[1]];
      const own = movePose(q, -q.hip[0], 0), end = [x, -0.25], put = (p, dx) => [movePose(p, x + (dx || 0), 0), lerp(z, end[1], clamp(s / 0.2, 0, 1))], shake = Math.sin(t * 9) * 0.05;
      if (n === 0) {   // both feet shoot out to the right, he hangs in the air, then lands flat
        const slide = { hip: [0.05, 0.86], chest: [-0.2, 1.3], head: [-0.32, 1.6], handL: [-0.75, 1.5], handR: [0.35, 1.5], kneeL: [0.4, 0.62], kneeR: [0.45, 0.66], footL: [0.75, 0.32], footR: [0.85, 0.5] };
        const air = { hip: [0, 0.98], chest: [-0.5, 1.02], head: [-0.8, 1.06], handL: [-0.85, 1.6], handR: [-0.3, 1.65], kneeL: [0.42, 1.12], kneeR: [0.4, 1.28], footL: [0.8, 1.32], footR: [0.72, 1.62] };
        const flat = { hip: [0, 0.18], chest: [-0.5, 0.2], head: [-0.84, 0.19], handL: [-0.9, 0.62], handR: [-0.2, 0.55], kneeL: [0.4, 0.3], kneeR: [0.4, 0.5], footL: [0.82, 0.12], footR: [0.8, 0.62] };
        const rest = Object.assign({}, flat, { handL: [-0.95, 0.12], handR: [-0.78, 0.36], kneeR: [0.36, 0.52], footR: [0.62, 0.12], head: [-0.84, 0.2 + Math.max(0, shake)] });   // a hand over his face
        return put(through(s, [[0, own], [0.14, slide, (k) => k], [0.32, air, out], [0.52, flat, fall], [0.62, movePose(flat, 0, 0.09), out], [0.74, flat, fall], [1.15, rest]]), -0.1);
      }
      if (n === 1) {   // a huge swing at nothing, which pulls him off his feet
        const swing = { hip: [0.05, 0.95], chest: [-0.12, 1.42], head: [-0.2, 1.72], handL: [-0.75, 1.5], handR: [0.32, 0.95], kneeL: [-0.02, 0.5], kneeR: [0.42, 1.12], footL: [-0.08, 0.07], footR: [0.72, 1.52] };
        const lift = { hip: [0.05, 1], chest: [-0.12, 1.44], head: [-0.2, 1.74], handL: [-0.8, 1.7], handR: [0.55, 1.65], kneeL: [-0.2, 0.86], kneeR: [0.42, 1.1], footL: [-0.4, 0.62], footR: [0.75, 1.2] };
        const sad = Object.assign({}, SIT, { head: [shake, 0.96], handL: [-0.17, 1.08], handR: [0.17, 1.08], chest: [0, 0.68] });   // head in his hands
        return put(through(s, [[0, own], [0.2, swing, out], [0.38, lift], [0.6, SIT, fall], [0.7, movePose(SIT, 0, 0.08), out], [0.8, SIT, fall], [1.1, SIT], [1.4, sad]]));
      }
      const jab = { hip: [0.04, 0.88], chest: [-0.04, 1.36], head: [-0.02, 1.64], handL: [-0.6, 1.2], handR: [0.5, 1.05], kneeL: [-0.1, 0.46], kneeR: [0.2, 0.48], footL: [-0.14, 0.06], footR: [0.32, 0.05] };
      const hop = Math.abs(Math.sin((s - 0.45) * 8)) * 0.17 * clamp((3 - s) / 1, 0.4, 1), sore = { hip: [0, 0.88 + hop], chest: [0.1, 1.34 + hop], head: [0.14, 1.62 + hop], handL: [0.22, 0.78 + hop], handR: [0.5, 0.8 + hop], kneeL: [-0.1, 0.48 + hop], kneeR: [0.5, 0.96 + hop], footL: [-0.12, 0.06 + hop], footR: [0.3, 0.66 + hop] };
      return put(through(s, [[0, own], [0.12, jab, (k) => k], [0.3, jab], [0.45, sore], [9, sore]]), -0.35 * clamp((s - 0.45) / 1.8, 0, 1));
    }
    // The ball rolls a little way, or does not move at all. t: seconds after the kick should have been.
    function dribble(n, t) { const k = 1 - Math.exp(-Math.max(0, t) * 1.7), far = [[0.7, 3.2], [0, 0], [2.6, 2.4]][n]; return { x: far[0] * k, y: E.BALL, z: far[1] * k }; }
    function laughing(t, now) {   // the keeper gets set, then holds his stomach and laughs
      const q = stand(now, clamp(-t / RUN, 0, 1)), up = Math.abs(Math.sin(t * 13)) * 0.05, lean = Math.sin(t * 2.4) * 0.07;
      return through(t, [[0.5, q], [0.85, { hip: [0, 0.9], chest: [lean, 1.42 + up], head: [lean * 2, 1.79 + up * 1.6], handL: [-0.13, 1.14 + up], handR: [0.13, 1.1 + up], kneeL: [-0.2, 0.5], kneeR: [0.2, 0.5], footL: [-0.26, 0.07], footR: [0.26, 0.07] }]]);
    }

    /* ---------- 7. One picture ---------- */
    // Where the ball is t seconds after the kick. It always goes through ev.ball on the goal line, ev.seconds after the kick.
    function ballAt(ev, t) {
      const T = ev.seconds, u = t / T, b = ev.ball, arc = (ev.weak ? 0.7 : 0.25), fly = (k) => ({ x: b.x * k, y: Math.max(E.BALL, lerp(E.BALL, b.y, k) + arc * 4 * k * (1 - k)), z: FAR * k });
      if (u <= 1) return fly(u);
      const s = t - T;
      if (ev.why === "post" || ev.why === "bar") { const k = Math.min(s, 1.4), bar = ev.why === "bar";   // off the woodwork and back into play, never over the line
        return { x: b.x - (bar ? -0.3 : Math.sign(b.x) * 1.6) * k, y: Math.max(E.BALL, b.y + (bar ? 1.8 : 0.6) * k - 4.9 * k * k), z: FAR - 3.6 * k }; }
      if (ev.result === "missed") return { x: b.x * u, y: Math.max(E.BALL, b.y + (b.y - E.BALL) / T * s - 3 * s * s), z: Math.min(FAR * u, 19) };
      if (ev.result === "goal") { const k = Math.min(1, s / 0.12), drop = Math.max(0, s - 0.16); return { x: b.x + Math.sign(b.x) * 0.04 * k, y: Math.max(E.BALL, b.y - 4.9 * drop * drop), z: FAR + NET * 0.85 * k - Math.min(0.5, drop) }; }
      if (caught(ev)) { const q = keeper(ev, t, 0); return { x: (q.handL[0] + q.handR[0]) / 2, y: (q.handL[1] + q.handR[1]) / 2, z: FAR - 0.45 }; }   // the ball stays in his gloves
      const out = Math.abs(b.x) > 2.4 ? 1 : -0.3;   // pushed back out: round the post, or in front of the goal
      return { x: b.x + ev.dive.side * out * 2.4 * s, y: Math.max(E.BALL, b.y + 1.2 * s - 4.9 * s * s), z: FAR - 0.35 - 3.2 * s };
    }
    function draw() {
      if (!art.size(X.box && $("[data-pitch]"))) return;
      const now = performance.now(), sec = now / 1000, G = X.view.game, colour = kick ? kick.colour : X.ring(G.players[G.turn]).split(":")[1];
      const run = kick ? (now - kick.at) / 1000 : 0, ev = kick && kick.ev, t = run - RUN, mess = kick && kick.fluff !== undefined, b = mess ? dribble(kick.fluff, t) : kick && t > 0 ? ballAt(ev, t) : { x: 0, y: E.BALL, z: 0 }, spin = mess ? 0.3 + b.z / E.BALL : kick && t > 0 ? Math.min(t, ev.seconds + 0.5) * 11 : 0.3, past = ev ? t - ev.seconds : -1;
      const goal = ev && ev.result === "goal", joy = goal && past > 0 && !BQ.calm ? Math.min(1, past * 3) : 0; art.background(joy, sec);
      let push = null; if (goal && past > 0.05) { const s = past - 0.05; push = { x: ev.ball.x, y: ev.ball.y, size: Math.exp(-s * 3.2) * Math.cos(s * 13) * Math.min(1, s * 14) }; }
      const behind = b.z > FAR, trail = ev && t > 0.02 && past < 0.05 ? [1, 2, 3, 4, 5, 6].map((i) => ballAt(ev, Math.max(0, t - i * 0.016))) : [];
      if (behind && !goal) art.ball(b, spin);
      art.net(push); if (behind && goal) art.ball(b, spin);
      art.frame(); art.person(mess ? laughing(t, sec) : kick ? keeper(ev, t, sec) : stand(live || !BQ.calm ? sec : 0), FAR - 0.25, KEEPER);
      if (!behind) { art.trail(trail); art.ball(b, spin); } if (kick && t > 0 && t < 0.7 && !BQ.calm && kick.fluff !== 1) art.turf(t);
      const [q, z] = mess ? fluffer(kick.fluff, run) : taker(run, past > 0.1 ? { t: past - 0.1, goal: goal } : null), who = G.players[kick ? (ev || kick).who : G.turn];
      art.person(q, z, { shirt: colour, trim: "#1b1057", shorts: "#f4f6fb", socks: colour, skin: "#a86f4b", hair: "#2a1a12", boots: "#23283c", number: "10", name: who.name.toUpperCase() });
      if (live) controls(); else if (ev && run < RUN + ev.seconds) art.cross(ev.aim, true);   // the locked aim stays until the ball arrives
    }
    function controls() {   // the crosshair, the power meter and the time left
      const t = since(), on = t >= 0, now = Math.min(S.timeLimit, Math.max(0, t)), aimed = live.aimed !== null;
      if (on) art.cross(E.aimAt(live.start, aimed ? live.aimed : now), aimed);
      art.meter(on ? E.powerAt(live.powered !== null ? live.powered : now) : 0, on, S.power.weak, S.power.strong); art.time(1 - now / S.timeLimit);
      if (!on) art.word("Wait for the whistle", false); else if (t < 0.7) art.word("GO!", true);
    }
    function loop() {   // draws again and again while something is moving
      if (looping) return; looping = true;
      const step = () => { if (!X.box || !X.view || !$("[data-pitch]") || (!live && !kick)) { looping = false; return; } clock(); if (X.box && X.view) draw(); requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }

    return { table: table, panel: panel, rolled: rolled, card: card, earned: earned, fluffed: fluffed };
  }

  window.BoardKind = { id: "penalty", name: "Penalty Shootout", logo: "Penalty <b>Shootout</b>", seat: "computelounge-penalty", players: 2, plain: true, join: "/penalty", engine: E, quiet: true, first: "Your first question is coming.", change: "New game", play: play };
})();
