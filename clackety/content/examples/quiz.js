// content/examples/quiz.js
// Owner: task 19. Example: a five-question computing quiz.
(function (C) {
  'use strict';

  // Each question: what to ask, two answers that count, and the fact to tell afterwards.
  const QUESTIONS = [
    ['How many bits make one byte?', '8', 'eight', 'A byte is 8 bits.'],
    ['Which number system uses only 0 and 1?', 'binary', 'base 2', 'It is called binary.'],
    ['Is a keyboard an input or an output device?', 'input', 'input device', 'A keyboard is an input device.'],
    ['What do the letters CPU stand for?', 'central processing unit', 'central processor unit',
      'CPU means Central Processing Unit.'],
    ['What is a mistake in a program called?', 'bug', 'a bug', 'A mistake in a program is a bug.']
  ];

  C.Content.add('example', function () {
    const B = C.Build;
    const b = B.b;
    const note = text => ({ comment: text });
    const say = (text, secs) => b('lo_say_for', { TEXT: text, SECS: secs });
    const costume = name => b('lo_costume', { COSTUME: name });
    const join = (first, second) => b('op_join', { A: first, B: second });
    const score = () => b('va_get', { VAR: 'score' });
    const answerIs = text => b('op_equals', { A: b('se_answer'), B: text });

    const check = B.define('check answer', [['right', 'text'], ['also right', 'text'], ['fact', 'text']], [
      b('ct_if_else', {
        COND: b('op_or', { A: answerIs(B.arg('right')), B: answerIs(B.arg('also right')) }),
        DO: [
          b('va_add', { AMOUNT: 1, VAR: 'score' }),
          b('ct_clone', { TARGET: 'Gem' }, note('One more gem for the collection.')),
          b('sn_play', { SOUND: 'ding' }),
          costume('wave'),
          say(join('Correct! ', B.arg('fact')), 3)
        ],
        ELSE: [
          b('sn_play', { SOUND: 'buzz' }),
          costume('stand'),
          say(join('Not quite. ', B.arg('fact')), 3)
        ]
      }, note('Capital letters and spaces at either end do not matter.')),
      costume('stand')
    ]);

    const questions = [];
    QUESTIONS.forEach(([question, right, also, fact], i) => {
      questions.push(
        b('se_ask', { QUESTION: (i + 1) + '. ' + question }, i ? undefined : note('Waits until an answer is typed.')),
        B.call('check answer', { right, 'also right': also, fact }));
    });

    const juno = B.sprite({ name: 'Juno', asset: 'juno', x: -190, y: -28, size: 170, scripts: [
      check,
      [b('ev_go', {}, note('Juno runs the quiz from top to bottom.')),
        b('va_set', { VAR: 'score', VALUE: 0 }),
        costume('wave'),
        say('Hi, I am Juno. It is quiz time!', 2.5),
        costume('stand'),
        say('Type each answer, then press Enter.', 2.5),
        ...questions,
        costume('wave'),
        b('ct_if_else', {
          COND: b('op_equals', { A: score(), B: '5' }),
          DO: [b('sn_play', { SOUND: 'coin' }), b('lo_say', { TEXT: '5 out of 5! You are a computing star!' })],
          ELSE: [
            b('ct_if_else', {
              COND: b('op_greater', { A: score(), B: '2' }),
              DO: [b('lo_say', { TEXT: join('Well done! You scored ', join(score(), ' out of 5.')) })],
              ELSE: [b('lo_say', { TEXT: join('You scored ', join(score(), ' out of 5. Have another go!')) })]
            })
          ]
        }, note('The last message depends on the score.'))]
    ] });

    const gem = B.sprite({ name: 'Gem', asset: 'gem', x: 0, y: 140, size: 55, visible: false, scripts: [
      [b('ct_clone_start', {}, note('Each new gem takes its own place, so you can count them.')),
        b('mo_jump_xy', { X: b('op_add', { A: -40, B: b('op_multiply', { A: score(), B: 52 }) }), Y: -30 }),
        b('lo_show')]
    ] });

    return {
      id: 'example-quiz',
      title: 'Computer quiz (quiz)',
      how: 'Press Go, then type your answers in the box on the stage.',
      project: B.project({
        title: 'Computer quiz',
        backdrop: 'desk',
        stage: { backdrops: ['desk'] },
        sprites: [juno, gem],
        names: [{ name: 'score' }]
      })
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
