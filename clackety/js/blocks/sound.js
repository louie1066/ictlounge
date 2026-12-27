// js/blocks/sound.js
// Owner: task 4. Sound blocks, as in BLOCKS.md. Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'sn_play', cat: 'sound', shape: 'stack',
    rows: ['play {SOUND}'],
    args: { SOUND: { kind: 'pick', source: 'sounds', value: 'clack' } },
    tip: 'Starts the sound and carries on with the next block straight away.'
  });

  C.Blocks.define({
    type: 'sn_play_wait', cat: 'sound', shape: 'stack',
    rows: ['play {SOUND} to the end'],
    args: { SOUND: { kind: 'pick', source: 'sounds', value: 'clack' } },
    tip: 'Plays the sound and waits until it has finished.'
  });

  C.Blocks.define({
    type: 'sn_note', cat: 'sound', shape: 'stack',
    rows: ['play note {NOTE} for {SECS} seconds'],
    args: { NOTE: { kind: 'note', value: '60' }, SECS: { kind: 'num', value: 0.5 } },
    tip: 'Plays a musical note, and waits until it has finished.'
  });

  C.Blocks.define({
    type: 'sn_volume', cat: 'sound', shape: 'stack',
    rows: ['make the volume {VOLUME} %'],
    args: { VOLUME: { kind: 'num', value: 100 } },
    tip: 'Sets how loud my sounds are, from 0 (silent) to 100. It changes the sounds I start after this.'
  });

  C.Blocks.define({
    type: 'sn_stop', cat: 'sound', shape: 'stack',
    rows: ['silence all sounds'], args: {},
    tip: 'Stops every sound from every sprite.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
