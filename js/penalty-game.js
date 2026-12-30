/* Penalty Shootout, the game screen. js/snakes-game.js has the window, names, join codes, questions and connection. This file gives it
   the parts that are different (window.BoardKind). The rules and the difficulty settings are in js/penalty-engine.js.
   1. The scores   2. Whose turn it is   3. Taking a shot   4. Showing the result   5. The end card   6. Drawing the pitch
   7. Drawing people   8. Drawing one picture of the scene */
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
      if (document.fonts) document.fonts.ready.then(() => { sizeOf.old = ""; if (X.box) draw(); });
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

    /* ---------- 6. Drawing the pitch ---------- */
    // Positions are in metres: x across, y up, z away from the penalty spot. The goal line is at z = 11. The camera is 12 m behind the ball
    // and 3.9 m up, so the person taking the penalty never hides the goal.
    const FAR = 11, BACK = 12, EYE = 3.9, NET = 1.3;
    let c2, W, H, unit, top0, back = null;   // unit: pixels for one metre at the goal, top0: the height of the horizon
    const P = (x, y, z) => { const k = unit * (FAR + BACK) / (z + BACK); return [W / 2 + x * k, top0 + (EYE - y) * k, k]; };
    function sizeOf() {
      const c = X.box && $("[data-pitch]"); if (!c || !c.clientWidth || !c.clientHeight) return false;
      const d = Math.min(2, window.devicePixelRatio || 1), now = c.clientWidth + "x" + c.clientHeight + "x" + d; c2 = c.getContext("2d");
      if (now !== sizeOf.old || c.width !== Math.round(c.clientWidth * d)) {
        sizeOf.old = now; W = c.clientWidth; H = c.clientHeight; c.width = Math.round(W * d); c.height = Math.round(H * d);
        unit = Math.min(W / 10.2, H / 8.7); top0 = unit * -0.25 + (H - unit * 8.7) * 0.55; back = stadium(d);
      }
      c2.setTransform(d, 0, 0, d, 0, 0); return true;
    }
    const shape = (c, pts, fill) => { c.beginPath(); pts.forEach((p, i) => c[i ? "lineTo" : "moveTo"](p[0], p[1])); c.closePath(); c.fillStyle = fill; c.fill(); };
    const line = (c, pts, wide, colour) => { c.beginPath(); pts.forEach((p, i) => c[i ? "lineTo" : "moveTo"](p[0], p[1])); c.lineWidth = wide; c.strokeStyle = colour; c.lineCap = c.lineJoin = "round"; c.stroke(); };
    function stadium(d) {   // the crowd, the boards and the grass never change, so they are drawn once
      const el = document.createElement("canvas"); el.width = Math.round(W * d); el.height = Math.round(H * d); const c = el.getContext("2d"); c.setTransform(d, 0, 0, d, 0, 0);
      const foot = P(0, 0, 17)[1], board = P(0, 1, 17)[1], sky = c.createLinearGradient(0, 0, 0, board); sky.addColorStop(0, "#0b1236"); sky.addColorStop(1, "#26346e"); c.fillStyle = sky; c.fillRect(0, 0, W, board);
      let seed = 7; const r = () => (seed = seed * 16807 % 2147483647) / 2147483647;
      const step = Math.max(6, unit * 0.36), stand = Math.max(0, board - unit * 5);
      if (stand > 0) { c.fillStyle = "#10183f"; c.fillRect(0, stand - unit * 0.3, W, unit * 0.3); [0.12, 0.88].forEach((x) => { const gl = c.createRadialGradient(W * x, stand * 0.45, 0, W * x, stand * 0.45, unit * 1.8); gl.addColorStop(0, "rgba(255,250,220,.95)"); gl.addColorStop(0.15, "rgba(255,250,220,.5)"); gl.addColorStop(1, "rgba(255,250,220,0)"); c.fillStyle = gl; c.fillRect(0, 0, W, stand); }); }
      c.fillStyle = "#1a2350"; c.fillRect(0, stand, W, board - stand);
      const shirts = ["#5a4a8c", "#35608f", "#7a4766", "#8a7440", "#3f7a6d", "#6c7290"];
      for (let y = stand + step * 0.6; y < board; y += step) for (let x = r() * step; x < W; x += step * 0.95) { const s = step * 0.3; c.fillStyle = shirts[Math.floor(r() * 6)]; c.beginPath(); c.arc(x, y + s * 1.7, s * 1.35, Math.PI, 0); c.fill(); c.fillStyle = ["#c99b7a", "#8a5a3c", "#e0b48f", "#5e3b28"][Math.floor(r() * 4)]; c.beginPath(); c.arc(x, y, s * 0.8, 0, 7); c.fill(); }
      c.fillStyle = "#12205a"; c.fillRect(0, board, W, foot - board); c.fillStyle = "#cfe0ff"; c.font = "700 " + Math.max(9, (foot - board) * 0.55) + "px Verdana, sans-serif"; c.textBaseline = "middle"; c.textAlign = "center";
      const gap = c.measureText("COMPUTE LOUNGE").width * 1.35; for (let x = W / 2 % gap - gap; x < W + gap; x += gap) c.fillText("COMPUTE LOUNGE", x, (foot + board) / 2);
      for (let i = 0, z = 17; z > -11.5; i++, z -= 2.75) { const a = P(0, 0, z)[1], b = z - 2.75 > -11 ? P(0, 0, z - 2.75)[1] : H; c.fillStyle = i % 2 ? "#2c8a3f" : "#267a37"; c.fillRect(0, Math.min(a, H), W, Math.max(0, Math.min(b, H) - a) + 1); if (b >= H) break; }
      const paint = (pts) => line(c, pts, Math.max(1.5, unit * 0.09), "rgba(255,255,255,.85)");
      paint([P(-30, 0, FAR), P(30, 0, FAR)]); paint([P(-9.16, 0, FAR), P(-9.16, 0, 5.5), P(9.16, 0, 5.5), P(9.16, 0, FAR)]);
      const s = P(0, 0, 0); c.fillStyle = "#fff"; c.beginPath(); c.ellipse(s[0], s[1], s[2] * 0.17, s[2] * 0.06, 0, 0, 7); c.fill();
      return el;
    }
    // The net. push: { x, y, size } bends it away from the point where the ball hits.
    function net(push) {
      const X1 = 24, Y1 = 9, at = (i, j) => {
        const u = i / X1, v = j / Y1; let x = -E.POST + 2 * E.POST * u, y = E.BAR * (1 - v), z = FAR + NET * (0.55 + 0.45 * v), k = 0;
        if (push) { k = push.size * Math.exp(-((x - push.x) ** 2 + (y - push.y) ** 2) / 1.1); x += (push.x - x) * k * 0.35; y += (push.y - y) * k * 0.35 + k * 0.16; z += k * 1.5; }
        return P(x, y, z);
      };
      c2.beginPath(); const run = (pts) => pts.forEach((p, i) => c2[i ? "lineTo" : "moveTo"](p[0], p[1]));
      for (let i = 0; i <= X1; i++) run(Array.from({ length: Y1 + 1 }, (_, j) => at(i, j)));
      for (let j = 0; j <= Y1; j++) run(Array.from({ length: X1 + 1 }, (_, i) => at(i, j)));
      [-1, 1].forEach((s) => { for (let j = 0; j <= Y1; j++) run([P(s * E.POST, E.BAR * (1 - j / Y1), FAR), at(s < 0 ? 0 : X1, j)]); });
      for (let i = 0; i <= X1; i += 2) run([P(-E.POST + 2 * E.POST * i / X1, E.BAR, FAR), at(i, 0)]);
      c2.lineWidth = Math.max(0.6, unit * 0.014); c2.strokeStyle = "rgba(255,255,255,.62)"; c2.stroke();
    }
    function frame() { const o = 0.06, pts = [P(-E.POST - o, 0, FAR), P(-E.POST - o, E.BAR + o, FAR), P(E.POST + o, E.BAR + o, FAR), P(E.POST + o, 0, FAR)]; line(c2, pts, unit * 0.12 + 2, "rgba(20,30,60,.6)"); line(c2, pts, Math.max(3, unit * 0.12), "#fff"); }
    function ball(b, spin) {
      if (b.z < -BACK + 1) return; const p = P(b.x, b.y, b.z), g0 = P(b.x, 0, b.z), r = Math.max(3, p[2] * E.BALL);
      c2.fillStyle = "rgba(0,0,0," + Math.max(0.1, 0.38 - b.y * 0.09) + ")"; c2.beginPath(); c2.ellipse(g0[0], g0[1], r, r * 0.35, 0, 0, 7); c2.fill();
      c2.save(); c2.beginPath(); c2.arc(p[0], p[1], r, 0, 7); c2.fillStyle = "#fff"; c2.fill(); c2.clip(); c2.fillStyle = "#27304d";
      for (let i = 0; i < 6; i++) { const a = spin + i * Math.PI / 2.5, d = i < 5 ? r * 0.92 : 0; c2.beginPath(); for (let k = 0; k < 5; k++) { const q = a + k * 1.2566; c2[k ? "lineTo" : "moveTo"](p[0] + Math.cos(a) * d + Math.cos(q) * r * 0.32, p[1] + Math.sin(a) * d + Math.sin(q) * r * 0.32); } c2.fill(); }
      c2.restore(); c2.lineWidth = Math.max(1, r * 0.09); c2.strokeStyle = "#1b2440"; c2.beginPath(); c2.arc(p[0], p[1], r, 0, 7); c2.stroke();
    }

    /* ---------- 7. Drawing people ---------- */
    // A person is a set of points in metres: { hip, chest, head, handL, handR, kneeL, kneeR, footL, footR }, each [x, y].
    const lerp = (a, b, t) => a + (b - a) * t, mixPose = (a, b, t) => { const o = {}; for (const k in a) o[k] = [lerp(a[k][0], b[k][0], t), lerp(a[k][1], b[k][1], t)]; return o; }, movePose = (a, x, y) => { const o = {}; for (const k in a) o[k] = [a[k][0] + x, a[k][1] + y]; return o; };
    const between = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
    function person(q, z, c) {   // c: colours { shirt, dark, shorts, socks, skin, hair, gloves, number }
      const at = (p) => P(p[0], p[1], z), k = P(0, 0, z)[2], limb = (pts, w, col) => line(c2, pts.map(at), w * k, col), edge = 0.035;
      const across = [q.chest[1] - q.hip[1], -(q.chest[0] - q.hip[0])], len = Math.hypot(across[0], across[1]) || 1, side = (p, d) => [p[0] + across[0] / len * d, p[1] + across[1] / len * d];
      const shL = side(q.chest, -0.19), shR = side(q.chest, 0.19), hiL = side(q.hip, -0.1), hiR = side(q.hip, 0.1);
      const low = P(q.hip[0], 0, z); c2.fillStyle = "rgba(0,0,0,.28)"; c2.beginPath(); c2.ellipse(low[0], low[1], k * (0.35 + Math.abs(q.chest[0] - q.hip[0]) * 0.9), k * 0.1, 0, 0, 7); c2.fill();
      [["L", hiL], ["R", hiR]].forEach(([s, h]) => { const kn = q["knee" + s], f = q["foot" + s]; limb([h, kn, f], 0.17 + edge * 2, "#141a33"); limb([h, kn, f], 0.17, c.skin); limb([between(kn, f, 0.25), f], 0.17, c.socks); limb([between(kn, f, 0.93), f], 0.2, "#111"); limb([h, between(h, kn, 0.7)], 0.24, c.shorts); });
      const arm = (sh, h) => { const el = between(sh, h, 0.5); el[1] -= Math.max(0, 0.62 - Math.hypot(sh[0] - h[0], sh[1] - h[1])) * 0.3; limb([sh, el, h], 0.12 + edge * 2, "#141a33"); limb([sh, el, h], 0.12, c.sleeve || c.skin); limb([sh, between(sh, el, 0.8)], 0.16, c.shirt); limb([h, h], c.gloves ? 0.3 : 0.13, c.gloves || c.skin); if (c.gloves) glove(sh, h); };
      const glove = (sh, h) => { const dx = h[0] - sh[0], dy = h[1] - sh[1], L = Math.hypot(dx, dy) || 1, u = [dx / L, dy / L]; [-0.07, 0, 0.07].forEach((o) => limb([[h[0] - u[1] * o, h[1] + u[0] * o], [h[0] + u[0] * 0.19 - u[1] * o * 1.35, h[1] + u[1] * 0.19 + u[0] * o * 1.35]], 0.065, c.gloves)); limb([between(sh, h, 0.83), between(sh, h, 0.9)], 0.19, c.trim); limb([h, h], 0.12, c.trim); };
      const body = () => { const pts = [shL, shR, hiR, hiL].map(at); c2.lineJoin = "round"; c2.beginPath(); pts.forEach((p, i) => c2[i ? "lineTo" : "moveTo"](p[0], p[1])); c2.closePath(); c2.lineWidth = (0.14 + edge * 2) * k; c2.strokeStyle = "#141a33"; c2.stroke(); c2.lineWidth = 0.14 * k; c2.strokeStyle = c2.fillStyle = c.shirt; c2.stroke(); c2.fill(); };
      if (c.number) { arm(shL, q.handL); arm(shR, q.handR); body(); } else { body(); arm(shL, q.handL); arm(shR, q.handR); }
      if (c.number) { const m = at(between(q.chest, q.hip, 0.42)); c2.fillStyle = c.dark; c2.font = "800 " + 0.34 * k + "px Verdana, sans-serif"; c2.textAlign = "center"; c2.textBaseline = "middle"; c2.fillText(c.number, m[0], m[1]); }
      if (c.gloves) { limb([side(between(q.chest, q.hip, 0.18), -0.19), side(between(q.chest, q.hip, 0.18), 0.19)], 0.09, c.trim); const m = at(between(q.chest, q.hip, 0.6)); c2.fillStyle = c.trim; c2.font = "800 " + 0.27 * k + "px Verdana, sans-serif"; c2.textAlign = "center"; c2.textBaseline = "middle"; c2.fillText("1", m[0], m[1]); }
      limb([between(q.chest, q.head, 0.3), q.head], 0.12, c.skin); const h = at(q.head), r = (c.gloves ? 0.15 : 0.135) * k;
      c2.fillStyle = "#141a33"; c2.beginPath(); c2.arc(h[0], h[1], r + edge * k * 0.8, 0, 7); c2.fill(); c2.fillStyle = c.number ? c.hair : c.skin; c2.beginPath(); c2.arc(h[0], h[1], r, 0, 7); c2.fill();
      if (!c.number) { const tilt = Math.atan2(q.head[0] - q.chest[0], q.head[1] - q.chest[1]); c2.save(); c2.translate(h[0], h[1]); c2.rotate(tilt); c2.fillStyle = c.hair; c2.beginPath(); c2.arc(0, 0, r, Math.PI * 1.05, Math.PI * 1.95); c2.fill(); c2.fillStyle = "#111"; [-0.35, 0.35].forEach((e) => { c2.beginPath(); c2.arc(r * e, r * 0.12, Math.max(0.8, r * 0.12), 0, 7); c2.fill(); }); c2.strokeStyle = c.hair; c2.lineWidth = Math.max(1, r * 0.11); c2.beginPath(); [-1, 1].forEach((e) => { c2.moveTo(e * r * 0.56, -r * 0.2); c2.lineTo(e * r * 0.16, -r * 0.07); }); c2.moveTo(-r * 0.24, r * 0.52); c2.lineTo(r * 0.24, r * 0.52); c2.stroke(); c2.restore(); }
      else { c2.fillStyle = c.skin; c2.beginPath(); c2.ellipse(h[0], h[1] + r * 0.85, r * 0.55, r * 0.35, 0, 0, 7); c2.fill(); }
    }
    const KEEPER = { shirt: "#ff7a1a", sleeve: "#ff7a1a", shorts: "#1f2433", socks: "#ff7a1a", skin: "#c68a63", hair: "#3b2417", gloves: "#eaff5c", trim: "#161c38" };
    const stand = (t) => { const on = BQ.calm ? 0 : 1, b = on * Math.abs(Math.sin(t * 6)) * 0.07, x = on * Math.sin(t * 2.6) * 0.22, w = on * Math.sin(t * 4.2) * 0.1;
      return movePose({ hip: [0, 0.8 + b], chest: [0, 1.28 + b], head: [0, 1.63 + b], handL: [-0.82, 1.22 + b + w], handR: [0.82, 1.22 + b - w], kneeL: [-0.34, 0.46 + b / 2], kneeR: [0.34, 0.46 + b / 2], footL: [-0.38, 0.06 + b / 3], footR: [0.38, 0.06 + b / 3] }, x, 0); };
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
      const q = { hip: [0, 0.92 + hop], chest: [0.04 * go, 1.42 + hop], head: [0.05 * go, 1.72 + hop], handL: [-0.4, 0.95 + run * 0.22], handR: [0.4, 0.95 - run * 0.22], kneeL: [-0.12, 0.5 + Math.max(0, run) * 0.14], kneeR: [0.12, 0.5 + Math.max(0, -run) * 0.14], footL: [-0.14, 0.06 + Math.max(0, run) * 0.32], footR: [0.14, 0.06 + Math.max(0, -run) * 0.32] };
      if (t >= RUN - 0.12) { const s = Math.min(1, (t - RUN + 0.12) / 0.2), off = Math.max(0, 1 - Math.max(0, t - RUN - 0.25) / 0.35); q.kneeR = [0.12 + 0.12 * s * off, 0.5 + 0.18 * s * off]; q.footR = [0.14 + 0.24 * s * off, 0.06 + 0.42 * s * off]; q.handL = [-0.4 - 0.25 * s * off, 0.95 + 0.4 * s * off]; }
      if (end) { const k = Math.min(1, end.t / 0.3); if (end.goal) { const j = BQ.calm ? 0 : Math.abs(Math.sin(end.t * 6)) * 0.12; for (const n in q) q[n][1] += j; q.handL = between(q.handL, [-0.42, 2.05 + j], k); q.handR = between(q.handR, [0.42, 2.05 + j], k); } else { q.handL = between(q.handL, [-0.17, 1.8], k); q.handR = between(q.handR, [0.17, 1.8], k); q.head[1] -= 0.05 * k; } }
      return [movePose(q, x, 0), z];
    }

    /* ---------- 8. One picture ---------- */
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
      if (!sizeOf()) return;
      const now = performance.now(), sec = now / 1000, G = X.view.game, colour = kick ? kick.colour : X.ring(G.players[G.turn]).split(":")[1]; c2.clearRect(0, 0, W, H); c2.drawImage(back, 0, 0, W, H);
      const run = kick ? (now - kick.at) / 1000 : 0, ev = kick && kick.ev, t = run - RUN, b = kick && t > 0 ? ballAt(ev, t) : { x: 0, y: E.BALL, z: 0 }, spin = kick && t > 0 ? Math.min(t, ev.seconds + 0.5) * 11 : 0.3, past = ev ? t - ev.seconds : -1;
      let push = null; if (ev && ev.result === "goal" && past > 0.05) { const s = past - 0.05; push = { x: ev.ball.x, y: ev.ball.y, size: Math.exp(-s * 3.2) * Math.cos(s * 13) * Math.min(1, s * 14) }; }
      const behind = b.z > FAR; if (behind && ev.result === "missed") ball(b, spin);
      net(push); if (behind && ev.result !== "missed") ball(b, spin);
      frame(); person(kick ? keeper(ev, t, sec) : stand(live || !BQ.calm ? sec : 0), FAR - 0.25, KEEPER); if (!behind && b.z > 1) ball(b, spin);
      if (b.z <= 1) ball(b, spin);
      const [q, z] = taker(run, past > 0.1 ? { t: past - 0.1, goal: ev.result === "goal" } : null);
      person(q, z, { shirt: colour, dark: "#1b1057", shorts: "#fff", socks: colour, skin: "#a86f4b", hair: "#2a1a12", number: "10" });
      if (live) controls(); else if (kick && run < RUN + ev.seconds) cross(ev.aim, true);   // the locked aim stays until the ball arrives
    }
    function cross(a, locked) {
      const p = P(a.x, a.y, FAR - 0.1), r = Math.max(13, unit * 0.36), col = locked ? "#6dffc4" : "#ffe14d";
      [[6, "#10163a"], [3, col]].forEach(([w, c]) => { c2.lineWidth = w; c2.strokeStyle = c; c2.lineCap = "round"; c2.beginPath(); c2.arc(p[0], p[1], r, 0, 7); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach((d) => { c2.moveTo(p[0] + d[0] * r * 0.55, p[1] + d[1] * r * 0.55); c2.lineTo(p[0] + d[0] * r * 1.45, p[1] + d[1] * r * 1.45); }); c2.stroke(); }); c2.fillStyle = "#e01b24"; c2.beginPath(); c2.arc(p[0], p[1], 3, 0, 7); c2.fill();
    }
    function controls() {   // the crosshair, the power meter and the time left
      const t = since(), on = t >= 0, now = Math.min(S.timeLimit, Math.max(0, t)), aimed = live.aimed !== null;
      if (on) cross(E.aimAt(live.start, aimed ? live.aimed : now), aimed);
      const power = on ? E.powerAt(live.powered !== null ? live.powered : now) : 0, w = Math.max(20, Math.min(30, unit * 0.5)), y1 = H - 16, y0 = Math.max(P(0, 0, FAR)[1] + 18, y1 - 300), x = Math.min(W - w - 14, W / 2 + unit * 6.6), y = (v) => y1 - (y1 - y0) * v / 100, zone = (a, b, c) => { c2.fillStyle = c; c2.fillRect(x, y(b), w, y(a) - y(b)); };
      c2.fillStyle = "rgba(16,22,58,.88)"; c2.fillRect(x - 5, y0 - 5, w + 10, y1 - y0 + 10); zone(0, S.power.weak, "#4d8df0"); zone(S.power.weak, S.power.strong, "#2fc56d"); zone(S.power.strong, 100, "#ef4b4b");
      c2.font = "700 12px Verdana, sans-serif"; c2.textAlign = "right"; c2.textBaseline = "middle"; [["Too hard", (S.power.strong + 100) / 2], ["Good", (S.power.weak + S.power.strong) / 2], ["Too soft", S.power.weak / 2]].forEach((l) => { const wide = c2.measureText(l[0]).width; c2.fillStyle = "rgba(16,22,58,.8)"; c2.fillRect(x - wide - 24, y(l[1]) - 9, wide + 8, 18); c2.fillStyle = "#fff"; c2.fillText(l[0], x - 20, y(l[1])); });
      if (on) { const p = y(power); c2.fillStyle = "#fff"; c2.strokeStyle = "#10163a"; c2.lineWidth = 2; c2.beginPath(); c2.rect(x - 6, p - 3.5, w + 12, 7); c2.fill(); c2.stroke(); c2.beginPath(); c2.moveTo(x - 6, p); c2.lineTo(x - 17, p - 8); c2.lineTo(x - 17, p + 8); c2.closePath(); c2.fill(); c2.stroke(); }
      const left = 1 - now / S.timeLimit, bw = Math.min(W - 24, 520), bx = (W - bw) / 2; c2.fillStyle = "rgba(16,22,58,.88)"; c2.fillRect(bx - 3, 7, bw + 6, 16); c2.fillStyle = left < 0.3 ? "#ff6b6b" : "#6dffc4"; c2.fillRect(bx, 10, bw * left, 10);
      const word = !on ? "Wait for the whistle" : t < 0.7 ? "GO!" : ""; if (word) { c2.font = "800 " + Math.max(18, unit * (on ? 0.9 : 0.5)) + "px Verdana, sans-serif"; c2.textAlign = "center"; const p = P(0, 0, 6); c2.lineWidth = 6; c2.strokeStyle = "#10163a"; c2.lineJoin = "round"; c2.strokeText(word, W / 2, p[1]); c2.fillStyle = "#ffe14d"; c2.fillText(word, W / 2, p[1]); }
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
