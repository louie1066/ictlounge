/* Clackety: what the Control blocks do. Loop rules: docs/RUNTIME.md section 4. */
(function (C) {
  'use strict';
  const A = C.Actions;

  A.statement('ct_wait', function* (ctx) { yield* ctx.wait(ctx.num('SECS')); });

  A.statement('ct_repeat', function* (ctx) {
    const times = Math.round(ctx.num('TIMES'));
    for (let i = 0; i < times; i++) {
      if (i) yield* ctx.again('pass');
      const end = yield* ctx.body('DO');
      if (end) return end;
    }
    if (times > 0) yield* ctx.turn('pass');
  });

  A.statement('ct_forever', function* (ctx) {
    for (;;) {
      const end = yield* ctx.body('DO');
      if (end) return end;
      yield* ctx.again('loop');
    }
  });

  A.statement('ct_if', function* (ctx) {
    if (ctx.bool('COND')) return yield* ctx.body('DO');
  });

  A.statement('ct_if_else', function* (ctx) {
    return yield* ctx.body(ctx.bool('COND') ? 'DO' : 'ELSE');
  });

  A.statement('ct_until', function* (ctx) {
    // An empty loop is only waiting for something, so it checks once per tick.
    const pace = (ctx.node.stacks.DO || []).length ? 'pass' : 'tick';
    while (!ctx.bool('COND')) {
      const end = yield* ctx.body('DO');
      if (end) return end;
      yield* ctx.again(pace);
    }
  });

  A.statement('ct_wait_until', function* (ctx) {
    while (!ctx.bool('COND')) yield* ctx.again('tick');
  });

  A.statement('ct_count', function* (ctx) {
    const from = ctx.num('FROM');
    const to = ctx.num('TO');
    const goes = Math.floor(to - from + 1e-9) + 1;
    for (let i = 0; i < goes; i++) {
      if (i) yield* ctx.again('pass');
      ctx.rt.setVar(ctx.target, ctx.field('VAR'), from + i);
      const end = yield* ctx.body('DO');
      if (end) return end;
    }
    if (goes > 0) yield* ctx.turn('pass');
  });

  A.statement('ct_stop', ctx => {
    const what = ctx.field('WHAT');
    if (what === 'script') return 'RETURN'; // leaves a My Block, or ends the script if not in one
    if (what === 'others') ctx.rt.endThreadsOf(ctx.target, ctx.thread);
    else ctx.rt.stop();
    return 'END';
  });

  A.statement('ct_clone', ctx => {
    const id = ctx.field('TARGET');
    const original = id === '_me_' ? ctx.target : ctx.rt.targetById(id);
    if (original) ctx.rt.makeClone(original);
    else ctx.rt.warn('missing-sprite', ctx.node, ctx.target);
  });

  A.statement('ct_clone_remove', ctx => {
    if (!ctx.target.isClone) return undefined;
    ctx.rt.removeClone(ctx.target);
    return 'END';
  });
})(globalThis.Clackety = globalThis.Clackety || {});
