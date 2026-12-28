// js/runtime/images.js
// C.Images: loads costume pictures once, and draws a sprite the way every part of the stage needs it.
(function (C) {
  'use strict';

  const cache = new Map();   // src → { img: picture or null while loading, promise }

  // Shown in place of a picture that cannot be read: a grey box with a cross.
  function broken() {
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = 96;
    const g = canvas.getContext('2d');
    g.fillStyle = '#B9B9B9';
    g.fillRect(0, 0, 96, 96);
    g.strokeStyle = '#4A4A4A';
    g.lineWidth = 6;
    g.beginPath();
    g.moveTo(10, 10); g.lineTo(86, 86);
    g.moveTo(86, 10); g.lineTo(10, 86);
    g.stroke();
    return canvas;
  }

  function entry(src) {
    let found = cache.get(src);
    if (found) return found;
    found = { img: null, promise: null };
    cache.set(src, found);
    found.promise = new Promise(function (resolve) {
      const done = function (img) { found.img = img; resolve(img); };
      const url = C.Assets.resolve(src);
      if (!url) { done(broken()); return; }
      const img = new Image();
      img.onload = function () { done(img); };
      img.onerror = function () { done(broken()); };
      img.src = url;
    });
    return found;
  }

  function preload(project) {
    const waiting = [];
    ((project && project.sprites) || []).forEach(function (sprite) {
      ((sprite && sprite.costumes) || []).forEach(function (c) {
        if (c && c.src) waiting.push(entry(c.src).promise);
      });
    });
    return Promise.all(waiting).then(function () {});
  }

  // How a sprite is turned: {angle} in radians (canvas direction) and whether it is mirrored.
  function pose(target) {
    const heading = ((target.heading % 360) + 360) % 360;
    return {
      angle: target.turnStyle === 'spin' ? -heading * Math.PI / 180 : 0,
      flip: target.turnStyle === 'flip' && heading > 90 && heading < 270
    };
  }

  function costumeOf(target) { return target.costumes[target.costumeIndex] || null; }

  // Draws a picture of size w×h with its middle at (cx, cy), turned as `p` says.
  function place(ctx, img, cx, cy, w, h, p) {
    ctx.save();
    ctx.translate(cx, cy);
    if (p.angle) ctx.rotate(p.angle);
    if (p.flip) ctx.scale(-1, 1);
    ctx.drawImage(img, -w / 2, -h / 2, w, h);
    ctx.restore();
  }

  // ---------- colour shift and brightness ----------
  // Done pixel by pixel, as not every browser can filter a canvas. Copies are kept for reuse.

  const SHARP = 2;               // pixels for each stage unit in a changed copy
  const MAX_SIDE = 640;          // but never more pixels than this on a side
  const KEEP_PIXELS = 8e6;
  const tints = new Map();
  let kept = 0;

  // The picture with its colours turned by `colour` degrees and made lighter or darker (-100 to 100).
  function tinted(img, src, w, h, colour, brightness) {
    const fit = Math.min(SHARP, MAX_SIDE / Math.max(w, h));
    const pw = Math.max(1, Math.round(w * fit)), ph = Math.max(1, Math.round(h * fit));
    const key = [pw, ph, colour, brightness, src].join('|');
    let canvas = tints.get(key);
    if (canvas) return canvas;
    canvas = document.createElement('canvas');
    canvas.width = pw;
    canvas.height = ph;
    const g = canvas.getContext('2d', { willReadFrequently: true });
    g.drawImage(img, 0, 0, pw, ph);
    let data;
    try { data = g.getImageData(0, 0, pw, ph); } catch (error) { return img; }   // the browser will not let it be read
    const a = colour * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), add = brightness * 2.55;
    const m = [
      0.213 + c * 0.787 - s * 0.213, 0.715 - c * 0.715 - s * 0.715, 0.072 - c * 0.072 + s * 0.928,
      0.213 - c * 0.213 + s * 0.143, 0.715 + c * 0.285 + s * 0.140, 0.072 - c * 0.072 - s * 0.283,
      0.213 - c * 0.213 - s * 0.787, 0.715 - c * 0.715 + s * 0.715, 0.072 + c * 0.928 + s * 0.072
    ];
    const px = data.data;
    for (let i = 0; i < px.length; i += 4) {
      const r = px[i], gr = px[i + 1], b = px[i + 2];
      px[i] = m[0] * r + m[1] * gr + m[2] * b + add;
      px[i + 1] = m[3] * r + m[4] * gr + m[5] * b + add;
      px[i + 2] = m[6] * r + m[7] * gr + m[8] * b + add;
    }
    g.putImageData(data, 0, 0);
    tints.set(key, canvas);
    kept += pw * ph;
    for (const [oldKey, old] of tints) {
      if (kept <= KEEP_PIXELS || old === canvas) break;
      tints.delete(oldKey);
      kept -= old.width * old.height;
    }
    return canvas;
  }

  // Calls paint(picture) with the target's effects in place. solid: leave out see-through.
  function withEffects(ctx, target, img, src, w, h, solid, paint) {
    const e = target.effects;
    if (!e) { paint(img); return; }
    const colour = Math.round(e.colour) % 360, brightness = Math.round(e.brightness);
    const picture = colour || brightness ? tinted(img, src, w, h, colour, brightness) : img;
    const alpha = ctx.globalAlpha;
    if (!solid) ctx.globalAlpha = alpha * (1 - e.see_through / 100);
    paint(picture);
    ctx.globalAlpha = alpha;
  }

  // ctx must be set up so that 1 unit = 1 stage unit, with 0,0 at the top left of the stage.
  function draw(ctx, target, options) {
    const costume = costumeOf(target);
    const img = costume && get(costume.src);
    if (!img) return;
    const w = costume.w * target.size / 100, h = costume.h * target.size / 100;
    withEffects(ctx, target, img, costume.src, w, h, options && options.solid, function (picture) {
      place(ctx, picture, C.STAGE.HALF_W + target.x, C.STAGE.HALF_H - target.y, w, h, pose(target));
    });
  }

  function drawBackdrop(ctx, stage, options) {
    const costume = stage && costumeOf(stage);
    const img = costume && get(costume.src);
    if (!img) return;
    withEffects(ctx, stage, img, costume.src, C.STAGE.W, C.STAGE.H, options && options.solid, function (picture) {
      ctx.drawImage(picture, 0, 0, C.STAGE.W, C.STAGE.H);
    });
  }

  // The picture if it is ready, else null (and it starts loading).
  function get(src) { return src ? entry(src).img : null; }

  C.Images = {
    init: function () {},
    get: get,
    load: function (src) { return entry(src).promise; },
    preload: preload,
    pose: pose,
    place: place,
    draw: draw,
    drawBackdrop: drawBackdrop
  };
})(globalThis.Clackety = globalThis.Clackety || {});
