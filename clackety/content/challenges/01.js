/* Challenge 1: sequence. */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    return {
      format: 'clackety-challenge', version: 1, id: 'fetch-the-gem', kind: 'challenge',
      title: 'Fetch the gem', level: 1, concepts: ['sequence'],
      goal: 'Tock has spotted a shiny gem across the meadow. Put blocks in order so that Tock walks to it and ' +
        'finishes right on top of it.\nPress Go to try your blocks, then press Check my work.',
      hints: [
        'Tock is facing right. Press Go and watch. Is Tock far enough along? What is still wrong after that?',
        'Do it in two parts: first walk along until Tock is underneath the gem, then turn and walk up.',
        'Go forward about 300, turn left 90°, then add one more “go forward” block. The gem is 180 higher than Tock.'
      ],
      allowed: ['ev_go', 'mo_forward', 'mo_back', 'mo_left', 'mo_right', 'mo_set_heading', 'ct_wait', 'lo_say', 'lo_say_for'],
      starter: B.project({
        title: 'Fetch the gem', backdrop: 'meadow',
        sprites: [
          B.sprite({ name: 'Gem', asset: 'gem', x: 100, y: 90, size: 70 }),
          B.sprite({ name: 'Tock', asset: 'tock', x: -200, y: -90,
            scripts: [[B.b('ev_go'), B.b('mo_forward', { DISTANCE: 50 })]] })
        ]
      }),
      runs: [{ seconds: 30, checks: [
        { type: 'sprite', sprite: 'Tock', prop: 'x', op: '=', value: 100, tol: 35,
          pass: 'Tock is the right distance along.',
          fail: 'Tock is not lined up with the gem from side to side yet. Tock finished at x {got}; the gem is at x 100.' },
        { type: 'sprite', sprite: 'Tock', prop: 'y', op: '=', value: 90, tol: 35,
          pass: 'Tock is at the right height.',
          fail: 'Tock is not at the gem’s height yet. Tock finished at y {got}; the gem is at y 90.' }
      ] }],
      checks: [],
      success: 'Tock has the gem! The computer followed your blocks one at a time, from top to bottom. That is called a sequence.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
