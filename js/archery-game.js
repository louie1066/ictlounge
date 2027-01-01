/* Archery Quiz, the game screen. js/snakes-game.js has the window, names, join codes, questions and connection. This file gives it the
   parts that are different (window.BoardKind), in the same way as js/penalty-game.js. The rules and the settings are in js/archery-engine.js.
   1. The scoreboard   2. Whose turn it is   3. Aiming and shooting   4. Showing the shot   5. The end card   6. One picture   7. Sounds */
(function () {
  "use strict";
  const BQ = window.BQ, E = window.ArcheryEngine, S = E.SETTINGS, esc = BQ.esc;
  const EARNED = 1100, GUST = 1500, LOOSE = 0.45, AFTER = 3600, SLOW = 1.5, LAST = 0.5, CRAWL = 0.32, LOOK = 0.8;   // EARNED: milliseconds for "Correct!". GUST: how long the wind is shown before the player can aim. LOOSE: seconds to draw the bow before the arrow goes. AFTER: how long the result stays. SLOW: the flight is shown this much slower than it is, so it can be followed
  // LAST, CRAWL: after this part of its flight, an arrow that will hit slows down smoothly to this part of its speed. LOOK: seconds before the camera moves back to show the crowd
  const WHY = { weak: "Too little power. The arrow dropped short.", low: "Too low.", strong: "Too much power. The arrow went over.", high: "Too high.", wide: "Wide of the target.", wind: "The wind blew it wide.", late: "Time ran out. The arrow slipped." };
  const WILD = { weak: "The arrow dropped short.", wide: "The arrow flew wide.", high: "The arrow flew over the target." };
  const points = (n) => BQ.plural(n, "point");

  function play(X) {
    const $ = (s) => X.stage.querySelector(s), art = window.ArcheryArt(E); art.changed = () => draw();
    let live = null, shot = null, nextTimer = 0, looping = false;   // live: a shot that is being aimed. shot: an arrow that is being shown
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
      live = shot = null; clearTimeout(nextTimer);
      X.screen("play", '<div class="ar-hud"></div><div class="pk-scene ar-scene"><canvas class="pk-pitch" data-pitch tabindex="0" role="application" aria-label="The target. The crosshair moves by itself. Tap, click or press Space to lock your aim, then again to shoot."></canvas><div class="ar-wind" data-wind hidden></div><p class="ar-tap" data-tap aria-hidden="true" hidden></p><div data-ready></div><div data-result></div><div data-over></div></div>' +
        '<div class="ar-foot"><p class="pk-note" data-note></p><button type="button" class="visually-hidden" tabindex="-1" data-act hidden>Lock aim</button></div>');
      X.shown = { seq: X.view.seq, pos: [] };
      const c = $("[data-pitch]"), act = $("[data-act]");
      c.addEventListener("pointerdown", (e) => { if (e.button) return; BQ.sound.wake(); if (!ready()) return; e.preventDefault(); c.focus({ preventScroll: true }); press(); });   // a tap anywhere on the picture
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
      wind(null); tapper("");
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
      live = { seq: X.view.seq, mine: mine, wind: s.wind, aim: { x: 0, y: 0 }, start: Math.random() * 99, t: 0, began: now, opens: now + gust, ends: now + gust + Math.max(2000, left), locked: 0, drawn: null, sent: 0, last: now, open: false };
      shot = null; $("[data-result]").innerHTML = ""; wind(s.wind, true); BQ.sound.play("gust"); BQ.sound.play("murmur", S.timeLimit + 2);
      const act = $("[data-act]"); act.hidden = !mine; act.disabled = true; act.textContent = "Lock aim"; tapper("");
      X.note(mine ? "Look at the wind first." : "Waiting for " + p.name + " to shoot.");
      if (mine && !asking()) $("[data-pitch]").focus({ preventScroll: true });
      loop(); const id = setInterval(() => { if (!live || !X.box) return clearInterval(id); clock(); }, 100);   // keeps the time limit going when the picture is not being drawn
    }
    function clock() {
      if (!live || !X.box) return;
      const now = performance.now(), gone = now - live.last; live.last = now;
      if (!X.driver.online && asking()) { live.opens += gone; live.ends += gone; if (live.locked) live.locked += gone; }   // one screen: the game waits while "End the game?" is open
      if (!live.open && now >= live.opens) {
        live.open = true; wind(live.wind); if (live.mine) { $("[data-pitch]").classList.add("is-live"); $("[data-act]").disabled = false; X.note("The crosshair moves by itself. Tap when it is in the right place for the wind."); tapper("Tap to aim"); }
      }
      if (live.open && live.mine && !live.locked && live.drawn === null && !asking()) { live.t += gone / 1000; live.aim = E.sweepAt(live.t, live.start); }   // the crosshair sweeps across the target
      if (live.mine && now >= live.ends && live.drawn === null) live.drawn = -1;   // too late
      if (live.mine && live.drawn !== null && now - live.sent > 1500) { live.sent = now; if (live.drawn < 0) X.driver.shoot(null, null); else X.driver.shoot(live.aim, live.drawn); }   // sent again if the connection has dropped
      if (!live) return;
      if (!live.mine && now > live.ends + 10000 && now - live.sent > 3000) { live.sent = now; X.driver.late(); }   // the player has gone: the server takes the shot
    }
    const ready = () => live && live.mine && live.open && live.drawn === null && !asking();
    function press() {   // once to lock the aim and start the power meter, and once more to shoot
      if (!ready()) return;
      if (!live.locked) { live.locked = performance.now(); BQ.sound.play("pull"); $("[data-act]").textContent = "Shoot!"; X.note("Aim locked. Tap again when the power is on green."); tapper("Tap to shoot"); return; }
      if (performance.now() - live.locked < 180) return;   // one tap that bounced
      live.drawn = (performance.now() - live.locked) / 1000; $("[data-act]").disabled = true; tapper(""); clock();
    }
    const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
    function tapper(text) { const el = $("[data-tap]"); if (el) { el.hidden = !text; el.textContent = text; } }   // the words at the bottom of the picture
    function key(e) {
      if (!ready() || e.target.closest(".bq-top, [data-act]")) return;
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); if (!e.repeat) { BQ.sound.wake(); press(); } }
    }

    /* ---------- 4. Showing the shot ---------- */
    // s: a shot from js/archery-engine.js. Shows the archer letting go, the flight and the landing. Gives false if the screen has changed meanwhile.
    // How long an arrow is in the air on the screen, and how far through its flight it is after t seconds.
    const slowed = (s) => s.points && !BQ.calm, EASING = 2 * (1 - LAST) / (1 + CRAWL), airtime = (s) => s.seconds * SLOW * (slowed(s) ? LAST + EASING : s.stop);
    const flown = (s, t) => { const q = t / (s.seconds * SLOW), d = Math.min(EASING, q - LAST); return clamp(slowed(s) && d > 0 ? LAST + d - (1 - CRAWL) * d * d / (2 * EASING) : q, 0, s.stop); };
    // What the crowd thinks of it
    const feeling = (s) => (s.points === 40 ? "wild" : s.points === 20 ? "cheer" : s.points ? "clap" : Math.hypot(s.land.x, s.land.y) < 1 && s.why !== "late" ? "ooh" : "aww"), CRY = { wild: ["wow"], cheer: ["cheer"], clap: ["applause", 0.9], ooh: ["ooh"], aww: ["aww"] };
    async function fly(s, who) {
      const was = live; live = null; tapper(""); $("[data-act]").hidden = true; $("[data-pitch]").classList.remove("is-live"); $("[data-ready]").innerHTML = "";
      const own = was && was.mine && was.drawn !== null && was.drawn >= 0;   // this player has just drawn the bow, so the arrow goes at once
      const me = shot = { s: s, who: who, at: performance.now() - (own ? LOOSE * 1000 : 0), colour: X.ring(X.view.game.players[who]).split(":")[1] }, next = async (ms) => { await X.wait(ms); return X.box && shot === me; };
      loop(); if (!own) { BQ.sound.play("pull"); if (!await next(LOOSE * 1000)) return false; }
      BQ.sound.play("twang"); BQ.sound.play("hush"); if (!await next(airtime(s) * 1000)) return false;
      if (s.points) { BQ.sound.play("thud"); if (navigator.vibrate) try { navigator.vibrate(s.points === 40 ? [40, 50, 90] : 40); } catch (x) { /* not allowed here */ } } else if (s.stop < 2.19) BQ.sound.play("turf");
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
      BQ.sound.play(...CRY[feeling(ev)]); if (ev.points === 40) BQ.confetti(X.box, 40);
      await X.wait(AFTER); if (!X.box) return;
      $("[data-result]").innerHTML = ""; shot = null; wind(null); draw();
      if (G.phase === "end") card(false);
    }
    // After a wrong answer: the player has no control. The arrow in ev.wild always misses, and it is the same on every screen.
    // js/snakes-game.js calls this when the answer card closes.
    async function fluffed(ev) {
      const p = X.view.game.players[ev.who]; if (document.hidden || !$("[data-pitch]") || !p) return;
      hud(ev.who); X.note(p.name + ": wrong answer, so the arrow misses."); if (!await fly(ev.wild, ev.who)) return;
      banner("is-missed", "MISSED! 0", "Wrong answer. " + WILD[ev.wild.why] + " " + p.name + "'s total: " + p.points); BQ.sound.play("aww"); X.note(p.name + ": 0 points. Total: " + p.points + ".");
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
      const now = performance.now(), sec = BQ.calm ? 0 : now / 1000, G = X.view.game, s = shot && shot.s, t = shot ? (now - shot.at) / 1000 - LOOSE : 0, colour = shot ? shot.colour : X.ring(G.players[Math.min(G.turn, G.players.length - 1)]).split(":")[1];
      const u = s ? flown(s, t) : 0, landed = s ? t - airtime(s) : -1, breeze = s ? s.wind : live ? live.wind : 2, over = s && s.stop >= 2.19, ease = (v) => v * v * (3 - 2 * v);
      // The bow is not in the same place on every screen, so the path starts at the bow that is drawn and joins the real path by the time it lands.
      // It also leaves in exactly the direction that the bow points.
      const end = s ? Math.min(1, s.stop) : 1, hand = s && art.hand(s.aim), raw = (v) => { const p = E.flightAt(s, v), k = Math.pow(Math.max(0, 1 - v / end), 1.5); p.x += (hand.x - E.START.x) * k; p.y += (hand.y - E.START.y) * k; return p; };
      let dip = 0; if (s) { const a = art.P(raw(0)), b = art.P(raw(0.01)); dip = Math.max(0, (a[1] - b[1] - (b[0] - a[0]) * Math.tan(art.tilt(s.aim))) / a[2] / 0.01); }
      const path = (v) => { const p = raw(v); p.y -= dip * v * Math.pow(Math.max(0, 1 - v / end), 2); return p; }, tip = s && path(u);
      // The camera leaves the archer and moves in on the place where the arrow lands. It jolts when the arrow hits.
      const close = s && !over && !BQ.calm ? ease(clamp((u / s.stop - 0.22) / 0.7, 0, 1)) : 0, hit = landed > 0 && s.points && !BQ.calm, jolt = hit ? Math.exp(-landed * 11) * 7 : 0;
      if (close) { const to = s.points ? art.middle() : art.P(path(s.stop)), from = art.P(tip), back = ease(clamp((landed - LOOK) / 0.9, 0, 1)), near = s.points ? art.close() : 2.8, zoom = near + (Math.min(near, art.wide()) - near) * back; art.camera(1 + (zoom - 1) * close + (hit ? Math.exp(-landed * 8) * 0.12 : 0), [from[0] + (to[0] - from[0]) * close, from[1] + (to[1] - from[1]) * close], [Math.sin(landed * 95) * jolt, Math.cos(landed * 80) * jolt]); } else art.camera(1);
      art.background(); art.crowd(sec, landed >= 0 ? feeling(s) : "idle", Math.max(0, landed), s && s.points); art.flag(breeze, sec);
      const arrow = () => {
        if (t <= 0 || landed >= 0 && over) return;
        // The feathers keep it pointing the way it is moving. It wags from side to side at first, and that dies away.
        const a = art.P(path(Math.max(0.006, u))), b = art.P(path(Math.max(0, u - 0.006))), way = Math.atan2(a[1] - b[1], a[0] - b[0]), calm = BQ.calm, look = { colour: shot.colour, spin: u * 30 };
        if (landed < 0) {
          look.edge = 1 - close; look.flex = calm ? 0 : Math.sin(t * 58) * 0.1 * Math.exp(-t * 5); if (!calm) look.trail = [0.14, 0.12, 0.1, 0.08, 0.06, 0.04, 0.02, 0].map((d) => path(Math.max(0, u - d)));
          art.shade(tip); art.arrow(tip, way + (calm ? 0 : Math.sin(t * 24) * 0.09 * Math.exp(-t * 3.2)), 0.72 - 0.3 * ease(clamp(u / end, 0, 1)), look); return;
        }
        // It goes in deeper as it stops, and the tail shakes, fast and then slower.
        const sink = 1 - Math.pow(1 - clamp(landed / 0.09, 0, 1), 3), shake = calm ? 0 : Math.exp(-landed * 4.2) * Math.sin(landed * 92 - landed * landed * 14); look.hole = s.points > 0; look.flex = shake * 0.13; look.spin = s.stop * 30;
        art.arrow(tip, way + shake * 0.07, 0.42 - (s.points ? 0.13 : 0.08) * sink, look); if (!calm) art.burst(tip, landed, s.points === 40 ? "gold" : s.points ? "straw" : "grass");
      };
      const behind = s && u > 1; if (behind) arrow(); art.rocked(hit ? Math.exp(-landed * 4.5) * Math.sin(landed * 21) * 0.035 : 0, () => { art.target(landed >= 0 && s.points ? s.ring : -1); if (s && !behind && landed >= 0) arrow(); }); if (s && !behind && landed < 0) arrow();
      if (sec && !close) art.breeze(breeze, sec);
      const turn = s ? s.aim : live ? live.aim : { x: 0, y: 0 }, pull = s ? (t < 0 ? 1 + Math.min(0, t / LOOSE + 0.35) : 0) : live && live.locked ? 0.35 + 0.65 * E.powerAt((now - live.locked) / 1000) / 100 : 0;
      art.archer({ aim: turn, draw: pull, raise: s ? 1 : live ? ease(clamp((now - live.began) / 700, 0, 1)) : 0, armed: s ? t < 0 : !!live, loose: s && t >= 0 ? t : -1, colour: colour, look: shot ? shot.who : G.turn, t: sec, fade: clamp(close * 1.6, 0, 1) });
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
    pull: () => { [0, 0.1, 0.19, 0.27, 0.34].forEach((t, i) => { noise(t, 0.05, 0.12, 500 + i * 90, 380); note(38 + i * 2, t, 0.06, "sawtooth", 0.03); }); },
    twang: () => { noise(0, 0.03, 0.6, 4000, 1200); note(50, 0, 0.3, "triangle", 0.45, 36); note(69, 0, 0.14, "sawtooth", 0.07, 57); for (let i = 0; i < 6; i++) note(45, 0.05 + i * 0.045, 0.04, "triangle", 0.16 / (i + 1)); noise(0.04, 0.9, 0.24, 3600, 500); },   // snap, twang, hum and whoosh
    thud: () => { noise(0, 0.03, 0.8, 3200, 700); note(45, 0, 0.22, "sine", 0.75, 26); noise(0.01, 0.12, 0.45, 900, 180); for (let i = 0; i < 9; i++) note(62 - (i % 2) * 2, 0.05 + i * 0.04, 0.035, "triangle", 0.13 * Math.exp(-i * 0.35)); noise(0.1, 0.35, 0.06, 2600, 1400); },   // crack, thump, then the shaft shaking
    turf: () => { note(38, 0, 0.14, "sine", 0.45, 28); noise(0, 0.12, 0.35, 600, 150); for (let i = 0; i < 5; i++) note(55, 0.05 + i * 0.045, 0.035, "triangle", 0.07 / (i + 1)); }
  }, {});

  window.BoardKind = { id: "archery", name: "Archery Quiz", logo: "Archery <b>Quiz</b>", seat: "computelounge-archery", players: 4, plain: true, full: "All the players have already joined.", join: "/archery", engine: E, quiet: true, first: "Your first question is coming.", home: "./#classroom-and-revision-tools", play: play };
})();
