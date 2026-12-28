/* Clackety: what the Looks blocks do (docs/BLOCKS.md). */
(function (C) {
  'use strict';
  const A = C.Actions;

  const MAX_BUBBLE = 200;

  function changed(ctx, target) { if (target.visible) ctx.rt.redraw = true; }

  // Puts up a bubble (or takes it away, for empty text) and gives back the new bubble.
  function bubble(ctx, kind) {
    const me = ctx.target;
    const text = ctx.text('TEXT').slice(0, MAX_BUBBLE);
    if (me.isStage) return null;
    me.say = text ? { text, kind } : null;
    if (text) ctx.rt.record('says', { spriteId: me.spriteId, text, kind, t: ctx.rt.time });
    changed(ctx, me);
    return me.say;
  }

  A.statement('lo_say', ctx => { bubble(ctx, 'say'); });
  A.statement('lo_think', ctx => { bubble(ctx, 'think'); });

  // A bubble that stays for SECS seconds.
  function* bubbleFor(ctx, kind) {
    const { rt, target: me } = ctx;
    const mine = bubble(ctx, kind);
    const secs = Math.max(0, ctx.num('SECS'));
    if (rt.stepping) {                 // stays on show until the next step, so it can be seen
      rt.time += secs;
      if (mine) mine.once = true;
      return;
    }
    yield* ctx.wait(secs);
    if (mine && me.say === mine) { me.say = null; changed(ctx, me); }
  }
  A.statement('lo_say_for', function* (ctx) { yield* bubbleFor(ctx, 'say'); });
  A.statement('lo_think_for', function* (ctx) { yield* bubbleFor(ctx, 'think'); });

  // index -1 = no such costume or backdrop. Gives back the scripts that a new backdrop started.
  function wear(ctx, target, index, kind) {
    const costume = target.costumes[index];
    if (!costume) { ctx.rt.warn('missing-costume', ctx.node, ctx.target); return []; }
    target.costumeIndex = index;
    if (kind === 'costume') {
      ctx.rt.record('costumes', { spriteId: target.spriteId, name: costume.name, t: ctx.rt.time });
      changed(ctx, target);
    } else {
      ctx.rt.record('backdrops', { name: costume.name, t: ctx.rt.time });
      ctx.rt.redraw = true;
      return ctx.rt.backdropChanged(costume.id);
    }
    return [];
  }

  const indexOf = (target, wanted) => target.costumes.findIndex(c => c.id === wanted);
  const nextOf = target => target.costumes.length ? (target.costumeIndex + 1) % target.costumes.length : -1;

  A.statement('lo_costume', ctx => {
    if (!ctx.target.isStage) wear(ctx, ctx.target, indexOf(ctx.target, ctx.field('COSTUME')), 'costume');
  });
  A.statement('lo_next_costume', ctx => {
    if (!ctx.target.isStage) wear(ctx, ctx.target, nextOf(ctx.target), 'costume');
  });
  function backdrop(ctx) {
    const stage = ctx.rt.stage;
    return stage ? wear(ctx, stage, indexOf(stage, ctx.field('BACKDROP')), 'backdrop') : [];
  }
  A.statement('lo_backdrop', ctx => { backdrop(ctx); });
  A.statement('lo_backdrop_wait', function* (ctx) {
    const started = backdrop(ctx);
    yield* ctx.until(() => started.every(thread => thread.done));
  });
  A.statement('lo_next_backdrop', ctx => {
    const stage = ctx.rt.stage;
    if (stage) wear(ctx, stage, nextOf(stage), 'backdrop');
  });

  function resize(ctx, size) {
    const me = ctx.target;
    const next = C.util.clamp(C.Coerce.num(size), 5, 400);
    if (me.isStage || next === me.size) return;
    me.size = next;
    changed(ctx, me);
  }
  A.statement('lo_set_size', ctx => resize(ctx, ctx.num('SIZE')));
  A.statement('lo_add_size', ctx => resize(ctx, ctx.target.size + ctx.num('SIZE')));

  function show(ctx, visible) {
    const me = ctx.target;
    if (me.isStage || me.visible === visible) return;
    me.visible = visible;
    ctx.rt.redraw = true;
  }
  A.statement('lo_show', ctx => show(ctx, true));
  A.statement('lo_hide', ctx => show(ctx, false));

  A.statement('lo_set_effect', ctx => ctx.rt.setEffect(ctx.target, ctx.field('EFFECT'), ctx.num('VALUE')));
  A.statement('lo_add_effect', ctx => {
    const name = ctx.field('EFFECT');
    ctx.rt.setEffect(ctx.target, name, ctx.target.effects[name] + ctx.num('AMOUNT'));
  });
  A.statement('lo_clear_effects', ctx => ctx.rt.clearEffects(ctx.target));

  A.statement('lo_layer_end', ctx => {
    if (!ctx.target.isStage) ctx.rt.moveLayer(ctx.target, ctx.field('END') === 'back' ? -Infinity : Infinity);
  });
  A.statement('lo_layer_step', ctx => {
    const places = ctx.num('PLACES');
    if (!ctx.target.isStage) ctx.rt.moveLayer(ctx.target, ctx.field('WAY') === 'back' ? -places : places);
  });

  // The number (from 1) or the name of what a target is wearing.
  function info(ctx, target) {
    const costume = target && target.costumes[target.costumeIndex];
    if (ctx.field('WHICH') === 'name') return costume ? costume.name : '';
    return costume ? target.costumeIndex + 1 : 0;
  }
  A.reporter('lo_costume_info', ctx => info(ctx, ctx.target));
  A.reporter('lo_backdrop_info', ctx => info(ctx, ctx.rt.stage));

  A.reporter('lo_size', ctx => Math.round(ctx.target.size * 100) / 100);
})(globalThis.Clackety = globalThis.Clackety || {});
