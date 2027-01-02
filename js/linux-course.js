/* The Linux courses (linux-course/, -2 and -3; built by generate.py from content/linux-course). The lesson player is js/py-course.js,
   the same as the other coding courses. This file gives it what is different for Linux, as window.LinuxCourse.
   Load order: js/linux-run.js and its parts, js/linux-term.js, this file, js/py-course.js.
   Two kinds of editor:
   - Try it: the example's lines as chips to tap (or the example script), with a "Run next line" button
   - a task: the script editor (if it has a file), the terminal, Submit, Start again, Full screen and the saved work */
(function (G) {
  "use strict";
  const L = G.LinuxRun, T = G.LinuxTerm;
  if (!L || !T) { return; }
  if (typeof document === "undefined") { G.LinuxCourse = { colour: T.colour }; return; }
  const button = T.button; let editors = 0;

  // kit: helpers from js/py-course.js. opts: { code, task, taskId, fileName, onPass, cmd }
  function makeEditor(mount, opts, kit) {
    const el = kit.el, n = ++editors, isTask = !!opts.task, task = opts.task || {}, cmd = (isTask ? task.cmd : opts.cmd) || {}, hasFile = !!cmd.edit;
    const lines = isTask ? [] : String(opts.code || "").split("\n").filter((l) => l.trim());
    const groups = []; lines.forEach((l) => { if (/^» ?/.test(l) && groups.length && /^» ?/.test(groups[groups.length - 1][0])) { groups[groups.length - 1].push(l); } else { groups.push([l]); } });   // lines typed in nano belong together
    const root = el("div", "ce pc-editor pc-editor--cmd pc-editor--linux" + (isTask ? " pc-editor--task" : " pc-editor--try")), status = el("p", "pc-status"); status.setAttribute("role", "status");
    const say = (t, bad) => { status.textContent = t; status.classList.toggle("ce-bad", !!bad); };
    const newPc = () => L.machine(!isTask && hasFile ? Object.assign({}, cmd, { file: String(opts.code || "").replace(/\n+$/, "").split("\n") }) : cmd);
    const help = T.makeHelp();
    const pc = T.makeWindow({ kit: kit, id: n, before: () => pad.save(), after: afterChange }), pad = T.makePad({ id: n, machine: () => pc.machine(), after: keep });
    function keep() { if (isTask) { kit.progress.code[opts.taskId] = pc.machine().save(); kit.saveProgress(); } }
    function afterChange() { const m = pc.machine(); help.show(m); pad.reload(); cronBtn.hidden = !(m.state === "ready" && m.w.cron.robin && m.cronDue()); keep(); }

    let next = 0; const chips = [], mark = () => chips.forEach((c, i) => c.classList.toggle("is-next", i === next));
    if (!isTask) {
      if (hasFile) { const label = mount.querySelector(".pc-file-label"); if (label) { label.hidden = true; } } else if (groups.length) {
        const box = el("div", "cmd-chips"); box.appendChild(el("p", "cmd-chips-label", "Tap a line to type it:"));
        groups.forEach((g, i) => { const c = button("cmd-chip", ""); c.innerHTML = T.colour(g.join("\n")); c.addEventListener("click", () => { next = i; mark(); if (/^[»^]/.test(g[0])) { runNext(); } else { pc.type(g[0]); } }); chips.push(c); box.appendChild(c); });
        root.appendChild(box); mark();
      }
    }
    root.appendChild(pad.node);
    if (!isTask && hasFile) { root.appendChild(el("p", "cmd-hint", "Now run it: " + (cmd.run && cmd.run[cmd.run.length - 1] || "bash " + cmd.edit))); }
    root.appendChild(pc.node);

    const bar = el("div", "pc-toolbar"), cronBtn = button("quiz-button pdf-secondary", "⏩ Jump to the next cron job", "Move the clock to the next job, and run it"); cronBtn.hidden = true; let runBtn = null, submitBtn, againBtn, undoBtn, fullBtn, before = null;
    if (!isTask || hasFile) { runBtn = button("quiz-button py-run", !isTask && !hasFile ? "▶ Run next line" : "▶ Run", hasFile ? "Save the script and run it" : "Type the next line and run it"); bar.appendChild(runBtn); }
    if (isTask) { submitBtn = button("quiz-button pc-submit", "✓ Submit"); submitBtn.setAttribute("data-pc-action", ""); againBtn = button("quiz-button pdf-secondary", "Start again", "Put the practice computer back to how the task started"); undoBtn = button("quiz-button pdf-secondary", "Undo", "Get your work back"); undoBtn.hidden = true; fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen", "Make the terminal bigger"); fullBtn.setAttribute("aria-pressed", "false"); bar.append(submitBtn, againBtn, undoBtn, fullBtn); }
    bar.appendChild(cronBtn); cronBtn.addEventListener("click", () => { pc.machine().cronNext(); pc.changed(); });
    root.append(bar, status, help.node); let result = null;
    if (isTask) { result = el("div", "pc-result"); result.hidden = true; result.tabIndex = -1; root.appendChild(result); }
    mount.appendChild(root);

    const showWindow = () => kit.reveal(pc.node, false);
    function runNext() {
      if (!groups.length) { pc.focus(); return; }
      const m = pc.machine(), g = groups[next];
      if (m.state !== "ready" || /^[»^]/.test(g[0])) { L.drive(m, g, true); pc.changed(); } else { pc.send(g[0]); }
      next = (next + 1) % groups.length; mark(); if (pc.machine().state !== "ready") { pc.focus(true); }
    }
    function runFile() { const m = pc.machine(); pad.save(); if (m.state !== "ready") { m.stop(); pc.update(); } (cmd.run && cmd.run.length ? cmd.run : ["bash " + cmd.edit]).forEach((l) => { if (pc.machine().state === "ready") { pc.send(l); } }); if (pc.machine().state !== "ready") { pc.focus(true); } }
    if (runBtn) { runBtn.addEventListener("click", () => { if (hasFile) { runFile(); } else { runNext(); } showWindow(); }); }

    function restore(saved) { const m = newPc(); if (saved) { m.load(saved); } pad.drop(); pc.machine(m); if (hasFile) { pad.open(m.file); } else { pad.shut(); } help.show(m); cronBtn.hidden = !(m.state === "ready" && m.w.cron.robin && m.cronDue()); }
    function clearMarks() { mount.parentNode.querySelectorAll("[data-pc-check]").forEach((li) => { li.classList.remove("is-pass", "is-fail"); const old = li.querySelector(".pc-check-msg"); if (old) { old.remove(); } }); }

    const fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) { fullBox.classList.toggle("hc-full", on); document.documentElement.classList.toggle("hc-full-open", on); fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen"; fullBtn.setAttribute("aria-pressed", String(on)); pad.repaint(); pc.update(); if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); } }
    if (isTask) {
      submitBtn.addEventListener("click", () => {
        let typing = kit.keyboardOpen(); typing = kit.closeKeyboard() || typing; pad.save(); keep(); clearMarks();
        const m = pc.machine(), items = mount.parentNode.querySelectorAll("[data-pc-check]"), marks = L.mark(task, m), passed = marks.every((k) => k.ok);
        marks.forEach((k, i) => { if (!items[i]) { return; } items[i].classList.add(k.ok ? "is-pass" : "is-fail"); if (!k.ok) { items[i].appendChild(el("span", "pc-check-msg", k.message)); } });
        result.hidden = false; result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.innerHTML = passed ? "<p><strong>Great work!</strong> Your work passed every check.</p>" : "<p><strong>Not yet.</strong> " + (m.state === "app" ? "A program is still open in the terminal. Close it first. " : m.state === "line" ? "The terminal still waits for an answer. " : "") + "Read the red notes in the list above" + (help.open() ? " and the coloured box" : "") + ", change your work, then click Submit again.</p>";
        say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
        if (passed && opts.onPass) { opts.onPass(); }
        const scroll = () => { if (passed) { kit.revealFinish(pc.node); } else { kit.reveal(result, false); } }; if (typing) { kit.waitForSettle(scroll); } else { scroll(); }
      });
      againBtn.addEventListener("click", () => { pad.save(); const was = pc.machine().save(); if (was !== "[]") { before = was; undoBtn.hidden = false; } restore(""); keep(); clearMarks(); result.hidden = true; say("The practice computer is back to how the task started." + (was !== "[]" ? " Click Undo to get your work back." : "")); });
      undoBtn.addEventListener("click", () => { if (before === null) { return; } restore(before); before = null; undoBtn.hidden = true; keep(); say("Your work is back."); });
      fullBtn.addEventListener("click", () => { const on = !fullBox.classList.contains("hc-full"); setFull(on); if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(() => { /* the page cover is enough */ }); } if (!on && document.fullscreenElement) { document.exitFullscreen().catch(() => { /* already closed */ }); } });
      document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });
      window.addEventListener("pagehide", () => { pad.save(); keep(); });
    }

    let saved = ""; if (isTask && opts.code) { try { if (Array.isArray(JSON.parse(opts.code))) { saved = opts.code; } } catch (e) { saved = ""; } }
    restore(saved); if (saved && saved !== "[]") { say("Your work from last time is back."); }
    const taskBox = isTask ? mount.closest("[data-pc-task]") : null;
    if (taskBox) { taskBox.wdPage = { get: () => { pad.save(); return pc.machine().save(); }, set: (v) => { restore(v); keep(); }, solve: () => { restore(""); L.solve(task, pc.machine()); if (hasFile) { pad.open(pc.machine().file); } pc.update(); keep(); clearMarks(); result.hidden = true; } }; }
    return { focus: (quiet) => { if (isTask && hasFile) { pad.area.focus(quiet ? { preventScroll: true } : undefined); } else { pc.focus(quiet); } } };
  }
  G.LinuxCourse = { colour: T.colour, editor: makeEditor };
}(typeof window !== "undefined" ? window : globalThis));
