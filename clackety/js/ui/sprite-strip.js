// js/ui/sprite-strip.js
// Owner: task 5. C.SpriteStrip: the row of sprite tiles, the stage tile and the details form, drawn from the Store.
(function (C) {
  'use strict';

  const FIELDS = { 'sd-name': 'name', 'sd-x': 'x', 'sd-y': 'y', 'sd-heading': 'heading', 'sd-size': 'size' };
  let drawWaiting = false;

  const $ = function (id) { return document.getElementById(id); };
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  function picture(target) {
    const costume = target.costumes.find(function (c) { return c.id === target.costume; }) || target.costumes[0];
    return C.Assets.resolve(costume.src) || '';
  }

  // The editor may hold changes it has not written yet; blocks must be current before sprites are copied or removed.
  function saveBlocks() {
    if (C.Editor && C.Editor.save) C.Editor.save();
  }

  // ---------- tiles ----------

  function tiles() {
    return Array.prototype.slice.call($('sprite-strip').querySelectorAll('.sprite-tile'))
      .concat([$('stage-tile')]);
  }

  function fillTile(tile, target) {
    let img = tile.querySelector('img');
    let name = tile.querySelector('.tile-name');
    if (!img) {
      img = el('img', { alt: '', draggable: 'false' });
      name = el('span', { class: 'tile-name' });
      tile.append(img, name);
    }
    const src = picture(target);
    if (img.getAttribute('src') !== src) img.setAttribute('src', src);
    name.textContent = target.name;
    tile.classList.toggle('is-hidden-sprite', !target.visible);
    tile.title = target.visible ? target.name : target.name + ' (hidden)';
  }

  // Tiles are kept and updated, not rebuilt, so the keyboard focus stays where it is.
  function drawTiles() {
    const strip = $('sprite-strip');
    const front = C.Store.sprites().slice().reverse();
    const old = new Map();
    strip.querySelectorAll('.sprite-tile').forEach(function (tile) { old.set(tile.dataset.spriteId, tile); });
    front.forEach(function (sprite, i) {
      let tile = old.get(sprite.id);
      old.delete(sprite.id);
      if (!tile) {
        tile = el('button', { type: 'button', role: 'option', class: 'key sprite-tile', 'data-sprite-id': sprite.id });
      }
      fillTile(tile, sprite);
      if (strip.children[i] !== tile) strip.insertBefore(tile, strip.children[i] || null);
    });
    old.forEach(function (tile) { tile.remove(); });

    const stage = C.Store.stage();
    fillTile($('stage-tile'), stage);
    $('stage-tile').dataset.spriteId = stage.id;

    const current = C.Store.currentId;
    tiles().forEach(function (tile) {
      const chosen = tile.dataset.spriteId === current;
      tile.tabIndex = chosen ? 0 : -1;
      tile.classList.toggle('is-selected', chosen);
      tile.setAttribute(tile.id === 'stage-tile' ? 'aria-pressed' : 'aria-selected', String(chosen));
    });
    $('sprite-empty').hidden = front.length > 0;

    const names = front.map(function (s) { return s.name; });
    $('stage-canvas').setAttribute('aria-label',
      names.length ? 'Stage. Sprites: ' + names.join(', ') + '.' : 'Stage. No sprites.');
  }

  // ---------- details ----------

  function round(n) { return String(Math.round(n * 100) / 100); }

  function setValue(input, value) {
    if (input !== document.activeElement || input.dataset.spriteId !== C.Store.currentId) input.value = value;
    input.dataset.spriteId = C.Store.currentId;
  }

  function drawDetails() {
    const target = C.Store.current();
    const isStage = !target || target.kind === 'stage';
    $('sprite-details').hidden = isStage;
    $('backdrop-details').hidden = !isStage;
    if (!target) return;
    if (isStage) {
      const costume = target.costumes.find(function (c) { return c.id === target.costume; }) || target.costumes[0];
      $('backdrop-name').textContent = costume.name;
      return;
    }
    setValue($('sd-name'), target.name);
    ['x', 'y', 'heading', 'size'].forEach(function (key) { setValue($('sd-' + key), round(target[key])); });
    $('sd-visible').checked = target.visible;
    $('sd-turn').value = target.turnStyle;
  }

  function draw() {
    drawWaiting = false;
    if (!C.Store.getProject()) return;
    drawTiles();
    drawDetails();
  }

  function drawSoon() {
    if (drawWaiting) return;
    drawWaiting = true;
    Promise.resolve().then(draw);
  }

  // Writes one field to the Store, then shows what the Store kept (limits applied).
  function commit(input) {
    const key = FIELDS[input.id];
    const id = input.dataset.spriteId;
    const target = id && C.Store.sprite(id);
    if (!target || target.kind === 'stage') return;
    const patch = {};
    patch[key] = input.value;
    C.Store.updateSprite(id, patch);
    input.value = key === 'name' ? target.name : round(target[key]);
  }

  // ---------- add, copy, delete ----------

  // Spots tried in turn, so that a new sprite does not land on top of one that is there.
  const SPOTS = [[0, 0], [120, 0], [-120, 0], [0, 110], [0, -110], [120, 110], [-120, 110], [120, -110], [-120, -110],
    [240, 0], [-240, 0]];

  function freeSpot() {
    return SPOTS.find(function (at) {
      return C.Store.sprites().every(function (s) { return Math.hypot(s.x - at[0], s.y - at[1]) >= 60; });
    }) || SPOTS[0];
  }

  function addSprite(options) {
    const spot = freeSpot();
    const sprite = C.Store.addSprite(options);
    C.Store.updateSprite(sprite.id, { x: spot[0], y: spot[1] });
    return sprite;
  }

  function added(sprite) {
    C.Shell.announce('Added ' + sprite.name + '.');
    const tile = $('sprite-strip').querySelector('[data-sprite-id="' + sprite.id + '"]');
    draw();
    const made = tile || $('sprite-strip').querySelector('[data-sprite-id="' + sprite.id + '"]');
    if (made) made.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  }

  async function chooseSprite() {
    const asset = await C.AssetPicker.pickSprite();
    if (!asset) return;
    saveBlocks();
    added(addSprite({
      name: asset.name,
      costumes: asset.costumes.map(function (c) {
        return { name: c.name, src: 'asset:' + asset.id + '/' + c.id, w: c.w, h: c.h };
      })
    }));
  }

  function drawSprite() {
    saveBlocks();
    const before = C.Store.currentId;
    const sprite = addSprite({ name: 'Sprite', costumes: [{ name: 'drawing', w: 96, h: 96 }] });
    added(sprite);
    // Cancel takes the empty sprite away again and goes back to the one that was chosen.
    C.CostumeEditor.open(sprite.id, sprite.costumes[0].id).then(function (kept) {
      if (kept || !C.Store.sprite(sprite.id)) return;
      C.Store.deleteSprite(sprite.id);
      if (C.Store.sprite(before)) C.Store.select(before);
      focusSelected();
    });
  }

  async function uploadSprite() {
    const image = await C.Upload.chooseImage();
    if (!image) return;
    saveBlocks();
    added(addSprite({ name: image.name, costumes: [image] }));
  }

  function addMenu() {
    const items = [{ label: 'Choose a sprite', icon: 'stage', fn: chooseSprite }];
    if (C.CostumeEditor && C.CostumeEditor.open) items.push({ label: 'Draw a sprite', icon: 'pen', fn: drawSprite });
    if (C.Upload && C.Upload.chooseImage) items.push({ label: 'Upload a picture', icon: 'upload', fn: uploadSprite });
    C.Dialogs.menu($('btn-add-sprite'), items);
  }

  function focusSelected() {
    draw();
    const tile = tiles().find(function (t) { return t.dataset.spriteId === C.Store.currentId; });
    if (tile) tile.focus();
  }

  function duplicate() {
    saveBlocks();
    const copy = C.Store.duplicateSprite(C.Store.currentId);
    if (!copy) return;
    // A little to one side, so that both can be seen.
    C.Store.updateSprite(copy.id, { x: copy.x + (copy.x > 250 ? -40 : 40) });
    added(copy);
  }

  function listNames(names) {
    return names.length < 2 ? names.join('') : names.slice(0, -1).join(', ') + ' and ' + names[names.length - 1];
  }

  function remove() {
    const target = C.Store.current();
    if (!target || target.kind === 'stage') return;
    saveBlocks();
    const name = target.name;
    const result = C.Store.deleteSprite(target.id);
    if (!result) return;
    if (result.blockedBy) {
      const many = result.blockedBy.length > 1;
      C.Dialogs.alert(listNames(result.blockedBy) + (many ? ' have' : ' has') + ' blocks that use ' + name +
        '. Take those blocks out first.', 'Can’t delete ' + name + ' yet');
      return;
    }
    focusSelected();
    C.Shell.announce('Deleted ' + name + '.');
    C.Dialogs.toast('Deleted ' + name + '.', {
      action: {
        label: 'Undo',
        fn: function () {
          saveBlocks();
          if (result()) {
            focusSelected();
            C.Shell.announce(name + ' is back.');
          }
        }
      }
    });
  }

  // ---------- start ----------

  function arrows(event) {
    const list = tiles();
    const at = list.indexOf(event.target);
    if (at < 0) return;
    let next;
    if (event.key === 'ArrowRight' || event.key === 'ArrowDown') next = Math.min(at + 1, list.length - 1);
    else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') next = Math.max(at - 1, 0);
    else if (event.key === 'Home') next = 0;
    else if (event.key === 'End') next = list.length - 1;
    else return;
    event.preventDefault();
    const tile = list[next];
    C.Store.select(tile.dataset.spriteId);
    draw();
    tile.focus();
  }

  function init() {
    const row = $('sprite-row');
    row.addEventListener('click', function (event) {
      const tile = event.target.closest('.sprite-tile, #stage-tile');
      if (!tile) return;
      saveBlocks();
      C.Store.select(tile.dataset.spriteId);
      draw();
    });
    row.addEventListener('keydown', arrows);

    const form = $('sprite-details');
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const input = document.activeElement;
      if (input && FIELDS[input.id]) commit(input);
    });
    Object.keys(FIELDS).forEach(function (id) {
      const input = $(id);
      input.addEventListener('change', function () { commit(input); });
      // Leaving a box always shows the kept value, even when nothing "changed".
      input.addEventListener('blur', drawSoon);
      input.addEventListener('keydown', function (event) {
        if (event.key !== 'Enter') return;
        event.preventDefault();
        commit(input);
      });
    });
    $('sd-visible').addEventListener('change', function () {
      C.Store.updateSprite(C.Store.currentId, { visible: $('sd-visible').checked });
    });
    $('sd-turn').addEventListener('change', function () {
      C.Store.updateSprite(C.Store.currentId, { turnStyle: $('sd-turn').value });
    });
    $('btn-add-sprite').addEventListener('click', addMenu);
    $('btn-duplicate-sprite').addEventListener('click', duplicate);
    $('btn-delete-sprite').addEventListener('click', remove);

    C.Bus.on('project:loaded', drawSoon);
    C.Bus.on('sprite:selected', drawSoon);
    C.Bus.on('project:changed', function (detail) {
      if (detail.what === 'sprites' || detail.what === 'sprite' || detail.what === 'costumes') drawSoon();
    });
    draw();
  }

  C.SpriteStrip = { init: init };
})(globalThis.Clackety = globalThis.Clackety || {});
