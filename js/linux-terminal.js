/* The Linux Terminal tool (tools/linux-terminal.html): the practice computer of the Linux courses on its own page.
   Load js/linux-run.js and its parts and js/linux-term.js first.

   Parts of this file:
   1. Example tasks
   2. The page: window, script editor, task card
   3. Tasks: the examples, and the tasks of the lessons (tools/linux-tasks.json), opened with #task=... in the address
   4. Buttons: check, stop, open, download, link, size, full screen, reset
   5. Saving in localStorage and starting up */
(function () {
  "use strict";
  const root = document.querySelector("[data-linux-terminal]"), L = window.LinuxRun, T = window.LinuxTerm;
  if (!root || !L || !T) { return; }
  const el = T.el, $ = (s) => root.querySelector(s), esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  /* ---------- 1. Example tasks ---------- */

  const c = (type, label, fail, more) => Object.assign({ type: type, label: label, fail: fail }, more);
  const EXAMPLES = [
    { id: "example-look", title: "Look around", html: "<p>Go to the folder <code>station</code> and list what is in it. Then show the text of <code>readme.txt</code>.</p>", hint: "cd goes into a folder, ls lists it, and cat shows a text file.", cmd: {}, checks: [c("cwd", "You are in the folder station", "Use cd and the name of the folder.", { path: "~/station" }), c("typed", "You listed the folder", "Type ls.", { pattern: "^ls\\b" }), c("output_has", "You read readme.txt", "Use cat and the name of the file.", { text: "Ask before you delete" })], solution: ["cd station", "ls", "cat readme.txt"] },
    { id: "example-folders", title: "Make a place for a trip", html: "<p>You start in <code>station</code>. Make the folder <code>trips</code> with the folder <code>north</code> inside it. Put an empty file called <code>birds.txt</code> in <code>north</code>.</p>", hint: "mkdir -p makes a chain of folders. touch makes an empty file.", cmd: { start: "~/station" }, checks: [c("exists", "The folder trips/north is there", "Use mkdir -p with the path.", { path: "trips/north", is: "dir" }), c("exists", "birds.txt is in north", "Use touch with the whole path of the new file.", { path: "trips/north/birds.txt", is: "file" })], solution: ["mkdir -p trips/north", "touch trips/north/birds.txt"] },
    { id: "example-sort", title: "Sort the photos", html: "<p>You start in <code>station/photos</code>. Make the folder <code>puffins</code> and move all the puffin photos into it. Leave the other photos where they are.</p>", hint: "puffin-*.jpg stands for every name that starts with puffin- and ends with .jpg.", cmd: { start: "~/station/photos" }, checks: [c("exists", "The three puffin photos are in puffins", "Make the folder first, then use mv with a pattern.", { path: "puffins/puffin-03.jpg" }), c("gone", "They are no longer in photos", "Use mv, not cp.", { path: "puffin-01.jpg" }), c("exists", "The gull photo is still in photos", "Start again and move only the names that begin with puffin.", { path: "gull-01.jpg", given: true })], solution: ["mkdir puffins", "mv puffin-*.jpg puffins"] },
    { id: "example-errors", title: "Find the errors", html: "<p>You start in <code>station/logs</code>. Save all the lines with the word <code>ERROR</code> from <code>monday.log</code> in a new file called <code>errors.txt</code>.</p>", hint: "grep finds lines with a word. > sends them to a file.", cmd: { start: "~/station/logs" }, checks: [c("file_has", "errors.txt has the error lines", "Use grep with the word and the file, then > and the new name.", { path: "errors.txt", text: ["09:12 ERROR", "17:30 ERROR"] }), c("file_lacks", "It has no other lines", "grep must look for ERROR, in capitals.", { path: "errors.txt", text: ["OK", "WARN"] })], solution: ["grep ERROR monday.log > errors.txt"] },
    { id: "example-private", title: "Make a file private", html: "<p>You start in your home folder. Change the permissions of <code>notes.txt</code> so that only you can read and write it.</p>", hint: "6 is read and write, and 0 is nothing. The order is you, your group, others.", cmd: {}, checks: [c("mode", "Only you can read and write notes.txt", "Use chmod with 600, or take the rights away with go-rwx.", { path: "notes.txt", is: "600" })], solution: ["chmod 600 notes.txt"] },
    { id: "example-script", title: "Write a first script", html: "<p>Write a script called <code>hello.sh</code> that shows <code>Hello,</code> and the name that is typed after it. <code>./hello.sh Mei</code> must show <code>Hello, Mei</code>. Make it a program that can run.</p>", hint: "The first line is #!/bin/bash. $1 is the first word after the name of the script. chmod u+x lets it run.", cmd: {}, script: "hello.sh", checks: [c("mode", "hello.sh is allowed to run", "Use chmod u+x hello.sh.", { path: "hello.sh", has: "u+x" }), c("runs", "It greets Mei", "Use echo with \"Hello, $1\".", { command: "./hello.sh Mei", checks: [{ type: "output_has", text: "Hello, Mei" }] }), c("runs", "It greets another name too", "Do not write the name in the script. Use $1.", { command: "./hello.sh Tom", checks: [{ type: "output_has", text: "Hello, Tom" }] })], solution: ["nano hello.sh", "» #!/bin/bash", "» echo \"Hello, $1\"", "chmod u+x hello.sh", "./hello.sh Mei"] }
  ];

  /* ---------- 2. The page ---------- */

  const KEY = "computelounge-linux-terminal-v1", left = $("[data-left]"), right = $("[data-right]"), work = $("[data-work]"), pick = $("[data-tasks]"), checkBtn = $("[data-check]"), linkBtn = $("[data-link]"), scriptBtn = $("[data-script]"), cronBtn = $("[data-cron]"), restoreBtn = $("[data-restore]");
  const SR = window.ScrollReveal || null, kit = Object.assign({}, T.kit, SR ? { keyboardOpen: SR.keyboardOpen, closeKeyboard: SR.closeKeyboard, reveal: (n) => SR.reveal(n, false) } : {});
  const SIZES = [0.8, 0.9, 1, 1.15, 1.3, 1.5, 1.8, 2.2]; let size = 2, task = null, lessons = null, before = null, saveTimer = null, scriptName = "script.sh";
  const say = (t, bad) => { $("[data-status-text]").textContent = t; $("[data-status]").classList.toggle("ce-bad", !!bad); restoreBtn.hidden = true; };
  const help = T.makeHelp(), pc = T.makeWindow({ kit: kit, id: "tool", before: () => pad.save(), after: after }), pad = T.makePad({ id: "tool", label: "Script", machine: () => pc.machine(), after: keep });
  const card = el("section", "lx-task"); card.hidden = true; card.setAttribute("aria-label", "Practice task");
  left.append(card, pad.node); right.append(pc.node, help.node);
  const layout = () => { const on = !card.hidden || !pad.node.hidden; left.hidden = !on; work.classList.toggle("has-left", on); };
  function after() { const m = pc.machine(); help.show(m); pad.reload(); cronBtn.hidden = !(m.state === "ready" && m.w.cron.robin && m.cronDue()); keep(); }
  function start(t, saved) {   // a new practice computer, for a task or for free practice
    task = t; const m = L.machine(t ? t.cmd : {}); if (saved) { m.load(saved); } pad.drop(); pad.node.hidden = true; scriptBtn.setAttribute("aria-pressed", "false"); pc.machine(m); help.show(m);
    checkBtn.hidden = !t; linkBtn.hidden = !t || /^example/.test(t.id); cronBtn.hidden = !(m.w.cron.robin && m.cronDue()); showTask();
    const file = t && (t.script || (t.cmd && t.cmd.edit)); if (file) { openScript(file); } layout();
    pick.value = t && pick.querySelector("option[value=\"" + t.id + "\"]") ? t.id : ""; $("[data-full]").blur();
  }
  function showTask() {
    card.textContent = ""; card.hidden = !task; if (!task) { return; }
    card.classList.remove("is-new"); void card.offsetWidth; card.classList.add("is-new");
    if (task.lesson) { const p = el("p", "lx-from"); p.innerHTML = "From " + esc(task.course) + ": <a href=\"" + esc(task.href) + "\">" + esc(task.lesson) + "</a>"; card.appendChild(p); }
    card.appendChild(el("h2", "", task.title.replace(/^(Your turn|Project|Challenge): ?/, (a) => a))); const body = el("div", ""); body.innerHTML = task.html; card.appendChild(body);
    const ul = el("ul", "pc-checks"); task.checks.forEach((k) => { const li = el("li", "", k.label); li.setAttribute("data-pc-check", ""); ul.appendChild(li); }); card.append(el("p", "pc-checks-title", "Check task looks for:"), ul);
    if (task.hint) { const d = el("details", "pc-hint"); d.append(el("summary", "", "Click to show a hint"), el("p", "", task.hint)); card.appendChild(d); }
    const d2 = el("details", "pc-hint"), pre = el("pre", "pc-code"); pre.innerHTML = "<code>" + T.colour(task.solution.join("\n")) + "</code>"; pre.tabIndex = 0; d2.append(el("summary", "", "Click to show one answer"), pre); card.appendChild(d2);
    const res = el("p", "lx-result"); res.hidden = true; res.setAttribute("role", "status"); card.appendChild(res);
  }
  function openScript(name) { const m = pc.machine(); scriptName = name; if (!m.read(name)) { const was = m.cwd; m.edit(m.full(name), "#!/bin/bash\n"); m.cwd = was; } pad.open(name); scriptBtn.setAttribute("aria-pressed", "true"); layout(); }

  /* ---------- 3. Tasks ---------- */

  function fillPick() { pick.querySelectorAll("optgroup").forEach((g) => g.remove()); const group = (label, list) => { if (!list.length) { return; } const g = document.createElement("optgroup"); g.label = label; list.forEach((t) => { const o = document.createElement("option"); o.value = t.id; o.textContent = (t.lesson ? t.lesson + ": " : "") + t.title; g.appendChild(o); }); pick.appendChild(g); }; group("Short tasks", EXAMPLES); const shown = (lessons || []).filter((t) => t.shown); ["Linux Basic", "Linux Intermediate", "Linux Advanced"].forEach((n) => group(n, shown.filter((t) => t.course === n))); }
  async function getLessons() { if (lessons) { return lessons; } try { const r = await fetch("linux-tasks.json"); lessons = r.ok ? await r.json() : []; } catch (e) { lessons = []; } fillPick(); return lessons; }
  async function findTask(id) { return EXAMPLES.find((t) => t.id === id) || (await getLessons()).find((t) => t.id === id) || null; }
  async function open(id) { const t = await findTask(id); if (!t) { say("This task was not found. Pick one from the list.", true); return; } keep(); start(t, store().tasks[id] || ""); say(store().tasks[id] && store().tasks[id] !== "[]" ? "Your work from last time is back." : "Do the task in the terminal, then click Check task."); store().last = id; write(); }
  pick.addEventListener("change", () => { const v = pick.value; if (v) { open(v).then(() => { if (kit.PHONE.matches) { kit.reveal(card); } }); } else { keep(); start(null, store().free); store().last = ""; write(); say("Free practice: type any command."); } });

  /* ---------- 4. Buttons ---------- */

  checkBtn.addEventListener("click", () => {
    if (!task) { return; } const typing = kit.keyboardOpen(); kit.closeKeyboard(); pad.save(); const m = pc.machine(), marks = L.mark(task, m), ok = marks.every((k) => k.ok), res = card.querySelector(".lx-result");
    card.querySelectorAll("[data-pc-check]").forEach((li, i) => { li.classList.remove("is-pass", "is-fail"); const old = li.querySelector(".pc-check-msg"); if (old) { old.remove(); } li.classList.add(marks[i].ok ? "is-pass" : "is-fail"); if (!marks[i].ok) { li.appendChild(el("span", "pc-check-msg", marks[i].message)); } });
    res.hidden = false; res.className = "lx-result " + (ok ? "is-pass" : "is-fail"); res.textContent = ok ? "Great work! Every check passed." : m.state === "app" ? "Not yet. A program is still open in the terminal. Close it first." : "Not yet. Read the red notes, then try again."; say(res.textContent, !ok);
    setTimeout(() => kit.reveal(ok ? res : card), typing ? 400 : 0); keep();
  });
  $("[data-stop]").addEventListener("click", () => { pc.halt(); pc.focus(true); });
  cronBtn.addEventListener("click", () => { pc.machine().cronNext(); pc.changed(); });
  scriptBtn.addEventListener("click", () => { if (pad.node.hidden) { openScript(scriptName); say("Save the script, then run it in the terminal: bash " + scriptName); pad.area.focus({ preventScroll: true }); } else { pad.shut(); scriptBtn.setAttribute("aria-pressed", "false"); layout(); } });
  $("[data-file]").addEventListener("change", (e) => { const f = e.target.files[0]; e.target.value = ""; if (!f) { return; } if (f.size > 200000) { say("This file is too big. The most is 200 KB.", true); return; } f.text().then((t) => { if (/\u0000/.test(t)) { say("This is not a text file.", true); return; } const name = f.name.replace(/[\/\u0000]/g, ""), m = pc.machine(); m.edit("/home/robin/" + name, t.replace(/\r\n/g, "\n")); pc.changed(); say(name + " is now in the home folder of the practice computer. Type: cat ~/" + L.shq(name)); }); });
  $("[data-download]").addEventListener("click", () => {
    const old = card.parentNode.querySelector(".lx-save"); if (old) { old.remove(); layout(); return; }
    const m = pc.machine(), box = el("form", "lx-task lx-save"), lab = el("label", "", "Which file? "), inp = el("input", "py-filename"), go = T.button("quiz-button", "Download"); inp.id = "lx-save"; lab.htmlFor = "lx-save"; inp.type = "text"; inp.autocapitalize = "off"; inp.spellcheck = false; inp.value = pad.path() ? m.short(pad.path()) : "notes.txt"; go.type = "submit"; box.append(lab, inp, go); left.prepend(box); left.hidden = false; work.classList.add("has-left"); inp.focus(); inp.select();
    box.addEventListener("submit", (e) => { e.preventDefault(); pad.save(); const t = m.read(inp.value.trim()); if (t === null) { say("There is no file called " + inp.value + ". " + m.pathTip(inp.value, "No such file or directory"), true); return; } if (m.node(inp.value.trim()).s !== undefined) { say("This is a pretend picture or archive, so there is nothing to download.", true); return; } const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([t], { type: "text/plain" })); a.download = m.base(m.full(inp.value.trim())); document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 1000); box.remove(); layout(); say("Downloaded " + a.download + "."); });
  });
  linkBtn.addEventListener("click", () => { const u = location.href.replace(/#.*$/, "") + "#task=" + task.id; (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(() => say("The link is copied. Anyone who opens it sees this task."), () => say("Copy this link: " + u)); });
  const applySize = () => { root.style.setProperty("--fs-zoom", SIZES[size]); pad.repaint(); };
  $("[data-smaller]").addEventListener("click", () => { if (size > 0) { size--; applySize(); keep(); } }); $("[data-bigger]").addEventListener("click", () => { if (size < SIZES.length - 1) { size++; applySize(); keep(); } });
  const full = $("[data-full]"); function setFull(on) { root.classList.toggle("lx-full", on); document.documentElement.classList.toggle("lx-full-open", on); full.textContent = on ? "Exit full screen" : "Full screen"; full.setAttribute("aria-pressed", String(on)); pc.update(); }
  full.addEventListener("click", () => { const on = !root.classList.contains("lx-full"); setFull(on); if (on && root.requestFullscreen) { root.requestFullscreen().catch(() => { /* the page cover is enough */ }); } if (!on && document.fullscreenElement) { document.exitFullscreen().catch(() => { /* closed */ }); } });
  document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && root.classList.contains("lx-full")) { setFull(false); } });
  $("[data-reset]").addEventListener("click", async () => { const now = pc.machine().save(); if (now !== "[]" && window.siteConfirm && !(await window.siteConfirm({ title: "Reset the practice computer?", message: "All files go back to how they were" + (task ? " at the start of this task." : "."), confirmText: "Reset" }))) { return; } before = now; start(task, ""); keep(); say("The practice computer is new again."); restoreBtn.hidden = before === "[]"; });
  restoreBtn.addEventListener("click", () => { start(task, before); before = null; keep(); say("Your work is back."); });

  /* ---------- 5. Saving and starting ---------- */

  let data = null;
  function store() { if (!data) { try { data = JSON.parse(localStorage.getItem(KEY)); } catch (e) { data = null; } data = data && typeof data === "object" ? data : {}; data.tasks = data.tasks || {}; data.free = data.free || ""; data.last = data.last || ""; } return data; }
  function write() { clearTimeout(saveTimer); saveTimer = setTimeout(() => { try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) { /* storage is off or full */ } }, 300); }
  function keep() { if (!pc.machine()) { return; } const s = store(), t = pc.machine().save(); if (task) { s.tasks[task.id] = t; } else { s.free = t; } s.size = size; write(); }
  window.addEventListener("pagehide", () => { pad.save(); keep(); clearTimeout(saveTimer); try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) { /* storage is off */ } });

  root.hidden = false; if (typeof store().size === "number" && SIZES[store().size]) { size = store().size; } applySize(); fillPick(); getLessons();
  const hash = () => { const k = /^#task=([\w-]+)$/.exec(location.hash); return k ? k[1] : ""; };
  window.addEventListener("hashchange", () => { if (hash()) { open(hash()); } });
  start(null, store().free); if (hash()) { open(hash()); } else if (store().last) { open(store().last); } else { say(store().free && store().free !== "[]" ? "Your work from last time is back." : "Type a command, such as ls, and press Enter. Or pick a practice task."); }
  window.linuxTerminal = { examples: EXAMPLES, machine: () => pc.machine() };   // for the tests
}());
