/* Challenge 7: iteration with variables (a times table). */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    const answers = n => Array.from({ length: 10 }, (_, i) => String(n * (i + 1)));
    const run = (n, set) => ({ seconds: 45, set, checks: [
      { type: 'says-order', texts: answers(n), match: 'is',
        pass: 'The ' + n + ' times table is right.',
        fail: 'With ' + n + ' in “table”, Tock should say ' + n + ', ' + 2 * n + ', ' + 3 * n + ' and so on up to ' +
          10 * n + ', one number in each bubble. Tock said: {got}.' },
      { type: 'never-says', text: String(n * 11), match: 'is', pass: 'Tock stops after ten answers (table of ' + n + ').',
        fail: 'Tock went on too far. Stop after ten answers, at ' + 10 * n + '.' }
    ] });
    return {
      format: 'clackety-challenge', version: 1, id: 'times-table-machine', kind: 'challenge',
      title: 'The times table machine', level: 3, concepts: ['iteration', 'variables'],
      goal: 'Turn Tock into a times table machine. Tock says the first ten answers of the table whose number is in ' +
        'the box “table”, one number in each bubble: with 3 that is 3, 6, 9 and so on up to 30.\nIt must still work ' +
        'when the number in the box changes.',
      hints: [
        'Ten answers means doing something ten times. And the number 3 is already waiting in a box called “table”.',
        'You can count with “n” from 1 to 10 and multiply, or keep a running “total” that grows by “table” each time.',
        'Inside the loop, say “n × table” and hold it for a moment. Use the “table” block, not the number 3.'
      ],
      allowed: ['ev_go', 'ct_repeat', 'ct_count', 'ct_until', 'ct_wait', 'va_set', 'va_add', 'va_get', 'va_show',
        'op_add', 'op_multiply', 'op_greater', 'op_equals', 'lo_say', 'lo_say_for'],
      starter: B.project({
        title: 'The times table machine', backdrop: 'desk',
        sprites: [
          B.sprite({ name: 'Gem', asset: 'gem', x: 210, y: -90, size: 70 }),
          B.sprite({ name: 'Tock', asset: 'tock', x: -40, y: -60, size: 140,
            scripts: [[B.b('ev_go'), B.b('lo_say_for', { TEXT: '3', SECS: 1 })]] })
        ],
        names: [{ name: 'table', kind: 'variable', value: 3 }, { name: 'total', kind: 'variable' },
          { name: 'n', kind: 'variable', show: false }]
      }),
      runs: [run(3), run(7, { table: 7 })],
      checks: [
        { type: 'uses', blocks: ['ct_repeat', 'ct_forever', 'ct_until', 'ct_count'], min: 1,
          pass: 'A loop does the counting.',
          fail: 'Use a loop to work through the ten answers.' }
      ],
      success: 'Your machine works for any table! A loop and a variable together can do a lot of sums for you.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
