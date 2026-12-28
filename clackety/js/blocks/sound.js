// js/blocks/sound.js
// Sound blocks, as in BLOCKS.md. Headless.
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
    rows: ['play note {NOTE} for {SECS} sec'],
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
    type: 'sn_add_volume', cat: 'sound', shape: 'stack',
    rows: ['turn my volume up by {AMOUNT}'],
    args: { AMOUNT: { kind: 'num', value: -10 } },
    tip: 'Makes my sounds louder. A negative number makes them quieter.'
  });

  C.Blocks.define({
    type: 'sn_volume_value', cat: 'sound', shape: 'value',
    rows: ['my volume'], args: {},
    tip: 'How loud my sounds are, from 0 to 100.'
  });

  const EFFECT = { kind: 'drop', options: [['pitch', 'pitch'], ['left-right', 'pan']], value: 'pitch' };

  C.Blocks.define({
    type: 'sn_set_effect', cat: 'sound', shape: 'stack',
    rows: ['make my sound {EFFECT} {VALUE}'],
    args: { EFFECT, VALUE: { kind: 'num', value: 12 } },
    tip: 'Pitch 12 is one octave higher, -12 one lower. Left-right goes from -100 (left) to 100 (right).'
  });

  C.Blocks.define({
    type: 'sn_add_effect', cat: 'sound', shape: 'stack',
    rows: ['add {AMOUNT} to my sound {EFFECT}'],
    args: { AMOUNT: { kind: 'num', value: 2 }, EFFECT },
    tip: 'Changes the pitch or the left-right place of the sounds I start after this.'
  });

  C.Blocks.define({
    type: 'sn_clear_effects', cat: 'sound', shape: 'stack',
    rows: ['make my sound normal'], args: {},
    tip: 'Puts my pitch and left-right back to 0.'
  });

  C.Blocks.define({
    type: 'sn_stop', cat: 'sound', shape: 'stack',
    rows: ['silence all sounds'], args: {},
    tip: 'Stops every sound from every sprite.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
