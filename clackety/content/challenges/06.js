/* Challenge 6: selection and variables, with ask. */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    const rider = (age, allowedOn) => ({ seconds: 30, answers: [String(age)], checks: allowedOn ? [
      { type: 'says', text: 'aboard', match: 'contains', pass: 'Aged ' + age + ': welcomed aboard.',
        fail: 'A rider aged ' + age + ' is old enough, so Juno should say something with “aboard” in it. Juno said: {got}.' },
      { type: 'never-says', text: 'sorry', match: 'contains', pass: 'Aged ' + age + ': not turned away.',
        fail: 'A rider aged ' + age + ' is old enough, but Juno also said “sorry”.' }
    ] : [
      { type: 'says', text: 'sorry', match: 'contains', pass: 'Aged ' + age + ': told sorry.',
        fail: 'A rider aged ' + age + ' is too young, so Juno should say something with “sorry” in it. Juno said: {got}.' },
      { type: 'never-says', text: 'aboard', match: 'contains', pass: 'Aged ' + age + ': kept off the rocket.',
        fail: 'A rider aged ' + age + ' is too young, but Juno still said “aboard”.' }
    ] });
    const first = rider(11, true);
    first.checks.unshift({ type: 'variable', name: 'age', op: '=', value: 11, tol: 0,
      pass: 'The answer is kept in “age”.',
      fail: 'Keep the answer in the variable “age”. When the rider typed 11, age held {got}.' });
    return {
      format: 'clackety-challenge', version: 1, id: 'rocket-ride', kind: 'challenge',
      title: 'The rocket ride', level: 3, concepts: ['selection', 'variables'],
      goal: 'Juno is in charge of the rocket ride. Riders must be 8 or older.\nMake Juno ask how old the rider ' +
        'is and keep the answer in the variable “age”. If they are old enough, Juno says something with the word ' +
        '“aboard”. If not, Juno says something with the word “sorry”.',
      hints: [
        'After asking, what do you need to remember, and what do you need to decide?',
        'Make “age” equal “the answer”. Then use “if … do … otherwise” to say one thing or the other.',
        'The question for the “if” can be “age > 7”. Check what happens to someone who is exactly 8.'
      ],
      allowed: ['ev_go', 'se_ask', 'se_answer', 'va_set', 'va_get', 'va_show', 'ct_if', 'ct_if_else', 'ct_wait',
        'op_greater', 'op_less', 'op_equals', 'op_not', 'op_or', 'op_and', 'lo_say', 'lo_say_for'],
      starter: B.project({
        title: 'The rocket ride', backdrop: 'night',
        sprites: [
          B.sprite({ name: 'Comet', asset: 'comet', x: 160, y: -50, size: 140, heading: 90 }),
          B.sprite({ name: 'Juno', asset: 'juno', x: -130, y: -90, size: 120,
            scripts: [[B.b('ev_go'), B.b('se_ask', { QUESTION: 'How old are you?' })]] })
        ],
        names: [{ name: 'age', kind: 'variable' }]
      }),
      runs: [first, rider(5, false), rider(8, true), rider(7, false)],
      checks: [
        { type: 'uses', blocks: ['ct_if', 'ct_if_else', 'ct_until', 'ct_wait_until'], min: 1,
          pass: 'Juno makes a decision.',
          fail: 'Juno needs to decide. Use an “if” block that looks at the age.' }
      ],
      success: 'Ready for lift-off! You stored an answer in a variable and used it to make a decision.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
