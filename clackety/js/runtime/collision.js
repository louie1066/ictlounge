// js/runtime/collision.js
// Owner: task 7. C.Collision: exact, pixel by pixel touching tests, at one pixel per stage unit.
(function (C) {
  'use strict';

  const ALPHA = 40;               // a pixel is solid when its alpha is above this
  const NEAR = 12;                // how far each of red, green and blue may be from the wanted colour
  const CACHE_BYTES = 16e6;

  // Which pixels of a sprite are solid, kept for each picture, size and turn. Shared by all worlds.
  const masks = new Map();
  let cached = 0;
  let maskCanvas = null;
  let sceneCanvas = null;

  function context(canvas, w, h) {
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    const g = canvas.getContext('2d', { willReadFrequently: true });
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.clearRect(0, 0, w, h);
    return g;
  }

  // { w, h, ox, oy (where the sprite's middle is), solid, minX, maxX, minY, maxY, empty }, or null before loading.
  function maskOf(t) {
    const costume = t.costumes[t.costumeIndex];
    const img = costume && C.Images.get(costume.src);
    if (!img) return null;
    const scale = t.size / 100;
    const pose = C.Images.pose(t);
    const degrees = Math.round(pose.angle * 360 / Math.PI) / 2;   // to the nearest half degree
    const key = [costume.w, costume.h, scale, degrees, pose.flip ? 1 : 0, costume.src].join('|');
    let mask = masks.get(key);
    if (mask) return mask;

    const w = costume.w * scale, h = costume.h * scale;
    const angle = degrees * Math.PI / 180;
    const cos = Math.abs(Math.cos(angle)), sin = Math.abs(Math.sin(angle));
    const bw = Math.ceil(w * cos + h * sin - 1e-6) + 2, bh = Math.ceil(w * sin + h * cos - 1e-6) + 2;
    const ox = Math.floor(bw / 2), oy = Math.floor(bh / 2);
    maskCanvas = maskCanvas || document.createElement('canvas');
    const g = context(maskCanvas, bw, bh);
    C.Images.place(g, img, ox, oy, w, h, { angle: angle, flip: pose.flip });
    const data = g.getImageData(0, 0, bw, bh).data;

    mask = { w: bw, h: bh, ox: ox, oy: oy, solid: new Uint8Array(bw * bh), minX: bw, maxX: -1, minY: bh, maxY: -1 };
    for (let y = 0, i = 0; y < bh; y++) {
      for (let x = 0; x < bw; x++, i++) {
        if (data[i * 4 + 3] <= ALPHA) continue;
        mask.solid[i] = 1;
        if (x < mask.minX) mask.minX = x;
        if (x > mask.maxX) mask.maxX = x;
        if (y < mask.minY) mask.minY = y;
        if (y > mask.maxY) mask.maxY = y;
      }
    }
    mask.empty = mask.maxX < 0;

    masks.set(key, mask);
    cached += mask.solid.length;
    for (const [oldKey, old] of masks) {
      if (cached <= CACHE_BYTES || old === mask) break;
      masks.delete(oldKey);
      cached -= old.solid.length;
    }
    return mask;
  }

  // The mask put on the stage: x, y = where its top left pixel is; left…bottom = the solid part.
  function placed(t) {
    const m = maskOf(t);
    if (!m || m.empty) return null;
    const x = Math.round(C.STAGE.HALF_W + t.x) - m.ox, y = Math.round(C.STAGE.HALF_H - t.y) - m.oy;
    return { m: m, x: x, y: y, left: x + m.minX, right: x + m.maxX + 1, top: y + m.minY, bottom: y + m.maxY + 1 };
  }

  function create(options) {
    const pen = options && options.pen;
    let rt = null;

    // In stage units. Also works for hidden sprites.
    function bounds(t) {
      const m = maskOf(t);
      if (m && !m.empty) {
        return { left: t.x + m.minX - m.ox, right: t.x + m.maxX + 1 - m.ox, top: t.y - (m.minY - m.oy), bottom: t.y - (m.maxY + 1 - m.oy) };
      }
      const c = t.costumes[t.costumeIndex] || {};
      const halfW = (c.w || 0) * t.size / 200, halfH = (c.h || 0) * t.size / 200;
      return { left: t.x - halfW, right: t.x + halfW, top: t.y + halfH, bottom: t.y - halfH };
    }

    function touchingSprite(a, b) {
      if (!a.visible || !b.visible || a === b) return false;
      const p = placed(a), q = p && placed(b);
      if (!q) return false;
      const left = Math.max(p.left, q.left), right = Math.min(p.right, q.right);
      const top = Math.max(p.top, q.top), bottom = Math.min(p.bottom, q.bottom);
      for (let y = top; y < bottom; y++) {
        let i = (y - p.y) * p.m.w + left - p.x;
        let j = (y - q.y) * q.m.w + left - q.x;
        for (let x = left; x < right; x++, i++, j++) if (p.m.solid[i] && q.m.solid[j]) return true;
      }
      return false;
    }

    function touchingPoint(t, x, y) {
      if (!t.visible) return false;
      const m = maskOf(t);
      if (!m) return false;
      const px = Math.floor(x - t.x + m.ox), py = Math.floor(t.y - y + m.oy);
      return px >= 0 && py >= 0 && px < m.w && py < m.h && m.solid[py * m.w + px] === 1;
    }

    function touchingEdge(t) {
      if (!t.visible) return false;
      const m = maskOf(t);
      if (!m || m.empty) return false;
      const b = bounds(t);
      return b.left <= -C.STAGE.HALF_W || b.right >= C.STAGE.HALF_W || b.top >= C.STAGE.HALF_H || b.bottom <= -C.STAGE.HALF_H;
    }

    // Looks at what is behind and in front of the sprite: backdrop, drawing and the other sprites.
    function touchingColour(t, colour) {
      if (!t.visible || !rt) return false;
      const p = placed(t);
      if (!p) return false;
      const left = Math.max(0, p.left), right = Math.min(C.STAGE.W, p.right);
      const top = Math.max(0, p.top), bottom = Math.min(C.STAGE.H, p.bottom);
      if (left >= right || top >= bottom) return false;
      const width = right - left, height = bottom - top;

      sceneCanvas = sceneCanvas || document.createElement('canvas');
      // Only ever grows, so that it is not made afresh for every test.
      const g = context(sceneCanvas, Math.max(width, sceneCanvas.width), Math.max(height, sceneCanvas.height));
      g.translate(-left, -top);
      C.Images.drawBackdrop(g, rt.stage);
      if (pen && pen.canvas) g.drawImage(pen.canvas, 0, 0, C.STAGE.W, C.STAGE.H);
      for (const other of rt.targets) {
        if (other === t || other.isStage || !other.visible) continue;
        const q = placed(other);
        if (q && q.left < right && q.right > left && q.top < bottom && q.bottom > top) C.Images.draw(g, other);
      }

      const wanted = parseInt(C.Coerce.colour(colour).slice(1), 16);
      const r = wanted >> 16, gr = (wanted >> 8) & 255, b = wanted & 255;
      const data = g.getImageData(0, 0, width, height).data;
      for (let y = 0; y < height; y++) {
        let i = (top + y - p.y) * p.m.w + left - p.x;
        for (let x = 0, k = y * width * 4; x < width; x++, i++, k += 4) {
          if (p.m.solid[i] && data[k + 3] > ALPHA && Math.abs(data[k] - r) <= NEAR &&
              Math.abs(data[k + 1] - gr) <= NEAR && Math.abs(data[k + 2] - b) <= NEAR) return true;
        }
      }
      return false;
    }

    return {
      attach: function (runtime) { rt = runtime; },
      bounds: bounds,
      touchingSprite: touchingSprite,
      touchingPoint: touchingPoint,
      touchingEdge: touchingEdge,
      touchingColour: touchingColour,
      hitTest: function (x, y) {
        for (let i = rt ? rt.targets.length - 1 : -1; i >= 0; i--) {
          const t = rt.targets[i];
          if (!t.isStage && touchingPoint(t, x, y)) return t;
        }
        return null;
      }
    };
  }

  C.Collision = { create: create };
})(globalThis.Clackety = globalThis.Clackety || {});
