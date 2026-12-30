/* Penalty Shootout, the sounds: whistle, kick, ball into the net, ball stopped, cheer and groan. Everything is made with Web Audio by the
   shared parts in js/quiz-fx.js, so there are no sound files. The speaker button in the game mutes them all. */
(function () {
  "use strict";
  const note = window.BQ.sound.note, noise = window.BQ.sound.noise;
  if (navigator.audioSession) navigator.audioSession.type = "playback";   // iPad and iPhone: play even in Silent Mode, as in Snakes and Ladders
  // A crowd is many short, soft bursts of noise on top of each other. loud(t) gives the loudness from 0 to 1 as time goes by.
  const crowd = (at, len, low, high, vol, loud) => { for (let t = 0; t < len; t += 0.07) { const f = low + Math.random() * (high - low); noise(at + t, 0.35, vol * loud(t / len), f, f * (0.85 + Math.random() * 0.3)); } };
  window.BQ.sound.add({
    // Two high notes very close together, which makes the rattle of a referee's whistle.
    whistle: () => { [[0, 0.16], [0.2, 0.5]].forEach((x) => { note(101, x[0], x[1], "square", 0.13); note(101.35, x[0], x[1], "square", 0.13); note(102.6, x[0], x[1], "sine", 0.12); noise(x[0], x[1], 0.12, 3200, 3000); }); },
    kick: () => { note(50, 0, 0.14, "sine", 0.8, 31); noise(0, 0.07, 0.6, 1400, 300); },
    net: () => { noise(0, 0.28, 0.4, 5200, 1800); },
    stop: () => { note(45, 0, 0.12, "sine", 0.6, 33); noise(0, 0.08, 0.5, 900, 250); },
    cheer: () => { crowd(0, 2.4, 700, 2400, 0.3, (t) => Math.min(1, t * 8) * (1 - t * 0.75)); [[72, 0.1], [76, 0.22], [79, 0.34], [84, 0.5]].forEach((x) => note(x[0], x[1], 0.3, "square", 0.05)); },
    // Many low voices sliding down: "ohhh".
    groan: () => { crowd(0, 1.4, 250, 700, 0.24, (t) => Math.min(1, t * 6) * (1 - t)); for (let i = 0; i < 9; i++) { const n = 50 + Math.random() * 12; note(n, Math.random() * 0.12, 1 + Math.random() * 0.4, "sawtooth", 0.035, n - 6); } }
  }, {});
})();
