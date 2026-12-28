/* Clackety: turns the saved blocks of a project into a tree the runtime can run (docs/RUNTIME.md section 2). */
(function (C) {
  'use strict';

  // Deeper nesting than this is left out (C.Validate already removes stacks deeper than 500).
  const MAX_DEPTH = 600;

  // Shadow blocks hold one plain value.
  const LITERALS = {
    cl_number: ['NUM', v => C.Coerce.num(v)],
    cl_text: ['TEXT', v => C.Coerce.text(v)],
    cl_colour: ['COLOUR', v => C.Coerce.text(v)],
    cl_note: ['NOTE', v => C.Coerce.num(v)]
  };

  // My Blocks must work whatever their registry entry looks like.
  const MY_SHAPES = { my_define: 'hat', my_call: 'stack', my_arg: 'value', my_arg_bool: 'boolean' };
  const VALUE_KINDS = ['num', 'text', 'bool', 'colour', 'note'];

  const isObject = v => typeof v === 'object' && v !== null && !Array.isArray(v);
  const list = v => Array.isArray(v) ? v : [];
  const own = (o, k) => isObject(o) && Object.prototype.hasOwnProperty.call(o, k) ? o[k] : undefined;
  const isOff = s => s.enabled === false || list(s.disabledReasons).length > 0;

  function specOf(type) {
    if (typeof type !== 'string') return null;
    const spec = C.Blocks && C.Blocks.get ? C.Blocks.get(type) : null;
    if (Object.prototype.hasOwnProperty.call(MY_SHAPES, type)) {
      return { type, shape: MY_SHAPES[type], args: (spec && spec.args) || {} };
    }
    return spec || null;
  }

  function cleanParams(extra) {
    return list(own(extra, 'params')).filter(p => isObject(p) && typeof p.id === 'string')
      .map(p => ({ id: p.id, name: C.Coerce.text(p.name), type: p.type }));
  }

  // Compiles the blocks of one sprite.
  class SpriteCompiler {
    constructor(program, spriteId, keys) {
      this.program = program;
      this.spriteId = spriteId;
      this.keys = keys;
      this.seen = new Set(); // a block object met twice means a damaged, circular tree
    }

    warn(state) {
      this.program.warnings.push({
        code: 'unknown-block',
        type: typeof state.type === 'string' ? state.type : '',
        spriteId: this.spriteId,
        blockId: typeof state.id === 'string' ? state.id : null
      });
    }

    // A row of blocks joined by `next`. A loop, not recursion, so long scripts are safe.
    chain(first, depth) {
      const nodes = [];
      for (let s = first; isObject(s) && !this.seen.has(s); s = isObject(s.next) ? s.next.block : null) {
        this.seen.add(s);
        if (isOff(s)) continue;
        const spec = specOf(s.type);
        const fits = spec && (spec.shape === 'stack' || spec.shape === 'cap') && depth <= MAX_DEPTH;
        if (fits) nodes.push(this.node(s, spec, depth));
        else this.warn(s);
      }
      return nodes;
    }

    node(state, spec, depth) {
      const node = {
        id: typeof state.id === 'string' ? state.id : null,
        type: state.type, fields: {}, inputs: {}, stacks: {},
        extra: isObject(state.extraState) ? state.extraState : null
      };
      const args = spec.args || {};
      for (const name of Object.keys(args)) {
        const arg = args[name] || {};
        if (arg.kind === 'stack') {
          const input = own(state.inputs, name);
          node.stacks[name] = this.chain(isObject(input) ? input.block : null, depth + 1);
        } else if (VALUE_KINDS.includes(arg.kind)) {
          node.inputs[name] = this.input(own(state.inputs, name), depth + 1);
        } else {
          let value = own(state.fields, name);
          if (isObject(value)) value = value.id;               // names are saved as {id}
          if (value === undefined && arg.kind === 'drop') value = arg.value;
          node.fields[name] = value === undefined ? '' : value;
        }
      }
      if (state.type === 'my_call' && isObject(state.inputs)) {
        for (const name of Object.keys(state.inputs)) {
          if (name.startsWith('P_')) node.inputs[name] = this.input(state.inputs[name], depth + 1);
        }
      }
      if ((state.type === 'ev_key' || state.type === 'se_key') && typeof node.fields.KEY === 'string') {
        this.keys.add(node.fields.KEY);
      }
      return node;
    }

    // The block plugged in, else the shadow behind it, else null.
    input(input, depth) {
      if (!isObject(input)) return null;
      return this.value(input.block, depth) || this.value(input.shadow, depth);
    }

    value(state, depth) {
      if (!isObject(state) || this.seen.has(state)) return null;
      this.seen.add(state);
      if (isOff(state)) return null;
      if (Object.prototype.hasOwnProperty.call(LITERALS, state.type)) {
        const [field, convert] = LITERALS[state.type];
        return { lit: convert(own(state.fields, field)), id: typeof state.id === 'string' ? state.id : null };
      }
      const spec = specOf(state.type);
      if (!spec || (spec.shape !== 'value' && spec.shape !== 'boolean') || depth > MAX_DEPTH) {
        this.warn(state);
        return null;
      }
      return this.node(state, spec, depth);
    }

    compile(sprite) {
      const out = { hats: [], procs: Object.create(null) };
      const place = s => [C.Coerce.num(s.y), C.Coerce.num(s.x)];
      const tops = list(own(sprite.blocks, 'blocks')).filter(isObject).sort((a, b) => {
        const p = place(a), q = place(b);
        return p[0] - q[0] || p[1] - q[1];
      });
      for (const top of tops) {
        if (isOff(top) || this.seen.has(top)) continue;
        const spec = specOf(top.type);
        if (!spec) { if (!Object.prototype.hasOwnProperty.call(LITERALS, top.type)) this.warn(top); continue; }
        if (spec.shape !== 'hat') continue; // loose blocks never run
        this.seen.add(top);
        const hat = this.node(top, spec, 0);
        const body = this.chain(isObject(top.next) ? top.next.block : null, 0);
        if (top.type === 'my_define') {
          const defId = own(hat.extra, 'id');
          if (typeof defId === 'string' && !out.procs[defId]) {
            out.procs[defId] = {
              id: defId, name: C.Coerce.text(hat.extra.name), params: cleanParams(hat.extra), body,
              warp: hat.extra.warp === true
            };
          }
        } else {
          out.hats.push({ id: hat.id, type: hat.type, fields: hat.fields, inputs: hat.inputs, stacks: {}, body });
          if (top.type === 'ev_key' || top.type === 'ev_click') this.program.listens = true;
          if (top.type === 'ev_above') this.program.listens = this.program.watches = true;
        }
      }
      return out;
    }
  }

  function compile(project) {
    const program = { targets: Object.create(null), keysUsed: [], listens: false, watches: false, warnings: [] };
    const keys = new Set();
    for (const sprite of list(own(project, 'sprites'))) {
      if (!isObject(sprite)) continue;
      const compiler = new SpriteCompiler(program, sprite.id, keys);
      try {
        program.targets[sprite.id] = compiler.compile(sprite);
      } catch (error) { // last safety net: one broken sprite must not stop the others
        console.error('Clackety: could not read the blocks of a sprite', error);
        program.targets[sprite.id] = { hats: [], procs: Object.create(null) };
        compiler.warn({});
      }
    }
    program.keysUsed = Array.from(keys);
    return program;
  }

  C.Compiler = { compile };
})(globalThis.Clackety = globalThis.Clackety || {});
