// js/runtime/mic.js
// C.Mic: how loud it is at the microphone, 0 to 100. The sound is measured in the page and nowhere else:
// nothing is recorded, stored or sent. The microphone is opened by the first level() and let go by stop().
(function (C) {
  'use strict';

  function create() {
    let asked = false;
    let turn = 0;          // goes up at each stop, so that a late "yes" is let go at once
    let stream = null;
    let context = null;
    let analyser = null;
    let samples = null;

    function release(s) {
      for (const track of s.getTracks()) track.stop();
    }

    function stop() {
      turn++;
      asked = false;
      analyser = null;
      if (stream) release(stream);
      stream = null;
      if (context) {
        const closing = context.close();
        if (closing && closing.catch) closing.catch(() => {});
      }
      context = null;
    }

    // Refused or not there: the level stays 0 until the next Go.
    function open() {
      asked = true;
      const mine = turn;
      const devices = globalThis.navigator && globalThis.navigator.mediaDevices;
      const Make = globalThis.AudioContext || globalThis.webkitAudioContext;
      if (!devices || !devices.getUserMedia || !Make) return;
      try {
        devices.getUserMedia({ audio: true }).then(got => {
          if (mine !== turn) { release(got); return; }
          stream = got;
          try {
            context = new Make();
            const meter = context.createAnalyser();
            meter.fftSize = 1024;
            context.createMediaStreamSource(got).connect(meter);   // not to the speakers
            samples = new Float32Array(meter.fftSize);
            analyser = meter;
            const resumed = context.resume();
            if (resumed && resumed.catch) resumed.catch(() => {});
          } catch (error) {
            console.warn('Clackety: the microphone could not be used', error);
            release(got);
          }
        }, () => {});
      } catch (error) {
        console.warn('Clackety: the microphone could not be used', error);
      }
    }

    return {
      level() {
        if (!asked) open();
        if (!analyser) return 0;
        analyser.getFloatTimeDomainData(samples);
        let sum = 0;
        for (const s of samples) sum += s * s;
        // The square root twice over (of the mean square) spreads out the quiet end.
        return Math.min(100, Math.round(Math.pow(sum / samples.length, 0.25) * 100));
      },
      stop
    };
  }

  C.Mic = Object.assign(create(), { create });
})(globalThis.Clackety = globalThis.Clackety || {});
