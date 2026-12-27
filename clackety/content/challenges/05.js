/* Challenge 5: variables (a counter). */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    const clicks = times => Array.from({ length: times }, (_, i) => ({ at: 0.5 + i, click: 'Gem' }));
    const score = (value, fail) => ({ type: 'variable', name: 'score', op: '=', value, tol: 0, fail });
    return {
      format: 'clackety-challenge', version: 1, id: 'gem-clicker', kind: 'challenge',
      title: 'The gem clicker', level: 2, concepts: ['variables', 'sequence'],
      goal: 'Build a clicking game. The score box still shows 12 from the last player!\nWhen Go is pressed, make ' +
        'the score 0. After that, add 1 to the score every time someone clicks the gem.',
      hints: [
        'There are two different moments here: when Go is pressed, and when someone clicks me. Each needs its own starting block.',
        'A variable is a box that holds a number. One script empties the box at the start. The other puts 1 more in.',
        'Under “when Go is pressed”, make score equal 0. Under “when someone clicks me” on the gem, add 1 onto score.'
      ],
      allowed: ['ev_go', 'ev_click', 'va_set', 'va_add', 'va_get', 'va_show', 'op_add', 'sn_play', 'lo_say',
        'lo_say_for', 'lo_next_costume', 'lo_add_size', 'lo_set_size', 'mo_jump_to', 'ct_wait'],
      starter: B.project({
        title: 'The gem clicker', backdrop: 'desk',
        sprites: [
          B.sprite({ name: 'Tock', asset: 'tock', x: -210, y: -90, size: 80 }),
          B.sprite({ name: 'Gem', asset: 'gem', x: 20, y: 0, size: 150,
            scripts: [[B.b('ev_click'), B.b('sn_play', { SOUND: 'coin' })]] })
        ],
        names: [{ name: 'score', kind: 'variable', value: 12 }]
      }),
      runs: [
        { seconds: 5, inputs: clicks(3), checks: [
          Object.assign(score(3, 'After Go and 3 clicks the score should be 3, but it was {got}.'), { pass: 'Three clicks score 3.' })] },
        { seconds: 8, inputs: clicks(6), checks: [
          Object.assign(score(6, 'After Go and 6 clicks the score should be 6, but it was {got}.'), { pass: 'Six clicks score 6.' })] },
        { seconds: 2, set: { score: 7 }, checks: [
          Object.assign(score(0, 'Pressing Go should wipe the old score. With 7 left in the box, Go gave {got} and not 0.'),
            { pass: 'Go starts the score at 0.' })] }
      ],
      checks: [],
      success: 'You made a scoring game! The variable “score” remembered the number between one click and the next.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
