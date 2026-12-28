/* Writes the Clackety projects of "Code with Clackety" (/clackety-course/) to files/clackety-course/<name>.clackety.json.
   They are made with Clackety's own builder (C.Build) from clackety/, so they always fit the tool. A lesson task starts from one project and
   its model answer is another: see "start" and "answer" in scripts/make_clackety_course.py. Never edit the JSON: change this and run
   node scripts/make_clackety_projects.js */
'use strict';
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), app = path.join(root, 'clackety'), out = path.join(root, 'files', 'clackety-course');
const C = require('./clackety_node.js')(app);
const B = C.Build, b = B.b;

// ---------- Short names for blocks ----------
const go = () => b('ev_go'), hear = m => b('ev_message', { MESSAGE: m }), send = m => b('ev_send', { MESSAGE: m });
const get = v => b('va_get', { VAR: v }), set = (v, x) => b('va_set', { VAR: v, VALUE: x }), add = (v, x) => b('va_add', { VAR: v, AMOUNT: x });
const say = (t, s) => b('lo_say_for', { TEXT: t, SECS: s }), sayOn = t => b('lo_say', { TEXT: t });
const jump = (x, y) => b('mo_jump_xy', { X: x, Y: y }), forward = d => b('mo_forward', { DISTANCE: d });
const wear = c => b('lo_costume', { COSTUME: c }), next = () => b('lo_next_costume'), wait = s => b('ct_wait', { SECS: s });
const repeat = (n, body) => b('ct_repeat', { TIMES: n, DO: body }), forever = body => b('ct_forever', { DO: body });
const until = (cond, body) => b('ct_until', { COND: cond, DO: body }), when = (cond, body) => b('ct_if', { COND: cond, DO: body });
const either = (cond, yes, no) => b('ct_if_else', { COND: cond, DO: yes, ELSE: no });
const less = (x, y) => b('op_less', { A: x, B: y }), more = (x, y) => b('op_greater', { A: x, B: y });
const and = (x, y) => b('op_and', { A: x, B: y }), or = (x, y) => b('op_or', { A: x, B: y }), not = x => b('op_not', { A: x });
const random = (x, y) => b('op_random', { A: x, B: y }), join = (x, y) => b('op_join', { A: x, B: y });
const touching = t => b('se_touch_sprite', { TARGET: t }), key = k => b('se_key', { KEY: k }), held = () => b('se_mouse_down');
const play = s => b('sn_play', { SOUND: s }), show = () => b('lo_show'), hide = () => b('lo_hide');
const clone = () => b('ct_clone', { TARGET: '_me_' }), born = () => b('ct_clone_start'), gone = () => b('ct_clone_remove');
const put = (item, list) => b('li_add', { ITEM: item, LIST: list }), empty = list => b('li_clear', { LIST: list });
const item = (n, list) => b('li_item', { N: n, LIST: list }), count = list => b('li_length', { LIST: list });
const myX = () => b('mo_x'), myY = () => b('mo_y'), bounce = () => b('mo_bounce'), heading = a => b('mo_set_heading', { ANGLE: a });
const variable = (name, more) => Object.assign({ name, kind: 'variable', value: 0 }, more);
const list = (name, more) => Object.assign({ name, kind: 'list', value: [] }, more);

const projects = {};
const save = (name, spec) => { projects[name] = B.project(spec); };

// ====================== 1. Basic ======================
const PLAIN = { backdrop: 'plain' };
const hello = (a, c) => [[go(), say(a, 2), forward(150), say(c, 2)]];
save('first-program', { ...PLAIN, title: 'My first program', sprites: [B.sprite({ asset: 'tock', scripts: hello('Hello! I am Tock.', 'I follow my blocks.') })] });
save('first-program-done', { ...PLAIN, title: 'My first program', sprites: [B.sprite({ asset: 'tock', scripts: hello('Good morning, everyone!', 'I follow my blocks.') })] });
const SPIN = () => B.sprite({ asset: 'tock', x: -120, scripts: [[go(), forever([b('mo_right', { ANGLE: 5 })])]] });
save('tour', { ...PLAIN, title: 'Tour', sprites: [SPIN(), B.sprite({ asset: 'moth', x: 120 })] });
save('blank', { ...PLAIN, title: 'My project', sprites: [B.sprite({ asset: 'tock' })] });
save('practice-done', { ...PLAIN, title: 'My project', sprites: [B.sprite({ asset: 'tock', scripts: [[go(), say('One', 1), say('Two', 1), forward(50)]] })] });
save('postcard', { ...PLAIN, title: 'My project', sprites: [B.sprite({ asset: 'tock', scripts: [[go(), say('Wish you were here!', 2)]] })] });
save('postcard-done', { ...PLAIN, title: 'Postcard', sprites: [B.sprite({ asset: 'tock', scripts: [[go(), say('Wish you were here!', 2)]] })] });

