// content/examples/animation.js
// Owner: task 19. Example: a short animated story, "The rocket trip".
(function (C) {
  'use strict';

  C.Content.add('example', function () {
    const B = C.Build;
    const b = B.b;
    const note = text => ({ comment: text });
    const say = (text, secs) => b('lo_say_for', { TEXT: text, SECS: secs });
    const wait = secs => b('ct_wait', { SECS: secs });
    const costume = name => b('lo_costume', { COSTUME: name });
    const slide = (x, y, secs) => b('mo_slide_xy', { X: x, Y: y, SECS: secs });
    const hear = (message, comment) => b('ev_message', { MESSAGE: message }, note(comment));
    const tell = message => b('ev_send_wait', { MESSAGE: message });

    const tock = B.sprite({ name: 'Tock', asset: 'tock', x: -250, y: -115, size: 120, turnStyle: 'flip', scripts: [
      [b('ev_go', {}, note('Tock tells the story. Start reading here.')),
        b('lo_backdrop', { BACKDROP: 'Meadow' }),
        costume('idle'),
        b('ct_repeat', { TIMES: 6, DO: [
          costume('step'), b('mo_forward', { DISTANCE: 10 }), wait(0.1),
          costume('idle'), b('mo_forward', { DISTANCE: 10 }), wait(0.1)
        ] }, note('Changing costume while moving looks like walking.')),
        say('Look! A rocket!', 2),
        b('ev_send_wait', { MESSAGE: 'come and see' }, note('Sends a message to Fennel, then waits for Fennel to finish.')),
        costume('cheer'),
        say('Yes! Hop in!', 1.5),
        tell('blast off'),
        b('lo_backdrop', { BACKDROP: 'Night sky' }, note('A new backdrop starts the next scene.')),
        tell('night time'),
        b('mo_jump_xy', { X: -130, Y: -115 }),
        costume('cheer'),
        b('lo_show'),
        tell('look around'),
        say('What a trip!', 2),
        b('sn_play', { SOUND: 'ding' }),
        b('lo_say', { TEXT: 'The End' })],
      [hear('blast off', 'Jump into the rocket.'),
        costume('step'),
        slide(-30, -100, 0.8),
        b('lo_hide')]
    ] });

    const fennel = B.sprite({ name: 'Fennel', asset: 'fennel', x: 250, y: -120, size: 130, heading: 180, turnStyle: 'flip', scripts: [
      [hear('come and see', 'Fennel walks over to Tock.'),
        b('ct_repeat', { TIMES: 5, DO: [
          b('lo_next_costume'), b('mo_forward', { DISTANCE: 11 }), wait(0.1),
          b('lo_next_costume'), b('mo_forward', { DISTANCE: 11 }), wait(0.1)
        ] }),
        say('Wow! Can we fly it?', 2)],
      [hear('blast off', 'Jump into the rocket.'),
        slide(30, -100, 0.8),
        b('lo_hide')],
      [hear('look around', 'Back again, under the stars.'),
        b('mo_jump_xy', { X: 130, Y: -120 }),
        b('lo_show'),
        wait(0.5),
        say('Look at all the stars!', 2.5)]
    ] });

    const comet = B.sprite({ name: 'Comet', asset: 'comet', x: 0, y: -100, size: 150, heading: 90, scripts: [
      [hear('blast off', 'Wait for the friends to climb in, then fly up.'),
        wait(1),
        costume('thrust'),
        b('sn_play', { SOUND: 'whoosh' }),
        slide(0, 260, 1.5),
        b('lo_hide')],
      [hear('night time', 'Fly across the night sky.'),
        b('mo_jump_xy', { X: -370, Y: -20 }),
        b('mo_set_heading', { ANGLE: 12 }),
        b('lo_set_size', { SIZE: 110 }),
        b('lo_show'),
        slide(370, 140, 4),
        b('lo_hide')]
    ] });

    const moth = B.sprite({ name: 'Moth', asset: 'moth', x: 200, y: 60, visible: false, scripts: [
      [hear('night time', 'A moth flaps past. Two costumes make its wings move.'),
        b('lo_show'),
        b('ct_repeat', { TIMES: 20, DO: [
          b('lo_next_costume'),
          b('mo_add_x', { DX: -8 }),
          b('mo_add_y', { DY: b('op_random', { A: -6, B: 6 }) }),
          wait(0.2)
        ] })]
    ] });

    return {
      id: 'example-animation',
      title: 'The rocket trip (animation)',
      how: 'Press Go to watch the story.',
      project: B.project({
        title: 'The rocket trip',
        backdrop: 'meadow',
        stage: { backdrops: ['meadow', 'night'] },
        sprites: [tock, fennel, comet, moth]
      })
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
