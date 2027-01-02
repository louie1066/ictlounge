/* Blast Off Quiz, the players' page (/play/). It shows whatever the game server says: the join form, the waiting screen, the
   question, the result and the final place. The page never knows the right answer until the host's screen shows it.
   A player's place in the game is kept in this tab only (sessionStorage), so a reload or lost Wi-Fi does not lose their score. */
(function () {
  "use strict";
  const BQ = window.BQ, esc = BQ.esc, main = document.querySelector("[data-play]"), bar = document.querySelector("[data-bar]"), note = document.querySelector("[data-offline]");
  let link = null, code = "", me = null, ship = BQ.randomShip(), stopTimer = null, question = null, boost = false, madeUp = false, pendingName = "";

  BQ.stars(document.body);
  BQ.sound.init("bq-play-muted", true);   // players' phones start silent: 30 phones beeping at once is too much
  BQ.soundButton(document.querySelector("[data-sound]"));

  const store = { get: () => { try { return JSON.parse(sessionStorage.getItem("bq-" + code)) || {}; } catch (e) { return {}; } }, set: (v) => { try { sessionStorage.setItem("bq-" + code, JSON.stringify(v)); } catch (e) { /* storage is off */ } } };
  const show = (html, screen) => { if (stopTimer) { stopTimer(); stopTimer = null; } main.innerHTML = html; main.dataset.screen = screen; window.scrollTo(0, 0); };
  const $ = (s) => main.querySelector(s);
  const drawBar = () => { bar.innerHTML = me ? '<span class="bp-me">' + BQ.ship(me.ship) + "<b>" + esc(me.name) + '</b></span><span class="bp-score">' + BQ.points(me.score) + "</span>" : ""; };

  /* --- joining --- */
  function askCode(message) {
    if (link) { link.stop(); link = null; }
    me = null; drawBar(); note.hidden = true;
    show('<h1 class="bp-logo">Live <span>Quiz</span></h1><div class="bp-hero">' + BQ.ship(ship) + '</div><form class="bp-form" novalidate><label for="bp-code">Game code</label>' +
      '<input id="bp-code" inputmode="numeric" autocomplete="off" maxlength="7" placeholder="123456"><p class="bp-error" role="alert">' + esc(message || "") + '</p><button class="bq-btn bq-btn--go">Next</button></form>' +
      '<p class="bp-small">Your teacher\'s screen shows the code. <a href="../tools/blast-off-quiz.html">Make your own quiz</a></p>', "code");
    $("form").addEventListener("submit", (e) => {
      e.preventDefault(); const v = $("input").value.replace(/\D/g, "");
      if (v.length !== 6) { $(".bp-error").textContent = "The code has 6 numbers."; return; }
      BQ.sound.wake(); start(v);
    });
    $("input").focus({ preventScroll: true });   // ready for the code
  }
  function start(v) {
    code = v; history.replaceState(null, "", location.pathname + "?code=" + v);   // so a reload comes back to the same game
    show('<p class="bp-wait">Finding your game...</p>', "wait");
    link = BQ.connect(code, () => { const s = store.get(); return { t: "resume", id: s.id || "", token: s.token || "" }; }, onMessage, (ok) => { note.hidden = ok; });
  }
  function askName(message) {
    show('<h1 class="bp-title">' + (madeUp ? "Choose your ship" : "Who is flying?") + '</h1><div class="bp-hero bp-hero--pick">' + BQ.ship(ship) + '</div><button type="button" class="bq-btn bq-btn--plain" data-swap>Different ship</button>' +
      '<form class="bp-form" novalidate>' + (madeUp ? '<p class="bp-small">This game gives you a made-up name.</p>' : '<label for="bp-name">Nickname</label><input id="bp-name" maxlength="16" autocomplete="off" autocapitalize="words" spellcheck="false" value="' + esc(pendingName) + '"><p class="bp-small">Use a first name or a nickname, not your full name.</p>') +
      '<p class="bp-error" role="alert">' + esc(message || "") + '</p><button class="bq-btn bq-btn--go">Climb aboard</button></form>', "name");
    $("[data-swap]").addEventListener("click", () => { ship = (ship + 1 + Math.floor(Math.random() * (BQ.SHIPS - 1))) % BQ.SHIPS; $(".bp-hero").innerHTML = BQ.ship(ship); BQ.sound.play("pop"); });
    $("form").addEventListener("submit", (e) => {
      e.preventDefault(); BQ.sound.wake();
      pendingName = madeUp ? "" : $("#bp-name").value.trim();
      if (!madeUp && !pendingName) { $(".bp-error").textContent = "Type a nickname first."; return; }
      if (!link.send({ t: "join", name: pendingName, ship: ship })) $(".bp-error").textContent = "Not connected yet. Try again in a moment.";
    });
  }
  const NO = { locked: "The host has closed the doors, so nobody else can join.", full: "This game is full.", over: "This quiz has no questions left, so it is too late to join.", name: "Use letters or numbers in your nickname.", rude: "Please choose a different nickname." };
  const BYE = { nogame: "There is no game with that code. Check the numbers and try again.", closed: "The game has finished. Thanks for playing!", expired: "The game has finished. Thanks for playing!", kicked: "The host removed you from the game.", moved: "You opened this game in another tab, so this one has stopped.", size: "Something went wrong. Please join again." };

  /* --- the game --- */
  function waiting(late) {   // late: joined after the start, between two questions
    show('<div class="bp-hero bp-hero--float">' + BQ.ship(me.ship) + '</div><h1 class="bp-title">You\'re aboard, ' + esc(me.name) + "!</h1><p>" + (late ? "The quiz has already started. You join in from the next question." : "Look for your ship on the big screen.") + "</p>" +
      '<div class="bp-rules"><p><b>Right answer:</b> 1,000 points, and up to 500 more for speed.</p><p><b>Booster:</b> you have ' + me.boosts + '. Use one when you are sure. A right answer earns 1,000 extra, but a wrong one loses 1,000.</p></div>', "lobby");
  }
  function ask(m) {
    question = m; boost = false;
    show('<p class="bp-count">Question ' + (m.n + 1) + " of " + m.total + '</p><div class="bq-fuel" aria-hidden="true"><i></i></div><h1 class="bp-q">' + BQ.category(m) + esc(m.q) + "</h1>" + (m.img ? '<img class="bp-img" src="' + esc(m.img) + '" alt="' + esc(m.alt || "Picture for this question") + '">' : "") +
      '<p class="bp-ready" role="status"></p>' + (me.boosts > 0 ? '<button type="button" class="bp-boost" aria-pressed="false" hidden><span>Booster: <b>off</b></span><small>' + BQ.plural(me.boosts, "booster") + " left. Sure of your answer? Tap this first.</small></button>" : "") +
      '<div class="bp-answers" hidden>' + m.options.map((o, i) => '<button type="button" class="bq-answer bq-a' + i + '" data-c="' + i + '"><b>' + BQ.LETTERS[i] + "</b><span>" + esc(o) + "</span></button>").join("") + "</div>", "question");
    const fuel = $(".bq-fuel i"), open = () => {
      $(".bp-ready").textContent = ""; $(".bp-answers").hidden = false; if ($(".bp-boost")) $(".bp-boost").hidden = false;
      stopTimer = BQ.timer(m.left - m.wait, m.secs * 1000, (s, share) => { fuel.style.transform = "scaleX(" + share + ")"; fuel.parentNode.classList.toggle("is-low", s <= 5); }, () => { if (main.dataset.screen === "question") { main.querySelectorAll("button").forEach((b) => { b.disabled = true; }); $(".bp-ready").textContent = "Time is up!"; } });
    };
    if (m.wait > 0) stopTimer = BQ.timer(m.wait, m.wait, (s) => { $(".bp-ready").textContent = "Read the question... " + s; }, open); else open();
    main.querySelectorAll("[data-c]").forEach((b) => b.addEventListener("click", () => {
      if (!link.send({ t: "answer", n: m.n, c: Number(b.dataset.c), boost: boost })) return;
      main.querySelectorAll("button").forEach((x) => { x.disabled = true; }); b.classList.add("is-picked");
    }));
    const bb = $(".bp-boost");
    if (bb) bb.addEventListener("click", () => { boost = !boost; bb.setAttribute("aria-pressed", String(boost)); bb.querySelector("b").textContent = boost ? "ON" : "off"; main.classList.toggle("is-boosted", boost); if (boost) BQ.sound.play("boost"); });
  }
  function locked(m) {
    if (!question) return;
    if (typeof m.boosts === "number") me.boosts = m.boosts;
    BQ.sound.play("lock");
    show('<div class="bp-hero bp-hero--float' + (m.b ? " is-boosting" : "") + '">' + BQ.ship(me.ship) + '</div><h1 class="bp-title">Answer locked in</h1><p class="bq-answer bq-a' + m.c + ' bp-chosen"><b>' + BQ.LETTERS[m.c] + "</b><span>" + esc(question.options[m.c]) + "</span></p>" + (m.b ? '<p class="bp-boosted">Booster on!</p>' : "") + "<p>Waiting for the rest of the crew.</p>", "locked");
  }
  function result(m) {
    if (m.late) return waiting(true);
    me.score = m.score; drawBar();
    BQ.sound.play(m.right ? "right" : "wrong");
    const head = m.right ? "Correct!" : m.answered ? "Not this time" : "No answer";
    show('<div class="bp-verdict ' + (m.right ? "is-right" : "is-wrong") + '"><h1>' + head + '</h1><p class="bp-gain">' + (m.gain > 0 ? "+" : "") + BQ.points(m.gain) + "</p>" + (m.boosted ? "<p>" + (m.right ? "Your booster paid off." : "Your booster burned out.") + "</p>" : "") + (m.right && m.streak > 1 ? "<p>" + m.streak + " in a row!</p>" : "") + "</div>" +
      (m.options ? '<div class="bp-answers">' + m.options.map((o, i) => '<div class="bq-answer bq-a' + i + " " + (i === m.correct ? "is-right" : i === m.choice ? "is-wrong is-bad-pick" : "is-wrong") + '"><b>' + BQ.LETTERS[i] + "</b><span>" + esc(o) + "</span>" + (i === m.choice ? "<em>Your answer</em>" : i === m.correct ? "<em>Right answer</em>" : "") + "</div>").join("") + "</div>" : "") + (m.explain ? '<p class="bp-explain">' + esc(m.explain) + "</p>" : "") + '<p class="bp-rank">You are <b>' + BQ.place(m.rank) + "</b> of " + m.of + "</p>", "result");
    if (m.right) BQ.confetti(document.body, 28);
  }
  function finished(m) {
    me.score = m.score; drawBar();
    const won = m.fuel >= m.mission;
    BQ.sound.play("win"); BQ.confetti(document.body, m.rank <= 3 ? 90 : 40);
    show('<div class="bp-hero bp-hero--launch">' + BQ.ship(me.ship) + '</div><h1 class="bp-title">' + (m.rank === 1 ? "You won!" : "You finished " + BQ.place(m.rank)) + "</h1><p>" + m.right + " of " + m.total + " right, with " + BQ.points(m.score) + " points.</p><p><b>" + (won ? "Mission complete: your class reached the Moon!" : "Your class ran out of fuel this time.") + '</b></p><button type="button" class="bq-btn bq-btn--plain" data-new>Join another game</button>', "end");
    $("[data-new]").addEventListener("click", () => { history.replaceState(null, "", location.pathname); askCode(); });
  }

  function onMessage(m) {
    if (m.t === "bye") {
      const end = main.dataset.screen === "end";
      note.hidden = true;
      if (end && (m.why === "closed" || m.why === "expired")) return;   // leave the final place on the screen
      return askCode(BYE[m.why] || BYE.size);
    }
    if (m.t === "rejoin") { madeUp = m.madeUp; return askName(); }
    if (m.t === "no") return askName(NO[m.why]);
    if (m.t === "you") { const first = !me; me = m; store.set({ id: m.id, token: m.token }); drawBar(); if (first) BQ.sound.play("join"); return waiting(); }
    if (m.t === "q") return ask(m);
    if (m.t === "locked") return locked(m);
    if (m.t === "result") return result(m);
    if (m.t === "end") return finished(m);
  }

  const given = (/[?&]code=(\d{6})\b/.exec(location.search) || [])[1];
  if (given) start(given); else askCode();
})();
