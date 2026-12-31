/* Penalty Shootout, the sounds: whistle, crowd murmur, kick, ball into the net, gloves, roar and groan. Everything is made with Web Audio,
   so there are no sound files. It plays through js/quiz-fx.js, so the speaker button in the game mutes it all. */
(function () {
  "use strict";
  if (navigator.audioSession) navigator.audioSession.type = "playback";   // iPad and iPhone: play even in Silent Mode, as in Snakes and Ladders
  let a = null, hiss = null, murmur = null;   // a: { ctx, out }, hiss: two seconds of random noise, used again and again
  const make = (fn) => (x) => {
    a = window.BQ.sound.live(); if (!a) return;
    if (!hiss || hiss.sampleRate !== a.ctx.sampleRate) { hiss = a.ctx.createBuffer(1, a.ctx.sampleRate * 2, a.ctx.sampleRate); const d = hiss.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }
    fn(a.ctx.currentTime + 0.01, x);
  };
  const rand = (lo, hi) => lo + Math.random() * (hi - lo);
  // A loudness that follows points of [seconds after t, loudness].
  const shape = (t, points) => { const g = a.ctx.createGain(); g.gain.setValueAtTime(0.0001, t); points.forEach((p) => g.gain.linearRampToValueAtTime(Math.max(0.0001, p[1]), t + p[0])); g.connect(a.out); return g; };
  const filter = (type, hz, q, to) => { const f = a.ctx.createBiquadFilter(); f.type = type; f.frequency.value = hz; f.Q.value = q || 0.7; f.connect(to); return f; };
  // Noise through a filter.
  const wind = (t, len, type, hz, q, to) => { const s = a.ctx.createBufferSource(); s.buffer = hiss; s.loop = true; s.connect(filter(type, hz, q, to)); s.start(t, Math.random() * 1.5); s.stop(t + len); return s; };
  const tone = (t, len, type, from, to, out) => { const o = a.ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(from, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + len); o.connect(out); o.start(t); o.stop(t + len); return o; };
  // A short hit: full at once, then dies away.
  const hit = (t, len, loud) => { const g = a.ctx.createGain(); g.gain.setValueAtTime(loud, t); g.gain.exponentialRampToValueAtTime(0.001, t + len); g.connect(a.out); return g; };
  // Many people shouting: each voice has its own pitch and start, and is shaped by the sound of an open mouth (two filters).
  function voices(t, count, len, from, to, mouth, loud) {
    const bus = shape(t, [[0.12, loud], [len * 0.45, loud * 0.8], [len, 0]]), ins = mouth.map((hz) => filter("bandpass", hz, 4, bus));
    for (let i = 0; i < count; i++) { const f = rand(from[0], from[1]), at = t + rand(0, 0.18), o = a.ctx.createOscillator(); o.type = "sawtooth"; o.frequency.setValueAtTime(f, at); o.frequency.linearRampToValueAtTime(f * to * rand(0.95, 1.05), t + len); ins.forEach((n) => o.connect(n)); o.start(at); o.stop(t + len); }
  }
  // The noise of a big crowd: three bands of noise, each swelling at its own speed.
  function crowd(t, len, loud, points) {
    [[450, 1.1, 1], [1100, 0.9, 0.7], [2600, 1.2, 0.3]].forEach((b) => {
      const wave = a.ctx.createGain(); wave.connect(shape(t, points.map((p) => [p[0], p[1] * loud * b[2]])));
      const lfo = a.ctx.createOscillator(), depth = a.ctx.createGain(); lfo.frequency.value = rand(2.5, 6); depth.gain.value = 0.25; lfo.connect(depth); depth.connect(wave.gain); lfo.start(t); lfo.stop(t + len);
      wind(t, len, "bandpass", b[0], b[1], wave);
    });
  }
  // A referee's whistle: two close high notes, and a fast flutter from the pea inside it.
  function blast(t, len) {
    const g = shape(t, [[0.015, 0.2], [len - 0.05, 0.2], [len, 0]]), pea = a.ctx.createGain(); pea.gain.value = 0.65; pea.connect(g);
    const lfo = a.ctx.createOscillator(), depth = a.ctx.createGain(); lfo.frequency.value = 38; depth.gain.value = 0.35; lfo.connect(depth); depth.connect(pea.gain); lfo.start(t); lfo.stop(t + len);
    [2850, 3040].forEach((hz) => tone(t, len, "sine", hz, 0, pea)); tone(t, len, "triangle", 5890, 0, shape(t, [[0.015, 0.03], [len, 0]]));
    wind(t, len, "bandpass", 2950, 9, pea);
  }
  window.BQ.sound.add({
    whistle: make((t) => { blast(t, 0.16); blast(t + 0.22, 0.55); }),
    // Quiet, excited crowd while the shot is aimed. len: how many seconds at most.
    murmur: make((t, len) => {
      const g = a.ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.09, t + 1); g.gain.linearRampToValueAtTime(0.18, t + len); g.connect(a.out);
      murmur = { gain: g.gain, list: [wind(t, len, "bandpass", 420, 0.9, g), wind(t, len, "bandpass", 950, 1.2, g)] };
    }),
    kick: make((t) => {
      if (murmur) { (murmur.gain.cancelAndHoldAtTime || murmur.gain.cancelScheduledValues).call(murmur.gain, t); murmur.gain.setTargetAtTime(0.0001, t, 0.12); murmur.list.forEach((s) => s.stop(t + 0.6)); murmur = null; }
      tone(t, 0.18, "sine", 170, 48, hit(t, 0.18, 1)); wind(t, 0.05, "lowpass", 2500, 0.7, hit(t, 0.05, 0.9)); wind(t, 0.12, "lowpass", 400, 0.7, hit(t, 0.12, 0.8));
    }),
    // A fluffed shot. n: 0 a slip, 1 a miss, 2 a kick at the ground. Then a bump, and some of the crowd laugh.
    fluff: make((t, n) => {
      if (n === 0) tone(t, 0.42, "sine", 1300, 260, shape(t, [[0.03, 0.12], [0.36, 0.1], [0.42, 0]]));
      if (n === 1) wind(t - 0.01, 0.3, "bandpass", 900, 1.2, shape(t, [[0.12, 0.5], [0.3, 0]]));
      const land = t + [0.42, 0.5, 0][n]; tone(land, 0.2, "sine", 120, 42, hit(land, 0.2, 0.9)); wind(land, 0.14, "lowpass", 500, 0.7, hit(land, 0.14, 0.7));
      for (let i = 0; i < 6; i++) voices(t + 0.75 + i * 0.17, 6, 0.24, [230, 460], 0.85, [750, 1250], 0.05 * (1 - i * 0.12));
      crowd(t + 0.55, 1.6, 0.12, [[0.2, 1], [1, 0.7], [1.6, 0]]);
    }),
    net: make((t) => {
      wind(t, 0.5, "highpass", 2600, 0.7, shape(t, [[0.03, 0.45], [0.12, 0.2], [0.5, 0]]));
      for (let i = 0; i < 9; i++) { const at = t + rand(0.02, 0.3); wind(at, 0.04, "bandpass", rand(1500, 4500), 2, hit(at, 0.04, rand(0.1, 0.35))); }
    }),
    post: make((t) => { wind(t, 0.04, "bandpass", 2400, 1, hit(t, 0.04, 0.8)); tone(t, 0.6, "sine", 640, 625, hit(t, 0.6, 0.55)); tone(t, 0.35, "sine", 1730, 1700, hit(t, 0.35, 0.25)); }),   // the ring of the post or the bar
    stop: make((t) => { wind(t, 0.07, "bandpass", 1500, 0.8, hit(t, 0.07, 1.2)); tone(t, 0.14, "sine", 130, 55, hit(t, 0.14, 0.7)); }),
    cheer: make((t) => {
      crowd(t, 3.4, 0.55, [[0.18, 1], [1.2, 0.85], [2.2, 0.55], [3.4, 0]]); voices(t, 14, 2.6, [260, 520], 1.12, [800, 1250], 0.05);
      for (let i = 0; i < 70; i++) { const at = t + rand(0.35, 2.8); wind(at, 0.03, "bandpass", rand(1200, 3000), 1.5, hit(at, 0.03, rand(0.05, 0.2) * (1 - (at - t) / 3.4))); }
    }),
    groan: make((t) => { crowd(t, 1.8, 0.28, [[0.1, 1], [0.6, 0.6], [1.8, 0]]); voices(t, 14, 1.7, [150, 300], 0.68, [430, 850], 0.09); })
  }, {});
})();
