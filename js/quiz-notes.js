/* Blast Off Quiz: questions from the teacher's notes (tools/blast-off-quiz.html). Only shown after the teacher signs in.
   1. Reading a PDF   2. The notes box   3. Asking for the questions.
   PDF.js (js/vendor/pdfjs-6.5.438/) reads the PDF in the browser. Only the text in the box is sent, to worker/quiz-ai.js. */
(function () {
  "use strict";
  const me = document.currentScript, PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;
  const root = document.querySelector("[data-blastoff]"), BQ = window.BQ, MAX = 40000, MIN = 200;
  if (!root || !BQ || !BQ.builder || !BQ.teacher) return;
  const $ = (s) => root.querySelector(s), box = $("[data-notes-text]"), from = $("[data-notes-from]"), to = $("[data-notes-to]");
  const say = (text, bad) => BQ.teacher.note("[data-notes-note]", text, bad), number = (n) => n.toLocaleString("en-GB");
  let pdf = null, pages = [], turn = 0, typed = false, name = "";   // "turn" goes up with every new job, so a slow old one can tell it is out of date

  /* ---------- 1. Reading a PDF ---------- */
  let lib = null;
  function loadPdfJs() {
    if (!lib) { lib = import(PDFJS + "pdf.min.mjs").then((m) => { m.GlobalWorkerOptions.workerSrc = PDFJS + "pdf.worker.min.mjs"; return m; }); lib.catch(() => { lib = null; }); }
    return lib;
  }
  async function textOf(n) {   // each page is read once, then remembered
    if (pages[n] == null) {
      const page = await pdf.getPage(n), content = await page.getTextContent();
      pages[n] = content.items.map((i) => (i.str || "") + (i.hasEOL ? "\n" : "")).join("").replace(/[^\S\n]+/g, " ").replace(/ ?\n ?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
      page.cleanup();
    }
    return pages[n];
  }
  const hasText = (t) => (t.match(/[\p{L}\p{N}]/gu) || []).length > 10;

  // Puts pages a to b in the box. With no b it takes as many pages as fit.
  async function fill(a, b) {
    const mine = ++turn, doc = pdf, last = b || doc.numPages, good = []; let size = 0, end = a - 1, blank = 0;
    for (let n = a; n <= last; n++) {
      say("Reading page " + n + " of " + doc.numPages + "...");
      const t = await textOf(n); if (mine !== turn) return;
      if (!b && good.length && size + t.length > MAX) break;
      end = n; if (hasText(t)) { good.push(t); size += t.length + 2; } else blank++;
    }
    from.value = a; to.value = end; box.value = good.join("\n\n"); typed = false; count();
    if (!good.length) return say((a === 1 && end === doc.numPages ? "This PDF has" : a === end ? "This page has" : "These pages have") + " no text that can be read, so it is probably a scan (a picture of each page). Use a PDF saved from Word or PowerPoint, or paste the text into the box.", true);
    say((a === end ? "Page " + a : "Pages " + a + " to " + end) + " of " + doc.numPages + " now in the box." + (end < last ? " That is as much as fits, so choose other pages for the rest." : "") + (blank ? " " + BQ.plural(blank, "page") + " had no text and " + (blank === 1 ? "was" : "were") + " left out." : ""));
  }
  $("[data-notes-pdf]").addEventListener("click", () => $("[data-notes-file]").click());
  $("[data-notes-file]").addEventListener("change", async (e) => {
    const f = e.target.files[0]; e.target.value = ""; if (!f) return;
    if (!/\.pdf$/i.test(f.name) && f.type !== "application/pdf") return say("That is not a PDF. In Word or PowerPoint, choose File, Save As, then PDF.", true);
    if (typed && box.value.trim() && !(await window.siteConfirm({ title: "Replace the text in the box?", message: "The text from the PDF will take its place.", confirmText: "Replace it" }))) return;
    const mine = ++turn; say("Opening " + f.name + "...");
    try {
      const m = await loadPdfJs(), doc = await m.getDocument({ data: new Uint8Array(await f.arrayBuffer()) }).promise;
      if (mine !== turn) return doc.loadingTask.destroy();
      if (pdf) pdf.loadingTask.destroy();
      pdf = doc; pages = []; name = f.name.replace(/\.pdf$/i, "").replace(/[_\s]+/g, " ").trim();
      from.max = to.max = doc.numPages; $("[data-notes-pages]").hidden = doc.numPages < 2;
      await fill(1);
    } catch (err) {
      if (mine !== turn) return;
      say(err && err.name === "PasswordException" ? "That PDF is locked with a password. Save a copy without one, then try again." : err && err.name === "InvalidPDFException" ? "That file is damaged, or it is not a real PDF." : "That PDF could not be read. Try saving it again, or paste the text into the box.", true);
    }
  });
  $("[data-notes-pages]").addEventListener("change", () => {
    if (!pdf) return;
    const whole = (el, or) => Math.min(pdf.numPages, Math.max(1, Math.round(Number(el.value)) || or)), a = whole(from, 1), b = Math.max(a, whole(to, a));
    fill(a, b).catch(() => say("Those pages could not be read.", true));
  });

  /* ---------- 2. The notes box ---------- */
  function count() {
    const n = box.value.trim().length, el = $("[data-notes-size]");
    el.textContent = number(n) + " of " + number(MAX) + " characters" + (n > MAX ? ". That is too much. Choose fewer pages or delete some text." : ""); el.classList.toggle("is-bad", n > MAX);
  }
  box.addEventListener("input", () => { typed = true; count(); });

  /* ---------- 3. Asking for the questions ---------- */
  const mix = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  $("[data-notes-make]").addEventListener("click", async () => {
    const notes = box.value.trim(), room = BQ.builder.room(), n = Math.min(room, Number($("[data-notes-count]").value)), button = $("[data-notes-make]");
    if (notes.length < MIN) return say(notes ? "That is too short to make questions from. Add a few more sentences." : "Choose a PDF or paste some notes first.", true);
    if (notes.length > MAX) return say("That is too much text for one go. Choose fewer pages or delete some text.", true);
    if (!room) return say("This quiz is full. Delete a question or start a new quiz first.", true);
    turn++; button.disabled = true; $("[data-notes-bar]").hidden = false;
    await BQ.teacher.job("[data-notes-note]", "Writing " + BQ.plural(n, "question") + ". This can take up to a minute...", async () => {
      const quiz = BQ.builder.quiz(), d = await BQ.teacher.ask("POST", "notes", { notes: notes, count: n, avoid: BQ.builder.filled().map((q) => q.q) });
      if (BQ.builder.quiz() !== quiz) return say("You opened another quiz while the questions were being written, so they were not added. Press the button again to add some here.", true);
      const added = BQ.builder.addToCheck(d.questions.map((x) => {
        const two = /^(true|false)$/i.test(x.right) && x.wrong.length === 1, options = two ? ["True", "False"] : mix([x.right].concat(x.wrong));
        return { q: x.q, options: options, correct: two ? (/^true$/i.test(x.right) ? 0 : 1) : options.indexOf(x.right), explain: x.explain, check: x.quote };
      }), typed ? "" : name);
      say(added ? BQ.plural(added, "question") + " added to the quiz below. Check each one before you launch." + (added < n ? " Some were left out because they did not match your notes or had a mistake in them." : "") : "The questions had mistakes in them, so none were added. Try again.", !added);
    });
    button.disabled = false; $("[data-notes-bar]").hidden = true;
  });
  count();
})();
