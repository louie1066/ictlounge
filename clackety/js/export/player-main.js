// js/export/player-main.js
// Starts an exported web page. It is not part of the app: scripts/build-player-bundle.js puts it at the
// end of the player's source. It reads the project from the page and gives the shared stage modules the
// few parts of the app that they ask for.
(function (C) {
  'use strict';

  const $ = function (id) { return document.getElementById(id); };
  const data = JSON.parse($('project-data').textContent);

  data.assets.sprites.forEach(function (sprite) { C.Assets.addSprite(sprite); });
  data.assets.backdrops.forEach(function (backdrop) { C.Assets.addBackdrop(backdrop); });

  // There is no editor here, so dragging a sprite before Go must not move where it starts.
  C.Store.updateSprite = function () {};

  C.Shell = {
    announce: function (text) { $('live').textContent = text; },
    isPhone: function () { return false; },
    get fullscreen() { return !!document.fullscreenElement; },
    setFullscreen: function (on) {
      const done = on ? document.documentElement.requestFullscreen() : document.exitFullscreen();
      if (done && done.catch) done.catch(function () {});
    }
  };

  C.Icons.fill(document.body);
  C.Images.init();
  C.Player.init();
  C.StageView.init();
  C.StageControls.init();
  C.Keypad.init();

  $('btn-fullscreen').hidden = !document.fullscreenEnabled;
  document.addEventListener('fullscreenchange', function () {
    $('btn-fullscreen').setAttribute('aria-pressed', String(C.Shell.fullscreen));
    C.Player.requestDraw();
  });

  // Phones only let sound start during a tap, and may pause it again: every tap or key wakes it.
  const wake = function () { if (C.Player.state !== 'idle') C.Audio.unlock(); };
  document.addEventListener('pointerdown', wake, true);
  document.addEventListener('keydown', wake, true);

  document.addEventListener('keydown', function (event) {
    if (!(event.ctrlKey || event.metaKey)) return;
    if (event.key === 'Enter') { event.preventDefault(); C.Player.run(); }
    else if (event.key === '.') { event.preventDefault(); C.Player.stop(); }
  });

  C.Store.setProject(data.project, { slot: 'free', reason: 'open' });
  $('project-name').textContent = data.project.title;
  C.ready = true;
})(globalThis.Clackety = globalThis.Clackety || {});
