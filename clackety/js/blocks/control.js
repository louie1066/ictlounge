// js/blocks/control.js
// Owner: task 4. Control blocks, as in BLOCKS.md. Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'ct_wait', cat: 'control', shape: 'stack',
    rows: ['wait for {SECS} seconds'],
    args: { SECS: { kind: 'num', value: 1 } },
    tip: 'Waits for that many seconds before the next block.'
  });

  C.Blocks.define({
    type: 'ct_repeat', cat: 'control', shape: 'stack',
    rows: ['repeat {TIMES} times', '{DO}'],
    args: { TIMES: { kind: 'num', value: 10 }, DO: { kind: 'stack' } },
    tip: 'Runs the blocks inside it that many times.'
  });

  C.Blocks.define({
    type: 'ct_forever', cat: 'control', shape: 'cap',
    rows: ['keep going forever', '{DO}'],
    args: { DO: { kind: 'stack' } },
    tip: 'Runs the blocks inside it again and again until the program is stopped.'
  });

  C.Blocks.define({
    type: 'ct_if', cat: 'control', shape: 'stack',
    rows: ['if {COND} do', '{DO}'],
    args: { COND: { kind: 'bool' }, DO: { kind: 'stack' } },
    tip: 'Runs the blocks inside it only if the condition is true.'
  });

  C.Blocks.define({
    type: 'ct_if_else', cat: 'control', shape: 'stack',
    rows: ['if {COND} do', '{DO}', 'otherwise', '{ELSE}'],
    args: { COND: { kind: 'bool' }, DO: { kind: 'stack' }, ELSE: { kind: 'stack' } },
    tip: 'Runs the first blocks if the condition is true. If not, runs the second ones.'
  });

  C.Blocks.define({
    type: 'ct_until', cat: 'control', shape: 'stack',
    rows: ['keep going until {COND}', '{DO}'],
    args: { COND: { kind: 'bool' }, DO: { kind: 'stack' } },
    tip: 'Runs the blocks inside it again and again until the condition is true.'
  });

  C.Blocks.define({
    type: 'ct_wait_until', cat: 'control', shape: 'stack',
    rows: ['hold on until {COND}'],
    args: { COND: { kind: 'bool' } },
    tip: 'Waits until the condition is true, then carries on.'
  });

  C.Blocks.define({
    type: 'ct_count', cat: 'control', shape: 'stack',
    rows: ['count with {VAR} from {FROM} to {TO}', '{DO}'],
    args: {
      VAR: { kind: 'var' },
      FROM: { kind: 'num', value: 1 },
      TO: { kind: 'num', value: 10 },
      DO: { kind: 'stack' }
    },
    tip: 'Runs the blocks inside it once for each number, and puts the number in the variable each time.'
  });

  C.Blocks.define({
    type: 'ct_stop', cat: 'control', shape: 'cap',
    rows: ['stop running {WHAT}'],
    args: {
      WHAT: {
        kind: 'drop',
        options: [['everything', 'all'], ['this script', 'script'], ['my other scripts', 'others']],
        value: 'all'
      }
    },
    tip: 'Stops everything, only this script, or my other scripts. Nothing can go below this block.'
  });

  C.Blocks.define({
    type: 'ct_clone', cat: 'control', shape: 'stack',
    rows: ['make a clone of {TARGET}'],
    args: { TARGET: { kind: 'pick', source: 'clone', value: '_me_' } },
    tip: 'Makes a copy of a sprite while the program runs. There can be up to 300 clones.'
  });

  C.Blocks.define({
    type: 'ct_clone_start', cat: 'control', shape: 'hat', stage: false,
    rows: ['when I begin as a clone'], args: {},
    tip: 'Starts this script in each new clone. Clones do not start when Go is pressed.'
  });

  C.Blocks.define({
    type: 'ct_clone_remove', cat: 'control', shape: 'cap', stage: false,
    rows: ['remove this clone'], args: {},
    tip: 'Takes this clone away. It does nothing if I am not a clone.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
