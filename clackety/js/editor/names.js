// js/editor/names.js
// Owner: task 9. C.Names: the dialogs that make, rename and delete variables, lists and messages.
// Changes are made in the workspace, so that undo knows them; C.Editor.save() copies them to the Store.
(function (C) {
  'use strict';

  const MAX = 24;
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };
  const typeOfKind = function (kind) { return kind === 'variable' ? '' : kind; };

  // The same rules as the Store, checked before anything is changed.
  function problem(text, kind, scope, exceptId) {
    const value = String(text).trim();
    if (!value) return 'Type a name first.';
    if (value.length > MAX) return 'Use a name of ' + MAX + ' characters or fewer.';
    const taken = C.Store.names({ kind: kind }).some(function (n) {
      return n.id !== exceptId && n.name.toLowerCase() === value.toLowerCase() &&
        (scope === null || n.scope === null || n.scope === scope);
    });
    return taken ? 'There is already a ' + kind + ' called “' + value + '”.' : null;
  }

  function create(kind) {
    C.Editor.save();
    const target = C.Store.current();
    const input = el('input', { type: 'text', id: 'nm-name', maxlength: String(MAX), autocomplete: 'off', autofocus: true });
    const error = el('p', { class: 'cl-error', role: 'alert' });
    const radio = function (value, text, checked) {
      const box = el('input', { type: 'radio', name: 'nm-scope', value: value });
      box.checked = checked;
      return el('label', { class: 'check' }, [box, el('span', { text: text })]);
    };
    const scopes = kind === 'message' ? null : el('fieldset', { class: 'nm-scope' }, [
      el('legend', { text: 'Who can use it?' }),
      radio('all', 'All sprites', true),
      radio('one', target.kind === 'stage' ? 'The stage only' : 'This sprite only (' + target.name + ')', false)
    ]);
    const cancel = el('button', { type: 'button', class: 'key', text: 'Cancel' });
    const ok = el('button', { type: 'submit', class: 'key key-primary', text: 'OK' });
    const form = el('form', { novalidate: true }, [
      el('label', { for: 'nm-name', text: 'Name of the ' + kind }), input, scopes || '', error,
      el('div', { class: 'cl-dialog-foot' }, [cancel, ok])
    ]);
    const dialog = C.Dialogs.open({ title: 'Make a ' + kind, body: form, className: 'names-dialog' });
    let made = null;
    cancel.addEventListener('click', function () { dialog.close(); });
    input.addEventListener('input', function () { error.textContent = ''; });
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const one = scopes && form.querySelector('input[value=one]').checked;
      const scope = one ? target.id : null;
      const wrong = problem(input.value, kind, scope);
      if (wrong) {
        error.textContent = wrong;
        input.focus();
        return;
      }
      const name = input.value.trim();
      // The Store takes it first, as it records whose it is; record() then makes it something undo can take back.
      made = C.Store.addName({ name: name, kind: kind, scope: scope, id: C.util.uid('n') });
      if (!made.error) {
        record(made);
        dialog.close();
      } else {
        error.textContent = made.error;
        made = null;
      }
    });
    return dialog.closed.then(function () { return made; });
  }

  // Puts the creation of a name on the undo list (the name is already in the workspace's map).
  function record(entry) {
    const map = C.Editor.ws.getVariableMap();
    let model = map.getVariableById(entry.id);
    if (!model) model = map.createVariable(entry.name, typeOfKind(entry.kind), entry.id);
    else Blockly.Events.fire(new (Blockly.Events.get(Blockly.Events.VAR_CREATE))(model));
    C.Editor.save();
    if (C.Palette.refresh) C.Palette.refresh();
  }

  function rename(entry) {
    return C.Dialogs.prompt({
      title: 'Rename ' + entry.name, label: 'New name', value: entry.name, max: MAX,
      validate: function (text) { return problem(text, entry.kind, entry.scope, entry.id); }
    }).then(function (text) {
      if (text === null) return;
      const map = C.Editor.ws.getVariableMap();
      const model = map.getVariableById(entry.id);
      if (model && model.getName() !== text.trim()) map.renameVariable(model, text.trim());
      C.Editor.save();
    });
  }

  function remove(entry) {
    C.Editor.save();
    const uses = C.Store.usesOfName(entry.id);
    if (uses.length) {
      const who = uses.map(function (u) { return u.spriteName; });
      const list = who.length < 2 ? who[0] : who.slice(0, -1).join(', ') + ' and ' + who[who.length - 1];
      return C.Dialogs.alert('Blocks in ' + list + ' still use ' + entry.name + '. Take those blocks out first.',
        'Can’t delete ' + entry.name + ' yet');
    }
    if (entry.kind === 'message' && C.Store.names({ kind: 'message' }).length < 2) {
      return C.Dialogs.alert('A project always has at least one message. Make another one first.',
        'Can’t delete ' + entry.name);
    }
    const map = C.Editor.ws.getVariableMap();
    const model = map.getVariableById(entry.id);
    if (model) map.deleteVariable(model);
    C.Editor.save();
    return Promise.resolve();
  }

  function manage(kind) {
    C.Editor.save();
    const list = el('ul', { class: 'nm-list' });
    function draw() {
      list.textContent = '';
      const names = C.Store.names({ kind: kind, spriteId: C.Store.currentId });
      names.forEach(function (entry) {
        const owner = entry.scope === null ? 'all sprites' : C.Store.sprite(entry.scope).name + ' only';
        const change = el('button', { type: 'button', class: 'key', text: 'Rename', 'aria-label': 'Rename ' + entry.name });
        const drop = el('button', { type: 'button', class: 'key key-danger', text: 'Delete', 'aria-label': 'Delete ' + entry.name });
        change.addEventListener('click', function () { rename(entry).then(draw); });
        drop.addEventListener('click', function () { remove(entry).then(draw); });
        const who = kind === 'message' ? '' : el('small', { text: 'for ' + owner });
        list.appendChild(el('li', { 'data-name-id': entry.id }, [
          el('span', { class: 'nm-name' }, [el('strong', { text: entry.name }), who]), change, drop
        ]));
      });
      if (!names.length) list.appendChild(el('li', { text: 'There are no ' + kind + 's.' }));
    }
    draw();
    return C.Dialogs.open({
      title: 'Your ' + kind + 's', body: list, className: 'names-dialog',
      buttons: [{ label: 'Close', value: true, primary: true }]
    }).closed.then(function () {
      if (C.Palette.refresh) C.Palette.refresh();
    });
  }

  C.Names = { create: create, manage: manage };
})(globalThis.Clackety = globalThis.Clackety || {});
