/* Clackety: a short way to write projects in code (docs/ARCHITECTURE.md, C.Build).
   B.b, B.sprite and the others only collect what was asked for; B.project turns it into the saved format. */
(function (C) {
  'use strict';

  const SHADOWS = { num: ['cl_number', 'NUM'], text: ['cl_text', 'TEXT'], colour: ['cl_colour', 'COLOUR'], note: ['cl_note', 'NOTE'] };
  const NAME_KINDS = { var: 'variable', list: 'list', message: 'message' };
  const PARAM_TYPES = ['number', 'text', 'true-false'];
  const SPECIAL = ['_mouse_', '_random_', '_me_', '_stage_'];

  class Block {
    constructor(type, args, options) {
      this.type = type;
      this.args = args || {};
      this.options = options || {};
    }
  }

  function fail(message) { throw new Error('C.Build: ' + message); }

  function specOf(type) {
    const spec = C.Blocks && C.Blocks.get ? C.Blocks.get(type) : null;
    if (!spec) fail('unknown block "' + type + '"');
    return spec;
  }

  function shapeOf(block) {
    if (block.type === 'my_call') return 'stack';
    if (block.type === 'my_define') return 'hat';
    if (block.type === 'my_arg') return 'value';
    return specOf(block.type).shape;
  }

  // Finds by id, then exact name, then name without regard to case.
  function find(items, wanted) {
    const w = String(wanted).toLowerCase();
    return items.find(i => i.id === wanted) || items.find(i => i.name === wanted) ||
      items.find(i => String(i.name).toLowerCase() === w) || null;
  }

  function b(type, args, options) {
    if (type === 'my_define' || type === 'my_call' || type === 'my_arg' || type === 'my_arg_bool') {
      fail('use B.define, B.call or B.arg for My Blocks');
    }
    const known = specOf(type).args || {};
    for (const name of Object.keys(args || {})) {
      if (!Object.prototype.hasOwnProperty.call(known, name)) fail(type + ' has no argument "' + name + '"');
    }
    return new Block(type, args, options);
  }

  // A My Block with its steps, ready to go in `scripts`.
  // opts: {warp: true} = run without redrawing.
  function define(name, params, body, opts) {
    const list = (params || []).map(p => {
      if (!PARAM_TYPES.includes(p[1])) fail('parameter "' + p[0] + '" needs a type: ' + PARAM_TYPES.join(', '));
      return { name: p[0], type: p[1] };
    });
    return [new Block('my_define', { name, params: list, warp: !!(opts && opts.warp) })].concat(body || []);
  }
  function call(name, args, options) { return new Block('my_call', { name, values: args || {} }, options); }
  function arg(name) { return new Block('my_arg', { name }); }

  // ---------- Turning it all into a project ----------

  class Builder {
    constructor() {
      this.counts = {};
      this.names = [];
      this.sprites = [];
    }

    id(prefix) {
      this.counts[prefix] = (this.counts[prefix] || 0) + 1;
      return prefix + this.counts[prefix];
    }

    // ----- Names -----

    addName(entry) {
      const kind = entry.kind || 'variable';
      if (!['variable', 'list', 'message'].includes(kind)) fail('unknown kind of name "' + kind + '"');
      let scope = null;
      if (entry.sprite && kind !== 'message') {
        const owner = find(this.sprites, entry.sprite);
        if (!owner) fail('no sprite called "' + entry.sprite + '"');
        scope = owner.id;
      }
      const name = { id: entry.id || this.id('n-'), name: entry.name, kind, scope };
      if (kind !== 'message') {
        name.show = entry.show !== false;
        name.value = entry.value !== undefined ? entry.value : kind === 'list' ? [] : 0;
      }
      this.names.push(name);
      return name;
    }

    // The sprite's own name first, then a shared one; made (shared) if there is none.
    nameId(kind, text, sprite) {
      if (typeof text !== 'string' || !text) fail('a ' + kind + ' needs a name');
      const ofKind = this.names.filter(n => n.kind === kind);
      const found = find(ofKind.filter(n => n.scope === sprite.id), text) || find(ofKind.filter(n => !n.scope), text);
      return (found || this.addName({ name: text, kind })).id;
    }

    // ----- Sprites -----

    costumesOf(options) {
      const wanted = options.costumes;
      if (wanted && wanted.length && typeof wanted[0] === 'object') {
        return wanted.map(c => ({ id: c.id || this.id('c-'), name: c.name, src: c.src, w: c.w, h: c.h }));
      }
      const assetId = options.asset || 'tock';
      const asset = C.Assets.sprite(assetId);
      if (!asset) fail('no built-in sprite "' + assetId + '"');
      const chosen = wanted && wanted.length
        ? wanted.map(w => find(asset.costumes, w) || fail('"' + assetId + '" has no costume "' + w + '"'))
        : asset.costumes;
      return chosen.map(c => ({ id: this.id('c-'), name: c.name, src: 'asset:' + assetId + '/' + c.id, w: c.w, h: c.h }));
    }

    sprite(o) {
      const asset = C.Assets.sprite(o.asset || 'tock');
      const costumes = this.costumesOf(o);
      const worn = o.costume === undefined ? costumes[0] : find(costumes, o.costume);
      if (!worn) fail('no costume called "' + o.costume + '"');
      const name = o.name || (asset ? asset.name : 'Tock');
      if (find(this.sprites, name)) fail('two sprites are called "' + name + '"');
      return {
        id: this.id('s-'), kind: 'sprite', name,
        x: o.x || 0, y: o.y || 0, heading: o.heading || 0, size: o.size === undefined ? 100 : o.size,
        visible: o.visible !== false, turnStyle: o.turnStyle || 'spin',
        costume: worn.id, costumes, blocks: { languageVersion: 0, blocks: [] }, comments: []
      };
    }

    stage(o, backdrop) {
      const ids = (o.backdrops || []).slice();
      const first = backdrop || ids[0] || 'plain';
      if (!ids.includes(first)) ids.unshift(first);
      const costumes = ids.map(id => {
        const asset = C.Assets.backdrop(id) || fail('no built-in backdrop "' + id + '"');
        return { id: this.id('c-'), name: asset.name, src: 'asset:backdrop/' + id, w: C.STAGE.W, h: C.STAGE.H };
      });
      return {
        id: this.id('s-'), kind: 'stage', name: 'Stage', x: 0, y: 0, heading: 0, size: 100, visible: true, turnStyle: 'spin',
        costume: costumes[ids.indexOf(first)].id, costumes, blocks: { languageVersion: 0, blocks: [] }, comments: []
      };
    }

    // ----- Blocks. `at` = {sprite, defs (My Blocks of this sprite), def (the one being written)} -----

    scripts(sprite, scripts) {
      const at = { sprite, defs: new Map(), def: null };
      for (const script of scripts || []) {
        if (!Array.isArray(script)) fail('each script must be an array of blocks');
        const head = script[0];
        if (!(head instanceof Block) || head.type !== 'my_define') continue;
        if (at.defs.has(head.args.name)) fail('two My Blocks are called "' + head.args.name + '"');
        at.defs.set(head.args.name, {
          id: this.id('p-'), name: head.args.name,
          params: head.args.params.map(p => ({ id: this.id('q-'), name: p.name, type: p.type })),
          warp: head.args.warp
        });
      }
      let y = 40;
      for (const script of scripts || []) {
        if (!script.length) continue;
        const def = script[0].type === 'my_define' ? at.defs.get(script[0].args.name) : null;
        const before = this.rows || 0;
        const top = this.chain(script, Object.assign({}, at, { def }), true);
        top.x = 40;
        top.y = y;
        sprite.blocks.blocks.push(top);
        y += ((this.rows || 0) - before) * 40 + 60; // leaves room for the script above
      }
    }

    chain(blocks, at, isTop) {
      if (!Array.isArray(blocks)) fail('a stack argument must be an array of blocks');
      let first = null, last = null;
      blocks.forEach((block, i) => {
        if (!(block instanceof Block)) fail('a script may only hold blocks');
        const shape = shapeOf(block);
        const alone = isTop && i === 0 && (shape === 'hat' || blocks.length === 1);
        if (shape !== 'stack' && shape !== 'cap' && !alone) fail(block.type + ' cannot be used at this place in a script');
        if (shape === 'cap' && i < blocks.length - 1) fail('nothing can go below ' + block.type);
        this.rows = (this.rows || 0) + 1;
        const state = this.block(block, at);
        if (last) last.next = { block: state }; else first = state;
        last = state;
      });
      return first;
    }

    block(block, at) {
      const state = { type: block.type, id: block.options.id || this.id('b') };
      if (block.type === 'my_define') {
        const { warp, ...rest } = at.def;
        state.extraState = C.util.clone(warp ? at.def : rest);
      }
      else if (block.type === 'my_call') this.myCall(state, block, at);
      else if (block.type === 'my_arg') this.myArg(state, block, at);
      else {
        const specs = specOf(block.type).args || {};
        for (const name of Object.keys(specs)) this.argument(state, name, specs[name], block.args[name], at);
      }
      if (block.options.comment) {
        state.icons = { comment: { text: String(block.options.comment), pinned: false, height: 80, width: 160 } };
      }
      return state;
    }

    argument(state, name, spec, value, at) {
      const kind = spec.kind;
      const where = state.type + ' ' + name;
      if (kind === 'stack') {
        const first = this.chain(value || [], at, false);
        this.rows += value && value.length ? 1 : 1.5; // the bar under it, and the gap left for blocks
        if (first) this.put(state, 'inputs', name, { block: first });
      } else if (kind === 'bool' || SHADOWS[kind]) {
        const input = this.value(kind, value, spec.value, where, state.id + '-' + name, at);
        if (input) this.put(state, 'inputs', name, input);
      } else if (NAME_KINDS[kind]) {
        const text = value === undefined && kind === 'message' ? 'go' : value;
        this.put(state, 'fields', name, { id: this.nameId(NAME_KINDS[kind], text, at.sprite) });
      } else if (kind === 'drop') {
        const chosen = value === undefined ? spec.value : String(value);
        if (!spec.options.some(o => o[1] === chosen)) fail(where + ' has no choice "' + chosen + '"');
        this.put(state, 'fields', name, chosen);
      } else if (kind === 'pick') {
        this.put(state, 'fields', name, this.pick(spec, value, where, at));
      } else {
        fail(where + ' is of an unknown kind "' + kind + '"');
      }
    }

    put(state, part, name, value) { (state[part] = state[part] || {})[name] = value; }

    // A value slot: the shadow block with the plain value, plus the block plugged in, if any.
    value(kind, value, fallback, where, shadowId, at) {
      const plugged = value instanceof Block;
      if (plugged) {
        const shape = shapeOf(value);
        const isBoolean = shape === 'boolean' || (value.type === 'my_arg' && this.param(value, at).type === 'true-false');
        if (kind === 'bool' ? !isBoolean : shape !== 'value' && shape !== 'boolean') {
          fail(value.type + ' does not fit in ' + where);
        }
      }
      if (kind === 'bool') {
        if (plugged) this.rows += 0.3;
        if (plugged) return { block: this.block(value, at) };
        if (value === undefined || value === null) return null;
        if (typeof value !== 'boolean') fail(where + ' needs a condition');
        return { block: { type: 'op_bool', id: this.id('b'), fields: { VALUE: String(value) } } };
      }
      const [type, field] = SHADOWS[kind];
      let plain = plugged || value === undefined ? fallback : value;
      if (kind === 'num' || kind === 'note') {
        if (plain === undefined) plain = kind === 'num' ? 0 : 60;
        if (typeof plain === 'boolean' || !C.Coerce.looksNumeric(plain) || !Number.isFinite(Number(plain))) fail(where + ' needs a number');
        plain = kind === 'num' ? Number(plain) : String(plain);
      } else if (kind === 'colour') {
        if (!/^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(plain)) fail(where + ' needs a colour like #d94f30');
        plain = C.Coerce.colour(plain);
      } else {
        plain = plain === undefined || plain === null ? '' : String(plain);
      }
      if (plugged) this.rows += 0.3; // a block in a slot makes its row taller
      const input = { shadow: { type, id: shadowId, fields: { [field]: plain } } };
      if (plugged) input.block = this.block(value, at);
      return input;
    }

    // Costumes, backdrops, sounds and sprites, by name or id.
    pick(spec, value, where, at) {
      const asked = value !== undefined;
      const wanted = asked ? value : spec.value;
      let items;
      if (spec.source === 'costumes') items = at.sprite.costumes;
      else if (spec.source === 'backdrops') items = this.sprites[0].costumes;
      else if (spec.source === 'sounds') items = C.Assets.sounds();
      else {
        if (SPECIAL.includes(wanted)) return wanted;
        items = this.sprites.filter(s => s.kind === 'sprite');
      }
      const found = wanted === undefined ? null : find(items, wanted);
      if (found) return found.id;
      if (asked) fail(where + ': there is no "' + wanted + '"');
      return items.length ? items[0].id : '';
    }

    // ----- My Blocks -----

    myCall(state, block, at) {
      const def = at.defs.get(block.args.name);
      if (!def) fail('no My Block called "' + block.args.name + '" in ' + at.sprite.name);
      for (const name of Object.keys(block.args.values)) {
        if (!def.params.some(p => p.name === name)) fail('"' + def.name + '" has no parameter "' + name + '"');
      }
      state.extraState = C.util.clone(def);
      delete state.extraState.warp;
      for (const param of def.params) {
        const kind = { number: 'num', text: 'text', 'true-false': 'bool' }[param.type];
        const input = this.value(kind, block.args.values[param.name], kind === 'num' ? 0 : '',
          def.name + ' ' + param.name, state.id + '-P_' + param.id, at);
        if (input) this.put(state, 'inputs', 'P_' + param.id, input);
      }
    }

    param(block, at) {
      const param = at.def && at.def.params.find(p => p.name === block.args.name);
      return param || fail('B.arg("' + block.args.name + '") must be inside the B.define that has this parameter');
    }

    myArg(state, block, at) {
      const param = this.param(block, at);
      if (param.type === 'true-false') state.type = 'my_arg_bool';
      state.extraState = { defId: at.def.id, id: param.id, name: param.name };
    }
  }

  function project(options) {
    const o = options || {};
    const builder = new Builder();
    const stage = o.stage || {};
    const sprites = o.sprites || [];
    builder.sprites.push(builder.stage(stage, o.backdrop));
    for (const s of sprites) builder.sprites.push(builder.sprite(s));
    for (const n of o.names || []) builder.addName(n);
    builder.scripts(builder.sprites[0], stage.scripts);
    sprites.forEach((s, i) => builder.scripts(builder.sprites[i + 1], s.scripts));
    if (!builder.names.some(n => n.kind === 'message')) builder.addName({ name: 'go', kind: 'message' });
    return {
      format: 'clackety-project', version: 1, title: o.title || 'My project',
      sprites: builder.sprites, names: builder.names
    };
  }

  C.Build = { b, define, call, arg, sprite: o => o || {}, stage: o => o || {}, project };
})(globalThis.Clackety = globalThis.Clackety || {});