const MEADOW = { title: 'Meadow Show', backdrop: 'meadow', stage: { backdrops: ['plain', 'meadow'] } };
const intro = [go(), jump(-220, -95), say('Welcome to the Meadow Show!', 2), say('Watch me walk.', 2)];
const walk = repeat(10, [wear('step'), forward(20), wait(0.1), wear('idle'), forward(20), wait(0.1)]);
const flap = [go(), repeat(20, [next(), wait(0.2)])];
save('meadow-0', { ...PLAIN, title: 'Meadow Show', sprites: [B.sprite({ asset: 'tock' })] });
save('meadow-1', { ...MEADOW, sprites: [B.sprite({ asset: 'tock', scripts: [intro] })] });
save('meadow-2', { ...MEADOW, sprites: [B.sprite({ asset: 'tock', scripts: [[...intro, walk]] })] });
save('meadow-3', { ...MEADOW, sprites: [B.sprite({ asset: 'tock', scripts: [[...intro, walk]] }),
  B.sprite({ asset: 'moth', size: 70, x: 120, scripts: [[go(), jump(-250, 120), play('whoosh'), b('mo_slide_xy', { X: 230, Y: 120, SECS: 3 })], flap] })] });
save('meadow-4', { ...MEADOW, sprites: [
  B.sprite({ asset: 'tock', scripts: [[...intro, walk, say('Click my friends! Press space!', 3)],
    [b('ev_key', { KEY: 'space' }), wear('cheer'), b('sn_play_wait', { SOUND: 'ding' }), wear('idle')]] }),
  B.sprite({ asset: 'moth', size: 70, x: 120, scripts: [[go(), b('lo_set_size', { SIZE: 70 }), jump(-250, 120), play('whoosh'), b('mo_slide_xy', { X: 230, Y: 120, SECS: 3 })], flap,
    [b('ev_click'), play('boing'), b('lo_add_size', { SIZE: 20 })]] }),
  B.sprite({ asset: 'bramble', size: 60, x: -60, y: -150, scripts: [[b('ev_click'), wear('curled'), wait(1), wear('walk')]] })] });

// ====================== 2. Intermediate: Star Post ======================
const post = stage => {
  const n = k => stage >= k;
  const start = n(7) ? hear('start') : go();
  const spent = () => less(get('fuel'), 1);
  const steer = [['up arrow', 'up', 90], ['down', 'down', 270], ['left', 'left', 180], ['right', 'right', 0]].map(k => when(key(k[1]), [heading(k[2]), forward(5)]));
  const comet = [], gem = [], murk = [];
  const setUp = [set('score', 0), set('fuel', 900), jump(0, 0)];
  const fly = n(4) ? [until(spent(), [...steer, bounce(), add('fuel', -1)]), say('Out of fuel!', 2), ...(n(6) ? [send('game over')] : [])] : n(2) ? [forever([...steer, bounce()])] : [];
  if (n(7)) comet.push([go(), ...setUp, b('se_ask', { QUESTION: 'What is your name, pilot?' }), send('start')], [start, ...fly]);
  else if (n(1)) comet.push([go(), ...setUp, ...fly]);
  if (n(1)) comet.push([b('ev_key', { KEY: 'space' }), forward(60), add('fuel', -50)]);
  if (n(6)) comet.push([hear('game over'), ...(n(7) ? [say(join(b('se_answer'), join(' got gems: ', get('score'))), 3)] : []),
    either(more(get('score'), 9), [sayOn('You are a star pilot!')], [sayOn('Press Go to try again.')])]);
  const collect = forever([when(touching('Comet'), [add('score', 1), play('coin'), jump(random(-280, 280), random(-160, 160))])]);
  if (n(7)) gem.push([go(), show()], [start, collect]);
  else if (n(6)) gem.push([go(), show(), collect]);
  else if (n(3)) gem.push([go(), collect]);
  const chase = until(spent(), [b('mo_look_at', { TARGET: 'Comet' }), forward(2), either(touching('Comet'), [wear('grab'), add('fuel', -5)], [wear('drip')])]);
  if (n(7)) murk.push([go(), show(), jump(-250, -130), wait(0.1)], [start, chase]);
  else if (n(6)) murk.push([go(), show(), jump(-250, -130), wait(0.1), chase]);
  else if (n(5)) murk.push([go(), jump(-250, -130), wait(0.1), chase]);
  if (n(6)) { gem.push([hear('game over'), hide()]); murk.push([hear('game over'), hide()]); }
  return {
    title: 'Star Post', backdrop: 'night',
    names: n(1) ? [variable('score'), variable('fuel')].concat(n(6) ? [{ name: 'game over', kind: 'message' }] : [], n(7) ? [{ name: 'start', kind: 'message' }] : []) : [{ name: 'go', kind: 'message' }],
    sprites: [B.sprite({ asset: 'gem', x: 150, y: 60, size: 60, scripts: gem }),
      B.sprite({ asset: 'murk', x: -250, y: -130, size: 70, turnStyle: n(5) ? 'flip' : 'spin', scripts: murk }),
      B.sprite({ asset: 'comet', size: 70, scripts: comet })]
  };
};
for (let k = 0; k <= 7; k++) save('post-' + k, post(k));

