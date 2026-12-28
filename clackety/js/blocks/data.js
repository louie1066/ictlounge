// js/blocks/data.js
// Data blocks (variables and lists), as in BLOCKS.md. Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'va_get', cat: 'data', shape: 'value',
    rows: ['{VAR}'],
    args: { VAR: { kind: 'var' } },
    tip: 'The value of this variable.'
  });

  C.Blocks.define({
    type: 'va_set', cat: 'data', shape: 'stack',
    rows: ['make {VAR} equal {VALUE}'],
    args: { VAR: { kind: 'var' }, VALUE: { kind: 'text', value: '0' } },
    tip: 'Puts this value in the variable, in place of the old one.'
  });

  C.Blocks.define({
    type: 'va_add', cat: 'data', shape: 'stack',
    rows: ['add {AMOUNT} onto {VAR}'],
    args: { AMOUNT: { kind: 'num', value: 1 }, VAR: { kind: 'var' } },
    tip: 'Adds this number to the variable. A negative number takes away.'
  });

  C.Blocks.define({
    type: 'va_show', cat: 'data', shape: 'stack',
    rows: ['{SHOW} {VAR} on the stage'],
    args: {
      SHOW: { kind: 'drop', options: [['show', 'show'], ['hide', 'hide']], value: 'show' },
      VAR: { kind: 'var' }
    },
    tip: 'Shows or hides the box with this variable on the stage.'
  });

  C.Blocks.define({
    type: 'li_get', cat: 'data', shape: 'value',
    rows: ['{LIST}'],
    args: { LIST: { kind: 'list' } },
    tip: 'Everything in the list, with commas in between.'
  });

  C.Blocks.define({
    type: 'li_add', cat: 'data', shape: 'stack',
    rows: ['put {ITEM} at the end of {LIST}'],
    args: { ITEM: { kind: 'text', value: 'apple' }, LIST: { kind: 'list' } },
    tip: 'Adds one more item to the end of the list.'
  });

  C.Blocks.define({
    type: 'li_insert', cat: 'data', shape: 'stack',
    rows: ['slip {ITEM} into {LIST} as item {N}'],
    args: { ITEM: { kind: 'text', value: 'plum' }, LIST: { kind: 'list' }, N: { kind: 'num', value: 1 } },
    tip: 'Puts a new item at that place. The items after it move along by one.'
  });

  C.Blocks.define({
    type: 'li_delete', cat: 'data', shape: 'stack',
    rows: ['take out item {N} of {LIST}'],
    args: { N: { kind: 'num', value: 1 }, LIST: { kind: 'list' } },
    tip: 'Removes one item from the list. Item 1 is the first.'
  });

  C.Blocks.define({
    type: 'li_clear', cat: 'data', shape: 'stack',
    rows: ['empty {LIST}'],
    args: { LIST: { kind: 'list' } },
    tip: 'Removes every item from the list.'
  });

  C.Blocks.define({
    type: 'li_replace', cat: 'data', shape: 'stack',
    rows: ['swap item {N} of {LIST} for {ITEM}'],
    args: { N: { kind: 'num', value: 1 }, LIST: { kind: 'list' }, ITEM: { kind: 'text', value: 'pear' } },
    tip: 'Puts something new in place of one item. Item 1 is the first.'
  });

  C.Blocks.define({
    type: 'li_item', cat: 'data', shape: 'value',
    rows: ['item number {N} from {LIST}'],
    args: { N: { kind: 'num', value: 1 }, LIST: { kind: 'list' } },
    tip: 'One item from the list. Item 1 is the first.'
  });

  C.Blocks.define({
    type: 'li_length', cat: 'data', shape: 'value',
    rows: ['number of items in {LIST}'],
    args: { LIST: { kind: 'list' } },
    tip: 'How many items are in the list.'
  });

  C.Blocks.define({
    type: 'li_contains', cat: 'data', shape: 'boolean',
    rows: ['is {ITEM} in {LIST}?'],
    args: { ITEM: { kind: 'text', value: 'apple' }, LIST: { kind: 'list' } },
    tip: 'True if one of the items in the list is the same as this.'
  });

  C.Blocks.define({
    type: 'li_find', cat: 'data', shape: 'value',
    rows: ['position of {ITEM} in {LIST}'],
    args: { ITEM: { kind: 'text', value: 'apple' }, LIST: { kind: 'list' } },
    tip: 'The number of the first item that is the same as this. 0 if it is not in the list.'
  });

  C.Blocks.define({
    type: 'li_show', cat: 'data', shape: 'stack',
    rows: ['{SHOW} the list {LIST} on the stage'],
    args: {
      SHOW: { kind: 'drop', options: [['show', 'show'], ['hide', 'hide']], value: 'show' },
      LIST: { kind: 'list' }
    },
    tip: 'Shows or hides the box with this list on the stage.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
