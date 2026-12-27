// js/ui/dialogs.js
// Owner: task 5. C.Dialogs: dialogs built on <dialog>, a small pop-up menu and toasts.
(function (C) {
  'use strict';

  const FOCUSABLE = 'a[href], button:not([disabled]), input:not([disabled]):not([type=hidden]), ' +
    'select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])';
  let count = 0;
  let openMenu = null;

  function el(tag, props, children) { return C.util.el(tag, props, children); }

  function focusables(root) {
    return Array.prototype.filter.call(root.querySelectorAll(FOCUSABLE), function (node) {
      return node.getClientRects().length > 0;
    });
  }

  // Keeps Tab inside the dialog (showModal alone lets it walk off to the browser's own bar).
  function trapTab(dialog, event) {
    if (event.key !== 'Tab') return;
    const list = focusables(dialog);
    if (!list.length) return;
    const first = list[0];
    const last = list[list.length - 1];
    const at = document.activeElement;
    if (event.shiftKey && (at === first || !dialog.contains(at))) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && (at === last || !dialog.contains(at))) {
      event.preventDefault();
      first.focus();
    }
  }

  // Toasts must sit inside an open modal dialog, or its backdrop would cover them.
  function placeToasts() {
    const toasts = document.getElementById('toasts');
    if (!toasts) return;
    const dialogs = document.querySelectorAll('dialog.cl-dialog[open]');
    const home = dialogs.length ? dialogs[dialogs.length - 1] : document.body;
    if (toasts.parentNode !== home) home.appendChild(toasts);
  }

  function open(options) {
    const o = options || {};
    const opener = document.activeElement;
    const titleId = 'cl-dialog-title-' + (++count);
    let done = false;
    let resolve;
    const closed = new Promise(function (r) { resolve = r; });

    const head = el('header', { class: 'cl-dialog-head' }, [el('h2', { id: titleId, text: o.title || 'Clackety' })]);
    const body = el('div', { class: 'cl-dialog-body' }, o.body ? [o.body] : []);
    const dialog = el('dialog', {
      class: 'cl-dialog' + (o.className ? ' ' + o.className : ''), 'aria-labelledby': titleId
    }, [head, body]);

    function close(value) {
      if (done) return;
      done = true;
      const toasts = document.getElementById('toasts');
      if (toasts && dialog.contains(toasts)) document.body.appendChild(toasts);
      if (dialog.open) dialog.close();
      dialog.remove();
      placeToasts();
      if (opener && opener.isConnected && typeof opener.focus === 'function') opener.focus();
      resolve(value === undefined ? null : value);
    }

    if (o.buttons && o.buttons.length) {
      dialog.appendChild(el('footer', { class: 'cl-dialog-foot' }, o.buttons.map(function (b) {
        const kind = b.danger ? ' key-danger' : b.primary ? ' key-primary' : '';
        const button = el('button', { type: 'button', class: 'key' + kind, text: b.label });
        button.addEventListener('click', function () { close(b.value); });
        return button;
      })));
    }

    dialog.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') {
        event.preventDefault();
        event.stopPropagation();
        close(null);
        return;
      }
      trapTab(dialog, event);
    });
    dialog.addEventListener('cancel', function (event) { event.preventDefault(); close(null); });
    dialog.addEventListener('close', function () { close(null); });

    document.getElementById('dialog-root').appendChild(dialog);
    dialog.showModal();
    placeToasts();
    const first = dialog.querySelector('[autofocus]') || focusables(body)[0] ||
      dialog.querySelector('.key-primary') || focusables(dialog)[0];
    if (first) first.focus();

    return { close: close, closed: closed, el: dialog };
  }

  function paragraphs(text) {
    return el('div', {}, String(text).split('\n').map(function (line) { return el('p', { text: line }); }));
  }

  function alert(message, title) {
    return open({
      title: title || 'Clackety', body: paragraphs(message),
      buttons: [{ label: 'OK', value: true, primary: true }]
    }).closed.then(function () {});
  }

  function confirm(options) {
    const o = typeof options === 'string' ? { message: options } : options || {};
    // For a dangerous choice the safe button comes first and gets the focus.
    const dialog = open({
      title: o.title || 'Are you sure?', body: paragraphs(o.message || ''),
      buttons: [
        { label: o.cancel || 'Cancel', value: false },
        { label: o.ok || 'OK', value: true, primary: !o.danger, danger: o.danger }
      ]
    });
    const buttons = dialog.el.querySelectorAll('.cl-dialog-foot button');
    buttons[o.danger ? 0 : 1].focus();
    return dialog.closed.then(function (value) { return value === true; });
  }

  function prompt(options) {
    const o = options || {};
    const inputId = 'cl-prompt-' + (count + 1);
    const input = el('input', { type: 'text', id: inputId, autocomplete: 'off', autofocus: true });
    if (o.max) input.maxLength = o.max;
    input.value = o.value === undefined || o.value === null ? '' : String(o.value);
    const error = el('p', { class: 'cl-error', role: 'alert' });
    const cancel = el('button', { type: 'button', class: 'key', text: 'Cancel' });
    const ok = el('button', { type: 'submit', class: 'key key-primary', text: 'OK' });
    const label = el('label', { for: inputId, text: o.label || '' });
    if (!o.label) input.setAttribute('aria-label', o.title || 'Answer');
    const form = el('form', { novalidate: true }, [label, input, error,
      el('div', { class: 'cl-dialog-foot' }, [cancel, ok])]);
    const dialog = open({ title: o.title || 'Clackety', body: form });
    cancel.addEventListener('click', function () { dialog.close(null); });
    input.addEventListener('input', function () { error.textContent = ''; input.removeAttribute('aria-invalid'); });
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const problem = o.validate ? o.validate(input.value) : null;
      if (problem) {
        error.textContent = problem;
        input.setAttribute('aria-invalid', 'true');
        input.focus();
        return;
      }
      dialog.close(input.value);
    });
    input.select();
    return dialog.closed;
  }

  // A short list of choices under (or above) a button. items: [{label, icon, fn}].
  function menu(anchor, items) {
    if (openMenu) {
      const same = openMenu.anchor === anchor;
      openMenu.close(false);
      if (same) return;
    }
    const list = el('div', { class: 'cl-menu', role: 'menu' });
    items.forEach(function (item) {
      const button = el('button', { type: 'button', role: 'menuitem', tabindex: '-1', class: 'cl-menu-item' },
        [el('span', { text: item.label })]);
      if (item.icon) button.insertBefore(C.Icons.get(item.icon), button.firstChild);
      button.addEventListener('click', function () {
        close(true);
        item.fn();
      });
      list.appendChild(button);
    });

    function outside(event) {
      if (!list.contains(event.target) && !anchor.contains(event.target)) close(false);
    }
    function close(refocus) {
      if (!openMenu || openMenu.list !== list) return;
      openMenu = null;
      document.removeEventListener('pointerdown', outside, true);
      window.removeEventListener('resize', onResize);
      list.remove();
      anchor.setAttribute('aria-expanded', 'false');
      if (refocus) anchor.focus();
    }
    function onResize() { close(false); }

    list.addEventListener('keydown', function (event) {
      const all = Array.prototype.slice.call(list.children);
      const at = all.indexOf(document.activeElement);
      let next = null;
      if (event.key === 'ArrowDown') next = (at + 1) % all.length;
      else if (event.key === 'ArrowUp') next = (at + all.length - 1) % all.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = all.length - 1;
      else if (event.key === 'Escape' || event.key === 'Tab') {
        event.preventDefault();
        event.stopPropagation();
        close(true);
        return;
      } else return;
      event.preventDefault();
      all[next].focus();
    });

    document.body.appendChild(list);
    const box = anchor.getBoundingClientRect();
    const width = list.offsetWidth;
    const height = list.offsetHeight;
    const left = C.util.clamp(box.left, 8, Math.max(8, window.innerWidth - width - 8));
    const below = box.bottom + 6;
    list.style.left = left + 'px';
    list.style.top = (below + height > window.innerHeight - 8 ? Math.max(8, box.top - height - 6) : below) + 'px';
    anchor.setAttribute('aria-expanded', 'true');
    openMenu = { anchor: anchor, list: list, close: close };
    document.addEventListener('pointerdown', outside, true);
    window.addEventListener('resize', onResize);
    list.firstChild.focus();
  }

  function toast(message, options) {
    const o = options || {};
    const kind = o.kind || 'info';
    const holder = document.getElementById('toasts');
    if (!holder) return;
    placeToasts();
    const node = el('div', { class: 'toast toast-' + kind, role: kind === 'error' ? 'alert' : 'status' });
    node.appendChild(C.Icons.get(kind === 'error' ? 'cross' : kind === 'ok' ? 'tick' : 'hint'));
    node.appendChild(el('span', { class: 'toast-text', text: message }));
    let timer = null;
    const remove = function () {
      clearTimeout(timer);
      node.remove();
    };
    if (o.action) {
      const button = el('button', { type: 'button', class: 'key', text: o.action.label });
      button.addEventListener('click', function () {
        remove();
        o.action.fn();
      });
      node.appendChild(button);
    }
    const shut = el('button', { type: 'button', class: 'key key-icon toast-close', 'aria-label': 'Close message', title: 'Close message' });
    shut.appendChild(C.Icons.get('close'));
    shut.addEventListener('click', remove);
    node.appendChild(shut);
    holder.appendChild(node);
    while (holder.children.length > 3) holder.firstChild.remove();

    const ms = o.ms || (o.action ? 10000 : kind === 'error' ? 9000 : 5000);
    const start = function () { clearTimeout(timer); timer = setTimeout(remove, ms); };
    // The clock stops while someone is pointing at the message or has the focus in it.
    node.addEventListener('pointerenter', function () { clearTimeout(timer); });
    node.addEventListener('pointerleave', start);
    node.addEventListener('focusin', function () { clearTimeout(timer); });
    node.addEventListener('focusout', start);
    start();
  }

  function routeBlockly() {
    const B = window.Blockly;
    if (!B || !B.dialog) return;
    B.dialog.setAlert(function (message, callback) {
      alert(message).then(function () { if (callback) callback(); });
    });
    B.dialog.setConfirm(function (message, callback) {
      confirm({ message: message }).then(callback);
    });
    B.dialog.setPrompt(function (message, value, callback) {
      prompt({ title: message, value: value }).then(callback);
    });
  }

  C.Dialogs = {
    init: routeBlockly,
    open: open,
    alert: alert,
    confirm: confirm,
    prompt: prompt,
    menu: menu,
    toast: toast
  };
})(globalThis.Clackety = globalThis.Clackety || {});
