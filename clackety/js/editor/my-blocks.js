// js/editor/my-blocks.js
// C.MyBlocks: make and change the learner's own blocks. The my_define block in a sprite's
// workspace is the only record of a definition. A change rewrites the saved form of each stack that uses
// it and loads the stack again in one undo group, so that undo puts back exactly what was there.
(function (C) {
  'use strict';

  const MAX_PARAMS = 6;
  const NAME_MAX = 24;
  const TYPES = [['number', 'Number'], ['text', 'Text'], ['true-false', 'True or false']];
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  let ws = null;
  let known = new Map();   // definition id -> id of its define block, at the last look
  let deleteGroup = '';
  let waiting = false;
  let asking = false;

  const stateOf = function (block) { return block.saveExtraState(); };

  function definitions() {
    return ws ? ws.getBlocksByType('my_define', false).filter(function (b) { return !b.isInsertionMarker(); }) : [];
  }

  function list(spriteId) {
    let found;
    if (ws && (spriteId === undefined || spriteId === C.Editor.loadedId)) {
      found = definitions().map(function (b) { return Object.assign(stateOf(b), { blockId: b.id }); });
    } else {
      const sprite = C.Store.sprite(spriteId);
      found = ((sprite && sprite.blocks.blocks) || []).filter(function (b) { return b.type === 'my_define'; })
        .map(function (b) { return Object.assign(C.util.clone(b.extraState), { blockId: b.id }); });
    }
    return found.sort(function (a, b) { return a.name.localeCompare(b.name); });
  }

  // ---------- rewriting stacks ----------

  const isBoolean = function (node) {
    const spec = C.Blocks.get(node.type);
    return node.type === 'my_arg_bool' || (!!spec && spec.shape === 'boolean');
  };

  function slotIsBoolean(node, input) {
    if (node.type === 'my_call') {
      return node.extraState.params.some(function (p) { return 'P_' + p.id === input && p.type === 'true-false'; });
    }
    const spec = C.Blocks.get(node.type);
    return !!(spec && spec.args[input] && spec.args[input].kind === 'bool');
  }

  function callInputs(node, def, loose) {
    const old = node.inputs || {};
    const inputs = {};
    def.params.forEach(function (p) {
      const key = 'P_' + p.id;
      const was = old[key] || {};
      const input = {};
      if (p.type !== 'true-false') {
        const type = p.type === 'number' ? 'cl_number' : 'cl_text';
        input.shadow = was.shadow && was.shadow.type === type ? was.shadow
          : { type: type, fields: p.type === 'number' ? { NUM: 0 } : { TEXT: '' } };
      }
      if (was.block) input.block = was.block;
      inputs[key] = input;
      delete old[key];
    });
    // Blocks that were in a slot that has gone are left loose on the workspace.
    Object.keys(old).forEach(function (key) {
      if (old[key].block) loose.push(old[key].block);
    });
    node.inputs = inputs;
  }

  // Changes every use of definition oldId in this saved block. Returns null to remove the block.
  function apply(node, oldId, def, loose) {
    const extra = node.extraState;
    if ((node.type === 'my_arg' || node.type === 'my_arg_bool') && extra.defId === oldId) {
      const param = def.params.find(function (p) { return p.id === extra.id; });
      if (!param) return null;
      node.type = param.type === 'true-false' ? 'my_arg_bool' : 'my_arg';
      node.extraState = { defId: def.id, id: param.id, name: param.name };
    } else if ((node.type === 'my_define' || node.type === 'my_call') && extra.id === oldId) {
      node.extraState = C.util.clone(def);
      if (node.type === 'my_call') {
        delete node.extraState.warp;   // only the define block records it
        callInputs(node, def, loose);
      }
    }
    Object.keys(node.inputs || {}).forEach(function (key) {
      const input = node.inputs[key];
      if (!input.block) return;
      const child = apply(input.block, oldId, def, loose);
      if (!child) delete input.block;
      else if (slotIsBoolean(node, key) && !isBoolean(child)) {
        loose.push(child);
        delete input.block;
      }
    });
    if (node.next && node.next.block) {
      const next = apply(node.next.block, oldId, def, loose);
      if (!next) delete node.next;
    }
    return node;
  }

  // Loads changed copies of the given stacks in place of the old ones.
  function rewrite(tops, oldId, def) {
    const api = Blockly.serialization.blocks;
    tops.forEach(function (top) {
      const state = api.save(top, { addCoordinates: true, addNextBlocks: true });
      const before = C.util.toJson(state);
      const loose = [];
      const after = apply(state, oldId, def, loose);
      if (after && !loose.length && C.util.toJson(after) === before) return;
      const at = top.getRelativeToSurfaceXY();
      top.dispose(false);
      if (after) api.append(after, ws, { recordUndo: true });
      loose.forEach(function (node, i) {
        node.x = Math.round(at.x + 220);
        node.y = Math.round(at.y + 50 * (i + 1));
        api.append(node, ws, { recordUndo: true });
      });
    });
  }

  function uniqueBlockName(wanted, taken) {
    const lower = taken.map(function (n) { return n.toLowerCase(); });
    if (lower.indexOf(wanted.toLowerCase()) < 0) return wanted;
    const base = wanted.replace(/ \d+$/, '');
    for (let n = 2; ; n++) {
      const tail = ' ' + n;
      const name = base.slice(0, NAME_MAX - tail.length) + tail;
      if (lower.indexOf(name.toLowerCase()) < 0) return name;
    }
  }

  // A copied or pasted define block gets its own id and name.
  function fix() {
    if (!ws || ws.isDragging()) return;
    const all = definitions();
    if (all.length < 2) return;
    const original = function (b) { return known.get(stateOf(b).id) === b.id; };
    all.sort(function (a, b) { return Number(original(b)) - Number(original(a)); });
    const ids = [];
    const names = [];
    all.forEach(function (block) {
      const def = stateOf(block);
      const oldId = def.id;
      const clash = ids.indexOf(def.id) >= 0 || names.some(function (n) { return n.toLowerCase() === def.name.toLowerCase(); });
      if (clash) {
        if (ids.indexOf(def.id) >= 0) def.id = C.util.uid('p');
        def.name = uniqueBlockName(def.name, names);
        Blockly.Events.disable();
        try {
          rewrite([block], oldId, def);
        } finally {
          Blockly.Events.enable();
        }
      }
      ids.push(def.id);
      names.push(def.name);
    });
  }

  function remember() {
    known = new Map(definitions().map(function (b) { return [stateOf(b).id, b.id]; }));
  }

  // ---------- deleting a definition ----------

  const usersOf = function (defId) {
    return ws.getAllBlocks(false).filter(function (b) {
      if (b.isInsertionMarker()) return false;
      if (b.type === 'my_call') return stateOf(b).id === defId;
      return (b.type === 'my_arg' || b.type === 'my_arg_bool') && stateOf(b).defId === defId;
    });
  };

  function disposeUsers(defId, group) {
    Blockly.Events.setGroup(group || true);
    usersOf(defId).forEach(function (b) {
      if (!b.disposed) b.dispose(true);
    });
    Blockly.Events.setGroup(false);
  }

  function check(names) {
    waiting = false;
    if (!C.Editor.loadedId || asking) return;
    if (ws.isDragging()) return;
    fix();
    const before = known;
    const oldNames = names;
    remember();
    const sprite = C.Editor.loadedId;
    before.forEach(function (blockId, defId) {
      if (known.has(defId)) return;
      const calls = usersOf(defId).filter(function (b) { return b.type === 'my_call'; });
      const group = deleteGroup;
      if (!calls.length) {
        if (usersOf(defId).length) disposeUsers(defId, group);
        return;
      }
      const name = (oldNames && oldNames.get(defId)) || stateOf(calls[0]).name;
      asking = true;
      C.Dialogs.confirm({
        title: 'Delete the block “' + name + '”?',
        message: 'Your scripts use it ' + (calls.length === 1 ? 'once' : calls.length + ' times') +
          '. Deleting it takes those blocks out too.',
        ok: 'Delete them all', cancel: 'Keep it', danger: true
      }).then(function (yes) {
        asking = false;
        if (C.Editor.loadedId !== sprite) return;
        if (yes) disposeUsers(defId, group);
        else C.Editor.undo();
        remember();
        C.Editor.save();
        C.Palette.refresh();
      });
    });
    C.Editor.save();
  }

  // ---------- the dialog ----------

  // Resolves to {name, params} or null.
  function ask(title, start, taken) {
    const name = el('input', { type: 'text', id: 'mb-name', maxlength: String(NAME_MAX), autocomplete: 'off', autofocus: true });
    name.value = start.name;
    const rows = el('div', { class: 'mb-params' });
    const error = el('p', { class: 'cl-error', role: 'alert' });
    const add = el('button', { type: 'button', class: 'key mb-add', text: 'Add a parameter' });
    const count = function () { add.disabled = rows.children.length >= MAX_PARAMS; };

    function row(param) {
      const input = el('input', { type: 'text', maxlength: String(NAME_MAX), 'aria-label': 'Parameter name', autocomplete: 'off' });
      input.value = param.name;
      const select = el('select', { 'aria-label': 'Parameter type' }, TYPES.map(function (t) {
        return el('option', { value: t[0], text: t[1] });
      }));
      select.value = param.type;
      const drop = el('button', { type: 'button', class: 'key key-icon', 'aria-label': 'Remove this parameter', title: 'Remove' },
        [C.Icons.get('trash')]);
      const line = el('div', { class: 'mb-param', 'data-param-id': param.id }, [input, select, drop]);
      drop.addEventListener('click', function () {
        line.remove();
        count();
        add.focus();
      });
      rows.appendChild(line);
      count();
      return input;
    }
    start.params.forEach(row);
    add.addEventListener('click', function () {
      row({ id: C.util.uid('q'), name: '', type: 'number' }).focus();
    });

    const warp = el('input', { type: 'checkbox', id: 'mb-warp' });
    warp.checked = !!start.warp;
    const warpRow = el('label', { class: 'check' }, [warp, el('span', { text: 'Run without redrawing (all at once)' })]);
    const cancel = el('button', { type: 'button', class: 'key', text: 'Cancel' });
    const ok = el('button', { type: 'submit', class: 'key key-primary', text: 'OK' });
    const form = el('form', { novalidate: true }, [
      el('label', { for: 'mb-name', text: 'Name of the block' }), name,
      el('p', { class: 'hint-text', text: 'Parameters are values you give the block each time you use it.' }),
      rows, add, warpRow, error, el('div', { class: 'cl-dialog-foot' }, [cancel, ok])
    ]);
    const dialog = C.Dialogs.open({ title: title, body: form, className: 'myblocks-dialog' });
    let result = null;
    cancel.addEventListener('click', function () { dialog.close(); });
    form.addEventListener('input', function () { error.textContent = ''; });
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const blockName = name.value.trim();
      const params = Array.from(rows.children).map(function (line) {
        return { id: line.dataset.paramId, name: line.querySelector('input').value.trim(), type: line.querySelector('select').value };
      });
      const lower = params.map(function (p) { return p.name.toLowerCase(); });
      let wrong = null;
      if (!blockName) wrong = 'Type a name for the block.';
      else if (taken.some(function (n) { return n.toLowerCase() === blockName.toLowerCase(); })) {
        wrong = 'There is already a block called “' + blockName + '”.';
      } else if (lower.indexOf('') >= 0) wrong = 'Give every parameter a name, or remove it.';
      else if (new Set(lower).size !== lower.length) wrong = 'Two parameters have the same name.';
      if (wrong) {
        error.textContent = wrong;
        return;
      }
      result = { name: blockName, params: params };
      if (warp.checked) result.warp = true;
      dialog.close();
    });
    return dialog.closed.then(function () { return result; });
  }

  // A clear place for a new definition: the top of what can be seen, or below the blocks that are there.
  function freeSpot() {
    const view = ws.getMetricsManager().getViewMetrics(true);
    const x = Math.round(view.left + 30);
    let y = Math.round(view.top + 30);
    ws.getTopBlocks(false).map(function (b) { return b.getBoundingRectangle(); })
      .sort(function (a, b) { return a.top - b.top; })
      .forEach(function (box) {
        if (y + 90 > box.top && y < box.bottom + 24 && x + 200 > box.left && x < box.right) y = Math.round(box.bottom + 40);
      });
    return { x: x, y: y };
  }

  function create() {
    C.Editor.save();
    const taken = list().map(function (d) { return d.name; });
    return ask('Make a block', { name: '', params: [] }, taken).then(function (result) {
      if (!result) return null;
      const def = Object.assign({ id: C.util.uid('p') }, result);
      const spot = freeSpot();
      Blockly.Events.setGroup(true);
      const block = Blockly.serialization.blocks.append(
        { type: 'my_define', extraState: def, x: spot.x, y: spot.y }, ws, { recordUndo: true });
      Blockly.Events.setGroup(false);
      remember();
      C.Editor.save();
      C.Palette.refresh();
      return Object.assign(def, { blockId: block.id });
    });
  }

  function edit(defId) {
    C.Editor.save();
    const all = list();
    const def = all.find(function (d) { return d.id === defId; });
    if (!def) return Promise.resolve(null);
    const taken = all.filter(function (d) { return d.id !== defId; }).map(function (d) { return d.name; });
    return ask('Change ' + def.name, def, taken).then(function (result) {
      if (!result) return null;
      const next = Object.assign({ id: def.id }, result);
      Blockly.Events.setGroup(true);
      rewrite(ws.getTopBlocks(false), def.id, next);
      Blockly.Events.setGroup(false);
      remember();
      C.Editor.save();
      C.Palette.refresh();
      return next;
    });
  }

  function init() {
    ws = C.Editor && C.Editor.ws;
    if (!ws) return;
    let names = null;
    ws.addChangeListener(function (event) {
      if (event.type === Blockly.Events.FINISHED_LOADING || event.isUiEvent && event.type !== Blockly.Events.BLOCK_DRAG) return;
      if (event.type === Blockly.Events.BLOCK_DELETE && event.recordUndo) {
        // Taking the calls out in the same group lets one undo bring everything back.
        if (!event.group) event.group = Blockly.utils.idGenerator.genUid();
        deleteGroup = event.group;
        const json = event.oldJson;
        if (json && json.type === 'my_define') {
          names = names || new Map();
          names.set(json.extraState.id, json.extraState.name);
        }
      }
      if (waiting) return;
      waiting = true;
      queueMicrotask(function () {
        check(names);
      });
    });
  }

  C.MyBlocks = {
    init: init,
    create: create,
    edit: edit,
    list: list,
    fix: fix,
    reset: function () {
      deleteGroup = '';
      remember();
    }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
