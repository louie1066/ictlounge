/* Challenge 4: selection (keys). */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    const press = key => [{ at: 0.3, key, hold: 1 }];
    return {
      format: 'clackety-challenge', version: 1, id: 'steer-the-comet', kind: 'challenge',
      title: 'Steer the rocket', level: 2, concepts: ['selection', 'iteration'],
      goal: 'You are the pilot! Make Comet fly to the right while you hold the right arrow key, and to the left ' +
        'while you hold the left arrow key. When no arrow is held, Comet must stay still.\nUse an “if” block so ' +
        'that Comet can decide what to do.',
      hints: [
        'Comet has to keep checking the keys for as long as the program runs. Which block keeps going?',
        'Inside “keep going forever”, ask a question: if the right arrow key is down, move a little. Then do the same for left.',
        'Use two “if” blocks with “is the right arrow key down?” and “is the left arrow key down?”. Adding a negative number to x moves left.'
      ],
      allowed: ['ev_go', 'ct_forever', 'ct_if', 'ct_if_else', 'ct_until', 'ct_wait_until', 'ct_wait', 'se_key',
        'op_not', 'mo_add_x', 'mo_set_x', 'mo_x', 'mo_forward', 'mo_back', 'mo_set_heading', 'mo_turn_style', 'op_add', 'op_subtract'],
      starter: B.project({
        title: 'Steer the rocket', backdrop: 'night',
        sprites: [
          B.sprite({ name: 'Gem 1', asset: 'gem', x: -260, y: 0, size: 55 }),
          B.sprite({ name: 'Gem 2', asset: 'gem', x: 260, y: 0, size: 55 }),
          B.sprite({ name: 'Comet', asset: 'comet', scripts: [[B.b('ev_go'), B.b('ct_forever', { DO: [] })]] })
        ]
      }),
      runs: [
        { seconds: 2, inputs: press('right'), checks: [
          { type: 'sprite', sprite: 'Comet', prop: 'x', op: '>', value: 40,
            pass: 'The right arrow flies Comet to the right.',
            fail: 'With the right arrow held, Comet should fly to the right. Comet finished at x {got}.' }] },
        { seconds: 2, inputs: press('left'), checks: [
          { type: 'sprite', sprite: 'Comet', prop: 'x', op: '<', value: -40,
            pass: 'The left arrow flies Comet to the left.',
            fail: 'With the left arrow held, Comet should fly to the left. Comet finished at x {got}.' }] },
        { seconds: 2, checks: [
          { type: 'sprite', sprite: 'Comet', prop: 'x', op: '=', value: 0, tol: 1,
            pass: 'With no key held, Comet waits.',
            fail: 'With no key held, Comet should stay where it is, but it moved to x {got}. Only move inside an “if”.' }] }
      ],
      checks: [
        { type: 'uses', blocks: ['ct_if', 'ct_if_else', 'ct_until', 'ct_wait_until'], min: 1,
          pass: 'Comet makes a decision.',
          fail: 'Use a block that makes a decision, such as “if … do”, to check which key is down.' }
      ],
      success: 'Great flying! Your “if” blocks let Comet choose what to do, again and again. That is called selection.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
