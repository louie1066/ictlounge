// js/ui/keypad.js
// Owner: task 7. C.Keypad: on-screen keys for projects that use keys, so they work on a touch screen.
(function (C) {
  'use strict';

  const ARROWS = [['up', '↑', 'Up arrow'], ['left', '←', 'Left arrow'], ['down', '↓', 'Down arrow'], ['right', '→', 'Right arrow']];
  let keys = [];          // the keys the project uses
  let shown = false;
  let waiting = 0;

  const $ = function (id) { return document.getElementById(id); };
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  // A key stays down for as long as the finger, mouse button or Space/Enter holds its button.
  function keyButton(key, text, label) {
    const button = el('button', { type: 'button', class: 'key keypad-key', 'data-key': key, 'aria-label': label, text: text });
    const press = function (on) {
      button.classList.toggle('is-down', on);
      if (on) C.Player.keyDown(key); else C.Player.keyUp(key);
    };
    button.addEventListener('pointerdown', function (event) {
      if (event.button !== 0) return;
      event.preventDefault();
      try { button.setPointerCapture(event.pointerId); } catch (err) { /* the pointer has already gone */ }
      press(true);
    });
    ['pointerup', 'pointercancel', 'lostpointercapture', 'blur'].forEach(function (name) {
      button.addEventListener(name, function () { if (button.classList.contains('is-down')) press(false); });
    });
    ['keydown', 'keyup'].forEach(function (name) {
      button.addEventListener(name, function (event) {
        if (event.key !== ' ' && event.key !== 'Enter') return;
        event.preventDefault();
        event.stopPropagation();
        if (!event.repeat) press(name === 'keydown');
      });
    });
    button.addEventListener('contextmenu', function (event) { event.preventDefault(); });
    return button;
  }

  function build() {
    const box = $('stage-keypad');
    box.replaceChildren();
    if (!shown || !keys.length) return;
    const any = keys.indexOf('any') >= 0;
    const arrows = ARROWS.filter(function (a) { return any || keys.indexOf(a[0]) >= 0; });
    const others = keys.filter(function (k) { return k !== 'any' && !ARROWS.some(function (a) { return a[0] === k; }); });
    if (any && others.indexOf('space') < 0) others.push('space');
    const group = el('div', { class: 'keypad', role: 'group', 'aria-label': 'On-screen keys' });
    if (arrows.length) {
      group.appendChild(el('div', { class: 'keypad-arrows' }, arrows.map(function (a) {
        const button = keyButton(a[0], a[1], a[2]);
        button.classList.add('keypad-' + a[0]);
        return button;
      })));
    }
    if (others.length) {
      group.appendChild(el('div', { class: 'keypad-others' }, others.sort().map(function (k) {
        const text = k === 'space' ? 'Space' : k === 'enter' ? 'Enter' : k.toUpperCase();
        return keyButton(k, text, text + ' key');
      })));
    }
    box.appendChild(group);
  }

  function setShown(on) {
    shown = !!on;
    $('btn-keypad').setAttribute('aria-pressed', String(shown));
    build();
  }

  function update() {
    waiting = 0;
    const project = C.Store.getProject();
    const used = project ? C.Compiler.compile(project).keysUsed.slice().sort() : [];
    if (used.join() === keys.join()) return;
    keys = used;
    $('btn-keypad').hidden = !keys.length;
    build();
  }

  function updateSoon() {
    if (!waiting) waiting = window.requestAnimationFrame(update);
  }

  function init() {
    $('btn-keypad').addEventListener('click', function () { setShown(!shown); });
    // Shown from the start where there is a finger rather than a mouse.
    setShown(window.matchMedia('(pointer: coarse)').matches);
    C.Bus.on('project:loaded', updateSoon);
    C.Bus.on('project:changed', function (detail) {
      if (detail.what === 'blocks' || detail.what === 'sprites') updateSoon();
    });
    if (C.Store.getProject()) update();
  }

  C.Keypad = { init: init };
})(globalThis.Clackety = globalThis.Clackety || {});
