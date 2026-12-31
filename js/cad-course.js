/* 3D Design Basic (cad-course/ pages, built by generate.py from content/cad-course). The lesson player is js/py-course.js, the same as the
   other courses. This file puts the site's real 3D CAD Designer (js/cad-*.js) into the tasks and marks the designs, as window.CadCourse.
   There is one 3D tool on a page. It is loaded when the first task comes on screen, and it moves from task to task.

   A code step has "cad": {
     name     the file name in the tool, such as "phone-stand"
     start    the shapes at the beginning (leave it out for an empty plate)
     answer   the finished shapes. The help ladder puts them in the tool, and the tests mark them
     stand    3: this task makes stage 3 of the phone stand. It begins with the learner's own stage 2 when there is one, or else with "start"
     run      "penblock": "stand" counts the stages of this project, not of the phone stand (Intermediate and Advanced have several projects) }
   Shapes are short lists, read by build():
     { t: "box", size: [60, 80, 5], at: [0, 0], above: 0, turn: [0, 45, 0], hole: true, color: "#1c7ed6", name: "Base", params: { round: 2 } }
     { t: "text", letter: 8, thick: 2, params: { text: "ALEX" } }   letter: the letter height
     { t: "sketch", strokes: [[[x, y], ...]], fill: true, high: 3 }
     flip: [1, 1, -1] turns a shape upside down (1 or -1 for left / right, front / back and up / down)
     { group: [shapes], turn, at, above }                            the shapes inside have their own places first, then the group is turned and moved
     at is the middle, from left to right and from front to back. above is the height of the lowest point over the base plate. All in mm.

   Checks, each with "label" and "fail" (what to say when nothing better is known):
     part      a shape of "kind" (box, text, group... or a list) with "size", "at", "above", "turn" (null in a list: any number will do), "hole", "round" (the least), "min" (how many)
     cut       a group in which a hole really cuts. "kind": the kind of the hole. "parts": how many shapes the group has at most. "middle": true, the hole is in the middle. "floor": the least solid height under the hole
     pieces    the finished solid is "is" pieces (default 1)
     on_base   the lowest point is on the base plate
     overall   the outside size of the whole design: "size" with "tol", or "max", or "min"
     words     there is text, and it is not the word "Text" that the tool starts with
     thick     no solid shape is thinner than "min" mm
     shapes    at least "min" shapes, counting those in groups
     match     the finished solid is the same as "answer", in the same place. "tol": the part of it that may differ (default 0.001).
               "holes": true compares the holes that are not in a group with a solid shape yet
     exported  Export STL was pressed, and nothing has changed since

   Parts: 1. Building shapes   2. Loading the tool   3. Marking   4. The task   5. Things to try: 1D 2D 3D, and layers   6. Certificate and start */
