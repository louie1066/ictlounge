// js/blocks/looks.js
// Owner: task 4. Looks blocks, as in BLOCKS.md. Headless.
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
    rows: ['say {TEXT} and hold for {SECS} seconds'],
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
    type: 'lo_size', cat: 'looks', shape: 'value', stage: false,
    rows: ['my size'], args: {},
    tip: 'My size. 100 is my normal size.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
