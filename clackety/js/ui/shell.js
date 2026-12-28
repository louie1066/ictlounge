// js/ui/shell.js
// C.Shell: views, bottom panel, full screen, help, shortcuts and the screen reader messages.
(function (C) {
  'use strict';

  const PHONE = '(max-width: 767.98px), (max-height: 479.98px)';
  const WIDE = '(min-width: 1024px)';
  const PANEL_KEY = /[?&]course\b/.test(window.location.search) ? 'clackety-course.panel' : 'clackety.panel'; // ?course: inside a course lesson
  const PANELS = ['python', 'debugger', 'challenge'];
  const MIN_HEIGHT = 140;
  const BAR = 44;

  let view = 'stage';
  let tab = 'python';
  let open = true;
  let height = 240;
  let shown = null;          // the panel on screen, or null
  let fullscreen = false;
  let phoneQuery = null;
  let resizeWaiting = false;
  let announceTimer = null;

  const $ = function (id) { return document.getElementById(id); };
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  function isPhone() {
    return phoneQuery ? phoneQuery.matches : false;
  }

  // One ui:resize after the layout has settled, however many things changed.
  function resized() {
    if (resizeWaiting) return;
    resizeWaiting = true;
    window.requestAnimationFrame(function () {
      resizeWaiting = false;
      C.Bus.emit('ui:resize');
    });
  }

  function announce(text) {
    const live = $('live');
    if (!live) return;
    clearTimeout(announceTimer);
    live.textContent = '';
    // A short gap, so that the same words twice are read twice.
    announceTimer = setTimeout(function () { live.textContent = String(text); }, 60);
  }

  // ---------- views (phone) ----------

  function showView() {
    document.body.setAttribute('data-view', view);
    ['stage', 'blocks', 'panel'].forEach(function (name) {
      $('nav-' + name).setAttribute('aria-pressed', String(name === view));
    });
    $('btn-go-mini').hidden = !(isPhone() && view !== 'stage');
  }

  function setView(next) {
    if (['stage', 'blocks', 'panel'].indexOf(next) < 0) return;
    const changed = next !== view;
    view = next;
    showView();
    if (changed) C.Bus.emit('ui:view', { view: view });
    syncPanel();
    resized();
  }

  // ---------- bottom panel ----------

  function savePanel() {
    try {
      window.localStorage.setItem(PANEL_KEY, JSON.stringify({ open: open, name: tab, height: height }));
    } catch (err) {
      // Not saved: the panel still works.
    }
  }

  function loadPanel() {
    try {
      const saved = JSON.parse(window.localStorage.getItem(PANEL_KEY));
      if (!saved || typeof saved !== 'object') return false;
      if (PANELS.indexOf(saved.name) >= 0) tab = saved.name;
      if (Number.isFinite(saved.height)) height = saved.height;
      if (typeof saved.open === 'boolean') open = saved.open;
      return true;
    } catch (err) {
      return false;
    }
  }

  function maxHeight() {
    const column = $('col-right');
    const all = column && column.clientHeight ? column.clientHeight : window.innerHeight;
    return Math.max(MIN_HEIGHT, Math.round(all * 0.6));
  }

  function showPanel() {
    const panel = $('bottom-panel');
    const expanded = open || isPhone();
    document.body.setAttribute('data-panel', expanded ? 'open' : 'closed');
    PANELS.forEach(function (name) {
      const button = $('tab-' + name);
      const chosen = name === tab;
      button.setAttribute('aria-selected', String(chosen));
      button.tabIndex = chosen ? 0 : -1;
      $('panel-' + name).hidden = !(chosen && expanded);
    });
    const tall = C.util.clamp(height, MIN_HEIGHT, maxHeight());
    panel.style.setProperty('--panel-h', (expanded ? tall : BAR) + 'px');
    const handle = $('panel-resize');
    handle.setAttribute('aria-valuemin', String(MIN_HEIGHT));
    handle.setAttribute('aria-valuemax', String(maxHeight()));
    handle.setAttribute('aria-valuenow', String(Math.round(tall)));
    const close = $('btn-panel-close');
    const label = expanded ? 'Close panel' : 'Open panel';
    close.setAttribute('aria-label', label);
    close.setAttribute('title', label);
    close.setAttribute('aria-expanded', String(expanded));
  }

  // Tells the panel owners which panel can be seen now.
  function syncPanel() {
    const visible = !fullscreen && (isPhone() ? view === 'panel' : open);
    const next = visible ? tab : null;
    if (next === shown) return;
    const before = shown;
    shown = next;
    if (before) C.Bus.emit('ui:panel', { panel: before, open: false });
    if (next) C.Bus.emit('ui:panel', { panel: next, open: true });
  }

  function changePanel() {
    showPanel();
    savePanel();
    syncPanel();
    resized();
  }

  function openPanel(name) {
    if (name !== undefined && PANELS.indexOf(name) < 0) return;
    if (name) tab = name;
    open = true;
    changePanel();
    if (isPhone()) setView('panel');
  }

  function closePanel() {
    open = false;
    changePanel();
    if (isPhone() && view === 'panel') setView('blocks');
  }

  function setHeight(value) {
    height = Math.round(C.util.clamp(value, MIN_HEIGHT, maxHeight()));
    open = true;
    changePanel();
  }

  function tabKeys(event, list, choose) {
    const at = list.indexOf(event.target);
    if (at < 0) return;
    let next;
    if (event.key === 'ArrowRight') next = (at + 1) % list.length;
    else if (event.key === 'ArrowLeft') next = (at + list.length - 1) % list.length;
    else if (event.key === 'Home') next = 0;
    else if (event.key === 'End') next = list.length - 1;
    else return;
    event.preventDefault();
    list[next].focus();
    choose(list[next]);
  }

  function initPanel() {
    open = window.matchMedia(WIDE).matches;
    loadPanel();
    const buttons = PANELS.map(function (name) { return $('tab-' + name); });
    const choose = function (button) { openPanel(button.id.slice(4)); };
    buttons.forEach(function (button) {
      button.addEventListener('click', function () { choose(button); });
    });
    $('panel-tabs').addEventListener('keydown', function (event) { tabKeys(event, buttons, choose); });
    $('btn-panel-close').addEventListener('click', function () {
      if (open) closePanel(); else openPanel();
    });

    const handle = $('panel-resize');
    handle.addEventListener('keydown', function (event) {
      if (event.key !== 'ArrowUp' && event.key !== 'ArrowDown') return;
      event.preventDefault();
      const now = Number(handle.getAttribute('aria-valuenow'));
      setHeight(now + (event.key === 'ArrowUp' ? 24 : -24));
    });
    let drag = null;
    handle.addEventListener('pointerdown', function (event) {
      if (event.button !== 0) return;
      event.preventDefault();
      drag = { y: event.clientY, height: $('bottom-panel').getBoundingClientRect().height };
      handle.setPointerCapture(event.pointerId);
    });
    handle.addEventListener('pointermove', function (event) {
      if (drag) setHeight(drag.height + drag.y - event.clientY);
    });
    const end = function () { drag = null; };
    handle.addEventListener('pointerup', end);
    handle.addEventListener('pointercancel', end);
  }

  // ---------- full screen ----------

  function fullscreenElement() {
    return document.fullscreenElement || document.webkitFullscreenElement || null;
  }

  function setFullscreen(on) {
    const next = !!on;
    if (next === fullscreen) return;
    fullscreen = next;
    document.body.classList.toggle('is-fullscreen', fullscreen);
    const button = $('btn-fullscreen');
    const label = fullscreen ? 'Leave full screen' : 'Full screen';
    button.setAttribute('aria-label', label);
    button.setAttribute('title', label);
    button.setAttribute('aria-pressed', String(fullscreen));
    button.setAttribute('data-icon', fullscreen ? 'exit-fullscreen' : 'fullscreen');
    C.Icons.fill(button);
    // The browser's own full screen is a bonus: without it (iPhone) the page layout does the job.
    const root = document.documentElement;
    try {
      let result = null;
      if (fullscreen && !fullscreenElement()) {
        const ask = root.requestFullscreen || root.webkitRequestFullscreen;
        if (ask) result = ask.call(root);
      } else if (!fullscreen && fullscreenElement()) {
        const leave = document.exitFullscreen || document.webkitExitFullscreen;
        if (leave) result = leave.call(document);
      }
      if (result && result.catch) result.catch(function () {});
    } catch (err) {
      // Refused by the browser: keep the page layout.
    }
    syncPanel();
    resized();
  }

  // ---------- help ----------

  const KEYS = [
    ['Ctrl or ⌘ + Enter', 'Go'],
    ['Ctrl or ⌘ + full stop, or Shift + Esc', 'Stop'],
    ['Ctrl or ⌘ + S', 'Save to a file'],
    ['F8', 'Step through one block'],
    ['W, then arrows', 'Move around your blocks'],
    ['T', 'Go to the block list'],
    ['Enter', 'Pick up or put down a block'],
    ['M / X / D / C', 'Move, detach, duplicate, tidy'],
    ['Ctrl + Z, Ctrl + Y', 'Undo, redo'],
    ['Delete', 'Remove a block']
  ];

  const CREDITS = [
    ['Blockly', 'the block editor, by Google and the Raspberry Pi Foundation', 'Apache Licence 2.0', 'vendor/blockly/LICENSE'],
    ['field-colour', 'the colour picker, a Blockly plug-in', 'Apache Licence 2.0', 'vendor/field-colour/LICENSE'],
    ['lz-string', 'makes share links shorter, by pieroxy', 'MIT Licence', 'vendor/lz-string/LICENSE']
  ];

  function help() {
    const body = el('div', { class: 'help' }, [
      el('h3', { text: 'How to start' }),
      el('ol', {}, [
        el('li', { text: 'Pick a sprite. Tock is ready for you.' }),
        el('li', { text: 'Drag a “when Go is pressed” block from Events onto the workspace.' }),
        el('li', { text: 'Snap more blocks underneath it, such as some from Motion or Looks.' }),
        el('li', { text: 'Press Go and watch the stage. Press Stop to end.' })
      ]),
      el('h3', { text: 'Keyboard shortcuts' }),
      el('table', {}, [el('tbody', {}, KEYS.map(function (row) {
        return el('tr', {}, [el('th', { scope: 'row', text: row[0] }), el('td', { text: row[1] })]);
      }))]),
      el('h3', { text: 'Credits and licences' }),
      el('ul', {}, CREDITS.map(function (c) {
        return el('li', {}, [c[0] + ': ' + c[1] + '. ',
          el('a', { href: c[3], target: '_blank', rel: 'noopener', text: c[2] })]);
      })),
      el('p', { class: 'help-note', text: 'Clackety keeps your work only in this browser.' })
    ]);
    const dialog = C.Dialogs.open({
      title: 'Help', body: body, className: 'help-dialog',
      buttons: [{ label: 'Close', value: true, primary: true }]
    });
    // Start at the top: focus on the first link would scroll the help to the bottom.
    dialog.el.querySelector('.cl-dialog-foot button').focus();
    body.parentNode.scrollTop = 0;
  }

  // ---------- shortcuts that work anywhere on the page ----------

  function press(id) {
    const button = $(id);
    if (button && !button.disabled) button.click();
  }

  // Go pressed from the blocks: bring the stage to the top of the screen.
  // Smooth scroll, or an instant jump when the learner asked for reduced motion.
  function revealStage() {
    const panel = $('stage-panel');
    if (!panel || !panel.scrollIntoView) return;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    panel.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }

  function shortcuts(event) {
    if (event.defaultPrevented) return;
    if (event.key === 'Escape' && fullscreen && !event.shiftKey) {
      event.preventDefault();
      setFullscreen(false);
      return;
    }
    if (document.querySelector('dialog[open]')) return;
    const command = event.ctrlKey || event.metaKey;
    if (command && event.key === 'Enter') {
      event.preventDefault();
      if (C.Player && C.Player.run) C.Player.run();
      revealStage();
    } else if ((command && event.key === '.') || (event.shiftKey && event.key === 'Escape')) {
      event.preventDefault();
      if (C.Player && C.Player.stop) C.Player.stop();
    } else if (command && !event.shiftKey && !event.altKey && event.key.toLowerCase() === 's') {
      event.preventDefault();
      if (C.Files && C.Files.saveProject) C.Files.saveProject();
    } else if (event.key === 'F8') {
      event.preventDefault();
      if (C.Player && C.Player.step) C.Player.step();
    }
  }

  // ---------- start ----------

  function showTitle() {
    const project = C.Store && C.Store.getProject && C.Store.getProject();
    const input = $('project-title');
    if (project && input !== document.activeElement) input.value = project.title;
  }

  function init() {
    phoneQuery = window.matchMedia(PHONE);
    C.Icons.fill(document);

    ['stage', 'blocks', 'panel'].forEach(function (name) {
      $('nav-' + name).addEventListener('click', function () {
        if (name === 'panel') open = true;
        setView(name);
        showPanel();
      });
    });
    $('btn-go-mini').addEventListener('click', function () {
      setView('stage');
      revealStage();
      press('btn-go');
    });
    $('btn-help').addEventListener('click', help);
    $('btn-more').addEventListener('click', function () {
      C.Dialogs.menu($('btn-more'), [
        { label: 'Teacher tools', icon: 'teacher', fn: function () { press('btn-teacher'); } },
        { label: 'Help', icon: 'help', fn: help },
        { label: $('btn-theme').getAttribute('aria-label'), icon: $('btn-theme').getAttribute('data-icon'),
          fn: function () { press('btn-theme'); } }
      ]);
    });
    $('skip-link').addEventListener('click', function (event) {
      event.preventDefault();
      setView('blocks');
      // Blockly's own keys only work once it has the focus itself, not the box round it.
      if (C.Editor && C.Editor.ws && window.Blockly.getFocusManager) window.Blockly.getFocusManager().focusTree(C.Editor.ws);
      else $('workspace').focus();
    });

    initPanel();
    showView();
    showPanel();
    syncPanel();

    const layoutChanged = function () {
      showView();
      showPanel();
      syncPanel();
      resized();
    };
    if (phoneQuery.addEventListener) phoneQuery.addEventListener('change', layoutChanged);
    window.addEventListener('resize', function () {
      showPanel();
      resized();
    });
    if (window.ResizeObserver) {
      const watcher = new window.ResizeObserver(resized);
      watcher.observe($('workspace'));
      watcher.observe($('stage-wrap'));
    }
    const left = function () {
      if (fullscreen && !fullscreenElement()) setFullscreen(false);
    };
    document.addEventListener('fullscreenchange', left);
    document.addEventListener('webkitfullscreenchange', left);
    window.addEventListener('keydown', shortcuts);

    C.Bus.on('project:loaded', showTitle);
    C.Bus.on('project:changed', function (detail) { if (detail.what === 'title') showTitle(); });
  }

  C.Shell = {
    init: init,
    setView: setView,
    get view() { return view; },
    openPanel: openPanel,
    closePanel: closePanel,
    get panel() { return shown; },
    isPhone: isPhone,
    setFullscreen: setFullscreen,
    get fullscreen() { return fullscreen; },
    announce: announce
  };
})(globalThis.Clackety = globalThis.Clackety || {});
