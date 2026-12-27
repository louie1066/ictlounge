// js/ui/upload.js
// Owner: task 11. C.Upload: turns a picture file from this device into a costume or backdrop.
// The picture is redrawn on a canvas, so hidden details in the file (place, camera, date) are left behind.
(function (C) {
  'use strict';

  const MAX_BYTES = 10 * 1024 * 1024;
  const SPRITE_MAX = 384;          // longest side of a sprite picture, in pixels (2 pixels to a stage unit)

  const TEXT = {
    tooBig: 'That file is too big. Choose a picture smaller than 10 MB.',
    svg: 'SVG pictures can’t be used. Choose a PNG, JPEG, WebP or GIF picture.',
    notPicture: 'That file is not a picture Clackety can use. Choose a PNG, JPEG, WebP or GIF picture.',
    broken: 'That picture is damaged and can’t be opened. Try a different one.'
  };

  const el = function (tag, props, children) { return C.util.el(tag, props, children); };
  let busy = null;                 // the promise of the dialog that is open

  // What the first bytes say the file is, whatever its name says.
  function kindOf(bytes) {
    const text = String.fromCharCode.apply(null, bytes);
    if (text.startsWith('\x89PNG\r\n\x1a\n')) return 'png';
    if (text.startsWith('\xff\xd8\xff')) return 'jpeg';
    if (text.startsWith('GIF87a') || text.startsWith('GIF89a')) return 'gif';
    if (text.startsWith('RIFF') && text.slice(8, 12) === 'WEBP') return 'webp';
    return null;
  }

  function looksLikeSvg(file, bytes) {
    return /svg/i.test(file.type) || /\.svgz?$/i.test(file.name) ||
      /<svg[\s/>]/i.test(String.fromCharCode.apply(null, bytes));
  }

  function niceName(fileName) {
    const base = String(fileName || '').replace(/\.[^.]*$/, '').replace(/[\u0000-\u001f]/g, '').trim();
    return base.slice(0, 24).trim() || 'picture';
  }

  function canvasOf(w, h) {
    const canvas = document.createElement('canvas');
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext('2d');
    ctx.imageSmoothingQuality = 'high';
    return { canvas: canvas, ctx: ctx };
  }

  // A sprite picture is shrunk to fit (never made bigger).
  function spritePicture(image) {
    const fit = Math.min(1, SPRITE_MAX / Math.max(image.width, image.height));
    const w = Math.max(1, Math.round(image.width * fit));
    const h = Math.max(1, Math.round(image.height * fit));
    const out = canvasOf(w, h);
    out.ctx.drawImage(image, 0, 0, w, h);
    return { src: out.canvas.toDataURL('image/png'), w: Math.max(1, w / 2), h: Math.max(1, h / 2) };
  }

  // A backdrop covers the whole stage; what hangs over the edges is cut off, the same on both sides.
  function backdropPicture(image) {
    const W = C.STAGE.W;
    const H = C.STAGE.H;
    const scale = C.util.clamp(Math.min(image.width / W, image.height / H), 1, 2);
    const out = canvasOf(Math.round(W * scale), Math.round(H * scale));
    const cover = Math.max(out.canvas.width / image.width, out.canvas.height / image.height);
    const w = image.width * cover;
    const h = image.height * cover;
    out.ctx.drawImage(image, (out.canvas.width - w) / 2, (out.canvas.height - h) / 2, w, h);
    return { src: out.canvas.toDataURL('image/png'), w: W, h: H };
  }

  // Resolves to {name, src, w, h}; rejects with an Error whose message can be shown.
  async function read(file, options) {
    if (file.size > MAX_BYTES) throw new Error(TEXT.tooBig);
    let bytes;
    try {
      bytes = new Uint8Array(await file.slice(0, 1024).arrayBuffer());
    } catch (err) {
      throw new Error(TEXT.broken);
    }
    if (!kindOf(bytes)) throw new Error(looksLikeSvg(file, bytes) ? TEXT.svg : TEXT.notPicture);
    let image;
    try {
      image = await window.createImageBitmap(file);
    } catch (err) {
      throw new Error(TEXT.broken);
    }
    try {
      const made = options && options.backdrop ? backdropPicture(image) : spritePicture(image);
      made.name = niceName(file.name);
      return made;
    } catch (err) {
      throw new Error(TEXT.broken);
    } finally {
      image.close();
    }
  }

  function ask(options) {
    const input = document.getElementById('file-image');
    const choose = el('button', { type: 'button', class: 'key key-primary', autofocus: true, text: 'Choose a file' });
    const error = el('p', { class: 'cl-error', role: 'alert' });
    const body = el('div', { class: 'upload' }, [
      el('p', { text: 'The picture stays on this device.' }),
      el('p', { class: 'hint-text', text: 'PNG, JPEG, WebP or GIF, up to 10 MB. A large picture is made smaller.' }),
      choose, error
    ]);
    const dialog = C.Dialogs.open({
      title: 'Upload a picture', body: body, buttons: [{ label: 'Cancel', value: null }]
    });
    choose.addEventListener('click', function () {
      error.textContent = '';
      input.value = '';
      input.click();
    });
    input.onchange = async function () {
      const file = input.files && input.files[0];
      if (!file) return;
      try {
        dialog.close(await read(file, options));
      } catch (err) {
        error.textContent = err.message;
        choose.focus();
      }
    };
    return dialog.closed.then(function (value) {
      input.onchange = null;
      input.value = '';
      return value;
    });
  }

  // options: {backdrop:true} for a stage picture. Resolves to {name, src, w, h}, or null if cancelled.
  function chooseImage(options) {
    if (busy) return Promise.resolve(null);
    busy = ask(options).finally(function () { busy = null; });
    return busy;
  }

  C.Upload = { init: function () {}, chooseImage: chooseImage };
})(globalThis.Clackety = globalThis.Clackety || {});
