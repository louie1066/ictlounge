// js/ui/asset-picker.js
// Owner: task 5. C.AssetPicker: choose a sprite, costume or backdrop from the built-in library.
(function (C) {
  'use strict';

  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  // items: [{label, src, value}]. Resolves to the chosen value, or null.
  function pick(title, items, wide) {
    const grid = el('div', { class: 'pick-grid' + (wide ? ' pick-wide' : '') });
    const dialog = C.Dialogs.open({
      title: title, body: grid, className: 'picker',
      buttons: [{ label: 'Cancel', value: null }]
    });
    items.forEach(function (item) {
      const button = el('button', { type: 'button', class: 'key pick-item' }, [
        el('img', { src: C.Assets.resolve(item.src), alt: '' }),
        el('span', { text: item.label })
      ]);
      button.addEventListener('click', function () { dialog.close(item.value); });
      grid.appendChild(button);
    });
    if (grid.firstChild) grid.firstChild.focus();
    return dialog.closed;
  }

  function pickSprite() {
    return pick('Choose a sprite', C.Assets.sprites().map(function (s) {
      return { label: s.name, src: 'asset:' + s.id + '/' + s.costumes[0].id, value: s };
    }));
  }

  function pickCostume() {
    const items = [];
    C.Assets.sprites().forEach(function (s) {
      s.costumes.forEach(function (c) {
        const src = 'asset:' + s.id + '/' + c.id;
        items.push({ label: s.name + ': ' + c.name, src: src, value: { name: c.name, src: src, w: c.w, h: c.h } });
      });
    });
    return pick('Choose a costume', items);
  }

  function pickBackdrop() {
    return pick('Choose a backdrop', C.Assets.backdrops().map(function (b) {
      const src = 'asset:backdrop/' + b.id;
      return { label: b.name, src: src, value: { name: b.name, src: src, w: C.STAGE.W, h: C.STAGE.H } };
    }), true);
  }

  C.AssetPicker = {
    init: function () {},
    pickSprite: pickSprite,
    pickCostume: pickCostume,
    pickBackdrop: pickBackdrop
  };
})(globalThis.Clackety = globalThis.Clackety || {});
