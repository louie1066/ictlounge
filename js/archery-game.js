/* Archery Quiz, the game screen. js/snakes-game.js has the window, names, join codes, questions and connection. This file gives it the
   parts that are different (window.BoardKind), in the same way as js/penalty-game.js. The rules and the settings are in js/archery-engine.js.
   1. The scoreboard   2. Whose turn it is   3. Aiming and shooting   4. Showing the shot   5. The end card   6. One picture   7. Sounds */
(function () {
  "use strict";
  const BQ = window.BQ, E = window.ArcheryEngine, S = E.SETTINGS, esc = BQ.esc;
  const EARNED = 1100, GUST = 1500, LOOSE = 0.8, AFTER = 3600, SLOW = 2, PUSH = 0.1, LOOK = 1, RIDE = 15;   // EARNED: milliseconds for "Correct!". GUST: how long the wind is shown before the player can aim. LOOSE: seconds to raise and draw the bow before the arrow goes, when the player has not just done it. AFTER: how long the result stays. SLOW: the flight is shown this much slower than it is, so it can be followed
  // RIDE: how many metres behind the arrow the camera flies. PUSH: seconds that the string pushes it. LOOK: seconds before the camera moves back to show the crowd
  const WHY = { weak: "Too little power. The arrow dropped short.", low: "Too low.", strong: "Too much power. The arrow went over.", high: "Too high.", wide: "Wide of the target.", wind: "The wind blew it wide.", late: "Time ran out. The arrow slipped." };
  const WILD = { weak: "The arrow dropped short.", wide: "The arrow flew wide.", high: "The arrow flew over the target." };
  const points = (n) => BQ.plural(n, "point");

  function play(X) {
    const $ = (s) => X.stage.querySelector(s), art = window.ArcheryArt(E); art.changed = () => draw();
    let live = null, shot = null, nextTimer = 0, looping = false;   // live: a shot that is being aimed. shot: an arrow that is being shown
    const asking = () => !!X.box.querySelector(".bq-ask");   // "End the game?" is open

    const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

    /* ---------- 1. The scoreboard ---------- */
    // turn: the player whose arrow is on screen. Left out, it is the player whose turn it is now. hide: leave out the newest score until the arrow has landed.
    function hud(turn, hide) {
      const G = X.view.game, end = G.phase === "end" && turn === undefined, at = turn === undefined ? G.turn : turn, p = G.players[at], h = $(".ar-hud"); if (!h) return;
      h.dataset.n = G.players.length; h.style.setProperty("--n", G.players.length); h.style.setProperty("--each", Math.min(15, G.each));
      h.innerHTML = '<p class="pk-count">Question <b>' + Math.min(G.each, p.marks.length + (turn === undefined && !end ? 1 : 0)) + " of " + G.each + "</b></p>" + '<ul class="ar-side">' + G.players.map((x, i) => {
        const now = i === at && !end, marks = hide && i === at ? x.marks.slice(0, -1) : x.marks, room = Math.min(15, G.each), from = Math.max(0, Math.min(G.each - room, marks.length - room + 3)),   // a long game shows 15 boxes at a time
          total = marks.reduce((t, m) => t + Math.max(0, m), 0);
        return '<li class="pk-side' + (now ? " is-turn" : "") + '" style="' + X.ring(x) + '"' + (now ? ' aria-current="true"' : "") + "><b>" + esc(x.name) + "<small>" + (now ? (G.players.length < 2 ? "Playing" : X.view.me === i ? "Your turn" : "Playing now") : "") + '</small></b><span class="pk-goals">' + total + '<span class="visually-hidden"> points</span></span>' +
          '<ol class="ar-marks" aria-label="Shots">' + Array.from({ length: room }, (_, n) => { const k = from + n, m = marks[k]; return '<li class="' + (m === undefined ? (now && turn === undefined && k === marks.length ? "is-now" : "") : m < 0 ? "is-none" : "is-" + m) + '">' + (m === undefined ? "" : m < 0 ? '<span aria-hidden="true">&#8211;</span><span class="visually-hidden">Wrong answer</span>' : m) + "</li>"; }).join("") + "</ol></li>";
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
    const BLOWS = ["from behind", "away, to the right", "to the right", "towards you, right", "head-on", "towards you, left", "to the left", "away, to the left"];
    function wind(w, big) {   // the wind card: an arrow that points the way the wind blows (up is towards the target), and its strength
      const el = $("[data-wind]"); if (!el) return; el.hidden = !w; if (!w) return;
      el.classList.toggle("is-big", !!big); el.dataset.value = w.speed; el.dataset.dir = w.dir;
      el.innerHTML = "<span>Wind</span>" + (w.speed ? '<svg viewBox="0 0 48 48" aria-hidden="true"><path transform="rotate(' + (w.dir - 90) + ' 24 24)" d="M5 20h20v-7l18 11-18 11v-7H5z"/></svg><b>' + w.speed + "</b><small>" + BLOWS[w.dir / 45] + "</small>" : "<small>No wind</small>");
    }

    /* ---------- 3. Aiming and shooting ---------- */
    function begin() {
      const G = X.view.game, s = G.shot, p = G.players[G.turn], mine = X.mine(), now = performance.now(), gust = GUST;
      const left = X.driver.online ? Math.min(S.timeLimit * 1000, s.until - X.view.now - (now - X.view.got) - gust) : S.timeLimit * 1000;   // less after a reload in the middle of a shot
      live = { seq: X.view.seq, mine: mine, wind: s.wind, aim: { x: 0, y: 0 }, start: Math.random() * 99, t: 0, began: now, opens: now + gust, ends: now + gust + Math.max(2000, left), locked: 0, drawn: null, sent: 0, last: now, open: false };
      shot = null; $("[data-result]").innerHTML = ""; wind(s.wind, true); if (s.wind.speed) BQ.sound.play("gust"); BQ.sound.play("murmur", S.timeLimit + 2);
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
    function tapper(text) { const el = $("[data-tap]"); if (el) { el.hidden = !text; el.textContent = text; } }   // the words at the bottom of the picture
    function key(e) {
      if (!ready() || e.target.closest(".bq-top, [data-act]")) return;
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); if (!e.repeat) { BQ.sound.wake(); press(); } }
    }

    /* ---------- 4. Showing the shot ---------- */
    // s: a shot from js/archery-engine.js. Shows the archer letting go, the flight and the landing. Gives false if the screen has changed meanwhile.
    // How long a shot takes on the screen, and how far through its flight the arrow is t seconds after the fingers let go.
    const airtime = (s) => PUSH + s.seconds * SLOW * s.stop;   // from the fingers letting go to the landing
    // It shoots away fast, hangs for a moment at the top, and is fast again when it hits. PACE has how far it has got at 200 moments, 0 to 1.
    const PACE = [0]; for (let i = 1; i <= 200; i++) { const q = (i - 0.5) / 200, w = Math.max(0, (q - 0.5) / 0.5); PACE.push(PACE[i - 1] + 0.62 + 1.5 * Math.exp(-q * 8) + 0.8 * w * w * (3 - 2 * w)); }
    const flown = (s, t) => { const q = clamp((t - PUSH) / (airtime(s) - PUSH), 0, 1); if (BQ.calm) return s.stop * q; const i = Math.min(199, Math.floor(q * 200)); return s.stop * (PACE[i] + (PACE[i + 1] - PACE[i]) * (q * 200 - i)) / PACE[200]; };
    // What the crowd thinks of it
    const feeling = (s) => (s.points === 40 ? "wild" : s.points === 20 ? "cheer" : s.points ? "clap" : Math.hypot(s.land.x, s.land.y) < 1 && s.why !== "late" ? "ooh" : "aww"), CRY = { wild: ["wow"], cheer: ["cheer"], clap: ["applause", 0.9], ooh: ["ooh"], aww: ["aww"] };
    async function fly(s, who) {
      const was = live; live = null; tapper(""); $("[data-act]").hidden = true; $("[data-pitch]").classList.remove("is-live"); $("[data-ready]").innerHTML = "";
      const own = was && was.mine && was.drawn !== null && was.drawn >= 0;   // this player has just drawn the bow, so the arrow goes at once
      const me = shot = { s: s, who: who, at: performance.now() - (own ? LOOSE * 1000 : 0), own: own, colour: X.ring(X.view.game.players[who]).split(":")[1] }, next = async (ms) => { await X.wait(ms); return X.box && shot === me; };
      loop(); if (!own) { BQ.sound.play("pull"); if (!await next(LOOSE * 1000)) return false; }
      BQ.sound.play("twang"); BQ.sound.play("hush"); BQ.sound.play("flight", airtime(s)); if (own && navigator.vibrate) try { navigator.vibrate(18); } catch (x) { /* not allowed here */ } if (!await next(airtime(s) * 1000)) return false;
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
      setTimeout(() => { if (X.box) BQ.sound.play(...CRY[feeling(ev)]); }, 150);   // the crowd needs a moment to see it if (ev.points === 40) BQ.confetti(X.box, 40);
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
    let clockface = 0;   // the time of the frame that is being drawn. Even steps make smooth movement
    function draw() {
      if (!X.box || !X.view || !X.view.game) return; art.check(performance.now()); if (!art.size($("[data-pitch]"))) return;
      const now = clockface || performance.now(), sec = BQ.calm ? 0 : now / 1000, G = X.view.game, s = shot && shot.s, t = shot ? (now - shot.at) / 1000 - LOOSE : 0, colour = shot ? shot.colour : X.ring(G.players[Math.min(G.turn, G.players.length - 1)]).split(":")[1];
      const u = s ? flown(s, t) : 0, landed = s ? t - airtime(s) : -1, breeze = s ? s.wind : live ? live.wind : { speed: 2, dir: 90 }, over = s && s.stop >= 2.19, ease = (v) => v * v * (3 - 2 * v);
      art.home();
      // The bow is not in the same place on every screen, so the path starts at the bow that is drawn and joins the real path by the time it lands.
      // It also leaves in exactly the direction that the bow points.
      const end = s ? Math.min(1, s.stop) : 1, hand = s && art.hand(s.aim), raw = (v) => { const p = E.flightAt(s, v), k = Math.pow(Math.max(0, 1 - v / end), 1.5); p.x += (hand.x - E.START.x) * k; p.y += (hand.y - E.START.y) * k; return p; };
      let dip = 0; if (s) { const a = art.P(raw(0)), b = art.P(raw(0.01)); dip = Math.max(0, (a[1] - b[1] - (b[0] - a[0]) * Math.tan(art.tilt(s.aim))) / a[2] / 0.01); }
      const path = (v) => { const p = raw(v); p.y -= dip * v * Math.pow(Math.max(0, 1 - v / end), 2); return p; }, tip = s && path(u);
      // The camera flies down the range behind the arrow. It starts at home, catches up, rides behind it, and stops just before it lands.
      const v = s ? u / s.stop : 0, chase = s && !over && !BQ.calm && t > PUSH, hit = landed > 0 && s.points && !BQ.calm, smooth = (x) => { x = clamp(x, 0, 1); return x * x * x * (x * (x * 6 - 15) + 10); }, close = chase ? smooth((v - 0.02) / 0.34) : 0;
      const jolt = hit ? Math.exp(-landed * 9) * 11 : 0, kick = s && t > 0 && !BQ.calm ? Math.exp(-t * 16) * 5 : 0, shake = [Math.sin(landed * 88) * jolt - Math.cos(t * 70) * kick, Math.cos(landed * 73) * jolt + Math.sin(t * 90) * kick * 0.5]; let spot = null, move = [0, 0];
      if (chase) {
        const W = art.W, H = art.H, to = s.points ? { x: 0, y: 0, z: E.FAR } : path(s.stop), home = art.middle(), near = s.points ? art.close() : Math.min(5.1, art.close()), far = Math.min(near, art.wide()), back = smooth((landed - LOOK) / 1.1);
        const rest = s.points ? art.zoomed(near) : Math.min(art.ride(to.z, 24), art.zoomed(near)), ride = art.ride(tip.z, RIDE), ended = smooth((v - 0.62) / 0.3), up = tip.y + 0.35 - home.up, seen = s.points ? [W / 2, Math.max(home[1], H * 0.57)] : [W / 2, H * 0.52], last = s.points ? [W / 2, home[1]] : [W / 2, H * 0.5];
        // soft: the smaller of the two, with a gentle bend where they meet, so the camera slows down and does not stop dead
        const soft = rest - 2.5 * Math.log(1 + Math.exp((rest - ride) / 2.5)), zoom = Math.pow(near, 1 - back) * Math.pow(far, back) * (1 + (hit ? Math.exp(-landed * 7) * Math.cos(landed * 26) * 0.1 : 0));
        const still = landed < 0 ? 0 : 1 - Math.exp(-landed * 14), on = landed < 0 ? close * soft : s.points ? soft + (art.zoomed(zoom) - soft) * still : soft + (rest + (art.zoomed(far) - rest) * back - soft) * still;
        const cam = { go: on, x: tip.x * close * (1 - ended), y: home.up + (up + Math.sqrt(up * up + 0.05)) / 2 * close * (1 - ended) };
        // First the far end of the range slides to the middle of the screen. By the end the landing place is where it should be.
        art.fly(cam, move); const mark = art.P(to), place = [0, 1].map((i) => seen[i] + (last[i] - seen[i]) * back - mark[i]), mid = [W / 2 - home[0], H * 0.4 - home.hor];
        move = [0, 1].map((i) => (mid[i] + (place[i] - mid[i]) * ended) * close + shake[i]); art.fly(cam, move); const p = art.P(tip); spot = [p[0] + move[0], p[1] + move[1]];
      } else art.camera(1 + kick * 0.007, [art.W / 2, art.H / 2], shake);
      if (!s) art.waiting(sec); else { art.background(); art.crowd(sec, landed >= 0 ? feeling(s) : "idle", Math.max(0, landed), s && s.points); }
      art.dim(chase && landed < 0 ? Math.sin(Math.PI * clamp(v * 1.02, 0, 1)) : 0);
      const arrow = () => {
        if (t <= PUSH || landed >= 0 && over) return;   // until then it is on the string, and the archer's picture has it
        // The feathers keep it pointing the way it is moving. It wags from side to side at first, and that dies away.
        const a = art.P(path(Math.max(0.006, u))), b = art.P(path(Math.max(0, u - 0.006))), seen = Math.atan2(a[1] - b[1], a[0] - b[0]), way = landed < 0 || s.points ? seen : shot.way === undefined ? (shot.way = seen) : shot.way, calm = BQ.calm, gone = t - PUSH, size = art.length(tip, v), look = { colour: shot.colour, spin: u * 30 };
        if (landed < 0) {
          look.edge = 1 - close; look.flex = calm ? 0 : Math.sin(gone * 52) * 0.085 * Math.exp(-gone * 5.5); if (!calm) look.trail = Array.from({ length: 15 }, (_, i) => path(Math.max(0, u - Math.min(0.15, art.gap(tip.z) * 0.6 / E.FAR) * (1 - i / 14))));
          art.shade(tip); art.arrow(tip, way + (calm ? 0 : Math.sin(gone * 21) * 0.06 * Math.exp(-gone * 3.6)), size, look); return;
        }
        // It goes in deeper as it stops, and the tail shakes, fast and then slower.
        const sink = 1 - Math.pow(1 - clamp(landed / 0.09, 0, 1), 3), shake = calm ? 0 : Math.exp(-landed * 4.2) * Math.sin(landed * 92 - landed * landed * 14); look.hole = s.points > 0; look.flex = shake * 0.13; look.spin = s.stop * 30;
        art.arrow(tip, way + shake * 0.07, size * (1 - (s.points ? 0.3 : 0.2) * sink), look); if (!calm) art.burst(tip, landed, s.points === 40 ? "gold" : s.points ? "straw" : "grass");
      };
      const behind = s && u > 1; if (behind) arrow(); art.targetView(() => art.rocked(hit ? Math.exp(-landed * 4) * Math.sin(landed * 19) * 0.05 : 0, () => { art.target(landed >= 0 && s.points ? s.ring : -1); if (s && !behind && landed >= 0 && s.points) arrow(); })); if (s && !behind && landed >= 0 && !s.points) arrow(); if (s && !behind && landed < 0) arrow();
      if (sec && !s) art.breeze(breeze, sec);
      const turn = s ? s.aim : live ? live.aim : { x: 0, y: 0 }, full = (power) => (power <= S.power.ideal ? 0.05 + 0.95 * power / S.power.ideal : 1 + 0.22 * (power - S.power.ideal) / (100 - S.power.ideal)), push = s ? clamp(t / PUSH, 0, 1) : 0, set = s && !shot.own ? clamp((t + LOOSE) / 0.4, 0, 1) : 1;   // full: how far the string is pulled back for a power. No power is hardly at all, the ideal power is to the chin, and more power is past it
      const power = live && live.locked ? E.powerAt(live.drawn > 0 ? live.drawn : (now - live.locked) / 1000) : 0;   // it stays where it was once the player has shot
      const pull = s ? (t < 0 ? 0.05 + (full(s.power) - 0.05) * ease(clamp((t + LOOSE - 0.25) / 0.5, 0, 1)) : full(s.power) * (1 - Math.pow(push, 1.9))) : live ? full(power) : 0;
      art.archerView(() => art.archer({ aim: turn, draw: pull, reach: s ? full(s.power) : pull, raise: s ? ease(set) : live ? ease(clamp((now - live.began) / 700, 0, 1)) : 0, armed: s ? t < PUSH : !!live, let: s && t >= 0 ? t : -1, loose: s && t >= PUSH ? t - PUSH : -1, colour: colour, look: shot ? shot.who : G.turn, t: sec, fade: clamp((close - 0.12) * 3, 0, 1) }));
      art.camera(1); windPlace();
      if (spot && landed < 0) art.rush(move, Math.sin(Math.PI * clamp(v * 1.05, 0, 1)), t); if (hit) art.score(spot, "+" + s.points, landed - 0.06, s.points === 40);
      if (live && live.open && live.mine) { art.cross(live.aim, !!live.locked); art.meter(power, !!live.locked, S.power.ideal, S.power.good); }
      if (live && live.open) art.time((live.ends - now) / (S.timeLimit * 1000));
    }
    function windPlace() {   // on a wide screen the wind card sits next to the scope, not far away in the corner
      const el = $("[data-wind]"); if (!el || el.hidden) return; const end = art.beside(), left = end ? Math.max(10, Math.round($("[data-pitch]").offsetLeft + end - el.offsetWidth)) + "px" : "";
      if (el.style.getPropertyValue("--left") !== left) el.style.setProperty("--left", left);
    }
    function loop() {   // draws again and again while something is moving
      if (looping) return; looping = true;
      let before = 0, slow = 0;
      const step = (time) => {
        if (!X.box || !X.view || !$("[data-pitch]") || (!live && !shot)) { looping = false; return; }
        if (before && time - before < 200) slow += time - before > 27 ? 1 : slow > 0 ? -0.5 : 0; before = time; if (slow > 24 && !shot) { slow = art.lighter() ? 0 : -1e9; }   // fewer than 37 pictures a second: make each one lighter, but not in the middle of a shot
        clock(); clockface = time; if (X.box && X.view) draw(); clockface = 0; requestAnimationFrame(step);
      };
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
    twang: () => { noise(0, 0.035, 0.9, 4200, 900); note(33, 0, 0.12, "sine", 0.5, 24); note(50, 0, 0.3, "triangle", 0.45, 36); note(69, 0, 0.14, "sawtooth", 0.07, 57); for (let i = 0; i < 6; i++) note(45, 0.05 + i * 0.045, 0.04, "triangle", 0.16 / (i + 1)); },   // snap, thump, twang and hum
    thud: () => { noise(0, 0.025, 1, 3800, 800); note(45, 0, 0.26, "sine", 1, 23); note(57, 0, 0.07, "square", 0.16, 40); noise(0.01, 0.12, 0.45, 900, 180); for (let i = 0; i < 9; i++) note(62 - (i % 2) * 2, 0.05 + i * 0.04, 0.035, "triangle", 0.13 * Math.exp(-i * 0.35)); noise(0.1, 0.35, 0.06, 2600, 1400); },   // crack, thump, then the shaft shaking
    turf: () => { note(38, 0, 0.14, "sine", 0.45, 28); noise(0, 0.12, 0.35, 600, 150); for (let i = 0; i < 5; i++) note(55, 0.05 + i * 0.045, 0.035, "triangle", 0.07 / (i + 1)); }
  }, {});

  /* ---------- The underwater scene behind the name entry and the final results (css/archery.css shows it only there) ---------- */
  const fish = (colour) => '<svg viewBox="0 0 60 32" aria-hidden="true"><path fill="' + colour + '" d="M2 5l14 9C22 5 34 2 44 6c7 2.600 12 7 14 10-2 3-7 7.400-14 10-10 4-22 1-28-8L2 27l4-11z"/><circle cx="47" cy="13" r="2.600" fill="#06263f"/></svg>';
  const bed = () => {
    let d = '<svg viewBox="0 0 1200 220" preserveAspectRatio="xMidYMax slice" aria-hidden="true">';
    [[40, 150, "#1f9d6b"], [95, 100, "#37b679"], [150, 125, "#177f5a"], [330, 70, "#1f9d6b"], [860, 80, "#37b679"], [1040, 140, "#1f9d6b"], [1100, 180, "#177f5a"], [1160, 110, "#37b679"]].forEach(([x, h, c]) => {
      d += '<path class="bq-weed" fill="none" stroke="' + c + '" stroke-width="13" stroke-linecap="round" d="M' + x + " 220q-22 " + -h / 4 + " 0 " + -h / 2 + "t0 " + -h / 2 + '"/>';
    });
    [[235, "#ff6f8b"], [960, "#ff9f45"]].forEach(([x, c]) => { d += '<path fill="none" stroke="' + c + '" stroke-width="12" stroke-linecap="round" d="M' + x + " 215v-60m0 35l-28-26v-22m28 30l30-24v-28m-30 20v-24\"/>"; });
    return d + '<path fill="#d8b878" d="M0 220v-34q150-26 300-6t300 4t300-8t300 10v34z"/><path fill="#c29d5c" d="M0 220v-14q200-18 420 0t420-4t360 2v16z"/></svg>';
  };
  const sea = (box) => {
    const sea = document.createElement("div"); sea.className = "bq-sea"; sea.setAttribute("aria-hidden", "true");
    const any = (a, b) => (a + Math.random() * (b - a)).toFixed(1);
    sea.innerHTML = '<i class="bq-rays"></i><div class="bq-shark"><img src="../images/archery-shark.webp" alt="" width="780" height="490"><img class="bq-bite" src="../images/archery-shark-open.webp" alt="" width="780" height="490"></div><div class="bq-diver"><svg viewBox="0 0 200 150" aria-hidden="true"><g class="bq-leg"><path fill="none" stroke="#141c26" stroke-width="13" stroke-linecap="round" d="M90 76L74 40"/><path fill="#f2b705" d="M68 44L50 10C58 2 70 0 78 6L82 38Z"/><path stroke="#a97c00" stroke-width="2" d="M60 10L72 40M70 8L77 38"/></g><g transform="matrix(-1 0 0 1 200 0)"><g class="bq-leg"><path fill="none" stroke="#141c26" stroke-width="13" stroke-linecap="round" d="M90 76L74 40"/><path fill="#f2b705" d="M68 44L50 10C58 2 70 0 78 6L82 38Z"/><path stroke="#a97c00" stroke-width="2" d="M60 10L72 40M70 8L77 38"/></g></g><rect x="84" y="38" width="32" height="44" rx="14" fill="#c9d2d8"/><rect x="95" y="30" width="10" height="12" rx="3" fill="#6b7780"/><path fill="#1b2430" d="M62 88C66 70 82 64 100 64C118 64 134 70 138 88C134 108 120 118 100 118C80 118 66 108 62 88Z"/><g class="bq-arm"><path fill="none" stroke="#1b2430" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" d="M72 84L40 96L22 66"/><path fill="none" stroke="#f2b705" stroke-width="3" d="M66 78L44 86"/><path fill="#e2a27c" d="M14 58C10 48 12 40 17 42L19 46C19 36 25 35 26 45C29 37 34 40 32 49C38 46 38 52 33 58C31 66 18 67 14 58Z"/></g><g transform="matrix(-1 0 0 1 200 0)"><g class="bq-arm"><path fill="none" stroke="#1b2430" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" d="M72 84L40 96L22 66"/><path fill="none" stroke="#f2b705" stroke-width="3" d="M66 78L44 86"/><path fill="#e2a27c" d="M14 58C10 48 12 40 17 42L19 46C19 36 25 35 26 45C29 37 34 40 32 49C38 46 38 52 33 58C31 66 18 67 14 58Z"/></g></g><path fill="#141c26" d="M100 56C120 56 130 72 130 92C130 114 117 128 100 128C83 128 70 114 70 92C70 72 80 56 100 56Z"/><path fill="#e2a27c" d="M100 68C114 68 121 79 121 93C121 110 112 121 100 121C88 121 79 110 79 93C79 79 86 68 100 68Z"/><path fill="#0d1319" d="M76 80Q100 70 124 80L122 98Q112 106 105 99Q100 94 95 99Q88 106 78 98Z"/><path fill="#bfe9f2" d="M81 83Q100 76 119 83L117 96Q111 100 106 95Q100 89 94 95Q89 100 83 96Z"/><circle cx="90.5" cy="88" r="5.5" fill="#fff"/><circle cx="109.5" cy="88" r="5.5" fill="#fff"/><circle cx="90.5" cy="88.5" r="2" fill="#10202a"/><circle cx="109.5" cy="88.5" r="2" fill="#10202a"/><path fill="none" stroke="#7a4a30" stroke-width="2" stroke-linecap="round" d="M84 78l9-4M116 78l-9-4"/><path fill="none" stroke="#0d1319" stroke-width="5" d="M110 112C128 116 136 104 128 84"/><rect x="89" y="103" width="22" height="15" rx="7" fill="#2b3742"/><circle cx="100" cy="110.5" r="4" fill="#f2b705"/><g fill="none" stroke="#d8f4fa" stroke-opacity=".8" stroke-width="1.5"><circle cx="76" cy="58" r="5"/><circle cx="66" cy="44" r="3.5"/><circle cx="128" cy="54" r="4"/><circle cx="136" cy="38" r="6"/></g></svg></div>' + Array.from({ length: 22 }, () => '<i class="bq-bubble" style="left:' + any(1, 99) + "%;width:" + any(6, 22) + "px;animation-duration:" + any(7, 16) + "s;animation-delay:-" + any(0, 16) + 's"></i>').join("") +
      [["#ffd84d", 18, 26, 0], ["#ff8a5b", 38, 34, 1], ["#6dffc4", 62, 30, 0], ["#ff86c8", 78, 42, 1]].map(([c, top, secs, back]) => '<span class="bq-fish' + (back ? " is-back" : "") + '" style="top:' + top + "%;animation-duration:" + secs + "s;animation-delay:-" + any(0, secs) + 's">' + fish(c) + "</span>").join("") + bed();
    box.appendChild(sea);

  };

  window.BoardKind = { id: "archery", name: "Archery Quiz", logo: "Archery <b>Quiz</b>", seat: "computelounge-archery", players: 4, plain: true, full: "All the players have already joined.", join: "/archery", engine: E, quiet: true, first: "Your first question is coming.", home: "./#classroom-and-revision-tools", play: play, dress: sea };
})();
