/* Snakes and Ladders, the sounds. Everything is made with Web Audio by the shared parts in js/quiz-fx.js, so there are no sound files.
   1. The tune: 32 bars that repeat, written for this game   2. The effects: walking, ladder, snake and reaching square 100 */
(function () {
  "use strict";
  const S = window.SnakesSound = { level: 1 };   // level: how loud the music is. The game turns it down while a question is open.
  const note = window.BQ.sound.note, noise = window.BQ.sound.noise;
  // iPad and iPhone: play even in Silent Mode, as video and music do. The speaker button in the game still mutes it.
  if (navigator.audioSession) navigator.audioSession.type = "playback";

  /* ---------- 1. The tune ---------- */
  // One line is one bar: the chord, then the melody with one number for each half beat (0 is silence).
  const MAIN = [
    ["C", 76, 0, 79, 0, 76, 74, 72, 0], ["Am", 69, 0, 72, 0, 76, 0, 0, 0], ["F", 77, 0, 81, 0, 77, 76, 74, 0], ["G", 71, 0, 74, 0, 79, 0, 0, 0],
    ["C", 76, 79, 0, 76, 0, 79, 84, 0], ["Am", 84, 0, 83, 0, 81, 0, 76, 0], ["G", 77, 0, 74, 0, 71, 0, 74, 0], ["C", 72, 0, 76, 0, 72, 0, 0, 0]];
  const MIDDLE = [
    ["F", 81, 0, 81, 79, 0, 77, 0, 81], ["G", 79, 0, 0, 74, 0, 0, 79, 0], ["Em", 79, 0, 79, 76, 0, 74, 0, 71], ["Am", 72, 0, 0, 76, 0, 0, 81, 0],
    ["F", 77, 79, 81, 0, 84, 0, 81, 0], ["G", 83, 0, 81, 0, 79, 0, 74, 0], ["C", 76, 0, 79, 0, 84, 0, 79, 0], ["G", 79, 0, 77, 0, 74, 0, 71, 0]];
  const BARS = [].concat(MAIN, MAIN, MIDDLE, MAIN);
  // For each chord: two bass notes, then the three notes of the chord.
  const CHORDS = { C: [48, 43, 60, 64, 67], Am: [45, 40, 60, 64, 69], F: [41, 48, 60, 65, 69], G: [43, 50, 59, 62, 67], Em: [40, 47, 59, 64, 67] };
  const STEP = 0.165;
  const tune = {
    step: STEP, length: BARS.length * 8,
    play(k, at) {   // k: which half beat of the tune, at: seconds from now
      const bar = BARS[Math.floor(k / 8)], beat = k % 8, c = CHORDS[bar[0]], n = bar[beat + 1], v = S.level * 0.65;   // quieter than the effects
      if (beat % 2) at += 0.03;   // every second note is a little late, which makes the tune skip along
      if (n) { note(n, at, 0.32, "triangle", 0.15 * v); note(n + 12, at, 0.1, "sine", 0.05 * v); }
      if (beat === 0 || beat === 4) note(c[beat ? 1 : 0], at, 0.26, "triangle", 0.2 * v);
      if (beat === 2 || beat === 6) c.slice(2).forEach((x) => note(x, at, 0.11, "square", 0.018 * v));
      if (beat % 2) noise(at, 0.035, 0.05 * v, 6000, 8000);
    }
  };

  /* ---------- 2. The effects ---------- */
  const tap = (at, n, vol) => { note(n, at, 0.07, "sine", vol, n - 9); noise(at, 0.03, vol * 0.5, 1800, 700); };
  const effects = {
    // Two footsteps for each square. The second is a little higher, and the walk rises a little with every square.
    step: (i) => { const n = 72 + (i || 0); tap(0, n, 0.42); tap(0.13, n + 4, 0.32); },
    // A foot on each rung, going up the scale, then a sparkle at the top.
    ladder: () => {
      [60, 62, 64, 67, 69, 72, 74, 76].forEach((n, i) => { const at = 0.06 + i * 0.13; note(n, at, 0.2, "triangle", 0.26); tap(at, n - 12, 0.18); });
      [84, 88, 91, 96].forEach((n, i) => note(n, 1.12 + i * 0.06, 0.35, "sine", 0.13));
    },
    // A hiss, a whistle that wobbles all the way down, then a bump at the bottom.
    snake: () => {
      noise(0, 0.5, 0.3, 7000, 4500);
      for (let i = 0; i < 9; i++) { const n = 86 - i * 4; note(n, 0.1 + i * 0.13, 0.17, "triangle", 0.24, n - 6); }
      note(45, 1.3, 0.3, "sine", 0.5, 31); noise(1.3, 0.12, 0.3, 400, 120);
    },
    // Square 100: a rising run, a big chord, and clapping.
    finish: () => {
      [[67, 0], [72, 0.13], [76, 0.26], [79, 0.39], [76, 0.6], [79, 0.73]].forEach((x) => { note(x[0], x[1], 0.22, "square", 0.09); note(x[0] - 12, x[1], 0.22, "triangle", 0.16); });
      [60, 64, 67, 72, 76, 84].forEach((n) => note(n, 0.95, 1.7, n > 70 ? "square" : "triangle", n > 70 ? 0.05 : 0.13));
      [84, 88, 91, 96, 100].forEach((n, i) => note(n, 1.05 + i * 0.09, 0.4, "sine", 0.1));
      for (let i = 0; i < 70; i++) { const at = 0.95 + Math.random() * 2.3; noise(at, 0.04, 0.16 * (1 - (at - 0.95) / 2.6), 900 + Math.random() * 900, 1400); }
    }
  };
  window.BQ.sound.add(effects, { snakes: tune });
})();