(function () {
  "use strict";

  const SELF = document.currentScript, SCRIPTS = ["confirm-dialog.js", "cad-art.js", "cad-shapes.js", "cad-view.js", "cad-designer.js"];
  function el(tag, cls, text, parent) {
    const e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    if (parent) { parent.appendChild(e); }
    return e;
  }
  function round(v) { return Math.round(v * 10) / 10; }
  function near(a, b, tol) { return Math.abs(a - b) <= tol; }

  /* ---------- 1. Building shapes ---------- */

  function boxOf(core, o) {
    const solid = JSON.parse(JSON.stringify(o));
    solid.hole = false;
    return core.stl([solid]).box;
  }
  function build(core, specs) {
    return (specs || []).map(function (s) {
      let o;
      if (s.group) { o = core.group(build(core, s.group)); }
      else if (s.t === "sketch") { o = core.sketch(s.strokes, s.fill !== false, s.width || 3, { high: s.high || 3 }); }
      else {
        o = core.create(s.t, s.params);
        if (s.letter) {
          const k = s.letter / (o.size[1] / core.natural("text", o.params)[1]);
          o.size = [o.size[0] * k, o.size[1] * k, s.thick || 2];
          if (s.width && o.size[0] > s.width) { const f = s.width / o.size[0]; o.size[0] *= f; o.size[1] *= f; }
        }
        if (s.size) { o.size = s.size.map(function (v, i) { return v == null ? o.size[i] : v; }); }
      }
      ["hole", "color", "name", "flip"].forEach(function (k) { if (s[k] !== undefined) { o[k] = s[k]; } });
      if (s.turn) { o.rot = s.turn.slice(); }
      if (s.at) { o.pos[0] = s.at[0]; o.pos[1] = s.at[1]; }
      if (s.above !== undefined || s.turn || s.size || s.letter) { o.pos[2] += (s.above || 0) - boxOf(core, o).min[2]; }
      return o;
    });
  }

  /* ---------- 2. Loading the tool ---------- */

  let kitReady = null, tool = null, node = null, active = null, quiet = false;   // tool: what js/cad-designer.js gives in ready(). active: the task on screen
  function script(name) {
    return new Promise(function (done, failed) {
      const s = document.createElement("script"), from = new URL(SELF.src);
      s.src = new URL(name, from).href + from.search;
      s.onload = done;
      s.onerror = function () { failed(new Error(name)); };
      document.head.appendChild(s);
    });
  }
  function boot(place) {                  // puts the tool on the page and gives back a promise of its functions
    if (kitReady) { return kitReady; }
    node = document.querySelector("template[data-cad-tool]").content.firstElementChild.cloneNode(true);
    place.appendChild(node);              // js/cad-designer.js looks for it as soon as it runs
    kitReady = new Promise(function (done, failed) {
      window.CadHost = {
        ready: function (t) { tool = t; done(t); },
        changed: function () { if (tool && !quiet && active) { active.changed(); } },
        exported: function () { if (active) { active.exported(); } }
      };
      SCRIPTS.reduce(function (p, name) { return p.then(function () { return script(name); }); }, Promise.resolve()).catch(failed);
    });
    return kitReady;
  }
  function put(list, name, plate) {       // shows a design in the tool, without counting it as a change by the learner
    return tool.loadFonts(list).then(function () {
      quiet = true;
      tool.load(list, name || "my-design", plate || 200);
      tool.view.resize();
      tool.view.fit();
      quiet = false;
    });
  }

  function letters(specs) {               // loads the fonts that these short lists of shapes use, such as Stencil, before build() needs them
    const list = [];
    (function walk(items) { (items || []).forEach(function (s) { if (s.group) { walk(s.group); } else if (s.t === "text") { list.push({ type: "text", params: Object.assign({}, tool.core.TYPES.text.params, s.params) }); } }); }(specs));
    return tool.loadFonts(list);
  }

  /* ---------- 3. Marking ---------- */

  function leaves(list, group) {          // every shape, also inside groups: { o, group: the group it is in, or null }
    return list.reduce(function (all, o) { return all.concat(o.children ? leaves(o.children, group || o) : [{ o: o, group: group || null }]); }, []);
  }
  function angleOff(a, b) { const d = Math.abs((a - b) % 360); return Math.min(d, 360 - d); }
  function dims(v) { return v.map(round).join(" × ") + " mm"; }

  function plain(o) { return o.type + o.size.map(round).join() + o.hole; }
  function has(core, shapes, c, given) {
    const kinds = [].concat(c.kind), items = kinds[0] === "group" ? shapes.filter(function (o) { return o.type === "group"; }).map(function (o) { return { o: o, group: null }; }) : leaves(shapes);
    let list = items.filter(function (x) { return kinds.indexOf(x.o.type) >= 0 && (c.hole === undefined || x.o.hole === c.hole); });
    if (!list.length) { return c.fail; }
    const what = kinds[0] === "group" ? "group" : core.TYPES[list[0].o.type].label.toLowerCase();
    // One test at a time. Only the shapes that pass go on to the next test, so the message is about the shape that is nearly right.
    const tests = [];
    if (c.size) {
      tests.push([function (x) { return c.size.every(function (v, i) { return v === null || near(x.o.size[i], v, 0.6); }); },
        function (x) { return "Your " + what + " is " + dims(x.o.size) + ". " + c.size.map(function (v, i) { return v === null || near(x.o.size[i], v, 0.6) ? "" : ["Width", "Depth", "Height"][i] + " should be " + v + ". "; }).join(""); }, true]);
    }
    if (c.round) { tests.push([function (x) { return (x.o.params.round || 0) >= c.round; }, function () { return "Set Rounded edges to " + c.round + " for the " + what + "."; }]); }
    if (c.turn) {
      tests.push([function (x) { return c.turn.every(function (v, i) { return v === null || angleOff(x.o.rot[i], v) <= 1.5; }); },
        function (x) { const i = c.turn.findIndex(function (v, k) { return v !== null && angleOff(x.o.rot[k], v) > 1.5; }); return "Turn " + ["X (red)", "Y (green)", "Z (blue)"][i] + " is " + round(x.o.rot[i]) + " for this " + what + ". It should be " + c.turn[i] + "."; }]);
    }
    if (c.at) {
      tests.push([function (x) { return x.group || c.at.every(function (v, i) { return v === null || near(x.o.pos[i], v, 0.6); }); },
        function (x) { const i = c.at.findIndex(function (v, k) { return v !== null && !near(x.o.pos[k], v, 0.6); }); return "Open Position and turn. " + ["Left / right", "Front / back"][i] + " is " + round(x.o.pos[i]) + " for this " + what + ". It should be " + c.at[i] + "."; }]);
    }
    if (c.above !== undefined) {
      tests.push([function (x) { return x.group || near(boxOf(core, x.o).min[2], c.above, 0.6); },
        function (x) { return "Open Position and turn. Above base is " + round(boxOf(core, x.o).min[2]) + " for this " + what + ". It should be " + c.above + "."; }]);
    }
    for (const t of tests) {
      const next = list.filter(t[0]);
      if (next.length < (c.min || 1)) {
        // The newest shape comes first, and shapes that were there at the start are never the problem
        const wrong = list.filter(function (x) { return !t[0](x) && !(t[2] && (given || []).indexOf(plain(x.o)) >= 0); });
        return wrong.length ? t[1](wrong[wrong.length - 1]) : c.fail;
      }
      list = next;
    }
    return list.length >= (c.min || 1) ? "" : c.fail;
  }

  function cut(core, shapes, c) {
    const groups = [];
    (function walk(list) { list.forEach(function (o) { if (o.type === "group") { groups.push(o); walk(o.children); } }); }(shapes));
    if (leaves(shapes).some(function (x) { return x.o.hole && !x.group; }) && !groups.some(function (g) { return g.children.some(function (o) { return o.hole; }); })) {
      return "The hole has not cut anything yet. Select the hole and the solid shape, then press Group.";
    }
    let why = c.fail;
    for (const g of groups) {
      const holes = g.children.filter(function (o) { return o.hole && (!c.kind || o.type === c.kind); }), solids = g.children.filter(function (o) { return !o.hole; });
      if (!holes.length || !solids.length) { continue; }
      const whole = core.stl(solids), left = core.stl([core.group(g.children)]);
      if (!left || whole.volume - left.volume < 0.5) { why = "The hole does not touch the solid shape, so nothing is cut. Press Ungroup, move the hole into the shape and group them again."; continue; }
      if (c.parts && g.children.length > c.parts) { why = "Your group has too many shapes in it. Press Undo or Ungroup, then group only the shapes in the steps."; continue; }
      const hole = boxOf(core, holes[0]);
      if (c.middle && [0, 1].some(function (i) { return !near((hole.min[i] + hole.max[i]) / 2, (whole.box.min[i] + whole.box.max[i]) / 2, 1); })) { why = "The hole is not in the middle. Press Undo or Ungroup. Select both shapes, and use the two Middle buttons in the first two rows of Line up. Then group them."; continue; }
      if (c.floor && hole.min[2] - whole.box.min[2] < c.floor - 0.1) { why = "The hole goes too low, so there is not enough floor. Press Undo or Ungroup, and set Above base of the hole to " + c.floor + " or more."; continue; }
      return "";
    }
    return why;
  }

  // "" when the design is the same solid as the model answer. Both solids laid over each other show how much is only in one of them.
  function differs(core, shapes, solid, size, answer, tol) {
    const goal = core.stl(answer), want = [0, 1, 2].map(function (i) { return goal.box.max[i] - goal.box.min[i]; });
    if (2 * core.stl(shapes.concat(answer)).volume - solid.volume - goal.volume <= goal.volume * tol) { return ""; }
    if (size.some(function (v, i) { return !near(v, want[i], 0.3); })) { return "The whole design is " + dims(size) + ". It should be " + dims(want) + ". Check each size and place in the steps."; }
    if ([0, 1, 2].some(function (i) { return !near(solid.box.min[i], goal.box.min[i], 0.3); })) { return "The design has the right size, but it is not in the right place. Check the Position numbers."; }
    if (solid.volume > goal.volume * (1 + tol)) { return "Something still has to be cut away. Is every hole made with Make hole, and grouped with the right shape?"; }
    if (solid.volume < goal.volume * (1 - tol)) { return "Too much is cut away, or a part is missing. Check the size and the place of each hole."; }
    return "One of the shapes is in the wrong place, or turned the wrong way. Check the Position and Turn numbers in the steps.";
  }

  // One line for each check: { ok, message }
  function mark(core, design, checks, state) {
    const shapes = design.shapes, solid = shapes.some(function (o) { return !o.hole; }) ? core.stl(shapes) : null;
    const size = solid ? [0, 1, 2].map(function (i) { return solid.box.max[i] - solid.box.min[i]; }) : null;
    return checks.map(function (c) {
      let bad = c.fail;
      if (c.type === "part") { bad = has(core, shapes, c, state && state.given); }
      else if (c.type === "cut") { bad = cut(core, shapes, c); }
      else if (c.type === "shapes") { bad = leaves(shapes).length >= c.min ? "" : c.fail; }
      else if (c.type === "exported") { bad = state && state.exported === JSON.stringify(shapes) ? "" : state && state.exported ? "You changed the design after you exported it. Press Export STL again." : c.fail; }
      else if (c.type === "words") {
        const words = leaves(shapes).filter(function (x) { return x.o.type === "text"; });
        bad = !words.length ? "There is no text yet. Press Text and draw, then Text." : words.every(function (x) { return x.o.params.text.trim() === "Text"; }) ? "The text still says “Text”. Type your own words in the Your words box." : "";
      } else if (!solid) { bad = "There is no solid shape yet."; }
      else if (c.type === "pieces") { bad = solid.pieces === (c.is || 1) ? "" : "Your design is in " + solid.pieces + " " + (solid.pieces === 1 ? "piece" : "separate pieces") + ". " + c.fail; }
      else if (c.type === "on_base") { const low = solid.box.min[2]; bad = Math.abs(low) < 0.06 ? "" : low > 0 ? "The design is " + round(low) + " mm above the plate. Select everything and press Drop." : "Part of the design is " + round(-low) + " mm below the plate. Select everything and press Drop."; }
      else if (c.type === "overall") {
        const ok = size.every(function (v, i) { return (!c.size || c.size[i] === null || near(v, c.size[i], c.tol || 1)) && (!c.max || v <= c.max[i] + 0.1) && (!c.min || v >= c.min[i] - 0.1); });
        bad = ok ? "" : "The whole design is " + dims(size) + ". " + c.fail;
      } else if (c.type === "match" && c.holes) {   // the cutters that are not grouped yet, laid over those of the model answer
        const loose = function (list) { return list.filter(function (o) { return o.hole; }).map(function (o) { return Object.assign({}, o, { hole: false }); }); }, mine = loose(shapes), cutter = mine.length ? core.stl(mine) : null;
        bad = cutter ? differs(core, mine, cutter, [0, 1, 2].map(function (i) { return cutter.box.max[i] - cutter.box.min[i]; }), loose(build(core, state.answer)), c.tol || 0.001).replace("The whole design is", "Together, the holes are").replace("The design has", "Together, the holes have") : c.fail;
      } else if (c.type === "match") { bad = differs(core, shapes, solid, size, build(core, (state && state.answer) || c.answer), c.tol || 0.001);
      } else if (c.type === "thick") {
        const thin = leaves(shapes).filter(function (x) { return !x.o.hole && x.o.type !== "text" && Math.min.apply(null, x.o.size) < c.min - 0.01; })[0];
        bad = thin ? "“" + thin.o.name + "” is only " + round(Math.min.apply(null, thin.o.size)) + " mm thick at its thinnest. Make it at least " + c.min + " mm." : "";
      }
      return { ok: !bad, message: bad };
    });
  }

  /* ---------- 4. The task ---------- */

  // Used by js/py-course.js. kit: its helpers. opts: { code (the learner's saved design), task: { cad, checks, done }, taskId, onPass }
  function editor(mount, opts, kit) {
    const task = opts.task, cad = task.cad, box = mount.closest("[data-pc-task]"), step = mount.closest("[data-pc-step]"), items = box ? Array.from(box.querySelectorAll("[data-pc-check]")) : [];
    const place = el("div", "cdc-tool", null, mount), wait = el("p", "cdc-wait", "The 3D tool is loading…", place);
    const bar = el("div", "pc-toolbar cdc-bar", null, mount), submit = el("button", "quiz-button pc-submit", "\u2713 Submit", bar), result = el("div", "pc-result", null, mount);
    const row = el("p", "pc-reset-row", null, mount), undo = el("button", "py-linkbtn", "Undo reset", row), reset = el("button", "py-linkbtn", "Start this task again", row);
    const state = { exported: "", given: [], answer: cad.answer };
    const stage = function (n) { return "cad-" + (cad.run || "stand") + "-" + n; }, what = cad.run ? "work" : "stand";   // where the finished stages are kept
    let before = null;
    submit.type = undo.type = reset.type = "button";
    submit.setAttribute("data-pc-action", "");
    submit.disabled = reset.disabled = true;
    undo.hidden = result.hidden = true;
    result.tabIndex = -1;

    function clear() {
      result.hidden = true;
      items.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); const m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
    }
    function keep(now) {
      const text = JSON.stringify(tool.design());
      if (text.length > 600000) { tool.say("This design is too big to keep in the browser. Press Save to keep it as a file.", true); return; }
      opts.code = kit.progress.code[opts.taskId] = text;
      kit.saveProgress(!now);
    }
    function read(text) { const d = JSON.parse(text); return { shapes: tool.core.clean(d.shapes, tool.core.loadMeshes(d.meshes)), name: d.name, plate: d.plate }; }
    function begin() {                    // the learner's own stand from the last lesson, or the shapes in "start"
      const mine = cad.stand > 1 ? kit.progress.code[stage(cad.stand - 1)] : null;
      if (mine) { try { const d = read(mine); d.note = "Here is your own " + what + ", as you left it."; return d; } catch (e) { /* use ours */ } }
      return { shapes: build(tool.core, cad.start), name: cad.name, note: cad.stand > 1 ? "Here is our " + what + " so far, because yours is not in this browser." : cad.start ? "The shapes for this task are on the plate." : "The plate is empty. Press a shape to begin." };
    }
    function show(d, note) { clear(); return put(d.shapes, d.name, d.plate).then(function () { if (note) { tool.say(note); } }); }

    const me = {
      changed: function () { clear(); undo.hidden = true; keep(); },
      exported: function () { state.exported = JSON.stringify(tool.design().shapes); clear(); }
    };
    function open() {                     // the step is on screen: the tool moves here
      if (active === me) { return; }
      if (tool) { tool.leave(); }
      active = me;
      if (node) { place.appendChild(node); }
      const ready = boot(place);
      wait.remove();
      ready.then(function () { return letters((cad.start || []).concat(cad.answer || [])); }).then(function () {
        if (active !== me) { return; }
        state.given = leaves(build(tool.core, cad.start)).map(function (x) { return plain(x.o); });
        let d = null;
        if (opts.code) { try { d = read(opts.code); d.note = "Your saved design is back from last time."; } catch (e) { /* not a design: begin again */ } }
        d = d || begin();
        return show(d, d.note).then(function () { submit.disabled = reset.disabled = false; if (kit.refreshNext) { kit.refreshNext(); } });
      }).catch(function (e) {
        window.console.error(e);
        place.insertBefore(el("p", "cdc-wait", "The 3D tool could not be loaded. Check your connection and reload the page."), place.firstChild);
      });
    }

    function check() {
      clear();
      const got = mark(tool.core, tool.design(), task.checks || [], state), pass = got.every(function (r) { return r.ok; }), first = got.find(function (r) { return !r.ok; });
      items.forEach(function (li, k) {
        li.classList.add(got[k].ok ? "is-pass" : "is-fail");
        if (!got[k].ok) { el("span", "pc-check-msg", got[k].message, li); }
      });
      result.hidden = false;
      result.className = "pc-result " + (pass ? "is-pass" : "is-fail");
      result.textContent = "";
      const p = el("p", null, null, result);
      el("strong", null, pass ? "Great work! " : "Not yet. ", p);
      p.appendChild(document.createTextNode(pass ? task.done || "Your design passes every check." : first.message));
      if (pass) {
        keep(true);
        if (cad.stand) { kit.progress.code[stage(cad.stand)] = opts.code; kit.saveProgress(); }
        if (opts.onPass) { opts.onPass(); }
        if (kit.revealFinish) { kit.revealFinish(result); }
      } else if (kit.reveal) { kit.reveal(result, false); }
      return got;
    }
    submit.addEventListener("click", check);
    reset.addEventListener("click", function () {
      before = JSON.stringify(tool.design());
      const d = begin();
      show(d, "The task is back to how it started.").then(function () { keep(true); undo.hidden = false; });
    });
    undo.addEventListener("click", function () { show(read(before), "Your design is back.").then(function () { keep(true); undo.hidden = true; }); });

    if (box) {                            // the help ladder in js/py-course.js puts the finished design in the tool with these
      box.wdPage = {
        get: function () { return tool ? JSON.stringify(tool.design()) : "null"; },
        set: function (v) { const d = tool && JSON.parse(v) && read(v); if (d) { show(d).then(function () { keep(true); }); } },
        solve: function () { if (tool) { show({ shapes: build(tool.core, cad.answer), name: cad.name }).then(function () { keep(true); }); } }
      };
    }
    if (step) {
      const look = function () { if (step.classList.contains("is-current")) { open(); } };
      new MutationObserver(look).observe(step, { attributes: true, attributeFilter: ["class"] });
      look();
    } else { open(); }
    return { focus: function () { place.querySelector("button, input").focus(); }, check: check };
  }

  /* ---------- 5. Things to try ---------- */

  const NS = "http://www.w3.org/2000/svg";
  function iso(x, y, z) { return [(x - y) * 0.866, -z - (x + y) * 0.5]; }      // seen from the front left, from above

  // Three sliders: a point grows into a line, a flat shape and a solid
  function dimsDemo(box) {
    const svg = document.createElementNS(NS, "svg"), side = el("div", "cdc-side"), said = el("p", "cdc-said"), names = ["Length", "Width", "Height"], values = [4, 0, 0];
    svg.setAttribute("viewBox", "-134 -272 268 290");
    svg.setAttribute("role", "img");
    svg.setAttribute("class", "cdc-picture");
    box.append(svg, side);
    names.forEach(function (n, i) {
      const label = el("label", "cdc-slide", null, side), out = el("output", null, String(values[i])), input = el("input");
      el("span", null, n, label);
      input.type = "range"; input.min = 0; input.max = 5; input.step = 1; input.value = values[i];
      input.addEventListener("input", function () { values[i] = Number(input.value); out.textContent = input.value; draw(); });
      label.append(input, out);
    });
    said.setAttribute("aria-live", "polite");
    side.appendChild(said);
    function shape(points, cls) {
      const p = document.createElementNS(NS, points.length > 2 ? "polygon" : "polyline");
      p.setAttribute("points", points.map(function (v) { const q = iso(v[0], v[1], v[2]); return (q[0] * 26).toFixed(1) + "," + (q[1] * 26).toFixed(1); }).join(" "));
      p.setAttribute("class", cls);
      svg.appendChild(p);
    }
    function draw() {
      const l = values[0], w = values[1], h = values[2], used = values.filter(function (v) { return v > 0; }), n = used.length, both = used.join(" × ");
      svg.textContent = "";
      let i, j;
      if (n < 2) {
        if (n) { shape([[0, 0, 0], [l, w, h]], "cdc-line"); }
        for (i = 0; i <= (used[0] || 0); i++) { const q = iso(l ? i : 0, w ? i : 0, h ? i : 0), c = document.createElementNS(NS, "circle"); c.setAttribute("cx", q[0] * 26); c.setAttribute("cy", q[1] * 26); c.setAttribute("r", i === 0 || i === used[0] ? 6 : 3.5); c.setAttribute("class", "cdc-dot"); svg.appendChild(c); }
      } else {
        for (i = 0; i < w; i++) { for (j = 0; j < h; j++) { shape([[0, i, j], [0, i + 1, j], [0, i + 1, j + 1], [0, i, j + 1]], "cdc-left"); } }
        for (i = 0; i < l; i++) { for (j = 0; j < h; j++) { shape([[i, 0, j], [i + 1, 0, j], [i + 1, 0, j + 1], [i, 0, j + 1]], "cdc-front"); } }
        for (i = 0; i < l; i++) { for (j = 0; j < w; j++) { shape([[i, j, h], [i + 1, j, h], [i + 1, j + 1, h], [i, j + 1, h]], "cdc-top"); } }
      }
      const total = used.reduce(function (a, b) { return a * b; }, 1), many = function (word) { return total + " " + word + (total === 1 ? "" : "s"); };
      const text = ["A point. It has no size in any direction. Move a slider to make it grow.",
        "1D: it goes in one direction. One number tells you its size: " + both + ".",
        "2D: it goes in two directions, so it is flat. You need two numbers: " + both + ". It covers " + many("square") + ".",
        "3D: it goes in three directions, so it is solid. You need three numbers: " + both + ". It is made of " + many("cube") + "."][n];
      said.textContent = text;
      svg.setAttribute("aria-label", text);
    }
    draw();
    return { set: function (v) { v.forEach(function (x, i) { values[i] = x; }); draw(); return said.textContent; } };
  }

  // The phone stand, printed layer by layer. One step on the screen is 1 mm, which is five real layers of 0.2 mm
  const LEAN = 20 * Math.PI / 180, WALL = { y: 0, z: 3 + 40 * Math.cos(LEAN) + 2.5 * Math.sin(LEAN) }, TALL = 80, REAL = 5;
  function slice(z) {                     // rectangles [x1, x2, y1, y2] of the stand at height z, from back to front
    const out = [], along = (z - WALL.z) / Math.cos(LEAN), y = WALL.y + (z - WALL.z) * Math.tan(LEAN), half = 2.5 / Math.cos(LEAN);
    if (z >= 4 && Math.abs(along) <= 41) {
      const gap = 19.8 - Math.abs(along + 0.2);     // the diamond window: its middle is 0.2 mm below the middle of the wall
      if (gap > 0) { out.push([gap, 30, y - half, y + half], [-30, -gap, y - half, y + half]); } else { out.push([-30, 30, y - half, y + half]); }
    }
    if (z < 5) { return [[-30, 30, -40, 40]]; }
    if (z < 15) { out.push([-30, 30, -40, -35]); }
    return out;
  }
  function layersDemo(box) {
    const canvas = el("canvas", "cdc-picture", null, box), side = el("div", "cdc-side", null, box), row = el("label", "cdc-slide", null, side), said = el("p", "cdc-said", null, side), play = el("button", "quiz-button", "\u25B6 Print it", side);
    const c = canvas.getContext("2d"), K = 4.3;
    canvas.width = 720; canvas.height = 700;
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", "The phone stand, seen from the front corner, growing from the bottom to the top.");
    el("span", null, "Height", row);
    const input = el("input", null, null, row), out = el("output", null, "", row);
    input.type = "range"; input.min = 0; input.max = TALL; input.value = 12;
    play.type = "button";
    said.setAttribute("aria-live", "off");
    let timer = null;
    function at(x, y, z) { const p = iso(x, y, z); return [360 + p[0] * K, 500 + p[1] * K]; }
    function face(points, fill, line) {
      c.beginPath();
      points.forEach(function (p, i) { const q = at(p[0], p[1], p[2]); if (i) { c.lineTo(q[0], q[1]); } else { c.moveTo(q[0], q[1]); } });
      c.closePath(); c.fillStyle = fill; c.fill();
      if (line) { c.strokeStyle = line; c.lineWidth = 1; c.stroke(); }
    }
    function draw() {
      const top = Number(input.value);
      c.clearRect(0, 0, 720, 700);
      face([[-44, -44, 0], [44, -44, 0], [44, 44, 0], [-44, 44, 0]], "#cbd5e1", "#94a3b8");
      for (let z = 0; z < top; z++) {
        slice(z + 0.5).forEach(function (r) {
          const odd = z % 2, side1 = odd ? "#1864ab" : "#1c6fbd", side2 = odd ? "#2f86d1" : "#3b95e0";
          face([[r[0], r[2], z], [r[0], r[3], z], [r[0], r[3], z + 1], [r[0], r[2], z + 1]], side1);
          face([[r[0], r[2], z], [r[1], r[2], z], [r[1], r[2], z + 1], [r[0], r[2], z + 1]], side2);
          face([[r[0], r[2], z + 1], [r[1], r[2], z + 1], [r[1], r[3], z + 1], [r[0], r[3], z + 1]], z === top - 1 ? "#ffd43b" : "#a5d8ff", z === top - 1 ? "#b45309" : null);
        });
      }
      if (top < TALL) {                   // the nozzle, over the newest layer
        const r = slice(Math.max(top - 0.5, 0.5))[0], p = at((r[0] + r[1]) / 2, (r[2] + r[3]) / 2, top);
        c.fillStyle = "#b45309"; c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(p[0] - 15, p[1] - 26); c.lineTo(p[0] + 15, p[1] - 26); c.closePath(); c.fill();
        c.fillStyle = "#475569"; c.fillRect(p[0] - 21, p[1] - 64, 42, 38);
      }
      out.textContent = top + " mm";
      said.textContent = top ? "The printer has put down " + top * REAL + " of " + TALL * REAL + " layers. Each layer is 0.2 mm thick. The newest one is yellow." : "The plate is empty. The nozzle is ready.";
    }
    function stop() { window.clearInterval(timer); timer = null; play.textContent = Number(input.value) >= TALL ? "\u21BB Print it again" : "\u25B6 Print it"; said.setAttribute("aria-live", "polite"); }
    play.addEventListener("click", function () {
      if (timer) { stop(); return; }
      if (Number(input.value) >= TALL) { input.value = 0; }
      play.textContent = "\u275A\u275A Pause";
      said.setAttribute("aria-live", "off");
      timer = window.setInterval(function () { input.value = Number(input.value) + 1; draw(); if (Number(input.value) >= TALL || !box.offsetParent) { stop(); } }, 90);
    });
    input.addEventListener("input", function () { if (timer) { stop(); } draw(); });
    draw();
  }

  /* ---------- 6. Certificate and start ---------- */

  // The certificate on the last lesson, with the same markup and print rules as the other courses (generate.py, pc_certificate)
  function certificate(box) {
    const input = box.querySelector("[data-lc-cert-input]"), name = box.querySelector("[data-lc-cert-name]");
    try { const saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* storage may be off */ }
    });
    function cleanUp() { document.body.classList.remove("lc-print-cert"); document.querySelectorAll(".lc-print-copy").forEach(function (x) { x.remove(); }); }
    box.querySelector("[data-lc-cert-print]").addEventListener("click", function () {
      const copy = el("div", "lc-print-copy", null, document.body), cert = box.querySelector("[data-lc-cert]").cloneNode(true);
      cert.removeAttribute("data-lc-cert");
      copy.appendChild(cert);
      document.body.classList.add("lc-print-cert");
      window.print();
      window.setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }
  document.querySelectorAll("[data-cad-demo]").forEach(function (box) { if (box.dataset.cadDemo === "dims") { box.cadDemo = dimsDemo(box); } else { layersDemo(box); } });
  document.querySelectorAll("[data-lc-cert-box]").forEach(certificate);

  window.CadCourse = {
    editor: editor, mark: mark, build: build, slice: slice, put: put, letters: letters, tool: function () { return tool; },
    colour: function (t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }   // js/py-course.js asks for this: there is no code to colour
  };
}());
