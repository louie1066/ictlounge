/* Clackety: runs a project without a page, in made-up time. For tests and challenge checks (docs/RUNTIME.md section 10). */
(function (C) {
  'use strict';

  const TICKS = 30;          // per second
  const REAL_LIMIT = 2000;   // most real milliseconds one run may take
  const EPS = 1e-6;

  // Random numbers that are the same for the same seed (mulberry32).
  function seeded(seed) {
    let a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // A simple world where every costume is a box.
  function world(options) {
    const colourTest = options && options.touchingColour;
    const colourPair = options && options.colourOnColour;
    let rt = null;

    function bounds(t) {
      const c = t.costumes[t.costumeIndex] || {};
      const scale = t.size / 100;
      const w = (c.w || 0) * scale, h = (c.h || 0) * scale;
      const angle = t.turnStyle === 'spin' ? t.heading * Math.PI / 180 : 0;
      const cos = Math.abs(Math.cos(angle)), sin = Math.abs(Math.sin(angle));
      const halfW = (w * cos + h * sin) / 2, halfH = (w * sin + h * cos) / 2;
      return { left: t.x - halfW, right: t.x + halfW, top: t.y + halfH, bottom: t.y - halfH };
    }
    // The box made 10% smaller on each side, as costumes rarely fill their corners.
    function core(t) {
      const b = bounds(t);
      const dx = (b.right - b.left) * 0.1, dy = (b.top - b.bottom) * 0.1;
      return { left: b.left + dx, right: b.right - dx, top: b.top - dy, bottom: b.bottom + dy };
    }
    function touchingPoint(t, x, y) {
      if (!t.visible) return false;
      const b = bounds(t);
      return x >= b.left && x <= b.right && y >= b.bottom && y <= b.top;
    }
    return {
      attach(runtime) { rt = runtime; },
      bounds,
      touchingSprite(a, b) {
        if (!a.visible || !b.visible) return false;
        const p = core(a), q = core(b);
        return p.left < q.right && q.left < p.right && p.bottom < q.top && q.bottom < p.top;
      },
      touchingPoint,
      touchingEdge(t) {
        if (!t.visible) return false;
        const b = bounds(t);
        return b.left <= -C.STAGE.HALF_W || b.right >= C.STAGE.HALF_W || b.top >= C.STAGE.HALF_H || b.bottom <= -C.STAGE.HALF_H;
      },
      touchingColour(t, colour) { return t.visible && colourTest ? !!colourTest(t, colour) : false; },
      colourOnColour(t, mine, other) { return t.visible && colourPair ? !!colourPair(t, mine, other) : false; },
      hitTest(x, y) {
        for (let i = rt ? rt.targets.length - 1 : -1; i >= 0; i--) {
          const t = rt.targets[i];
          if (!t.isStage && touchingPoint(t, x, y)) return t;
        }
        return null;
      }
    };
  }

  // Turns the `inputs` list into a list of {at, act}, in time order.
  function plan(inputs, rt) {
    const events = [];
    const add = (at, act) => events.push({ at, act });
    for (const input of inputs || []) {
      const at = input.at || 0;
      if (input.pointer) add(at, () => rt.pointerMove(input.pointer[0], input.pointer[1]));
      if (input.down === true) add(at, () => rt.pointerDown(rt.input.x, rt.input.y));
      if (input.down === false) add(at, () => rt.pointerUp());
      if (input.key) {
        add(at, () => rt.keyDown(input.key));
        add(at + (input.hold === undefined ? 0.1 : input.hold), () => rt.keyUp(input.key));
      }
      if (input.click) {
        const wanted = String(input.click).toLowerCase();
        add(at, () => {
          const target = rt.targets.find(t => !t.isClone && String(t.name).toLowerCase() === wanted);
          if (!target || !target.visible) return;
          if (!target.isStage) rt.pointerMove(target.x, target.y);
          rt.input.down = true;
          rt.clickTarget(target);
        });
        add(at + 1 / TICKS, () => rt.pointerUp());
      }
    }
    return events.sort((a, b) => a.at - b.at);
  }

  // Starts a run that moves on only when asked. opts.answers null = questions are left for the caller.
  function start(project, opts) {
    const o = opts || {};
    let deadline = Infinity;
    const rt = C.Runtime.create({
      project, world: o.world || world(), pen: o.pen, audio: o.audio, mic: o.mic, clock: o.clock, onEvent: o.onEvent,
      random: seeded(o.seed === undefined ? 1 : o.seed),
      // No time budget, so runs are repeatable; only a run that takes far too long is cut short.
      perfNow: () => (Date.now() > deadline ? Infinity : 0),
      maxPasses: 200
    });
    const answers = (o.answers || []).slice();
    const events = plan(o.inputs, rt);
    let ticks = 0;      // ticks done
    let until = 0;      // made-up seconds asked for so far
    rt.start({ paused: !!o.paused });

    function advance(seconds) {
      until += seconds;
      deadline = Date.now() + REAL_LIMIT;
      const last = Math.round(until * TICKS);
      while (ticks <= last && rt.state !== 'idle') {
        if (Date.now() > deadline) { rt.log.timedOut = true; break; }
        while (events.length && events[0].at <= ticks / TICKS + EPS) events.shift().act();
        if (rt.asking && o.answers !== null) rt.answer(answers.length ? answers.shift() : '');
        rt.tick(ticks * 1000 / TICKS, 10);
        ticks++;
      }
      return rt;
    }
    return { rt, advance };
  }

  function run(project, opts) {
    const o = opts || {};
    return start(project, o).advance(o.seconds === undefined ? 10 : o.seconds);
  }

  C.Headless = { world, start, run };
})(globalThis.Clackety = globalThis.Clackety || {});
