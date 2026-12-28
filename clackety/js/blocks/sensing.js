// js/blocks/sensing.js
// Sensing blocks, as in BLOCKS.md. Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'se_touch_sprite', cat: 'sensing', shape: 'boolean', stage: false,
    rows: ['am I touching {TARGET}?'],
    args: { TARGET: { kind: 'pick', source: 'touch', value: '_mouse_' } },
    tip: 'True if I am touching the pointer or that sprite. We must both be showing.'
  });

  C.Blocks.define({
    type: 'se_touch_edge', cat: 'sensing', shape: 'boolean', stage: false,
    rows: ['am I touching the edge?'], args: {},
    tip: 'True if I am touching an edge of the stage.'
  });

  C.Blocks.define({
    type: 'se_touch_colour', cat: 'sensing', shape: 'boolean', stage: false,
    rows: ['am I touching the colour {COLOUR}?'],
    args: { COLOUR: { kind: 'colour', value: '#D94F30' } },
    tip: 'True if I am touching that colour on the stage.'
  });

  C.Blocks.define({
    type: 'se_colour_colour', cat: 'sensing', shape: 'boolean', stage: false,
    rows: ['is my colour {MINE} on colour {OTHER}?'],
    args: { MINE: { kind: 'colour', value: '#1F5FA8' }, OTHER: { kind: 'colour', value: '#D94F30' } },
    tip: 'True if a part of me in the first colour is over something in the second colour.'
  });

  C.Blocks.define({
    type: 'se_key', cat: 'sensing', shape: 'boolean',
    rows: ['is the {KEY} key down?'],
    args: { KEY: { kind: 'drop', options: C.Blocks.keyOptions(), value: 'space' } },
    tip: 'True while that key is held down. Choose “any” for every key in the list.'
  });

  C.Blocks.define({
    type: 'se_mouse_down', cat: 'sensing', shape: 'boolean',
    rows: ['is the mouse button down?'], args: {},
    tip: 'True while the mouse button is held down, or a finger is on the stage.'
  });

  C.Blocks.define({
    type: 'se_mouse_x', cat: 'sensing', shape: 'value',
    rows: ['pointer x'], args: {},
    tip: 'How far across the stage the pointer is, from −320 to 320.'
  });

  C.Blocks.define({
    type: 'se_mouse_y', cat: 'sensing', shape: 'value',
    rows: ['pointer y'], args: {},
    tip: 'How far up or down the stage the pointer is, from −200 to 200.'
  });

  C.Blocks.define({
    type: 'se_ask', cat: 'sensing', shape: 'stack',
    rows: ['ask {QUESTION}'],
    args: { QUESTION: { kind: 'text', value: 'What is your name?' } },
    tip: 'Asks a question and waits for someone to type an answer. The answer goes into “the answer”.'
  });

  C.Blocks.define({
    type: 'se_answer', cat: 'sensing', shape: 'value',
    rows: ['the answer'], args: {},
    tip: 'What was typed for the last question. It is empty until a question has been answered.'
  });

  C.Blocks.define({
    type: 'se_timer', cat: 'sensing', shape: 'value',
    rows: ['seconds on the timer'], args: {},
    tip: 'How many seconds have passed since Go was pressed or the timer was restarted.'
  });

  C.Blocks.define({
    type: 'se_timer_reset', cat: 'sensing', shape: 'stack',
    rows: ['restart the timer'], args: {},
    tip: 'Sets the timer back to 0 seconds.'
  });

  C.Blocks.define({
    type: 'se_distance', cat: 'sensing', shape: 'value', stage: false,
    rows: ['how far to {TARGET}'],
    args: { TARGET: { kind: 'pick', source: 'distance', value: '_mouse_' } },
    tip: 'How far it is from my middle to the pointer or to the middle of that sprite.'
  });

  C.Blocks.define({
    type: 'se_loudness', cat: 'sensing', shape: 'value',
    rows: ['microphone loudness'], args: {},
    tip: 'How loud it is near the microphone, from 0 to 100. Nothing is recorded or sent. 0 if there is no microphone.'
  });

  C.Blocks.define({
    type: 'se_of', cat: 'sensing', shape: 'value',
    rows: ['look up {WHAT} of {TARGET}'],
    args: {
      WHAT: {
        kind: 'drop', value: 'x',
        options: [['x', 'x'], ['y', 'y'], ['heading', 'heading'], ['costume number', 'costume_number'],
          ['costume name', 'costume_name'], ['size', 'size'], ['backdrop number', 'backdrop_number'],
          ['backdrop name', 'backdrop_name']]
      },
      TARGET: { kind: 'pick', source: 'subject', value: '_stage_' }
    },
    tip: 'Finds out where another sprite is, which way it faces or what it looks like. The stage has backdrops.'
  });

  C.Blocks.define({
    type: 'se_date', cat: 'sensing', shape: 'value',
    rows: ['the {PART} right now'],
    args: {
      PART: {
        kind: 'drop', value: 'year',
        options: [['year', 'year'], ['month', 'month'], ['date', 'date'], ['weekday (Monday is 1)', 'weekday'],
          ['hour', 'hour'], ['minute', 'minute'], ['second', 'second']]
      }
    },
    tip: 'A part of today’s date or time, from the clock of this device.'
  });

  C.Blocks.define({
    type: 'se_days', cat: 'sensing', shape: 'value',
    rows: ['days since 1 January 2000'], args: {},
    tip: 'How many whole days have gone by since the first day of the year 2000.'
  });

  C.Blocks.define({
    type: 'se_draggable', cat: 'sensing', shape: 'stack', stage: false,
    rows: ['let people drag me: {CAN}'],
    args: { CAN: { kind: 'drop', options: [['yes', 'yes'], ['no', 'no']], value: 'yes' } },
    tip: 'Whether I can be dragged with the mouse or a finger while the program is running.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
