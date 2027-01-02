/* 3D CAD Designer, part 2: the 3D view (tools/3d-designer.html). Draws the shapes with three.js (js/vendor/three) and turns mouse,
   touch and pen actions into changes. It does not keep the design itself: js/cad-designer.js gives it the shapes and the selection.
   window.CadView(THREE, core, frame, app) where core comes from js/cad-shapes.js, frame is the box on the page, and app has:
     shapes(), selection() (a Set of ids), step(), pick(id, add), several() (Select several is on), held(id), drawn(), pickMany(ids, add), begin(), live(), end(), say(text).
     still: true (optional, js/image-to-stl.js) makes it a viewer only: every drag turns the view and shapes cannot be picked or moved.
   The handles are small page elements placed over the picture, so they stay easy to press on a phone.
   It draws only when something changes, so an open page does not use the battery. */
(function () {
  "use strict";

  const ARROW = "M8 1l5 6H3z";
  const HANDLES = [["c", -1, -1], ["c", 1, -1], ["c", 1, 1], ["c", -1, 1], ["e", 0, -1], ["e", 1, 0], ["e", 0, 1], ["e", -1, 0], ["h"], ["l"], ["r", 0], ["r", 1], ["r", 2]];
  const TITLES = { c: "Drag to change width and depth. Hold Shift to keep the proportions.", e: "Drag to change one side", h: "Drag to change the height", l: "Drag to lift or lower", r: "Drag to turn. Hold Shift for 1 degree steps." };

  window.CadView = function (THREE, core, frame, app) {
    const canvas = document.createElement("canvas"), overlay = document.createElement("div");
    canvas.className = "c3-canvas"; overlay.className = "c3-overlay";
    canvas.setAttribute("aria-hidden", "true"); overlay.setAttribute("aria-hidden", "true");
    frame.append(canvas, overlay);
    const renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(35, 1, 1, 10000), ray = new THREE.Raycaster();
    const V = function (x, y, z) { return new THREE.Vector3(x, y, z); };
    camera.up.set(0, 0, 1);
    const sky = new THREE.HemisphereLight(0xffffff, 0x5d6675, 2.3);
    sky.position.set(0, 0, 1);                // light from above, so the top of a shape is brighter than its sides
    scene.add(sky, camera);
    const lamp = new THREE.DirectionalLight(0xffffff, 1.7);
    lamp.position.set(-1, 0.5, 0.9);          // it moves with the camera, so the side you look at is always lit
    camera.add(lamp);

    // ---------- Camera: looks at "target" from an angle and a distance ----------
    const HOME = { turn: -Math.PI / 2 - 0.45, tilt: 0.95 };
    const cam = { target: V(0, 0, 8), turn: HOME.turn, tilt: HOME.tilt, far: 170 };
    let width = 0, height = 0, waiting = false;
    function draw() { if (!waiting) { waiting = true; requestAnimationFrame(function () { waiting = false; paint(); }); } }
    function paint() {
      if (!width || !height) { return; }
      cam.tilt = core.clamp(cam.tilt, 0.001, Math.PI - 0.001);
      cam.far = core.clamp(cam.far, 5, 4000);
      camera.position.set(cam.target.x + cam.far * Math.sin(cam.tilt) * Math.cos(cam.turn), cam.target.y + cam.far * Math.sin(cam.tilt) * Math.sin(cam.turn), cam.target.z + cam.far * Math.cos(cam.tilt));
      camera.near = cam.far / 50; camera.far = cam.far * 10 + 2000;
      camera.updateProjectionMatrix();
      camera.lookAt(cam.target);
      camera.updateMatrixWorld();
      renderer.render(scene, camera);
      placeHandles();
      paintInk();
    }
    function resize() {
      const w = frame.clientWidth, h = frame.clientHeight;
      if (!w || !h || (w === width && h === height)) { return; }
      width = w; height = h;
      screenSize.value.set(w, h);
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      paint();
    }
    new ResizeObserver(resize).observe(frame);
    function perPixel(at) { return camera.position.distanceTo(at || cam.target) * 2 * Math.tan(camera.fov * Math.PI / 360) / height; }
    function toScreen(p) { const q = p.clone().project(camera); return [(q.x + 1) / 2 * width, (1 - q.y) / 2 * height, q.z]; }
    function aim(e) {
      const b = canvas.getBoundingClientRect();
      ray.setFromCamera(new THREE.Vector2((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2), camera);
      return ray.ray;
    }
    function onPlane(line, normal, point) {
      const k = line.direction.dot(normal);
      if (Math.abs(k) < 0.02) { return null; }
      const t = point.clone().sub(line.origin).dot(normal) / k;
      return t > 0 ? line.origin.clone().addScaledVector(line.direction, t) : null;
    }
    function alongAxis(line, point, axis) {   // how far along an axis the pointer is: the nearest point of two lines
      const w = point.clone().sub(line.origin), b = axis.dot(line.direction), d = 1 - b * b;
      return d < 0.002 ? null : (b * w.dot(line.direction) - w.dot(axis)) / d;
    }

    // ---------- The base plate ----------
    let plate = null, plateSize = 200;
    function dark() { return document.documentElement.getAttribute("data-theme") !== "light"; }
    function setPlate(size) {
      plateSize = size;
      if (plate) { scene.remove(plate); plate.children.forEach(function (c) { c.geometry.dispose(); if (c.material.map) { c.material.map.dispose(); } c.material.dispose(); }); }
      plate = new THREE.Group();
      const half = size / 2, night = dark();
      const sheet = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshBasicMaterial({ color: night ? 0x1b3350 : 0xd9ecfb, transparent: true, opacity: 0.7, side: THREE.DoubleSide, depthWrite: false }));
      sheet.position.z = -0.05; sheet.renderOrder = -3;
      plate.add(sheet);
      [[10, night ? 0x35587d : 0xa9cbe6], [50, night ? 0x6c9dcc : 0x4c86b5]].forEach(function (row, i) {
        const pts = [];
        for (let v = -half; v <= half + 0.01; v += row[0]) { pts.push(v, -half, 0, v, half, 0, -half, v, 0, half, v, 0); }
        const g = new THREE.BufferGeometry();
        g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(pts), 3));
        const lines = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: row[1], transparent: true, depthWrite: false }));
        lines.position.z = -0.03 + i * 0.01; lines.renderOrder = -2;
        plate.add(lines);
      });
      const c = document.createElement("canvas"), x = c.getContext("2d");
      c.width = 256; c.height = 64;
      x.font = "700 44px Arial, sans-serif"; x.textAlign = "center"; x.fillStyle = night ? "#a9cdf0" : "#2c5f8a"; x.fillText("FRONT", 128, 48);
      const sign = new THREE.Mesh(new THREE.PlaneGeometry(size * 0.16, size * 0.04), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, side: THREE.DoubleSide, depthWrite: false }));
      sign.position.set(0, -half - size * 0.03, 0);
      plate.add(sign);
      scene.add(plate);
      draw();
    }

    // ---------- The outline round selected shapes ----------
    // The back of the shape is drawn again a few pixels bigger, so only a rim shows. Two rims (a light one inside a strong one, or
    // the other way round in dark mode) stand out against every shape colour and the base plate.
    const screenSize = { value: new THREE.Vector2(1, 1) }, marked = new Set();   // marked: shapes inside the box that is being dragged
    function rim(pixels, back) {
      const m = new THREE.MeshBasicMaterial({ side: 1 });                       // 1 = back faces only
      m.onBeforeCompile = function (s) {
        s.uniforms.screenSize = screenSize;
        s.vertexShader = "attribute vec3 outward;\nuniform vec2 screenSize;\n" + s.vertexShader.replace("#include <project_vertex>", "#include <project_vertex>\n" +
          "vec2 away = (normalMatrix * normalize(outward + vec3(1e-6))).xy;\ngl_Position.xy += away / max(length(away), 0.001) * " + (pixels * 2).toFixed(1) + " / screenSize * gl_Position.w;\ngl_Position.z += " + back.toFixed(5) + " * gl_Position.w;");
      };
      m.customProgramCacheKey = function () { return "rim" + pixels; };
      return m;
    }
    const rims = [rim(2.5, 0.0001), rim(6, 0.0004)];

    // ---------- Shapes on the screen ----------
    const shown = new Map();                  // id -> { key, group, mesh, edges, built: size when it was built, points }
    function look(o) { return JSON.stringify([o.type, o.params, o.size, o.bsize, o.base, o.flip, o.children, o.color, o.hole]); }
    function solid(data, hole) {
      const g = new THREE.BufferGeometry(), n = data.colors.length, tint = new Float32Array(n * 9), c = new THREE.Color();
      let last = "";
      for (let t = 0; t < n; t++) {
        const name = hole ? "#9aa3af" : data.colors[t] || "#9aa3af";
        if (name !== last) { c.set(name); last = name; }
        for (let k = 0; k < 9; k += 3) { tint[t * 9 + k] = c.r; tint[t * 9 + k + 1] = c.g; tint[t * 9 + k + 2] = c.b; }
      }
      g.setAttribute("position", new THREE.BufferAttribute(data.pos, 3));
      g.setAttribute("normal", new THREE.BufferAttribute(data.nor, 3));
      g.setAttribute("outward", new THREE.BufferAttribute(data.out, 3));
      g.setAttribute("color", new THREE.BufferAttribute(tint, 3));
      const mesh = new THREE.Mesh(g, new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 18, specular: 0x222222, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1,
        transparent: hole, opacity: hole ? 0.42 : 1, depthWrite: !hole }));
      mesh.renderOrder = hole ? 2 : 0;
      return mesh;
    }
    function drop(entry) { scene.remove(entry.group); entry.group.children.forEach(function (c) { c.geometry.dispose(); if (rims.indexOf(c.material) < 0) { c.material.dispose(); } }); }
    let resizing = false;
    function sync() {
      const seen = new Set(), chosen = app.selection();
      rims[0].color.set(dark() ? 0x0b1220 : 0xffffff); rims[1].color.set(dark() ? 0x7df9ff : 0x0b4fd6);
      app.shapes().forEach(function (o) {
        seen.add(o.id);
        let s = shown.get(o.id);
        const key = look(o);
        if (!s || (s.key !== key && !(resizing && o.type === "group"))) {   // a group is only stretched while a handle is dragged
          if (s) { drop(s); }
          const data = core.screenMesh(o);
          s = { key: key, group: new THREE.Group(), built: o.size.slice(), points: data ? data.points : new Float32Array(0) };
          if (data) {
            s.mesh = solid(data, o.hole);
            s.mesh.userData.id = o.id;
            s.edges = new THREE.LineSegments(data.colors.length < 40000 ? new THREE.EdgesGeometry(s.mesh.geometry, 32) : new THREE.BufferGeometry(), new THREE.LineBasicMaterial({ transparent: true }));
            s.edges.renderOrder = 1;
            s.rims = rims.map(function (m) { return new THREE.Mesh(s.mesh.geometry, m); });
            s.group.add(s.mesh, s.edges, s.rims[0], s.rims[1]);
          }
          s.group.matrixAutoUpdate = false;
          scene.add(s.group);
          shown.set(o.id, s);
        }
        const R = core.rotation(o.rot), k = o.size.map(function (v, i) { return v / s.built[i]; });
        s.group.matrix.set(R[0][0] * k[0], R[0][1] * k[1], R[0][2] * k[2], o.pos[0], R[1][0] * k[0], R[1][1] * k[1], R[1][2] * k[2], o.pos[1], R[2][0] * k[0], R[2][1] * k[1], R[2][2] * k[2], o.pos[2], 0, 0, 0, 1);
        s.group.matrixWorldNeedsUpdate = true;
        if (s.edges) {
          const on = chosen.has(o.id) || marked.has(o.id);
          s.rims.forEach(function (r) { r.visible = on; });
          s.mesh.material.emissive.set(on ? 0x2a2a2a : 0x000000);   // a selected shape is also a little brighter
          s.edges.material.color.set(on ? (dark() ? 0x7df9ff : 0x0b4fd6) : 0x10151d);
          s.edges.material.opacity = on ? 1 : o.hole ? 0.55 : 0.4;
        }
      });
      shown.forEach(function (s, id) { if (!seen.has(id)) { drop(s); shown.delete(id); } });
      draw();
    }
    function boxFor(o) {                      // the smallest upright box round a shape: { min, max }
      const s = shown.get(o.id), R = core.rotation(o.rot), k = o.size.map(function (v, i) { return v / (s ? s.built[i] : v); });
      const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity], p = s ? s.points : [];
      const M = R.map(function (row) { return [row[0] * k[0], row[1] * k[1], row[2] * k[2]]; });
      for (let i = 0; i < p.length; i += 3) {
        for (let a = 0; a < 3; a++) {
          const v = M[a][0] * p[i] + M[a][1] * p[i + 1] + M[a][2] * p[i + 2];
          if (v < lo[a]) { lo[a] = v; }
          if (v > hi[a]) { hi[a] = v; }
        }
      }
      if (lo[0] === Infinity) { return { min: o.pos.slice(), max: o.pos.slice() }; }
      return { min: lo.map(function (v, a) { return v + o.pos[a]; }), max: hi.map(function (v, a) { return v + o.pos[a]; }) };
    }
    function boxOfAll(list) {
      const out = { min: [Infinity, Infinity, Infinity], max: [-Infinity, -Infinity, -Infinity] };
      list.forEach(function (o) { const b = boxFor(o); for (let a = 0; a < 3; a++) { out.min[a] = Math.min(out.min[a], b.min[a]); out.max[a] = Math.max(out.max[a], b.max[a]); } });
      return out;
    }

    // ---------- Handles ----------
    const marks = HANDLES.map(function (h) {
      const el = document.createElement("div");
      el.className = "c3-handle c3-handle--" + h[0] + (h[0] === "r" ? " c3-axis" + h[1] : "");
      el.title = TITLES[h[0]];
      if (h[0] === "l") {
        el.innerHTML = '<svg viewBox="0 0 16 16"><path d="' + ARROW + '"/></svg>';
      } else if (h[0] === "r") { el.appendChild(document.createElement("b")).textContent = "XYZ"[h[1]]; } else { el.appendChild(document.createElement("span")); }
      el.hidden = true;
      el.addEventListener("pointerdown", function (e) { if (e.button === 0) { grab(e, h); } });
      overlay.appendChild(el);
      return el;
    });
    const tag = document.createElement("div"), band = document.createElement("div");
    tag.className = "c3-tag"; band.className = "c3-band"; tag.hidden = band.hidden = true;
    overlay.append(tag, band);

    function chosenShapes() { const ids = app.selection(); return app.shapes().filter(function (o) { return ids.has(o.id); }); }
    function columns(o) { const R = core.rotation(o.rot); return [0, 1, 2].map(function (j) { return V(R[0][j], R[1][j], R[2][j]); }); }
    function handlePoint(h, o, box, list) {
      const mid = V((box.min[0] + box.max[0]) / 2, (box.min[1] + box.max[1]) / 2, (box.min[2] + box.max[2]) / 2), px = perPixel(mid);
      if (h[0] === "l") { return V(mid.x, mid.y, box.max[2] + 88 * px); }
      if (list.length > 1) { return null; }
      const at = V(o.pos[0], o.pos[1], o.pos[2]), ax = columns(o);
      if (h[0] === "c" || h[0] === "e") { return at.addScaledVector(ax[0], h[1] * o.size[0] / 2).addScaledVector(ax[1], h[2] * o.size[1] / 2).addScaledVector(ax[2], -o.size[2] / 2); }
      if (h[0] === "h") { return at.addScaledVector(ax[2], o.size[2] / 2); }
      if (h[1] === 0) { return V(mid.x, box.max[1] + 30 * px, box.max[2] + 8 * px); }
      if (h[1] === 1) { return V(box.max[0] + 30 * px, mid.y, box.max[2] + 8 * px); }
      return V(box.min[0] - 24 * px, box.min[1] - 24 * px, box.min[2]);
    }
    // Curved arrows: each turn handle has an arrow along the path it will move on. The whole ring shows while it is pointed at or dragged.
    const turns = document.createElementNS("http://www.w3.org/2000/svg", "svg"), HUES = ["#e03131", "#2b8a3e", "#1971c2"];
    turns.setAttribute("class", "c3-turns");
    overlay.prepend(turns);
    let pointed = -1;
    const arcs = [0, 1, 2].map(function (axis) {
      const make = function (cls) { const p = document.createElementNS("http://www.w3.org/2000/svg", "path"); p.setAttribute("class", cls); p.style.setProperty("--hue", HUES[axis]); turns.append(p); return p; };
      const a = { ring: make("c3-ring"), back: make("c3-arc-back"), line: make("c3-arc"), tips: make("c3-arc-tips"), grab: make("c3-arc-grab") }, h = HANDLES[10 + axis];
      const over = function (on) { return function () { pointed = on ? axis : -1; draw(); }; };
      [a.grab, marks[10 + axis]].forEach(function (el) { el.addEventListener("pointerenter", over(true)); el.addEventListener("pointerleave", over(false)); });
      a.grab.addEventListener("pointerdown", function (e) { if (e.button === 0) { grab(e, h); } });
      return a;
    });
    function placeArc(axis, o, p) {
      const a = arcs[axis], all = [a.ring, a.back, a.line, a.tips, a.grab];
      if (!p) { all.forEach(function (el) { el.setAttribute("d", ""); }); return; }
      const n = V(axis === 0 ? 1 : 0, axis === 1 ? 1 : 0, axis === 2 ? 1 : 0), c = V(o.pos[0], o.pos[1], o.pos[2]), r = p.clone().sub(c);
      c.addScaledVector(n, r.dot(n)); r.addScaledVector(n, -r.dot(n));
      const side = n.clone().cross(r), at = function (t) { return toScreen(c.clone().addScaledVector(r, Math.cos(t)).addScaledVector(side, Math.sin(t))); };
      const text = function (from, to, steps) { let d = ""; for (let i = 0; i <= steps; i++) { const s = at(from + (to - from) * i / steps); d += (i ? "L" : "M") + s[0].toFixed(1) + " " + s[1].toFixed(1); } return d; };
      const reach = Math.min(1, 46 * perPixel(p) / Math.max(r.length(), 1e-6));     // about 46 pixels each way
      const ends = [-1, 1].map(function (k) {
        const tip = at(k * reach), from = at(k * reach * 0.8), l = Math.hypot(tip[0] - from[0], tip[1] - from[1]) || 1, x = (tip[0] - from[0]) / l, y = (tip[1] - from[1]) / l;
        return "M" + (tip[0] + x * 9) + " " + (tip[1] + y * 9) + "L" + (tip[0] - x * 4 - y * 8) + " " + (tip[1] - y * 4 + x * 8) + "L" + (tip[0] - x * 4 + y * 8) + " " + (tip[1] - y * 4 - x * 8) + "Z";
      }).join("");
      const line = text(-reach, reach, 16), busy = pointed === axis || (drag && drag.kind === "handle");
      a.ring.setAttribute("d", busy ? text(0, Math.PI * 2, 72) : "");
      a.back.setAttribute("d", line); a.line.setAttribute("d", line); a.grab.setAttribute("d", line); a.tips.setAttribute("d", ends);
    }
    let drag = null;
    function placeHandles() {
      const list = chosenShapes(), hide = !list.length || app.several() || (drag && drag.kind === "place"), box = hide ? null : boxOfAll(list);
      HANDLES.forEach(function (h, i) {
        const p = hide || (drag && drag.kind === "handle" && drag.h !== h) ? null : handlePoint(h, list[0], box, list), el = marks[i];
        const s = p && toScreen(p);
        // Lift and turn handles just outside the picture are kept at its edge, so they can always be reached.
        if (s && (h[0] === "l" || h[0] === "r") && s[0] > -150 && s[0] < width + 150 && s[1] > -150 && s[1] < height + 150) { s[0] = core.clamp(s[0], 16, width - 16); s[1] = core.clamp(s[1], 16, height - 16); }
        el.hidden = !s || s[2] > 1 || s[0] < -20 || s[1] < -20 || s[0] > width + 20 || s[1] > height + 20;
        if (h[0] === "r") { placeArc(h[1], list[0], el.hidden ? null : p); }
        if (!el.hidden) { el.style.transform = "translate(" + s[0].toFixed(1) + "px," + s[1].toFixed(1) + "px)"; }
      });
    }
    function showTag(e, text) {
      const b = frame.getBoundingClientRect();
      tag.textContent = text; tag.hidden = false;
      tag.style.transform = "translate(" + core.clamp(e.clientX - b.left + 16, 4, Math.max(4, b.width - tag.offsetWidth - 4)) + "px," + core.clamp(e.clientY - b.top - 38, 4, b.height - 30) + "px)";
    }
    function snap(v, s) { return s ? Math.round(v / s) * s : v; }
    function mm(v) { return String(Math.round(v * 100) / 100); }

    function grab(e, h) {
      const o = chosenShapes()[0];
      if (!o || drag) { return; }
      e.preventDefault(); e.stopPropagation();
      frame.focus({ preventScroll: true });
      const box = boxOfAll(chosenShapes()), at = handlePoint(h, o, box, chosenShapes()), ax = columns(o);
      drag = { kind: "handle", id: e.pointerId, h: h, o: o, at: at, ax: ax, x: e.clientX, y: e.clientY, start: chosenShapes().map(function (q) { return { o: q, pos: q.pos.slice() }; }),
        size: o.size.slice(), pos: V(o.pos[0], o.pos[1], o.pos[2]), rot: core.rotation(o.rot), moved: false };
      if (h[0] === "c" || h[0] === "e") { drag.off = onPlane(aim(e), ax[2], at); if (drag.off) { drag.off.sub(at); } }
      if (h[0] === "h") { drag.off = alongAxis(aim(e), at, ax[2]); }
      if (h[0] === "l") { drag.off = alongAxis(aim(e), at, V(0, 0, 1)); }
      if (h[0] === "r") {
        drag.axis = V(h[1] === 0 ? 1 : 0, h[1] === 1 ? 1 : 0, h[1] === 2 ? 1 : 0);
        const line = aim(e);
        drag.faceOn = Math.abs(line.direction.dot(drag.axis)) > 0.3;
        if (drag.faceOn) { const p = onPlane(line, drag.axis, drag.pos); drag.from = p ? p.sub(drag.pos) : null; }
        else {                                // the turn is seen from the side: measure along the direction the handle moves
          const side = drag.axis.clone().cross(at.clone().sub(drag.pos)), a = toScreen(at), b = toScreen(at.clone().addScaledVector(side, 0.01));
          drag.dir = [(b[0] - a[0]) * 100, (b[1] - a[1]) * 100];
        }
      }
      resizing = true;
      app.begin();
      listen(true);
    }

    function dragHandle(e) {
      const d = drag, o = d.o, h = d.h, step = app.step(), line = aim(e), low = Math.max(core.MIN, step || 0);
      function fit(v) { return core.clamp(snap(v, step), low, core.LIMIT); }
      if (h[0] === "c" || h[0] === "e") {
        const p = onPlane(line, d.ax[2], d.at);
        if (!p || !d.off) { return; }
        p.sub(d.off).sub(d.pos);
        const size = d.size.slice(), side = [h[1], h[2]], mid = [0, 0, 0];
        for (let i = 0; i < 2; i++) { if (side[i]) { size[i] = fit(side[i] * p.dot(d.ax[i]) + d.size[i] / 2); } }
        if (e.shiftKey && h[0] === "c") { const k = Math.max(size[0] / d.size[0], size[1] / d.size[1]); for (let i = 0; i < 3; i++) { size[i] = core.clamp(d.size[i] * k, core.MIN, core.LIMIT); } }
        for (let i = 0; i < 2; i++) { mid[i] = side[i] * (size[i] - d.size[i]) / 2; }
        mid[2] = (size[2] - d.size[2]) / 2;
        shape(size, mid);
        showTag(e, h[0] === "c" ? mm(size[0]) + " × " + mm(size[1]) + " mm" : mm(size[h[1] ? 0 : 1]) + " mm");
      } else if (h[0] === "h") {
        const t = alongAxis(line, d.at, d.ax[2]);
        if (t === null || d.off === null) { return; }
        const v = fit(d.size[2] + t - d.off);
        shape([d.size[0], d.size[1], v], [0, 0, (v - d.size[2]) / 2]);
        showTag(e, mm(v) + " mm high");
      } else if (h[0] === "l") {
        const t = alongAxis(line, d.at, V(0, 0, 1));
        if (t === null || d.off === null) { return; }
        const v = snap(t - d.off, step);
        d.start.forEach(function (s) { s.o.pos[2] = core.clamp(s.pos[2] + v, -core.LIMIT, core.LIMIT); });
        app.live();
        showTag(e, mm(boxOfAll(chosenShapes()).min[2]) + " mm above the base");
      } else {
        let a = 0;
        if (d.faceOn) {
          const p = onPlane(line, d.axis, d.pos);
          if (!p || !d.from) { return; }
          p.sub(d.pos);
          a = Math.atan2(d.from.clone().cross(p).dot(d.axis), d.from.dot(p));
        } else {
          const l = d.dir[0] * d.dir[0] + d.dir[1] * d.dir[1];
          a = l > 1 ? ((e.clientX - d.x) * d.dir[0] + (e.clientY - d.y) * d.dir[1]) / l : 0;
        }
        const deg = snap(a * 180 / Math.PI, e.shiftKey ? 1 : 15);
        const turn = core.rotation([0, 1, 2].map(function (i) { return i === h[1] ? deg : 0; }));
        o.rot = core.angles(core.mul(turn, d.rot));
        app.live();
        showTag(e, Math.round(deg) + "°");
      }
      function shape(size, mid) {
        const p = d.pos.clone();
        for (let i = 0; i < 3; i++) { p.addScaledVector(d.ax[i], mid[i]); }
        o.size = size; o.pos = [core.tidy(p.x), core.tidy(p.y), core.tidy(p.z)];
        app.live();
      }
    }

    // ---------- Free drawing: lines are drawn on the base plate and shown on top of the picture until Done is pressed ----------
    let pen = null;                           // { fill, width, strokes: [[x, y], ...] in mm, now: the line being drawn }
    const NS = "http://www.w3.org/2000/svg", ink = document.createElementNS(NS, "svg");
    ink.setAttribute("class", "c3-ink");
    overlay.prepend(ink);
    function paintInk() {
      const all = pen ? pen.strokes.concat(pen.now ? [pen.now] : []) : [];
      while (ink.childNodes.length > all.length) { ink.lastChild.remove(); }
      while (ink.childNodes.length < all.length) { ink.append(document.createElementNS(NS, "path")); }
      all.forEach(function (s, i) {
        const path = ink.childNodes[i], pts = s.map(function (p) { const q = toScreen(V(p[0], p[1], 0)); return q[0].toFixed(1) + " " + q[1].toFixed(1); });
        path.setAttribute("d", "M" + pts.join("L") + (pts.length === 1 ? "L" + pts[0] : "") + (pen.fill ? "Z" : ""));
        path.setAttribute("class", pen.fill ? "c3-ink-fill" : "c3-ink-line");
        path.style.strokeWidth = pen.fill ? "" : Math.max(1.5, pen.width / perPixel(V(s[0][0], s[0][1], 0))) + "px";
      });
    }
    function penPoint(e) {
      const p = onPlane(aim(e), V(0, 0, 1), V(0, 0, 0));
      return p && Math.abs(p.x) <= core.LIMIT / 2 && Math.abs(p.y) <= core.LIMIT / 2 ? [p.x, p.y] : null;
    }
    function tidyLine(list) {                 // takes out the shake of the hand, then the points that are not needed
      let s = list;
      for (let n = 0; n < 2; n++) { s = s.map(function (p, i) { return i && i < s.length - 1 ? [(s[i - 1][0] + 2 * p[0] + s[i + 1][0]) / 4, (s[i - 1][1] + 2 * p[1] + s[i + 1][1]) / 4] : p; }); }
      const slack = perPixel() * 0.4, keep = new Set([0, s.length - 1]), todo = [[0, s.length - 1]];
      while (todo.length) {
        const r = todo.pop(), a = s[r[0]], b = s[r[1]], dx = b[0] - a[0], dy = b[1] - a[1], l = dx * dx + dy * dy;
        let far = slack, at = -1;
        for (let i = r[0] + 1; i < r[1]; i++) {
          const t = l ? core.clamp(((s[i][0] - a[0]) * dx + (s[i][1] - a[1]) * dy) / l, 0, 1) : 0, d = Math.hypot(s[i][0] - a[0] - t * dx, s[i][1] - a[1] - t * dy);
          if (d > far) { far = d; at = i; }
        }
        if (at > 0) { keep.add(at); todo.push([r[0], at], [at, r[1]]); }
      }
      return s.filter(function (p, i) { return keep.has(i); });
    }

    // ---------- Moving shapes, turning the view ----------
    const fingers = new Map();
    let pinch = null;
    function hit(e) {
      aim(e);
      const meshes = [];
      shown.forEach(function (s) { if (s.mesh) { meshes.push(s.mesh); } });
      return ray.intersectObjects(meshes, false)[0] || null;
    }
    let quiet = 0;                            // no right-click menu over the view, or just after a drag that ended outside it
    window.addEventListener("contextmenu", function (e) { if (drag || frame.contains(e.target) || Date.now() - quiet < 200) { e.preventDefault(); } });
    canvas.addEventListener("pointerdown", function (e) {
      e.preventDefault();
      frame.focus({ preventScroll: true });
      if (e.pointerType === "touch") {
        fingers.set(e.pointerId, [e.clientX, e.clientY]);
        if (fingers.size === 2) { finish(null, true); pinch = spread(); listen(true); return; }
        if (fingers.size > 2) { return; }
      }
      if (drag) { return; }
      if (pen && e.button === 0) {
        const p = penPoint(e);
        if (!p) { return; }
        pen.now = [p];
        drag = { kind: "pen", id: e.pointerId, lastX: e.clientX, lastY: e.clientY };
        listen(true); draw();
        return;
      }
      const free = e.button !== 0, found = free || app.still ? null : hit(e), several = app.several(), touch = e.pointerType === "touch";
      // Select several: a drag that starts on a selected shape moves the selection, any other drag draws a box, with a finger too.
      const boxing = several ? !found || !app.selection().has(found.object.userData.id) : !found && e.pointerType === "mouse" && !app.still;
      drag = { kind: "wait", id: e.pointerId, x: e.clientX, y: e.clientY, lastX: e.clientX, lastY: e.clientY, hit: found, add: e.shiftKey || e.ctrlKey || e.metaKey,
        then: free ? (e.button === 1 || e.shiftKey ? "pan" : "orbit") : boxing ? "band" : found ? "move" : "orbit" };   // left button selects, right button turns the view; a finger turns it
      if (touch && found && !several) {     // a finger held still on a shape turns on Select several
        const mine = drag;
        setTimeout(function () { if (drag === mine && mine.kind === "wait") { mine.kind = "held"; app.held(found.object.userData.id); } }, 500);
      }
      listen(true);
    });
    function spread() {
      const p = Array.from(fingers.values());
      return { gap: Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]) || 1, x: (p[0][0] + p[1][0]) / 2, y: (p[0][1] + p[1][1]) / 2 };
    }
    function pan(dx, dy) {
      const k = perPixel(), right = V(1, 0, 0).applyQuaternion(camera.quaternion), up = V(0, 1, 0).applyQuaternion(camera.quaternion);
      cam.target.addScaledVector(right, -dx * k).addScaledVector(up, dy * k);
      draw();
    }
    function startMove(point) {               // the shapes slide over a flat sheet at the height where they were picked up
      drag.kind = "move";
      drag.start = chosenShapes().map(function (o) { return { o: o, pos: o.pos.slice() }; });
      drag.at = point;
      const look = camera.getWorldDirection(V(0, 0, 0));
      drag.normal = Math.abs(look.z) > 0.2 ? V(0, 0, 1) : V(look.x, look.y, 0).normalize();   // seen from the side: move left, right, up and down
      app.begin();
    }
    function onMove(e) {
      if (fingers.has(e.pointerId)) { fingers.set(e.pointerId, [e.clientX, e.clientY]); }
      if (pinch) {
        if (fingers.size < 2) { return; }
        const now = spread();
        cam.far *= pinch.gap / now.gap;
        pan(now.x - pinch.x, now.y - pinch.y);
        pinch = now;
        return;
      }
      if (!drag || drag.id !== e.pointerId) { return; }
      const d = drag;
      if ((e.buttons & 3) === 3 && ["wait", "band", "orbit", "pen"].indexOf(d.kind) >= 0) {   // left and right together: slide the view
        d.kind = "pan"; d.lastX = e.clientX; d.lastY = e.clientY;
        band.hidden = tag.hidden = true;
        if (pen) { pen.now = null; }
        if (marked.size) { marked.clear(); sync(); }
        return;
      }
      if (d.kind === "handle") { d.moved = true; dragHandle(e); return; }
      if (d.kind === "pen") {
        const p = penPoint(e);
        if (p && Math.hypot(e.clientX - d.lastX, e.clientY - d.lastY) >= 2) { pen.now.push(p); d.lastX = e.clientX; d.lastY = e.clientY; draw(); }
        return;
      }
      if (d.kind === "wait") {
        if (Math.hypot(e.clientX - d.x, e.clientY - d.y) < (e.pointerType === "touch" ? 8 : 4)) { return; }
        if (d.then === "move") {
          if (!app.selection().has(d.hit.object.userData.id)) { app.pick(d.hit.object.userData.id, d.add); }
          startMove(d.hit.point.clone());
        } else { d.kind = d.then; }
      }
      if (d.kind === "orbit") {
        cam.turn -= (e.clientX - d.lastX) * 0.008; cam.tilt -= (e.clientY - d.lastY) * 0.008;
        draw();
      } else if (d.kind === "pan") { pan(e.clientX - d.lastX, e.clientY - d.lastY); }
      else if (d.kind === "band") {
        const b = frame.getBoundingClientRect();
        band.hidden = false;
        band.style.cssText = "left:" + (Math.min(d.x, e.clientX) - b.left) + "px;top:" + (Math.min(d.y, e.clientY) - b.top) + "px;width:" + Math.abs(e.clientX - d.x) + "px;height:" + Math.abs(e.clientY - d.y) + "px";
        const now = inBand(d, e);          // outline the shapes straight away, before the button is released
        if (now.length !== marked.size || now.some(function (id) { return !marked.has(id); })) { marked.clear(); now.forEach(function (id) { marked.add(id); }); sync(); }
        showTag(e, now.length === 1 ? "1 shape" : now.length + " shapes");
      } else if (d.kind === "move") {
        const p = onPlane(aim(e), d.normal, d.at);
        if (p) {
          const step = app.step(), by = [p.x - d.at.x, p.y - d.at.y, p.z - d.at.z].map(function (v) { return snap(v, step); });
          d.start.forEach(function (s) { s.o.pos = s.pos.map(function (v, i) { return core.tidy(core.clamp(v + by[i], -core.LIMIT, core.LIMIT)); }); });
          app.live();
          const b = boxOfAll(chosenShapes());
          showTag(e, d.normal.z ? "x " + mm((b.min[0] + b.max[0]) / 2) + ", y " + mm((b.min[1] + b.max[1]) / 2) : mm(b.min[2]) + " mm above the base");
        }
      }
      d.lastX = e.clientX; d.lastY = e.clientY;
    }
    function inBand(d, e) {                   // shapes whose middle is inside the box
      const b = frame.getBoundingClientRect(), x = [d.x - b.left, e.clientX - b.left].sort(function (p, q) { return p - q; }), y = [d.y - b.top, e.clientY - b.top].sort(function (p, q) { return p - q; });
      return app.shapes().filter(function (o) { const s = toScreen(V(o.pos[0], o.pos[1], o.pos[2])); return s[0] >= x[0] && s[0] <= x[1] && s[1] >= y[0] && s[1] <= y[1]; }).map(function (o) { return o.id; });
    }
    function finish(e, cancelled) {
      const d = drag;
      if (!d) { return; }
      drag = null; resizing = false; quiet = Date.now();
      tag.hidden = band.hidden = true;
      if (marked.size) { marked.clear(); sync(); }
      if (d.kind === "pen") {
        const line = pen.now;
        pen.now = null;
        if (!cancelled && (!pen.fill || line.length > 3)) { pen.strokes.push(line.length > 1 ? tidyLine(line) : [line[0], line[0]]); }
        app.drawn();
      }
      if (d.kind === "handle" || d.kind === "move") { app.end(); }
      else if (d.kind === "wait" && !cancelled && d.then !== "pan") { if (d.hit || d.then === "orbit" || d.then === "band") { app.pick(d.hit ? d.hit.object.userData.id : null, d.add); } }
      else if (d.kind === "band" && e) {
        app.pickMany(inBand(d, e), d.add);
      }
      draw();
    }
    function onUp(e) {
      fingers.delete(e.pointerId);
      if (pinch) { if (!fingers.size) { pinch = null; listen(false); } return; }
      if (drag && drag.id === e.pointerId) { finish(e, e.type === "pointercancel"); listen(false); }
    }
    function listen(on) {
      const f = on ? "addEventListener" : "removeEventListener";
      window[f]("pointermove", onMove); window[f]("pointerup", onUp); window[f]("pointercancel", onUp);
    }
    // The wheel zooms only after the view has been clicked, so scrolling down the page never gets stuck on it.
    frame.addEventListener("wheel", function (e) {
      if (!frame.contains(document.activeElement)) { app.say("Click the 3D view first, then use the mouse wheel to zoom."); return; }
      e.preventDefault();
      cam.far *= Math.exp(core.clamp(e.deltaY * (e.deltaMode ? 30 : 1), -120, 120) * 0.0015);
      draw();
    }, { passive: false });

    new MutationObserver(function () { setPlate(plateSize); sync(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

    // ---------- Pictures for the shape buttons ----------
    function pictures(types) {
      const out = {}, stage = new THREE.Scene(), eye = new THREE.PerspectiveCamera(28, 1, 1, 500), light = new THREE.DirectionalLight(0xffffff, 2.2), ratio = renderer.getPixelRatio();
      const above = new THREE.HemisphereLight(0xffffff, 0x5d6675, 2.3);
      above.position.set(0, 0, 1);
      stage.add(above, light);
      light.position.set(-3, -6, 7);
      eye.up.set(0, 0, 1);
      renderer.setPixelRatio(1); renderer.setSize(112, 112, false);
      types.forEach(function (type) {
        const o = core.create(type, type === "text" ? { text: "Ab" } : null), data = core.screenMesh(o), mesh = solid(data, false), big = Math.hypot(o.size[0], o.size[1], o.size[2]);
        const edges = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, 32), new THREE.LineBasicMaterial({ color: 0x10151d, transparent: true, opacity: 0.45 }));
        stage.add(mesh, edges);
        eye.position.set(-0.75, -1.7, 1.35);
        if (type === "text" || core.ART[type]) { eye.position.set(-0.25, -1.5, 1.9); }
        eye.position.setLength(big * 2.15);
        eye.lookAt(0, 0, 0);
        renderer.render(stage, eye);
        out[type] = canvas.toDataURL();
        stage.remove(mesh, edges);
        [mesh, edges].forEach(function (m) { m.geometry.dispose(); m.material.dispose(); });
      });
      renderer.setPixelRatio(ratio);
      width = height = 0;
      resize();
      return out;
    }

    const VIEWS = { home: [HOME.turn, HOME.tilt], top: [-Math.PI / 2, 0.001], bottom: [-Math.PI / 2, Math.PI], front: [-Math.PI / 2, Math.PI / 2], back: [Math.PI / 2, Math.PI / 2], left: [Math.PI, Math.PI / 2], right: [0, Math.PI / 2] };
    function reveal(o) {                      // zooms out to show everything when a new shape is outside the picture
      const b = boxFor(o);
      camera.updateMatrixWorld();
      const out = [0, 1, 2, 3, 4, 5, 6, 7].some(function (i) {
        const s = toScreen(V(i & 1 ? b.max[0] : b.min[0], i & 2 ? b.max[1] : b.min[1], i & 4 ? b.max[2] : b.min[2]));
        return s[0] < 0 || s[1] < 0 || s[0] > width || s[1] > height;
      });
      if (out) { fit(app.shapes()); }
    }
    function fit(these) {
      const list = these || (chosenShapes().length ? chosenShapes() : app.shapes());
      if (!list.length) { cam.target.set(0, 0, 8); cam.far = 170; draw(); return; }
      const b = boxOfAll(list), r = Math.hypot(b.max[0] - b.min[0], b.max[1] - b.min[1], b.max[2] - b.min[2]) / 2;
      cam.target.set((b.min[0] + b.max[0]) / 2, (b.min[1] + b.max[1]) / 2, (b.min[2] + b.max[2]) / 2);
      cam.far = Math.max(40, r * 1.25 / Math.sin(camera.fov * Math.PI / 360) / Math.min(1, camera.aspect));
      draw();
    }
    canvas.addEventListener("webglcontextlost", function (e) { e.preventDefault(); app.say("The 3D view stopped for a moment. Your shapes are safe: press Save if it does not come back."); });
    canvas.addEventListener("webglcontextrestored", draw);

    return { sync: sync,
      pen: function () { return pen; },
      startPen: function (fill, width) { pen = { fill: fill, width: width, strokes: [], now: null }; frame.classList.add("c3-drawing"); draw(); },
      stopPen: function () { pen = null; frame.classList.remove("c3-drawing"); draw(); }, draw: draw, resize: resize, setPlate: setPlate, pictures: pictures, fit: function () { fit(); }, reveal: reveal, box: boxFor, boxOfAll: boxOfAll,
      look: function (name) { cam.turn = VIEWS[name][0]; cam.tilt = VIEWS[name][1]; draw(); },
      zoom: function (k) { cam.far *= k; draw(); },
      inside: function (e) { const b = canvas.getBoundingClientRect(); return e.clientX >= b.left && e.clientX <= b.right && e.clientY >= b.top && e.clientY <= b.bottom; },
      ground: function (e) { const p = onPlane(aim(e), V(0, 0, 1), V(0, 0, 0)); return p ? [p.x, p.y] : [0, 0]; },
      carry: function (e, o) {                // carry on with a drag that began on a shape button
        drag = { kind: "wait", id: e.pointerId, x: e.clientX, y: e.clientY, lastX: e.clientX, lastY: e.clientY };
        startMove(V(o.pos[0], o.pos[1], 0));
        listen(true);
      } };
  };
}());
