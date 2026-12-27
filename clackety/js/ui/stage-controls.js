// js/ui/stage-controls.js
// Owner: task 7. C.StageControls: Go, Stop, full screen and the pointer position.
(function (C) {
  'use strict';

  const $ = function (id) { return document.getElementById(id); };

  function number(n) {
    return String(Math.round(n) || 0).replace('-', '−');
  }

  function showCoords(event) {
    const at = C.StageView.toStage(event.clientX, event.clientY);
    const x = C.util.clamp(at.x, -C.STAGE.HALF_W, C.STAGE.HALF_W);
    const y = C.util.clamp(at.y, -C.STAGE.HALF_H, C.STAGE.HALF_H);
    $('stage-coords').textContent = 'x: ' + number(x) + ' y: ' + number(y);
  }

  function showState() {
    const running = C.Player.state !== 'idle';
    const stop = $('btn-stop');
    if (!running && document.activeElement === stop) $('btn-go').focus({ preventScroll: true });
    stop.disabled = !running;
    stop.classList.toggle('is-running', running);
  }

  function say(text) {
    if (C.Shell && C.Shell.announce) C.Shell.announce(text);
  }

  function init() {
    $('btn-go').addEventListener('click', function () { C.Player.run(); });
    $('btn-stop').addEventListener('click', function () { C.Player.stop(); });
    $('btn-fullscreen').addEventListener('click', function () { C.Shell.setFullscreen(!C.Shell.fullscreen); });
    $('stage-canvas').addEventListener('pointermove', showCoords);
    $('stage-canvas').addEventListener('pointerdown', showCoords);
    C.Bus.on('run:state', showState);
    C.Bus.on('run:start', function () { say('Started'); });
    C.Bus.on('run:end', function (detail) { say(detail.reason === 'finished' ? 'Finished' : 'Stopped'); });
    showState();
  }

  C.StageControls = { init: init };
})(globalThis.Clackety = globalThis.Clackety || {});
