/* 3D CAD Designer, part 3: the page (tools/3d-designer.html). Keeps the design, the selection and the undo list, and fills in the
   settings panel. The shapes come from js/cad-shapes.js and the 3D view from js/cad-view.js. three.js, Manifold and the letter
   outlines are loaded from js/vendor only on this page. Save downloads the design as a JSON file; Open reads it back. */
(function () {
  "use strict";

  const root = document.querySelector("[data-cad]");
  if (!root) { return; }
  const VENDOR = new URL("vendor/", document.currentScript.src);
  const COLORS = [["Red", "#e03131"], ["Orange", "#f08c00"], ["Yellow", "#f5c211"], ["Green", "#2f9e44"], ["Teal", "#0c8599"], ["Blue", "#1c7ed6"],
    ["Navy", "#1e3a8a"], ["Purple", "#7048e8"], ["Pink", "#d6336c"], ["Brown", "#8d5524"], ["White", "#f1f3f5"], ["Black", "#2b2f36"]];
  const PLATES = [100, 200, 300, 400];
  const find = function (s) { return root.querySelector(s); };
  const stage = find("[data-stage]"), frame = find("[data-frame]"), panel = find("[data-panel]"), status = find("[data-status]"), loading = find("[data-loading]");
  const fileBox = find("[data-file]"), snapBox = find("[data-snap]");
  const host = window.CadHost || null;    // 3D Design course (js/cad-course.js): hears about every change, and saves the design itself
  let core = null, view = null, shapes = [], chosen = new Set(), title = "my-design", plate = 200;
  let past = [], future = [], before = null, savedAt = "[]", clip = null, repeat = null, keepRatio = false, several = false;   // several: every press adds a shape to the selection or takes it out
  root.hidden = false;

  function say(text, bad) { status.textContent = text; status.classList.toggle("c3-bad", !!bad); }
  function picked() { return shapes.filter(function (o) { return chosen.has(o.id); }); }
  function button(name) { return find('[data-do="' + name + '"]'); }
  function make(tag, props, kids) {
    const el = Object.assign(document.createElement(tag), props || {});
    (kids || []).forEach(function (k) { el.append(k); });
    return el;
  }
  function copyOf(v) { return JSON.parse(JSON.stringify(v)); }

  // ---------- Changes and undo ----------
  function begin() { if (before === null) { before = JSON.stringify(shapes); } }
  function end() {
    const old = before;
    before = null;
    if (old !== null && old !== JSON.stringify(shapes)) {
      past.push(old);
      if (past.length > 80) { past.shift(); }
      future = [];
    }
    refresh();
  }
  function change(work) {
    begin();
    try { work(); } catch (e) { shapes = JSON.parse(before); say("That did not work, so nothing was changed.", true); window.console.error(e); }
    end();
  }
  function step(from, to) {
    if (!from.length) { return; }
    to.push(JSON.stringify(shapes));
    shapes = JSON.parse(from.pop());
    repeat = null;
    refresh();
  }
  function refresh() {
    const ids = new Set(shapes.map(function (o) { return o.id; }));
    chosen.forEach(function (id) { if (!ids.has(id)) { chosen.delete(id); } });
    view.sync();
    const list = picked(), n = list.length;
    button("undo").disabled = !past.length; button("redo").disabled = !future.length;
    // Only the buttons that work on this selection are shown.
    ["hole", "copy", "drop", "delete"].forEach(function (k) { button(k).hidden = !n; });
    button("group").hidden = n < 2;
    button("ungroup").hidden = !list.some(function (o) { return o.type === "group"; });
    find("[data-hint]").hidden = n > 0;
    find("[data-hint]").textContent = shapes.length ? "Press a shape in the view to change it." : "Add a shape to begin.";
    find("[data-count]").textContent = n + " selected";
    const holes = n > 0 && list.every(function (o) { return o.hole; });
    button("hole").querySelector("span").textContent = holes ? "Make solid" : "Make hole";
    button("hole").setAttribute("aria-pressed", String(holes));
    fillPanel(list);
    if (host) { host.changed(); }
  }

  function setSeveral(on) {               // Select several: on until Done, Group or a new shape
    if (several === on) { return; }
    several = on;
    ["all", "none"].forEach(function (k) { button(k).hidden = !on; });
    find("[data-count]").hidden = !on;
    button("several").querySelector("span").textContent = on ? "Done" : "Select several";
    button("several").classList.toggle("c3-btn--main", on);
    find("[data-pick]").classList.toggle("c3-pick--on", on);
    view.draw();
  }

  // ---------- What the 3D view asks for ----------
  const app = {
    shapes: function () { return shapes; }, selection: function () { return chosen; }, step: function () { return Number(snapBox.value); }, say: say, begin: begin, end: end,
    live: function () { view.sync(); fillPanel(picked(), true); },
    pick: function (id, add) {
      if (add || several) { if (id) { if (chosen.has(id)) { chosen.delete(id); } else { chosen.add(id); } } }
      else { chosen = new Set(id ? [id] : []); }
      refresh();
      const list = picked();
      say(list.length > 1 ? list.length + " shapes selected. Press Group to join them." : list.length ? list[0].name + " selected." : "");
    },
    several: function () { return several; },
    held: function (id) { setSeveral(true); chosen.add(id); refresh(); say("Select several is on. Tap more shapes, or drag a box round them."); },   // a finger held on a shape
    drawn: function () { drawButtons(); },
    pickMany: function (ids, add) { if (!add && !several) { chosen = new Set(); } ids.forEach(function (id) { chosen.add(id); }); refresh(); say(ids.length ? chosen.size + " shapes selected." : "No shapes in that box."); }
  };

  // ---------- Actions ----------
  function room(count) {
    if (core.countAll(shapes) + count <= core.MAX_SHAPES) { return true; }
    say("This design is full. It can hold " + core.MAX_SHAPES + " shapes.", true);
    return false;
  }
  function freePlace(o) {                 // the middle of the plate, or the nearest place that is not taken
    const boxes = shapes.map(view.box), w = o.size[0] / 2, d = o.size[1] / 2, gap = Math.max(5, Math.ceil(Math.max(w, d) * 2 / 5) * 5 + 5);
    const places = [];                    // beside first, then in front, then behind, so a new shape is not hidden by a taller one
    for (let y = -4; y <= 4; y++) { for (let x = -4; x <= 4; x++) { places.push([x * gap, y * gap, Math.max(Math.abs(x), Math.abs(y)) * 100 + Math.abs(y) * 10 + (y > 0 ? 5 : 0) + (x < 0 ? 1 : 0)]); } }
    places.sort(function (a, b) { return a[2] - b[2]; });
    const free = places.find(function (p) { return !boxes.some(function (b) { return p[0] - w < b.max[0] && p[0] + w > b.min[0] && p[1] - d < b.max[1] && p[1] + d > b.min[1]; }); });
    if (free) { return [free[0], free[1]]; }
    return [0, 0];
  }
  function add(type, at) {
    if (!room(1)) { return null; }
    const o = core.create(type), first = o.name, names = shapes.filter(function (s) { return s.name.indexOf(first) === 0; }).length;
    if (names) { o.name += " " + (names + 1); }
    const place = at || freePlace(o);
    o.pos[0] = place[0]; o.pos[1] = place[1];
    shapes.push(o);
    chosen = new Set([o.id]);
    setSeveral(false);
    return o;
  }
  function copies(list, by) {
    const out = copyOf(list);
    out.forEach(function (o) { o.id = core.newId(); o.pos = o.pos.map(function (v, i) { return v + by[i]; }); shapes.push(o); });
    chosen = new Set(out.map(function (o) { return o.id; }));
    return out;
  }
  function lift(o, by) { o.pos[2] = core.tidy(o.pos[2] + by); }

  // ---------- Free draw ----------
  const drawBar = find("[data-drawbar]"), editBar = find("[data-editbar]"), kindBox = find("[data-drawkind]"), wideBox = find("[data-drawwidth]");
  function startDraw() {
    if (view.pen()) { return; }
    setSeveral(false);
    find("[data-pick]").hidden = true;
    chosen = new Set();
    refresh();
    view.startPen(kindBox.value === "fill", Number(wideBox.value) || 3);
    view.look("top"); find("[data-view]").value = "top";
    drawBar.hidden = false; editBar.hidden = true;
    drawButtons();
    frame.focus({ preventScroll: true });
    say("Draw on the base plate with the left mouse button or your finger. Press Done to turn it into a 3D shape.");
  }
  function drawButtons() {
    const pen = view.pen();
    if (!pen) { return; }
    button("undraw").disabled = button("drawdone").disabled = !pen.strokes.length;
    wideBox.parentElement.hidden = pen.fill;
    if (pen.strokes.length >= core.MAX_STROKES || pen.strokes.reduce(function (n, s) { return n + s.length; }, 0) > core.MAX_POINTS * 0.8) { say("This drawing is nearly full. Press Done, then start another one."); }
  }
  function endDraw(keep) {                // leaves drawing mode; keep = make the 3D shape
    const pen = view.pen();
    if (!pen) { return; }
    let o = null;
    if (keep && pen.strokes.length && room(1)) {
      o = core.sketch(pen.strokes.slice(0, core.MAX_STROKES), pen.fill, pen.width);
      if (!o) { say("That drawing is too small. Draw a bigger shape.", true); return; }
    }
    view.stopPen();
    drawBar.hidden = true; editBar.hidden = find("[data-pick]").hidden = false;
    view.look("home"); find("[data-view]").value = "home";
    if (!o) { say(""); return; }
    const names = shapes.filter(function (s) { return s.name.indexOf(o.name) === 0; }).length;
    if (names) { o.name += " " + (names + 1); }
    change(function () { shapes.push(o); chosen = new Set([o.id]); });
    view.reveal(o);
    say("Your drawing is now a 3D shape. Change its height, colour or size like any other shape.");
  }
  function undraw() { view.pen().strokes.pop(); view.draw(); drawButtons(); }
  kindBox.addEventListener("change", function () {
    const pen = view.pen();
    pen.fill = kindBox.value === "fill";
    if (pen.fill) { pen.strokes = pen.strokes.filter(function (s) { return s.length > 2; }); }
    view.draw(); drawButtons();
  });
  wideBox.addEventListener("input", function () { const v = parseFloat(wideBox.value); if (v > 0) { view.pen().width = core.clamp(v, 0.4, 50); view.draw(); } });

  const actions = {
    undraw: undraw, drawdone: function () { endDraw(true); }, drawcancel: function () { endDraw(false); },
    new: function () {
      confirmLoss("Start a new design?").then(function (yes) { if (yes) { load([], "my-design", 200); say("New design. Press a shape to begin."); } });
    },
    open: function () { fileBox.click(); },
    save: function () {
      const data = { app: "computelounge-3d-designer", version: 1, name: title, plate: plate, shapes: shapes, meshes: core.saveMeshes(shapes) };
      download(new Blob([JSON.stringify(data)], { type: "application/json" }), fileName() + ".json");
      savedAt = JSON.stringify(shapes);
      say("Saved as " + fileName() + ".json. Use Open to carry on later.");
    },
    stl: function () {
      if (!shapes.some(function (o) { return !o.hole; })) { say("Add a solid shape first. There is nothing to export yet.", true); return; }
      const out = core.stl(shapes);
      if (!out || !out.triangles) { say("There is nothing to export. The holes cut everything away.", true); return; }
      download(new Blob([out.buffer], { type: "model/stl" }), fileName() + ".stl");
      const size = out.box.max.map(function (v, i) { return round(v - out.box.min[i], 1); }), low = out.box.min[2], loose = shapes.filter(function (o) { return o.hole; }).length;
      let text = "Exported " + fileName() + ".stl: " + size.join(" × ") + " mm, " + (out.pieces === 1 ? "1 piece" : out.pieces + " separate pieces") + ".";
      if (loose) { text += " " + (loose === 1 ? "1 hole is" : loose + " holes are") + " not in a group, so nothing was cut. Group each hole with a solid shape."; }
      if (Math.abs(low) > 0.01) { text += low > 0 ? " The design is above the base. Select it all and press Drop before you print." : " Part of the design is below the base."; }
      say(text, loose > 0);
      if (host) { host.exported(); }
    },
    undo: function () { step(past, future); }, redo: function () { step(future, past); },
    full: function () { setFull(!stage.classList.contains("c3--full")); },
    hole: function () { const on = !picked().every(function (o) { return o.hole; }); change(function () { picked().forEach(function (o) { o.hole = on; }); }); if (on) { say("This is now a hole. Put it into a solid shape, select both and press Group."); } },
    group: function () {
      const list = picked();
      if (list.length < 2 || !room(1)) { return; }
      const g = core.group(list);
      if (!g) { say("The hole is bigger than the shape, so nothing would be left. Make the hole smaller first.", true); return; }
      change(function () { swap(list, [g]); });
      setSeveral(false);
      refresh();
      say(list.some(function (o) { return o.hole; }) && !g.hole ? "Grouped. The holes have been cut out." : "Grouped into one shape.");
    },
    ungroup: function () {
      const list = picked(), items = [];
      change(function () { list.forEach(function (o) { items.push.apply(items, o.type === "group" ? core.ungroup(o) : [o]); }); swap(list, items); });
      say("Ungrouped into " + items.length + " shapes.");
    },
    copy: function () {
      const list = picked();
      if (!list.length || !room(core.countAll(list))) { return; }
      let by = [0, 0, 0];                 // the same move again when the last duplicate was moved
      if (repeat && list.length === repeat.to.length && list.every(function (o, i) { return o.id === repeat.to[i]; })) { by = list[0].pos.map(function (v, i) { return v - repeat.from[i]; }); }
      if (!by.some(function (v) { return Math.abs(v) > 0.001; })) { by = [10, 10, 0]; }
      change(function () { copies(list, by); });
      repeat = { to: picked().map(function (o) { return o.id; }), from: list[0].pos.slice() };
      say("Duplicated. Move the copy, then press Duplicate again to repeat the same move.");
    },
    drop: function () { change(function () { picked().forEach(function (o) { lift(o, -view.box(o).min[2]); }); }); },
    delete: function () { const n = chosen.size; change(function () { shapes = shapes.filter(function (o) { return !chosen.has(o.id); }); }); if (n) { say(n === 1 ? "Shape deleted. Press Undo to bring it back." : n + " shapes deleted. Press Undo to bring them back."); } },
    several: function () { setSeveral(!several); say(several ? "Press each shape you want, or drag a box round them. Then press Done." : chosen.size > 1 ? chosen.size + " shapes selected. Drag one to move them all." : ""); },
    all: function () { chosen = new Set(shapes.map(function (o) { return o.id; })); refresh(); say(chosen.size + " shapes selected."); },
    none: function () { chosen = new Set(); refresh(); say(""); },
    in: function () { view.zoom(0.8); }, out: function () { view.zoom(1.25); }, fit: function () { view.fit(); }
  };
  function swap(list, items) {      // swap the selected shapes for new ones
    shapes = shapes.filter(function (o) { return list.indexOf(o) < 0; }).concat(items);
    chosen = new Set(items.map(function (o) { return o.id; }));
  }
  function lineUp(axis, where) {          // where: 0 = low side, 0.5 = middle, 1 = high side
    const list = picked(), all = view.boxOfAll(list), goal = list.length > 1 ? all.min[axis] + (all.max[axis] - all.min[axis]) * where : 0;
    change(function () {
      list.forEach(function (o) { const b = view.box(o); o.pos[axis] = core.tidy(o.pos[axis] + goal - (b.min[axis] + (b.max[axis] - b.min[axis]) * where)); });
    });
  }

  // ---------- Files ----------
  function round(v, places) { const k = Math.pow(10, places); return Math.round(v * k) / k; }
  function fileName() { return title.trim().replace(/[^\p{L}\p{N} _-]+/gu, "").replace(/\s+/g, "-").slice(0, 60) || "my-design"; }
  function download(blob, name) {
    const a = make("a", { href: URL.createObjectURL(blob), download: name });
    document.body.append(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 30000);
  }
  function unsaved() { return shapes.length > 0 && JSON.stringify(shapes) !== savedAt; }
  function confirmLoss(question) {
    if (!unsaved()) { return Promise.resolve(true); }
    return window.siteConfirm({ title: question, message: "Your design has changes that are not saved. They will be lost.", confirmText: "Yes, continue", cancelText: "Keep my design" });
  }
  function load(list, name, size) {
    shapes = list; title = name; plate = PLATES.indexOf(size) < 0 ? 200 : size;
    setSeveral(false);
    chosen = new Set(); past = []; future = []; before = null; repeat = null; savedAt = JSON.stringify(shapes);
    view.setPlate(plate);
    refresh();
    view.look("home"); find("[data-view]").value = "home"; view.fit();
  }
  fileBox.addEventListener("change", function () {
    const file = fileBox.files[0];
    fileBox.value = "";
    if (!file) { return; }
    if (/\.stl$/i.test(file.name)) { addStl(file); return; }
    if (file.size > 60e6) { say("That file is too big to be a design from this tool.", true); return; }
    let list, data;
    file.text().then(function (text) {
      data = JSON.parse(text);
      if (data.app !== "computelounge-3d-designer") { throw new Error("file"); }
      list = core.clean(data.shapes, core.loadMeshes(data.meshes));
      return confirmLoss("Open " + file.name + "?");
    }).then(function (yes) {
      if (!yes) { return; }
      return loadFonts(list).then(function () {
        load(list, String(data.name || "my-design").slice(0, 60), data.plate);
        say("Opened " + file.name + ".");
      });
    }).catch(function (e) { window.console.error(e); say("That file could not be opened. Choose a .json file that was saved from this tool, or an STL file.", true); });
  });
  const STL_PROBLEMS = {
    file: "That file is not a working STL file.", big: "That STL file has too many triangles for this tool. The most it can open is 200,000.",
    size: "That STL model is too big or too small. It must be between 0.1 mm and 2,000 mm.", gaps: "That STL model has gaps or crossed surfaces that could not be mended, so it cannot be opened here."
  };
  function addStl(file) {                 // an STL model is added to the design, so it can be joined to other shapes or cut
    if (file.size > 60e6) { say(STL_PROBLEMS.big, true); return; }
    if (!room(1)) { return; }
    say("Opening " + file.name + "…");
    file.arrayBuffer().then(function (buffer) { return new Promise(function (done) { setTimeout(function () { done(buffer); }, 30); }); }).then(function (buffer) {
      const got = core.openStl(buffer, file.name.replace(/\.stl$/i, "").slice(0, 40) || "STL model"), place = freePlace(got.shape);
      got.shape.pos[0] = place[0]; got.shape.pos[1] = place[1];
      change(function () { shapes.push(got.shape); chosen = new Set([got.shape.id]); });
      view.fit();
      say("Added " + file.name + ": " + got.shape.size.map(function (v) { return round(v, 1); }).join(" × ") + " mm." + (got.filled ? " It had gaps in its surface, and these were closed. Check that it looks right." : ""));
    }).catch(function (e) { window.console.warn(e); say(STL_PROBLEMS[e.message] || STL_PROBLEMS.file, true); });
  }
  function receive() {                    // a model sent here by the Image to STL tool (js/cad-handoff.js)
    window.history.replaceState(null, "", window.location.pathname + window.location.search);
    window.CadHandoff.take().then(function (m) { if (m) { addStl(new File([m.buffer], m.name)); } }).catch(function (e) { window.console.warn(e); say("The model could not be passed on. Download the STL file, then use File and Open here.", true); });
  }
  function loadFonts(list) {
    return Promise.all(core.fontsNeeded(list).map(function (name) {
      return fetch(new URL("cad-fonts/" + name + ".json", VENDOR)).then(function (r) { if (!r.ok) { throw new Error("font"); } return r.json(); }).then(function (d) { core.fonts[name] = d; });
    }));
  }
  window.addEventListener("beforeunload", function (e) { if (!host && unsaved()) { e.preventDefault(); e.returnValue = ""; } });

  // ---------- Example designs ----------
  function part(type, size, pos, more, params) {
    const o = core.create(type, params);
    if (type === "text") { const k = size / o.size[1]; o.size = [o.size[0] * k, size, more.high]; } else { o.size = size.slice(); }
    o.pos = pos.slice();
    ["hole", "color", "rot", "name"].forEach(function (k) { if (more && more[k] !== undefined) { o[k] = more[k]; } });
    return o;
  }
  const EXAMPLES = {
    tag: function () {
      return [core.group([part("box", [64, 22, 3], [0, 0, 1.5], { color: "#1c7ed6" }, { round: 1 }), part("cylinder", [5, 5, 10], [-26, 0, 1.5], { hole: true }),
        part("text", 9, [4, 0, 3.75], { high: 2.5, color: "#f1f3f5" }, { text: "ALEX", font: "rounded", bold: true })])];
    },
    pot: function () {
      const list = [part("cylinder", [70, 70, 90], [0, 0, 45], { color: "#0c8599" }, { sides: 8 }), part("cylinder", [62, 62, 90], [0, 0, 49], { hole: true }, { sides: 8 })];
      [-1, 1].forEach(function (s) { list.push(part("star", [26, 25, 20], [0, s * 34, 48], { hole: true, rot: [90, 0, 0] })); });
      return [core.group(list)];
    },
    dice: function () {
      const list = [part("box", [16, 16, 16], [0, 0, 8], { color: "#e03131" }, { round: 2 })], a = 4;
      const spots = { 1: [[0, 0]], 2: [[-a, -a], [a, a]], 3: [[-a, -a], [0, 0], [a, a]], 4: [[-a, -a], [a, a], [-a, a], [a, -a]], 5: [[-a, -a], [a, a], [-a, a], [a, -a], [0, 0]], 6: [[-a, -a], [a, a], [-a, a], [a, -a], [-a, 0], [a, 0]] };
      const faces = [[1, 2, 1], [6, 2, -1], [2, 1, -1], [5, 1, 1], [3, 0, 1], [4, 0, -1]];     // opposite sides add up to 7
      faces.forEach(function (f) {
        spots[f[0]].forEach(function (p) { const at = [p[0], p[1]]; at.splice(f[1], 0, f[2] * 8.4); list.push(part("sphere", [3.2, 3.2, 3.2], [at[0], at[1], at[2] + 8], { hole: true })); });
      });
      return [core.group(list)];
    }
  };
  function openExample(key, name) {
    confirmLoss("Open the " + name.toLowerCase() + " example?").then(function (yes) {
      if (!yes) { return; }
      return loadFonts([{ type: "text", params: { font: "rounded", bold: true } }]).then(function () {
        const list = EXAMPLES[key]();
        list[0].name = name;
        load(list, name, 200);
        say("This is a finished group. Select it and press Ungroup to see how it was made.");
      });
    }).catch(function () { say("The example could not be loaded. Check your connection and try again.", true); });
  }

  // ---------- Settings panel ----------
  let panelFor = "", live = [];           // live: functions that put the current values back in the boxes
  function numberBox(label, get, set, opts) {
    const o = opts || {}, input = make("input", { type: "number", step: o.step || "any", autocomplete: "off" });
    if (o.min !== undefined) { input.min = o.min; }
    if (o.max !== undefined) { input.max = o.max; }
    function show() { if (document.activeElement !== input || !input.dataset.typing) { input.value = round(get(), 2); } }
    input.addEventListener("input", function () { input.dataset.typing = "1"; });
    input.addEventListener("change", function () {
      delete input.dataset.typing;
      const v = parseFloat(input.value);
      if (isFinite(v)) { const c = core.clamp(v, o.min === undefined ? -core.LIMIT : o.min, o.max === undefined ? core.LIMIT : o.max); change(function () { set(c); }); }
      show();
    });
    live.push(show); show();
    return make("label", { className: "c3-field" }, [make("span", { textContent: label }), input]);
  }
  function pick(label, options, value, set) {
    const s = make("select", {}, options.map(function (o) { return make("option", { value: o[0], textContent: o[1] }); }));
    s.value = value;
    s.addEventListener("change", function () { set(s.value); });
    return make("label", { className: "c3-field" }, [make("span", { textContent: label }), s]);
  }
  function check(label, on, set) {
    const c = make("input", { type: "checkbox", checked: on, autocomplete: "off" });
    c.addEventListener("change", function () { set(c.checked); });
    return make("label", { className: "c3-check" }, [c, " " + label]);
  }
  function section(name, kids, cls) { return make("section", { className: "c3-section" }, [make("h3", { textContent: name }), make("div", { className: cls || "c3-row" }, kids)]); }
  const folds = { "Position and turn": stage.clientWidth >= 820 };   // which parts of the panel are open, kept while the page is open
  function fold(name, kids) {
    const d = make("details", { className: "c3-fold", open: !!folds[name] }, [make("summary", { textContent: name }), make("div", { className: "c3-fold-in" }, kids)]);
    d.addEventListener("toggle", function () { folds[name] = d.open; });
    return d;
  }
  function press(label, work, title) { const b = make("button", { type: "button", className: "c3-btn", textContent: label, title: title || "" }); b.addEventListener("click", work); return b; }

  function fillPanel(list, onlyValues) {
    // The panel is built again only when other settings are needed, so the box being typed in is never replaced.
    const key = JSON.stringify([list.map(function (o) { return [o.id, o.type, o.color, o.hole]; }), shapes.map(function (o) { return [o.id, o.name, o.hole]; }), plate, title, stage.classList.contains("c3--full")]);
    if (onlyValues || key === panelFor) { live.forEach(function (f) { f(); }); return; }
    const had = panel.contains(document.activeElement) && document.activeElement.dataset ? document.activeElement.dataset.keep : null;
    panelFor = key; live = [];
    const parts = [];
    if (list.length === 1) { oneShape(list[0].id, parts); }
    if (list.length > 1) { parts.push(make("h3", { className: "c3-title", textContent: list.length + " shapes selected" }), colours(list)); }
    if (list.length > 1) { parts.push(aligner(list)); }
    parts.push(shapeList(), designPart());
    panel.replaceChildren.apply(panel, parts);
    if (had) { const again = Array.from(panel.querySelectorAll("[data-keep]")).find(function (el) { return el.dataset.keep === had; }); if (again) { again.focus({ preventScroll: true }); } }
  }

  function oneShape(id, parts) {
    const me = function () { return shapes.find(function (o) { return o.id === id; }) || start; }, start = shapes.find(function (o) { return o.id === id; }), t = core.TYPES[start.type];
    parts.push(make("h3", { className: "c3-title", textContent: start.name }));
    if (start.type === "text") { parts.push(textPart(me)); }
    function side(i) {
      return function (v) {
        const o = me(), low = view.box(o).min[2], k = v / o.size[i];
        o.size = o.size.map(function (s, j) { return j === i ? v : keepRatio ? core.clamp(s * k, core.MIN, core.LIMIT) : s; });
        view.sync();                      // keep the bottom of the shape at the same height
        lift(o, low - view.box(o).min[2]);
      };
    }
    const names = start.type === "text" ? ["Width", "Depth", "Thickness"] : ["Width", "Depth", "Height"], small = { min: core.MIN };
    parts.push(section("Size (mm)", names.map(function (n, i) { return numberBox(n, function () { return me().size[i]; }, side(i), small); })
      .concat(check("Keep the proportions", keepRatio, function (on) { keepRatio = on; }))));
    parts.push(colours([start]));
    if (start.type === "sketch") {
      parts.push(section("Drawing", [pick("Kind", [["fill", "Filled"], ["line", "Line"]], start.params.fill ? "fill" : "line", function (v) {
        let ok = true;
        change(function () { ok = core.setParams(me(), { fill: v === "fill" }); });
        if (!ok) { say("This line cannot be filled in.", true); }
        panelFor = ""; fillPanel(picked());
      })].concat(start.params.fill ? [] : [numberBox("Line thickness (mm)", function () { return me().params.width; }, function (v) { core.setParams(me(), { width: v }); }, { min: 0.4, max: 50 })])));
    } else if (t && t.fields.length) {
      parts.push(section("Shape", t.fields.map(function (f) {
        return numberBox(f[1] + (f[5] ? " (" + f[5] + ")" : ""), function () { return me().params[f[0]]; }, function (v) { const c = {}; c[f[0]] = f[4] === 1 ? Math.round(v) : v; core.setParams(me(), c); }, { min: f[2], max: f[3], step: f[4] === 1 ? 1 : "any" });
      })));
    }
    parts.push(fold("Position and turn", [section("Position (mm)", [
      numberBox("Left / right", function () { return me().pos[0]; }, function (v) { me().pos[0] = v; }),
      numberBox("Front / back", function () { return me().pos[1]; }, function (v) { me().pos[1] = v; }),
      numberBox("Above base", function () { return view.box(me()).min[2]; }, function (v) { lift(me(), v - view.box(me()).min[2]); })]),
    section("Turn (degrees)", ["X (red)", "Y (green)", "Z (blue)"].map(function (n, i) {
      return numberBox(n, function () { return me().rot[i]; }, function (v) { me().rot[i] = v; }, { min: -360, max: 360 });
    }))]));
    parts.push(fold("Flip and centre", [section("Flip", ["Left / right", "Front / back", "Up / down"].map(function (n, i) {
      return press(n, function () { change(function () { me().flip[i] *= -1; }); });
    }), "c3-buttons"), aligner([start])]));
  }

  function textPart(me) {
    const p = me().params, words = make("textarea", { rows: 2, maxLength: core.MAX_TEXT, value: p.text, spellcheck: false });
    words.dataset.keep = "words";
    live.push(function () { if (document.activeElement !== words) { words.value = me().params.text; } });
    let turn = 0;
    function put(changes) {
      const o = me(), next = Object.assign({}, o.params, changes), mine = ++turn;
      return loadFonts([{ type: "text", params: next }]).then(function () {
        if (mine !== turn && changes.text !== undefined) { return; }
        if (!next.text.trim()) { say("Type some words for the text shape."); return; }
        let ok = true;
        change(function () { ok = core.setParams(me(), changes); });
        const lost = core.missingLetters(next);
        if (!ok) { say("These letters are not in the fonts here: " + lost.join(" "), true); }
        else if (lost.length) { say("Left out, because the fonts here do not have them: " + lost.join(" "), true); }
        else { say(""); }
      }).catch(function () { say("The font could not be loaded. Check your connection and try again.", true); });
    }
    // One undo step for each visit to the box, not one for each letter.
    let typing = false;
    words.addEventListener("input", function () {
      const depth = past.length;
      put({ text: words.value }).then(function () { if (typing && past.length > depth) { past.pop(); } if (past.length) { typing = true; } });
    });
    words.addEventListener("blur", function () { typing = false; });
    const kids = [make("label", { className: "c3-field c3-wide" }, [make("span", { textContent: "Your words" }), words]),
      make("div", { className: "c3-pair c3-wide" }, [pick("Font", Object.keys(core.FONTS).map(function (k) { return [k, core.FONTS[k]]; }), p.font, function (v) { put({ font: v }); }),
      pick("Align", [["left", "Left"], ["center", "Middle"], ["right", "Right"]], p.align, function (v) { put({ align: v }); })])];
    const looks = make("div", { className: "c3-buttons c3-wide", role: "group" });
    looks.setAttribute("aria-label", "Text style");
    [["bold", "Bold"], ["italic", "Italic"], ["underline", "Underline"]].forEach(function (s) {
      const b = press(s[1], function () { const c = {}; c[s[0]] = !me().params[s[0]]; put(c); });
      b.classList.add("c3-" + s[0]);
      const show = function () { b.setAttribute("aria-pressed", String(!!me().params[s[0]])); };
      live.push(show); show();
      looks.append(b);
    });
    kids.push(looks,
      numberBox("Letter height (mm)", function () { const n = core.natural("text", me().params); return n ? me().size[1] / n[1] : 0; }, function (v) {
        const o = me(), k = v / (o.size[1] / core.natural("text", o.params)[1]);
        o.size[0] *= k; o.size[1] *= k;
      }, { min: 0.5, max: 500 }),
      numberBox("Letter gap (%)", function () { return me().params.spacing; }, function (v) { core.setParams(me(), { spacing: v }); }, { min: -20, max: 200 }),
      numberBox("Line gap (%)", function () { return me().params.line; }, function (v) { core.setParams(me(), { line: v }); }, { min: 50, max: 300 }));
    return section("Words", kids);
  }

  function colours(list) {
    const box = make("div", { className: "c3-colours", role: "group" });
    box.setAttribute("aria-label", "Colour");
    if (list.every(function (o) { return o.hole; })) { return section("Colour", [make("p", { className: "c3-note", textContent: "Holes are always grey and see-through." })], "c3-plain"); }
    COLORS.forEach(function (c) {
      const b = make("button", { type: "button", className: "c3-colour", title: c[0] });
      b.style.setProperty("--c", c[1]);
      b.dataset.keep = c[0];
      b.setAttribute("aria-label", c[0]);
      b.setAttribute("aria-pressed", String(list.every(function (o) { return o.color === c[1]; })));
      b.addEventListener("click", function () { change(function () { picked().forEach(function (o) { o.color = c[1]; }); }); });
      box.append(b);
    });
    const kids = [box];
    if (list.some(function (o) { return o.type === "group" && o.color; })) {
      kids.push(press("Use the colours of the parts", function () { change(function () { picked().forEach(function (o) { if (o.type === "group") { o.color = null; } }); }); }));
    }
    return section("Colour", kids, "c3-plain");
  }

  function aligner(list) {
    if (list.length === 1) {
      return section("Line up", [press("Centre on the plate", function () { change(function () { picked().forEach(function (o) { const b = view.box(o); o.pos[0] = core.tidy(o.pos[0] - (b.min[0] + b.max[0]) / 2); o.pos[1] = core.tidy(o.pos[1] - (b.min[1] + b.max[1]) / 2); }); }); })], "c3-buttons");
    }
    const grid = make("div", { className: "c3-align" });
    [["Left", "Middle", "Right"], ["Front", "Middle", "Back"], ["Bottom", "Middle", "Top"]].forEach(function (row, axis) {
      row.forEach(function (n, i) {
        const b = press(n, function () { lineUp(axis, i / 2); });
        if (i === 1) { b.setAttribute("aria-label", "Middle, " + ["left to right", "front to back", "bottom to top"][axis]); b.title = b.getAttribute("aria-label"); }
        grid.append(b);
      });
    });
    return section("Line up", [grid], "c3-plain");
  }

  function designPart() {
    const name = make("input", { type: "text", value: title, maxLength: 60, autocomplete: "off" });
    name.addEventListener("input", function () { title = name.value; });
    const kids = [make("label", { className: "c3-field c3-wide" }, [make("span", { textContent: "File name" }), name]),
      pick("Base plate", PLATES.map(function (s) { return [String(s), s + " × " + s + " mm"]; }), String(plate), function (v) { plate = Number(v); view.setPlate(plate); })];
    kids[1].classList.add("c3-wide");
    return fold("File name and base plate", [make("div", { className: "c3-row" }, kids)]);
  }
  function shapeList() {                  // every shape in the design, to select one that is hard to reach in the view
    const list = make("div", { className: "c3-list c3-wide" });
    shapes.forEach(function (o) {
      const b = make("button", { type: "button", className: "c3-item", textContent: o.name + (o.hole ? " (hole)" : "") });
      b.dataset.keep = o.id;
      b.setAttribute("aria-pressed", String(chosen.has(o.id)));
      b.addEventListener("click", function (e) { app.pick(o.id, e.shiftKey || e.ctrlKey || e.metaKey); });
      list.append(b);
    });
    return section("Shapes in your design", [shapes.length ? list : make("p", { className: "c3-note", textContent: "No shapes yet." })], "c3-plain");
  }

  // ---------- Buttons, keys and full screen ----------
  const menu = find("[data-menu]");
  document.addEventListener("pointerdown", function (e) { if (!menu.contains(e.target)) { menu.open = false; } });
  menu.addEventListener("focusout", function (e) { if (e.relatedTarget && !menu.contains(e.relatedTarget)) { menu.open = false; } });
  menu.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.open) { menu.open = false; menu.firstElementChild.focus(); e.preventDefault(); e.stopPropagation(); } });
  root.addEventListener("click", function (e) {
    const b = e.target.closest("[data-do]"), sample = e.target.closest("[data-example]"), tab = e.target.closest("[data-tab]");
    if (b || sample) { menu.open = false; }
    if (sample && view) { endDraw(true); openExample(sample.dataset.example, sample.textContent); }
    if (tab) {                            // narrow screens show one kind of shape at a time
      root.querySelectorAll("[data-tab]").forEach(function (t) { t.setAttribute("aria-pressed", String(t === tab)); });
      root.querySelectorAll("[data-set]").forEach(function (s) { s.classList.toggle("c3-set--on", s.dataset.set === tab.dataset.tab); });
      find("[data-shapes]").scrollLeft = 0;
    }
    if (b && view) {
      const name = b.dataset.do;
      if (view.pen() && name === "undo") { if (view.pen().strokes.length) { undraw(); } }
      else {
        if (view.pen() && ["in", "out", "fit", "full", "undraw", "drawdone", "drawcancel"].indexOf(name) < 0) { endDraw(true); }   // a drawing is never lost by pressing another button
        actions[name]();
      }
    }
    // After a mouse or touch press the 3D view gets the focus, so the arrow keys and shortcuts work straight away.
    if (e.detail && view && e.target.closest("button.c3-btn, .c3-shape, .c3-item, .c3-colour") && !document.querySelector("dialog[open]")) { frame.focus({ preventScroll: true }); }
  });
  find("[data-view]").addEventListener("change", function (e) { view.look(e.target.value); });
  function setFull(on) {
    stage.classList.toggle("c3--full", on);
    document.documentElement.classList.toggle("c3-no-scroll", on);
    const label = on ? "Exit full screen" : "Full screen";
    button("full").querySelector("span").textContent = button("full").title = label;
    button("full").setAttribute("aria-label", label);
    button("full").setAttribute("aria-pressed", String(on));
    if (on && stage.requestFullscreen) { stage.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
    if (!on && document.fullscreenElement) { document.exitFullscreen(); }
    view.resize();
  }
  document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && stage.classList.contains("c3--full")) { setFull(false); } });

  function nudge(x, y, z) {
    const by = (app.step() || 0.1);
    change(function () { picked().forEach(function (o) { o.pos = [o.pos[0] + x * by, o.pos[1] + y * by, o.pos[2] + z * by].map(function (v) { return core.tidy(core.clamp(v, -core.LIMIT, core.LIMIT)); }); }); });
  }
  stage.addEventListener("keydown", function (e) {
    if (!view || e.target.closest("input, textarea, select") || e.altKey || before !== null) { return; }
    const ctrl = e.ctrlKey || e.metaKey, k = e.key.toLowerCase(), inView = e.target === frame;
    const arrows = { arrowleft: [-1, 0, 0], arrowright: [1, 0, 0], arrowup: ctrl ? [0, 0, 1] : [0, 1, 0], arrowdown: ctrl ? [0, 0, -1] : [0, -1, 0] };
    let done = true;
    if (view.pen()) {
      if (k === "escape" && !document.fullscreenElement) { endDraw(false); } else if (k === "enter" && inView) { endDraw(true); } else if (ctrl && k === "z") { if (view.pen().strokes.length) { undraw(); } } else { return; }
      e.preventDefault();
      return;
    }
    if (arrows[k] && inView && chosen.size) { nudge.apply(null, arrows[k]); }
    else if (ctrl && k === "z") { actions[e.shiftKey ? "redo" : "undo"](); }
    else if (ctrl && k === "y") { actions.redo(); }
    else if (ctrl && k === "c" && inView && chosen.size) { clip = copyOf(picked()); say("Copied. Press Ctrl + V to paste."); }
    else if (ctrl && k === "v" && inView && clip) { if (room(core.countAll(clip))) { change(function () { clip = copyOf(copies(clip, [10, 10, 0])); }); } }
    else if (ctrl && k === "d") { actions.copy(); }
    else if (ctrl && k === "g") { if (e.shiftKey) { if (!button("ungroup").hidden) { actions.ungroup(); } } else { actions.group(); } }
    else if (ctrl && k === "a" && inView) { chosen = new Set(shapes.map(function (o) { return o.id; })); refresh(); }
    else if (ctrl) { done = false; }
    else if ((k === "delete" || k === "backspace") && chosen.size) { actions.delete(); }
    else if (k === "escape" && inView && !document.fullscreenElement) { if (several) { setSeveral(false); } else if (chosen.size) { chosen = new Set(); refresh(); } else if (stage.classList.contains("c3--full")) { setFull(false); } }
    else if (inView && k === "h" && chosen.size) { actions.hole(); }
    else if (inView && k === "d" && chosen.size) { actions.drop(); }
    else if (inView && k === "f") { actions.fit(); }
    else { done = false; }
    if (done) { e.preventDefault(); }
  });

  // ---------- Shape buttons: press to add, or drag into the view with a mouse ----------
  function shapeButtons() {
    // Three groups: solid shapes, flat shapes (with the pictures), and Text beside Free draw.
    const FLAT = ["polygon", "star", "heart"].concat(Object.keys(core.ART));
    const types = Object.keys(core.TYPES).filter(function (t) { return !core.TYPES[t].unlisted && t !== "text"; }).concat(Object.keys(core.ART), "text");
    const pics = view.pictures(types), pencil = find("[data-drawstart]");
    pencil.addEventListener("click", startDraw);
    types.forEach(function (type) {
      const b = make("button", { type: "button", className: "c3-shape" }, [make("img", { src: pics[type], alt: "", width: 56, height: 56, draggable: false }), make("span", { textContent: (core.TYPES[type] || core.ART[type]).label })]);
      let from = null, dragged = false;
      b.addEventListener("pointerdown", function (e) { dragged = false; from = e.pointerType === "mouse" && e.button === 0 ? [e.clientX, e.clientY] : null; if (from) { window.addEventListener("pointermove", carry); window.addEventListener("pointerup", stop); } });
      function stop() { from = null; window.removeEventListener("pointermove", carry); window.removeEventListener("pointerup", stop); }
      function carry(e) {
        if (!from || !view.inside(e)) { return; }
        dragged = true;
        stop();
        endDraw(true);
        begin();
        const g = view.ground(e), s = app.step() || 0.1, o = add(type, [Math.round(g[0] / s) * s, Math.round(g[1] / s) * s]);
        refresh();
        if (o) { frame.focus({ preventScroll: true }); view.carry(e, o); } else { before = null; }
      }
      b.addEventListener("click", function () {
        if (dragged) { dragged = false; return; }
        endDraw(true);
        let o = null;
        change(function () { o = add(type); });
        if (o) { view.reveal(o); say(o.name + " added. Drag it to move it, or type its size in the boxes."); }
      });
      const kind = type === "text" ? "draw" : FLAT.indexOf(type) >= 0 ? "flat" : "solid";
      find('[data-set="' + kind + '"]').insertBefore(b, kind === "draw" ? pencil : null);
    });
    pencil.hidden = false;
  }

  // ---------- Start ----------
  Promise.all([import(new URL("three/three-0.188.0.min.js", VENDOR)), import(new URL("manifold/manifold.js", VENDOR)).then(function (m) { return m.default(); })]).then(function (r) {
    r[1].setup();
    core = window.CadShapes(r[1]);
    return loadFonts([{ type: "text", params: core.TYPES.text.params }]).then(function () {
      view = window.CadView(r[0], core, frame, app);
      loading.remove();
      find("[data-pick]").hidden = find("[data-zoom]").hidden = false;
      shapeButtons();
      load([], title, plate);
      say("Press a shape to begin.");
      if (!host && window.CadHandoff && window.location.hash === window.CadHandoff.HASH) { receive(); }
      if (host) {
        host.ready({ core: core, view: view, say: say, load: load, loadFonts: loadFonts, leave: function () { endDraw(false); if (stage.classList.contains("c3--full")) { setFull(false); } },
          design: function () { return { name: title, plate: plate, shapes: shapes, meshes: core.saveMeshes(shapes) }; } });
      }
    });
  }).catch(function (e) {
    window.console.error(e);
    loading.textContent = /webgl/i.test(String(e)) ? "This browser cannot show 3D pictures (WebGL is off). Try an up-to-date Chrome, Edge, Firefox or Safari." : "The 3D tools could not be loaded. Check your connection and reload the page.";
  });
}());
