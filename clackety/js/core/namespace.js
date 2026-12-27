// js/core/namespace.js
// Owner: task 2. Creates the global Clackety object: version, stage size, ready flag and C.util helpers.
(function (C) {
  'use strict';

  C.version = '1.0.0';
  C.STAGE = { W: 640, H: 400, HALF_W: 320, HALF_H: 200 };
  C.ready = false;

  const ID_CHARS = 'abcdefghijklmnopqrstuvwxyz0123456789';

  C.util = {
    // A prefixed id such as "b-k3x9q2fa": the prefix, a dash, then 8 random characters.
    uid: function (prefix) {
      let tail = '';
      for (let i = 0; i < 8; i++) {
        tail += ID_CHARS.charAt(Math.floor(Math.random() * ID_CHARS.length));
      }
      return prefix + '-' + tail;
    },

    clamp: function (n, lo, hi) {
      return Math.min(hi, Math.max(lo, n));
    },

    // Deep copy of plain data (objects, arrays, strings, numbers, booleans, null).
    clone: function (obj) {
      if (typeof structuredClone === 'function') return structuredClone(obj);
      return JSON.parse(JSON.stringify(obj));
    },

    // Returns a function that waits `ms` after the last call, then runs fn with the last arguments.
    // .flush() runs a waiting call now; .cancel() drops it.
    debounce: function (fn, ms) {
      let timer = null;
      let lastArgs = null;
      let lastThis = null;

      function run() {
        const args = lastArgs;
        const self = lastThis;
        timer = null;
        lastArgs = null;
        lastThis = null;
        fn.apply(self, args);
      }

      function debounced() {
        lastArgs = arguments;
        lastThis = this;
        if (timer !== null) clearTimeout(timer);
        timer = setTimeout(run, ms);
      }

      debounced.flush = function () {
        if (timer === null) return;
        clearTimeout(timer);
        run();
      };

      debounced.cancel = function () {
        if (timer !== null) clearTimeout(timer);
        timer = null;
        lastArgs = null;
        lastThis = null;
      };

      return debounced;
    },

    // Returns `wanted` if no name in `taken` matches it (ignoring case), else 'Name 2', 'Name 3', ...
    // A trailing number in `wanted` is treated as part of the number: 'Tock 2' taken gives 'Tock 3'.
    uniqueName: function (wanted, taken) {
      const used = new Set((taken || []).map(function (s) { return String(s).toLowerCase(); }));
      const start = String(wanted).trim();
      if (!used.has(start.toLowerCase())) return start;
      const numbered = /^(.*?) (\d+)$/.exec(start);
      const base = numbered ? numbered[1] : start;
      for (let n = 2; ; n++) {
        const candidate = base + ' ' + n;
        if (!used.has(candidate.toLowerCase())) return candidate;
      }
    },

    // Builds a DOM element. props: attributes, plus `text` (textContent), `class` (className),
    // and `on` ({eventName: listener}). children: nodes or strings (strings become text nodes).
    el: function (tag, props, children) {
      const node = document.createElement(tag);
      const p = props || {};
      Object.keys(p).forEach(function (key) {
        const value = p[key];
        if (value === undefined || value === null || value === false) return;
        if (key === 'text') {
          node.textContent = String(value);
        } else if (key === 'class') {
          node.className = String(value);
        } else if (key === 'on') {
          Object.keys(value).forEach(function (name) {
            node.addEventListener(name, value[name]);
          });
        } else {
          node.setAttribute(key, value === true ? '' : String(value));
        }
      });
      const list = children === undefined || children === null ? [] : [].concat(children);
      list.forEach(function (child) {
        if (child === undefined || child === null || child === false) return;
        node.appendChild(typeof child === 'string' ? document.createTextNode(child) : child);
      });
      return node;
    }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
