/* Clackety: what the Sensing blocks do (docs/BLOCKS.md). Touching is worked out by rt.world. */
(function (C) {
  'use strict';
  const A = C.Actions;

  const round2 = v => Math.round(v * 100) / 100 || 0;

  A.reporter('se_touch_sprite', ctx => {
    const { rt, target: me } = ctx;
    const wanted = ctx.field('TARGET');
    if (me.isStage) return false;
    if (wanted === '_mouse_') return rt.world.touchingPoint(me, rt.input.x, rt.input.y);
    // The sprite and all its clones count, but never the one asking.
    return rt.targets.some(t => t !== me && !t.isStage && t.spriteId === wanted && rt.world.touchingSprite(me, t));
  });

  A.reporter('se_touch_edge', ctx => !ctx.target.isStage && ctx.rt.world.touchingEdge(ctx.target));

  A.reporter('se_touch_colour', ctx =>
    !ctx.target.isStage && ctx.rt.world.touchingColour(ctx.target, C.Coerce.colour(ctx.text('COLOUR'))));

  A.reporter('se_key', ctx => {
    const key = ctx.field('KEY');
    const down = ctx.rt.input.keys;
    return key === 'any' ? down.size > 0 : down.has(key);
  });

  A.reporter('se_mouse_down', ctx => ctx.rt.input.down);
  A.reporter('se_mouse_x', ctx => Math.round(ctx.rt.input.x) || 0);
  A.reporter('se_mouse_y', ctx => Math.round(ctx.rt.input.y) || 0);

  A.statement('se_ask', function* (ctx) {
    const entry = ctx.rt.ask(ctx.text('QUESTION'), ctx.target, ctx.thread);
    yield* ctx.until(() => entry.done);
  });
  A.reporter('se_answer', ctx => ctx.rt.lastAnswer);

  A.reporter('se_timer', ctx => round2(ctx.rt.time - ctx.rt.timerStart));
  A.statement('se_timer_reset', ctx => { ctx.rt.timerStart = ctx.rt.time; });

  A.reporter('se_distance', ctx => {
    const { rt, target: me } = ctx;
    const wanted = ctx.field('TARGET');
    let place = null;
    if (wanted === '_mouse_') place = rt.input;
    else {
      const other = rt.targetById(wanted);
      if (other && !other.isStage) place = other;
    }
    return place ? round2(Math.hypot(place.x - me.x, place.y - me.y)) : 0;
  });
})(globalThis.Clackety = globalThis.Clackety || {});
