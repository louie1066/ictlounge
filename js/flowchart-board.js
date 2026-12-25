/* Flowcharts, part 3: the board where a flowchart is drawn, edited and run. It can go in the Flowchart Creator tool or in a lesson.
   Needs js/flowchart-core.js first. Styles: "Flowchart Creator" in css/styles.css (it also uses the .lg- board styles of the Logic Gate Simulator).

     const board = window.FlowchartBoard.create(box, options);

   options (all optional):
     chart       the chart to start with (see flowchart-core.js), or code: pseudocode to draw
     examples    [{ title, code }] for the example list         pseudocode   true: the "Draw from pseudocode" drop-down
     files       true: Save, Open and Download picture          check        true: the Check my flowchart button
     scene       the name of a live picture that follows the run (js/flowchart-scenes.js). An example can have one too: { title, code, scene }
     symbols     the add buttons to show, from ["terminator", "input", "output", "process", "decision", "subroutine"]
     edit        false: a fixed flowchart that can only be run  run          false: no Run panel
     onChange    called after every change
     data        lessons only, true: a box for each variable and the screen, in place of the output and the trace table
     words       lessons only: ["Wake up", "Is it raining?"]. Buttons with these words take the place of the text box, so nobody has to type. []: the words cannot be changed
   The board gives back: get() a copy of the chart, set(chart), check() the list of problems, test(cases) marks it (see Flowchart.test), say(text, isError),
   pick(id) selects a symbol and shows it. */
