// js/blocks/looks.js
// Looks blocks, as in BLOCKS.md. Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'lo_say', cat: 'looks', shape: 'stack', stage: false,
    rows: ['say {TEXT} in a bubble'],
    args: { TEXT: { kind: 'text', value: 'Good day!' } },
    tip: 'Shows a speech bubble. It stays until I say something else. Say nothing to take it away.'
  });

  C.Blocks.define({
    type: 'lo_say_for', cat: 'looks', shape: 'stack', stage: false,
    rows: ['say {TEXT} and hold for {SECS} sec'],
    args: { TEXT: { kind: 'text', value: 'Good day!' }, SECS: { kind: 'num', value: 2 } },
    tip: 'Shows a speech bubble for that many seconds, then takes it away.'
  });

  C.Blocks.define({
    type: 'lo_think', cat: 'looks', shape: 'stack', stage: false,
    rows: ['show the thought {TEXT}'],
    args: { TEXT: { kind: 'text', value: 'I wonder...' } },
    tip: 'Shows a thought bubble. It stays until I say or think something else.'
  });

  C.Blocks.define({
    type: 'lo_think_for', cat: 'looks', shape: 'stack', stage: false,
    rows: ['ponder {TEXT} for {SECS} sec'],
    args: { TEXT: { kind: 'text', value: 'I wonder...' }, SECS: { kind: 'num', value: 2 } },
    tip: 'Shows a thought bubble for that many seconds, then takes it away.'
  });

  C.Blocks.define({
    type: 'lo_costume', cat: 'looks', shape: 'stack', stage: false,
    rows: ['wear costume {COSTUME}'],
    args: { COSTUME: { kind: 'pick', source: 'costumes', value: 'first' } },
    tip: 'Changes my picture to this costume.'
  });

  C.Blocks.define({
    type: 'lo_next_costume', cat: 'looks', shape: 'stack', stage: false,
    rows: ['wear my next costume'], args: {},
    tip: 'Changes to the next costume in my list. After the last one comes the first.'
  });

  C.Blocks.define({
    type: 'lo_backdrop', cat: 'looks', shape: 'stack',
    rows: ['change backdrop to {BACKDROP}'],
    args: { BACKDROP: { kind: 'pick', source: 'backdrops', value: 'first' } },
    tip: 'Changes the picture behind all the sprites.'
  });

  C.Blocks.define({
    type: 'lo_backdrop_wait', cat: 'looks', shape: 'stack',
    rows: ['set backdrop {BACKDROP} and wait'],
    args: { BACKDROP: { kind: 'pick', source: 'backdrops', value: 'first' } },
    tip: 'Changes the backdrop, then waits until every script that this started has finished.'
  });

  C.Blocks.define({
    type: 'lo_next_backdrop', cat: 'looks', shape: 'stack',
    rows: ['move on to the next backdrop'], args: {},
    tip: 'Changes to the next backdrop. After the last one comes the first.'
  });

  C.Blocks.define({
    type: 'lo_set_size', cat: 'looks', shape: 'stack', stage: false,
    rows: ['make my size {SIZE} %'],
    args: { SIZE: { kind: 'num', value: 100 } },
    tip: 'Sets my size. 100 is my normal size. It can be from 5 to 400.'
  });

  C.Blocks.define({
    type: 'lo_add_size', cat: 'looks', shape: 'stack', stage: false,
    rows: ['grow by {SIZE} %'],
    args: { SIZE: { kind: 'num', value: 10 } },
    tip: 'Makes me bigger. A negative number makes me smaller.'
  });

  const EFFECT = {
    kind: 'drop', options: [['colour shift', 'colour'], ['see-through', 'see_through'], ['brightness', 'brightness']],
    value: 'colour'
  };

  C.Blocks.define({
    type: 'lo_add_effect', cat: 'looks', shape: 'stack',
    rows: ['add {AMOUNT} to my {EFFECT} effect'],
    args: { AMOUNT: { kind: 'num', value: 25 }, EFFECT },
    tip: 'Makes an effect on my picture stronger. A negative number makes it weaker.'
  });

  C.Blocks.define({
    type: 'lo_set_effect', cat: 'looks', shape: 'stack',
    rows: ['make my {EFFECT} effect {VALUE}'],
    args: { EFFECT, VALUE: { kind: 'num', value: 50 } },
    tip: 'Colour shift goes round every 360. See-through is 0 (solid) to 100 (cannot be seen). Brightness is -100 (black) to 100 (white).'
  });

  C.Blocks.define({
    type: 'lo_clear_effects', cat: 'looks', shape: 'stack',
    rows: ['remove all my effects'], args: {},
    tip: 'Puts my picture back to how it normally looks.'
  });

  C.Blocks.define({
    type: 'lo_show', cat: 'looks', shape: 'stack', stage: false,
    rows: ['appear'], args: {},
    tip: 'Makes me visible on the stage again.'
  });

  C.Blocks.define({
    type: 'lo_hide', cat: 'looks', shape: 'stack', stage: false,
    rows: ['disappear'], args: {},
    tip: 'Hides me. While I am hidden I cannot be clicked or touched.'
  });

  C.Blocks.define({
    type: 'lo_layer_end', cat: 'looks', shape: 'stack', stage: false,
    rows: ['move me to the {END}'],
    args: { END: { kind: 'drop', options: [['very front', 'front'], ['very back', 'back']], value: 'front' } },
    tip: 'Puts me in front of all the other sprites, or behind them all.'
  });

  C.Blocks.define({
    type: 'lo_layer_step', cat: 'looks', shape: 'stack', stage: false,
    rows: ['move me {PLACES} layer(s) {WAY}'],
    args: {
      PLACES: { kind: 'num', value: 1 },
      WAY: { kind: 'drop', options: [['nearer the front', 'front'], ['nearer the back', 'back']], value: 'front' }
    },
    tip: 'Moves me past that many sprites, so that I am drawn over them or under them.'
  });

  const WHICH = { kind: 'drop', options: [['number', 'number'], ['name', 'name']], value: 'number' };

  C.Blocks.define({
    type: 'lo_costume_info', cat: 'looks', shape: 'value', stage: false,
    rows: ['my costume {WHICH}'],
    args: { WHICH },
    tip: 'The number or the name of the costume I am wearing. The first costume is number 1.'
  });

  C.Blocks.define({
    type: 'lo_backdrop_info', cat: 'looks', shape: 'value',
    rows: ['backdrop {WHICH}'],
    args: { WHICH },
    tip: 'The number or the name of the backdrop on the stage now. The first backdrop is number 1.'
  });

  C.Blocks.define({
    type: 'lo_size', cat: 'looks', shape: 'value', stage: false,
    rows: ['my size'], args: {},
    tip: 'My size. 100 is my normal size.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