// ====================== 3. Advanced: Moth Rescue ======================
const NAMES = ['Luna', 'Dusty', 'Fern', 'Olive'];
const rescue = stage => {
  const n = k => stage >= k;
  const enough = () => or(less(get('lives'), 1), more(count('rescued'), 4));
  const someone = () => item(random(1, count('names')), 'names');
  const edge = () => more(myX(), 330);
  const rollCall = b('ct_count', { VAR: 'n', FROM: 1, TO: count('names'), DO: [say(item(get('n'), 'names'), 1)] });
  const juno = [go(), empty('names'), ...NAMES.map(name => put(name, 'names')), ...(n(3) ? [empty('rescued')] : []), ...(n(5) ? [set('lives', 3)] : []), rollCall,
    ...(n(6) ? [b('ct_wait_until', { COND: enough() }), send('finish'), either(less(get('lives'), 1), [sayOn('The ink won. Press Go to try again.')], [sayOn(join('You rescued ', b('li_get', { LIST: 'rescued' })))])] : [])];
  const spawn = body => n(6) ? until(enough(), body) : repeat(12, body);
  const moth = [], murk = [], lantern = [];
  const fly = d => until(n(3) ? or(touching('Lantern'), edge()) : edge(), [forward(d), next(), wait(0.05)]);
  const caught = n(5) ? and(touching('Lantern'), not(held())) : touching('Lantern');
  const saved = n(3) ? [when(caught, [put(someone(), 'rescued'), play('coin')])] : [];
  if (n(4)) moth.push(
    [go(), hide(), spawn([B.call('send moth', { height: random(-60, 150), speed: random(4, 12) }), wait(1.5)])],
    B.define('send moth', [['height', 'number'], ['speed', 'number']], [jump(-340, B.arg('height')), set('my speed', B.arg('speed')), clone()]),
    [born(), show(), fly(get('my speed')), ...saved, gone()]);
  else if (n(2)) moth.push([go(), hide(), spawn([clone(), wait(1.5)])], [born(), jump(-340, random(-60, 150)), show(), fly(8), ...saved, gone()]);
  if (n(3)) lantern.push([go(), forever([b('mo_jump_to', { TARGET: '_mouse_' }), ...(n(5) ? [either(held(), [wear('bright')], [wear('glint')])] : [])])]);
  if (n(5)) murk.push([go(), hide(), spawn([clone(), wait(3)])],
    [born(), jump(random(-280, 280), 215), show(), until(less(myY(), -190), [b('mo_add_y', { DY: -5 }), when(and(touching('Lantern'), not(held())), [add('lives', -1), play('zap'), gone()])]), gone()]);
  if (n(6)) { moth.push([hear('finish'), gone()]); murk.push([hear('finish'), gone()]); }
  return {
    title: 'Moth Rescue', backdrop: 'city',
    names: [...(n(1) ? [list('names', { show: false }), variable('n', { show: false })] : []), ...(n(3) ? [list('rescued')] : []),
      ...(n(4) ? [variable('my speed', { sprite: 'Moth', show: false })] : []), ...(n(5) ? [variable('lives')] : []), { name: n(6) ? 'finish' : 'go', kind: 'message' }],
    sprites: [B.sprite({ asset: 'juno', x: -260, y: -130, size: 80, scripts: n(1) ? [juno] : [] }), B.sprite({ asset: 'moth', y: 60, size: 70, scripts: moth }),
      B.sprite({ asset: 'murk', x: 120, y: 120, size: 60, scripts: murk }), B.sprite({ name: 'Lantern', asset: 'gem', y: -40, size: 60, scripts: lantern })]
  };
};
for (let k = 0; k <= 6; k++) save('rescue-' + k, rescue(k));

