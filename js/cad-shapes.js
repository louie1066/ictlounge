/* 3D CAD Designer, part 1: the shapes (tools/3d-designer.html). No page code here.
   Every shape is a plain object that can be saved as JSON:
     { id, name, type, params, size: [width, depth, height] in mm, pos: [x, y, z] of its centre, rot: [x, y, z] in degrees,
       flip: [1 or -1, ...], hole: true or false, color: "#rrggbb" (or null for a group that keeps the colours of its parts),
       children: [...] (groups only), bsize and base (only on shapes that came out of a stretched group) }
   The solid geometry (joining shapes and cutting holes) is done by the Manifold library (js/vendor/manifold), which always gives
   a closed, watertight shape. That is what a 3D printer needs.
   window.CadShapes(manifold) returns the functions used by js/cad-designer.js. x goes right, y goes back and z goes up. */
(function () {
  "use strict";

  const RAD = Math.PI / 180;
  const LIMIT = 2000;          // largest size and position in mm
  const MIN = 0.1;             // smallest size in mm
  const MAX_SHAPES = 400;      // in one design, counting the shapes inside groups

  // params: [key, label, smallest, largest, step, unit]
  const TYPES = {
    box: { label: "Box", color: "#e03131", size: [20, 20, 20], params: { round: 0 },
      fields: [["round", "Rounded edges", 0, 100, 0.5, "mm"]] },
    cylinder: { label: "Cylinder", color: "#f08c00", size: [20, 20, 20], params: { sides: 64 },
      fields: [["sides", "Sides", 3, 128, 1, ""]] },
    sphere: { label: "Sphere", color: "#1c7ed6", size: [20, 20, 20], params: {}, fields: [] },
    cone: { label: "Cone", color: "#7048e8", size: [20, 20, 20], params: { top: 0, sides: 64 },
      fields: [["top", "Width of the top", 0, 100, 5, "%"], ["sides", "Sides", 3, 128, 1, ""]] },
    pyramid: { label: "Pyramid", color: "#f5c211", size: [20, 20, 20], params: { sides: 4 },
      fields: [["sides", "Sides", 3, 12, 1, ""]] },
    roof: { label: "Roof", color: "#2f9e44", size: [20, 20, 15], params: {}, fields: [] },
    wedge: { label: "Wedge", color: "#0c8599", size: [20, 20, 20], params: {}, fields: [] },
    dome: { label: "Half ball", color: "#d6336c", size: [20, 20, 10], params: {}, fields: [] },
    torus: { label: "Ring", color: "#1c7ed6", size: [30, 30, 8], params: { thick: 8 },
      fields: [["thick", "Ring thickness", 0.2, 500, 0.5, "mm"]] },
    tube: { label: "Tube", color: "#f08c00", size: [20, 20, 20], params: { wall: 3, sides: 64 },
      fields: [["wall", "Wall thickness", 0.2, 500, 0.5, "mm"], ["sides", "Sides", 3, 128, 1, ""]] },
    polygon: { label: "Hexagon", color: "#0c8599", size: [20, 20, 10], params: { sides: 6 }, natural: true,
      fields: [["sides", "Sides", 3, 12, 1, ""]] },
    star: { label: "Star", color: "#f5c211", size: [25, 25, 5], params: { points: 5, inner: 45 }, natural: true,
      fields: [["points", "Points", 3, 24, 1, ""], ["inner", "Inner size", 10, 95, 5, "%"]] },
    heart: { label: "Heart", color: "#e03131", size: [25, 25, 5], params: {}, natural: true, fields: [] },
    sketch: { label: "Drawing", color: "#7048e8", size: [10, 10, 3], natural: true, unlisted: true, params: { strokes: [], fill: true, width: 3 },
      fields: [["width", "Line thickness", 0.4, 50, 0.1, "mm"]] },
    mesh: { label: "STL model", color: "#0c8599", size: [20, 20, 20], unlisted: true, params: { mesh: "" }, fields: [] },
    text: { label: "Text", color: "#e03131", size: [10, 10, 3], natural: true, fields: [],
      params: { text: "Text", font: "sans", bold: true, italic: false, underline: false, align: "center", spacing: 0, line: 100 } }
  };
  const ART = window.CadArt || {};         // the flat pictures (js/cad-art.js)
  const MAX_STROKES = 80, MAX_POINTS = 5000;   // in one drawing
  const MAX_TRIANGLES = 200000;            // in one opened STL file
  const FONTS = { sans: "Plain", serif: "Book", rounded: "Rounded", script: "Handwriting", stencil: "Stencil", pixel: "Pixel" };
  const BOLD_FILES = { sans: true, serif: true, rounded: true };   // the other fonts are thickened instead
  const MAX_TEXT = 200;

  // ---------- 3 x 3 matrices, written as [row][column] ----------
  function mul(a, b) { return a.map(function (row) { return [0, 1, 2].map(function (c) { return row[0] * b[0][c] + row[1] * b[1][c] + row[2] * b[2][c]; }); }); }
  function diag(v) { return [[v[0], 0, 0], [0, v[1], 0], [0, 0, v[2]]]; }
  function apply(m, v) { return m.map(function (row) { return row[0] * v[0] + row[1] * v[1] + row[2] * v[2]; }); }
  function det(m) {
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  }
  // Turn about x first, then y, then z.
  function rotation(rot) {
    const c = rot.map(function (d) { return Math.cos(d * RAD); }), s = rot.map(function (d) { return Math.sin(d * RAD); });
    return [
      [c[2] * c[1], c[2] * s[1] * s[0] - s[2] * c[0], c[2] * s[1] * c[0] + s[2] * s[0]],
      [s[2] * c[1], s[2] * s[1] * s[0] + c[2] * c[0], s[2] * s[1] * c[0] - c[2] * s[0]],
      [-s[1], c[1] * s[0], c[1] * c[0]]];
  }
  function tidy(n) { const r = Math.round(n * 1e4) / 1e4; return r === 0 ? 0 : r; }
  function angles(m) {
    let x, y, z;
    if (Math.abs(m[2][0]) < 0.9999995) {
      y = -Math.asin(m[2][0]); x = Math.atan2(m[2][1], m[2][2]); z = Math.atan2(m[1][0], m[0][0]);
    } else {
      y = m[2][0] < 0 ? Math.PI / 2 : -Math.PI / 2; z = 0;
      x = m[2][0] < 0 ? Math.atan2(m[0][1], m[1][1]) : Math.atan2(-m[0][1], m[1][1]);
    }
    return [x, y, z].map(function (r) { return tidy(r / RAD); });
  }
  function mat4(m, t) { return [m[0][0], m[1][0], m[2][0], 0, m[0][1], m[1][1], m[2][1], 0, m[0][2], m[1][2], m[2][2], 0, t[0], t[1], t[2], 1]; }

  // ---------- Letter outlines ----------
  const fonts = {};            // font file name -> data
  function fontFile(p) { return p.font + (p.bold && BOLD_FILES[p.font] ? "-bold" : ""); }

  function outline(path, dx, dy) {          // an outline string as lists of points; curves become short lines
    const rings = [];
    let ring = null, x = 0, y = 0;
    (path.match(/[MLQCZ][^MLQCZ]*/g) || []).forEach(function (part) {
      const n = part.slice(1).split(" ").map(Number), k = part[0];
      if (k === "Z") { ring = null; return; }
      if (k === "M") { ring = []; rings.push(ring); ring.push([n[0] + dx, n[1] + dy]); }
      if (k === "L") { ring.push([n[0] + dx, n[1] + dy]); }
      if (k === "Q") {
        for (let i = 1; i <= 6; i++) { const t = i / 6, u = 1 - t; ring.push([u * u * x + 2 * u * t * n[0] + t * t * n[2] + dx, u * u * y + 2 * u * t * n[1] + t * t * n[3] + dy]); }
      }
      if (k === "C") {
        for (let i = 1; i <= 8; i++) {
          const t = i / 8, u = 1 - t;
          ring.push([u * u * u * x + 3 * u * u * t * n[0] + 3 * u * t * t * n[2] + t * t * t * n[4] + dx, u * u * u * y + 3 * u * u * t * n[1] + 3 * u * t * t * n[3] + t * t * t * n[5] + dy]);
        }
      }
      x = n[n.length - 2]; y = n[n.length - 1];
    });
    return rings.filter(function (r) { return r.length > 2; });
  }

  window.CadShapes = function (lib) {
    const Manifold = lib.Manifold, CrossSection = lib.CrossSection;

    // Manifold objects live in WebAssembly memory and must be freed by hand. T() marks one as temporary; scope() frees them all.
    let bin = null;
    function T(m) { bin.push(m); return m; }
    function scope(work) {
      const outer = bin;
      bin = [];
      try { return work(); } finally { bin.forEach(function (m) { m.delete(); }); bin = outer; if (!outer) { trim(); } }
    }
    const cache = new Map();   // shape description -> its parts, so moving or turning a shape never rebuilds it
    function trim() {
      while (cache.size > 80) {
        const key = cache.keys().next().value;
        cache.get(key).forEach(function (p) { p.m.delete(); });
        cache.delete(key);
      }
    }
    function cached(key, make) {
      let hit = cache.get(key);
      if (hit) { cache.delete(key); } else { hit = make(); }
      cache.set(key, hit);
      return hit;
    }

    // ---------- Shapes from STL files ----------
    // The triangles are kept here, not in the design itself, so undo stays quick. A design only holds the name of its mesh.
    const meshes = {};                     // name -> { pos: Float32Array, tri: Uint32Array }
    function solidFrom(d) { return new Manifold(new lib.Mesh({ numProp: 3, vertProperties: d.pos, triVerts: d.tri })); }
    function keepMesh(solid) {
      const m = solid.getMesh(), name = "m" + Math.random().toString(36).slice(2, 10);
      meshes[name] = { pos: positions(m).slice(), tri: m.triVerts.slice() };
      return name;
    }
    function stlCorners(buffer) {          // 9 numbers for each triangle, from a binary or a text STL file
      const view = new DataView(buffer), n = buffer.byteLength > 84 ? view.getUint32(80, true) : 0;
      if (n && 84 + n * 50 <= buffer.byteLength && buffer.byteLength < 84 + n * 50 + 1024) {
        if (n > MAX_TRIANGLES) { throw new Error("big"); }
        const out = new Float32Array(n * 9);
        for (let t = 0; t < n; t++) { for (let i = 0; i < 9; i++) { out[t * 9 + i] = view.getFloat32(96 + t * 50 + i * 4, true); } }
        return out;
      }
      const text = new TextDecoder().decode(buffer);
      if (!/^\s*solid/i.test(text)) { throw new Error("file"); }
      const nums = [], find = /vertex\s+(\S+)\s+(\S+)\s+(\S+)/gi;
      for (let m = find.exec(text); m; m = find.exec(text)) { nums.push(Number(m[1]), Number(m[2]), Number(m[3])); if (nums.length > MAX_TRIANGLES * 9) { throw new Error("big"); } }
      return new Float32Array(nums.slice(0, nums.length - nums.length % 9));
    }
    function weld(corners, grid) {         // STL repeats every corner; corners in the same place become one point
      const seen = new Map(), pos = [], ids = new Uint32Array(corners.length / 3), tri = [];
      for (let i = 0; i < ids.length; i++) {
        const x = corners[i * 3], y = corners[i * 3 + 1], z = corners[i * 3 + 2], key = Math.round(x / grid) + "," + Math.round(y / grid) + "," + Math.round(z / grid);
        let id = seen.get(key);
        if (id === undefined) { id = pos.length / 3; seen.set(key, id); pos.push(x, y, z); }
        ids[i] = id;
      }
      for (let t = 0; t < ids.length; t += 3) { if (ids[t] !== ids[t + 1] && ids[t + 1] !== ids[t + 2] && ids[t] !== ids[t + 2]) { tri.push(ids[t], ids[t + 1], ids[t + 2]); } }
      return { pos: pos, tri: tri };
    }
    function fillGaps(d) {                 // closes each hole in the surface with a fan of triangles
      const open = new Map(), count = d.pos.length / 3;
      for (let t = 0; t < d.tri.length; t += 3) {
        for (let k = 0; k < 3; k++) {
          const a = d.tri[t + k], b = d.tri[t + (k + 1) % 3];
          if (open.has(b * count + a)) { open.delete(b * count + a); } else if (open.has(a * count + b)) { return null; } else { open.set(a * count + b, [a, b]); }
        }
      }
      const next = new Map(), pos = d.pos.slice(), tri = d.tri.slice();
      for (const e of open.values()) { if (next.has(e[0])) { return null; } next.set(e[0], e[1]); }
      while (next.size) {
        const first = next.keys().next().value, loop = [];
        let at = first;
        while (next.has(at)) { loop.push(at); const to = next.get(at); next.delete(at); at = to; }
        if (at !== first || loop.length < 3) { return null; }
        const mid = pos.length / 3;
        for (let k = 0; k < 3; k++) { pos.push(loop.reduce(function (n, v) { return n + pos[v * 3 + k]; }, 0) / loop.length); }
        loop.forEach(function (v, i) { tri.push(loop[(i + 1) % loop.length], v, mid); });
      }
      return open.size ? { pos: pos, tri: tri } : null;
    }
    function openStl(buffer, name) {       // { shape, filled: true when gaps were closed }. Throws "file", "big", "size" or "gaps".
      const corners = stlCorners(buffer), lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
      if (!corners.length) { throw new Error("file"); }
      for (let i = 0; i < corners.length; i++) {
        if (!isFinite(corners[i])) { throw new Error("file"); }
        lo[i % 3] = Math.min(lo[i % 3], corners[i]); hi[i % 3] = Math.max(hi[i % 3], corners[i]);
      }
      const span = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]);
      if (span > LIMIT || span < MIN) { throw new Error("size"); }
      for (let i = 0; i < corners.length; i++) { corners[i] -= (lo[i % 3] + hi[i % 3]) / 2; }   // near 0, where numbers are most exact
      return scope(function () {
        const attempt = function (d) {
          try { const m = T(solidFrom({ pos: new Float32Array(d.pos), tri: new Uint32Array(d.tri) })); return m.status() === "NoError" && !m.isEmpty() && Math.abs(m.volume()) > 1e-6 ? m : null; } catch (e) { return null; }
        };
        let solid = null, filled = false;
        for (const grid of [span * 1e-7, span * 1e-5, span * 1e-4]) {
          const d = weld(corners, grid);
          solid = attempt(d);
          if (!solid) { const f = fillGaps(d); solid = f && attempt(f); filled = !!solid; }
          if (solid) { break; }
        }
        if (!solid) { throw new Error("gaps"); }
        if (solid.volume() < 0) {          // the surface was inside out
          const m = solid.getMesh(), tri = m.triVerts.slice();
          for (let t = 0; t < tri.length; t += 3) { const a = tri[t]; tri[t] = tri[t + 1]; tri[t + 1] = a; }
          solid = attempt({ pos: positions(m), tri: tri });
          if (!solid) { throw new Error("gaps"); }
        }
        const b = solid.boundingBox(), size = [0, 1, 2].map(function (i) { return Math.max(b.max[i] - b.min[i], 1e-3); });
        return { filled: filled, shape: { id: newId(), name: name, type: "mesh", params: { mesh: keepMesh(solid) }, size: size, pos: [0, 0, size[2] / 2], rot: [0, 0, 0], flip: [1, 1, 1], hole: false, color: TYPES.mesh.color } };
      });
    }
    // Saving: the meshes a design uses, as text. Opening: put them back under new names and return { old name: new name }.
    function pack(array) { const b = new Uint8Array(array.buffer, array.byteOffset, array.byteLength); let s = ""; for (let i = 0; i < b.length; i += 32768) { s += String.fromCharCode.apply(null, b.subarray(i, i + 32768)); } return btoa(s); }
    function unpack(text) { const s = atob(text), b = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) { b[i] = s.charCodeAt(i); } if (b.length % 12) { throw new Error("file"); } return b.buffer; }
    function saveMeshes(list) {
      const out = {};
      (function walk(items) { items.forEach(function (o) { if (o.children) { walk(o.children); } if (o.type === "mesh") { const d = meshes[o.params.mesh]; out[o.params.mesh] = { pos: pack(d.pos), tri: pack(d.tri) }; } }); }(list));
      return out;
    }
    function loadMeshes(saved) {
      const names = new Map();
      Object.keys(saved && typeof saved === "object" ? saved : {}).slice(0, MAX_SHAPES).forEach(function (old) {
        const d = { pos: new Float32Array(unpack(String(saved[old].pos))), tri: new Uint32Array(unpack(String(saved[old].tri))) };
        if (d.tri.length > MAX_TRIANGLES * 6 || d.tri.some(function (v) { return v >= d.pos.length / 3; }) || d.pos.some(function (v) { return !isFinite(v); })) { throw new Error("file"); }
        names.set(old, scope(function () { return keepMesh(T(solidFrom(d))); }));
      });
      return names;
    }

    // ---------- Basic shapes ----------
    function ringPoints(sides, radius) {   // the first side faces the front
      const list = [], start = -Math.PI / 2 + Math.PI / sides;
      for (let i = 0; i < sides; i++) { const a = start + 2 * Math.PI * i / sides; list.push([radius * Math.cos(a), radius * Math.sin(a)]); }
      return list;
    }
    function flat(points) { return T(CrossSection.nonZero([points])); }

    function textSection(p) {
      const data = fonts[fontFile(p)], back = fonts.sans;
      if (!data) { throw new Error("font"); }
      const rows = p.text.split("\n").map(function (row) {
        const rings = [], bars = [];
        let x = 0;
        Array.from(row).forEach(function (ch) {
          const own = data.g[ch], g = own || (back && back.g[ch]);
          if (!g) { return; }
          const k = own ? 1 : data.cap / back.cap;
          outline(g[1], 0, 0).forEach(function (r) { rings.push(r.map(function (q) { return [q[0] * k + x, q[1] * k]; })); });
          x += g[0] * k + p.spacing / 100 * data.cap;
        });
        x -= p.spacing / 100 * data.cap;
        if (p.underline && row.trim()) { bars.push([[0, -0.32 * data.cap], [x, -0.32 * data.cap], [x, -0.2 * data.cap], [0, -0.2 * data.cap]]); }
        return { rings: rings.concat(bars), width: x };
      });
      const wide = Math.max.apply(null, rows.map(function (r) { return r.width; })), all = [];
      rows.forEach(function (r, i) {
        const dx = p.align === "left" ? 0 : (wide - r.width) / (p.align === "right" ? 1 : 2), dy = -i * data.line * p.line / 100;
        r.rings.forEach(function (q) { all.push(q.map(function (v) { return [(v[0] + dx) / data.cap, (v[1] + dy) / data.cap]; })); });
      });
      let s = T(CrossSection.nonZero(all));
      if (p.bold && !BOLD_FILES[p.font]) { s = T(s.offset(0.035, "Miter")); }
      if (p.italic) { s = T(s.transform([1, 0, 0, 0.21, 1, 0, 0, 0, 1])); }
      // Pixel letters touch only at their corners, and tails can just touch an underline, so these are made a hair wider to join up.
      // Tiny edges are removed from every font.
      if (p.font === "pixel" || p.underline) { s = T(s.offset(0.004, "Miter")); }
      return T(s.simplify(0.001));
    }

    function profile(type, p) {            // the flat outline of a shape that is pushed up from the base
      if (type === "polygon") { return flat(ringPoints(p.sides, 0.5)); }
      if (type === "star") {
        const list = [];
        for (let i = 0; i < p.points * 2; i++) {
          const a = Math.PI / 2 + Math.PI * i / p.points, r = i % 2 ? p.inner / 200 : 0.5;
          list.push([r * Math.cos(a), r * Math.sin(a)]);
        }
        return flat(list);
      }
      if (type === "heart") {
        const list = [];
        for (let i = 0; i < 80; i++) {
          const t = -2 * Math.PI * i / 80;
          list.push([Math.pow(Math.sin(t), 3) / 2, (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) / 32]);
        }
        return flat(list);
      }
      if (type === "sketch") { return sketchSection(p); }
      return textSection(p);
    }

    // A free drawing. Filled: each line is closed and filled in. Line: a rounded band is drawn along each line.
    function sketchSection(p) {
      if (p.fill) {
        const rings = p.strokes.filter(function (s) { return s.length > 2; }).map(function (s) { return T(CrossSection.nonZero([s])); });
        // 0.03 mm wider: where a line crosses itself the two sides would touch at one point only, which a printer cannot make
        return rings.length ? T(T(T(CrossSection.union(rings)).offset(0.03, "Round")).simplify(0.005)) : T(CrossSection.nonZero([]));
      }
      const r = p.width / 2, bands = [];
      p.strokes.forEach(function (s) {
        for (let i = 1; i < s.length; i++) {
          const a = Math.atan2(s[i][1] - s[i - 1][1], s[i][0] - s[i - 1][0]), band = [];
          for (let k = 0; k <= 8; k++) { const t = a - Math.PI / 2 + Math.PI * k / 8; band.push([s[i][0] + r * Math.cos(t), s[i][1] + r * Math.sin(t)]); }
          for (let k = 0; k <= 8; k++) { const t = a + Math.PI / 2 + Math.PI * k / 8; band.push([s[i - 1][0] + r * Math.cos(t), s[i - 1][1] + r * Math.sin(t)]); }
          bands.push(band);
        }
      });
      return T(T(T(CrossSection.nonZero(bands)).offset(0.005, "Miter")).simplify(0.005));
    }

    // Width and depth of a "natural" shape before it is stretched. Text: 1 = the height of a capital letter.
    function natural(type, params) {
      return scope(function () {
        const s = profile(type, params);
        if (s.isEmpty()) { return null; }
        const b = s.bounds();
        return [b.max[0] - b.min[0], b.max[1] - b.min[1]];
      });
    }

    function raw(type, size, p) {
      const w = size[0], d = size[1], h = size[2];
      switch (type) {
        case "box": {
          const r = Math.min(p.round, Math.min(w, d, h) / 2 - 0.001);
          if (r < 0.01) { return T(Manifold.cube([w, d, h], true)); }
          const ball = T(Manifold.sphere(r, 32)), balls = [];
          [-1, 1].forEach(function (x) { [-1, 1].forEach(function (y) { [-1, 1].forEach(function (z) {
            balls.push(T(ball.translate([x * (w / 2 - r), y * (d / 2 - r), z * (h / 2 - r)])));
          }); }); });
          return T(Manifold.hull(balls));
        }
        case "mesh": return T(solidFrom(meshes[p.mesh]));
        case "cylinder": return T(flat(ringPoints(p.sides, 0.5)).extrude(1));
        case "sphere": return T(Manifold.sphere(0.5, 64));
        case "cone": case "pyramid": return T(flat(ringPoints(p.sides, 0.5)).extrude(1, 0, 0, type === "cone" ? p.top / 100 : 0));
        case "roof": return T(T(flat([[-0.5, 0], [0.5, 0], [0, 1]]).extrude(1)).rotate([90, 0, 0]));
        case "wedge": return T(T(flat([[-0.5, 0], [0.5, 0], [0.5, 1]]).extrude(1)).rotate([90, 0, 0]));
        case "dome": return T(T(Manifold.sphere(0.5, 64)).trimByPlane([0, 0, 1], 0));
        case "torus": {
          const t = Math.min(p.thick, Math.min(w, d) / 2 - 0.01) / 2;
          return T(T(T(CrossSection.circle(t, 32)).translate([w / 2 - t, 0])).revolve(64));
        }
        case "tube": {
          const t = Math.min(p.wall, Math.min(w, d) / 2 - 0.05);
          const outer = fit2(flat(ringPoints(p.sides, 0.5)), w, d), inner = fit2(flat(ringPoints(p.sides, 0.5)), w - 2 * t, d - 2 * t);
          return T(T(outer.subtract(inner)).extrude(1));
        }
      }
      return T(profile(type, p).extrude(1));
    }
    function fit2(s, w, d) {
      const b = s.bounds();
      return T(T(s.translate([-(b.min[0] + b.max[0]) / 2, -(b.min[1] + b.max[1]) / 2])).scale([w / (b.max[0] - b.min[0]), d / (b.max[1] - b.min[1])]));
    }

    // ---------- Shapes and groups as solid parts ----------
    // A part is { m: solid, color }. A plain shape has one part; a group has one for each colour in it.
    function boxOf(list) {
      const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
      list.forEach(function (p) {
        const b = p.m.boundingBox();
        for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], b.min[i]); hi[i] = Math.max(hi[i], b.max[i]); }
      });
      return { min: lo, max: hi };
    }
    function join(list) { return list.length === 1 ? list[0] : T(Manifold.union(list)); }
    function placed(o) {                   // the parts of a shape, moved and turned into place
      const m = mat4(rotation(o.rot), o.pos);
      return parts(o).map(function (p) { return { m: T(p.m.transform(m)), color: p.color }; });
    }

    function combine(children) {           // solids are joined, then every hole is cut out of them
      return cached("group:" + JSON.stringify(children), function () {
        const holes = [], solids = [];
        children.forEach(function (c) { placed(c).forEach(function (p) { (c.hole ? holes : solids).push(p); }); });
        if (!solids.length) { return [{ m: keep(join(holes.map(function (p) { return p.m; }))), color: null }]; }
        const cut = holes.length ? join(holes.map(function (p) { return p.m; })) : null, byColor = new Map();
        solids.forEach(function (p) {
          if (!byColor.has(p.color)) { byColor.set(p.color, []); }
          byColor.get(p.color).push(p.m);
        });
        const out = [];
        byColor.forEach(function (list, color) {
          let m = join(list);
          if (cut) { m = T(m.subtract(cut)); }
          if (!m.isEmpty()) { out.push({ m: keep(m), color: color }); }
        });
        return out;
      });
    }
    function keep(m) { return m.translate([0, 0, 0]); }   // a copy that is not in the temporary list

    function parts(o) {                    // centred on 0, at the right size, before turning and moving
      const key = JSON.stringify([o.type, o.params, o.size, o.bsize, o.base, o.flip, o.color, o.children]);
      return cached(key, function () {
        let list = o.type === "group" ? combine(o.children) : [{ m: raw(o.type, o.bsize || o.size, o.params), color: o.color }];
        if (o.base) { list = list.map(function (p) { return { m: T(p.m.transform(mat4(o.base, [0, 0, 0]))), color: p.color }; }); }
        if (!list.length) { return []; }
        const b = boxOf(list), s = [], c = [];
        for (let i = 0; i < 3; i++) {
          const span = b.max[i] - b.min[i];
          s[i] = (span > 0 ? o.size[i] / span : 1) * o.flip[i];
          c[i] = -(b.min[i] + b.max[i]) / 2 * s[i];
        }
        return list.map(function (p) { return { m: p.m.transform(mat4(diag(s), c)), color: o.color || p.color }; });
      });
    }

    // ---------- Making, grouping and ungrouping ----------
    let next = 1;
    function newId() { return "s" + (next++) + Math.random().toString(36).slice(2, 6); }
    function sketch(strokes, fill, width, more) {   // a drawing where it was drawn, or null when nothing would be left
      return scope(function () {
        const s = sketchSection({ strokes: strokes, fill: fill, width: width });
        if (s.isEmpty() || s.area() < 0.05) { return null; }
        const b = s.bounds(), c = [(b.min[0] + b.max[0]) / 2, (b.min[1] + b.max[1]) / 2], m = Object.assign({ name: "Drawing", color: TYPES.sketch.color, bottom: 0, high: 3 }, more);
        return { id: newId(), name: m.name, type: "sketch", size: [b.max[0] - b.min[0], b.max[1] - b.min[1], m.high], pos: [c[0], c[1], m.bottom + m.high / 2], rot: [0, 0, 0], flip: [1, 1, 1], hole: false, color: m.color,
          params: { fill: fill, width: width, strokes: strokes.map(function (q) { return q.map(function (v) { return [round3(v[0] - c[0]), round3(v[1] - c[1])]; }); }) } };
      });
    }
    function round3(v) { return Math.round(v * 1000) / 1000; }
    function picture(name) {               // a flat picture: a group of drawings
      const art = ART[name], k = art.width / 100;
      const g = group(art.parts.map(function (p) {
        const strokes = p[4].map(function (path) {
          let ring;
          if (path[0] === "E") {
            const n = path.slice(2).split(" ").map(Number);
            ring = ringPoints(40, 1).map(function (v) { return [n[0] + v[0] * n[2], n[1] + v[1] * n[3]]; });
          } else { ring = outline(path, 0, 0)[0]; }
          return ring.map(function (v) { return [(v[0] - 50) * k, (50 - v[1]) * k]; });
        });
        return sketch(strokes, true, 3, { name: p[0], color: p[1], bottom: p[2], high: p[3] });
      }));
      g.name = art.label;
      g.pos[0] = g.pos[1] = 0;
      return g;
    }
    function create(type, params) {
      if (ART[type]) { return picture(type); }
      const t = TYPES[type], p = Object.assign({}, t.params, params || {}), size = t.size.slice();
      if (t.natural) {
        const n = natural(type, p), k = type === "text" ? 10 : size[0];
        if (n) { size[0] = n[0] * k; size[1] = n[1] * k; }
      }
      return { id: newId(), name: t.label, type: type, params: p, size: size, pos: [0, 0, size[2] / 2], rot: [0, 0, 0], flip: [1, 1, 1], hole: false, color: t.color };
    }
    // Changes the settings of a shape. Shapes with a natural size (text, stars...) keep their scale, not their old outline box.
    function setParams(o, change) {
      const p = Object.assign({}, o.params, change), t = TYPES[o.type];
      if (t.natural) {
        const a = natural(o.type, o.params), b = natural(o.type, p);
        if (!b) { return false; }
        if (a && !o.base) { for (let i = 0; i < 2; i++) { o.size[i] = clamp(o.size[i] * b[i] / a[i], MIN, LIMIT); } }
      }
      o.params = p;
      return true;
    }

    function group(list) {                 // returns a group, or null when the holes cut everything away
      return scope(function () {
        const children = JSON.parse(JSON.stringify(list)), all = combine(children);
        if (!all.length) { return null; }
        const b = boxOf(all), c = [0, 1, 2].map(function (i) { return (b.min[i] + b.max[i]) / 2; });
        children.forEach(function (o) { o.pos = o.pos.map(function (v, i) { return v - c[i]; }); });
        return { id: newId(), name: "Group", type: "group", params: {}, children: children, size: [0, 1, 2].map(function (i) { return b.max[i] - b.min[i]; }),
          pos: c, rot: [0, 0, 0], flip: [1, 1, 1], hole: list.every(function (o) { return o.hole; }), color: null };
      });
    }

    function ungroup(g) {                  // the children, with the group's own move, turn, stretch and flip added to each
      return scope(function () {
        const b = before(g), s = b.size.map(function (v, i) { return g.size[i] / v * g.flip[i]; });
        const R = rotation(g.rot), D = g.base ? mul(diag(s), g.base) : diag(s), A = mul(R, D), mid = apply(diag(s), b.center);
        const plain = !g.base && s.every(function (v) { return Math.abs(v - 1) < 1e-6; });
        return JSON.parse(JSON.stringify(g.children)).map(function (o) {
          const M = mul(mul(A, rotation(o.rot)), diag(o.flip)), at = apply(R, apply(D, o.pos).map(function (v, i) { return v - mid[i]; }));
          o.id = newId();
          o.pos = at.map(function (v, i) { return v + g.pos[i]; });
          if (g.hole) { o.hole = true; }
          const len = [0, 1, 2].map(function (j) { return Math.hypot(M[0][j], M[1][j], M[2][j]); });
          const dot = function (i, j) { return Math.abs(M[0][i] * M[0][j] + M[1][i] * M[1][j] + M[2][i] * M[2][j]) / (len[i] * len[j]); };
          if (Math.max(dot(0, 1), dot(0, 2), dot(1, 2)) < 1e-5) {        // still square: a new size and a new turn
            o.flip = det(M) < 0 ? [-1, 1, 1] : [1, 1, 1];
            o.rot = angles(mul(M, diag(len.map(function (l, j) { return o.flip[j] / l; }))));
            if (!plain && o.type !== "group") { o.bsize = o.bsize || o.size; }
            o.size = o.size.map(function (v, j) { return v * len[j]; });
          } else {                                                       // slanted by the stretch: keep the slant in "base"
            const old = before(o), S = diag(o.size.map(function (v, j) { return v / old.size[j]; }));
            const L = mul(mul(mul(D, rotation(o.rot)), diag(o.flip)), S), middle = apply(L, old.center);
            o.bsize = o.type === "group" ? undefined : o.bsize || o.size;
            o.base = o.base ? mul(L, o.base) : L;
            o.flip = [1, 1, 1];
            o.rot = g.rot.slice();
            const now = before(o), shift = apply(R, now.center.map(function (v, i) { return v - middle[i]; }));
            o.size = now.size;                                           // the middle of the outline box moves when a shape is slanted
            o.pos = o.pos.map(function (v, i) { return v + shift[i]; });
          }
          return o;
        });
      });
    }
    function before(o) {                   // the outline box of a shape before "size" stretches it
      return scope(function () {
        let list = o.type === "group" ? combine(o.children) : [{ m: raw(o.type, o.bsize || o.size, o.params) }];
        if (o.base) { list = list.map(function (p) { return { m: T(p.m.transform(mat4(o.base, [0, 0, 0]))) }; }); }
        const b = boxOf(list);
        return { size: [0, 1, 2].map(function (i) { return b.max[i] - b.min[i]; }), center: [0, 1, 2].map(function (i) { return (b.min[i] + b.max[i]) / 2; }) };
      });
    }

    // ---------- Triangles for the screen and for STL ----------
    function rawMesh(o) {                  // { pos, tri, colors: one per triangle }
      return scope(function () {
        const names = new Map(), list = parts(o).map(function (p) { const m = T(p.m.asOriginal()); names.set(m.originalID(), p.color); return m; });
        if (!list.length) { return null; }
        const mesh = join(list).getMesh(), n = mesh.triVerts.length / 3, colors = new Array(n);
        for (let r = 0; r < mesh.runOriginalID.length; r++) {
          colors.fill(names.get(mesh.runOriginalID[r]) || null, mesh.runIndex[r] / 3, mesh.runIndex[r + 1] / 3);
        }
        return { pos: positions(mesh), tri: mesh.triVerts, colors: colors };
      });
    }
    function positions(mesh) {
      if (mesh.numProp === 3) { return mesh.vertProperties; }
      const out = new Float32Array(mesh.vertProperties.length / mesh.numProp * 3);
      for (let i = 0; i < out.length / 3; i++) { for (let k = 0; k < 3; k++) { out[i * 3 + k] = mesh.vertProperties[i * mesh.numProp + k]; } }
      return out;
    }
    // Separate corners for every triangle, with smooth shading on curves and sharp edges where faces meet at more than 32 degrees.
    function screenMesh(o) {
      const raw = rawMesh(o);
      if (!raw) { return null; }
      const tri = raw.tri, src = raw.pos, count = tri.length, pos = new Float32Array(count * 3), nor = new Float32Array(count * 3), face = new Float32Array(count), out = new Float32Array(count * 3);   // out: one outward direction for each corner point, used to draw the selection outline
      const heads = new Int32Array(src.length / 3).fill(-1), links = new Int32Array(count);
      for (let t = 0; t < count; t += 3) {
        const a = tri[t] * 3, b = tri[t + 1] * 3, c = tri[t + 2] * 3;
        const ux = src[b] - src[a], uy = src[b + 1] - src[a + 1], uz = src[b + 2] - src[a + 2], vx = src[c] - src[a], vy = src[c + 1] - src[a + 1], vz = src[c + 2] - src[a + 2];
        face[t] = uy * vz - uz * vy; face[t + 1] = uz * vx - ux * vz; face[t + 2] = ux * vy - uy * vx;   // length = 2 x area
        for (let k = 0; k < 3; k++) { links[t + k] = heads[tri[t + k]]; heads[tri[t + k]] = t + k; }
      }
      const limit = Math.cos(32 * RAD);
      for (let i = 0; i < count; i++) {
        const v = tri[i], f = i - i % 3, fl = Math.hypot(face[f], face[f + 1], face[f + 2]) || 1;
        let x = 0, y = 0, z = 0, ox = 0, oy = 0, oz = 0;
        for (let j = heads[v]; j !== -1; j = links[j]) {
          const g = j - j % 3, gl = Math.hypot(face[g], face[g + 1], face[g + 2]);
          ox += face[g]; oy += face[g + 1]; oz += face[g + 2];
          if (gl > 0 && (face[f] * face[g] + face[f + 1] * face[g + 1] + face[f + 2] * face[g + 2]) / (fl * gl) > limit) { x += face[g]; y += face[g + 1]; z += face[g + 2]; }
        }
        const l = Math.hypot(x, y, z) || 1;
        for (let k = 0; k < 3; k++) { pos[i * 3 + k] = src[v * 3 + k]; }
        out[i * 3] = ox; out[i * 3 + 1] = oy; out[i * 3 + 2] = oz;
        nor[i * 3] = x / l; nor[i * 3 + 1] = y / l; nor[i * 3 + 2] = z / l;
      }
      return { pos: pos, nor: nor, out: out, colors: raw.colors, points: src };
    }

    // One solid made from all the shapes that are not holes, as a binary STL file (sizes in mm, z up).
    function stl(list) {
      return scope(function () {
        const solids = [];
        list.forEach(function (o) { if (!o.hole) { placed(o).forEach(function (p) { solids.push(p.m); }); } });
        if (!solids.length) { return null; }
        const all = T(join(solids).simplify(0.002)), mesh = all.getMesh(), pos = positions(mesh), tri = mesh.triVerts, box = all.boundingBox(), n = tri.length / 3;
        const pieces = all.decompose(), count = pieces.length;
        pieces.forEach(T);
        const data = new DataView(new ArrayBuffer(84 + n * 50)), title = "Made with the Compute Lounge 3D CAD Designer, units mm";
        for (let i = 0; i < title.length; i++) { data.setUint8(i, title.charCodeAt(i)); }
        data.setUint32(80, n, true);
        for (let t = 0; t < n; t++) {
          const p = [0, 1, 2].map(function (k) { const v = tri[t * 3 + k] * 3; return [pos[v], pos[v + 1], pos[v + 2]]; });
          const u = p[1].map(function (x, i) { return x - p[0][i]; }), v = p[2].map(function (x, i) { return x - p[0][i]; });
          const c = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(c[0], c[1], c[2]) || 1;
          c.map(function (x) { return x / l; }).concat(p[0], p[1], p[2]).forEach(function (x, i) { data.setFloat32(84 + t * 50 + i * 4, x, true); });
        }
        return { buffer: data.buffer, triangles: n, pieces: count, volume: all.volume(), box: box };
      });
    }

    // ---------- Opening a saved file: only known values are kept ----------
    function clamp(n, lo, hi) { return Math.min(hi, Math.max(lo, n)); }
    function number(v, lo, hi, other) { return typeof v === "number" && isFinite(v) ? clamp(v, lo, hi) : other; }
    function three(v, lo, hi, other) { return [0, 1, 2].map(function (i) { return number(Array.isArray(v) ? v[i] : undefined, lo, hi, other[i]); }); }
    function clean(list, meshNames) {
      let total = 0;
      function one(o, depth) {
        if (!o || typeof o !== "object" || depth > 12 || ++total > MAX_SHAPES) { throw new Error("file"); }
        const isGroup = o.type === "group", t = Object.prototype.hasOwnProperty.call(TYPES, o.type) ? TYPES[o.type] : null;
        if (!isGroup && !t) { throw new Error("file"); }
        const out = { id: newId(), name: String(o.name || (t ? t.label : "Group")).slice(0, 40), type: o.type, params: {},
          size: three(o.size, MIN / 10, LIMIT * 2, [20, 20, 20]), pos: three(o.pos, -LIMIT * 2, LIMIT * 2, [0, 0, 10]), rot: three(o.rot, -360, 360, [0, 0, 0]),
          flip: three(o.flip, -1, 1, [1, 1, 1]).map(function (v) { return v < 0 ? -1 : 1; }), hole: o.hole === true,
          color: /^#[0-9a-f]{6}$/i.test(o.color) ? o.color : isGroup ? null : t.color };
        if (Array.isArray(o.base) && o.base.length === 3) {
          const base = o.base.map(function (row) { return three(row, -1e4, 1e4, [0, 0, 0]); });
          if (Math.abs(det(base)) > 1e-9) { out.base = base; }
        }
        if (isGroup) {
          if (!Array.isArray(o.children) || !o.children.length) { throw new Error("file"); }
          out.children = o.children.map(function (c) { return one(c, depth + 1); });
          return out;
        }
        if (o.bsize) { out.bsize = three(o.bsize, MIN / 10, LIMIT * 2, [20, 20, 20]); }
        const p = o.params || {};
        out.params = Object.assign({}, t.params);
        t.fields.forEach(function (f) { out.params[f[0]] = number(p[f[0]], f[2], f[3], t.params[f[0]]); if (f[4] === 1) { out.params[f[0]] = Math.round(out.params[f[0]]); } });
        if (o.type === "mesh") {
          out.params.mesh = meshNames && meshNames.get(p.mesh);
          if (!out.params.mesh) { throw new Error("file"); }
        }
        if (o.type === "sketch") {
          let left = MAX_POINTS;
          out.params.fill = p.fill !== false;
          out.params.strokes = (Array.isArray(p.strokes) ? p.strokes : []).slice(0, MAX_STROKES).map(function (s) {
            const list = (Array.isArray(s) ? s : []).slice(0, left).map(function (v) { return [0, 1].map(function (i) { return number(Array.isArray(v) ? v[i] : 0, -LIMIT, LIMIT, 0); }); });
            left -= list.length;
            return list;
          }).filter(function (s) { return s.length > 1; });
          if (!natural("sketch", out.params)) { throw new Error("file"); }
        }
        if (o.type === "text") {
          out.params = { text: String(p.text || "Text").slice(0, MAX_TEXT), font: Object.prototype.hasOwnProperty.call(FONTS, p.font) ? p.font : "sans", bold: p.bold === true, italic: p.italic === true,
            underline: p.underline === true, align: ["left", "center", "right"].indexOf(p.align) < 0 ? "center" : p.align,
            spacing: number(p.spacing, -20, 200, 0), line: number(p.line, 50, 300, 100) };
        }
        return out;
      }
      if (!Array.isArray(list)) { throw new Error("file"); }
      return list.map(function (o) { return one(o, 0); });
    }

    function fontsNeeded(list) {           // font files used by these shapes that are not loaded yet
      const need = new Set();
      (function walk(items) {
        items.forEach(function (o) {
          if (o.children) { walk(o.children); }
          if (o.type === "text") { need.add(fontFile(o.params)); need.add("sans"); }
        });
      }(list));
      return Array.from(need).filter(function (f) { return !fonts[f]; });
    }
    function missingLetters(p) {           // letters that no loaded font can draw
      const data = fonts[fontFile(p)];
      return Array.from(new Set(Array.from(p.text))).filter(function (ch) { return ch !== "\n" && !data.g[ch] && !fonts.sans.g[ch]; });
    }
    function countAll(list) { return list.reduce(function (n, o) { return n + 1 + (o.children ? countAll(o.children) : 0); }, 0); }

    return { openStl: openStl, saveMeshes: saveMeshes, loadMeshes: loadMeshes, TYPES: TYPES, ART: ART, MAX_STROKES: MAX_STROKES, MAX_POINTS: MAX_POINTS, sketch: sketch, FONTS: FONTS, LIMIT: LIMIT, MIN: MIN, MAX_SHAPES: MAX_SHAPES, MAX_TEXT: MAX_TEXT, fonts: fonts, create: create, setParams: setParams,
      natural: natural, group: group, ungroup: ungroup, screenMesh: screenMesh, stl: stl, clean: clean, fontsNeeded: fontsNeeded, missingLetters: missingLetters,
      countAll: countAll, newId: newId, rotation: rotation, angles: angles, mul: mul, apply: apply, clamp: clamp, tidy: tidy };
  };
}());
