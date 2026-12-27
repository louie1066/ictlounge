// js/core/content.js
// Owner: task 2. C.Content: registry for challenges, bug hunts and examples (ids are unique across kinds).
(function (C) {
  'use strict';

  const KINDS = ['challenge', 'bughunt', 'example'];

  // Each entry: { kind, item, value, done }. A function item is called once, on first use.
  const entries = [];

  function resolve(entry) {
    if (!entry.done) {
      entry.value = typeof entry.item === 'function' ? entry.item() : entry.item;
      entry.done = true;
      entry.item = null;
    }
    return entry.value;
  }

  C.Content = {
    add: function (kind, item) {
      if (KINDS.indexOf(kind) < 0) throw new Error('Clackety: unknown content kind "' + kind + '"');
      entries.push({ kind: kind, item: item, value: null, done: false });
    },

    // All items of one kind, in the order they were added.
    list: function (kind) {
      const out = [];
      entries.forEach(function (entry) {
        if (entry.kind !== kind) return;
        const value = resolve(entry);
        if (value !== null && value !== undefined) out.push(value);
      });
      return out;
    },

    // The item with this id, or null. Items are resolved in order until one matches.
    get: function (id) {
      for (let i = 0; i < entries.length; i++) {
        const value = resolve(entries[i]);
        if (value && value.id === id) return value;
      }
      return null;
    }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
