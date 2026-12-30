/* Blast Off Quiz: teacher sign in and My quizzes (tools/blast-off-quiz.html). Talks to worker/teacher.js.
   1. Asking the server   2. Signing in and out   3. The list   4. Save   5. Open, delete and undo.
   The builder (js/quiz-builder.js) owns the quiz on screen. quiz.saved says which saved quiz it is, if any. */
(function () {
  "use strict";
  const root = document.querySelector("[data-blastoff]"), BQ = window.BQ;
  if (!root || !BQ || !BQ.builder) return;
  const $ = (s) => root.querySelector(s), B = BQ.builder, HINT = "computelounge-blast-off-teacher";
  let signed = false, busy = false, quizzes = [], removed = null;
  const note = (el, text, bad) => { el = $(el); el.textContent = text; el.classList.toggle("is-bad", !!bad); };

  /* ---------- 1. The server ---------- */
  async function ask(method, path, body) {
    let r, data = {};
    try { r = await fetch("/api/teacher/" + path, { method: method, credentials: "same-origin", cache: "no-store", headers: body ? { "Content-Type": "application/json" } : {}, body: body ? JSON.stringify(body) : undefined }); }
    catch (e) { throw { error: "offline" }; }
    try { data = await r.json(); } catch (e) { /* not an answer from our server */ }
    if (!r.ok) throw Object.assign({ error: "server" }, data);
    return data;
  }
  const WHY = {
    offline: "Could not reach the server. Check your internet connection and try again.",
    password: "That password is not right.",
    busy: "Too many tries. Wait a minute, then try again.",
    setup: "The teacher password is not set up in Cloudflare yet, or it has fewer than 14 characters.",
    limit: "Today's free AI limit has been used up. It starts again at midnight UTC (8 am in Macau and Hong Kong).",
    "busy ai": "The AI is busy at the moment. Wait a minute, then try again.",
    ai: "The AI could not be reached. Try again in a moment.",
    none: "The AI did not write any questions that match your notes. Try again, or choose different pages.",
    gone: "That quiz is no longer on the server.",
  };
  const why = (e) => WHY[e.error] || "Something went wrong on the server. Try again in a moment.";
  // Runs one job at a time. If the sign in has run out, it asks for the password again. The quiz on screen is not touched.
  async function job(el, start, work) {
    if (busy) return;
    busy = true; note(el, start);
    try { await work(); } catch (e) {
      if (e.error === "sign in") { show(false); openForm("Your sign in has ended. Sign in again, then carry on. Your quiz is still on the screen."); }
      else { if (!e.error) console.error(e); note(el, why(e), true); }
    }
    busy = false;
  }

  /* ---------- 2. Signing in and out ---------- */
  // The cookie cannot be read by scripts, so this browser remembers only that someone signed in. Other visitors never contact the server.
  const hint = (on) => { try { if (on) localStorage.setItem(HINT, "1"); else localStorage.removeItem(HINT); } catch (e) { /* storage is off */ } };
  function show(on) {
    signed = on; hint(on);
    $("[data-mine]").hidden = $("[data-mine-save]").hidden = $("[data-tab=notes]").hidden = !on;
    if (on) $(".sl-files").open = true;   // a signed-in teacher sees the Save buttons without opening anything
    if (!on && !$("[data-notes]").hidden) $("[data-tab=ready]").click(); $("[data-signin-open]").hidden = on;
    if (on) state(); else { quizzes = []; removed = null; $("[data-mine-undo]").hidden = true; $("[data-mine-list]").textContent = ""; }
  }
  function openForm(text) { $("[data-signin]").hidden = false; $("[data-signin-open]").setAttribute("aria-expanded", "true"); note("[data-signin-note]", text || "", !!text); $("[data-pass]").focus(); }
  function closeForm() { $("[data-signin]").hidden = true; $("[data-signin-open]").setAttribute("aria-expanded", "false"); $("[data-pass]").value = ""; }
  $("[data-signin-open]").addEventListener("click", () => { if ($("[data-signin]").hidden) openForm(); else closeForm(); });
  $("[data-signin-close]").addEventListener("click", () => { closeForm(); $("[data-signin-open]").focus(); });
  $("[data-signin]").addEventListener("submit", (e) => {
    e.preventDefault();
    job("[data-signin-note]", "Checking...", async () => {
      try { await ask("POST", "in", { password: $("[data-pass]").value, stay: $("[data-stay]").checked }); } catch (err) { $("[data-pass]").select(); throw err; }
      closeForm(); await refresh(); show(true); note("[data-mine-note]", "You are signed in." + (quizzes.length ? "" : " Your saved quizzes will be listed here."));
      const panel = $("[data-mine]"); panel.focus({ preventScroll: true }); panel.scrollIntoView({ block: "center" });
    });
  });
  $("[data-signout]").addEventListener("click", () => job("[data-mine-note]", "Signing out...", async () => { await ask("POST", "out"); show(false); $("[data-signin-open]").focus(); }));

  /* ---------- 3. The list ---------- */
  const when = (ms) => new Date(ms).toLocaleString([], { day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" });
  async function refresh() { quizzes = (await ask("GET", "quizzes")).quizzes; draw(); }
  function draw() {
    const now = (B.quiz().saved || {}).id;
    $("[data-mine-list]").innerHTML = quizzes.map((q) => '<li data-id="' + BQ.esc(q.id) + '"' + (q.id === now ? ' class="is-current"' : "") + "><span><strong>" + BQ.esc(q.title) + "</strong><small>" + BQ.plural(q.questions, "question") + ", saved " + when(q.updated) + (q.id === now ? ". On the screen now" : "") + '</small></span><button type="button" class="pdf-small" data-mine-do="open" aria-label="Open ' + BQ.esc(q.title) + '">Open</button><button type="button" class="pdf-small" data-mine-do="delete" aria-label="Delete ' + BQ.esc(q.title) + '">Delete</button></li>').join("");
  }
  const unsaved = () => !B.isEmpty() && (B.quiz().saved || {}).mark !== B.mark();
  function state() {   // the line under the Save button
    const s = B.quiz().saved;
    note("[data-mine-state]", B.isEmpty() ? "" : !s ? "This quiz is not in My quizzes yet." : unsaved() ? "You have changes that are not saved." : "Saved " + when(s.updated) + ".");
  }
  let shown;
  BQ.quizChanged = () => { if (!signed || busy) return; state(); const id = (B.quiz().saved || {}).id; if (id !== shown) { shown = id; draw(); } };

  /* ---------- 4. Save ---------- */
  const hashOf = async (s) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)))].map((b) => b.toString(16).padStart(2, "0")).join("");
  async function each(items, work) { items = items.slice(); await Promise.all([1, 2, 3, 4].map(async () => { while (items.length) await work(items.shift()); })); }   // 4 at a time
  async function save(copy) {
    const quiz = B.quiz(), mark = B.mark(), pictures = {}, name = quiz.title.trim();   // "mark" is taken first, so typing during the save still counts as not saved
    if (B.isEmpty()) return note("[data-mine-state]", "Add at least one question first.", true);
    const questions = await Promise.all(B.filled().map(async (q) => { const c = Object.assign({}, q, { options: q.options.slice() }); if (c.img) { const h = await hashOf(c.img); pictures[h] = c.img; c.img = h; } return c; }));
    const title = copy && quiz.saved ? (name || "Quiz").slice(0, 73) + " (copy)" : name;
    let id = !copy && quiz.saved ? quiz.saved.id : crypto.randomUUID(), base = !copy && quiz.saved ? quiz.saved.updated : 0, done = null;
    for (let tries = 0; !done; tries++) {
      try { done = await ask("PUT", "quizzes/" + id, { title: title, questions: questions, base: base }); } catch (e) {
        if (tries > 4) throw e;
        if (e.error === "pictures") await each(e.missing, (h) => ask("PUT", "quizzes/" + id + "/" + h, { data: pictures[h] }));
        else if (e.error === "gone") { id = crypto.randomUUID(); base = 0; }   // it was deleted somewhere else, so it is saved as new
        else if (e.error === "changed") {
          if (!(await window.siteConfirm({ title: "Replace the other version?", message: "This quiz was changed in another tab or on another computer after you opened it here.", confirmText: "Replace it" }))) return note("[data-mine-state]", "Not saved. Press Save as a copy to keep both versions.", true);
          base = e.updated;
        } else throw e;
      }
    }
    if (title !== name && B.quiz() === quiz && quiz.title.trim() === name) { quiz.title = title; $("[data-title]").value = title; }
    quiz.saved = { id: id, updated: done.updated, mark: JSON.stringify([title].concat(JSON.parse(mark).slice(1))) };
    B.keep(); state();
    try { await refresh(); } catch (e) { /* the quiz is saved; only the list is out of date */ }
  }
  $("[data-mine-put]").addEventListener("click", () => job("[data-mine-state]", "Saving...", () => save(false)));
  $("[data-mine-copy]").addEventListener("click", () => job("[data-mine-state]", "Saving...", () => save(true)));

  /* ---------- 5. Open, delete and undo ---------- */
  $("[data-mine-list]").addEventListener("click", async (e) => {
    const b = e.target.closest("[data-mine-do]"); if (!b) return;
    const q = quizzes.find((x) => x.id === b.closest("[data-id]").dataset.id);
    if (b.dataset.mineDo === "open") {
      if (unsaved() && !(await window.siteConfirm({ title: "Open " + q.title + "?", message: "The quiz on the screen has changes that are not saved. They will be lost.", confirmText: "Open it" }))) return;
      return job("[data-mine-note]", "Opening...", async () => {
        const d = await ask("GET", "quizzes/" + q.id), pictures = {};
        await each([...new Set(d.questions.map((x) => x.img).filter(Boolean))], async (h) => { pictures[h] = (await ask("GET", "quizzes/" + q.id + "/" + h)).data; });   // if one fails, nothing is opened
        d.questions.forEach((x) => { x.img = pictures[x.img] || ""; });
        B.load(d); B.quiz().saved = { id: q.id, updated: d.updated, mark: B.mark() };
        draw(); state(); note("[data-mine-note]", "Opened " + d.title + ".");
      });
    }
    job("[data-mine-note]", "Deleting...", async () => {
      await ask("DELETE", "quizzes/" + q.id); removed = q;
      await refresh(); note("[data-mine-note]", "Deleted " + q.title + "."); $("[data-mine-undo]").hidden = false; $("[data-mine-undo]").focus();
    });
  });
  $("[data-mine-undo]").addEventListener("click", () => job("[data-mine-note]", "Bringing it back...", async () => {
    await ask("POST", "quizzes/" + removed.id + "/restore"); const t = removed.title; removed = null; $("[data-mine-undo]").hidden = true;
    await refresh(); note("[data-mine-note]", t + " is back."); $("[data-mine]").focus({ preventScroll: true });
  }));

  BQ.teacher = { ask: ask, job: job, note: note };   // for js/quiz-notes.js

  // Signed in before on this browser? Then check that it still counts.
  let before = null; try { before = localStorage.getItem(HINT); } catch (e) { /* storage is off */ }
  if (before) refresh().then(() => show(true)).catch((e) => { if (e.error === "sign in") hint(false); });
})();
