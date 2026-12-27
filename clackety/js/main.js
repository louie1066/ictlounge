// js/main.js
// Owner: task 5, finished by task 13.
// Runs each module's init() in order (missing modules are skipped), then sets C.ready and emits app:ready.
(function (C) {
  'use strict';

  const INITS = [
    'Theme', 'Dialogs', 'Shell', 'Images', 'Player', 'StageView', 'StageControls', 'Keypad',
    'SpriteStrip', 'AssetPicker', 'CostumeEditor', 'Upload', 'Editor', 'Palette', 'Names',
    'MyBlocks', 'PythonPanel', 'DebuggerPanel', 'ChallengePanel', 'LearnMenu', 'Teacher', 'ProjectMenu'
  ];

  // An error is logged and, when the dialogs module exists, shown as a toast. It never stops the boot.
  function report(err) {
    console.error(err);
    if (C.Dialogs && typeof C.Dialogs.toast === 'function') {
      try {
        C.Dialogs.toast('Something went wrong: ' + (err && err.message ? err.message : err), { kind: 'error' });
      } catch (toastErr) {
        console.error(toastErr);
      }
    }
  }

  async function boot() {
    INITS.forEach(function (name) {
      const mod = C[name];
      if (!mod || typeof mod.init !== 'function') return;
      try {
        mod.init();
      } catch (err) {
        report(err);
      }
    });

    // Each step is tried on its own: a bad autosave must not stop a challenge link from opening.
    const steps = [
      function () {
        if (C.Store && C.Store.setProject) C.Store.setProject(C.Store.newProject(), { slot: 'free', reason: 'new' });
      },
      function () { return C.Storage && C.Storage.restore && C.Storage.restore(); },
      function () { return C.ShareLink && C.ShareLink.openFromLocation && C.ShareLink.openFromLocation(); }
    ];
    for (const step of steps) {
      try {
        await step();
      } catch (err) {
        report(err);
      }
    }

    C.ready = true;
    C.Bus.emit('app:ready');
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})(globalThis.Clackety = globalThis.Clackety || {});
