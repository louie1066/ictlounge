/* Clackety: the Learn dialog, a list of challenges and (when there are any) bug hunts. */
(function (C) {
  'use strict';

  const el = function (tag, props, children) { return C.util.el(tag, props, children); };
  const LEVELS = ['Easy', 'Getting harder', 'Tricky', 'Hard'];
  const CONCEPTS = {
    sequence: 'order', selection: 'decisions', iteration: 'loops', variables: 'variables',
    messages: 'messages', lists: 'lists', 'my-blocks': 'My Blocks'
  };
  const TABS = [
    { kind: 'challenge', label: 'Challenges', about: 'Build blocks to reach each goal. They get harder as you go down.' },
    { kind: 'bughunt', label: 'Bug Hunt', about: 'Each of these has blocks with a mistake in. Find it and put it right.' }
  ];

  let shown = null;   // the open dialog

  function row(challenge, number, dialog) {
    const done = C.ChallengePanel.isDone(challenge.id);
    const now = C.ChallengePanel.current;
    const level = challenge.level || 1;
    const about = 'Level ' + level + ': ' + LEVELS[level - 1] + ' · ' +
      (challenge.concepts || []).map(c => CONCEPTS[c] || c).join(', ');
    const button = el('button', { type: 'button', class: 'key learn-item' + (done ? ' is-done' : ''), 'data-id': challenge.id }, [
      el('span', { class: 'learn-number', 'aria-hidden': 'true', text: String(number) }),
      el('span', { class: 'learn-words' }, [
        el('span', { class: 'learn-title', text: challenge.title }),
        el('span', { class: 'learn-about', text: about + (now && now.id === challenge.id ? ' · open now' : '') })
      ]),
      el('span', { class: 'learn-tick' }, done ? [C.Icons.get('tick'), el('span', { text: 'Done' })] : [])
    ]);
    button.addEventListener('click', function () {
      dialog().close();
      C.ChallengePanel.open(challenge);
    });
    return el('li', {}, [button]);
  }

  function open(tab) {
    if (shown) return;
    const dialog = () => shown;
    const tabs = TABS.filter(t => C.Content.list(t.kind).length);
    const now = C.ChallengePanel.current;
    const wanted = tab || (now && now.kind);
    let chosen = tabs.find(t => t.kind === wanted) || tabs[0];
    const body = el('div', { class: 'learn' });
    const about = el('p', { class: 'learn-intro' });
    const list = el('ol', { class: 'learn-list', id: 'learn-list' });
    const buttons = tabs.map(function (t) {
      return el('button', { type: 'button', role: 'tab', class: 'key', 'data-kind': t.kind, 'aria-controls': 'learn-list', text: t.label });
    });

    function show(next) {
      chosen = next;
      buttons.forEach(function (button) {
        const on = button.dataset.kind === chosen.kind;
        button.setAttribute('aria-selected', String(on));
        button.setAttribute('aria-pressed', String(on));
        button.tabIndex = on ? 0 : -1;
      });
      const items = C.Content.list(chosen.kind);
      const done = items.filter(c => C.ChallengePanel.isDone(c.id)).length;
      about.textContent = chosen.about + ' Done: ' + done + ' of ' + items.length + '. Your own project is kept safe.';
      list.textContent = '';
      items.forEach(function (c, i) { list.appendChild(row(c, i + 1, dialog)); });
    }

    if (tabs.length > 1) {
      const bar = el('div', { class: 'learn-tabs', role: 'tablist', 'aria-label': 'Kind of puzzle' }, buttons);
      buttons.forEach(function (button, i) { button.addEventListener('click', function () { show(tabs[i]); }); });
      bar.addEventListener('keydown', function (event) {
        if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
        event.preventDefault();
        const at = (tabs.indexOf(chosen) + (event.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length;
        show(tabs[at]);
        buttons[at].focus();
      });
      body.appendChild(bar);
    }
    body.appendChild(about);
    body.appendChild(list);
    show(chosen);
    shown = C.Dialogs.open({ title: 'Learn', body: body, className: 'learn-dialog', buttons: [{ label: 'Close', value: null }] });
    shown.closed.then(function () { shown = null; });
  }

  function init() {
    document.getElementById('btn-learn').addEventListener('click', function () { open(); });
  }

  C.LearnMenu = { init: init, open: open };
})(globalThis.Clackety = globalThis.Clackety || {});
