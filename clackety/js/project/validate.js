// js/project/validate.js
// C.Validate: checks and safely repairs project and challenge files
// (docs/PROJECT-FORMAT.md sections 2 and 4). Headless.
// Nothing from the file is copied wholesale: a new object is built from the parts that are known.
(function (C) {
  'use strict';

  const MSG = {
    damaged: 'This file is damaged or is not a Clackety file, so it can\'t be opened. Your current project has not changed.',
    notOurs: 'This is not a Clackety file. Choose a file whose name ends in .clackety.json.',
    notChallenge: 'This is not a Clackety challenge.',
    newer: 'This file was made with a newer Clackety. Use the newest version to open it.',
    missing: 'Part of this file is missing, so it can\'t be opened. Your current project has not changed.',
    tooBig: 'This project is too big to open.',
    tooLong: 'This project has a script that is too long to open: Clackety can join 1,200 blocks in one script. The file has not been changed.',
    newCheck: 'This challenge uses a check Clackety does not know. Use the newest version to open it.'
  };

  const MAX_CHARS = 20 * 1024 * 1024;
  const MAX_SPRITES = 100;
  const MAX_BLOCKS = 20000;
  const MAX_NAMES = 2000;
  const MAX_COSTUMES = 40;
  const MAX_COMMENTS = 500;
  const MAX_NESTING = 500; // blocks inside blocks
  // Blocks from the top of a script to its end, along `next` and into inputs. Blockly draws a script with
  // functions that call themselves, and Chrome runs out of room soon after this. The editor does not let a
  // script grow past it (C.Blocks.installAll), so it is only met in files made in other ways.
  const MAX_PATH = 1200;
  const MAX_TEXT = 10000;
  const NAME_MAX = 24;
  const RESERVED = ['__proto__', 'constructor', 'prototype'];
  const SPECIAL_PICKS = ['_mouse_', '_random_', '_me_', '_stage_'];
  const TURN_STYLES = ['spin', 'flip', 'none'];
  const PARAM_TYPES = ['number', 'text', 'true-false'];
  const NAME_KINDS = { var: 'variable', list: 'list', message: 'message' };
  const SHADOW_TYPES = { cl_number: 'num', cl_text: 'text', cl_colour: 'colour', cl_note: 'note' };
  const GREY = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAIAAABLbSncAAAALUlEQVR4nGOIiorahwGioqIYIBSa6L59+xiQOcgMBmSFyFoJSWA3CrvluJwLAFqYe8FeiJOUAAAAAElFTkSuQmCC';
  // Only PNG, JPEG and WebP, and the first bytes must match the type.
  const PICTURE = /^data:image\/(png;base64,iVBORw0KGgo|jpeg;base64,\/9j\/|webp;base64,UklGR)[A-Za-z0-9+/]*={0,2}$/;

  class Refusal extends Error {}
  function refuse(message) { throw new Refusal(message); }

  // ---------- small helpers ----------

  function isObject(v) { return v !== null && typeof v === 'object' && !Array.isArray(v); }
  function has(obj, key) { return Object.prototype.hasOwnProperty.call(obj, key); }
  function own(obj, key) { return isObject(obj) && has(obj, key) ? obj[key] : undefined; }
  function listOf(v) { return Array.isArray(v) ? v : []; }
  function lower(s) { return String(s).toLowerCase(); }

  // An id that is safe as an object key, in an attribute and in a selector.
  function goodId(v) {
    return typeof v === 'string' && /^[^\s"'\\<>&]{1,64}$/.test(v) && RESERVED.indexOf(v) === -1;
  }
  function goodOwnerId(v) { return typeof v === 'string' && /^[A-Za-z0-9-][\w-]{0,63}$/.test(v) && RESERVED.indexOf(v) === -1; }

  // Collects what was repaired, to be told to the user once each.
  function newLog() {
    return { flags: new Set(), pictures: 0, unknown: 0 };
  }

  const FLAG_TEXT = {
    shape: 'Some blocks did not fit together and were left out.',
    deep: 'Some blocks were inside too many other blocks and were left out.',
    myblock: 'A My Block that had no steps was left out.',
    number: 'Some numbers were out of range and were changed.',
    setting: 'Some settings were not valid and were reset.',
    double: 'Some parts had the same name or id and were changed.',
    name: 'A missing variable, list or message was made again.',
    costumes: 'Some extra costumes or comments were left out.'
  };

  function notesOf(log) {
    const notes = [];
    if (log.pictures) notes.push(log.pictures === 1 ? 'A picture was missing.' : log.pictures + ' pictures were missing.');
    if (log.unknown) {
      notes.push(log.unknown === 1 ? '1 block was not recognised and was left out.'
        : log.unknown + ' blocks were not recognised and were left out.');
    }
    Object.keys(FLAG_TEXT).forEach(function (key) { if (log.flags.has(key)) notes.push(FLAG_TEXT[key]); });
    return notes;
  }

  // A number inside lo..hi. Missing: the fallback, silently. Wrong or outside: repaired, and noted.
  function number(v, lo, hi, fallback, log) {
    if (v === undefined) return fallback;
    if (typeof v !== 'number' || !Number.isFinite(v)) { log.flags.add('number'); return fallback; }
    if (v < lo || v > hi) { log.flags.add('number'); return Math.min(hi, Math.max(lo, v)); }
    return v;
  }

  function flag(v, fallback, log) {
    if (v === undefined) return fallback;
    if (typeof v !== 'boolean') { log.flags.add('setting'); return fallback; }
    return v;
  }

  // Trimmed text of at most max characters; the fallback when there is none.
  function label(v, max, fallback, log) {
    if (v === undefined) return fallback;
    if (typeof v !== 'string') { log.flags.add('setting'); return fallback; }
    const out = v.trim().slice(0, max).trim();
    if (out !== v) log.flags.add('setting');
    return out || fallback;
  }

  // `wanted`, or 'wanted 2', 'wanted 3'… so that it is not in `used` (a Set of lower-case names).
  function freeName(wanted, used, log) {
    if (!used.has(lower(wanted))) return wanted;
    log.flags.add('double');
    const base = wanted.replace(/ \d+$/, '');
    for (let n = 2; ; n++) {
      const tail = ' ' + n;
      const candidate = base.slice(0, NAME_MAX - tail.length).trim() + tail;
      if (!used.has(lower(candidate))) return candidate;
    }
  }

  // Gives each thing a good id that nothing else in `used` has.
  function claimId(wanted, prefix, used, good, log) {
    if (good(wanted) && !used.has(wanted)) { used.add(wanted); return wanted; }
    if (wanted !== undefined) log.flags.add('double');
    let id = C.util.uid(prefix);
    while (used.has(id)) id = C.util.uid(prefix);
    used.add(id);
    return id;
  }

  // ---------- costumes ----------

  function goodSrc(src) {
    if (typeof src !== 'string') return false;
    if (src.startsWith('asset:')) return C.Assets.resolve(src) !== null;
    return PICTURE.test(src);
  }

  function costumes(raw, ctx) {
    const log = ctx.log;
    let list = listOf(raw).filter(isObject);
    if (list.length > MAX_COSTUMES) { log.flags.add('costumes'); list = list.slice(0, MAX_COSTUMES); }
    if (!list.length) { log.pictures += 1; list = [{ name: 'blank', src: GREY, w: 96, h: 96 }]; }
    const used = new Set();
    return list.map(function (c) {
      const name = freeName(label(own(c, 'name'), NAME_MAX, 'costume', log), used, log);
      used.add(lower(name));
      let src = own(c, 'src');
      if (!goodSrc(src)) { log.pictures += 1; src = GREY; }
      return {
        id: claimId(own(c, 'id'), 'c', ctx.costumeIds, goodOwnerId, log),
        name: name, src: src,
        w: number(own(c, 'w'), 1, 1280, 96, log),
        h: number(own(c, 'h'), 1, 1280, 96, log)
      };
    });
  }

  // ---------- names ----------

  function scalar(v, log) {
    if (typeof v === 'string') return v.length > MAX_TEXT ? (log.flags.add('setting'), v.slice(0, MAX_TEXT)) : v;
    if (typeof v === 'boolean') return v;
    if (typeof v === 'number' && Number.isFinite(v)) return v;
    if (v !== undefined) log.flags.add('number');
    return 0;
  }

  function names(raw, ctx) {
    const log = ctx.log;
    if (raw !== undefined && !Array.isArray(raw)) refuse(MSG.missing);
    if (listOf(raw).length > MAX_NAMES) refuse(MSG.tooBig);
    listOf(raw).forEach(function (n) {
      const kind = own(n, 'kind');
      if (kind !== 'variable' && kind !== 'list' && kind !== 'message') { log.flags.add('setting'); return; }
      let scope = own(n, 'scope');
      if (scope === undefined) scope = null;
      if (scope !== null) {
        const mapped = ctx.spriteIds.get(scope);
        if (mapped === undefined || kind === 'message') { log.flags.add('setting'); scope = null; } else scope = mapped;
      }
      const wanted = label(own(n, 'name'), NAME_MAX, kind, log);
      const entry = {
        id: claimId(own(n, 'id'), 'n', ctx.nameIds, goodId, log),
        name: freeName(wanted, rivals(ctx, kind, scope), log),
        kind: kind, scope: scope
      };
      if (kind !== 'message') {
        entry.show = flag(own(n, 'show'), true, log);
        const value = own(n, 'value');
        if (kind === 'list') {
          if (value !== undefined && !Array.isArray(value)) log.flags.add('setting');
          if (listOf(value).length > MAX_TEXT) log.flags.add('setting');
          entry.value = listOf(value).slice(0, MAX_TEXT).map(function (v) { return scalar(v, log); });
        } else {
          entry.value = scalar(value, log);
        }
      }
      ctx.names.push(entry);
      // References in the file point at the first name that had this id.
      const oldId = own(n, 'id');
      if (typeof oldId === 'string' && !ctx.nameById.has(oldId)) ctx.nameById.set(oldId, entry);
    });
  }

  // Lower-case names that could be seen together with a new name of this kind and scope.
  function rivals(ctx, kind, scope) {
    return new Set(ctx.names.filter(function (n) {
      return n.kind === kind && (scope === null || n.scope === null || n.scope === scope);
    }).map(function (n) { return lower(n.name); }));
  }

  // The id to use for a block's VAR, LIST or MESSAGE field. Makes a name when it points nowhere.
  function nameRef(value, kind, sprite, ctx) {
    const wanted = own(value, 'id');
    const found = typeof wanted === 'string' ? ctx.nameById.get(wanted) : undefined;
    if (found && found.kind === kind && (found.scope === null || found.scope === sprite.id)) return found.id;
    const key = kind + ' ' + (kind === 'message' ? '' : sprite.id + ' ') + wanted;
    if (ctx.made.has(key)) return ctx.made.get(key);
    ctx.log.flags.add('name');
    const base = kind === 'variable' ? 'score' : kind;
    let text = base;
    const used = rivals(ctx, kind, null);
    for (let n = 2; used.has(lower(text)); n++) text = base + ' ' + n;
    const entry = { id: claimId(goodId(wanted) && !ctx.nameIds.has(wanted) ? wanted : undefined, 'n', ctx.nameIds, goodId, ctx.log),
      name: text, kind: kind, scope: null };
    if (kind !== 'message') { entry.show = true; entry.value = kind === 'list' ? [] : 0; }
    ctx.names.push(entry);
    ctx.made.set(key, entry.id);
    return entry.id;
  }

  // ---------- blocks ----------

  function shapeOf(type) {
    // Shadow blocks are only allowed as shadows, and they are not in the block list.
    const spec = typeof type === 'string' ? C.Blocks.get(type) : null;
    return spec ? spec.shape : null;
  }

  function takeBlock(ctx) {
    ctx.blocks += 1;
    if (ctx.blocks > MAX_BLOCKS) refuse(MSG.tooBig);
  }

  // The value of a shadow field, or undefined when it is not usable.
  function fieldValue(kind, value, choices) {
    if (kind === 'num') {
      if (typeof value === 'number' && Number.isFinite(value)) return value;
      return typeof value === 'string' && C.Coerce.looksNumeric(value) ? Number(value) : undefined;
    }
    if (kind === 'text') return typeof value === 'string' && value.length <= MAX_TEXT ? value : undefined;
    if (kind === 'colour') return typeof value === 'string' && /^#[0-9a-fA-F]{6}$/.test(value) ? value : undefined;
    return choices.some(function (o) { return o[1] === value; }) ? value : undefined;
  }

  function shadow(raw, kind, at) {
    const ctx = at.ctx;
    if (!isObject(raw)) return null;
    let type = own(raw, 'type');
    if (typeof type !== 'string' || !has(SHADOW_TYPES, type)) {
      ctx.log.flags.add('shape');
      type = C.Blocks.shadowFor(kind).type;
    }
    const spec = C.Blocks.shadowFor(SHADOW_TYPES[type]);
    const rawValue = own(own(raw, 'fields'), spec.field);
    let value = fieldValue(spec.kind, rawValue, spec.options || []);
    if (value === undefined) {
      if (rawValue !== undefined) ctx.log.flags.add(spec.kind === 'num' ? 'number' : 'setting');
      value = spec.value;
    }
    const out = { type: type, id: claimId(own(raw, 'id'), 'b', ctx.blockIds, goodId, ctx.log), fields: {} };
    out.fields[spec.field] = value;
    return out;
  }

  // Keeps the harmless parts of a block that Blockly itself saves.
  function extras(raw, out, log) {
    ['collapsed', 'inline', 'enabled', 'deletable', 'movable', 'editable'].forEach(function (key) {
      if (typeof own(raw, key) === 'boolean') out[key] = raw[key];
    });
    const comment = own(own(raw, 'icons'), 'comment');
    if (isObject(comment)) {
      const c = {};
      const text = own(comment, 'text');
      c.text = typeof text === 'string' ? text.slice(0, MAX_TEXT) : '';
      if (typeof own(comment, 'pinned') === 'boolean') c.pinned = comment.pinned;
      ['height', 'width'].forEach(function (key) {
        if (own(comment, key) !== undefined) c[key] = number(comment[key], 0, 5000, key === 'height' ? 80 : 160, log);
      });
      out.icons = { comment: c };
    }
  }

  function cleanParams(raw, log) {
    const ids = new Set();
    const used = new Set();
    let list = listOf(raw).filter(isObject);
    if (list.length > 6) { log.flags.add('setting'); list = list.slice(0, 6); }
    return list.map(function (p) {
      const name = freeName(label(own(p, 'name'), NAME_MAX, 'input', log), used, log);
      used.add(lower(name));
      let type = own(p, 'type');
      if (PARAM_TYPES.indexOf(type) === -1) { log.flags.add('setting'); type = 'number'; }
      return { id: claimId(own(p, 'id'), 'q', ids, goodId, log), name: name, type: type };
    });
  }

  // The My Blocks of one sprite, taken from the define blocks at the top level.
  function definitions(tops, log) {
    const defs = new Map();
    const usedNames = new Set();
    const usedIds = new Set();
    tops.forEach(function (top) {
      if (own(top, 'type') !== 'my_define') return;
      const extra = own(top, 'extraState');
      const oldId = own(extra, 'id');
      const name = freeName(label(own(extra, 'name'), NAME_MAX, 'my block', log), usedNames, log);
      usedNames.add(lower(name));
      const def = { id: claimId(oldId, 'p', usedIds, goodId, log), name: name, params: cleanParams(own(extra, 'params'), log) };
      if (own(extra, 'warp') === true) def.warp = true;
      defs.set(top, def);
      if (typeof oldId === 'string' && !defs.has(oldId)) defs.set(oldId, def);
    });
    return defs;
  }

  function copyDef(def) {
    return { id: def.id, name: def.name, params: def.params.map(function (p) { return { id: p.id, name: p.name, type: p.type }; }) };
  }

  // One block without what is under it. Returns null when it has to be left out.
  // at = {ctx, sprite, defs}; depth = blocks above; nesting = blocks around.
  function block(raw, want, at, depth, nesting) {
    const ctx = at.ctx;
    const log = ctx.log;
    const type = own(raw, 'type');
    const shape = shapeOf(type);
    if (!shape) { log.unknown += 1; return null; }
    const fits = want === 'top' ? true
      : want === 'stack' ? shape === 'stack' || shape === 'cap'
      : want === 'bool' ? shape === 'boolean'
      : shape === 'value' || shape === 'boolean';
    if (!fits) { log.flags.add('shape'); return null; }
    takeBlock(ctx);

    const spec = C.Blocks.get(type);
    const out = { type: type, id: claimId(own(raw, 'id'), 'b', ctx.blockIds, goodId, log) };
    const fields = own(raw, 'fields');
    const inputs = own(raw, 'inputs');
    extras(raw, out, log);

    if (spec.custom) {
      const extra = own(raw, 'extraState');
      if (type === 'my_define') {
        const def = at.defs.get(raw);
        if (!def) { log.flags.add('shape'); return null; }
        out.extraState = copyDef(def);
        if (def.warp) out.extraState.warp = true;
      } else if (type === 'my_call') {
        const def = at.defs.get(own(extra, 'id'));
        if (!def) { log.flags.add('myblock'); return null; }
        out.extraState = copyDef(def);
        def.params.forEach(function (p) {
          const kind = p.type === 'true-false' ? 'bool' : p.type === 'number' ? 'num' : 'text';
          valueInput(out, inputs, 'P_' + p.id, kind, at, depth, nesting);
        });
      } else {
        out.extraState = {
          defId: goodId(own(extra, 'defId')) ? extra.defId : '',
          id: goodId(own(extra, 'id')) ? extra.id : '',
          name: label(own(extra, 'name'), NAME_MAX, 'input', log)
        };
      }
      return out;
    }

    Object.keys(spec.args).forEach(function (name) {
      const arg = spec.args[name];
      const kind = arg.kind;
      if (kind === 'stack') {
        const first = own(own(inputs, name), 'block');
        if (first === undefined) return;
        if (nesting >= MAX_NESTING) { log.flags.add('deep'); return; }
        const child = chain(first, 'stack', at, depth + 1, nesting + 1);
        if (child) put(out, 'inputs', name, { block: child });
      } else if (kind === 'bool' || kind === 'num' || kind === 'text' || kind === 'colour' || kind === 'note') {
        valueInput(out, inputs, name, kind, at, depth, nesting);
      } else if (NAME_KINDS[kind]) {
        put(out, 'fields', name, { id: nameRef(own(fields, name), NAME_KINDS[kind], at.sprite, ctx) });
      } else {
        const value = own(fields, name);
        if (value === undefined) return;
        if (kind === 'drop') {
          if (arg.options.some(function (o) { return o[1] === value; })) put(out, 'fields', name, value);
          else { log.flags.add('setting'); put(out, 'fields', name, arg.value); }
        } else {
          // A pick of something that is gone stays: the block shows "(missing)".
          const id = ctx.spriteIds.get(value);
          if (SPECIAL_PICKS.indexOf(value) !== -1 || value === '') put(out, 'fields', name, value);
          else if (id !== undefined) put(out, 'fields', name, id);
          else if (goodOwnerId(value)) put(out, 'fields', name, value);
          else { log.flags.add('setting'); put(out, 'fields', name, ''); }
        }
      }
    });
    return out;
  }

  function put(out, part, name, value) { (out[part] = out[part] || {})[name] = value; }

  function valueInput(out, inputs, name, kind, at, depth, nesting) {
    const raw = own(inputs, name);
    if (!isObject(raw)) return;
    const input = {};
    if (kind !== 'bool' && own(raw, 'shadow') !== undefined) {
      const s = shadow(raw.shadow, kind, at);
      if (s) input.shadow = s;
    }
    const child = own(raw, 'block');
    if (child !== undefined) {
      if (nesting >= MAX_NESTING) at.ctx.log.flags.add('deep');
      else {
        // A number or text slot takes a true/false block too; a true/false slot takes nothing else.
        const made = block(child, kind === 'bool' ? 'bool' : 'value', at, depth + 1, nesting + 1);
        if (made) input.block = made;
      }
    }
    if (input.shadow || input.block) put(out, 'inputs', name, input);
  }

  // A block and the ones joined under it. A loop, so long scripts are safe.
  // A block that has to go is stepped over, and the ones below it are kept.
  function chain(raw, want, at, depth, nesting) {
    const log = at.ctx.log;
    let head = null;
    let last = null;
    let next = raw;
    let steps = 0;
    while (next !== undefined && next !== null) {
      if (depth + steps >= MAX_PATH) refuse(MSG.tooLong);
      steps += 1;
      if (!isObject(next)) { log.flags.add('shape'); break; }
      const below = own(own(next, 'next'), 'block');
      const made = block(next, last ? 'stack' : want, at, depth + steps - 1, nesting);
      next = below;
      if (!made) continue;
      if (last) last.next = { block: made }; else head = made;
      last = made;
      const shape = shapeOf(made.type);
      const goesOn = shape === 'stack' || shape === 'hat';
      if (!goesOn && next !== undefined && next !== null) {
        log.flags.add('shape');
        break;
      }
    }
    return head;
  }

  function scripts(raw, sprite, ctx) {
    const log = ctx.log;
    const out = { languageVersion: 0, blocks: [] };
    if (raw === undefined) return out;
    if (!isObject(raw) || (has(raw, 'blocks') && !Array.isArray(raw.blocks))) {
      log.flags.add('shape');
      return out;
    }
    const tops = listOf(own(raw, 'blocks'));
    if (tops.length > MAX_BLOCKS) refuse(MSG.tooBig);
    const at = { ctx: ctx, sprite: sprite, defs: definitions(tops.filter(isObject), log) };
    tops.forEach(function (top) {
      if (!isObject(top)) { log.flags.add('shape'); return; }
      const made = chain(top, 'top', at, 0, 0);
      if (!made) return;
      ['x', 'y'].forEach(function (key) {
        if (own(top, key) !== undefined) made[key] = number(top[key], -100000, 100000, 0, log);
      });
      out.blocks.push(made);
    });
    return out;
  }

  function comments(raw, ctx) {
    const log = ctx.log;
    let list = listOf(raw).filter(isObject);
    if (list.length > MAX_COMMENTS) { log.flags.add('costumes'); list = list.slice(0, MAX_COMMENTS); }
    return list.map(function (c) {
      const out = { id: claimId(own(c, 'id'), 'm', ctx.commentIds, goodId, log) };
      ['x', 'y', 'width', 'height'].forEach(function (key) {
        if (own(c, key) !== undefined) out[key] = number(c[key], -100000, 100000, 0, log);
      });
      const text = own(c, 'text');
      if (typeof text === 'string') out.text = text.slice(0, MAX_TEXT);
      ['collapsed', 'editable', 'movable', 'deletable'].forEach(function (key) {
        if (typeof own(c, key) === 'boolean') out[key] = c[key];
      });
      return out;
    });
  }

  // ---------- project ----------

  function buildProject(raw, log) {
    if (!isObject(raw)) refuse(MSG.damaged);
    if (own(raw, 'format') !== 'clackety-project') refuse(MSG.notOurs);
    if (Number(own(raw, 'version')) > 1) refuse(MSG.newer);
    const all = own(raw, 'sprites');
    if (!Array.isArray(all) || !all.length || !all.every(isObject)) refuse(MSG.missing);
    if (all.length > MAX_SPRITES + 1) refuse(MSG.tooBig);
    const stageRaw = all.find(function (s) { return own(s, 'kind') === 'stage'; });
    if (!stageRaw) refuse(MSG.missing);
    if (all[0] !== stageRaw) log.flags.add('setting');
    const ordered = [stageRaw].concat(all.filter(function (s) { return s !== stageRaw; }));

    const ctx = {
      log: log, blocks: 0,
      spriteIds: new Map(), costumeIds: new Set(), nameIds: new Set(), blockIds: new Set(), commentIds: new Set(),
      names: [], nameById: new Map(), made: new Map()
    };

    const usedIds = new Set();
    const usedNames = new Set(['stage']);
    const made = ordered.map(function (s, i) {
      const isStage = i === 0;
      if (!isStage && own(s, 'kind') !== 'sprite') log.flags.add('setting');
      const oldId = own(s, 'id');
      const id = claimId(oldId, 's', usedIds, goodOwnerId, log);
      if (typeof oldId === 'string' && !ctx.spriteIds.has(oldId)) ctx.spriteIds.set(oldId, id);
      let name = 'Stage';
      if (!isStage) {
        name = freeName(label(own(s, 'name'), NAME_MAX, 'Sprite', log), usedNames, log);
        usedNames.add(lower(name));
      }
      const looks = costumes(own(s, 'costumes'), ctx);
      // The costume worn at Go, found by the id it had in the file.
      const wanted = own(s, 'costume');
      const rawLooks = listOf(own(s, 'costumes')).filter(isObject);
      const at = rawLooks.findIndex(function (c) { return own(c, 'id') === wanted; });
      let worn = at >= 0 && looks[at] ? looks[at] : null;
      if (!worn) {
        if (wanted !== undefined) log.flags.add('setting');
        worn = looks[0];
      }
      let turn = own(s, 'turnStyle');
      if (turn !== undefined && TURN_STYLES.indexOf(turn) === -1) log.flags.add('setting');
      if (TURN_STYLES.indexOf(turn) === -1) turn = 'spin';
      let heading = number(own(s, 'heading'), -Infinity, Infinity, 0, log);
      if (heading < 0 || heading >= 360) { log.flags.add('number'); heading = ((heading % 360) + 360) % 360; }
      return {
        id: id, kind: isStage ? 'stage' : 'sprite', name: name,
        x: isStage ? 0 : number(own(s, 'x'), -380, 380, 0, log),
        y: isStage ? 0 : number(own(s, 'y'), -260, 260, 0, log),
        heading: isStage ? 0 : heading,
        size: isStage ? 100 : number(own(s, 'size'), 5, 400, 100, log),
        visible: isStage ? true : flag(own(s, 'visible'), true, log),
        turnStyle: isStage ? 'spin' : turn,
        costume: worn.id, costumes: looks
      };
    });

    names(own(raw, 'names'), ctx);
    made.forEach(function (sprite, i) {
      sprite.blocks = scripts(own(ordered[i], 'blocks'), sprite, ctx);
      sprite.comments = comments(own(ordered[i], 'comments'), ctx);
    });
    if (!ctx.names.some(function (n) { return n.kind === 'message'; })) {
      ctx.names.push({ id: claimId(undefined, 'n', ctx.nameIds, goodId, log), name: 'go', kind: 'message', scope: null });
    }
    return {
      format: 'clackety-project', version: 1,
      title: label(own(raw, 'title'), 60, 'My project', log),
      sprites: made, names: ctx.names
    };
  }

  // Text is read as JSON; anything else is checked as it is.
  function read(input) {
    if (typeof input !== 'string') return input;
    if (input.length > MAX_CHARS) refuse(MSG.tooBig);
    try {
      return JSON.parse(input.replace(/^\uFEFF/, ''));
    } catch (err) {
      return refuse(MSG.damaged);
    }
  }

  function guarded(work) {
    try {
      return work();
    } catch (err) {
      if (err instanceof Refusal) return { ok: false, message: err.message };
      console.error('Clackety: could not check a file', err);
      return { ok: false, message: MSG.damaged };
    }
  }

  function project(input) {
    return guarded(function () {
      const log = newLog();
      const made = buildProject(read(input), log);
      return { ok: true, project: made, notes: notesOf(log) };
    });
  }

  // ---------- challenge ----------

  const CHECKS = {
    uses: ['blocks', 'min', 'sprite'], avoids: ['blocks', 'max'], size: ['max'],
    sprite: ['sprite', 'prop', 'op', 'value', 'tol'], variable: ['name', 'op', 'value', 'tol'],
    list: ['name', 'items', 'length', 'op'], says: ['sprite', 'text', 'match', 'kind'],
    'says-order': ['texts', 'match'], 'never-says': ['text', 'match'],
    visits: ['sprite', 'points', 'tol', 'ordered'], 'stays-inside': ['sprite', 'x', 'y'],
    draws: ['points', 'tol', 'anywhere', 'turn'], 'line-count': ['op', 'value'],
    'costume-changes': ['sprite', 'op', 'value'], message: ['name'], sound: ['op', 'value'],
    clones: ['op', 'value'], ran: ['block', 'op', 'value'], finishes: []
  };
  const CONCEPTS = ['sequence', 'selection', 'iteration', 'variables', 'messages', 'lists', 'my-blocks'];

  // A copy of plain data with limits on depth, length and size. undefined for anything else.
  function plain(v, depth) {
    if (v === null || typeof v === 'boolean') return v;
    if (typeof v === 'number') return Number.isFinite(v) ? v : undefined;
    if (typeof v === 'string') return v.slice(0, 1000);
    if (depth >= 4 || typeof v !== 'object') return undefined;
    if (Array.isArray(v)) {
      return v.slice(0, 2000).map(function (item) { const c = plain(item, depth + 1); return c === undefined ? null : c; });
    }
    const out = {};
    Object.keys(v).slice(0, 100).forEach(function (key) {
      if (RESERVED.indexOf(key) !== -1) return;
      const c = plain(v[key], depth + 1);
      if (c !== undefined) out[key] = c;
    });
    return out;
  }

  function checks(raw, max) {
    if (raw === undefined) return [];
    if (!Array.isArray(raw)) refuse(MSG.missing);
    if (raw.length > max) refuse(MSG.tooBig);
    return raw.map(function (c) {
      if (!isObject(c)) refuse(MSG.missing);
      const type = own(c, 'type');
      if (typeof type !== 'string' || !has(CHECKS, type)) refuse(MSG.newCheck);
      const out = { type: type };
      CHECKS[type].concat('fail', 'pass').forEach(function (key) {
        const value = plain(own(c, key), 0);
        if (value !== undefined) out[key] = value;
      });
      return out;
    });
  }

  function run(raw) {
    if (!isObject(raw)) refuse(MSG.missing);
    const out = {};
    const log = newLog();
    if (has(raw, 'seconds')) out.seconds = number(raw.seconds, 0.1, 120, 10, log);
    ['seed', 'answers', 'inputs', 'set'].forEach(function (key) {
      const value = plain(own(raw, key), 0);
      if (value !== undefined) out[key] = value;
    });
    if (out.answers !== undefined && out.answers !== null && !Array.isArray(out.answers)) refuse(MSG.missing);
    if (out.inputs !== undefined && !(Array.isArray(out.inputs) && out.inputs.every(isObject))) refuse(MSG.missing);
    if (out.set !== undefined && !isObject(out.set)) refuse(MSG.missing);
    out.checks = checks(own(raw, 'checks'), 30);
    return out;
  }

  function buildChallenge(raw) {
    if (!isObject(raw)) refuse(MSG.damaged);
    if (own(raw, 'format') !== 'clackety-challenge') refuse(MSG.notChallenge);
    if (Number(own(raw, 'version')) > 1) refuse(MSG.newer);
    const log = newLog();
    const kind = own(raw, 'kind') === 'bughunt' ? 'bughunt' : 'challenge';
    const runs = own(raw, 'runs');
    if (!isObject(own(raw, 'starter')) || !Array.isArray(runs) || !runs.length) refuse(MSG.missing);
    if (runs.length > 5) refuse(MSG.tooBig);
    const starter = buildProject(raw.starter, log);

    const words = function (key, max) {
      const v = own(raw, key);
      return typeof v === 'string' ? v.slice(0, max) : '';
    };
    const id = own(raw, 'id');
    const out = {
      format: 'clackety-challenge', version: 1,
      id: typeof id === 'string' && /^[a-z0-9-]{1,40}$/.test(id) && RESERVED.indexOf(id) === -1 ? id : C.util.uid('my'),
      kind: kind,
      title: words('title', 60).trim() || 'My challenge',
      level: Math.round(number(own(raw, 'level'), 1, 4, 1, log)),
      concepts: listOf(own(raw, 'concepts')).filter(function (c) { return CONCEPTS.indexOf(c) !== -1; }).slice(0, 7),
      goal: words('goal', 600)
    };
    if (kind === 'bughunt') out.symptom = words('symptom', 600);
    out.hints = listOf(own(raw, 'hints')).filter(function (h) { return typeof h === 'string'; })
      .slice(0, 3).map(function (h) { return h.slice(0, 300); });
    const allowed = own(raw, 'allowed');
    out.allowed = Array.isArray(allowed)
      ? allowed.slice(0, 500).filter(function (t) { return typeof t === 'string' && !!C.Blocks.get(t); })
      : null;
    out.starter = starter;
    out.runs = runs.map(run);
    out.checks = checks(own(raw, 'checks'), 10);
    out.success = words('success', 600);
    return { ok: true, challenge: out, notes: notesOf(log) };
  }

  function challenge(input) {
    return guarded(function () { return buildChallenge(read(input)); });
  }

  C.Validate = { project: project, challenge: challenge, messages: MSG, maxFileSize: MAX_CHARS };
})(globalThis.Clackety = globalThis.Clackety || {});
