// content/examples/game.js
// Owner: task 19. Example: "Gem dash". Catch falling gems, dodge the ink blots.
(function (C) {
  'use strict';

  C.Content.add('example', function () {
    const B = C.Build;
    const b = B.b;
    const note = text => ({ comment: text });
    const get = name => b('va_get', { VAR: name });
    const set = (name, value, extra) => b('va_set', { VAR: name, VALUE: value }, extra);
    const add = (name, amount) => b('va_add', { AMOUNT: amount, VAR: name });
    const is = (name, value) => b('op_equals', { A: get(name), B: String(value) });
    const or = (x, y) => b('op_or', { A: x, B: y });
    const and = (x, y) => b('op_and', { A: x, B: y });
    const key = name => b('se_key', { KEY: name });
    const join = (first, second) => b('op_join', { A: first, B: second });
    const costume = name => b('lo_costume', { COSTUME: name });
    const send = message => b('ev_send', { MESSAGE: message });
    const hear = (message, comment) => b('ev_message', { MESSAGE: message }, comment ? note(comment) : undefined);
    const over = () => is('playing', 0);
    const randomTop = () => b('mo_jump_xy', { X: b('op_random', { A: -190, B: 280 }), Y: 215 });
    // Is a finger or the mouse button held down to one side of Tock?
    const heldLeft = () => and(b('se_mouse_down'), b('op_less', { A: b('se_mouse_x'), B: b('op_subtract', { A: b('mo_x'), B: 15 }) }));
    const heldRight = () => and(b('se_mouse_down'), b('op_greater', { A: b('se_mouse_x'), B: b('op_add', { A: b('mo_x'), B: 15 }) }));

    // The body of a falling thing: down until it leaves the bottom, the game ends or Tock catches it.
    const fall = caught => [
      b('lo_show'),
      b('ct_until', { COND: or(b('op_less', { A: b('mo_y'), B: '-175' }), over()), DO: [
        b('mo_add_y', { DY: b('op_subtract', { A: 0, B: get('speed') }) }),
        b('ct_if', { COND: and(b('se_touch_sprite', { TARGET: 'Tock' }), is('playing', 1)), DO: caught },
          note('Has Tock caught me?'))
      ] }),
      b('ct_clone_remove')
    ];

    const tock = B.sprite({ name: 'Tock', asset: 'tock', x: 0, y: -148, size: 90, turnStyle: 'flip', scripts: [
      [b('ev_go', {}, note('Set up the game, explain it, then move Tock until the game is over.')),
        set('gems', 0),
        set('lives', 3),
        set('level', 1),
        set('speed', 5, note('How far things fall each time. It grows with the level.')),
        set('playing', 1, note('1 while the game is on, 0 when it has ended.')),
        b('lo_backdrop', { BACKDROP: 'Meadow' }),
        b('mo_jump_xy', { X: 0, Y: -148 }),
        b('mo_set_heading', { ANGLE: 0 }),
        costume('idle'),
        b('lo_say', { TEXT: 'Catch 15 gems. Dodge the ink! Use ← → or hold the stage. Move to start.' }),
        b('ct_wait_until', { COND: or(or(key('left'), key('right')), b('se_mouse_down')) }),
        b('lo_say', { TEXT: '' }),
        send('start'),
        b('ct_until', { COND: over(), DO: [
          b('ct_if_else', { COND: or(key('left'), heldLeft()),
            DO: [B.call('run', { direction: 180 })],
            ELSE: [
              b('ct_if_else', { COND: or(key('right'), heldRight()),
                DO: [B.call('run', { direction: 0 })],
                ELSE: [costume('idle')] })
            ] })
        ] })],
      B.define('run', [['direction', 'number']], [
        b('mo_set_heading', { ANGLE: B.arg('direction') }),
        b('mo_forward', { DISTANCE: 14 }),
        costume('step'),
        b('ct_if', { COND: b('op_greater', { A: b('mo_x'), B: '280' }), DO: [b('mo_set_x', { X: 280 })] },
          note('Stay on the stage.')),
        b('ct_if', { COND: b('op_less', { A: b('mo_x'), B: '-280' }), DO: [b('mo_set_x', { X: -280 })] })
      ]),
      [hear('ouch'),
        b('lo_say_for', { TEXT: 'Yuck, ink!', SECS: 0.8 })],
      [hear('level up'),
        b('sn_play', { SOUND: 'ding' }),
        b('lo_say_for', { TEXT: join('Level ', join(get('level'), '! Faster!')), SECS: 1.5 })],
      [hear('win', 'The happy ending.'),
        b('lo_backdrop', { BACKDROP: 'City roofs' }),
        costume('cheer'),
        b('sn_play', { SOUND: 'ding' }),
        b('lo_say', { TEXT: 'You win! All 15 gems! Press Go to play again.' })],
      [hear('lose', 'The other ending.'),
        b('lo_backdrop', { BACKDROP: 'Night sky' }),
        costume('idle'),
        b('lo_say', { TEXT: join('Game over! Gems caught: ', join(get('gems'), '. Press Go to try again.')) })]
    ] });

    const gem = B.sprite({ name: 'Gem', asset: 'gem', x: -140, y: 60, size: 70, scripts: [
      [b('ev_go'),
        b('lo_show')],
      [hear('start', 'Drop a new copy of me again and again.'),
        b('lo_hide'),
        b('ct_until', { COND: over(), DO: [
          randomTop(),
          b('ct_clone', { TARGET: '_me_' }),
          b('ct_wait', { SECS: b('op_subtract', { A: 1.7, B: b('op_multiply', { A: get('level'), B: 0.3 }) }) })
        ] })],
      [b('ct_clone_start', {}, note('Each copy falls on its own.')),
        ...fall([
          add('gems', 1),
          b('sn_play', { SOUND: 'coin' }),
          b('ct_if_else', { COND: is('gems', 15),
            DO: [set('playing', 0), send('win')],
            ELSE: [
              b('ct_if', { COND: b('op_equals', { A: get('gems'), B: b('op_multiply', { A: get('level'), B: 5 }) }), DO: [
                add('level', 1),
                add('speed', 2),
                send('level up')
              ] }, note('A new level every 5 gems.'))
            ] }),
          b('ct_clone_remove')
        ])]
    ] });

    const murk = B.sprite({ name: 'Murk', asset: 'murk', x: -45, y: 60, size: 70, scripts: [
      [b('ev_go'),
        b('lo_show')],
      [hear('start', 'Ink blots come more often on higher levels.'),
        b('lo_hide'),
        b('ct_until', { COND: over(), DO: [
          b('ct_wait', { SECS: b('op_subtract', { A: 3, B: b('op_multiply', { A: get('level'), B: 0.5 }) }) }),
          b('ct_if', { COND: is('playing', 1), DO: [randomTop(), b('ct_clone', { TARGET: '_me_' })] })
        ] })],
      [b('ct_clone_start'),
        ...fall([
          add('lives', -1),
          b('sn_play', { SOUND: 'boing' }),
          b('ct_if_else', { COND: b('op_less', { A: get('lives'), B: '1' }),
            DO: [set('playing', 0), send('lose')],
            ELSE: [send('ouch')] }),
          b('ct_clone_remove')
        ])]
    ] });

    return {
      id: 'example-game',
      title: 'Gem dash (game)',
      how: 'Press Go. Move with the left and right arrow keys, or hold the stage.',
      project: B.project({
        title: 'Gem dash',
        backdrop: 'meadow',
        stage: { backdrops: ['meadow', 'city', 'night'] },
        sprites: [tock, murk, gem],
        names: [
          { name: 'gems' }, { name: 'lives', value: 3 }, { name: 'level', value: 1 },
          { name: 'speed', value: 5, show: false }, { name: 'playing', show: false }
        ]
      })
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
