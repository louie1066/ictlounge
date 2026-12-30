/* Snakes and Ladders, the game screen. js/snakes-setup.js starts it with window.SnakesGame.local(), .host() or .join().
   A game on one screen runs here with js/snakes-engine.js. A game on two devices runs on the server (worker/board-room.js) with the same
   rules. Both give this file the same "state" messages, so there is one screen for all three ways to play.
   1. The window   2. Choosing a name and character   3. The board and the panel   4. Showing what happened, step by step
   5. Questions   6. The performance card   7. One screen   8. Two devices */
(function () {
  "use strict";
  const BQ = window.BQ, E = window.SnakesEngine, B = window.SnakesBoard, C = window.SnakesCharacters, N = window.PlayerNames, esc = BQ.esc;
  const NAME = 15, SEAT = "computelounge-snakes";
  const SPEED = { step: 260, dice: 1300, slide: 1300, climb: 1200, spin: 2600 };   // milliseconds for each animation
  const FACES = { 1: [5], 2: [1, 9], 3: [1, 5, 9], 4: [1, 3, 7, 9], 5: [1, 3, 5, 7, 9], 6: [1, 3, 4, 6, 7, 9] };
  const rnd = (n) => { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; };
  const same = (a, b) => a.normalize("NFKC").toLowerCase().replace(/\s+/g, "") === b.normalize("NFKC").toLowerCase().replace(/\s+/g, "");
  const wait = (ms) => new Promise((ok) => setTimeout(ok, ms));
  const character = (i, cls) => C.svg(i, cls);

  let box = null, behind = [], back = null, stage, driver = null, view = null, shown = null, queue = [], busy = false, nudge = null, images = {}, focusBack = null;

  /* ---------- 1. The window ---------- */
  function open() {
    if (box) { reveal(); return; }
    back = document.activeElement; box = document.createElement("div");
    box.className = "bq-game sl-game"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "Snakes and Ladders"); box.tabIndex = -1;
    box.innerHTML = '<header class="bq-top"><span class="bq-logo">Snakes <b>&amp; Ladders</b></span><span class="bq-top-code" data-code></span><span class="bq-tools"><button type="button" class="bq-icon" data-sound></button>' +
      '<button type="button" class="bq-icon" data-full aria-label="Full screen" title="Full screen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button>' +
      '<button type="button" class="bq-icon" data-exit aria-label="End the game" title="End the game"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></span></header>' +
      '<p class="bq-offline" data-offline role="status" hidden></p><main class="sl-stage" data-stage></main><p class="visually-hidden" data-say role="status" aria-live="polite"></p>';
    document.body.appendChild(box); stage = $("[data-stage]");
    BQ.stars(box); BQ.soundButton($("[data-sound]"));
    if (!box.requestFullscreen) $("[data-full]").hidden = true;
    $("[data-full]").addEventListener("click", () => { if (document.fullscreenElement) document.exitFullscreen(); else box.requestFullscreen(); });
    $("[data-exit]").addEventListener("click", () => { if (!view || !view.game || view.game.phase === "end") leave(); else ask("End the game?", "End the game", leave); });
    box.addEventListener("keydown", (e) => {
      const i = "abcd".indexOf(e.key.toLowerCase()), b = i >= 0 && !e.ctrlKey && !e.metaKey && !e.altKey && e.target.tagName !== "INPUT" && stage.querySelector('[data-pick="' + i + '"]'); if (b && !b.disabled) b.click();
    });
    reveal();
  }
  const $ = (s) => box.querySelector(s);
  function reveal() {
    box.hidden = false; document.documentElement.classList.add("bq-open");
    if (!behind.length) behind = [...document.body.children].filter((el) => el !== box && el.tagName !== "SCRIPT" && !el.inert);
    behind.forEach((el) => { el.inert = true; }); box.focus();
  }
  function hide() {   // the page can be used again, but the game on two devices stays open
    behind.forEach((el) => { el.inert = false; }); behind = []; box.hidden = true; document.documentElement.classList.remove("bq-open"); BQ.sound.music(null);
    if (document.fullscreenElement) document.exitFullscreen();
  }
  function shut() {
    if (!box) return;
    stopClock();
    hide(); box.remove(); box = null; view = shown = null; queue = []; images = {}; busy = false; nudge = null;
    if (back && back.isConnected) back.focus({ preventScroll: true });
  }
  function leave() { const d = driver; driver = null; if (d) d.leave(); shut(); page.closed(); }
  function ask(question, yes, then) {
    const d = document.createElement("div"); d.className = "bq-ask"; d.setAttribute("role", "alertdialog"); d.setAttribute("aria-label", question);
    d.innerHTML = "<div><p>" + esc(question) + '</p><button type="button" class="bq-btn bq-btn--plain" data-no>Keep playing</button><button type="button" class="bq-btn bq-btn--stop" data-yes>' + esc(yes) + "</button></div>";
    focusBack = document.activeElement; box.appendChild(d); d.querySelector("[data-no]").focus();
    const off = () => { d.remove(); if (focusBack && focusBack.isConnected) focusBack.focus(); };
    d.addEventListener("click", (e) => { if (e.target.closest("[data-yes]")) { d.remove(); then(); } else if (e.target.closest("[data-no]") || e.target === d) off(); });
    d.addEventListener("keydown", (e) => { if (e.key === "Escape") { e.stopPropagation(); off(); } });
  }
  const tell = (text) => { if (box) $("[data-say]").textContent = text; };
  function screen(name, html) { stage.dataset.screen = name; stage.innerHTML = html; stage.scrollTop = 0; }
  function message(title, text, button, then) {
    screen("message", '<div class="sl-card"><h2 tabindex="-1">' + esc(title) + "</h2>" + (text ? "<p>" + esc(text) + "</p>" : "") + (button ? '<button type="button" class="bq-btn bq-btn--go" data-go>' + esc(button) + "</button>" : "") + "</div>");
    if (button) { $("[data-go]").addEventListener("click", then); $("[data-go]").focus(); }
  }

  /* ---------- 2. Name and character ---------- */
  // opts = { title, name, char, taken: () => the other player's character or -1, top: html, pick(c), ready(name, char) => "" or what is wrong }
  const WRONG = { rude: "Please choose a different name.", name: "Use letters or numbers in your name.", same: "The other player has that name. Please choose a different one.", taken: "The other player has just taken that character. Choose another one." };
  let form = null;
  function choose(opts) {
    form = opts;
    screen("choose", (opts.top || "") + '<form class="sl-card sl-choose" novalidate><h2 tabindex="-1">' + esc(opts.title) + '</h2><label for="sl-name">Your name</label><input id="sl-name" maxlength="' + NAME + '" autocomplete="off" autocapitalize="words" spellcheck="false" value="' + esc(opts.name || "") + '" aria-describedby="sl-name-help sl-error"><p id="sl-name-help" class="sl-small">Up to ' + NAME + ' letters. Leave it empty for a surprise name.</p>' +
      '<fieldset><legend>Your character</legend><div class="sl-grid">' + C.LIST.map((c, i) => '<label class="sl-pick" data-c="' + i + '"><input type="radio" name="sl-char" value="' + i + '"><span>' + character(i) + "</span><b>" + esc(c.name) + "</b><em hidden>Taken</em></label>").join("") + '</div></fieldset><p id="sl-error" class="sl-error" role="alert"></p><button class="bq-btn bq-btn--go">' + esc(opts.button || "Ready") + "</button></form>");
    const el = $(".sl-choose"); if (opts.char >= 0) el.elements["sl-char"].value = String(opts.char);
    el.addEventListener("change", (e) => { if (e.target.name === "sl-char") { BQ.sound.play("pop"); $("#sl-error").textContent = ""; opts.char = Number(e.target.value); if (opts.pick) opts.pick(opts.char); marks(); } });
    el.addEventListener("submit", (e) => { e.preventDefault(); $("#sl-error").textContent = ""; const why = opts.ready($("#sl-name").value, opts.char); if (why) problem(why); });
    marks(); $("h2").focus();
  }
  function marks() {   // greys out the other player's character
    const taken = form.taken();
    stage.querySelectorAll(".sl-pick").forEach((l) => {
      const i = Number(l.dataset.c), input = l.querySelector("input"), gone = i === taken; input.disabled = gone; l.classList.toggle("is-taken", gone); l.querySelector("em").hidden = !gone;
      if (gone && input.checked) input.checked = false; l.classList.toggle("is-on", input.checked);
    });
    if (form.char === taken) form.char = -1;
  }
  function problem(why) { const p = $("#sl-error"); if (!p) return; p.textContent = WRONG[why] || WRONG.name; if (why !== "taken") $("#sl-name").focus(); p.scrollIntoView({ block: "nearest" }); }

  /* ---------- 3. The board and the panel ---------- */
  const mine = () => view.me === "all" || view.me === view.game.turn;   // may this screen roll or answer now?
  const whose = (i) => (view.me === i ? "Your turn" : view.game.players[i].name + "'s turn");
  function face(n) { return '<svg viewBox="0 0 90 90" aria-hidden="true"><rect x="4" y="4" width="82" height="82" rx="18" fill="#fff" stroke="#1b1057" stroke-width="5"/>' + FACES[n].map((p) => '<circle cx="' + (20 + ((p - 1) % 3) * 25) + '" cy="' + (20 + Math.floor((p - 1) / 3) * 25) + '" r="8.500" fill="#1b1057"/>').join("") + "</svg>"; }
  function table() {   // draws the whole play screen from the state, with no animation
    const G = view.game;
    screen("play", '<div class="sl-board"><div class="sl-square" data-square>' + B.svg(G.board) + G.players.map((p, i) => '<div class="sl-piece" data-piece="' + i + '" style="--ring:' + C.LIST[p.char].colour + '">' + character(p.char) + "</div>").join("") + '</div></div><aside class="sl-panel"><p class="sl-turn" data-turn></p><ul class="sl-players" data-players></ul><div class="sl-roll"><div class="sl-dice" data-dice>' + face(G.dice) + '</div><button type="button" class="bq-btn bq-btn--go" data-roll>Roll the dice</button></div><p class="sl-note" data-note></p></aside><div data-over></div>');
    $("[data-roll]").addEventListener("click", rollNow);
    shown = { seq: view.seq, board: JSON.stringify(G.board), pos: G.players.map((p) => p.pos) };
    G.players.forEach((p, i) => stand(i)); panel();
  }
  function rollNow() { const b = $("[data-roll]"); if (!b || b.disabled) return; b.disabled = true; BQ.sound.wake(); if (!driver.roll()) b.disabled = false; }
  function panel(note) {
    const G = view.game, p = G.players[G.turn];
    $("[data-turn]").innerHTML = character(p.char) + "<b>" + esc(G.phase === "end" ? G.players[G.winner].name + (G.players.length > 1 ? " wins!" : " made it!") : G.players.length > 1 ? whose(G.turn) : p.name) + "</b>";
    $("[data-players]").innerHTML = G.players.map((x, i) => '<li class="' + (i === G.turn && G.phase !== "end" ? "is-turn" : "") + '" style="--ring:' + C.LIST[x.char].colour + '">' + character(x.char) + "<b>" + esc(x.name) + "</b><span>Square " + shown.pos[i] + '</span><span class="sl-score"><i aria-hidden="true">&#10003;</i><span class="visually-hidden">Right: </span>' + x.right + ' <i aria-hidden="true">&#10007;</i><span class="visually-hidden">Wrong: </span>' + x.wrong + "</span></li>").join("");
    stage.querySelectorAll(".sl-piece").forEach((el, i) => el.classList.toggle("is-turn", i === G.turn));
    const can = G.phase === "roll" && mine() && !busy, b = $("[data-roll]"); b.disabled = !can; b.textContent = G.bonus && mine() ? "Roll again" : "Roll the dice";
    if (note !== undefined) $("[data-note]").textContent = note;
    if (can && !$(".bq-ask")) b.focus({ preventScroll: true });
  }
  // Puts a piece on a point of the board (in squares), or on its own square. Two pieces on one square stand side by side.
  function move(i, point) { const el = stage.querySelector('[data-piece="' + i + '"]'), at = B.place(point); el.style.left = at.x * 100 + "%"; el.style.top = at.y * 100 + "%"; }
  function stand() {
    const share = shown.pos.length > 1 && shown.pos[0] === shown.pos[1];
    shown.pos.forEach((n, i) => { const c = E.centre(n); stage.querySelector('[data-piece="' + i + '"]').classList.toggle("is-sharing", share); move(i, { x: c.x + (share ? (i ? 0.23 : -0.23) : 0), y: c.y + 0.3 }); });
  }

  /* ---------- 4. What happened, step by step ---------- */
  // Every message from the driver comes here. Messages wait in a queue, so an animation always finishes before the next one starts.
  function receive(state) {
    if (!box) return;
    state.got = performance.now();
    if (driver && driver.online) presence(state);
    queue.push(state); if (nudge) nudge(); if (!busy) work();
  }
  async function work() {
    busy = true;
    while (queue.length && box) { const s = queue.shift(); try { await show(s); } catch (e) { if (box) throw e; return; } }
    busy = false;
    if (box && view && view.game && stage.dataset.screen === "play" && view.game.phase !== "end") panel();
  }
  const quick = () => BQ.calm || document.hidden || queue.length > 2;   // no animation: reduced motion, a hidden tab, or a screen that has fallen behind
  async function show(s) {
    const old = view, ev = s.event; view = s;
    if (ev && ev.kind === "changing") return s.me === 1 ? message("New questions", s.seats[0].name + " is choosing new questions. The next game starts by itself.") : undefined;
    if (!s.game) return lobby(s);
    if (ev && ev.kind === "start" && box.hidden) reveal();
    if (ev && ev.kind === "start") { shown = null; if (s.game.players.length > 1) await spin(s.game); BQ.sound.music(null); table(); note(s.game.players.length > 1 ? whose(s.game.turn) + (s.me === s.game.turn ? ": you go first." : ": first to go.") : "Roll the dice to start."); return; }
    const next = ev && shown && s.seq === shown.seq + 1 && stage.dataset.screen === "play";
    if (!next) {   // nothing new, or this screen missed something: draw it as it is now
      if (shown && s.seq === shown.seq && old && old.game && stage.dataset.screen !== "message") { if (s.game.phase === "end") again(); return; }
      table(); if (s.game.phase === "question") question(); else if (s.game.phase === "end") card(); return;
    }
    shown.seq = s.seq;
    if (ev.kind === "answer") await answered(ev); else await rolled(ev);
  }
  const note = (text) => { const n = $("[data-note]"); if (n) n.textContent = text; tell(text); };

  async function spin(G) {   // the names spin and slow down on the player who goes first
    const line = (i) => character(G.players[i].char) + "<b>" + esc(G.players[i].name) + "</b>";
    screen("spin", '<div class="sl-card"><h2>Who goes first?</h2><div class="sl-reel" data-reel></div></div>'); const reel = $("[data-reel]");
    if (!quick()) for (let t = 0, i = G.turn, gap = 70; t < SPEED.spin; t += gap, gap *= 1.16) { i = 1 - i; reel.innerHTML = '<div class="sl-name">' + line(i) + "</div>"; BQ.sound.play("tick"); await wait(gap); if (!box) return; }
    reel.innerHTML = '<div class="sl-name is-first">' + line(G.turn) + "</div>"; $("h2").textContent = (view.me === G.turn ? "You go" : G.players[G.turn].name + " goes") + " first!"; tell($("h2").textContent); BQ.sound.play("go");
    await wait(quick() ? 500 : 1500);
  }
  // A big dice is thrown across the board, tumbles, bounces and stops on the number rolled.
  const TURN = { 1: [0, 0], 2: [0, -90], 3: [-90, 0], 4: [90, 0], 5: [0, 90], 6: [0, 180] };   // turns that bring each side to the front
  async function throwDice(n) {
    const el = document.createElement("div"); el.className = "sl-throw"; el.setAttribute("aria-hidden", "true");
    el.innerHTML = '<div class="sl-shadow"></div><div class="sl-die"><div class="sl-tilt"><div class="sl-cube">' + [1, 2, 3, 4, 5, 6].map((s) => '<div class="sl-side sl-side' + s + '">' + face(s) + "</div>").join("") + "</div></div></div>";
    $("[data-square]").appendChild(el); $("[data-dice]").classList.add("is-away");
    const ms = SPEED.dice, at = (x, y, s) => "translate(" + x + "cqw, " + y + "cqw) scale(" + s + ")";
    el.querySelector(".sl-die").animate([{ transform: at(-52, 30, 0.7), offset: 0 }, { transform: at(-16, -20, 1.15), offset: 0.3 }, { transform: at(2, 8, 1), offset: 0.55 }, { transform: at(5, -8, 1.04), offset: 0.72 }, { transform: at(1, 3, 1), offset: 0.86 }, { transform: at(0, 0, 1), offset: 1 }], { duration: ms, easing: "ease-in-out", fill: "both" });
    el.querySelector(".sl-cube").animate([{ transform: "rotateX(0deg) rotateY(0deg) rotateZ(0deg)" }, { transform: "rotateX(" + (720 + TURN[n][0]) + "deg) rotateY(" + (1080 + TURN[n][1]) + "deg) rotateZ(360deg)" }], { duration: ms, easing: "cubic-bezier(0.2, 0.6, 0.3, 1)", fill: "both" });
    [0, 0.55, 0.86].forEach((t) => setTimeout(() => { if (box) BQ.sound.play("tick"); }, ms * t));
    await wait(ms); el.classList.add("is-done"); await wait(450);
    el.remove(); if (box) { const d = $("[data-dice]"); if (d) d.classList.remove("is-away"); }
  }

  async function rolled(ev) {
    const G = view.game, p = G.players[ev.who], kind = ev.kind.replace("roll:", ""), who = view.me === ev.who ? "You" : p.name, dice = $("[data-dice]");
    $("[data-roll]").disabled = true; clearOver();
    if (!quick()) { await throwDice(ev.dice); if (!box) return; }
    dice.innerHTML = face(ev.dice); note(who + " rolled a " + ev.dice + "."); BQ.sound.play("count"); await wait(quick() ? 30 : 350);
    const el = stage.querySelector('[data-piece="' + ev.who + '"]'); el.classList.add("is-moving"); el.classList.remove("is-sharing");
    for (let n = ev.from + 1; n <= ev.land; n++) {
      if (!quick() && box) { const c = E.centre(n); el.classList.remove("is-hop"); void el.offsetWidth; el.classList.add("is-hop"); move(ev.who, { x: c.x, y: c.y + 0.3 }); BQ.sound.play("pop"); await wait(SPEED.step); if (!box) return; }
    }
    shown.pos[ev.who] = ev.land;
    if (kind === "snake" || kind === "ladder") {
      const up = kind === "ladder", line = up ? E.ladderLine(G.board.ladders.find((l) => l[0] === ev.land), 60) : E.snakeLine(G.board.snakes.find((s) => s[0] === ev.land), 60);
      note(who + (up ? " climbed the ladder to square " : " slid down the snake to square ") + ev.to + "."); BQ.sound.play(up ? "fly" : "wrong");
      if (!quick()) { el.classList.add("is-sliding"); await along(ev.who, line, up ? SPEED.climb : SPEED.slide); if (!box) return; el.classList.remove("is-sliding"); }
      shown.pos[ev.who] = ev.to;
    } else if (kind === "none") note(who + " landed on square " + ev.to + ".");
    el.classList.remove("is-moving", "is-hop"); stand();
    if (ev.won) { panel(); note(who + " reached square 100!"); await wait(quick() ? 30 : 700); if (box) card(); return; }
    if (kind === "question") { await wait(quick() ? 30 : 350); if (box) { panel(); question(); } return; }
    await wait(quick() ? 30 : 450);
  }
  const along = (i, line, ms) => new Promise((ok) => {
    const start = performance.now();
    const step = (now) => { if (!box) return ok(); const t = Math.min(1, (now - start) / ms), e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2, k = e * (line.length - 1), a = line[Math.floor(k)], b = line[Math.ceil(k)], r = k % 1; move(i, { x: a.x + (b.x - a.x) * r, y: a.y + (b.y - a.y) * r + 0.3 }); if (t < 1) requestAnimationFrame(step); else ok(); };
    requestAnimationFrame(step);
  });

  /* ---------- 5. Questions ---------- */
  let clock = 0;
  const stopClock = () => { clearInterval(clock); clock = 0; };
  const clearOver = () => { stopClock(); const o = $("[data-over]"); if (o) o.innerHTML = ""; };
  // The time limit. A game on one screen waits while "End the game?" is open. On two devices the server has the last word.
  function countdown(q, me) {
    stopClock(); if (!q.limit) return;
    const full = q.limit * 1000, el = $("[data-timer]"), bar = el.querySelector("i"), num = el.querySelector("b"), seq = view.seq;
    let left = q.until && driver.online ? Math.min(full, Math.max(0, q.until - view.now - (performance.now() - view.got))) : full;
    let last = performance.now(), secs = -1, sent = 0;
    const tick = () => {
      if (!box || !el.isConnected || view.seq !== seq) return stopClock();
      const now = performance.now(); if (driver.online || !$(".bq-ask")) left -= now - last; last = now;
      const s = Math.max(0, Math.ceil(left / 1000));
      if (s !== secs) { secs = s; num.textContent = s; el.classList.toggle("is-low", s <= 5); if (s <= 5 && s > 0) BQ.sound.play("tick"); if (s === 10 && full > 10000) tell("10 seconds left."); }
      bar.style.transform = "scaleX(" + Math.max(0, left / full) + ")";
      // This screen's player ends the turn at once. The other screen only steps in if nothing has happened some seconds later.
      if (left <= (me ? 0 : -6000) && now - sent > 2000) { sent = now; stage.querySelectorAll("[data-pick]").forEach((x) => { x.disabled = true; }); if (!driver.online) stopClock(); driver.late(); }
    };
    clock = setInterval(tick, 100); tick();
  }
  function question() {
    const G = view.game, q = G.ask, p = G.players[G.turn], me = mine(), img = driver.image(q.i) || images[q.i];
    $("[data-over]").innerHTML = '<div class="sl-over"><section class="sl-question" role="group" aria-labelledby="sl-q"><p class="sl-for">' + character(p.char) + "<b>" + esc(view.me === G.turn || G.players.length < 2 ? "Question for you" : "Question for " + p.name) + '</b></p><h2 id="sl-q" tabindex="-1">' + esc(q.q) + '</h2>' + (q.limit ? '<div class="sl-timer" data-timer><span><i></i></span><b></b><em class="visually-hidden">seconds left</em></div>' : "") + '<div data-img></div>' +
      '<div class="sl-answers">' + q.options.map((o, i) => '<button type="button" class="bq-answer bq-a' + i + '" data-pick="' + i + '"' + (me ? "" : " disabled") + "><b>" + BQ.LETTERS[i] + "</b><span>" + esc(o) + "</span></button>").join("") + '</div><div class="sl-after" data-after role="status">' + (me ? "" : "<p>" + esc(p.name) + " is answering...</p>") + "</div></section></div>";
    if (img) picture(img, q.alt);
    stage.querySelectorAll("[data-pick]").forEach((b) => b.addEventListener("click", () => { if (driver.answer(Number(b.dataset.pick))) stage.querySelectorAll("[data-pick]").forEach((x) => { x.disabled = true; }); }));
    $("#sl-q").focus(); if (me) BQ.sound.play("reveal");
    countdown(q, me);
  }
  function picture(src, alt) { const d = $("[data-img]"); if (d) d.innerHTML = '<img src="' + esc(src) + '" alt="' + esc(alt || "Picture for this question") + '">'; }
  async function answered(ev) {
    const G = view.game, p = G.players[ev.who], actor = view.me === "all" || view.me === ev.who, after = $("[data-after]"); if (!after) { table(); return; }
    stopClock();
    stage.querySelectorAll("[data-pick]").forEach((b, i) => {
      b.disabled = true; b.classList.add(i === ev.correct ? "is-right" : "is-wrong"); if (i === ev.choice && !ev.right) b.classList.add("is-bad-pick");
      if (i === ev.correct || i === ev.choice) b.insertAdjacentHTML("beforeend", "<em>" + (i === ev.correct ? "Right answer" : actor && G.players.length < 2 || view.me === ev.who ? "Your answer" : esc(p.name)) + "</em>");
    });
    BQ.sound.play(ev.right ? "right" : "wrong"); panelScores();
    after.innerHTML = '<p class="sl-verdict ' + (ev.right ? "is-right" : "is-wrong") + '">' + (ev.right ? "Correct!" : ev.choice < 0 ? "Time is up!" : "Not this time.") + "</p>" + (ev.explain ? "<p>" + esc(ev.explain) + "</p>" : "") + '<button type="button" class="bq-btn bq-btn--go" data-next>' + (ev.right && actor ? "Roll again" : "Continue") + "</button>";
    const b = $("[data-next]"); b.focus({ preventScroll: true }); b.scrollIntoView({ block: "nearest" });
    // Waits for the button. On the other device it also moves on when the next thing happens.
    const pressed = await new Promise((ok) => { b.addEventListener("click", () => ok(true)); nudge = () => { if (!actor) setTimeout(() => ok(false), 900); }; if (queue.length) nudge(); });
    nudge = null; if (!box) return;
    clearOver(); note(ev.right ? (view.me === ev.who || G.players.length < 2 ? "Correct. Roll again." : p.name + " was right and rolls again.") : "The turn is over.");
    if (pressed && ev.right && actor && !queue.length) setTimeout(rollNow, 0);   // once the button is ready again
  }
  function panelScores() { const G = view.game; stage.querySelectorAll(".sl-score").forEach((el, i) => { el.innerHTML = '<i aria-hidden="true">&#10003;</i><span class="visually-hidden">Right: </span>' + G.players[i].right + ' <i aria-hidden="true">&#10007;</i><span class="visually-hidden">Wrong: </span>' + G.players[i].wrong; }); }

  /* ---------- 6. The performance card ---------- */
  function card() {
    const G = view.game, w = G.players[G.winner], secs = Math.max(1, Math.round((G.ended - G.started) / 1000)), one = G.players.length < 2;
    const time = (secs >= 3600 ? Math.floor(secs / 3600) + " h " : "") + (secs >= 60 ? Math.floor(secs / 60) % 60 + " min " : "") + secs % 60 + " s";
    clearOver(); $("[data-over]").innerHTML = '<div class="sl-over"><section class="sl-card sl-end" aria-labelledby="sl-end"><div class="sl-winner">' + character(w.char) + '</div><h2 id="sl-end" tabindex="-1">' + esc(one ? "Well done, " + w.name + "!" : w.name + " wins!") + "</h2>" + (one ? "<p>You reached square 100.</p>" : "") +
      '<dl class="sl-facts"><div><dt>Game time</dt><dd>' + time + "</dd></div><div><dt>" + (one ? "Turns to reach 100" : "Winner's turns to reach 100") + "</dt><dd>" + w.turns + '</dd></div></dl><table><caption class="visually-hidden">Questions right and wrong</caption><thead><tr><th scope="col">Player</th><th scope="col">Right</th><th scope="col">Wrong</th></tr></thead><tbody>' +
      G.players.map((p) => '<tr><th scope="row"><span>' + character(p.char) + esc(p.name) + "</span></th><td>" + p.right + "</td><td>" + p.wrong + "</td></tr>").join("") + '</tbody></table><p class="sl-small" data-again-note role="status"></p><div class="sl-buttons" data-buttons></div></section></div>';
    again(); $("#sl-end").focus(); BQ.sound.play("win"); BQ.confetti(box, 90);
  }
  function again(over) {   // the buttons on the card. "over": the other player has gone, or the game has closed.
    const b = $("[data-buttons]"); if (!b) return;
    const s = view, asked = driver && driver.online && s.again[s.me], other = driver && driver.online ? s.seats[1 - s.me] : null, n = $("[data-again-note]");
    b.innerHTML = over ? '<button type="button" class="bq-btn bq-btn--go" data-close>Close</button>' : '<button type="button" class="bq-btn bq-btn--go" data-again' + (asked ? " disabled" : "") + ">Play again</button>" + (s.me === 1 ? "" : '<button type="button" class="bq-btn bq-btn--plain" data-change>Change questions</button>');
    n.textContent = over || (asked ? "Waiting for " + other.name + " to press Play again..." : other && s.again[1 - s.me] ? other.name + " wants to play again." : s.me === 1 ? other.name + " can change the questions." : "");
    const on = (sel, fn) => { const x = b.querySelector(sel); if (x) x.addEventListener("click", fn); };
    on("[data-again]", () => driver.again()); on("[data-change]", () => driver.change()); on("[data-close]", leave);
  }

  /* ---------- 7. One screen ---------- */
  let people = [];   // names and characters, kept for the next game on this page
  function local(count, questions, limit) {
    const setup = (i) => choose({ title: count > 1 ? "Player " + (i + 1) : "Choose your player", name: people[i] ? people[i].name : "", char: people[i] ? people[i].char : -1, button: i + 1 < count ? "Next player" : "Start the game", taken: () => (i ? people[0].char : -1), ready: (raw, char) => {
      const t = N.check(raw, NAME), first = i ? people[0] : null; if (t.why) return t.why;
      if (first && t.name && same(t.name, first.name)) return "same";
      if (first && char === first.char) return "taken";
      if (char < 0) do char = rnd(C.LIST.length); while (first && char === first.char);
      people[i] = { name: t.name || N.madeUp(new Set(first ? [first.name.toLowerCase()] : []), rnd), char: char };
      if (i + 1 < count) setup(i + 1); else begin();
    } });
    let G = null, seq = 0;
    const send = (event) => receive({ me: "all", seq: seq, event: event, again: [false, false], seats: [], game: Object.assign({}, G, { players: G.players.map((p) => Object.assign({}, p)), ask: E.asked(G, questions) }) });
    const begin = () => { G = E.newGame(people.slice(0, count), questions.length, null, Date.now(), G, limit); seq++; send({ kind: "start" }); };
    driver = {
      online: false, image: (i) => questions[i].img, leave: () => {}, again: begin, change: () => { driver = null; shut(); page.change(); },
      roll: () => { const e = E.roll(G, questions, null, Date.now()); if (!e) return false; e.kind = "roll:" + e.kind; seq++; send(e); return true; },
      answer: (c) => { const e = E.answer(G, questions, c); if (!e) return false; e.kind = "answer"; seq++; send(e); return true; },
      late: () => driver.answer(-1)
    };
    view = null; open(); BQ.sound.wake(); setup(0);
  }

  /* ---------- 8. Two devices ---------- */
  const keep = { get: () => { try { return JSON.parse(sessionStorage.getItem(SEAT)); } catch (e) { return null; } }, set: (v) => { try { if (v) sessionStorage.setItem(SEAT, JSON.stringify(v)); else sessionStorage.removeItem(SEAT); } catch (e) { /* storage is off: a reload cannot rejoin */ } } };
  const BYE = { nogame: ["No game found", "There is no game with that code. Check the numbers and try again."], full: ["This game is full", "Two players have already joined."], left: ["The game has ended", "The other player has left."], expired: ["The game has ended", "It was closed because nobody had played for a while."], moved: ["Game moved", "You opened this game in another tab, so this one has stopped."], size: ["Something went wrong", "Please start a new game."] };
  const joinUrl = (code) => location.origin + location.pathname + "?code=" + code;

  async function host(questions, limit) {
    let made; try { const r = await fetch("/api/board", { method: "POST" }); if (!r.ok) throw new Error(String(r.status)); made = await r.json(); } catch (e) { return /429/.test(e.message) ? "Too many games were started at once. Wait a minute and try again." : "The game could not be started. Check your internet connection and try again."; }
    connect(made.code, made.token, questions, limit); return "";
  }
  function connect(code, token, questions, limit) {
    let link = null, sent = false, over = false; view = null; open(); BQ.sound.wake(); message("Connecting...", "");
    const upload = (qs) => { link.send({ t: "quiz", limit: limit, quiz: { title: "Snakes and Ladders", questions: qs.map((q) => ({ q: q.q, options: q.options, correct: q.correct, explain: q.explain, alt: q.alt })) } }); qs.forEach((q, i) => { if (q.img) link.send({ t: "img", i: i, data: q.img }); }); link.send({ t: "loaded" }); };
    const d = driver = {
      online: true, code: code, image: () => "", roll: () => link.send({ t: "roll", n: view.seq }), answer: (c) => link.send({ t: "answer", n: view.seq, c: c }), late: () => link.send({ t: "late", n: view.seq }), again: () => link.send({ t: "again" }),
      pick: (c) => link.send({ t: "pick", c: c }), ready: (name) => link.send({ t: "ready", name: name }),
      change: () => { link.send({ t: "changing" }); hide(); page.change(view.seats[1] ? view.seats[1].name : ""); },
      next: (qs, secs) => { questions = qs; limit = secs; images = {}; reveal(); message("Starting the next game...", ""); upload(qs); },
      leave: () => { keep.set(null); if (!over) link.send({ t: "leave" }); setTimeout(link.stop, 300); }
    };
    link = BQ.connect(code, () => { sent = false; return { t: "join", token: token }; }, (m) => {
      if (driver !== d) return;
      if (m.t === "bye") {
        over = true; if (m.why !== "moved") keep.set(null);
        const text = BYE[m.why] || BYE.size; $("[data-offline]").hidden = true;
        if (view && view.game && view.game.phase === "end" && !box.hidden && stage.dataset.screen === "play") return again(text[1]);
        if (box.hidden) { driver = null; shut(); return page.closed(text[1]); }
        view = null; queue = []; return message(text[0], text[1], "Close", leave);
      }
      if (m.t === "img") { images = { [m.i]: m.data }; if (view && view.game && view.game.ask && view.game.ask.i === m.i) picture(m.data, view.game.ask.alt); return; }
      if (m.t === "no") { if (stage.dataset.screen === "choose") problem(m.why); return; }
      token = m.token; keep.set({ code: code, token: token });
      if (m.me === 0 && !m.loaded && !sent && !m.game && questions) { sent = true; upload(questions); }
      receive(m);
    }, (ok) => { if (driver !== d || !box) return; d.lost = !ok; if (!ok) { const o = $("[data-offline]"); o.textContent = "Connection lost. Reconnecting..."; o.hidden = false; } }, "board");
  }
  function presence(s) {   // says when the other player's connection has dropped
    const o = $("[data-offline]"), other = s.seats[1 - s.me], away = other && !other.on;
    o.hidden = !away; if (away) o.textContent = (other.name || "The other player") + " has lost connection. Waiting for them to come back...";
  }
  // Before the game: choose a name and character, then wait. The host sees the code on both screens.
  function lobby(s) {
    const me = s.seats[s.me], other = s.seats[1 - s.me];
    const code = s.me === 0 ? '<section class="sl-join">' + qr(joinUrl(s.code)) + "<div><p>" + (other ? "<b>The other player has joined.</b>" : "On the other device, scan this or go to") + "</p>" + (other ? "" : '<p class="sl-url">' + esc(location.host.replace(/^www\./, "") + location.pathname) + "</p><p>and type this code</p>") + '<p class="bq-code">' + s.code.slice(0, 3) + " " + s.code.slice(3) + "</p></div></section>" : "";
    if (!me.ready) {
      if (stage.dataset.screen === "choose") {   // only change what is new, so typing is not lost
        const top = stage.querySelector(".sl-join"); if (top && other) { const t = document.createElement("div"); t.innerHTML = code; top.replaceWith(t.firstChild); }
        if (me.char >= 0 && form.char < 0) { form.char = me.char; const r = stage.querySelector('input[value="' + me.char + '"]'); if (r) r.checked = true; }
        return marks();
      }
      return choose({ title: "Choose your player", top: code, char: me.char, taken: () => { const o = view.seats[1 - view.me]; return o ? o.char : -1; }, pick: driver.pick, ready: (name) => { const t = N.check(name, NAME); if (t.why) return t.why; driver.ready(name); } });
    }
    const line = (x, who) => '<li class="' + (x && x.ready ? "is-ready" : "") + '">' + (x && x.char >= 0 ? character(x.char) : '<span class="sl-blank">?</span>') + "<b>" + esc(x && x.name ? x.name : who) + "</b><span>" + (x ? (x.ready ? "Ready" : "Choosing...") : "Not here yet") + "</span></li>";
    screen("wait", code + '<div class="sl-card"><h2 tabindex="-1">' + (other && other.ready ? "Getting the questions..." : "Waiting for the other player") + '</h2><ul class="sl-ready">' + line(me, "You") + line(other, "Other player") + "</ul></div>");
  }
  function qr(text) {
    if (!window.clQR) return "";
    const c = window.clQR.encode(text, "M"), n = c.size; let d = "";
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (c.grid[y][x]) d += "M" + (x + 3) + " " + (y + 3) + "h1v1h-1z";
    return '<svg class="bq-qr" viewBox="0 0 ' + (n + 6) + " " + (n + 6) + '" role="img" aria-label="QR code that joins the game"><path fill="#fff" d="M0 0h' + (n + 6) + "v" + (n + 6) + 'H0z"/><path fill="#160b3f" shape-rendering="crispEdges" d="' + d + '"/></svg>';
  }

  const page = { closed: () => {}, change: () => {} };   // filled in by js/snakes-setup.js
  window.SnakesGame = { page: page, local: local, host: host, join: (code, token) => connect(code, token || "", null), saved: keep.get, waiting: () => !!(driver && driver.online && box && box.hidden), next: (qs, secs) => driver.next(qs, secs), end: leave };
})();
