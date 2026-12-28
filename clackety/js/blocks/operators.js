// js/blocks/operators.js
// Operators blocks, as in BLOCKS.md. Headless.
(function (C) {
  'use strict';

  C.Blocks.define({
    type: 'op_add', cat: 'operators', shape: 'value',
    rows: ['{A} + {B}'],
    args: { A: { kind: 'num', value: 1 }, B: { kind: 'num', value: 1 } },
    tip: 'Adds the two numbers.'
  });

  C.Blocks.define({
    type: 'op_subtract', cat: 'operators', shape: 'value',
    rows: ['{A} − {B}'],
    args: { A: { kind: 'num', value: 1 }, B: { kind: 'num', value: 1 } },
    tip: 'Takes the second number away from the first.'
  });

  C.Blocks.define({
    type: 'op_multiply', cat: 'operators', shape: 'value',
    rows: ['{A} × {B}'],
    args: { A: { kind: 'num', value: 2 }, B: { kind: 'num', value: 2 } },
    tip: 'Multiplies the two numbers.'
  });

  C.Blocks.define({
    type: 'op_divide', cat: 'operators', shape: 'value',
    rows: ['{A} ÷ {B}'],
    args: { A: { kind: 'num', value: 10 }, B: { kind: 'num', value: 2 } },
    tip: 'Divides the first number by the second. Dividing by 0 gives 0.'
  });

  C.Blocks.define({
    type: 'op_remainder', cat: 'operators', shape: 'value',
    rows: ['remainder of {A} ÷ {B}'],
    args: { A: { kind: 'num', value: 10 }, B: { kind: 'num', value: 3 } },
    tip: 'What is left over after dividing. The remainder of 10 ÷ 3 is 1.'
  });

  C.Blocks.define({
    type: 'op_random', cat: 'operators', shape: 'value',
    rows: ['random number between {A} and {B}'],
    args: { A: { kind: 'num', value: 1 }, B: { kind: 'num', value: 10 } },
    tip: 'Picks a number between these two. Either of them can be picked too.'
  });

  C.Blocks.define({
    type: 'op_equals', cat: 'operators', shape: 'boolean',
    rows: ['{A} = {B}'],
    args: { A: { kind: 'text', value: '' }, B: { kind: 'text', value: '50' } },
    tip: 'True if both sides are the same. Capital letters do not matter.'
  });

  C.Blocks.define({
    type: 'op_less', cat: 'operators', shape: 'boolean',
    rows: ['{A} < {B}'],
    args: { A: { kind: 'text', value: '' }, B: { kind: 'text', value: '50' } },
    tip: 'True if the first is smaller than the second. Words are compared in alphabetical order.'
  });

  C.Blocks.define({
    type: 'op_greater', cat: 'operators', shape: 'boolean',
    rows: ['{A} > {B}'],
    args: { A: { kind: 'text', value: '' }, B: { kind: 'text', value: '50' } },
    tip: 'True if the first is bigger than the second. Words are compared in alphabetical order.'
  });

  C.Blocks.define({
    type: 'op_and', cat: 'operators', shape: 'boolean',
    rows: ['{A} and {B}'],
    args: { A: { kind: 'bool' }, B: { kind: 'bool' } },
    tip: 'True only if both sides are true.'
  });

  C.Blocks.define({
    type: 'op_or', cat: 'operators', shape: 'boolean',
    rows: ['{A} or {B}'],
    args: { A: { kind: 'bool' }, B: { kind: 'bool' } },
    tip: 'True if one side is true, or both are.'
  });

  C.Blocks.define({
    type: 'op_not', cat: 'operators', shape: 'boolean',
    rows: ['not {A}'],
    args: { A: { kind: 'bool' } },
    tip: 'Turns true into false, and false into true.'
  });

  C.Blocks.define({
    type: 'op_bool', cat: 'operators', shape: 'boolean',
    rows: ['{VALUE}'],
    args: { VALUE: { kind: 'drop', options: [['true', 'true'], ['false', 'false']], value: 'true' } },
    tip: 'Always true, or always false.'
  });

  C.Blocks.define({
    type: 'op_join', cat: 'operators', shape: 'value',
    rows: ['join {A} with {B}'],
    args: { A: { kind: 'text', value: 'Hello ' }, B: { kind: 'text', value: 'world' } },
    tip: 'Puts two pieces of text together to make one.'
  });

  C.Blocks.define({
    type: 'op_letter', cat: 'operators', shape: 'value',
    rows: ['character {N} of {TEXT}'],
    args: { N: { kind: 'num', value: 1 }, TEXT: { kind: 'text', value: 'world' } },
    tip: 'One character from the text. Character 1 is the first.'
  });

  C.Blocks.define({
    type: 'op_length', cat: 'operators', shape: 'value',
    rows: ['number of characters in {TEXT}'],
    args: { TEXT: { kind: 'text', value: 'world' } },
    tip: 'How many characters are in the text.'
  });

  C.Blocks.define({
    type: 'op_round', cat: 'operators', shape: 'value',
    rows: ['{N} rounded to a whole number'],
    args: { N: { kind: 'num', value: 3.6 } },
    tip: 'The nearest whole number. A half goes up: 2.5 becomes 3.'
  });

  C.Blocks.define({
    type: 'op_contains', cat: 'operators', shape: 'boolean',
    rows: ['does text {A} have {B} in it?'],
    args: { A: { kind: 'text', value: 'banana' }, B: { kind: 'text', value: 'nan' } },
    tip: 'True if the second piece of text is somewhere inside the first. Capital letters do not matter.'
  });

  C.Blocks.define({
    type: 'op_maths', cat: 'operators', shape: 'value',
    rows: ['apply {FUNC} to {N}'],
    args: {
      FUNC: {
        kind: 'drop', value: 'sqrt',
        options: [['remove minus', 'abs'], ['round down', 'floor'], ['round up', 'ceiling'], ['square root', 'sqrt'],
          ['sin', 'sin'], ['cos', 'cos'], ['tan', 'tan'], ['asin', 'asin'], ['acos', 'acos'], ['atan', 'atan'],
          ['ln', 'ln'], ['log', 'log'], ['e to the power', 'exp'], ['10 to the power', 'pow10']]
      },
      N: { kind: 'num', value: 9 }
    },
    tip: 'Does a piece of maths to the number. Angles are in degrees. If there is no answer, it gives 0.'
  });
})(globalThis.Clackety = globalThis.Clackety || {});
