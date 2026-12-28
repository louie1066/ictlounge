/* Clackety: running My Blocks and reading their parameters. */
(function (C) {
  'use strict';

  const MAX_DEPTH = 200;   // calls inside calls
  const QUICK_DEPTH = 20;  // deeper than this, let other scripts have a turn before each call

  C.Actions.statement('my_call', function* (ctx) {
    const { rt, thread, node, target } = ctx;
    const program = rt.program.targets[target.spriteId];
    const proc = program && node.extra ? program.procs[node.extra.id] : null;
    if (!proc) { rt.warn('unknown-block', node, target); return undefined; }

    const args = new Map();
    for (const param of proc.params) {
      const input = 'P_' + param.id;
      args.set(param.id, param.type === 'text' ? ctx.text(input)
        : param.type === 'true-false' ? ctx.bool(input) : ctx.num(input));
    }
    if (thread.frames.length >= MAX_DEPTH) { rt.warn('too-deep', node, target); return 'END'; }

    thread.frames.push({ defId: proc.id, args });
    thread.deepest = Math.max(thread.deepest, thread.frames.length);
    thread.lastCall = node;
    if (proc.warp) thread.warp++;
    try {
      if ((thread.frames.length > QUICK_DEPTH && !thread.warp) || rt.overBudget()) yield 'pass';
      const end = yield* ctx.run(proc.body);
      return end === 'RETURN' ? undefined : end;
    } finally {
      thread.frames.pop();
      if (proc.warp) thread.warp--;
    }
  });

  // The value given to the call now running, or the fallback outside its own define.
  function argument(ctx, fallback) {
    const frame = ctx.thread.frames[ctx.thread.frames.length - 1];
    const extra = ctx.node.extra;
    if (!frame || !extra || frame.defId !== extra.defId || !frame.args.has(extra.id)) return fallback;
    return frame.args.get(extra.id);
  }
  C.Actions.reporter('my_arg', ctx => argument(ctx, 0));
  C.Actions.reporter('my_arg_bool', ctx => C.Coerce.bool(argument(ctx, false)));
})(globalThis.Clackety = globalThis.Clackety || {});
