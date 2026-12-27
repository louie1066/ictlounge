/* Clackety: the Challenge panel. Opens a challenge (or bug hunt) in its own saved place, so that the
   learner's own project is never touched, and shows the goal, hints and what Check my work found. */
(function (C) {
  'use strict';

  const LEVELS = ['Easy', 'Getting harder', 'Tricky', 'Hard'];
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  let current = null;      // the open challenge
  let opening = 0;         // goes up with every open and leave, so a slow one gives up
  let ui = null;           // the parts of the panel that change
  const shownHints = {};   // challenge id -> number of hints showing

  const host = () => document.getElementById('panel-challenge');
  const slotOf = challenge => 'learn:' + challenge.id;

  function progress() {
    const stored = C.Storage.getPref('progress', {});
    return stored && typeof stored === 'object' && !Array.isArray(stored) ? stored : {};
  }

  function isDone(id) { return progress()[id] === true; }

  function markDone(id) {
    const all = progress();
    all[id] = true;
    C.Storage.setPref('progress', all);
  }

  function key(id, icon, text, fn, extra) {
    const button = el('button', { type: 'button', id: id, class: 'key' + (extra || '') },
      [C.Icons.get(icon), el('span', { text: text })]);
    button.addEventListener('click', fn);
    return button;
  }

  // ---------- what is on the panel ----------

  function renderEmpty() {
    ui = null;
    host().textContent = '';
    host().appendChild(el('div', { class: 'ch-empty' }, [
      el('p', { text: 'No challenge is open. Challenges are puzzles to solve with blocks, from easy to hard.' }),
      key('ch-open', 'learn', 'Choose a challenge', function () { C.LearnMenu.open(); }, ' key-primary')
    ]));
  }

  function render() {
    const c = current;
    const level = c.level || 1;
    ui = {
      done: el('span', { class: 'ch-done' }, [C.Icons.get('tick'), el('span', { text: 'Done' })]),
      results: el('div', { id: 'ch-results', class: 'ch-results', hidden: true }),
      hints: el('ol', { id: 'ch-hints', class: 'ch-hints', 'aria-label': 'Hints', hidden: true }),
      hintButton: key('ch-hint', 'hint', 'Hint', showHint)
    };
    ui.done.hidden = !isDone(c.id);
    const head = el('div', { class: 'ch-head' }, [
      el('h3', { class: 'ch-title', text: c.title }),
      el('span', { class: 'ch-level', text: 'Level ' + level + ': ' + LEVELS[level - 1] }),
      ui.done
    ]);
    // The buttons come before the goal and stay at the top, so they are never scrolled out of reach.
    ui.actions = el('div', { class: 'ch-actions' }, [
      key('ch-check', 'tick', 'Check my work', check, ' key-primary'),
      ui.hintButton,
      key('ch-restart', 'undo', 'Start again', restart),
      key('ch-leave', 'close', 'Leave', leave)
    ]);
    const main = el('div', { class: 'ch-main' }, [el('p', { class: 'ch-goal', text: c.goal })]);
    if (c.kind === 'bughunt' && c.symptom) {
      main.appendChild(el('div', { class: 'ch-symptom' }, [
        el('h4', { text: 'What goes wrong' }), el('p', { text: c.symptom })
      ]));
    }
    ui.hintButton.hidden = !(c.hints && c.hints.length);
    host().textContent = '';
    host().appendChild(el('div', { class: 'ch' }, [head, ui.actions,
      el('div', { class: 'ch-body' }, [main, el('div', { class: 'ch-side' }, [ui.results, ui.hints])])]));
    host().scrollTop = 0;
    showHints();
  }

  function showHints() {
    const hints = current.hints || [];
    const count = Math.min(shownHints[current.id] || 0, hints.length);
    ui.hints.textContent = '';
    for (let i = 0; i < count; i++) {
      ui.hints.appendChild(el('li', { class: 'ch-hint-text' }, [
        el('strong', { text: 'Hint ' + (i + 1) + '. ' }), hints[i]
      ]));
    }
    ui.hints.hidden = !count;
    const label = count < hints.length ? 'Hint ' + (count + 1) + ' of ' + hints.length : 'No more hints';
    ui.hintButton.querySelector('span').textContent = label;
    // Not `disabled`, which would throw the keyboard focus off the button.
    ui.hintButton.setAttribute('aria-disabled', String(count >= hints.length));
  }

  // Scrolls so that a part of the panel starts just under the buttons.
  function bringUp(node) {
    host().scrollTop += node.getBoundingClientRect().top - ui.actions.getBoundingClientRect().bottom - 8;
  }

  function showHint() {
    const hints = current.hints || [];
    const count = shownHints[current.id] || 0;
    if (count >= hints.length) return;
    shownHints[current.id] = count + 1;
    showHints();
    bringUp(ui.hints.lastChild);
    C.Shell.announce('Hint ' + (count + 1) + '. ' + hints[count]);
  }

  function nextAfter(challenge) {
    const list = C.Content.list(challenge.kind === 'bughunt' ? 'bughunt' : 'challenge');
    const at = list.findIndex(c => c.id === challenge.id);
    return at >= 0 ? list[at + 1] || null : null;
  }

  function showResults(result) {
    const wrong = result.results.filter(r => !r.ok);
    const summary = result.ok ? 'Solved!'
      : wrong.length === 1 ? 'Not yet. One thing to put right.' : 'Not yet. ' + wrong.length + ' things to put right.';
    ui.results.textContent = '';
    ui.results.className = 'ch-results ' + (result.ok ? 'is-ok' : 'is-wrong');
    ui.results.appendChild(el('p', { class: 'ch-summary', text: summary }));
    if (result.ok) {
      if (current.success) ui.results.appendChild(el('p', { class: 'ch-success', text: current.success }));
      const next = nextAfter(current);
      if (next) {
        ui.results.appendChild(key('ch-next', 'go', 'Next: ' + next.title, function () { open(next); }, ' key-go'));
      }
    }
    // What is wrong comes first.
    const rows = wrong.concat(result.results.filter(r => r.ok));
    ui.results.appendChild(el('ul', {}, rows.map(r => el('li', { class: r.ok ? 'ch-pass' : 'ch-fail' }, [
      C.Icons.get(r.ok ? 'tick' : 'cross'),
      el('span', { class: 'visually-hidden', text: r.ok ? 'Done: ' : 'Not yet: ' }),
      el('span', { text: r.message })
    ]))));
    ui.results.hidden = false;
    bringUp(ui.results);
    C.Shell.announce(summary + ' ' + (wrong.length ? wrong[0].message : current.success || ''));
  }

  function check() {
    if (!current) return null;
    C.Editor.save();
    const result = C.Checker.check(current, C.Store.getProject());
    if (result.ok) {
      markDone(current.id);
      ui.done.hidden = false;
    }
    showResults(result);
    C.Bus.emit('learn:result', { id: current.id, ok: result.ok, results: result.results });
    return result;
  }

  // ---------- opening and leaving ----------

  // Shows the sprite the learner will most likely work on: the front one that has blocks already.
  function chooseSprite() {
    const front = C.Store.sprites().slice().reverse();
    const sprite = front.find(s => s.blocks && s.blocks.blocks && s.blocks.blocks.length) || front[0];
    if (sprite) C.Store.select(sprite.id);
  }

  function show(challenge, project) {
    C.Store.setProject(project, { slot: slotOf(challenge), reason: 'learn' });
    C.Editor.setAllowed(challenge.allowed || null);
    chooseSprite();
  }

  // Writes what is on the screen to its own place before something else is shown.
  async function keep() {
    // While the page is still starting, the store holds a blank stand-in that must not be saved.
    if (!C.ready) return;
    C.Editor.save();
    await C.Storage.saveNow();
  }

  // A short number that changes when the starting project does (its title does not count).
  function stamp(challenge) {
    const text = JSON.stringify(Object.assign({}, challenge.starter, { title: '' }));
    let hash = 5381;
    for (let i = 0; i < text.length; i++) hash = (Math.imul(hash, 33) ^ text.charCodeAt(i)) >>> 0;
    return hash.toString(36);
  }

  // Saved work belongs to the starting project it grew from. A re-saved challenge file may have a new one.
  function startChanged(challenge) {
    const stored = C.Storage.getPref('starts', {});
    const starts = stored && typeof stored === 'object' ? stored : {};
    const now = stamp(challenge);
    const before = starts[challenge.id];
    starts[challenge.id] = now;
    C.Storage.setPref('starts', starts);
    return typeof before === 'string' && before !== now;
  }

  async function open(challenge) {
    if (!challenge || !challenge.starter) return false;
    const mine = ++opening;
    C.Player.stop();
    if (current && C.Store.slot === slotOf(challenge) && JSON.stringify(current) === JSON.stringify(challenge)) {
      C.Shell.openPanel('challenge');
      return true;
    }
    await keep();
    if (mine !== opening) return false;
    if (startChanged(challenge)) {
      delete shownHints[challenge.id];
      await C.Storage.remove(slotOf(challenge));
      C.Dialogs.toast('This challenge has changed, so it starts again.');
    }
    const saved = await C.Storage.load(slotOf(challenge));
    if (mine !== opening) return false;
    current = challenge;
    show(challenge, saved || C.util.clone(challenge.starter));
    render();
    C.Shell.openPanel('challenge');
    C.Bus.emit('learn:opened', { challenge: challenge });
    return true;
  }

  // Puts the panel back to having no challenge. Does not change the project.
  function forget() {
    current = null;
    C.Editor.setAllowed(null);
    renderEmpty();
    C.Bus.emit('learn:closed', {});
  }

  // Leave: back to the learner's own project.
  async function leave() {
    if (!current) return;
    const mine = ++opening;
    C.Player.stop();
    await keep();
    const own = await C.Storage.load('free');
    if (mine !== opening) return;
    forget();
    C.Store.setProject(own || C.Store.newProject(), { slot: 'free', reason: own ? 'restore' : 'new' });
    C.Shell.announce('You are back in your own project.');
  }

  async function restart() {
    const challenge = current;
    const yes = await C.Dialogs.confirm({
      title: 'Start again?',
      message: 'Your blocks for this challenge will be swapped for the starting ones. Your own project is not touched.',
      ok: 'Start again', cancel: 'Keep my blocks', danger: true
    });
    if (!yes || current !== challenge) return;
    C.Player.stop();
    C.Editor.save();
    await C.Storage.remove(slotOf(challenge));
    if (current !== challenge) return;
    show(challenge, C.util.clone(challenge.starter));
    ui.results.hidden = true;
    C.Shell.announce('Started again.');
  }

  function init() {
    renderEmpty();
    // Another project has been loaded (New, Open, an example): the challenge is over.
    C.Bus.on('project:loaded', function (detail) {
      if (current && detail.slot !== slotOf(current)) {
        opening++;
        forget();
      }
    });
  }

  C.ChallengePanel = {
    init: init,
    open: open,
    close: leave,
    get current() { return current; },
    check: check,
    isDone: isDone
  };
})(globalThis.Clackety = globalThis.Clackety || {});
