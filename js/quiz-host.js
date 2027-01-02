/* Blast Off Quiz, the host's screen. BQ.host(quiz) starts a live game from the builder (js/quiz-builder.js) and covers the page with
   the big screen for the projector: the launch pad (join code), each question, the answer, the flight map and the final launch.
   The game server (worker/quiz-room.js) decides everything; this file only draws what it says and sends the host's button presses. */
(function () {
  "use strict";
  const BQ = window.BQ, esc = BQ.esc, KEEP = "bq-host";
  let box, stage, foot, link = null, code = "", hostKey = "", players = [], locked = false, stopTimer = null, phase = "", last = null, before = {}, finalData = null, quizTitle = "";
  let mine = null, myName = "", saved = {};   // the host as a player too, when "Play too" is ticked
  const $ = (s) => box.querySelector(s);
  const joinUrl = () => location.origin + "/play/?code=" + code;

  function build() {
    box = document.createElement("div");
    box.className = "bq-game"; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", "Live quiz"); box.setAttribute("aria-modal", "true"); box.tabIndex = -1;
    box.innerHTML = '<header class="bq-top"><span class="bq-logo">Live <b>Quiz</b></span><span class="bq-top-code" data-code></span><span class="bq-tools"><button type="button" class="bq-icon" data-sound></button>' +
      '<button type="button" class="bq-icon" data-door hidden></button><button type="button" class="bq-icon" data-full aria-label="Full screen" title="Full screen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg></button>' +
      '<button type="button" class="bq-icon" data-exit aria-label="End the game" title="End the game"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></span></header>' +
      '<p class="bq-offline" data-offline role="status" hidden>Connection lost. Reconnecting...</p><main class="bq-stage" data-stage></main><footer class="bq-foot" data-foot></footer>';
    document.body.appendChild(box); document.documentElement.classList.add("bq-open");
    [...document.body.children].forEach((el) => { if (el !== box && el.tagName !== "SCRIPT") el.inert = true; });   // the page behind cannot be reached with the keyboard
    stage = $("[data-stage]"); foot = $("[data-foot]");
    BQ.stars(box); BQ.soundButton($("[data-sound]"));
    box.addEventListener("keydown", keys);
    box.addEventListener("click", (e) => { const li = e.target.closest(".bq-answers.is-mine > li"); if (li) pick([...li.parentNode.children].indexOf(li)); });
    $("[data-door]").addEventListener("click", () => link.send({ t: "lock", on: !locked }));
    $("[data-full]").addEventListener("click", () => { if (document.fullscreenElement) document.exitFullscreen(); else if (box.requestFullscreen) box.requestFullscreen(); });
    $("[data-exit]").addEventListener("click", () => { if (phase === "end" || !players.length) return quit(); ask("End the game for everyone?", "End the game", quit); });
    box.focus();
  }
  function quit() {
    if (link) { link.send({ t: "close" }); setTimeout(link.stop, 300); }
    shut();
  }
  function shut() {
    if (stopTimer) stopTimer();
    if (mine) { mine.link.stop(); mine = null; }
    BQ.sound.music(null);
    try { sessionStorage.removeItem(KEEP); } catch (e) { /* storage is off */ }
    if (document.fullscreenElement) document.exitFullscreen();
    [...document.body.children].forEach((el) => { el.inert = false; });
    box.remove(); box = null; link = null; document.documentElement.classList.remove("bq-open");
  }
  function ask(question, yes, then) {   // a small box inside the game, because a browser pop-up would leave full screen
    const d = document.createElement("div"); d.className = "bq-ask"; d.setAttribute("role", "alertdialog"); d.setAttribute("aria-label", question);
    d.innerHTML = "<div><p>" + esc(question) + '</p><button type="button" class="bq-btn bq-btn--plain" data-no>Keep playing</button><button type="button" class="bq-btn bq-btn--stop" data-yes>' + esc(yes) + "</button></div>";
    box.appendChild(d); d.querySelector("[data-no]").focus();
    d.addEventListener("click", (e) => { if (e.target.closest("[data-yes]")) { d.remove(); then(); } else if (e.target.closest("[data-no]") || e.target === d) d.remove(); });
    d.addEventListener("keydown", (e) => { if (e.key === "Escape") d.remove(); });
  }
  function show(html, name, buttons) {
    if (stopTimer) { stopTimer(); stopTimer = null; }
    phase = name; box.dataset.phase = name; stage.innerHTML = html; stage.scrollTop = 0; foot.innerHTML = buttons || "";
    drawCode();
    const go = foot.querySelector("[data-main]"); if (go) go.focus({ preventScroll: true });
  }
  // The join address and code stay at the top of the screen during the game, so players can join late. The padlock closes and opens
  // the doors. Both go once the last question has been answered, because there is nothing left to join.
  function drawCode() {
    const on = phase === "question" || ((phase === "reveal" || phase === "map") && last && last.n + 1 < last.total), door = $("[data-door]"), says = locked ? "Open the doors" : "Close the doors";
    $("[data-code]").innerHTML = !on ? "" : locked ? '<span class="bq-late">Doors closed</span>' : '<span class="bq-late"><span class="bq-late-url">Join at <b>' + esc(location.host.replace(/^www\./, "")) + '/play</b></span><span class="bq-late-code">Code <b>' + code.slice(0, 3) + " " + code.slice(3) + "</b></span></span>";
    door.hidden = !on; door.title = says; door.setAttribute("aria-label", says);
    door.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 11h14v9H5zM8 11V7a4 4 0 0 1 ' + (locked ? "8 0v4" : "7.500-2") + '"/></svg>';
  }
  const press = (sel, fn) => { const b = foot.querySelector(sel); if (b) b.addEventListener("click", fn); };

  /* ---------- Launch pad: the join code and everyone who has joined ---------- */
  function qr(text) {
    if (!window.clQR) return "";
    const c = window.clQR.encode(text, "M"), n = c.size; let d = "";
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (c.grid[y][x]) d += "M" + (x + 3) + " " + (y + 3) + "h1v1h-1z";
    return '<svg class="bq-qr" viewBox="0 0 ' + (n + 6) + " " + (n + 6) + '" role="img" aria-label="QR code that opens the join page"><path fill="#fff" d="M0 0h' + (n + 6) + "v" + (n + 6) + 'H0z"/><path fill="#160b3f" shape-rendering="crispEdges" d="' + d + '"/></svg>';
  }
  function lobby() {
    show('<section class="bq-join"><div class="bq-join-how"><p>On your phone or computer, go to</p><p class="bq-url">' + esc(location.host.replace(/^www\./, "")) + '/play</p><p>and type this code</p><p class="bq-code">' + code.slice(0, 3) + " " + code.slice(3) + "</p></div>" + qr(joinUrl()) + '</section><h2 class="bq-quiz-title">' + esc(quizTitle) + '</h2><p class="bq-crew-count" data-crew-count role="status"></p><ul class="bq-crew" data-crew></ul>', "lobby",
      '<a class="bq-btn bq-btn--plain" href="' + esc(joinUrl()) + '" target="_blank" rel="noopener">Join on this computer</a><button type="button" class="bq-btn bq-btn--plain" data-lock></button><button type="button" class="bq-btn bq-btn--go" data-main disabled>Start the countdown</button>');
    press("[data-main]", () => { if (window.countPlay) window.countPlay(); link.send({ t: "next", n: -1 }); }); press("[data-lock]", () => link.send({ t: "lock", on: !locked }));
    $("[data-crew]").addEventListener("click", (e) => { const b = e.target.closest("[data-kick]"); if (b) ask("Remove " + b.dataset.name + " from the game?", "Remove", () => link.send({ t: "kick", id: b.dataset.kick })); });
    crew(); BQ.sound.music("lobby");
  }
  function crew() {
    if (phase !== "lobby") return;
    const list = $("[data-crew]"), have = new Set([...list.children].map((li) => li.dataset.id));
    [...list.children].forEach((li) => { if (!players.some((p) => p.id === li.dataset.id)) li.remove(); });
    players.forEach((p) => {
      let li = list.querySelector('[data-id="' + p.id + '"]');
      if (!li) { li = document.createElement("li"); li.dataset.id = p.id; list.appendChild(li); if (have.size || players.length === 1) BQ.sound.play("join"); }
      if (li.dataset.look !== p.ship + "|" + p.on) { li.dataset.look = p.ship + "|" + p.on; li.className = p.on ? "" : "is-away"; li.innerHTML = '<button type="button" data-kick="' + p.id + '" data-name="' + esc(p.name) + '" aria-label="Remove ' + esc(p.name) + '" title="Remove ' + esc(p.name) + '">' + BQ.ship(p.ship) + "<span>" + esc(p.name) + "</span></button>"; }
    });
    $("[data-crew-count]").textContent = players.length ? BQ.plural(players.length, "player") + " aboard" : "Waiting for the first player...";
    foot.querySelector("[data-main]").disabled = !players.length;
    foot.querySelector("[data-lock]").textContent = locked ? "Open the doors" : "Close the doors";
  }

  /* ---------- The host as a player: a second, ordinary player connection, so the server marks and ranks it like any other ---------- */
  const keep = () => { try { sessionStorage.setItem(KEEP, JSON.stringify(saved)); } catch (e) { /* storage is off */ } };
  function joinMe() {
    if (!myName || mine) return;
    const me = mine = { n: -1, done: -1, open: false, result: null };
    me.link = BQ.connect(code, () => ({ t: "resume", id: (saved.me || {}).id || "", token: (saved.me || {}).token || "" }), (m) => {
      if (!box || mine !== me) return;
      if (m.t === "rejoin") me.link.send({ t: "join", name: myName, ship: BQ.randomShip() });
      else if (m.t === "no" && m.why !== "full" && m.why !== "locked" && myName !== "Host") { myName = "Host"; me.link.send({ t: "join", name: myName, ship: BQ.randomShip() }); }   // a name the server refuses
      else if (m.t === "you") { saved.me = { id: m.id, token: m.token }; keep(); }
      else if (m.t === "q") me.n = m.n;
      else if (m.t === "locked") me.done = me.n;
      else if (m.t === "result") me.result = m;
      else if (m.t === "bye") { if (m.why === "kicked") { myName = saved.name = ""; keep(); mine = null; const el = box.querySelector("[data-you]"); if (el) el.remove(); const list = stage.querySelector(".bq-answers"); if (list) list.classList.remove("is-mine"); } return; }
      else return;
      paintMine();
    }, () => {});
  }
  function paintMine() {
    const el = box && box.querySelector("[data-you]");
    if (!el || !mine || !last) return;
    const r = mine.result;
    if (phase === "question") {
      const done = mine.done === last.n, can = mine.open && !done, list = stage.querySelector(".bq-answers");
      el.textContent = done ? "Your answer is in." : can ? "Your turn: press A to D (stays hidden) or tap." : "You are playing too.";
      list.classList.toggle("is-mine", can);
      [...list.children].forEach((li) => { if (can) { li.tabIndex = 0; li.setAttribute("role", "button"); } else { li.removeAttribute("tabindex"); li.removeAttribute("role"); } });
    } else if (r && r.n === last.n) el.textContent = "You: " + (r.right ? "correct" : r.answered ? "not this time" : "no answer") + ", " + (r.gain > 0 ? "+" : "") + BQ.points(r.gain) + " points. " + BQ.place(r.rank) + " of " + r.of + ".";
  }
  // Nothing on the screen shows which answer was picked, because the class can see it.
  function pick(i) {
    if (!mine || phase !== "question" || !mine.open || mine.done === last.n || i < 0 || i >= last.options.length || box.querySelector(".bq-ask")) return;
    mine.link.send({ t: "answer", n: last.n, c: i, boost: false });
    if (document.activeElement) document.activeElement.blur();   // a focus ring would give the choice away
    box.focus();
  }
  function keys(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const li = e.target.closest(".bq-answers.is-mine > li"), k = e.key.toLowerCase();
    if (li && (k === "enter" || k === " ")) { e.preventDefault(); return pick([...li.parentNode.children].indexOf(li)); }
    if (k.length === 1) pick("abcd".indexOf(k) >= 0 ? "abcd".indexOf(k) : "1234".indexOf(k));
  }

  /* ---------- Question ---------- */
  const answers = (options, extra) => '<ol class="bq-answers">' + options.map((o, i) => '<li class="bq-answer bq-a' + i + " " + (extra ? extra(i).cls : "") + '"><b>' + BQ.LETTERS[i] + "</b><span>" + esc(o) + "</span>" + (extra ? extra(i).html : "") + "</li>").join("") + "</ol>";
  function ask1(m) {
    last = m;
    show('<p class="bq-n">Question ' + (m.n + 1) + " of " + m.total + '</p><h2 class="bq-q">' + BQ.category(m) + esc(m.q) + "</h2>" + (m.img ? '<img class="bq-img" src="' + esc(m.img) + '" alt="' + esc(m.alt || "Picture for this question") + '">' : "") + '<p class="bq-ready" role="status"></p><div class="bq-live" hidden><div class="bq-fuel bq-fuel--big"><i></i><span class="bq-secs"></span></div>' + answers(m.options) + "</div>", "question",
      '<p class="bq-answered"><b data-a>0</b> of <span data-of>' + players.length + '</span> answered</p>' + (mine ? '<p class="bq-you" data-you role="status"></p>' : "") + '<button type="button" class="bq-btn bq-btn--plain" data-main>Show the answer now</button>');
    press("[data-main]", () => link.send({ t: "show", n: m.n }));
    BQ.sound.music(null);
    if (mine) { mine.open = false; paintMine(); }
    let shown = -1;
    const open = () => {
      $(".bq-ready").remove(); $(".bq-live").hidden = false; BQ.sound.play("go"); BQ.sound.music("think");
      if (mine) { mine.open = true; paintMine(); }
      const fuel = $(".bq-fuel"), bar = fuel.querySelector("i"), secs = $(".bq-secs"); shown = -1;
      stopTimer = BQ.timer(m.left - m.wait, m.secs * 1000, (s, share) => { bar.style.transform = "scaleX(" + share + ")"; if (s !== shown) { shown = s; secs.textContent = s; fuel.classList.toggle("is-low", s <= 5); if (s <= 5 && s > 0) BQ.sound.play("tick"); } });
    };
    if (m.wait > 0) stopTimer = BQ.timer(m.wait, m.wait, (s) => { if (s !== shown && s > 0) { shown = s; $(".bq-ready").innerHTML = s > 3 ? "Get ready" : "<b>" + s + "</b>"; if (s <= 3) BQ.sound.play("count"); } }, open); else open();
  }

  /* ---------- Answer ---------- */
  function reveal(m) {
    last = m; BQ.sound.music(null); BQ.sound.play("reveal");
    const none = m.players - m.counts.reduce((a, b) => a + b, 0);
    show('<p class="bq-n">Question ' + (m.n + 1) + " of " + m.total + '</p><h2 class="bq-q bq-q--small">' + BQ.category(m) + esc(m.q) + '</h2><ol class="bq-answers"><li class="bq-answer is-right bq-a' + m.correct + '"><b>' + BQ.LETTERS[m.correct] + "</b><span>" + esc(m.options[m.correct]) + "</span></li></ol>" +
      (m.explain ? '<p class="bq-explain">' + esc(m.explain) + "</p>" : "") + '<p class="bq-facts">' + m.counts[m.correct] + " of " + m.players + " right" + (none ? ", " + none + " did not answer" : "") + (m.boosted ? ", " + BQ.plural(m.boosted, "booster") + " used" : "") + "</p>" + (mine ? '<p class="bq-facts" data-you role="status"></p>' : ""), "reveal",
      '<button type="button" class="bq-btn bq-btn--go" data-main>' + "Flight map</button>");
    press("[data-main]", () => map(m));
    paintMine();
  }

  /* ---------- Flight map: ships fly up as they score, and the class fills one fuel tank together ---------- */
  function map(m) {
    const end = m.n + 1 >= m.total, top = Math.max(1, ...m.board.map((p) => p.score)), goal = Math.max(top, m.total * 1500), high = (s) => Math.max(0, Math.min(1, s / goal));
    show('<div class="bq-map"><div class="bq-sky"><span class="bq-moon" aria-hidden="true"></span><ol class="bq-lanes">' + m.board.map((p, i) => '<li><span class="bq-climb" style="--from:' + high(before[p.id] || 0) + ";--to:" + high(p.score) + '">' + BQ.ship(p.ship) + (p.streak > 2 ? '<i class="bq-streak">' + p.streak + " in a row</i>" : "") + "</span><b>" + (i + 1) + ". " + esc(p.name) + "</b><small>" + BQ.points(p.score) + "</small></li>").join("") + "</ol></div>" +
      '<aside class="bq-tank"><h2>Class fuel</h2><div class="bq-tank-tube" role="img" aria-label="' + Math.round(m.fuel * 100) + ' percent of answers right. The mission needs ' + Math.round(m.mission * 100) + ' percent."><i style="--to:' + m.fuel + '"></i><span style="bottom:' + m.mission * 100 + '%">Moon</span></div><p><b>' + Math.round(m.fuel * 100) + "%</b> of answers right</p></aside></div>", "map",
      '<button type="button" class="bq-btn bq-btn--plain" data-stop' + (end ? " hidden" : "") + '>Finish early</button><button type="button" class="bq-btn bq-btn--go" data-main>' + (end ? "Final launch" : "Next question") + "</button>");
    m.board.forEach((p) => { before[p.id] = p.score; });
    BQ.sound.play("fly");
    press("[data-main]", () => link.send(end ? { t: "finish" } : { t: "next", n: m.n })); press("[data-stop]", () => ask("Finish now and show the final scores?", "Finish", () => link.send({ t: "finish" })));
  }

  /* ---------- The end: the class rocket, the top five and what to teach again ---------- */
  function end(m, again) {   // again: coming back from the full report, so no second launch
    finalData = m; const won = m.fuel >= m.mission, played = m.questions.filter((q) => q.played), n = m.results.length;
    const hard = played.map((q, i) => ({ q: q, i: i })).filter((x) => x.q.right < x.q.of).sort((a, b) => a.q.right / a.q.of - b.q.right / b.q.of).slice(0, 3);
    show('<div class="bq-final ' + (won ? "is-won" : "is-lost") + (again ? " is-again" : "") + '"><div class="bq-launch" aria-hidden="true"><span class="bq-moon"></span><span class="bq-rocket">' + BQ.ship(0) + '</span></div><h2 class="bq-mission">' + (won ? "Mission complete!" : "So close to the Moon!") + "</h2><p>The class got " + Math.round(m.fuel * 100) + "% of answers right. " + (won ? "That is enough fuel to reach the Moon." : "The Moon needs " + Math.round(m.mission * 100) + "%. Try again to get there.") + "</p>" +
      '<ol class="bq-podium">' + m.results.slice(0, 5).map((p, i) => '<li class="bq-p' + (i + 1) + '">' + BQ.ship(p.ship) + "<b>" + esc(p.name) + "</b><span>" + BQ.points(p.score) + '</span><i>' + BQ.place(i + 1) + "</i></li>").join("") + "</ol>" +
      (saved.me ? m.results.map((p, i) => (p.id === saved.me.id ? "<p>You finished <b>" + BQ.place(i + 1) + "</b> of " + n + ".</p>" : "")).join("") : "") +
      (hard.length ? '<section class="bq-hard"><h3>Worth going over again</h3><ul>' + hard.map((x) => "<li><b>" + x.q.right + " of " + x.q.of + " right</b> " + esc(x.q.q) + "<br>Answer: " + esc(x.q.options[x.q.correct]) + "</li>").join("") + "</ul></section>" : "") + "</div>", "end",
      '<button type="button" class="bq-btn bq-btn--plain" data-save>Download the results</button><button type="button" class="bq-btn bq-btn--plain" data-report>Full report</button><button type="button" class="bq-btn bq-btn--go" data-main>Close the game</button>');
    press("[data-save]", save); press("[data-report]", report); press("[data-main]", quit);
    if (again) return;
    BQ.sound.music(null); BQ.sound.play("launch"); setTimeout(() => { if (box && phase === "end") { BQ.sound.play("win"); BQ.confetti(box, 120); } }, BQ.calm ? 0 : 2200);
  }
  // The full report: the share of right and wrong answers across all players, then everyone by number of right answers.
  // A player who joined late is only marked on the questions they were there for.
  function report() {
    const m = finalData, asked = m.questions.filter((q) => q.played).length, had = (p) => m.questions.filter((q, i) => q.played && p.answers[i] !== -2).length, all = m.results.reduce((t, p) => t + had(p), 0);
    const right = m.results.reduce((t, p) => t + p.right, 0), pc = all ? Math.round(100 * right / all) : 0;
    const list = m.results.slice().sort((a, b) => b.right - a.right || b.score - a.score);
    let place = 0;   // players with the same number right share a place
    show('<div class="bq-report"><h2 class="bq-mission">Full report</h2><p class="bq-facts">' + BQ.plural(m.results.length, "player") + ", " + BQ.plural(asked, "question") + "</p>" +
      '<div class="bq-shares"><p><b>' + pc + '%</b>correct on average</p><p><b>' + (all ? 100 - pc : 0) + '%</b>incorrect on average</p></div><p class="bq-note">A question with no answer counts as incorrect.' + (all < asked * m.results.length ? " Questions asked before a player joined are not counted." : "") + "</p>" +
      '<table><thead><tr><th scope="col">Rank</th><th scope="col">Player</th><th scope="col">Correct</th><th scope="col">Score</th></tr></thead><tbody>' +
      list.map((p, i) => { if (!i || p.right !== list[i - 1].right) place = i + 1; return "<tr" + (saved.me && p.id === saved.me.id ? ' class="is-me"' : "") + "><td>" + place + "</td><td>" + esc(p.name) + "</td><td>" + p.right + " of " + had(p) + (had(p) < asked ? " (joined late)" : "") + "</td><td>" + BQ.points(p.score) + "</td></tr>"; }).join("") + "</tbody></table></div>", "end",
      '<button type="button" class="bq-btn bq-btn--plain" data-save>Download the results</button><button type="button" class="bq-btn bq-btn--go" data-main>Back to final scores</button>');
    press("[data-save]", save); press("[data-main]", () => end(m, true));
  }
  // Results as a CSV file. A cell that starts with = + - or @ gets a ' first, so a spreadsheet shows it instead of running it.
  function save() {
    const cell = (v) => { v = String(v); if (/^[=+\-@\t]/.test(v) && isNaN(v)) v = "'" + v; return '"' + v.replace(/"/g, '""') + '"'; }, m = finalData;
    const played = m.questions.filter((q) => q.played);
    const rows = [["Place", "Name", "Score", "Right answers"].concat(played.map((q, i) => (i + 1) + ". " + q.q))].concat(m.results.map((p, i) => [i + 1, p.name, p.score, p.right].concat(played.map((q, k) => (p.answers[k] === -2 ? "Joined later" : p.answers[k] < 0 ? "No answer" : (p.answers[k] === q.correct ? "Right" : "Wrong: " + q.options[p.answers[k]]))))));
    rows.push(["", "Number right", "", ""].concat(played.map((q) => q.right)));
    const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["\ufeff" + rows.map((r) => r.map(cell).join(",")).join("\r\n")], { type: "text/csv" }));
    a.download = (m.title.replace(/[^A-Za-z0-9 _-]+/g, "").trim() || "Quiz") + " results.csv"; box.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }

  /* ---------- Messages and start-up ---------- */
  function onMessage(m, quiz) {
    if (!box) return;
    if (m.t === "bye") {
      const why = { moved: "This game was opened in another tab.", expired: "The game reached its time limit and has closed.", nogame: "That game has finished." }[m.why] || "The game has closed.";
      BQ.sound.music(null); show('<p class="bq-message">' + why + "</p>", "end", '<button type="button" class="bq-btn bq-btn--go" data-main>Back to the builder</button>'); return press("[data-main]", shut);
    }
    if (m.t === "room") {
      quizTitle = m.title;
      if (m.phase === "setup" && quiz) {   // a new game: send the questions, then the pictures one by one
        link.send({ t: "quiz", madeUp: quiz.madeUp, quiz: { title: quiz.title, questions: quiz.questions.map((q) => ({ q: q.q, options: q.options, correct: q.correct, secs: q.secs, explain: q.explain, cat: q.cat, alt: q.alt })) } });
        quiz.questions.forEach((q, i) => { if (q.img) link.send({ t: "img", i: i, data: q.img }); });
        link.send({ t: "ready" });
      } else { if (m.phase === "lobby") lobby(); if (m.phase !== "end") joinMe(); }
    } else if (m.t === "crew") { players = m.players; locked = m.locked; if (phase === "lobby") crew(); else drawCode(); }
    else if (m.t === "q") ask1(m);
    else if (m.t === "count") { if (phase === "question") { $("[data-a]").textContent = m.a; $("[data-of]").textContent = m.of; } }
    else if (m.t === "reveal") { if (phase === "map" && last && last.n === m.n) return; reveal(m); }   // a reconnect on the flight map stays there
    else if (m.t === "end") { if (phase !== "end") end(m); }
    else if (m.t === "badquiz") { show('<p class="bq-message">Something in this quiz could not be read. Close the game and check each question.</p>', "end", '<button type="button" class="bq-btn bq-btn--go" data-main>Back to the builder</button>'); press("[data-main]", quit); }
  }
  function connect(quiz) {
    link = BQ.connect(code, () => ({ t: "host", key: hostKey }), (m) => onMessage(m, quiz), (ok) => { if (box) $("[data-offline]").hidden = ok; });
  }
  // Starts a new game. Resolves to an error message, or "" when the game has started.
  BQ.host = async (quiz) => {
    BQ.sound.wake();
    let r; try { r = await fetch("/api/game", { method: "POST" }); } catch (e) { return "Could not reach the game server. Check your internet connection."; }
    if (r.status === 429) return "Too many games were started in the last minute. Wait a minute, then try again.";
    if (!r.ok) return "The game server is not available right now. Please try again later.";
    const d = await r.json(); code = d.code; hostKey = d.hostKey; players = []; before = {}; last = null; locked = false;
    myName = quiz.hostName || ""; saved = { code: code, hostKey: hostKey, name: myName }; keep();
    build(); show('<p class="bq-message">Fuelling up...</p>', "setup"); connect(quiz);
    return "";
  };
  // If the host reloads the page in the middle of a game, the builder offers to go back to it.
  BQ.hostSaved = () => { try { return JSON.parse(sessionStorage.getItem(KEEP)); } catch (e) { return null; } };
  BQ.hostResume = () => { const d = BQ.hostSaved(); if (!d) return; BQ.sound.wake(); code = d.code; hostKey = d.hostKey; saved = d; myName = d.name || ""; players = []; before = {}; build(); show('<p class="bq-message">Going back to your game...</p>', "setup"); connect(null); };
})();
