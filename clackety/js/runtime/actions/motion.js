/* Clackety: what the Motion blocks do (docs/BLOCKS.md). The stage cannot move. */
(function (C) {
  'use strict';
  const A = C.Actions;

  const LIMIT_X = 380, LIMIT_Y = 260;  // as far as a sprite's middle may go (same as rt.moveTo)
  const TINY = 1e-6;

  // Removes the crumbs that sines and cosines leave behind, so 90° is exactly straight up.
  const tidy = v => Math.round(v * 1e9) / 1e9 || 0;
  const round2 = v => Math.round(v * 100) / 100 || 0;
  const radians = degrees => degrees * Math.PI / 180;
  const wrap = degrees => tidy(((degrees % 360) + 360) % 360) % 360;

  // A block that does something to a sprite; on the stage it does nothing.
  function sprite(type, fn) {
    A.statement(type, ctx => { if (!ctx.target.isStage) fn(ctx, ctx.target); });
  }

  function turn(ctx, heading) {
    const me = ctx.target;
    const next = wrap(heading);
    if (next === me.heading) return;
    me.heading = next;
    if (me.visible) ctx.rt.redraw = true;
  }

  function move(ctx, x, y) { ctx.rt.moveTo(ctx.target, tidy(x), tidy(y)); }

  function forward(ctx, distance) {
    const me = ctx.target;
    move(ctx, me.x + distance * Math.cos(radians(me.heading)), me.y + distance * Math.sin(radians(me.heading)));
  }

  // Where the pointer or a sprite is, or null if that sprite is gone.
  function placeOf(ctx, wanted) {
    if (wanted === '_mouse_') return { x: ctx.rt.input.x, y: ctx.rt.input.y };
    const other = ctx.rt.targetById(wanted);
    return other && !other.isStage ? { x: other.x, y: other.y } : null;
  }

  // As placeOf, or a random place on the stage.
  function destination(ctx) {
    const wanted = ctx.field('TARGET');
    return wanted === '_random_'
      ? { x: Math.floor(ctx.rt.random() * 601) - 300, y: Math.floor(ctx.rt.random() * 361) - 180 }
      : placeOf(ctx, wanted);
  }

  sprite('mo_forward', ctx => forward(ctx, ctx.num('DISTANCE')));
  sprite('mo_back', ctx => forward(ctx, -ctx.num('DISTANCE')));
  sprite('mo_left', (ctx, me) => turn(ctx, me.heading + ctx.num('ANGLE')));
  sprite('mo_right', (ctx, me) => turn(ctx, me.heading - ctx.num('ANGLE')));
  sprite('mo_set_heading', ctx => turn(ctx, ctx.num('ANGLE')));

  sprite('mo_look_at', (ctx, me) => {
    const place = placeOf(ctx, ctx.field('TARGET'));
    if (!place || (place.x === me.x && place.y === me.y)) return;
    turn(ctx, Math.atan2(place.y - me.y, place.x - me.x) * 180 / Math.PI);
  });

  sprite('mo_jump_xy', ctx => move(ctx, ctx.num('X'), ctx.num('Y')));

  sprite('mo_jump_to', ctx => {
    const place = destination(ctx);
    if (place) move(ctx, place.x, place.y);
  });

  // Moves the sprite in a straight line to (toX, toY), taking that many seconds.
  function* slide(ctx, toX, toY, secs) {
    const { rt, target: me } = ctx;
    const x = C.util.clamp(toX, -LIMIT_X, LIMIT_X);
    const y = C.util.clamp(toY, -LIMIT_Y, LIMIT_Y);
    if (secs <= 0) { move(ctx, x, y); return; }
    if (rt.stepping) { rt.time += secs; move(ctx, x, y); return; }
    const x0 = me.x, y0 = me.y, start = rt.time;
    // Looked at once a tick: moves on to where it should be by now, and says whether it has arrived.
    yield* ctx.until(() => {
      const gone = rt.time - start;
      const part = rt.stepping || gone + TINY >= secs ? 1 : gone / secs;
      if (part >= 1) move(ctx, x, y);
      else move(ctx, x0 + (x - x0) * part, y0 + (y - y0) * part);
      return part >= 1;
    });
  }

  A.statement('mo_slide_xy', function* (ctx) {
    if (!ctx.target.isStage) yield* slide(ctx, ctx.num('X'), ctx.num('Y'), ctx.num('SECS'));
  });

  A.statement('mo_slide_to', function* (ctx) {
    if (ctx.target.isStage) return;
    const place = destination(ctx);
    const secs = ctx.num('SECS');
    if (place) yield* slide(ctx, place.x, place.y, secs);
  });

  sprite('mo_set_x', (ctx, me) => move(ctx, ctx.num('X'), me.y));
  sprite('mo_add_x', (ctx, me) => move(ctx, me.x + ctx.num('DX'), me.y));
  sprite('mo_set_y', (ctx, me) => move(ctx, me.x, ctx.num('Y')));
  sprite('mo_add_y', (ctx, me) => move(ctx, me.x, me.y + ctx.num('DY')));

  sprite('mo_bounce', (ctx, me) => {
    const { HALF_W, HALF_H } = C.STAGE;
    const past = b => ({
      left: b.left < -HALF_W - TINY, right: b.right > HALF_W + TINY,
      top: b.top > HALF_H + TINY, bottom: b.bottom < -HALF_H - TINY
    });
    const before = past(ctx.rt.world.bounds(me));
    if (!before.left && !before.right && !before.top && !before.bottom) return;
    const across = Math.cos(radians(me.heading)), up = Math.sin(radians(me.heading));
    if ((before.left && across < -TINY) || (before.right && across > TINY)) turn(ctx, 180 - me.heading);
    if ((before.top && up > TINY) || (before.bottom && up < -TINY)) turn(ctx, -me.heading);

    // Turning can change the shape's box, so measure again before shifting back inside.
    const b = ctx.rt.world.bounds(me);
    const now = past(b);
    // Too big to fit: sit in the middle.
    const shift = (low, high, pastLow, pastHigh, half) => pastLow && pastHigh ? -(low + high) / 2
      : pastLow ? -half - low : pastHigh ? half - high : 0;
    move(ctx, me.x + shift(b.left, b.right, now.left, now.right, HALF_W),
      me.y + shift(b.bottom, b.top, now.bottom, now.top, HALF_H));
  });

  sprite('mo_turn_style', (ctx, me) => {
    const style = ctx.field('STYLE');
    if (style === me.turnStyle || !['spin', 'flip', 'none'].includes(style)) return;
    me.turnStyle = style;
    if (me.visible) ctx.rt.redraw = true;
  });

  A.reporter('mo_x', ctx => round2(ctx.target.x));
  A.reporter('mo_y', ctx => round2(ctx.target.y));
  A.reporter('mo_heading', ctx => round2(ctx.target.heading) % 360);
})(globalThis.Clackety = globalThis.Clackety || {});
