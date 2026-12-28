/* Clackety: what the Operators blocks do (docs/BLOCKS.md). */
(function (C) {
  'use strict';
  const A = C.Actions;

  const MAX_TEXT = 10000;
  // Never gives "not a number" or infinity.
  const number = v => C.Coerce.num(v);

  A.reporter('op_add', ctx => number(ctx.num('A') + ctx.num('B')));
  A.reporter('op_subtract', ctx => number(ctx.num('A') - ctx.num('B')));
  A.reporter('op_multiply', ctx => number(ctx.num('A') * ctx.num('B')));

  // Both numbers, or null (with a warning) when B is 0.
  function divisible(ctx) {
    const a = ctx.num('A'), b = ctx.num('B');
    if (b !== 0) return [a, b];
    ctx.rt.warn('divide-zero', ctx.node, ctx.target);
    return null;
  }

  A.reporter('op_divide', ctx => {
    const pair = divisible(ctx);
    return pair ? number(pair[0] / pair[1]) : 0;
  });

  A.reporter('op_remainder', ctx => {
    const pair = divisible(ctx);
    if (!pair) return 0;
    const [a, b] = pair;
    const r = a % b;
    // The answer takes the sign of B, as in Python.
    return number(r !== 0 && (r < 0) !== (b < 0) ? r + b : r);
  });

  A.reporter('op_random', ctx => {
    const a = ctx.num('A'), b = ctx.num('B');
    const low = Math.min(a, b), high = Math.max(a, b);
    if (Number.isInteger(a) && Number.isInteger(b)) {
      return number(Math.min(high, low + Math.floor(ctx.rt.random() * (high - low + 1))));
    }
    const picked = Math.round((low + ctx.rt.random() * (high - low)) * 100) / 100;
    return number(Math.min(high, Math.max(low, picked)));
  });

  A.reporter('op_equals', ctx => C.Coerce.equal(ctx.any('A'), ctx.any('B')));
  A.reporter('op_less', ctx => C.Coerce.compare(ctx.any('A'), ctx.any('B')) < 0);
  A.reporter('op_greater', ctx => C.Coerce.compare(ctx.any('A'), ctx.any('B')) > 0);

  // && and || leave B alone when A already decides.
  A.reporter('op_and', ctx => ctx.bool('A') && ctx.bool('B'));
  A.reporter('op_or', ctx => ctx.bool('A') || ctx.bool('B'));
  A.reporter('op_not', ctx => !ctx.bool('A'));
  A.reporter('op_bool', ctx => ctx.field('VALUE') === 'true');

  A.reporter('op_join', ctx => (ctx.text('A') + ctx.text('B')).slice(0, MAX_TEXT));

  // Characters are counted as Python counts them, so an emoji is one.
  A.reporter('op_letter', ctx => {
    const n = Math.round(ctx.num('N'));
    return Array.from(ctx.text('TEXT'))[n - 1] || '';
  });
  A.reporter('op_length', ctx => Array.from(ctx.text('TEXT')).length);

  // Half goes up: 2.5 → 3, −2.5 → −2.
  A.reporter('op_round', ctx => Math.round(ctx.num('N')) || 0);

  A.reporter('op_contains', ctx => ctx.text('A').toLowerCase().includes(ctx.text('B').toLowerCase()));

  const RAD = Math.PI / 180;
  // Takes off the tiny errors of binary sums, so that sin 180 is 0 and cos 60 is 0.5.
  const tidy = v => Math.round(v * 1e10) / 1e10;
  // NaN (no answer) becomes 0 in number(); so do the logs of 0 and below.
  const MATHS = {
    abs: Math.abs, floor: Math.floor, ceiling: Math.ceil, sqrt: Math.sqrt,
    sin: n => tidy(Math.sin(n * RAD)),
    cos: n => tidy(Math.cos(n * RAD)),
    tan: n => (Math.abs(n % 180) === 90 ? 0 : tidy(Math.tan(n * RAD))),
    asin: n => tidy(Math.asin(n) / RAD),
    acos: n => tidy(Math.acos(n) / RAD),
    atan: n => tidy(Math.atan(n) / RAD),
    ln: n => (n > 0 ? Math.log(n) : 0),
    log: n => (n > 0 ? Math.log10(n) : 0),
    exp: Math.exp,
    pow10: n => Math.pow(10, n)
  };
  A.reporter('op_maths', ctx => {
    const fn = MATHS[ctx.field('FUNC')];
    return fn ? number(fn(ctx.num('N'))) : 0;
  });
})(globalThis.Clackety = globalThis.Clackety || {});
