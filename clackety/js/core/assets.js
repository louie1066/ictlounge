/* C.Assets: the built-in sprites, backdrops and sounds. Headless. */
(function (C) {
  'use strict';

  const lists = { sprite: [], backdrop: [], sound: [] };

  function add(kind, item) {
    const list = lists[kind];
    const at = list.findIndex(function (other) { return other.id === item.id; });
    if (at === -1) list.push(item); else list[at] = item;
    return item;
  }

  function find(kind, id) {
    return lists[kind].find(function (item) { return item.id === id; }) || null;
  }

  function dataUrl(svg) {
    return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
  }

  /* 'asset:tock/idle' or 'asset:backdrop/plain' becomes a data URL.
     A data URL is handed back unchanged. Anything else gives null. */
  function resolve(src) {
    if (typeof src !== 'string') return null;
    if (src.startsWith('data:')) return src;
    const match = /^asset:([^/]+)\/([^/]+)$/.exec(src);
    if (!match) return null;
    if (match[1] === 'backdrop') {
      const backdrop = find('backdrop', match[2]);
      return backdrop ? dataUrl(backdrop.svg) : null;
    }
    const sprite = find('sprite', match[1]);
    const costume = sprite && sprite.costumes.find(function (c) { return c.id === match[2]; });
    return costume ? dataUrl(costume.svg) : null;
  }

  C.Assets = {
    addSprite: function (sprite) { return add('sprite', sprite); },
    addBackdrop: function (backdrop) { return add('backdrop', backdrop); },
    addSound: function (sound) { return add('sound', sound); },
    sprites: function () { return lists.sprite.slice(); },
    backdrops: function () { return lists.backdrop.slice(); },
    sounds: function () { return lists.sound.slice(); },
    sprite: function (id) { return find('sprite', id); },
    backdrop: function (id) { return find('backdrop', id); },
    sound: function (id) { return find('sound', id); },
    resolve: resolve
  };
})(globalThis.Clackety = globalThis.Clackety || {});
