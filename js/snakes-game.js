/* Snakes and Ladders, the game screen. js/snakes-setup.js starts it with window.SnakesGame.local(), .host() or .join().
   A game on one screen runs here with js/snakes-engine.js. A game on several devices runs on the server (worker/board-room.js) with the same
   rules. Both give this file the same "state" messages, so there is one screen for all three ways to play.
   1. The window   2. Choosing a name and character   3. The board and the panel   4. Showing what happened, step by step
   5. Questions   6. The performance card   7. One screen   8. Several devices
   Penalty Shootout uses this file too. js/penalty-game.js sets window.BoardKind before this file runs: its own rules, name, number of
   players, and its own versions of the board, panel, moves and end card (see the last lines). Without it, this is Snakes and Ladders.
   Archery Quiz (js/archery-game.js) does the same. */
(function () {
  "use strict";
  const KIND = window.BoardKind || {}, BQ = window.BQ, E = KIND.engine || window.SnakesEngine, B = window.SnakesBoard, C = window.SnakesCharacters, SnakesSound = window.SnakesSound || {}, N = window.PlayerNames, esc = BQ.esc;
  const NAME = 15, SEAT = KIND.seat || "computelounge-snakes", MOST = KIND.players || 4;   // MOST: the most players
  const SPEED = { step: 260, dice: 1300, slide: 1300, climb: 1200, spin: 2600 };   // milliseconds for each animation
  const FACES = { 1: [5], 2: [1, 9], 3: [1, 5, 9], 4: [1, 3, 7, 9], 5: [1, 3, 5, 7, 9], 6: [1, 3, 4, 6, 7, 9] };
  const rnd = (n) => { const b = new Uint32Array(1); crypto.getRandomValues(b); return b[0] % n; };
  const same = (a, b) => a.normalize("NFKC").toLowerCase().replace(/\s+/g, "") === b.normalize("NFKC").toLowerCase().replace(/\s+/g, "");
  const wait = (ms) => new Promise((ok) => setTimeout(ok, ms));
  const ROLL_SECONDS = 20;   // also ROLL_MS in worker/board-room.js
  let rollTimer = 0, rollSeq = -1, rollTick = null;
  const character = (i, cls) => KIND.plain ? "" : C.svg(i, cls);   // plain: a game with names only (Penalty Shootout)
  // Each player has a colour of their own, whatever their character looks like: orange, blue, lime and pink. Used for borders, glows and names.
  const COLOURS = ["#ffa02e", "#3fd8ff", "#a6f04a", "#ff86c8"], ring = (p) => "--ring:" + COLOURS[p.col % 4];
  const names = (list) => (list.length > 1 ? list.slice(0, -1).join(", ") + " and " : "") + list[list.length - 1];

  let box = null, behind = [], back = null, stage, driver = null, view = null, shown = null, queue = [], busy = false, nudge = null, images = {}, focusBack = null, holdTimer = 0, awayTimer = 0;

  /* ---------- 1. The window ---------- */
  function open() {
    if (box) { reveal(); return; }
    back = document.activeElement; box = document.createElement("div");
    box.className = "bq-game sl-game"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", KIND.name || "Snakes and Ladders"); box.tabIndex = -1;
    box.innerHTML = '<header class="bq-top"><span class="bq-logo">' + (KIND.logo || "Snakes <b>&amp; Ladders</b>") + '</span><span class="bq-top-code" data-code></span><span class="bq-tools"><button type="button" class="bq-icon" data-music></button><button type="button" class="bq-icon" data-sound></button>' +
      '<button type="button" class="bq-icon" data-full aria-label="Full screen" title="Full screen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button>' +
      '<button type="button" class="bq-icon" data-exit aria-label="End the game" title="End the game"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></span></header>' +
      '<p class="bq-offline" data-offline role="status" hidden></p><main class="sl-stage" data-stage></main><p class="visually-hidden" data-say role="status" aria-live="polite"></p>';
    document.body.appendChild(box); stage = $("[data-stage]"); if (KIND.dress) KIND.dress(box);   // Archery Quiz adds its own scenery
    BQ.stars(box); BQ.soundButton($("[data-sound]"));
    $("[data-sound]").addEventListener("click", musicIcon); $("[data-music]").addEventListener("click", musicPress); musicIcon(); $("[data-music]").hidden = !!KIND.quiet;
    box.addEventListener("click", () => BQ.sound.wake());   // after a reload, the browser waits for a tap before it allows sound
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
    wanted = null;
    stopClock(); clearTimeout(holdTimer); clearTimeout(awayTimer);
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
  // The music plays from the first turn until somebody wins. On separate devices only the host's screen starts with music, so that
  // several devices in one room do not play it out of step. The button turns it on or off on any screen, and "off" is remembered.
  let wanted = null;   // is the music switched on? null: not decided yet
  const QUIET = "snakes-music-off", stored = () => { try { return localStorage.getItem(QUIET) === "1"; } catch (e) { return false; } };
  const starts = () => !stored() && !(driver && driver.online && view && view.me > 0);
  const musicOn = () => (wanted === null ? starts() : wanted) && !BQ.sound.muted;
  function music() {
    const on = box && !box.hidden && !document.hidden && view && view.game && view.game.phase !== "end";
    if (on && wanted === null) { wanted = starts(); musicIcon(); }
    BQ.sound.music(on && wanted && !KIND.quiet ? "snakes" : null);
  }
  function musicIcon() {
    const b = $("[data-music]"), on = musicOn();
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18V6l10-2v12"/><circle cx="6.500" cy="18" r="2.500" fill="currentColor"/><circle cx="16.500" cy="16" r="2.500" fill="currentColor"/>' + (on ? "" : '<path d="M3 3l18 18"/>') + "</svg>";
    b.setAttribute("aria-label", on ? "Turn the music off" : "Turn the music on"); b.title = on ? "Music is on" : "Music is off";
  }
  function musicPress() {
    wanted = !musicOn(); if (wanted && BQ.sound.muted) $("[data-sound]").click();   // music needs the sound on
    try { if (wanted) localStorage.removeItem(QUIET); else localStorage.setItem(QUIET, "1"); } catch (e) { /* storage is off */ }
    musicIcon(); music();
  }
  document.addEventListener("visibilitychange", () => { if (box) music(); });
  const tell = (text) => { if (box) $("[data-say]").textContent = text; };
  function screen(name, html) { stage.dataset.screen = name; stage.innerHTML = html; stage.scrollTop = 0; }
  function message(title, text, button, then) {
    screen("message", '<div class="sl-card"><h2 tabindex="-1">' + esc(title) + "</h2>" + (text ? "<p>" + esc(text) + "</p>" : "") + (button ? '<button type="button" class="bq-btn bq-btn--go" data-go>' + esc(button) + "</button>" : "") + "</div>");
    if (button) { $("[data-go]").addEventListener("click", then); $("[data-go]").focus(); }
  }

  /* ---------- 2. Name and character ---------- */
  // opts = { title, name, char, taken: () => a list of the other players' characters, top: html, pick(c), ready(name, char) => "" or what is wrong }
  const WRONG = { rude: "Please choose a different name.", name: "Use letters or numbers in your name.", same: "Another player has that name. Please choose a different one.", taken: "Another player has just taken that character. Choose another one." };
  let form = null;
  const PICK = KIND.plain ? "Enter your name" : "Choose your player";
  // The menu order is shuffled once each time the page loads, so it does not jump about while players are choosing.
  const order = C.LIST.map((c, i) => i);
  for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
  function choose(opts) {
    form = opts;
    screen("choose", (opts.top || "") + '<form class="sl-card sl-choose" novalidate><h2 tabindex="-1">' + esc(opts.title) + '</h2><label for="sl-name">Your name</label><input id="sl-name" aria-label="Your name" maxlength="' + NAME + '" autocomplete="off" autocapitalize="words" spellcheck="false" value="' + esc(opts.name || "") + '" aria-describedby="sl-name-help sl-error"><p id="sl-name-help" class="sl-small">Up to ' + NAME + ' letters. Leave it empty for a surprise name.</p>' +
      (KIND.plain ? "" : '<fieldset><legend>Your character</legend><div class="sl-grid">' + order.map((i) => '<label class="sl-pick" data-c="' + i + '"><input type="radio" name="sl-char" value="' + i + '"><span>' + character(i) + "</span><b>" + esc(C.LIST[i].name) + "</b><em hidden>Taken</em></label>").join("") + '</div></fieldset>') + '<p id="sl-error" class="sl-error" role="alert"></p><button class="bq-btn bq-btn--go">' + esc(opts.button || "Ready") + "</button></form>");
    const el = $(".sl-choose"); if (!KIND.plain && opts.char >= 0) el.elements["sl-char"].value = String(opts.char);
    el.addEventListener("change", (e) => { if (e.target.name === "sl-char") { BQ.sound.play("pop"); $("#sl-error").textContent = ""; opts.char = Number(e.target.value); if (opts.pick) opts.pick(opts.char); marks(); } });
    el.addEventListener("submit", (e) => { e.preventDefault(); $("#sl-error").textContent = ""; const why = opts.ready($("#sl-name").value, opts.char); if (why) problem(why); });
    marks(); $("h2").focus();
  }
  function marks() {   // greys out the other players' characters
    const taken = form.taken();
    stage.querySelectorAll(".sl-pick").forEach((l) => {
      const i = Number(l.dataset.c), input = l.querySelector("input"), gone = taken.includes(i); input.disabled = gone; l.classList.toggle("is-taken", gone); l.querySelector("em").hidden = !gone;
      if (gone && input.checked) input.checked = false; l.classList.toggle("is-on", input.checked);
    });
    if (taken.includes(form.char)) form.char = -1;
  }
  function problem(why) { const p = $("#sl-error"); if (!p) return; p.textContent = WRONG[why] || WRONG.name; if (why !== "taken") $("#sl-name").focus(); p.scrollIntoView({ block: "nearest" }); }

  /* ---------- 3. The board and the panel ---------- */
  const mine = () => (view.me === "all" || view.me === view.game.turn) && (!view.hold || view.hold.who === view.me);   // may this screen roll or answer now?
  const whose = (i) => (view.me === i ? "Your turn" : view.game.players[i].name + "'s turn");
  function face(n) { return '<svg viewBox="0 0 90 90" aria-hidden="true"><rect x="4" y="4" width="82" height="82" rx="18" fill="#fff" stroke="#1b1057" stroke-width="5"/>' + FACES[n].map((p) => '<circle cx="' + (20 + ((p - 1) % 3) * 25) + '" cy="' + (20 + Math.floor((p - 1) / 3) * 25) + '" r="8.500" fill="#1b1057"/>').join("") + "</svg>"; }
  function table() {   // draws the whole play screen from the state, with no animation
    const G = view.game;
    screen("play", '<div class="sl-board"><div class="sl-square" data-square>' + B.svg(G.board) + G.players.map((p, i) => '<div class="sl-piece" data-piece="' + i + '" style="' + ring(p) + '"><b class="sl-tag">' + esc(p.name) + "</b>" + character(p.char) + "</div>").join("") + '</div></div><aside class="sl-panel"><p class="sl-turn" data-turn></p><ul class="sl-players" data-n="' + G.players.length + '" data-players></ul><div class="sl-roll"><div class="sl-dice" data-dice>' + face(G.dice) + '</div><button type="button" class="bq-btn bq-btn--go" data-roll>Roll the dice</button></div><p class="sl-note" data-note></p></aside><div data-over></div>');
    $("[data-roll]").addEventListener("click", rollNow);
    shown = { seq: view.seq, board: JSON.stringify(G.board), pos: G.players.map((p) => p.pos) };
    stand(); panel(); SnakesSound.level = 1; music();
  }
  function rollNow() {
    const b = $("[data-roll]"); if (!b || b.disabled) return; b.disabled = true; BQ.sound.wake();
    if (driver.online) $("[data-dice]").classList.add("is-waiting");
    if (!driver.roll()) { b.disabled = false; $("[data-dice]").classList.remove("is-waiting"); }
  }
  function panel(note) {
    const G = view.game, p = G.players[G.turn];
    $("[data-turn]").style.cssText = ring(G.phase === "end" ? G.players[G.winner] : p);
    $("[data-turn]").innerHTML = character(p.char) + "<b>" + esc(G.phase === "end" ? G.players[G.winner].name + (G.players.length > 1 ? " wins!" : " made it!") : G.players.length > 1 ? whose(G.turn) : p.name) + "</b>";
    $("[data-players]").innerHTML = G.players.map((x, i) => '<li class="' + (i === G.turn && G.phase !== "end" ? "is-turn" : "") + '"' + (i === G.turn && G.phase !== "end" ? ' aria-current="true"' : "") + ' style="' + ring(x) + '">' + character(x.char) + "<b>" + esc(x.name) + "</b><span>Square " + shown.pos[i] + '</span><span class="sl-score"><i aria-hidden="true">&#10003;</i><span class="visually-hidden">Right: </span>' + x.right + ' <i aria-hidden="true">&#10007;</i><span class="visually-hidden">Wrong: </span>' + x.wrong + "</span></li>").join("");
    stage.querySelectorAll(".sl-piece").forEach((el, i) => el.classList.toggle("is-turn", i === G.turn && G.phase !== "end"));
    const can = G.phase === "roll" && mine() && !busy, b = $("[data-roll]"); b.disabled = !can; b.textContent = G.bonus && mine() ? "Roll again" : "Roll the dice";
    b.classList.toggle("sl-go", !KIND.name);   // the big "roll now" signal, only in Snakes and Ladders (css/snakes.css)
    if (note !== undefined) $("[data-note]").textContent = note;
    if (can && !$(".bq-ask")) b.focus({ preventScroll: true });
    rollClock();
  }
  // Nobody is left waiting: with two or more players the dice roll by themselves after ROLL_SECONDS. The button counts down the last
  // 10. It stops while "End the game?" is open. On separate devices, if the player's own screen does nothing, another screen asks.
  function rollClock() {
    const G = view.game, seq = view.seq;
    if (KIND.name || G.phase !== "roll" || G.players.length < 2 || busy) return stopRoll();   // Snakes and Ladders only
    if (rollSeq !== seq) { stopRoll(); rollSeq = seq; let last = performance.now(), spent = 0, asked = 0;
      rollTick = () => {
        if (!box || !driver) return stopRoll();
        const now = performance.now(), b = $("[data-roll]"); if (!$(".bq-ask")) spent += (now - last) / 1000; last = now;
        const left = Math.ceil(ROLL_SECONDS - spent); if (!b) return;
        if (!b.disabled) { if (left <= 0) return rollNow(); if (left <= 10) b.textContent = (G.bonus ? "Roll again" : "Roll the dice") + " (" + left + ")"; }
        else if (driver.online && left <= -5 && now - asked > 3000) { asked = now; driver.idle(seq); }
      };
      rollTimer = setInterval(() => rollTick(), 250);
    }
    rollTick();
  }
  function stopRoll() { clearInterval(rollTimer); rollSeq = -1; }
  // Puts a piece on a point of the board (in squares), or on its own square. Its name stays inside the edges of the board.
  function move(i, point) {
    const el = stage.querySelector('[data-piece="' + i + '"]'), at = B.place(point), half = tagSize(el).w / 2; el.style.left = at.x * 100 + "%"; el.style.top = at.y * 100 + "%";
    el.style.setProperty("--dx", (Math.max(half, Math.min(1 - half, at.x)) - at.x) * 100 + "cqw");
  }
  const tagSize = (el) => { const t = el.querySelector(".sl-tag"), all = $("[data-square]").offsetWidth || 1; return { w: t.offsetWidth / all, h: t.offsetHeight / all }; };
  // Pieces on the same square stand side by side: two in a row, or up to four in two rows.
  const PLACES = { 1: [[0, 0]], 2: [[-0.23, 0], [0.23, 0]], 3: [[-0.25, -0.12], [0.25, -0.12], [0, 0.12]], 4: [[-0.25, -0.12], [0.25, -0.12], [-0.25, 0.14], [0.25, 0.14]] };
  function stand() {
    const used = [];
    shown.pos.forEach((n, i) => {
      const c = E.centre(n), here = shown.pos.map((m, k) => (m === n ? k : -1)).filter((k) => k >= 0), spot = PLACES[here.length][here.indexOf(i)], el = stage.querySelector('[data-piece="' + i + '"]'), point = { x: c.x + spot[0], y: c.y + 0.3 + spot[1] };
      el.classList.toggle("is-sharing", here.length > 1); el.style.zIndex = 2 + Math.round(point.y); move(i, point);
      // The name goes above the head. If another name is there already, it goes one line higher, or below the feet near the top edge.
      const at = B.place(point), t = tagSize(el), x = Math.max(t.w / 2, Math.min(1 - t.w / 2, at.x)), tall = here.length > 1 ? 0.066 : 0.084;
      const free = (up) => { const y = at.y - tall - t.h * (up + 0.5); return y > -t.h && !used.some((u) => Math.abs(u.x - x) < (u.w + t.w) / 2 && Math.abs(u.y - y) < t.h * 0.95) ? y : null; };
      const up = [0, 1, 2, 3, -tall / t.h - 1.2, -tall / t.h - 2.2, -tall / t.h - 3.2].find((k) => free(k) !== null) || 0;
      el.style.setProperty("--up", up); used.push({ x: x, y: at.y - tall - t.h * (up + 0.5), w: t.w });
    });
  }

  /* ---------- 4. What happened, step by step ---------- */
  // Every message from the driver comes here. Messages wait in a queue, so an animation always finishes before the next one starts.
  function receive(state) {
    if (!box) return;
    state.got = performance.now();
    if (driver && driver.online) { presence(state); hold(state); }
    queue.push(state); if (nudge && state.event) nudge(); if (!busy) work();
  }
  // An answer stays on every screen until the player who answered presses the button. If nobody does, the game moves on by itself.
  function hold(s) {
    clearTimeout(holdTimer); const d = driver;
    if (s.hold) holdTimer = setTimeout(() => { if (driver === d) d.skip(s.seq); }, Math.max(0, s.hold.left) + (s.hold.who === s.me ? 300 : 2500));
  }
  async function work() {
    busy = true;
    while (queue.length && box) { const s = queue.shift(); try { await show(s); } catch (e) { if (box) throw e; return; } }
    busy = false;
    if (box && view && view.game && stage.dataset.screen === "play" && view.game.phase !== "end") panel();
  }
  const quick = () => BQ.calm || document.hidden || queue.length > 2;   // no animation: reduced motion, a hidden tab, or a screen that has fallen behind
  const pace = (ms) => (queue.some((s) => s.event) ? ms / 2 : ms);   // twice as fast while the next move is already waiting
  async function show(s) {
    stopRoll();
    const old = view, ev = s.event; view = s;
    if (ev && ev.kind === "changing" && s.played) return s.me ? newQuestions(s) : undefined;
    if (ev && ev.kind === "left") return left(s, ev.name);
    if (!s.game) return lobby(s);
    if (ev && ev.kind === "start" && box.hidden) reveal();
    if (ev && ev.kind === "start" && (s.me === "all" || s.me === 0) && window.countPlay) window.countPlay();   // once per game, from the host's device
    if (ev && ev.kind === "start") { shown = null; if (s.game.players.length > 1) await spin(s.game); if (!box) return; table(); note(s.game.players.length > 1 ? whose(s.game.turn) + (s.me === s.game.turn ? ": you go first." : ": first to go.") : KIND.first || "Roll the dice to start."); return; }
    const next = ev && shown && s.seq === shown.seq + 1 && stage.dataset.screen === "play";
    if (!next) {   // nothing new, or this screen missed something: draw it as it is now
      if (shown && s.seq === shown.seq && old && old.game && stage.dataset.screen !== "message") { if (s.game.phase === "end") again(); return; }
      table(); if (s.game.phase === "question") question(); else if (s.game.phase === "end") card(); return;
    }
    shown.seq = s.seq;
    if (ev.kind === "next" && s.game.phase === "end") return;   // Penalty Shootout can end on a wrong answer, and the end card is up already
    if (ev.kind === "next") { clearOver(); note(whose(s.game.turn) + "."); return; }
    if (ev.kind !== "answer") return rolled(ev);
    await answered(ev); if (box && s.game.phase === "end") card();
  }
  const newQuestions = (s) => message("New questions", s.seats[0].name + " is choosing new questions. The next game starts by itself.");
  function left(s, name) {   // a player has gone and the others carry on
    const text = (name || "A player") + " has left the game.";
    if (!s.game) { lobby(s); return tell(text); }
    if (box.hidden) return;   // the host is choosing questions
    if (s.game.phase === "end" && $(".sl-end")) { again(); return tell(text); }
    table(); if (s.game.phase === "question") question(); else if (s.game.phase === "end") card(true); note(text + (s.game.phase === "roll" ? " " + whose(s.game.turn) + "." : ""));
  }
  const note = (text) => { const n = $("[data-note]"); if (n) n.textContent = text; tell(text); };

  async function spin(G) {   // the names spin and slow down on the player who goes first
    const line = (i) => character(G.players[i].char) + "<b>" + esc(G.players[i].name) + "</b>";
    screen("spin", '<div class="sl-card"><h2>Who goes first?</h2><div class="sl-reel" data-reel></div></div>'); const reel = $("[data-reel]");
    if (!quick()) for (let t = 0, i = G.turn, gap = 70; t < SPEED.spin; t += gap, gap *= 1.16) { i = (i + 1) % G.players.length; reel.innerHTML = '<div class="sl-name">' + line(i) + "</div>"; BQ.sound.play("tick"); await wait(gap); if (!box) return; }
    reel.innerHTML = '<div class="sl-name is-first">' + line(G.turn) + "</div>"; $("h2").textContent = (view.me === G.turn ? "You go" : G.players[G.turn].name + " goes") + " first!"; tell($("h2").textContent); BQ.sound.play("go");
    await wait(quick() ? 500 : 1500);
  }
  // The dice in the panel becomes a cube: it hops, tumbles, bounces and stops on the number rolled.
  const TURN = { 1: [0, 0], 2: [0, -90], 3: [-90, 0], 4: [90, 0], 5: [0, 90], 6: [0, 180] };   // turns that bring each side to the front
  async function throwDice(n) {
    const el = document.createElement("div"); el.className = "sl-throw"; el.setAttribute("aria-hidden", "true");
    el.innerHTML = '<div class="sl-die"><div class="sl-tilt"><div class="sl-cube">' + [1, 2, 3, 4, 5, 6].map((s) => '<div class="sl-side sl-side' + s + '">' + face(s) + "</div>").join("") + "</div></div></div>";
    const box3d = $("[data-dice]"); box3d.appendChild(el); box3d.classList.add("is-away");
    const ms = SPEED.dice, at = (y, s) => "translateY(" + y + "%) scale(" + s + ")";
    el.querySelector(".sl-die").animate([{ transform: at(0, 1), offset: 0 }, { transform: at(-45, 1.2), offset: 0.3 }, { transform: at(8, 1), offset: 0.55 }, { transform: at(-20, 1.08), offset: 0.72 }, { transform: at(3, 1), offset: 0.86 }, { transform: at(0, 1), offset: 1 }], { duration: ms, easing: "ease-in-out", fill: "both" });
    el.querySelector(".sl-cube").animate([{ transform: "rotateX(0deg) rotateY(0deg) rotateZ(0deg)" }, { transform: "rotateX(" + (720 + TURN[n][0]) + "deg) rotateY(" + (1080 + TURN[n][1]) + "deg) rotateZ(360deg)" }], { duration: ms, easing: "cubic-bezier(0.2, 0.6, 0.3, 1)", fill: "both" });
    [0, 0.55, 0.86].forEach((t) => setTimeout(() => { if (box) BQ.sound.play("tick"); }, ms * t));
    await wait(ms); el.classList.add("is-done"); await wait(450);
    el.remove(); if (box) { const d = $("[data-dice]"); if (d) d.classList.remove("is-away"); }
  }

  async function rolled(ev) {
    const G = view.game, p = G.players[ev.who], kind = ev.kind.replace("roll:", ""), who = view.me === ev.who ? "You" : p.name, dice = $("[data-dice]");
    $("[data-roll]").disabled = true; dice.classList.remove("is-waiting"); clearOver();
    if (!quick()) { await throwDice(ev.dice); if (!box) return; }
    dice.innerHTML = face(ev.dice); note(who + " rolled a " + ev.dice + "."); BQ.sound.play("count"); await wait(quick() ? 30 : 350);
    const el = stage.querySelector('[data-piece="' + ev.who + '"]'); el.classList.add("is-moving"); el.classList.remove("is-sharing"); el.style.setProperty("--up", 0);
    if (BQ.calm) BQ.sound.play("step");
    const path = [];   // every square walked over. A bounce goes up to 100 and then back.
    for (let n = ev.from + 1; n <= (ev.bounced ? 100 : ev.land); n++) path.push(n);
    if (ev.bounced) { for (let n = 99; n >= ev.land; n--) path.push(n); }
    for (const [k, n] of path.entries()) {
      if (!quick() && box) { const c = E.centre(n); el.classList.remove("is-hop"); void el.offsetWidth; el.classList.add("is-hop"); move(ev.who, { x: c.x, y: c.y + 0.3 }); BQ.sound.play("step", k + 1); await wait(pace(SPEED.step)); if (!box) return; }
    }
    shown.pos[ev.who] = ev.land;
    if (ev.bounced) note(who + " bounced back to square " + ev.land + ".");
    if (kind === "snake" || kind === "ladder") {
      const up = kind === "ladder", line = up ? E.ladderLine(G.board.ladders.find((l) => l[0] === ev.land), 60) : E.snakeLine(G.board.snakes.find((s) => s[0] === ev.land), 60);
      note(who + (up ? " climbed the ladder to square " : " slid down the snake to square ") + ev.to + "."); BQ.sound.play(up ? "ladder" : "snake");
      if (!quick()) { el.classList.add("is-sliding"); await along(ev.who, line, pace(up ? SPEED.climb : SPEED.slide)); if (!box) return; el.classList.remove("is-sliding"); }
      shown.pos[ev.who] = ev.to;
    } else if (kind === "none" && !ev.bounced) note(who + " landed on square " + ev.to + ".");
    el.classList.remove("is-moving", "is-hop"); stand();
    if (ev.won) { panel(); note(who + " reached square 100!"); music(); BQ.sound.play("finish"); await wait(quick() ? 30 : 900); if (box) card(false, true); return; }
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
  const clearOver = () => { stopClock(); SnakesSound.level = 1; const o = $("[data-over]"); if (o) o.innerHTML = ""; };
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
    $("[data-over]").innerHTML = '<div class="sl-over"><section class="sl-question" role="group" aria-labelledby="sl-q"><p class="sl-for">' + character(p.char) + "<b>" + esc(view.me === G.turn || G.players.length < 2 ? "Question for you" : "Question for " + p.name) + '</b></p><h2 id="sl-q" tabindex="-1">' + BQ.category(q) + esc(q.q) + '</h2>' + (q.limit ? '<div class="sl-timer" data-timer><span><i></i></span><b></b><em class="visually-hidden">seconds left</em></div>' : "") + '<div data-img></div>' +
      '<div class="sl-answers">' + q.options.map((o, i) => '<button type="button" class="bq-answer bq-a' + i + '" data-pick="' + i + '"' + (me ? "" : " disabled") + "><b>" + BQ.LETTERS[i] + "</b><span>" + esc(o) + "</span></button>").join("") + '</div><div class="sl-after" data-after role="status">' + (me ? "" : "<p>" + esc(p.name) + " is answering...</p>") + "</div></section></div>";
    if (img) picture(img, q.alt);
    stage.querySelectorAll("[data-pick]").forEach((b) => b.addEventListener("click", () => { if (driver.answer(Number(b.dataset.pick))) b.classList.add("is-chosen"), stage.querySelectorAll("[data-pick]").forEach((x) => { x.disabled = true; }); }));
    SnakesSound.level = 0.4; $("#sl-q").focus(); if (me) BQ.sound.play("reveal");
    countdown(q, me);
  }
  function picture(src, alt) { const d = $("[data-img]"); if (d) d.innerHTML = '<img src="' + esc(src) + '" alt="' + esc(alt || "Picture for this question") + '">'; }
  async function answered(ev) {
    const G = view.game, p = G.players[ev.who] || {}, actor = view.me === "all" || view.me === ev.who, after = $("[data-after]"); if (!after) { table(); return; }
    stopClock();
    stage.querySelectorAll("[data-pick]").forEach((b, i) => {
      b.disabled = true; b.classList.remove("is-chosen"); b.classList.add(i === ev.correct ? "is-right" : "is-wrong"); if (i === ev.choice && !ev.right) b.classList.add("is-bad-pick");
      if (i === ev.correct || i === ev.choice) b.insertAdjacentHTML("beforeend", "<em>" + (i === ev.correct ? "Right answer" : actor && G.players.length < 2 || view.me === ev.who ? "Your answer" : esc(p.name)) + "</em>");
    });
    BQ.sound.play(ev.right ? "right" : "wrong"); panelScores();
    if (ev.right && kind.earned) return kind.earned(after);   // Penalty Shootout goes straight on to the shot
    after.innerHTML = '<p class="sl-verdict ' + (ev.right ? "is-right" : "is-wrong") + '">' + (ev.right ? "Correct!" : ev.choice < 0 ? "Time is up!" : "Not this time.") + "</p>" + (ev.explain ? "<p>" + esc(ev.explain) + "</p>" : "") + (actor ? '<button type="button" class="bq-btn bq-btn--go" data-next>' + (ev.right ? "Roll again" : "Continue") + "</button>" : '<p class="sl-small">Waiting for ' + esc(p.name) + " to carry on...</p>");
    const b = $("[data-next]") || after; b.focus({ preventScroll: true }); b.scrollIntoView({ block: "nearest" });
    // Only the player who answered has the button. The other screens move on when that player does.
    const pressed = await new Promise((ok) => { if (actor) b.addEventListener("click", () => ok(true)); nudge = () => setTimeout(() => ok(false), 200); if (queue.some((s) => s.event)) nudge(); });
    nudge = null; if (!box) return;
    clearOver(); note(ev.right ? (view.me === ev.who || G.players.length < 2 ? "Correct. Roll again." : p.name + " was right and rolls again.") : "The turn is over." + (view.me === "all" && G.players.length > 1 ? " " + whose(G.turn) + "." : ""));
    if (pressed && !ev.right && actor && driver.online) driver.skip(view.seq);
    if (!ev.right && kind.fluffed) await kind.fluffed(ev);   // Penalty Shootout: the player fluffs the shot
    if (pressed && ev.right && actor && !queue.length) setTimeout(rollNow, 0);   // once the button is ready again
  }
  function panelScores() { const G = view.game; stage.querySelectorAll(".sl-score").forEach((el, i) => { el.innerHTML = '<i aria-hidden="true">&#10003;</i><span class="visually-hidden">Right: </span>' + G.players[i].right + ' <i aria-hidden="true">&#10007;</i><span class="visually-hidden">Wrong: </span>' + G.players[i].wrong; }); }

  /* ---------- 6. The performance card ---------- */
  function card(quiet, played) {   // quiet: it was on the screen before, so no sound and no confetti. played: the sound for square 100 has started already
    const G = view.game, w = G.players[G.winner], secs = Math.max(1, Math.round((G.ended - G.started) / 1000)), one = G.players.length < 2;
    const time = (secs >= 3600 ? Math.floor(secs / 3600) + " h " : "") + (secs >= 60 ? Math.floor(secs / 60) % 60 + " min " : "") + secs % 60 + " s";
    clearOver(); $("[data-over]").innerHTML = '<div class="sl-over"><section class="sl-card sl-end" aria-labelledby="sl-end"><div class="sl-winner">' + character(w.char) + '</div><h2 id="sl-end" tabindex="-1">' + esc(one ? "Well done, " + w.name + "!" : w.name + " wins!") + "</h2>" + (one ? "<p>You reached square 100.</p>" : "") +
      '<dl class="sl-facts"><div><dt>Game time</dt><dd>' + time + "</dd></div><div><dt>" + (one ? "Turns to reach 100" : "Winner's turns to reach 100") + "</dt><dd>" + w.turns + '</dd></div></dl><table><caption class="visually-hidden">Questions right and wrong</caption><thead><tr><th scope="col">Player</th><th scope="col">Right</th><th scope="col">Wrong</th></tr></thead><tbody>' +
      G.players.map((p) => '<tr><th scope="row"><span>' + character(p.char) + esc(p.name) + "</span></th><td>" + p.right + "</td><td>" + p.wrong + "</td></tr>").join("") + '</tbody></table><p class="sl-small" data-again-note role="status"></p><div class="sl-buttons" data-buttons></div></section></div>';
    again(); $("#sl-end").focus(); if (!quiet) { if (!played) BQ.sound.play("finish"); BQ.confetti(box, 90); }
  }
  function again(over) {   // the buttons on the card. "over": the other players have gone, or the game has closed.
    const b = $("[data-buttons]"); if (!b) return;
    const s = view, asked = driver && driver.online && s.again[s.me], others = driver && driver.online ? s.seats.filter((x, i) => i !== s.me) : [], want = others.filter((x) => s.again[s.seats.indexOf(x)]), n = $("[data-again-note]");
    b.innerHTML = over ? '<button type="button" class="bq-btn bq-btn--go" data-close>Close</button>' : '<button type="button" class="bq-btn bq-btn--go" data-again' + (asked ? " disabled" : "") + ">Play again</button>" + (s.me > 0 ? "" : '<button type="button" class="bq-btn bq-btn--plain" data-change>' + (KIND.change || "Change questions") + "</button>");
    if (KIND.home) b.insertAdjacentHTML("beforeend", '<button type="button" class="bq-btn bq-btn--plain" data-home>Back to games</button>');   // Archery Quiz
    n.textContent = over || (asked ? "Waiting for " + names(others.filter((x) => !want.includes(x)).map((x) => x.name)) + " to press Play again..." : want.length ? names(want.map((x) => x.name)) + (want.length > 1 ? " want" : " wants") + " to play again." : s.me > 0 ? s.seats[0].name + " can change the questions." : "");
    const on = (sel, fn) => { const x = b.querySelector(sel); if (x) x.addEventListener("click", fn); };
    on("[data-again]", () => driver.again()); on("[data-change]", () => driver.change()); on("[data-close]", leave);
    on("[data-home]", () => { leave(); setTimeout(() => { location.href = KIND.home; }, 350); });   // after the server has been told
  }

  /* ---------- 7. One screen ---------- */
  let people = [];   // names and characters, kept for the next game on this page
  function local(count, questions, limit, each, bounce) {   // each: questions for each player (Penalty Shootout)
    const setup = (i) => choose({ title: count > 1 ? "Player " + (i + 1) : PICK, name: people[i] ? people[i].name : "", char: people[i] ? people[i].char : -1, button: i + 1 < count ? "Next player" : "Start the game", taken: () => people.slice(0, i).map((p) => p.char), ready: (raw, char) => {
      const t = N.check(raw, NAME), before = people.slice(0, i), has = (c) => before.some((p) => p.char === c); if (t.why) return t.why;
      if (t.name && before.some((p) => same(t.name, p.name))) return "same";
      if (char >= 0 && has(char)) return "taken";
      if (char < 0) do char = rnd(C.LIST.length); while (has(char));
      people[i] = { name: t.name || N.madeUp(new Set(before.map((p) => p.name.toLowerCase())), rnd), char: char };
      if (i + 1 < count) setup(i + 1); else begin();
    } });
    let G = null, seq = 0;
    const send = (event) => receive({ me: "all", seq: seq, event: event, again: [], seats: [], game: Object.assign({}, G, { players: G.players.map((p) => Object.assign({}, p)), ask: E.asked(G, questions) }) });
    const begin = () => { G = E.newGame(people.slice(0, count), questions.length, null, Date.now(), G, limit, each, bounce); seq++; send({ kind: "start" }); };
    driver = {
      online: false, image: (i) => questions[i].img, leave: () => {}, again: begin, change: () => { driver = null; shut(); page.change(); },
      roll: () => { const e = E.roll(G, questions, null, Date.now()); if (!e) return false; e.kind = "roll:" + e.kind; seq++; send(e); return true; },
      answer: (c) => { const e = E.answer(G, questions, c); if (!e) return false; e.kind = "answer"; seq++; send(e); return true; },
      shoot: (aimed, powered) => { const e = E.shoot(G, aimed, powered, Date.now()); if (!e) return false; seq++; send(e); return true; },   // Penalty Shootout
      late: () => driver.answer(-1)
    };
    view = null; open(); BQ.sound.wake(); setup(0);
  }

  /* ---------- 8. Several devices ---------- */
  const keep = { get: () => { try { return JSON.parse(sessionStorage.getItem(SEAT)); } catch (e) { return null; } }, set: (v) => { try { if (v) sessionStorage.setItem(SEAT, JSON.stringify(v)); else sessionStorage.removeItem(SEAT); } catch (e) { /* storage is off: a reload cannot rejoin */ } } };
  const BYE = { nogame: ["No game found", "There is no game with that code. Check the numbers and try again."], full: ["This game is full", KIND.full || (MOST < 3 ? "Two" : "Four") + " players have already joined."], started: ["The game has started", "Players can only join before the first game starts."], left: ["The game has ended", "There are not enough players left."], host: ["The game has ended", "The player who made the game has left."], expired: ["The game has ended", "It was closed because nobody had played for a while."], moved: ["Game moved", "You opened this game in another tab, so this one has stopped."], size: ["Something went wrong", "Please start a new game."] };
  const joinUrl = (code) => location.origin + location.pathname + "?code=" + code;

  async function host(questions, limit, each, bounce, seats) {   // seats: how many devices can join (Archery Quiz)
    let made; try { const r = await fetch("/api/board" + (KIND.id ? "?game=" + KIND.id : "") + (seats ? "&players=" + seats : ""), { method: "POST" }); if (!r.ok) throw new Error(String(r.status)); made = await r.json(); } catch (e) { return /429/.test(e.message) ? "Too many games were started at once. Wait a minute and try again." : "The game could not be started. Check your internet connection and try again."; }
    connect(made.code, made.token, questions, limit, each, bounce); return "";
  }
  function connect(code, token, questions, limit, each, bounce) {
    let link = null, sent = false, over = false; view = null; open(); BQ.sound.wake(); message("Connecting...", "");
    const upload = (qs) => { link.send({ t: "quiz", limit: limit, each: each, bounce: bounce, quiz: { title: KIND.name || "Snakes and Ladders", questions: qs.map((q) => ({ q: q.q, options: q.options, correct: q.correct, explain: q.explain, cat: q.cat, alt: q.alt })) } }); qs.forEach((q, i) => { if (q.img) link.send({ t: "img", i: i, data: q.img }); }); link.send({ t: "loaded" }); };
    const d = driver = {
      online: true, code: code, image: () => "", roll: () => link.send({ t: "roll", n: view.seq }), answer: (c) => link.send({ t: "answer", n: view.seq, c: c }), late: () => link.send({ t: "late", n: view.seq }), idle: (n) => link.send({ t: "idle", n: n }), shoot: (aimed, powered) => link.send({ t: "shoot", n: view.seq, aimed: aimed, powered: powered }), again: () => link.send({ t: "again" }), skip: (n) => link.send({ t: "next", n: n }), begin: () => link.send({ t: "start" }), without: (i, name) => link.send({ t: "without", i: i, name: name }),
      pick: (c) => link.send({ t: "pick", c: c }), ready: (name) => link.send({ t: "ready", name: name }),
      change: () => { link.send({ t: "changing" }); hide(); page.change(view.seats.slice(1).map((s) => s.name)); },
      next: (qs, secs, count, back) => { questions = qs; limit = secs; each = count; bounce = back; images = {}; reveal(); message("Starting the next game...", ""); upload(qs); },
      leave: () => { keep.set(null); if (!over) link.send({ t: "leave" }); setTimeout(link.stop, 300); }
    };
    link = BQ.connect(code, () => { sent = false; return { t: "join", token: token, game: KIND.id }; }, (m) => {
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
  // Says whose connection has dropped. After 12 seconds the others can carry on without them, if there are enough players.
  function presence(s) {
    const o = $("[data-offline]"), i = s.seats.findIndex((x, k) => k !== s.me && !x.on), gone = s.seats[i]; clearTimeout(awayTimer);
    o.hidden = !gone; if (!gone) return;
    const who = gone.name || "A player"; o.textContent = who + " has lost connection. Waiting for them to come back... ";
    if (!(s.played ? s.seats.length > 2 : s.me === 0)) return;
    awayTimer = setTimeout(() => {
      const b = document.createElement("button"); b.type = "button"; b.className = "sl-without"; b.textContent = "Carry on without " + (gone.name || "them");
      b.addEventListener("click", () => driver.without(i, gone.name)); o.appendChild(b);
    }, Math.max(0, 12000 - gone.away));
  }
  // Before the game: everyone chooses a name and character. Then the host, who has the code on screen, starts the game.
  function lobby(s) {
    const me = s.seats[s.me], n = s.seats.length, host = s.me === 0, MOST = s.most || 4; musicIcon();
    if (s.played) return s.me ? newQuestions(s) : undefined;   // between two games
    const code = host ? '<section class="sl-join">' + qr(joinUrl(s.code)) + "<div><p>" + (n >= MOST ? "<b>" + (MOST < 3 ? "Both" : "All " + MOST) + " players are here.</b>" : (n > 1 ? "<b>" + n + " players are here.</b> To add more, scan" : "On the other devices, scan") + " this or go to") + "</p>" + (n >= MOST ? "" : '<p class="sl-url">' + esc(location.host.replace(/^www\./, "")) + (KIND.join || "/snakes") + "</p><p>and type this code</p>") + '<p class="bq-code">' + s.code.slice(0, 3) + " " + s.code.slice(3) + "</p></div></section>" : "";
    if (!me.ready) {
      if (stage.dataset.screen === "choose") {   // only change what is new, so typing is not lost
        const top = stage.querySelector(".sl-join"); if (top) { const t = document.createElement("div"); t.innerHTML = code; top.replaceWith(t.firstChild); }
        if (me.char >= 0 && form.char < 0) { form.char = me.char; const r = stage.querySelector('input[value="' + me.char + '"]'); if (r) r.checked = true; }
        return marks();
      }
      return choose({ title: PICK, top: code, char: me.char, taken: () => view.seats.filter((x, i) => i !== view.me).map((x) => x.char), pick: driver.pick, ready: (name) => { const t = N.check(name, NAME); if (t.why) return t.why; driver.ready(name); } });
    }
    const slow = s.seats.filter((x) => !x.ready && x.on), can = s.loaded && n > 1 && !slow.length && s.seats.filter((x) => x.ready).length > 1;
    const line = (x, i) => '<li class="' + (x.ready ? "is-ready" : "") + '" style="' + ring(x) + '">' + (KIND.plain ? "" : x.char >= 0 ? character(x.char) : '<span class="sl-blank">?</span>') + "<b>" + esc(x.name || "Player " + (i + 1)) + "</b><span>" + (x.ready ? "Ready" : x.on ? "Choosing..." : "Lost connection") + "</span></li>";
    const title = !host ? "Waiting for " + (s.seats[0].name || "the host") + " to start the game" : n < 2 ? "Waiting for players to join" : slow.length ? "Waiting for everyone to be ready" : !s.loaded ? "Getting the questions..." : "Ready to play!";
    screen("wait", code + '<div class="sl-card"><h2 tabindex="-1">' + esc(title) + '</h2><ul class="sl-ready">' + s.seats.map(line).join("") + "</ul>" + (host ? '<button type="button" class="bq-btn bq-btn--go" data-begin' + (can ? "" : " disabled") + ">Start the game</button>" + (can && n < MOST ? '<p class="sl-small">Up to ' + MOST + ' can play. Nobody can join once the game has started.</p>' : "") : "") + "</div>");
    tell(title); const go = $("[data-begin]"); if (go) { go.addEventListener("click", () => { go.disabled = true; driver.begin(); }); if (can) go.focus({ preventScroll: true }); }
  }
  function qr(text) {
    if (!window.clQR) return "";
    const c = window.clQR.encode(text, "M"), n = c.size; let d = "";
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (c.grid[y][x]) d += "M" + (x + 3) + " " + (y + 3) + "h1v1h-1z";
    return '<svg class="bq-qr" viewBox="0 0 ' + (n + 6) + " " + (n + 6) + '" role="img" aria-label="QR code that joins the game"><path fill="#fff" d="M0 0h' + (n + 6) + "v" + (n + 6) + 'H0z"/><path fill="#160b3f" shape-rendering="crispEdges" d="' + d + '"/></svg>';
  }

  const page = { closed: () => {}, change: () => {} };   // filled in by js/snakes-setup.js
  window.SnakesGame = { page: page, local: local, host: host, join: (code, token) => connect(code, token || "", null), saved: keep.get, waiting: () => !!(driver && driver.online && box && box.hidden), next: (qs, secs, count) => driver.next(qs, secs, count), end: leave };

  /* ---------- 9. Another game on the same screens ---------- */
  // Penalty Shootout swaps these four parts for its own. kind.earned is what follows a right answer, and kind.fluffed a wrong one.
  let kind = {};
  if (KIND.play) {
    kind = KIND.play({ get box() { return box; }, get stage() { return stage; }, get view() { return view; }, get driver() { return driver; }, set shown(v) { shown = v; }, get busy() { return busy; },
      $: $, wait: wait, quick: quick, note: note, clearOver: clearOver, question: question, mine: mine, whose: whose, character: character, ring: ring, screen: screen, again: again });
    ({ table, panel, rolled, card } = kind);
  }
})();
