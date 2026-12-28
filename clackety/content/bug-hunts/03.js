/* Bug Hunt 3: an "if" outside the loop, so the question is asked only once. */
(function (C) {
  'use strict';
  C.Content.add('bughunt', () => {
    const B = C.Build;
    const creep = (at, hold) => [{ at, key: 'right', hold }];
    const near = 'When Fennel creeps up close, Murk should shout “Hands off my gem!”. ';
    return {
      format: 'clackety-challenge', version: 1, id: 'the-sleepy-guard', kind: 'bughunt',
      title: 'The sleepy guard', level: 3, concepts: ['selection', 'iteration'],
      goal: 'Murk is guarding a gem. You are Fennel: press Go, then hold the right arrow key to creep closer.\n' +
        'Murk should stay quiet while you are far away, and shout “Hands off my gem!” when you get close, ' +
        'however long you wait before you move.',
      symptom: 'You can walk right up to the gem, and past Murk, and Murk never says a word.',
      hints: [
        'Press Step a few times and watch Murk’s blocks. When is the “if” question asked? How far away is Fennel then?',
        'Press Go, wait, then move. By the time Fennel is close, is any of Murk’s script still running?',
        'Asking once, at the very start, is not enough. Murk has to keep asking, or wait until the answer is yes.'
      ],
      allowed: ['ev_go', 'ct_forever', 'ct_until', 'ct_wait_until', 'ct_repeat', 'ct_if', 'ct_if_else', 'ct_wait',
        'se_distance', 'se_touch_sprite', 'se_key', 'op_less', 'op_greater', 'op_not', 'lo_say', 'lo_say_for',
        'lo_next_costume', 'mo_add_x', 'sn_play'],
      starter: B.project({
        title: 'The sleepy guard', backdrop: 'city',
        sprites: [
          B.sprite({ name: 'Gem', asset: 'gem', x: 250, y: -120, size: 55 }),
          B.sprite({ name: 'Fennel', asset: 'fennel', x: -230, y: -115, size: 80, scripts: [[
            B.b('ev_go'),
            B.b('ct_forever', { DO: [
              B.b('ct_if', { COND: B.b('se_key', { KEY: 'right' }), DO: [
                B.b('mo_add_x', { DX: 4 }),
                B.b('lo_next_costume')
              ] })
            ] })
          ]] }),
          B.sprite({ name: 'Murk', asset: 'murk', x: 140, y: -95, size: 110, scripts: [[
            B.b('ev_go'),
            B.b('ct_if', { COND: B.b('op_less', { A: B.b('se_distance', { TARGET: 'Fennel' }), B: 160 }), DO: [
              B.b('sn_play', { SOUND: 'buzz' }),
              B.b('lo_say_for', { TEXT: 'Hands off my gem!', SECS: 2 })
            ] })
          ]] })
        ]
      }),
      runs: [
        { seconds: 4, inputs: creep(0.3, 0.7), checks: [
          { type: 'never-says', text: 'gem', match: 'contains', pass: 'Murk stays quiet while Fennel is far away.',
            fail: 'Murk shouted while Fennel was still a long way off. Murk should only shout when Fennel is close.' }] },
        { seconds: 7, inputs: creep(0.3, 2.6), checks: [
          { type: 'says', sprite: 'Murk', text: 'gem', match: 'contains', pass: 'Murk spots Fennel coming.',
            fail: near + 'Fennel got close and Murk said: {got}.' }] },
        { seconds: 12, inputs: creep(6, 2.6), checks: [
          { type: 'says', sprite: 'Murk', text: 'gem', match: 'contains', pass: 'Murk is still watching later on.',
            fail: near + 'This time Fennel waited a while before moving, and Murk said: {got}.' }] }
      ],
      checks: [
        { type: 'uses', sprite: 'Murk', blocks: ['ct_forever', 'ct_until', 'ct_wait_until', 'ct_repeat'], min: 1,
          pass: 'Murk keeps watch.',
          fail: 'Murk only looks once. Use a block that keeps checking, or one that waits for something to happen.' }
      ],
      success: 'Got it! An “if” asks its question once, at the moment the program reaches it. To keep watch, it has ' +
        'to go inside a loop.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
