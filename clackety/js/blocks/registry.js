// js/blocks/registry.js
// C.Blocks: the block definitions (BLOCKS.md), the categories, the value lists for pick
// fields, the palette state, and installAll(Blockly). Headless: no DOM and no Blockly at load time.
(function (C) {
  'use strict';

  // Palette order, colours and text colours from BLOCKS.md. Icons are drawn by C.Icons ('cat-<id>').
  const CATEGORIES = [
    { id: 'events', name: 'Events', icon: 'cat-events', colour: '#A8481C', text: '#FFFFFF' },
    { id: 'motion', name: 'Motion', icon: 'cat-motion', colour: '#3B6B2A', text: '#FFFFFF' },
    { id: 'looks', name: 'Looks', icon: 'cat-looks', colour: '#0E6E78', text: '#FFFFFF' },
    { id: 'sound', name: 'Sound', icon: 'cat-sound', colour: '#4A4AA8', text: '#FFFFFF' },
    { id: 'control', name: 'Control', icon: 'cat-control', colour: '#7A3E9D', text: '#FFFFFF' },
    { id: 'sensing', name: 'Sensing', icon: 'cat-sensing', colour: '#A33A6B', text: '#FFFFFF' },
    { id: 'operators', name: 'Operators', icon: 'cat-operators', colour: '#1F5FA8', text: '#FFFFFF' },
    { id: 'data', name: 'Data', icon: 'cat-data', colour: '#5A4A3F', text: '#FFFFFF' },
    { id: 'myblocks', name: 'My Blocks', icon: 'cat-myblocks', colour: '#3E4C63', text: '#FFFFFF' },
    { id: 'pen', name: 'Pen', icon: 'cat-pen', colour: '#F0B429', text: '#1B2430' }
  ];

  const SHAPES = ['hat', 'stack', 'cap', 'value', 'boolean'];
  const KINDS = ['num', 'text', 'bool', 'colour', 'note', 'stack', 'drop', 'pick', 'var', 'list', 'message'];
  const VALUE_CHECK = ['Number', 'String', 'Boolean'];
  const POINTER = ['pointer', '_mouse_'];

  const types = Object.create(null); // type -> normalised spec
  const order = []; // types in definition order
  const shadowSpecs = []; // shadow block specs, see shadows.js
  const installedWith = new WeakSet(); // Blockly objects that installAll has run for

  function fail(message) {
    throw new Error('C.Blocks: ' + message);
  }

  // Keys for the ev_key and se_key drop-down (BLOCKS.md, KEY options).
  function keyOptions() {
    const out = [
      ['space', 'space'], ['up arrow', 'up'], ['down arrow', 'down'], ['left arrow', 'left'],
      ['right arrow', 'right'], ['Enter', 'enter'], ['any', 'any']
    ];
    for (let i = 0; i < 26; i++) {
      const letter = String.fromCharCode(65 + i);
      out.push([letter, letter.toLowerCase()]);
    }
    for (let d = 0; d <= 9; d++) out.push([String(d), String(d)]);
    return out;
  }

  // A list from a source function; any error (for example no project yet) gives an empty list.
  function safeList(fn) {
    try {
      const list = fn();
      return Array.isArray(list) ? list : [];
    } catch (err) {
      return [];
    }
  }

  // Other sprites, as [name, id]. The current sprite is left out.
  function otherSprites() {
    return safeList(function () {
      const S = C.Store;
      const me = S.currentId;
      return S.sprites()
        .filter(function (sprite) { return sprite.id !== me; })
        .map(function (sprite) { return [sprite.name, sprite.id]; });
    });
  }

  // Value sources for pick fields. Each returns [[label, value], ...]. Works with no Store yet.
  const options = {
    costumes: function () {
      return safeList(function () {
        const sprite = C.Store.current();
        return sprite ? sprite.costumes.map(function (c) { return [c.name, c.id]; }) : [];
      });
    },
    backdrops: function () {
      return safeList(function () {
        return C.Store.stage().costumes.map(function (c) { return [c.name, c.id]; });
      });
    },
    sounds: function () {
      return safeList(function () {
        return C.Assets.sounds().map(function (s) { return [s.name, s.id]; });
      });
    },
    look: function () { return [POINTER].concat(otherSprites()); },
    touch: function () { return [POINTER].concat(otherSprites()); },
    distance: function () { return [POINTER].concat(otherSprites()); },
    jump: function () { return [['random place', '_random_'], POINTER].concat(otherSprites()); },
    clone: function () { return [['myself', '_me_']].concat(otherSprites()); },
    subject: function () { return [['the stage', '_stage_']].concat(otherSprites()); }
  };

  function optionsFor(source) {
    return options[source] ? safeList(options[source]) : [];
  }

  // The value to use for an argument. 'first' means the first item of its source (or empty text).
  function defaultOf(arg) {
    if (arg.kind === 'pick' && arg.value === 'first') {
      const list = optionsFor(arg.source);
      return list.length ? list[0][1] : '';
    }
    return arg.value;
  }

  function shadowFor(kind) {
    return shadowSpecs.find(function (s) { return s.kind === kind; }) || null;
  }

  function plainTip(rows) {
    return rows.join(' ').replace(/\{(\w+)\}/g, '$1');
  }

  function define(spec) {
    if (!spec || typeof spec.type !== 'string') fail('a block needs a type');
    if (types[spec.type]) fail('duplicate block ' + spec.type);
    if (!CATEGORIES.some(function (c) { return c.id === spec.cat; })) fail('unknown category for ' + spec.type);
    if (SHAPES.indexOf(spec.shape) === -1) fail('unknown shape for ' + spec.type);
    if (!Array.isArray(spec.rows) || spec.rows.length === 0) fail('no rows for ' + spec.type);

    const args = {};
    Object.keys(spec.args || {}).forEach(function (name) {
      const arg = Object.assign({}, spec.args[name]);
      if (KINDS.indexOf(arg.kind) === -1) fail('unknown kind for ' + spec.type + ' ' + name);
      args[name] = arg;
    });

    const custom = spec.custom === true;
    if (custom && typeof spec.install !== 'function') fail('custom block ' + spec.type + ' needs install');
    if (!custom) {
      // Every {ARG} in a label must be an argument, and every argument must be in a label.
      const used = Object.create(null);
      spec.rows.forEach(function (row) {
        (row.match(/\{\w+\}/g) || []).forEach(function (token) {
          const name = token.slice(1, -1);
          if (!args[name]) fail('label of ' + spec.type + ' uses {' + name + '} with no argument');
          used[name] = true;
        });
      });
      Object.keys(args).forEach(function (name) {
        if (!used[name]) fail(spec.type + ' argument ' + name + ' is not in its label');
      });
    }

    const normal = {
      type: spec.type,
      cat: spec.cat,
      shape: spec.shape,
      rows: spec.rows.slice(),
      args: args,
      tip: spec.tip || plainTip(spec.rows),
      stage: spec.stage !== false,
      custom: custom,
      install: custom ? spec.install : null
    };
    types[spec.type] = normal;
    order.push(spec.type);
    return normal;
  }

  // A shadow block fills a value slot until something is plugged in. kind is num, text, colour or note.
  function defineShadow(spec) {
    if (!spec || typeof spec.type !== 'string' || !spec.type.startsWith('cl_')) fail('a shadow needs a cl_ type');
    if (shadowSpecs.some(function (s) { return s.type === spec.type || s.kind === spec.kind; })) {
      fail('duplicate shadow ' + spec.type);
    }
    shadowSpecs.push(Object.assign({}, spec));
    return spec;
  }

  function get(type) {
    return types[type] || null;
  }

  function all() {
    return order.map(function (type) { return types[type]; });
  }

  function byCategory(catId) {
    return all().filter(function (spec) { return spec.cat === catId; });
  }

  // Blockly field for one argument's shadow or field kind. Shadows put a value into the block.
  function makeShadowState(arg) {
    const shadow = shadowFor(arg.kind);
    const fields = {};
    fields[shadow.field] = arg.value;
    return { type: shadow.type, fields: fields };
  }

  function buildRow(block, row, args) {
    let dummy = null;
    row.split(/(\{\w+\})/).forEach(function (part) {
      if (part === '') return;
      const token = /^\{(\w+)\}$/.exec(part);
      if (!token) {
        const text = part.trim();
        if (!text) return;
        dummy = dummy || block.appendDummyInput();
        dummy.appendField(text);
        return;
      }
      const name = token[1];
      const arg = args[name];
      if (arg.kind === 'stack') {
        block.appendStatementInput(name);
        dummy = null;
      } else if (arg.kind === 'bool') {
        block.appendValueInput(name).setCheck('Boolean');
        dummy = null;
      } else if (shadowFor(arg.kind)) {
        const input = block.appendValueInput(name);
        input.setCheck(VALUE_CHECK);
        input.connection.setShadowState(makeShadowState(arg));
        dummy = null;
      } else {
        dummy = dummy || block.appendDummyInput();
        dummy.appendField(C.Fields.make(Object.assign({}, arg, { value: defaultOf(arg) })), name);
      }
    });
  }

  // A starting block: a round top that stays when Blockly sets the style again (as it does for a new theme),
  // and Duplicate and Ctrl+C that take the whole script, not just the first block.
  function makeHat(block) {
    Object.defineProperty(block, 'hat', { get: function () { return 'cap'; }, set: function () {}, configurable: true });
    const plain = block.toCopyData;
    if (plain) block.toCopyData = function () { return plain.call(this, true); };
  }

  function buildBlock(block, spec) {
    block.setStyle('cl_' + spec.cat);
    block.setInputsInline(true);
    block.setTooltip(spec.tip);
    switch (spec.shape) {
      case 'hat':
        makeHat(block);
        block.setNextStatement(true);
        break;
      case 'stack':
        block.setPreviousStatement(true);
        block.setNextStatement(true);
        break;
      case 'cap':
        block.setPreviousStatement(true);
        break;
      case 'value':
        block.setOutput(true, ['Number', 'String']);
        break;
      case 'boolean':
        block.setOutput(true, 'Boolean');
        break;
    }
    spec.rows.forEach(function (row) { buildRow(block, row, spec.args); });
  }

  // The name of the block a palette button should drop: its type and the field values it needs.
  // opts (optional): { names: { ARG: {id} } } for variable, list and message arguments, and
  // { extraState } for My Blocks. Drop and pick fields get their default values.
  function paletteState(type, opts) {
    const spec = get(type);
    if (!spec) fail('no block ' + type);
    const state = { kind: 'block', type: type };
    const fields = {};
    const names = (opts && opts.names) || {};
    Object.keys(spec.args).forEach(function (name) {
      const arg = spec.args[name];
      if (arg.kind === 'drop' || arg.kind === 'pick') {
        fields[name] = defaultOf(arg);
      } else if ((arg.kind === 'var' || arg.kind === 'list' || arg.kind === 'message') && names[name]) {
        fields[name] = { id: names[name].id };
      }
    });
    if (Object.keys(fields).length) state.fields = fields;
    if (opts && opts.extraState) state.extraState = JSON.parse(JSON.stringify(opts.extraState));
    return state;
  }

  // Registers the field types, the renderer, the two themes and every block with Blockly.
  // Safe to call twice with the same Blockly: the second call does nothing.
  function installAll(B) {
    if (!B || installedWith.has(B)) return;
    installedWith.add(B);
    C.Fields.install(B);
    C.Renderer.install(B);
    B.Theme.defineTheme('clackety-light', C.BlockTheme.make('light', B));
    B.Theme.defineTheme('clackety-dark', C.BlockTheme.make('dark', B));

    shadowSpecs.forEach(function (shadow) {
      const def = {};
      def[shadow.type] = {
        init: function () {
          this.setStyle('cl_slot');
          this.setOutput(true, VALUE_CHECK);
          this.appendDummyInput().appendField(C.Fields.make(shadow), shadow.field);
        }
      };
      B.common.defineBlocks(def);
    });

    const installedFns = [];
    order.forEach(function (type) {
      const spec = types[type];
      if (spec.custom) {
        if (installedFns.indexOf(spec.install) === -1) {
          installedFns.push(spec.install);
          spec.install(B);
        }
        return;
      }
      const def = {};
      def[type] = {
        init: function () { buildBlock(this, spec); }
      };
      B.common.defineBlocks(def);
    });
  }

  C.Blocks = {
    define: define,
    defineShadow: defineShadow,
    get: get,
    all: all,
    byCategory: byCategory,
    categories: CATEGORIES.map(function (c) { return Object.assign({}, c); }),
    options: options,
    optionsFor: optionsFor,
    keyOptions: keyOptions,
    defaultOf: defaultOf,
    shadowFor: shadowFor,
    paletteState: paletteState,
    installAll: installAll,
    makeHat: makeHat
  };
})(globalThis.Clackety = globalThis.Clackety || {});
