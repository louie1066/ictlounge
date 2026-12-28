// js/ui/player.js
// C.Player: owns the running program, the animation loop and the keys, and tells the bus what happens.
(function (C) {
  'use strict';

  const TICK = 32;           // milliseconds between ticks (30 a second)
  const BUDGET = 10;         // milliseconds of script time in one tick
  const KEY_NAMES = { ArrowUp: 'up', ArrowDown: 'down', ArrowLeft: 'left', ArrowRight: 'right', ' ': 'space', Enter: 'enter' };

  let rt = null;
  let pen = null;
  let state = 'idle';
  let generation = 0;        // goes up with every Go and Stop, so a start that is still loading gives up
  let starting = null;       // the start now loading pictures: {paused, promise}
  let frameId = 0;
  let lastTick = 0;
  let penSeen = 0;
  let slow = null;
  let slowTimer = null;
  let refreshWaiting = 0;
  let drawWaiting = 0;
  let staleStage = false;    // a sprite was added or put back during the run: draw the project when it ends
  let pointer = [0, 0];
  const frameListeners = [];
  const changedVars = new Map();

  function audio() {
    return C.Audio && typeof C.Audio.play === 'function' ? C.Audio : undefined;
  }

  function setState(next) {
    if (next === state) return;
    state = next;
    C.Bus.emit('run:state', { state: state });
  }

  function draw() {
    if (drawWaiting) { window.cancelAnimationFrame(drawWaiting); drawWaiting = 0; }
    penSeen = pen ? pen.version : 0;
    if (C.StageView && C.StageView.draw) C.StageView.draw();
    frameListeners.slice().forEach(function (fn) {
      try { fn(); } catch (err) { console.error(err); }
    });
  }

  function requestDraw() {
    if (!drawWaiting) drawWaiting = window.requestAnimationFrame(function () { drawWaiting = 0; draw(); });
  }

  // At most one run:var for each name between two frames.
  function flushVars() {
    if (!changedVars.size) return;
    const all = Array.from(changedVars.values());
    changedVars.clear();
    all.forEach(function (detail) { C.Bus.emit('run:var', detail); });
  }

  function forward(from, type, detail) {
    if (from !== rt) return;
    if (type === 'var') changedVars.set(detail.nameId + '|' + detail.targetId, detail);
    else if (type === 'block') C.Bus.emit('run:block', detail);
    else if (type === 'warning') C.Bus.emit('run:warning', detail);
    else if (type === 'ask') C.Bus.emit('run:ask', detail);
    else if (type === 'answered') C.Bus.emit('run:answered', {});
    else if (type === 'end') {
      stopSlow();
      stopLoop();
      flushVars();
      setState('idle');
      C.Bus.emit('run:end', detail);
      if (staleStage) refreshSoon();
      requestDraw();
    }
  }

  function makeRuntime(project) {
    let made = null;
    made = C.Runtime.create({
      project: project, pen: pen, audio: audio(), world: C.Collision.create({ pen: pen }), mic: C.Mic,
      onEvent: function (type, detail) { forward(made, type, detail); }
    });
    made.pointerMove(pointer[0], pointer[1]);
    return made;
  }

  // ---------- the loop ----------

  function frame(now) {
    frameId = 0;
    if (!rt || rt.state !== 'running') return;
    if (now - lastTick >= TICK) {
      lastTick = now;
      rt.tick(now, BUDGET);
      flushVars();
      if (rt.redraw || pen.version !== penSeen) draw();
    }
    if (rt.state === 'running' && !frameId) frameId = window.requestAnimationFrame(frame);
  }

  function startLoop() {
    lastTick = 0;
    if (!frameId) frameId = window.requestAnimationFrame(frame);
  }

  function stopLoop() {
    if (frameId) window.cancelAnimationFrame(frameId);
    frameId = 0;
  }

  // ---------- Go, Stop, pause, step ----------

  function begin(paused) {
    const mine = ++generation;
    stopSlow();
    stopLoop();
    if (rt && rt.state !== 'idle') rt.stop();
    if (C.Editor && C.Editor.save) C.Editor.save();
    const sound = audio();
    if (sound && sound.unlock) sound.unlock();        // must happen while the click is being handled
    const canvas = document.getElementById('stage-canvas');
    // Stepping leaves the focus where it is, so that F8 does not throw someone off their blocks.
    if (canvas && !paused) canvas.focus({ preventScroll: true });
    const project = C.util.clone(C.Store.getProject());

    const promise = C.Images.preload(project).then(function () {
      if (mine !== generation) return false;
      starting = null;
      cancelRefresh();
      staleStage = false;
      rt = makeRuntime(project);
      C.Bus.emit('run:start', {});
      if (mine !== generation) return false;
      rt.start({ paused: paused });
      matchSprites();        // one may have been deleted while the pictures were loading
      setState(rt.state);
      flushVars();
      draw();
      if (rt.state === 'running') startLoop();
      return true;
    });
    starting = { paused: paused, promise: promise };
    return promise;
  }

  function run() {
    return begin(false).then(function () {});
  }

  function stop() {
    generation++;
    starting = null;
    stopSlow();
    stopLoop();
    if (!rt) return;
    rt.stop();
    setState('idle');
    draw();
  }

  function pause() {
    stopSlow();
    if (!rt || rt.state !== 'running') return;
    stopLoop();
    rt.pause();
    setState(rt.state);
    flushVars();
    draw();
  }

  function resume() {
    stopSlow();
    if (!rt || rt.state !== 'paused') return;
    rt.resume();
    setState(rt.state);
    startLoop();
  }

  function stepNow() {
    stopLoop();
    const result = rt.step();
    setState(rt.state);
    flushVars();
    C.Bus.emit('run:step', result);
    draw();
    return result;
  }

  // Starts the program paused if it is not going, then does fn.
  function whenPaused(fn) {
    if (starting) return starting.promise.then(function (ok) { return ok ? fn() : null; });
    if (!rt || rt.state === 'idle') return begin(true).then(function (ok) { return ok ? fn() : null; });
    return Promise.resolve(fn());
  }

  function step() {
    stopSlow();
    return whenPaused(stepNow);
  }

  function stopSlow() {
    slow = null;
    clearTimeout(slowTimer);
    slowTimer = null;
  }

  function slowTurn() {
    slowTimer = setTimeout(function () {
      if (slow === null || !rt || rt.state === 'idle') return;
      stepNow();
      if (slow !== null && rt.state === 'paused') slowTurn();
    }, slow);
  }

  // A number runs one block every so many milliseconds; null stops that and leaves the program paused.
  function setSlow(msPerBlock) {
    if (msPerBlock === null || msPerBlock === undefined) { stopSlow(); return Promise.resolve(); }
    const ms = Math.max(20, C.Coerce.num(msPerBlock));
    if (slow !== null) { slow = ms; return Promise.resolve(); }   // the new speed counts from the next block
    slow = ms;
    const go = function () {
      if (slow === null) return;
      if (rt.state === 'running') {
        stopLoop();
        rt.pause();
        setState(rt.state);
        draw();
      }
      if (rt.state === 'paused' && !slowTimer) slowTurn();
    };
    if (!starting && (!rt || rt.state === 'idle')) {
      return begin(true).then(function (ok) { if (ok) { slow = ms; go(); } });
    }
    return whenPaused(go);
  }

  // ---------- the start set-up, shown while nothing runs ----------

  function cancelRefresh() {
    if (refreshWaiting) window.cancelAnimationFrame(refreshWaiting);
    refreshWaiting = 0;
  }

  function refresh() {
    cancelRefresh();
    if (rt && rt.state !== 'idle') return;
    staleStage = false;
    const project = C.Store.getProject();
    if (!project) return;
    pen.clear();
    rt = makeRuntime(project);
    draw();
    const shown = rt;
    C.Images.preload(project).then(function () { if (rt === shown) requestDraw(); });
  }

  // Many changes in one frame (a sprite being dragged) cause one redraw.
  function refreshSoon() {
    if (rt && rt.state !== 'idle') return;
    if (!refreshWaiting) refreshWaiting = window.requestAnimationFrame(function () { refreshWaiting = 0; refresh(); });
  }

  // A sprite deleted during a run leaves the stage and its scripts end at once.
  // One that is added or put back joins in at the next Go.
  function matchSprites() {
    if (!rt || rt.state === 'idle') return;
    const wanted = new Set(C.Store.getProject().sprites.map(function (s) { return s.id; }));
    const inRun = new Set(rt.targets.map(function (t) { return t.spriteId; }));
    let removed = false;
    inRun.forEach(function (id) { if (!wanted.has(id) && rt.removeSprite(id)) removed = true; });
    if (Array.from(wanted).some(function (id) { return !inRun.has(id); })) staleStage = true;
    if (!removed) return;
    afterInput();
    draw();
  }

  // ---------- keys, pointer, answers ----------

  function keyDown(key) { if (rt && state !== 'idle') { rt.keyDown(key); afterInput(); } }
  function keyUp(key) { if (rt) rt.keyUp(key); }

  function releaseKeys() {
    if (rt) Array.from(rt.input.keys).forEach(keyUp);
  }

  // While paused, a key, click or answer can move scripts on without a tick to show it.
  function afterInput() {
    if (!rt) return;
    setState(rt.state);
    flushVars();
    if (rt.state !== 'running') requestDraw();
  }

  function pointerMove(x, y) {
    pointer = [x, y];
    if (!rt) return;
    rt.pointerMove(x, y);
    if (rt.dragging) requestDraw();   // a tick would not know that the sprite had moved
  }

  function pointerDown(x, y) {
    pointer = [x, y];
    if (rt) { rt.pointerDown(x, y); afterInput(); }
  }

  function pointerUp() { if (rt) rt.pointerUp(); }

  function answer(text) {
    if (!rt) return;
    rt.answer(text);
    afterInput();
    requestDraw();
  }

  function keyName(event) {
    if (KEY_NAMES[event.key]) return KEY_NAMES[event.key];
    return /^[a-z0-9]$/i.test(event.key) ? event.key.toLowerCase() : null;
  }

  function typing(node) {
    return !!(node && node.closest &&
      node.closest('input, textarea, select, dialog, #workspace, .blocklyWidgetDiv, .blocklyDropDownDiv, .cl-menu, [contenteditable]'));
  }

  function onKeyDown(event) {
    if (state === 'idle' || event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey) return;
    const key = keyName(event);
    if (!key || typing(event.target)) return;
    // Space and Enter still press a button that has the focus.
    const onControl = (key === 'space' || key === 'enter') && event.target.closest &&
      event.target.closest('button, a, [role=tab], [role=option]');
    if (!onControl && (KEY_NAMES[event.key])) event.preventDefault();
    if (!event.repeat) keyDown(key);
  }

  function onKeyUp(event) {
    const key = keyName(event);
    if (key) keyUp(key);
  }

  function init() {
    if (pen) return;
    pen = C.PenLayer.create();
    window.addEventListener('keydown', onKeyDown);
    window.addEventListener('keyup', onKeyUp);
    window.addEventListener('blur', releaseKeys);
    document.addEventListener('visibilitychange', function () { if (document.hidden) releaseKeys(); });
    C.Bus.on('project:loaded', function () {
      if (starting || state !== 'idle') stop();
      refresh();
    });
    C.Bus.on('project:changed', function (detail) {
      // Editing blocks or the title leaves the stage as the last run left it.
      if (detail.what === 'sprites') matchSprites();
      if (detail.what !== 'blocks' && detail.what !== 'title') refreshSoon();
    });
    if (C.Store.getProject()) refresh();
  }

  C.Player = {
    init: init,
    get rt() { if (refreshWaiting) refresh(); return rt; },
    get pen() { return pen; },
    get state() { return state; },
    get slow() { return slow; },
    get looping() { return frameId !== 0; },
    run: run,
    stop: stop,
    pause: pause,
    resume: resume,
    step: step,
    setSlow: setSlow,
    refresh: refresh,
    requestDraw: requestDraw,
    onFrame: function (fn) {
      frameListeners.push(fn);
      return function () {
        const i = frameListeners.indexOf(fn);
        if (i >= 0) frameListeners.splice(i, 1);
      };
    },
    keyDown: keyDown,
    keyUp: keyUp,
    pointerMove: pointerMove,
    pointerDown: pointerDown,
    pointerUp: pointerUp,
    answer: answer
  };
})(globalThis.Clackety = globalThis.Clackety || {});
