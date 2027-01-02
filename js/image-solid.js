/* Image to STL, part 1: from a picture to a solid (tools/image-to-stl.html). No page code here; js/image-to-stl.js uses it.
   A "mask" is a Uint8Array with one value for each pixel: 1 = object, 0 = background.
   ImageSolid.detect(rgba, w, h, map) finds the object, ImageSolid.trace(mask, w, h, detail) makes smooth outlines, and
   ImageSolid.build(lib, outlines, options) gives the finished STL file with the results of the printing checks.
   Four shapes: "flat" gives the outline a thickness, "relief" also raises the light or dark areas inside it, "round" puffs it up like a
   cushion (a circle becomes a ball), and "spin" turns half of the outline round an upright line, like clay on a potter's wheel.
   All but "spin" can have a base plate under them, which joins separate pieces.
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
    if (share(mask) === 1) { rings.splice(0, rings.length, [[0, 0], [w, 0], [w, h], [0, h]]); }      // the whole picture: keep its corners square
    return { rings: rings, slack: (0.12 + (10 - detail) * 0.035) * big, field: { f: f, W: W, H: H, pad: pad, h: h } };
  }
  function size(outlines) {                   // { w, h } of the outlines in pixels, or null
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    outlines.rings.forEach(function (r) { r.forEach(function (p) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }); });
    return x1 > x0 && y1 > y0 ? { w: x1 - x0, h: y1 - y0 } : null;
  }

  // ---------- Relief: how light each point of the object is ----------
  // Gives { at(x, y): 0 (darkest) to 1 (lightest), x and y in pixels with y up, like the outlines, plain: true when there is hardly any difference }.
  // Only pixels of the object count, so the background does not leak in at the edge. detail: as for trace().
  function light(rgba, mask, w, h, detail) {
    const n = w * h, v = new Float32Array(n), m = new Float32Array(n), r = Math.max(1, Math.round((1 + (10 - detail) * 0.7) * Math.max(w, h) / 800));
    // Pixels on the very edge are a mix of object and background, so they are left out (unless the object is all thin lines).
    const near = boxBlur(mask, w, h, Math.max(2, Math.round(Math.max(w, h) / 320))), core = new Uint8Array(n);
    for (let i = 0; i < n; i++) { core[i] = mask[i] && near[i] > 0.999 ? 1 : 0; }
    const use = share(core) > share(mask) * 0.1 ? core : mask;
    for (let i = 0; i < n; i++) {
      const a = rgba[i * 4 + 3] / 255;
      if (use[i]) { m[i] = 1; v[i] = (rgba[i * 4] * 0.3 + rgba[i * 4 + 1] * 0.59 + rgba[i * 4 + 2] * 0.11) * a + 255 * (1 - a); }
    }
    let sum = v, count = m;
    for (let k = 0; k < 2; k++) { sum = boxBlur(sum, w, h, r); count = boxBlur(count, w, h, r); }
    // Just outside the object there are no values yet: a wider average fills them in.
    const wide = r * 6 + 4, farSum = boxBlur(sum, w, h, wide), farCount = boxBlur(count, w, h, wide), bins = new Uint32Array(256), out = new Float32Array(n);
    let all = 0;
    for (let i = 0; i < n; i++) {
      out[i] = count[i] > 0.02 ? sum[i] / count[i] : farCount[i] > 1e-4 ? farSum[i] / farCount[i] : 128;
      if (use[i]) { bins[Math.min(255, Math.max(0, Math.floor(out[i])))]++; all++; }
    }
    const level = function (part) { let k = 0, c = bins[0]; while (k < 255 && c < all * part) { c += bins[++k]; } return k; }, lo = level(0.01), hi = level(0.99), span = Math.max(hi - lo, 12);
    for (let i = 0; i < n; i++) { out[i] = Math.min(1, Math.max(0, (out[i] - lo) / span)); }
    return { plain: hi - lo < 16, at: function (x, y) {
      const px = Math.min(w - 1, Math.max(0, x - 0.5)), py = Math.min(h - 1, Math.max(0, h - y - 0.5)), ix = Math.min(w - 2, Math.floor(px)), iy = Math.min(h - 2, Math.floor(py)), a = px - ix, b = py - iy, i = iy * w + ix;
      return (out[i] * (1 - a) + out[i + 1] * a) * (1 - b) + (out[i + w] * (1 - a) + out[i + w + 1] * a) * b;
    } };
  }
  // A closed block over the area from -width / 2 to width / 2 (and the same for height), with a flat underside at z = -1 and top(x, y) as its upper side.
  function block(lib, width, height, top) {
    const cell = Math.max(width, height) / 260, nx = Math.ceil(width / cell) + 3, ny = Math.ceil(height / cell) + 3, n = nx * ny, x0 = -(nx - 1) * cell / 2, y0 = -(ny - 1) * cell / 2;
    const pos = new Float32Array((n + 4) * 3), tri = [], side = function (list, a, b) { for (let i = 1; i < list.length; i++) { tri.push(a, list[i], list[i - 1]); } tri.push(a, b, list[list.length - 1]); };
    for (let y = 0; y < ny; y++) { for (let x = 0; x < nx; x++) { pos.set([x0 + x * cell, y0 + y * cell, top(x0 + x * cell, y0 + y * cell)], (y * nx + x) * 3); } }
    [[0, 0], [1, 0], [1, 1], [0, 1]].forEach(function (c, i) { pos.set([x0 + c[0] * (nx - 1) * cell, y0 + c[1] * (ny - 1) * cell, -1], (n + i) * 3); });
    for (let y = 0; y < ny - 1; y++) { for (let x = 0; x < nx - 1; x++) { const i = y * nx + x; tri.push(i, i + 1, i + nx + 1, i, i + nx + 1, i + nx); } }
    const south = [], east = [], north = [], west = [];
    for (let x = 0; x < nx; x++) { south.push(x); north.push(n - 1 - x); }
    for (let y = 0; y < ny; y++) { east.push(y * nx + nx - 1); west.push((ny - 1 - y) * nx); }
    side(south, n, n + 1); side(east, n + 1, n + 2); side(north, n + 2, n + 3); side(west, n + 3, n);
    tri.push(n, n + 2, n + 1, n, n + 3, n + 2);
    return new lib.Manifold(new lib.Mesh({ numProp: 3, vertProperties: pos, triVerts: new Uint32Array(tri) }));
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

  // ---------- Round: how high the surface is above each point of the picture ----------
  // Solves a membrane equation (like a soap film blown up from below) inside the outline. For a circle the answer is exactly a ball.
  // Gives { at(x, y): above 0 inside and below 0 outside, top: its biggest value, thick: twice the biggest inside radius, x0, y0, w, h } in pixels.
  function puff(outlines) {
    if (outlines.puffed) { return outlines.puffed; }
    const F = outlines.field, box = bounds(outlines), cell = Math.max(box.w, box.h) / 150, nx = Math.ceil(box.w / cell) + 5, ny = Math.ceil(box.h / cell) + 5, n = nx * ny;
    const gx = box.x0 - 2 * cell, gy = box.y0 - 2 * cell, v = new Float32Array(n), u = new Float32Array(n), inside = [];
    for (let y = 0; y < ny; y++) {
      for (let x = 0; x < nx; x++) {            // the blurred picture, read between its pixels
        const px = Math.min(F.W - 1.001, Math.max(0, gx + x * cell + F.pad - 0.5)), py = Math.min(F.H - 1.001, Math.max(0, F.h - (gy + y * cell) + F.pad - 0.5)), ix = Math.floor(px), iy = Math.floor(py), a = px - ix, b = py - iy, i = iy * F.W + ix;
        v[y * nx + x] = (F.f[i] * (1 - a) + F.f[i + 1] * a) * (1 - b) + (F.f[i + F.W] * (1 - a) + F.f[i + F.W + 1] * a) * b - 0.5;
      }
    }
    const step = [-1, 1, -nx, nx], gap = new Float32Array(n * 4).fill(1);
    for (let i = nx; i < n - nx; i++) {
      if (v[i] <= 0) { continue; }
      inside.push(i);
      for (let k = 0; k < 4; k++) { const q = v[i + step[k]]; if (q <= 0) { gap[i * 4 + k] = Math.min(1, Math.max(0.06, v[i] / (v[i] - q))); } }   // how far away the edge is, in cells
    }
    if (!inside.length) { return null; }
    const turns = 260, speed = 2 / (1 + Math.PI / Math.min(nx, ny));
    for (let t = 0; t < turns; t++) {
      let most = 0, high = 0;
      for (let m = 0; m < inside.length; m++) {
        const i = inside[m], a = gap[i * 4], b = gap[i * 4 + 1], c = gap[i * 4 + 2], d = gap[i * 4 + 3];
        const ul = v[i - 1] > 0 ? u[i - 1] : 0, ur = v[i + 1] > 0 ? u[i + 1] : 0, ud = v[i - nx] > 0 ? u[i - nx] : 0, uu = v[i + nx] > 0 ? u[i + nx] : 0;
        const next = (4 + 2 / (a + b) * (ul / a + ur / b) + 2 / (c + d) * (ud / c + uu / d)) / (2 / (a * b) + 2 / (c * d)), change = (next - u[i]) * speed;
        u[i] += change; most = Math.max(most, Math.abs(change)); high = Math.max(high, u[i]);
      }
      if (most < high * 1e-5) { break; }
    }
    let top = 0;
    inside.forEach(function (i) { top = Math.max(top, u[i]); });
    const sum = new Float32Array(n), count = new Uint8Array(n);
    inside.forEach(function (i) { for (let k = 0; k < 4; k++) { const q = i + step[k]; if (v[q] <= 0) { const g = gap[i * 4 + k]; sum[q] -= u[i] * Math.min(6, (1 - g) / g); count[q]++; } } });
    for (let i = 0; i < n; i++) { if (v[i] <= 0) { u[i] = count[i] ? Math.min(sum[i] / count[i], -top * 1e-4) : -top * 0.06; } }
    // The thickest place: the biggest circle that fits inside. Found from the distance of every inside point to the outline.
    let radius = 0;
    const edge = [];
    outlines.rings.forEach(function (r) { const skip = Math.max(1, Math.floor(r.length / 500)); for (let i = 0; i < r.length; i += skip) { edge.push(r[i]); } });
    inside.forEach(function (i) {
      if (u[i] < top * 0.25) { return; }
      const x = gx + (i % nx) * cell, y = gy + Math.floor(i / nx) * cell;
      let near = Infinity;
      for (let k = 0; k < edge.length; k++) { const d = (edge[k][0] - x) * (edge[k][0] - x) + (edge[k][1] - y) * (edge[k][1] - y); if (d < near) { near = d; if (d < radius) { return; } } }
      if (near > radius) { radius = near; }
    });
    outlines.puffed = { top: top, thick: 2 * Math.sqrt(radius), cell: cell, box: box, at: function (x, y) {
      const px = (x - gx) / cell, py = (y - gy) / cell, ix = Math.floor(px), iy = Math.floor(py);
      if (ix < 0 || iy < 0 || ix >= nx - 1 || iy >= ny - 1) { return -top * 0.06; }
      const a = px - ix, b = py - iy, i = iy * nx + ix;
      return (u[i] * (1 - a) + u[i + 1] * a) * (1 - b) + (u[i + nx] * (1 - a) + u[i + nx + 1] * a) * b;
    } };
    return outlines.puffed;
  }

  // ---------- Spin: half of the outline as a list of [radius, height] ----------
  // side: "both" (the average, best for most things), "left" or "right" (leaves out a handle on the other side). shift moves the centre line,
  // as a share of the width. open: a bowl or cup that was seen a little from above has an oval top, so it is cut off at the widest place.
  // Gives { points, r: biggest radius, h: height, rim: true when it was cut } in pixels, or null.
  function profile(outlines, side, shift, open) {
    const box = bounds(outlines), rows = [], n = 220;
    if (!box) { return null; }
    for (let k = 0; k <= n; k++) {              // more rows near the two ends, so round ends stay round
      const y = box.y0 + box.h * (1 - Math.cos(Math.PI * Math.min(Math.max(k / n, 0.0025), 0.9975))) / 2;
      let lo = Infinity, hi = -Infinity;
      outlines.rings.forEach(function (r) {
        for (let i = 0, p = r[r.length - 1]; i < r.length; i++) {
          const q = r[i];
          if ((p[1] > y) !== (q[1] > y)) { const x = p[0] + (y - p[1]) / (q[1] - p[1]) * (q[0] - p[0]); lo = Math.min(lo, x); hi = Math.max(hi, x); }
          p = q;
        }
      });
      rows.push([y - box.y0, lo, hi]);
    }
    const mids = rows.filter(function (r) { return r[2] > r[1]; }).map(function (r) { return (r[1] + r[2]) / 2; }).sort(function (a, b) { return a - b; });
    if (!mids.length) { return null; }
    const axis = mids[mids.length >> 1] + (shift || 0) * box.w;
    let most = 0;
    const points = rows.map(function (r) {
      const v = r[2] <= r[1] ? 0 : side === "left" ? axis - r[1] : side === "right" ? r[2] - axis : (r[2] - r[1]) / 2, clean = Math.max(0, v);
      most = Math.max(most, clean);
      return [clean, r[0]];
    });
    if (most <= 0) { return null; }
    let at = points.length - 1;
    while (at > 0 && points[at][0] < most * 0.985) { at--; }
    const oval = open && points[at][1] > box.h * 0.55 && points[points.length - 1][0] < most * 0.45 && points.every(function (q, i) { return i <= at + 1 || q[0] <= points[i - 1][0] + most * 0.01; });
    return { points: oval ? points.slice(0, at + 1) : points, r: most, h: oval ? points[at][1] : box.h, rim: !!oval };
  }

  function turned(outlines, degrees) {         // the outlines turned, so a tilted bottle can stand up straight (for "spin" only)
    if (!degrees) { return outlines; }
    const c = Math.cos(degrees * Math.PI / 180), n = Math.sin(degrees * Math.PI / 180);
    return { rings: outlines.rings.map(function (r) { return r.map(function (p) { return [p[0] * c + p[1] * n, p[1] * c - p[0] * n]; }); }), slack: outlines.slack };
  }
  function bounds(outlines) {
    const s = size(outlines);
    if (!s) { return null; }
    let x0 = Infinity, y0 = Infinity;
    outlines.rings.forEach(function (r) { r.forEach(function (p) { x0 = Math.min(x0, p[0]); y0 = Math.min(y0, p[1]); }); });
    return { x0: x0, y0: y0, w: s.w, h: s.h };
  }
  const FOOT = 0.03;                          // a curved underside is cut flat here, as a share of the height, so the model can stand
  // The natural proportions of a shape: { w, h, d } in pixels, or null. d is null when any depth is fine.
  function natural(outlines, o) {
    const box = size(outlines);
    if (!box) { return null; }
    if (o.shape === "round") { const p = puff(outlines); return p && { w: box.w, h: box.h, d: p.thick * (o.half ? 0.5 : 1 - FOOT) }; }
    if (o.shape === "spin") { const p = profile(outlines, o.side, o.shift, o.wall > 0); return p && { w: 2 * p.r, h: p.h * (stands(p) ? 1 : 1 - FOOT), d: 2 * p.r }; }
    return { w: box.w, h: box.h, d: null };
  }
  function stands(p) { return p.points.some(function (q) { return q[1] < p.h * 0.02 && q[0] > p.r * 0.3; }); }   // the bottom is wide enough to stand on

  // ---------- The solid ----------
  // options: { shape: "flat", "relief", "round" or "spin", width, height, depth in mm, half: flat back (round), side, shift, wall: 0 = solid (spin),
  //   light: from light(), raise: "light" or "dark", detail: height of the raised part in mm, inside the depth (relief),
  //   plate: null or { form: "outline", "rectangle" or "circle", thick, edge } in mm. The plate is added under the model and round it. }
  // For "spin" the model stands up: width and depth are across it and height goes up. The others lie on the plate, with depth going up.
  // Gives { buffer, check, pieces, dropped, thin, holes, steep, foot, closed, packed, rim, detail } or null when nothing is left.
  function build(lib, outlines, o) {
    const box = bounds(outlines), bin = [], T = function (m) { bin.push(m); return m; };
    if (!box) { return null; }
    const width = o.width, height = o.height, depth = o.depth, goal = o.shape === "spin" ? [width, width, height] : [width, height, depth], about = { dropped: 0, thin: 0, holes: 0, foot: false, closed: false, packed: false, rim: false };
    // Moves the solid to the middle of the plate and makes it exactly the size that was asked for.
    function fit(m) {
      const b = m.boundingBox(), s = [0, 1, 2].map(function (i) { return goal[i] / (b.max[i] - b.min[i]); });
      return T(T(m.translate([-(b.min[0] + b.max[0]) / 2, -(b.min[1] + b.max[1]) / 2, -b.min[2]])).scale(s));
    }
    function main(m, part) {                  // without crumbs
      const all = m.decompose();
      all.forEach(T);
      const most = all.reduce(function (n, p) { return Math.max(n, p.volume()); }, 0), keep = all.filter(function (p) { return p.volume() > most * part; });
      about.dropped += all.length - keep.length;
      return keep.length === all.length ? m : T(lib.Manifold.union(keep));
    }
    // The base plate, as a flat shape. "outline" closes the gaps between the pieces a little more each time, until they are all joined.
    function plateShape(shape) {
      const p = o.plate, R = "Round";
      if (p.form === "rectangle") { return T(T(lib.CrossSection.square([width, height], true)).offset(p.edge, R)); }
      if (p.form === "circle") { return T(lib.CrossSection.circle(shape.toPolygons().reduce(function (n, r) { return r.reduce(function (m, q) { return Math.max(m, Math.hypot(q[0], q[1])); }, n); }, 0) + p.edge, 128)); }
      const most = width + height, neck = Math.min(1.2, p.edge * 0.8), one = function (c) { const all = c.decompose(); all.forEach(T); return all.length === 1; };
      for (let r = p.edge; r < most; r = r * 1.3 + 0.2) {
        const outer = T(shape.offset(r, R)).toPolygons().filter(function (q) { return q.reduce(function (a, c, i) { const d = q[(i + 1) % q.length]; return a + c[0] * d[1] - d[0] * c[1]; }, 0) > 0; });
        const grown = T(lib.CrossSection.nonZero(outer)), plate = r > p.edge ? T(grown.offset(p.edge - r, R)) : grown;
        if (one(plate) && one(T(plate.offset(-neck, R)))) { return T(plate.simplify(0.02)); }
      }
      return T(T(lib.CrossSection.hull(shape)).offset(p.edge, R));
    }
    let plate = null;
    function onPlate(m) {                     // the model goes 0.01 mm into the plate, so the two are really one solid
      const t = o.plate.thick, sink = 0.01, tall = (depth + sink) / depth;
      return T(T(T(m.scale([1, 1, tall])).translate([0, 0, t - sink])).add(T(plate.extrude(t))));
    }
    function finish(make) {
      for (const rough of [1, 3, 8]) {        // a simpler surface is tried if the check fails
        const bare = make(rough), solid = plate && bare ? onPlate(bare) : bare;
        if (!solid || solid.isEmpty() || solid.status() !== "NoError") { continue; }
        const mesh = solid.getMesh(), buffer = writeStl(mesh.vertProperties, mesh.triVerts), check = checkStl(buffer);
        if (!check.closed || !check.outward) { continue; }
        about.buffer = buffer; about.check = check; about.pieces = solid.decompose().map(T).length; about.steep = steep(mesh.vertProperties, mesh.triVerts, o.shape === "flat" || o.shape === "relief");
        return about;
      }
      return null;
    }
    try {
      const kx = width / box.w, ky = height / box.h;
      if (o.shape === "spin") {
        const p = profile(outlines, o.side, o.shift, o.wall > 0);
        if (!p) { return null; }
        about.foot = !stands(p); about.rim = p.rim;
        const cut = about.foot ? p.h * FOOT : 0, k = width / (2 * p.r), kz = height / (p.h - cut), pts = [];
        p.points.forEach(function (q) { pts.push([q[0] * k, (q[1] - cut) * kz]); });
        const ring = pts.concat(pts.slice().reverse().map(function (q) { return [-q[0], q[1]]; }));     // both halves, so the centre line is not an edge
        let full = T(T(lib.CrossSection.nonZero([ring])).simplify(outlines.slack * Math.min(k, kz)));
        const room = height + width + 10, above = T(T(lib.CrossSection.square([2 * room, 2 * room], true)).translate([0, room]));
        full = T(full.intersect(above));      // nothing below the plate
        if (o.wall > 0) {
          const lip = pts.reduce(function (r, q) { return q[1] > height - o.wall * 1.05 ? Math.max(r, q[0]) : r; }, 0);
          const tall = lip > o.wall + 0.5 ? T(full.add(T(T(lib.CrossSection.square([2 * lip, o.wall * 4], true)).translate([0, height + o.wall])))) : full;
          const space = T(tall.offset(-o.wall, "Miter"));
          about.packed = space.isEmpty();
          full = T(full.subtract(space));
          about.closed = full.numContour() > full.decompose().map(T).length;     // a space with wall all round it
        }
        return finish(function (rough) { return fit(main(T(T(full.revolve(96)).simplify(0.004 * rough)), 0.002)); });
      }
      const flat = T(lib.CrossSection.evenOdd(outlines.rings.map(function (r) { return r.map(function (p) { return [(p[0] - box.x0) * kx - width / 2, (p[1] - box.y0) * ky - height / 2]; }); })));
      let parts = flat.decompose();
      parts.forEach(T);
      const biggest = parts.reduce(function (n, p) { return Math.max(n, p.area()); }, 0), all = parts.length;
      parts = parts.filter(function (p) { return p.area() >= Math.max(biggest * 0.002, 0.05); });    // crumbs
      if (!parts.length) { return null; }
      about.dropped = all - parts.length;
      const whole = T(lib.CrossSection.union(parts)), shape = T(whole.simplify(outlines.slack * Math.min(kx, ky)));
      about.holes = shape.numContour() - parts.length;
      // Thin walls: shrink by half the smallest wall and grow back. Whatever does not come back was too thin.
      const core = T(T(shape.offset(-WALL / 2, "Round")).offset(WALL / 2 + 0.06, "Round")), lost = T(shape.subtract(core)).decompose();
      lost.forEach(T);
      about.thin = lost.reduce(function (n, p) { return n + (p.area() > 0.35 ? 1 : 0); }, 0);
      if (o.plate) { plate = plateShape(shape); }
      if (o.shape === "relief") {
        const rise = about.detail = Math.min(o.detail, Math.max(depth - 0.4, depth / 2)), dark = o.raise === "dark";
        const land = T(block(lib, width, height, function (x, y) { const v = o.light.at((x + width / 2) / kx + box.x0, (y + height / 2) / ky + box.y0); return depth - rise * (dark ? v : 1 - v); }));
        const cut = T(land.intersect(T(shape.extrude(depth + 1))));
        return finish(function (rough) { return fit(T(cut.simplify(rise * 0.008 * rough))); });
      }
      if (o.shape === "round") {
        const p = puff(outlines);
        if (!p) { return null; }
        about.foot = !o.half;
        const half = o.half ? depth : depth / (1 - FOOT) / 2, long = Math.max(width, height, half * 2), edge = Math.max(long / 75, Math.min(half / 9, long / 50));
        const solid = T(lib.Manifold.levelSet(function (q) { const z = q[2] / half; return p.at((q[0] + width / 2) / kx + box.x0, (q[1] + height / 2) / ky + box.y0) / p.top - z * z; },
          { min: [-width / 2 - edge, -height / 2 - edge, -half - edge], max: [width / 2 + edge, height / 2 + edge, half + edge] }, edge, 0, edge * 0.01));
        // Smaller pieces are thinner, so each one gets its own flat base and is put down on the plate. Otherwise they would float.
        const sitting = o.half ? main(T(solid.trimByPlane([0, 0, 1], 0)), 0.004) : T(lib.Manifold.union(main(solid, 0.004).decompose().map(function (m) {
          const b = T(m).boundingBox(), z = b.min[2] + (b.max[2] - b.min[2]) * FOOT;
          return T(T(m.trimByPlane([0, 0, 1], z)).translate([0, 0, -z]));
        })));
        return finish(function (rough) { return fit(T(sitting.simplify(edge * 0.012 * rough))); });
      }
      return finish(function (rough) { return fit(T(T(whole.simplify(outlines.slack * rough * Math.min(kx, ky))).extrude(depth))); });
    } finally { bin.forEach(function (m) { m.delete(); }); }
  }
  // The share of the surface that hangs over more than 45 degrees with nothing under it. A printer needs supports there.
  function steep(pos, tri, never) {
    if (never) { return 0; }
    let all = 0, over = 0;
    for (let t = 0; t < tri.length; t += 3) {
      const a = tri[t] * 3, b = tri[t + 1] * 3, c = tri[t + 2] * 3, ux = pos[b] - pos[a], uy = pos[b + 1] - pos[a + 1], uz = pos[b + 2] - pos[a + 2], vx = pos[c] - pos[a], vy = pos[c + 1] - pos[a + 1], vz = pos[c + 2] - pos[a + 2];
      const x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx, l = Math.hypot(x, y, z);
      all += l;
      if (z < -0.72 * l && Math.max(pos[a + 2], pos[b + 2], pos[c + 2]) > 0.05) { over += l; }
    }
    return over / all;
  }

  return { WALL: WALL, detect: detect, fillInside: fillInside, removePart: removePart, edgeShare: edgeShare, tidyMask: tidyMask, share: share, trace: trace, light: light, size: size, natural: natural, turned: turned, build: build, checkStl: checkStl };
}());
