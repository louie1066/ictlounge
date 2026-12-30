/* Penalty Shootout, the game screen. js/snakes-game.js has the window, names, join codes, questions and connection. This file gives it
   the parts that are different (window.BoardKind). The rules and the difficulty settings are in js/penalty-engine.js.
   1. The scores   2. Whose turn it is   3. Taking a shot   4. Showing the result   5. The end card   6. How people move
   7. One picture of the scene. The drawing itself is in js/penalty-art.js */
(function () {
  "use strict";
  const BQ = window.BQ, E = window.PenaltyEngine, S = E.SETTINGS, esc = BQ.esc;
  const RUN = 0.6, DIVE = 0.42, AFTER = 1.9, EARNED = 1100;   // seconds: the run-up, the dive, how long the result stays. EARNED: milliseconds for "Correct!"
  const MARKS = { goal: ["Goal", "M5 13l5 5 9-12"], saved: ["Saved", "M7 21V11M11 21V5M15 21V5M19 21V9M7 21h12"], missed: ["Missed", "M6 6l12 12M18 6L6 18"], none: ["Wrong answer, no shot", "M7 12h10"] };
  const mark = (m) => '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + MARKS[m][1] + '"/></svg>';
  const WORDS = {
    goal: ["GOAL!", { "": "What a shot!", gloves: "Off his gloves and in!" }], saved: ["SAVED!", { straight: "Straight at the keeper.", dive: "The keeper got to it.", slow: "Too slow. The keeper had plenty of time." }],
    missed: ["MISSED!", { wide: "Wide of the post.", over: "Over the bar.", power: "Too much power. It went over the bar." }]
  };

  function play(X) {
    const $ = (s) => X.stage.querySelector(s);
    let live = null, kick = null, nextTimer = 0, looping = false;   // live: a shot that is being aimed. kick: a shot that is being shown

    /* ---------- 1. The scores ---------- */
    function hud(turn) {
      const G = X.view.game, end = G.phase === "end", at = turn === undefined ? G.turn : turn, p = G.players[at], number = Math.min(G.each, p.marks.length + (turn === undefined && !end ? 1 : 0));
      const side = (x, i) => { const now = i === at && !end; return '<section class="pk-side' + (now ? " is-turn" : "") + '" style="' + X.ring(x) + '" aria-label="' + esc(x.name) + '">' + X.character(x.char) + "<b>" + esc(x.name) + "<small>" + (now ? (G.players.length < 2 ? "Playing" : X.view.me === i ? "Your turn" : "Playing now") : "") + '</small></b><span class="pk-goals"><span class="visually-hidden">Goals: </span>' + x.goals + "</span>" + row(x, G.each, now && turn === undefined ? x.marks.length : -1) + "</section>"; };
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
        X.note(ev.late ? "Time is up! The shot is taken as it is." : "");
        const me = kick = { ev: ev, at: performance.now(), colour: X.ring(p).split(":")[1] }; loop();
        await X.wait(RUN * 1000); if (!X.box || kick !== me) return; BQ.sound.play("kick");
        await X.wait(ev.seconds * 1000); if (!X.box || kick !== me) return;
        if (ev.result === "saved" || ev.touch) BQ.sound.play("stop");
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

    /* ---------- 5. The end card ---------- */
    function card(quiet) {   // quiet: it was on the screen before, so no sound and no confetti
      const G = X.view.game, one = G.players.length < 2, w = G.players[G.winner]; X.clearOver(); hud(); X.note(""); $("[data-ready]").innerHTML = "";
      const title = one ? "You scored " + BQ.plural(G.players[0].goals, "goal") + "!" : w ? w.name + " wins!" : "It is a draw!";
      $("[data-over]").innerHTML = '<div class="sl-over"><section class="sl-card sl-end" aria-labelledby="sl-end">' + (w || one ? '<div class="sl-winner">' + X.character((w || G.players[0]).char) + "</div>" : "") + '<h2 id="sl-end" tabindex="-1">' + esc(title) + "</h2>" +
        '<table><caption class="visually-hidden">Results</caption><thead><tr><th scope="col">Player</th><th scope="col">Goals</th><th scope="col">Shots</th><th scope="col">Right answers</th></tr></thead><tbody>' +
        G.players.map((p) => '<tr><th scope="row"><span>' + X.character(p.char) + esc(p.name) + "</span></th><td>" + p.goals + "</td><td>" + p.shots + "</td><td>" + p.right + " of " + G.each + "</td></tr>").join("") + '</tbody></table><p class="sl-small" data-again-note role="status"></p><div class="sl-buttons" data-buttons></div></section></div>';
      X.again(); $("#sl-end").focus();
      if (!quiet && w && (!one || w.goals)) { BQ.sound.play("win"); BQ.confetti(X.box, 90); }   // not for a draw or for no goals
    }

    /* ---------- 6. How people move ---------- */
    // The pictures are in js/penalty-art.js. A person is a set of points in metres: { hip, chest, head, handL, handR, kneeL, kneeR, footL, footR }, each [x, y].
    const art = window.PenaltyArt(E), FAR = art.FAR, NET = art.NET;
    const lerp = (a, b, t) => a + (b - a) * t, mixPose = (a, b, t) => { const o = {}; for (const k in a) o[k] = [lerp(a[k][0], b[k][0], t), lerp(a[k][1], b[k][1], t)]; return o; }, movePose = (a, x, y) => { const o = {}; for (const k in a) o[k] = [a[k][0] + x, a[k][1] + y]; return o; };
    const between = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
    const KEEPER = { shirt: "#d3f02a", trim: "#161c38", shorts: "#1d2440", socks: "#d3f02a", skin: "#c68a63", hair: "#2c1b12", boots: "#ff4f7b", gloves: "#f6f8ff", palm: "#ff4f7b", number: "1" };
    const stand = (t) => { const on = BQ.calm ? 0 : 1, b = on * Math.abs(Math.sin(t * 6)) * 0.07, x = on * Math.sin(t * 2.6) * 0.22, w = on * Math.sin(t * 4.2) * 0.1;
      return movePose({ hip: [0, 0.8 + b], chest: [0, 1.28 + b], head: [0, 1.63 + b], handL: [-0.6, 1.06 + b + w], handR: [0.6, 1.06 + b - w], kneeL: [-0.34, 0.46 + b / 2], kneeR: [0.34, 0.46 + b / 2], footL: [-0.38, 0.06 + b / 3], footR: [0.38, 0.06 + b / 3] }, x, 0); };
    // The keeper at full stretch: his feet and hands are where js/penalty-engine.js says they are.
    function stretched(d) {
      const f = [d.feet.x, d.feet.y], h = [d.hands.x, d.hands.y], L = Math.hypot(h[0] - f[0], h[1] - f[1]), u = [(h[0] - f[0]) / L, (h[1] - f[1]) / L], v = [-u[1] * d.side, u[0] * d.side];   // v: towards the sky
      const at = (a, b) => [f[0] + u[0] * a + v[0] * b, f[1] + u[1] * a + v[1] * b], lead = d.side > 0 ? "R" : "L", other = d.side > 0 ? "L" : "R";
      return { hip: at(0.95, 0), chest: at(1.45, 0.02), head: at(1.8, 0.08), ["hand" + lead]: h, ["hand" + other]: at(L - 0.1, 0.22), ["knee" + lead]: at(0.5, -0.02), ["knee" + other]: at(0.55, 0.22), ["foot" + lead]: f, ["foot" + other]: at(0.12, 0.34) };
    }
    const onFloor = (q) => { const low = Math.min(...Object.values(q).map((p) => p[1])), o = {}; for (const k in q) o[k] = [q[k][0], 0.14 + (q[k][1] - low) * 0.3]; return o; };
    // t: seconds after the kick. Every dive starts the same time before the ball arrives, in the direction chosen before the whistle.
    function keeper(ev, t, now) {
      const ready = stand(now), T = ev.seconds, d = ev.dive, b = ev.ball, ease = (x) => 1 - (1 - x) * (1 - x), part = (a, len) => Math.max(0, Math.min(1, (t - a) / len));
      if (ev.why === "straight") {   // his weight goes to the side he chose, but the ball is already on him
        const lean = movePose(ready, 0, 0), k = part(T - DIVE, DIVE); lean.chest = [d.side * 0.1, 1.33]; lean.head = [d.side * 0.13, Math.max(1.66, Math.min(1.9, b.y - 0.3))]; lean.handL = [b.x - 0.13, b.y]; lean.handR = [b.x + 0.13, b.y];
        const hold = movePose(lean, 0, 0), y = Math.min(b.y, 1.2); hold.handL = [-0.14, y]; hold.handR = [0.14, y]; hold.head = [0, 1.66]; hold.chest = [0, 1.33]; return mixPose(mixPose(ready, lean, ease(k)), hold, ease(part(T + 0.1, 0.35)));
      }
      const full = stretched(d);
      if (ev.touch) {   // he reaches the ball: his whole body goes the last bit, and his hands or his foot meet it
        const n = E.nearest(d, b), L = [lerp(d.feet.x, d.hands.x, n.along), lerp(d.feet.y, d.hands.y, n.along)], gx = b.x - L[0], gy = b.y - L[1], o = movePose(full, gx * 0.6, gy * 0.6), lead = d.side > 0 ? "R" : "L", other = d.side > 0 ? "L" : "R";
        for (const k in o) o[k][1] = Math.max(0.1, o[k][1]); if (ev.touch === "hands") { o["hand" + lead] = [b.x, b.y]; o["hand" + other] = [b.x - d.side * 0.12, b.y + 0.12]; } else o["foot" + other] = [b.x, b.y];
        Object.assign(full, o);
      }
      const dip = Math.sin(Math.PI * part(T - DIVE - 0.16, 0.24)) * 0.15; for (const k of ["hip", "chest", "head"]) ready[k][1] -= dip;
      return mixPose(mixPose(ready, full, ease(part(T - DIVE, DIVE))), onFloor(full), Math.pow(part(T + 0.06, 0.42), 2));
    }
    // The player taking the penalty, seen from behind. t: seconds from the start of the run-up. Gives [pose, z].
    function taker(t, end) {
      const go = Math.max(0, Math.min(1, t / RUN)), x = lerp(-1.75, -0.42, go), z = lerp(-1.7, -0.25, go), run = t > 0 && t < RUN ? Math.sin(go * Math.PI * 3) : 0, hop = Math.abs(run) * 0.05;
      const q = { hip: [0, 0.92 + hop], chest: [0.04 * go, 1.42 + hop], head: [0.05 * go, 1.72 + hop], handL: [-0.31, 0.87 + run * 0.22], handR: [0.31, 0.87 - run * 0.22], kneeL: [-0.12, 0.5 + Math.max(0, run) * 0.14], kneeR: [0.12, 0.5 + Math.max(0, -run) * 0.14], footL: [-0.14, 0.06 + Math.max(0, run) * 0.32], footR: [0.14, 0.06 + Math.max(0, -run) * 0.32] };
      if (t >= RUN - 0.12) { const s = Math.min(1, (t - RUN + 0.12) / 0.2), off = Math.max(0, 1 - Math.max(0, t - RUN - 0.25) / 0.35); q.kneeR = [0.12 + 0.12 * s * off, 0.5 + 0.18 * s * off]; q.footR = [0.14 + 0.24 * s * off, 0.06 + 0.42 * s * off]; q.handL = [-0.31 - 0.36 * s * off, 0.87 + 0.42 * s * off]; }
      if (end) { const k = Math.min(1, end.t / 0.3); if (end.goal) { const j = BQ.calm ? 0 : Math.abs(Math.sin(end.t * 6)) * 0.12; for (const n in q) q[n][1] += j; q.handL = between(q.handL, [-0.42, 2.05 + j], k); q.handR = between(q.handR, [0.42, 2.05 + j], k); } else { q.handL = between(q.handL, [-0.17, 1.8], k); q.handR = between(q.handR, [0.17, 1.8], k); q.head[1] -= 0.05 * k; } }
      return [movePose(q, x, 0), z];
    }

    /* ---------- 7. One picture ---------- */
    // Where the ball is t seconds after the kick. It always goes through ev.ball on the goal line, ev.seconds after the kick.
    function ballAt(ev, t) {
      const T = ev.seconds, u = t / T, b = ev.ball, arc = (ev.weak ? 0.7 : 0.25), fly = (k) => ({ x: b.x * k, y: Math.max(E.BALL, lerp(E.BALL, b.y, k) + arc * 4 * k * (1 - k)), z: FAR * k });
      if (u <= 1) return fly(u);
      const s = t - T;
      if (ev.result === "missed") return { x: b.x * u, y: Math.max(E.BALL, b.y + (b.y - E.BALL) / T * s - 3 * s * s), z: Math.min(FAR * u, 19) };
      if (ev.result === "goal") { const k = Math.min(1, s / 0.12), drop = Math.max(0, s - 0.16); return { x: b.x + Math.sign(b.x) * 0.04 * k, y: Math.max(E.BALL, b.y - 4.9 * drop * drop), z: FAR + NET * 0.85 * k - Math.min(0.5, drop) }; }
      if (ev.touch === "body") { const k = Math.min(1, Math.max(0, s - 0.1) / 0.35); return { x: b.x * (1 - k), y: lerp(b.y, Math.min(b.y, 1.2), k), z: FAR - 0.35 }; }
      const out = Math.abs(b.x) > 2.4 ? 1 : -0.3;   // pushed back out: round the post, or in front of the goal
      return { x: b.x + ev.dive.side * out * 2.4 * s, y: Math.max(E.BALL, b.y + 1.2 * s - 4.9 * s * s), z: FAR - 0.35 - 3.2 * s };
    }
    function draw() {
      if (!art.size(X.box && $("[data-pitch]"))) return;
      const now = performance.now(), sec = now / 1000, G = X.view.game, colour = kick ? kick.colour : X.ring(G.players[G.turn]).split(":")[1];
      const run = kick ? (now - kick.at) / 1000 : 0, ev = kick && kick.ev, t = run - RUN, b = kick && t > 0 ? ballAt(ev, t) : { x: 0, y: E.BALL, z: 0 }, spin = kick && t > 0 ? Math.min(t, ev.seconds + 0.5) * 11 : 0.3, past = ev ? t - ev.seconds : -1;
      const goal = ev && ev.result === "goal", joy = goal && past > 0 && !BQ.calm ? Math.min(1, past * 3) : 0; art.background(joy, sec);
      let push = null; if (goal && past > 0.05) { const s = past - 0.05; push = { x: ev.ball.x, y: ev.ball.y, size: Math.exp(-s * 3.2) * Math.cos(s * 13) * Math.min(1, s * 14) }; }
      const behind = b.z > FAR, trail = kick && t > 0.02 && past < 0.05 ? [1, 2, 3, 4, 5, 6].map((i) => ballAt(ev, Math.max(0, t - i * 0.016))) : [];
      if (behind && !goal) art.ball(b, spin);
      art.net(push); if (behind && goal) art.ball(b, spin);
      art.frame(); art.person(kick ? keeper(ev, t, sec) : stand(live || !BQ.calm ? sec : 0), FAR - 0.25, KEEPER);
      if (!behind) { art.trail(trail); art.ball(b, spin); } if (kick && t > 0 && t < 0.7 && !BQ.calm) art.turf(t);
      const [q, z] = taker(run, past > 0.1 ? { t: past - 0.1, goal: goal } : null), who = G.players[ev ? ev.who : G.turn];
      art.person(q, z, { shirt: colour, trim: "#1b1057", shorts: "#f4f6fb", socks: colour, skin: "#a86f4b", hair: "#2a1a12", boots: "#23283c", number: "10", name: who.name.toUpperCase() });
      if (live) controls(); else if (kick && run < RUN + ev.seconds) art.cross(ev.aim, true);   // the locked aim stays until the ball arrives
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

    return { table: table, panel: panel, rolled: rolled, card: card, earned: earned };
  }

  window.BoardKind = { id: "penalty", name: "Penalty Shootout", logo: "Penalty <b>Shootout</b>", seat: "computelounge-penalty", players: 2, join: "/penalty", engine: E, quiet: true, first: "Your first question is coming.", change: "New game", play: play };
})();
