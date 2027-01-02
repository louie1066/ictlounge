/* Image to STL, part 2: the page (tools/image-to-stl.html). Step 1 opens a picture, step 2 shows the object that was found and lets the
   visitor correct it, step 3 sets the size and shows the 3D model. The geometry is in js/image-solid.js and the object finder in
   js/cutout-worker.js. The 3D view is the 3D CAD Designer's own (js/cad-shapes.js and js/cad-view.js), so a model looks the same in both.
   Everything happens in this browser: the picture is never sent anywhere. */
(function () {
  "use strict";

  const root = document.querySelector("[data-i3]"), S = window.ImageSolid;
  if (!root || !S) { return; }
  const HERE = document.currentScript.src, VENDOR = new URL("vendor/", HERE), SIDE = 320, WORK = 800, MAX_FILE = 30e6, MOST = 400, PLATE = 200;
  const find = function (s) { return root.querySelector(s); };
  const pickBox = find("[data-file]"), camBox = find("[data-camera]"), drop = find("[data-drop]"), status = find("[data-status]"), status2 = find("[data-status2]"), status3 = find("[data-status3]");
  const step2 = find("[data-step2]"), step3 = find("[data-step3]"), canvas = find("[data-canvas]"), pen = canvas.getContext("2d"), wrap = find("[data-picture]"), ring = find("[data-ring]");
  const kindBox = find("[data-kind]"), sizeBox = find("[data-brush]"), fillBox = find("[data-fill]"), detailBox = find("[data-detail]"), lockBox = find("[data-lock]");
  const wBox = find("[data-w]"), hBox = find("[data-h]"), dBox = find("[data-d]"), checks = find("[data-checks]"), halfBox = find("[data-half]"), hollowBox = find("[data-hollow]"), wallBox = find("[data-wall]"), sideBox = find("[data-side]"), shiftBox = find("[data-shift]"), tiltBox = find("[data-tilt]"), raiseBox = find("[data-raise]"), riseBox = find("[data-rise]"), plateBox = find("[data-plate]"), plateForm = find("[data-plateform]"), plateThick = find("[data-platethick]"), plateEdge = find("[data-plateedge]"), frame = find("[data-frame]"), loading = find("[data-loading]");
  const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let job = 0, name = "model", w = 0, h = 0, rgba = null, map = null, mask = null, past = [], tool = "look", traced = null, outlines = null, result = null, shape = null, made = false;
  let form = "flat", flatDepth = "5", light = null;       // form: "flat", "relief", "round" or "spin"; flatDepth is for the two flat ones
  function isFlat() { return form === "flat" || form === "relief"; }
  root.hidden = false;
  find("[data-cam]").hidden = !window.matchMedia("(pointer: coarse)").matches;

  function tell(el, text, bad) { el.textContent = text; el.classList.toggle("c3-bad", !!bad); }
  function glide(el) { el.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "start" }); }

  // ---------- The object finder (loaded when the first picture is opened) ----------
  let worker = null, ready = null;
  const waiting = new Map();
  function giveUp() { ready = false; waiting.forEach(function (done) { done(null); }); waiting.clear(); }
  function finder() {
    if (worker) { return; }
    try {
      worker = new Worker(new URL("cutout-worker.js" + new URL(HERE).search, HERE));
      worker.onmessage = function (e) {
        if (e.data.ready) { ready = true; return; }
        const done = waiting.get(e.data.id);
        waiting.delete(e.data.id);
        if (e.data.error) { window.console.warn(e.data.error); }
        if (done) { done(e.data.map || null); }
      };
      worker.onerror = function (e) { window.console.warn(e.message); giveUp(); };
    } catch (e) { worker = {}; giveUp(); }
  }
  function findObject(image, id) {            // the soft map of the object, or null when the finder cannot run
    finder();
    if (ready === false) { return Promise.resolve(null); }
    const c = document.createElement("canvas"), x = c.getContext("2d");
    c.width = c.height = SIDE;
    x.fillStyle = "#ffffff"; x.fillRect(0, 0, SIDE, SIDE);
    x.imageSmoothingQuality = "high"; x.drawImage(image, 0, 0, SIDE, SIDE);
    const pixels = x.getImageData(0, 0, SIDE, SIDE).data;
    return new Promise(function (done) { waiting.set(id, done); worker.postMessage({ id: id, pixels: pixels }); });
  }

  // ---------- Step 1: open a picture ----------
  function problem(file) {
    if (/\.(heic|heif)$/i.test(file.name) || /hei[cf]/.test(file.type)) { return "This is a HEIC photo, which browsers cannot open. Save it as a JPG on your phone or computer, then choose the JPG."; }
    if (!/^image\/(jpeg|png|webp)$/.test(file.type) && !(file.type === "" && /\.(jpe?g|png|webp)$/i.test(file.name))) { return "That file type does not work here. Choose a JPG, PNG or WebP picture."; }
    if (!file.size) { return "That file is empty. Choose another picture."; }
    return file.size > MAX_FILE ? "That picture is too big (" + Math.round(file.size / 1e6) + " MB). The most this tool can open is 30 MB." : "";
  }
  function open(file) {
    const bad = problem(file), id = ++job;
    if (bad) { tell(status, bad, true); return; }
    tell(status, "Opening your picture…");
    const image = new Image(), url = URL.createObjectURL(file);
    image.onload = function () {
      URL.revokeObjectURL(url);
      if (id !== job) { return; }
      const long = Math.max(image.naturalWidth, image.naturalHeight), k = Math.min(WORK / long, 4);
      if (Math.min(image.naturalWidth, image.naturalHeight) < 40) { tell(status, "That picture is too small. Use one that is at least 200 pixels wide.", true); return; }
      name = file.name.replace(/\.[^.]*$/, "").replace(/[^\p{L}\p{N} _-]+/gu, "").trim().replace(/\s+/g, "-").slice(0, 40) || "model";
      w = Math.max(1, Math.round(image.naturalWidth * k)); h = Math.max(1, Math.round(image.naturalHeight * k));
      canvas.width = w; canvas.height = h;
      const c = document.createElement("canvas"), x = c.getContext("2d");
      c.width = w; c.height = h; x.imageSmoothingQuality = "high"; x.drawImage(image, 0, 0, w, h);
      rgba = x.getImageData(0, 0, w, h).data;
      map = mask = outlines = null; past = []; made = false; step3.hidden = true; step2.hidden = false; kindBox.value = "auto"; fillBox.checked = false; shiftBox.value = tiltBox.value = 0; find("[data-tiltout]").textContent = "0°"; root.classList.remove("i3-ready");
      clearTimeout(modelTimer); clearTimeout(traceTimer);
      find('[data-do="make"]').disabled = find('[data-do="undo"]').disabled = true;
      useTool("look"); paint();
      wrap.classList.add("i3-scan");
      tell(status, file.name + " is open.");
      tell(status2, ready ? "Looking for the object…" : "Getting the object finder. The first time, this downloads about 9 MB…");
      glide(step2);
      engine();                               // start loading the 3D tools while the visitor checks the object
      const drawn = new Promise(function (done) { setTimeout(done, 60); });
      Promise.all([findObject(image, id), drawn]).then(function (r) { if (id === job) { map = r[0]; detect(null); } });
    };
    image.onerror = function () { URL.revokeObjectURL(url); if (id === job) { tell(status, "That picture could not be opened. The file may be damaged. Try another one.", true); } };
    image.src = url;
  }
  function detect(kind) {
    const d = S.detect(rgba, w, h, map, SIDE, kind);
    wrap.classList.remove("i3-scan");
    mask = d.mask; past = []; fillBox.checked = false; kindBox.value = d.kind;
    detailBox.value = d.kind === "drawing" ? 8 : 5;
    raiseBox.value = d.kind === "drawing" && darker() ? "dark" : "light";
    changed();
    if (!d.found) { tell(status2, "No clear object was found. Take the photo again with one object in the middle, a plain background and even light, and leave space round it. You can also paint over the object with the Keep brush.", true); useTool("keep"); return; }
    let text = "The object is in colour, with a bright edge. The dark part will be left out. Correct it with the brushes if you need to.";
    if (S.edgeShare(mask, w, h) > 0.01) { text += " The object touches the edge of the picture, so part of it may be missing."; }
    if (!map && !d.plain && d.kind === "photo") { text += " The object finder did not load, so please check the edges."; }
    tell(status2, text);
  }
  function darker() {                         // is the object darker than what is round it, like ink on paper?
    const sum = [0, 0], count = [0, 0];
    for (let i = 0; i < w * h; i++) { const a = rgba[i * 4 + 3] / 255, k = mask[i]; count[k]++; sum[k] += (rgba[i * 4] * 0.3 + rgba[i * 4 + 1] * 0.59 + rgba[i * 4 + 2] * 0.11) * a + 255 * (1 - a); }
    return !count[0] || !count[1] || sum[1] / count[1] < sum[0] / count[0];
  }
  function choose(box) { box.addEventListener("change", function () { const f = box.files[0]; box.value = ""; if (f) { open(f); } }); }
  choose(pickBox); choose(camBox);
  find("[data-pick]").addEventListener("click", function () { pickBox.click(); });
  find("[data-cam]").addEventListener("click", function () { camBox.click(); });
  ["dragenter", "dragover"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.add("is-over"); }); });
  ["dragleave", "drop"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.remove("is-over"); }); });
  drop.addEventListener("drop", function (e) { const f = e.dataTransfer.files[0]; if (f) { open(f); } else { tell(status, "That was not a file. Save the picture first, then drop it here.", true); } });

  // ---------- Step 2: the object over the picture, and the brushes ----------
  function final() { return fillBox.checked ? S.fillInside(mask, w, h) : mask; }
  let due = false;
  function paint() { if (!due) { due = true; requestAnimationFrame(function () { due = false; show(); }); } }
  function show() {
    const out = pen.createImageData(w, h), p = out.data, m = mask && final(), rim = Math.max(1, Math.round(Math.max(w, h) / 400));
    for (let i = 0; i < w * h; i++) {
      const a = rgba[i * 4 + 3] / 255, o = i * 4, x = i % w;
      let r = rgba[o] * a + 255 * (1 - a), g = rgba[o + 1] * a + 255 * (1 - a), b = rgba[o + 2] * a + 255 * (1 - a);
      if (m && !m[i]) {
        const grey = (r * 0.3 + g * 0.59 + b * 0.11) * 0.22;
        r = grey + 14; g = grey + 20; b = grey + 34;
        if ((x >= rim && m[i - rim]) || (x < w - rim && m[i + rim]) || m[i - rim * w] || m[i + rim * w]) { r = 45; g = 255; b = 200; }
      }
      p[o] = r; p[o + 1] = g; p[o + 2] = b; p[o + 3] = 255;
    }
    pen.putImageData(out, 0, 0);
  }
  function changed() {                        // after every change of the object
    find('[data-do="undo"]').disabled = !past.length;
    find('[data-do="make"]').disabled = !mask || S.share(mask) < 0.0005;
    paint();
    if (made) { remake(); }
  }
  function keepOld() { past.push(mask.slice()); if (past.length > 25) { past.shift(); } }
  function useTool(t) {
    tool = t;
    root.querySelectorAll("[data-tool]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.tool === t)); });
    canvas.style.touchAction = t === "look" ? "auto" : "none";     // with no brush, a finger on the picture still scrolls the page
    wrap.dataset.mode = t;
    find("[data-sizewrap]").hidden = t !== "keep" && t !== "erase";
    ring.hidden = true;
  }
  root.querySelectorAll("[data-tool]").forEach(function (b) {
    b.addEventListener("click", function () {
      useTool(b.dataset.tool === tool ? "look" : b.dataset.tool);
      tell(status2, { look: "The brush is off.", keep: "Paint over parts that belong to the object.", erase: "Paint over parts that do not belong to the object.", part: "Tap a part to take it away, such as a hole that was missed." }[tool]);
    });
  });
  function place(e) { const b = canvas.getBoundingClientRect(); return [(e.clientX - b.left) * w / b.width, (e.clientY - b.top) * h / b.height]; }
  function radius() { return Number(sizeBox.value) / 2 * Math.max(w, h) / WORK; }
  function stroke(from, to, value) {          // a round brush drawn along a line
    const r = radius(), dx = to[0] - from[0], dy = to[1] - from[1], l = dx * dx + dy * dy;
    for (let y = Math.max(0, Math.floor(Math.min(from[1], to[1]) - r)); y <= Math.min(h - 1, Math.max(from[1], to[1]) + r); y++) {
      for (let x = Math.max(0, Math.floor(Math.min(from[0], to[0]) - r)); x <= Math.min(w - 1, Math.max(from[0], to[0]) + r); x++) {
        const px = x + 0.5 - from[0], py = y + 0.5 - from[1], t = l ? Math.min(1, Math.max(0, (px * dx + py * dy) / l)) : 0;
        if (Math.hypot(px - dx * t, py - dy * t) <= r) { mask[y * w + x] = value; }
      }
    }
    paint();
  }
  function showRing(e) {
    const b = canvas.getBoundingClientRect(), box = wrap.getBoundingClientRect(), d = radius() * 2 * b.width / w;
    ring.hidden = (tool !== "keep" && tool !== "erase") || !mask;
    ring.style.cssText = "width:" + d + "px;height:" + d + "px;left:" + (e.clientX - box.left - d / 2) + "px;top:" + (e.clientY - box.top - d / 2) + "px";
  }
  let line = null;
  canvas.addEventListener("pointerdown", function (e) {
    if (tool === "look" || !mask || e.button !== 0 || line) { return; }
    e.preventDefault();
    const p = place(e);
    keepOld();
    if (fillBox.checked && tool !== "keep") { mask = final().slice(); fillBox.checked = false; }     // a hole that is cut by hand must stay open
    if (tool === "part") {
      const next = S.removePart(mask, rgba, w, h, Math.min(w - 1, Math.max(0, Math.floor(p[0]))), Math.min(h - 1, Math.max(0, Math.floor(p[1]))));
      if (next === mask) { past.pop(); tell(status2, "That part is left out already."); } else { mask = next; tell(status2, "Part removed. Press Undo to bring it back."); }
      changed();
      return;
    }
    line = { id: e.pointerId, at: p };
    canvas.setPointerCapture(e.pointerId);
    stroke(p, p, tool === "keep" ? 1 : 0); showRing(e);
  });
  canvas.addEventListener("pointermove", function (e) {
    showRing(e);
    if (!line || line.id !== e.pointerId) { return; }
    const p = place(e);
    stroke(line.at, p, tool === "keep" ? 1 : 0);
    line.at = p;
  });
  ["pointerup", "pointercancel"].forEach(function (t) { canvas.addEventListener(t, function (e) { if (line && line.id === e.pointerId) { line = null; changed(); if (e.pointerType !== "mouse") { ring.hidden = true; } } }); });
  canvas.addEventListener("pointerleave", function () { if (!line) { ring.hidden = true; } });
  kindBox.addEventListener("change", function () { if (rgba && !wrap.classList.contains("i3-scan")) { detect(kindBox.value); } });
  fillBox.addEventListener("change", function () { if (mask) { changed(); } });

  // ---------- Step 3: the 3D model ----------
  let lib = null, core = null, view = null, loadingTools = null;
  const NONE = new Set(), viewer = {          // what js/cad-view.js needs to know; "still" makes it a viewer only
    still: true, shapes: function () { return shape ? [shape] : []; }, selection: function () { return NONE; }, step: function () { return 0; }, several: function () { return false; },
    say: function (text) { tell(status3, text); }, pick: function () {}, pickMany: function () {}, held: function () {}, drawn: function () {}, begin: function () {}, live: function () {}, end: function () {}
  };
  function engine() {
    if (!loadingTools) {
      loadingTools = Promise.all([import(new URL("three/three-0.188.0.min.js", VENDOR)), import(new URL("manifold/manifold.js", VENDOR)).then(function (m) { return m.default(); })]).then(function (r) {
        r[1].setup(); lib = r[1]; core = window.CadShapes(lib);
        return r[0];
      });
      loadingTools.catch(function () { loadingTools = null; });
    }
    return loadingTools;
  }
  function number(box, low) { const v = Number(box.value); return isFinite(v) && box.value !== "" ? Math.min(MOST, Math.max(low, v)) : null; }
  function neat(v) { return String(Math.round(v * 10) / 10); }
  function options() {
    const wall = form === "spin" && hollowBox.checked ? number(wallBox, 0.4) || 2 : 0;
    const plate = form !== "spin" && plateBox.checked ? { form: plateForm.value, thick: number(plateThick, 0.4) || 2, edge: number(plateEdge, 1) || 3 } : null;
    return { shape: form, light: light, raise: raiseBox.value, detail: number(riseBox, 0.2) || 2, plate: plate, half: halfBox.checked, side: sideBox.value, shift: sideBox.value === "both" ? 0 : Number(shiftBox.value) / 100, wall: wall };
  }
  function fitSize(from) {                    // with the lock on, the other sizes follow the one that was typed (from: "w", "h", "d" or "new")
    const n = S.natural(outlines, options()), flat = isFlat();
    if (!n) { return; }
    let a = number(wBox, 1), b = number(hBox, 1), d = number(dBox, 0.4);
    if (from === "new" || lockBox.checked) {
      if (from === "d" && flat) { return; }
      const v = { w: a, h: b, d: d, new: 1 }[from];
      if (v === null) { return; }
      let k = from === "new" ? 60 / Math.max(n.w, n.h) : v / n[from];
      k = Math.min(k, MOST / Math.max(n.w, n.h, n.d || 0));
      a = n.w * k; b = n.h * k; if (!flat) { d = n.d * k; }
    } else if (form === "spin") { d = a; }
    [[wBox, a, "w", 1], [hBox, b, "h", 1], [dBox, d, "d", 0.4]].forEach(function (x) {       // the box that is being typed in is left alone
      if (x[1] !== null && (from !== x[2] || Math.abs(x[1] - Number(x[0].value)) > 0.05) && !(flat && x[2] === "d")) { x[0].value = neat(Math.max(x[3], x[1])); }
    });
  }
  function row(text, kind) { const li = document.createElement("li"); li.className = "i3-" + kind; li.textContent = text; checks.append(li); }
  function enable(on) { ["download", "cad"].forEach(function (n) { find('[data-do="' + n + '"]').disabled = !on; }); }
  function remodel(fresh) {
    const a = number(wBox, 1), b = number(hBox, 1), d = number(dBox, 0.4);
    if (!core || !view || !outlines) { return; }
    if (a === null || b === null || d === null) { enable(false); tell(status3, "Type a size in every box.", true); return; }
    result = S.build(lib, outlines, Object.assign(options(), { width: a, height: b, depth: d }));
    checks.textContent = "";
    shape = null;
    if (!result) { enable(false); view.sync(); tell(status3, "A model could not be made from this outline. Try other settings, more smoothing, or correct the object in step 2.", true); return; }
    shape = core.openStl(result.buffer, name).shape;       // opened the same way as in the 3D CAD Designer
    view.sync();
    if (fresh) { home(); }
    enable(true);
    const size = result.check.size.map(neat), up = form === "spin", plated = !up && plateBox.checked;
    tell(status3, "Model ready: " + size[0] + " mm wide, " + size[up ? 2 : 1] + " mm high and " + size[up ? 1 : 2] + " mm deep" + (plated ? ", with the base plate." : "."));
    row("Closed on all sides (watertight), with every face pointing outwards.", "good");
    row(plated ? "The base plate is under the whole model and joins all its parts." : result.foot ? "A small flat base was cut, so the model can stand on the plate." : "Flat base, resting on the plate.", "good");
    if (result.holes) { row((result.holes === 1 ? "1 hole kept." : result.holes + " holes kept.") + (plated ? " The base plate closes the bottom of each one." : form === "round" ? " To close them, tick Fill in the holes in step 2." : ""), "good"); }
    if (form === "relief") {
      if (light.plain) { row("The object is nearly the same brightness everywhere, so there is little to raise. For a drawing, press Whole picture in step 2.", "warn"); }
      if (result.detail < options().detail - 0.01) { row("The raised detail was lowered to " + neat(result.detail) + " mm, so there is a solid layer under it. For more, make the depth bigger.", "warn"); }
    }
    if (result.rim) { row("The top was opened at its widest place.", "good"); }
    if (result.dropped) { row("Tiny loose crumbs were removed.", "good"); }
    if (result.thin) { row((result.thin === 1 ? "1 place is" : result.thin + " places are") + " thinner than " + S.WALL + " mm and may not print or may snap. Make the model bigger, or paint the thin parts thicker with the Keep brush.", "warn"); }
    if (result.steep > 0.03) { row("Some parts hang over the plate. Turn on supports in your slicer" + (form === "round" && !halfBox.checked ? ", or choose Flat back." : "."), "warn"); }
    if (result.closed) { row("Part of the inside is sealed, with no opening to the outside.", "warn"); }
    if (result.packed) { row("The wall is too thick to leave a space inside, so the model is solid.", "warn"); }
    if (form === "spin" && hollowBox.checked && Number(wallBox.value) < S.WALL) { row("The wall is thinner than " + S.WALL + " mm and may not print or may snap.", "warn"); }
    if (d < 1) { row("The model is less than 1 mm deep, so it may bend or snap.", "warn"); }
    if (result.pieces > 1) { row("The model is in " + result.pieces + " separate pieces. Erase the ones you do not want, join them with the Keep brush, or " + (up ? "add a base in the 3D CAD Designer." : "tick Add a base plate."), "warn"); }
    if (Math.max.apply(null, result.check.size) > PLATE) { row("The model is bigger than " + PLATE + " mm, so it may not fit on a small printer.", "warn"); }
  }
  let modelTimer = 0, traceTimer = 0;       // a short wait, so the model is not built for every key press or slider step
  function soonModel() { clearTimeout(modelTimer); modelTimer = setTimeout(function () { remodel(false); if (shape) { view.reveal(shape); } }, form === "round" || form === "relief" ? 300 : 140); }
  function retrace() {
    const o = S.trace(final(), w, h, Number(detailBox.value));
    traced = S.size(o) ? o : null;
    light = traced && form === "relief" ? S.light(rgba, final(), w, h, Number(detailBox.value)) : null;
    outlines = traced && form === "spin" ? S.turned(traced, Number(tiltBox.value)) : traced;
    if (!outlines) { shape = result = null; checks.textContent = ""; enable(false); if (view) { view.sync(); } tell(status3, "Nothing is left of the object. Correct it in step 2.", true); }
    return !!outlines;
  }
  function remake() { clearTimeout(traceTimer); traceTimer = setTimeout(function () { if (retrace()) { fitSize("w"); remodel(false); } }, 140); }
  function home() { view.look("home"); find("[data-view]").value = "home"; view.fit(); }
  function make() {
    const id = job;
    step3.hidden = false;
    root.classList.add("i3-ready");
    useTool("look");
    tell(status3, "Making the model…");
    glide(step3);
    engine().then(function (THREE) {
      if (id !== job) { return; }
      if (!view) { view = window.CadView(THREE, core, frame, viewer); view.setPlate(PLATE); loading.remove(); find("[data-zoom]").hidden = false; }
      const first = !made;
      made = true;
      view.resize();
      if (retrace()) { fitSize(first ? "new" : "w"); remodel(true); }
    }).catch(function (e) {
      window.console.error(e);
      tell(status3, /webgl/i.test(String(e)) ? "This browser cannot show 3D pictures (WebGL is off). Try an up-to-date Chrome, Edge, Firefox or Safari." : "The 3D tools could not be loaded. Check your connection and press Make the 3D model again.", true);
    });
  }
  [[wBox, "w"], [hBox, "h"]].forEach(function (x) { x[0].addEventListener("input", function () { if (outlines) { fitSize(x[1]); soonModel(); } }); });
  dBox.addEventListener("input", function () { if (isFlat()) { flatDepth = dBox.value; } if (outlines) { fitSize("d"); soonModel(); } });
  // ---------- Flat, Relief, Round or Spin ----------
  const HINTS = {
    flat: "Gives the outline a thickness, like a biscuit. Best for logos, key rings and tags.",
    relief: "Raises the light or dark areas, like the picture on a coin. Best for photos, badges and line drawings.",
    round: "Puffs the outline up. A circle becomes a ball. Best for balls, fruit and simple animals.",
    spin: "Turns half of the outline round a centre line, like clay on a potter's wheel. Best for bottles, bowls, vases and chess pieces."
  };
  function setForm(next) {
    const old = form;
    form = next;
    root.querySelectorAll("[data-form]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.form === form)); });
    find("[data-formhint]").textContent = HINTS[form];
    find("[data-roundset]").hidden = form !== "round"; find("[data-spinset]").hidden = form !== "spin"; find("[data-reliefset]").hidden = form !== "relief"; find("[data-plateset]").hidden = form === "spin";
    dBox.disabled = form === "spin";
    spinParts();
    if (old === form || !made) { return; }
    if (isFlat()) { dBox.value = flatDepth; }
    again(true);
  }
  function spinParts() { find("[data-wallwrap]").hidden = !hollowBox.checked; find("[data-shiftwrap]").hidden = sideBox.value === "both"; find("[data-platewrap]").hidden = !plateBox.checked; }
  function again(fresh) {                     // a shape setting changed: the sizes are worked out again from the width
    if (!retrace()) { return; }
    const lock = lockBox.checked;
    lockBox.checked = lock || fresh; fitSize("w"); lockBox.checked = lock;
    remodel(fresh);
    if (!fresh && shape) { view.reveal(shape); }
  }
  root.querySelectorAll("[data-form]").forEach(function (b) { b.addEventListener("click", function () { setForm(b.dataset.form); }); });
  [halfBox, hollowBox, sideBox].forEach(function (b) { b.addEventListener("change", function () { spinParts(); if (made) { again(true); } }); });
  [raiseBox, plateBox, plateForm].forEach(function (b) { b.addEventListener("change", function () { spinParts(); if (outlines && made) { remodel(false); if (shape) { view.reveal(shape); } } }); });
  [riseBox, plateThick, plateEdge].forEach(function (b) { b.addEventListener("input", function () { if (outlines && made) { soonModel(); } }); });
  [shiftBox, tiltBox, wallBox].forEach(function (b) { b.addEventListener("input", function () { find("[data-tiltout]").textContent = tiltBox.value + "°"; if (made) { clearTimeout(traceTimer); traceTimer = setTimeout(function () { again(false); }, 160); } }); });
  [[wBox, 1], [hBox, 1], [dBox, 0.4]].forEach(function (x) { x[0].addEventListener("change", function () { const v = number(x[0], x[1]); if (v !== null && v !== Number(x[0].value)) { x[0].value = neat(v); } }); });
  lockBox.addEventListener("change", function () { if (outlines && lockBox.checked) { fitSize("w"); remodel(false); } });
  detailBox.addEventListener("input", function () { if (made) { remake(); } });
  find("[data-view]").addEventListener("change", function (e) { if (view) { view.look(e.target.value); } });
  new MutationObserver(function () { if (view) { view.setPlate(PLATE); view.sync(); } }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  // ---------- Buttons ----------
  const actions = {
    undo: function () { if (past.length) { mask = past.pop(); changed(); tell(status2, "Last change undone."); } },
    whole: function () {
      if (!mask) { return; }
      keepOld(); mask = new Uint8Array(w * h).fill(1); changed();
      tell(status2, "The whole picture is used. In step 3, choose Relief to raise its light or dark areas. Press Undo to go back.");
    },
    again: function () { if (rgba && mask) { detect(kindBox.value); } },
    make: make, home: function () { if (view) { home(); } },
    in: function () { view.zoom(0.8); }, out: function () { view.zoom(1.25); },
    download: function () {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([result.buffer], { type: "model/stl" })); a.download = name + ".stl";
      document.body.append(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 30000);
      tell(status3, "Downloaded " + name + ".stl. Open it in your slicer, and choose millimetres if it asks.");
    },
    cad: function () {                        // the new tab is opened first, because browsers block it after a wait
      const tab = window.open("about:blank", "_blank"), to = new URL("3d-designer.html" + window.CadHandoff.HASH, window.location.href).href;
      window.CadHandoff.put(name + ".stl", result.buffer).then(function () {
        if (tab) { tab.location.replace(to); } else { window.location.href = to; }
        tell(status3, "Opened in the 3D CAD Designer.");
      }).catch(function (e) {
        window.console.warn(e);
        if (tab) { tab.close(); }
        tell(status3, "This browser would not pass the model on. Download the STL file, then open it in the 3D CAD Designer with File and Open.", true);
      });
    }
  };
  root.addEventListener("click", function (e) { const b = e.target.closest("[data-do]"); if (b && !b.disabled) { actions[b.dataset.do](); } });
}());
