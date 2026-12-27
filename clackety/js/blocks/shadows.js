// js/blocks/shadows.js
// Owner: task 4. The four shadow blocks that fill value slots: numbers, text, colours and notes.
// A shadow is shown in an empty slot and replaced when a block is plugged in. Headless.
(function (C) {
  'use strict';

  const NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'];

  // MIDI number to a name such as C4 (60) or C#4 (61). Middle C is C4.
  function noteLabel(midi) {
    return NOTE_NAMES[midi % 12] + (Math.floor(midi / 12) - 1);
  }

  // Keys C4 to C6 (60 to 84), plus the four low notes the lessons use. Values are MIDI numbers as text.
  function noteOptions() {
    const list = [];
    for (let midi = 60; midi <= 84; midi++) list.push([noteLabel(midi), String(midi)]);
    [48, 52, 55, 57].forEach(function (midi) { list.push([noteLabel(midi), String(midi)]); });
    list.sort(function (a, b) { return Number(a[1]) - Number(b[1]); });
    return list;
  }

  C.Blocks.defineShadow({ type: 'cl_number', field: 'NUM', kind: 'num', value: 0 });
  C.Blocks.defineShadow({ type: 'cl_text', field: 'TEXT', kind: 'text', value: '' });
  C.Blocks.defineShadow({ type: 'cl_colour', field: 'COLOUR', kind: 'colour', value: '#D94F30' });
  C.Blocks.defineShadow({ type: 'cl_note', field: 'NOTE', kind: 'note', value: '60', options: noteOptions() });
})(globalThis.Clackety = globalThis.Clackety || {});
