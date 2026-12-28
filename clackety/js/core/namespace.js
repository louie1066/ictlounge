// js/core/namespace.js
// Creates the global Clackety object: version, stage size, ready flag and C.util helpers.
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
    // A loop, not recursion and not structuredClone: a long script is saved as blocks inside blocks, and
    // Chrome's structuredClone gives back null, with no error, for data nested about 1,000 blocks deep.
    clone: function (obj) {
      const copies = new Map();
      const todo = [];
      const copy = function (value) {
        if (value === null || typeof value !== 'object') return value;
        if (!copies.has(value)) {
          copies.set(value, Array.isArray(value) ? [] : {});
          todo.push(value);
        }
        return copies.get(value);
      };
      const out = copy(obj);
      while (todo.length) {
        const from = todo.pop();
        const to = copies.get(from);
        if (Array.isArray(from)) {
          for (let i = 0; i < from.length; i++) to.push(copy(from[i]));
        } else {
          Object.keys(from).forEach(function (key) {
            if (key !== '__proto__') to[key] = copy(from[key]);
          });
        }
      }
      return out;
    },

    // JSON.stringify for plain data, however deep it is.
    toJson: function (obj) {
      try {
        return JSON.stringify(obj);
      } catch (err) {
        if (!(err instanceof RangeError)) throw err;
      }
      // Too deep for the browser: the same text, made with a loop. A string on the list is text to write.
      const out = [];
      const todo = [{ value: obj }];
      while (todo.length) {
        const item = todo.pop();
        if (typeof item === 'string') { out.push(item); continue; }
        const value = item.value;
        if (value === null || typeof value !== 'object') {
          const text = JSON.stringify(value);
          out.push(text === undefined ? 'null' : text);
          continue;
        }
        const list = Array.isArray(value);
        const parts = [];
        (list ? value : Object.keys(value)).forEach(function (entry) {
          if (!list && value[entry] === undefined) return;
          if (parts.length) parts.push(',');
          if (!list) parts.push(JSON.stringify(entry) + ':');
          parts.push({ value: list ? entry : value[entry] });
        });
        parts.push(list ? ']' : '}');
        out.push(list ? '[' : '{');
        while (parts.length) todo.push(parts.pop());
      }
      return out.join('');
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
