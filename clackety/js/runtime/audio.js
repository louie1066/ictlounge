/* Clackety: C.Audio. Makes the built-in sounds (assets/sounds.js) and notes with Web Audio; no sound files.
   Without an AudioContext everything is silent, but the durations are still right. */
(function (C) {
  'use strict';

  const ATTACK = 0.005;      // seconds a layer takes to reach its gain
  const NOTE_ATTACK = 0.01;
  const NOTE_FADE = 0.05;
  const NOTE_GAIN = 0.4;
  const PEAK = 0.5;          // the most the layers of one sound may add up to
  const MAX_VOICES = 32;     // the oldest sound is dropped beyond this
  const HEADROOM = 4;        // how many times full volume the limiter can take in
  const KNEE = 0.7;          // below this level the limiter changes nothing
  const CEILING = 0.98;      // and the output never goes above this

  function defaultContext() {
    const Make = globalThis.AudioContext || globalThis.webkitAudioContext;
    return Make ? new Make() : null;
  }

  // Lets quiet sound through unchanged and rounds off anything loud, so many sounds at once never clip.
  function limiterCurve() {
    const curve = new Float32Array(4097);
    for (let i = 0; i < curve.length; i++) {
      const x = (i / (curve.length - 1) * 2 - 1) * HEADROOM;
      const a = Math.abs(x);
      const y = a <= KNEE ? a : KNEE + (CEILING - KNEE) * Math.tanh((a - KNEE) / (CEILING - KNEE));
      curve[i] = x < 0 ? -y : y;
    }
    return curve;
  }

  // Turns a sound down if layers that overlap would add up to more than PEAK.
  // High-passed noise swings further than its gain says, so it counts for half as much again.
  function levelOf(layers) {
    const size = l => l.filter && l.filter.type === 'highpass' ? l.gain * 1.5 : l.gain;
    let most = 0;
    for (const a of layers) {
      const sum = layers.reduce((n, b) => n + (b.at <= a.at && a.at < b.at + b.dur ? size(b) : 0), 0);
      most = Math.max(most, sum);
    }
    return most > PEAK ? PEAK / most : 1;
  }

  // makeContext is only given by tests (for an OfflineAudioContext).
  function create(makeContext) {
    let context = null;
    let input = null;        // where every voice is plugged in
    let noise = null;
    let failed = false;
    let voices = [];         // sounds still going: {out, level, sources, left}

    function ready() {
      if (context || failed) return context;
      try {
        context = (makeContext || defaultContext)();
        if (!context) { failed = true; return null; }
        input = context.createGain();
        input.gain.value = 1 / HEADROOM;
        const limiter = context.createWaveShaper();
        limiter.curve = limiterCurve();
        input.connect(limiter);
        limiter.connect(context.destination);
      } catch (error) {
        console.warn('Clackety: no sound', error);
        context = null;
        failed = true;
      }
      return context;
    }

    function noiseBuffer() {
      if (noise) return noise;
      noise = context.createBuffer(1, context.sampleRate, context.sampleRate);
      const data = noise.getChannelData(0);
      let seed = 1;
      for (let i = 0; i < data.length; i++) {
        seed = (seed * 16807) % 2147483647;
        data[i] = seed / 1073741823.5 - 1;
      }
      return noise;
    }

    function hush(voice) {
      const now = context.currentTime;
      voice.out.gain.cancelScheduledValues(now);
      voice.out.gain.setValueAtTime(voice.level, now);
      voice.out.gain.linearRampToValueAtTime(0, now + 0.01);
      for (const source of voice.sources) {
        try { source.stop(now + 0.012); } catch (error) { /* already stopped */ }
      }
    }

    // A new voice: one volume control for all the parts of a sound.
    function newVoice(volume, effects) {
      while (voices.length >= MAX_VOICES) hush(voices.shift());
      const level = C.util.clamp(C.Coerce.num(volume), 0, 100) / 100;
      const out = context.createGain();
      out.gain.value = level;
      const pan = effects ? C.util.clamp(C.Coerce.num(effects.pan), -100, 100) / 100 : 0;
      let panner = null;
      if (pan && context.createStereoPanner) {
        panner = context.createStereoPanner();
        panner.pan.value = pan;
        out.connect(panner);
        panner.connect(input);
      } else {
        out.connect(input);
      }
      const voice = { out, panner, level, sources: [], left: 0 };
      voices.push(voice);
      return voice;
    }

    function start(voice, source, from, to) {
      voice.sources.push(source);
      voice.left++;
      source.onended = () => {
        if (--voice.left > 0) return;
        voice.out.disconnect();
        if (voice.panner) voice.panner.disconnect();
        const i = voices.indexOf(voice);
        if (i >= 0) voices.splice(i, 1);
      };
      source.start(from);
      source.stop(to);
    }

    function playLayer(voice, layer, level, now, ratio) {
      const from = now + layer.at, to = from + layer.dur;
      const envelope = context.createGain();
      envelope.gain.setValueAtTime(0, now);
      envelope.gain.setValueAtTime(0, from);
      envelope.gain.linearRampToValueAtTime(layer.gain * level, from + ATTACK);
      envelope.gain.exponentialRampToValueAtTime(0.001, to);
      envelope.connect(voice.out);

      let source;
      if (layer.wave === 'noise') {
        source = context.createBufferSource();
        source.buffer = noiseBuffer();
        source.loop = true;
        source.playbackRate.value = ratio;
      } else {
        source = context.createOscillator();
        source.type = layer.wave;
        source.frequency.setValueAtTime(layer.from * ratio, from);
        if (layer.to !== layer.from) source.frequency.exponentialRampToValueAtTime(layer.to * ratio, to);
      }
      if (layer.filter) {
        const filter = context.createBiquadFilter();
        filter.type = layer.filter.type;
        filter.frequency.value = layer.filter.freq;
        source.connect(filter);
        filter.connect(envelope);
      } else {
        source.connect(envelope);
      }
      start(voice, source, from, to);
    }

    // Half steps up or down; the length of a sound stays the same.
    const pitchOf = effects => (effects ? C.util.clamp(C.Coerce.num(effects.pitch), -36, 36) : 0);

    function duration(soundId) {
      const sound = C.Assets.sound(soundId);
      return sound ? sound.duration || 0 : 0;
    }

    return {
      // Browsers only let sound start from a click or key press: call this while handling one.
      unlock() {
        const c = ready();
        // An offline context (tests) is started by rendering it, not by resume().
        if (!c || c.startRendering || c.state === 'running') return;
        const resumed = c.resume();
        if (resumed && resumed.catch) resumed.catch(() => {});
      },
      duration,
      // Gives the length in seconds; 0 for a sound that does not exist.
      play(soundId, volume, effects) {
        const sound = C.Assets.sound(soundId);
        if (sound && ready() && C.Coerce.num(volume) > 0) {
          const voice = newVoice(volume, effects);
          const level = levelOf(sound.layers);
          const now = context.currentTime;
          for (const layer of sound.layers) playLayer(voice, layer, level, now, Math.pow(2, pitchOf(effects) / 12));
        }
        return duration(soundId);
      },
      note(midi, secs, volume, effects) {
        const length = Math.max(0, C.Coerce.num(secs));
        if (length > 0 && ready() && C.Coerce.num(volume) > 0) {
          const voice = newVoice(volume, effects);
          const now = context.currentTime, end = now + length;
          const envelope = context.createGain();
          envelope.gain.setValueAtTime(0, now);
          envelope.gain.linearRampToValueAtTime(NOTE_GAIN, now + Math.min(NOTE_ATTACK, length / 2));
          envelope.gain.setValueAtTime(NOTE_GAIN, end - Math.min(NOTE_FADE, length / 2));
          envelope.gain.linearRampToValueAtTime(0, end);
          envelope.connect(voice.out);
          const oscillator = context.createOscillator();
          oscillator.type = 'triangle';
          oscillator.frequency.value = 440 * Math.pow(2, (C.Coerce.num(midi) + pitchOf(effects) - 69) / 12);
          oscillator.connect(envelope);
          start(voice, oscillator, now, end);
        }
        return length;
      },
      stopAll() {
        if (!context) return;
        for (const voice of voices) hush(voice);
        voices = [];
      }
    };
  }

  C.Audio = Object.assign(create(), { create });
})(globalThis.Clackety = globalThis.Clackety || {});
