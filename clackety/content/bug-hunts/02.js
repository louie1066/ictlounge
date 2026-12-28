/* Bug Hunt 2: wrong number of goes (the fence post problem). */
(function (C) {
  'use strict';
  C.Content.add('bughunt', () => {
    const B = C.Build;
    const gems = [0, 1, 2, 3, 4, 5].map(i => B.sprite({
      name: 'Gem ' + (i + 1), asset: 'gem', x: -250 + 100 * i, y: -5, size: 45
    }));
    const outline = [];
    for (let i = 0; i < 6; i++) {
      const x = -250 + 100 * i;
      outline.push([x, -120], [x, -50], [x, -120]);
    }
    return {
      format: 'clackety-challenge', version: 1, id: 'the-missing-post', kind: 'bughunt',
      title: 'The missing post', level: 2, concepts: ['iteration', 'sequence'],
      goal: 'Tock is building a fence by night, with one post under each of the six gems. A rail along the ' +
        'bottom joins the first post to the last one, and stops there.',
      symptom: 'The last gem never gets its post. The rail runs to the right place, then Tock just stops.',
      hints: [
        'Count before you change anything. How many gems are there, and how many posts get built?',
        'Use Run slowly in the Debugger. Each go of the loop builds one post and then walks on. What is missing after the last walk?',
        'Six posts have only five gaps between them. One post needs building outside the loop, before it or after it.'
      ],
      allowed: ['ev_go', 'mo_forward', 'mo_back', 'mo_left', 'mo_right', 'mo_jump_xy', 'mo_set_heading', 'ct_repeat',
        'ct_wait', 'pe_down', 'pe_up', 'pe_clear', 'pe_colour', 'pe_width'],
      starter: B.project({
        title: 'The missing post', backdrop: 'night',
        sprites: gems.concat(B.sprite({ name: 'Tock', asset: 'tock', x: -250, y: -120, size: 45, scripts: [[
          B.b('ev_go'),
          B.b('pe_colour', { COLOUR: '#f0b429' }),
          B.b('pe_width', { WIDTH: 7 }),
          B.b('pe_down'),
          B.b('ct_repeat', { TIMES: 5, DO: [
            B.b('mo_left', { ANGLE: 90 }),
            B.b('mo_forward', { DISTANCE: 70 }),
            B.b('mo_back', { DISTANCE: 70 }),
            B.b('mo_right', { ANGLE: 90 }),
            B.b('mo_forward', { DISTANCE: 100 }),
            B.b('ct_wait', { SECS: 0.3 })
          ] })
        ]] }))
      }),
      runs: [{ seconds: 10, checks: [
        { type: 'stays-inside', sprite: 'Tock', x: [-262, 262], y: [-132, -38],
          pass: 'The rail stops at the last gem.',
          fail: 'Tock went past the end of the fence. The rail should stop under the last gem, and each post ' +
            'should reach only as high as the others.' },
        { type: 'draws', points: outline, tol: 6, anywhere: false,
          pass: 'Every gem has a post.',
          fail: 'There should be a post under each of the six gems, joined by one rail along the bottom. Count ' +
            'the posts from left to right.' }
      ] }],
      checks: [],
      success: 'Fixed! Six posts, but only five gaps. Being one out like this is such a common bug that ' +
        'programmers have a name for it: an “off by one” error.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
