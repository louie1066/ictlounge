/* Bug Hunt 4: a variable that is reset in the wrong place (nested loops). */
(function (C) {
  'use strict';
  C.Content.add('bughunt', () => {
    const B = C.Build;
    const line = n => 'Gems in this row: ' + n;
    const rows = (n, set) => ({ seconds: 20, set, checks: [
      { type: 'says-order', texts: [line(n), line(n), line(n)], match: 'is',
        pass: 'With ' + n + ' gems in a row, every row is counted as ' + n + '.',
        fail: 'With ' + n + ' gems in a row, the Gem should say “' + line(n) + '” after each of the three rows. ' +
          'What it said: {got}.' },
      { type: 'ran', block: 'pe_stamp', op: '=', value: 3 * n,
        pass: 'Three rows of ' + n + ' gems are printed.',
        fail: 'There should be three rows of ' + n + ' gems, ' + 3 * n + ' in all, but {got} were printed.' }
    ] });
    return {
      format: 'clackety-challenge', version: 1, id: 'the-greedy-count', kind: 'bughunt',
      title: 'The greedy count', level: 4, concepts: ['variables', 'iteration'],
      goal: 'The Gem prints three rows of treasure. After each row it should say how many gems are in that row ' +
        'alone.\nThe variable “gems in a row” says how long a row is. It might be changed, so your fix must work ' +
        'for any number.',
      symptom: 'The first row is counted correctly. The second and third rows are said to hold far more gems than you can see.',
      hints: [
        'Watch the variable “row” on the stage while the program runs. What should it be just before a new row starts?',
        'Press Step until the first row is finished, then carry on stepping into the second. Which block could have emptied “row”, and did it run again?',
        'There is a loop inside a loop. “row” must go back to 0 once for every row: not just once, and not for every gem.'
      ],
      allowed: ['ev_go', 'ct_repeat', 'ct_count', 'ct_wait', 'va_set', 'va_add', 'va_get', 'op_add', 'op_subtract',
        'op_join', 'lo_say', 'lo_say_for', 'mo_add_x', 'mo_add_y', 'mo_set_x', 'mo_set_y', 'pe_stamp', 'pe_clear'],
      starter: B.project({
        title: 'The greedy count', backdrop: 'desk',
        sprites: [
          B.sprite({ name: 'Juno', asset: 'juno', x: 230, y: -100, size: 110 }),
          B.sprite({ name: 'Gem', asset: 'gem', x: -200, y: 45, size: 55, scripts: [[
            B.b('ev_go'),
            B.b('va_set', { VAR: 'row', VALUE: 0 }),
            B.b('mo_set_y', { Y: 45 }),
            B.b('ct_repeat', { TIMES: 3, DO: [
              B.b('mo_set_x', { X: -200 }),
              B.b('ct_repeat', { TIMES: B.b('va_get', { VAR: 'gems in a row' }), DO: [
                B.b('pe_stamp'),
                B.b('va_add', { AMOUNT: 1, VAR: 'row' }),
                B.b('mo_add_x', { DX: 70 }),
                B.b('ct_wait', { SECS: 0.2 })
              ] }),
              B.b('lo_say_for', { TEXT: B.b('op_join', { A: 'Gems in this row: ', B: B.b('va_get', { VAR: 'row' }) }), SECS: 1.5 }),
              B.b('mo_add_y', { DY: -80 })
            ] })
          ]] })
        ],
        names: [{ name: 'row', kind: 'variable', value: 0 }, { name: 'gems in a row', kind: 'variable', value: 4 }]
      }),
      runs: [rows(4), rows(5, { 'gems in a row': 5 })],
      checks: [],
      success: 'Well spotted! A counter has to be reset at the right moment. Here that is once per row: inside ' +
        'the outer loop, but outside the inner one.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
