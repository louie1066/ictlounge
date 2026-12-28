/* Clackety: runs a compiled project. Never touches the page or Blockly (docs/RUNTIME.md).
   Every running script is a generator (a "thread"), so it can stop part way and carry on later. */
(function (C) {
  'use strict';

  const MAX_CLONES = 300;
  const MAX_LOG = 5000;
  const LIMIT_X = 380;
  const LIMIT_Y = 260;
  const MAX_OPS = 20000;     // blocks one script may run in one go before it counts as over budget
  const MAX_JOINERS = 5000;  // scripts that may be started and run inside one pass
  const EPS = 1e-6;          // ticks are 1/30 s, which adds up to a tiny bit less than whole seconds
  const KEYS = new Set(['space', 'up', 'down', 'left', 'right', 'enter'].concat('abcdefghijklmnopqrstuvwxyz0123456789'.split('')));

  const MESSAGES = {
    'divide-zero': () => "You can't divide by 0, so the answer used was 0.",
    'list-index': i => i.n === undefined ? i.list + ' has no item with that number.' : i.list + ' has no item ' + i.n + '.',
    'list-full': i => i.list + ' is full (10,000 items).',
    'clone-limit': () => 'There are already 300 clones, so no more were made.',
    'too-deep': i => i.block + ' kept calling itself, so this script was stopped.',
    'missing-costume': () => 'That costume or backdrop is no longer in the project.',
    'missing-sprite': () => 'That sprite is no longer in the project.',
    'no-action': () => 'Clackety does not know this block, so it was skipped.',
    'unknown-block': () => 'Clackety does not know this block, so it was skipped.',
    'internal': () => 'Something went wrong in this block, so its script was stopped.'
  };

  const nullPen = () => ({ canvas: null, clear() {}, line() {}, stamp() {} });
  function nullAudio() {
    const duration = id => {
      const sound = C.Assets && C.Assets.sound ? C.Assets.sound(id) : null;
      return sound ? sound.duration || 0 : 0;
    };
    return { unlock() {}, play: duration, note: (midi, secs) => secs, stopAll() {}, duration };
  }

  const noEffects = () => ({ colour: 0, see_through: 0, brightness: 0 });
  const noSoundEffects = () => ({ pitch: 0, pan: 0 });
  const nullMic = () => ({ level: () => 0, stop() {} });

  // What the pen paints with: its colour, with see-through added when there is any.
  C.penPaint = function (pen) {
    if (!pen.seeThrough) return pen.colour;
    return pen.colour + Math.round(255 * (1 - pen.seeThrough / 100)).toString(16).padStart(2, '0');
  };

  // ---------- What an action gets to work with ----------

  class Ctx {
    constructor(rt, thread, node) {
      this.rt = rt;
      this.thread = thread;
      this.target = thread.target;
      this.node = node;
    }

    // Works out an input now. undefined = nothing plugged in.
    _value(name) {
      const input = this.node.inputs[name];
      if (!input) return undefined;
      if ('lit' in input) return input.lit;
      const rt = this.rt;
      const fn = C.Actions.get(input.type, 'reporter');
      if (!fn) { rt.warn('no-action', input, this.target); return undefined; }
      const before = rt._node;
      rt._node = input;
      rt._count(input.type);
      const value = fn(new Ctx(rt, this.thread, input));
      rt._node = before;
      return value;
    }

    num(name) { return C.Coerce.num(this._value(name)); }
    text(name) { return C.Coerce.text(this._value(name)); }
    bool(name) { return C.Coerce.bool(this._value(name)); }
    any(name) {
      const v = this._value(name);
      if (typeof v === 'number') return C.Coerce.num(v);
      return typeof v === 'string' || typeof v === 'boolean' ? v : '';
    }
    field(name) { return this.node.fields[name]; }

    // The rest are for generators, used with yield*.
    *body(name) { return yield* runStack(this.rt, this.thread, this.node.stacks[name] || []); }
    *run(nodes) { return yield* runStack(this.rt, this.thread, nodes); }
    // A yield that lets the stage be drawn. Inside "run without redrawing" it is left out while there is time.
    *turn(kind) {
      if (kind !== 'tick' && this.thread.warp && !this.rt.stepping && !this.rt.overBudget()) return;
      yield kind === 'loop' ? 'tick' : kind;   // 'loop' is a forever loop's turn
    }
    *again(kind) {
      yield* this.turn(kind);
      if (this.rt.stepping) yield { step: this.node };
      this.rt.enter(this.node, this.thread);
    }
    *wait(seconds) {
      const rt = this.rt;
      const end = rt.time + Math.max(0, seconds);
      if (rt.stepping) rt.time = end;
      yield { wait: () => rt.stepping || rt.time + EPS >= end };
    }
    *until(fn) { if (!fn()) yield { wait: fn }; }
  }

  function* runStack(rt, thread, nodes) {
    for (const node of nodes) {
      const action = C.Actions.get(node.type, 'statement');
      if (!action) { rt.warn('no-action', node, thread.target); continue; }
      if (rt.stepping) yield { step: node };
      rt.enter(node, thread);
      const result = action(new Ctx(rt, thread, node));
      const end = result && typeof result.next === 'function' ? yield* result : result;
      if (end === 'END' || end === 'RETURN') return end;
      if (thread.done) return 'END'; // this block ended its own script, e.g. by sending the message that starts it
    }
    return undefined;
  }

  function* runScript(rt, thread) {
    if (rt.stepping) yield { step: thread.hat };
    rt.enter(thread.hat, thread);
    yield* runStack(rt, thread, thread.hat.body);
  }

  // ---------- The runtime ----------

  class Runtime {
    constructor(options) {
      const o = options || {};
      this.project = o.project || { sprites: [], names: [] };
      this.program = C.Compiler.compile(this.project);
      this.pen = o.pen || nullPen();
      this.audio = o.audio || nullAudio();
      this.world = o.world || C.Headless.world();
      this.mic = o.mic || nullMic();
      this.clock = o.clock || (() => new Date());
      this.random = o.random || Math.random;
      this._onEvent = o.onEvent || null;
      this._perfNow = o.perfNow || (() => performance.now());
      this._maxPasses = o.maxPasses || 10000;
      this.input = { keys: new Set(), x: 0, y: 0, down: false };
      this._fresh = new Set();    // keys pressed since the last tick
      this._tapped = new Set();   // those let go again before a tick could see them
      this.state = 'idle';
      this._setUp();
      if (this.world.attach) this.world.attach(this);
    }

    // Puts everything at the start set-up saved in the project.
    _setUp() {
      this.time = 0;
      this.timerStart = 0;
      this.lastAnswer = '';
      this.stepping = false;
      this.redraw = true;
      this.threads = [];
      this.asks = [];           // questions waiting for an answer; the first one is on show
      this._threadCount = 0;
      this._cloneCount = 0;
      this._warned = new Set();
      this._last = null;        // time of the last tick
      this._cursor = null;      // the thread to begin with next tick, after running out of time
      this._busy = false;       // a script is running now
      this._queue = null;       // threads of the pass now running
      this._thread = null;
      this._node = null;
      this._ops = 0;
      this._tickStart = 0;
      this._budget = Infinity;
      this._drag = null;        // the sprite being dragged: {target, dx, dy}
      this._wantStop = false;
      this._wantPause = false;
      this._changes = null;     // changes made by the block now being stepped
      this._listsBefore = null;
      this.log = {
        lines: [], says: [], messages: [], sounds: [], costumes: [], backdrops: [], path: {}, asked: [],
        ran: {}, clones: 0, stamps: 0, warnings: []
      };

      this.names = new Map();
      this.shown = new Set();   // ids of variables and lists whose box is on the stage
      this.vars = new Map();
      this.lists = new Map();
      const names = Array.isArray(this.project.names) ? this.project.names.filter(n => n && n.id) : [];
      for (const n of names) {
        this.names.set(n.id, n);
        if (n.kind !== 'message' && n.show) this.shown.add(n.id);
        if (!n.scope) this._addName(this, n);
      }

      const sprites = Array.isArray(this.project.sprites) ? this.project.sprites.filter(s => s && typeof s === 'object') : [];
      this.targets = sprites.map(sprite => {
        const target = this._makeTarget(sprite);
        for (const n of names) if (n.scope === sprite.id) this._addName(target, n);
        if (!target.isStage) this.log.path[target.id] = [[target.x, target.y, 0]];
        return target;
      });
      this.stage = this.targets.find(t => t.isStage) || null;
    }

    _addName(owner, n) {
      if (n.kind === 'variable') owner.vars.set(n.id, n.value === undefined || n.value === null ? 0 : n.value);
      else if (n.kind === 'list') owner.lists.set(n.id, Array.isArray(n.value) ? n.value.slice() : []);
    }

    _makeTarget(s) {
      const number = (v, fallback) => typeof v === 'number' && Number.isFinite(v) ? v : fallback;
      const costumes = Array.isArray(s.costumes) ? s.costumes : [];
      return {
        id: s.id, spriteId: s.id, name: s.name, isStage: s.kind === 'stage', isClone: false,
        x: number(s.x, 0), y: number(s.y, 0), heading: number(s.heading, 0), size: number(s.size, 100),
        visible: s.visible !== false, turnStyle: s.turnStyle || 'spin',
        costumes, costumeIndex: Math.max(0, costumes.findIndex(c => c.id === s.costume)),
        say: null, pen: { down: false, colour: '#1f5fa8', width: 3 }, volume: 100,
        effects: noEffects(), soundEffects: noSoundEffects(), draggable: false,
        above: new Set(),       // "goes above" hats whose value is now above
        vars: new Map(), lists: new Map(),
        running: new Map()      // hat → its running thread
      };
    }

    // ----- Go, Stop, pause -----

    start(options) {
      if (this.state !== 'idle') this.stop();
      this._setUp();
      for (const key of this._tapped) this.input.keys.delete(key);
      this._tapped.clear();
      this._fresh.clear();
      this.pen.clear();
      this.state = 'running';
      for (const w of this.program.warnings) this._warn(w.code, w.blockId, w.spriteId, {});
      this.stepping = !!(options && options.paused);
      for (const target of this.targets) this._startHats(target, h => h.type === 'ev_go');
      if (this.stepping) { this.state = 'paused'; this._settle(); }
    }

    stop() {
      if (this._busy) { this._wantStop = true; return; } // called by a script: happens when it lets go
      const wasActive = this.state !== 'idle';
      this._wantStop = false;
      this._wantPause = false;
      const hadAsk = this.asks.length > 0;
      this.asks = [];
      for (const thread of this.threads.slice()) this._end(thread);
      this.threads = [];
      this.state = 'idle';
      this.stepping = false;
      for (const target of this.targets.filter(t => t.isClone)) this.removeClone(target);
      for (const target of this.targets) {
        target.say = null;
        target.effects = noEffects();
        target.soundEffects = noSoundEffects();
      }
      this._drag = null;
      this.mic.stop();
      this.redraw = true;
      this.audio.stopAll();
      if (hadAsk) this._emit('answered', {});
      if (wasActive) this._emit('end', { reason: 'stopped' });
    }

    _finish() {
      this._drag = null;
      this.mic.stop();
      this.threads = [];
      this.state = 'idle';
      this.stepping = false;
      this._emit('end', { reason: 'finished' });
    }

    pause() {
      if (this.state !== 'running') return;
      if (this._busy) { this._wantPause = true; return; }
      this._wantPause = false;
      this.stepping = true;
      this.state = 'paused';
      this._settle();
    }

    resume() {
      if (this.state !== 'paused' || this._busy) return;
      this.stepping = false;
      this.state = 'running';
      this._last = null; // the time spent paused does not count
    }

    // ----- Scheduler -----

    tick(nowMs, budgetMs) {
      if (this.state !== 'running' || this._busy) return;
      const dt = this._last === null ? 0 : Math.min(0.1, Math.max(0, (nowMs - this._last) / 1000));
      this._last = nowMs;
      this.time += dt;
      this.redraw = false;
      this._budget = budgetMs === undefined ? 10 : budgetMs;
      this._tickStart = this._perfNow();
      this._busy = true;
      this._watch();

      for (const thread of this.threads.slice()) {
        if (thread.state === 'wait') this._checkWait(thread);
        else if (!thread.done) thread.state = 'ready';
      }
      let queue = this.threads.filter(t => t.state === 'ready');
      const from = queue.indexOf(this._cursor);
      if (from > 0) queue = queue.slice(from).concat(queue.slice(0, from));
      this._cursor = null;

      for (let pass = 1; ; pass++) {
        const finished = this._pass(queue);
        if (!finished || this._wantStop || this._wantPause || this.redraw || pass >= this._maxPasses) break;
        queue = queue.filter(t => t.state === 'pass');
        if (!queue.length) break;
        for (const thread of queue) thread.state = 'ready';
      }

      this._queue = null;
      this._busy = false;
      if (this._wantStop) { this.stop(); return; }
      for (const key of this._tapped) this.input.keys.delete(key);
      this._tapped.clear();
      this._fresh.clear();
      this.threads = this.threads.filter(t => !t.done);
      if (!this.threads.length && !this.program.listens) { this._finish(); return; }
      if (this._wantPause) this.pause();
    }

    // Runs every ready thread once. Scripts started meanwhile join the end of the queue.
    // Gives false when the time ran out before the end.
    _pass(queue) {
      this._queue = queue;
      const limit = queue.length + MAX_JOINERS;
      for (let i = 0; i < queue.length; i++) {
        if (queue[i].state !== 'ready') continue;
        this._run(queue[i]);
        if (this._wantStop || this._wantPause) return false;
        if (this._outOfTime() || i + 1 >= limit) {
          this._cursor = queue[i + 1] || null;
          return false;
        }
      }
      return true;
    }

    _outOfTime() { return this._perfNow() - this._tickStart >= this._budget; }

    // True when the script now running should give the others a turn soon.
    overBudget() { return !this.stepping && (this._ops > MAX_OPS || this._outOfTime()); }

    // Runs one thread until it yields or ends.
    _run(thread) {
      this._thread = thread;
      this._ops = 0;
      thread.state = 'running';
      thread.at = null;
      thread.deepest = thread.frames.length;
      let result = null;
      try {
        result = thread.gen.next();
      } catch (error) {
        this._failed(thread, error);
      }
      this._thread = null;
      this._node = null;
      if (thread.done) { thread.state = 'done'; this._close(thread); return; } // ended while it ran
      if (!result || result.done) { this._end(thread); return; }
      const token = result.value;
      if (token && token.wait) { thread.state = 'wait'; thread.waitFn = token.wait; }
      else if (token && token.step) { thread.state = 'step'; thread.at = token.step; }
      else thread.state = token === 'pass' ? 'pass' : 'tick';
    }

    _failed(thread, error) {
      // Calls inside calls, each with many blocks inside blocks, can use up the browser's own room before 200 calls.
      const outOfRoom = error && /call stack|too much recursion/i.test(error.message);
      if (outOfRoom && thread.lastCall && thread.deepest > 0) {
        this.warn('too-deep', thread.lastCall, thread.target);
      } else {
        console.error('Clackety: a script was stopped', error);
        this.warn('internal', this._node, thread.target);
      }
    }

    // Makes a waiting thread ready when what it waits for has happened.
    _checkWait(thread) {
      let ready = false;
      try {
        ready = thread.waitFn();
      } catch (error) {
        this._failed(thread, error);
        this._end(thread);
        return false;
      }
      if (ready) { thread.state = 'ready'; thread.waitFn = null; }
      return ready;
    }

    // Ends a thread at once, wherever it is.
    _end(thread) {
      if (thread.done) return;
      thread.done = true;
      thread.state = 'done';
      thread.at = null;
      if (thread.target.running.get(thread.hat) === thread) thread.target.running.delete(thread.hat);
      const asking = this.asks[0];
      this.asks = this.asks.filter(a => a.thread !== thread);
      if (asking && asking !== this.asks[0]) this._nextAsk();
      if (thread !== this._thread) this._close(thread);
    }

    _close(thread) {
      try { thread.gen.return(); } catch (error) { /* nothing more to do: the thread is gone */ }
    }

    endThreadsOf(target, except) {
      for (const thread of this.threads) if (thread.target === target && thread !== except) this._end(thread);
    }

    // ----- Starting scripts -----

    // Starts the hats that match. again: what to do if that script still runs ('restart' or 'ignore').
    _startHats(target, matches, again) {
      const compiled = this.program.targets[target.spriteId];
      const started = [];
      for (const hat of compiled ? compiled.hats : []) {
        if (!matches(hat)) continue;
        const running = target.running.get(hat);
        if (running && again === 'ignore') continue;
        if (running) this._end(running);
        const thread = {
          id: 't-' + (++this._threadCount), target, hat, state: 'ready', done: false,
          frames: [], warp: 0, deepest: 0, lastCall: null, at: null, waitFn: null, gen: null
        };
        thread.gen = runScript(this, thread);
        target.running.set(hat, thread);
        this.threads.push(thread);
        if (this._queue) this._queue.push(thread);
        started.push(thread);
      }
      return started;
    }

    // Starts matching hats everywhere: sprites first, then clones.
    _startEverywhere(matches, again) {
      const all = this.targets.filter(t => !t.isClone).concat(this.targets.filter(t => t.isClone));
      let started = [];
      for (const target of all) started = started.concat(this._startHats(target, matches, again));
      return started;
    }

    broadcast(nameId) {
      if (!nameId) return [];
      this.record('messages', { nameId, t: this.time });
      return this._startEverywhere(h => h.type === 'ev_message' && h.fields.MESSAGE === nameId, 'restart');
    }

    // Starts the scripts that wait for this backdrop and gives them back.
    backdropChanged(costumeId) {
      return this._startEverywhere(h => h.type === 'ev_backdrop' && h.fields.BACKDROP === costumeId, 'restart');
    }

    // ----- "goes above" hats and the microphone -----

    // 0 to 100. The microphone is only opened by the first call, so only a project that uses it asks for it.
    loudness() { return this.state === 'idle' ? 0 : this.mic.level(); }

    // Starts each "goes above" script whose value has just risen past its number.
    _watch() {
      if (!this.program.watches) return;
      for (const target of this.targets.slice()) {
        const compiled = this.program.targets[target.spriteId];
        for (const hat of compiled ? compiled.hats : []) {
          if (hat.type !== 'ev_above') continue;
          const limit = new Ctx(this, { target, hat, frames: [] }, hat).num('N');
          const value = hat.fields.WHAT === 'timer' ? this.time - this.timerStart : this.loudness();
          if (value <= limit) target.above.delete(hat);
          else if (!target.above.has(hat)) {
            target.above.add(hat);
            this._startHats(target, h => h === hat, 'ignore');
          }
        }
      }
    }

    // ----- Keys, pointer, answers -----

    keyDown(key) {
      key = String(key).toLowerCase();
      if (!KEYS.has(key) || (this.input.keys.has(key) && !this._tapped.has(key))) return;
      this._tapped.delete(key);
      this._fresh.add(key);
      this.input.keys.add(key);
      if (this.state === 'idle') return;
      this._startEverywhere(h => h.type === 'ev_key' && (h.fields.KEY === key || h.fields.KEY === 'any'), 'ignore');
      this._afterInput();
    }

    // A tap that is over before the next tick still counts as down for that tick.
    keyUp(key) {
      key = String(key).toLowerCase();
      if (this.state === 'running' && this._fresh.has(key)) this._tapped.add(key);
      else this.input.keys.delete(key);
    }

    pointerMove(x, y) {
      this.input.x = Math.min(C.STAGE.HALF_W, Math.max(-C.STAGE.HALF_W, C.Coerce.num(x)));
      this.input.y = Math.min(C.STAGE.HALF_H, Math.max(-C.STAGE.HALF_H, C.Coerce.num(y)));
      const drag = this._drag;
      if (drag && this.targets.includes(drag.target)) this.moveTo(drag.target, this.input.x + drag.dx, this.input.y + drag.dy);
    }

    // A sprite is following the pointer.
    get dragging() { return !!this._drag; }

    pointerDown(x, y) {
      this._drag = null;
      this.pointerMove(x, y);
      this.input.down = true;
      if (this.state === 'idle') return;
      const hit = this.world.hitTest(this.input.x, this.input.y);
      if (hit && hit.draggable) this._drag = { target: hit, dx: hit.x - this.input.x, dy: hit.y - this.input.y };
      this.clickTarget(hit || this.stage);
    }

    pointerUp() { this.input.down = false; this._drag = null; }

    clickTarget(target) {
      if (!target || this.state === 'idle') return;
      this._startHats(target, h => h.type === 'ev_click', 'restart');
      this._afterInput();
    }

    // While stepping, a script started by a key or click goes straight to its first step point.
    _afterInput() { if (this.stepping && !this._busy) this._settle(); }

    // The question now on show, or null.
    get asking() { return this.asks[0] || null; }

    // Queues a question. The script then waits until entry.done.
    ask(question, target, thread) {
      const entry = { question, targetId: target.id, thread, done: false };
      this.record('asked', { question, t: this.time });
      this.asks.push(entry);
      if (this.asks.length === 1) this._emit('ask', { question, targetId: target.id });
      return entry;
    }

    answer(text) {
      const entry = this.asks.shift();
      if (!entry) return;
      this.lastAnswer = C.Coerce.text(text).trim();
      entry.done = true;
      this._nextAsk();
      this._afterInput();
    }

    _nextAsk() {
      this._emit('answered', {});
      const next = this.asks[0];
      if (next) this._emit('ask', { question: next.question, targetId: next.targetId });
    }

    // ----- Variables and lists -----

    getVar(target, id) {
      if (target && target.vars.has(id)) return target.vars.get(id);
      return this.vars.has(id) ? this.vars.get(id) : 0;
    }

    setVar(target, id, value) {
      const own = !!target && target.vars.has(id);
      const map = own ? target.vars : this.vars;
      if (!map.has(id)) return; // not a name of this project
      const before = map.get(id);
      if (before === value) return;
      map.set(id, value);
      this._changed(own ? target : null, id, before, value, value);
    }

    getList(target, id) {
      const list = target && target.lists.has(id) ? target.lists.get(id) : this.lists.get(id);
      if (!list) return [];
      // Actions fetch a list before they change it, so this is the moment to keep the old items.
      if (this._listsBefore && !this._listsBefore.has(list)) this._listsBefore.set(list, list.slice());
      return list;
    }

    // To be called after the items of a list were changed in place.
    listChanged(target, id) {
      const own = !!target && target.lists.has(id);
      const list = own ? target.lists.get(id) : this.lists.get(id);
      if (!list) return;
      const before = this._listsBefore && this._listsBefore.get(list);
      this._changed(own ? target : null, id, before || [], this._changes ? list.slice() : list, list);
    }

    _changed(owner, nameId, before, after, value) {
      const targetId = owner ? owner.id : null;
      if (this.shown.has(nameId) && !(owner && owner.isClone)) this.redraw = true;
      if (this._changes) {
        const known = this._changes.find(c => c.nameId === nameId && c.targetId === targetId);
        if (known) known.after = after;
        else this._changes.push({ nameId, targetId, before, after });
      }
      this._emit('var', { nameId, targetId, value });
    }

    showName(target, id, on) {
      if (!this.names.has(id) || this.shown.has(id) === !!on) return;
      if (on) this.shown.add(id); else this.shown.delete(id);
      this.redraw = true;
    }

    // ----- Sprites and clones -----

    targetById(id) { return this.targets.find(t => t.id === id) || null; }

    moveTo(target, x, y) {
      if (target.isStage) return;
      x = Math.min(LIMIT_X, Math.max(-LIMIT_X, C.Coerce.num(x)));
      y = Math.min(LIMIT_Y, Math.max(-LIMIT_Y, C.Coerce.num(y)));
      const x1 = target.x, y1 = target.y;
      if (x === x1 && y === y1) return;
      target.x = x;
      target.y = y;
      if (target.visible) this.redraw = true;
      if (target.pen.down) {
        const { colour, width } = target.pen;
        this.pen.line(x1, y1, x, y, C.penPaint(target.pen), width);
        this.record('lines', { x1, y1, x2: x, y2: y, colour, width, spriteId: target.spriteId });
        this.redraw = true;
      }
      const path = this.log.path[target.id];
      if (path && path.length < MAX_LOG) path.push([x, y, this.time]);
    }

    // ----- Effects and layers -----

    // name: colour (degrees round the colour wheel), see_through (0 to 100) or brightness (-100 to 100).
    setEffect(target, name, value) {
      if (!(name in target.effects)) return;
      let next = C.Coerce.num(value);
      if (name === 'colour') next = ((next % 360) + 360) % 360;
      else next = Math.min(100, Math.max(name === 'see_through' ? 0 : -100, next));
      if (next === target.effects[name]) return;
      target.effects[name] = next;
      if (target.visible || target.isStage) this.redraw = true;
    }

    clearEffects(target) {
      for (const name of Object.keys(target.effects)) this.setEffect(target, name, 0);
    }

    // name: pitch (half steps, -36 to 36) or pan (-100 left to 100 right).
    setSoundEffect(target, name, value) {
      if (!(name in target.soundEffects)) return;
      const limit = name === 'pitch' ? 36 : 100;
      target.soundEffects[name] = Math.min(limit, Math.max(-limit, C.Coerce.num(value)));
    }

    // Sprites are drawn in the order of rt.targets. Moves one that many places: positive is nearer the front.
    // The stage keeps its own place.
    moveLayer(target, places) {
      const order = this.targets.filter(t => !t.isStage);
      const from = order.indexOf(target);
      if (from < 0) return;
      const to = Math.min(order.length - 1, Math.max(0, from + Math.round(places)));
      if (to === from) return;
      order.splice(from, 1);
      order.splice(to, 0, target);
      let next = 0;
      this.targets = this.targets.map(t => (t.isStage ? t : order[next++]));
      if (target.visible) this.redraw = true;
    }

    makeClone(target) {
      const index = this.targets.indexOf(target);
      if (target.isStage || index < 0) return null;
      if (this.targets.reduce((n, t) => n + (t.isClone ? 1 : 0), 0) >= MAX_CLONES) {
        this.warn('clone-limit', this._node, this._thread ? this._thread.target : target);
        return null;
      }
      const lists = new Map();
      target.lists.forEach((items, id) => lists.set(id, items.slice()));
      const clone = Object.assign({}, target, {
        id: target.spriteId + '#' + (++this._cloneCount), isClone: true, say: null,
        pen: Object.assign({}, target.pen), effects: Object.assign({}, target.effects),
        soundEffects: Object.assign({}, target.soundEffects), above: new Set(target.above), vars: new Map(target.vars), lists, running: new Map()
      });
      this.targets.splice(index, 0, clone);
      this.log.clones++;
      if (clone.visible) this.redraw = true;
      this._emit('clone', { targetId: clone.id, made: true });
      this._startHats(clone, h => h.type === 'ct_clone_start');
      return clone;
    }

    removeClone(target) {
      const index = this.targets.indexOf(target);
      if (!target.isClone || index < 0) return;
      this.endThreadsOf(target);
      this.targets.splice(index, 1);
      if (target.visible) this.redraw = true;
      this._emit('clone', { targetId: target.id, made: false });
    }

    // Takes a sprite that has been deleted from the project, and its clones, out of the run at once.
    removeSprite(spriteId) {
      const gone = this.targets.filter(t => t.spriteId === spriteId && !t.isStage);
      for (const target of gone) {
        if (target.isClone) { this.removeClone(target); continue; }
        this.endThreadsOf(target);
        this.targets.splice(this.targets.indexOf(target), 1);
        this.redraw = true;
      }
      return gone.length > 0;
    }

    // ----- Records, warnings, events -----

    // Called for every block that runs.
    enter(node, thread) {
      this._node = node;
      this._ops++;
      this._count(node.type);
      if (this.stepping) {
        this._emit('block', { blockId: node.id, spriteId: thread.target.spriteId, threadId: thread.id, type: node.type });
      }
    }

    _count(type) { this.log.ran[type] = (this.log.ran[type] || 0) + 1; }

    // Adds to one of the lists in rt.log, which stop growing at 5,000.
    record(kind, entry) {
      const list = this.log[kind];
      if (list.length < MAX_LOG) list.push(entry);
    }

    // info is optional: {list, n} for the list warnings, {block} for too-deep.
    warn(code, node, target, info) {
      const name = node && node.fields && this.names.get(node.fields.LIST);
      const lit = node && node.inputs && node.inputs.N && node.inputs.N.lit;
      this._warn(code, node ? node.id : null, target ? target.spriteId : null, Object.assign({
        list: name ? name.name : 'The list', n: lit,
        block: (node && node.extra && node.extra.name) || 'A block'
      }, info));
    }

    _warn(code, blockId, spriteId, info) {
      const key = code + '|' + spriteId + '|' + blockId;
      if (this._warned.has(key)) return;
      this._warned.add(key);
      const make = MESSAGES[code] || MESSAGES.internal;
      const warning = { code, message: make(info), blockId, spriteId };
      this.record('warnings', warning);
      this._emit('warning', warning);
    }

    _emit(type, detail) {
      if (!this._onEvent) return;
      try { this._onEvent(type, detail); } catch (error) { console.error('Clackety: event listener failed', error); }
    }

    // ----- One block at a time (docs/RUNTIME.md section 6) -----

    // Moves a thread on to its next step point, straight past yields and waits that are over.
    _advance(thread) {
      const wasBusy = this._busy;
      this._busy = true;
      while (!thread.done && thread.state !== 'step' && !this._wantStop) {
        if (thread.state === 'wait' && !this._checkWait(thread)) break;
        this._run(thread);
      }
      this._busy = wasBusy;
    }

    // Moves every thread on to its next step point. One that ends may free another that waits for it.
    _settle() {
      for (let again = true; again;) {
        again = false;
        for (const thread of this.threads.slice()) {
          if (thread.done || thread.state === 'step') continue;
          this._advance(thread);
          if (thread.done) again = true;
        }
      }
      this.threads = this.threads.filter(t => !t.done);
      if (this._wantStop && !this._busy) this.stop();
    }

    _place(thread) {
      return { blockId: thread.at.id, spriteId: thread.target.spriteId, threadId: thread.id };
    }

    // Runs exactly one block.
    step() {
      const nothing = status => ({ blockId: null, spriteId: null, threadId: null, type: null, changed: [], next: null, status });
      if (this._busy) return nothing('waiting');
      if (this.state === 'running') this.pause();
      if (this.state === 'idle') return nothing('done');

      for (const target of this.targets) {
        if (target.say && target.say.once) { target.say = null; this.redraw = true; }
      }
      this._watch();
      this._settle();
      const thread = this.threads.find(t => t.state === 'step');
      if (!thread) {
        if (this.threads.length || this.program.listens) return nothing('waiting');
        this._finish();
        return nothing('done');
      }

      const type = thread.at.type;
      const result = Object.assign(this._place(thread), { type, changed: [], next: null, status: 'ok' });
      this._changes = result.changed;
      this._listsBefore = new Map();
      thread.state = 'ready';
      this._advance(thread);
      this._changes = null;
      this._listsBefore = null;
      if (this._wantStop) { this.stop(); result.status = 'done'; return result; }

      this.threads = this.threads.filter(t => t !== thread);
      if (!thread.done) this.threads.push(thread); // to the back of the queue
      this._settle();
      const next = this.threads.find(t => t.state === 'step');
      if (next) result.next = this._place(next);
      return result;
    }

    // Everything the debugger panel shows, as plain data.
    snapshot() {
      const names = [];
      for (const n of this.names.values()) {
        if (n.kind === 'message') continue;
        const isList = n.kind === 'list';
        const add = (owner, target) => {
          const map = isList ? owner.lists : owner.vars;
          if (!map.has(n.id)) return;
          const value = map.get(n.id);
          names.push({
            id: n.id, name: n.name, kind: n.kind, spriteId: target ? target.spriteId : null,
            targetId: target ? target.id : null, value: isList ? value.slice() : value
          });
        };
        if (n.scope) for (const target of this.targets) add(target, target);
        else add(this, null);
      }
      return {
        names,
        targets: this.targets.map(t => ({
          id: t.id, spriteId: t.spriteId, name: t.name, isClone: t.isClone, x: t.x, y: t.y, heading: t.heading,
          size: t.size, visible: t.visible, costume: t.costumes[t.costumeIndex] ? t.costumes[t.costumeIndex].name : null
        })),
        threads: this.threads.filter(t => !t.done).map(t => ({
          id: t.id, spriteId: t.target.spriteId, targetId: t.target.id, hatId: t.hat.id, next: t.at ? t.at.id : null
        }))
      };
    }
  }

  C.Runtime = { create: options => new Runtime(options) };
})(globalThis.Clackety = globalThis.Clackety || {});
