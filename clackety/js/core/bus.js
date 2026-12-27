// js/core/bus.js
// Owner: task 2. C.Bus: a small synchronous event bus. Events are listed in docs/ARCHITECTURE.md section 5.
(function (C) {
  'use strict';

  // name -> array of entries { fn }. Each registration has its own entry, so one function may be added twice.
  const listeners = new Map();

  function listFor(name) {
    let list = listeners.get(name);
    if (!list) {
      list = [];
      listeners.set(name, list);
    }
    return list;
  }

  C.Bus = {
    // Adds a listener. Returns an off function that removes it (safe to call twice).
    on: function (name, fn) {
      const list = listFor(name);
      const entry = { fn: fn };
      list.push(entry);
      return function off() {
        const i = list.indexOf(entry);
        if (i >= 0) list.splice(i, 1);
      };
    },

    // Like on, but the listener runs once and is then removed.
    once: function (name, fn) {
      let off = null;
      off = C.Bus.on(name, function (detail) {
        off();
        fn(detail);
      });
      return off;
    },

    // Runs every listener now, in the order they were added. A listener that throws is logged;
    // the others still run. A listener removed during emit is skipped. A missing detail becomes {}.
    emit: function (name, detail) {
      const list = listeners.get(name);
      if (!list || list.length === 0) return;
      const payload = detail === undefined ? {} : detail;
      const copy = list.slice();
      copy.forEach(function (entry) {
        if (list.indexOf(entry) < 0) return;
        try {
          entry.fn(payload);
        } catch (err) {
          console.error('Clackety: listener for "' + name + '" failed', err);
        }
      });
    }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
