// js/learn/python-panel.js
// C.PythonPanel: the selected sprite's blocks as Python, in the bottom panel. It follows every
// edit, marks the line of the chosen block and of the block that last ran, and a chosen line chooses its block.
(function (C) {
  'use strict';

  const NOTE = "This shows your blocks as Python. It is for reading: some names are Clackety's own, " +
    'so it will not run in ordinary Python without changes.';
  const LOOSE = 'Blocks without a starting block are not shown.';
  const KEYWORDS = new Set(('False None True and def else for from global if import in not or return while').split(' ').concat('pass'));
  // A comment, a text in quotes, a word, or anything else.
  const TOKEN = /(#.*$)|("(?:[^"\\]|\\.)*")|([\p{L}\p{M}\p{N}_]+)|([^#"\p{L}\p{M}\p{N}_]+)/gu;

  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  let panel = null;       // #panel-python
  let code = null;        // the list of lines
  let loose = null;
  let heading = null;
  let made = null;        // what C.Python.generate gave for the lines on show
  let shownFor = null;    // sprite id of the lines on show
  let selected = null;    // block id chosen in the workspace
  let ran = null;         // block id that last ran while stepping
  let waiting = false;
  let dirty = true;
  let focusLine = 0;

  const visible = () => !!C.Shell && C.Shell.panel === 'python';

  function colourLine(text) {
    const out = [];
    let match;
    TOKEN.lastIndex = 0;
    while ((match = TOKEN.exec(text))) {
      const kind = match[1] ? 'py-comment' : match[2] ? 'py-text' : match[3] && KEYWORDS.has(match[3]) ? 'py-word' : null;
      out.push(kind ? el('span', { class: kind, text: match[0] }) : match[0]);
    }
    return out;
  }

  function lineNode(line, index) {
    const node = el('li', { class: 'py-line', role: 'option', 'data-line': index, tabindex: '-1', 'aria-selected': 'false' }, [
      el('span', { class: 'py-num', 'aria-hidden': 'true', text: String(index + 1) }),
      el('span', { class: 'py-code-text' }, line.text ? colourLine(line.text) : [' '])
    ]);
    if (!line.text) node.setAttribute('aria-label', (index + 1) + ', empty line');
    return node;
  }

  function generate() {
    const project = C.Store.getProject();
    return project ? C.Python.generate(project, C.Store.currentId) : null;
  }

  // Scrolls the panel (and nothing else) so that a line can be seen.
  function keepInView(node) {
    if (!node || !visible()) return;
    const box = panel.getBoundingClientRect();
    const line = node.getBoundingClientRect();
    if (line.top < box.top + 4) panel.scrollTop -= box.top + 4 - line.top;
    else if (line.bottom > box.bottom - 4) panel.scrollTop += line.bottom - box.bottom + 4;
  }

  const lineFor = id => made && id !== null && made.lineOf[id] !== undefined ? made.lineOf[id] : -1;

  function mark(scroll) {
    if (!code) return;
    const chosen = lineFor(selected);
    const running = lineFor(ran);
    Array.from(code.children).forEach(function (node, index) {
      node.classList.toggle('is-selected', index === chosen);
      node.classList.toggle('is-running', index === running);
      node.setAttribute('aria-selected', String(index === chosen));
      if (index === running) node.setAttribute('aria-current', 'step');
      else node.removeAttribute('aria-current');
    });
    if (chosen >= 0) setFocusLine(chosen);
    if (scroll) keepInView(code.children[running >= 0 ? running : chosen]);
  }

  // One line can be reached with Tab; the arrow keys move from there.
  function setFocusLine(index) {
    const lines = code.children;
    if (!lines.length) return;
    if (lines[focusLine]) lines[focusLine].tabIndex = -1;
    focusLine = C.util.clamp(index, 0, lines.length - 1);
    lines[focusLine].tabIndex = 0;
  }

  function render() {
    waiting = false;
    if (!visible()) return;
    const next = generate();
    if (!next) return;
    dirty = false;
    const sprite = C.Store.current();
    const sameSprite = shownFor === C.Store.currentId;
    const same = sameSprite && made && made.text === next.text;
    made = next;
    shownFor = C.Store.currentId;
    const name = sprite ? (sprite.kind === 'stage' ? 'Stage' : sprite.name) : '';
    heading.textContent = 'Python for ' + name;
    code.setAttribute('aria-label', 'Python code for ' + name);
    loose.hidden = !next.loose;
    if (!same) {
      const scroll = panel.scrollTop;
      const hadFocus = code.contains(document.activeElement);
      code.textContent = '';
      const all = document.createDocumentFragment();
      next.lines.forEach(function (line, index) { all.appendChild(lineNode(line, index)); });
      code.appendChild(all);
      if (!sameSprite) focusLine = 0;
      setFocusLine(focusLine);
      panel.scrollTop = sameSprite ? scroll : 0;
      if (hadFocus && code.children[focusLine]) code.children[focusLine].focus({ preventScroll: true });
    }
    mark(!same);
  }

  // Many changes in one go (typing, loading) are written once.
  function refresh() {
    dirty = true;
    if (waiting || !visible()) return;
    waiting = true;
    window.requestAnimationFrame(render);
  }

  function choose(index) {
    const line = made && made.lines[index];
    if (!line) return;
    setFocusLine(index);
    if (line.blockId === null || !C.Editor || !C.Editor.selectBlock) return;
    const id = line.blockId;
    const select = function () {
      if (!C.Editor.selectBlock(id)) return;
      selected = id;
      mark(false);
    };
    if (C.Shell.isPhone()) {
      // The blocks are on another view: go there, and choose once the workspace has its size.
      C.Shell.setView('blocks');
      window.requestAnimationFrame(function () { window.requestAnimationFrame(select); });
    } else select();
  }

  function lineIndex(event) {
    const node = event.target.closest && event.target.closest('.py-line');
    return node ? Number(node.getAttribute('data-line')) : -1;
  }

  function onClick(event) {
    // Dragging over the code to pick some of it up is not a click on a block.
    const picked = window.getSelection();
    if (picked && !picked.isCollapsed && code.contains(picked.anchorNode)) return;
    const index = lineIndex(event);
    if (index >= 0) choose(index);
  }

  function onKey(event) {
    const index = lineIndex(event);
    if (index < 0 || event.ctrlKey || event.metaKey || event.altKey) return;
    let next = null;
    if (event.key === 'ArrowDown') next = index + 1;
    else if (event.key === 'ArrowUp') next = index - 1;
    else if (event.key === 'Home') next = 0;
    else if (event.key === 'End') next = code.children.length - 1;
    else if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      choose(index);
      return;
    } else return;
    event.preventDefault();
    setFocusLine(next);
    code.children[focusLine].focus({ preventScroll: true });
    keepInView(code.children[focusLine]);
  }

  // ---------- Copy and Save ----------

  function fresh() {
    if (C.Editor && C.Editor.save) C.Editor.save();
    return generate();
  }

  // For pages where the browser gives no clipboard (a file opened from disk, plain http).
  function copyByHand(text) {
    const box = el('textarea', { class: 'visually-hidden', readonly: '', 'aria-hidden': 'true' });
    box.value = text;
    document.body.appendChild(box);
    const before = document.activeElement;
    box.select();
    let done = false;
    try { done = document.execCommand('copy'); } catch (err) { done = false; }
    box.remove();
    if (before && before.focus) before.focus();
    return done;
  }

  async function copy() {
    const now = fresh();
    if (!now) return;
    let done = false;
    try {
      await navigator.clipboard.writeText(now.text);
      done = true;
    } catch (err) {
      done = copyByHand(now.text);
    }
    C.Dialogs.toast(done ? 'Copied the Python.' : 'The browser would not copy. Use Save as .py instead.',
      { kind: done ? 'ok' : 'error' });
  }

  function save() {
    const now = fresh();
    const sprite = C.Store.current();
    if (!now || !sprite) return;
    const name = C.Files.fileName(C.Store.getProject().title + ' ' + sprite.name, '.py');
    C.Files.download(name, now.text, 'text/x-python');
    C.Dialogs.toast('Saved a file called ' + name + '. Look in your downloads.', { kind: 'ok' });
  }

  function button(id, icon, label, fn) {
    const node = el('button', { type: 'button', id: id, class: 'key', on: { click: fn } }, [
      C.Icons.get(icon), el('span', { text: label })
    ]);
    return node;
  }

  function init() {
    panel = document.getElementById('panel-python');
    if (!panel || code) return;
    heading = el('h2', { class: 'visually-hidden' });
    code = el('ol', { class: 'py-lines', role: 'listbox' });
    loose = el('p', { class: 'py-loose', text: LOOSE });
    loose.hidden = true;
    panel.appendChild(heading);
    panel.appendChild(el('div', { class: 'py-head' }, [
      el('p', { class: 'py-note', text: NOTE }),
      el('div', { class: 'py-buttons' }, [
        button('py-copy', 'copy', 'Copy', copy),
        button('py-save', 'download', 'Save as .py', save)
      ])
    ]));
    panel.appendChild(loose);
    panel.appendChild(el('div', { class: 'py-scroll' }, [code]));
    code.addEventListener('click', onClick);
    code.addEventListener('keydown', onKey);

    C.Bus.on('project:loaded', function () { selected = ran = shownFor = null; refresh(); });
    C.Bus.on('project:changed', refresh);
    C.Bus.on('sprite:selected', refresh);
    C.Bus.on('ui:panel', function (detail) {
      if (detail.panel === 'python' && detail.open && (dirty || shownFor !== C.Store.currentId)) refresh();
      else if (detail.panel === 'python' && detail.open) window.requestAnimationFrame(function () { mark(true); });
    });
    C.Bus.on('editor:selection', function (detail) {
      // Blockly lets go of a block when the focus moves elsewhere, such as to this panel on a phone.
      // The line stays marked then. A click on the empty workspace still takes the mark away.
      const focus = document.activeElement;
      if (detail.blockId === null && focus && focus !== document.body && !focus.closest('#workspace')) return;
      selected = detail.blockId;
      if (!waiting) mark(true);
    });
    C.Bus.on('run:block', function (detail) {
      ran = detail.blockId;
      if (!waiting) mark(true);
    });
    const clear = function () { ran = null; mark(false); };
    C.Bus.on('run:start', clear);
    C.Bus.on('run:state', function (detail) {
      if (detail.state === 'idle' || (detail.state === 'running' && !C.Player.slow)) clear();
    });
    refresh();
  }

  C.PythonPanel = { init: init };
})(globalThis.Clackety = globalThis.Clackety || {});
