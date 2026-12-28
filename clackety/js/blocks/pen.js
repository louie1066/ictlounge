// js/blocks/pen.js
// Pen blocks, as in BLOCKS.md. Not offered for the stage (stage:false). Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'pe_down', cat: 'pen', shape: 'stack', stage: false,
    rows: ['put the pen down'], args: {},
    tip: 'Starts drawing. I leave a line behind me when I move.'
  });

  C.Blocks.define({
    type: 'pe_up', cat: 'pen', shape: 'stack', stage: false,
    rows: ['lift the pen'], args: {},
    tip: 'Stops drawing lines when I move.'
  });

  C.Blocks.define({
    type: 'pe_clear', cat: 'pen', shape: 'stack', stage: false,
    rows: ['wipe the drawing away'], args: {},
    tip: 'Wipes away every line and every printed copy.'
  });

  C.Blocks.define({
    type: 'pe_colour', cat: 'pen', shape: 'stack', stage: false,
    rows: ['draw in {COLOUR}'],
    args: { COLOUR: { kind: 'colour', value: '#1F5FA8' } },
    tip: 'Sets the colour of the pen lines.'
  });

  C.Blocks.define({
    type: 'pe_shift_colour', cat: 'pen', shape: 'stack', stage: false,
    rows: ['shift the pen colour by {AMOUNT}'],
    args: { AMOUNT: { kind: 'num', value: 10 } },
    tip: 'Changes the pen to a different colour a little at a time. 360 goes all the way round to the same colour.'
  });

  C.Blocks.define({
    type: 'pe_width', cat: 'pen', shape: 'stack', stage: false,
    rows: ['make the pen {WIDTH} wide'],
    args: { WIDTH: { kind: 'num', value: 3 } },
    tip: 'Sets how thick my lines are, from 1 to 100.'
  });

  C.Blocks.define({
    type: 'pe_add_width', cat: 'pen', shape: 'stack', stage: false,
    rows: ['widen the pen by {AMOUNT}'],
    args: { AMOUNT: { kind: 'num', value: 1 } },
    tip: 'Makes my lines thicker. A negative number makes them thinner.'
  });

  const TONE = {
    kind: 'drop', options: [['brightness', 'brightness'], ['saturation', 'saturation'], ['see-through', 'see_through']],
    value: 'brightness'
  };

  C.Blocks.define({
    type: 'pe_set_tone', cat: 'pen', shape: 'stack', stage: false,
    rows: ['make the pen {TONE} {VALUE}'],
    args: { TONE, VALUE: { kind: 'num', value: 50 } },
    tip: 'From 0 to 100. Brightness 0 is black, saturation 0 is grey or white, see-through 100 cannot be seen.'
  });

  C.Blocks.define({
    type: 'pe_add_tone', cat: 'pen', shape: 'stack', stage: false,
    rows: ['add {AMOUNT} to pen {TONE}'],
    args: { AMOUNT: { kind: 'num', value: 10 }, TONE },
    tip: 'Changes the pen a little at a time. A negative number goes the other way.'
  });

  C.Blocks.define({
    type: 'pe_stamp', cat: 'pen', shape: 'stack', stage: false,
    rows: ['print a copy of me here'], args: {},
    tip: 'Prints my picture onto the stage. It stays there when I move away.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
