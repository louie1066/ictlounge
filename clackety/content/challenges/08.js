/* Challenge 8: messages, a list, loops and variables together. */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    const run = (friends, set) => ({ seconds: 45, set, checks: [
      { type: 'says-order', texts: friends.concat('hooray'), match: 'contains',
        pass: 'Every name is read out, then Comet cheers (' + friends.length + ' friends).',
        fail: 'With ' + friends.join(', ') + ' on the list, Juno should say each name in turn, and only after that ' +
          'should Comet say “Hooray”. What was said: {got}.' },
      { type: 'sprite', sprite: 'Comet', prop: 'y', op: '>', value: 40,
        pass: 'Comet blasts off.',
        fail: 'Comet should blast off up the screen when the party starts. Comet finished at y {got}.' }
    ] });
    const first = run(['Fennel', 'Bramble', 'Moth']);
    first.checks.push({ type: 'message', name: 'party', pass: 'The party message was sent.',
      fail: 'Nobody sent out the message “party”.' });
    return {
      format: 'clackety-challenge', version: 1, id: 'party-roll-call', kind: 'challenge',
      title: 'Party roll call', level: 4, concepts: ['messages', 'lists', 'iteration', 'variables'],
      goal: 'Party night! Juno reads out every name on the list “friends”, one bubble each, and then sends out the ' +
        'message “party”.\nWhen Comet hears it, Comet blasts off up the screen and says “Hooray!”\nThe list may hold ' +
        'different names next time, and more of them.',
      hints: [
        'There are two jobs: Juno reads the list, and Comet waits to be told. A message joins them up.',
        'Loop once for each item: “number of items in friends” tells you how many. After the loop, send out “party”.',
        'Count with “i” from 1 to the number of items, saying item number i. Give Comet a “when I hear party” block.'
      ],
      allowed: ['ev_go', 'ev_message', 'ev_send', 'ev_send_wait', 'lo_say', 'lo_say_for', 'lo_next_costume',
        'lo_costume', 'mo_add_y', 'mo_set_y', 'mo_jump_xy', 'mo_slide_xy', 'ct_wait', 'ct_repeat', 'ct_count',
        'ct_until', 'ct_if', 'va_set', 'va_add', 'va_get', 'op_add', 'op_greater', 'li_item', 'li_length',
        'li_delete', 'li_add', 'sn_play', 'my_define', 'my_call', 'my_arg'],
      starter: B.project({
        title: 'Party roll call', backdrop: 'city',
        sprites: [
          B.sprite({ name: 'Fennel', asset: 'fennel', x: -60, y: -140, size: 65 }),
          B.sprite({ name: 'Bramble', asset: 'bramble', x: 20, y: -140, size: 65 }),
          B.sprite({ name: 'Moth', asset: 'moth', x: 100, y: -130, size: 65 }),
          B.sprite({ name: 'Comet', asset: 'comet', x: 230, y: -100, heading: 90 }),
          B.sprite({ name: 'Juno', asset: 'juno', x: -220, y: -100, size: 110,
            scripts: [[B.b('ev_go'), B.b('lo_say_for', { TEXT: 'Roll call!', SECS: 1 })]] })
        ],
        names: [{ name: 'friends', kind: 'list', value: ['Fennel', 'Bramble', 'Moth'] },
          { name: 'i', kind: 'variable', show: false }, { name: 'party', kind: 'message' }]
      }),
      runs: [first, run(['Ada', 'Sam', 'Kit', 'Noor', 'Zed'], { friends: ['Ada', 'Sam', 'Kit', 'Noor', 'Zed'] })],
      checks: [
        { type: 'uses', blocks: ['ct_repeat', 'ct_forever', 'ct_until', 'ct_count'], min: 1,
          pass: 'A loop reads the list.',
          fail: 'Use a loop to work through the list, so that it works for any number of names.' },
        { type: 'uses', blocks: ['ev_message'], min: 1,
          pass: 'Someone is listening for the message.',
          fail: 'Comet needs a “when I hear party” block to know when to blast off.' }
      ],
      success: 'What a party! You used a list, a loop and a message, and two sprites worked as a team.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
