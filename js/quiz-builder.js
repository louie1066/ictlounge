/* Blast Off Quiz, the builder (tools/blast-off-quiz.html). Makes the list of questions, then hands it to BQ.host (js/quiz-host.js).
   1. The quiz and its draft copy   2. Question cards   3. Pictures   4. CSV import and template   5. Quiz files and ready-made quizzes
   6. Checking and starting. The quiz stays in the visitor's browser until they press Launch. */
(function () {
  "use strict";
  const root = document.querySelector("[data-blastoff]"), BQ = window.BQ;
  if (!root || !BQ) return;
  root.hidden = false;
  const $ = (s) => root.querySelector(s), esc = BQ.esc, DRAFT = "computelounge-blast-off-draft", MAX = 30, TIMES = [10, 15, 20, 30, 45, 60, 90, 120];
  let sayTimer = 0;
  const list = $("[data-list]"), say = (text, bad) => { const m = $("[data-message]"); m.textContent = text; m.classList.toggle("is-bad", !!bad); clearTimeout(sayTimer); sayTimer = setTimeout(() => { m.textContent = ""; }, 5000); };   // it floats over the list, so it does not stay
  BQ.sound.init("bq-host-muted", false);

  /* ---------- 1. The quiz ---------- */
  let quiz = { title: "", questions: [] }, open = 0, saveTimer = 0;
  let picking = false, undo = null; const picked = new Set();   // choosing questions to delete, and the last ones deleted
  const blank = () => ({ q: "", options: ["", "", "", ""], correct: 0, secs: Number($("[data-secs]").value), explain: "", img: "", alt: "", check: "" });   // "check" is the sentence from the notes behind a question AI wrote. It is emptied when the teacher accepts it.
  const empty = (q) => !q.q.trim() && !q.options.some((o) => o.trim()) && !q.img;
  // A short text that changes whenever the quiz does, used to see if there is anything to save. Long pictures are sampled.
  const mark = () => JSON.stringify([quiz.title.trim(), quiz.questions.filter((q) => !empty(q)).map((q) => [q.q, q.options, q.correct, q.secs, q.explain, q.alt, q.img.length, q.img.slice(q.img.length / 2, q.img.length / 2 + 60), q.img.slice(-60)].concat(q.check ? [q.check] : []))]);
  function keep() {   // the draft is saved a moment after the last change
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => {
      if (BQ.quizChanged) BQ.quizChanged();   // js/quiz-teacher.js shows "Saved" or "Not saved"
      if (quiz.questions.every(empty)) return;   // the last real quiz stays stored, so it can be brought back after a refresh
      try { localStorage.setItem(DRAFT, JSON.stringify(quiz)); } catch (e) {
        try { localStorage.setItem(DRAFT, JSON.stringify({ title: quiz.title, questions: quiz.questions.map((q) => Object.assign({}, q, { img: "" })) })); } catch (e2) { /* storage is off or full */ }
      }
    }, 400);
  }
  // The answers that are filled in, with the right one's new position. Gaps are allowed, so a card with A, B and D filled in works.
  function tidy(q) {
    const options = [], filled = q.options.map((o) => o.trim()); let correct = -1;
    filled.forEach((o, i) => { if (o) { if (i === q.correct) correct = options.length; options.push(o); } });
    return { q: q.q.trim(), options: options, correct: correct, secs: q.secs, explain: q.explain.trim(), img: q.img, alt: q.alt.trim() };
  }
  function problem(q) {
    const t = tidy(q);
    if (!t.q) return "Type the question.";
    if (t.options.length < 2) return "Type at least 2 answers.";
    if (t.correct < 0) return "Choose which answer is right.";
    if (new Set(t.options.map((o) => (o.length <= 3 ? o : o.toLowerCase()))).size < t.options.length) return "Two answers are the same.";   // short ones keep capitals: BB, Bb and bb are different
    return "";
  }
  const stateOf = (q) => (problem(q) ? "Not finished" : q.check ? "Check this" : "Ready");

  /* ---------- 2. Question cards ---------- */
  function card(q, i) {
    const bad = problem(q), id = "bb-" + i;
    if (picking) return '<li class="bb-card' + (picked.has(q) ? " is-picked" : "") + '" data-i="' + i + '"><label class="bb-open"><input type="checkbox" data-pick' + (picked.has(q) ? " checked" : "") + "><b>" + (i + 1) + "</b><span>" + (esc(q.q) || "New question") + '</span><em class="' + (bad || q.check ? "is-bad" : "is-ok") + '">' + stateOf(q) + "</em></label></li>";
    return '<li class="bb-card' + (i === open ? " is-open" : "") + '" data-i="' + i + '"><div class="bb-head"><button type="button" class="bb-open" aria-expanded="' + (i === open) + '" data-do="open"><b>' + (i + 1) + '</b><span data-head>' + (esc(q.q) || "New question") + '</span><em data-state class="' + (bad || q.check ? "is-bad" : "is-ok") + '">' + stateOf(q) + "</em></button></div>" +
      (i !== open ? "" : '<div class="bb-body"><div class="np-field"><label for="' + id + '-q">Question</label><textarea id="' + id + '-q" class="pdf-text" data-f="q" rows="2" maxlength="240">' + esc(q.q) + "</textarea></div>" +
      '<fieldset class="bb-options"><legend>Answers. Mark the right one with the circle.</legend>' + q.options.map((o, k) => '<div class="bb-option bq-a' + k + '"><label class="bb-right"><input type="radio" name="' + id + '-right" data-right="' + k + '"' + (q.correct === k ? " checked" : "") + '><span class="visually-hidden">Answer ' + BQ.LETTERS[k] + ' is right</span></label><b aria-hidden="true">' + BQ.LETTERS[k] + '</b><input type="text" class="pdf-text" data-o="' + k + '" maxlength="120" value="' + esc(o) + '" aria-label="Answer ' + BQ.LETTERS[k] + '"' + (k > 1 ? ' placeholder="Optional"' : "") + "></div>").join("") + "</fieldset>" +
      '<div class="bb-row"><div class="np-field bb-time"><label for="' + id + '-s">Time to answer</label><select id="' + id + '-s" class="pdf-text" data-f="secs">' + TIMES.concat(TIMES.includes(q.secs) ? [] : [q.secs]).sort((a, b) => a - b).map((t) => '<option value="' + t + '"' + (t === q.secs ? " selected" : "") + ">" + t + " seconds</option>").join("") + "</select></div>" +
      '<div class="np-field"><label for="' + id + '-e">Why it is right (optional, shown after the question)</label><input id="' + id + '-e" type="text" class="pdf-text" data-f="explain" maxlength="300" value="' + esc(q.explain) + '"></div></div>' +
      (q.check ? '<div class="bb-verify"><p><strong>Check this question.</strong> AI wrote it, and AI can mark a wrong answer as right. It used this sentence from your notes:</p><blockquote>' + esc(q.check) + '</blockquote><div class="nt-buttons"><button type="button" class="quiz-button" data-do="accept">Accept</button><button type="button" class="quiz-button pdf-secondary" data-do="delete">Delete</button></div></div>' : "") +
      '<div class="bb-pic">' + (q.img ? '<img src="' + esc(q.img) + '" alt=""><div class="np-field"><label for="' + id + '-a">Describe the picture, for anyone who cannot see it</label><input id="' + id + '-a" type="text" class="pdf-text" data-f="alt" maxlength="160" value="' + esc(q.alt) + '"></div>' : "") + '<button type="button" class="quiz-button pdf-secondary" data-do="pic">' + (q.img ? "Change the picture" : "Add a picture") + "</button>" + (q.img ? '<button type="button" class="quiz-button pdf-secondary" data-do="nopic">Remove the picture</button>' : "") + "</div>" +
      '<p class="bb-problem" data-problem>' + esc(empty(q) ? "" : bad) + '</p><div class="bb-tools"><button type="button" class="pdf-small" data-do="up"' + (i ? "" : " disabled") + '>Move up</button><button type="button" class="pdf-small" data-do="down"' + (i < quiz.questions.length - 1 ? "" : " disabled") + '>Move down</button><button type="button" class="pdf-small" data-do="copy">Copy</button><button type="button" class="pdf-small" data-do="delete">Delete</button></div></div>') + "</li>";
  }
  function draw(focus) {
    if (!quiz.questions.length) quiz.questions.push(blank());
    open = Math.min(open, quiz.questions.length - 1);
    if (open >= 0 || quiz.questions.every(empty)) picking = false;   // something else opened a card, so selecting is over
    if (undo && undo.quiz !== quiz) undo = null;   // deleted questions only go back into the quiz they came from
    $("[data-undo]").hidden = !undo;
    const none = open < 0 && quiz.questions.length === 1 && empty(quiz.questions[0]);   // nothing written yet: show no card
    list.innerHTML = none ? "" : quiz.questions.map(card).join(""); $("[data-title]").value = quiz.title;
    count(); keep();
    if (focus) { const el = list.querySelector(".is-open " + focus) || list.querySelector(".is-open textarea"); if (el) el.focus(); }
  }
  function count() {
    const n = quiz.questions.filter((q) => !empty(q)).length, ok = quiz.questions.filter((q) => !problem(q)).length, look = quiz.questions.filter((q) => q.check).length;
    $("[data-count]").textContent = BQ.plural(n, "question") + (ok < n ? ", " + (n - ok) + " not finished" : "") + (look ? ", " + look + " to check" : "") + ". The most is " + MAX + ".";
    $("[data-add]").disabled = quiz.questions.length >= MAX;
    $("[data-play-bar]").hidden = !n || picking; $("[data-play-count]").textContent = BQ.plural(n, "question");
    $("[data-wipe]").hidden = $("[data-save-low]").hidden = quiz.questions.every(empty);
    $("[data-shuffle]").hidden = $("[data-select]").hidden = picking || quiz.questions.length < 2; $("[data-pick-bar]").hidden = !picking;
    if (!picking) return;
    const chosen = quiz.questions.filter((q) => picked.has(q)).length, all = chosen === quiz.questions.length;
    $("[data-pick-count]").textContent = chosen + " selected"; $("[data-pick-all]").textContent = all ? "Select none" : "Select all";
    $("[data-pick-delete]").disabled = !chosen;
  }
  const at = (el) => Number(el.closest("[data-i]").dataset.i);
  function changed(el) {   // updates one card in place, so the typing cursor does not move
    const i = at(el), q = quiz.questions[i], li = el.closest("li"), bad = problem(q), state = li.querySelector("[data-state]");
    li.querySelector("[data-head]").textContent = q.q || "New question"; state.textContent = stateOf(q); state.className = bad || q.check ? "is-bad" : "is-ok";
    li.querySelector("[data-problem]").textContent = empty(q) ? "" : bad; count(); keep();
  }
  list.addEventListener("input", (e) => {
    const el = e.target, q = quiz.questions[at(el)];
    if (picking) { if (el.checked) picked.add(q); else picked.delete(q); el.closest("li").classList.toggle("is-picked", el.checked); return count(); }
    if (el.dataset.f) q[el.dataset.f] = el.dataset.f === "secs" ? Number(el.value) : el.value;
    else if (el.dataset.o) q.options[el.dataset.o] = el.value;
    else if (el.dataset.right) q.correct = Number(el.dataset.right);
    changed(el);
  });
  list.addEventListener("click", (e) => {
    const b = e.target.closest("[data-do]"); if (!b) return;
    const i = at(b), qs = quiz.questions, does = b.dataset.do;
    if (does === "open") { open = open === i ? -1 : i; return draw(open < 0 ? "" : "textarea"); }
    if (does === "pic") { picFor = i; return $("[data-pic-file]").click(); }
    if (does === "nopic") { qs[i].img = qs[i].alt = ""; return draw("[data-do=pic]"); }
    if (does === "up" || does === "down") { const j = i + (does === "up" ? -1 : 1); [qs[i], qs[j]] = [qs[j], qs[i]]; open = j; return draw("[data-do=" + does + "]:not(:disabled)"); }
    if (does === "copy") { if (qs.length >= MAX) return say("A quiz can have " + MAX + " questions at most.", true); qs.splice(i + 1, 0, JSON.parse(JSON.stringify(qs[i]))); open = i + 1; return draw("textarea"); }
    if (does === "accept") {
      if (problem(qs[i])) return say("Question " + (i + 1) + " is not finished. " + problem(qs[i]), true);
      qs[i].check = ""; const n = toCheck(i); open = n; draw(".bb-open");
      say(n < 0 ? "All the questions are checked." : "Accepted. Now check question " + (n + 1) + "."); return n < 0 ? $("[data-add]").focus() : undefined;
    }
    if (does === "delete") { const q = remove([i]); const n = q.check ? toCheck(i) : -1; open = quiz.questions.every(empty) ? -1 : n < 0 ? Math.max(0, i - 1) : n; draw(n < 0 ? "textarea" : ".bb-open"); say("Question deleted."); }
  });
  const toCheck = (i) => { const next = quiz.questions.findIndex((q, k) => k >= i && q.check); return next < 0 ? quiz.questions.findIndex((q) => q.check) : next; };   // the next question to check, or -1
  let picFor = 0;
  function remove(places) {   // takes out the questions at these places (lowest first), remembers them for undo, and gives back the first one
    undo = { quiz: quiz, items: places.map((i) => ({ q: quiz.questions[i], i: i })) };
    quiz.questions = quiz.questions.filter((q, i) => !places.includes(i));
    $("[data-undo]").textContent = places.length > 1 ? "Put the " + places.length + " questions back" : "Put the question back";
    return undo.items[0].q;
  }
  $("[data-undo]").addEventListener("click", () => {
    if (!undo) return;
    const items = undo.items, n = items.length;
    if (n > 1 && quiz.questions.every(empty)) quiz.questions = [];   // the empty card that took their place
    if (quiz.questions.length + n > MAX) return say("There is no room to put " + (n > 1 ? "them" : "it") + " back. A quiz can have " + MAX + " questions at most.", true);
    items.forEach((x) => quiz.questions.splice(x.i, 0, x.q)); undo = null; open = n > 1 ? -1 : items[0].i;
    draw(n > 1 ? "" : "textarea"); say(n > 1 ? n + " questions put back." : "Question put back."); if (n > 1) $("[data-select]").focus();
  });

  // Selecting several questions to delete at once. Each card becomes one big tick box, and a bar with the buttons stays in view.
  $("[data-shuffle]").addEventListener("click", () => {
    const before = quiz.questions.slice();
    do quiz.questions = mix(before); while (quiz.questions.every((q, i) => q === before[i]));   // never the same order again
    open = -1; draw(); say("Questions shuffled.");
  });
  $("[data-select]").addEventListener("click", () => { picking = true; picked.clear(); open = -1; draw(); say(""); list.querySelector("[data-pick]").focus(); });
  $("[data-pick-all]").addEventListener("click", () => { const all = quiz.questions.every((q) => picked.has(q)); picked.clear(); if (!all) quiz.questions.forEach((q) => picked.add(q)); draw(); });
  $("[data-pick-done]").addEventListener("click", () => { picking = false; draw(); $("[data-select]").focus(); });
  $("[data-pick-delete]").addEventListener("click", () => {
    const places = quiz.questions.map((q, i) => (picked.has(q) ? i : -1)).filter((i) => i >= 0);
    remove(places); picking = false; picked.clear(); open = -1; draw();
    say(BQ.plural(places.length, "question") + " deleted."); $("[data-undo]").focus();   // moves the page up to the message, with the undo button ready
  });
  $("[data-add]").addEventListener("click", () => { if (!(quiz.questions.length === 1 && empty(quiz.questions[0]))) quiz.questions.push(blank()); open = quiz.questions.length - 1; draw("textarea"); });
  $("[data-title]").addEventListener("input", (e) => { quiz.title = e.target.value; keep(); });
  $("[data-secs]").addEventListener("change", (e) => { quiz.questions.forEach((q) => { q.secs = Number(e.target.value); }); draw(); say("Every question now has " + e.target.value + " seconds."); });

  /* ---------- 3. Pictures: made smaller here (about 100 KB at most), so games stay quick ---------- */
  async function shrink(file) {
    const url = URL.createObjectURL(file), img = new Image();
    try { img.src = url; await img.decode(); } finally { URL.revokeObjectURL(url); }
    for (const size of [900, 720, 560, 420, 300]) {
      const k = Math.min(1, size / Math.max(img.width, img.height)), c = document.createElement("canvas");
      c.width = Math.max(1, Math.round(img.width * k)); c.height = Math.max(1, Math.round(img.height * k));
      const x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); x.drawImage(img, 0, 0, c.width, c.height);
      for (const quality of [0.85, 0.7, 0.55]) { const d = c.toDataURL("image/jpeg", quality); if (d.length < 135000) return d; }
    }
    throw new Error("size");
  }
  $("[data-pic-file]").addEventListener("change", async (e) => {
    const f = e.target.files[0]; e.target.value = ""; if (!f) return;
    try { quiz.questions[picFor].img = await shrink(f); draw("[data-f=alt]"); say("Picture added."); } catch (err) { say("That picture could not be opened. Try a JPG or PNG file.", true); }
  });

  /* ---------- 4. CSV ---------- */
  function rowsOf(text) {   // CSV text to rows of cells: quoted cells may hold commas, line breaks and doubled quote marks
    text = text.replace(/^\ufeff/, "");
    const first = text.split(/\r?\n/).find((l) => l.trim()) || "", bare = first.replace(/"[^"]*"/g, "");
    const sep = [",", ";", "\t"].sort((a, b) => bare.split(b).length - bare.split(a).length)[0], rows = []; let row = [], cell = "", quoted = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (quoted) { if (c === '"') { if (text[i + 1] === '"') { cell += '"'; i++; } else quoted = false; } else cell += c; }
      else if (c === '"' && !cell.trim()) { quoted = true; cell = ""; }
      else if (c === sep) { row.push(cell); cell = ""; }
      else if (c === "\n" || c === "\r") { if (c === "\r" && text[i + 1] === "\n") i++; row.push(cell); cell = ""; rows.push(row); row = []; }
      else cell += c;
    }
    row.push(cell); rows.push(row);
    return rows.map((r) => r.map((v) => v.replace(/\s+/g, " ").trim()));
  }
  // Finds each column from its heading. With no heading row the order is: question, 4 answers, right answer, time, reason.
  function columns(head) {
    const h = head.map((x) => x.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim()), find = (re) => h.findIndex((x) => re.test(x));
    const q = find(/^(question|questions|question text)$/), correct = find(/^(correct|right|answer key|key)\b|^answer$/);
    if (q < 0 || correct < 0) return null;
    const options = [["1", "a"], ["2", "b"], ["3", "c"], ["4", "d"]].map((n) => find(new RegExp("^(answer|option|choice)? ?(" + n.join("|") + ")( text)?$")));
    return { q: q, options: options, correct: correct, secs: find(/^(time|seconds|secs|timer)\b/), explain: find(/^(explanation|explain|reason|why|feedback)\b/) };
  }
  function whichIsRight(value, options) {   // "B", "2", or the answer's own words. The words win, so an answer that is itself a number still works.
    const v = value.toLowerCase(), exact = options.indexOf(value), words = exact >= 0 && value ? exact : options.findIndex((o) => o && o.toLowerCase() === v), k = /^[a-d]$/.test(v) ? v.charCodeAt(0) - 97 : /^[1-4]$/.test(v) ? Number(v) - 1 : -1;
    return words >= 0 ? words : k >= 0 && options[k] ? k : -1;
  }
  function importCsv(text) {
    const rows = rowsOf(text), top = rows.findIndex((r) => r.some(Boolean));
    if (top < 0) return say("That file is empty.", true);
    const named = columns(rows[top]), col = named || { q: 0, options: [1, 2, 3, 4], correct: 5, secs: 6, explain: 7 }, get = (r, i) => (i >= 0 && r[i]) || "", good = [], bad = [];
    rows.forEach((r, n) => {
      if (n < top || (named && n === top) || !r.some(Boolean)) return;
      const q = blank(); q.q = get(r, col.q).slice(0, 240); q.options = col.options.map((i) => get(r, i).slice(0, 120)); q.explain = get(r, col.explain).slice(0, 300);
      q.correct = whichIsRight(get(r, col.correct).slice(0, 120), q.options); const s = parseInt(get(r, col.secs), 10); if (s) q.secs = Math.min(120, Math.max(5, s));
      const why = problem(q); if (why) bad.push("Row " + (n + 1) + ": " + (q.correct < 0 && q.q ? "the right answer does not match an answer." : why.toLowerCase())); else good.push(q);
    });
    add(good, bad);
  }
  function add(good, bad) {
    quiz.questions = quiz.questions.filter((q) => !empty(q));
    const room = MAX - quiz.questions.length, used = good.slice(0, room); open = -1; quiz.questions = quiz.questions.concat(used);
    draw();
    say(BQ.plural(used.length, "question") + " added." + (good.length > room ? " A quiz can have " + MAX + " at most, so " + (good.length - room) + " did not fit." : "") + (bad.length ? " " + BQ.plural(bad.length, "row") + " left out. " + bad.slice(0, 4).join(" ") + (bad.length > 4 ? " And more." : "") : ""), bad.length || !used.length);
  }
  // Questions written by AI (js/quiz-notes.js): the same rules as the CSV import, and each one has to be accepted before the game can start.
  function addToCheck(items, title) {
    const good = items.map((x) => Object.assign(blank(), { q: x.q, options: x.options.concat(["", "", "", ""]).slice(0, 4), correct: x.correct, explain: x.explain, check: x.check })).filter((q) => q.q.length <= 240 && q.options.every((o) => o.length <= 120) && q.check && !problem(q)).slice(0, room());
    if (!good.length) return 0;
    quiz.questions = quiz.questions.filter((q) => !empty(q)); open = quiz.questions.length; quiz.questions = quiz.questions.concat(good);
    if (!quiz.title && title) quiz.title = title.slice(0, 80);
    draw(".bb-open"); return good.length;
  }
  const room = () => MAX - quiz.questions.filter((q) => !empty(q)).length;
  const readText = async (f) => { const b = await f.arrayBuffer(); try { return new TextDecoder("utf-8", { fatal: true }).decode(b); } catch (e) { return new TextDecoder("windows-1252").decode(b); } };
  $("[data-csv]").addEventListener("click", () => $("[data-csv-file]").click());
  $("[data-csv-file]").addEventListener("change", async (e) => {
    const f = e.target.files[0]; e.target.value = ""; if (!f) return;
    if (/\.xlsx?$/i.test(f.name)) return say("That is an Excel file. In Excel, choose File, Save As, then CSV UTF-8, and open that file here.", true);
    if (f.size > 1e6) return say("That file is too big. A quiz CSV is normally under 100 KB.", true);
    importCsv(await readText(f));
  });
  function download(text, name, type) { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: type })); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); }
  $("[data-template]").addEventListener("click", () => download("\ufeffQuestion,Answer 1,Answer 2,Answer 3,Answer 4,Correct,Time,Explanation\r\nWhich device moves data between two networks?,Router,Monitor,Scanner,Printer,1,20,A router joins networks together and sends data the right way.\r\nHow many bits are in one byte?,4,8,,,B,15,One byte is 8 bits.\r\nRAM keeps its data when the power is off.,True,False,,,False,15,\"RAM is volatile, so it loses its data without power.\"\r\n", "Quiz template.csv", "text/csv"));

  /* ---------- 5. Quiz files and ready-made quizzes ---------- */
  $("[data-save]").addEventListener("click", () => {
    download(JSON.stringify({ app: "computelounge-blast-off-quiz", version: 1, title: quiz.title, questions: quiz.questions.filter((q) => !empty(q)) }), (quiz.title.replace(/[^A-Za-z0-9 _-]+/g, "").trim() || "My quiz") + ".quiz.json", "application/json"); say("Quiz saved to your downloads folder. Open it here again when you want to use it.");
  });
  $("[data-open]").addEventListener("click", () => $("[data-open-file]").click());
  $("[data-open-file]").addEventListener("change", async (e) => {
    const f = e.target.files[0]; e.target.value = ""; if (!f) return;
    try {
      const d = JSON.parse(await f.text()); if (d.app !== "computelounge-blast-off-quiz" || !Array.isArray(d.questions)) throw new Error("file");
      load(d); say("Opened " + (quiz.title || "your quiz") + ".");
    } catch (err) { say("That is not a Live Quiz Maker file. Quiz files end in .quiz.json.", true); }
  });
  function load(d) {   // copies only the parts it knows, with the right types, because a file could hold anything
    const str = (v, n) => (typeof v === "string" ? v.slice(0, n) : "");
    quiz = { title: str(d.title, 80), questions: d.questions.slice(0, MAX).map((q) => ({ q: str(q.q, 240), options: [0, 1, 2, 3].map((k) => str((q.options || [])[k], 120)), correct: [0, 1, 2, 3].includes(q.correct) ? q.correct : 0, secs: Math.min(120, Math.max(5, Number(q.secs) || 20)), explain: str(q.explain, 300), alt: str(q.alt, 160), check: str(q.check, 300), img: /^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(q.img) && q.img.length < 160000 ? q.img : "" })) };
    open = -1; draw();
  }
  const mix = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  // Ready-made questions. quiz-sets/units.json lists every unit, so the filter works before any questions are loaded. The questions
  // of a part (quiz-sets/<part>.json) are fetched only when they are needed. Both are made by generate.py. A ticked unit is "part/number".
  const unitBox = $("[data-ready-units]"), chosenBox = $("[data-ready-chosen]"), ticked = new Set(), sets = {};
  let parts = null, shown = [];
  const getJson = async (name) => { const r = await fetch("quiz-sets/" + name + ".json"); if (!r.ok) throw new Error("load"); return r.json(); };
  const unitOf = (id) => { const cut = id.lastIndexOf("/"), p = parts.find((x) => x.k === id.slice(0, cut)); const at = id.slice(cut + 1); return at === "all" ? { part: p, name: p.p, at } : { part: p, name: p.u[at][0], at: Number(at) }; };
  const box = (id, name, n) => '<label class="bb-check"><input type="checkbox" value="' + esc(id) + '"' + (ticked.has(id) ? " checked" : "") + "><span>" + esc(name) + " <small>(" + n + ")</small></span></label>";
  const chipName = (u) => u.at === "all" ? u.name : u.part.p + ": " + u.name;
  const levelBox = $("[data-ready-level]"), subjectBox = $("[data-ready-subject]"), courseBox = $("[data-ready-courses]"), courseList = $("[data-ready-course-list]"), courses = new Set(), coreBox = $("[data-ready-core]");
  const allGroups = [...$("[data-ready-part]").content.querySelectorAll("optgroup")];
  const fits = (level, subject) => (!levelBox.value || level === levelBox.value) && (!subjectBox.value || subject === subjectBox.value || (subjectBox.value === "science" && subject === "biology"));   // Science takes in Biology too
  function listParts() {   // a tick box for each course that matches the level and subject
    const offered = [];
    courseList.innerHTML = allGroups.map((g) => {
      const rows = [...g.querySelectorAll("option")].filter((o) => fits(o.dataset.level, o.dataset.subject));
      rows.forEach((o) => offered.push(o.value));
      return rows.length ? "<strong>" + esc(g.label) + "</strong>" + rows.map((o) => '<label class="bb-check"><input type="checkbox" value="' + esc(o.value) + '"' + (courses.has(o.value) ? " checked" : "") + "><span>" + esc(o.textContent) + "</span></label>").join("") : "";
    }).join("");
    const choice = offered.length > 1;   // with only one course there is nothing to choose
    courseBox.closest(".np-field").hidden = !choice;
    courses.forEach((k) => { if (!choice || !offered.includes(k)) courses.delete(k); });
    nameCourses();
  }
  function nameCourses() {   // the closed box says what is chosen
    const chosen = [...courseList.querySelectorAll("input:checked")];
    $("[data-ready-course-name]").textContent = !chosen.length ? "Any course" : chosen.length > 1 ? chosen.length + " courses" : chosen[0].nextElementSibling.textContent;
  }
  async function filterUnits() {   // shows only the units that match the chosen part and every typed word
    const words = $("[data-ready-find]").value.toLowerCase().split(/\s+/).filter(Boolean), note = $("[data-ready-note]");
    if (!parts) { try { parts = await getJson("units"); } catch (e) { note.textContent = "The list of units could not be loaded. Check your internet connection."; return; } return filterUnits(); }
    const ask = courses.size || levelBox.value || subjectBox.value || words.join("").length > 1, core = coreBox.checked; shown = [];
    let heading = "";
    unitBox.innerHTML = !ask ? "" : parts.filter((p) => fits(p.l, p.s) && (!courses.size || courses.has(p.k))).map((p) => {
      if (p.h) {   // one tick box for the whole course; a typed word can match the course or any lesson in it
        const all = (p.p + " " + p.u.map((u) => u[0]).join(" ")).toLowerCase(), first = p.h !== heading;
        if (!words.every((w) => all.includes(w))) return "";
        heading = p.h; shown.push(p.k + "/all");
        return (first ? "<strong>" + esc(p.h) + "</strong>" : "") + box(p.k + "/all", p.p, p.u.reduce((n, u) => n + u[1], 0));
      }
      const rows = p.u.map((u, i) => ({ id: p.k + "/" + i, name: u[0], n: core && u.length > 2 ? u[2] : u[1] })).filter((u) => words.every((w) => (p.p + " " + u.name).toLowerCase().includes(w)));
      shown = shown.concat(rows.map((u) => u.id));
      return rows.length ? "<strong>" + esc(p.p + (p.note ? " (" + p.note + ")" : "")) + "</strong>" + rows.map((u) => box(u.id, u.name, u.n)).join("") : "";
    }).join("");
    unitBox.hidden = !shown.length; unitBox.scrollTop = 0;
    note.textContent = !ask ? "Choose a level, subject or course, or type a word. Then tick one or more boxes." : shown.length ? "Tick one or more. The number of questions is in brackets." : "Nothing found. Try another word, or choose Any level, Any subject and Any course.";
    drawChosen();
  }
  function drawChosen() {   // the ticked units stay in view, whatever the filter shows
    const more = shown.filter((id) => !ticked.has(id)).length;
    chosenBox.innerHTML = [...ticked].map((id) => { const u = unitOf(id); return '<button type="button" class="pdf-small" data-untick="' + esc(id) + '" aria-label="Remove ' + esc(chipName(u)) + '">' + esc(chipName(u)) + ' <span aria-hidden="true">&times;</span></button>'; }).join("") +
      (shown.length > 1 && more ? '<button type="button" class="pdf-small" data-tick-all>Tick all ' + shown.length + " shown</button>" : "") + (ticked.size > 1 ? '<button type="button" class="pdf-small" data-untick-all>Untick all</button>' : "");
    chosenBox.hidden = !chosenBox.innerHTML;
    // "Core only" shows when a subject with Core and Supplement questions is listed or ticked.
    $("[data-ready-core-row]").hidden = !shown.concat([...ticked]).some((id) => unitOf(id).part.u.some((x) => x[2] < x[1]));
  }
  [levelBox, subjectBox].forEach((box) => box.addEventListener("change", () => { listParts(); filterUnits(); }));
  courseList.addEventListener("change", (e) => { if (e.target.checked) courses.add(e.target.value); else courses.delete(e.target.value); nameCourses(); filterUnits(); });
  document.addEventListener("click", (e) => { if (!courseBox.contains(e.target)) courseBox.open = false; });   // a press anywhere else closes the list
  coreBox.addEventListener("change", filterUnits);
  $("[data-ready-find]").addEventListener("input", filterUnits);
  unitBox.addEventListener("change", (e) => { if (e.target.checked) ticked.add(e.target.value); else ticked.delete(e.target.value); drawChosen(); });
  chosenBox.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.untick) ticked.delete(b.dataset.untick); else if ("tickAll" in b.dataset) shown.forEach((id) => ticked.add(id)); else ticked.clear();
    unitBox.querySelectorAll("input").forEach((x) => { x.checked = ticked.has(x.value); }); drawChosen();
    (chosenBox.querySelector("button") || $("[data-ready-find]")).focus();
  });
  async function addReady(button, units, wanted, title) {   // adds ready-made questions from these units to the quiz
    const n = Math.min(wanted, room());
    if (n < 1) return say("Your quiz already has " + MAX + " questions, which is the most.", true);
    button.disabled = true;
    try { await Promise.all([...new Set(units.map((u) => u.part.k))].map(async (k) => { sets[k] = sets[k] || await getJson(k); })); }
    catch (err) { return say("The questions could not be loaded. Check your internet connection.", true); } finally { button.disabled = false; }
    // One question is taken from each unit in turn until there are enough, so a big unit cannot crowd out a small one.
    const key = (q, right) => JSON.stringify([q, right]), used = new Set(quiz.questions.map((q) => key(q.q, q.options[q.correct]))), some = [];
    const hard = $("[data-difficulty]").value;   // only general knowledge questions have a level (q.l); the rest always pass
    let piles = mix(units).map((u) => mix((u.at === "all" ? sets[u.part.k].flatMap((x) => x.qs) : sets[u.part.k][u.at].qs).filter((q) => !(coreBox.checked && q.x) && !(hard && q.l && q.l !== hard))));
    while (some.length < n && piles.length) {
      piles = piles.filter((pile) => {
        while (pile.length && used.has(key(pile[pile.length - 1].q, pile[pile.length - 1].c))) pile.pop();
        if (!pile.length) return false;
        if (some.length < n) { const x = pile.pop(); used.add(key(x.q, x.c)); some.push(x); }
        return true;
      });
    }
    if (!some.length) return say("All of these questions are already in your quiz. Tick something else.", true);
    if (!quiz.title) quiz.title = title || (units.length === 1 ? units[0].name.replace(/^\d+\. /, "") : units.every((u) => u.part === units[0].part) ? units[0].part.p + " revision" : "Mixed revision").slice(0, 80);
    add(mix(some).map((x) => { const q = blank(); q.q = x.q; q.explain = x.e; if (x.s) q.secs = Math.max(q.secs, x.s); const o = x.w ? mix([x.c].concat(x.w)) : ["True", "False"]; q.options = o.concat(["", "", "", ""]).slice(0, 4); q.correct = o.indexOf(x.c); return q; }), []);
    if (some.length < wanted) say(BQ.plural(some.length, "question") + " added. " + (room() ? "There are no more in what you ticked." : "A quiz can have " + MAX + " at most."));
  }
  $("[data-ready]").addEventListener("click", async (e) => {
    if (!ticked.size) return say("Tick at least one box first.", true);
    const before = BQ.builder.filled().length;
    await addReady(e.target, [...ticked].map(unitOf), Number($("[data-ready-count]").value));
    if (BQ.builder.filled().length > before) list.querySelector(".bb-card").scrollIntoView({ behavior: BQ.calm ? "auto" : "smooth" });   // down to the first question
  });
  $("[data-general]").addEventListener("click", async (e) => {   // 10 questions shared across every general knowledge topic
    try { parts = parts || await getJson("units"); } catch (err) { return say("The questions could not be loaded. Check your internet connection.", true); }
    const p = parts.find((x) => x.k === "general-knowledge");
    await addReady(e.target, p.u.map((u, i) => unitOf(p.k + "/" + i)), 10, "General knowledge quiz");
    if (quiz.questions.some((q) => !empty(q))) $("[data-ready-pick]").hidden = true;   // Clear or a refresh brings them back
  });
  let undoAll = null;
  $("[data-save-low]").addEventListener("click", () => $("[data-save]").click());   // the same Save as at the top
  function resetFilters() {   // puts every ready-made menu and tick box back to how the page first loads
    levelBox.value = subjectBox.value = $("[data-difficulty]").value = $("[data-ready-find]").value = "";
    $("[data-ready-count]").value = "10"; coreBox.checked = false; ticked.clear(); courses.clear(); courseBox.open = false; $("[data-ready-pick]").hidden = false; listParts(); filterUnits();
  }
  function clearQuiz() {   // empties the quiz and the filters. An empty quiz never replaces the one kept for undo.
    if (!BQ.builder.isEmpty()) undoAll = quiz;
    quiz = { title: "", questions: [] }; open = -1; draw(); resetFilters(); say("Quiz cleared."); $("[data-undo-all]").hidden = !undoAll;
  }
  $("[data-wipe-top]").addEventListener("click", clearQuiz);
  $("[data-wipe]").addEventListener("click", () => {   // the lower button also goes back to the top of the builder
    clearQuiz(); $("[data-title]").focus({ preventScroll: true }); $(".bb-top").scrollIntoView({ behavior: BQ.calm ? "auto" : "smooth" });
  });
  $("[data-to-play]").addEventListener("click", () => {   // the bar's Play button goes down to "3. Play"
    $("[data-launch]").focus({ preventScroll: true }); $(".bb-play").scrollIntoView({ behavior: BQ.calm ? "auto" : "smooth" });
  });
  $("[data-undo-all]").addEventListener("click", (e) => { if (undoAll) { quiz = undoAll; undoAll = null; open = -1; draw(); say("Your last quiz is back."); } e.target.hidden = true; });

  // The tabs in "Add questions": one source of questions shows at a time. Left and right arrow keys move between the tabs.
  const tabs = [...root.querySelectorAll("[data-tab]")];
  function showTab(tab) {
    tabs.forEach((t) => { const on = t === tab; t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1; $("[data-pane=" + t.dataset.tab + "]").hidden = !on; });
  }
  tabs.forEach((t) => t.addEventListener("click", () => showTab(t)));
  $("[role=tablist]").addEventListener("keydown", (e) => {
    const step = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (!step) return;
    const seen = tabs.filter((t) => !t.hidden), next = seen[(seen.indexOf(e.target) + step + seen.length) % seen.length];
    e.preventDefault(); showTab(next); next.focus();
  });

  /* ---------- 6. Launch ---------- */
  // Mixes the answers and spreads the right ones evenly over A to D. The places are dealt like cards: all four letters are used
  // once, in a random order, before any is used again. Some questions keep their order: True/False, Yes/No, and any with an
  // answer that depends on its place, such as "All of the above" or "Both A and B".
  function spread(questions) {
    let deck = [];
    return questions.map((q) => {
      if (/^(true|false|yes|no)$/i.test(q.options[0]) || q.options.some((o) => /\b(all|none|both|neither|either|any) of (the above|these|them)\b|\b[A-D] (and|or|&) [A-D]\b/i.test(o))) return q;
      let at = deck.findIndex((place) => place < q.options.length);   // a question with 2 or 3 answers skips the places it does not have
      if (at < 0) { deck = deck.concat(mix([0, 1, 2, 3])); at = deck.findIndex((place) => place < q.options.length); }
      const place = deck.splice(at, 1)[0], options = mix(q.options.filter((o, i) => i !== q.correct));
      options.splice(place, 0, q.options[q.correct]);
      return Object.assign({}, q, { options: options, correct: place });
    });
  }
  // The questions ready to play (mixed as ticked), or null after showing what still needs doing. Used by both ways of playing.
  function readyToPlay() {
    const used = quiz.questions.filter((q) => !empty(q)), bad = quiz.questions.findIndex((q) => !empty(q) && problem(q));
    if (!used.length) { open = 0; draw("textarea"); say("Add at least one question first.", true); return null; }
    if (bad >= 0) { open = bad; draw("textarea"); say("Question " + (bad + 1) + " is not finished. " + problem(quiz.questions[bad]), true); return null; }
    const look = quiz.questions.findIndex((q) => q.check);
    if (look >= 0) { open = look; draw(".bb-open"); say("Question " + (look + 1) + " still needs checking. Accept or delete it, then play.", true); return null; }
    let qs = used.map(tidy);
    if ($("[data-mix-q]").checked) qs = mix(qs);
    if ($("[data-mix-a]").checked) qs = spread(qs);
    return qs;
  }
  $("[data-solo]").addEventListener("click", () => { const qs = readyToPlay(); if (qs) { say(""); BQ.solo({ questions: qs }); } });
  $("[data-launch]").addEventListener("click", async (e) => {
    const qs = readyToPlay(); if (!qs) return;
    e.target.disabled = true; say("Starting your game...");
    const error = await BQ.host({ title: quiz.title.trim() || "Quiz", madeUp: $("[data-made-up]").checked, questions: qs });
    e.target.disabled = false; say(error, !!error);
  });

  // A refresh starts again from nothing. The last quiz is not lost: "Bring back my last quiz" puts it back.
  root.querySelectorAll("select, input[type=checkbox], input[type=search]").forEach((el) => { if (el.options) el.value = ([...el.options].find((o) => o.defaultSelected) || el.options[0]).value; else if (el.type === "checkbox") el.checked = el.defaultChecked; else el.value = ""; });
  try {
    const d = JSON.parse(localStorage.getItem(DRAFT));
    if (d && Array.isArray(d.questions) && d.questions.length) { load(d); quiz.saved = d.saved; undoAll = quiz; quiz = { title: "", questions: [] }; $("[data-undo-all]").hidden = false; }
  } catch (e) { /* storage is off or the draft is broken */ }
  open = -1; draw(); listParts();
  // For js/quiz-teacher.js. quiz.saved says which saved quiz this is ({ id, updated, mark }). It travels with the draft and with
  // "Bring back my last quiz", but a new quiz or a quiz file starts without it, so it can never overwrite the wrong one.
  BQ.builder = { room: room, addToCheck: addToCheck, quiz: () => quiz, load: load, mark: mark, keep: keep, isEmpty: () => !quiz.questions.some((q) => !empty(q)), filled: () => quiz.questions.filter((q) => !empty(q)) };
  if (BQ.hostSaved()) { const b = $("[data-resume]"); b.hidden = false; b.addEventListener("click", () => { b.hidden = true; BQ.hostResume(); }); }
})();
