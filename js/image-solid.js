/* Image to STL, part 1: from a picture to a solid (tools/image-to-stl.html). No page code here; js/image-to-stl.js uses it.
   A "mask" is a Uint8Array with one value for each pixel: 1 = object, 0 = background.
   ImageSolid.detect(rgba, w, h, map) finds the object, ImageSolid.trace(mask, w, h, detail) makes smooth outlines, and
   ImageSolid.build(lib, outlines, width, height, depth) gives the finished STL file with the results of the printing checks.
   lib is the Manifold library (js/vendor/manifold), which always makes closed shapes. Sizes are in mm, z goes up. */
window.ImageSolid = (function () {
  "use strict";

  const WALL = 1;              // thinner walls than this (mm) bring up a warning, as on the 3D CAD Designer page

  // ---------- Small picture tools ----------
  function boxBlur(src, w, h, r) {            // the average of the (2r + 1) x (2r + 1) pixels round each one
    const mid = new Float32Array(w * h), out = new Float32Array(w * h);
    for (let y = 0; y < h; y++) {
      const o = y * w;
      let sum = 0, n = 0;
      for (let x = 0; x < Math.min(r, w); x++) { sum += src[o + x]; n++; }
      for (let x = 0; x < w; x++) {
        if (x + r < w) { sum += src[o + x + r]; n++; }
        if (x - r - 1 >= 0) { sum -= src[o + x - r - 1]; n--; }
        mid[o + x] = sum / n;
      }
    }
    for (let x = 0; x < w; x++) {
      let sum = 0, n = 0;
      for (let y = 0; y < Math.min(r, h); y++) { sum += mid[y * w + x]; n++; }
      for (let y = 0; y < h; y++) {
        if (y + r < h) { sum += mid[(y + r) * w + x]; n++; }
        if (y - r - 1 >= 0) { sum -= mid[(y - r - 1) * w + x]; n--; }
        out[y * w + x] = sum / n;
      }
    }
    return out;
  }
  function enlarge(map, side, w, h) {         // a square map stretched to w x h, with smooth steps between its values
    const out = new Float32Array(w * h);
    for (let y = 0; y < h; y++) {
      const v = Math.min(side - 1, Math.max(0, (y + 0.5) * side / h - 0.5)), y0 = Math.floor(v), y1 = Math.min(side - 1, y0 + 1), fy = v - y0;
      for (let x = 0; x < w; x++) {
        const u = Math.min(side - 1, Math.max(0, (x + 0.5) * side / w - 0.5)), x0 = Math.floor(u), x1 = Math.min(side - 1, x0 + 1), fx = u - x0;
        out[y * w + x] = (map[y0 * side + x0] * (1 - fx) + map[y0 * side + x1] * fx) * (1 - fy) + (map[y1 * side + x0] * (1 - fx) + map[y1 * side + x1] * fx) * fy;
      }
    }
    return out;
  }
  function regions(mask, w, h, value) {       // joined areas of pixels with this value: { label: one number per pixel, list: [{ area, edge }] }
    const label = new Int32Array(w * h), list = [null], todo = new Int32Array(w * h);
    for (let s = 0; s < w * h; s++) {
      if (mask[s] !== value || label[s]) { continue; }
      const id = list.length, r = { area: 0, edge: false };
      let n = 1;
      list.push(r); todo[0] = s; label[s] = id;
      while (n) {
        const i = todo[--n], x = i % w, y = (i - x) / w;
        r.area++;
        if (!x || !y || x === w - 1 || y === h - 1) { r.edge = true; }
        if (x && mask[i - 1] === value && !label[i - 1]) { label[i - 1] = id; todo[n++] = i - 1; }
        if (x < w - 1 && mask[i + 1] === value && !label[i + 1]) { label[i + 1] = id; todo[n++] = i + 1; }
        if (y && mask[i - w] === value && !label[i - w]) { label[i - w] = id; todo[n++] = i - w; }
        if (y < h - 1 && mask[i + w] === value && !label[i + w]) { label[i + w] = id; todo[n++] = i + w; }
      }
    }
    return { label: label, list: list };
  }
  // Takes away specks and pin holes. part: pieces smaller than this share of the biggest piece go too.
  function tidyMask(mask, w, h, part) {
    const speck = Math.max(12, w * h * 0.00006), solid = regions(mask, w, h, 1), out = mask.slice();
    const big = solid.list.reduce(function (n, r) { return r ? Math.max(n, r.area) : n; }, 0);
    for (let i = 0; i < out.length; i++) { if (out[i] && solid.list[solid.label[i]].area < Math.max(speck, big * part)) { out[i] = 0; } }
    const gaps = regions(out, w, h, 0);
    for (let i = 0; i < out.length; i++) { if (!out[i] && !gaps.list[gaps.label[i]].edge && gaps.list[gaps.label[i]].area < speck) { out[i] = 1; } }
    return out;
  }
  function fillInside(mask, w, h) {           // everything that is closed in becomes solid
    const gaps = regions(mask, w, h, 0), out = mask.slice();
    for (let i = 0; i < out.length; i++) { if (!out[i] && !gaps.list[gaps.label[i]].edge) { out[i] = 1; } }
    return out;
  }
  // Takes away the part that was tapped: joined pixels with nearly the same colour as the one at x, y.
  function removePart(mask, rgba, w, h, x, y) {
    const s = y * w + x, like = new Uint8Array(w * h), c = [0, 1, 2].map(function (k) { return rgba[s * 4 + k]; });
    for (let i = 0; i < like.length; i++) { like[i] = mask[i] && Math.hypot(rgba[i * 4] - c[0], rgba[i * 4 + 1] - c[1], rgba[i * 4 + 2] - c[2]) < 38 ? 1 : 0; }
    if (!like[s]) { return mask; }
    const same = regions(like, w, h, 1), id = same.label[s], out = mask.slice();
    for (let i = 0; i < out.length; i++) { if (same.label[i] === id) { out[i] = 0; } }
    return tidyMask(out, w, h, 0.002);
  }
  function edgeShare(mask, w, h) {            // how much of the picture's edge the object covers, 0 to 1
    let n = 0;
    for (let x = 0; x < w; x++) { n += mask[x] + mask[(h - 1) * w + x]; }
    for (let y = 0; y < h; y++) { n += mask[y * w] + mask[y * w + w - 1]; }
    return n / (2 * (w + h));
  }
  function share(mask) { let n = 0; for (let i = 0; i < mask.length; i++) { n += mask[i]; } return n / mask.length; }

  // ---------- Finding the object ----------
  function border(rgba, w, h) {               // the usual colour along the edge of the picture, and how much it changes there
    const list = [[], [], []], band = Math.max(2, Math.round(Math.min(w, h) * 0.02));
    for (let y = 0; y < h; y += 2) { for (let x = 0; x < w; x += 2) { if (x < band || y < band || x >= w - band || y >= h - band) { for (let c = 0; c < 3; c++) { list[c].push(rgba[(y * w + x) * 4 + c]); } } } }
    const mid = list.map(function (v) { v.sort(function (a, b) { return a - b; }); return v[v.length >> 1]; });
    const spread = Math.max.apply(null, list.map(function (v) { return v[Math.floor(v.length * 0.93)] - v[Math.floor(v.length * 0.07)]; }));
    return { color: mid, spread: spread };
  }
  function colorGap(rgba, n, color) {         // how different each pixel is from one colour
    const d = new Float32Array(n);
    for (let i = 0; i < n; i++) { d[i] = Math.hypot(rgba[i * 4] - color[0], rgba[i * 4 + 1] - color[1], rgba[i * 4 + 2] - color[2]); }
    return d;
  }
  function splitLevel(d) {                    // Otsu's method: the level that best splits the values into two groups
    const bins = new Float64Array(256), top = 442;
    for (let i = 0; i < d.length; i++) { bins[Math.min(255, Math.floor(d[i] / top * 256))]++; }
    let all = 0, sum = 0, low = 0, lowSum = 0, best = -1, at = 0;
    bins.forEach(function (n, i) { all += n; sum += n * i; });
    for (let i = 0; i < 255; i++) {
      low += bins[i]; lowSum += bins[i] * i;
      if (!low || low === all) { continue; }
      const gap = lowSum / low - (sum - lowSum) / (all - low), score = low * (all - low) * gap * gap;
      if (score > best) { best = score; at = i; }
    }
    return (at + 1) / 256 * top;
  }
  // A drawing or logo: a perfectly even background, with flat areas of colour or thin lines. Photos have small changes of light everywhere.
  function looksDrawn(rgba, w, h) {
    const n = w * h, b = border(rgba, w, h);
    if (b.spread > 8) { return false; }
    const d = colorGap(rgba, n, b.color), ink = new Float32Array(n);
    let count = 0, inkPairs = 0, inkFlat = 0, paperPairs = 0, paperFlat = 0, thick = 0;
    for (let i = 0; i < n; i++) { if (d[i] > 30) { ink[i] = 1; count++; } }
    if (count < n * 0.002) { return false; }
    for (let i = 3; i < n; i++) {             // is each pixel the same as the one 3 places to the left?
      if (i % w < 3 || ink[i] !== ink[i - 3]) { continue; }
      const same = Math.max(Math.abs(rgba[i * 4] - rgba[i * 4 - 12]), Math.abs(rgba[i * 4 + 1] - rgba[i * 4 - 11]), Math.abs(rgba[i * 4 + 2] - rgba[i * 4 - 10])) <= 3 ? 1 : 0;
      if (ink[i]) { inkPairs++; inkFlat += same; } else { paperPairs++; paperFlat += same; }
    }
    if (paperFlat < paperPairs * 0.9) { return false; }
    const near = boxBlur(ink, w, h, 6);
    for (let i = 0; i < n; i++) { if (near[i] > 0.97) { thick++; } }
    return inkFlat > inkPairs * 0.7 || thick < count * 0.08;
  }
  function byInk(rgba, w, h) {                // drawings: everything that is not paper
    const n = w * h, b = border(rgba, w, h), mask = new Uint8Array(n);
    if (b.spread <= 24) {
      const d = colorGap(rgba, n, b.color), level = Math.min(Math.max(splitLevel(d), 24), 110);
      for (let i = 0; i < n; i++) { mask[i] = d[i] > level ? 1 : 0; }
    } else {                                  // a photo of a drawing: compare each pixel with the paper round it, so uneven light does not matter
      const light = new Float32Array(n);
      for (let i = 0; i < n; i++) { light[i] = rgba[i * 4] * 0.3 + rgba[i * 4 + 1] * 0.59 + rgba[i * 4 + 2] * 0.11; }
      const r = Math.round(Math.max(w, h) / 12), near = boxBlur(light, w, h, r), paper = new Float32Array(n), weight = new Float32Array(n);
      for (let i = 0; i < n; i++) { weight[i] = light[i] > near[i] * 0.97 ? 1 : 0; paper[i] = light[i] * weight[i]; }
      const sum = boxBlur(paper, w, h, r), count = boxBlur(weight, w, h, r);
      for (let i = 0; i < n; i++) { mask[i] = light[i] < sum[i] / Math.max(count[i], 0.01) * 0.8 ? 1 : 0; }
    }
    return tidyMask(mask, w, h, 0.002);
  }
  // The object finder gives a soft 320 x 320 map. Its edge is moved onto the real edge in the picture with a guided filter,
  // using the mix of colours that separates this object from this background best.
  function byMap(rgba, w, h, map, side) {
    const n = w * h, soft = enlarge(map, side, w, h), inside = [0, 0, 0], outside = [0, 0, 0];
    let a = 0, b = 0;
    for (let i = 0; i < n; i++) {
      if (soft[i] > 0.9) { a++; for (let c = 0; c < 3; c++) { inside[c] += rgba[i * 4 + c]; } }
      if (soft[i] < 0.1) { b++; for (let c = 0; c < 3; c++) { outside[c] += rgba[i * 4 + c]; } }
    }
    const axis = [0, 1, 2].map(function (c) { return a && b ? inside[c] / a - outside[c] / b : 1; }), long = Math.hypot(axis[0], axis[1], axis[2]);
    const mix = long > 12 ? axis.map(function (v) { return v / long; }) : [0.58, 0.58, 0.58], guide = new Float32Array(n), both = new Float32Array(n), square = new Float32Array(n);
    for (let i = 0; i < n; i++) { guide[i] = (rgba[i * 4] * mix[0] + rgba[i * 4 + 1] * mix[1] + rgba[i * 4 + 2] * mix[2]) / 255; both[i] = guide[i] * soft[i]; square[i] = guide[i] * guide[i]; }
    const r = Math.max(3, Math.round(Math.max(w, h) / 120)), mg = boxBlur(guide, w, h, r), ms = boxBlur(soft, w, h, r), mb = boxBlur(both, w, h, r), mq = boxBlur(square, w, h, r);
    const k = new Float32Array(n), m = new Float32Array(n);
    for (let i = 0; i < n; i++) { k[i] = (mb[i] - mg[i] * ms[i]) / (mq[i] - mg[i] * mg[i] + 0.0008); m[i] = ms[i] - k[i] * mg[i]; }
    const kk = boxBlur(k, w, h, r), mm = boxBlur(m, w, h, r), mask = new Uint8Array(n);
    for (let i = 0; i < n; i++) { mask[i] = soft[i] > 0.97 || (soft[i] > 0.03 && kk[i] * guide[i] + mm[i] > 0.5) ? 1 : 0; }
    return tidyMask(mask, w, h, 0.5);         // one main object: smaller separate things are left out
  }
  // kind: "photo", "drawing" or null (decide). map: from js/cutout-worker.js, or null when it could not run.
  // Gives { kind, mask, found, plain: true when only colours were used }.
  function detect(rgba, w, h, map, side, kind) {
    const n = w * h;
    let clear = 0;
    for (let i = 3; i < n * 4; i += 4) { if (rgba[i] < 128) { clear++; } }
    if (!kind && clear > n * 0.03 && clear < n * 0.98) {      // the background is see-through already
      const mask = new Uint8Array(n);
      for (let i = 0; i < n; i++) { mask[i] = rgba[i * 4 + 3] >= 128 ? 1 : 0; }
      return { kind: "drawing", mask: tidyMask(mask, w, h, 0.002), found: true };
    }
    const use = kind || (looksDrawn(rgba, w, h) ? "drawing" : "photo"), ok = function (m) { const s = share(m); return s > 0.003 && s < 0.93; };
    if (use === "drawing") { const m = byInk(rgba, w, h); return { kind: use, mask: m, found: ok(m) }; }
    if (map) {
      let sure = 0;
      for (let i = 0; i < map.length; i++) { if (map[i] > 0.7) { sure++; } }
      const m = byMap(rgba, w, h, map, side);
      if (sure > map.length * 0.003 && ok(m)) { return { kind: use, mask: m, found: true }; }
    }
    const b = border(rgba, w, h);
    if (b.spread <= 24) {                     // an even background: colour alone can find the object
      const m = tidyMask(byInk(rgba, w, h), w, h, 0.5);
      if (ok(m) && edgeShare(m, w, h) < 0.02) { return { kind: use, mask: m, found: true, plain: true }; }
    }
    return { kind: use, mask: new Uint8Array(n), found: false };
  }

  // ---------- Outlines ----------
  // detail: 1 (very smooth) to 10 (every small corner). Gives lists of points in pixels, y up. Holes are separate lists.
  function trace(mask, w, h, detail) {
    const big = Math.max(w, h) / 800, soft = (0.7 + Math.pow((10 - detail) / 9, 1.6) * 7) * big, r = Math.max(1, Math.round(soft));
    const pad = r * 3 + 2, W = w + pad * 2, H = h + pad * 2;
    let f = new Float32Array(W * H);
    for (let y = 0; y < h; y++) { for (let x = 0; x < w; x++) { f[(y + pad) * W + x + pad] = mask[y * w + x]; } }
    for (let i = 0; i < (soft < 1 ? 1 : 3); i++) { f = boxBlur(f, W, H, r); }
    // Marching squares: each small square with an edge through it gives one or two short lines. The object is always on the same side of a line.
    const next = new Map(), at = function (edge) {           // where the outline crosses a grid line
      const i = edge >> 1, down = edge & 1, j = down ? i + W : i + 1, t = (0.5 - f[i]) / (f[j] - f[i]), x = i % W, y = (i - x) / W;
      return [x + (down ? 0 : t) - pad + 0.5, h - (y + (down ? t : 0) - pad + 0.5)];
    };
    for (let y = 0; y < H - 1; y++) {
      for (let x = 0; x < W - 1; x++) {
        const i = y * W + x, a = f[i] > 0.5, b = f[i + 1] > 0.5, c = f[i + W + 1] > 0.5, d = f[i + W] > 0.5, code = (a ? 1 : 0) | (b ? 2 : 0) | (c ? 4 : 0) | (d ? 8 : 0);
        if (!code || code === 15) { continue; }
        const top = i * 2, left = i * 2 + 1, right = (i + 1) * 2 + 1, low = (i + W) * 2;
        switch (code) {
          case 1: next.set(left, top); break; case 2: next.set(top, right); break; case 3: next.set(left, right); break;
          case 4: next.set(right, low); break; case 6: next.set(top, low); break; case 7: next.set(left, low); break;
          case 8: next.set(low, left); break; case 9: next.set(low, top); break; case 11: next.set(low, right); break;
          case 12: next.set(right, left); break; case 13: next.set(right, top); break; case 14: next.set(top, left); break;
          default: {
            const joined = f[i] + f[i + 1] + f[i + W] + f[i + W + 1] > 2;
            if (code === 5) { next.set(left, joined ? low : top); next.set(right, joined ? top : low); }
            else { next.set(top, joined ? left : right); next.set(low, joined ? right : left); }
          }
        }
      }
    }
    const rings = [];
    while (next.size) {
      const first = next.keys().next().value, ring = [];
      let e = first;
      do { ring.push(at(e)); const to = next.get(e); next.delete(e); e = to; } while (e !== first && next.has(e));
      let area = 0;
      ring.forEach(function (p, i) { const q = ring[(i + 1) % ring.length]; area += p[0] * q[1] - q[0] * p[1]; });
      if (Math.abs(area) / 2 > 14 * big * big) { rings.push(ring); }
    }
    return { rings: rings, slack: (0.12 + (10 - detail) * 0.035) * big };
  }
  function size(outlines) {                   // { w, h } of the outlines in pixels, or null
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    outlines.rings.forEach(function (r) { r.forEach(function (p) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }); });
    return x1 > x0 && y1 > y0 ? { w: x1 - x0, h: y1 - y0 } : null;
  }

  // ---------- STL ----------
  function writeStl(pos, tri) {               // binary STL, mm, every face pointing outwards
    const n = tri.length / 3, data = new DataView(new ArrayBuffer(84 + n * 50)), title = "Made with the Compute Lounge Image to STL tool, units mm";
    for (let i = 0; i < title.length; i++) { data.setUint8(i, title.charCodeAt(i)); }
    data.setUint32(80, n, true);
    for (let t = 0; t < n; t++) {
      const p = [0, 1, 2].map(function (k) { const v = tri[t * 3 + k] * 3; return [pos[v], pos[v + 1], pos[v + 2]]; });
      const u = [0, 1, 2].map(function (i) { return p[1][i] - p[0][i]; }), v = [0, 1, 2].map(function (i) { return p[2][i] - p[0][i]; });
      const c = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(c[0], c[1], c[2]) || 1;
      c.map(function (q) { return q / l; }).concat(p[0], p[1], p[2]).forEach(function (q, i) { data.setFloat32(84 + t * 50 + i * 4, q, true); });
    }
    return data.buffer;
  }
  // Reads the finished file again, as a slicer would: each edge must belong to exactly two faces that run in opposite directions.
  function checkStl(buffer) {
    const view = new DataView(buffer), n = view.getUint32(80, true), ids = new Map(), edges = new Map(), lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    let volume = 0, flat = 0;
    for (let t = 0; t < n; t++) {
      const p = [0, 1, 2].map(function (k) { return [0, 1, 2].map(function (a) { const v = view.getFloat32(96 + t * 50 + k * 12 + a * 4, true); lo[a] = Math.min(lo[a], v); hi[a] = Math.max(hi[a], v); return v; }); });
      const c = p.map(function (q) { const key = q.join(","); if (!ids.has(key)) { ids.set(key, ids.size); } return ids.get(key); });
      if (c[0] === c[1] || c[1] === c[2] || c[0] === c[2]) { flat++; continue; }
      for (let k = 0; k < 3; k++) { const e = c[k] + ">" + c[(k + 1) % 3]; edges.set(e, (edges.get(e) || 0) + 1); }
      volume += (p[0][0] * (p[1][1] * p[2][2] - p[1][2] * p[2][1]) - p[0][1] * (p[1][0] * p[2][2] - p[1][2] * p[2][0]) + p[0][2] * (p[1][0] * p[2][1] - p[1][1] * p[2][0])) / 6;
    }
    let bad = 0;
    edges.forEach(function (count, e) { const s = e.split(">"); if (count !== 1 || edges.get(s[1] + ">" + s[0]) !== 1) { bad++; } });
    return { closed: n > 0 && !bad && !flat, outward: volume > 0, volume: volume, triangles: n, size: hi.map(function (v, i) { return v - lo[i]; }), base: lo[2] };
  }

  // ---------- The solid ----------
  // Gives { buffer, check, pieces, dropped, thin, holes } or null when nothing is left. width, height and depth are in mm.
  function build(lib, outlines, width, height, depth) {
    const box = size(outlines), bin = [], T = function (m) { bin.push(m); return m; };
    if (!box) { return null; }
    try {
      let x0 = Infinity, y0 = Infinity;
      outlines.rings.forEach(function (r) { r.forEach(function (p) { x0 = Math.min(x0, p[0]); y0 = Math.min(y0, p[1]); }); });
      const kx = width / box.w, ky = height / box.h;
      const flat = T(lib.CrossSection.evenOdd(outlines.rings.map(function (r) { return r.map(function (p) { return [(p[0] - x0) * kx - width / 2, (p[1] - y0) * ky - height / 2]; }); })));
      let parts = flat.decompose();
      parts.forEach(T);
      const biggest = parts.reduce(function (n, p) { return Math.max(n, p.area()); }, 0), all = parts.length;
      parts = parts.filter(function (p) { return p.area() >= Math.max(biggest * 0.002, 0.05); });    // crumbs
      if (!parts.length) { return null; }
      const whole = T(lib.CrossSection.union(parts));
      for (const slack of [outlines.slack, outlines.slack * 3, outlines.slack * 8]) {                // a rougher outline is tried if the check fails
        let shape = T(whole.simplify(slack * Math.min(kx, ky)));
        if (shape.isEmpty()) { continue; }
        const b = shape.bounds(), w = b.max[0] - b.min[0], h = b.max[1] - b.min[1];
        shape = T(T(shape.translate([-(b.min[0] + b.max[0]) / 2, -(b.min[1] + b.max[1]) / 2])).scale([width / w, height / h]));   // exactly the size that was asked for
        const solid = T(shape.extrude(depth)), mesh = solid.getMesh();
        if (solid.status() !== "NoError" || solid.isEmpty()) { continue; }
        const buffer = writeStl(mesh.vertProperties, mesh.triVerts), check = checkStl(buffer);
        if (!check.closed || !check.outward) { continue; }
        // Thin walls: shrink by half the smallest wall and grow back. Whatever does not come back was too thin.
        const core = T(T(shape.offset(-WALL / 2, "Round")).offset(WALL / 2 + 0.06, "Round")), lost = T(shape.subtract(core)).decompose();
        lost.forEach(T);
        return { buffer: buffer, check: check, pieces: shape.decompose().map(T).length, dropped: all - parts.length, holes: shape.numContour() - parts.length,
          thin: lost.reduce(function (n, p) { return n + (p.area() > 0.35 ? 1 : 0); }, 0) };
      }
      return null;
    } finally { bin.forEach(function (m) { m.delete(); }); }
  }

  return { WALL: WALL, detect: detect, fillInside: fillInside, removePart: removePart, edgeShare: edgeShare, tidyMask: tidyMask, share: share, trace: trace, size: size, build: build, checkStl: checkStl };
}());
