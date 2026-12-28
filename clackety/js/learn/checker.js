/* Clackety: checks a learner's project against a challenge (docs/PROJECT-FORMAT.md section 4). Headless.
   The learner's blocks are run from the challenge's own starting set-up, so dragging a sprite onto the goal
   or typing a new position does not pass. A check may carry `fail` (shown when not met), and built-in
   challenges also `pass` (shown when met). `{got}` in either is replaced by what was seen. */
(function (C) {
  'use strict';

  const LONG = 5;                 // the outline and drawings are compared at points this far apart
  const SET_UP = ['x', 'y', 'heading', 'size', 'visible', 'turnStyle'];

  const lower = s => String(s).trim().toLowerCase();
  const isList = v => Array.isArray(v) ? v : [];
  const round = v => Math.round(Number(v) * 10) / 10 || 0;
  const num = v => C.Coerce.num(v);

  // ---------- the project that is checked ----------

  function partner(items, wanted) {
    return items.find(i => i.id === wanted.id && i.kind === wanted.kind) ||
      items.find(i => i.kind === wanted.kind && lower(i.name) === lower(wanted.name)) || null;
  }

  // The learner's project, with every starting place and value taken from the starter.
  function prepare(challenge, project) {
    const copy = C.util.clone(project);
    const starter = challenge.starter || { sprites: [], names: [] };
    const sprites = new Map();    // lower-case name in the starter -> learner's sprite id
    const names = new Map();      // kind|lower-case name in the starter -> learner's name entry
    let moved = false;
    for (const from of isList(starter.sprites)) {
      const to = partner(copy.sprites, from);
      if (!to) continue;
      sprites.set(lower(from.name), to.id);
      for (const key of SET_UP) {
        if (to[key] !== from[key]) moved = true;
        to[key] = from[key];
      }
      const worn = isList(from.costumes).find(c => c.id === from.costume);
      const same = worn && (to.costumes.find(c => c.id === worn.id) || to.costumes.find(c => lower(c.name) === lower(worn.name)));
      if (same) {
        if (to.costume !== same.id) moved = true;
        to.costume = same.id;
      }
    }
    const known = new Set();
    for (const from of isList(starter.names)) {
      const to = partner(copy.names, from);
      if (!to) continue;
      known.add(to.id);
      names.set(from.kind + '|' + lower(from.name), to);
      if (from.kind !== 'message') to.value = C.util.clone(from.value);
    }
    for (const n of copy.names) {
      if (!known.has(n.id) && n.kind !== 'message') n.value = n.kind === 'list' ? [] : 0;
    }
    return { project: copy, sprites, names, moved };
  }

  // Sprites and names are given by the name they have in the starter, so renaming one does no harm.
  function spriteOf(at, name) {
    const id = at.sprites.get(lower(name));
    return at.project.sprites.find(s => s.id === id) ||
      at.project.sprites.find(s => lower(s.name) === lower(name)) || null;
  }

  function nameOf(at, name, kind) {
    return at.names.get(kind + '|' + lower(name)) ||
      at.project.names.find(n => n.kind === kind && lower(n.name) === lower(name)) || null;
  }

  // ---------- looking at the blocks without running them ----------

  // Every block in scripts that start with a hat, with the My Blocks they call (each looked at once).
  function blocksUsed(project, onlyId) {
    const program = C.Compiler.compile(project);
    const out = [];               // {type, statement}
    for (const id of Object.keys(program.targets)) {
      if (onlyId && id !== onlyId) continue;
      const target = program.targets[id];
      const seen = new Set();
      const value = node => {
        if (!node || 'lit' in node) return;
        out.push({ type: node.type, statement: false });
        Object.keys(node.inputs || {}).forEach(k => value(node.inputs[k]));
      };
      const chain = nodes => {
        for (const node of nodes || []) {
          out.push({ type: node.type, statement: true });
          Object.keys(node.inputs || {}).forEach(k => value(node.inputs[k]));
          Object.keys(node.stacks || {}).forEach(k => chain(node.stacks[k]));
          const proc = node.type === 'my_call' && node.extra ? target.procs[node.extra.id] : null;
          if (proc && !seen.has(node.extra.id)) {
            seen.add(node.extra.id);
            chain(proc.body);
          }
        }
      };
      for (const hat of target.hats) {
        if (!hat.body.length) continue;
        out.push({ type: hat.type, statement: false });
        chain(hat.body);
      }
    }
    return out;
  }

  // ---------- comparing ----------

  function compare(a, op, b, tol) {
    if (C.Coerce.looksNumeric(a) && C.Coerce.looksNumeric(b)) {
      const x = Number(a), y = Number(b), near = tol === undefined ? 1 : Number(tol);
      if (op === '=') return Math.abs(x - y) <= near + 1e-9;
      if (op === '!=') return Math.abs(x - y) > near + 1e-9;
      if (op === '<') return x < y;
      if (op === '>') return x > y;
      if (op === '<=') return x <= y;
      return op === '>=' && x >= y;
    }
    if (op === '=') return C.Coerce.equal(a, b);
    if (op === '!=') return !C.Coerce.equal(a, b);
    const order = C.Coerce.compare(a, b);
    if (op === '<') return order < 0;
    if (op === '>') return order > 0;
    if (op === '<=') return order <= 0;
    return op === '>=' && order >= 0;
  }

  const matches = (said, wanted, how) => how === 'is' ? lower(said) === lower(wanted) : lower(said).includes(lower(wanted));

  function sayings(rt, at, check) {
    const who = check.sprite ? spriteOf(at, check.sprite) : null;
    if (check.sprite && !who) return [];
    return rt.log.says.filter(s => (!who || s.spriteId === who.id) && (!check.kind || s.kind === check.kind));
  }

  function quoteList(list) {
    if (!list.length) return 'nothing';
    const shown = list.slice(0, 8).map(s => '“' + String(s).slice(0, 30) + '”').join(', ');
    return shown + (list.length > 8 ? ' and more' : '');
  }

  // ---------- shapes ----------

  function toSegment(px, py, s) {
    const dx = s[2] - s[0], dy = s[3] - s[1];
    const length = dx * dx + dy * dy;
    const t = length ? Math.max(0, Math.min(1, ((px - s[0]) * dx + (py - s[1]) * dy) / length)) : 0;
    return Math.hypot(px - s[0] - t * dx, py - s[1] - t * dy);
  }

  function sample(segments) {
    const out = [];
    for (const s of segments) {
      const steps = Math.max(1, Math.ceil(Math.hypot(s[2] - s[0], s[3] - s[1]) / LONG));
      for (let i = 0; i <= steps; i++) out.push([s[0] + (s[2] - s[0]) * i / steps, s[1] + (s[3] - s[1]) * i / steps]);
    }
    return out;
  }

  const covered = (points, segments, tol) =>
    points.filter(p => segments.some(s => toSegment(p[0], p[1], s) <= tol)).length / points.length;

  function middle(segments) {
    const xs = segments.flatMap(s => [s[0], s[2]]), ys = segments.flatMap(s => [s[1], s[3]]);
    return [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2];
  }

  function draws(rt, check) {
    const points = isList(check.points);
    const outline = [];
    for (let i = 1; i < points.length; i++) outline.push([points[i - 1][0], points[i - 1][1], points[i][0], points[i][1]]);
    // The same line drawn again adds nothing, and would make a long loop slow to check.
    const unique = new Map();
    for (const l of rt.log.lines) {
      const s = [l.x1, l.y1, l.x2, l.y2];
      if (Math.hypot(s[2] - s[0], s[3] - s[1]) > 0.01) unique.set(s.map(Math.round).join(), s);
    }
    const lines = Array.from(unique.values()).slice(0, 1500);
    if (!outline.length || !lines.length) return false;
    const tol = check.tol === undefined ? 6 : Number(check.tol);
    const wanted = sample(outline);
    const [ox, oy] = middle(outline);
    for (const turn of check.turn ? [0, 1, 2, 3] : [0]) {
      const cos = [1, 0, -1, 0][turn], sin = [0, 1, 0, -1][turn];
      let drawn = lines.map(s => [s[0] * cos - s[1] * sin, s[0] * sin + s[1] * cos,
        s[2] * cos - s[3] * sin, s[2] * sin + s[3] * cos]);
      if (check.anywhere !== false) {
        const [mx, my] = middle(drawn);
        drawn = drawn.map(s => [s[0] - mx + ox, s[1] - my + oy, s[2] - mx + ox, s[3] - my + oy]);
      }
      if (covered(wanted, drawn, tol) >= 0.97 && covered(sample(drawn), outline, tol) >= 0.95) return true;
    }
    return false;
  }

  // ---------- the checks ----------

  const missing = what => ({ ok: false, message: what + ' is missing, so this cannot be checked. Press Start again to get it back.' });

  // Each gives {ok, got} or {ok:false, message}. `rt` is null for checks that do not need a run.
  const TESTS = {
    uses(c, at) {
      const who = c.sprite ? spriteOf(at, c.sprite) : null;
      if (c.sprite && !who) return missing(c.sprite);
      const count = blocksUsed(at.project, who && who.id).filter(b => isList(c.blocks).includes(b.type)).length;
      return { ok: count >= (c.min === undefined ? 1 : c.min), got: count };
    },
    avoids(c, at) {
      const count = blocksUsed(at.project).filter(b => isList(c.blocks).includes(b.type)).length;
      return { ok: count <= (c.max || 0), got: count };
    },
    size(c, at) {
      const count = blocksUsed(at.project).filter(b => b.statement).length;
      return { ok: count <= c.max, got: count };
    },
    sprite(c, at, rt) {
      const who = spriteOf(at, c.sprite);
      const t = who && rt.targets.find(x => x.spriteId === who.id && !x.isClone);
      if (!t) return missing(c.sprite);
      let got = t[c.prop];
      if (c.prop === 'costume') got = t.costumes[t.costumeIndex] ? t.costumes[t.costumeIndex].name : '';
      if (c.prop === 'visible') return { ok: (c.op === '!=') !== (got === C.Coerce.bool(c.value)), got: got ? 'shown' : 'hidden' };
      let value = c.value;
      if (c.prop === 'heading') value = got + ((((num(value) - got) % 360) + 540) % 360 - 180); // the short way round
      return { ok: compare(got, c.op, value, c.tol), got: typeof got === 'number' ? Math.round(got) || 0 : got };
    },
    variable(c, at, rt) {
      const n = nameOf(at, c.name, 'variable');
      if (!n) return missing('The variable ' + c.name);
      const owner = n.scope ? rt.targets.find(t => t.spriteId === n.scope && !t.isClone) : null;
      const got = rt.getVar(owner, n.id);
      return { ok: compare(got, c.op, c.value, c.tol), got: C.Coerce.text(got).slice(0, 40) };
    },
    list(c, at, rt) {
      const n = nameOf(at, c.name, 'list');
      if (!n) return missing('The list ' + c.name);
      const owner = n.scope ? rt.targets.find(t => t.spriteId === n.scope && !t.isClone) : null;
      const items = rt.getList(owner, n.id);
      const ok = Array.isArray(c.items)
        ? items.length === c.items.length && items.every((v, i) => C.Coerce.equal(v, c.items[i]))
        : compare(items.length, c.op || '=', c.length, 0);
      return { ok, got: quoteList(items) };
    },
    says(c, at, rt) {
      const said = sayings(rt, at, c);
      return { ok: said.some(s => matches(s.text, c.text, c.match)), got: quoteList(said.map(s => s.text)) };
    },
    'says-order'(c, at, rt) {
      const said = sayings(rt, at, c);
      const texts = isList(c.texts);
      let next = 0;
      for (const s of said) if (next < texts.length && matches(s.text, texts[next], c.match)) next++;
      return { ok: texts.length > 0 && next === texts.length, got: quoteList(said.map(s => s.text)) };
    },
    'never-says'(c, at, rt) {
      return { ok: !rt.log.says.some(s => matches(s.text, c.text, c.match)) };
    },
    visits(c, at, rt) {
      const who = spriteOf(at, c.sprite);
      const path = who && rt.log.path[who.id];
      if (!path) return missing(c.sprite);
      const legs = path.length > 1 ? path.slice(1).map((p, i) => [path[i][0], path[i][1], p[0], p[1]])
        : [[path[0][0], path[0][1], path[0][0], path[0][1]]];
      const tol = c.tol === undefined ? 10 : Number(c.tol);
      let from = 0, found = 0;
      for (const p of isList(c.points)) {
        const at2 = legs.findIndex((leg, i) => (!c.ordered || i >= from) && toSegment(p[0], p[1], leg) <= tol);
        if (at2 < 0) continue;
        from = at2;
        found++;
      }
      return { ok: found === isList(c.points).length, got: found };
    },
    'stays-inside'(c, at, rt) {
      const who = spriteOf(at, c.sprite);
      const path = who && rt.log.path[who.id];
      if (!path) return missing(c.sprite);
      return { ok: path.every(p => p[0] >= c.x[0] && p[0] <= c.x[1] && p[1] >= c.y[0] && p[1] <= c.y[1]) };
    },
    draws(c, at, rt) { return { ok: draws(rt, c) }; },
    'line-count'(c, at, rt) {
      const count = rt.log.lines.filter(l => Math.hypot(l.x2 - l.x1, l.y2 - l.y1) > 1).length;
      return { ok: compare(count, c.op, c.value, 0), got: count };
    },
    'costume-changes'(c, at, rt) {
      const who = spriteOf(at, c.sprite);
      if (!who) return missing(c.sprite);
      const count = rt.log.costumes.filter(x => x.spriteId === who.id).length;
      return { ok: compare(count, c.op, c.value, 0), got: count };
    },
    message(c, at, rt) {
      const n = nameOf(at, c.name, 'message');
      if (!n) return missing('The message ' + c.name);
      return { ok: rt.log.messages.some(m => m.nameId === n.id) };
    },
    sound(c, at, rt) { return { ok: compare(rt.log.sounds.length, c.op, c.value, 0), got: rt.log.sounds.length }; },
    clones(c, at, rt) { return { ok: compare(rt.log.clones, c.op, c.value, 0), got: rt.log.clones }; },
    ran(c, at, rt) {
      const count = rt.log.ran[c.block] || 0;
      return { ok: compare(count, c.op, c.value, 0), got: count };
    },
    finishes(c, at, rt) { return { ok: rt.state === 'idle' }; }
  };

  const STATIC = ['uses', 'avoids', 'size'];
  const PASS = {
    uses: 'You used the right kind of block.', avoids: 'You did it without the blocks to leave out.',
    size: 'Your program is short enough.', sprite: 'The sprite ended up right.', variable: 'The variable is right.',
    list: 'The list is right.', says: 'The right words were said.', 'says-order': 'The words came in the right order.',
    'never-says': 'Nothing was said that should not be.', visits: 'The sprite went everywhere it had to.',
    'stays-inside': 'The sprite stayed inside the area.', draws: 'The drawing is the right shape.',
    'line-count': 'There are the right number of lines.', 'costume-changes': 'The costume changes are right.',
    message: 'The message was sent.', sound: 'The sounds are right.', clones: 'The clones are right.',
    ran: 'The blocks ran the right number of times.', finishes: 'The program came to an end.'
  };

  function judge(check, at, rt) {
    let found;
    const test = TESTS[check.type];
    if (!test) found = { ok: false, message: 'Clackety does not know one of the checks in this challenge.' };
    else found = test(check, at, rt);
    if (found.message) return { ok: found.ok, message: found.message };
    const words = found.ok ? check.pass || PASS[check.type] : check.fail || 'Something is not right yet.';
    return { ok: found.ok, message: String(words).split('{got}').join(found.got === undefined ? '' : String(found.got)) };
  }

  function runOnce(run, at) {
    const project = C.util.clone(at.project);
    const set = run.set || {};
    for (const key of Object.keys(set)) {
      const n = nameOf(at, key, 'variable') || nameOf(at, key, 'list');
      const own = n && project.names.find(x => x.id === n.id);
      if (own) own.value = C.util.clone(set[key]);
    }
    const rt = C.Headless.run(project, {
      seconds: run.seconds, seed: run.seed, answers: run.answers || [], inputs: run.inputs
    });
    return { rt, at: Object.assign({}, at, { project }) };
  }

  function check(challenge, project) {
    try {
      const at = prepare(challenge, project);
      const results = [];
      // The same sentence from two runs is shown once, and is only a pass if it passed every time.
      const add = r => {
        const same = results.find(x => x.message === r.message);
        if (same) same.ok = same.ok && r.ok;
        else results.push(r);
      };
      if (!blocksUsed(at.project).length) {
        add({ ok: false, message: 'There is nothing to run yet. Join some blocks under a starting block, such as “when Go is pressed”.' });
      }
      for (const c of isList(challenge.checks)) add(judge(c, at, null));
      for (const run of isList(challenge.runs)) {
        const checks = isList(run.checks);
        if (!checks.length) continue;
        const done = runOnce(run, at);
        if (done.rt.log.timedOut) {
          add({ ok: false, message: 'Your program was too busy to check. Look for a loop that never pauses or ends.' });
        }
        const found = checks.map(c => ({ type: c.type, result: judge(c, done.at, STATIC.includes(c.type) ? null : done.rt) }));
        // "Did not say the wrong thing" is no achievement while something else in the same run is not right.
        const bad = found.some(f => !f.result.ok);
        for (const f of found) if (!(bad && f.type === 'never-says' && f.result.ok)) add(f.result);
      }
      const ok = results.length > 0 && results.every(r => r.ok);
      if (!ok && at.moved) {
        add({ ok: false, message: 'Note: the check starts every sprite from the challenge’s starting place, not where it has been dragged.' });
      }
      return { ok, results };
    } catch (error) {
      console.error('Clackety: could not check the challenge', error);
      return { ok: false, results: [{ ok: false, message: 'This work could not be checked. Press Start again and have another go.' }] };
    }
  }

  C.Checker = { check };
})(globalThis.Clackety = globalThis.Clackety || {});
