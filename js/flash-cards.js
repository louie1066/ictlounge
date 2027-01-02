/* Flash Card Builder, part 5: the page (tools/flash-cards.html). The other parts are js/unit-filter.js (the course and unit filter shared
   with Live Quiz Maker), js/flash-read.js (files), js/flash-make.js (text to cards), js/flash-print.js (looks, paper, PDF) and
   js/flash-export.js (PowerPoint, PNG, CSV).
   1. The set   2. Steps and tabs   3. Step 1, material   4. Step 2, making cards   5. Step 3, editing   6. Step 4, design
   7. Step 5, preview   8. Step 6, the file   9. Starting up */
(function () {
  "use strict";
  /* ---------- Settings: change them here ---------- */
  const LIMIT = 100;       // the most cards in one set (one session)
  const MAX_FILES = 5;     // files in one session. The size limit for each file is MAX_MB in js/flash-read.js.
  const AI_PIECE = 10000, AI_PIECES = 4, AI_CARDS = 30;   // letters in one AI request (the server takes 12,000), requests for one press, cards in one request

  const root = document.querySelector("[data-flash]"), M = window.FlashMake, R = window.FlashRead, P = window.FlashPrint, X = window.FlashExport;
  if (!root || !M || !R || !P || !X || !window.UnitFilter) return;
  root.hidden = false;
  const $ = (s) => root.querySelector(s), all = (s) => [...root.querySelectorAll(s)], KEEP = "computelounge-flash-cards";
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const plural = (n, one, many) => n.toLocaleString("en-GB") + " " + (n === 1 ? one : many || one + "s"), calm = () => matchMedia("(prefers-reduced-motion: reduce)").matches, pause = () => new Promise((r) => setTimeout(r, 0));
  let sayTimer = 0;
  function say(text, bad) { const m = $("[data-message]"); m.textContent = text; m.classList.toggle("is-bad", !!bad); clearTimeout(sayTimer); sayTimer = setTimeout(() => { m.textContent = ""; }, bad ? 9000 : 5000); }
  document.querySelectorAll("[data-limit-text]").forEach((e) => { e.textContent = LIMIT; });
  $("[data-max-files]").textContent = MAX_FILES; $("[data-max-mb]").textContent = R.MAX_MB; $("[data-n]").max = LIMIT;

  /* ---------- 1. The set ---------- */
  const DESIGN = { layout: "term", theme: "classic", font: "clean", size: "m", border: "thin", corner: "round", labels: true, paper: "a4", turn: "portrait", per: 8, margin: "normal", cut: true, sides: "long", format: "pdf", slides: "sheets" };
  const themeColours = (t) => ({ front: P.THEMES[t].front, back: P.THEMES[t].back, ink: P.THEMES[t].ink, line: P.THEMES[t].line });
  let cards = [], design = Object.assign({}, DESIGN, themeColours("classic")), title = "", step = 1, material = [], nextId = 1, keepTimer = 0;
  const good = (c) => (c.front.trim() || c.img) && c.back.trim(), blank = (c) => !c.front.trim() && !c.back.trim() && !c.img;
  const room = () => LIMIT - cards.length;
  function keep() {   // a copy for this browser tab only, so a refresh does not lose the work
    clearTimeout(keepTimer);
    keepTimer = setTimeout(() => {
      const save = (list, more) => sessionStorage.setItem(KEEP, JSON.stringify({ title: title, cards: list, design: design, material: more }));
      const more = material.filter((m) => m.state === "ok" && m.type !== "file");   // units and typed text, so more cards can be made. Uploaded files are not kept.
      try { save(cards, more); } catch (e) { try { save(cards.map((c) => Object.assign({}, c, { img: "" }))); } catch (e2) { /* storage is off or full */ } }
    }, 400);
  }
  function count() {
    const el = $("[data-counter]"), text = cards.length + " of " + LIMIT + " cards"; if (el.textContent !== text) el.textContent = text; el.classList.toggle("is-full", cards.length >= LIMIT);
    all("[data-steps] button").forEach((b) => { const n = Number(b.dataset.go); b.disabled = !can(n); b.toggleAttribute("aria-current", n === step); if (n === step) b.setAttribute("aria-current", "step"); b.parentElement.classList.toggle("is-done", n < step); });
    $("[data-add]").disabled = cards.length >= LIMIT;
    all("[data-next]").forEach((b) => b.classList.toggle("is-next-action", b.dataset.next === "2" ? usable().length > 0 : cards.length > 0));
    $("[data-make]").classList.toggle("is-next-action", !cards.length);
  }
  const scrollTo = (el, to) => el.scrollIntoView({ behavior: calm() ? "auto" : "smooth", block: to || "center" });
  const toNext = (to) => scrollTo($('[data-step="' + step + '"] .fc-next [data-next]'), to);
  function changed() { file = null; count(); keep(); }   // a change to the cards or the design means that the last file is out of date

  /* ---------- 2. Steps and tabs ---------- */
  const reading = () => material.some((m) => m.state === "reading"), usable = () => material.filter((m) => m.state === "ok");
  const can = (n) => n === 1 || (n === 2 && material.some((m) => m.state !== "bad")) || (n >= 3 && n <= 5 && cards.length > 0) || (n === 6 && !!file);
  function go(n, quiet) {
    if (n >= 4) {   // cards with nothing on them are dropped, and half-finished ones have to be finished first
      cards = cards.filter((c) => !blank(c)); const i = cards.findIndex((c) => !good(c));
      if (!cards.length) { say("Add at least one card first.", true); n = 3; } else if (i >= 0) { n = 3; draw(); show(3, true); focusCard(i, cards[i].back.trim() ? "front" : "back"); return say("Card " + (i + 1) + " needs a " + (cards[i].back.trim() ? "front" : "back") + ".", true); }
    }
    show(n, quiet);
  }
  function show(n, quiet) {
    step = n; all("[data-step]").forEach((s) => { s.hidden = Number(s.dataset.step) !== n; }); count();
    if (n === 2) drawSections(); if (n === 3) draw();
    const form = $("[data-form]"), home = n === 5 ? $("[data-form-guest]") : $("[data-form-home]"); if (n >= 4 && form.parentElement !== home) home.appendChild(form);   // the same settings can be changed beside the preview
    if (n === 4 || n === 5) redesign();
    if (!quiet) { const h = $('[data-step="' + n + '"] h3'); h.focus({ preventScroll: true }); $("[data-steps]").scrollIntoView({ behavior: calm() ? "auto" : "smooth", block: "start" }); }
  }
  root.addEventListener("click", (e) => {
    const b = e.target.closest("[data-go], [data-next], [data-back]"); if (!b) return;
    const n = Number(b.dataset.go || b.dataset.next || b.dataset.back);
    if (n === 2 && !can(2)) return say("Add some material first.", true);
    if (n === 3 && !cards.length) return say("Press Make my cards first.", true);
    go(n);
  });
  all("[role=tablist]").forEach((bar) => {   // left and right arrow keys move between the tabs
    const tabs = [...bar.querySelectorAll("[data-tab]")];
    const open = (tab) => { tabs.forEach((t) => { const on = t === tab; t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1; $("[data-pane=" + t.dataset.tab + "]").hidden = !on; }); };
    tabs.forEach((t) => t.addEventListener("click", () => open(t)));
    bar.addEventListener("keydown", (e) => { const by = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (!by) return; const t = tabs[(tabs.indexOf(e.target) + by + tabs.length) % tabs.length]; e.preventDefault(); open(t); t.focus(); });
  });

  /* ---------- 3. Step 1: material ---------- */
  // One source: { id, type: "site", "file" or "text", name, state: "reading", "ok" or "bad", msg, part, sections: [{ title, cards, blocks, on }], tables, notes }
  const wantBox = $("[data-want]");
  const filter = window.UnitFilter(root, { dir: "card-sets/", thing: "cards", count: (u, core) => (wantBox.value === "q" ? 0 : u[3]) + (wantBox.value === "t" ? 0 : core ? u[2] : u[1]) });
  wantBox.addEventListener("change", () => filter.apply());
  $("[data-ready]").addEventListener("click", async (e) => {
    if (!filter.ticked.size) return say("Tick at least one box first.", true);
    const units = filter.units(), b = e.target; b.disabled = true;
    try { await filter.getSets(units); } catch (err) { return say("The cards could not be loaded. Check your internet connection.", true); } finally { b.disabled = false; }
    let made = 0;
    units.forEach((u) => {
      const set = filter.sets[u.part.k], picked = u.at === "all" ? set : [set[u.at]], key = u.part.k + "/" + u.at;
      const sections = picked.map((x) => ({ title: x.n, on: true, cards: M.fromUnit(x, wantBox.value, filter.core()) })).filter((s) => s.cards.length); if (!sections.length) return;
      material = material.filter((m) => m.key !== key);   // the same unit again takes the place of the old one
      material.push({ id: nextId++, key: key, type: "site", state: "ok", name: u.at === "all" ? u.name : u.part.p + ": " + u.name, sections: sections }); made++;
    });
    if (!title && made) setTitle((units.length === 1 ? units[0].name.replace(/^\d+\. /, "") : units.every((u) => u.part === units[0].part) ? units[0].part.p + " revision" : "Mixed revision").slice(0, 60));
    filter.ticked.clear(); filter.apply(); drawTray(); say(made ? plural(made, "unit") + " added." : "There are no cards of that type here.", !made);
    if (made) toNext();
  });
  function setTitle(t) { title = t; $("[data-title]").value = t; }
  $("[data-title]").addEventListener("input", (e) => { title = e.target.value; file = null; count(); keep(); });

  const fileBox = $("[data-file]"), drop = $("[data-drop]"); fileBox.accept = R.ACCEPT;
  $("[data-choose]").addEventListener("click", () => fileBox.click());
  fileBox.addEventListener("change", () => { const f = [...fileBox.files]; fileBox.value = ""; addFiles(f); });
  ["dragenter", "dragover"].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.add("is-over"); }));
  ["dragleave", "drop"].forEach((t) => drop.addEventListener(t, (e) => { e.preventDefault(); drop.classList.remove("is-over"); }));
  drop.addEventListener("drop", (e) => addFiles([...e.dataTransfer.files]));
  function addFiles(files) {
    material = material.filter((m) => m.state !== "bad");   // old error messages go when new files arrive
    const space = MAX_FILES - material.filter((m) => m.type === "file").length;
    if (files.length > space) say("You can use " + MAX_FILES + " files at a time." + (space > 0 ? " Only the first " + space + " of these " + (space === 1 ? "was" : "were") + " added." : " Remove one first."), true);
    files.slice(0, Math.max(0, space)).forEach((f) => { const m = { id: nextId++, type: "file", name: f.name, state: "reading", done: 0, sections: [] }; material.push(m); read(m, f); });
    drawTray();
  }
  async function read(m, f) {
    try {
      const d = await R.read(f, { progress: (n) => { m.done = n; stage(); } });
      m.notes = d.notes; m.tables = d.tables.map((t) => Object.assign({ name: t.name, rows: t.rows, on: true }, M.columns(t.rows)));
      m.sections = d.sections.map((s) => ({ title: s.title, on: true, blocks: s.blocks, cards: M.fromBlocks(s.blocks[0] && s.blocks[0].t === "h" ? s.blocks : [{ t: "h", text: s.title, level: 1 }].concat(s.blocks)) })).filter((s) => s.blocks.length);
      if (m.tables.length) fromTables(m);
      m.state = "ok"; if (!title && material.includes(m)) setTitle(f.name.replace(/\.[^.]+$/, "").replace(/[_\s]+/g, " ").trim().slice(0, 60));
    } catch (e) { m.state = "bad"; m.code = e.code; m.msg = e.friendly ? e.message : "This file could not be read. Try saving it again, or paste the text instead."; if (!e.friendly) console.error(e); }
    m.done = 1; if (material.includes(m)) { drawTray(); if (step === 2) drawSections(); if (step === 1 && m.type === "file" && m.state === "ok" && !reading()) toNext(); }
  }
  const fromTables = (m) => { m.sections = m.tables.map((t) => ({ title: t.name, on: true, cards: M.fromColumns(t.rows, t.front, t.back, t.head) })); };

  $("[data-add-paste]").addEventListener("click", async () => {
    const box = $("[data-paste]"), text = box.value.trim(); if (!text) return say("Paste or type some text first.", true);
    const m = { id: nextId++, type: "text", name: "Pasted text: " + M.tidy(text).slice(0, 40) + (text.length > 40 ? "..." : ""), state: "reading", sections: [] }, list = M.fromLines(text);
    material.push(m); box.value = "";
    if (list) { m.sections = [{ title: "Pasted list", on: true, cards: list }]; m.state = "ok"; drawTray(); } else { drawTray(); await read(m, new File([text], "Pasted text" + (/^#{1,4} |\*\*\S/m.test(text) ? ".md" : ".txt"))); }
    if (m.state === "ok") { say("Text added."); toNext(); } else { box.value = text; say(m.msg, true); material = material.filter((x) => x !== m); drawTray(); }
  });
  const rowsBox = $("[data-rows]"); let rowId = 0;
  function addRow(focus) {
    const d = document.createElement("div"), n = ++rowId; d.className = "fc-row";
    d.innerHTML = '<div class="np-field"><label for="fc-rf' + n + '">Front ' + n + '</label><input type="text" id="fc-rf' + n + '" class="pdf-text" maxlength="300"></div><div class="np-field"><label for="fc-rb' + n + '">Back ' + n + '</label><input type="text" id="fc-rb' + n + '" class="pdf-text" maxlength="600"></div>';
    rowsBox.appendChild(d); if (focus) d.querySelector("input").focus();
  }
  const freshRows = () => { rowsBox.textContent = ""; rowId = 0; for (let i = 0; i < 3; i++) addRow(); };
  $("[data-more-rows]").addEventListener("click", () => addRow(true));
  rowsBox.addEventListener("keydown", (e) => { if (e.key !== "Enter") return; e.preventDefault(); const f = [...rowsBox.querySelectorAll("input")], n = f.indexOf(e.target) + 1; if (f[n]) f[n].focus(); else addRow(true); });
  $("[data-add-rows]").addEventListener("click", () => {
    const rows = [...rowsBox.children].map((d) => [...d.querySelectorAll("input")].map((i) => M.tidy(i.value))), half = rows.findIndex((r) => !r[0] !== !r[1]), full = rows.filter((r) => r[0] && r[1]);
    if (half >= 0) { rowsBox.children[half].querySelectorAll("input")[rows[half][0] ? 1 : 0].focus(); return say("Row " + (half + 1) + " needs a front and a back.", true); }
    if (!full.length) return say("Type a front and a back first.", true);
    material.push({ id: nextId++, type: "text", name: plural(full.length, "typed card"), state: "ok", sections: [{ title: "Typed cards", on: true, cards: full.map((r) => ({ front: r[0], back: r[1], kind: /\?$/.test(r[0]) ? "qa" : "term" })) }] });
    freshRows(); drawTray(); say(plural(full.length, "card") + " added to your material."); toNext();
  });

  function drawTray() {
    $("[data-tray]").hidden = !material.length;
    $("[data-tray-list]").innerHTML = material.map((m) => {
      const n = m.sections.reduce((sum, s) => sum + s.cards.length, 0), wide = (t) => Math.max(...t.rows.map((r) => r.length));
      const info = m.state === "reading" ? "Reading..." : m.state === "bad" ? esc(m.msg) + (m.code === "scan" ? ' <a href="text-extractor.html" target="_blank" rel="noopener">Open the Text Extractor (new tab)</a>' : "") : plural(n, "card") + " found" + (!n && m.sections.some((s) => s.blocks) ? ". No terms with meanings here, but you can try Make cards with AI in step 2" : "") + (m.notes && m.notes.length ? ". " + esc(m.notes.join(" ")) : "");
      const columns = m.state !== "ok" || !m.tables ? "" : m.tables.map((t, k) => (wide(t) < 2 ? '<p class="fc-note is-bad">' + esc(t.name) + " has only one column, so it needs a second one for the backs.</p>" : '<fieldset><legend>' + esc(t.name) + '</legend><div class="fc-columns">' + ["front", "back"].map((side) => '<div class="np-field"><label for="fc-c' + m.id + "-" + k + side + '">' + (side === "front" ? "Front" : "Back") + ' of the card</label><select class="pdf-text" id="fc-c' + m.id + "-" + k + side + '" data-table="' + k + '" data-side="' + side + '">' + Array.from({ length: wide(t) }, (x, c) => '<option value="' + c + '"' + (t[side] === c ? " selected" : "") + ">" + String.fromCharCode(65 + c) + ": " + esc((M.tidy((t.rows[0] || [])[c]) || "(empty)").slice(0, 40)) + "</option>").join("") + "</select></div>").join("") + '</div><label class="bb-check"><input type="checkbox" data-table="' + k + '" data-side="head"' + (t.head ? " checked" : "") + "> The first row is headings</label></fieldset>")).join("");
      return '<li data-id="' + m.id + '" class="' + (m.state === "bad" ? "is-bad" : "") + '"><div class="fc-tray-top"><span><strong>' + esc(m.name) + "</strong><small>" + info + '</small></span><button type="button" class="pdf-small fc-tall" data-remove aria-label="Remove ' + esc(m.name) + '">Remove</button></div>' + columns + "</li>";
    }).join("");
    count(); keep();
  }
  $("[data-tray-list]").addEventListener("click", (e) => { if (!e.target.closest("[data-remove]")) return; const id = Number(e.target.closest("li").dataset.id); material = material.filter((m) => m.id !== id); drawTray(); ($("[data-remove]") || $("[data-tab][aria-selected=true]")).focus(); });
  $("[data-tray-list]").addEventListener("change", (e) => {
    const el = e.target, m = material.find((x) => x.id === Number(el.closest("li").dataset.id)), t = m.tables[el.dataset.table];
    t[el.dataset.side] = el.dataset.side === "head" ? el.checked : Number(el.value); fromTables(m); const id = el.id; drawTray(); if (id) document.getElementById(id).focus();
  });

  /* ---------- 4. Step 2: making the cards ---------- */
  const chosen = () => usable().flatMap((m) => m.sections.filter((s) => s.on)), notesOf = () => usable().flatMap((m) => m.sections.filter((s) => s.on && s.blocks));
  const had = () => ($("[data-put]").value === "replace" ? [] : cards);
  let nTouched = false, busy = false;
  function drawSections() {
    const list = usable(), some = list.reduce((n, m) => n + m.sections.length, 0);
    $("[data-sections]").innerHTML = list.map((m) => (m.sections.length > 1 ? "<strong>" + esc(m.name) + "</strong>" : "") + m.sections.map((s, i) => '<label class="bb-check"><input type="checkbox" value="' + m.id + "/" + i + '"' + (s.on ? " checked" : "") + "><span>" + esc(m.sections.length > 1 ? s.title : m.name) + " <small>(" + s.cards.length + ")</small></span></label>").join("")).join("");
    $("[data-sections-box]").hidden = some < 2; $("[data-put-box]").hidden = !cards.length;
    if (M.choose(chosen(), LIMIT, false, had()).total > LIMIT - had().length) $("[data-sections-box]").open = true;
    $("[data-make-ai]").hidden = $("[data-ai-note]").hidden = !list.some((m) => m.sections.some((s) => s.blocks));
    found();
  }
  $("[data-quick]").innerHTML = Array.from({ length: Math.floor(LIMIT / 10) }, (x, i) => '<button type="button" class="pdf-small" value="' + (i + 1) * 10 + '">' + (i + 1) * 10 + "</button>").join("");
  function quick() {   // shows which quick number is chosen, and switches off those that would not fit
    const space = LIMIT - had().length, n = Number($("[data-n]").value);
    all("[data-quick] button").forEach((b) => { b.disabled = Number(b.value) > space; b.setAttribute("aria-pressed", Number(b.value) === n); });
  }
  $("[data-quick]").addEventListener("click", (e) => { const b = e.target.closest("button"); if (!b) return; $("[data-n]").value = b.value; nTouched = true; quick(); });
  function found() {   // how many cards the ticked sections can make
    const space = LIMIT - had().length, total = M.choose(chosen(), LIMIT, false, had()).total, box = $("[data-n]");
    if (!nTouched) box.value = Math.max(1, Math.min(space, total || 20));
    quick();
    $("[data-found]").textContent = reading() ? "Your files are still being read..." : !chosen().length ? "Tick at least one section." : (had().length ? "New cards" : "Cards") + " found in what you ticked: " + total + "." + (total > space ? " A set holds " + LIMIT + (had().length ? " and you have " + had().length : "") + ", so " + (space ? "only the first " + space + " fit. Choose the sections you want below." : "there is no room for more.") : "");
  }
  $("[data-sections]").addEventListener("change", (e) => { const [id, i] = e.target.value.split("/").map(Number); material.find((m) => m.id === id).sections[i].on = e.target.checked; found(); });
  const tickAll = (on) => { usable().forEach((m) => m.sections.forEach((s) => { s.on = on; })); all("[data-sections] input").forEach((x) => { x.checked = on; }); found(); };
  $("[data-all]").addEventListener("click", () => tickAll(true)); $("[data-none]").addEventListener("click", () => tickAll(false));
  $("[data-n]").addEventListener("input", () => { nTouched = true; quick(); }); $("[data-put]").addEventListener("change", found);

  // The picture: cards are dealt from a deck as the real work goes on. "part" is how much is done, from 0 to 1. Nothing waits for it.
  let scraps = [], part = 0;
  const DEAL = ["#6a35e8", "#1f6fd1", "#0b7a53", "#b45309", "#b0175b"];
  function startStage() {
    const words = chosen().flatMap((s) => (s.cards.length ? s.cards.map((c) => c.front) : (s.blocks || []).map((b) => M.tidy(b.text || (b.cells || []).join(" ")).split(" ").slice(0, 4).join(" ")))).filter(Boolean), box = $("[data-sort]"), n = Math.min(12, words.length);
    box.textContent = ""; part = 0;
    scraps = calm() ? [] : Array.from({ length: n }, (x, i) => { const el = document.createElement("i"); el.textContent = words[Math.floor((i * words.length) / n)].slice(0, 40); el.style.cssText = "--c:" + DEAL[i % DEAL.length] + ";--r:" + (((i * 47) % 14) - 7) + "deg;--n:" + i; box.appendChild(el); return el; });
    $("[data-stage]").hidden = false; stage(0, "");
    scraps.forEach((el) => { el.style.setProperty("--dx", box.clientWidth / 2 - el.offsetLeft - el.offsetWidth / 2 + "px"); el.style.setProperty("--dy", box.clientHeight / 2 - el.offsetTop - el.offsetHeight / 2 + "px"); });   // every card starts in the deck, in the middle
    void box.offsetWidth;
    showStage();
  }
  const showStage = () => $("[data-stage]").scrollIntoView({ behavior: calm() ? "auto" : "smooth", block: "nearest" });
  function bar(el, n) { el.setAttribute("aria-valuenow", Math.round(n * 100)); el.firstElementChild.style.width = n * 100 + "%"; }
  function stage(n, text) {
    if (n == null) { if (!busy || !reading()) return; const files = material.filter((m) => m.type === "file"); n = (files.reduce((sum, m) => sum + (m.done || 0), 0) / files.length) * 0.5; }   // files still being read are the first half
    part = n; bar($("[data-bar]"), part); if (text != null) $("[data-stage-text]").textContent = text;
    scraps.forEach((el, i) => el.classList.toggle("is-in", i < Math.round(part * scraps.length)));
  }
  function add(made, note, ai) {
    if ($("[data-put]").value === "replace") cards = [];
    made = made.slice(0, room()).map((c) => ({ front: c.front, back: c.back, kind: c.kind, ai: !!ai })); cards = cards.concat(made); past = []; $("[data-put]").value = "add"; $("[data-put-box]").hidden = !cards.length;
    changed(); stage(1, plural(made.length, "card") + " ready." + (note ? " " + note : "")); found(); showStage();
  }
  function wanted() { const n = Math.round(Number($("[data-n]").value)); if (!(n >= 1)) { say("Type how many cards you want.", true); $("[data-n]").focus(); return 0; } return Math.min(n, LIMIT - had().length); }
  async function make(ai) {
    if (busy) return; if (!chosen().length && !reading()) return say("Tick at least one section first.", true);
    if (LIMIT - had().length < 1) return say("Your set already has " + LIMIT + " cards, which is the most.", true);
    if (!wanted()) return;
    if ($("[data-put]").value === "replace" && cards.length && !(await window.siteConfirm({ title: "Replace your cards?", message: "The " + plural(cards.length, "card") + " you have now, and any changes you made to them, will be lost.", confirmText: "Replace them" }))) return;
    busy = true; const buttons = all('[data-step="2"] button'); buttons.forEach((b) => { b.disabled = true; });
    try {
      startStage();
      while (reading()) { stage(null, "Reading your files..."); await new Promise((r) => setTimeout(r, 120)); }
      drawSections(); await (ai ? byAi(wanted()) : byRules(wanted()));
    } finally { busy = false; buttons.forEach((b) => { b.disabled = false; }); count(); if (part === 1) { $('[data-step="2"] [data-next]').focus({ preventScroll: true }); toNext("end"); } }   // "end" leaves room above for the dealt cards
  }
  async function byRules(n, note) {
    const list = chosen(); let last = performance.now();
    for (let i = 0; i < list.length; i++) { stage(0.5 + (0.4 * i) / list.length, "Sorting " + list[i].title + "..."); if (performance.now() - last > 40) { await pause(); last = performance.now(); } }
    await pause();
    const r = M.choose(list, n, $("[data-pick]").value === "even", had());
    if (!r.cards.length) return stage(0, (note ? note + " " : "") + (cards.length && list.some((s) => s.cards.length) ? "These cards are already in your set." : "No terms with meanings were found. " + (note ? "" : notesOf().length ? "Try Make cards with AI, or " : "Try to ") + (note ? "Write" : "write") + ' the text as "term - meaning", one on each line.'));
    add(r.cards, (note || "") + (r.total > r.cards.length ? (note ? " " : "") + (r.total - r.cards.length) + " more were found but not used." : ""));
  }

  // Cards from AI (worker/flash-ai.js). The text goes in pieces, so the progress is real and one failed piece does not lose the rest.
  function pieces(text) {
    const out = []; let now = "";
    for (let line of text.split("\n")) { while (line.length > AI_PIECE) { if (now) out.push(now); now = ""; out.push(line.slice(0, AI_PIECE)); line = line.slice(AI_PIECE); } if (now.length + line.length > AI_PIECE) { out.push(now); now = ""; } now += (now ? "\n" : "") + line; }
    if (now.trim()) out.push(now); return out.filter((p) => p.trim().length >= 80);
  }
  const WHY = { limit: "The AI has done all it can for today.", busy: "Too many people at your address are using the AI. Try again in a minute.", "busy ai": "The AI is busy. Try again in a minute.", none: "The AI could not make cards from this text.", off: "The AI could not be reached." };
  async function byAi(n) {
    const text = M.plainText(notesOf()), whole = pieces(text);
    if (!whole.length) return byRules(n, "There is too little text for the AI, so these were made without it.");
    let list = whole.slice(0, AI_PIECES); const cut = whole.length > AI_PIECES;
    while (list.length * AI_CARDS < n && list.length < AI_PIECES) { const i = list.reduce((a, p, k) => (p.length > list[a].length ? k : a), 0), p = list[i]; let at = p.indexOf("\n", p.length / 2); if (at < 0) at = p.indexOf(". ", p.length / 2) + 1; if (at < 80 || p.length - at < 80) break; list.splice(i, 1, p.slice(0, at), p.slice(at)); }   // a big set from short notes needs more than one request
    const size = list.reduce((sum, p) => sum + p.length, 0), got = [], old = had().map((c) => c.front); let done = 0, why = "";
    stage(0.08, "The AI is reading your notes. This can take up to a minute...");
    const ask = async (p, i) => {
      try {
        const r = await fetch("/api/flash", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ text: p, count: Math.max(1, Math.min(AI_CARDS, Math.ceil((n * p.length) / size))), avoid: old.slice(-LIMIT) }), signal: AbortSignal.timeout ? AbortSignal.timeout(90000) : undefined });
        const d = await r.json().catch(() => ({})); if (r.ok && Array.isArray(d.cards)) got[i] = d.cards; else why = why || d.error || "off";
      } catch (e) { why = why || "off"; }
      done++; stage(0.08 + (0.9 * done) / list.length, "The AI has read part " + done + " of " + list.length + "...");
    };
    for (let i = 0; i < list.length; i += 2) await Promise.all(list.slice(i, i + 2).map((p, k) => ask(p, i + k)));   // two at a time
    const text2 = (v, max) => (typeof v === "string" ? M.tidy(v).slice(0, max) : ""), made = M.choose([{ cards: got.flat().filter(Boolean).map((c) => ({ front: text2(c.front, 200), back: text2(c.back, 400), kind: c.kind === "qa" ? "qa" : "term" })).filter((c) => c.front && c.back) }], n, false, had()).cards;
    if (!made.length) return byRules(n, (WHY[why] || WHY.none) + " These were made without AI.");
    add(made, (made.length < n ? "The AI found fewer ideas than you asked for. " : "") + (cut ? "Your notes are long, so only the first part was used. Untick some sections to use the rest. " : "") + "Check each one in the next step.", true);
  }
  $("[data-make]").addEventListener("click", () => make(false)); $("[data-make-ai]").addEventListener("click", () => make(true));

  /* ---------- 5. Step 3: editing ---------- */
  const listBox = $("[data-list]"); let past = [], typing = null, picFor = 0;
  // Undo keeps a copy of the cards from before each change (the last 50). "typing" means a whole edit of one box is one step.
  function remember(before) { past.push((before || cards).map((c) => Object.assign({}, c))); if (past.length > 50) past.shift(); typing = null; $("[data-undo]").disabled = false; }
  const lengthNote = (c) => { const f = M.words(c.front), b = M.words(c.back); return f > 15 || b > 40 ? "Long card: a short " + (f > 15 ? "front" : "back") + " is easier to remember." : ""; };
  function cardHtml(c, i) {
    const n = i + 1;
    return '<li class="fc-card" data-i="' + i + '"><div class="fc-side"><b>' + n + "</b>" + (c.ai ? "<em>AI</em>" : "") + '<span class="fc-grip" data-grip title="Drag to move this card" aria-hidden="true">&#8942;&#8942;</span></div><div class="fc-body"><div class="fc-pair"><label>Front<textarea class="pdf-text" data-f="front" rows="2" maxlength="300" aria-label="Card ' + n + ', front">' + esc(c.front) + '</textarea></label><label>Back<textarea class="pdf-text" data-f="back" rows="2" maxlength="600" aria-label="Card ' + n + ', back">' + esc(c.back) + "</textarea></label></div>" +
      (c.img ? '<div class="fc-pic"><img src="' + esc(c.img) + '" alt=""><div class="np-field"><label for="fc-alt' + i + '">Describe the picture</label><input type="text" id="fc-alt' + i + '" class="pdf-text" data-f="alt" maxlength="160" value="' + esc(c.alt) + '"></div></div>' : "") +
      '<p class="fc-note" data-long>' + lengthNote(c) + '</p><div class="fc-tools"><button type="button" class="pdf-small" data-do="up" aria-label="Move card ' + n + ' up"' + (i ? "" : " disabled") + '>Up</button><button type="button" class="pdf-small" data-do="down" aria-label="Move card ' + n + ' down"' + (i < cards.length - 1 ? "" : " disabled") + '>Down</button><button type="button" class="pdf-small" data-do="pic" aria-label="' + (c.img ? "Change picture on card " : "Add picture to card ") + n + '">' + (c.img ? "Change picture" : "Add picture") + "</button>" + (c.img ? '<button type="button" class="pdf-small" data-do="nopic" aria-label="Remove picture from card ' + n + '">Remove picture</button>' : "") + '<button type="button" class="pdf-small" data-do="delete" aria-label="Delete card ' + n + '">Delete</button></div></div></li>';
  }
  function draw() { listBox.innerHTML = cards.map(cardHtml).join(""); $("[data-undo]").disabled = !past.length; $("[data-shuffle]").disabled = cards.length < 2; $("[data-ai-warn]").hidden = !cards.some((c) => c.ai); count(); }
  function focusCard(i, what) { const li = listBox.children[i]; if (!li) return; li.scrollIntoView({ block: "nearest", behavior: calm() ? "auto" : "smooth" }); const el = li.querySelector(what[0] === "[" ? what : '[data-f="' + what + '"]') || li.querySelector("textarea"); el.focus({ preventScroll: true }); }
  listBox.addEventListener("input", (e) => { const li = e.target.closest("li"), c = cards[li.dataset.i], f = e.target.dataset.f; if (typing !== e.target) { remember(); typing = e.target; } c[f] = e.target.value; if (f === "front") c.fitFront = 1; if (f === "back") c.fitBack = 1; li.querySelector("[data-long]").textContent = lengthNote(c); changed(); });
  listBox.addEventListener("focusout", () => { typing = null; });
  listBox.addEventListener("click", (e) => {
    const b = e.target.closest("[data-do]"); if (!b) return; const i = Number(b.closest("li").dataset.i), does = b.dataset.do;
    if (does === "up" || does === "down") { const j = i + (does === "up" ? -1 : 1); remember(); [cards[i], cards[j]] = [cards[j], cards[i]]; draw(); changed(); return focusCard(j, "[data-do=" + does + "]:not(:disabled)"); }
    if (does === "pic") { picFor = i; return $("[data-pic-file]").click(); }
    if (does === "nopic") { remember(); cards[i].img = cards[i].alt = ""; draw(); changed(); return focusCard(i, "[data-do=pic]"); }
    remember(); cards.splice(i, 1); draw(); changed(); say("Card deleted. Press Undo to bring it back."); if (cards.length) focusCard(Math.min(i, cards.length - 1), "[data-do=delete]"); else $("[data-undo]").focus();
  });
  $("[data-undo]").addEventListener("click", () => { if (!past.length) return; cards = past.pop(); typing = null; draw(); changed(); say("Undone."); if (!past.length) $("[data-list] textarea, [data-add]").focus({ preventScroll: true }); });
  $("[data-add]").addEventListener("click", () => { if (!room()) return say("A set can have " + LIMIT + " cards at most.", true); remember(); cards.push({ front: "", back: "", kind: "term" }); draw(); changed(); focusCard(cards.length - 1, "front"); });
  $("[data-shuffle]").addEventListener("click", () => { remember(); for (let i = cards.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [cards[i], cards[j]] = [cards[j], cards[i]]; } draw(); changed(); say("Cards shuffled."); });

  // Dragging a card by its dots, with a mouse or a finger. The Up and Down buttons do the same from the keyboard.
  let drag = null;
  listBox.addEventListener("pointerdown", (e) => { const g = e.target.closest("[data-grip]"); if (!g || e.button) return; e.preventDefault(); if (document.activeElement) document.activeElement.blur(); drag = { li: g.closest("li"), y: e.clientY }; drag.li.classList.add("is-moving"); g.setPointerCapture(e.pointerId); roll(); });
  listBox.addEventListener("pointermove", (e) => { if (drag) { drag.y = e.clientY; place(); } });
  function place() { const y = drag.y; for (const li of listBox.children) { if (li === drag.li) continue; const b = li.getBoundingClientRect(); if (y < b.top || y > b.bottom) continue; const before = y < b.top + b.height / 2; if (before && li.previousElementSibling !== drag.li) listBox.insertBefore(drag.li, li); else if (!before && li.nextElementSibling !== drag.li) listBox.insertBefore(drag.li, li.nextElementSibling); break; } }
  function roll() { if (!drag) return; const by = drag.y < 130 ? -12 : drag.y > innerHeight - 70 ? 12 : 0; if (by) { window.scrollBy(0, by); place(); } requestAnimationFrame(roll); }   // the page moves when the card reaches the top or bottom
  ["pointerup", "pointercancel"].forEach((t) => listBox.addEventListener(t, () => { if (!drag) return; const order = [...listBox.children].map((li) => cards[li.dataset.i]); drag = null; if (order.some((c, i) => c !== cards[i])) remember(); cards = order; draw(); changed(); }));

  $("[data-pic-file]").addEventListener("change", async (e) => {
    const f = e.target.files[0], c = cards[picFor]; e.target.value = ""; if (!f || !c) return;
    const url = URL.createObjectURL(f);
    try {   // drawn again at 900 dots at most, which also removes hidden details such as where a photo was taken
      const img = new Image(); img.src = url; await img.decode(); const k = Math.min(1, 900 / Math.max(img.width, img.height)), v = document.createElement("canvas"); v.width = Math.max(1, Math.round(img.width * k)); v.height = Math.max(1, Math.round(img.height * k));
      const x = v.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, v.width, v.height); x.drawImage(img, 0, 0, v.width, v.height); remember(); c.img = v.toDataURL("image/jpeg", 0.85); c.iw = v.width; c.ih = v.height; c.alt = c.alt || "";
      draw(); changed(); focusCard(picFor, "alt"); say("Picture added.");
    } catch (err) { say("That picture could not be opened. Try a JPG or PNG file.", true); } finally { URL.revokeObjectURL(url); }
  });

  /* ---------- 6. Step 4: design ---------- */
  const form = $("[data-form]");
  const CHOICES = {
    layout: [["term", "Term and definition", "Centred words"], ["qa", "Question and answer", "Key words become questions"], ["image", "Picture and text", "Large picture on the front"], ["cloze", "Fill in the blank", "A gap to complete"]],
    theme: Object.entries(P.THEMES).map(([k, t]) => [k, t.name, ""]),
    format: [["pdf", "PDF to print", "Best for paper cards"], ["pptx", "PowerPoint", "Words can be changed"], ["png", "PNG pictures", "ZIP, two for each card"], ["csv", "CSV", "For Anki and Quizlet"]],
  };
  Object.entries(CHOICES).forEach(([name, list]) => { $('[data-choices="' + name + '"]').innerHTML = list.map(([v, label, text]) => '<label class="fc-choice"><input type="radio" name="' + name + '" value="' + v + '">' + (name === "theme" ? '<span class="fc-swatch" aria-hidden="true" style="background:linear-gradient(90deg,' + P.THEMES[v].front + " 50%," + P.THEMES[v].back + " 50%);color:" + P.THEMES[v].ink + ";border-color:" + P.THEMES[v].line + '">Aa</span>' : "") + "<strong>" + label + "</strong>" + (text ? "<small>" + text + "</small>" : "") + "</label>").join(""); });
  form.elements.font.innerHTML = Object.entries(P.FONTS).filter(([, f]) => !f.spare).map(([k, f]) => '<option value="' + k + '">' + f.name + " (" + f.word + " style)</option>").join("");
  function fillForm() { Object.entries(design).forEach(([k, v]) => { const el = form.elements[k]; if (!el) return; if (el.type === "checkbox") el.checked = v; else el.value = v; }); }
  form.addEventListener("submit", (e) => e.preventDefault());
  form.addEventListener("input", (e) => {
    const el = e.target, k = el.name; if (!k) return;
    design[k] = el.type === "checkbox" ? el.checked : k === "per" ? Number(el.value) : el.value;
    if (k === "theme") { Object.assign(design, themeColours(el.value)); fillForm(); }
    if (k === "turn" && design.sides !== "fold") { design.sides = el.value === "landscape" ? "short" : "long"; fillForm(); }   // the flip edge that suits this direction
    if (!["format", "slides", "cut", "theme", "front", "back", "ink", "line"].includes(k)) cards.forEach((c) => { c.fitFront = c.fitBack = 1; });   // the words may fit now, so shrinking starts again
    changed(); redesign();
  });
  const SIDES = { long: "Your printer turns the paper like the page of a book, along its long edge. This is the most common setting.", short: "Your printer turns the paper along its short edge. The backs are turned to match.", fold: "Each card has its front and back side by side. Cut it out, fold it on the dotted line and glue it." };
  const FORMAT = { pdf: "", pptx: "The words stay as text that you can change in PowerPoint, Google Slides or Keynote.", png: "Each side is its own picture, in the shape shown in the preview.", csv: "Only the words are saved, not the pictures, colours or paper settings." };
  let turn = 0;
  // Each layout choice shows the front of a sample card, drawn like the real ones in the chosen colours.
  let samples = null;
  function samplePicture() {   // a simple router, for "Picture and text"
    const v = document.createElement("canvas"), x = v.getContext("2d"); v.width = 400; v.height = 260;
    x.fillStyle = x.strokeStyle = "#2f5f9e"; x.lineWidth = 12; x.lineCap = "round";
    x.beginPath(); x.roundRect(60, 150, 280, 70, 14); x.fill(); x.beginPath(); x.moveTo(110, 150); x.lineTo(90, 60); x.moveTo(290, 150); x.lineTo(310, 60); x.stroke();
    [110, 150, 190].forEach((at, i) => { x.fillStyle = i < 2 ? "#4ade80" : "#facc15"; x.beginPath(); x.arc(at, 185, 11, 0, 7); x.fill(); });
    return v.toDataURL();
  }
  async function thumbs() {
    samples = samples || { term: { front: "Router", back: "", kind: "term" }, qa: { front: "What does a router do?", back: "", kind: "qa" }, image: { front: "Name it", back: "", kind: "term", img: samplePicture(), iw: 400, ih: 260 }, cloze: { front: "A router joins [[two networks]] together", back: "", kind: "term" } };
    const list = Object.values(samples); await P.ready(list, design.font); const pics = await P.loadPictures(list);
    all('[data-choices="layout"] input').forEach((input) => {
      const d = Object.assign({}, design, { layout: input.value, size: "xl" }), g = P.page(d), v = canvasFor(g.w, g.h, 220);
      P.paint(v.getContext("2d"), P.scene(samples[input.value], "front", d, g.w, g.h), pics); v.setAttribute("aria-hidden", "true");
      const old = input.parentElement.querySelector("canvas"); if (old) old.replaceWith(v); else input.after(v);
    });
  }
  async function redesign() {   // runs after every change. "turn" stops a slow old one from drawing over a new one.
    const mine = ++turn, low = ["front", "back"].filter((s) => P.contrast(design[s], design.ink) < 4.5), faint = ["front", "back"].filter((s) => P.contrast(design[s], design.line) < (design.labels ? 4.5 : 3));
    $("[data-contrast]").textContent = low.length ? "The text is hard to read on the " + low.join(" and ") + ". Choose a lighter or darker colour." : faint.length ? "The border and labels are hard to see on the " + faint.join(" and ") + "." : "";
    $("[data-sides-help]").textContent = SIDES[design.sides]; $("[data-format-help]").textContent = FORMAT[design.format]; $("[data-slides-box]").hidden = design.format !== "pptx";
    thumbs().catch((e) => console.error(e));
    let missing = [];
    try { missing = await P.ready(cards, design.font); } catch (e) { say("The font could not be loaded. Check your internet connection.", true); }
    const pics = await P.loadPictures(cards); if (mine !== turn) return;
    if (step === 4) sample(pics); if (step === 5) preview(pics, missing);
  }
  function canvasFor(w, h, px) { const c = document.createElement("canvas"), k = Math.min(px * Math.min(2, devicePixelRatio || 1), 1600) / w; c.width = Math.round(w * k); c.height = Math.round(h * k); c.getContext("2d").setTransform(k, 0, 0, k, 0, 0); return c; }
  function sideCanvas(c, side, px, pics) { const g = P.page(design), v = canvasFor(g.w, g.h, px); P.paint(v.getContext("2d"), P.scene(c, side, design, g.w, g.h), pics); return v; }
  function sample(pics) { const box = $("[data-sample]"), c = (design.layout === "image" && cards.find((x) => x.img)) || cards[0]; if (!c) return; box.textContent = ""; ["front", "back"].forEach((s) => { const v = sideCanvas(c, s, 320, pics); v.setAttribute("role", "img"); v.setAttribute("aria-label", (s === "front" ? "Front: " : "Back: ") + P.sides(c, design)[s]); box.appendChild(v); }); }

  /* ---------- 7. Step 5: preview ---------- */
  let watcher = null;
  function lazily(els, drawOne) {   // draws only what is on the screen or close to it, so 100 cards stay quick
    if (watcher) watcher.disconnect();
    watcher = new IntersectionObserver((seen) => seen.forEach((s) => { if (s.isIntersecting) { watcher.unobserve(s.target); drawOne(s.target); } }), { rootMargin: "400px" }); els.forEach((el) => watcher.observe(el));
  }
  const overflows = () => { const g = P.page(design); return cards.map((c, i) => ({ i: i, sides: ["front", "back"].filter((s) => P.scene(c, s, design, g.w, g.h).over) })).filter((x) => x.sides.length); };
  function preview(pics, missing) {
    const g = P.page(design), over = overflows(), bad = new Set(over.map((x) => x.i)), overBox = $("[data-over]"), sheets = P.sheets(cards.length, design), papers = sheets.filter((s) => s.side !== "back").length;
    overBox.hidden = !over.length;
    overBox.innerHTML = !over.length ? "" : '<p role="status"><strong>' + (over.length === 1 ? "The words do not fit on 1 card." : "The words do not fit on " + over.length + " cards.") + '</strong> Make the text smaller, or edit the card.</p><ul>' + over.map((x) => "<li><span>Card " + (x.i + 1) + " (" + x.sides.join(" and ") + "): " + esc(M.strip(cards[x.i].front).slice(0, 60)) + '</span><button type="button" class="pdf-small fc-tall" data-shrink="' + x.i + '" aria-label="Shrink the text on card ' + (x.i + 1) + '">Shrink text</button><button type="button" class="pdf-small fc-tall" data-edit="' + x.i + '" aria-label="Edit card ' + (x.i + 1) + '">Edit card</button></li>').join("") + "</ul>" + (over.length > 1 ? '<button type="button" class="quiz-button pdf-secondary" data-shrink="all">Shrink the text on all of them</button>' : "");
    const m = $("[data-missing]"); m.hidden = !missing.length; m.textContent = missing.length ? "These signs cannot be put in a PDF and will be left out: " + missing.slice(0, 12).join(" ") : "";
    // Cards. A turned card stays turned when a setting changes.
    const flips = $("[data-flips]"), was = [...flips.children].map((li) => li.querySelector("button").getAttribute("aria-pressed")), shape = "aspect-ratio:" + g.w + "/" + g.h;
    flips.innerHTML = cards.map((c, i) => { const s = P.sides(c, design), on = was[i] === "true"; return '<li><button type="button" class="fc-flip" style="' + shape + '" data-i="' + i + '" aria-pressed="' + on + '" aria-label="' + esc("Card " + (i + 1) + ". Front: " + (s.front || c.alt || "picture") + ". Back: " + s.back) + '"><span></span></button><p class="fc-cap' + (bad.has(i) ? " is-bad" : "") + '"><span>Card ' + (i + 1) + "</span><span data-face>" + (bad.has(i) ? "Text does not fit" : on ? "Back" : "Front") + "</span></p></li>"; }).join("");
    // Pages
    $("[data-pages-note]").textContent = plural(papers, "sheet") + " of " + P.PAPER[design.paper].name + " paper, " + (design.sides === "fold" ? "printed on one side." : "printed on both sides. The backs are in a different order so that they line up with the fronts.") + (design.format === "png" || design.format === "csv" || (design.format === "pptx" && design.slides === "cards") ? " Your file type does not use these pages." : "");
    $("[data-pages]").innerHTML = sheets.map((s, n) => { const no = design.sides === "fold" ? n + 1 : Math.floor(n / 2) + 1, name = "Sheet " + no + (s.side === "fold" ? "" : s.side === "front" ? ", fronts" : ", backs"), first = Math.min(...s.cells.map((c) => c.i)) + 1, last = Math.max(...s.cells.map((c) => c.i)) + 1; return "<li><h4>" + name + '</h4><div data-page="' + n + '" role="img" aria-label="' + name + ": cards " + first + " to " + last + '" style="aspect-ratio:' + g.W + "/" + g.H + '"></div></li>'; }).join("");
    lazily([...all(".fc-flip"), ...all("[data-page]")], (el) => {
      if (el.dataset.page) { const v = canvasFor(g.W, g.H, 520); P.paintSheet(v.getContext("2d"), sheets[el.dataset.page], cards, design, pics); el.replaceChildren(v); }
      else el.firstElementChild.replaceChildren(sideCanvas(cards[el.dataset.i], "front", 260, pics), sideCanvas(cards[el.dataset.i], "back", 260, pics));
    });
  }
  $("[data-flips]").addEventListener("click", (e) => { const b = e.target.closest(".fc-flip"); if (!b) return; const on = b.getAttribute("aria-pressed") !== "true", face = b.parentElement.querySelector("[data-face]"); b.setAttribute("aria-pressed", on); if (!face.parentElement.classList.contains("is-bad")) face.textContent = on ? "Back" : "Front"; });
  $("[data-over]").addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.edit) { const i = Number(b.dataset.edit), side = overflows().find((x) => x.i === i).sides[0]; show(3, true); return focusCard(i, side); }
    const g = P.page(design), list = overflows().filter((x) => b.dataset.shrink === "all" || x.i === Number(b.dataset.shrink)); let stuck = 0;
    list.forEach((x) => x.sides.forEach((s) => { const k = P.shrink(cards[x.i], s, design, g.w, g.h); if (k) cards[x.i][s === "front" ? "fitFront" : "fitBack"] = k; else stuck++; }));
    changed(); redesign(); say(stuck ? "Some text would be too small to read. Edit the card, or put fewer cards on a page." : "The text now fits.", !!stuck); $("#fc-h5").focus({ preventScroll: true });
  });

  /* ---------- 8. Step 6: the file ---------- */
  let file = null, link = "";
  const NAMES = { pdf: ["PDF", ".pdf"], pptx: ["PowerPoint", ".pptx"], png: ["PNG pictures in a ZIP", ".zip"], csv: ["CSV", ".csv"] };
  $("[data-confirm]").addEventListener("click", async (e) => {
    const over = overflows();
    if (over.length && !(await window.siteConfirm({ title: "Some words do not fit", message: plural(over.length, "card") + " will have words cut off. Do you want to make the file anyway?", confirmText: "Make it anyway", cancelText: "Go back" }))) return;
    makeFile();
  });
  // A new file type chosen on the download step makes the new file straight away.
  $("[data-again]").addEventListener("change", (e) => { design.format = e.target.value; fillForm(); changed(); makeFile(); });
  async function makeFile() {
    $("[data-again]").value = design.format;
    const name = (title.normalize("NFC").replace(/[\\/:*?"<>|\u0000-\u001f]+/g, " ").replace(/\s+/g, " ").replace(/^[. ]+|[. ]+$/g, "") || "Flash cards"), kind = design.format, d = Object.assign({}, design), list = cards.map((c) => Object.assign({}, c)), text = $("[data-file-text]");
    file = { name: name + NAMES[kind][1] }; const mine = file; show(6); $("[data-file-box]").hidden = true; $("[data-making]").hidden = false; bar($("[data-file-bar]"), 0); text.textContent = "Making your file...";
    try {
      const work = kind === "pdf" ? P.pdf : X[kind], blob = await work(list, d, name, (n) => bar($("[data-file-bar]"), n));
      if (file !== mine) return;   // something was changed while the file was being made
      if (link) URL.revokeObjectURL(link); link = URL.createObjectURL(blob);
      const a = $("[data-file-link]"), size = blob.size < 1e6 ? Math.max(1, Math.round(blob.size / 1000)) + " KB" : (blob.size / 1e6).toFixed(1) + " MB"; a.href = link; a.download = file.name; a.textContent = "Download " + NAMES[kind][1].slice(1).toUpperCase();
      $("[data-file-facts]").innerHTML = [["File", file.name], ["Format", NAMES[kind][0]], ["Cards", list.length], ["Size", size]].map((r) => "<dt>" + r[0] + "</dt><dd>" + esc(r[1]) + "</dd>").join("");
      $("[data-quizlet]").hidden = kind !== "csv"; $("[data-file-help]").textContent = kind === "pdf" ? "Print at Actual size (100%)" + (d.sides === "fold" ? ", on one side." : ", on both sides, flipped on the " + d.sides + " edge. Try one sheet first.") : kind === "csv" ? "In Anki, choose File, Import. For Quizlet, copy the cards and paste them into its import box." : "";
      $("[data-file-box]").hidden = false; text.textContent = "Your file is ready."; a.focus({ preventScroll: true }); scrollTo(a);
    } catch (err) { console.error(err); file = null; count(); text.textContent = "The file could not be made. Check your internet connection, then go back and try again."; }
    $("[data-making]").hidden = true;
  }
  $("[data-quizlet]").addEventListener("click", async () => { try { await navigator.clipboard.writeText(X.quizlet(cards, design)); say("Copied. Paste it into Quizlet's import box."); } catch (e) { say("Your browser did not allow copying. Open the CSV file and copy the cards from there.", true); } });

  /* ---------- 9. Starting up ---------- */
  $("[data-clear]").addEventListener("click", async () => {
    if ((cards.length || material.length) && !(await window.siteConfirm({ title: "Start again?", message: "Your material and all your cards will be deleted.", confirmText: "Start again" }))) return;
    cards = []; material = []; past = []; file = null; nTouched = false; design = Object.assign({}, DESIGN, themeColours("classic")); setTitle(""); fillForm(); freshRows(); wantBox.value = ""; $("[data-paste]").value = ""; $("[data-stage]").hidden = true; $("[data-put]").value = "add"; if (link) URL.revokeObjectURL(link); link = "";
    filter.reset(); drawTray(); show(1); clearTimeout(keepTimer); try { sessionStorage.removeItem(KEEP); } catch (e) { /* storage is off */ }
  });
  try {   // bring the cards back after a refresh. Only known parts with the right types are used.
    const d = JSON.parse(sessionStorage.getItem(KEEP)), str = (v, n) => (typeof v === "string" ? v.slice(0, n) : "");
    if (d && Array.isArray(d.cards)) {
      material = (Array.isArray(d.material) ? d.material : []).filter((m) => m && m.state === "ok" && Number.isInteger(m.id) && Array.isArray(m.sections) && m.sections.every((s) => s && Array.isArray(s.cards)));
      nextId = Math.max(0, ...material.map((m) => m.id)) + 1;
      cards = d.cards.slice(0, LIMIT).map((c) => { const pic = /^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(c.img) && c.iw > 0 && c.ih > 0; return { front: str(c.front, 300), back: str(c.back, 600), kind: c.kind === "qa" ? "qa" : "term", ai: c.ai === true, img: pic ? c.img : "", iw: Number(c.iw), ih: Number(c.ih), alt: str(c.alt, 160), fitFront: Number(c.fitFront) || 1, fitBack: Number(c.fitBack) || 1 }; });
      fillForm(); Object.keys(design).forEach((k) => { const v = d.design && d.design[k], el = form.elements[k]; if (typeof v !== typeof design[k]) return; if (/^(front|back|ink|line)$/.test(k) ? /^#[0-9a-f]{6}$/i.test(v) : typeof v === "boolean" || (el.options ? [...el.options].some((o) => o.value === String(v)) : [...el].some((r) => r.value === v))) design[k] = v; });
      setTitle(str(d.title, 60));
    }
  } catch (e) { /* storage is off or the copy is broken */ }
  all(".bb-filters select, [data-put], [data-pick]").forEach((s) => { s.selectedIndex = 0; }); $("[data-ready-find]").value = ""; $("[data-ready-core]").checked = false;
  fillForm(); freshRows(); drawTray(); show(cards.length ? 3 : 1, true); if (cards.length) say("Your cards are back." + (material.length ? "" : " To make more, add your material again."));
  filter.tickFromAddress();   // a unit page can link here with one unit ticked: ?part=igcse-ict&unit=Storage%20Devices
})();
