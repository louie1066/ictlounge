// js/learn/teacher.js
// C.Teacher: the Teacher tools dialog. A challenge is made from the project on screen:
// a title, a goal, hints, which blocks learners get, and checks. It can be tested, tried, saved as a file
// or copied as a link. The form is kept, so that trying the challenge and coming back loses nothing.
(function (C) {
  'use strict';

  const el = function (tag, props, children) { return C.util.el(tag, props, children); };
  const LEVELS = ['Easy', 'Getting harder', 'Tricky', 'Hard'];
  const HATS = ['ev_go', 'ev_key', 'ev_click', 'ev_message', 'ev_backdrop', 'ev_above', 'ct_clone_start'];
  const HANDS_ON = ['ev_key', 'ev_click', 'se_key', 'se_mouse_down', 'se_mouse_x', 'se_mouse_y'];
  const OPS = [['=', 'is'], ['!=', 'is not'], ['>', 'is more than'], ['<', 'is less than'], ['>=', 'is at least'], ['<=', 'is at most']];
  const KINDS = [
    ['sprite', 'A sprite finishes at a place'], ['variable', 'A variable finishes as'], ['says', 'A sprite says something'],
    ['uses', 'A kind of block is used'], ['size', 'The program is short enough'], ['finishes', 'The program comes to an end']
  ];
  const GROUPS = [
    ['loop', 'a loop (any kind of repeat)', ['ct_repeat', 'ct_forever', 'ct_until', 'ct_count'], 'Try using a loop.'],
    ['if', 'an “if” block', ['ct_if', 'ct_if_else'], 'Try using an “if” block.'],
    ['variable', 'a block that changes a variable', ['va_set', 'va_add'], 'Try changing a variable.'],
    ['message', 'a block that sends a message', ['ev_send', 'ev_send_wait'], 'Try sending a message.'],
    ['myblock', 'a My Block of your own', ['my_call'], 'Try making a block of your own and using it.']
  ];
  const MY_LABELS = {
    my_define: 'define a block of your own', my_call: 'use your own block',
    my_arg: 'your block’s number or text input', my_arg_bool: 'your block’s true or false input'
  };

  let state = null;       // what is typed in the form
  let shown = null;       // the open dialog
  let ui = null;          // parts of the open dialog
  let lastRun = null;     // the project run once, for filling in checks
  const openCats = new Set();

  // ---------- the form's memory ----------

  function blank() {
    return {
      id: C.util.uid('my'), title: '', goal: '', hints: ['', '', ''], level: 1, success: '',
      keepBlocks: false, limit: false, allowed: [], checks: [], seconds: '10', answers: ''
    };
  }

  // What was stored may be old or damaged: only fields of the right kind are taken.
  function restored(stored) {
    const out = blank();
    if (!stored || typeof stored !== 'object') return out;
    for (const key of Object.keys(out)) {
      const v = stored[key];
      if (typeof v === typeof out[key] && Array.isArray(v) === Array.isArray(out[key])) out[key] = v;
    }
    if (!/^my-[a-z0-9]{1,30}$/.test(out.id)) out.id = C.util.uid('my');
    out.hints = [0, 1, 2].map(i => String(out.hints[i] || ''));
    out.allowed = out.allowed.filter(t => typeof t === 'string');
    out.checks = out.checks.filter(c => c && KINDS.some(k => k[0] === c.kind)).slice(0, 8);
    return out;
  }

  const remember = () => C.Storage.setPref('teacher', state);

  function changed() {
    remember();
    if (ui) ui.report.textContent = '';
  }

  // ---------- the project on screen ----------

  function currentProject() {
    C.Editor.save();
    return C.Store.getProject();
  }

  // Every block type used in the scripts (not the number and text slots).
  function typesUsed(project) {
    const found = new Set();
    const todo = [];
    for (const s of project.sprites) todo.push(...((s.blocks && s.blocks.blocks) || []));
    while (todo.length) {
      const block = todo.pop();
      found.add(block.type);
      for (const input of Object.values(block.inputs || {})) if (input.block) todo.push(input.block);
      if (block.next && block.next.block) todo.push(block.next.block);
    }
    return found;
  }

  const spriteNames = project => project.sprites.filter(s => s.kind !== 'stage').map(s => s.name);
  const variableNames = project => project.names.filter(n => n.kind === 'variable').map(n => n.name);
  const answersOf = () => state.answers.split('\n').map(s => s.trim()).filter(Boolean);
  const secondsOf = () => C.util.clamp(Number(state.seconds) || 10, 1, 60);

  // How many statement blocks the checker counts in a project.
  function countBlocks(project) {
    const result = C.Checker.check({ starter: project, checks: [{ type: 'size', max: -1, fail: '{got}' }], runs: [] }, project);
    const last = result.results[result.results.length - 1];
    return Number(last && last.message) || 0;
  }

  function runProject() {
    if (!lastRun) {
      const project = currentProject();
      lastRun = { project, rt: C.Headless.run(C.util.clone(project), { seconds: secondsOf(), answers: answersOf() }) };
    }
    return lastRun;
  }

  // Where a sprite ends up, or what a variable ends as, when the teacher's own project runs.
  function endOfSprite(name) {
    const run = runProject();
    const sprite = run.project.sprites.find(s => s.name === name);
    const t = sprite && run.rt.targets.find(x => x.spriteId === sprite.id && !x.isClone);
    return t ? { x: String(Math.round(t.x) || 0), y: String(Math.round(t.y) || 0) } : { x: '0', y: '0' };
  }

  function endOfVariable(name) {
    const run = runProject();
    const n = run.project.names.find(x => x.kind === 'variable' && x.name === name);
    if (!n) return '';
    const owner = n.scope ? run.rt.targets.find(t => t.spriteId === n.scope && !t.isClone) : null;
    return C.Coerce.text(run.rt.getVar(owner, n.id)).slice(0, 100);
  }

  function newCheck(kind) {
    const project = currentProject();
    lastRun = null;
    if (kind === 'sprite') {
      const sprite = spriteNames(project)[0] || '';
      return Object.assign({ kind, sprite, tol: '10' }, endOfSprite(sprite));
    }
    if (kind === 'variable') {
      const name = variableNames(project)[0] || '';
      return { kind, name, op: '=', value: endOfVariable(name) };
    }
    if (kind === 'says') {
      const said = runProject().rt.log.says[0];
      return { kind, sprite: '', text: said ? String(said.text).slice(0, 100) : '', match: 'contains' };
    }
    if (kind === 'uses') {
      const used = typesUsed(project);
      const group = GROUPS.find(g => g[2].some(t => used.has(t)));
      // With none of those, the first block of the teacher's own that is not a starting block.
      const own = Array.from(used).find(t => C.Blocks.get(t) && C.Blocks.get(t).shape !== 'hat' && !MY_LABELS[t]);
      return { kind, what: group ? group[0] : own || 'loop', min: '1' };
    }
    if (kind === 'size') return { kind, max: String(Math.max(1, countBlocks(project))) };
    return { kind };
  }

  // ---------- blocks in words ----------

  function blockLabel(spec) {
    if (MY_LABELS[spec.type]) return MY_LABELS[spec.type];
    return spec.rows.join(' ').replace(/\{(\w+)\}/g, function (all, name) {
      const arg = spec.args[name];
      if (arg.kind === 'stack') return '';
      if (arg.kind === 'num' || arg.kind === 'text' || arg.kind === 'note') return arg.value === '' ? '…' : String(arg.value);
      if (arg.kind === 'drop') {
        const option = arg.options.find(o => o[1] === arg.value);
        return option ? option[0] : '…';
      }
      if (arg.kind === 'var') return '(variable)';
      if (arg.kind === 'list') return '(list)';
      if (arg.kind === 'message') return '(message)';
      const special = { _mouse_: 'pointer', _random_: 'random place', _me_: 'myself' };
      return special[arg.value] || '…';
    }).replace(/\s+/g, ' ').trim();
  }

  // ---------- making the challenge ----------

  // {challenge, project} or {errors: [{text, field}]}
  function build() {
    const errors = [];
    const wrong = (text, field) => errors.push({ text, field });
    const project = currentProject();
    const title = state.title.trim();
    const goal = state.goal.trim();
    if (!title) wrong('Give the challenge a title.', 'tch-title');
    if (!goal) wrong('Write the goal: what should learners make happen?', 'tch-goal');

    const checks = [];
    const runChecks = [];
    const sprites = spriteNames(project);
    state.checks.forEach(function (c, i) {
      const at = 'Check ' + (i + 1) + ': ';
      const id = key => 'tch-c' + i + '-' + key;
      const number = function (key, what, lo, hi) {
        const text = String(c[key] === undefined ? '' : c[key]).trim();
        const n = Number(text);
        if (text === '' || !Number.isFinite(n) || n < lo || n > hi) {
          wrong(at + 'type a number from ' + lo + ' to ' + hi + ' for ' + what + '.', id(key));
        }
        return n;
      };
      if ((c.kind === 'sprite' || (c.kind === 'says' && c.sprite)) && !sprites.includes(c.sprite)) {
        wrong(at + 'choose a sprite that is in this project.', id('sprite'));
      }
      if (c.kind === 'sprite') {
        const x = number('x', 'x', -380, 380);
        const y = number('y', 'y', -260, 260);
        const tol = number('tol', '“how close”', 0, 400);
        for (const [prop, value] of [['x', x], ['y', y]]) {
          runChecks.push({
            type: 'sprite', sprite: c.sprite, prop, op: '=', value, tol,
            fail: c.sprite + ' did not finish in the right place: ' + prop + ' was {got}.',
            pass: c.sprite + ' finished with the right ' + prop + '.'
          });
        }
      } else if (c.kind === 'variable') {
        const value = String(c.value).trim();
        if (!variableNames(project).includes(c.name)) wrong(at + 'choose a variable that is in this project.', id('name'));
        if (value === '') wrong(at + 'type the value the variable should be compared with.', id('value'));
        runChecks.push({
          type: 'variable', name: c.name, op: c.op, value: C.Coerce.looksNumeric(value) ? Number(value) : value, tol: 0.001,
          fail: 'The variable ' + c.name + ' is not right yet. It finished as “{got}”.'
        });
      } else if (c.kind === 'says') {
        const text = String(c.text).trim();
        if (!text) wrong(at + 'type the words that should be said.', id('text'));
        const check = {
          type: 'says', text, match: c.match === 'is' ? 'is' : 'contains',
          fail: 'The right words have not been said yet. Said: {got}.'
        };
        if (c.sprite) check.sprite = c.sprite;
        runChecks.push(check);
      } else if (c.kind === 'uses') {
        const group = GROUPS.find(g => g[0] === c.what);
        const spec = group ? null : C.Blocks.get(c.what);
        const min = number('min', 'how many times', 1, 100);
        if (!group && !spec) wrong(at + 'choose a block.', id('what'));
        else {
          checks.push({
            type: 'uses', blocks: group ? group[2] : [c.what], min,
            fail: (group ? group[3] : 'Try using the block “' + blockLabel(spec) + '”.') + (min > 1 ? ' Use it ' + min + ' times.' : '')
          });
        }
      } else if (c.kind === 'size') {
        const max = number('max', 'the most blocks', 1, 1000);
        checks.push({ type: 'size', max, fail: 'Your program has {got} blocks. Try to use ' + max + ' or fewer.' });
      } else if (c.kind === 'finishes') {
        runChecks.push({ type: 'finishes', fail: 'The program did not come to an end.' });
      }
    });
    if (!state.checks.length) wrong('Add at least one check, so that Clackety knows when it is solved.', 'tch-add');

    const starter = C.util.clone(project);
    starter.title = (title || 'My challenge').slice(0, 60);
    if (!state.keepBlocks) {
      for (const s of starter.sprites) {
        s.blocks = { languageVersion: 0, blocks: [] };
        s.comments = [];
      }
    }
    const allowed = state.limit ? state.allowed.filter(t => C.Blocks.get(t)) : null;
    if (allowed) {
      const kept = typesUsed(starter);
      if (!allowed.length) wrong('Tick the blocks learners may use, or choose “All blocks”.', 'tch-limit');
      else if (!HATS.some(t => allowed.includes(t) || kept.has(t))) {
        wrong('Tick a starting block, such as “when Go is pressed”, or learners cannot run anything.', 'tch-limit');
      }
    }
    const seconds = Number(state.seconds);
    if (!(seconds >= 1 && seconds <= 60)) wrong('Type a number of seconds from 1 to 60.', 'tch-seconds');
    if (errors.length) return { errors };

    const made = C.Validate.challenge({
      format: 'clackety-challenge', version: 1, id: state.id, kind: 'challenge',
      title, level: state.level, concepts: [], goal,
      hints: state.hints.map(h => h.trim()).filter(Boolean),
      allowed, starter,
      runs: [{ seconds, seed: 1, answers: answersOf(), checks: runChecks }],
      checks,
      success: state.success.trim() || 'Well done. You solved it!'
    });
    if (!made.ok) return { errors: [{ text: made.message }] };
    return { challenge: made.challenge, project };
  }

  const starterPasses = challenge => C.Checker.check(challenge, C.util.clone(challenge.starter)).ok;
  const ALREADY = 'The starting project already passes, so learners have nothing to do. ' +
    'Change a check, or start without your blocks.';

  // ---------- messages under the form ----------

  function line(kind, text) {
    const icon = kind === 'ok' ? 'tick' : kind === 'bad' ? 'cross' : 'hint';
    return el('p', { class: 'tch-line is-' + kind }, [C.Icons.get(icon), el('span', { text })]);
  }

  function report(nodes) {
    ui.report.textContent = '';
    nodes.forEach(n => ui.report.appendChild(n));
    ui.report.scrollTop = 0;
    C.Shell.announce(ui.report.textContent);
  }

  // Builds the challenge, or says what is missing and goes to the first such box.
  function ready() {
    ui.form.querySelectorAll('[aria-invalid]').forEach(n => n.removeAttribute('aria-invalid'));
    const made = build();
    if (!made.errors) return made;
    report(made.errors.map(e => line('bad', e.text)));
    let first = null;
    for (const e of made.errors) {
      const node = e.field && ui.form.querySelector('#' + e.field);
      if (!node) continue;
      node.setAttribute('aria-invalid', 'true');
      first = first || node;
    }
    if (first) {
      const box = first.closest('details');
      if (box) box.open = true;
      first.focus();
      first.scrollIntoView({ block: 'center' });
    }
    return null;
  }

  function test() {
    const made = ready();
    if (!made) return;
    const out = [];
    const passes = starterPasses(made.challenge);
    out.push(passes ? line('bad', ALREADY) : line('ok', 'Good: the starting project does not pass yet.'));
    const mine = C.Checker.check(made.challenge, made.project);
    if (mine.ok) out.push(line('ok', 'Your project passes, so the challenge can be solved.'));
    else {
      out.push(line('bad', 'Your project, as it is now, does not pass:'));
      mine.results.filter(r => !r.ok).forEach(r => out.push(line('note', r.message)));
    }
    const used = typesUsed(made.project);
    const allowed = made.challenge.allowed;
    if (allowed) {
      const kept = typesUsed(made.challenge.starter);
      const missing = Array.from(used).filter(t => !allowed.includes(t) && !kept.has(t) && C.Blocks.get(t));
      if (missing.length) {
        out.push(line('note', 'Your project uses blocks that learners are not given: ' +
          missing.map(t => '“' + blockLabel(C.Blocks.get(t)) + '”').join(', ') + '.'));
      }
    }
    if (HANDS_ON.some(t => used.has(t))) {
      out.push(line('note', 'The check cannot press keys or use the pointer. Test things that happen after “when Go is pressed”.'));
    }
    report(out);
  }

  function save() {
    const made = ready();
    if (!made) return;
    C.Files.saveChallenge(made.challenge);
    const out = [line('ok', 'Saved as a file. Learners open it with Project, then Open.')];
    if (starterPasses(made.challenge)) out.push(line('bad', ALREADY));
    report(out);
  }

  const saveButton = () => button('tch-save-instead', 'download', 'Save as a file', save);

  async function copyLink() {
    const made = ready();
    if (!made) return;
    const link = C.ShareLink.urlFor(made.challenge);
    const passes = starterPasses(made.challenge);
    if (!link.url) {
      report([line('bad', link.message), saveButton()]);
      return;
    }
    let copied = false;
    try {
      await navigator.clipboard.writeText(link.url);
      copied = true;
    } catch (err) { /* not allowed here: the link is shown to be copied by hand */ }
    if (!ui) return;
    const box = el('input', { type: 'text', id: 'tch-link', readonly: true, 'aria-label': 'Challenge link', value: link.url });
    const out = [line(copied ? 'ok' : 'note', copied ? 'Link copied. Paste it where your learners will see it.'
      : 'Copy the link in this box (Ctrl+C, or ⌘C on a Mac).'), box];
    if (link.message) out.push(line('note', link.message), saveButton());
    if (location.protocol === 'file:') {
      out.push(line('note', 'Clackety is open from a file on this computer, so the link may not work elsewhere. Share the file instead.'));
    }
    if (passes) out.push(line('bad', ALREADY));
    report(out);
    box.focus();
    box.select();
  }

  async function tryIt() {
    const made = ready();
    if (!made) return;
    const challenge = made.challenge;
    shown.close();
    const now = C.ChallengePanel.current;
    if (now && now.id === challenge.id) await C.ChallengePanel.close();
    await C.Storage.remove('learn:' + challenge.id);      // always try it from the new starting project
    await C.ChallengePanel.open(challenge);
    C.Shell.announce('Trying your challenge. Press “Back to the form” when you have finished.');
  }

  // While the teacher's own challenge is open, its panel has a way back.
  function addWayBack(detail) {
    if (!state || detail.challenge.id !== state.id) return;
    const row = document.querySelector('#panel-challenge .ch-actions');
    if (!row) return;
    row.insertBefore(button('tch-back', 'teacher', 'Back to the form', open), row.firstChild);
  }

  // ---------- the form ----------

  function button(id, icon, text, fn, extra) {
    const b = el('button', { type: 'button', id, class: 'key' + (extra || '') },
      [icon ? C.Icons.get(icon) : null, el('span', { text })]);
    b.addEventListener('click', fn);
    return b;
  }

  function bind(input, object, key, after) {
    const event = input.tagName === 'SELECT' || input.type === 'checkbox' || input.type === 'radio' ? 'change' : 'input';
    input.addEventListener(event, function () {
      object[key] = input.value;
      input.removeAttribute('aria-invalid');
      lastRun = null;
      changed();
      if (after) after();
    });
    return input;
  }

  function field(id, label, object, key, props) {
    const p = Object.assign({ id, type: 'text', autocomplete: 'off' }, props);
    const tag = p.rows ? 'textarea' : 'input';
    if (p.rows) delete p.type;
    const input = el(tag, p);
    input.value = object[key] === undefined ? '' : object[key];
    bind(input, object, key);
    return el('div', { class: 'tch-field' }, [el('label', { for: id, text: label }), input]);
  }

  function select(id, label, object, key, options, after) {
    const input = el('select', { id });
    const value = String(object[key]);
    const flat = [];
    for (const o of options) {
      if (o.group) {
        input.appendChild(el('optgroup', { label: o.group }, o.options.map(x => el('option', { value: x[0], text: x[1] }))));
        flat.push(...o.options);
      } else {
        input.appendChild(el('option', { value: o[0], text: o[1] }));
        flat.push(o);
      }
    }
    if (!flat.some(o => String(o[0]) === value)) {
      input.appendChild(el('option', { value, text: value ? value + ' (not in this project)' : '(choose)' }));
    }
    input.value = value;
    bind(input, object, key, after);
    return el('div', { class: 'tch-field' }, [el('label', { for: id, text: label }), input]);
  }

  function radios(name, legend, value, options, pick) {
    return el('fieldset', { class: 'tch-set' }, [el('legend', { text: legend })].concat(options.map(function (o) {
      const input = el('input', { type: 'radio', name, id: name + '-' + o[0], value: o[0] });
      input.checked = o[0] === value;
      input.addEventListener('change', function () { pick(o[0]); changed(); });
      return el('label', { class: 'check', for: name + '-' + o[0] }, [input, el('span', { text: o[1] })]);
    })));
  }

  // ----- blocks learners may use -----

  function drawBlocks(focusId) {
    const host = ui.blocks;
    host.textContent = '';
    host.hidden = !state.limit;
    if (!state.limit) return;
    const chosen = new Set(state.allowed);
    const set = function (types, on) {
      for (const t of types) if (on) chosen.add(t); else chosen.delete(t);
      state.allowed = Array.from(chosen);
      changed();
    };
    host.appendChild(el('p', { class: 'hint-text', text: 'Learners see only the ticked blocks.' }));
    host.appendChild(button('tch-mine', 'tick', 'Tick just the blocks my project uses', function () {
      state.allowed = Array.from(typesUsed(currentProject())).filter(t => C.Blocks.get(t));
      if (!HATS.some(t => state.allowed.includes(t))) state.allowed.push('ev_go');
      changed();
      drawBlocks('tch-mine');
    }));
    for (const cat of C.Blocks.categories) {
      const specs = C.Blocks.byCategory(cat.id);
      const types = specs.map(s => s.type);
      const count = () => cat.name + ': ' + types.filter(t => chosen.has(t)).length + ' of ' + types.length;
      const listId = 'tch-list-' + cat.id;
      const name = el('span', { text: count() });
      const toggle = el('button', {
        type: 'button', class: 'key tch-cat-name', id: 'tch-cat-' + cat.id, 'aria-controls': listId,
        'aria-expanded': String(openCats.has(cat.id))
      }, [C.Icons.get('chevron-down'), name]);
      const list = el('div', { class: 'tch-list', id: listId }, specs.map(function (spec) {
        const input = el('input', { type: 'checkbox', id: 'tch-b-' + spec.type, value: spec.type });
        input.checked = chosen.has(spec.type);
        input.addEventListener('change', function () {
          set([spec.type], input.checked);
          name.textContent = count();
        });
        return el('label', { class: 'check' }, [input, el('span', { text: blockLabel(spec) })]);
      }));
      list.hidden = !openCats.has(cat.id);
      toggle.addEventListener('click', function () {
        list.hidden = !list.hidden;
        if (list.hidden) openCats.delete(cat.id); else openCats.add(cat.id);
        toggle.setAttribute('aria-expanded', String(!list.hidden));
      });
      const every = function (on, word) {
        const b = button('tch-' + word.toLowerCase() + '-' + cat.id, null, word, function () {
          set(types, on);
          name.textContent = count();
          list.querySelectorAll('input').forEach(i => { i.checked = on; });
        });
        b.setAttribute('aria-label', word + ' ' + cat.name + ' blocks');
        return b;
      };
      const row = el('div', { class: 'tch-cat' }, [toggle, every(true, 'All'), every(false, 'None'), list]);
      row.style.setProperty('--tch-cat', 'var(--cat-' + cat.id + ')');
      host.appendChild(row);
    }
    if (focusId) host.querySelector('#' + focusId).focus();
  }

  // ----- checks -----

  function checkFields(c, i, project) {
    const id = key => 'tch-c' + i + '-' + key;
    const names = list => list.map(n => [n, n]);
    if (c.kind === 'sprite') {
      return [
        select(id('sprite'), 'Sprite', c, 'sprite', names(spriteNames(project)), function () {
          lastRun = null;
          Object.assign(c, endOfSprite(c.sprite));
          changed();
          drawChecks(id('sprite'));
        }),
        field(id('x'), 'x', c, 'x', { inputmode: 'text', size: 5 }),
        field(id('y'), 'y', c, 'y', { inputmode: 'text', size: 5 }),
        field(id('tol'), 'How close', c, 'tol', { inputmode: 'numeric', size: 4 })
      ];
    }
    if (c.kind === 'variable') {
      if (!variableNames(project).length) {
        return [el('p', { class: 'cl-error', id: id('name'), tabindex: '-1', text: 'This project has no variables. Make one in Data first.' })];
      }
      return [
        select(id('name'), 'Variable', c, 'name', names(variableNames(project))),
        select(id('op'), 'Test', c, 'op', OPS),
        field(id('value'), 'Value', c, 'value')
      ];
    }
    if (c.kind === 'says') {
      return [
        select(id('sprite'), 'Who', c, 'sprite', [['', 'Any sprite']].concat(names(spriteNames(project)))),
        select(id('match'), 'What is said', c, 'match', [['contains', 'includes'], ['is', 'is exactly']]),
        field(id('text'), 'Words', c, 'text', { maxlength: 100 })
      ];
    }
    if (c.kind === 'uses') {
      const options = GROUPS.map(g => [g[0], g[1]]).concat(C.Blocks.categories.filter(cat => cat.id !== 'myblocks')
        .map(cat => ({ group: cat.name, options: C.Blocks.byCategory(cat.id).map(s => [s.type, blockLabel(s)]) })));
      return [
        select(id('what'), 'Must use', c, 'what', options),
        field(id('min'), 'At least this many', c, 'min', { inputmode: 'numeric', size: 4 })
      ];
    }
    if (c.kind === 'size') {
      return [field(id('max'), 'Most blocks (starting blocks not counted)', c, 'max', { inputmode: 'numeric', size: 4 })];
    }
    return [el('p', { class: 'hint-text', text: 'Nothing to fill in. A “keep going forever” program will not pass.' })];
  }

  function drawChecks(focusId) {
    const project = currentProject();
    ui.checks.textContent = '';
    state.checks.forEach(function (c, i) {
      const title = KINDS.find(k => k[0] === c.kind)[1];
      const remove = button('tch-c' + i + '-remove', 'trash', 'Remove', function () {
        state.checks.splice(i, 1);
        changed();
        drawChecks('tch-add');
      });
      remove.setAttribute('aria-label', 'Remove check ' + (i + 1));
      ui.checks.appendChild(el('li', { class: 'tch-check', 'data-kind': c.kind }, [
        el('div', { class: 'tch-check-head' }, [el('strong', { text: (i + 1) + '. ' + title }), remove]),
        el('div', { class: 'tch-check-fields' }, checkFields(c, i, project))
      ]));
    });
    if (focusId) {
      const node = ui.form.querySelector('#' + focusId);
      if (node) node.focus();
    }
  }

  function form() {
    const project = currentProject();
    const used = typesUsed(project);
    const hasBlocks = used.size > 0;

    // Buttons, not a drop-down list: arrow keys on a closed list would add a check at every press.
    const add = el('div', { class: 'tch-add', role: 'group', 'aria-label': 'Add a check' }, KINDS.map(function (kind, i) {
      return button(i ? 'tch-add-' + kind[0] : 'tch-add', 'plus', kind[1], function () {
        if (state.checks.length >= 8) {
          report([line('note', 'Eight checks is the most.')]);
          return;
        }
        state.checks.push(newCheck(kind[0]));
        changed();
        drawChecks();
        const added = ui.checks.lastChild;
        added.scrollIntoView({ block: 'nearest' });
        const first = added.querySelector('input, select');
        if (first) first.focus();
      });
    }));
    ui.checks = el('ol', { class: 'tch-checks', 'aria-label': 'Checks' });
    ui.blocks = el('div', { class: 'tch-blocks', id: 'tch-blocks' });

    const level = select('tch-level', 'Level', state, 'level', LEVELS.map((n, i) => [i + 1, (i + 1) + ': ' + n]),
      function () { state.level = Number(state.level); remember(); });
    const more = el('details', { class: 'tch-more' }, [
      el('summary', { text: 'More options' }),
      level,
      field('tch-success', 'Message when solved', state, 'success', { maxlength: 600, placeholder: 'Well done. You solved it!' }),
      field('tch-seconds', 'Seconds the program runs when checked', state, 'seconds', { inputmode: 'numeric', size: 4 })
    ]);

    return el('div', { class: 'tch' }, [
      el('p', { class: 'tch-intro', text: 'Make a challenge from the project on screen (“' + project.title +
        '”). First build a working answer, then fill this in. Your project is not changed.' }),
      field('tch-title', 'Title', state, 'title', { maxlength: 60 }),
      field('tch-goal', 'Goal: what should learners make happen?', state, 'goal', { rows: 3, maxlength: 600 }),
      el('fieldset', { class: 'tch-set' }, [el('legend', { text: 'Hints (optional, each gives a bit more help)' })]
        .concat([0, 1, 2].map(i => field('tch-hint' + (i + 1), 'Hint ' + (i + 1), state.hints, i, { maxlength: 300 })))),
      radios('tch-start', 'Learners start with', state.keepBlocks ? 'keep' : 'empty', [
        ['empty', 'my sprites and backdrop, but no blocks'],
        ['keep', 'my sprites, backdrop and blocks' + (hasBlocks ? '' : ' (there are none yet)')]
      ], v => { state.keepBlocks = v === 'keep'; }),
      radios('tch-limit', 'Blocks learners may use', state.limit ? 'some' : 'all', [
        ['all', 'All blocks'], ['some', 'Only the ones I tick']
      ], function (v) {
        state.limit = v === 'some';
        if (state.limit && !state.allowed.length) {
          state.allowed = Array.from(used).filter(t => C.Blocks.get(t));
          if (!state.allowed.includes('ev_go')) state.allowed.push('ev_go');
        }
        drawBlocks();
      }),
      ui.blocks,
      el('fieldset', { class: 'tch-set' }, [
        el('legend', { text: 'Checks: it is solved when all of these are true' }),
        el('p', { class: 'hint-text', text: 'Boxes are filled in from what your project does now. Change them if you need to.' }),
        ui.checks,
        el('p', { class: 'tch-add-title', text: 'Add a check:' }),
        add
      ]),
      used.has('se_ask') || state.answers
        ? field('tch-answers', 'Answers to type when the program asks (one on each line)', state, 'answers', { rows: 2 })
        : null,
      more,
      el('div', { class: 'tch-others' }, [
        button('tch-new', 'plus', 'Start a new form', async function () {
          const yes = await C.Dialogs.confirm({
            title: 'Start a new form?', message: 'What is typed in this form will be cleared. Your project is not changed.',
            ok: 'Clear the form', cancel: 'Keep it', danger: true
          });
          if (!yes) return;
          state = blank();
          remember();
          const old = shown;
          old.close();
          await old.closed;     // until then the old form still counts as open
          open();
        }),
        button('tch-open', 'upload', 'Open a challenge file', function () {
          shown.close();
          C.Files.openDialog();
        })
      ])
    ]);
  }

  async function open() {
    if (shown) return;
    C.Player.stop();
    // Trying this challenge: go back first, so the form is about the teacher's own project.
    const now = C.ChallengePanel.current;
    if (now && now.id === state.id) await C.ChallengePanel.close();
    if (shown) return;
    const project = currentProject();
    if (!state.title && project.title !== C.Store.newProject().title) state.title = project.title;
    lastRun = null;

    ui = {};
    ui.form = form();
    ui.report = el('div', { class: 'tch-report', id: 'tch-report' });
    const foot = el('div', { class: 'tch-foot' }, [
      ui.report,
      el('div', { class: 'tch-actions' }, [
        button('tch-test', 'tick', 'Test it', test),
        button('tch-try', 'go', 'Try it', tryIt),
        button('tch-save', 'download', 'Save as a file', save),
        button('tch-copy', 'link', 'Copy link', copyLink, ' key-primary'),
        button('tch-close', 'close', 'Close', function () { shown.close(); })
      ])
    ]);
    const body = el('div', {}, [ui.form, foot]);
    drawBlocks();
    shown = C.Dialogs.open({ title: 'Teacher tools', body, className: 'teacher-dialog' });
    drawChecks();
    shown.closed.then(function () { shown = null; ui = null; });
  }

  function init() {
    state = restored(C.Storage.getPref('teacher', null));
    document.getElementById('btn-teacher').addEventListener('click', function () { open(); });
    C.Bus.on('learn:opened', addWayBack);
    // A link pasted into a tab that already has Clackety open. The form gets out of its way first:
    // this listener has to come before the one that takes the link off the address.
    window.addEventListener('hashchange', function () {
      if (shown && location.hash.indexOf('#c=') === 0) shown.close();
    });
    C.ShareLink.listen();
  }

  C.Teacher = { init, open };
})(globalThis.Clackety = globalThis.Clackety || {});
