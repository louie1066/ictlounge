/* Clackety: what the Sound blocks do (docs/BLOCKS.md). The noises themselves are made by C.Audio. */
(function (C) {
  'use strict';
  const A = C.Actions;

  // Starts a built-in sound and gives back how long it lasts.
  function play(ctx) {
    const id = ctx.field('SOUND');
    ctx.rt.record('sounds', { id, t: ctx.rt.time });
    return ctx.rt.audio.play(id, ctx.target.volume, ctx.target.soundEffects);
  }

  A.statement('sn_play', ctx => { play(ctx); });
  A.statement('sn_play_wait', function* (ctx) { yield* ctx.wait(play(ctx)); });

  A.statement('sn_note', function* (ctx) {
    const note = C.util.clamp(ctx.num('NOTE'), 24, 108);
    const secs = Math.max(0, ctx.num('SECS'));
    ctx.rt.record('sounds', { note, t: ctx.rt.time });
    ctx.rt.audio.note(note, secs, ctx.target.volume, ctx.target.soundEffects);
    yield* ctx.wait(secs);
  });

  A.statement('sn_volume', ctx => { ctx.target.volume = C.util.clamp(ctx.num('VOLUME'), 0, 100); });
  A.statement('sn_stop', ctx => { ctx.rt.audio.stopAll(); });

  A.statement('sn_add_volume', ctx => {
    ctx.target.volume = C.util.clamp(ctx.target.volume + ctx.num('AMOUNT'), 0, 100);
  });
  A.reporter('sn_volume_value', ctx => ctx.target.volume);

  A.statement('sn_set_effect', ctx => ctx.rt.setSoundEffect(ctx.target, ctx.field('EFFECT'), ctx.num('VALUE')));
  A.statement('sn_add_effect', ctx => {
    const name = ctx.field('EFFECT');
    ctx.rt.setSoundEffect(ctx.target, name, ctx.target.soundEffects[name] + ctx.num('AMOUNT'));
  });
  A.statement('sn_clear_effects', ctx => {
    ctx.rt.setSoundEffect(ctx.target, 'pitch', 0);
    ctx.rt.setSoundEffect(ctx.target, 'pan', 0);
  });
})(globalThis.Clackety = globalThis.Clackety || {});
