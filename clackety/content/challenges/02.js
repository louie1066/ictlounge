/* Challenge 2: sequence with speech and costumes. */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    return {
      format: 'clackety-challenge', version: 1, id: 'junos-little-show', kind: 'challenge',
      title: 'Juno’s little show', level: 1, concepts: ['sequence'],
      goal: 'Juno is putting on a tiny show on the rooftops. Make Juno say hello, and later say goodbye. ' +
        'During the show Juno must change costume (try a wave!) and finish in the “stand” costume again.\n' +
        'Give people time to read each bubble.',
      hints: [
        'Think of the show as a list of things that happen one after another. What comes first?',
        '“Say … and hold” keeps a bubble up for a while. “Wear costume” changes how Juno looks. Remember to change back at the end.',
        'Say hello and hold, wear the wave costume, say goodbye and hold. Then one more block puts Juno back to normal.'
      ],
      allowed: ['ev_go', 'lo_say', 'lo_say_for', 'lo_think', 'lo_costume', 'lo_next_costume', 'ct_wait', 'sn_play', 'sn_play_wait'],
      starter: B.project({
        title: 'Juno’s little show', backdrop: 'city',
        sprites: [
          B.sprite({ name: 'Moth', asset: 'moth', x: 200, y: 110, size: 60 }),
          B.sprite({ name: 'Juno', asset: 'juno', x: -40, y: -60, size: 140,
            scripts: [[B.b('ev_go'), B.b('lo_think', { TEXT: 'Show time!' })]] })
        ]
      }),
      runs: [{ seconds: 40, checks: [
        { type: 'says-order', texts: ['hello', 'bye'], match: 'contains',
          pass: 'Juno said hello and then goodbye.',
          fail: 'The show needs “hello” first and “goodbye” (or “bye”) later. Juno said: {got}.' },
        { type: 'costume-changes', sprite: 'Juno', op: '>=', value: 2,
          pass: 'Juno changed costume.',
          fail: 'Juno needs to change costume during the show and change back again. Costume changes so far: {got}.' },
        { type: 'sprite', sprite: 'Juno', prop: 'costume', op: '=', value: 'stand',
          pass: 'Juno finished standing.',
          fail: 'Juno should finish in the “stand” costume, but finished in “{got}”.' }
      ] }],
      checks: [
        { type: 'uses', blocks: ['lo_say_for', 'ct_wait'], min: 1,
          pass: 'There is time to read the bubbles.',
          fail: 'The bubbles go by too fast to read. Use a block that waits while a bubble is showing.' }
      ],
      success: 'Bravo! You put the words, the wave and the waiting in just the right order.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
