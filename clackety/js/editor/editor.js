// js/editor/editor.js
// C.Editor: the Blockly workspace. The Store is the truth; the workspace holds one sprite
// at a time. Blockly sends its events a frame late, so nothing here applies an event to the Store: events
// only say "look again", and save() reads the whole workspace as it is now.
(function (C) {
  'use strict';

  const START_SCALE = 0.9;
  const $ = function (id) { return document.getElementById(id); };

  let ws = null;
  let loadedId = null;        // the sprite whose blocks are in the workspace
  let baseline = '';          // the workspace as last written or loaded, to skip writes that change nothing
  let known = new Map();      // name id -> {name, type}: the workspace's names at the last look
  const memory = new Map();   // name id -> the Store entry it had, so that undo and redo can bring it back
  const scrolls = new Map();  // sprite id -> {x, y}
  const flags = new Map();    // block id -> message
  let marked = null;          // {id, spriteId} of the highlighted block
  let allowedTypes = null;
  let syncing = false;
  let saveWaiting = false;
  let needPlace = false;
  let selected = null;

  // ---------- names (variables, lists, messages) ----------

  const typeOfKind = function (kind) { return kind === 'variable' ? '' : kind; };
  const kindOfType = function (type) { return type === '' ? 'variable' : type; };
  const same = function (a, b) { return a.toLowerCase() === b.toLowerCase(); };

  function snapshot() {
    return new Map(ws.getVariableMap().getAllVariables().map(function (v) {
      return [v.getId(), { name: v.getName(), type: v.getType() }];
    }));
  }

  function quietly(fn) {
    Blockly.Events.disable();
    try {
      return fn();
    } finally {
      Blockly.Events.enable();
    }
  }

  // A block that came from another sprite (paste) points at that sprite's own name: give it one here.
  function rehome(id, info) {
    const kind = kindOfType(info.type);
    let entry = C.Store.names({ kind: kind, spriteId: loadedId }).find(function (n) { return same(n.name, info.name); });
    if (!entry) entry = C.Store.addName({ name: info.name, kind: kind, scope: loadedId });
    if (!entry || entry.error) return;
    quietly(function () {
      const map = ws.getVariableMap();
      const old = map.getVariableById(id);
      map.renameVariable(old, info.name + '\u0001');
      if (!map.getVariableById(entry.id)) map.createVariable(entry.name, info.type, entry.id);
      ws.getAllBlocks(false).forEach(function (block) {
        block.inputList.forEach(function (input) {
          input.fieldRow.forEach(function (field) {
            if (field.getVariable && field.getValue() === id) field.setValue(entry.id);
          });
        });
      });
      map.deleteVariable(old);
    });
  }

  // Copies what has happened to the workspace's names into the Store.
  function syncNames() {
    if (!loadedId || syncing) return;
    syncing = true;
    try {
      const now = snapshot();
      known.forEach(function (info, id) {
        if (now.has(id)) return;
        const entry = C.Store.name(id);
        if (!entry) return;
        memory.set(id, C.util.clone(entry));
        C.Store.deleteName(id);
      });
      now.forEach(function (info, id) {
        const entry = C.Store.name(id);
        if (known.has(id)) {
          if (entry && known.get(id).name !== info.name) C.Store.renameName(id, info.name);
          return;
        }
        if (entry) {
          if (entry.scope !== null && entry.scope !== loadedId) rehome(id, info);
          return;
        }
        const old = memory.get(id);
        const made = C.Store.addName({ id: id, name: info.name, kind: kindOfType(info.type), scope: old ? old.scope : null });
        if (made.error) rehome(id, info);
        else if (old && old.kind !== 'message') C.Store.updateName(id, { show: old.show, value: old.value });
      });
      known = snapshot();
    } finally {
      syncing = false;
    }
  }

  // The other way round, for names changed by something that is not the editor.
  function namesFromStore() {
    if (!loadedId || syncing) return;
    syncNames();
    quietly(function () {
      const map = ws.getVariableMap();
      const visible = C.Store.names({ spriteId: loadedId });
      const ids = new Set(visible.map(function (n) { return n.id; }));
      map.getAllVariables().slice().forEach(function (v) {
        if (!ids.has(v.getId()) && !Blockly.Variables.getVariableUsesById(ws, v.getId()).length) map.deleteVariable(v);
      });
      visible.forEach(function (n) {
        const model = map.getVariableById(n.id);
        if (!model) map.createVariable(n.name, typeOfKind(n.kind), n.id);
        else if (model.getName() !== n.name) map.renameVariable(model, n.name);
      });
    });
    known = snapshot();
  }

  // ---------- load and save ----------

  function serialise() {
    const state = Blockly.serialization.workspaces.save(ws);
    return {
      blocks: state.blocks || { languageVersion: 0, blocks: [] },
      comments: state.workspaceComments || []
    };
  }

  function save() {
    if (!ws || !loadedId || !C.Store.sprite(loadedId)) return;
    if (C.MyBlocks && C.MyBlocks.fix) C.MyBlocks.fix();
    syncNames();
    const data = serialise();
    const text = C.util.toJson(data);
    if (text === baseline) return;
    baseline = text;
    C.Store.setBlocks(loadedId, data, { source: 'editor' });
  }

  function saveSoon() {
    if (saveWaiting) return;
    saveWaiting = true;
    queueMicrotask(function () {
      saveWaiting = false;
      save();
    });
  }

  function visibleSize() { return $('workspace').clientWidth > 0; }

  // Shows the sprite's blocks where they were left, or with the first one near the top left corner.
  function place() {
    needPlace = !visibleSize();
    if (needPlace) return;
    const was = scrolls.get(loadedId);
    if (was) {
      ws.scroll(was.x, was.y);
      return;
    }
    if (!ws.getTopBlocks(false).length) {
      ws.scroll(0, 0);
      return;
    }
    const box = ws.getBlocksBoundingBox();
    ws.scroll(24 - box.left * ws.scale, 24 - box.top * ws.scale);
  }

  function load(id) {
    const target = C.Store.sprite(id);
    ws.hideChaff();
    if (loadedId) scrolls.set(loadedId, { x: ws.scrollX, y: ws.scrollY });
    loadedId = null;
    selected = null;
    if (!target) return;
    const state = {
      variables: C.Store.names({ spriteId: id }).map(function (n) {
        return { name: n.name, id: n.id, type: typeOfKind(n.kind) };
      })
    };
    if (target.blocks && target.blocks.blocks && target.blocks.blocks.length) state.blocks = C.util.clone(target.blocks);
    if (target.comments && target.comments.length) state.workspaceComments = C.util.clone(target.comments);
    try {
      Blockly.serialization.workspaces.load(state, ws, { recordUndo: false });
    } catch (err) {
      // Nothing is written back, so the blocks in the project stay as they were.
      console.error(err);
      quietly(function () { ws.clear(); });
      C.Dialogs.toast('The blocks of ' + target.name + ' could not be shown.', { kind: 'error' });
      return;
    }
    loadedId = id;
    ws.clearUndo();
    known = snapshot();
    baseline = C.util.toJson(serialise());
    if (C.MyBlocks && C.MyBlocks.reset) C.MyBlocks.reset();
    if (C.Palette && C.Palette.refresh) C.Palette.refresh(true);
    place();
    applyMarks();
    buttons();
    C.Bus.emit('editor:selection', { blockId: null });
  }

  // ---------- events ----------

  function buttons() {
    $('btn-undo').disabled = !ws.getUndoStack().length;
    $('btn-redo').disabled = !ws.getRedoStack().length;
    $('btn-clear').disabled = !ws.getTopBlocks(false).length && !ws.getTopComments(false).length;
    $('btn-zoom-reset').textContent = Math.round(ws.scale / START_SCALE * 100) + '%';
  }

  function onEvent(event) {
    if (event.type === Blockly.Events.FINISHED_LOADING) {
      // Everything queued before this (the last sprite's late events too) is on the undo list by now.
      ws.clearUndo();
      buttons();
      return;
    }
    if (event.type === Blockly.Events.SELECTED) {
      selected = event.newElementId || null;
      C.Bus.emit('editor:selection', { blockId: selected && ws.getBlockById(selected) ? selected : null });
    }
    if (!event.isUiEvent) saveSoon();
    buttons();
  }

  // ---------- public actions ----------

  function undo(redo) {
    ws.hideChaff();
    ws.undo(redo);
    save();
    buttons();
  }

  function zoom(step) {
    ws.zoomCenter(step);
    buttons();
  }

  function zoomReset() {
    ws.zoomCenter(Math.log(START_SCALE / ws.scale) / Math.log(ws.options.zoomOptions.scaleSpeed));
    buttons();
  }

  function tidy() {
    ws.cleanUp();
    scrolls.delete(loadedId);
    place();
    save();
  }

  // Removes every block and note for the sprite on screen. One press of Undo brings them all back.
  async function clearAll() {
    const target = loadedId;
    const yes = await C.Dialogs.confirm({
      title: 'Clear all blocks?',
      message: 'This removes every block and note for the sprite you have chosen. Other sprites keep theirs. Undo brings them back.',
      ok: 'Clear blocks', danger: true
    });
    if (!yes || loadedId !== target) return;
    ws.hideChaff();
    // Not ws.clear(): that also deletes the variables, which all sprites share.
    Blockly.Events.setGroup(true);
    ws.getTopBlocks(false).forEach(function (block) { block.dispose(false); });
    ws.getTopComments(false).forEach(function (comment) { comment.dispose(); });
    Blockly.Events.setGroup(false);
    save();
    buttons();
  }

  // A comment on the chosen block, or a note on the workspace if no block is chosen.
  function addComment() {
    const block = selected && ws.getBlockById(selected);
    if (block && !block.isShadow()) {
      if (block.getCommentText() === null) block.setCommentText('');
      const icon = block.getIcon(Blockly.icons.IconType.COMMENT);
      if (icon) icon.setBubbleVisible(true);
    } else {
      const view = ws.getMetricsManager().getViewMetrics(true);
      const comment = ws.newComment();
      comment.moveTo(new Blockly.utils.Coordinate(
        Math.round(view.left + Math.max(10, view.width / 2 - 100)), Math.round(view.top + 30 + 14 * (ws.getTopComments().length % 6))));
    }
    save();
  }

  function holds(sprite, blockId) {
    const todo = ((sprite.blocks && sprite.blocks.blocks) || []).slice();
    while (todo.length) {
      const block = todo.pop();
      if (block.id === blockId) return true;
      Object.keys(block.inputs || {}).forEach(function (key) {
        if (block.inputs[key].block) todo.push(block.inputs[key].block);
        if (block.inputs[key].shadow) todo.push(block.inputs[key].shadow);
      });
      if (block.next && block.next.block) todo.push(block.next.block);
    }
    return false;
  }

  function selectBlock(blockId) {
    save();
    if (!ws.getBlockById(blockId)) {
      const owner = C.Store.getProject().sprites.find(function (s) { return holds(s, blockId); });
      if (!owner) return false;
      C.Store.select(owner.id);
    }
    const block = ws.getBlockById(blockId);
    if (!block) return false;
    Blockly.common.setSelected(block);
    selected = blockId;
    ws.centerOnBlock(blockId);
    return true;
  }

  // ---------- highlight and flags ----------

  function showFlag(block, message) {
    quietly(function () {
      block.setWarningText(message || null);
      Blockly.utils.dom[message ? 'addClass' : 'removeClass'](block.getSvgRoot(), 'clFlagged');
    });
  }

  function applyMarks() {
    ws.highlightBlock(marked && ws.getBlockById(marked.id) ? marked.id : null);
    flags.forEach(function (message, id) {
      const block = ws.getBlockById(id);
      if (block) showFlag(block, message);
    });
  }

  function highlight(blockId, opts) {
    marked = blockId ? { id: blockId, spriteId: (opts && opts.spriteId) || loadedId } : null;
    if (!ws) return;
    ws.highlightBlock(marked && marked.spriteId === loadedId && ws.getBlockById(blockId) ? blockId : null);
  }

  function flagBlock(blockId, message) {
    if (message) flags.set(blockId, String(message));
    else flags.delete(blockId);
    const block = ws && ws.getBlockById(blockId);
    if (block) showFlag(block, message);
  }

  function clearMarks() {
    highlight(null);
    Array.from(flags.keys()).forEach(function (id) { flagBlock(id, null); });
  }

  // ---------- size, theme, outside changes ----------

  function resize() {
    if (!ws || !visibleSize()) return;
    Blockly.svgResize(ws);
    if (needPlace) place();
  }

  function theme() {
    const name = 'clackety-' + (C.Theme && C.Theme.mode === 'dark' ? 'dark' : 'light');
    return Blockly.registry.getObject(Blockly.registry.Type.THEME, name);
  }

  // Sprite and costume names are shown on pick fields: draw them again after a rename.
  function relabel() {
    quietly(function () {
      ws.getAllBlocks(false).forEach(function (block) {
        block.inputList.forEach(function (input) {
          input.fieldRow.forEach(function (field) {
            if (field.pick_ === undefined) return;
            field.doValueUpdate_(field.getValue());
            field.forceRerender();
          });
        });
      });
    });
  }

  function changed(detail) {
    if (detail.source === 'editor' || !loadedId) return;
    if (detail.what === 'blocks') {
      if (detail.spriteId === loadedId) {
        const id = loadedId;
        loadedId = null;
        load(id);
      }
    } else if (detail.what === 'names') {
      namesFromStore();
    } else if (detail.what !== 'title') {
      relabel();
    }
  }

  function init() {
    if (!window.Blockly || ws) return;
    C.Blocks.installAll(Blockly);
    Blockly.ContextMenuItems.registerCommentOptions();
    C.BlockMenu.install(Blockly);
    // Flyout buttons tall enough for a finger.
    Blockly.FlyoutButton.TEXT_MARGIN_X = 14;
    Blockly.FlyoutButton.TEXT_MARGIN_Y = 20;
    ws = Blockly.inject($('workspace'), {
      renderer: 'clackety',
      plugins: { connectionChecker: C.BlockLimits.makeChecker(Blockly) },
      theme: theme(),
      toolbox: { kind: 'flyoutToolbox', contents: [] },
      media: 'vendor/blockly/media/',
      comments: true, collapse: false, disable: false, sounds: false, trashcan: true,
      zoom: { controls: false, wheel: true, pinch: true, startScale: START_SCALE, minScale: 0.4, maxScale: 2 },
      move: { scrollbars: true, drag: true, wheel: true }
    });
    ws.addChangeListener(onEvent);
    // A block dragged out of the palette is made at 0, 0 and then put under the pointer. Blockly measures the
    // workspace in between, which made every other block jump up to 36 pixels as the drag began, so the
    // block missed the one it was aimed at. No measuring until the drag ends: Blockly turns it on again then.
    const newBlock = ws.newBlock;
    ws.newBlock = function () {
      if (Blockly.Gesture.inProgress()) ws.setResizesEnabled(false);
      return newBlock.apply(ws, arguments);
    };

    const tools = {
      'btn-undo': function () { undo(false); },
      'btn-redo': function () { undo(true); },
      'btn-zoom-out': function () { zoom(-1); },
      'btn-zoom-reset': zoomReset,
      'btn-zoom-in': function () { zoom(1); },
      'btn-tidy': tidy,
      'btn-comment': addComment,
      'btn-clear': clearAll
    };
    Object.keys(tools).forEach(function (id) {
      // Keeps the chosen block chosen while the button is pressed.
      $(id).addEventListener('pointerdown', function (event) { event.preventDefault(); });
      $(id).addEventListener('click', tools[id]);
    });
    buttons();

    C.Bus.on('project:loaded', function () {
      loadedId = null;
      baseline = '';
      memory.clear();
      scrolls.clear();
      flags.clear();
      marked = null;
    });
    C.Bus.on('sprite:selected', function (detail) {
      if (detail.spriteId === loadedId) return;
      save();
      load(detail.spriteId);
    });
    C.Bus.on('project:changed', changed);
    C.Bus.on('ui:theme', function () { ws.setTheme(theme()); });
    C.Bus.on('ui:resize', resize);
    C.Bus.on('ui:view', function (detail) {
      if (detail.view === 'blocks') window.requestAnimationFrame(resize);
      else ws.hideChaff();
    });
    C.Bus.on('run:start', clearMarks);
    C.Bus.on('run:end', function () { highlight(null); });
  }

  C.Editor = {
    init: init,
    get ws() { return ws; },
    get loadedId() { return loadedId; },
    loadSprite: function (id) {
      save();
      loadedId = null;
      load(id);
    },
    save: save,
    undo: function () { undo(false); },
    redo: function () { undo(true); },
    zoomIn: function () { zoom(1); },
    zoomOut: function () { zoom(-1); },
    zoomReset: zoomReset,
    tidy: tidy,
    addComment: addComment,
    selectBlock: selectBlock,
    highlight: highlight,
    flagBlock: flagBlock,
    resize: resize,
    setAllowed: function (types) {
      allowedTypes = types ? types.slice() : null;
      if (C.Palette && C.Palette.refresh) C.Palette.refresh(true);
    },
    get allowed() { return allowedTypes ? allowedTypes.slice() : null; }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
