// js/ui/costume-editor.js
// Owner: task 11. C.CostumeEditor: draw and manage a sprite's costumes or the stage's backdrops.
// Everything happens on a copy; the Store changes only when Done is pressed.
(function (C) {
  'use strict';

  // The picture the Store gives a costume made with none. It is not see-through, so it is never painted
  // or shown here, and it is replaced when the costume is saved.
  const STORE_BLANK = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNgYGBgAAAABQABeqhXUAAAAABJRU5ErkJggg==';
  const MAX_COSTUMES = 40;
  const NAME_MAX = 24;
  const SPRITE_UNITS = 96;         // the drawing area of a sprite is at least this many stage units square
  const SPRITE_PIXELS = 384;       // and never more than this many pixels across
  const TOOLS = [
    ['pen', 'Pen'], ['line', 'Line'], ['box', 'Box'], ['circle', 'Circle'],
    ['fill', 'Fill'], ['eraser', 'Eraser'], ['move', 'Move']
  ];
  // Paint colours (not interface colours).
  const COLOURS = [
    ['#1b2430', 'Ink'], ['#ffffff', 'White'], ['#8a8f98', 'Grey'], ['#c9ccd1', 'Pale grey'], ['#d7372f', 'Red'],
    ['#f07c2e', 'Orange'], ['#f5c542', 'Yellow'], ['#fbe9a6', 'Cream'], ['#7cb342', 'Light green'], ['#1f6b3a', 'Green'],
    ['#1a9e96', 'Teal'], ['#6ec6f0', 'Sky blue'], ['#2563c9', 'Blue'], ['#1f2f75', 'Navy'], ['#7a3e9d', 'Purple'],
    ['#c2458f', 'Plum'], ['#f4a3b8', 'Pink'], ['#8d5a33', 'Brown'], ['#c99b6d', 'Tan'], ['#f6d0b1', 'Peach']
  ];

  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  let session = null;              // the open editor, or null
  let tool = 'pen';
  let colour = COLOURS[0][0];
  let size = 4;

  // ---------- pictures ----------

  function newCanvas(w, h) {
    const canvas = document.createElement('canvas');
    canvas.width = w;
    canvas.height = h;
    return canvas;
  }

  function emptyPicture() { return newCanvas(1, 1).toDataURL('image/png'); }

  // The drawing area for one costume: canvas pixels and how many pixels make one stage unit.
  function area(item) {
    if (session.isStage) return { w: C.STAGE.W * 2, h: C.STAGE.H * 2, k: 2 };
    const units = Math.max(SPRITE_UNITS, Math.ceil(item.w), Math.ceil(item.h));
    const k = Math.min(2, SPRITE_PIXELS / units);
    const side = Math.round(units * k);
    return { w: side, h: side, k: k };
  }

  // Gives the costume its own canvas, the first time it is looked at.
  function prepare(item) {
    if (item.ready) return item.ready;
    const a = area(item);
    item.k = a.k;
    item.canvas = newCanvas(a.w, a.h);
    item.ctx = item.canvas.getContext('2d', { willReadFrequently: true });
    item.ready = C.Images.load(item.src).then(function (img) {
      const w = session && session.isStage ? a.w : item.w * a.k;
      const h = session && session.isStage ? a.h : item.h * a.k;
      if (!item.empty) item.ctx.drawImage(img, (a.w - w) / 2, (a.h - h) / 2, w, h);
      item.loaded = true;
    });
    return item.ready;
  }

  // The smallest box, centred like the drawing area, that holds everything drawn and the costume's old size.
  // Keeping it centred keeps the turning point where it was.
  function trimmed(item) {
    const W = item.canvas.width;
    const H = item.canvas.height;
    const data = item.ctx.getImageData(0, 0, W, H).data;
    let reachX = 0;
    let reachY = 0;
    let any = false;
    for (let y = 0; y < H; y++) {
      for (let x = 0; x < W; x++) {
        if (!data[(y * W + x) * 4 + 3]) continue;
        any = true;
        reachX = Math.max(reachX, W / 2 - x, x + 1 - W / 2);
        reachY = Math.max(reachY, H / 2 - y, y + 1 - H / 2);
      }
    }
    if (!any) return { canvas: item.canvas, w: item.w, h: item.h };
    const keepW = item.fresh ? 0 : item.w;
    const keepH = item.fresh ? 0 : item.h;
    const w = Math.min(W / item.k, Math.max(keepW, 2 * Math.ceil(reachX / item.k)));
    const h = Math.min(H / item.k, Math.max(keepH, 2 * Math.ceil(reachY / item.k)));
    const out = newCanvas(Math.round(w * item.k), Math.round(h * item.k));
    out.getContext('2d').drawImage(item.canvas, (out.width - W) / 2, (out.height - H) / 2);
    return { canvas: out, w: w, h: h };
  }

  // What Done writes for a costume that was drawn on.
  function result(item) {
    if (session.isStage) return { src: item.canvas.toDataURL('image/png'), w: C.STAGE.W, h: C.STAGE.H };
    const cut = trimmed(item);
    return { src: cut.canvas.toDataURL('image/png'), w: cut.w, h: cut.h };
  }

  function changed(item) { return !!item.ready && item.undo.length > 0; }

  // ---------- painting ----------

  function rgb(hex) {
    return [1, 3, 5].map(function (at) { return parseInt(hex.slice(at, at + 2), 16); });
  }

  function setBrush(ctx, k) {
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.lineWidth = size * k;
    ctx.strokeStyle = colour;
    ctx.fillStyle = colour;
    ctx.globalCompositeOperation = tool === 'eraser' ? 'destination-out' : 'source-over';
  }

  function segment(ctx, a, b) {
    ctx.beginPath();
    ctx.moveTo(a.x, a.y);
    // A line of no length draws nothing in some browsers, so a tap gets a tiny one.
    ctx.lineTo(b.x === a.x && b.y === a.y ? b.x + 0.01 : b.x, b.y);
    ctx.stroke();
  }

  function shape(ctx, a, b) {
    if (tool === 'line') { segment(ctx, a, b); return; }
    ctx.beginPath();
    if (tool === 'box') {
      ctx.rect(Math.min(a.x, b.x), Math.min(a.y, b.y), Math.abs(b.x - a.x), Math.abs(b.y - a.y));
    } else {
      ctx.ellipse((a.x + b.x) / 2, (a.y + b.y) / 2, Math.abs(b.x - a.x) / 2, Math.abs(b.y - a.y) / 2, 0, 0, Math.PI * 2);
    }
    ctx.stroke();
  }

  // Fills the patch of like colour around (x, y). Returns false when nothing would change.
  function flood(item, x, y) {
    const W = item.canvas.width;
    const H = item.canvas.height;
    const picture = item.ctx.getImageData(0, 0, W, H);
    const d = picture.data;
    const start = y * W + x;
    const from = [d[start * 4], d[start * 4 + 1], d[start * 4 + 2], d[start * 4 + 3]];
    const to = rgb(colour);
    if (from[3] === 255 && from[0] === to[0] && from[1] === to[1] && from[2] === to[2]) return false;
    const empty = from[3] < 16;
    function like(p) {
      const i = p * 4;
      if (empty) return d[i + 3] < 128;
      return Math.abs(d[i] - from[0]) <= 48 && Math.abs(d[i + 1] - from[1]) <= 48 &&
        Math.abs(d[i + 2] - from[2]) <= 48 && Math.abs(d[i + 3] - from[3]) <= 48;
    }
    const seen = new Uint8Array(W * H);   // 1 = in the patch, 2 = on its rim
    const todo = [start];
    seen[start] = 1;
    const rim = [];
    function visit(p) {
      if (seen[p]) return;
      if (like(p)) {
        seen[p] = 1;
        todo.push(p);
      } else {
        seen[p] = 2;
        rim.push(p);
      }
    }
    while (todo.length) {
      const p = todo.pop();
      const px = p % W;
      if (px > 0) visit(p - 1);
      if (px < W - 1) visit(p + 1);
      if (p >= W) visit(p - W);
      if (p < W * (H - 1)) visit(p + W);
      const i = p * 4;
      d[i] = to[0];
      d[i + 1] = to[1];
      d[i + 2] = to[2];
      d[i + 3] = 255;
    }
    // Soft edges next to an empty patch get the colour put behind them, so no pale ring is left.
    if (empty) {
      rim.forEach(function (p) {
        const i = p * 4;
        const a = d[i + 3] / 255;
        for (let c = 0; c < 3; c++) d[i + c] = Math.round(d[i + c] * a + to[c] * (1 - a));
        d[i + 3] = 255;
      });
    }
    item.ctx.putImageData(picture, 0, 0);
    return true;
  }

  // ---------- undo ----------

  function snapshot(item) {
    return item.ctx.getImageData(0, 0, item.canvas.width, item.canvas.height);
  }

  function remember(item, before) {
    item.undo.push(before);
    if (item.undo.length > (session.isStage ? 20 : 40)) item.undo.shift();
    item.redo.length = 0;
  }

  function step(from, to) {
    const item = session.item;
    if (!item.loaded || session.stroke || !item[from].length) return;
    item[to].push(snapshot(item));
    item.ctx.putImageData(item[from].pop(), 0, 0);
    refresh();
  }

  function undo() { step('undo', 'redo'); }
  function redo() { step('redo', 'undo'); }

  function clear() {
    const item = session.item;
    if (!item.loaded || session.stroke) return;
    remember(item, snapshot(item));
    item.ctx.clearRect(0, 0, item.canvas.width, item.canvas.height);
    refresh();
  }

  // ---------- pointer ----------

  function point(event) {
    const canvas = session.item.canvas;
    const box = canvas.getBoundingClientRect();
    return {
      x: (event.clientX - box.left) * canvas.width / box.width,
      y: (event.clientY - box.top) * canvas.height / box.height
    };
  }

  function down(event) {
    const item = session.item;
    if (session.stroke || !item.loaded || event.button !== 0) return;
    event.preventDefault();
    const at = point(event);
    if (tool === 'fill') {
      const before = snapshot(item);
      const x = C.util.clamp(Math.floor(at.x), 0, item.canvas.width - 1);
      const y = C.util.clamp(Math.floor(at.y), 0, item.canvas.height - 1);
      if (flood(item, x, y)) remember(item, before);
      refresh();
      return;
    }
    try { item.canvas.setPointerCapture(event.pointerId); } catch (err) { /* the pointer has already gone */ }
    const stroke = { id: event.pointerId, item: item, before: snapshot(item), start: at, last: at };
    session.stroke = stroke;
    if (tool === 'pen' || tool === 'eraser') {
      item.ctx.save();
      setBrush(item.ctx, item.k);
      segment(item.ctx, at, at);
      item.ctx.restore();
    } else if (tool === 'move') {
      stroke.copy = newCanvas(item.canvas.width, item.canvas.height);
      stroke.copy.getContext('2d').drawImage(item.canvas, 0, 0);
    }
  }

  function drawTo(stroke, at) {
    const item = stroke.item;
    const ctx = item.ctx;
    ctx.save();
    if (tool === 'move') {
      const dx = Math.round(at.x - stroke.start.x);
      const dy = Math.round(at.y - stroke.start.y);
      ctx.clearRect(0, 0, item.canvas.width, item.canvas.height);
      ctx.drawImage(stroke.copy, dx, dy);
      stroke.moved = dx !== 0 || dy !== 0;
    } else {
      setBrush(ctx, item.k);
      if (tool === 'pen' || tool === 'eraser') {
        segment(ctx, stroke.last, at);
      } else {
        ctx.putImageData(stroke.before, 0, 0);
        stroke.moved = Math.hypot(at.x - stroke.start.x, at.y - stroke.start.y) >= 2;
        if (stroke.moved) shape(ctx, stroke.start, at);
      }
    }
    ctx.restore();
    stroke.last = at;
  }

  function move(event) {
    const stroke = session.stroke;
    if (!stroke || event.pointerId !== stroke.id) return;
    event.preventDefault();
    drawTo(stroke, point(event));
  }

  // keep: false puts the picture back (the browser took the touch away).
  function finish(keep) {
    const stroke = session.stroke;
    if (!stroke) return;
    session.stroke = null;
    const freehand = tool === 'pen' || tool === 'eraser';
    if (keep && (freehand || stroke.moved)) remember(stroke.item, stroke.before);
    else stroke.item.ctx.putImageData(stroke.before, 0, 0);
    refresh();
  }

  function up(event) {
    const stroke = session && session.stroke;
    if (!stroke || event.pointerId !== stroke.id) return;
    drawTo(stroke, point(event));
    finish(true);
  }

  function cancel(event) {
    if (session && session.stroke && event.pointerId === session.stroke.id) finish(false);
  }

  // ---------- the costume list ----------

  function freeName(wanted, except) {
    const taken = session.items.filter(function (i) { return i !== except; }).map(function (i) { return i.name.toLowerCase(); });
    const start = String(wanted).trim().slice(0, NAME_MAX).trim() || session.noun;
    if (taken.indexOf(start.toLowerCase()) < 0) return start;
    const base = start.replace(/ \d+$/, '');
    for (let n = 2; ; n++) {
      const tail = ' ' + n;
      const next = base.slice(0, NAME_MAX - tail.length).trim() + tail;
      if (taken.indexOf(next.toLowerCase()) < 0) return next;
    }
  }

  function makeItem(spec) {
    return {
      key: ++session.keys, id: spec.id || null, name: spec.name, src: spec.src, w: spec.w, h: spec.h,
      fresh: !!spec.fresh || spec.src === STORE_BLANK, empty: spec.src === STORE_BLANK, ready: null, loaded: false, canvas: null, undo: [], redo: []
    };
  }

  function thumbSrc(item) {
    if (!changed(item)) return (!item.empty && C.Assets.resolve(item.src)) || emptyPicture();
    const small = session.isStage ? newCanvas(128, 80) : newCanvas(96, 96);
    const ctx = small.getContext('2d');
    ctx.drawImage(item.canvas, 0, 0, small.width, small.height);
    return small.toDataURL('image/png');
  }

  function drawList() {
    const list = session.ui.list;
    const old = new Map();
    Array.prototype.forEach.call(list.children, function (row) { old.set(Number(row.dataset.key), row); });
    session.items.forEach(function (item, i) {
      let row = old.get(item.key);
      old.delete(item.key);
      if (!row) {
        row = el('li', { 'data-key': item.key }, [
          el('button', { type: 'button', class: 'key ce-item' }, [el('img', { alt: '', draggable: 'false' }), el('span')])
        ]);
        row.firstChild.addEventListener('click', function () { show(item); });
      }
      const button = row.firstChild;
      const src = thumbSrc(item);
      if (button.firstChild.getAttribute('src') !== src) button.firstChild.setAttribute('src', src);
      button.lastChild.textContent = item.name;
      button.title = item.name;
      button.setAttribute('aria-pressed', String(item === session.item));
      if (list.children[i] !== row) list.insertBefore(row, list.children[i] || null);
    });
    old.forEach(function (row) { row.remove(); });
  }

  function able(button, yes, why) {
    button.setAttribute('aria-disabled', String(!yes));
    button.title = yes || !why ? button.dataset.label : why;
  }

  // Brings the list and the buttons up to date.
  function refresh() {
    const ui = session.ui;
    const item = session.item;
    drawList();
    able(ui.undo, item.undo.length > 0);
    able(ui.redo, item.redo.length > 0);
    able(ui.remove, session.items.length > 1,
      (session.isStage ? 'The stage needs at least one backdrop.' : 'A sprite needs at least one costume.'));
    const room = session.items.length < MAX_COSTUMES;
    const full = 'There is room for ' + MAX_COSTUMES + ' at most.';
    [ui.copy, ui.blank, ui.library, ui.upload].forEach(function (b) { able(b, room, full); });
    ui.note.textContent = session.items.length > 1 ? '' :
      (session.isStage ? 'The last backdrop can’t be deleted.' : 'The last costume can’t be deleted.');
  }

  function show(item) {
    finish(true);
    session.item = item;
    prepare(item).then(function () {
      if (!session || session.item !== item) return;
      const canvas = item.canvas;
      canvas.className = 'ce-canvas';
      canvas.setAttribute('role', 'img');
      canvas.setAttribute('aria-label', 'Drawing area: ' + item.name);
      if (!item.listening) {
        item.listening = true;
        canvas.addEventListener('pointerdown', down);
        canvas.addEventListener('pointermove', move);
        canvas.addEventListener('pointerup', up);
        canvas.addEventListener('pointercancel', cancel);
      }
      session.ui.paper.replaceChildren(canvas);
      refresh();
    });
    refresh();
  }

  function addItem(spec) {
    if (!session || session.items.length >= MAX_COSTUMES) return null;
    spec.name = freeName(spec.name);
    const item = makeItem(spec);
    session.items.push(item);
    show(item);
    const row = session.ui.list.lastElementChild;
    if (row) row.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    return item;
  }

  function addBlank() {
    if (session.isStage) {
      const white = newCanvas(C.STAGE.W, C.STAGE.H);
      const ctx = white.getContext('2d');
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, white.width, white.height);
      addItem({ name: 'backdrop', src: white.toDataURL('image/png'), w: C.STAGE.W, h: C.STAGE.H });
    } else {
      addItem({ name: 'costume', src: emptyPicture(), w: SPRITE_UNITS, h: SPRITE_UNITS, fresh: true });
    }
  }

  async function addFromLibrary() {
    const mine = session;
    const made = await (mine.isStage ? C.AssetPicker.pickBackdrop() : C.AssetPicker.pickCostume());
    if (made && session === mine) addItem({ name: made.name, src: made.src, w: made.w, h: made.h });
  }

  async function addUpload() {
    const mine = session;
    const made = await C.Upload.chooseImage({ backdrop: mine.isStage });
    if (made && session === mine) addItem(made);
  }

  function copy() {
    const item = session.item;
    if (!item.loaded || session.items.length >= MAX_COSTUMES) return;
    let spec = { name: item.name, src: item.empty ? emptyPicture() : item.src, w: item.w, h: item.h, fresh: item.fresh };
    if (changed(item)) {
      const now = result(item);
      spec = { name: item.name, src: now.src, w: now.w, h: now.h };
    }
    addItem(spec);
  }

  async function rename() {
    const mine = session;
    const item = mine.item;
    const text = await C.Dialogs.prompt({
      title: 'Rename ' + mine.noun, label: 'New name', value: item.name, max: NAME_MAX,
      validate: function (value) {
        const name = value.trim().toLowerCase();
        if (!name) return 'Type a name first.';
        const clash = mine.items.some(function (other) { return other !== item && other.name.toLowerCase() === name; });
        return clash ? 'There is already a ' + mine.noun + ' with that name.' : null;
      }
    });
    if (text === null || session !== mine) return;
    item.name = text.trim();
    if (item.canvas) item.canvas.setAttribute('aria-label', 'Drawing area: ' + item.name);
    refresh();
  }

  function remove() {
    if (session.items.length < 2) return;
    finish(false);
    const at = session.items.indexOf(session.item);
    const gone = session.items.splice(at, 1)[0];
    C.Shell.announce('Deleted ' + gone.name + '.');
    show(session.items[Math.max(0, at - 1)]);
  }

  // ---------- the dialog ----------

  // An action button. It stays focusable when it cannot be used, so the keyboard does not lose its place.
  function button(label, icon, fn, iconOnly) {
    const node = el('button', {
      type: 'button', class: 'key' + (iconOnly ? ' key-icon' : ''), 'data-label': label,
      'aria-label': label, title: label
    }, [C.Icons.get(icon), iconOnly ? null : el('span', { text: label })]);
    node.addEventListener('click', function () {
      if (node.getAttribute('aria-disabled') !== 'true') fn();
    });
    return node;
  }

  function buildTools(ui) {
    const tools = el('div', { class: 'ce-tools', role: 'group', 'aria-label': 'Tools' });
    TOOLS.forEach(function (t) {
      const node = el('button', {
        type: 'button', class: 'key ce-tool', 'data-tool': t[0], 'aria-pressed': String(t[0] === tool), title: t[1]
      }, [C.Icons.get(t[0]), el('span', { text: t[1] })]);
      node.addEventListener('click', function () {
        finish(true);
        tool = t[0];
        tools.querySelectorAll('.ce-tool').forEach(function (b) {
          b.setAttribute('aria-pressed', String(b === node));
        });
        ui.paper.dataset.tool = tool;
      });
      tools.appendChild(node);
    });
    return tools;
  }

  function buildColours() {
    const holder = el('div', { class: 'ce-colours', role: 'group', 'aria-label': 'Colour' });
    const own = el('input', { type: 'color', class: 'ce-own', value: colour });
    function choose(value) {
      colour = value;
      own.value = value;
      holder.querySelectorAll('.ce-swatch').forEach(function (b) {
        b.setAttribute('aria-pressed', String(b.dataset.colour === value));
      });
    }
    COLOURS.forEach(function (c) {
      const swatch = el('button', {
        type: 'button', class: 'ce-swatch', 'data-colour': c[0], 'aria-label': c[1], title: c[1],
        'aria-pressed': String(c[0] === colour)
      }, [C.Icons.get('tick')]);
      swatch.style.backgroundColor = c[0];
      const parts = rgb(c[0]);
      if (parts[0] * 0.3 + parts[1] * 0.6 + parts[2] * 0.1 < 140) swatch.classList.add('is-dark');
      swatch.addEventListener('click', function () { choose(c[0]); });
      holder.appendChild(swatch);
    });
    own.addEventListener('input', function () { choose(own.value.toLowerCase()); });
    return el('div', { class: 'ce-paint' }, [holder, el('label', { class: 'ce-own-row' }, [own, el('span', { text: 'My own colour' })])]);
  }

  function buildSize() {
    const shown = el('output', { class: 'ce-size-value', for: 'ce-size', text: String(size) });
    const range = el('input', { type: 'range', id: 'ce-size', min: '1', max: '40', step: '1', value: String(size) });
    range.addEventListener('input', function () {
      size = Number(range.value);
      shown.textContent = range.value;
    });
    return el('div', { class: 'ce-size' }, [el('label', { for: 'ce-size', text: 'Size' }), range, shown]);
  }

  function build() {
    const ui = {};
    ui.list = el('ul', { class: 'ce-list', 'aria-label': session.isStage ? 'Backdrops' : 'Costumes' });
    ui.rename = button('Rename', 'edit', rename);
    ui.copy = button('Copy', 'copy', copy);
    ui.remove = button('Delete', 'trash', remove);
    ui.blank = button('Add blank', 'plus', addBlank);
    ui.library = button('From library', 'stage', addFromLibrary);
    ui.upload = button('Upload', 'upload', addUpload);
    ui.note = el('p', { class: 'hint-text ce-note' });
    ui.paper = el('div', { class: 'ce-paper', 'data-tool': tool });
    ui.undo = button('Undo', 'undo', undo, true);
    ui.redo = button('Redo', 'redo', redo, true);
    ui.clear = button('Clear', 'trash', clear);
    session.ui = ui;
    return el('div', { class: 'ce' + (session.isStage ? ' ce-stage' : '') }, [
      el('div', { class: 'ce-side' }, [
        ui.list,
        el('div', { class: 'ce-actions' }, [ui.rename, ui.copy, ui.remove, ui.blank, ui.library, ui.upload]),
        ui.note
      ]),
      el('div', { class: 'ce-board' }, [ui.paper]),
      el('div', { class: 'ce-controls' }, [
        buildTools(ui), buildColours(), buildSize(),
        el('div', { class: 'ce-history' }, [ui.undo, ui.redo, ui.clear])
      ])
    ]);
  }

  function keys(event) {
    if (!(event.ctrlKey || event.metaKey) || event.altKey) return;
    const key = event.key.toLowerCase();
    if (key === 'z' && !event.shiftKey) undo();
    else if (key === 'y' || (key === 'z' && event.shiftKey)) redo();
    else return;
    event.preventDefault();
    event.stopPropagation();
  }

  // ---------- saving ----------

  function apply(done) {
    const Store = C.Store;
    const id = done.targetId;
    const target = Store.sprite(id);
    if (!target) return;
    const kept = new Set(done.items.map(function (i) { return i.id; }));
    const gone = target.costumes.map(function (c) { return c.id; }).filter(function (c) { return !kept.has(c); });
    // The Store never lets the last costume go, so some may have to wait until the new ones are in.
    const later = gone.filter(function (c) { return !Store.deleteCostume(id, c); });
    // Names first move out of each other's way, so that two can be swapped.
    const renamed = done.items.filter(function (item) {
      const now = item.id && target.costumes.find(function (c) { return c.id === item.id; });
      return now && now.name !== item.name;
    });
    renamed.forEach(function (item) { Store.updateCostume(id, item.id, { name: '~' + item.key + ' ' + Date.now() }); });
    done.items.forEach(function (item) {
      if (item.id) {
        const patch = item.saved || {};
        patch.name = item.name;
        Store.updateCostume(id, item.id, patch);
      } else {
        const spec = item.saved || { src: item.src, w: item.w, h: item.h };
        const made = Store.addCostume(id, { name: item.name, src: spec.src, w: spec.w, h: spec.h });
        if (!made && later.length) Store.deleteCostume(id, later.shift());
        const added = made || Store.addCostume(id, { name: item.name, src: spec.src, w: spec.w, h: spec.h });
        if (added) item.id = added.id;
      }
    });
    later.forEach(function (c) { Store.deleteCostume(id, c); });
    if (done.item.id) Store.updateSprite(id, { costume: done.item.id });
  }

  function open(spriteId, costumeId) {
    const target = C.Store.sprite(spriteId);
    if (!target || session) return Promise.resolve(false);
    const isStage = target.kind === 'stage';
    session = { targetId: spriteId, isStage: isStage, noun: isStage ? 'backdrop' : 'costume', items: [], keys: 0, stroke: null };
    target.costumes.forEach(function (c) {
      session.items.push(makeItem({ id: c.id, name: c.name, src: c.src, w: c.w, h: c.h }));
    });
    const wanted = costumeId || target.costume;
    const first = session.items.find(function (i) { return i.id === wanted; }) || session.items[0];
    session.item = first;
    const body = build();
    const dialog = C.Dialogs.open({
      title: isStage ? 'Backdrops' : 'Costumes of ' + target.name, body: body, className: 'costume-editor',
      buttons: [{ label: 'Cancel', value: null }, { label: 'Done', value: 'done', primary: true }]
    });
    dialog.el.addEventListener('keydown', keys);
    show(first);
    const chosen = session.ui.list.querySelector('[aria-pressed=true]');
    if (chosen) {
      chosen.focus();
      chosen.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }
    return dialog.closed.then(function (value) {
      const done = session;
      finish(value === 'done');
      if (value === 'done') {
        done.items.forEach(function (item) { if (changed(item) || (item.empty && item.loaded)) item.saved = result(item); });
        apply(done);
      }
      session = null;
      return value === 'done';
    });
  }

  function openCurrent() {
    const target = C.Store.current();
    if (target) open(target.id);
  }

  function init() {
    ['btn-costumes', 'btn-backdrops'].forEach(function (id) {
      const node = document.getElementById(id);
      if (node) node.addEventListener('click', openCurrent);
    });
  }

  C.CostumeEditor = { init: init, open: open };
})(globalThis.Clackety = globalThis.Clackety || {});