(function () {
  "use strict";
  const F = window.Flowchart, NS = "http://www.w3.org/2000/svg";
  const ADD = {
    terminator: ["terminator", "Start / Stop", "START"], input: ["io", "Input", "INPUT Number"], output: ["io", "Output", 'OUTPUT "Hello"'],
    process: ["process", "Process", "Total \u2190 0"], decision: ["decision", "Decision", "Number > 10?"], subroutine: ["subroutine", "Subroutine", "Sort list"]
  };
  const ICONS = { terminator: "M11 6H29A8 8 0 0 1 29 22H11A8 8 0 0 1 11 6Z", input: "M9 6H37L31 22H3Z", output: "M9 6H37L31 22H3Z", process: "M4 6H36V22H4Z", decision: "M20 2L37 14L20 26L3 14Z", subroutine: "M4 6H36V22H4ZM9 6V22M31 6V22" };
  const ABOUT = { terminator: "Terminator: where the flowchart starts or stops", process: "Process: something is worked out or done", io: "Input / output: a value goes in, or something is shown", decision: "Decision: a question with two answers", subroutine: "Subroutine: a job with its own flowchart" };
  const ZOOMS = [0.25, 0.33, 0.5, 0.67, 0.8, 1, 1.25, 1.5, 2, 2.5, 3];
  const HOW = "Press Run to watch the flowchart, or Step to follow it one symbol at a time.";
  const STILL = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  const MOUSE = !!(window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches);
  let boards = 0;

  function svg(tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function el(tag, cls, text) { const e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }
  function copy(v) { return JSON.parse(JSON.stringify(v)); }
  function plural(n, one) { return n + " " + one + (n === 1 ? "" : "s"); }
  function button(attr, text, more) { return '<button type="button" class="quiz-button pdf-secondary" ' + attr + ">" + text + "</button>" + (more || ""); }

  function create(host, options) {
    const o = Object.assign({ examples: [], symbols: Object.keys(ADD), edit: true, run: true, check: true }, options);
    const id = "fc" + (++boards);
    function checkHtml() { return o.edit && o.check ? '<div class="fc-checkbox">' + button("data-check", "Check my flowchart") + '<p class="fc-checked" data-checked role="status" aria-live="polite" hidden></p><ul class="fc-problems" data-problems hidden></ul></div>' : ""; }
    host.classList.add("fc");
    host.classList.toggle("fc--data", !!o.data);
    host.innerHTML =
      (o.examples.length ? '<div class="nt-controls"><div><label for="' + id + '-ex">Start from an example</label><select id="' + id + '-ex" class="pdf-text" data-example><option value="">Choose an example</option></select></div></div>' : "") +
      (o.pseudocode ? '<details class="nt-working fc-code" data-codebox><summary>Draw a flowchart from pseudocode</summary><div class="nt-working-body">' +
        '<label for="' + id + '-code">Type one step on each line. IF, CASE, WHILE, REPEAT and FOR all work, and so do plain steps such as Fill the kettle.</label>' +
        '<textarea id="' + id + '-code" class="pdf-text fc-codetext" data-code rows="9" maxlength="6000" spellcheck="false" autocomplete="off" autocapitalize="off"></textarea>' +
        '<div class="nt-buttons tt-buttons"><button type="button" class="quiz-button" data-draw>Draw flowchart</button></div><p class="nt-message nt-error" data-codemessage role="status" aria-live="polite"></p></div></details>' : "") +
      '<div class="lg-stage fc-stage" data-stage>' +
      // Add a symbol, then change it. The buttons for the whole board are under it, and Run is beside it (under it on phones).
      (o.edit ? '<p class="fc-title">Add a symbol</p><div class="fc-palette" role="group" aria-label="Add a symbol">' +
        o.symbols.map(function (k) { return '<button type="button" class="lb-add fc-add" data-add="' + k + '"><svg viewBox="0 0 40 28" width="40" height="28" aria-hidden="true" focusable="false"><path class="fc-shape fc-' + k + '" d="' + ICONS[k] + '"/></svg><span>' + ADD[k][1] + "</span></button>"; }).join("") + "</div>" +
        (o.words && !o.words.length ? "" : o.words ? '<p class="fc-title" id="' + id + '-words-title">Words for the selected symbol</p><div class="fc-wordlist" data-wordlist role="group" aria-labelledby="' + id + '-words-title"></div>' : '<p class="fc-title">Change the selected symbol</p>') +
        '<div class="fc-edit"><div class="fc-textbox"' + (o.words ? " hidden" : "") + '><label for="' + id + '-text" data-textlabel>Text in the symbol</label><div class="lg-row"><textarea id="' + id + '-text" class="pdf-text tt-input" data-text rows="2" maxlength="' + F.MAX_TEXT + '" spellcheck="false" autocomplete="off" autocapitalize="off" disabled></textarea>' +
        button('data-arrow aria-label="Put in the arrow sign, which gives a variable a value" title="Gives a variable a value: Total \u2190 5" disabled', "\u2190") + "</div></div>" +
        '<div class="fc-joinbox"><label for="' + id + '-join">Join an arrow to</label><select id="' + id + '-join" class="pdf-text" data-join disabled><option value="">Choose a symbol</option></select></div>' +
        '<div class="fc-editbuttons">' + button("data-swap hidden", "Swap") + button("data-delete disabled", "Delete") + "</div></div>" : "") +
      '<p class="pdf-status nt-message" data-message role="status" aria-live="polite"></p>' + (o.run ? "" : checkHtml()) +
      '<div class="fc-main' + (o.run ? "" : " fc-main--wide") + '"><div class="lg-frame fc-frame" data-frame tabindex="0" role="region" aria-label="Flowchart board"><svg class="lg-board fc-board" data-board xmlns="' + NS + '" role="group" aria-label="Flowchart"></svg></div>' +
      '<div class="fc-bar">' + (o.edit ? '<div class="lg-tool-group" role="group" aria-label="Changes">' + button("data-undo disabled", "Undo") + button("data-redo disabled", "Redo") + button("data-clear", "Clear board") + "</div>" : "") +
      '<div class="lg-tool-group" role="group" aria-label="Zoom">' + button('data-zoom="out" aria-label="Zoom out"', "&minus;") + '<span class="lg-zoom-level" data-zoom-level>100%</span>' +
      button('data-zoom="in" aria-label="Zoom in"', "+") + button('data-zoom="fit"', "Fit") + "</div>" +
      '<div class="lg-tool-group" role="group" aria-label="Board size">' + button('data-height="150"', "Bigger board").replace("pdf-secondary", "pdf-secondary lg-height") + button('data-height="-150"', "Smaller board").replace("pdf-secondary", "pdf-secondary lg-height") + button("data-full", "Full screen") + "</div></div>" +
      (o.run ? '<div class="fc-run" role="group" aria-label="Run the flowchart"><p class="fc-title">Run the flowchart</p><div class="fc-runbuttons"><button type="button" class="quiz-button" data-auto>Run</button>' + button("data-step", "Step") + button("data-end", "Run to end") + button("data-stop disabled", "Stop") + "</div>" +
        '<p class="fc-now" data-now role="status" aria-live="polite">' + HOW + "</p>" +
        '<form class="fc-ask" data-ask hidden><label for="' + id + '-ans" data-asklabel></label><div class="lg-row" data-asktyped><input type="text" id="' + id + '-ans" class="pdf-text tt-input" data-answer maxlength="100" autocomplete="off" autocapitalize="off" spellcheck="false"><button type="submit" class="quiz-button">Enter</button></div>' +
        '<div class="lg-row" data-askyes hidden><button type="button" class="quiz-button" data-yes></button><button type="button" class="quiz-button" data-no></button></div></form><div class="fc-scene" data-scene hidden></div>' +
        '<label class="fc-speed">Slow <input type="range" data-speed min="1" max="10" value="5" autocomplete="off" aria-label="Speed"> Fast</label>' + checkHtml() +
        (o.data ? '<div class="fc-data" data-data role="group" aria-label="Variables and screen"></div>' : "") +
        '<p class="fc-label">Output</p><div class="fc-output" data-output tabindex="0" role="log" aria-label="Output"></div>' +
        '<p class="fc-label">Trace table</p><div class="fc-trace" data-trace tabindex="0" role="region" aria-label="Trace table"></div></div>' : "") + "</div></div>" +
      (o.run ? '<details class="nt-working lg-why" data-why><summary>Click to see what happened at each step, and why</summary><div class="nt-working-body" data-whybody></div></details>' : "") +
      (o.files ? '<div class="fc-files"><div><label for="' + id + '-name">Name of your flowchart</label><input type="text" id="' + id + '-name" class="pdf-text" data-name value="My flowchart" maxlength="60" autocomplete="off"></div>' + (o.edit ? '<div class="fc-words"><label for="' + id + '-words">Decision answers</label><select id="' + id + '-words" class="pdf-text" data-words autocomplete="off"><option value="Yes">Yes / No</option><option value="True">True / False</option></select></div>' : "") + '<div class="nt-buttons tt-buttons">' +
        button("data-save", "Save") + button("data-open", "Open") + '<button type="button" class="quiz-button" data-picture>Download picture</button></div><input type="file" data-file accept=".json,application/json" hidden></div>' : "");

    function $(name) { return host.querySelector("[data-" + name + "]"); }
    function on(name, event, fn) { const e = $(name); if (e) { e.addEventListener(event, fn); } }
    const board = $("board"), frame = $("frame"), stage = $("stage"), message = $("message"), textBox = $("text"), joinBox = $("join"), problems = $("problems"), checked = $("checked");

    let chart = { words: ["Yes", "No"], shapes: [], lines: [] }, paths = {};
    let picked = null;       // { kind: "shape" | "line", id }
    let pending = null;      // the joining point tapped first: { id, side }
    let drag = null, hover = null;
    let past = [], future = [], typing = null, savedAt = "";
    let zoom = 1, autoFit = true, fitHeight = 420, chosenHeight = 0, lastWidth = 0;
    let runner = null, timer = 0;

    function find(id2) { return chart.shapes.find(function (s) { return s.id === id2; }); }
    function findLine(id2) { return chart.lines.find(function (l) { return l.id === id2; }); }
    function pickedShape() { return picked && picked.kind === "shape" ? find(picked.id) : null; }
    function newId() { return 1 + chart.shapes.concat(chart.lines).reduce(function (m, x) { return Math.max(m, x.id); }, 0); }
    function outs(id2) { return chart.lines.filter(function (l) { return l.from === id2; }); }
    function say(text, isError) { message.textContent = text || ""; message.classList.toggle("nt-error", !!isError); }
    function shortText(s) { const t = s.text.replace(/\s+/g, " ").trim() || "(empty)"; return t.length > 30 ? t.slice(0, 28) + "\u2026" : t; }

    // ---------- Changing the chart, with Undo ----------

    function change(fn) {
      const before = JSON.stringify(chart);
      fn();
      if (JSON.stringify(chart) !== before) { remember(before); }
      changed();
    }
    function remember(before) { past.push(before); if (past.length > 100) { past.shift(); } future = []; }
    function hideProblems() { if (problems) { problems.hidden = checked.hidden = true; } }
    function changed() {
      hideProblems();
      stopRun();
      render();
      if (o.run) { showScene(); showData(); }
      if (o.onChange) { o.onChange(); }
    }
    function step(from, to, words) {
      if (!from.length) { return; }
      typing = null;
      to.push(JSON.stringify(chart));
      chart = JSON.parse(from.pop());
      picked = pending = null;
      if (autoFit) { fit(); }
      changed();
      say(words);
    }
    function load(next, words) {       // a new chart from an example, pseudocode or a file; Undo brings the old one back
      const before = JSON.stringify(chart);
      if (chart.shapes.length) { remember(before); }
      typing = null; picked = pending = null;
      chart = next;
      chosenHeight = 0;
      paths = F.routes(chart);
      fit();
      const spare = 10 * Math.floor((frame.clientWidth / zoom - contentSize().w) / 20);      // a narrow chart goes in the middle of the board
      if (spare > 0 && chart.shapes.length) { chart.shapes.forEach(function (s) { s.x += spare; }); }
      changed();
      frame.scrollLeft = Math.max(0, (contentSize().w * zoom - frame.clientWidth) / 2);
      frame.scrollTop = 0;
      say(words);
    }

    // ---------- Zoom and board size (as in the Logic Gate Simulator) ----------

    function isFull() { return stage.classList.contains("lg--full"); }
    function contentSize() { const b = F.bounds(chart, paths); return { w: b.r + 36, h: b.b + 30 }; }
    function sizeBoard() {
      const c = contentSize();
      frame.style.height = isFull() ? "" : (chosenHeight || fitHeight) + "px";
      board.style.width = Math.floor(c.w * zoom) + "px";
      board.style.height = Math.floor(c.h * zoom) + "px";
      board.style.backgroundSize = 20 * zoom + "px " + 20 * zoom + "px";
      const box = board.getBoundingClientRect();
      board.setAttribute("viewBox", "0 0 " + (box.width || 320) / zoom + " " + (box.height || 300) / zoom);
      $("zoom-level").textContent = Math.round(zoom * 100) + "%";
      host.querySelector('[data-zoom="out"]').disabled = zoom <= ZOOMS[0];
      host.querySelector('[data-zoom="in"]').disabled = zoom >= ZOOMS[ZOOMS.length - 1];
    }
    // whole: show all of it, however small. Otherwise fit the width, but keep the words big enough to read.
    function fit(whole) {
      const c = contentSize(), w = frame.clientWidth || 320;
      zoom = Math.min(isFull() && !whole ? 1.25 : 1, c.w ? w / c.w : 1);
      if (whole) { zoom = Math.min(zoom, frame.clientHeight / c.h); }
      zoom = Math.max(whole ? ZOOMS[0] : 0.7, zoom);
      const small = w < 500, pic = small && chart.scene;      // on a phone, a lower board leaves room for the live picture
      fitHeight = Math.min(pic ? 300 : small ? 400 : 620, Math.max(pic ? 300 : small ? 360 : 460, Math.ceil(c.h * zoom) + 4));
      autoFit = !whole;
    }
    function setZoom(z, cx, cy) {      // keeps the same spot of the chart under the point (cx, cy) of the frame
      if (cx === undefined) { cx = frame.clientWidth / 2; cy = frame.clientHeight / 2; }
      const x = (frame.scrollLeft + cx) / zoom, y = (frame.scrollTop + cy) / zoom;
      zoom = Math.min(ZOOMS[ZOOMS.length - 1], Math.max(ZOOMS[0], z));
      autoFit = false;
      render();
      frame.scrollLeft = x * zoom - cx;
      frame.scrollTop = y * zoom - cy;
    }
    function reveal(s, limit, room) {   // scroll the frame just enough to show a symbol
      const z = F.size(s), gap = room || 14;
      function by(start, size, scroll, view) {
        const from = start * zoom - gap, to = (start + size) * zoom + gap;
        return Math.max(-limit, Math.min(limit, to > scroll + view ? Math.min(to - scroll - view, from - scroll) : from < scroll ? from - scroll : 0));
      }
      const left = by(s.x - z.w / 2, z.w, frame.scrollLeft, frame.clientWidth), top = by(s.y, z.h, frame.scrollTop, frame.clientHeight);
      if (left || top) { frame.scrollBy({ left: left, top: top, behavior: room && !STILL ? "smooth" : "auto" }); }
    }
    function setFull(full) {           // covers the page with CSS as well, because iPhones do not allow real full screen for this
      stage.classList.toggle("lg--full", full);
      document.documentElement.classList.toggle("lg-no-scroll", full);
      $("full").textContent = full ? "Exit full screen" : "Full screen";
      if (full && stage.requestFullscreen) { stage.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!full && document.fullscreenElement) { document.exitFullscreen().catch(function () {}); }
      frame.style.height = "";
      fit();
      render();
    }

    // ---------- Putting it on the screen ----------

    function render() {
      const focused = document.activeElement && board.contains(document.activeElement) && document.activeElement.getAttribute("data-shape");
      paths = F.routes(chart);
      sizeBoard();
      while (board.firstChild) { board.removeChild(board.firstChild); }
      chart.lines.forEach(function (l) {
        const p = paths[l.id];
        if (!p) { return; }
        const g = svg("g", { "data-line": l.id, "class": "fc-line" + (isPicked("line", l.id) ? " fc-picked" : "") + (runner && runner.via === l.id ? " fc-now-line" : runner && runner.went && runner.went[l.id] ? " fc-went-line" : "") }, board);
        svg("path", { d: F.linePath(p), "class": "lg-wire-hit" }, g);
        svg("path", { d: F.linePath(p), "class": "fc-wire" }, g);
        svg("path", { d: F.arrowHead(p), "class": "fc-head" }, g);
      });
      chart.shapes.forEach(function (s) {
        const z = F.size(s), d = F.outline(s), pick = isPicked("shape", s.id);
        const g = svg("g", { "data-shape": s.id, transform: "translate(" + s.x + " " + s.y + ")", tabindex: "0", role: o.edit ? "button" : "img",
          "class": "fc-part" + (pick ? " fc-picked" : "") + (runner && runner.at === s.id ? " fc-now-part" : ""), "aria-label": F.NAMES[s.type] + ": " + (s.text.replace(/\s+/g, " ").trim() || "empty") + (pick ? ", selected" : "") }, board);
        if (pick) { svg("rect", { x: -z.w / 2 - 6, y: -6, width: z.w + 12, height: z.h + 12, rx: 6, "class": "lg-select-box" }, g); }
        svg("path", { d: d[0], "class": "fc-shape fc-" + kindOf(s) }, g);
        if (d[1]) { svg("path", { d: d[1], "class": "fc-shape fc-inner fc-" + kindOf(s) }, g); }
        z.lines.forEach(function (t, i) { svg("text", { x: 0, y: F.textY(z, i), "class": "fc-text" }, g).textContent = t; });
        if (o.edit) {
          F.SIDES.forEach(function (side) {        // joining points: shown on the selected symbol, under the mouse, and on every symbol while joining
            const p = F.pin(s, side), first = pending && pending.id === s.id && pending.side === side;
            const pinG = svg("g", { "data-pin": side, "class": "fc-pin" + (first ? " fc-pin-first" : "") }, g);
            svg("circle", { cx: p[0] - s.x, cy: p[1] - s.y, r: 14, "class": "lg-pin-hit" }, pinG);
            svg("circle", { cx: p[0] - s.x, cy: p[1] - s.y, r: first ? 7 : 5.5, "class": "fc-dot" }, pinG);
          });
        }
      });
      chart.lines.forEach(function (l) {
        if (!l.label || !paths[l.id]) { return; }
        const at = F.labelAt(paths[l.id], l.fromSide);
        svg("text", { x: at[0], y: at[1], "text-anchor": at[2], "class": "fc-answer" }, board).textContent = F.word(chart, l.label);
      });
      board.classList.toggle("fc-joining", !!pending || !!(drag && drag.pin && drag.moved));
      if (drag && drag.pin && drag.moved) { svg("path", { d: "M" + drag.from[0] + " " + drag.from[1] + "L" + drag.x + " " + drag.y, "class": "fc-rubber" }, board); }
      if (focused) { const again = board.querySelector('[data-shape="' + focused + '"]'); if (again) { again.focus({ preventScroll: true }); } }
      showEdit();
      showTip();
    }
    // Lessons with "words": tap a symbol, then tap its words
    const bank = o.words && o.words.length ? $("wordlist") : null;
    if (bank) {
      o.words.forEach(function (w) {
        const b = el("button", "fc-word", w);
        b.type = "button";
        b.addEventListener("click", function () {
          const s = pickedShape();
          if (!s || s.type === "terminator") { say(s ? "START and STOP keep their own words. Add or tap another symbol first." : "Add a symbol or tap one first. Then tap its words.", true); return; }
          typing = null;
          const z = F.size({ type: s.type, text: w });      // longer words need more room: move this symbol, and all to the right of it, away from its neighbour on the left
          const by = Math.max.apply(null, [0].concat(chart.shapes.map(function (t) { const q = F.size(t); return t.x < s.x && s.y < t.y + q.h && s.y + z.h > t.y ? (z.w + q.w) / 2 + 14 - (s.x - t.x) : 0; })));
          if (by > 0) { const from = s.x; chart.shapes.forEach(function (t) { if (t.x >= from) { t.x += 10 * Math.ceil(by / 10); } }); }
          textBox.value = w;
          typed();
          typing = null;
          say("The words are in the symbol.");
        });
        bank.appendChild(b);
      });
    }
    function toText() { if (bank) { bank.firstChild.focus({ preventScroll: true }); } else if (!o.words) { textBox.focus(); textBox.select(); } }

    function kindOf(s) { return s.type === "io" ? (/^\s*(output|print|display)\b/i.test(s.text) ? "output" : "input") : s.type; }
    function isPicked(kind, id2) { return !!picked && picked.kind === kind && picked.id === id2; }

    function showEdit() {
      if (!o.edit) { return; }
      const s = pickedShape(), l = picked && picked.kind === "line" ? findLine(picked.id) : null, w = chart.words;
      textBox.disabled = !s;
      $("arrow").disabled = !s || s.type !== "process";
      if (!s) { textBox.value = ""; } else if (textBox.value !== s.text) { textBox.value = s.text; }
      textBox.placeholder = s ? "" : "Select a symbol to change its text";
      $("textlabel").textContent = s ? "Text in the " + F.NAMES[s.type].toLowerCase() + " symbol" : "Text in the symbol";
      $("undo").disabled = !past.length;
      $("redo").disabled = !future.length;
      $("delete").disabled = !picked;
      $("swap").hidden = !(l && l.label);
      $("swap").textContent = "Swap " + w[0] + " and " + w[1];
      if ($("words")) { $("words").value = w[0]; }
      if (bank) {
        Array.from(bank.children).forEach(function (b) {
          b.setAttribute("aria-pressed", String(!!s && s.text === b.textContent));
          b.classList.toggle("is-used", chart.shapes.some(function (t) { return t.text === b.textContent; }));
        });
      }
      joinBox.disabled = !s || F.isStop(s) || chart.shapes.length < 2;
      while (joinBox.options.length > 1) { joinBox.remove(1); }
      if (!joinBox.disabled) { chart.shapes.forEach(function (t) {
        if (t === s || (t.type === "terminator" && F.isStart(t))) { return; }
        const twins = o.words ? chart.shapes.filter(function (x) { return x.text === t.text; }).sort(function (a, b) { return a.y - b.y || a.x - b.x; }) : [];      // lessons: symbols with the same words get a number
        joinBox.add(new Option(shortText(t) + (twins.length > 1 ? " (number " + (twins.indexOf(t) + 1) + " from the top)" : ""), t.id));
      }); }
      joinBox.value = "";
    }

    // ---------- Adding, joining and removing ----------

    function touches(x, y, z, not) {
      return chart.shapes.some(function (t) { const q = F.size(t); return t !== not && Math.abs(x - t.x) < (z.w + q.w) / 2 + 14 && y < t.y + q.h + 14 && y + z.h + 14 > t.y; });
    }
    function freeAnswer(s) {      // the answer that the next arrow from a decision gets, or null when both are used
      const used = outs(s.id).map(function (l) { return l.label; });
      return used.indexOf("yes") < 0 ? "yes" : used.indexOf("no") < 0 ? "no" : null;
    }
    function freeSide(s, label) {
      const used = outs(s.id).map(function (l) { return l.fromSide; }), order = label === "no" ? ["right", "left", "bottom"] : ["bottom", "right", "left"];
      return order.find(function (side) { return used.indexOf(side) < 0; }) || "bottom";
    }

    // A new symbol goes under the selected one and is joined to it. If the selected symbol (or arrow) already leads somewhere, it goes in between.
    function add(kind) {
      if (chart.shapes.length >= F.MAX_SHAPES) { say("The board has " + F.MAX_SHAPES + " symbols, which is the most it can take.", true); return; }
      const what = ADD[kind], s = { id: newId(), type: what[0], text: o.words && kind !== "terminator" ? "" : what[2], x: 0, y: 0 };
      if (kind === "terminator" && chart.shapes.some(function (t) { return t.type === "terminator" && F.isStart(t); })) { s.text = "STOP"; }
      const z = F.size(s), start = s.type === "terminator" && F.isStart(s), stop = s.type === "terminator" && !start;
      let words = "", from = pickedShape(), between = picked && picked.kind === "line" ? findLine(picked.id) : null;
      if (from && F.isStop(from)) { from = null; }
      if (from && from.type !== "decision" && outs(from.id).length) { between = outs(from.id)[0]; }
      if (between && (start || stop)) { between = null; from = null; }
      if (from && (start || (from.type === "decision" && !freeAnswer(from)))) { from = null; }
      change(function () {
        if (between) {
          const a = find(between.from), b = find(between.to), y = a.y + F.size(a).h + 46, down = b.y > a.y;
          s.x = down && between.fromSide !== "bottom" ? b.x : a.x;
          s.y = down && between.fromSide !== "bottom" ? b.y : y;
          const next = down ? b.y : y, shift = s.y + z.h + 46 - next;
          if (down && shift > 0) { chart.shapes.forEach(function (t) { if (t.y >= next) { t.y += shift; } }); }
          chart.shapes.push(s);
          const tail = { id: s.id + 1, from: s.id, fromSide: "bottom", to: between.to, toSide: between.toSide, label: s.type === "decision" ? "yes" : "" };
          between.to = s.id; between.toSide = "top";
          chart.lines.push(tail);
          words = " It is joined in between.";
        } else if (from) {
          const label = from.type === "decision" ? freeAnswer(from) : "", side = freeSide(from, label), q = F.size(from);
          s.x = side === "bottom" ? from.x : from.x + (side === "right" ? 1 : -1) * 10 * Math.ceil((q.w / 2 + z.w / 2 + 40) / 10);
          if (s.x - z.w / 2 < 52) { const push = 10 * Math.ceil((52 + z.w / 2 - s.x) / 10); chart.shapes.forEach(function (t) { t.x += push; }); s.x += push; }
          s.y = from.y + q.h + 46;
          while (touches(s.x, s.y, z)) { s.y += 10; }
          chart.shapes.push(s);
          chart.lines.push({ id: s.id + 1, from: from.id, fromSide: side, to: s.id, toSide: "top", label: label });
          words = label ? " It is joined to the " + F.word(chart, label) + " arrow." : " It is joined to the symbol above it.";
        } else {
          const middle = chart.shapes.length ? chart.shapes[0].x : 10 * Math.round(Math.min(420, Math.max(300, frame.clientWidth / zoom)) / 20);
          s.x = middle; s.y = 26;
          while (touches(s.x, s.y, z)) { s.y += 10; }
          chart.shapes.push(s);
          words = chart.shapes.length > 1 ? " Join it with an arrow." : "";
        }
        picked = { kind: "shape", id: s.id };
        pending = null;
      });
      if (autoFit) { paths = F.routes(chart); fit(); render(); }
      say(what[1] + " symbol added." + words + (s.type === "terminator" ? "" : o.words ? " Now tap its words." : " Now change its text."));
      reveal(s, Infinity);
      if (MOUSE && s.type !== "terminator" && !o.words) { textBox.focus({ preventScroll: true }); textBox.select(); }
    }

    function bestSide(a, b) {      // the side of b that faces a
      const qa = F.size(a), qb = F.size(b);
      if (Math.abs(a.y + qa.h / 2 - b.y - qb.h / 2) < 40) { return a.x < b.x ? "left" : "right"; }
      return "top";
    }
    function join(fromId, fromSide, toId, toSide) {
      const a = find(fromId), b = find(toId);
      if (a === b) { say("An arrow must go to a different symbol.", true); return; }
      if (F.isStop(a)) { say("Nothing can come after STOP. Arrows only go into it.", true); return; }
      if (b.type === "terminator" && F.isStart(b)) { say("Arrows only leave a START symbol. To repeat steps, point the arrow at the symbol after START.", true); return; }
      let label = "", words = "Arrow added.";
      if (a.type === "decision") {
        label = freeAnswer(a);
        if (!label) { say("This decision already has two arrows. Select one and delete it first.", true); return; }
        words = "Arrow added for " + F.word(chart, label) + ".";
      } else if (outs(a.id).length) { words = "Arrow moved. Only a decision can have two arrows leaving it."; }
      change(function () {
        if (a.type !== "decision") { chart.lines = chart.lines.filter(function (l) { return l.from !== a.id; }); }
        chart.lines.push({ id: newId(), from: a.id, fromSide: fromSide || freeSide(a, label), to: b.id, toSide: toSide || bestSide(a, b), label: label });
      });
      say(words);
    }

    function removePicked() {
      if (!picked) { return; }
      const s = pickedShape(), line = picked.id;
      change(function () {
        if (!s) { chart.lines = chart.lines.filter(function (l) { return l.id !== line; }); }
        else {
          const ins = chart.lines.filter(function (l) { return l.to === s.id; }), next = outs(s.id);
          chart.shapes = chart.shapes.filter(function (t) { return t !== s; });
          chart.lines = chart.lines.filter(function (l) { return l.from !== s.id && (l.to !== s.id || next.length === 1); });
          if (next.length === 1) { ins.forEach(function (l) { l.to = next[0].to; l.toSide = next[0].toSide; }); chart.lines = chart.lines.filter(function (l) { return l.from !== l.to; }); }   // close the gap
        }
        picked = pending = null;
      });
      say((s ? "Symbol" : "Arrow") + " deleted. Press Undo to bring it back.");
    }

    // ---------- Typing in a symbol ----------

    function typed() {
      const s = pickedShape();
      if (!s) { return; }
      if (!typing || typing.id !== s.id) {      // the first letter: one Undo step for all the typing in this symbol
        typing = { id: s.id, bottom: s.y + F.size(s).h, tall: F.size(s).h, at: {} };
        chart.shapes.forEach(function (t) { typing.at[t.id] = t.y; });
        remember(JSON.stringify(chart));
      }
      if (s.type === "process" && /<-/.test(textBox.value)) {
        const end = textBox.selectionEnd, text = textBox.value;
        textBox.value = text.replace(/<-/g, "\u2190");
        textBox.setSelectionRange(end - (text.slice(0, end).match(/<-/g) || []).length, end - (text.slice(0, end).match(/<-/g) || []).length);
      }
      s.text = textBox.value;
      const grown = Math.max(0, F.size(s).h - typing.tall);       // a taller symbol moves the ones under it down
      chart.shapes.forEach(function (t) { if (t !== s) { t.y = typing.at[t.id] + (typing.at[t.id] >= typing.bottom ? grown : 0); } });
      changed();
    }

    // ---------- Checking ----------

    function showProblems() {
      const list = F.check(chart), bad = list.filter(function (f) { return !f.tip; });
      problems.innerHTML = "";
      problems.hidden = !list.length;
      checked.hidden = false;
      checked.classList.toggle("nt-error", bad.length > 0);
      checked.textContent = !list.length ? "No problems found. Now run it to see if it gives the right answers." : bad.length ? plural(bad.length, "problem") + " found. Tap one to see where it is." : "It is ready to run. " + plural(list.length, "tip") + " below.";
      list.forEach(function (f) {
        const li = el("li", f.tip ? "fc-tip" : ""), text = (f.tip ? "Tip: " : "") + f.text;
        if (!f.shape) { li.textContent = text; } else {
          const b = el("button", "fc-find", text);
          b.type = "button";
          b.addEventListener("click", function () { picked = { kind: "shape", id: f.shape }; render(); showBoard(); reveal(find(f.shape), Infinity); });
          li.appendChild(b);
        }
        problems.appendChild(li);
      });
    }

    // ---------- The live picture ----------

    let picture = null;
    function showScene() {
      const place = $("scene"), all = window.FlowchartScenes, name = all && chart.shapes.length ? chart.scene : "";
      if (!place) { return; }
      if (!name || !all.SCENES[name]) { place.hidden = true; place.textContent = ""; picture = null; return; }
      if (!picture || picture.name !== name) { picture = all.make(name); place.textContent = ""; place.appendChild(picture.root); place.hidden = false; }
      picture.set(all.read(chart, runner));
    }

    // ---------- Running ----------

    // Run, Step, an answer or a problem in the list: glide to the board, unless all of it can be seen already
    function showBoard(run) {
      const r = frame.getBoundingClientRect(), under = isFull() ? 0 : parseFloat(window.getComputedStyle(frame).scrollMarginTop) || 0;
      const top = run && running && window.matchMedia("(max-width: 899.98px)").matches;      // a phone or tablet: the board goes to the top, so the picture under it shows too
      if (r.top >= under - 14 && (top ? r.top <= under + 14 : r.bottom <= window.innerHeight)) { return; }
      frame.scrollIntoView({ behavior: STILL ? "auto" : "smooth", block: "start" });
    }

    // Lessons on a phone: while it runs, the board, the picture, the words and the buttons share one screen (css: .fc-running). A tap on the board brings the drawing tools back
    let running = false;
    function layout(on) { running = on; host.classList.toggle("fc-running", on); }
    function beginRun() {
      if (o.words && !running) { layout(true); }
      showBoard(true);
    }

    function stopRun() {
      if (!o.run) { return; }
      const was = runner;
      layout(false);
      runner = null;
      pause();
      if (was) { showRun(); }
    }
    function pause() { window.clearTimeout(timer); timer = 0; if (o.run) { $("auto").textContent = "Run"; } }
    function ready() {          // starts again when the last run has finished
      if (runner && runner.state !== "done" && runner.state !== "error") { return; }
      runner = F.run(copy(chart));
    }
    function moveOn() { ready(); runner.step(); trail(); showRun(true); }
    function trail() { if (o.words && runner.via) { runner.went = Object.assign({}, runner.went); runner.went[runner.via] = true; } }      // lessons: the arrows that were followed stay green
    function auto() {
      moveOn();
      if (runner.state === "ready") { timer = window.setTimeout(auto, o.words ? 2000 : 2600 / Math.pow(1.3, Number($("speed").value))); $("auto").textContent = "Pause"; } else { waitOrEnd(); }
    }
    function waitOrEnd() { window.clearTimeout(timer); timer = runner.state === "input" || runner.state === "ask" ? -1 : 0; $("auto").textContent = timer ? "Pause" : "Run"; }   // -1: carry on by itself after the answer
    function toEnd() {
      pause();
      ready();
      const limit = runner.steps + F.MAX_STEPS;
      while (runner.state === "ready" && runner.steps < limit) { runner.step(); trail(); }
      if (runner.state === "ready") { runner.state = "error"; runner.error = "Stopped after " + F.MAX_STEPS.toLocaleString("en-GB") + " steps. A loop in this flowchart may never end."; }
      runner.toEnd = runner.state === "input" || runner.state === "ask";
      showRun(true);
    }
    function reply(v) {
      runner.answer(v);
      if (runner.toEnd && runner.state !== "error") { toEnd(); return; }
      showRun(true);
      if (timer === -1) { if (runner.state === "ready") { timer = window.setTimeout(auto, 600); } else { waitOrEnd(); } }
    }

    function showRun(follow) {
      const r = runner, asks = !!r && (r.state === "input" || r.state === "ask"), last = r && r.log[r.log.length - 1];
      render();
      $("stop").disabled = !r;
      $("step").disabled = $("end").disabled = asks;
      $("now").textContent = !r ? HOW : r.error || (r.state === "input" ? "The flowchart is waiting for a value." : r.state === "ask" ? "You decide." : last ? last.text : "");
      $("now").classList.toggle("nt-error", !!r && r.state === "error");
      $("now").hidden = asks;
      $("ask").hidden = !asks;
      if (asks) {
        const typedAnswer = r.state === "input";
        $("asktyped").hidden = !typedAnswer; $("askyes").hidden = typedAnswer;
        $("asklabel").textContent = typedAnswer ? "Type a value for " + r.wants : r.wants;
        $("yes").textContent = chart.words[0]; $("no").textContent = chart.words[1];
        if (typedAnswer) { $("answer").value = ""; }
        if (follow && MOUSE) { (typedAnswer ? $("answer") : $("yes")).focus({ preventScroll: true }); }      // on a phone the keyboard would cover the board
      }
      const out = $("output");
      out.textContent = r ? r.output.join("\n") : "";
      out.scrollTop = out.scrollHeight;
      showData();
      showTrace();
      showWhy();
      showScene();
      if (follow && r && r.at !== null && find(r.at)) { const s = find(r.at); reveal(s, Infinity, running ? Math.max(40, (frame.clientHeight - F.size(s).h * zoom) / 2 - 1) : 40); }      // lessons: in the middle, with the step before it and the step after it
    }
    // Lessons with programs: every variable of the flowchart is a box with a name. It is empty until the run puts a value in it
    function showData() {
      const box = $("data"), r = runner, names = [];
      if (!box) { return; }
      chart.shapes.forEach(function (s) { const m = /^\s*(?:INPUT\s+([A-Za-z]\w*)\b(?!\s*\[)|([A-Za-z]\w*)\s*\u2190)/i.exec(s.text), n = m && (m[1] || m[2]); if (n && !names.some(function (x) { return x.toLowerCase() === n.toLowerCase(); })) { names.push(n); } });
      if (r) { Object.keys(r.vars).forEach(function (k) { if (/\[/.test(k)) { names.push(r.vars[k].name); } }); }      // an array: a box for each element that has a value
      box.textContent = "";
      const now = r && r.rows.length && r.rows[r.rows.length - 1].shape === r.at ? r.rows[r.rows.length - 1] : null;
      names.forEach(function (n) {
        const got = r && r.vars[n.toLowerCase()], one = el("span", "fc-datum" + (got ? now && n in now.set ? " fc-datum--new" : "" : " fc-datum--empty"));
        one.appendChild(el("b", "", n)); one.appendChild(el("span", "", got ? typeof got.value === "string" ? '"' + got.value + '"' : F.showValue(got.value) : "empty"));
        box.appendChild(one);
      });
      const screen = el("span", "fc-datum fc-datum--screen" + (now && now.out !== null ? " fc-datum--new" : ""));
      screen.appendChild(el("b", "", "Screen")); screen.appendChild(el("span", "", r ? r.output.slice(-3).join("\n") : ""));
      box.appendChild(screen);
    }
    function showTrace() {      // a new row only when a value changes or something is shown, as in the Python Editor
      const box = $("trace"), r = runner;
      box.innerHTML = "";
      if (!r || !r.rows.length) { box.appendChild(el("p", "nt-note", "The values of your variables will show here.")); return; }
      const names = r.names, table = el("table", "fc-table"), head = el("tr"), shown = r.output.length > 0, from = Math.max(0, r.rows.length - 200);
      names.forEach(function (n) { const th = el("th", "", n); th.scope = "col"; head.appendChild(th); });
      if (shown) { const th = el("th", "", "OUTPUT"); th.scope = "col"; head.appendChild(th); }
      const thead = el("thead"), body = el("tbody");
      thead.appendChild(head);
      r.rows.slice(from).forEach(function (row, i, all) {
        const tr = el("tr", i === all.length - 1 ? "fc-newrow" : "");
        names.forEach(function (n) { tr.appendChild(el("td", "", n in row.set ? F.showValue(row.set[n]) : "")); });
        if (shown) { tr.appendChild(el("td", "", row.out === null ? "" : row.out)); }
        body.appendChild(tr);
      });
      table.appendChild(thead); table.appendChild(body);
      if (from) { box.appendChild(el("p", "nt-note", "Only the last 200 rows are shown.")); }
      box.appendChild(table);
      box.scrollTop = box.scrollHeight;
    }
    function showWhy() {
      const box = $("whybody"), r = runner;
      if (!$("why").open) { return; }
      box.innerHTML = "";
      if (!r || !r.log.length) { box.appendChild(el("p", "nt-note", "Run the flowchart to see each step here.")); return; }
      const list = el("ol", "lg-why-list"), from = Math.max(0, r.log.length - 300);
      list.start = from + 1;
      r.log.slice(from).forEach(function (l, i, all) { list.appendChild(el("li", i === all.length - 1 ? "lg-why-now" : "", l.text)); });
      box.appendChild(list);
    }

    // ---------- Popup when the mouse is over a symbol (never for touch) ----------

    const tip = el("div", "lg-tip fc-hint");
    tip.hidden = true;
    tip.setAttribute("aria-hidden", "true");       // the table under the tool gives the same information
    stage.appendChild(tip);
    function showTip() {
      const s = hover && find(hover), box = s && !pending && !drag && board.querySelector('[data-shape="' + s.id + '"] .fc-shape');
      tip.hidden = !box;
      if (!box) { return; }
      const said = runner && runner.log.filter(function (l) { return l.shape === s.id; }).pop();
      tip.textContent = said ? said.text : ABOUT[s.type];
      const r = box.getBoundingClientRect(), w = tip.offsetWidth, above = r.top - tip.offsetHeight - 14;
      tip.style.left = Math.max(8, Math.min(document.documentElement.clientWidth - w - 8, r.left + r.width / 2 - w / 2)) + "px";
      tip.style.top = (above > 8 ? above : r.bottom + 14) + "px";
    }
    function hideTip() { hover = null; tip.hidden = true; }
    board.addEventListener("pointerover", function (e) {
      if (e.pointerType !== "mouse" || drag) { return; }
      const g = e.target.closest("[data-shape]");
      if (g) { hover = Number(g.getAttribute("data-shape")); showTip(); } else { hideTip(); }
    });
    board.addEventListener("pointerleave", function () { if (!drag) { hideTip(); } });
    frame.addEventListener("scroll", hideTip);
    window.addEventListener("scroll", hideTip, { passive: true });

    // ---------- Mouse and touch ----------

    function point(e) { const p = board.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(board.getScreenCTM().inverse()); }

    board.addEventListener("pointerdown", function (e) {
      if (e.button > 0) { return; }
      const pinG = o.edit && e.target.closest("[data-pin]"), shapeG = e.target.closest("[data-shape]"), lineG = e.target.closest("[data-line]"), p = point(e);
      typing = null;
      if (pinG) {
        const s = find(Number(shapeG.getAttribute("data-shape"))), side = pinG.getAttribute("data-pin");
        drag = { pin: { id: s.id, side: side }, from: F.pin(s, side), sx: p.x, sy: p.y };
      } else if (shapeG && o.edit) {
        const s = find(Number(shapeG.getAttribute("data-shape")));
        drag = { shape: s, sx: p.x, sy: p.y, ox: s.x, oy: s.y, before: JSON.stringify(chart) };
      } else if (lineG && o.edit) { drag = { line: Number(lineG.getAttribute("data-line")), sx: p.x, sy: p.y }; }
      else {
        if (e.pointerType !== "mouse") { drag = { empty: true, tap: true }; return; }      // a finger on the background scrolls the board or the page by itself
        drag = { empty: true, pan: { x: e.clientX, y: e.clientY, left: frame.scrollLeft, top: frame.scrollTop } };
      }
      board.setPointerCapture(e.pointerId);
      e.preventDefault();
    });

    board.addEventListener("pointermove", function (e) {
      if (!drag) { return; }
      if (drag.pan) { frame.scrollLeft = drag.pan.left - (e.clientX - drag.pan.x); frame.scrollTop = drag.pan.top - (e.clientY - drag.pan.y); return; }
      if (!drag.shape && !drag.pin) { return; }
      const p = point(e), dx = p.x - drag.sx, dy = p.y - drag.sy;
      if (!drag.moved && Math.abs(dx) + Math.abs(dy) < 7) { return; }        // a small wobble is still a tap
      drag.moved = true;
      drag.x = p.x; drag.y = p.y;
      if (drag.shape) { moveTo(drag.shape, drag.ox + dx, drag.oy + dy); if (runner) { stopRun(); } }
      render();
      if (drag.shape) { reveal(drag.shape, 10); }
    });
    function moveTo(s, x, y) {         // on a 10-pixel grid, and in line with other symbols when it is close
      const z = F.size(s), near = chart.shapes.find(function (t) { return t !== s && Math.abs(t.x - x) < 8; });
      s.x = Math.max(near ? 0 : 10 * Math.ceil((52 + z.w / 2) / 10), near ? near.x : 10 * Math.round(x / 10));
      s.y = Math.max(26, 6 + 10 * Math.round((y - 6) / 10));
    }

    board.addEventListener("pointerup", function (e) {
      const d = drag;
      drag = null;
      if (!d) { return; }
      if (running && !d.empty) { stopRun(); }
      if (d.pin && d.moved) {                       // dragged from a joining point: join to the symbol under the pointer
        const under = document.elementFromPoint(e.clientX, e.clientY), g = under && under.closest && under.closest("[data-shape]"), to = under && under.closest && under.closest("[data-pin]");
        pending = null;
        if (g && board.contains(g)) { join(d.pin.id, d.pin.side, Number(g.getAttribute("data-shape")), to && to.getAttribute("data-pin")); } else { say("Drop the arrow on a symbol to join it."); }
      } else if (d.pin) {
        if (o.words && !pending && Math.hypot(d.sx - d.from[0], d.sy - d.from[1]) > 14) { picked = { kind: "shape", id: d.pin.id }; say("Selected. Tap its words."); }      // lessons: a finger in the middle of a selected symbol does not start an arrow
        else if (!pending) { pending = d.pin; picked = { kind: "shape", id: d.pin.id }; say("Now tap the symbol that the arrow goes to."); }
        else if (pending.id === d.pin.id) { pending = null; say("Arrow cancelled."); }
        else { const a = pending; pending = null; join(a.id, a.side, d.pin.id, Math.hypot(d.sx - d.from[0], d.sy - d.from[1]) < 11 ? d.pin.side : null); }    // a finger in the middle of the symbol means the symbol, not its dot
      } else if (d.shape) {
        if (d.moved) { if (JSON.stringify(chart) !== d.before) { remember(d.before); if (o.onChange) { o.onChange(); } } hideProblems(); picked = { kind: "shape", id: d.shape.id }; }
        else if (pending) { const a = pending; pending = null; if (a.id === d.shape.id) { say("Arrow cancelled."); } else { join(a.id, a.side, d.shape.id); } }
        else {
          picked = { kind: "shape", id: d.shape.id };
          say(o.words ? (!bank || d.shape.type === "terminator" ? "Selected." : "Selected. Tap its words.") + (F.isStop(d.shape) ? "" : " To start an arrow, tap one of its dots.") : F.isStop(d.shape) ? "Selected. Change its text in the text box, or drag it to move it." : "Selected. Change its text in the text box, or tap one of its dots to start an arrow.");
        }
      } else if (d.line) { picked = { kind: "line", id: d.line }; pending = null; say("Arrow selected. Delete it, or add a symbol to put it in here."); }
      else if (d.empty && running && timer) { return; }      // a tap beside the symbols while it plays changes nothing
      else if (d.empty && !(d.pan && (Math.abs(e.clientX - d.pan.x) > 4 || Math.abs(e.clientY - d.pan.y) > 4))) { if (pending) { say("Arrow cancelled."); } picked = pending = null; }
      render();
    });
    board.addEventListener("pointercancel", function () { if (drag && drag.moved && drag.shape) { remember(drag.before); } drag = null; render(); });
    board.addEventListener("dblclick", function (e) { if (o.edit && e.target.closest("[data-shape]") && pickedShape()) { toText(); } });

    // Keyboard: Enter selects a symbol and goes to its text, the arrow keys move it, Delete removes it, Ctrl + Z and Ctrl + Y undo and redo.
    stage.addEventListener("keydown", function (e) {
      if (!o.edit) { return; }
      const g = e.target.closest && e.target.closest("[data-shape]"), inText = /^(TEXTAREA|INPUT|SELECT)$/.test(e.target.tagName);
      if (e.target === textBox && (e.key === "Escape" || (e.key === "Enter" && (e.ctrlKey || e.metaKey)))) { e.preventDefault(); e.stopPropagation(); const part = picked && board.querySelector('[data-shape="' + picked.id + '"]'); typing = null; if (part) { part.focus(); } return; }
      if (inText) { return; }
      const key = e.key.toLowerCase();
      if ((e.ctrlKey || e.metaKey) && (key === "z" || key === "y")) { e.preventDefault(); if (key === "y" || e.shiftKey) { redo(); } else { undo(); } return; }
      if ((e.key === "Delete" || e.key === "Backspace") && picked && (g || e.target === frame)) { e.preventDefault(); removePicked(); frame.focus({ preventScroll: true }); return; }
      if (!g) { return; }
      const s = find(Number(g.getAttribute("data-shape"))), by = { ArrowLeft: [-10, 0], ArrowRight: [10, 0], ArrowUp: [0, -10], ArrowDown: [0, 10] }[e.key];
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); typing = null; picked = { kind: "shape", id: s.id }; render(); toText(); }
      if (by) { e.preventDefault(); change(function () { const z = F.size(s); picked = { kind: "shape", id: s.id }; s.x = Math.max(10 * Math.ceil((52 + z.w / 2) / 10), s.x + by[0]); s.y = Math.max(26, s.y + by[1]); }); reveal(s, Infinity); }
    });

    // ---------- Buttons ----------

    function undo() { step(past, future, "Undone."); }
    function redo() { step(future, past, "Done again."); }
    host.querySelectorAll("[data-add]").forEach(function (b) { b.addEventListener("click", function () { typing = null; add(b.getAttribute("data-add")); }); });
    on("undo", "click", undo); on("redo", "click", redo); on("delete", "click", removePicked); on("check", "click", showProblems);
    on("clear", "click", function () { change(function () { chart.shapes = []; chart.lines = []; picked = pending = null; }); fit(); render(); say("The board is empty. Add a START symbol to begin, or press Undo to go back."); });
    on("swap", "click", function () {
      const l = findLine(picked.id);
      change(function () { outs(l.from).forEach(function (x) { x.label = x.label === "yes" ? "no" : "yes"; }); });
      say(chart.words[0] + " and " + chart.words[1] + " have changed places.");
    });
    on("words", "change", function (e) { change(function () { chart.words = e.target.value === "True" ? ["True", "False"] : ["Yes", "No"]; }); });
    on("text", "input", typed);
    on("text", "blur", function () { typing = null; });
    on("arrow", "click", function () { textBox.setRangeText(" \u2190 ", textBox.selectionStart, textBox.selectionEnd, "end"); textBox.value = textBox.value.replace(/ {2,}\u2190/g, " \u2190").replace(/\u2190 {2,}/g, "\u2190 "); typed(); textBox.focus(); });
    on("join", "change", function () { const s = pickedShape(); if (s && joinBox.value) { join(s.id, null, Number(joinBox.value)); } });
    host.querySelectorAll("[data-zoom]").forEach(function (b) {
      b.addEventListener("click", function () {
        const what = b.getAttribute("data-zoom");
        if (what === "fit") { fit(true); render(); frame.scrollLeft = 0; frame.scrollTop = 0; return; }
        const next = ZOOMS.filter(function (z) { return what === "in" ? z > zoom + 0.01 : z < zoom - 0.01; });
        if (next.length) { setZoom(what === "in" ? next[0] : next[next.length - 1]); }
      });
    });
    host.querySelectorAll("[data-height]").forEach(function (b) {
      b.addEventListener("click", function () { chosenHeight = Math.min(1600, Math.max(240, (chosenHeight || fitHeight) + Number(b.getAttribute("data-height")))); render(); });
    });
    on("full", "click", function () { setFull(!isFull()); });
    document.addEventListener("fullscreenchange", function () { if (!isFull()) { return; } if (!document.fullscreenElement) { setFull(false); } else { fit(); render(); } });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") { return; }
      hideTip();
      if (pending) { pending = null; say("Arrow cancelled."); render(); } else if (isFull() && !document.fullscreenElement) { setFull(false); }
    });
    frame.addEventListener("wheel", function (e) {      // Ctrl and the mouse wheel, or a pinch on a touchpad
      if (!e.ctrlKey) { return; }
      e.preventDefault();
      const box = frame.getBoundingClientRect();
      setZoom(zoom * Math.exp(-Math.max(-50, Math.min(50, e.deltaY)) / 200), e.clientX - box.left, e.clientY - box.top);
    }, { passive: false });

    if (o.run) {
      on("step", "click", function () { pause(); beginRun(); moveOn(); });
      on("auto", "click", function () { if (timer) { pause(); return; } beginRun(); if (runner && (runner.state === "input" || runner.state === "ask")) { timer = -1; $("auto").textContent = "Pause"; } else { auto(); } });
      on("end", "click", function () { beginRun(); toEnd(); });
      on("stop", "click", stopRun);
      on("ask", "submit", function (e) { e.preventDefault(); const v = $("answer").value; if (runner && runner.state === "input") { if (v.trim() === "" && !(o.words && chart.shapes.some(function (x) { return /""/.test(x.text); }))) { $("asklabel").textContent = "Type a value for " + runner.wants + " first"; } else { const phone = !MOUSE; if (phone) { $("answer").blur(); } reply(v); window.setTimeout(function () { showBoard(true); }, phone ? 350 : 0); } } });      // a lesson with a presence check (Name <> "") may get an empty answer. On a phone, wait for the keyboard to close
      on("yes", "click", function () { reply("yes"); });
      on("no", "click", function () { reply("no"); });
      on("why", "toggle", showWhy);
    }

    // ---------- Examples and pseudocode ----------

    function withScene(c, name) { if (name) { c.scene = name; } return c; }
    o.examples.forEach(function (x, i) { $("example").add(new Option(x.title, i)); });
    on("example", "change", function (e) {
      const x = o.examples[e.target.value];
      if (!x) { return; }
      if ($("code")) { $("code").value = x.code; $("codemessage").textContent = ""; }
      load(withScene(F.fromPseudocode(x.code), x.scene), "Flowchart drawn. Press Step or Run to try it.");
      e.target.value = "";
    });
    on("draw", "click", function () {
      const note = $("codemessage");
      try {
        load(F.fromPseudocode($("code").value), "Flowchart drawn from your pseudocode.");
        note.textContent = "";
        const top = stage.getBoundingClientRect();
        if (top.top < 0 || top.top > window.innerHeight * 0.5) { message.scrollIntoView({ behavior: STILL ? "auto" : "smooth", block: "center" }); }
      } catch (err) { if (!(err instanceof F.Problem)) { throw err; } note.textContent = err.text; }
    });

    // ---------- Files ----------

    function fileName() { return ($("name").value.trim().replace(/[^\p{L}\p{N} _-]+/gu, "").replace(/\s+/g, "-").slice(0, 60) || "my-flowchart").toLowerCase(); }
    function download(blob, name) {
      const a = el("a");
      a.href = URL.createObjectURL(blob); a.download = name;
      document.body.appendChild(a); a.click(); a.remove();
      window.setTimeout(function () { URL.revokeObjectURL(a.href); }, 30000);
    }
    function unsaved() { return !!o.files && chart.shapes.length > 0 && past.length > 0 && JSON.stringify(chart) !== savedAt; }
    on("save", "click", function () {
      download(new Blob([JSON.stringify({ app: "computelounge-flowchart", version: 1, name: $("name").value.trim(), chart: chart })], { type: "application/json" }), fileName() + ".json");
      savedAt = JSON.stringify(chart);
      say("Saved as " + fileName() + ".json. Use Open to carry on later.");
      message.scrollIntoView({ behavior: STILL ? "auto" : "smooth", block: "nearest" });
    });
    on("open", "click", function () { $("file").click(); });
    on("file", "change", function (e) {
      const file = e.target.files[0];
      e.target.value = "";
      if (!file) { return; }
      (file.size > 1e6 ? Promise.reject(new Error("big")) : file.text()).then(function (text) {
        const data = JSON.parse(text);
        if (data.app !== "computelounge-flowchart") { throw new Error("file"); }
        load(F.clean(data.chart), "Opened " + file.name + ".");
        if (data.name) { $("name").value = String(data.name).slice(0, 60); }
        savedAt = JSON.stringify(chart);
      }).catch(function () { say("That file could not be opened. Choose a .json file that was saved from this tool.", true); })
        .then(function () { message.scrollIntoView({ behavior: STILL ? "auto" : "smooth", block: "nearest" }); });
    });
    on("picture", "click", function () {
      if (!chart.shapes.length) { say("The board is empty, so there is no picture to download.", true); return; }
      const code = F.toSvg(chart, {}), img = new Image();
      img.onload = function () {
        const scale = Math.min(2, 8000 / Math.max(img.width, img.height)), c = el("canvas");      // twice the size, so it is sharp when printed
        c.width = img.width * scale; c.height = img.height * scale;
        c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
        c.toBlob(function (blob) { if (blob) { download(blob, fileName() + ".png"); say("Picture downloaded as " + fileName() + ".png."); } else { say("The picture could not be made in this browser.", true); } }, "image/png");
      };
      img.onerror = function () { say("The picture could not be made in this browser.", true); };
      img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(code);
    });
    window.addEventListener("beforeunload", function (e) { if (unsaved()) { e.preventDefault(); e.returnValue = ""; } });

    // ---------- Start ----------

    function widthChanged() {
      if (frame.offsetWidth === lastWidth) { return; }
      lastWidth = frame.offsetWidth;
      if (autoFit) { fit(); }
      render();
    }
    if (window.ResizeObserver) { new ResizeObserver(widthChanged).observe(frame); } else { window.addEventListener("resize", widthChanged); }
    if (o.code && $("code")) { $("code").value = o.code; }
    load(o.chart ? F.clean(copy(o.chart)) : o.code ? withScene(F.fromPseudocode(o.code), o.scene) : chart, "");
    if (o.run) { showRun(); }

    return { get: function () { return copy(chart); }, set: function (c) { load(F.clean(copy(c)), ""); }, check: function () { return F.check(chart); }, test: function (cases) { return F.test(chart, cases); }, say: say,
      pick: function (id2) { if (find(id2)) { picked = { kind: "shape", id: id2 }; pending = null; render(); reveal(find(id2), Infinity); } } };
  }

  window.FlowchartBoard = { create: create };
})();
