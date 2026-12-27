/* Challenge 3: iteration (a square). */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    return {
      format: 'clackety-challenge', version: 1, id: 'brambles-fence', kind: 'challenge',
      title: 'Bramble’s square fence', level: 2, concepts: ['iteration', 'sequence'],
      goal: 'Bramble wants a square fence. Make Bramble walk round a square with sides 150 long, drawing it ' +
        'on the way.\nUse a loop, so you do not have to say the same thing four times. You may use 8 blocks at ' +
        'most (not counting the starting block).',
      hints: [
        'A square is the same two moves again and again. Which two?',
        'Put “go forward” and a turn inside a “repeat” block. How many sides does a square have?',
        'Repeat 4 times: go forward 150, then turn 90°. Put the loop after “put the pen down”.'
      ],
      allowed: ['ev_go', 'mo_forward', 'mo_back', 'mo_left', 'mo_right', 'ct_repeat', 'ct_forever', 'ct_wait',
        'pe_down', 'pe_up', 'pe_clear', 'pe_colour', 'pe_width'],
      starter: B.project({
        title: 'Bramble’s square fence', backdrop: 'meadow',
        sprites: [
          B.sprite({ name: 'Bramble', asset: 'bramble', x: -75, y: -80, size: 60, scripts: [[
            B.b('ev_go'), B.b('pe_colour', { COLOUR: '#7a4a21' }), B.b('pe_width', { WIDTH: 6 }),
            B.b('pe_down'), B.b('mo_forward', { DISTANCE: 150 })
          ]] })
        ]
      }),
      runs: [{ seconds: 20, checks: [
        { type: 'draws', points: [[0, 0], [150, 0], [150, 150], [0, 150], [0, 0]], tol: 8, anywhere: true,
          pass: 'The fence is a square with sides of 150.',
          fail: 'The drawing is not a square with sides of 150 yet. Check the pen is down, all four sides are there, ' +
            'each is 150 long and each corner turns the same way.' }
      ] }],
      checks: [
        { type: 'uses', blocks: ['ct_repeat', 'ct_forever', 'ct_until', 'ct_count'], min: 1,
          pass: 'You used a loop.',
          fail: 'Use a loop block to do the repeating for you.' },
        { type: 'size', max: 8,
          pass: 'Your program is nice and short.',
          fail: 'That is {got} blocks, and 8 is the most. Put the blocks that happen again inside a loop, once.' }
      ],
      success: 'What a fine fence! A loop did the repeating, so a few blocks made four sides.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
