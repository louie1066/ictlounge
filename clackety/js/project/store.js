// js/project/store.js
// Owner: task 5. C.Store: the one source of truth for the saved project (docs/PROJECT-FORMAT.md). Headless.
(function (C) {
  'use strict';

  const NAME_MAX = 24;
  const TITLE_MAX = 60;
  const COSTUME_MAX = 40;
  const LIMITS = { x: [-380, 380], y: [-260, 260], size: [5, 400] };
  const TURN_STYLES = ['spin', 'flip', 'none'];
  const STAGE_NAME = 'Stage';
  // A see-through 1×1 picture, for a sprite or costume that is added with no picture yet.
  const BLANK = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNgYGBgAAAABQABeqhXUAAAAABJRU5ErkJggg==';

  let project = null;
  let currentId = null;
  let slot = 'free';
  let generation = 0; // goes up with every setProject, so an old "restore" does nothing

  const clone = function (v) { return C.util.clone(v); };
  const lower = function (s) { return String(s).toLowerCase(); };
  const uid = function (p) { return C.util.uid(p); };

  function emit(what, spriteId, opts) {
    C.Bus.emit('project:changed', {
      what: what,
      spriteId: spriteId === undefined ? null : spriteId,
      source: opts && opts.source !== undefined ? opts.source : null
    });
  }

  function find(id) {
    return project ? project.sprites.find(function (s) { return s.id === id; }) || null : null;
  }

  function stage() {
    return project ? project.sprites.find(function (s) { return s.kind === 'stage'; }) || null : null;
  }

  function sprites() {
    return project ? project.sprites.filter(function (s) { return s.kind !== 'stage'; }) : [];
  }

  function emptyBlocks() { return { languageVersion: 0, blocks: [] }; }

  // Cuts a name to the longest allowed and, if it is taken, adds a number ("Tock 2") that still fits.
  function freeName(wanted, taken) {
    const start = String(wanted).trim().slice(0, NAME_MAX).trim() || 'Sprite';
    const used = new Set(taken.map(lower));
    if (!used.has(lower(start))) return start;
    const base = start.replace(/ \d+$/, '');
    for (let n = 2; ; n++) {
      const tail = ' ' + n;
      const candidate = base.slice(0, NAME_MAX - tail.length).trim() + tail;
      if (!used.has(lower(candidate))) return candidate;
    }
  }

  function spriteNames(exceptId) {
    return [STAGE_NAME].concat(sprites().filter(function (s) { return s.id !== exceptId; })
      .map(function (s) { return s.name; }));
  }

  function makeCostume(c, taken) {
    return {
      id: uid('c'),
      name: freeName(c && c.name ? c.name : 'costume', taken),
      src: c && c.src ? String(c.src) : BLANK,
      w: c && c.w > 0 ? Number(c.w) : 96,
      h: c && c.h > 0 ? Number(c.h) : 96
    };
  }

  function makeCostumes(list) {
    const out = [];
    (list && list.length ? list.slice(0, COSTUME_MAX) : [{ name: 'blank' }]).forEach(function (c) {
      out.push(makeCostume(c, out.map(function (o) { return o.name; })));
    });
    return out;
  }

  function makeSprite(name, costumes, kind) {
    return {
      id: uid('s'), kind: kind || 'sprite', name: name,
      x: 0, y: 0, heading: 0, size: 100, visible: true, turnStyle: 'spin',
      costume: costumes[0].id, costumes: costumes,
      blocks: emptyBlocks(), comments: []
    };
  }

  function newProject() {
    const paper = C.Assets.backdrop('plain');
    const tock = C.Assets.sprite('tock');
    const back = makeCostumes([{ name: paper ? paper.name : 'Plain paper', src: 'asset:backdrop/plain', w: 640, h: 400 }]);
    const looks = makeCostumes(tock.costumes.map(function (c) {
      return { name: c.name, src: 'asset:tock/' + c.id, w: c.w, h: c.h };
    }));
    return {
      format: 'clackety-project', version: 1, title: 'My project',
      sprites: [makeSprite(STAGE_NAME, back, 'stage'), makeSprite(tock.name, looks)],
      names: [{ id: uid('n'), name: 'go', kind: 'message', scope: null }]
    };
  }

  function select(id) {
    if (!find(id) || id === currentId) return;
    currentId = id;
    C.Bus.emit('sprite:selected', { spriteId: id });
  }

  // Selects and always says so (used after the list of sprites has changed).
  function reselect(id) {
    currentId = id;
    C.Bus.emit('sprite:selected', { spriteId: id });
  }

  function setProject(next, opts) {
    const o = opts || {};
    project = clone(next);
    slot = o.slot || 'free';
    generation += 1;
    const first = sprites()[0] || stage();
    currentId = first ? first.id : null;
    C.Bus.emit('project:loaded', { reason: o.reason || 'open', slot: slot });
    C.Bus.emit('sprite:selected', { spriteId: currentId });
  }

  function setTitle(text) {
    const title = String(text === undefined || text === null ? '' : text).trim().slice(0, TITLE_MAX).trim();
    if (!project || !title || title === project.title) return false;
    project.title = title;
    emit('title', null);
    return true;
  }

  // ---------- walking blocks ----------

  // Calls fn for every block object (shadows too) in a saved blocks value.
  function walkBlocks(saved, fn) {
    const todo = saved && Array.isArray(saved.blocks) ? saved.blocks.slice() : [];
    while (todo.length) {
      const block = todo.pop();
      if (!block || typeof block !== 'object') continue;
      fn(block);
      if (block.inputs) {
        Object.keys(block.inputs).forEach(function (key) {
          const input = block.inputs[key] || {};
          if (input.shadow) todo.push(input.shadow);
          if (input.block) todo.push(input.block);
        });
      }
      if (block.next) {
        if (block.next.shadow) todo.push(block.next.shadow);
        if (block.next.block) todo.push(block.next.block);
      }
    }
  }

  // ---------- sprites ----------

  function addSprite(spec) {
    const s = spec || {};
    const made = makeSprite(freeName(s.name || 'Sprite', spriteNames()), makeCostumes(s.costumes));
    project.sprites.push(made);
    emit('sprites', made.id);
    reselect(made.id);
    return made;
  }

  function duplicateSprite(id) {
    const original = find(id);
    if (!original || original.kind === 'stage') return null;
    const copy = clone(original);
    const map = new Map(); // old id -> new id, for costumes and the sprite's own names
    copy.id = uid('s');
    copy.name = freeName(original.name, spriteNames());
    copy.x = C.util.clamp(original.x + 20, LIMITS.x[0], LIMITS.x[1]);
    copy.y = C.util.clamp(original.y - 20, LIMITS.y[0], LIMITS.y[1]);
    copy.costumes.forEach(function (c) {
      const fresh = uid('c');
      map.set(c.id, fresh);
      c.id = fresh;
    });
    copy.costume = map.get(original.costume) || copy.costumes[0].id;
    const own = project.names.filter(function (n) { return n.scope === id; }).map(function (n) {
      const made = clone(n);
      made.id = uid('n');
      made.scope = copy.id;
      map.set(n.id, made.id);
      return made;
    });
    // New block ids too, so that "which block is this?" stays one answer across the project.
    walkBlocks(copy.blocks, function (block) {
      if (block.id !== undefined) block.id = uid('b');
      const fields = block.fields;
      if (!fields) return;
      Object.keys(fields).forEach(function (key) {
        const value = fields[key];
        if (typeof value === 'string' && map.has(value)) fields[key] = map.get(value);
        else if (value && typeof value === 'object' && map.has(value.id)) value.id = map.get(value.id);
      });
    });
    (copy.comments || []).forEach(function (comment) {
      if (comment && comment.id !== undefined) comment.id = uid('m');
    });
    project.sprites.splice(project.sprites.indexOf(original) + 1, 0, copy);
    Array.prototype.push.apply(project.names, own);
    emit('sprites', copy.id);
    reselect(copy.id);
    return copy;
  }

  // Names of the other sprites (and the stage) whose blocks pick this sprite.
  function blockersOf(id) {
    const out = [];
    project.sprites.forEach(function (other) {
      if (other.id === id) return;
      let uses = false;
      walkBlocks(other.blocks, function (block) {
        const fields = block.fields;
        if (fields && Object.keys(fields).some(function (key) { return fields[key] === id; })) uses = true;
      });
      if (uses) out.push(other.name);
    });
    return out;
  }

  function deleteSprite(id) {
    const target = find(id);
    if (!target || target.kind === 'stage') return null;
    const blockedBy = blockersOf(id);
    if (blockedBy.length) return { blockedBy: blockedBy };

    const index = project.sprites.indexOf(target);
    const own = [];
    project.names.forEach(function (n, i) { if (n.scope === id) own.push({ entry: n, at: i }); });
    project.sprites.splice(index, 1);
    project.names = project.names.filter(function (n) { return n.scope !== id; });
    const gen = generation;
    let done = false;
    emit('sprites', id);
    if (currentId === id) {
      const left = sprites();
      const before = project.sprites.slice(0, index).filter(function (s) { return s.kind !== 'stage'; }).length;
      reselect(left.length ? left[Math.max(0, before - 1)].id : stage().id);
    }

    return function restore() {
      if (done || gen !== generation) return false;
      done = true;
      target.name = freeName(target.name, spriteNames());
      project.sprites.splice(Math.min(index, project.sprites.length), 0, target);
      own.forEach(function (o) {
        o.entry.name = freeVariableName(o.entry.name, o.entry.kind, o.entry.scope);
        project.names.splice(Math.min(o.at, project.names.length), 0, o.entry);
      });
      emit('sprites', id);
      reselect(id);
      return true;
    };
  }

  function updateSprite(id, patch, opts) {
    const target = find(id);
    if (!target || !patch) return null;
    const isStage = target.kind === 'stage';
    let changed = false;
    const set = function (key, value) {
      if (target[key] !== value) { target[key] = value; changed = true; }
    };
    const number = function (v) {
      const n = typeof v === 'string' && v.trim() === '' ? NaN : Number(v);
      return Number.isFinite(n) ? n : null;
    };
    if (patch.costume !== undefined && target.costumes.some(function (c) { return c.id === patch.costume; })) {
      set('costume', patch.costume);
    }
    if (!isStage) {
      if (patch.name !== undefined) {
        const wanted = String(patch.name).trim();
        if (wanted) set('name', freeName(wanted, spriteNames(id)));
      }
      ['x', 'y', 'size'].forEach(function (key) {
        const n = patch[key] === undefined ? null : number(patch[key]);
        if (n !== null) set(key, C.util.clamp(n, LIMITS[key][0], LIMITS[key][1]));
      });
      const heading = patch.heading === undefined ? null : number(patch.heading);
      if (heading !== null) set('heading', ((heading % 360) + 360) % 360);
      if (patch.visible !== undefined) set('visible', !!patch.visible);
      if (TURN_STYLES.indexOf(patch.turnStyle) >= 0) set('turnStyle', patch.turnStyle);
    }
    if (changed) emit('sprite', id, opts);
    return target;
  }

  // toIndex counts sprites only (not the stage): 0 is the back.
  function moveSprite(id, toIndex) {
    const target = find(id);
    if (!target || target.kind === 'stage' || !Number.isFinite(toIndex)) return false;
    const list = sprites();
    const from = list.indexOf(target);
    const to = C.util.clamp(Math.round(toIndex), 0, list.length - 1);
    if (from === to) return false;
    list.splice(from, 1);
    list.splice(to, 0, target);
    project.sprites = [stage()].concat(list);
    emit('sprites', id);
    return true;
  }

  function setBlocks(id, data, opts) {
    const target = find(id);
    if (!target) return false;
    const blocks = data && data.blocks ? clone(data.blocks) : emptyBlocks();
    const comments = data && data.comments ? clone(data.comments) : [];
    if (JSON.stringify([blocks, comments]) === JSON.stringify([target.blocks, target.comments])) return false;
    target.blocks = blocks;
    target.comments = comments;
    emit('blocks', id, opts);
    return true;
  }

  // ---------- costumes ----------

  function costumeNames(target, exceptId) {
    return target.costumes.filter(function (c) { return c.id !== exceptId; }).map(function (c) { return c.name; });
  }

  function addCostume(spriteId, spec) {
    const target = find(spriteId);
    if (!target || target.costumes.length >= COSTUME_MAX) return null;
    const made = makeCostume(spec, costumeNames(target));
    target.costumes.push(made);
    emit('costumes', spriteId);
    return made;
  }

  function updateCostume(spriteId, costumeId, patch) {
    const target = find(spriteId);
    const costume = target && target.costumes.find(function (c) { return c.id === costumeId; });
    if (!costume || !patch) return null;
    let changed = false;
    const set = function (key, value) {
      if (costume[key] !== value) { costume[key] = value; changed = true; }
    };
    if (patch.name !== undefined && String(patch.name).trim()) {
      set('name', freeName(patch.name, costumeNames(target, costumeId)));
    }
    if (patch.src) set('src', String(patch.src));
    if (patch.w > 0) set('w', Number(patch.w));
    if (patch.h > 0) set('h', Number(patch.h));
    if (changed) emit('costumes', spriteId);
    return costume;
  }

  function deleteCostume(spriteId, costumeId) {
    const target = find(spriteId);
    if (!target || target.costumes.length < 2) return false;
    const at = target.costumes.findIndex(function (c) { return c.id === costumeId; });
    if (at < 0) return false;
    target.costumes.splice(at, 1);
    if (target.costume === costumeId) target.costume = target.costumes[Math.max(0, at - 1)].id;
    emit('costumes', spriteId);
    return true;
  }

  // ---------- names (variables, lists, messages) ----------

  function nameById(id) {
    return project ? project.names.find(function (n) { return n.id === id; }) || null : null;
  }

  function names(filter) {
    if (!project) return [];
    const f = filter || {};
    return project.names.filter(function (n) {
      if (f.kind && n.kind !== f.kind) return false;
      return f.spriteId === undefined || n.scope === null || n.scope === f.spriteId;
    });
  }

  // Names that could be seen at the same time as a name of this kind and scope.
  function rivals(kind, scope, exceptId) {
    return project.names.filter(function (n) {
      return n.kind === kind && n.id !== exceptId && (scope === null || n.scope === null || n.scope === scope);
    }).map(function (n) { return n.name; });
  }

  function freeVariableName(wanted, kind, scope) {
    return freeName(wanted, rivals(kind, scope));
  }

  function checkName(text, kind, scope, exceptId) {
    const value = String(text === undefined || text === null ? '' : text).trim();
    if (!value) return { error: 'Type a name first.' };
    if (value.length > NAME_MAX) return { error: 'Use a name of ' + NAME_MAX + ' characters or fewer.' };
    if (rivals(kind, scope, exceptId).some(function (other) { return lower(other) === lower(value); })) {
      return { error: 'There is already a ' + kind + ' called “' + value + '”.' };
    }
    return { value: value };
  }

  function addName(spec) {
    const s = spec || {};
    const kind = s.kind;
    if (['variable', 'list', 'message'].indexOf(kind) < 0) return { error: 'That kind of name is not known.' };
    const scope = kind === 'message' ? null : s.scope || null;
    if (scope !== null && !find(scope)) return { error: 'That sprite is not in the project.' };
    const checked = checkName(s.name, kind, scope);
    if (checked.error) return checked;
    const entry = {
      id: s.id && !nameById(s.id) ? String(s.id) : uid('n'),
      name: checked.value, kind: kind, scope: scope
    };
    if (kind !== 'message') {
      entry.show = true;
      entry.value = kind === 'list' ? [] : 0;
    }
    project.names.push(entry);
    emit('names', scope);
    return entry;
  }

  function renameName(id, text) {
    const entry = nameById(id);
    if (!entry) return { error: 'That name is not in the project.' };
    const checked = checkName(text, entry.kind, entry.scope, id);
    if (checked.error) return checked;
    if (entry.name !== checked.value) {
      entry.name = checked.value;
      emit('names', entry.scope);
    }
    return { ok: true };
  }

  function updateName(id, patch) {
    const entry = nameById(id);
    if (!entry || !patch || entry.kind === 'message') return false;
    if (patch.show !== undefined) entry.show = !!patch.show;
    if (patch.value !== undefined) entry.value = clone(patch.value);
    emit('names', entry.scope);
    return true;
  }

  function usesOfName(id) {
    const out = [];
    if (!project) return out;
    project.sprites.forEach(function (s) {
      let count = 0;
      walkBlocks(s.blocks, function (block) {
        const fields = block.fields || {};
        Object.keys(fields).forEach(function (key) {
          if (fields[key] && typeof fields[key] === 'object' && fields[key].id === id) count += 1;
        });
      });
      if (count) out.push({ spriteId: s.id, spriteName: s.name, count: count });
    });
    return out;
  }

  // False when there is no such name, or it is the only message (a project always has one).
  function deleteName(id) {
    const entry = nameById(id);
    if (!entry) return false;
    if (entry.kind === 'message' && names({ kind: 'message' }).length < 2) return false;
    project.names.splice(project.names.indexOf(entry), 1);
    emit('names', entry.scope);
    return true;
  }

  C.Store = {
    newProject: newProject,
    getProject: function () { return project; },
    setProject: setProject,
    get slot() { return slot; },
    get currentId() { return currentId; },
    current: function () { return find(currentId); },
    select: select,
    sprite: find,
    stage: stage,
    sprites: sprites,
    setTitle: setTitle,
    addSprite: addSprite,
    duplicateSprite: duplicateSprite,
    deleteSprite: deleteSprite,
    updateSprite: updateSprite,
    moveSprite: moveSprite,
    setBlocks: setBlocks,
    addCostume: addCostume,
    updateCostume: updateCostume,
    deleteCostume: deleteCostume,
    names: names,
    name: nameById,
    addName: addName,
    renameName: renameName,
    updateName: updateName,
    usesOfName: usesOfName,
    deleteName: deleteName
  };
})(globalThis.Clackety = globalThis.Clackety || {});
