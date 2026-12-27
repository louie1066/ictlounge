// js/learn/debugger-panel.js
// Owner: task 15. C.DebuggerPanel: Step, Run slowly, Pause and Stop; which block just ran and which is next;
// every variable and list; and the warnings. It reads the running program (C.Player.rt) and never changes
// it except through C.Player.
(function (C) {
  'use strict';

  const MAX_ROWS = 100;       // rows in the table (300 clones can have a variable each)
  const MAX_ITEMS = 12;       // list items written out in one row
  const MAX_TEXT = 40;        // characters of one value inside a block's words
  const MAX_CELL = 120;       // characters of one value in the table
  const QUIET = 1200;         // while running slowly: milliseconds between two step messages for a screen reader

  const RUNNING = 'Running at full speed. Press Pause to look at it one block at a time.';
  const START_HELP = 'Press Step (or the F8 key) to run one block at a time. Run slowly does the stepping for you.';

  const $ = function (id) { return document.getElementById(id); };
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  let ui = null;              // the elements this module built
  let say = { now: '', next: '', status: START_HELP, note: '' };
  let marks = new Map();      // "nameId|targetId" -> the value before the last step
  let warnings = [];
  let block = null;           // {blockId, spriteId}: the block that just ran
  let speed = 600;
  let endReason = null;       // why the last run ended
  let index = null;           // {rt, map}: block id -> compiled node
  let tableShows = '';
  let renderWaiting = false;
  let lastSaid = 0;
  let lastStatus = '';
  const ran = new Map();      // thread id -> the id of the sprite or clone that runs it

  // ---------- the words of a block ----------

  function cut(text, max) {
    const t = String(text);
    return t.length > max ? t.slice(0, max - 1) + '…' : t;
  }

  function nodes(rt) {
    if (index && index.rt === rt) return index.map;
    const map = new Map();
    const todo = [];
    Object.keys(rt.program.targets).forEach(function (id) {
      const target = rt.program.targets[id];
      target.hats.forEach(function (hat) { todo.push(hat); });
      Object.keys(target.procs).forEach(function (def) { todo.push.apply(todo, target.procs[def].body); });
    });
    while (todo.length) {
      const node = todo.pop();
      map.set(node.id, node);
      if (node.body) todo.push.apply(todo, node.body);
      // Value blocks too: a warning can point at one.
      Object.keys(node.inputs || {}).forEach(function (key) {
        const input = node.inputs[key];
        if (input && !('lit' in input)) todo.push(input);
      });
      Object.keys(node.stacks || {}).forEach(function (key) { todo.push.apply(todo, node.stacks[key]); });
    }
    index = { rt: rt, map: map };
    return map;
  }

  // Costumes, backdrops, sounds and sprites are stored as ids: give back the name a learner sees.
  function pickName(rt, source, value) {
    if (value === '_mouse_') return 'pointer';
    if (value === '_random_') return 'random place';
    if (value === '_me_') return 'myself';
    const sound = source === 'sounds' && C.Assets.sound(value);
    if (sound) return sound.name;
    const sprites = rt.project.sprites;
    for (const sprite of sprites) {
      if (sprite.id === value) return sprite.name;
      const costume = (sprite.costumes || []).find(function (c) { return c.id === value; });
      if (costume) return costume.name;
    }
    return '(missing)';
  }

  function argWords(rt, node, name, arg) {
    if (arg.kind === 'drop') {
      const option = arg.options.find(function (o) { return o[1] === node.fields[name]; });
      return option ? option[0] : String(node.fields[name]);
    }
    if (arg.kind === 'pick') return pickName(rt, arg.source, node.fields[name]);
    if (arg.kind === 'var' || arg.kind === 'list' || arg.kind === 'message') {
      const entry = rt.names.get(node.fields[name]);
      return entry ? entry.name : '(missing)';
    }
    return inputWords(rt, node.inputs && node.inputs[name], arg.kind);
  }

  function inputWords(rt, input, kind) {
    if (!input) return '…';
    if (!('lit' in input)) {
      return '(' + words(rt, input) + ')';
    }
    if (kind === 'note') {
      const shadow = C.Blocks.shadowFor('note');
      const option = shadow.options.find(function (o) { return Number(o[1]) === Number(input.lit); });
      if (option) return option[0];
    }
    const text = C.Coerce.text(input.lit);
    return text === '' ? '“”' : cut(text, MAX_TEXT);
  }

  // A block as it reads on the workspace, without the blocks inside its arms.
  function words(rt, node) {
    const extra = node.extra || {};
    if (node.type === 'my_arg' || node.type === 'my_arg_bool') return extra.name || 'parameter';
    if (node.type === 'my_call') {
      const parts = [extra.name || 'my block'];
      (extra.params || []).forEach(function (p) {
        parts.push(p.name, inputWords(rt, node.inputs['P_' + p.id], p.type));
      });
      return parts.join(' ');
    }
    const spec = C.Blocks.get(node.type);
    if (!spec) return 'a block Clackety does not know';
    const rows = [];
    for (const row of spec.rows) {
      const alone = /^\{(\w+)\}$/.exec(row);
      if (alone && spec.args[alone[1]] && spec.args[alone[1]].kind === 'stack') break;
      rows.push(row.replace(/\{(\w+)\}/g, function (all, name) {
        return spec.args[name] ? argWords(rt, node, name, spec.args[name]) : all;
      }));
    }
    return rows.join(' ');
  }

  function blockWords(rt, blockId) {
    const node = nodes(rt).get(blockId);
    return node ? words(rt, node) : 'a block';
  }

  function whoName(rt, targetId, spriteId) {
    const sprite = C.Store.sprite(spriteId);
    const started = rt.project.sprites.find(function (s) { return s.id === spriteId; });
    const name = sprite ? sprite.name : started ? started.name : 'a sprite';
    const clone = targetId && targetId.indexOf('#') >= 0 ? targetId.split('#')[1] : null;
    return clone ? name + ' clone ' + clone : name;
  }

  // ---------- what is going on ----------

  function nextThread(rt) {
    return rt.threads.find(function (t) { return !t.done && t.at; }) || null;
  }

  function nextWords(rt) {
    const thread = nextThread(rt);
    if (!thread) return '';
    return 'Next: ' + words(rt, thread.at) + ' (' + whoName(rt, thread.target.id, thread.target.spriteId) + ')';
  }

  // "press the space key or click Tock": what would start a script now.
  function wakers(rt) {
    const ways = [];
    Object.keys(rt.program.targets).forEach(function (id) {
      rt.program.targets[id].hats.forEach(function (hat) {
        let way = null;
        if (hat.type === 'ev_key') {
          const key = argWords(rt, hat, 'KEY', C.Blocks.get('ev_key').args.KEY);
          way = key === 'any' ? 'press any key' : 'press the ' + key + ' key';
        } else if (hat.type === 'ev_click') {
          const sprite = rt.project.sprites.find(function (s) { return s.id === id; });
          if (sprite) way = sprite.kind === 'stage' ? 'click the stage' : 'click ' + sprite.name;
        }
        if (way && ways.indexOf(way) < 0) ways.push(way);
      });
    });
    if (ways.length > 3) ways.splice(3);
    return ways.length > 1 ? ways.slice(0, -1).join(', ') + ' or ' + ways[ways.length - 1] : ways[0] || '';
  }

  // Why no block can run at the moment.
  function waitingWords(rt) {
    const asking = rt.asking;
    if (asking) {
      const target = rt.targetById(asking.targetId);
      const who = target && !target.isStage ? whoName(rt, target.id, target.spriteId) + ' is asking' : 'The stage is asking';
      return 'Waiting: ' + who + ' “' + cut(asking.question, 80) + '”. Type your answer in the box on the stage, then press Step.';
    }
    if (rt.threads.length) return 'Waiting: every script is waiting for something else to happen.';
    return 'Waiting: nothing will run until you ' + (wakers(rt) || 'press a key') + '. Do that, then press Step.';
  }

  // True if the block's condition looks at one of these kinds of block.
  function looksAt(input, types) {
    if (!input || 'lit' in input) return false;
    if (types.indexOf(input.type) >= 0) return true;
    return Object.keys(input.inputs || {}).some(function (key) { return looksAt(input.inputs[key], types); });
  }

  // Something worth telling about the block that has just run.
  function noteFor(rt, result) {
    const node = nodes(rt).get(result.blockId);
    const thread = rt.threads.find(function (t) { return t.id === result.threadId && !t.done; });
    switch (result.type) {
      case 'ct_wait': return 'No need to wait while stepping: the waiting time was skipped.';
      case 'mo_slide_xy': return 'While stepping, a slide jumps straight to the end.';
      case 'lo_say_for': return 'While stepping, the speech bubble stays until your next step.';
      case 'sn_note':
      case 'sn_play_wait': return 'While stepping, the program does not wait for the sound to end.';
      case 'ev_send_wait':
        return thread && !thread.at ? 'This script now waits until the scripts that heard the message have finished.' : '';
      case 'ct_wait_until':
      case 'ct_until': {
        const stuck = result.type === 'ct_wait_until' && thread && thread.at === node;
        const first = stuck ? 'Not true yet, so this script will check again.' : '';
        if (!node || (result.type === 'ct_wait_until' && !stuck)) return first;
        let hint = '';
        if (looksAt(node.inputs.COND, ['se_timer'])) {
          hint = 'The timer hardly moves while you step. Press Carry on to let time pass.';
        } else if (looksAt(node.inputs.COND, ['se_key', 'se_mouse_down'])) {
          hint = 'For a key or button to count, hold it down while the block is checked, or press Carry on.';
        }
        return [first, hint].filter(Boolean).join(' ');
      }
      default: return '';
    }
  }

  function announce(text, status) {
    const now = Date.now();
    if (C.Player.slow !== null && status === lastStatus && now - lastSaid < QUIET) return;
    lastSaid = now;
    lastStatus = status;
    C.Shell.announce(text);
  }

  // ---------- the block on the workspace ----------

  // Scrolls only if the block's top left corner is out of sight.
  function reveal() {
    const ws = C.Editor.ws;
    const found = ws && block && C.Editor.loadedId === block.spriteId && ws.getBlockById(block.blockId);
    const box = $('workspace').getBoundingClientRect();
    if (!found || !box.width) return;
    const flyout = ws.getFlyout();
    const left = box.left + (flyout && flyout.isVisible() ? flyout.getWidth() : 0);
    const at = found.pathObject.svgPath.getBoundingClientRect();
    const seen = at.left >= left && at.left <= box.right - 80 && at.top >= box.top && at.top <= box.bottom - 40;
    if (seen) return;
    ws.scroll(ws.scrollX + (left + 24 - at.left), ws.scrollY + (box.top + box.height / 3 - at.top));
  }

  function highlight(blockId, spriteId) {
    block = blockId ? { blockId: blockId, spriteId: spriteId } : null;
    if (block && C.Store.currentId !== spriteId && C.Store.sprite(spriteId)) C.Store.select(spriteId);
    C.Editor.highlight(blockId, block ? { spriteId: spriteId } : undefined);
    if (block) reveal();
  }

  // ---------- variables, lists and warnings ----------

  function valueWords(value) {
    if (!Array.isArray(value)) return value === '' ? '“”' : cut(C.Coerce.text(value), MAX_CELL);
    if (!value.length) return 'empty list';
    const shown = value.slice(0, MAX_ITEMS).map(function (v) { return cut(C.Coerce.text(v), 24); }).join(', ');
    return value.length > MAX_ITEMS ? shown + ', … (' + value.length + ' items)' : shown;
  }

  function drawTable() {
    const rt = C.Player.rt;
    const all = rt ? rt.snapshot().names : [];
    const rows = all.map(function (entry) {
      const key = entry.id + '|' + entry.targetId;
      const value = valueWords(entry.value);
      let was = marks.has(key) ? valueWords(marks.get(key)) : null;
      if (was === value) was = Array.isArray(entry.value) ? 'different' : null;
      return {
        name: entry.name, list: entry.kind === 'list', value: value, was: was,
        whose: entry.targetId ? whoName(rt, entry.targetId, entry.spriteId) : 'everyone'
      };
    });
    // Changed rows are never left out of a long table.
    let room = MAX_ROWS - rows.filter(function (r) { return r.was !== null; }).length;
    const shown = rows.filter(function (r) { return r.was !== null || room-- > 0; });
    const signature = JSON.stringify([shown, rows.length]);
    if (signature === tableShows) return;
    tableShows = signature;

    ui.empty.hidden = rows.length > 0;
    ui.table.hidden = rows.length === 0;
    ui.more.hidden = shown.length === rows.length;
    ui.more.textContent = 'And ' + (rows.length - shown.length) + ' more, not shown here.';
    ui.rows.textContent = '';
    shown.forEach(function (row) {
      const value = el('td', { class: 'dbg-value' }, [el('span', { text: row.value })]);
      if (row.was !== null) {
        value.appendChild(document.createTextNode(' '));
        value.appendChild(el('span', { class: 'dbg-was', text: 'was ' + row.was }));
      }
      const name = el('th', { scope: 'row' }, [row.name]);
      if (row.list) name.appendChild(el('span', { class: 'dbg-kind', text: ' (list)' }));
      ui.rows.appendChild(el('tr', row.was === null ? {} : { class: 'dbg-changed' }, [
        name, el('td', { text: row.whose }), value
      ]));
    });
  }

  function addWarning(detail) {
    const rt = C.Player.rt;
    const where = detail.spriteId ? whoName(rt, null, detail.spriteId) : '';
    const inBlock = detail.blockId && nodes(rt).get(detail.blockId);
    warnings.push({ message: detail.message, blockId: detail.blockId, where: where, words: inBlock ? words(rt, inBlock) : '' });
    const warning = warnings[warnings.length - 1];
    const about = [warning.where, warning.words].filter(Boolean).join(': ');
    const button = el('button', { type: 'button', class: 'key dbg-warning' }, [
      C.Icons.get('bug'),
      el('span', {}, [
        el('span', { class: 'dbg-message', text: warning.message }),
        el('span', { class: 'dbg-about', text: about ? about + '. Press to find the block.' : '' })
      ])
    ]);
    button.disabled = !warning.blockId;
    button.addEventListener('click', function () {
      if (C.Shell.isPhone()) C.Shell.setView('blocks');
      // After the view has changed, so that the block can be brought to the middle.
      window.requestAnimationFrame(function () { C.Editor.selectBlock(warning.blockId); });
    });
    ui.warnings.appendChild(el('li', {}, [button]));
    ui.warningBox.hidden = false;
    announce('Warning: ' + warning.message, 'warning');
  }

  function clearWarnings() {
    warnings = [];
    ui.warnings.textContent = '';
    ui.warningBox.hidden = true;
  }

  // ---------- drawing the panel ----------

  function setText(node, text) {
    if (node.textContent !== text) node.textContent = text;
    node.hidden = !text;
  }

  function setLabel(button, icon, text) {
    if (button.getAttribute('data-icon') === icon && button.textContent === text) return;
    button.setAttribute('data-icon', icon);
    button.querySelector('.label').textContent = text;
    C.Icons.fill(button);
  }

  function drawButtons() {
    const state = C.Player.state;
    const slow = C.Player.slow !== null;
    const idle = state === 'idle';
    if ((document.activeElement === ui.pause || document.activeElement === ui.stop) && idle) {
      ui.step.focus({ preventScroll: true });
    }
    ui.slow.setAttribute('aria-pressed', String(slow));
    ui.pause.disabled = idle;
    ui.stop.disabled = idle;
    ui.stop.classList.toggle('is-running', !idle);
    const carryOn = state === 'paused' && !slow;
    setLabel(ui.pause, carryOn ? 'go' : 'pause', carryOn ? 'Carry on' : 'Pause');
  }

  function render() {
    renderWaiting = false;
    if (C.Shell.panel !== 'debugger') return;
    drawButtons();
    setText(ui.now, say.now);
    setText(ui.next, say.next);
    setText(ui.status, say.status);
    setText(ui.note, say.note);
    const phone = C.Shell.isPhone();
    ui.showBlock.hidden = !(phone && block);
    ui.showStage.hidden = !(phone && C.Player.state !== 'idle');
    ui.views.hidden = ui.showBlock.hidden && ui.showStage.hidden;
    drawTable();
  }

  function renderSoon() {
    if (renderWaiting || C.Shell.panel !== 'debugger') return;
    renderWaiting = true;
    window.requestAnimationFrame(render);
  }

  // ---------- what the program does ----------

  function reset(status) {
    say = { now: '', next: '', status: status, note: '' };
    marks = new Map();
    highlight(null);
  }

  function onStep(result) {
    const rt = C.Player.rt;
    say.status = '';
    say.note = '';
    say.next = '';
    marks = new Map(result.changed.map(function (c) { return [c.nameId + '|' + c.targetId, c.before]; }));
    let spoken = '';

    if (result.blockId) {
      // The thread may have ended with this block, so a clone's number is remembered from before.
      const who = whoName(rt, ran.get(result.threadId), result.spriteId);
      say.now = 'Just ran: ' + blockWords(rt, result.blockId) + ' (' + who + ')';
      say.note = noteFor(rt, result);
      spoken = 'Ran ' + blockWords(rt, result.blockId) + ', ' + who + '.';
      if (result.status === 'ok') highlight(result.blockId, result.spriteId);
    }

    if (result.status === 'done') {
      highlight(null);
      if (endReason === 'stopped') say.status = 'Stopped: a “stop running” block ended the program.';
      else if (!result.blockId && !say.now) {
        say.status = 'There was nothing to run. Snap some blocks under “when Go is pressed”, then press Step.';
      } else say.status = 'Finished: every script has run to its end. Press Step to start again.';
    } else if (result.status === 'waiting') {
      say.status = waitingWords(rt);
    } else if (result.next) {
      say.next = nextWords(rt);
    } else if (rt.threads.length || rt.program.listens) {
      say.status = waitingWords(rt);
    } else {
      say.next = 'Next: nothing is left. Press Step once more to finish.';
    }

    remember(rt);
    render();
    const status = say.status;
    announce([spoken, say.next, status, say.note].filter(Boolean).join(' '), status || 'step');
  }

  function remember(rt) {
    rt.threads.forEach(function (t) { ran.set(t.id, t.target.id); });
  }

  // Once for each drawn frame: a key, a click or an answer can change what comes next while paused.
  function onFrame() {
    const rt = C.Player.rt;
    if (!rt) return;
    remember(rt);
    if (C.Player.state === 'paused') {
      const next = nextWords(rt);
      // Something woke a script up while the panel said it was waiting.
      if (next && say.status.indexOf('Waiting') === 0) {
        say.status = '';
        say.next = next;
        announce(next, 'woken');
      } else if (next && say.next) {
        say.next = next;
      }
    }
    renderSoon();
  }

  function onState(detail) {
    if (detail.state === 'running') {
      reset(RUNNING);
    } else if (detail.state === 'paused' && C.Player.slow !== null) {
      say.status = '';
    } else if (detail.state === 'paused' && say.status === RUNNING) {
      // Paused from full speed: the program is moved on to its next block as part of pausing.
      const rt = C.Player.rt;
      const next = nextWords(rt);
      say.status = next ? 'Paused. Press Step to run the next block.' : waitingWords(rt);
      say.next = next;
      announce([say.status, next].filter(Boolean).join(' '), 'paused');
    }
    render();
  }

  function onEnd(detail) {
    endReason = detail.reason;
    highlight(null);
    say.next = '';
    say.note = '';
    if (detail.reason === 'stopped') {
      say.now = '';
      marks = new Map();
      say.status = 'Stopped. ' + START_HELP;
    } else {
      say.status = 'Finished: every script has run to its end. Press Step to start again.';
    }
    render();
  }

  // ---------- the buttons ----------

  // Starting a program moves the focus to the stage; someone using these buttons wants to stay on them.
  function keepFocus(fn) {
    const was = document.activeElement;
    fn();
    const now = document.activeElement;
    if (ui.root.contains(was) && now && now.id === 'stage-canvas') was.focus({ preventScroll: true });
  }

  function step() {
    keepFocus(function () { C.Player.step().then(renderSoon); });
  }

  function toggleSlow() {
    if (C.Player.slow !== null) {
      C.Player.setSlow(null);
      say.status = 'Paused. Press Step, Run slowly or Carry on.';
      announce(say.status, 'paused');
      render();
      return;
    }
    keepFocus(function () { C.Player.setSlow(speed).then(render); });
    render();
  }

  function pauseOrCarryOn() {
    if (C.Player.slow !== null) toggleSlow();
    else if (C.Player.state === 'running') C.Player.pause();
    else keepFocus(function () { C.Player.resume(); });
  }

  function speedWords() {
    const s = speed / 1000;
    return s + (s === 1 ? ' second' : ' seconds');
  }

  function button(id, icon, text, extra, fn) {
    const node = el('button', { type: 'button', id: id, class: 'key' + extra, 'data-icon': icon }, [
      el('span', { class: 'label', text: text })
    ]);
    node.addEventListener('click', fn);
    return node;
  }

  function build() {
    const root = el('div', { class: 'dbg' });
    ui = { root: root };
    ui.step = button('dbg-step', 'step', 'Step', '', step);
    ui.step.setAttribute('title', 'Run one block (F8)');
    ui.slow = button('dbg-slow', 'slow', 'Run slowly', '', toggleSlow);
    ui.slow.setAttribute('aria-pressed', 'false');
    ui.pause = button('dbg-pause', 'pause', 'Pause', '', pauseOrCarryOn);
    ui.stop = button('dbg-stop', 'stop', 'Stop', ' key-stop', function () { C.Player.stop(); });

    const range = el('input', { type: 'range', id: 'dbg-speed', min: '100', max: '1500', step: '100',
      title: 'How long Run slowly waits on each block' });
    range.value = String(speed);
    const output = el('span', { id: 'dbg-speed-text', text: speedWords() });
    range.setAttribute('aria-valuetext', speedWords());
    range.addEventListener('input', function () {
      speed = Number(range.value);
      output.textContent = speedWords();
      range.setAttribute('aria-valuetext', speedWords());
      if (C.Player.slow !== null) C.Player.setSlow(speed);
    });

    ui.status = el('p', { id: 'dbg-status', class: 'dbg-status' });
    ui.now = el('p', { id: 'dbg-now' });
    ui.next = el('p', { id: 'dbg-next' });
    ui.note = el('p', { id: 'dbg-note', class: 'hint-text' });
    ui.showBlock = button('dbg-show-block', 'blocks', 'Show the block', '', function () { C.Shell.setView('blocks'); });
    ui.showStage = button('dbg-show-stage', 'stage', 'Show the stage', '', function () { C.Shell.setView('stage'); });
    ui.views = el('div', { class: 'dbg-views' }, [ui.showBlock, ui.showStage]);

    ui.warnings = el('ul', { id: 'dbg-warnings' });
    ui.warningBox = el('section', { class: 'dbg-warning-box', 'aria-label': 'Warnings' }, [
      el('h3', { text: 'Warnings' }), ui.warnings
    ]);
    ui.warningBox.hidden = true;

    ui.rows = el('tbody');
    ui.table = el('table', { id: 'dbg-vars' }, [
      el('thead', {}, [el('tr', {}, ['Name', 'Whose', 'Value'].map(function (t) {
        return el('th', { scope: 'col', text: t });
      }))]),
      ui.rows
    ]);
    ui.empty = el('p', { class: 'hint-text', text: 'No variables or lists yet. Make them in the Data category.' });
    ui.more = el('p', { class: 'hint-text' });
    ui.more.hidden = true;

    root.appendChild(el('div', { class: 'dbg-bar' }, [
      el('div', { class: 'dbg-buttons', role: 'group', 'aria-label': 'Debugger buttons' }, [ui.step, ui.slow, ui.pause, ui.stop]),
      el('div', { class: 'dbg-speed' }, [el('label', { for: 'dbg-speed', text: 'Time per block' }), range, output])
    ]));
    root.appendChild(el('div', { class: 'dbg-cols' }, [
      el('div', { class: 'dbg-col' }, [
        el('div', { class: 'dbg-what' }, [ui.status, ui.now, ui.next, ui.note]),
        ui.views,
        ui.warningBox
      ]),
      el('div', { class: 'dbg-col' }, [el('h3', { text: 'Variables and lists' }), ui.empty, ui.table, ui.more])
    ]));
    // Space and Enter press these buttons; they must not also count as keys in the program.
    root.addEventListener('keydown', function (event) {
      if (event.ctrlKey || event.metaKey) return;
      if ((event.key === ' ' || event.key === 'Enter') && event.target.closest('button')) event.stopPropagation();
    });
    $('panel-debugger').appendChild(root);
    C.Icons.fill(root);
  }

  function init() {
    if (ui || !$('panel-debugger')) return;
    build();

    C.Bus.on('run:start', function () {
      endReason = null;
      ran.clear();
      clearWarnings();
      // Go pressed while a program was running: the state does not change, so it is said here.
      reset(C.Player.state === 'running' ? RUNNING : '');
    });
    C.Bus.on('run:state', onState);
    C.Bus.on('run:step', onStep);
    C.Bus.on('run:end', onEnd);
    C.Bus.on('run:warning', addWarning);
    C.Bus.on('run:var', renderSoon);
    C.Bus.on('run:ask', renderSoon);
    C.Bus.on('run:answered', function () {
      if (C.Player.state !== 'paused' || say.status.indexOf('Waiting') !== 0) return;
      // The answer is passed on to the script just after this event.
      window.queueMicrotask(function () {
        say.status = 'Answer received. Press Step to carry on.';
        say.next = nextWords(C.Player.rt);
        announce(say.status, 'answered');
        render();
      });
    });
    C.Bus.on('project:loaded', function () {
      clearWarnings();
      index = null;
      reset(START_HELP);
      renderSoon();
    });
    C.Bus.on('project:changed', renderSoon);
    C.Bus.on('ui:panel', function (detail) { if (detail.panel === 'debugger' && detail.open) render(); });
    C.Bus.on('ui:view', function (detail) {
      // Two frames: the workspace is measured again after the first.
      if (detail.view === 'blocks' && block) {
        window.requestAnimationFrame(function () { window.requestAnimationFrame(reveal); });
      }
    });
    C.Bus.on('ui:resize', renderSoon);
    C.Player.onFrame(onFrame);
    render();
  }

  C.DebuggerPanel = { init: init };
})(globalThis.Clackety = globalThis.Clackety || {});
