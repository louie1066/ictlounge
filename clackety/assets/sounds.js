/* Built-in sounds, as layer recipes for C.Audio. No sound files. */
(function (C) {
  'use strict';

  function layer(wave, from, to, at, dur, gain, filter) {
    const result = { wave: wave, from: from, to: to, at: at, dur: dur, gain: gain };
    if (filter) result.filter = { type: filter[0], freq: filter[1] };
    return result;
  }

  function sound(id, name, duration, layers) {
    C.Assets.addSound({ id: id, name: name, duration: duration, layers: layers });
  }

  sound('clack', 'Key clack', 0.08, [
    layer('noise', 2000, 2000, 0, 0.03, 0.5, ['highpass', 2000]),
    layer('square', 180, 90, 0, 0.05, 0.25)
  ]);
  sound('ding', 'Bell ding', 0.9, [
    layer('sine', 1760, 1760, 0, 0.9, 0.35),
    layer('sine', 2637, 2637, 0, 0.6, 0.15)
  ]);
  sound('pop', 'Pop', 0.1, [
    layer('sine', 300, 900, 0, 0.09, 0.5)
  ]);
  sound('boing', 'Boing', 0.45, [
    layer('triangle', 140, 420, 0, 0.18, 0.4),
    layer('triangle', 420, 160, 0.18, 0.27, 0.4)
  ]);
  sound('coin', 'Coin', 0.35, [
    layer('square', 988, 988, 0, 0.07, 0.2),
    layer('square', 1319, 1319, 0.07, 0.28, 0.2)
  ]);
  sound('whoosh', 'Whoosh', 0.5, [
    layer('noise', 800, 800, 0, 0.5, 0.4, ['bandpass', 800])
  ]);
  sound('zap', 'Zap', 0.25, [
    layer('sawtooth', 1200, 80, 0, 0.25, 0.25)
  ]);
  sound('buzz', 'Wrong buzz', 0.45, [
    layer('square', 130, 130, 0, 0.18, 0.2),
    layer('square', 110, 110, 0.2, 0.25, 0.2)
  ]);
})(globalThis.Clackety = globalThis.Clackety || {});
