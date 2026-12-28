// js/learn/python.js
// C.Python: writes one sprite's blocks as Python, for reading (docs/BLOCKS.md, "Python rules").
// Works from the compiled tree (C.Compiler), not from Blockly. Headless. The templates for the blocks are in
// python-templates.js. generate() also says which line each block is on.
(function (C) {
  'use strict';

  // How tightly a piece of Python holds together. A piece in a place that needs more gets brackets.
  const P = Object.freeze({ OR: 6, AND: 7, NOT: 8, COMPARE: 9, ADD: 12, MULTIPLY: 13, NEGATIVE: 15, ATOM: 20 });
  const INDENT = '    ';
  const COMMENT_AT = 28; // column of the comments beside imports and variables

  // Words a user's name must not take: Python's own, and every function or module the templates write.
  const RESERVED = new Set((
    'False None True and as assert async await break class continue def del elif else except finally for from ' +
    'global if import in is lambda nonlocal not or pass raise return try while with yield match case type _ ' +
    '__debug__ int float str len round range randint print list dict set map max min sum abs input open ' +
    'turtle clackety random answer slide_to ' +
    'forward back left right setheading towards goto setx sety xcor ycor heading showturtle hideturtle ' +
    'pendown penup clear pencolor pensize stamp onclick onkey onkeypress listen textinput distance ' +
    'say say_for think costume next_costume backdrop next_backdrop set_size grow my_size bounce_off_edges ' +
    'turn_style mouse_position random_position position_of play_sound play_sound_and_wait play_note ' +
    'set_volume stop_sounds wait stop_everything stop_other_scripts make_clone remove_clone on_clone ' +
    'touching touching_edge touching_colour key_down mouse_down mouse_x mouse_y timer restart_timer ' +
    'show_variable hide_variable show_list hide_list shift_colour send send_and_wait on_message ' +
    'slide_to_place think_for backdrop_and_wait on_backdrop set_effect change_effect clear_effects ' +
    'go_to_front go_to_back forward_layers back_layers costume_number costume_name backdrop_number backdrop_name math when_above '
    + 'change_volume my_volume set_sound_effect change_sound_effect clear_sound_effects colour_on_colour loudness '
    + 'look_up right_now days_since_2000 set_draggable set_pen change_pen'
  ).split(' '));

  const templates = Object.create(null);

  function define(type, fn) { templates[type] = fn; }
  function has(type) { return typeof templates[type] === 'function'; }

  // Text in double quotes that Python reads back as the same text.
  function quote(text) {
    return JSON.stringify(String(text)).replace(/[\u007f-\u009f\u2028\u2029]/g, function (ch) {
      return '\\u' + ch.charCodeAt(0).toString(16).padStart(4, '0');
    });
  }

  // A name for a sprite or project inside a comment: one line, and never read as an encoding line.
  function commentText(text) {
    return Array.from(String(text), function (ch) {
      const c = ch.codePointAt(0);
      if (c < 32 || (c >= 127 && c <= 159) || c === 0x2028 || c === 0x2029) return ' ';
      return c >= 0xd800 && c <= 0xdfff ? '\ufffd' : ch;
    }).join('').replace(/coding[:=]/gi, 'coding ');
  }

  // The nearest Python name to what the user typed. Letters of every alphabet are kept.
  function sanitise(text, fallback) {
    let s = String(text).normalize('NFKC').toLowerCase().normalize('NFKC')
      .trim().replace(/[\s-]+/g, '_').replace(/[^\p{XID_Continue}]/gu, '');
    if (!s) s = fallback;
    if (!/^[\p{XID_Start}_]/u.test(s)) s = 'n' + s;
    return s;
  }

  // Gives a name that is not reserved and not in `taken`, and adds it to `taken`.
  function claim(wanted, taken) {
    const base = RESERVED.has(wanted) ? wanted + '_' : wanted;
    let name = base;
    for (let n = 2; taken.has(name); n++) name = base + '_' + n;
    taken.add(name);
    return name;
  }

  const numberText = v => String(C.Coerce.num(v));
  const PLAIN_NUMBER = /^-?(0|[1-9]\d*)(\.\d+)?$/;

  function numberPiece(v) {
    const code = numberText(v);
    return { code, prec: code.startsWith('-') ? P.NEGATIVE : P.ATOM };
  }

  // In =, <, >, "make equal" and lists, text that looks like a number is written as one.
  function valuePiece(v) {
    if (typeof v === 'boolean') return { code: v ? 'True' : 'False', prec: P.ATOM };
    if (typeof v === 'number') return numberPiece(v);
    const text = C.Coerce.text(v);
    if (PLAIN_NUMBER.test(text) && Number.isFinite(Number(text))) {
      return { code: text, prec: text.startsWith('-') ? P.NEGATIVE : P.ATOM };
    }
    return { code: quote(text), prec: P.ATOM };
  }

  const wrap = (piece, minPrec) => piece.prec < (minPrec || 0) ? '(' + piece.code + ')' : piece.code;

  // The ids of everything plugged into a block (not the blocks inside its arms).
  function inputIds(node, out) {
    Object.keys(node.inputs || {}).forEach(function (key) {
      const input = node.inputs[key];
      if (!input) return;
      if (input.id) out.push(input.id);
      if (!('lit' in input)) inputIds(input, out);
    });
    return out;
  }

  // Everything one template may ask for, and the writing of one sprite's file.
  class Generator {
    constructor(project, sprite) {
      this.project = project;
      this.sprite = sprite;
      this.program = C.Compiler.compile({ sprites: [sprite] }).targets[sprite.id];
      this.taken = new Set();
      this.imports = new Set();
      this.variables = new Map();   // name id → {entry, python}
      this.used = new Set();        // ids of the variables and lists the code mentions
      this.procs = new Map();       // My Block id → {python, params: Map id → python}
      this.loops = [];
      this.globals = null;          // names the function being written assigns
      this.locals = new Set();      // parameter names of the function being written
      this.def = null;              // the My Block being written
      this.asks = false;

      const names = (project.names || []).filter(n => n && n.kind !== 'message' && (!n.scope || n.scope === sprite.id));
      names.forEach(n => this.variables.set(n.id, { entry: n, python: claim(sanitise(n.name, n.kind === 'list' ? 'items' : 'value'), this.taken) }));
      Object.keys(this.program.procs).forEach(id => {
        const proc = this.program.procs[id];
        this.procs.set(id, { proc, python: claim(sanitise(proc.name, 'my_block'), this.taken), params: new Map() });
      });
    }

    // ----- what templates use -----

    piece(node, name) {
      const input = node.inputs[name];
      if (!input || 'lit' in input) return null;
      const made = templates[input.type] ? templates[input.type](this, input) : '0';
      return typeof made === 'string' ? { code: made, prec: P.ATOM } : made;
    }

    lit(node, name) {
      const input = node.inputs[name];
      return input && 'lit' in input ? input.lit : undefined;
    }

    num(node, name, minPrec) {
      const v = this.lit(node, name);
      return wrap(this.piece(node, name) || numberPiece(v === undefined ? 0 : v), minPrec);
    }

    text(node, name, minPrec) {
      const v = this.lit(node, name);
      return wrap(this.piece(node, name) || { code: quote(v === undefined ? '' : C.Coerce.text(v)), prec: P.ATOM }, minPrec);
    }

    any(node, name, minPrec) {
      const v = this.lit(node, name);
      return wrap(this.piece(node, name) || valuePiece(v === undefined ? '' : v), minPrec);
    }

    bool(node, name, minPrec) {
      return wrap(this.piece(node, name) || { code: 'False', prec: P.ATOM }, minPrec);
    }

    colour(node, name) {
      const v = this.lit(node, name);
      const piece = this.piece(node, name);
      return piece ? piece.code : quote(C.Coerce.colour(v === undefined ? '' : v));
    }

    field(node, name) {
      const v = node.fields[name];
      return v === undefined || v === null ? '' : String(v);
    }

    // One less than the input: items and characters count from 0 in Python.
    minusOne(node, name) {
      return this.lit(node, name) === 1 ? '0' : this.num(node, name, P.ADD) + ' - 1';
    }

    plusOne(node, name) { return this.num(node, name, P.ADD) + ' + 1'; }

    // The Python name of a variable, list or message block field.
    name(id) {
      let known = this.variables.get(id);
      if (!known) {
        known = { entry: { kind: 'variable', value: 0, scope: this.sprite.id }, python: claim('value', this.taken) };
        this.variables.set(id, known);
      }
      this.used.add(id);
      return known.python;
    }

    // What the user calls the thing a drop-down holds.
    label(value) {
      if (value === '_mouse_') return 'mouse';
      if (value === '_random_') return 'random';
      if (value === '_me_') return 'me';
      if (value === '_stage_') return 'stage';
      for (const sprite of this.project.sprites) {
        if (sprite.id === value) return sprite.name;
        const costume = (sprite.costumes || []).find(c => c.id === value);
        if (costume) return costume.name;
      }
      const name = (this.project.names || []).find(n => n.id === value);
      if (name) return name.name;
      const sound = C.Assets && C.Assets.sound ? C.Assets.sound(value) : null;
      return sound ? sound.name : '(missing)';
    }

    str(text) { return quote(text); }

    uses(python) {
      if (this.globals && !this.locals.has(python)) this.globals.add(python);
    }

    usesAnswer(assigns) {
      this.asks = true;
      if (assigns) this.uses('answer');
    }

    import(line) { this.imports.add(line); }

    // i, j, k, n1, n2 … for loops inside loops, never a name the user has.
    loopVar() {
      for (let n = 0; ; n++) {
        const name = n < 3 ? 'ijk'[n] : 'n' + (n - 2);
        if (!this.taken.has(name) && !this.locals.has(name) && !this.loops.includes(name)) {
          this.loops.push(name);
          return name;
        }
      }
    }

    // The name of a My Block, from a define or a call block.
    blockName(node) {
      const extra = node.extra || {};
      const known = this.procs.get(extra.id);
      return known ? known.python : sanitise(extra.name || '', 'my_block');
    }

    // The arguments of a call, in the order of the definition.
    args(node) {
      const known = this.procs.get((node.extra || {}).id);
      if (!known) return [];
      return known.proc.params.map(param => {
        const input = 'P_' + param.id;
        if (param.type === 'text') return this.text(node, input);
        if (param.type === 'true-false') return this.bool(node, input);
        return this.num(node, input);
      });
    }

    // The name of a parameter, or null outside its own define.
    param(node) {
      const extra = node.extra || {};
      const known = this.def && this.def.proc.id === extra.defId ? this.def : null;
      return (known && known.params.get(extra.id)) || null;
    }

    // The lines of a block's arm, or "pass" if it is empty.
    body(node, stack) {
      return this.statements(node.stacks[stack] || [], node);
    }

    // ----- writing -----

    statements(nodes, owner) {
      const lines = [];
      nodes.forEach(node => {
        const depth = this.loops.length;
        const made = templates[node.type] ? templates[node.type](this, node) : 'pass';
        this.loops.length = depth;
        const also = inputIds(node, []);
        const start = lines.length;
        const add = (item, indent) => {
          if (Array.isArray(item)) item.forEach(x => add(x, indent + 1));
          else if (typeof item === 'string') lines.push({ text: INDENT.repeat(indent) + item, blockId: node.id });
          else lines.push({ text: INDENT.repeat(indent) + item.text, blockId: item.blockId, also: item.also });
        };
        (Array.isArray(made) ? made : [made]).forEach(item => add(item, 0));
        if (lines[start]) lines[start].also = also;
      });
      if (!lines.length) lines.push({ text: 'pass', blockId: owner.id });
      return lines;
    }

    // def name(params): with its global line.
    func(name, params, blockId, owner, nodes) {
      this.globals = new Set();
      this.loops = [];
      this.locals = new Set(params);
      const body = this.statements(nodes, owner);
      const lines = [{ text: 'def ' + name + '(' + params.join(', ') + '):', blockId }];
      if (this.globals.size) lines.push({ text: INDENT + 'global ' + Array.from(this.globals).join(', '), blockId });
      body.forEach(l => lines.push({ text: INDENT + l.text, blockId: l.blockId, also: l.also }));
      this.globals = null;
      this.locals = new Set();
      return lines;
    }

    // The My Block functions, then the other scripts, then the lines that start them.
    scripts() {
      const functions = [];
      const starts = { listen: [], keys: [], go: [] };
      const tops = (this.sprite.blocks && this.sprite.blocks.blocks) || [];

      this.procs.forEach((known, id) => {
        const inUse = new Set(this.taken);
        known.proc.params.forEach(p => known.params.set(p.id, claim(sanitise(p.name, 'value'), inUse)));
        const top = tops.find(b => b && b.type === 'my_define' && b.extraState && b.extraState.id === id);
        const blockId = top && top.id !== undefined ? top.id : null;
        this.def = known;
        functions.push(this.func(known.python, Array.from(known.params.values()), blockId, { id: blockId }, known.proc.body));
        this.def = null;
      });

      this.program.hats.forEach(hat => {
        const base = templates[hat.type] ? templates[hat.type](this, hat) : 'when_started';
        const name = claim(base, this.taken);
        const written = this.func(name, [], hat.id, hat, hat.body);
        written[0].also = inputIds(hat, []);   // what is plugged into the starting block itself
        functions.push(written);
        const line = text => ({ text, blockId: hat.id });
        if (hat.type === 'ev_go') starts.go.push(line(name + '()'));
        else if (hat.type === 'ev_click') starts.listen.push(line('onclick(' + name + ')'));
        else if (hat.type === 'ev_message') starts.listen.push(line('on_message(' + quote(this.label(hat.fields.MESSAGE)) + ', ' + name + ')'));
        else if (hat.type === 'ev_backdrop') starts.listen.push(line('on_backdrop(' + quote(this.label(hat.fields.BACKDROP)) + ', ' + name + ')'));
        else if (hat.type === 'ev_above') {
          const what = hat.fields.WHAT === 'timer' ? 'timer' : 'loudness';
          starts.listen.push(line('when_above(' + quote(what) + ', ' + this.num(hat, 'N') + ', ' + name + ')'));
        }
        else if (hat.type === 'ct_clone_start') starts.listen.push(line('on_clone(' + name + ')'));
        else if (hat.type === 'ev_key') {
          const key = String(hat.fields.KEY);
          const turtle = { up: 'Up', down: 'Down', left: 'Left', right: 'Right', enter: 'Return' }[key] || key;
          starts.keys.push(line(key === 'any' ? 'onkeypress(' + name + ')' : 'onkey(' + name + ', ' + quote(turtle) + ')'));
        }
      });

      if (starts.keys.length) starts.keys.push({ text: 'listen()', blockId: null });
      // Everything that waits for something is set up first, so that "when Go" can already reach it.
      return { functions, starts: starts.listen.concat(starts.keys, starts.go) };
    }

    declarations() {
      const lines = [];
      if (this.asks) lines.push({ text: 'answer = ""', blockId: null });
      this.variables.forEach((known, id) => {
        if (!this.used.has(id)) return;
        const n = known.entry;
        const value = n.kind === 'list'
          ? '[' + (Array.isArray(n.value) ? n.value : []).map(v => valuePiece(v).code).join(', ') + ']'
          : valuePiece(n.value === undefined || n.value === null ? 0 : n.value).code;
        let text = known.python + ' = ' + value;
        if (!n.scope) text = text.padEnd(COMMENT_AT - 1) + ' # for all sprites';
        lines.push({ text, blockId: null });
      });
      return lines;
    }

    write() {
      const { functions, starts } = this.scripts();
      const out = [];
      const plain = text => out.push({ text, blockId: null });
      plain('# ' + commentText(this.sprite.kind === 'stage' ? 'Stage' : this.sprite.name));
      plain('from turtle import *');
      plain('from clackety import *'.padEnd(COMMENT_AT - 1) + " # say, wait, send ... are Clackety's own");
      this.imports.forEach(plain);
      const section = lines => {
        if (!lines.length) return;
        plain('');
        lines.forEach(l => out.push(l));
      };
      section(this.declarations());
      functions.forEach(section);
      section(starts);
      return out;
    }
  }

  // True if there are blocks on the workspace that no starting block leads to.
  function hasLoose(sprite) {
    return ((sprite.blocks && sprite.blocks.blocks) || []).some(function (block) {
      const spec = block && C.Blocks.get(block.type);
      return !!spec && spec.shape !== 'hat';
    });
  }

  // → {text, lines:[{text, blockId}], lineOf:{blockId: line index from 0}, loose}
  function generate(project, spriteId) {
    const sprite = project.sprites.find(s => s.id === spriteId);
    if (!sprite) return { text: '', lines: [], lineOf: Object.create(null), loose: false };
    const written = new Generator(project, sprite).write();
    const lineOf = Object.create(null);
    const mark = (id, index) => {
      if (id !== null && id !== undefined && lineOf[id] === undefined) lineOf[id] = index;
    };
    written.forEach(function (line, index) {
      mark(line.blockId, index);
      (line.also || []).forEach(id => mark(id, index));
    });
    const lines = written.map(l => ({ text: l.text, blockId: l.blockId === undefined ? null : l.blockId }));
    return { text: lines.map(l => l.text).join('\n') + '\n', lines, lineOf, loose: hasLoose(sprite) };
  }

  C.Python = { define, has, generate, quote, PREC: P };
})(globalThis.Clackety = globalThis.Clackety || {});
