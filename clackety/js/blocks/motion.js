// js/blocks/motion.js
// Motion blocks, as in BLOCKS.md. Not offered for the stage (stage:false). Headless.
(function (C) {
  'use strict';

  const STAGE = false;

  C.Blocks.define({
    type: 'mo_forward', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['go forward {DISTANCE}'],
    args: { DISTANCE: { kind: 'num', value: 50 } },
    tip: 'Moves me the way I am facing. A negative number moves me back.'
  });

  C.Blocks.define({
    type: 'mo_back', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['go back {DISTANCE}'],
    args: { DISTANCE: { kind: 'num', value: 50 } },
    tip: 'Moves me backwards. I keep facing the same way.'
  });

  C.Blocks.define({
    type: 'mo_left', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['turn left {ANGLE}°'],
    args: { ANGLE: { kind: 'num', value: 90 } },
    tip: 'Turns me to the left (anticlockwise). 90 is a quarter turn.'
  });

  C.Blocks.define({
    type: 'mo_right', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['turn right {ANGLE}°'],
    args: { ANGLE: { kind: 'num', value: 90 } },
    tip: 'Turns me to the right (clockwise). 90 is a quarter turn.'
  });

  C.Blocks.define({
    type: 'mo_set_heading', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['set heading to {ANGLE}°'],
    args: { ANGLE: { kind: 'num', value: 0 } },
    tip: 'Points me in a direction: 0 is right, 90 is up, 180 is left and 270 is down.'
  });

  C.Blocks.define({
    type: 'mo_look_at', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['turn to look at {TARGET}'],
    args: { TARGET: { kind: 'pick', source: 'look', value: '_mouse_' } },
    tip: 'Turns me to face the pointer or another sprite.'
  });

  C.Blocks.define({
    type: 'mo_jump_xy', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['jump to x {X} y {Y}'],
    args: { X: { kind: 'num', value: 0 }, Y: { kind: 'num', value: 0 } },
    tip: 'Moves me straight to that place. x 0 y 0 is the middle of the stage.'
  });

  C.Blocks.define({
    type: 'mo_jump_to', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['jump to {TARGET}'],
    args: { TARGET: { kind: 'pick', source: 'jump', value: '_random_' } },
    tip: 'Moves me straight to a random place, the pointer or another sprite.'
  });

  C.Blocks.define({
    type: 'mo_slide_xy', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['slide to x {X} y {Y} over {SECS} sec'],
    args: { X: { kind: 'num', value: 0 }, Y: { kind: 'num', value: 0 }, SECS: { kind: 'num', value: 1 } },
    tip: 'Moves me smoothly to that place in the time you give. The next block waits until I get there.'
  });

  C.Blocks.define({
    type: 'mo_slide_to', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['slide to {TARGET} over {SECS} sec'],
    args: { TARGET: { kind: 'pick', source: 'jump', value: '_random_' }, SECS: { kind: 'num', value: 1 } },
    tip: 'Moves me smoothly to a random place, the pointer or another sprite. It aims for where that is when I set off.'
  });

  C.Blocks.define({
    type: 'mo_set_x', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['put x at {X}'],
    args: { X: { kind: 'num', value: 0 } },
    tip: 'Sets my x position (across the stage) to this number.'
  });

  C.Blocks.define({
    type: 'mo_add_x', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['add {DX} to x'],
    args: { DX: { kind: 'num', value: 10 } },
    tip: 'Adds this number to my x position. Negative moves left.'
  });

  C.Blocks.define({
    type: 'mo_set_y', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['put y at {Y}'],
    args: { Y: { kind: 'num', value: 0 } },
    tip: 'Sets my y position (up and down the stage) to this number.'
  });

  C.Blocks.define({
    type: 'mo_add_y', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['add {DY} to y'],
    args: { DY: { kind: 'num', value: 10 } },
    tip: 'Adds this number to my y position. Negative moves down.'
  });

  C.Blocks.define({
    type: 'mo_bounce', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['bounce off the edges'], args: {},
    tip: 'If I have reached an edge of the stage, turns me round so that I move away from it.'
  });

  C.Blocks.define({
    type: 'mo_turn_style', cat: 'motion', shape: 'stack', stage: STAGE,
    rows: ['when turning, {STYLE}'],
    args: {
      STYLE: {
        kind: 'drop',
        options: [['spin round', 'spin'], ['only flip left and right', 'flip'], ['stay upright', 'none']],
        value: 'spin'
      }
    },
    tip: 'Chooses how my picture changes when I turn: it can spin, only flip left and right, or stay upright.'
  });

  C.Blocks.define({
    type: 'mo_x', cat: 'motion', shape: 'value', stage: STAGE,
    rows: ['my x'], args: {},
    tip: 'How far across the stage I am. The middle is 0.'
  });

  C.Blocks.define({
    type: 'mo_y', cat: 'motion', shape: 'value', stage: STAGE,
    rows: ['my y'], args: {},
    tip: 'How far up or down the stage I am. The middle is 0.'
  });

  C.Blocks.define({
    type: 'mo_heading', cat: 'motion', shape: 'value', stage: STAGE,
    rows: ['my heading'], args: {},
    tip: 'The direction I am facing: 0 is right and 90 is up.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
