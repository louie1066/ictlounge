/* The course and unit filter: Level, Subject, "Find a topic", tick boxes and the ticked chips. Used by Live Quiz Maker
   (js/quiz-builder.js) and Flash Card Builder (js/flash-cards.js), so both always work the same way.
   The page needs the data-ready-* parts (see content/tools/blast-off-quiz.html).
   const filter = window.UnitFilter(root, { dir: "quiz-sets/", thing: "questions" });
   dir     folder with units.json (every unit, so the filter works before anything else is loaded) and one <part>.json for each
           part of the site, fetched only when it is needed. All are made by generate.py.
   thing   what the number in brackets counts.
   count   (optional) gives that number for one unit: (unit, core, part, place in the part) => n. A unit with 0 is left out.
   changed (optional) is called after a tick changes.
   fold    (optional) puts the online and computer skills courses last, in one closed section, and hides a course with fewer
           questions than this number. The quizzes use it. Flash Card Builder lists every course as before.
   shuffle (optional) mixes the questions of every unit once, when a part is loaded, so each visit starts in a new order. The quizzes use it.
   A part with "g" (one heading for each unit, from the "= group" lines of a question bank) shows its units under those headings.
   A ticked unit is "part/number", or "part/all" for a course that is ticked whole. */
window.UnitFilter = function (root, opts) {
  "use strict";
  const $ = (s) => root.querySelector(s);
  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const unitBox = $("[data-ready-units]"), chosenBox = $("[data-ready-chosen]"), ticked = new Set(), sets = {};
  const levelBox = $("[data-ready-level]"), subjectBox = $("[data-ready-subject]"), coreBox = $("[data-ready-core]"), findBox = $("[data-ready-find]");
  const count = opts.count || ((u, core) => (core && u.length > 2 ? u[2] : u[1]));
  const mix = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } };   // changes the list itself
  let parts = null, shown = [], folded = [];
  const getJson = async (name) => { const r = await fetch(opts.dir + name + ".json"); if (!r.ok) throw new Error("load"); return r.json(); };
  const unitOf = (id) => { const cut = id.lastIndexOf("/"), p = parts.find((x) => x.k === id.slice(0, cut)); const at = id.slice(cut + 1); return at === "all" ? { part: p, name: p.p, at } : { part: p, name: p.u[at][0], at: Number(at) }; };
  const box = (id, name, n) => '<label class="bb-check"><input type="checkbox" value="' + esc(id) + '"' + (ticked.has(id) ? " checked" : "") + "><span>" + esc(name) + " <small>(" + n + ")</small></span></label>";
  const chipName = (u) => u.at === "all" ? u.name : u.part.p + ": " + u.name;
  const fits = (level, subject) => (!levelBox.value || level === levelBox.value) && (!subjectBox.value || subject === subjectBox.value || (subjectBox.value === "science" && subject === "biology"));   // Science takes in Biology too
  const tell = () => { if (opts.changed) opts.changed(); };
  async function load() { parts = parts || await getJson("units"); return parts; }
  async function apply() {   // shows only the units that match the chosen part and every typed word
    const words = findBox.value.toLowerCase().split(/\s+/).filter(Boolean), note = $("[data-ready-note]");
    if (!parts) { try { await load(); } catch (e) { note.textContent = "The list of units could not be loaded. Check your internet connection."; return; } return apply(); }
    const ask = levelBox.value || subjectBox.value || words.join("").length > 1, core = coreBox.checked; shown = [];
    let heading = "";
    const draw = (list) => list.map((p) => {
      if (p.h) {   // one tick box for the whole course; a typed word can match the course or any lesson in it
        const all = (p.p + " " + p.u.map((u) => u[0]).join(" ")).toLowerCase(), first = p.h !== heading, n = p.u.reduce((sum, u, i) => sum + count(u, false, p, i), 0);
        if (!n || !words.every((w) => all.includes(w))) return "";
        heading = p.h; shown.push(p.k + "/all");
        return (first ? "<strong>" + esc(p.h) + "</strong>" : "") + box(p.k + "/all", p.p, n);
      }
      const rows = p.u.map((u, i) => ({ id: p.k + "/" + i, name: u[0], g: p.g ? p.g[i] : "", n: count(u, core, p, i) })).filter((u) => u.n && words.every((w) => (p.p + " " + u.name).toLowerCase().includes(w)));
      shown = shown.concat(rows.map((u) => u.id));
      return rows.length ? "<strong>" + esc(p.p + (p.note ? " (" + p.note + ")" : "")) + "</strong>" + rows.map((u, i) => (u.g && (!i || rows[i - 1].g !== u.g) ? '<em class="bb-group">' + esc(u.g) + "</em>" : "") + box(u.id, u.name, u.n)).join("") : "";
    }).join("");
    const list = ask ? parts.filter((p) => fits(p.l, p.s) && !(opts.fold && p.h && p.u.reduce((sum, u) => sum + u[1], 0) < opts.fold)) : [];
    folded = [];
    if (opts.fold) {
      const top = draw(list.filter((p) => !p.h)), units = shown; shown = [];
      const courses = draw(list.filter((p) => p.h)); folded = shown; shown = units;
      const open = !units.length;   // opens by itself when only courses match, such as "python"
      unitBox.innerHTML = top + (courses ? '<details class="bb-fold"' + (open ? " open" : "") + "><summary>Coding and computer courses (" + folded.length + ')</summary><p class="bb-size">Best for people who have taken the course.</p><div class="bb-fold-in">' + courses + "</div></details>" : "");
      if (open) shown = folded;   // "Tick all shown" leaves out courses that are folded away
    } else unitBox.innerHTML = draw(list);
    unitBox.hidden = !shown.length; unitBox.scrollTop = 0;
    note.textContent = !ask ? "Choose a level or subject, or type a word. Then tick one or more boxes." : shown.length ? "Tick one or more. The number of " + opts.thing + " is in brackets." : "Nothing found. Try another word, or choose Any level and Any subject.";
    drawChosen();
  }
  function drawChosen() {   // the ticked units stay in view, whatever the filter shows
    const more = shown.filter((id) => !ticked.has(id)).length;
    chosenBox.innerHTML = [...ticked].map((id) => { const u = unitOf(id); return '<button type="button" class="pdf-small" data-untick="' + esc(id) + '" aria-label="Remove ' + esc(chipName(u)) + '">' + esc(chipName(u)) + ' <span aria-hidden="true">&times;</span></button>'; }).join("") +
      (shown.length > 1 && more ? '<button type="button" class="pdf-small" data-tick-all>Tick all ' + shown.length + " shown</button>" : "") + (ticked.size > 1 ? '<button type="button" class="pdf-small" data-untick-all>Untick all</button>' : "");
    chosenBox.hidden = !chosenBox.innerHTML;
    // "Core only" shows when a subject with Core and Supplement questions is listed or ticked.
    $("[data-ready-core-row]").hidden = !shown.concat([...ticked]).some((id) => unitOf(id).part.u.some((x) => x[2] < x[1]));
    tell();
  }
  [levelBox, subjectBox, coreBox].forEach((el) => el.addEventListener("change", apply));
  findBox.addEventListener("input", apply);
  unitBox.addEventListener("change", (e) => { if (e.target.checked) ticked.add(e.target.value); else ticked.delete(e.target.value); drawChosen(); });
  unitBox.addEventListener("toggle", (e) => {   // courses count as shown only while their section is open
    shown = shown.filter((id) => !folded.includes(id)).concat(e.target.open ? folded : []); drawChosen();
  }, true);
  chosenBox.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.untick) ticked.delete(b.dataset.untick); else if ("tickAll" in b.dataset) shown.forEach((id) => ticked.add(id)); else ticked.clear();
    unitBox.querySelectorAll("input").forEach((x) => { x.checked = ticked.has(x.value); }); drawChosen();
    (chosenBox.querySelector("button") || findBox).focus();
  });
  return {
    load: load, apply: apply, unitOf: unitOf, ticked: ticked, sets: sets,
    core: () => coreBox.checked,
    units: () => [...ticked].map(unitOf),
    total: () => [...ticked].map(unitOf).reduce((sum, u) => sum + u.part.u.reduce((n, x, i) => n + (u.at === "all" || u.at === i ? count(x, coreBox.checked, u.part, i) : 0), 0), 0),   // questions in the ticked boxes
    getSets: (units) => Promise.all([...new Set(units.map((u) => u.part.k))].map(async (k) => { if (sets[k]) return; const units = await getJson(k); if (opts.shuffle) units.forEach((u) => mix(u.qs)); sets[k] = units; })),
    reset() { levelBox.value = subjectBox.value = findBox.value = ""; coreBox.checked = false; ticked.clear(); return apply(); },
    async tickFromAddress() {   // a unit page links here with ?part=igcse-ict&unit=Storage%20Devices, to tick that unit
      const asked = new URLSearchParams(location.search), part = asked.get("part"), unit = asked.get("unit");
      if (!part) return;
      await apply();   // loads the list of units
      const p = parts && parts.find((x) => x.k === part && !x.h);
      if (!p) return;
      [levelBox.value, subjectBox.value] = [p.l, p.s];
      p.u.forEach((u, i) => { if (u[0] === unit) ticked.add(p.k + "/" + i); });
      await apply();
    },
  };
};
