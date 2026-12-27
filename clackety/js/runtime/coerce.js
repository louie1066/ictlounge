/* Clackety: turning values into numbers, text, true/false and colours (docs/RUNTIME.md section 8). */
(function (C) {
  'use strict';

  const BIG = 1e308;
  const MAX_TEXT = 10000;

  // Only numbers, text and true/false are values; anything else counts as empty text.
  function plain(v) {
    const t = typeof v;
    return t === 'number' || t === 'string' || t === 'boolean' ? v : '';
  }

  function num(v) {
    v = plain(v);
    let n;
    if (typeof v === 'number') n = v;
    else if (typeof v === 'boolean') n = v ? 1 : 0;
    else n = v.trim() === '' ? 0 : Number(v);
    if (n !== n) return 0;
    if (n === Infinity) return BIG;
    if (n === -Infinity) return -BIG;
    return n === 0 ? 0 : n; // turns -0 into 0
  }

  function text(v) {
    v = plain(v);
    if (typeof v === 'string') return v.length > MAX_TEXT ? v.slice(0, MAX_TEXT) : v;
    if (typeof v === 'boolean') return v ? 'true' : 'false';
    const n = num(v);
    if (Number.isInteger(n)) return String(n);
    const s = n.toFixed(10).replace(/\.?0+$/, '');
    return s === '-0' ? '0' : s;
  }

  function bool(v) {
    v = plain(v);
    if (typeof v === 'boolean') return v;
    if (typeof v === 'number') return v === v && v !== 0;
    return v !== '' && v !== '0' && v.toLowerCase() !== 'false';
  }

  function looksNumeric(v) {
    if (typeof v === 'number') return true;
    return typeof v === 'string' && v.trim() !== '' && Number.isFinite(Number(v));
  }

  function equal(a, b) {
    if (looksNumeric(a) && looksNumeric(b)) return Math.abs(num(a) - num(b)) <= 1e-9;
    return text(a).trim().toLowerCase() === text(b).trim().toLowerCase();
  }

  function compare(a, b) {
    let x, y;
    if (looksNumeric(a) && looksNumeric(b)) { x = num(a); y = num(b); }
    else { x = text(a).toLowerCase(); y = text(b).toLowerCase(); }
    return x < y ? -1 : x > y ? 1 : 0;
  }

  function colour(v) {
    const s = text(v).trim().toLowerCase();
    if (/^#[0-9a-f]{6}$/.test(s)) return s;
    if (/^#[0-9a-f]{3}$/.test(s)) return '#' + s[1] + s[1] + s[2] + s[2] + s[3] + s[3];
    return '#000000';
  }

  C.Coerce = { num, text, bool, equal, compare, colour, looksNumeric };
})(globalThis.Clackety = globalThis.Clackety || {});
