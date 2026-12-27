/* Clackety: what the Events blocks do. Starting blocks (hats) are started by the runtime itself. */
(function (C) {
  'use strict';

  // Starts every script that listens for the message, then carries on.
  C.Actions.statement('ev_send', ctx => { ctx.rt.broadcast(ctx.field('MESSAGE')); });

  // The same, but waits until every script it started has ended.
  C.Actions.statement('ev_send_wait', function* (ctx) {
    const started = ctx.rt.broadcast(ctx.field('MESSAGE'));
    yield* ctx.until(() => started.every(thread => thread.done));
  });
})(globalThis.Clackety = globalThis.Clackety || {});
