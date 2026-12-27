// js/editor/palette.js
// C.Palette: our own category tabs, and what each one puts in Blockly's flyout.
(function (C) {
  'use strict';

  const $ = function (id) { return document.getElementById(id); };
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  let current = 'events';
  let open = true;
  let shownKey = '';
  let waiting = false;
  let force = false;
  let wasPhone = false;
  let swiped = false;       // the last touch on the workspace moved: it scrolled, and pressed nothing

  const ws = function () { return C.Editor && C.Editor.ws; };
  const isPhone = function () { return !!(C.Shell && C.Shell.isPhone()); };
  // Phones and medium screens: there is not room to keep the palette open all the time.
  const isNarrow = function () { return isPhone() || window.matchMedia('(max-width: 1023.98px)').matches; };

  function allowed(type) {
    const list = C.Editor.allowed;
    return !list || list.indexOf(type) >= 0;
  }

  function onStage() {
    const target = C.Store.current();
    return !!target && target.kind === 'stage';
  }

  const label = function (text) { return { kind: 'label', text: text }; };

  function button(text, key, fn) {
    // Put off until the flyout has finished handling the press, as fn may rebuild it.
    ws().registerButtonCallback(key, function () { setTimeout(function () { if (!swiped) fn(); }, 0); });
    return { kind: 'button', text: text, callbackKey: key };
  }

  // A palette block whose name fields point at the first suitable name.
  function block(type, names) {
    return C.Blocks.paletteState(type, { names: names || {} });
  }

  function makeButton(kind) {
    return button('Make a ' + kind, 'make-' + kind, function () { C.Names.create(kind); });
  }

  function manageButton(kind) {
    return button('Change or delete ' + kind + 's', 'manage-' + kind, function () { C.Names.manage(kind); });
  }

  function visibleNames(kind) {
    return C.Store.names({ kind: kind, spriteId: C.Store.currentId });
  }

  function plainBlocks(cat) {
    return C.Blocks.byCategory(cat).filter(function (spec) {
      return allowed(spec.type) && !(onStage() && !spec.stage);
    });
  }

  function eventsContents() {
    const specs = plainBlocks('events');
    const messages = visibleNames('message');
    const out = [];
    if (specs.some(function (s) { return s.args.MESSAGE; })) {
      out.push(makeButton('message'), manageButton('message'));
    }
    specs.forEach(function (s) { out.push(block(s.type, { MESSAGE: messages[0] })); });
    return out;
  }

  function controlContents() {
    const variables = visibleNames('variable');
    return plainBlocks('control').map(function (s) {
      if (s.type === 'ct_count' && !variables.length) return makeButton('variable');
      return block(s.type, { VAR: variables[0] });
    });
  }

  function dataContents() {
    const out = [];
    [['variable', 'va_', 'Variables', 'VAR'], ['list', 'li_', 'Lists', 'LIST']].forEach(function (row) {
      const specs = plainBlocks('data').filter(function (s) { return s.type.indexOf(row[1]) === 0; });
      if (!specs.length) return;
      const names = visibleNames(row[0]);
      out.push(label(row[2]), makeButton(row[0]));
      if (!names.length) return;
      out.push(manageButton(row[0]));
      specs.forEach(function (s) {
        const getter = s.type === 'va_get' || s.type === 'li_get';
        (getter ? names : names.slice(0, 1)).forEach(function (name) {
          const fields = {};
          fields[row[3]] = name;
          out.push(block(s.type, fields));
        });
      });
    });
    return out;
  }

  function myBlocksContents() {
    const out = [];
    if (allowed('my_define')) out.push(button('Make a block', 'make-block', function () { C.MyBlocks.create(); }));
    C.MyBlocks.list().forEach(function (def) {
      if (allowed('my_call')) {
        out.push({ kind: 'block', type: 'my_call', extraState: { id: def.id, name: def.name, params: def.params } });
      }
      def.params.forEach(function (p) {
        const type = p.type === 'true-false' ? 'my_arg_bool' : 'my_arg';
        if (allowed(type) || allowed('my_define')) {
          out.push({ kind: 'block', type: type, extraState: { defId: def.id, id: p.id, name: p.name } });
        }
      });
      if (allowed('my_define')) {
        out.push(button('Change ' + def.name, 'edit-' + def.id, function () { C.MyBlocks.edit(def.id); }));
      }
    });
    return out;
  }

  function contents(cat) {
    let out;
    if (cat === 'events') out = eventsContents();
    else if (cat === 'control') out = controlContents();
    else if (cat === 'data') out = dataContents();
    else if (cat === 'myblocks') out = myBlocksContents();
    else out = plainBlocks(cat).map(function (s) { return block(s.type); });
    if (onStage() && (cat === 'motion' || cat === 'pen')) {
      // Flyout labels do not wrap, so the sentence is split.
      out = [label('The stage cannot move.'), label('Pick a sprite to see'),
        label((cat === 'motion' ? 'Motion' : 'Pen') + ' blocks.')];
    }
    return out;
  }

  // A tab is hidden when a challenge allows none of its blocks.
  function categories() {
    return C.Blocks.categories.filter(function (cat) {
      return C.Blocks.byCategory(cat.id).some(function (s) { return allowed(s.type); });
    });
  }

  function drawTabs() {
    const list = categories();
    if (!list.some(function (c) { return c.id === current; })) current = list.length ? list[0].id : 'events';
    const visible = new Set(list.map(function (c) { return c.id; }));
    $('category-tabs').querySelectorAll('.cat-tab').forEach(function (tab) {
      const id = tab.dataset.cat;
      const chosen = id === current;
      tab.hidden = !visible.has(id);
      tab.setAttribute('aria-selected', String(chosen));
      tab.setAttribute('aria-expanded', String(chosen && open));
      tab.tabIndex = chosen ? 0 : -1;
    });
  }

  function applyOpen() {
    const flyout = ws().getFlyout();
    if (!flyout) return;
    flyout.setVisible(open);
    if (open) flyout.reflow();
    C.Editor.resize();
  }

  // Rebuilds the flyout only when what it shows has changed, so that its scroll place is kept.
  function update() {
    waiting = false;
    if (!ws() || !C.Store.getProject() || !C.Editor.loadedId) return;
    if (ws().isDragging()) {
      // Changing the flyout would upset the block being dragged.
      setTimeout(function () { refresh(force); }, 150);
      return;
    }
    drawTabs();
    const items = contents(current);
    const key = JSON.stringify([current, C.Editor.loadedId, items, C.Store.names({}),
      C.Store.getProject().sprites.map(function (s) {
        return [s.id, s.name, s.costumes.map(function (c) { return c.name; })];
      })]);
    if (key !== shownKey || force) {
      shownKey = key;
      force = false;
      ws().updateToolbox({ kind: 'flyoutToolbox', contents: items });
      applyOpen();
    }
  }

  function refresh(now) {
    if (now) {
      force = true;
      update();
    } else if (!waiting) {
      waiting = true;
      queueMicrotask(update);
    }
  }

  function show(cat) {
    if (!C.Blocks.categories.some(function (c) { return c.id === cat; })) return;
    const other = cat !== current;
    current = cat;
    drawTabs();
    refresh(true);
    if (other && ws() && ws().getFlyout()) ws().getFlyout().scrollToStart();
  }

  function setOpen(on) {
    open = !!on;
    if (!ws()) return;
    drawTabs();
    applyOpen();
  }

  function choose(cat) {
    if (isNarrow() && cat === current && open) {
      setOpen(false);
      return;
    }
    open = true;
    show(cat);
  }

  function build() {
    const holder = $('category-tabs');
    holder.textContent = '';
    C.Blocks.categories.forEach(function (cat) {
      const chip = el('span', { class: 'cat-chip', 'aria-hidden': 'true' }, [C.Icons.get(cat.icon)]);
      const tab = el('button', { type: 'button', role: 'tab', class: 'cat-tab', 'data-cat': cat.id,
        'aria-controls': 'workspace' }, [chip, el('span', { class: 'cat-name', text: cat.name })]);
      tab.addEventListener('click', function () {
        choose(cat.id);
        tab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
      });
      holder.appendChild(tab);
    });
    holder.addEventListener('keydown', function (event) {
      const tabs = Array.from(holder.querySelectorAll('.cat-tab')).filter(function (t) { return !t.hidden; });
      const at = tabs.indexOf(event.target);
      if (at < 0) return;
      let next;
      if (event.key === 'ArrowRight') next = (at + 1) % tabs.length;
      else if (event.key === 'ArrowLeft') next = (at + tabs.length - 1) % tabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = tabs.length - 1;
      else return;
      event.preventDefault();
      open = true;
      show(tabs[next].dataset.cat);
      tabs[next].focus();
    });
  }

  function init() {
    if (!ws()) return;
    // On a phone the palette lies over the blocks and takes no room from them, open or shut. Elsewhere
    // it takes room only while it is open.
    const metrics = ws().getMetricsManager();
    const room = metrics.getFlyoutMetrics.bind(metrics);
    metrics.getFlyoutMetrics = function (own) {
      const size = room(own);
      if (isPhone() || !open) {
        size.width = 0;
        size.height = 0;
      }
      return size;
    };
    // A slightly smaller palette on medium screens leaves more room to build in.
    const flyout = ws().getFlyout();
    const finger = window.matchMedia('(pointer: coarse)');
    flyout.getFlyoutScale = function () {
      return ws().scale * (!isPhone() && isNarrow() && !finger.matches ? 0.8 : 1);
    };
    // A swipe that scrolls the palette may start on one of its buttons: that is not a press.
    let from = null;
    $('workspace').addEventListener('pointerdown', function (event) {
      from = [event.clientX, event.clientY];
      swiped = false;
    }, true);
    $('workspace').addEventListener('pointermove', function (event) {
      if (from && event.pointerType === 'touch' && Math.hypot(event.clientX - from[0], event.clientY - from[1]) > 12) swiped = true;
    }, true);
    build();
    wasPhone = isPhone();
    open = !wasPhone;
    drawTabs();

    ws().addChangeListener(function (event) {
      // On a phone the palette gets out of the way once a block has been taken from it (or made with
      // "Make a block"). Events come late, so the drag may be over by now.
      if (event.type === Blockly.Events.BLOCK_CREATE && event.recordUndo && isPhone() && open) {
        setOpen(false);
      }
    });
    C.Bus.on('project:changed', function () { refresh(); });
    C.Bus.on('ui:resize', function () {
      if (isPhone() === wasPhone) return;
      wasPhone = isPhone();
      setOpen(!wasPhone);
    });
    C.Bus.on('ui:theme', function () { refresh(true); });
  }

  C.Palette = {
    init: init,
    show: show,
    get current() { return current; },
    get open() { return open; },
    refresh: refresh,
    setOpen: setOpen
  };
})(globalThis.Clackety = globalThis.Clackety || {});
