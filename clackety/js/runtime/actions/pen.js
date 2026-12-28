/* Clackety: what the Pen blocks do (docs/BLOCKS.md). The drawing itself is rt.pen; rt.moveTo draws the lines. */
(function (C) {
  'use strict';
  const A = C.Actions;

  const BRIGHT = '#d94f30';   // what a grey, black or white pen becomes before its colour can be shifted

  // A block for sprites only; on the stage it does nothing.
  function sprite(type, fn) {
    A.statement(type, ctx => { if (!ctx.target.isStage) fn(ctx, ctx.target); });
  }

  function toHsl(hex) {
    const n = parseInt(hex.slice(1), 16);
    const r = (n >> 16) / 255, g = ((n >> 8) & 255) / 255, b = (n & 255) / 255;
    const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min;
    const l = (max + min) / 2;
    if (!d) return { h: 0, s: 0, l };
    const h = max === r ? (g - b) / d + (g < b ? 6 : 0) : max === g ? (b - r) / d + 2 : (r - g) / d + 4;
    return { h: h * 60, s: d / (1 - Math.abs(2 * l - 1)), l };
  }

  function toHex({ h, s, l }) {
    const a = s * Math.min(l, 1 - l);
    const part = n => {
      const k = (n + h / 30) % 12;
      const v = l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1));
      return Math.round(v * 255).toString(16).padStart(2, '0');
    };
    return '#' + part(0) + part(8) + part(4);
  }

  sprite('pe_down', (ctx, me) => {
    me.pen.down = true;
    ctx.rt.pen.line(me.x, me.y, me.x, me.y, C.penPaint(me.pen), me.pen.width);   // a dot
    ctx.rt.redraw = true;
  });
  sprite('pe_up', (ctx, me) => { me.pen.down = false; });

  sprite('pe_clear', ctx => {
    ctx.rt.pen.clear();
    ctx.rt.log.lines.length = 0;   // wiped lines are no longer part of the drawing that checks look at
    ctx.rt.redraw = true;
  });

  sprite('pe_colour', (ctx, me) => { me.pen.colour = C.Coerce.colour(ctx.text('COLOUR')); });

  sprite('pe_shift_colour', (ctx, me) => {
    const amount = ctx.num('AMOUNT');
    const pen = me.pen;
    // The exact hue is remembered, so that many small shifts are not lost by rounding to #rrggbb.
    let hsl = pen.hsl && pen.hsl.hex === pen.colour ? pen.hsl : toHsl(pen.colour);
    if (!hsl.s) hsl = toHsl(BRIGHT);
    const next = { h: (((hsl.h + amount) % 360) + 360) % 360, s: hsl.s, l: hsl.l };
    next.hex = toHex(next);
    pen.hsl = next;
    pen.colour = next.hex;
  });

  sprite('pe_width', (ctx, me) => { me.pen.width = C.util.clamp(ctx.num('WIDTH'), 1, 100); });

  sprite('pe_add_width', (ctx, me) => { me.pen.width = C.util.clamp(me.pen.width + ctx.num('AMOUNT'), 1, 100); });

  // Hue, saturation and brightness, each of the last two from 0 to 100.
  function toHsv(hex) {
    const n = parseInt(hex.slice(1), 16);
    const r = (n >> 16) / 255, g = ((n >> 8) & 255) / 255, b = (n & 255) / 255;
    const max = Math.max(r, g, b), d = max - Math.min(r, g, b);
    const h = !d ? 0 : max === r ? (g - b) / d + (g < b ? 6 : 0) : max === g ? (b - r) / d + 2 : (r - g) / d + 4;
    return { h: h * 60, s: max ? d / max * 100 : 0, v: max * 100 };
  }

  function fromHsv({ h, s, v }) {
    const part = n => {
      const k = (n + h / 60) % 6;
      const c = v / 100 * (1 - s / 100 * Math.max(0, Math.min(k, 4 - k, 1)));
      return Math.round(c * 255).toString(16).padStart(2, '0');
    };
    return '#' + part(5) + part(3) + part(1);
  }

  // The exact values are remembered, so that a pen taken down to black or grey can come back to its colour.
  const hsvOf = pen => (pen.hsv && pen.hsv.hex === pen.colour ? pen.hsv : toHsv(pen.colour));

  function setTone(pen, tone, value) {
    const next = C.util.clamp(value, 0, 100);
    if (tone === 'see_through') { pen.seeThrough = next; return; }
    const hsv = Object.assign({}, hsvOf(pen));
    hsv[tone === 'saturation' ? 's' : 'v'] = next;
    hsv.hex = fromHsv(hsv);
    pen.hsv = hsv;
    pen.colour = hsv.hex;
  }

  sprite('pe_set_tone', (ctx, me) => setTone(me.pen, ctx.field('TONE'), ctx.num('VALUE')));
  sprite('pe_add_tone', (ctx, me) => {
    const tone = ctx.field('TONE');
    const now = tone === 'see_through' ? me.pen.seeThrough || 0 : hsvOf(me.pen)[tone === 'saturation' ? 's' : 'v'];
    setTone(me.pen, tone, now + ctx.num('AMOUNT'));
  });

  sprite('pe_stamp', (ctx, me) => {
    ctx.rt.pen.stamp(me);
    ctx.rt.log.stamps++;
    ctx.rt.redraw = true;
  });
})(globalThis.Clackety = globalThis.Clackety || {});