const roll = fixed => ({ ...PLAIN, title: 'Roll call', names: [list('names'), variable('n'), variable('total')], sprites: [B.sprite({ asset: 'juno', x: -120, y: -60, scripts: [
  [go(), empty('names'), ...NAMES.map(name => put(name, 'names')), set('total', 0),
    b('ct_count', { VAR: 'n', FROM: fixed ? 1 : 0, TO: count('names'), DO: [say(item(get('n'), 'names'), 1), fixed ? add('total', 1) : set('total', 1)] }),
    say(join('Moths: ', get('total')), 2)]] })] });
save('roll-call-bugs', roll(false));
save('roll-call-fixed', roll(true));

// ====================== 4. Final project: Treasure Dive ======================
const dive = stage => {
  const n = k => stage >= k;
  const over = () => or(less(get('air'), 1), less(get('lives'), 1));
  const KINDS = ['pearl', 'coin', 'shell', 'ruby'];
  const swim = [['left', 180], ['right', 0], ['up', 90], ['down', 270]].map(k => when(key(k[0]), [heading(k[1]), forward(6)]));
  const tock = [], gem = [], murk = [];
  if (n(1)) tock.push([go(), set('air', 900), set('lives', 3), empty('treasure'), empty('kinds'), ...KINDS.map(k => put(k, 'kinds')), jump(0, -60),
    ...(n(2) ? [b('se_ask', { QUESTION: 'What is your name, diver?' }), send('dive')] : [])]);
  if (n(2)) {
    tock.push([hear('dive'), until(over(), [...swim, bounce(), add('air', -1)]), send('surface')],
      [hear('surface'), say(join(b('se_answer'), join(' found: ', count('treasure'))), 3), either(more(count('treasure'), 4), [sayOn('What a haul!')], [sayOn('Press Go to dive again.')])]);
  }
  if (n(3)) {
    gem.push([go(), hide()], [hear('dive'), until(over(), [B.call('drop gem', { place: random(-280, 280), speed: random(-5, -2) }), wait(2)])],
      B.define('drop gem', [['place', 'number'], ['speed', 'number']], [jump(B.arg('place'), 215), set('fall', B.arg('speed')), clone()]),
      [born(), show(), until(or(touching('Tock'), less(myY(), -180)), [b('mo_add_y', { DY: get('fall') })]),
        when(touching('Tock'), [put(item(random(1, count('kinds')), 'kinds'), 'treasure'), play('coin')]), gone()],
      [hear('surface'), gone()]);
  }
  if (n(4)) {
    murk.push([go(), hide()], [hear('dive'), until(over(), [clone(), wait(3)])],
      [born(), jump(-340, random(-150, 150)), show(), until(more(myX(), 330), [forward(5), when(and(touching('Tock'), not(key('space'))), [add('lives', -1), play('zap'), gone()])]), gone()],
      [hear('surface'), gone()]);
  }
  return {
    title: n(5) ? 'Ada’s Treasure Dive' : 'Treasure Dive', backdrop: 'seabed',
    names: n(1) ? [variable('air'), variable('lives'), list('treasure', { show: false }), list('kinds', { show: false }), ...(n(3) ? [variable('fall', { sprite: 'Gem', show: false })] : []), { name: 'dive', kind: 'message' }, { name: 'surface', kind: 'message' }] : [],
    sprites: [B.sprite({ asset: 'gem', x: 180, y: 120, size: 50, scripts: gem }), B.sprite({ asset: 'murk', x: -200, y: 120, size: 60, scripts: murk }),
      B.sprite({ asset: 'tock', y: -60, size: 70, turnStyle: 'flip', scripts: tock })]
  };
};
for (let k = 0; k <= 5; k++) save('dive-' + k, dive(k));

fs.mkdirSync(out, { recursive: true });
fs.readdirSync(out).filter(f => f.endsWith('.clackety.json')).forEach(f => fs.unlinkSync(path.join(out, f)));
for (const name of Object.keys(projects)) {
  const checked = C.Validate.project(projects[name]);
  if (!checked.ok || checked.notes.length) throw new Error(name + ': ' + (checked.message || checked.notes.join(' ')));
  fs.writeFileSync(path.join(out, name + '.clackety.json'), JSON.stringify(projects[name]) + '\n');
}
console.log(Object.keys(projects).length + ' projects written to files/clackety-course');
