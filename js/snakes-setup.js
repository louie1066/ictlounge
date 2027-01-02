/* Snakes and Ladders, the page (tools/snakes-and-ladders.html). The questions are chosen in Live Quiz Maker's builder (js/quiz-builder.js).
   This file adds what the board game needs:
   1. Importing more kinds of file   2. Suggesting missing wrong answers   3. The Play buttons, and joining with a code */
(function () {
  "use strict";
  const root = document.querySelector("[data-blastoff]"), BQ = window.BQ, S = window.SnakesGame;
  if (!root || !BQ || !BQ.builder || !S) return;
  const $ = (s) => root.querySelector(s), b = BQ.builder, esc = BQ.esc, esc120 = (s) => s.slice(0, 120);

  /* ---------- 1. Files ---------- */
  BQ.importFile = async (file) => {
    b.say("Reading " + file.name + "...");
    try {
      const read = await window.FlashRead.read(file), lines = read.kind === "txt" ? (await textOf(file)).split(/\r?\n/) : null, found = window.QuizImport.find(read, lines);
      const before = b.filled().length;
      if (found.rows) b.importRows(found.rows);
      else {
        const good = [], bad = [];
        found.items.forEach((x, i) => {
          const q = b.blank(), o = x.options.map(esc120), right = esc120(x.right), at = o.indexOf(right);
          if (x.q.length > 240 || (x.right.length > 120)) return bad.push("Question " + (i + 1) + ": too long.");
          if (at < 0 && right) o.unshift(right);
          q.q = x.q; q.options = o.concat(["", "", "", ""]).slice(0, 4); q.correct = right ? Math.max(0, at) : -1; q.explain = x.explain.slice(0, 300); good.push(q);
        });
        if (!good.length) return b.say(bad.length ? "The questions in that file are too long. A question can have 240 characters and an answer 120." : "No questions were found in that file. Use one line for each question and its answer, or a question followed by A) B) C) D) and \"Answer: B\".", true);
        b.add(good, bad);
      }
      const added = b.filled().length - before, blind = b.quiz().questions.filter((q) => q.correct < 0).length;
      if (added > 0) await fill(BQ.plural(added, "question") + " added." + (blind ? " The file does not say which answer is right for " + blind + " of them, so choose it on each card." : ""));
    } catch (e) { b.say(e && e.friendly ? e.message : "That file could not be read. Try saving it again, or use another file.", true); }
  };
  const textOf = async (f) => { const x = await f.arrayBuffer(); try { return new TextDecoder("utf-8", { fatal: true }).decode(x); } catch (e) { return new TextDecoder("windows-1252").decode(x); } };

  /* ---------- 2. Missing wrong answers ---------- */
  let bank = null;
  async function loadBank() {   // every ready-made question and key word on the site, loaded once and only when it is needed
    const get = async (path) => { const r = await fetch(path); return r.ok ? r.json() : null; }, units = await get("quiz-sets/units.json"); if (!units) throw new Error("bank");
    return window.QuizOptions.index(await Promise.all(units.map(async (p) => { const [quiz, cards] = await Promise.all([get("quiz-sets/" + p.k + ".json"), get("card-sets/" + p.k + ".json")]); return { quiz: quiz, cards: cards }; })));
  }
  const right = (q) => (q.options[q.correct] || "").trim(), gaps = (q) => (q.q.trim() && right(q) ? q.options.filter((o) => !o.trim()).length : 0);
  async function fill(first) {
    const qs = b.quiz().questions, todo = qs.filter(gaps); let done = 0, short = 0;
    if (todo.length) {
      try { bank = bank || await loadBank(); } catch (e) { return b.say((first ? first + " " : "") + "The wrong answers could not be made. Check your internet connection, then press the button again.", true); }
      todo.forEach((q) => {
        const made = window.QuizOptions.suggest({ q: q.q, right: right(q), wrong: q.options.filter((o, i) => i !== q.correct && o.trim()) }, gaps(q), bank, qs.filter((x) => x !== q && right(x)).map((x) => ({ q: x.q, right: right(x) })));
        made.forEach((w) => { q.options[q.options.findIndex((o) => !o.trim())] = w; });
        if (made.length) { q.check = (q.check ? q.check + ", " : "") + made.join(", "); q.check = q.check.slice(0, 300); done++; }
        if (gaps(q)) short++;
      });
    }
    b.draw();
    b.say([first, done ? "Wrong answers were added to " + BQ.plural(done, "question") + ". Check them before you play." : "", short ? BQ.plural(short, "question still needs", "questions still need") + " your own wrong answers, because there are not enough related words to make believable ones." : ""].filter(Boolean).join(" "), !!short);
    bar();
    if (first) ($("[data-fill]").hidden ? $("[data-list] .bb-card") : $("[data-fill]")).scrollIntoView({ behavior: BQ.calm ? "auto" : "smooth" });   // down to the new questions
  }
  // The bar in "3. Check your questions": how many wrong answers are missing, and how many suggestions still need checking.
  function bar() {
    if (enough.show) enough.show();
    const qs = b.quiz().questions, need = qs.filter(gaps).length, look = qs.filter((q) => q.check).length, el = $("[data-fill]");
    el.hidden = !need && !look;
    // The orange button is the next thing to do: Play and Start once there are questions and nothing is left to check.
    const go = b.filled().length > 0 && !need && !look && enough(); $("[data-to-play]").classList.toggle("is-next", go); $("[data-start-game]").classList.toggle("is-next", go);
    const html = (need ? "<p>" + BQ.plural(need, "question does", "questions do") + ' not have four answers yet.</p><button type="button" class="quiz-button" data-make>Suggest the missing wrong answers</button>' : "") +
      (look ? "<p><strong>" + BQ.plural(look, "question has", "questions have") + ' suggested wrong answers to check.</strong> Open each card. An answer must not be right as well.</p><ul class="sl-look">' + qs.filter((q) => q.check).map((q) => "<li><b>" + esc(q.q) + "</b><br>Right: " + esc(right(q)) + "<br>Suggested: " + esc(q.check) + "</li>").join("") + '</ul><button type="button" class="quiz-button pdf-secondary" data-accept>I have checked them all</button>' : "");
    if (el.innerHTML !== html) el.innerHTML = html;
  }
  $("[data-fill]").addEventListener("click", (e) => {
    if (e.target.closest("[data-make]")) { e.target.disabled = true; fill(""); }
    if (e.target.closest("[data-accept]")) { b.quiz().questions.forEach((q) => { q.check = ""; }); b.draw(); bar(); b.say("All the suggested answers are accepted."); }
  });
  function enough() { return enough.test ? enough.test() : true; }   // section 3 fills this in
  BQ.quizChanged = bar; bar();   // the builder calls this a moment after every change

  /* ---------- 3. Playing ---------- */
  const note = (text, bad) => { const n = $("[data-play-note]"); n.textContent = text; n.classList.toggle("is-bad", !!bad); };
  // Penalty Shootout needs enough questions for every player: the choice in "Questions for each player" on the page.
  const each = () => { const el = $("[data-each-player]"); return el ? Number(el.value) : 0; };
  // Archery Quiz can have 2 to 4 devices ("remote-3" in the Players list). party: how many are in a game that is waiting for new questions.
  let party = 2;
  const seats = () => Number(count.value.slice(7)) || 0, players = () => (S.waiting() ? party : mode === "remote" ? seats() || 2 : Number(count.value) || 1), wanted = () => each() * players();
  const whole = () => b.filled().filter((q) => q.q.trim() && right(q) && !gaps(q)).length;   // questions that are ready to use
  const most = Number(root.dataset.max) || 30;   // the most questions a game can hold
  const few = () => wanted() > most ? "A game can have " + most + " questions at most. With " + players() + " players, choose " + Math.floor(most / players()) + " or fewer for each player." : "You have " + BQ.plural(whole(), "question") + " ready. " + (players() > 1 ? ["Two", "Three", "Four"][players() - 2] + " players need " + wanted() + ", so each player gets " + each() + "." : "You need " + wanted() + ".") + " Add " + (wanted() - whole()) + " more in step 2" + (each() > 5 ? ", or choose fewer questions for each player." : ".");
  function need() { const el = $("[data-need]"); if (!el) return; const short = whole() < wanted(); el.textContent = short ? few() : "You have " + BQ.plural(whole(), "question") + " ready. That is enough to play."; el.classList.toggle("is-short", short); }
  const ready = () => { const qs = b.readyToPlay(); if (qs && qs.length < wanted()) { note(few(), true); return null; } return qs; };
  const limit = () => Number($("[data-limit]").value);
  const bounce = () => !!($("[data-bounce]") && $("[data-bounce]").checked);   // Penalty Shootout has no such box
  // Step 1 chooses how to play and glides to the next thing to do: adding questions, or starting if there are some already.
  // The same choice can be changed in step 4, from the Players list.
  const START = { 1: "Start the game", local: "Start the game", remote: "Create the game and get a code" };
  const glide = (el, focus) => { focus.focus({ preventScroll: true }); el.scrollIntoView({ behavior: BQ.calm ? "auto" : "smooth" }); };
  const heading = (id) => { const h = $(id); h.tabIndex = -1; glide(h.closest("section"), h); };
  const count = $("[data-players-count]");
  let mode = "1";
  function choose(m) {
    mode = m; root.querySelectorAll("[data-mode]").forEach((el) => el.setAttribute("aria-pressed", el.dataset.mode === m));
    if (m === "1") count.value = m;
    else if (m === "local" && !(Number(count.value) > 1)) count.value = "2";
    else if (m === "remote" && !/^remote/.test(count.value)) count.value = count.querySelector('[value^="remote"]').value;
    $("[data-start-game]").textContent = START[m]; if (each()) { note(""); bar(); }
  }
  enough.show = need; enough.test = () => whole() >= wanted(); if ($("[data-each-player]")) $("[data-each-player]").addEventListener("change", () => { note(""); bar(); });
  choose(mode); count.addEventListener("change", () => choose(/^remote/.test(count.value) ? "remote" : count.value === "1" ? "1" : "local"));
  root.querySelectorAll("[data-mode]").forEach((el) => el.addEventListener("click", () => { choose(el.dataset.mode); if (b.filled().length) glide($(".bb-play"), $("[data-start-game]")); else heading("#bb-step1"); }));
  $("[data-open-saved]").addEventListener("click", () => $("[data-open]").click());
  $("[data-start-game]").addEventListener("click", async (e) => {
    const qs = ready(); if (!qs) return; note("");
    if (mode !== "remote") return S.local(Number(count.value), qs, limit(), each(), bounce());
    e.target.disabled = true; note("Starting your game..."); const error = await S.host(qs, limit(), each(), bounce(), seats()); e.target.disabled = false; note(error, !!error);
  });
  const waiting = (on) => { $("[data-waiting]").hidden = !on; $("[data-start]").hidden = $("[data-how]").hidden = on; };   // between two games on separate devices
  $("[data-next-game]").addEventListener("click", () => { const qs = ready(); if (!qs) return; waiting(false); S.next(qs, limit(), each(), bounce()); });
  $("[data-end-game]").addEventListener("click", () => S.end());
  S.page.change = (others) => {   // others: the names of the players on other devices.  "Change questions" on the performance card
    if (others) { party = others.length + 1; waiting(true); $("[data-waiting] p").textContent = (others.length === 1 ? others[0] + " is" : "The other players are") + " waiting. Choose the questions, then carry on. You all keep your names" + ((window.BoardKind || {}).plain ? "." : " and characters."); }
    heading("#bb-step1");
  };
  S.page.closed = (text) => { waiting(false); note(text || ""); if (/[?&]code=/.test(location.search)) history.replaceState(null, "", location.pathname); };

  const join = $("[data-join]");
  join.addEventListener("submit", (e) => {
    e.preventDefault(); const code = join.elements.code.value.replace(/\D/g, ""), why = join.querySelector("[role=alert]");
    why.textContent = code.length === 6 ? "" : "The code has 6 numbers."; if (code.length === 6) S.join(code);
  });
  // A link or QR code with ?code= joins at once. A reload in the middle of a game goes back to it.
  const given = (/[?&]code=(\d{6})\b/.exec(location.search) || [])[1], saved = S.saved();
  if (saved && (!given || given === saved.code)) S.join(saved.code, saved.token); else if (given) S.join(given);
  // computelounge.com/snakes opens this page at #join: the cursor waits in the code box.
  else if (location.hash === "#join") addEventListener("load", () => setTimeout(() => join.elements.code.focus({ preventScroll: true }), 300));   // after the browser has jumped to the box
})();
