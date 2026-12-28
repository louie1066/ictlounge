/* Bug Hunt 1: blocks in the wrong order (the pen goes down too soon). */
(function (C) {
  'use strict';
  C.Content.add('bughunt', () => {
    const B = C.Build;
    return {
      format: 'clackety-challenge', version: 1, id: 'the-crooked-fence', kind: 'bughunt',
      title: 'The extra line', level: 1, concepts: ['sequence'],
      goal: 'Tock is drawing a square fence round the gem, to keep it safe.\nThe picture should be the square ' +
        'and nothing else.',
      symptom: 'The square gets drawn, but there is also a long slanting line sticking out of one corner.',
      hints: [
        'Open the Debugger and press Step. Do one block at a time, and watch the stage: which block draws the slanting line?',
        'A pen draws whenever Tock moves while it is down. Where is Tock going when the unwanted line appears?',
        'Tock should travel to the corner first, and only then start drawing. Look at the order of the blocks above the loop.'
      ],
      allowed: ['ev_go', 'mo_forward', 'mo_back', 'mo_left', 'mo_right', 'mo_jump_xy', 'mo_set_heading', 'ct_repeat',
        'ct_wait', 'pe_down', 'pe_up', 'pe_colour', 'pe_width'],
      starter: B.project({
        title: 'The extra line', backdrop: 'meadow',
        sprites: [
          B.sprite({ name: 'Gem', asset: 'gem', x: 0, y: 0, size: 80 }),
          B.sprite({ name: 'Tock', asset: 'tock', x: -220, y: 100, size: 60, scripts: [[
            B.b('ev_go'),
            B.b('pe_colour', { COLOUR: '#7a3416' }),
            B.b('pe_width', { WIDTH: 7 }),
            B.b('pe_down'),
            B.b('mo_jump_xy', { X: -70, Y: -70 }),
            B.b('ct_repeat', { TIMES: 4, DO: [
              B.b('mo_forward', { DISTANCE: 140 }),
              B.b('mo_left', { ANGLE: 90 }),
              B.b('ct_wait', { SECS: 0.3 })
            ] })
          ]] })
        ]
      }),
      runs: [{ seconds: 10, checks: [
        { type: 'line-count', op: '>=', value: 4, pass: 'Tock draws with the pen.',
          fail: 'Hardly anything was drawn. The pen must be down while Tock walks round the fence.' },
        { type: 'draws', points: [[-70, -70], [70, -70], [70, 70], [-70, 70], [-70, -70]], tol: 6, anywhere: false,
          pass: 'The fence is a neat square round the gem.',
          fail: 'The drawing should be only a square with the gem in the middle. Watch where Tock is when the pen ' +
            'goes down, and keep the trip to the first corner.' }
      ] }],
      checks: [],
      success: 'Bug squashed! The blocks were all right, but in the wrong order. A computer does them one after ' +
        'another, so the order matters.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
