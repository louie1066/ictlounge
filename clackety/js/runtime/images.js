// js/runtime/images.js
// Owner: task 7. C.Images: loads costume pictures once, and draws a sprite the way every part of the stage needs it.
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

  // ctx must be set up so that 1 unit = 1 stage unit, with 0,0 at the top left of the stage.
  function draw(ctx, target) {
    const costume = costumeOf(target);
    const img = costume && get(costume.src);
    if (!img) return;
    const scale = target.size / 100;
    place(ctx, img, C.STAGE.HALF_W + target.x, C.STAGE.HALF_H - target.y,
      costume.w * scale, costume.h * scale, pose(target));
  }

  function drawBackdrop(ctx, stage) {
    const costume = stage && costumeOf(stage);
    const img = costume && get(costume.src);
    if (img) ctx.drawImage(img, 0, 0, C.STAGE.W, C.STAGE.H);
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
